#!/usr/bin/env python3
"""moved_clauses.py — 判定した後に動いた条を出す（台帳の行が、いまの本文についての判定のままかを見る）。

**なぜ在るか (2026-11-24・3f の依頼)**: 1.5 の書き直しは 1 日に 37 回固定し直され、4 人が別々の固定で errata と台帳の行を当てた。
「誰の判定が、その後に動いた条に当たるか」は手で diff を読んで 1 人ずつ知らせた。判定は、判定した日の本文についての事実で、
条が動けばその行だけ当て直しが要る。

**使い方** (CI では回さない):
    python3 .github/scripts/moved_clauses.py BEFORE [AFTER]
        # BEFORE / AFTER は file の path か、git の版 (<rev> なら <rev> の作業中の草案・<rev>:<path> ならその path)。
        # AFTER を省くと作業中の草案。動いた条・新しい条・消えた条を出す
    python3 .github/scripts/moved_clauses.py --ledger LICENSES/ACD-1.5-UNIQUE-READING.md
        # 台帳の行（"- §x.y … ｜ 本文 <rev>" の <rev> を判定した本文とする）のうち、その条が判定の後に動いたものを出す

    python3 .github/scripts/moved_clauses.py --effect-diff
        # 凍結の門「効果の差の読み」の記録 (ACD-N.M-EFFECT-DIFF.md の印) が、いまの候補についてのものかを見る。印に書く sha256 も出す

    python3 .github/scripts/moved_clauses.py --pin
        # 出す版を替える前の門 (ACD-N.M-GATE.md・議題 31) の印を、いまの草案・一覧・文で書き直す (動いたら since は今日 = 数え直し)

**条の本文**は空白を畳んで比べる（折り返しだけの差は動いたと数えない）。条の中の段 (a)〜(e) は条に含める。
**測っていないもの**: 動いた条を引く別の条の読み（`Section N.M` の参照）。--refs を付けると、動いた条を参照する条も添える。
終了コード: 動いた条（--ledger では当て直しの要る行）が 1 つ以上なら 1、無ければ 0、読めなければ 2。
"""
from __future__ import annotations

import hashlib
import re
import subprocess
import sys
from pathlib import Path

if sys.version_info < (3, 10):
    print("ERROR: moved_clauses.py requires Python 3.10+ (got %d.%d)" % sys.version_info[:2])
    sys.exit(1)

ROOT = Path(__file__).resolve().parents[2]
RULE = "-" * 80
STAMP = re.compile(r"<!-- EFFECT-DIFF: base=ACD-(?P<base>\d+\.\d+) commit=(?P<commit>[0-9a-f]{7,40}) body-sha256=(?P<body>[0-9a-f]{64}) "
                   r"readers=(?P<readers>\d+) read-sha256=(?P<read>[0-9a-f]{64}) reapplied=(?P<re>none|[\d.,]+) high=(?P<high>\d+) "
                   r"unsorted=(?P<unsorted>\d+) -->")
REV_IN_ROW = re.compile(r"本文 `?([0-9a-f]{7,40})`?")


def working_draft() -> Path:
    d = [p for p in sorted((ROOT / "LICENSES").glob("ACD-*-DRAFT.txt"))
         if "HAS BEEN FROZEN" not in p.read_text(encoding="utf-8").split("\n", 1)[0]]
    if len(d) != 1:
        sys.exit(f"作業中の草案が 1 つに定まらない: {[p.name for p in d]}")
    return d[0]


def load(spec: str | None) -> str:
    """spec の本文。path・<rev>・<rev>:<path> のどれか。読めなければ終了コード 2 (空の本文を「全部動いた」と読まない)。"""
    if spec is None:
        return working_draft().read_text(encoding="utf-8")
    if Path(spec).exists():
        return Path(spec).read_text(encoding="utf-8")
    if ":" not in spec:
        spec = f"{spec}:{working_draft().relative_to(ROOT).as_posix()}"
    r = subprocess.run(["git", "show", spec], cwd=ROOT, text=True, capture_output=True)
    if r.returncode != 0:
        print(f"読めない: {spec} ({r.stderr.strip()[:120]})", file=sys.stderr)
        sys.exit(2)
    return r.stdout


