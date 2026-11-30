#!/usr/bin/env python3
"""renumber_refs.py — 提出対象を替える日に、ドシエの条番号を CLAUSE-MAP で書き換える下書き（1 対 1 の引用だけを直し、残りを名指す）。

**なぜ在るか (2026-11-24・議題 20)**: 1.5 は番号を総替えした。提出対象を 1.4 から 1.5 へ替えると、入口・材料・想定問答の約 2,000 の
条番号が別の条を指す。手で直すと、1 対 1 の行で写し間違え、1 対 n の行で判断を落とす。

**何をするか**: 引用を 5 つに分ける。
  one       —— 対応表の行き先が 1 つ。`--apply` が書き換えるのはこれだけ
  many      —— 行き先が 2 つ以上（どの条の話かは文を読んで決める）
  gone      —— 行き先が無い（— の行）。文そのものを見直す
  versioned —— 同じ文の手前で版を名乗っている（「1.0 の §15.5」「ACD-1.4 §8.4」）。その版の番号なので動かさない
  quoted    —— *"…"* の引用・`…`・行頭の fenced block の中。本文の語なので動かさない（引用そのものが新しい本文に在るかは 470b / 470c が照らす）
**判断しないもの**: 条の中身が変わった文（"§8.2 は報復条項が無いことを述べる" の言い換え）。番号だけが正しく文が偽、は人が読む。

使い方 (CI では回さない):
    python3 .github/scripts/renumber_refs.py 1.4 1.5 LICENSES/ADOPTING.md …          # 分類と下書き
    python3 .github/scripts/renumber_refs.py 1.4 1.5 --apply LICENSES/ADOPTING.md …  # one だけを書き換える
終了コード: many か gone が残れば 1、無ければ 0、対応表を読めなければ 2。
"""
from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path

if sys.version_info < (3, 10):
    print("ERROR: renumber_refs.py requires Python 3.10+ (got %d.%d)" % sys.version_info[:2])
    sys.exit(1)

ROOT = Path(__file__).resolve().parents[2]
NUMBER = r"\d{1,2}\.\d{1,2}(?![\dA-Za-z]|\.\d)"
REF = re.compile(r"(?P<head>§\s?|[Ss]ections?\s)(?P<num>" + NUMBER + r")(?P<sub>\([a-z]\))?"
                 r"(?P<more>(?:\s*(?:[,、・/]\s*(?:and|or)?|and|or|to|through|[〜～–—-])\s*"
                 r"(?:(?:§|[Ss]ections?)\s*)?" + NUMBER + r"(?:\([a-z]\))?)+)?")
FILE_BEFORE = re.compile(r"\.md(?:#[^\s`)]*)?`?\]?\)?\s*$")
OTHER = re.compile(r"(?:Apache(?:-2\.0)?|GPL(?:v?\d)?|AGPL|LGPL|MPL|EPL|CDDL|CC0|CC BY|OHL|CERN|UPL|Blue ?Oak|MIT|BSD|Unlicense|OSAID|OSD|EUPL|"
                   r"PSF|Artistic|Mulan|OpenMDW|ModelGo|PolyForm|17 U\.S\.C\.|UrhG|BGB|CDPA|Copyright Act|著作権法|民法|Directive)"
                   r"(?:[- ]v?\d+(?:\.\d+)*)?[^§.。|]{0,12}$")
FOREIGN = re.compile(r"(?:\bArt(?:icle)?\.?\s?\d+[a-z]?|\bLei\s[\d.]+[^§]{0,12}|\bs\.\s?\d+\w*(?:\(\d+\))?|\d+\s*条(?:\s*\d+\s*項)?)\s*$")
SELF = re.compile(r"^[^.。]{0,6}(?:above|below|of this (?:file|document|page)|上記|前述|後述|以下|この文書|本書)")
# 版の名乗り: ACD-1.4 / 1.0 の / 1.0 §… / 1.0's / in 1.3 / ACD-1.0 to ACD-1.4。文の切れ目 (。 . ; | と改行) までしか効かない
VERSION = re.compile(r"(?:ACD-1\.\d|(?<![\d.§])1\.\d(?=\s*(?:の|は|で|から|まで|§|'s|'s|草案|draft|\)|,| §| to| and| Section)))")
BREAK = re.compile(r"[。;|]|(?<=[a-z)])\.\s")


