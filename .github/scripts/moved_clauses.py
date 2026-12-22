#!/usr/bin/env python3
"""moved_clauses.py — 判定した後に動いた条を出す（台帳の行が、いまの本文についての判定のままかを見る）。

**なぜ在るか (2026-11-24・3f の依頼)**: 1.5 の書き直しは 1 日に 37 回固定し直され、4 人が別々の固定で errata と台帳の行を当てた。
「誰の判定が、その後に動いた条に当たるか」は手で diff を読んで 1 人ずつ知らせた。判定は、判定した日の本文についての事実で、
条が動けばその行だけ当て直しが要る。

**使い方** (CI では回さない):
    python3 .github/scripts/moved_clauses.py BEFORE [AFTER]
        # BEFORE / AFTER は file の path か、git の版 (<rev> なら <rev> の作業中の草案・<rev>:<path> ならその path)。
        # 裸の <rev> は、その commit の非 pointer 草案が1本のときだけ読む。現在の草案名を過去へ流用しない。
        # AFTER を省くと作業中の草案。動いた条・新しい条・消えた条を出す
    python3 .github/scripts/moved_clauses.py --ledger LICENSES/ACD-1.5-UNIQUE-READING.md
        # 台帳の行（"- §x.y … | 本文 <rev>" の独立セルを判定した本文とする）のうち、その条が判定の後に動いたものを出す
        # 根拠欄の履歴への言及は使わない。本文セルの重複・壊れた hash は照合不能として止める

    python3 .github/scripts/moved_clauses.py --effect-diff
        # 凍結の門「効果の差の読み」の記録 (ACD-N.M-EFFECT-DIFF.md の印) が、いまの候補についてのものかを見る。印に書く sha256 も出す

    python3 .github/scripts/moved_clauses.py --pin
        # 出す版を替える前の門 (ACD-N.M-GATE.md・議題 31) の印を、いまの草案・一覧・文で書き直す (動いたら since は今日 = 数え直し)

動作は1つだけ指定する。未知のオプション・余分な入力・動作の併用は終了2で止め、--pin の書込みを始めない。
--dry-run は提供していない。--pin と一緒に指定しても固定を更新せず拒否する。

**条の本文**は空白を畳んで比べる（折り返しだけの差は動いたと数えない）。条の中の段 (a)〜(e) は条に含める。
**測っていないもの**: 動いた条を引く別の条の読み（`Section N.M` の参照）。--refs を付けると、動いた条を参照する条も添える。
終了コード: 動いた条（--ledger では当て直しの要る行）が 1 つ以上なら 1、無ければ 0、読めなければ 2。
"""
from __future__ import annotations

import argparse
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
                   r"readers=(?P<readers>\d+) read-sha256=(?P<read>[0-9a-f]{64}) reapplied=(?P<re>none|\d+\.\d+(?:,\d+\.\d+)*) high=(?P<high>\d+) "
                   r"unsorted=(?P<unsorted>\d+) -->")
REV_IN_ROW = re.compile(r"本文[ \t]+(?P<quote>`?)(?P<revision>[0-9a-f]{7,40})(?P=quote)")


def working_draft() -> Path:
    d = [p for p in sorted((ROOT / "LICENSES").glob("ACD-*-DRAFT.txt"))
         if "HAS BEEN FROZEN" not in p.read_text(encoding="utf-8").split("\n", 1)[0]]
    if len(d) != 1:
        sys.exit(f"作業中の草案が 1 つに定まらない: {[p.name for p in d]}")
    return d[0]