def clauses(text: str) -> dict[str, str]:
    body = text.split("\n" + RULE + "\n", 1)[-1]
    out = {k: " ".join(v.split()) for k, v in
           re.findall(r"(?ms)^  (\d+\.\d+)\s+(.*?)(?=^  \d+\.\d+\s|^\d+\. [A-Z]|^END OF TERMS|\Z)", body)}
    if not out:
        print("条を 1 つも読めない (本文の形が変わったなら直す)", file=sys.stderr)
        sys.exit(2)
    return out


def moved(a: dict[str, str], b: dict[str, str]) -> tuple[list[str], list[str], list[str]]:
    key = lambda x: tuple(map(int, x.split(".")))
    return (sorted((k for k in a if k in b and a[k] != b[k]), key=key),
            sorted((k for k in b if k not in a), key=key), sorted((k for k in a if k not in b), key=key))


def body_sha(text: str) -> str:
    """区切り線の後の本文の sha256 (空白を畳む —— 折り返しの直しは候補を替えない)。"""
    return hashlib.sha256(" ".join(text.split("\n" + RULE + "\n", 1)[-1].split()).encode()).hexdigest()


def effect_diff_gate(v: str, prev: str, draft: str) -> list[str]:
    """凍結の門「効果の差の読み」(2026-11-24・6c と 3f の提案): ACD-<v>-EFFECT-DIFF.md の印が、いまの候補についてのものか。

    errata と UNIQUE-READING の回帰は「過去に問題になった語」しか見ない。書き直した 1.5 では、4 人の回帰で「開いた 0」の後に、
    ドシエを持たない読み手が 2 本の本文だけを読んで記録の無い落ちを 11 件出した。差の数は数えない (1 回の読みの量に依る)。
    見るのは「記録が在り、いまの候補の本文についてのもので、仕分けの無い差が 0」まで。仕分けの正しさは人が読む。
    high は読みが残した HIGH の実数。GATE.md (出す版を替える前の門・議題 31) に合格の結果が在る版では、結果の listed-high と同じ数で
    通り、無い版では 0 だけが通る (_lib_gate_pin.high_problem)。0 と書く誘因を作らないため、残すと決めた HIGH も数に入れる。
    """
    p = ROOT / "LICENSES" / f"ACD-{v}-EFFECT-DIFF.md"
    if not p.exists():
        return [f"{p.name} が無い (候補と ACD-{prev} の 2 本だけを、ドシエを持たない読み手に読ませ、差を 1 件ずつ仕分けた記録)"]
    m = STAMP.search(p.read_text(encoding="utf-8"))
    if not m:
        return [f"{p.name} に印 (<!-- EFFECT-DIFF: base=ACD-x.y commit=… body-sha256=… readers=N read-sha256=… reapplied=none|2.3,… "
                "high=N unsorted=N -->) が無い"]
    # 現在の本文hashが合うだけでは、記録のcommitが別の候補・存在しない物でも通ってしまう。
    recorded_path = f"LICENSES/ACD-{v}-DRAFT.txt"
    try:
        recorded = load(f"{m['commit']}:{recorded_path}")
    except (OSError, SystemExit):
        return [f"{p.name}: 候補commit {m['commit']} の {recorded_path} を確認できない"]
    if body_sha(recorded) != m["body"]:
        return [f"{p.name}: 候補commit {m['commit']} の本文SHA-256が記録の body-sha256 と一致しない"]
    out = []
    if m["base"] != prev:
        out.append(f"{p.name} の基準が ACD-{m['base']} (直前の凍結版は ACD-{prev})")
    if int(m["readers"]) < 2:
        out.append(f"{p.name} の読み手が {m['readers']} 体 (独立の 2 体が要る・議題 24)")
    from _lib_gate_pin import gate_result, high_problem
    if hp := high_problem(int(m["high"]), gate_result(v)):
        out.append(f"{p.name}: {hp}")
    if int(m["unsorted"]):
        out.append(f"{p.name} に仕分けの無い差が {m['unsorted']} 件ある")
    # 読み手が読んだ固定と候補が違うなら、動いた条を当て直した印が要る。読んだ固定は repo に無いことがあるので、条の列が正しいかは見えない
    redo = [] if m["re"] == "none" else [x for x in m["re"].split(",") if x]
    if m["read"] != m["body"] and not redo:
        out.append(f"{p.name}: 読んだ固定と候補の本文が違うのに、当て直した条 (reapplied) が無い")
    if len(redo) > 10:
        out.append(f"{p.name}: 読んだ後に {len(redo)} 条が動いた。10 条を超えるので、読み手に読み直させる")
    bad_re = [x for x in redo if x not in clauses(draft)]
    if bad_re:
        out.append(f"{p.name}: reapplied の条 {bad_re} が候補に無い")
    if m["body"] != body_sha(draft):
        a, b = clauses(recorded), clauses(draft)
        ch, new, gone = moved(a, b)
        n = len(ch) + len(new) + len(gone)
        out.append(f"{p.name} の後に候補が動いた: 条 {n} 個 ({' '.join('§' + k for k in ch + new + gone) or '条の外 (見出し・題名)'})。"
                   + ("10 条を超えるので、読み手に読み直させる" if n > 10 else "動いた条だけを当て直し、印を書き直す"))
    return out