def load_map(prev: str, cur: str) -> dict[str, list[str]]:
    p = ROOT / "LICENSES" / f"CLAUSE-MAP-{prev}-{cur}.tsv"
    if not p.exists():
        print(f"{p.name} が無い", file=sys.stderr)
        sys.exit(2)
    out: dict[str, list[str]] = {}
    for line in p.read_text(encoding="utf-8").splitlines():
        c = line.split("\t")
        m = re.match(r"(\d+\.\d+)(\([a-z]\))?", c[0])
        if not m or len(c) < 2:
            continue
        # "5.2(a)" は段の行き先、"5.2 末段" のような行は条全体の行き先にも足す
        key = m.group(0) if m.group(2) else m.group(1)
        out.setdefault(key, []).extend(x for x in re.findall(r"\d+\.\d+(?:\([a-z]\))?", c[1]))
        if m.group(2):
            out.setdefault(m.group(1), []).extend(x for x in re.findall(r"\d+\.\d+(?:\([a-z]\))?", c[1]))
    if not out:
        print(f"{p.name} から行を 1 つも読めない", file=sys.stderr)
        sys.exit(2)
    return out


def spans_to_skip(line: str) -> list[tuple[int, int]]:
    return [m.span() for m in re.finditer(r'\*"[^"]*"\*|`[^`]*`|"[^"]{20,}"|“[^”]*”', line)]


def external_reference(line: str, match: re.Match) -> bool:
    """ACD の対応表を別のライセンス・法令・文書の番号へ適用しない。

    >>> text = "Apache-2.0 §4.2 requires preservation."
    >>> external_reference(text, REF.search(text))
    True
    >>> text = "MPL-2.0 Section 2.1 grants rights."
    >>> external_reference(text, REF.search(text))
    True
    >>> text = "`review-readings.md` §1.3 explains this."
    >>> external_reference(text, REF.search(text))
    True
    >>> text = "§1.3 defines You."
    >>> external_reference(text, REF.search(text))
    False
    >>> REF.search("§1.3a or §1.300") is None
    True
    >>> REF.search("See §1.3.").group("num")
    '1.3'
    >>> REF.search("Section 1.3.1") is None
    True
    >>> REF.search("Sections 1.2–1.4").group("more")
    '–1.4'
    >>> REF.search("§1.2, §1.3, and §1.4").group("more")
    ', §1.3, and §1.4'
    """
    before = line[max(0, match.start() - 80):match.start()]
    after = line[match.end():match.end() + 40]
    return bool(FILE_BEFORE.search(before) or OTHER.search(before) or FOREIGN.search(before) or SELF.search(after))


def classify(line: str, m: re.Match, cmap: dict[str, list[str]], skip: list[tuple[int, int]]) -> tuple[str, list[str]]:
    key = m.group("num") + (m.group("sub") or "")
    to = cmap[key] if key in cmap else cmap.get(m.group("num"))
    if to is None:
        return "other", []          # 対応表に無い番号 (ドシエの節 §1.206 など) は条の引用ではない
    if external_reference(line, m):
        return "other", []
    if any(a <= m.start() < b for a, b in skip):
        return "quoted", []
    start = max([x.end() for x in BREAK.finditer(line[:m.start()])] + [0])
    if VERSION.search(line[start:m.start()]):
        return "versioned", []
    uniq = list(dict.fromkeys(to))
    if not uniq:
        return "gone", []
    if m.group("more"):
        return "many", uniq         # 列 (Sections 5.1 and 5.2) は、番号の間の語ごと組み替わりうる
    return ("one", uniq) if len(uniq) == 1 else ("many", uniq)


def fenced_line_flags(lines: list[str]):
    """行頭0〜3空白の fenced block を保護する。閉じなければ文書末尾まで。"""
    fence = None
    for line in lines:
        protected = fence is not None
        mark = re.match(r"^ {0,3}(~{3,}|`{3,})(.*)$", line)
        if mark:
            token, rest = mark.groups()
            if fence:
                if token[0] == fence[0] and len(token) >= fence[1] and not rest.strip(" \t"):
                    fence = None
            elif token[0] != "`" or "`" not in rest:
                fence = (token[0], len(token))
                protected = True
        yield protected


