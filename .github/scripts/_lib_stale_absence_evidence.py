"""find_stale_absence.py の候補の下に出す証拠の行 (2026-12-20・900 行の予算に達したので本体から分けた・中身は byte の移し替え)。

`evidence` は当たった鍵が写しの何行目に在るかと、節の範囲・逐語の行数・項の違い・Articles: の行の無い写しの Source: と見出しを返す。
`section`・`article_no`・`subsections` はその部品。鍵の読み (`keys`・`heads`・`kind_of`) は本体に在り、呼ぶ時に本体から借りる
(本体が `__main__` で動くときも同じ module を指すよう、本体が `sys.modules` に自分を名乗らせてから import する)。

`python3 .github/scripts/find_stale_absence.py --self-test` が本体とこの module の doctest を合わせて回す。
"""
from __future__ import annotations

import re

import find_stale_absence as _fsa


def heads(text: str, snapshot: bool = False) -> list[str]:
    return _fsa.heads(text, snapshot)


def keys(text: str, kind: str | None = None, ctx: str = "") -> list[tuple[str, ...]]:
    return _fsa.keys(text, kind, ctx)


def kind_of(k: tuple[str, ...]) -> str:
    return _fsa.kind_of(k)


NOTE = re.compile(r"\s*(?:（注）|\(注\)|\(Note\)|Note:|\[Note)")
SEP = re.compile(r"(?:={3,}|-{3,})")


def section(lines: list[str], no: int) -> str:
    r"""見出しの行 (`===== … =====`・`---- added …`・1 始まり) の節の範囲と、逐語の行数・注の行数 (見出しの行でなければ空)。
    節は見出しから次の区切り (`=====`・`-----`) の手前まで。注は「（注）」「(Note)」「Note:」で始まる行、逐語はほかの空でない行
    (2026-12-19・ドシエの依頼: 「見出しは在るが逐語は一部」の型 —— 11-30 の写しの [689]–[693] —— が、開く前に見える)。

    >>> ls = ["===== A s.382(1) =====", '"Despite …"', "(Note) the rest is a paraphrase", "", "===== B =====", "", "----- end -----"]
    >>> section(ls, 1), section(ls, 5), section(ls, 2)
    ('（節は 1〜3 行目・逐語 1 行・注 1 行）', '（節は見出しだけ・逐語 0 行）', '')
    """
    if not re.match(r"={3,}|-{3,}\s*added", lines[no - 1]):
        return ""
    end = next((i for i in range(no + 1, len(lines) + 1) if SEP.match(lines[i - 1])), len(lines) + 1)
    body = [x for x in lines[no:end - 1] if x.strip()]
    if not body:
        return "（節は見出しだけ・逐語 0 行）"
    notes = sum(1 for x in body if NOTE.match(x))
    last = max(i for i in range(no + 1, end) if lines[i - 1].strip())
    return f"（節は {no}〜{last} 行目・逐語 {len(body) - notes} 行・注 {notes} 行）"


def article_no(k: tuple[str, ...]) -> str | None:
    """条の鍵の条番号 (項を照らすため)。判決・URL・仏の法典 (L131-3 の 3 は枝番) は None。

    >>> article_no(("de", "urhg", "31")), article_no(("s382",)), article_no(("l131", "3")), article_no(("2026", "fca", "173"))
    ('31', '382', None, None)
    """
    if kind_of(k) != "statute" or re.fullmatch(r"[lr]\d{3}", k[0]):
        return None
    m = re.fullmatch(r"s?(\d+[a-z]?)", k[-1])
    return m.group(1) if m else None