def revision_draft(spec: str) -> str:
    """裸の revision は、その commit に在った唯一の作業中草案から読む。"""
    def git(*args: str) -> str:
        r = subprocess.run(["git", *args], cwd=ROOT, text=True, capture_output=True)
        if r.returncode:
            print(f"読めない: {spec} ({r.stderr.strip()[:160]})", file=sys.stderr)
            raise SystemExit(2)
        return r.stdout

    # branch / tag も先に commit へ確定し、一覧と本文を同じ tree から読む。
    commit = git("rev-parse", "--verify", "--end-of-options", f"{spec}^{{commit}}").strip()
    paths = [p for p in git("ls-tree", "-r", "--name-only", "-z", commit, "--", "LICENSES/").split("\0")
             if re.fullmatch(r"LICENSES/ACD-\d+\.\d+-DRAFT\.txt", p)]
    drafts = {}
    for path in paths:
        body = git("show", f"{commit}:{path}")
        if "HAS BEEN FROZEN" not in body.split("\n", 1)[0]:
            drafts[path] = body
    if len(drafts) != 1:
        print(f"読めない: {spec} の作業中の草案が 1 つに定まらない: {sorted(drafts)}。"
              "版を指定する場合は <rev>:<path> を使う", file=sys.stderr)
        raise SystemExit(2)
    return next(iter(drafts.values()))


def load(spec: str | None) -> str:
    """spec の本文。path・<rev>・<rev>:<path> のどれか。読めなければ終了コード 2 (空の本文を「全部動いた」と読まない)。"""
    if spec is None:
        return working_draft().read_text(encoding="utf-8")
    if Path(spec).exists():
        return Path(spec).read_text(encoding="utf-8")
    if ":" not in spec:
        return revision_draft(spec)
    r = subprocess.run(["git", "show", spec], cwd=ROOT, text=True, capture_output=True)
    if r.returncode != 0:
        print(f"読めない: {spec} ({r.stderr.strip()[:120]})", file=sys.stderr)
        sys.exit(2)
    return r.stdout


def clauses(text: str) -> dict[str, str]:
    """番号から条文を引く。重複があれば前の条を上書きせず入力エラーとする。"""
    """本文終端より後の番号付き例示を条へ混ぜない。"""
    body = text.split("\n" + RULE + "\n", 1)[-1]
    body = re.split(r"^END OF TERMS[ \t]*\r?$", body, maxsplit=1, flags=re.M)[0]
    if re.search(r"^  \d+\.\d+[ \t]*\n(?:[ \t]*\n)*(?=  \d+\.\d+\s|\d+\. |END OF TERMS|\Z)", body, re.M):
        print("Empty clause in comparison input", file=sys.stderr)
        sys.exit(2)
    numbers = re.findall(r"^  (\d+\.\d+)(?=\s|$)", body, re.M)
    if len(numbers) != len(set(numbers)):
        print("Duplicate clause number; cannot compare revisions", file=sys.stderr)
        sys.exit(2)
    body = re.split(r"^END OF TERMS[ \t]*$", body, maxsplit=1, flags=re.M)[0]
    pairs = re.findall(r"(?ms)^  (\d+\.\d+)(?:[^\S\n]+|$)(.*?)"
                       r"(?=^  \d+\.\d+(?:[^\S\n]|$)|^\d+\. [A-Z]|^END OF TERMS|\Z)", body)
    keys = [key for key, _text in pairs]
    duplicates = sorted({key for key in keys if keys.count(key) > 1})
    empty = [key for key, value in pairs if not value.strip()]
    if duplicates or empty:
        print(f"条を一意に読めない (重複番号: {duplicates} / 空の条: {empty})", file=sys.stderr)
        sys.exit(2)
    out = {key: " ".join(value.split()) for key, value in pairs}
    if not out:
        print("条を 1 つも読めない (本文の形が変わったなら直す)", file=sys.stderr)
        sys.exit(2)
    return out


