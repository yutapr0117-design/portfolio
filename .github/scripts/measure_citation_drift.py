#!/usr/bin/env python3
"""measure_citation_drift.py — 提出側の文書が引く条の、版をまたいだ本文の変更を測る。

**なぜ在るか。** Check 472 は「引いた条が提出対象の版に**存在するか**」を見る。
**存在するのに意味が違う場合を、それは捕まえられない。**
2026-09-19 の実測: 提出側 4 面が引く 1.0 の条 59 件のうち、**3 件が 1.2 に存在せず（472 が捕捉）**、
**18 件は番号が在るのに本文が変わっており、うち 7 件は一致度 0.15 未満**
（= **別の条になっている**）。とくに **§1 の定義は E13 の並べ替えで番号が入れ替わっており、
`§1.4`（"You" のつもり）は 1.2 では *Dedicator* を指す。**

**Check にしない理由**: 「意味が変わった」の閾値は判断であり、**正当な改訂（E4 で §6.4 の文言を
直した等）まで RED にする。** 道具として手で回し、**出た一覧を人が当たる。**
`measure_list_verbosity.py` / `measure_clause_clarity.py` と同じ位置づけ。

使い方:
    python3 .github/scripts/measure_citation_drift.py            # 1.0 → 現行草案
    python3 .github/scripts/measure_citation_drift.py 1.4        # 比較元 1.4 → 現行草案
    python3 .github/scripts/measure_citation_drift.py 1.0 1.1    # 版を指定

条を引く行の一覧は `prepare_version_freeze.py --report` が `cited_lines()` を使って出す。
"""
from __future__ import annotations

import collections
import pathlib
import re
import sys

from measure_quote_drift import FACES, comparison_versions, names_version
from measure_section4c import internal_references
from moved_clauses import clauses as split_clauses
from _lib_clause_similarity import clause_similarity

ROOT = pathlib.Path(__file__).resolve().parents[2]
# 走査先と既定の版は導出する (measure_quote_drift.py と同じ外向きの定義)。4 面の決め打ちと既定「1.0 → 1.2」の
# 間は、想定問答と申請日の 1 枚が引く条を見ず、引数なしだと 2 版前の草案と比べていた (2026-11-04)。


CITE = re.compile(r"§\s?(\d{1,2}(?:\.\d{1,2})?)(?![\dA-Za-z]|\.\d)|Sections?\s+(\d{1,2}(?:\.\d{1,2})?)(?![\dA-Za-z]|\.\d)", re.I)  # 表示文脈の先頭位置。列の番号は cited_numbers で読む。
OTHER_CLAUSE = 0.15  # これ未満の一致度は、番号が同じでも別の条として扱う
# 申請の日に全部読む面。審査者と採用者が最初に読む。残りの外向きの面は、前の版と名指していない行だけ読む。
FIRST_READ = re.compile(r"(submission[^/]*|REVIEWERS[^/]*|objection-map|SUBMISSION-MATERIALS[^/]*|READY-TO-SUBMIT|QUESTION-INDEX|ADOPTING)\.md$")  # 分冊 (SUBMISSION-MATERIALS-*.md) も入口 (2026-11-29)


def cited_numbers(text: str, known_clauses: set[str] | None = None) -> set[str]:
    """長いドシエ節番号の先頭を ACD の条番号として返さない。

    >>> cited_numbers("review-readings §1.104 and §1.102")
    set()
    >>> cited_numbers("§1.10 defines Reservation.")
    {'1.10'}
    >>> cited_numbers("section 6.4 applies; §1.10a and §1.10.3 do not.")
    {'6.4'}
    >>> cited_numbers("§5.2(a) applies.")
    {'5.2'}
    >>> cited_numbers("See §1.10.")
    {'1.10'}
    >>> cited_numbers("See Section 6.4.")
    {'6.4'}
    >>> cited_numbers("EPTL §11-3.1 and §11-3.2(a)(1) govern the estate.")
    set()
    """
    numbers, unmeasured = internal_references(text, known_clauses)
    if unmeasured:
        raise ValueError(f"条の参照の範囲を展開できない (未測定): {unmeasured}")
    # 長いドシエ節は ACD の条番号へ切り詰めず、そのまま除く (main の境界検査を保持)。
    return {n for n in numbers if re.fullmatch(r"\d{1,2}\.\d{1,2}", n)}


def _path(ver: str) -> pathlib.Path:
    p = ROOT / "LICENSES" / f"ACD-{ver}.txt"
    return p if p.exists() else ROOT / "LICENSES" / f"ACD-{ver}-DRAFT.txt"


