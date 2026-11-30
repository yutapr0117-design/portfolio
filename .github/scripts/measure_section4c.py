#!/usr/bin/env python3
"""measure_section4c.py — 提出パケット §4c の「機械で確かめたこと」を、任意の版について測り直す。

**なぜ在るか。** `ACD-1.0.submission-reference.md` §4c は「弁護士が読んでいない」への答えとして、
機械で確かめられる性質を数字で並べ、**後継版も同じ機械監査を通る**ことを 1 行で主張する。その行は
版を確定するたびに手で測り直していた (§0.13・portfolio-25 の依頼で 2026-11-01 に道具化)。
Check 460 face (n) は §4c の数値を **1.0** について強制するが、出す版は 1.0 とは限らない。

**測るもの** (§4c の行と同じ順):
  1. 定義語: 数・すべて §1 にあること・未使用 0 (定義した条の外での出現回数の最小値)
  2. 節番号が 1〜N で連番
  3. 非 ASCII バイト 0
  4. 内部の Section(s) の列・範囲を展開し、節と条の参照がすべて実在する対象を指す
  5. authoritative language を定める条がある
  6. 本文 (区切り線より後・草案の状態ブロックを除く) の `shall` / `must` の数
  7. 条数・語数
  8. 記述子 (`ACD-<版>.machine.json`) があれば、その `clause` がすべて実在する

**Check ではない** —— 1.0 の値は Check 460 (n) / 441b / 441d が既に強制しており、ここは版を引数に
取って確定日に 1 コマンドで §4c の後継版の行を更新するための道具。

使い方:
    python3 .github/scripts/measure_section4c.py          # 現行草案
    python3 .github/scripts/measure_section4c.py 1.3      # 版を指定
"""
from __future__ import annotations

import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
LIC = ROOT / "LICENSES"


def _path(ver: str) -> pathlib.Path:
    p = LIC / f"ACD-{ver}.txt"
    return p if p.exists() else LIC / f"ACD-{ver}-DRAFT.txt"


def _current_draft_version() -> str:
    for p in sorted(LIC.glob("ACD-*-DRAFT.txt")):
        if "HAS BEEN FROZEN" not in p.read_text(encoding="utf-8").split("\n", 1)[0]:
            m = re.match(r"ACD-(\d+\.\d+)-DRAFT\.txt$", p.name)
            if m:
                return m.group(1)
    raise SystemExit("ERROR: no working draft found (an ACD-*-DRAFT.txt that is not a pointer)")


def internal_references(text: str, known_clauses=()) -> list[str]:
    """列・範囲の参照を順に返す。未知の番号も解決の検査へ渡す。

    >>> internal_references('Sections 2.5(d), 5.1, and 99.9 apply.')
    ['2.5', '5.1', '99.9']
    >>> internal_references('Section 2.5, 5, 8.6, or 12.2 applies.')
    ['2.5', '5', '8.6', '12.2']
    >>> internal_references('Sections 8.1 to 8.4 apply.')
    ['8.1', '8.2', '8.3', '8.4']
    >>> internal_references('Sections 3 through 5 apply.')
    ['3', '4', '5']
    >>> internal_references('Sections 1.2 to 2.2 apply.', {'1.2', '1.3', '2.1', '2.2'})
    ['1.2', '1.3', '2.1', '2.2']
    >>> internal_references('Sections 1.2 to 3.2 apply.', {'1.2', '1.3', '3.1', '3.2'})
    ['1.2', '1.3', '2', '3.1', '3.2']
    >>> internal_references('Section 2.3 applies. A separate value is 9.9.')
    ['2.3']
    >>> internal_references('The ratio is 2.3, and 9.9 is unrelated.')
    []
    """
    number = r"\d+(?:\.\d+)?(?![\dA-Za-z]|\.\d)"
    item = number + r"(?:\([a-z]\))?"
    group = re.compile(r"\bSections?\s+(" + item + r"(?:\s*(?:,\s*(?:and|or)?|and|or|to|through|[–—-])\s*"
                       r"(?:Sections?\s+)?" + item + r")*)")
    limits = {}
    for clause in known_clauses:
        chapter, sub = map(int, clause.split('.'))
        limits[chapter] = max(limits.get(chapter, 0), sub)
    out = []
    for match in group.finditer(' '.join(text.split())):
        tokens = list(re.finditer(item, match.group(1)))
        for i, token in enumerate(tokens):
            key = token.group(0).split('(', 1)[0]
            if i and re.search(r"\b(?:to|through)\b|[–—-]", match.group(1)[tokens[i - 1].end():token.start()]):
                first = tuple(map(int, tokens[i - 1].group(0).split('(', 1)[0].split('.')))
                last = tuple(map(int, key.split('.')))
                if len(first) == len(last) == 1:
                    out.extend(str(n) for n in range(first[0] + 1, last[0]))
                elif len(first) == len(last) == 2:
                    for chapter in range(first[0], last[0] + 1):
                        if first[0] < chapter < last[0] and chapter not in limits:
                            out.append(str(chapter))  # 節全体の欠落も未知の参照として照合へ渡す
                        lo = first[1] + 1 if chapter == first[0] else 1
                        hi = last[1] - 1 if chapter == last[0] else limits.get(chapter, 0)
                        out.extend(f'{chapter}.{n}' for n in range(lo, hi + 1))
            out.append(key)
    return out