def clause_input_selftest_errors() -> list[str]:
    """実 CLI へ合成本文を渡し、上書きされた条を『変化なし』としないことを対照する。"""
    import tempfile
    first = '1. TERMS\n  1.1 You may reproduce the Work.\nEND OF TERMS\n'
    duplicate = first.replace('  1.1 ', '  1.1 You must not reproduce the Work.\n  1.1 ')
    same_duplicate = first.replace('  1.1 You may reproduce the Work.\n', '  1.1 You may reproduce the Work.\n' * 2)
    empty = first.replace('  1.1 ', '  1.0\n  1.1 ')
    blank = first.replace('  1.1 ', '  1.0  \n  1.1 ')
    folded = first.replace('may reproduce', 'may\n      reproduce')
    changed = first.replace('may reproduce', 'must not reproduce')
    cases = [('same', first, first, 0), ('whitespace', first, folded, 0), ('change', first, changed, 1)]
    for name, text in (('duplicate', duplicate), ('same-duplicate', same_duplicate), ('empty', empty), ('blank', blank)):
        cases += [(name + '-before', text, first, 2), (name + '-after', first, text, 2)]
    errors = []
    with tempfile.TemporaryDirectory(prefix='acd-clause-input-') as directory:
        before, after = Path(directory) / 'before.txt', Path(directory) / 'after.txt'
        for name, a, b, expected in cases:
            before.write_text(a, encoding='utf-8')
            after.write_text(b, encoding='utf-8')
            result = subprocess.run([sys.executable, str(Path(__file__).resolve()), str(before), str(after)],
                                    capture_output=True, text=True, timeout=10)
            good = result.returncode == expected
            if expected == 2:
                good = good and not result.stdout.strip() and bool(result.stderr.strip()) and 'Traceback' not in result.stderr
            elif expected == 0:
                good = good and '動いた条 0:' in result.stdout and '新しい条 0:' in result.stdout and '消えた条 0:' in result.stdout
            else:
                good = good and '動いた条 1: §1.1' in result.stdout
            if not good:
                errors.append(f'{name}: rc={result.returncode}, output={(result.stderr or result.stdout)[:160]!r}')
    return errors


def clause_boundary_errors() -> list[str]:
    """後書きへの本文の置換や、例示による条の追加を検出する。"""
    import contextlib
    import io
    good = "  1.1  Grant the right.\nEND OF TERMS\n"
    cases = [
        (good, {"1.1": "Grant the right."}),
        ("  1.1  Old sample.\n" + RULE + "\n" + good, {"1.1": "Grant the right."}),
        (good + "  1.1  Appendix sample.\n", {"1.1": "Grant the right."}),
        (good + "  9.9  Appendix sample.\n", {"1.1": "Grant the right."}),
        ("  1.1  The phrase END OF TERMS is quoted.\nEND OF TERMS\n", {"1.1": "The phrase END OF TERMS is quoted."}),
        ("  1.1  Grant the\n    right.\n  1.2  No fee.\nEND OF TERMS\n", {"1.1": "Grant the right.", "1.2": "No fee."}),
    ]
    bad = []
    for i, (text, expected) in enumerate(cases, 1):
        try:
            with contextlib.redirect_stderr(io.StringIO()):
                got = clauses(text)
        except SystemExit as exc:
            got = None if exc.code == 2 else ("exit", exc.code)
        if got != expected:
            bad.append(f"case {i}: {got!r} != {expected!r}")
    return bad


def moved(a: dict[str, str], b: dict[str, str]) -> tuple[list[str], list[str], list[str]]:
    key = lambda x: tuple(map(int, x.split(".")))
    return (sorted((k for k in a if k in b and a[k] != b[k]), key=key),
            sorted((k for k in b if k not in a), key=key), sorted((k for k in a if k not in b), key=key))


def body_sha(text: str) -> str:
    """区切り線の後の本文の sha256 (空白を畳む —— 折り返しの直しは候補を替えない)。"""
    return hashlib.sha256(" ".join(text.replace("\r\n", "\n").split("\n" + RULE + "\n", 1)[-1].split()).encode()).hexdigest()


