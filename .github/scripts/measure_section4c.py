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
  4. 内部の `Section N.M` / `Sections N.M` 参照がすべて実在する条を指す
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

from _lib_descriptor_references import descriptor_references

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


def internal_references(text: str, known_clauses: set[str] | None = None) -> tuple[list[str], list[str]]:
    """列挙を最後まで読み、同じ節の条番号の範囲を展開する。展開しない範囲は未測定として返す。"""
    # 参照に続く「, 2026-11-30」の日付を節の範囲へ取り込まない。
    number = r"(?!\d{4}-\d{2}-\d{2})\d+(?:\.\d+)?(?:\([a-z]+\))*(?![\dA-Za-z]|\.\d)"
    head = r"(?:\bSections?\s+|§\s*)"
    join = r"(?:,\s*(?:(?:and|or)\s+)?|[、・/]\s*|\s+(?:and|or|to|through)\s+|\s*[〜～–-]\s*)"
    groups = re.finditer(rf"{head}({number}(?:{join}(?:{head})?{number})*)", text, re.I)
    found, unmeasured = [], []
    for group in groups:
        value = group.group(1)
        found.extend(re.findall(r"\d+\.\d+", value))
        for span in re.finditer(rf"({number})\s*(?:to|through|[〜～–-])\s*(?:{head})?({number})", value, re.I):
            first, last = (re.sub(r"\(.*", "", x) for x in span.groups())
            if "." not in first or "." not in last:
                if known_clauses is None:
                    if "." in first or "." in last:
                        unmeasured.append(span.group(0))
                    continue  # §4c は節全体の参照を件数に含めない。
                a = tuple(map(int, first.split("."))) if "." in first else (int(first), 0)
                b = tuple(map(int, last.split("."))) if "." in last else (int(last) + 1, 0)
                if a > b:
                    unmeasured.append(span.group(0))
                else:
                    found.extend(c for c in known_clauses if a < tuple(map(int, c.split("."))) < b)
                continue
            a, b = [tuple(map(int, x.split("."))) for x in (first, last)]
            if a > b:
                unmeasured.append(span.group(0))
            elif a[0] != b[0]:
                if known_clauses is None:
                    unmeasured.append(span.group(0))
                else:
                    found.extend(c for c in known_clauses if a < tuple(map(int, c.split("."))) < b)
            else:
                found.extend(f"{a[0]}.{i}" for i in range(a[1] + 1, b[1]))
    return found, unmeasured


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
    occurrences, unmeasured = internal_references(" ".join(body.split()))
    refs, occ = set(occurrences), len(occurrences)
    dangling = sorted(r for r in refs if r not in clauses)

    # 6. 義務語
    deontic = {w: len(re.findall(r"\b%s\b" % w, body)) for w in ("shall", "must")}

    # 記述子が存在するなら、表を出す前に読む。壊れた clause を「0 件・未解決 0」にしない。
    md = LIC / f"ACD-{ver}.machine.json"
    try:
        cited = descriptor_references(json.loads(md.read_text(encoding="utf-8")), ver) if md.exists() else None
    except (OSError, ValueError) as exc:
        print(f"ERROR: 記述子の参照を測れない: {exc}", file=sys.stderr)
        return 2

    print(f"ACD-{ver}  ({path.relative_to(ROOT)})")
    print(f"  1. defined terms: {len(terms)} (§{terms[0][0]}–§{terms[-1][0]}), unused: {len(unused)}"
          + (f" {unused}" if unused else "")
          + (f", fewest uses: {min(uses.values())} ({', '.join(t for t, n in uses.items() if n == min(uses.values()))})" if uses else ""))
    contiguous = sections == list(range(1, len(sections) + 1))
    print(f"  2. sections: {len(sections)}, numbered 1–{len(sections)} without a gap: {'yes' if contiguous else 'NO ' + str(sections)}")
    print(f"  3. non-ASCII bytes: {sum(1 for b in raw if b > 127)}")
    print(f"  4. internal references: {occ} ({len(refs)} clauses), unresolved: {len(dangling)}" + (f" {dangling}" if dangling else ""))
    if unmeasured:
        print(f"  4. ranges requiring review (not fully measured): {unmeasured}")
    # 1.5 は authoritative を使わず This English text prevails... と直接定める。
    # 翻訳に求める表示の文 (states that the English text prevails) は正文規則そのものではない。
    al = [k for k, v in flat.items() if authoritative_language_clause(v)]
    print(f"  5. authoritative language clause: {', '.join('§' + k for k in al) or 'none'}")
    print(f"  6. in the terms: shall {deontic['shall']} / must {deontic['must']}  (after the separator line; the status block is excluded)")
    print(f"  7. clauses: {len(clauses)}, words: {len(body.split())} (terms) / {len(text.split())} (whole file, including any status block)")
    if cited is not None:
        bad = sorted({c for c in cited if c not in clauses})
        print(f"  8. descriptor clause references: {len(cited)}, not in the text: {len(bad)}" + (f" {bad}" if bad else ""))
    else:
        print(f"  8. descriptor {md.name} does not exist yet (it is made when the version is fixed)")
    return 1 if unmeasured else 0


if __name__ == "__main__":
    # --help は本処理を走らせずに docstring を出して終わる (2026-11-30・d7: 25 本の道具が --help で本処理を走らせていた —— 書き込む道具も含む)
    import sys as _sys_help
    if any(_a in ("-h", "--help") for _a in _sys_help.argv[1:]):
        print(__doc__ or 'measure_section4c.py (docstring なし)')
        _sys_help.exit(0)
    raise SystemExit(main())