def authoritative_language_clause(text: str) -> bool:
    """正文の言語を直接定める既知の文型を拾い、翻訳に求める表示と区別する。

    >>> authoritative_language_clause('English is the authoritative language of this Dedication.')
    True
    >>> authoritative_language_clause('This English text prevails over any translation.')
    True
    >>> authoritative_language_clause('a translation that states that the English text prevails')
    False
    >>> authoritative_language_clause('English translations are available.')
    False
    """
    return bool(re.search(r"English is the authoritative language|This English text prevails over any translation",
                          ' '.join(text.split())))


def main() -> int:
    ver = sys.argv[1] if len(sys.argv) > 1 else _current_draft_version()
    path = _path(ver)
    if not path.exists():
        raise SystemExit(f"ERROR: {path.relative_to(ROOT)} does not exist")
    raw = path.read_bytes()
    text = raw.decode("utf-8")
    sep = "\n" + "-" * 80 + "\n"
    body = text.split(sep, 1)[1] if sep in text else text

    clauses = dict(re.findall(r"^  (\d+\.\d+)\s+(.*?)(?=^  \d+\.\d+\s|^\d+\.\s|\Z)", body, re.M | re.S))
    sections = [int(n) for n in re.findall(r"^(\d+)\. [A-Z]", body, re.M)]

    # 1. 定義語
    terms = re.findall(r'^  (1\.\d+)\s+"([^"]+)"\s+means', body, re.M)
    flat = {k: " ".join(v.split()) for k, v in clauses.items()}
    alltext = " ".join(flat.values())
    uses = {}
    for num, term in terms:
        outside = alltext.replace(flat.get(num, ""), " ")
        uses[term] = len(re.findall(r"\b" + re.escape(term) + r"\b", outside))
    unused = [t for t, n in uses.items() if n == 0]

    # 4. 内部参照
    occurrences = internal_references(body, clauses)
    refs, occ = set(occurrences), len(occurrences)
    targets = set(clauses) | {str(n) for n in sections}
    dangling = sorted(r for r in refs if r not in targets)

    # 6. 義務語
    deontic = {w: len(re.findall(r"\b%s\b" % w, body)) for w in ("shall", "must")}

    print(f"ACD-{ver}  ({path.relative_to(ROOT)})")
    print(f"  1. defined terms: {len(terms)} (§{terms[0][0]}–§{terms[-1][0]}), unused: {len(unused)}"
          + (f" {unused}" if unused else "")
          + (f", fewest uses: {min(uses.values())} ({', '.join(t for t, n in uses.items() if n == min(uses.values()))})" if uses else ""))
    contiguous = sections == list(range(1, len(sections) + 1))
    print(f"  2. sections: {len(sections)}, numbered 1–{len(sections)} without a gap: {'yes' if contiguous else 'NO ' + str(sections)}")
    print(f"  3. non-ASCII bytes: {sum(1 for b in raw if b > 127)}")
    print(f"  4. internal references: {occ} ({sum('.' in r for r in refs)} clauses, {sum('.' not in r for r in refs)} sections), unresolved: {len(dangling)}" + (f" {dangling}" if dangling else ""))
    # 1.5 は authoritative を使わず This English text prevails... と直接定める。
    # 翻訳に求める表示の文 (states that the English text prevails) は正文規則そのものではない。
    al = [k for k, v in flat.items() if authoritative_language_clause(v)]
    print(f"  5. authoritative language clause: {', '.join('§' + k for k in al) or 'none'}")
    print(f"  6. in the terms: shall {deontic['shall']} / must {deontic['must']}  (after the separator line; the status block is excluded)")
    print(f"  7. clauses: {len(clauses)}, words: {len(body.split())} (terms) / {len(text.split())} (whole file, including any status block)")
    md = LIC / f"ACD-{ver}.machine.json"
    if md.exists():
        cited = []

        def walk(o):
            if isinstance(o, dict):
                for k, v in o.items():
                    if k == "clause" and isinstance(v, str):
                        cited.append(v)
                    else:
                        walk(v)
            elif isinstance(o, list):
                for v in o:
                    walk(v)

        walk(json.loads(md.read_text(encoding="utf-8")))
        bad = sorted({c for c in cited if c not in clauses})
        print(f"  8. descriptor clause references: {len(cited)}, not in the text: {len(bad)}" + (f" {bad}" if bad else ""))
    else:
        print(f"  8. descriptor {md.name} does not exist yet (it is made when the version is fixed)")
    return 0


if __name__ == "__main__":
    # --help は本処理を走らせずに docstring を出して終わる (2026-11-30・d7: 25 本の道具が --help で本処理を走らせていた —— 書き込む道具も含む)
    import sys as _sys_help
    if any(_a in ("-h", "--help") for _a in _sys_help.argv[1:]):
        print(__doc__ or 'measure_section4c.py (docstring なし)')
        _sys_help.exit(0)
    raise SystemExit(main())