def effect_diff_stamp(text: str) -> re.Match | None:
    """効果差の印を一意に読む。不完全な印を捨てて別の正常な印で代用しない。

    >>> digest = 'a' * 64
    >>> stamp = (f'<!-- EFFECT-DIFF: base=ACD-9.8 commit=abcdef0 body-sha256={digest} '
    ...          f'readers=2 read-sha256={digest} reapplied=none high=0 unsorted=0 -->')
    >>> effect_diff_stamp(stamp)['readers']
    '2'
    >>> effect_diff_stamp('Synthetic note.\\n' + stamp + '\\n')['base']
    '9.8'
    >>> effect_diff_stamp('No recorded reading.') is None
    True
    >>> effect_diff_stamp('<!-- EFFECT-DIFF-NOTE: explanation -->\\n' + stamp)['high']
    '0'
    >>> effect_diff_stamp(stamp + '\\n' + stamp)
    Traceback (most recent call last):
    ...
    ValueError: EFFECT-DIFF の印は完全な1個でなければならない (印2個・完全な印2個)
    >>> effect_diff_stamp(stamp + '\\n' + stamp.replace('unsorted=0', 'unsorted=1'))
    Traceback (most recent call last):
    ...
    ValueError: EFFECT-DIFF の印は完全な1個でなければならない (印2個・完全な印2個)
    >>> effect_diff_stamp(stamp + '\\n<!-- EFFECT-DIFF: pending -->')
    Traceback (most recent call last):
    ...
    ValueError: EFFECT-DIFF の印は完全な1個でなければならない (印2個・完全な印1個)
    >>> effect_diff_stamp('<!-- EFFECT-DIFF: pending -->\\n' + stamp)
    Traceback (most recent call last):
    ...
    ValueError: EFFECT-DIFF の印は完全な1個でなければならない (印2個・完全な印1個)
    >>> effect_diff_stamp(stamp + '\\n<!-- EFFECT-DIFF pending -->')
    Traceback (most recent call last):
    ...
    ValueError: EFFECT-DIFF の印は完全な1個でなければならない (印2個・完全な印1個)
    >>> effect_diff_stamp(stamp + '\\n<!--EFFECT-DIFF: unclosed')
    Traceback (most recent call last):
    ...
    ValueError: EFFECT-DIFF の印は完全な1個でなければならない (印2個・完全な印1個)
    >>> effect_diff_stamp(stamp.replace('readers=2', 'readers=two'))
    Traceback (most recent call last):
    ...
    ValueError: EFFECT-DIFF の印は完全な1個でなければならない (印1個・完全な印0個)
    >>> effect_diff_stamp(stamp + '\\n<!-- EFFECT-DIFF')
    Traceback (most recent call last):
    ...
    ValueError: EFFECT-DIFF の印は完全な1個でなければならない (印2個・完全な印1個)
    >>> effect_diff_stamp(stamp + '\\n<!-- EFFECT-DIFF>')
    Traceback (most recent call last):
    ...
    ValueError: EFFECT-DIFF の印は完全な1個でなければならない (印2個・完全な印1個)
    >>> effect_diff_stamp(stamp + '\\n<!-- EFFECT-DIFF; pending -->')
    Traceback (most recent call last):
    ...
    ValueError: EFFECT-DIFF の印は完全な1個でなければならない (印2個・完全な印1個)
    >>> effect_diff_stamp('<!-- EFFECT-DIFF2: other -->\\n' + stamp)['high']
    '0'
    >>> effect_diff_stamp('<!-- EFFECT-DIFF_notes: other -->\\n' + stamp)['high']
    '0'
    >>> effect_diff_stamp('<!-- EFFECT-DIFF')
    Traceback (most recent call last):
    ...
    ValueError: EFFECT-DIFF の印は完全な1個でなければならない (印1個・完全な印0個)
    """
    marks = re.findall(r"<!--\s*EFFECT-DIFF(?![A-Za-z0-9_-])", text)
    complete = list(STAMP.finditer(text))
    if not marks and not complete:
        return None
    if len(marks) != 1 or len(complete) != 1:
        raise ValueError(f"EFFECT-DIFF の印は完全な1個でなければならない (印{len(marks)}個・完全な印{len(complete)}個)")
    return complete[0]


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
    try:
        m = effect_diff_stamp(p.read_text(encoding="utf-8"))
    except ValueError as exc:
        return [f"{p.name}: {exc}"]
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
    result = gate_result(v)
    if hp := high_problem(int(m["high"]), result):
        out.append(f"{p.name}: {hp}")
    if int(m["unsorted"]):
        out.append(f"{p.name} に仕分けの無い差が {m['unsorted']} 件ある")
    def movement_guidance(n: int) -> str:
        # 旧い印の再読基準は、最後の門を置いた版の「1 回だけ」を覆す許可にならない。
        if (ROOT / "LICENSES" / f"ACD-{v}-GATE.md").exists():
            if result and result["date"]:
                return "門の結果が在る。読後に変えた本文はこの門で確定できず、読み直しや印の更新では続行できない"
            return "現行 GATE の固定期間と合議の条件を確認する。この診断は読み直しや印の更新を許可しない"
        return "10 条を超えるので、読み手に読み直させる" if n > 10 else "動いた条だけを当て直し、印を書き直す"

    # 読んだ固定と候補の差を検出する。最後の門が無い版だけ、旧い印の当て直し・再読を案内する。
    redo = [] if m["re"] == "none" else [x for x in m["re"].split(",") if x]
    if m["read"] != m["body"] and not redo:
        out.append(f"{p.name}: 読んだ固定と候補の本文が違うのに、当て直した条 (reapplied) が無い")
    if len(redo) > 10:
        out.append(f"{p.name}: 読んだ後に {len(redo)} 条が動いた。{movement_guidance(len(redo))}")
    bad_re = [x for x in redo if x not in clauses(draft)]
    if bad_re:
        out.append(f"{p.name}: reapplied の条 {bad_re} が候補に無い")
    if m["body"] != body_sha(draft):
        a, b = clauses(recorded), clauses(draft)
        ch, new, gone = moved(a, b)
        n = len(ch) + len(new) + len(gone)
        out.append(f"{p.name} の後に候補が動いた: 条 {n} 個 ({' '.join('§' + k for k in ch + new + gone) or '条の外 (見出し・題名)'})。"
                   + movement_guidance(n))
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


