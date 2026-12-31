#!/usr/bin/env python3
"""草案の冒頭の変更の一覧が引く文の照らし (Check 468b の本体・2026-12-25・本文の役の注文・議題 173)。

一覧が文頭で比較元の版と 1 条を主語にして直接引くときは、その条だけで照合する (1.7-8 の 2 文)。
それ以外では、引く文は、いまの草案の本文に在ること。旧文の引用は、直前の語 (in place of・formerly ほか) で見分けて除く (2026-11-12 からの形)。

1.7 から、変更の一覧は出す版 (ACD-1.4) と最終の本文の差を条ごとに書き、出す版の字も引用符で引く。その引用は、除くのではなく出す版の
凍結した本文に当てる。通すのは次のどちらかの時だけ:
  - 引用の在る文が、出す版を名指す (「ACD-1.4 said that … "reaches nothing else"」)
  - 引用の在る項の頭「[ACD-1.4 Section 2.7, 3.2]」が名指す条の中に、その字が在る
比べる相手の版は、一覧の題の行「CHANGES FROM ACD-N.M」から取る。直前の版 (1.6 までの一覧) を名指す冊では、この道は開かない
(凍結した本文が在っても、一覧の題が出す版を名乗るときだけ)。

拾わないもの (逆側): 出す版に在って草案から消えた字を、草案の新しい字として引く誤りは、上の条件に当たれば通る。両方に無い引用は赤のまま。

  python3 .github/scripts/_lib_draft_quotes.py --self-test
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

RULE = "-" * 80
OLD = re.compile(r"(where it (?:said|began|reached one|restricted)|no longer says(?: that)?(?: it \w+)?"
                 r"|instead of(?: only)?(?: where)?(?: a \w+)?|in place of|used to say|formerly)\W*$", re.I)
ITEM = re.compile(r"(?<!\S)\d+\.\d+-\d+\. ")
CUT = re.compile(r"(?<=[.;:])\s+(?=[A-Z0-9])|(?<=[.;:][\"”])\s+(?=[A-Z0-9])|(?<=\S)\s+(?=\d+\.\d+-\d+\. )")


def base_version(changes: str) -> str | None:
    """一覧の題の行が名乗る、比べる相手の版。

    >>> base_version("ACD-1.7 -- CHANGES FROM ACD-1.4 (DRAFT). Not part of the Dedication.\\n\\n  x"), base_version("Notes\\n")
    ('1.4', None)
    """
    m = re.search(r"CHANGES FROM ACD-(\d+\.\d+)", changes.split("\n", 1)[0])
    return m[1] if m else None


def clause_texts(text: str) -> dict[str, str]:
    """本文 (区切り線より下) の条 → 空白を均した字。"""
    parts = re.split(r"(?m)^  (\d+\.\d+) ", text.split(RULE, 1)[-1])
    return {k: " ".join(re.split(r"(?m)^(?:\d+\. [A-Z]|END OF TERMS)", v)[0].split()) for k, v in zip(parts[1::2], parts[2::2])}


def direct_base_clause(prefix: str, base: str) -> str | None:
    """文頭の単一の出典。角括弧の対応表、並列の条、対比節、二つ目の引用には広げない。"""
    version = re.escape(base)
    m = re.fullmatch(
        rf"(?:ACD-{version} Section (\d+\.\d+)|Section (\d+\.\d+) of ACD-{version}) "
        r"(?:said|says|stated|states|reached|reaches|read|reads|used|uses|named|names) "
        r"([A-Za-z' -]*)", prefix)
    if not m or re.search(r"\b(?:and|or|but|whereas|while|now|instead|draft|Sections?|however|version|today|unlike)\b", m[3], re.I):
        return None
    return m[1] or m[2]


def base_has_parts(text: str, parts: list[str]) -> bool:
    """文の頭に置いて大文字にした引用も同じ字と読む。"""
    return all(p in text or p[:1].lower() + p[1:] in text for p in parts)


def missing_quotes(header: str, body: str, base: str | None = None, base_text: str = "") -> list[str]:
    r"""冒頭が引く文のうち、本文にも、上の条件で出す版の本文にも無いもの。

    >>> new = "  2.1  all Covered Rights, for their full terms\n"
    >>> old = RULE + "\n  2.7  This Dedication reaches nothing else.\n  4.2  A perpetual licence arising from any use of the Work.\nEND OF TERMS\n"
    >>> h = '1.7-1. Section 2.1 [ACD-1.4 Section 4.2]. Wider. The words "arising from any use of the Work" are gone. "Perpetual" becomes "their full terms". '
    >>> h += 'ACD-1.4 said that it "reaches nothing else" (Section 2.7).'
    >>> missing_quotes(h, new, "1.4", old)
    []
    >>> missing_quotes(h.replace("any use", "each use"), new, "1.4", old)
    ['arising from each use of the Work']
    >>> missing_quotes(h.replace("ACD-1.4 said that it", "It"), new, "1.4", old), len(missing_quotes(h, new))
    (['reaches nothing else'], 3)
    >>> missing_quotes('It says "their full terms", in place of "for ever", under "ACD-N.N".', new)
    []

    1.7-8 の二つの出典。番号だけを交換すると、語は草案にも比較元の別の条にもある。
    >>> old = RULE + "\n  5.2  A copy remains the Work.\n  8.4  An output or other data.\n"
    >>> item = '1.7-8. Section 1.8 [ACD-1.4 Section 5.2, 8.4]. Narrower. '
    >>> left = 'ACD-1.4 Section 8.4\n reached "other data". '
    >>> right = 'Section 5.2 of ACD-1.4 said that a copy "remains the Work".'
    >>> missing_quotes(item + left + right, "other data", "1.4", old)
    []
    >>> missing_quotes(item + left.replace("8.4", "5.2") + right.replace("5.2", "8.4"), "other data", "1.4", old)
    ['other data', 'remains the Work']
    >>> missing_quotes('ACD-1.4 Section 9.9 said "other data".', "other data", "1.4", old)
    ['other data']
    >>> missing_quotes('ACD-1.4 Section 5.2 said "Remains the Work".', "", "1.4", old)
    []
    >>> missing_quotes('ACD-1.4 Section 5.2 said little but this draft says "other data".', "other data", "1.4", old)
    []
    >>> missing_quotes('Section 5.2 of ACD-1.40 said "other data".', "other data", "1.4", old)
    []
    >>> missing_quotes('ACD-1.4 Section 5.2 said "remains the Work" and the draft says "other data".', "other data", "1.4", old)
    []
    """
    h, b = " ".join(header.split()), " ".join(body.split())
    old_all, old_by = " ".join(base_text.split(RULE, 1)[-1].split()), clause_texts(base_text) if base else {}
    at = [i for i, ch in enumerate(h) if ch == '"']
    cuts = [0] + [m.end() for m in CUT.finditer(h)] + [len(h)]
    out = []
    for a, z in zip(at[0::2], at[1::2]):
        q = h[a + 1:z].rstrip(" .,;:")
        if re.fullmatch(r"[A-Za-z-]*N(?:\.N)?", q) or OLD.search(h[max(0, a - 45):a]):
            continue
        parts = [p.strip(" .,;:") for p in re.split(r"\.\.\.|…", q) if len(p.strip()) > 3]

        start = max(c for c in cuts if c <= a) if base else 0
        if base:
            clause = direct_base_clause(h[start:a], base)
            if clause:
                # 先に草案全体を引くと、1.7 にも残る "other data" の出典違いが通る。
                if not base_has_parts(old_by.get(clause, ""), parts):
                    out.append(q)
                continue
        if all(p in b for p in parts):
            continue
        if base:
            sentence = h[start:min(c for c in cuts if c > a)]
            heads = [m for m in ITEM.finditer(h, 0, a)]
            named = re.match(rf"[^\[\]]*\[ACD-{re.escape(base)} Sections? ([^\]]*)\]", h[heads[-1].end():a]) if heads else None
            pool = " ".join(old_by.get(c, "") for c in re.findall(r"\d+\.\d+", named[1])) if named else ""
            if base_has_parts(pool, parts) or (f"ACD-{base}" in sentence and base_has_parts(old_all, parts)):
                continue
        out.append(q)
    return out


if __name__ == "__main__":
    if any(a in ("-h", "--help") for a in sys.argv[1:]):
        print(__doc__)
        sys.exit(0)
    if sys.argv[1:] == ["--self-test"]:
        import doctest
        res = doctest.testmod(sys.modules[__name__])
        print(f"draft-quotes self-test: {res.attempted - res.failed} passed / {res.attempted}")
        sys.exit(1 if res.failed else 0)
    sys.exit(__doc__)
