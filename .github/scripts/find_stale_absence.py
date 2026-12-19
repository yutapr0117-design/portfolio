#!/usr/bin/env python3
r"""find_stale_absence.py — 法の隙の台帳の「写しは（rounds/ に）無い」のうち、その法源の写しが後で `LICENSES/rounds/` に置かれた
ものを候補として並べる (2026-12-19・機械層)。

**なぜ在るか**: 台帳 (`ACD-*-LEGAL-HOLES*.md`) の「一次の法源」の欄は、法源の写しが無いと書いた後、写しが置かれても直らない。
2026-12-19 の 1 日で 2 回見つかった —— issue 9232 (LH-7・33・41・48: 米国の判決 4 件・写しは 12-12 に在った) と、PR 9242
(LH-130・76・114・117: 17 U.S.C. 201 条 (b)・豪 ACL・17 U.S.C. 101 条・特許法 33〜65 条)。開示の層 (QUESTIONS-FOR-COUNSEL・
known-limits) は読み手を台帳へ送るので、在る法源を「未確かめ」と言うと、確かめられる主張が確かめられないものとして読まれる (B1・B13)。

**読み方**: 行 (`| LH-N |` で始まる) の中の「写しは…無い」「写しが無い」ごとに、その直前の 1 節 (160 字まで・「。」「**」「|」で切る)
から法源の鍵を取り、`LICENSES/rounds/` の file の名の語 (`-` で区切る) が鍵を全部含むものを候補にする。鍵の形:
`17 U.S.C. 201` → us・17・usc・201 / `著作権法 15 条` → jp・chosakukenho・15 / `特許法 33 条` → jp・tokkyoho・33 /
`BGB 528`・`UrhG 31` → de・bgb・528 / `CDPA s.296` → cdpa・s296 / `ACL` → au・acl / `Fisher v Brooker` → fisher・brooker /
`Dastar（2003）` → dastar。句の直後が「:」「：」なら、その後の 1 節 (80 字まで) も読む (「写しは rounds/ に無い: Dastar（2003）」の形 ——
issue 9232 の LH-33・41・48)。直後 40 字に日付つきの注「〔YYYY-MM-DD」が在る句 (訂正・補いの印を付けた古い文) は数えない
(印の語は「訂正」(issue 9232) と「補い」(PR 9242 の LH-114) の両方が在る)。

**限り**: 候補であって判定ではない。句が指すのが別の条のこともある (LH-114 の「101 条の写しは無い」は 1201 条の写しの名に当たる ——
101 条の写しも在るが、`101 条` だけでは鍵にならない)。鍵の形に無い書き方 (`日本の条`・判決の略称) は拾わない。写しが在ることは、
行の読みが正しいことを意味しない。候補を見た人が、行の欄に写しの名と逐語の片と逆側を足し、古い文に訂正の印を付ける (issue 9232 の形)。

使い方:
    python3 .github/scripts/find_stale_absence.py              # 候補を並べる (候補が在れば rc=1)
    python3 .github/scripts/find_stale_absence.py --self-test
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ABSENT = re.compile(r"写し(?:は|が)[^|。]{0,25}?無い")
LAW = [
    (re.compile(r"(\d+)\s*U\.?\s?S\.?\s?C\.?\s*§*\s*(\d+)"), lambda m: ("us", m.group(1), "usc", m.group(2))),
    (re.compile(r"著作権法\s*(\d+)\s*条"), lambda m: ("jp", "chosakukenho", m.group(1))),
    (re.compile(r"特許法\s*(\d+)\s*条"), lambda m: ("jp", "tokkyoho", m.group(1))),
    (re.compile(r"\b(BGB|UrhG|InsO|PatG)\s*§*\s*(\d+)"), lambda m: ("de", m.group(1).lower(), m.group(2))),
    (re.compile(r"\b(CDPA|CRA)(?: 2015)?\s*s\.?\s*(\d+[A-Z]*)"), lambda m: (m.group(1).lower(), "s" + m.group(2).lower())),
    (re.compile(r"\bACL\b"), lambda m: ("au", "acl")),
    (re.compile(r"\b([A-Z][A-Za-z]{2,})(?: [A-Z][a-z]+)? v\.? (?:[A-Z][a-z]+ )?([A-Z][A-Za-z]{2,})"),
     lambda m: (m.group(1).lower(), m.group(2).lower())),
    # 判決の片方の名: 年が括弧の中に続く名 (「Dastar（2003）」「Reid（CCNV v Reid, 1989）」) と、句の直前の「X は」。
    #   「v 」の直後の名は外す (LH-88 の *Routledge v Grant*（1828）が、Grant の 1 語で webm の特許の許諾の議論の写しに当たった ——
    #   2026-12-19 の対照)
    #   年は 18xx〜20xx だけ (LH-28 の「Wang（103 F.3d 1571）」の頁の 1571 を年と読み、別の Wang の写しに当たった)
    (re.compile(r"(?<!v )(?<!v\. )\b([A-Z][a-z]{3,})\*?\s*[（(][^（）()|]{0,30}?\b(?:1[89]|20)\d\d\b"), lambda m: (m.group(1).lower(),)),
    (re.compile(r"(?<!v )(?<!v\. )\b([A-Z][a-z]{3,})\*?\s*は\s*$"), lambda m: (m.group(1).lower(),)),
]


def keys(text: str) -> list[tuple[str, ...]]:
    r"""法源の鍵を書いた順に返す (重複は除く)。

    >>> keys("17 U.S.C. 201 条 (b)・著作権法 15 条 2 項")
    [('us', '17', 'usc', '201'), ('jp', 'chosakukenho', '15')]
    >>> keys("*Fisher v Brooker* と Dastar（2003）と 豪 ACL")
    [('au', 'acl'), ('fisher', 'brooker'), ('dastar',)]
    >>> keys("日本の条")
    []

    >>> keys("Routledge v Grant（1828）")
    [('routledge', 'grant')]
    >>> keys("Reid（CCNV v Reid, 1989）")
    [('ccnv', 'reid'), ('reid',)]
    >>> keys("（有利 —— Dastar は")
    [('dastar',)]
    >>> keys("Routledge v Grant は")
    [('routledge', 'grant')]
    >>> keys("Wang（103 F.3d 1571）の")
    []
    """
    out: list[tuple[str, ...]] = []
    for rx, f in LAW:
        for m in rx.finditer(text):
            k = f(m)
            if k not in out:
                out.append(k)
    return out


def window(line: str, start: int, end: int | None = None) -> str:
    r"""句の直前の 1 節 (160 字まで・「。」「**」「|」で切る)。句の直後が「:」「：」なら、その後の 1 節 (80 字まで) も足す。

    >>> s = "| LH-1 | 前の文。Reid（1989）の写しは無い"
    >>> window(s, s.index("写し"))
    'Reid（1989）の'
    >>> s = "| LH-33 | 前。写しは rounds/ に無い: Dastar（2003）。次の文 |"
    >>> window(s, s.index("写し"), s.index("い:") + 1)
    ': Dastar（2003）'

    見出しの括弧の中の句 (「**写しを取る候補の判決（… —— 写しは rounds/ に無い。採掘が…）**: Reid（1989）」・issue 9232 の LH-41・48) は、
    見出しの後の 1 節を読む。

    >>> s = "| LH-48 | x。**候補の判決（3 回目 —— 写しは rounds/ に無い。採掘が取る）**: Tasini（2001） |"
    >>> window(s, s.index("写し"), s.index("無い") + 2)
    '候補の判決（3 回目 —— : Tasini（2001） '
    """
    lo = max(start - 160, 0)
    cut = max((line.rfind(x, lo, start) + len(x)) if line.rfind(x, lo, start) >= 0 else lo for x in ("|", "。", "**"))
    out = line[max(lo, cut):start]
    head = re.match(r"[^|*]{0,60}?）\*\*\s*(?=[:：])", line[end:]) if end is not None else None
    if head:
        end += head.end()
    if end is not None and line[end:end + 1] in (":", "："):
        tail = line[end:end + 80]
        stops = [i for i in (tail.find(x) for x in ("|", "。", "**", "／")) if i > 0]
        out += tail[:min(stops)] if stops else tail
    return out


def scan(books: list[tuple[str, str]], names: list[str]) -> list[tuple[str, str, str, str, bool]]:
    r"""(行, 冊, 句, 写しの名, 行の別の所で引いているか) の list。

    >>> names = ["2026-12-12-us-scotus-reid-1989-dastar-2003-snapshot.txt", "2026-11-19-us-17-usc-101-snapshot.txt"]
    >>> scan([("B", "| LH-41 | x | Reid（1989）—— 写しは rounds/ に無い |\n")], names)
    [('LH-41', 'B', '写しは rounds/ に無い', '2026-12-12-us-scotus-reid-1989-dastar-2003-snapshot.txt', False)]
    >>> scan([("B", "| LH-41 | Reid（1989）—— 写しは無い〔2026-12-19 訂正: 写しは在る〕 |\n")], names)
    []
    >>> scan([("B", "| LH-41 | Reid（1989）—— 写しは無い〔2026-12-19 補い（ドシエ）: 定義は無い〕 |\n")], names)
    []
    >>> [x[3][:20] for x in scan([("B", "| LH-33 | 有利 —— 写しは rounds/ に無い: Dastar（2003） |\n")], names)]
    ['2026-12-12-us-scotus']
    >>> scan([("B", "| LH-9 | 17 U.S.C. 101 の写しは無い。`2026-11-19-us-17-usc-101-snapshot.txt` |\n")], names)[0][4]
    True
    >>> scan([("B", "| LH-2 | 日本の条の写しは無い |\n")], names)
    []
    >>> scan([("B", "| LH-41 | **候補（写しは rounds/ に無い）**: Reid（1989）〔2026-12-19 訂正: 在る〕。 |\n")], names)
    []
    """
    toks = {n: set(re.split(r"[-_.]", n.lower())) for n in names}
    out = []
    for book, text in books:
        for line in text.split("\n"):
            m0 = re.match(r"\| (LH-\d+) \|", line)
            if not m0:
                continue
            for a in ABSENT.finditer(line):
                if re.match(r"[^|]{0,40}?〔\d{4}-\d{2}-\d{2}", line[a.end():]):
                    continue
                win = window(line, a.start(), a.end())
                # 見出しの後の名に印が付いていれば (issue 9232 の LH-41: 「Reid（CCNV v Reid, 1989）〔2026-12-19 訂正: …〕」) 数えない
                if re.search(r"[:：][^:：]*〔\d{4}-\d{2}-\d{2}", win):
                    continue
                found = sorted({n for k in keys(win) for n in names if set(k) <= toks[n]})
                out.extend((m0.group(1), book, a.group(0), n, n in line) for n in found)
    return out


def main(argv: list[str]) -> int:
    if any(a in ("-h", "--help") for a in argv):
        print(__doc__)
        return 0
    if argv == ["--self-test"]:
        import doctest
        res = doctest.testmod(sys.modules[__name__])
        print(f"find-stale-absence self-test: {res.attempted - res.failed} passed / {res.attempted}")
        return 1 if res.failed else 0
    if argv:
        print(__doc__, file=sys.stderr)
        return 2
    lic = ROOT / "LICENSES"
    books = [(p.name, p.read_text(encoding="utf-8")) for p in sorted(lic.glob("ACD-*-LEGAL-HOLES*.md"))]
    names = sorted(p.name for p in (lic / "rounds").iterdir() if p.is_file())
    found = scan(books, names)
    for lh, book, phrase, name, cited in found:
        print(f"{lh} ({book}): 「{phrase}」 → rounds/{name} ({'行の別の所で引いている' if cited else '行は引いていない'})")
    print(f"# 台帳 {len(books)} 冊・写し {len(names)} 本・候補 {len(found)} (句 {len({(x[0], x[1], x[2]) for x in found})})")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