def clauses(ver: str) -> dict[str, str]:
    """条本文だけを比較する。次章の見出し・条番号・END OF TERMS を含めない。

    1.3 → 1.4 は §11 の見出しだけが変わり、直前の §10.5 の本文は同じ。

    >>> clauses("1.3")["10.5"] == clauses("1.4")["10.5"]
    True
    >>> "11. TRADEMARKS" in clauses("1.4")["10.5"]
    False
    >>> "END OF TERMS" in clauses("1.4")["16.6"]
    False
    """
    return split_clauses(_path(ver).read_text(encoding="utf-8"))


def defined_term(body: str) -> str | None:
    m = re.search(r'"([^"]+)"\s+means', body)
    return m.group(1) if m else None


def _order(n: str) -> tuple[int, int]:
    return int(n.split(".")[0]), int(n.split(".")[1])


def moved(a_ver: str, b_ver: str) -> dict[str, str]:
    """a の条のうち、b で別の条になったものと、b に無いものを返す。"""
    a, b = clauses(a_ver), clauses(b_ver)
    kinds = {n: "無い条" for n in a if n not in b}
    kinds.update({n: "別の条" for n in a if n in b
                  and clause_similarity(a[n], b[n]) < OTHER_CLAUSE})
    return kinds


REWRITTEN = 0.5  # これ未満で OTHER_CLAUSE 以上は「同じ番号のまま大きく書き直した条」(2026-11-23・d7 の依頼)


def rewritten(a_ver: str, b_ver: str) -> dict[str, float]:
    """a の条のうち、b で同じ番号のまま大きく書き直された条 (語の並びの比が OTHER_CLAUSE 以上 REWRITTEN 未満) と比。

    番号が合うので Check 472 系は拾わない。1.0 → 1.4 では §2.2・§2.6・§2.8・§2.9・§5.3・§8.4・§14.2 など (d7 の対応表の (3))。
    1.4 の逐条の §12.1 の行に 1.0 の §12.2 の形 (発動条件つき) が残っていた (5e が直した)。外向きの面がこれらの条を版の名なしに
    述べる行は、切り替えの日に 1 度、新しい版の文で読み直す。
    """
    a, b = clauses(a_ver), clauses(b_ver)
    out = {}
    for n in a:
        if n in b:
            r = clause_similarity(a[n], b[n])
            if OTHER_CLAUSE <= r < REWRITTEN:
                out[n] = round(r, 2)
    return out


def rewritten_lines(a_ver: str, b_ver: str) -> tuple[dict[str, float], list[tuple[str, int, list[str], str]]]:
    """`rewritten` の番号を、版の名 (ACD-a / a の / in a) なしに引く外向きの面の行。"""
    kinds = rewritten(a_ver, b_ver)
    rows = []
    for f in FACES:
        for i, line in enumerate((ROOT / "LICENSES" / f).read_text(encoding="utf-8").split("\n"), 1):
            hit = cited_numbers(line, set(kinds)) & set(kinds)
            if hit and not names_version(line, a_ver, b_ver):
                rows.append((f, i, sorted(hit, key=_order), line))
    return kinds, rows


def cited_lines(a_ver: str, b_ver: str) -> tuple[dict[str, str], list[tuple[str, int, list[str], str]]]:
    """`moved` の番号を引く行を、外向きの面ごとに (面, 行番号, 番号, 本文) で返す。"""
    kinds = moved(a_ver, b_ver)
    rows = []
    for f in FACES:
        for i, line in enumerate((ROOT / "LICENSES" / f).read_text(encoding="utf-8").split("\n"), 1):
            hit = cited_numbers(line, set(kinds)) & set(kinds)
            if hit:
                rows.append((f, i, sorted(hit, key=_order), line))
    return kinds, rows