def subsections(text: str, n: str) -> set[str]:
    r"""条 n に付いた項の集合 (「31(2)–(3)」「s 382(4)(e)」「31 条 2・3 項」「§ 31 … Absatz 5」の最初の段だけ)。「30 条の 4」の枝番は項でない。

    >>> sorted(subsections("[UrhG section 31(2)–(3)](https://x/__31.html)", "31")), sorted(subsections("s 387(2) … s 382(4)(e)", "382"))
    (['2', '3'], ['4'])
    >>> sorted(subsections('Source: UrhG, § 31 "Einräumung von Nutzungsrechten", Absatz 5, https://x', "31")), sorted(subsections("著作権法 63 条 2・3 項", "63"))
    (['5'], ['2', '3'])
    >>> subsections("30 条の 4 第 1 項", "30"), subsections("Articles: s.382 heading, s.382(1), s.382(3)", "382") == {"1", "3"}
    (set(), True)

    並びの括弧 (「45 条 (2)(3)」・「section 31(2) and (3)」) と、フィリピンの小数の節 (「180.4 条」) (2026-12-20・ドシエが冊の書き方に当てた 3 つの型):

    >>> sorted(subsections("著作権法 45 条 (2)(3)", "45")), sorted(subsections("section 31(2) and (3)", "31")), sorted(subsections("s 382(4)(e)", "382"))
    (['2', '3'], ['2', '3'], ['4'])
    >>> sorted(subsections("知的財産法 180.4 条", "180")), sorted(subsections("Articles: section 178.4, section 179", "178")), subsections("ACD-1.6 の 1.6(b)", "1")
    (['4'], ['4'], set())
    """
    t, num = text.lower(), re.escape(n.lower())
    out: set[str] = set()
    for m in re.finditer(rf"(?<!\d)(?<!\d\.){num}\s*(?:条\s*)?\((\w{{1,3}})\)", t):
        first, pos = m.group(1), m.end()
        out.add(first)
        while True:  # 続きの括弧: 区切り (「–」「・」「and」) の後は同じ段。区切りの無い「(2)(3)」は、2 段目も数字なら並び、英字なら入れ子で捨てる
            c = re.match(r"\s*(?:[–\-‐−~〜・,、]|and|or|及び)\s*\((\w{1,3})\)", t[pos:])
            if not c and first.isdigit():
                c = re.match(r"\((\d{1,3})\)", t[pos:])
            if not c:
                break
            out.add(c.group(1))
            pos += c.end()
    # フィリピンの知的財産法の小数の節 (「180.4 条」「section 178.4」) は 180 条の 4 番目の項 (L131-3 の枝番とは別の型)
    for m in re.finditer(rf"(?:(?<!\d)(?<!\d\.){num}\.(\d{{1,2}})\s*条|\bsection\s*{num}\.(\d{{1,2}})(?![\d.]))", t):
        out.add(m.group(1) or m.group(2))
    for m in re.finditer(rf"(?<!\d)(?<!\d\.){num}\s*条\s*(?:第\s*)?(\d+)((?:\s*[・、〜~–\-]\s*\d+)*)\s*項", t):
        out.add(m.group(1))
        out.update(re.findall(r"\d+", m.group(2)))
    for m in re.finditer(rf"§\s*{num}(?![\da-z])[^§\n]{{0,60}}?\b(?:abs\.|absatz)\s*(\d+)", t):
        out.add(m.group(1))
    return out