def revision_in_row(line: str) -> str | None:
    """独立した本文セルだけを読む。根拠中の「以前の本文 HASH」は判定時点ではない。"""
    cells, start = [], 0
    for separator in re.finditer(r"(\\*)\|", line):
        if len(separator[1]) % 2:  # escaped pipe はセルを分けない
            continue
        cells.append(line[start:separator.end() - 1])
        start = separator.end()
    cells.append(line[start:])
    fields = [cell.strip() for cell in cells[1:]
              if re.match(r"本文(?:[ \t]|$)", cell.strip())]
    if not fields:
        return None
    if len(fields) != 1:
        raise ValueError("判定した本文のセルが複数ある")
    match = REV_IN_ROW.fullmatch(fields[0])
    if match is None:
        raise ValueError("本文セルの完全な commit hash を読めない (7〜40桁の小文字hex・backtickは対で囲む)")
    return match["revision"]


def ledger(path: Path) -> int:
    now, cache, stale, invalid, unread, rows = clauses(load(None)), {}, [], [], 0, 0
    ref = re.compile(r"§(\d+\.\d+)(?:\([a-z]\))?(?![\dA-Za-z_(]|\.\d)")
    for i, line in enumerate(path.read_text(encoding="utf-8").split("\n"), 1):
        if not re.match(r"- §\d+\.\d+", line):
            continue
        rows += 1
        head = line.split("|", 1)[0]
        matches = list(ref.finditer(head))
        if {m.start() for m in re.finditer("§", head)} != {m.start() for m in matches}:
            invalid.append((i, "条番号の一部だけを読んだ、または条番号を読めない"))
            continue
        try:
            rev = revision_in_row(line)
        except ValueError as error:
            invalid.append((i, str(error)))
            continue
        if not rev:
            unread += 1
            continue
        if rev not in cache:
            cache[rev] = clauses(load(rev))
        before = cache[rev]
        # 明示した端点は存在確認のため残す。範囲は両時点の実在する中間の条を含める。
        possible = set(re.findall(r"\d+\.\d+", head)) | set(before) | set(now)
        normalized = head.replace("§", "Section ").replace("・", ", ").replace("、", ", ")
        normalized = normalized.replace("〜", " to ").replace("～", " to ")
        token = r"\d[\dA-Za-z_.()]*"
        groups = re.finditer(r"\bSections?\s+(" + token + r"(?:\s*(?:,\s*(?:and|or)?|and|or|to|through|[–—-])"
                             r"\s*(?:Sections?\s+)?" + token + r")*)", normalized)
        candidates = [x.rstrip('.') for group in groups for x in re.findall(token, group[1])]
        if any(not re.fullmatch(r"\d+\.\d+(?:\([a-z]\))?", x) for x in candidates):
            invalid.append((i, "列・範囲に完全な条番号でない参照がある"))
            continue
        ranges = re.finditer(r"(\d+\.\d+)(?:\([a-z]\))?\s*(?:to|through|[–—-])\s*"
                             r"(?:Sections?\s+)?(\d+\.\d+)(?![\dA-Za-z]|\.\d)", normalized)
        if any(tuple(map(int, m[1].split('.'))) > tuple(map(int, m[2].split('.'))) for m in ranges):
            invalid.append((i, "条番号の範囲の始点が終点より後にある"))
            continue
        for k in sorted(referenced_clauses(normalized, possible)):
            if k not in before and k not in now:
                invalid.append((i, f"§{k} は判定時・現在のどちらの本文にも無い"))
            elif before.get(k) != now.get(k):
                stale.append((i, k, rev))
    print(f"{path.name}: 行 {rows}・判定した本文を名乗らない行 {unread}・当て直しの要る (行, 条) {len(stale)}・照合不能 {len(invalid)}")
    for i, k, r in stale:
        print(f"  {path.name}:{i} §{k} —— 本文 {r} の後に動いた")
    for i, problem in invalid:
        print(f"  {path.name}:{i} —— 照合不能: {problem}")
    if not rows:
        print(f"{path.name}: no clause review rows found", file=sys.stderr)
        return 2
    return 2 if invalid else 1 if stale else 0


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