def main() -> int:
    if sys.argv[1:] == ["--self-test"]:
        import doctest
        result = doctest.testmod()
        print(f"self-test: {result.attempted - result.failed} passed")
        return 1 if result.failed else 0
    try:
        a_ver, b_ver = comparison_versions(sys.argv[1:])
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    a, b = clauses(a_ver), clauses(b_ver)
    cited: dict[str, set[str]] = collections.defaultdict(set)
    for f in FACES:
        t = (ROOT / "LICENSES" / f).read_text(encoding="utf-8")
        try:
            nums = cited_numbers(t, set(a))
        except ValueError as exc:
            # どの冊のどの行かを出す (2026-12-02・統合の観測: file が分からず探すのに 3 手かかった)
            where = []
            for i, line in enumerate(t.split("\n"), 1):
                try:
                    cited_numbers(line, set(a))
                except ValueError:
                    where.append(f"{f}:{i}")
            print(f"ERROR: {exc} —— {', '.join(where) or f}", file=sys.stderr)
            return 2
        for n in nums:
            if n in a:
                cited[n].add(f)

    gone, changed, same = [], [], []
    for n in sorted(cited, key=_order):
        if n not in b:
            gone.append(n)
            continue
        ratio = clause_similarity(a[n], b[n])
        # 一語の否定や条件の追加でも意味は変わりうる。高い一致度で変更一覧から落とさない。
        # clauses() が空白を正規化した本文の完全一致だけを「同じ」とし、一致度は再読の目安に留める。
        (same if a[n] == b[n] else changed).append((n, ratio))

    # 定義の写像は**語で**引く。番号で推測すると並べ替えの向きを間違える。
    terms_b = {defined_term(v): k for k, v in b.items() if defined_term(v)}
    remap = {n: terms_b.get(defined_term(a[n]))
             for n in a if n.startswith("1.") and defined_term(a[n])}

    print(f"外向きの {len(FACES)} 文書が引く ACD-{a_ver} の条: {len(cited)} 件")
    print(f"  🔴 ACD-{b_ver} に存在しない        : {gone or '無し'}   (Check 472 が BLOCKING で捕捉)")
    print(f"  🟡 番号は在るが本文が変わっている : {len(changed)} 件")
    for n, r in sorted(changed, key=lambda x: x[1]):
        mark = "  ← **別の条**" if r < OTHER_CLAUSE else ""
        print(f"       §{n:<5} 一致度 {r:.2f}{mark}   引用元 {sorted(cited[n])}")
    print(f"  🟢 空白正規化後の本文が同一        : {len(same)} 件")
    print("  一致度は文字列の近さであり、法的効果の同一性は判定しない。")
    print("\n定義の番号の写像 (語で照合):")
    for n in sorted(remap, key=lambda s: int(s.split(".")[1])):
        dst = remap[n] or "?"
        print(f"  {a_ver} §{n:<5} {defined_term(a[n]):<26} → {b_ver} §{dst}"
              + ("   ← 番号が動いた" if dst != n else ""))
    return 0


def classification_selftest() -> int:
    """実 CLI の集計で、短い否定・条件・句読点の変更も残し、空白だけの差を除く。"""
    import contextlib
    import io
    import tempfile
    from unittest.mock import patch
    source = clauses("1.4")["7.2"]
    cases = (
        ("同一", source, source, 0),
        ("否定の追加", source, source.replace("You may", "You may not", 1), 1),
        ("否定の除去", source.replace("You may", "You may not", 1), source, 1),
        ("条件の変更", source, source.replace("without condition", "with condition", 1), 1),
        ("句読点", source, source[:-1] + ";", 1),
        ("空白だけ", source, source.replace(" ", "  "), 0),
        ("折返しだけ", source, source.replace(" ", "\n       "), 0),
        ("大きな変更", source, "The recipient must pay a fee before copying the Work.", 1),
    )
    bad = []
    with tempfile.TemporaryDirectory() as directory:
        root = pathlib.Path(directory)
        lic = root / "LICENSES"
        lic.mkdir()
        (lic / "fixture.md").write_text("See §1.1.\n", encoding="utf-8")
        for name, before, after, expected in cases:
            for version, text in (("8.1", before), ("8.2", after)):
                (lic / f"ACD-{version}.txt").write_text(
                    f"1. DEFINITIONS\n  1.1 {text}\n\nEND OF TERMS\n", encoding="utf-8")
            output = io.StringIO()
            with (patch.dict(globals(), ROOT=root, FACES=["fixture.md"]),
                  patch.object(sys, "argv", [__file__, "8.1", "8.2"]),
                  contextlib.redirect_stdout(output)):
                result = main()
            text = output.getvalue()
            if (result != 0 or f"本文が変わっている : {expected} 件" not in text
                    or f"空白正規化後の本文が同一        : {1 - expected} 件" not in text
                    or (expected and "§1.1" not in text) or "実質同一" in text):
                bad.append(name)
    print(f"classification self-test: {len(cases) - len(bad)} passed" + (f"; failed: {bad}" if bad else ""))
    return 1 if bad else 0


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test-classification"]:
        raise SystemExit(classification_selftest())
    # --help は本処理を走らせずに docstring を出して終わる (2026-11-30・d7: 25 本の道具が --help で本処理を走らせていた —— 書き込む道具も含む)
    import sys as _sys_help
    if any(_a in ("-h", "--help") for _a in _sys_help.argv[1:]):
        print(__doc__ or 'measure_citation_drift.py (docstring なし)')
        _sys_help.exit(0)
    raise SystemExit(main())
