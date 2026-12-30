#!/usr/bin/env python3
"""measure_section4c.py — 提出パケット §4c の「機械で確かめたこと」を、任意の版について測り直す。

**なぜ在るか。** `ACD-1.0.submission-reference.md` §4c は「弁護士が読んでいない」への答えとして、
機械で確かめられる性質を数字で並べ、**後継版も同じ機械監査を通る**ことを 1 行で主張する。その行は
版を確定するたびに手で測り直していた (§0.13・portfolio-25 の依頼で 2026-11-01 に道具化)。
Check 460 face (n) は §4c の数値を **1.0** について強制するが、出す版は 1.0 とは限らない。

**測るもの** (§4c の行と同じ順):
  1. 定義語: 数・§1 以外の定義・未使用 (定義した条の外での出現回数の最小値)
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

import pathlib
import re
import sys

from _lib_descriptor_json import loads_descriptor
from _lib_descriptor_references import descriptor_references

from measure_quote_drift import _current_draft_version as current_draft_version

ROOT = pathlib.Path(__file__).resolve().parents[2]
LIC = ROOT / "LICENSES"
ITEM = r"\d+(?:\.\d+)+(?:\([a-z]\))?(?![\dA-Za-z]|\.\d)"
REFERENCES = re.compile(r"\bSections?\s+(" + ITEM
                        + r"(?:\s*(?:,\s*(?:and|or)?|and|or|to|through|[–—-])\s*(?:Sections?\s+)?" + ITEM + r")*)")


def reference_targets(text: str, clauses: dict[str, str]) -> list[str]:
    """列と範囲の全対象を返す。範囲の中間が本文から消えていても照合する。

    >>> reference_targets('Sections 1.1, 1.2, and 9.9.', {})
    ['1.1', '1.2', '9.9']
    >>> reference_targets('Sections 1.1 to 1.3 apply.', {'1.1': '', '1.3': ''})
    ['1.1', '1.2', '1.3']
    >>> reference_targets('Sections 1.1(a) through 1.1(c).', {})
    ['1.1(a)', '1.1(b)', '1.1(c)']
    >>> reference_targets('Section 1.2.3 applies. See Section 1.2.', {})
    ['1.2.3', '1.2']
    >>> reference_targets('Sections 1.1 to 2.2.', {'1.1': '', '1.3': '', '2.2': ''})
    ['1.1', '1.2', '1.3', '2.1', '2.2']
    """
    out = []
    for match in REFERENCES.finditer(" ".join(text.split())):
        tokens = list(re.finditer(ITEM, match.group(1)))
        out.append(tokens[0].group())
        for first, last in zip(tokens, tokens[1:]):
            gap = match.group(1)[first.end():last.start()]
            if not re.search(r"\b(?:to|through)\b|[–—-]", gap):
                out.append(last.group())
                continue
            a = re.fullmatch(r"(\d+)\.(\d+)(?:\(([a-z])\))?", first.group())
            b = re.fullmatch(r"(\d+)\.(\d+)(?:\(([a-z])\))?", last.group())
            if not a or not b:
                raise ValueError(f"範囲の条番号を読めない: {first.group()} to {last.group()}")
            lo, hi = tuple(map(int, a.group(1, 2))), tuple(map(int, b.group(1, 2)))
            if lo == hi and a[3] and b[3] and a[3] <= b[3]:
                out.extend(f"{a[1]}.{a[2]}({chr(c)})" for c in range(ord(a[3]) + 1, ord(b[3]) + 1))
            elif not a[3] and not b[3] and lo <= hi:
                for section in range(lo[0], hi[0] + 1):
                    start = lo[1] if section == lo[0] else 1
                    end = hi[1] if section == hi[0] else max(
                        [int(k.split('.')[1]) for k in clauses if int(k.split('.')[0]) == section] or [start])
                    out.extend(f"{section}.{minor}" for minor in range(start, end + 1)
                               if (section, minor) != lo)
            else:
                raise ValueError(f"範囲を一意に展開できない: {first.group()} to {last.group()}")
    return out


def resolved_reference(target: str, clauses: dict[str, str]) -> bool:
    r"""段を名指す参照は、親条だけでなく実際の段を照合する。

    >>> cs = {'1.2': 'A grant.\n       (a) First paragraph.\n'}
    >>> [resolved_reference(t, cs) for t in ('1.2', '1.2(a)', '1.2(z)', '1.2.3')]
    [True, True, False, False]
    """
    m = re.fullmatch(r"(\d+\.\d+)(?:\(([a-z])\))?", target)
    return bool(m and m[1] in clauses and (not m[2] or re.search(r"(?m)^[ \t]+\(" + m[2] + r"\)\s", clauses[m[1]])))


def _path(ver: str) -> pathlib.Path:
    p = LIC / f"ACD-{ver}.txt"
    return p if p.exists() else LIC / f"ACD-{ver}-DRAFT.txt"


def _current_draft_version() -> str:
    return current_draft_version(LIC)


def internal_references(text: str, known_clauses: set[str] | None = None) -> tuple[list[str], list[str]]:
    """列挙を最後まで読み、同じ節の条番号の範囲を展開する。展開しない範囲は未測定として返す。

    >>> internal_references("EPTL §11-3.1 and §11-3.2(a)(1) govern; see §5.1-5.3.")
    (['5.1', '5.3', '5.2'], [])
    >>> internal_references("Sections 5.1 to 5.3")
    (['5.1', '5.3', '5.2'], [])
    """
    # 参照に続く「, 2026-11-30」の日付を節の範囲へ取り込まない。
    number = r"(?!\d{4}-\d{2}-\d{2})\d+(?:\.\d+)?(?:\([a-z]+\))*(?![\dA-Za-z]|\.\d)"
    head = r"(?:\bSections?\s+|§\s*)"
    join = r"(?:,\s*(?:(?:and|or)\s+)?|[、・/]\s*|\s+(?:and|or|to|through)\s+|\s*[〜～–-]\s*)"
    groups = re.finditer(rf"{head}({number}(?:{join}(?:{head})?{number})*)", text, re.I)
    found, unmeasured = [], []
    for group in groups:
        value = group.group(1)
        # 法令の条番号 (「EPTL §11-3.1」「§11-3.2(a)(1)」: 空白の無いハイフンの左が整数・右が N.M) は ACD の条でも範囲でもない
        #   (2026-12-02・統合の観測: QFC-LAW のニューヨークの段で 11 → 3.1 の範囲と読んで未測定の ValueError を出し、
        #   しかも 3.1 を ACD の §3.1 の引用に数えていた)。群ごと読まない
        if re.match(r"\d+-\d+\.\d+", value):
            continue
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


def numbered_clauses(body: str) -> dict[str, str]:
    r"""同じ番号への参照は繰り返せるが、参照先の条は一つに定まる必要がある。

    >>> numbered_clauses("  1.1  See Section 1.2.\n  1.2  See Section 1.2.")
    {'1.1': 'See Section 1.2.\n', '1.2': 'See Section 1.2.'}
    >>> numbered_clauses("  8.1  No patent rights.\n  8.1  A patent grant.")
    Traceback (most recent call last):
    ...
    ValueError: 条番号 §8.1 が重複
    >>> numbered_clauses("  8.1\n  8.1  A patent grant.")
    Traceback (most recent call last):
    ...
    ValueError: 条番号 §8.1 が重複
    """
    # 番号の後で空白を読み進めると、空の条に続く次の条の字下げまで消える。
    heading = r"^  (\d+\.\d+)(?=\s|\Z)"
    clauses = {}
    for match in re.finditer(heading + r"(.*?)(?=" + heading + r"|^\d+\.\s|\Z)", body, re.M | re.S):
        number = match[1]
        if number in clauses:
            raise ValueError(f"条番号 §{number} が重複")
        clauses[number] = match[2].lstrip()
    return clauses


def main() -> int:
    ver = sys.argv[1] if len(sys.argv) > 1 else _current_draft_version()
    path = _path(ver)
    if not path.exists():
        raise SystemExit(f"ERROR: {path.relative_to(ROOT)} does not exist")
    raw = path.read_bytes()
    text = raw.decode("utf-8")
    sep = "\n" + "-" * 80 + "\n"
    body = text.split(sep, 1)[1] if sep in text else text
    body = re.split(r"(?m)^END OF TERMS\b", body, maxsplit=1)[0]

    try:
        clauses = numbered_clauses(body)
    except ValueError as exc:
        print(f"STOP: {exc}", file=sys.stderr)
        return 2
    sections = [int(n) for n in re.findall(r"^(\d+)\. [A-Z]", body, re.M)]
    if not clauses or not sections:
        print("STOP: 番号付きの節と条を読めない。空の本文を監査結果にしない", file=sys.stderr)
        return 2

    # 1. 定義語
    terms = [(num, term) for num, clause in clauses.items()
             for term in re.findall(r'"([^"]+)"\s+means\b', clause)]
    elsewhere = [f"§{num} {term}" for num, term in terms if not num.startswith("1.")]
    flat = {k: " ".join(v.split()) for k, v in clauses.items()}
    uses = {}
    for num, term in terms:
        outside = " ".join(v for k, v in flat.items() if k != num)
        # 定義の先頭の冠詞だけは文頭で大文字になる (1.5: "The Steward" / the Steward)。
        pattern = r"[Tt]he " + re.escape(term[4:]) if term.startswith(("The ", "the ")) else re.escape(term)
        uses[term] = len(re.findall(r"\b" + pattern + r"\b", outside))
    unused = [t for t, n in uses.items() if n == 0]

    # 4. 内部参照
    try:
        targets = reference_targets(body, clauses)
    except ValueError as exc:
        print(f"STOP: 内部参照を測れない: {exc}", file=sys.stderr)
        return 2
    refs, occ = set(targets), len(targets)
    dangling = sorted(r for r in refs if not resolved_reference(r, clauses))

    # 6. 義務語
    deontic = {w: len(re.findall(r"\b%s\b" % w, body)) for w in ("shall", "must")}

    # 記述子が存在するなら、表を出す前に読む。壊れた clause を「0 件・未解決 0」にしない。
    md = LIC / f"ACD-{ver}.machine.json"
    try:
        cited = descriptor_references(loads_descriptor(md.read_text(encoding="utf-8")), ver) if md.exists() else None
    except (OSError, ValueError) as exc:
        print(f"ERROR: 記述子の参照を測れない: {exc}", file=sys.stderr)
        return 2

    print(f"ACD-{ver}  ({path.relative_to(ROOT)})")
    span = f"§{terms[0][0]}–§{terms[-1][0]}" if terms else "none"
    print(f"  1. defined terms: {len(terms)} ({span}), outside section 1: {len(elsewhere)}"
          + (f" {elsewhere}" if elsewhere else "") + f", unused: {len(unused)}"
          + (f" {unused}" if unused else "")
          + (f", fewest uses: {min(uses.values())} ({', '.join(t for t, n in uses.items() if n == min(uses.values()))})" if uses else ""))
    contiguous = sections == list(range(1, len(sections) + 1))
    print(f"  2. sections: {len(sections)}, numbered 1–{len(sections)} without a gap: {'yes' if contiguous else 'NO ' + str(sections)}")
    print(f"  3. non-ASCII bytes: {sum(1 for b in raw if b > 127)}")
    print(f"  4. internal references: {occ} ({len(refs)} distinct targets), unresolved: {len(dangling)}" + (f" {dangling}" if dangling else ""))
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
    return 0  # 展開できない範囲は reference_targets が ValueError で rc 2 にする


if __name__ == "__main__":
    # --help は本処理を走らせずに docstring を出して終わる (2026-11-30・d7: 25 本の道具が --help で本処理を走らせていた —— 書き込む道具も含む)
    import sys as _sys_help
    if any(_a in ("-h", "--help") for _a in _sys_help.argv[1:]):
        print(__doc__ or 'measure_section4c.py (docstring なし)')
        _sys_help.exit(0)
    raise SystemExit(main())