def fences_selftest() -> int:
    """一時文書を実 run へ渡す。引用の保持と、その前後の通常参照の変換を同時に確認する。"""
    import contextlib
    import io
    import tempfile
    bt = chr(96)
    f3 = bt * 3
    f4 = bt * 4
    f5 = bt * 5
    inside = 'Section 8.4 is quoted here.\n'
    prose = 'Section 1.3 defines You.\n'
    mapped = 'Section 1.2 defines You.\n'
    cases = [
        ('backticks', prose + f3 + 'text\n' + inside + f3 + '\n' + prose,
         mapped + f3 + 'text\n' + inside + f3 + '\n' + mapped),
        ('tildes', prose + '~~~\n' + inside + '~~~\n' + prose,
         mapped + '~~~\n' + inside + '~~~\n' + mapped),
        ('indented fences', prose + '   ' + f3 + 'text\n' + inside + ' ' + f3 + '\n' + prose,
         mapped + '   ' + f3 + 'text\n' + inside + ' ' + f3 + '\n' + mapped),
        ('short internal fence', f4 + '\n' + inside + f3 + '\n' + inside + f4 + '\n' + prose,
         f4 + '\n' + inside + f3 + '\n' + inside + f4 + '\n' + mapped),
        ('longer closing fence', f3 + '\n' + inside + f5 + '\n' + prose,
         f3 + '\n' + inside + f5 + '\n' + mapped),
        ('non-breaking space is not a closer', f3 + '\n' + inside + f3 + '\u00a0\n' + inside + f3 + '\n' + prose,
         f3 + '\n' + inside + f3 + '\u00a0\n' + inside + f3 + '\n' + mapped),
        ('space and tab closer', f3 + '\n' + inside + f3 + ' \t\n' + prose,
         f3 + '\n' + inside + f3 + ' \t\n' + mapped),
        ('different marker', f3 + '\n' + inside + '~~~\n' + inside + f3 + '\n' + prose,
         f3 + '\n' + inside + '~~~\n' + inside + f3 + '\n' + mapped),
        ('text is not a closer', f3 + '\n' + inside + f3 + ' not closing\n' + inside + f3 + '\n' + prose,
         f3 + '\n' + inside + f3 + ' not closing\n' + inside + f3 + '\n' + mapped),
        ('unclosed', prose + f3 + '\n' + inside, mapped + f3 + '\n' + inside),
        ('ordinary prose', prose, mapped),
        ('inline code preserved', bt + 'Section 8.4' + bt + '\n' + prose,
         bt + 'Section 8.4' + bt + '\n' + mapped),
        ('invalid backtick info', f3 + 'invalid' + bt + '\n' + prose,
         f3 + 'invalid' + bt + '\n' + mapped),
        ('tilde info with backtick', '~~~' + bt + '\n' + inside + '~~~\n' + prose,
         '~~~' + bt + '\n' + inside + '~~~\n' + mapped),
    ]
    bad = []
    with tempfile.TemporaryDirectory() as td:
        path = Path(td) / "literal.md"
        for name, before, expected in cases:
            path.write_text(before, encoding="utf-8")
            with contextlib.redirect_stdout(io.StringIO()):
                run(path, {"1.3": ["1.2"], "8.4": ["2.3(b)"]}, True)
            if path.read_text(encoding="utf-8") != expected:
                bad.append(name)
    print(f"fenced-block self-test: {len(cases) - len(bad)} passed / {len(cases)}")
    for error in bad:
        print(error, file=sys.stderr)
    return int(bool(bad))


def run(path: Path, cmap: dict[str, list[str]], apply: bool) -> Counter:
    n, out = Counter(), []
    lines = path.read_text(encoding="utf-8").split("\n")
    for i, (line, fenced) in enumerate(zip(lines, fenced_line_flags(lines)), 1):
        skip, edits = ([(0, len(line))] if fenced else spans_to_skip(line)), []
        for m in REF.finditer(line):
            kind, to = classify(line, m, cmap, skip)
            n[kind] += 1
            if kind == "one":
                edits.append((m.start("num"), m.end("sub") if m.group("sub") else m.end("num"), to[0]))
            if kind in ("many", "gone"):
                print(f"  {path.name}:{i} [{kind}] §{m.group('num')}{m.group('sub') or ''} → {' / '.join('§' + t for t in to) or '—'}  "
                      f"…{line[max(0, m.start() - 40):m.end() + 30].strip()}…")
        for a, b, t in reversed(edits):
            line = line[:a] + t + line[b:]
        out.append(line)
    if apply and n["one"]:
        path.write_text("\n".join(out), encoding="utf-8")
    print(f"{path.name}: one {n['one']}{' (書き換えた)' if apply and n['one'] else ''}・many {n['many']}・gone {n['gone']}・"
          f"versioned {n['versioned']}・quoted {n['quoted']}")
    return n


def main(argv: list[str]) -> int:
    if argv == ["--self-test-fences"]:
        return fences_selftest()
    args = [a for a in argv if not a.startswith("--")]
    if "-h" in argv or "--help" in argv or len(args) < 3:
        print(__doc__)
        return 0 if ("-h" in argv or "--help" in argv) else 2
    cmap, total = load_map(args[0], args[1]), Counter()
    for f in args[2:]:
        total += run(Path(f), cmap, "--apply" in argv)
    print(f"合計: one {total['one']}・many {total['many']}・gone {total['gone']}・versioned {total['versioned']}・quoted {total['quoted']}")
    return 1 if total["many"] or total["gone"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
