"""CLAUSE-MAP の全行を検証してから返す。番号の一部や読めない行から対応を作らない。"""
from __future__ import annotations

import re
from pathlib import Path

CLAUSE = r"[1-9][0-9]*\.[1-9][0-9]*(?:\([a-z]\))?"
SOURCE = re.compile(r"(" + CLAUSE + r")(?:\s+\S.*)?")


def read_clause_map(path: Path, *, collapse_subclauses: bool = False) -> dict[str, list[str]]:
    """左欄は条番号と任意の部分名、右欄は空白区切りの条番号または —。後続欄は注記。

    同じ左欄の再掲・不正な行・空の表は ValueError。行を読み飛ばした部分的な表は返さない。
    異なる部分名と小項の行は親条へ集約する。条文との対応の意味までは判断しない。
    """
    out: dict[str, list[str]] = {}
    seen: set[str] = set()
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        cells = line.split("\t")
        label = " ".join(cells[0].split())
        source = SOURCE.fullmatch(label)
        if len(cells) < 2 or not source:
            raise ValueError(f"{path.name}:{number}: 左欄の条番号またはタブ区切りを読めない")
        if label in seen:
            raise ValueError(f"{path.name}:{number}: 左欄 {label!r} が重複している")
        seen.add(label)
        right = cells[1].strip()
        targets = [] if right == "—" else right.split()
        if right != "—" and (not targets or any(not re.fullmatch(CLAUSE, t) for t in targets)):
            raise ValueError(f"{path.name}:{number}: 右欄は条番号の列または — でなければならない")
        if len(set(targets)) != len(targets):
            raise ValueError(f"{path.name}:{number}: 一つの右欄に同じ条番号が複数ある")
        key = source.group(1)
        base = key.split("(", 1)[0]
        if collapse_subclauses:
            out.setdefault(base, []).extend(t.split("(", 1)[0] for t in targets)
        else:
            out.setdefault(key, []).extend(targets)
            if key != base:
                out.setdefault(base, []).extend(targets)
    if not out:
        raise ValueError(f"{path.name}: 対応の行が 1 つも無い")
    return out


def clause_map_self_test() -> tuple[list[str], int]:
    """架空の対応表で構文と呼出側を検証。実際の対応表・草案・審査記録は変更しない。"""
    from contextlib import redirect_stderr, redirect_stdout
    from io import StringIO
    from tempfile import TemporaryDirectory

    import renumber_refs
    from _lib_draft_counts import clause_map

    positives = [
        ("1.1\t2.5(a) 2.5(b)\n", {"1.1": ["2.5(a)", "2.5(b)"]}, {"1.1": ["2.5", "2.5"]}),
        ("1.1\t2.1\n", {"1.1": ["2.1"]}, {"1.1": ["2.1"]}),
        ("1.1\t2.1 2.2(a)\tnote\n", {"1.1": ["2.1", "2.2(a)"]}, {"1.1": ["2.1", "2.2"]}),
        ("1.1(a)\t2.1(b)\n", {"1.1(a)": ["2.1(b)"], "1.1": ["2.1(b)"]}, {"1.1": ["2.1"]}),
        ("1.1 冒頭\t2.1\n1.1 末段\t2.2\n", {"1.1": ["2.1", "2.2"]}, {"1.1": ["2.1", "2.2"]}),
        ("1.1\t—\n", {"1.1": []}, {"1.1": []}),
        ("# header\n\n 1.1 \t 2.1 \tnote\tcontinued note\n", {"1.1": ["2.1"]}, {"1.1": ["2.1"]}),
        ("1.1(a)\t—\n1.1(b)\t2.2\n", {"1.1(a)": [], "1.1": ["2.2"], "1.1(b)": ["2.2"]}, {"1.1": ["2.2"]}),
    ]
    negatives = [
        "1.1\t2.5(a) 2.5(a)\n", "1.1\t2.5 2.6 2.5\n",
        "", "# header\n", "1.1 2.1\n", "broken\t2.1\n", "1.1oops\t2.1\n",
        "1.1.2\t2.1\n", "1.1(a)x\t2.1\n", "1.1(a)(b)\t2.1\n", "0.1\t2.1\n",
        "01.1\t2.1\n", "1.1\t\n", "1.1\t2.1oops\n", "1.1\t2.1.2\n", "1.1\t2.1(a)x\n",
        "1.1\t— 2.1\n", "1.1\t2.1 / 2.2\n", "1.1\t2.1\n1.1\t2.2\n",
        "1.1 末段\t2.1\n1.1  末段\t2.2\n", "1.1\t2.1\nnot a row\n",
    ]
    problems: list[str] = []
    count = 0
    with TemporaryDirectory() as temp:
        root = Path(temp)
        licenses = root / "LICENSES"
        licenses.mkdir()
        path = licenses / "CLAUSE-MAP-9.8-9.9.tsv"
        for text, expanded, collapsed in positives:
            count += 1
            path.write_text(text, encoding="utf-8")
            try:
                if read_clause_map(path) != expanded or clause_map(licenses, "9.8", "9.9") != collapsed:
                    problems.append(f"468n CLAUSE-MAP 対照 {count}: 正常行の対応が変わった")
            except (OSError, ValueError) as exc:
                problems.append(f"468n CLAUSE-MAP 対照 {count}: 正常行を拒否 {exc}")
        for text in negatives:
            count += 1
            path.write_text(text, encoding="utf-8")
            for reader in (lambda: read_clause_map(path), lambda: clause_map(licenses, "9.8", "9.9")):
                try:
                    reader()
                except ValueError:
                    pass
                else:
                    problems.append(f"468n CLAUSE-MAP 対照 {count}: 不正な表を受け付けた")
        previous_root = renumber_refs.ROOT
        try:
            renumber_refs.ROOT = root
            docs = [root / "first.md", root / "second.md"]
            original = "Section 1.1 applies.\n"
            for text, expected_exit, expected_text in [
                ("1.1\t2.1\n", 0, "Section 2.1 applies.\n"),
                ("1.1\t2.1\nnot a row\n", 2, original),
                ("1.1\t2.1oops\n", 2, original),
                ("1.1\t\n", 2, original),
                ("1.1\t2.1\n1.1\t2.2\n", 2, original),
            ]:
                count += 1
                path.write_text(text, encoding="utf-8")
                for doc in docs:
                    doc.write_text(original, encoding="utf-8")
                with redirect_stdout(StringIO()), redirect_stderr(StringIO()):
                    try:
                        code = renumber_refs.main(["9.8", "9.9", "--apply", *(str(d) for d in docs)])
                    except SystemExit as exc:
                        code = exc.code
                if code != expected_exit or any(d.read_text(encoding="utf-8") != expected_text for d in docs):
                    problems.append(f"468n CLAUSE-MAP 対照 {count}: CLI の終了値または書換え前の検証が違う")
        finally:
            renumber_refs.ROOT = previous_root
        path.unlink()
        count += 1
        if clause_map(licenses, "9.8", "9.9") != {}:
            problems.append("468n CLAUSE-MAP: 対応表が無い版の任意入力を保っていない")
    return problems, count