def effect_diff_source_selftest_errors() -> list[str]:
    """一時Gitの候補commitと固定hashを8対照で結ぶ。現実の読みの記録は作らない。"""
    import contextlib
    import io
    import tempfile
    from unittest.mock import patch
    import _lib_gate_pin as gate
    problems = []
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        licenses = root / "LICENSES"
        licenses.mkdir()
        def git(*args):
            return subprocess.run(["git", *args], cwd=root, text=True, capture_output=True, check=True).stdout.strip()
        git("init", "-q")
        git("config", "user.name", "Synthetic Fixture")
        git("config", "user.email", "fixture@example.invalid")
        (licenses / "ACD-1.4.txt").write_text("Frozen fixture.\n", encoding="utf-8")
        git("add", "LICENSES/ACD-1.4.txt")
        git("commit", "-qm", "No candidate yet")
        no_candidate = git("rev-parse", "HEAD")
        prefix = "Fixture header\n" + RULE + "\n"
        a, b = (prefix + f"  1.1 {word} permission.\nEND OF TERMS\n" for word in ("Alpha", "Beta"))
        draft = licenses / "ACD-1.5-DRAFT.txt"
        commits = []
        for text in (a, b):
            draft.write_text(text, encoding="utf-8")
            git("add", "LICENSES/ACD-1.5-DRAFT.txt")
            git("commit", "-qm", "Synthetic candidate")
            commits.append(git("rev-parse", "HEAD"))
        commit_a, commit_b = commits
        cases = (("valid", commit_b, b, False), ("other candidate", commit_a, b, True),
                 ("missing commit", "0" * 40, b, True), ("missing candidate", no_candidate, b, True),
                 ("short commit", commit_b[:12], b, False),
                 ("header only", commit_b, b.replace("Fixture header", "Changed header"), False),
                 ("whitespace only", commit_b, b.replace("Beta permission", "Beta\n       permission"), False),
                 ("later body change", commit_b, b.replace("Beta", "Later"), True))
        with patch.dict(globals(), ROOT=root), patch.object(gate, "ROOT", root):
            for name, commit, candidate, invalid in cases:
                draft.write_text(candidate, encoding="utf-8")
                sha = body_sha(b)
                (licenses / "ACD-1.5-EFFECT-DIFF.md").write_text(
                    f"<!-- EFFECT-DIFF: base=ACD-1.4 commit={commit} body-sha256={sha} readers=2 read-sha256={sha} "
                    "reapplied=none high=0 unsorted=0 -->\n", encoding="utf-8")
                with contextlib.redirect_stderr(io.StringIO()):
                    result = effect_diff_gate("1.5", "1.4", candidate)
                if bool(result) != invalid:
                    problems.append(f"{name}: {result}")
    return problems


def ledger(path: Path) -> int:
    now, cache, stale, unread, rows = clauses(load(None)), {}, [], 0, 0
    for i, line in enumerate(path.read_text(encoding="utf-8").split("\n"), 1):
        m = re.match(r"- §(\d+\.\d+)", line)
        if not m:
            continue
        rows += 1
        rev = REV_IN_ROW.search(line)
        if not rev:
            unread += 1
            continue
        if rev.group(1) not in cache:
            cache[rev.group(1)] = clauses(load(rev.group(1)))
        # 行が名指す条は先頭の 1 つとは限らない ("- §2.8・§5.3・§12.4") —— 最初の " | " までの § を全部見る
        for k in re.findall(r"§(\d+\.\d+)", line.split(" | ", 1)[0]):
            if cache[rev.group(1)].get(k) != now.get(k):
                stale.append((i, k, rev.group(1)))
    print(f"{path.name}: 行 {rows}・判定した本文を名乗らない行 {unread}・当て直しの要る (行, 条) {len(stale)}")
    for i, k, r in stale:
        print(f"  {path.name}:{i} §{k} —— 本文 {r} の後に動いた")
    return 1 if stale else 0