def command_arguments(argv: list[str]) -> argparse.Namespace:
    """動作と入力を全部確かめてから、読取り又は固定の書込みへ進む。"""
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--pin", action="store_true", help="作業中の草案の固定の印を書き直す")
    mode.add_argument("--effect-diff", action="store_true", help="効果の差の記録を確認する")
    mode.add_argument("--ledger", metavar="FILE", help="判定の台帳を確認する")
    parser.add_argument("--refs", action="store_true", help="通常の比較で、動いた条を参照する条も出す")
    parser.add_argument("inputs", nargs="*", metavar="BEFORE_OR_AFTER")
    options = parser.parse_intermixed_args(argv)
    if options.pin or options.effect_diff or options.ledger is not None:
        if options.inputs or options.refs:
            parser.error("--pin / --effect-diff / --ledger は通常の比較の入力や --refs と併用できない")
    elif len(options.inputs) not in (1, 2):
        parser.error("通常の比較は BEFORE と、必要なら AFTER の2本までを指定する")
    return options


def main(argv: list[str]) -> int:
    if argv == ["--self-test"]:
        errors = clause_input_selftest_errors()
        print("\n".join(errors) if errors else "self-test: 11 passed (clause identity and nonempty bodies)")
        return 1 if errors else 0
    options = command_arguments(argv)
    if options.pin:
        if len(argv) != 1:
            print("--pin takes no other arguments", file=sys.stderr)
            return 2
        from _lib_gate_pin import repin
        print(repin())
        return 0
    if options.effect_diff:
        d = working_draft()
        v = re.match(r"ACD-(\d+\.\d+)-DRAFT", d.name).group(1)
        prev = max((re.match(r"ACD-(\d+\.\d+)\.txt$", p.name).group(1) for p in (ROOT / "LICENSES").glob("ACD-*.txt")
                    if re.match(r"ACD-\d+\.\d+\.txt$", p.name)), key=lambda x: tuple(map(int, x.split("."))))
        bad = effect_diff_gate(v, prev, d.read_text(encoding="utf-8"))
        print(f"候補 {d.name} の body-sha256 {body_sha(d.read_text(encoding='utf-8'))}")
        print("\n".join(f"  - {x}" for x in bad) if bad else "OK: 効果の差の読みは、いまの候補についてのもので、仕分けの無い差は 0")
        return 1 if bad else 0
    if options.ledger is not None:
        return ledger(Path(options.ledger))
    args = options.inputs
    if len(args) not in (1, 2) or any(a.startswith('--') and a != '--refs' for a in argv):
        print("Expected BEFORE [AFTER] [--refs]", file=sys.stderr)
        return 2
    a, b = clauses(load(args[0])), clauses(load(args[1] if len(args) > 1 else None))
    ch, new, gone = moved(a, b)
    print(f"動いた条 {len(ch)}: {' '.join('§' + k for k in ch) or 'なし'}")
    print(f"新しい条 {len(new)}: {' '.join('§' + k for k in new) or 'なし'}")
    print(f"消えた条 {len(gone)}: {' '.join('§' + k for k in gone) or 'なし'}")
    if options.refs:
        changed = set(ch + new + gone)
        dependencies = {c: referenced_clauses(body, set(a) | set(b)) for c, body in b.items() if c not in changed}
        refs = {k: sorted(c for c, targets in dependencies.items() if k in targets) for k in ch + new + gone}
        for k, v in refs.items():
            if v:
                print(f"  §{k} を参照する条 (本文は動いていない): {' '.join('§' + x for x in v)}")
    return 1 if ch or new or gone else 0


