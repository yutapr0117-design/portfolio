#!/usr/bin/env python3
"""measure_citation_drift.py — 提出側の文書が引く条が、版をまたいで**意味を変えていないか**を測る。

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
    python3 .github/scripts/measure_citation_drift.py 1.0 1.1    # 版を指定

条を引く行の一覧は `prepare_version_freeze.py --report` が `cited_lines()` を使って出す。
"""
from __future__ import annotations

import collections
import difflib
import pathlib
import re
import sys

from measure_quote_drift import FACES, _current_draft_version
from moved_clauses import clauses as split_clauses

ROOT = pathlib.Path(__file__).resolve().parents[2]
# 走査先と既定の版は導出する (measure_quote_drift.py と同じ外向きの定義)。4 面の決め打ちと既定「1.0 → 1.2」の
# 間は、想定問答と申請日の 1 枚が引く条を見ず、引数なしだと 2 版前の草案と比べていた (2026-11-04)。


NUMBER = r"\d{1,2}\.\d{1,2}(?:\([a-z]\))?(?![\dA-Za-z_(]|\.\d)"
CITE = re.compile(r"(?:§+\s*|\b[Ss]ections?\s+)(" + NUMBER
                  + r"(?:\s*(?:,\s*(?:and|or)?|and|or|to|through|[–—/、・-])\s*(?:§+\s*|[Ss]ections?\s+)?" + NUMBER
                  + r"(?!\s*(?:草案|(?i:draft)\b)))*)")
OTHER_CLAUSE = 0.15  # これ未満の一致度は、番号が同じでも別の条として扱う
# 申請の日に全部読む面。審査者と採用者が最初に読む。残りの外向きの面は、前の版と名指していない行だけ読む。
FIRST_READ = re.compile(r"(submission[^/]*|REVIEWERS[^/]*|objection-map|SUBMISSION-MATERIALS[^/]*|READY-TO-SUBMIT|QUESTION-INDEX|ADOPTING)\.md$")  # 分冊 (SUBMISSION-MATERIALS-*.md) も入口 (2026-11-29)


def cited_numbers(text: str, known=()) -> set[str]:
    """列と範囲の条を拾う。長いドシエ節番号の先頭を ACD の条番号として返さない。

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
    >>> sorted(cited_numbers('Sections 1.1, 1.2, and 9.9.'))
    ['1.1', '1.2', '9.9']
    >>> sorted(cited_numbers('§§1.1–1.3 and Section 2.5(c).'))
    ['1.1', '1.2', '1.3', '2.5']
    >>> sorted(cited_numbers('Sections 1.2 through 2.2.', ['1.2', '1.3', '2.1', '2.2']))
    ['1.2', '1.3', '2.1', '2.2']
    >>> cited_numbers('See §5.3, 1.4 draft uses a different number.')
    {'5.3'}
    """
    out = set()
    for match in CITE.finditer(text):
        items = list(re.finditer(NUMBER, match.group(1)))
        targets = [re.sub(r"\([a-z]\)$", "", item.group()) for item in items]
        out.update(targets)
        for i, (first, last) in enumerate(zip(items, items[1:])):
            gap = match.group(1)[first.end():last.start()]
            if re.search(r"\b(?:to|through)\b|[–—-]", gap):
                lo, hi = _order(targets[i]), _order(targets[i + 1])
                if lo > hi:
                    raise ValueError(f"逆向きの条番号範囲: {first.group()} to {last.group()}")
                if lo[0] == hi[0]:
                    out.update(f"{lo[0]}.{n}" for n in range(lo[1], hi[1] + 1))
                else:
                    out.update(n for n in known if lo <= _order(n) <= hi)
    return out


def names_version(text: str, *versions: str) -> bool:
    """条番号の列を除いて版名を見る。§1.4 自体は ACD-1.4 の名乗りではない。

    >>> [names_version(t, '1.4', '1.5') for t in ('§1.4 and §5.3', 'Sections 5.3, 1.4', 'ACD-1.4: §5.3', '1.4 draft: §5.3')]
    [False, False, True, True]
    >>> names_version('See §5.3, 1.4 draft uses a different number.', '1.4', '1.5')
    True
    """
    versions_rx = '|'.join(re.escape(v) for v in versions)
    return bool(re.search(rf"(?<![\w.§])(?:ACD-)?(?:{versions_rx})(?![\dA-Za-z_]|\.\d)", CITE.sub(' ', text)))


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
                  and difflib.SequenceMatcher(None, a[n], b[n]).ratio() < OTHER_CLAUSE})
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
            r = difflib.SequenceMatcher(None, a[n], b[n]).ratio()
            if OTHER_CLAUSE <= r < REWRITTEN:
                out[n] = round(r, 2)
    return out


def rewritten_lines(a_ver: str, b_ver: str) -> tuple[dict[str, float], list[tuple[str, int, list[str], str]]]:
    """`rewritten` の番号を、版の名 (ACD-a / a の / in a) なしに引く外向きの面の行。"""
    kinds = rewritten(a_ver, b_ver)
    rows = []
    for f in FACES:
        for i, line in enumerate((ROOT / "LICENSES" / f).read_text(encoding="utf-8").split("\n"), 1):
            hit = cited_numbers(line, kinds) & set(kinds)
            if hit and not names_version(line, a_ver, b_ver):
                rows.append((f, i, sorted(hit, key=_order), line))
    return kinds, rows


def cited_lines(a_ver: str, b_ver: str) -> tuple[dict[str, str], list[tuple[str, int, list[str], str]]]:
    """`moved` の番号を引く行を、外向きの面ごとに (面, 行番号, 番号, 本文) で返す。"""
    kinds = moved(a_ver, b_ver)
    rows = []
    for f in FACES:
        for i, line in enumerate((ROOT / "LICENSES" / f).read_text(encoding="utf-8").split("\n"), 1):
            hit = cited_numbers(line, kinds) & set(kinds)
            if hit:
                rows.append((f, i, sorted(hit, key=_order), line))
    return kinds, rows


def main() -> int:
    a_ver, b_ver = (sys.argv[1], sys.argv[2]) if len(sys.argv) > 2 else ("1.0", _current_draft_version())
    a, b = clauses(a_ver), clauses(b_ver)
    cited: dict[str, set[str]] = collections.defaultdict(set)
    for f in FACES:
        t = (ROOT / "LICENSES" / f).read_text(encoding="utf-8")
        for n in cited_numbers(t, a):
            if n in a:
                cited[n].add(f)

    gone, changed, same = [], [], []
    for n in sorted(cited, key=_order):
        if n not in b:
            gone.append(n)
            continue
        ratio = difflib.SequenceMatcher(None, a[n], b[n]).ratio()
        (same if ratio > 0.97 else changed).append((n, ratio))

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
    print(f"  🟢 実質同一                        : {len(same)} 件")
    print("\n定義の番号の写像 (語で照合):")
    for n in sorted(remap, key=lambda s: int(s.split(".")[1])):
        dst = remap[n] or "?"
        print(f"  {a_ver} §{n:<5} {defined_term(a[n]):<26} → {b_ver} §{dst}"
              + ("   ← 番号が動いた" if dst != n else ""))
    return 0


if __name__ == "__main__":
    # --help は本処理を走らせずに docstring を出して終わる (2026-11-30・d7: 25 本の道具が --help で本処理を走らせていた —— 書き込む道具も含む)
    import sys as _sys_help
    if any(_a in ("-h", "--help") for _a in _sys_help.argv[1:]):
        print(__doc__ or 'measure_citation_drift.py (docstring なし)')
        _sys_help.exit(0)
    raise SystemExit(main())
