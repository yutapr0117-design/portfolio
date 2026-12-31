#!/usr/bin/env python3
r"""phrase_variants.py — 同じ定義語の組み合わせを、条ごとに別の言い方で名指している所を数える (語形の辞書・ADVISORY の道具・
2026-12-13・統合の依頼・7 回目の法域の読みの席 4 の M6 / LH-129)。

**なぜ在るか**: 7 回目の読みで、Work と Result を名指す列が 2 つの語形に分かれていた —— *the Work or of any Result* (2.5・4.1・4.4・
5.1) と *the Work, anything derived from it, or a Result* (2.4・2.6・7.4)。同じ対象を 2 つの言い方で名指すと、違う対象と読ませる (LH-25 の型)。
compare_parallel_clauses は 10 語以上の並びを共有する条の組しか見ないので、短い列の揺れは拾えない。
**数え方**: 草案の定義語 (`"X" means`・複数形と *anything derived from it* を含む) が 2 つ以上、`,` / `or` / `and` で並ぶ列を条ごとに
拾い、定義語の組み合わせ (順を問わない) ごとに、言い方 (冠詞・of を均した並び) を数える。1 つの組み合わせに 2 つ以上の言い方が在れば出す。
意図した違い (片方が *anything derived from it* を要らない場面) も出るので、判定は読む人がする。

使い方:
    python3 .github/scripts/phrase_variants.py [DRAFT]               # 既定は作業中の草案
    python3 .github/scripts/phrase_variants.py --compare BEFORE AFTER  # 試作の後にだけ在る言い方の揺れ
    python3 .github/scripts/phrase_variants.py --self-test
"""
from __future__ import annotations

import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

DERIVED = "anything derived from it"


def defined_terms(text: str) -> list[str]:
    """草案の定義語 (`"X" means` / `"X" includes`)。長い語から並べる (Covered Right を Right より先に当てる)。"""
    terms = set(re.findall(r'"([A-Z][A-Za-z]+(?: [A-Z][A-Za-z]+)*)" (?:means|includes)', text))
    return sorted(terms, key=len, reverse=True)


def lists_in(sentence: str, terms: list[str]) -> list[tuple[frozenset, str]]:
    r"""1 つの文の中の、定義語が 2 つ以上並ぶ列 [(組み合わせ, 言い方)]。

    >>> lists_in("a Patent Claim or a Covered Right", ["Patent Claims", "Covered Rights"])[0][1]
    'Patent Claim or Covered Right'
    >>> lists_in("the Work or a Patent Claimant", ["Work", "Patent Claims"])
    []
    >>> t = ["Work", "Result"]
    >>> [(sorted(b), s) for b, s in lists_in("in respect of the Work or of any Result.", t)]
    [(['Result', 'Work'], 'Work or Result')]
    >>> [(sorted(b), s) for b, s in lists_in("received the Work, anything derived from it, or a Result, from anyone.", t)]
    [(['Result', 'Work'], 'Work, anything derived from it, or Result')]
    """
    # ACD defines rights and claims in the plural but also uses the singular.
    # Admit exactly those two forms, never a prefix of a different word.
    forms = [re.escape(t[:-1] if t.endswith((" Rights", " Claims")) else t)
             + ("" if t.endswith("s") and not t.endswith((" Rights", " Claims")) else "s?")
             for t in terms]
    alt = r"\b(?:" + "|".join([*forms, re.escape(DERIVED)]) + r")\b"
    item = rf"(?:(?:the|a|an|any|each|every|of|its)\s+)*(?:{alt})"
    pat = re.compile(rf"{item}(?:\s*,\s*(?:or\s+|and\s+)?{item}|\s+(?:or|and)\s+{item})+")
    out = []
    for m in pat.finditer(sentence):
        span = m.group(0)
        names = [n for n in re.findall(alt, span)]
        base = frozenset(re.sub(r"s$", "", n) if n != DERIVED else n for n in names if n != DERIVED)
        if len(base) < 2:
            continue
        sig = re.sub(r"\b(?:the|a|an|any|each|every|of|its)\s+", "", span)
        sig = re.sub(r"\s+", " ", sig).strip()
        out.append((base, sig))
    return out


def variants(text: str) -> dict[frozenset, dict[str, list[str]]]:
    """{組み合わせ: {言い方: [条]}} —— 言い方が 2 つ以上ある組み合わせだけ。"""
    from moved_clauses import clauses
    terms = defined_terms(text)
    table: dict[frozenset, dict[str, list[str]]] = defaultdict(lambda: defaultdict(list))
    for k, v in clauses(text).items():
        for s in re.split(r"(?<=[.;])\s+", " ".join(v.split())):
            for base, sig in lists_in(s, terms):
                if k not in table[base][sig]:
                    table[base][sig].append(k)
    return {b: dict(s) for b, s in table.items() if len(s) >= 2}


def new_variants(before: str, after: str) -> list[str]:
    """試作の後にだけ在る (組み合わせ, 言い方) の揺れ。"""
    old = {(b, s) for b, d in variants(before).items() for s in d}
    out = []
    for b, d in variants(after).items():
        for s, ks in d.items():
            if (b, s) not in old:
                out.append(f"{'・'.join(sorted(b))}: 「{s}」 ({', '.join('§' + k for k in ks)}) —— ほかの言い方 "
                           + " / ".join(f"「{x}」" for x in d if x != s))
    return out


def main(argv: list[str]) -> int:
    if argv == ["--self-test"]:
        import doctest
        r = doctest.testmod(sys.modules[__name__])
        print(f"phrase-variants self-test: {r.attempted - r.failed} passed / {r.attempted}")
        return 1 if r.failed else 0
    if "-h" in argv or "--help" in argv:
        print(__doc__)
        return 0
    from moved_clauses import working_draft
    if argv[:1] == ["--compare"] and len(argv) == 3:
        rows = new_variants(Path(argv[1]).read_text(encoding="utf-8"), Path(argv[2]).read_text(encoding="utf-8"))
        print(f"# 試作が持ち込んだ、同じ定義語の組み合わせの言い方の揺れ: {len(rows)}")
        for r in rows:
            print(f"- {r}")
        return 0
    text = (Path(argv[0]) if argv else working_draft()).read_text(encoding="utf-8")
    v = variants(text)
    print(f"# 同じ定義語の組み合わせを別の言い方で名指す組 (意図した違いも出る —— 読む人が判定): {len(v)}")
    for b, d in sorted(v.items(), key=lambda x: sorted(x[0])):
        print(f"## {'・'.join(sorted(b))}")
        for s, ks in sorted(d.items(), key=lambda x: -len(x[1])):
            print(f"- 「{s}」: {', '.join('§' + k for k in ks)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