def referenced_clauses(text: str, known: set[str]) -> set[str]:
    """Sections の後の列・範囲を読む。条番号の小数点は文の終わりではない。

    >>> sorted(referenced_clauses("Sections 2.2 and 2.3 are unconditional.", {"2.2", "2.3"}))
    ['2.2', '2.3']
    >>> sorted(referenced_clauses("Sections 2.5(d), 5.1, and 5.2 do not reach:", {"2.5", "5.1", "5.2"}))
    ['2.5', '5.1', '5.2']
    >>> sorted(referenced_clauses("Sections 4.1 to 4.3 apply.", {"4.1", "4.2", "4.3"}))
    ['4.1', '4.2', '4.3']
    >>> referenced_clauses("Section 2.2 applies. The ratio is 2.3.", {"2.2", "2.3"})
    {'2.2'}
    >>> sorted(referenced_clauses("See Sections 2.2 and 2.3.", {"2.2", "2.3"}))
    ['2.2', '2.3']
    >>> referenced_clauses("Section 2.3.1 applies.", {"2.3"})
    set()
    """
    number = r"\d+\.\d+(?![\dA-Za-z]|\.\d)"
    item = number + r"(?:\([a-z]\))?"
    group = re.compile(r"\bSections?\s+(" + item + r"(?:\s*(?:,\s*(?:and|or)?|and|or|to|through|[–—-])\s*"
                       r"(?:Sections?\s+)?" + item + r")*)")
    out = set()
    for match in group.finditer(text):
        tokens = list(re.finditer(item, match.group(1)))
        for i, token in enumerate(tokens):
            key = token.group(0).split("(", 1)[0]
            if key in known:
                out.add(key)
            if i and re.search(r"\b(?:to|through)\b|[–—-]", match.group(1)[tokens[i - 1].end():token.start()]):
                first = tokens[i - 1].group(0).split("(", 1)[0]
                lower, upper = tuple(map(int, first.split("."))), tuple(map(int, key.split(".")))
                out.update(k for k in known if lower <= tuple(map(int, k.split("."))) <= upper)
    return out


def main(argv: list[str]) -> int:
    if "-h" in argv or "--help" in argv or not argv:
        print(__doc__)
        return 0 if argv else 2
    if argv[0] == "--pin":
        from _lib_gate_pin import repin
        print(repin())
        return 0
    if argv[0] == "--effect-diff":
        d = working_draft()
        v = re.match(r"ACD-(\d+\.\d+)-DRAFT", d.name).group(1)
        prev = max((re.match(r"ACD-(\d+\.\d+)\.txt$", p.name).group(1) for p in (ROOT / "LICENSES").glob("ACD-*.txt")
                    if re.match(r"ACD-\d+\.\d+\.txt$", p.name)), key=lambda x: tuple(map(int, x.split("."))))
        bad = effect_diff_gate(v, prev, d.read_text(encoding="utf-8"))
        print(f"候補 {d.name} の body-sha256 {body_sha(d.read_text(encoding='utf-8'))}")
        print("\n".join(f"  - {x}" for x in bad) if bad else "OK: 効果の差の読みは、いまの候補についてのもので、仕分けの無い差は 0")
        return 1 if bad else 0
    if argv[0] == "--ledger":
        return ledger(Path(argv[1]))
    args = [a for a in argv if not a.startswith("--")]
    a, b = clauses(load(args[0])), clauses(load(args[1] if len(args) > 1 else None))
    ch, new, gone = moved(a, b)
    print(f"動いた条 {len(ch)}: {' '.join('§' + k for k in ch) or 'なし'}")
    print(f"新しい条 {len(new)}: {' '.join('§' + k for k in new) or 'なし'}")
    print(f"消えた条 {len(gone)}: {' '.join('§' + k for k in gone) or 'なし'}")
    if "--refs" in argv:
        changed = set(ch + new + gone)
        dependencies = {c: referenced_clauses(body, set(a) | set(b)) for c, body in b.items() if c not in changed}
        refs = {k: sorted(c for c, targets in dependencies.items() if k in targets) for k in ch + new + gone}
        for k, v in refs.items():
            if v:
                print(f"  §{k} を参照する条 (本文は動いていない): {' '.join('§' + x for x in v)}")
    return 1 if ch or new or gone else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