def command_selftest() -> tuple[int, list[str]]:
    """実CLIと固定の書き手を合成9.8/9.9の一時repoで試す。実在の読みや門は操作しない。"""
    import shutil
    import tempfile
    from _lib_load_imports import load_time_closure
    repo = Path(__file__).resolve().parents[2]
    cases = [
        ("pin", ["--pin"], 0, True),
        ("repin", ["--pin"], 0, True),
        ("repin dry-run", ["--pin", "--dry-run"], 2, False),
        ("pin dry-run", ["--pin", "--dry-run"], 2, False),
        ("pin effect", ["--pin", "--effect-diff"], 2, False),
        ("effect pin", ["--effect-diff", "--pin"], 2, False),
        ("pin source", ["--pin", "before.txt"], 2, False),
        ("pin refs", ["--pin", "--refs"], 2, False),
        ("pin ledger", ["--pin", "--ledger", "ledger.md"], 2, False),
        ("pin typo", ["--pin", "--chek"], 2, False),
        ("effect source", ["--effect-diff", "before.txt"], 2, False),
        ("ledger extra", ["--ledger", "ledger.md", "before.txt"], 2, False),
        ("comparison extra", ["before.txt", "after.txt", "another.txt"], 2, False),
        ("comparison unknown", ["before.txt", "after.txt", "--ref"], 2, False),
        ("compare same", ["after.txt", "after.txt"], 0, False),
        ("compare changed", ["before.txt", "after.txt"], 1, False),
        ("compare current", ["before.txt"], 1, False),
        ("compare refs", ["before.txt", "after.txt", "--refs"], 1, False),
        ("compare refs first", ["--refs", "before.txt", "after.txt"], 1, False),
        ("compare refs middle", ["before.txt", "--refs", "after.txt"], 1, False),
        ("ledger", ["--ledger", "ledger.md"], 0, False),
        ("effect", ["--effect-diff"], 1, False),
        ("help", ["--help"], 0, False),
        ("pin help", ["--pin", "--help"], 0, False),
        ("missing ledger", ["--ledger"], 2, False),
        ("empty", [], 2, False),
    ]
    rows = []
    for label, argv, expected_code, writes_gate in cases:
        with tempfile.TemporaryDirectory(prefix="acd-moved-command-") as td:
            root = Path(td)
            scripts, lic = root / ".github/scripts", root / "LICENSES"
            scripts.mkdir(parents=True)
            lic.mkdir()
            # 関数の中で import する lib は名で挙げ、それらが読み込みの時に import する lib は閉包で足す (2026-12-22・PR 11226 の型)
            named = ("moved_clauses.py", "_lib_gate_pin.py", "_lib_draft_counts.py", "_lib_errata_closure.py", "_lib_clause_map.py")
            for name in sorted(set(named) | load_time_closure(named, repo / ".github/scripts")):
                shutil.copy2(repo / ".github/scripts" / name, scripts / name)
            # No real draft, reading, pin or result is copied into this repository.
            prefix = "Synthetic CLI fixture\n" + "-" * 80 + "\n1. TERMS\n"
            before = prefix + "  1.1 You may publish.\n  1.2 See Section 1.1.\nEND OF TERMS\n"
            after = before.replace("may publish", "may copy")
            for name, body in (("before.txt", before), ("after.txt", after), ("another.txt", before)):
                (root / name).write_text(body, encoding="utf-8")
            (lic / "ACD-9.9-DRAFT.txt").write_text(after, encoding="utf-8")
            (lic / "ACD-9.8.txt").write_text(before, encoding="utf-8")
            (lic / "CHANGES-ACD-9.9.txt").write_text("Synthetic changes.\n", encoding="utf-8")
            gate = lic / "ACD-9.9-GATE.md"
            gate.write_text("<!-- GATE-TEXT -->\nSynthetic rule.\n<!-- /GATE-TEXT -->\n"
                            "<!-- GATE-PROMPT -->\nSynthetic instruction.\n<!-- /GATE-PROMPT -->\n"
                            "<!-- GATE-PIN: pending -->\n<!-- GATE-RESULT: none -->\n", encoding="utf-8")
            if label.startswith("repin"):
                old_pin = "<!-- GATE-PIN: version=9.9 since=2000-01-01 days=7 " + " ".join(
                    key + "-sha256=" + "0" * 64 for key in ("body", "changes", "text", "prompt")) + " -->"
                gate.write_text(gate.read_text(encoding="utf-8").replace("<!-- GATE-PIN: pending -->", old_pin), encoding="utf-8")
            subprocess.run(["git", "init", "-q"], cwd=root, check=True, capture_output=True)
            subprocess.run(["git", "add", "LICENSES"], cwd=root, check=True, capture_output=True)
            subprocess.run(["git", "-c", "user.name=Synthetic fixture", "-c", "user.email=fixture@example.invalid",
                            "-c", "commit.gpgsign=false", "commit", "-qm", "Synthetic input"],
                           cwd=root, check=True, capture_output=True)
            commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
            (root / "ledger.md").write_text(f"- §1.1 | synthetic | 本文 {commit}\n", encoding="utf-8")
            watched = [*lic.glob("*"), *root.glob("*.txt"), root / "ledger.md"]
            original = {p: p.read_bytes() for p in watched}
            cp = subprocess.run([sys.executable, str(scripts / "moved_clauses.py"), *argv], cwd=root,
                                capture_output=True, text=True)
            changed = [p.relative_to(root).as_posix() for p in watched if p.read_bytes() != original[p]]
            wanted_changes = ["LICENSES/ACD-9.9-GATE.md"] if writes_gate else []
            output_ok = True
            if label in ("compare changed", "compare current") or label.startswith("compare refs"):
                output_ok = "動いた条 1: §1.1" in cp.stdout
            if label.startswith("compare refs"):
                output_ok = output_ok and "§1.1 を参照する条" in cp.stdout and "§1.2" in cp.stdout
            if label == "effect":
                output_ok = "ACD-9.9-EFFECT-DIFF.md が無い" in cp.stdout
            if label == "ledger":
                output_ok = "当て直しの要る (行, 条) 0" in cp.stdout
            ok = cp.returncode == expected_code and changed == wanted_changes and output_ok
            rows.append({"label": label, "argv": argv, "passed": ok, "returncode": cp.returncode,
                         "changed": changed, "stdout": cp.stdout, "stderr": cp.stderr})
    return len(rows), [row["label"] for row in rows if not row["passed"]]


if __name__ == "__main__":
    if sys.argv[1:] == ["--command-self-test"]:
        count, bad = command_selftest()
        print(f"command-self-test: {count - len(bad)}/{count} passed" + (f" {bad}" if bad else ""))
        sys.exit(1 if bad else 0)
    if sys.argv[1:] == ["--effect-stamp-self-test"]:
        import doctest
        result = doctest.testmod()
        print(f"effect-stamp self-test: {result.attempted - result.failed} passed / {result.attempted}")
        sys.exit(bool(result.failed))
    sys.exit(main(sys.argv[1:]))