def evidence(why: list, text: str, win: str = "") -> list[str]:
    r"""候補の下に出す行: 当たった鍵と、それが写しの何行目に在るか。file の名で当たった鍵には Articles: の行 (逐語の片の行数) も添える。
    行は物理の行で探し、本文の区切りの見出し (`===== … =====`・`---- added …`) を先に見る —— 逐語の片はその下に在る
    (gesetze-im-internet の URL も鍵 de・urhg・54 を持つので、頭の Source: の行より見出しを出す)。頭の欄の続きの行の URL は、継いだ頭
    ではなく、その URL の在る行を出す。
    >>> t = ("Source: (1) Act\n        https://www.gesetze-im-internet.de/urhg/__54.html\n"
    ...      "Articles: § 54 (1 sections below; 2 lines of verbatim passages)\n----- begin -----\n===== UrhG § 54 (Vergütungspflicht) =====\n")
    >>> for e in evidence([(("de", "urhg", "54"), None), (("url", "gesetze-im-internet.de/urhg/__54.html"), "Source: (1) Act https://…")], t):
    ...     print(e)
    鍵 de・urhg・54 は写しの file の名と 5 行目「===== UrhG § 54 (Vergütungspflicht) =====」（節は見出しだけ・逐語 0 行）に在る —— Articles: § 54 (1 sections below; 2 lines of verbatim passages)
    鍵 url・gesetze-im-internet.de/urhg/__54.html は写しの 2 行目「https://www.gesetze-im-internet.de/urhg/__54.html」
    >>> evidence([(("s54",), None)], "Articles: s 54 (1 sections below)\n")[0]
    '鍵 s54 は写しの file の名と 1 行目「Articles: s 54 (1 sections below)」に在る'

    見出しの行には節の範囲と逐語・注の行数を添える。`win` (句の節) と写しの頭と見出しが同じ条の別の項だけを言えば「項が違う」を添える
    (候補からは外さない —— 項まで同じ写しが在るのに句が古い型を落とさない)。Articles: の行の無い写しには、Source: の欄 (続きの行を継ぐ) と
    見出しの一覧の 1 行を足す (11-16 の UrhG 31 条の写しは Source: の続きの行と見出しだけが「Absatz 5」を言う・2026-12-19・ドシエの依頼):

    >>> t = ('Source: UrhG, § 31\n        "Einräumung von Nutzungsrechten", Absatz 5,\n        https://www.gesetze-im-internet.de/urhg/__31.html\n'
    ...      "----- begin -----\n===== § 31 UrhG, heading =====\n1. \"Einräumung\"\n\n===== § 31 Absatz 5 UrhG =====\n2. \"Sind …\"\n")
    >>> for e in evidence([(("de", "urhg", "31"), "Source: …")], t, "[UrhG section 31(2)–(3)](https://www.gesetze-im-internet.de/urhg/__31.html)"):
    ...     print(e)
    鍵 de・urhg・31 は写しの 3 行目「https://www.gesetze-im-internet.de/urhg/__31.html」（項が違う: 句は 31 の (2)(3)、写しの頭と見出しは (5)）
    Articles: の行は無い —— Source: UrhG, § 31 "Einräumung von Nutzungsrechten", Absatz 5, https://www.gesetze-im-internet.de/urhg/__31.html —— 見出し: § 31 UrhG, heading ／ § 31 Absatz 5 UrhG
    >>> t = "Articles: s.382 heading, s.382(1), s.382(3) (3 sections below)\n----- begin -----\n===== SG s.382 heading =====\n\"Consent\"\n===== SG s.382(1) =====\n"
    >>> evidence([(("s382",), None)], t, "s 387(2) binds … s 382(4)(e) still allows")[0]
    '鍵 s382 は写しの file の名と 3 行目「===== SG s.382 heading =====」（節は 3〜4 行目・逐語 1 行・注 0 行）に在る —— Articles: s.382 heading, s.382(1), s.382(3) (3 sections below)（項が違う: 句は 382 の (4)、写しの頭と見出しは (1)(3)）'
    """
    out = []
    lines = text.split("\n")
    art = next((x.strip()[:110] for x in lines if x.startswith("Articles:")), "")

    marks = [i for i, x in enumerate(lines, 1) if re.match(r"(?:={3,}|-{3,}\s*added)", x)]

    def where(k: tuple[str, ...]) -> int | None:
        def hit(x: str) -> bool:
            return k in keys(x) or (len(k) > 1 and set(k) <= set(re.split(r"[^0-9a-z]+", x.lower())))
        return (next((i for i in marks if hit(lines[i - 1])), None)
                or next((i for i, x in enumerate(lines, 1) if hit(x)), None))

    hl = " ・ ".join(heads(text, True))
    for k, head in why:
        no = where(k)
        if no is None and head is not None:
            no = next((i for i, x in enumerate(lines, 1) if head[:40] in x), None)
        at = f"{no} 行目「{lines[no - 1].strip()[:110]}」{section(lines, no)}" if no else ""
        n = article_no(k)
        w, h = (subsections(win, n), subsections(hl, n)) if win and n else (set(), set())
        diff = (f"（項が違う: 句は {n} の ({')('.join(sorted(w))})、写しの頭と見出しは ({')('.join(sorted(h))})）"
                if w and h and not w & h else "")
        if head is None:
            same = bool(no) and lines[no - 1].startswith("Articles:")
            out.append(f"鍵 {'・'.join(k)} は写しの file の名" + (f"と {at}" if at else "") + "に在る"
                       + (f" —— {art}" if art and not same else "") + diff)
        else:
            out.append(f"鍵 {'・'.join(k)} は写しの " + (at or f"頭「{head[:110]}」") + diff)
    if why and not art:
        i0 = next((i for i, x in enumerate(lines) if x.startswith("Source:")), None)
        j = i0 + 1 if i0 is not None else 0
        while i0 is not None and j < len(lines) and re.match(r"\s+\S", lines[j]):
            j += 1
        src = " ".join(x.strip() for x in lines[i0:j]) if i0 is not None else ""
        hd = [x.strip("= ").strip() for x in lines if re.match(r"={3,}\s*\S", x)]
        bits = ([re.sub(r"\s+", " ", src)[:220]] if src else []) + (
            ["見出し: " + " ／ ".join(hd[:6]) + (f" ほか {len(hd) - 6}" if len(hd) > 6 else "")] if hd else [])
        if bits:
            out.append("Articles: の行は無い —— " + " —— ".join(bits))
    return out
