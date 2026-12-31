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
    python3 .github/scripts/renumber_refs.py 1.4 1.5 --list-versioned LICENSES/ADOPTING.md …  # 1.4 を名乗る versioned の行も並べる
**--list-versioned (2026-12-23・ドシエの依頼)**: versioned は数えるだけで行を出さなかった。出す版を替える日、変更前の版を名乗る
引用 (「ACD-1.4 の §8.4」) は動かさないのが正しいが、その版の条を名乗ったままでよいかは文ごとに読む (議題 146 の A の冊で 1.4 を
名乗る versioned は 446)。many / gone と同じ形で、変更前の版 (previous) を名乗る行だけを並べる。名乗る版は参照の手前で最も近い
名乗り (versioned_rows)。分類と終了コードは変えない。
同一ファイルはパス表記・symlink・hardlink が異なっても一度だけ処理する。別のファイルなら同じ内容でも両方を処理する。
終了コード: many か gone が残れば 1、無ければ 0、対応表又は入力集合を確認できなければ 2。
全入力文書を UTF-8 として読んでから分類・保存する。後の文書を読めないときは、前の文書も書き換えない。
"""
from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

from _lib_clause_map import read_clause_map

if sys.version_info < (3, 10):
    print("ERROR: renumber_refs.py requires Python 3.10+ (got %d.%d)" % sys.version_info[:2])
    sys.exit(1)

ROOT = Path(__file__).resolve().parents[2]
TOKEN = r"\d{1,2}\.\d{1,2}(?:\([a-z]\))?(?![0-9A-Za-z]|\.\d|\()"
ATOM = r"(?:" + TOKEN + r"|\([a-z]\)(?![0-9A-Za-z(]))"
REF = re.compile(r"(?P<head>§\s*|\b[Ss]ections?\s+)(?P<num>\d{1,2}\.\d{1,2})(?P<sub>\([a-z]\))?"
                 r"(?![0-9A-Za-z]|\.\d|\()(?P<more>(?:\s*(?:,\s*(?:and|or)?|、|・|and\b|or\b|to\b|through\b|〜|～|–|—|−|及び|および|-|/)"
                 r"\s*(?:§\s*|[Ss]ections?\s+)?" + ATOM + r")+)?")
FILE_BEFORE = re.compile(r"\.md(?:#[^\s`)]*)?`?\]?\)?\s*$")
DOC_TOKEN = r"\d+(?:\.\d+)*(?:\([a-z]\))?(?![0-9A-Za-z]|\.\d|\()"
DOC_REFS = re.compile(r"\.md(?:#[^\s`)]*)?`?\]?\)?\s*(?:§{1,2}\s*|[Ss]ections?\s+)" + DOC_TOKEN
                      + r"(?:\s*(?:,\s*(?:and|or)?|、|・|and\b|or\b|to\b|through\b|〜|～|–|—|−|及び|および|-|/)"
                      r"\s*(?:§{1,2}\s*|[Ss]ections?\s+)?(?:" + DOC_TOKEN + r"|\([a-z]\)(?![0-9A-Za-z(])))*")
OTHER = re.compile(r"(?<![A-Za-z0-9])(?P<instrument>Apache(?:-2\.0)?|GPL(?:v?\d)?|AGPL|LGPL|MPL|EPL|CDDL|CC0|CC BY|OHL|CERN|UPL|Blue ?Oak|MIT|BSD|Unlicense|OSAID|OSD|EUPL|"
                   r"PSF|Artistic|Mulan|OpenMDW|ModelGo|PolyForm|17 U\.S\.C\.|UrhG|BGB|CDPA|Copyright Act|著作権法|民法|Directive)"
                   r"(?![A-Za-z0-9])(?P<version>[- ]v?\d+(?:\.\d+)*)?(?P<context>[^§.。|]{0,12})$")
FOREIGN = re.compile(r"(?:\bArt(?:icle)?\.?\s?\d+[a-z]?|\bLei\s[\d.]+[^§]{0,12}|\bs\.\s?\d+\w*(?:\(\d+\))?|\d+\s*条(?:\s*\d+\s*項)?)\s*$")
SELF = re.compile(r"^[^.。]{0,6}(?:above|below|of this (?:file|document|page)|上記|前述|後述|以下|この文書|本書)")
# 版の名乗り: ACD-1.4 / 1.0 の / 1.0 §… / 1.0's / in 1.3 / ACD-1.0 to ACD-1.4。文の切れ目 (。 . ; | と改行) までしか効かない
VERSION = re.compile(r"(?:ACD-1\.\d|(?<![\d.§])1\.\d(?=\s*(?:の|は|で|から|まで|§|'s|'s|草案|draft|\)|,| §| to| and| Section)))")
BREAK = re.compile(r"[。;|]|(?<=[a-z)])\.\s|\n[ \t]*\n|\n(?=[ \t]*(?:#{1,6}\s|[-*+]\s|\d+[.)]\s))")


def load_map(prev: str, cur: str) -> dict[str, list[str]]:
    p = ROOT / "LICENSES" / f"CLAUSE-MAP-{prev}-{cur}.tsv"
    try:
        return read_clause_map(p)
    except (OSError, ValueError) as exc:
        print(f"対応表を読めない: {exc}", file=sys.stderr)
        sys.exit(2)



def distinct_input_paths(names: list[str]) -> list[Path]:
    """同じファイルを一度だけ移行する。相対名・symlink・hardlink でも同じ inode は同一入力。"""
    import stat
    paths, seen = [], set()
    for name in names:
        path = Path(name)
        info = path.stat()
        if not stat.S_ISREG(info.st_mode):
            raise ValueError(f"通常のファイルではない: {path}")
        identity = (info.st_dev, info.st_ino)
        if identity not in seen:
            seen.add(identity)
            paths.append(path)
    return paths


def inputs_selftest() -> int:
    """一時資料を実 main へ渡し、同じ入力へ対応表を二重適用しないことを照らす。"""
    import contextlib
    import io
    import os
    import tempfile
    from unittest.mock import patch
    labels = ("single", "duplicate", "relative", "symlink", "hardlink", "distinct", "dry", "unresolved", "missing")
    bad = []
    for label in labels:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "LICENSES").mkdir()
            (root / "LICENSES/CLAUSE-MAP-9.1-9.2.tsv").write_text("1.3\t1.2\tfirst hop\n1.2\t1.5\tsecond hop\n2.3\t4.1 4.2\tmanual review\n", encoding="utf-8")
            first = root / "submission.md"
            before = "Section 1.3 defines the Work.\n" + ("Section 2.3 needs review.\n" if label == "unresolved" else "")
            first.write_text(before, encoding="utf-8")
            names = [str(first)]
            if label in ("duplicate", "dry", "unresolved"):
                names.append(str(first))
            elif label == "relative":
                names.append(os.path.relpath(first))
            elif label in ("symlink", "hardlink", "distinct"):
                second = root / "second.md"
                if label == "symlink":
                    second.symlink_to(first)
                elif label == "hardlink":
                    os.link(first, second)
                else:
                    second.write_text(before, encoding="utf-8")
                names.append(str(second))
            elif label == "missing":
                names.append(str(root / "missing.md"))
            output = io.StringIO()
            with patch.dict(globals(), {"ROOT": root}), contextlib.redirect_stdout(output), contextlib.redirect_stderr(io.StringIO()):
                code = main(["9.1", "9.2", *([] if label == "dry" else ["--apply"]), *names])
            expected = before if label in ("dry", "missing") else before.replace("Section 1.3", "Section 1.2")
            total = re.search(r"合計: one (\d+)・many (\d+)", output.getvalue())
            counts = label == "missing" or (total and tuple(map(int, total.groups())) == (2 if label == "distinct" else 1, int(label == "unresolved")))
            if code != (2 if label == "missing" else int(label == "unresolved")) or not counts or any(p.read_text(encoding="utf-8") != expected for p in root.glob("*.md")):
                bad.append(label)
    print(f"input-identity self-test: {len(labels) - len(bad)} passed / {len(labels)}")
    for label in bad:
        print(label, file=sys.stderr)
    return int(bool(bad))


def spans_to_skip(line: str) -> list[tuple[int, int]]:
    """先に fence 全体を取る。長い閉じ fence と、未閉じの EOF までを含む。引用とインラインコードは、短い条番号だけの引用も含めて保存する。

    >>> spans_to_skip('See "§1.3" and §1.3.')
    [(4, 10)]
    """
    fences, opened, offset = [], None, 0
    for raw in line.splitlines(keepends=True):
        content = raw.rstrip("\r\n")
        if opened:
            start, fence = opened
            if re.fullmatch(r"[ \t]*" + re.escape(fence[0]) + "{" + str(len(fence)) + r",}[ \t]*", content):
                fences.append((start, offset + len(raw)))
                opened = None
        else:
            m = re.match(r"[ \t]*(`{3,}|~{3,})(.*)$", content)
            if m and (m[1][0] == "~" or "`" not in m[2]):
                opened = (offset, m[1])
        offset += len(raw)
    if opened:
        fences.append((opened[0], len(line)))
    spans, start = list(fences), 0
    spans.extend(m.span() for m in re.finditer(r"(?:\A|\n[ \t]*\n)(?:(?: {4}|\t)[^\n]*(?:\n|$))+", line))
    spans.extend(m.span(1) for m in re.finditer(r"\]\(([^()\s]+)\)", line))
    # 参照形式のリンク定義では、宛先の fragment は参照先が決めた番号。
    definition = re.compile(r"(?m)^ {0,3}\[[^\]\r\n]+\]:[ \t]*(?:\r?\n[ \t]*)?(<[^>\r\n]+>|\S+)")
    spans.extend(m.span(1) for m in definition.finditer(line))
    inline = re.compile(r'\*"[^"]*"\*|(?<!`)(`+)(?!`)[\s\S]*?(?<!`)\1(?!`)|"[^"]*"|“[^”]*”|「[^」]*」|『[^』]*』')
    for a, b in [*fences, (len(line), len(line))]:
        spans.extend((start + m.start(), start + m.end()) for m in inline.finditer(line[start:a]))
        start = b
    return sorted(spans)


def document_reference(line: str, match: re.Match) -> bool:
    """文書の参照列では、先頭が長い節番号でも後続の条番号を ACD へ移さない。"""
    return any(m.start() <= match.start() < m.end() for m in DOC_REFS.finditer(line))


def other_instrument_reference(before: str) -> bool:
    """別文書の名は単語で照合し、ACD の主語や OSD の対応付けへ移った後には掛けない。"""
    match = OTHER.search(before)
    if not match:
        return False
    tail = (match["version"] or "") + match["context"]
    if re.search(r"\bACD\b|と(?:は)?(?:違い|異なり)", tail):
        return False
    if re.search(r"\b(?:Unlike|Compared (?:with|to))\s+$", before[:match.start()], re.I):
        return False
    if match["instrument"] == "OSD" and re.match(
            r"\s+\d+(?:\s*(?:and|or|[・,、/-])\s*\d+)*\s*(?::|=|に|と)", tail):
        return False
    return True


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
    return bool(document_reference(line, match) or FILE_BEFORE.search(before)
                or other_instrument_reference(before) or FOREIGN.search(before) or SELF.search(after)
                or re.match(r"\s+of\s+(?:the\s+)?(?:Apache|GPL|MPL|EPL|AGPL|LGPL|UPL)\b", after, re.I))


def local_edition(text: str, match: re.Match) -> str | None:
    """A local historical label wins over a version earlier in the sentence."""
    tail = text[match.end():match.end()+60]
    suffix = re.match(
        r"\s*(?:of\s+ACD-|[（(]\s*ACD-|(?:in|from)\s+(?:ACD-)?)"
        r"(1\.\d+)\b(?!\.\d)", tail, re.I)
    if suffix:
        return suffix[1]
    head = text[max(0, match.start()-45):match.start()]
    prefix = re.search(r"[（(]\s*(?:ACD-)?(1\.\d+)\s*[:：]\s*$", head, re.I)
    return prefix[1] if prefix else None


def classify(line: str, m: re.Match, cmap: dict[str, list[str]], skip: list[tuple[int, int]]) -> tuple[str, list[str]]:
    """単独で安全に移し替えられる引用かを判定する。

    >>> line = "§14.1(a)"
    >>> classify(line, REF.search(line), {"14.1": ["8.2(a)"]}, [])[0]
    'many'
    """
    key = m.group("num") + (m.group("sub") or "")
    to = cmap[key] if key in cmap else cmap.get(m.group("num"))
    if to is None:
        return "other", []          # 対応表に無い番号 (ドシエの節 §1.206 など) は条の引用ではない
    if external_reference(line, m):
        return "other", []
    if any(a <= m.start() < b for a, b in skip):
        return "quoted", []
    start = max([x.end() for x in BREAK.finditer(line[:m.start()])] + [0])
    if local_edition(line, m):
        return "versioned", []
    if VERSION.search(line[start:m.start()]):
        return "versioned", []
    uniq = list(dict.fromkeys(to))
    if not uniq:
        return "gone", []
    if m.group("sub") and key not in cmap:
        return "many", uniq  # 親の行だけでは、この段が行き先のどこに移ったか判断できない
    if m.group("sub") and key not in cmap:
        return "many", uniq  # The parent mapping does not establish where this paragraph moved.
    if m.group("more"):
        return "many", uniq         # 列 (Sections 5.1 and 5.2) は、番号の間の語ごと組み替わりうる
    return ("one", uniq) if len(uniq) == 1 else ("many", uniq)


def named_version(text: str, m: re.Match) -> str | None:
    """versioned と分類した参照が名乗る版。参照に付く版 (local_edition・from は開始版) を先に見て、無ければ同じ文の手前で最も近い名乗り。

    >>> t = "ACD-1.0 to ACD-1.4 §8.4 applies; §2.7 of ACD-1.0 does not."
    >>> [named_version(t, x) for x in REF.finditer(t)]
    ['1.4', '1.0']
    """
    explicit = local_edition(text, m)
    if explicit:
        return explicit
    start = max([x.end() for x in BREAK.finditer(text[:m.start()])] + [0])
    before = list(VERSION.finditer(text[start:m.start()]))
    return before[-1].group(0).removeprefix("ACD-") if before else None


def versioned_rows(text: str, cmap: dict[str, list[str]]) -> list[tuple[int, str | None, str]]:
    """versioned と分類した参照の (行, 名乗る版, 参照)。rewrite と同じ分類を使う (--list-versioned)。"""
    skip, rows = spans_to_skip(text), []
    for m in REF.finditer(text):
        if classify(text, m, cmap, skip)[0] == "versioned":
            rows.append((text.count("\n", 0, m.start()) + 1, named_version(text, m), m.group(0)))
    return rows


def rewrite(text: str, cmap: dict[str, list[str]]) -> tuple[str, Counter, list[tuple[int, str, str]]]:
    """折り返しを文脈の境界にせず、引用・版つき参照・複合参照をまとめて保護する。"""
    n, edits, unresolved = Counter(), [], []
    skip = spans_to_skip(text)
    for m in REF.finditer(text):
        kind, to = classify(text, m, cmap, skip)
        n[kind] += 1
        if kind == "one":
            edits.append((m.start("num"), m.end("sub") if m.group("sub") else m.end("num"), to[0]))
        if kind in ("many", "gone"):
            unresolved.append((text.count("\n", 0, m.start()) + 1, kind, m.group(0)))
    for a, b, replacement in reversed(edits):
        text = text[:a] + replacement + text[b:]
    return text, n, unresolved


def rewrite_regressions() -> list[str]:
    """安全に自動変更できる単独参照と、保護すべき実際の文脈を対で検査する。"""
    cmap = {"2.7": ["6.1"], "8.2": ["4.1"], "8.4": ["2.3(b)"], "5.2": ["5.1"], "5.2(c)": []}
    protected = ["§2.71", "§2.7(a)(ii)", "§8.2–8.4", "§8.2 or §8.4", "Sections 8.2 and\n8.4",
                 "§5.2(a)–(c)", "§5.2(a), (b), and (c)", "See [memo](memo.md#section) §2.7",
                 "ACD-1.0\n§8.4", "See `other.md` §2.7", "OSD §2.7", "~~~text\n§8.4\n~~~", "§5.2(c)",
                 "```markdown\n`§2.7`\n```", "~~~text\n§2.7\n~~~~", "~~~text\n§2.7",
                 "````text\n§2.7\n```\n§8.4", "```text\n§2.7", "`` `§2.7` ``",
                 "See [memo](memo.md) §1.206 and §2.7.", "See `memo.md#part` Sections 1.206 to §2.7.",
                 "See memo.md §1.206, §1.207, and\n§2.7."]
    protected.append("See [memo](memo.md#§2.7).")
    protected.append("[proof]: https://docs.example/terms#§2.7")
    protected.append("  [source]:\n  /archive#§2.7 'title'")
    protected.append("§2.7及び8.4")
    protected.append("See §2.7 of ACD-1.0.")
    protected.append("§2.7(b)")
    protected.append("Example:\n\n    §2.7")
    protected.append("See subsections 2.7 in the appendix.")
    protected.append("He wrote \"§2.7\".")
    protected.append("引用「§2.7」。")
    protected.append("§2.7−8.4")
    protected.append("Section 2.7 of Apache-2.0 applies.")
    bad = [s for s in protected if rewrite(s, cmap)[0] != s]
    for text, expected in [("§2.7 applies.", "§6.1 applies."),
                           ("ACD-1.0 §8.4.\n\n§2.7 applies.", "ACD-1.0 §8.4.\n\n§6.1 applies."),
                           ("```text\n§2.7\n````\n§2.7 applies.", "```text\n§2.7\n````\n§6.1 applies."),
                           ("See [memo](memo.md) §1.206. §2.7 applies.", "See [memo](memo.md) §1.206. §6.1 applies.")]:
        if rewrite(text, cmap)[0] != expected:
            bad.append(text)
    sample = "[proof]: /terms#§2.7\n\nSee §2.7."
    if rewrite(sample, cmap)[0] != "[proof]: /terms#§2.7\n\nSee §6.1.":
        bad.append(sample)
    if rewrite("§5.2(c)", cmap)[1]["gone"] != 1:
        bad.append("empty subclause mapping must remain gone")
    # --list-versioned: 名乗る版は最も近い名乗り。後ろの「of ACD-1.N」が先 (2026-12-23)
    got = versioned_rows("ACD-1.0 to ACD-1.4 §8.4 applies; §2.7 of ACD-1.0 does not.\n§2.7 applies.", cmap)
    if got != [(1, "1.4", "§8.4"), (1, "1.0", "§2.7")]:
        bad.append(f"versioned_rows: {got}")
    # Real forms in submission-osd.md, submission-reference.md and FAQ-2.md.
    route = {"1.2": ["1.5"], "1.3": ["1.2"], "1.4": ["1.3"], "2.1": ["1.2"]}
    pairs = [
        ("§1.3 (§1.2 in 1.0)", "§1.2 (§1.2 in 1.0)"),
        ("Section 1.4 (1.0: Section 1.3)", "Section 1.3 (1.0: Section 1.3)"),
        ("§1.2 in 1.0, §1.3 from 1.1). Section 2.1", "§1.2 in 1.0, §1.3 from 1.1). Section 1.2"),
        ("§1.3 in a copy", "§1.2 in a copy"),
        ("§1.3 in 1.0.2", "§1.2 in 1.0.2"),
    ]
    for text, want in pairs:
        if rewrite(text, route)[0] != want:
            bad.append(text)
    if versioned_rows("ACD-1.4 §1.3 (§1.2 in 1.0)", route) != [(1, "1.4", "§1.3"), (1, "1.0", "§1.2")]:
        bad.append("nested clause version")
    return bad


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


def run(path: Path, cmap: dict[str, list[str]], apply: bool, text: str | None = None,
        list_versioned: str | None = None) -> Counter:
    if text is None:
        text = path.read_text(encoding="utf-8")
    out, n, unresolved = rewrite(text, cmap)
    for line, kind, ref in unresolved:
        print(f"  {path.name}:{line} [{kind}] {ref} (対応表と文の両方を読んで決める)")
    if list_versioned:
        for line, version, ref in versioned_rows(text, cmap):
            if version == list_versioned:
                print(f"  {path.name}:{line} [versioned {version}] {ref} (その版の条を名乗ったままでよいかを文で読む)")
    if apply and n["one"]:
        path.write_text(out, encoding="utf-8")
    print(f"{path.name}: one {n['one']}{' (書き換えた)' if apply and n['one'] else ''}・many {n['many']}・gone {n['gone']}・"
          f"versioned {n['versioned']}・quoted {n['quoted']}")
    return n


def main(argv: list[str]) -> int:
    if argv == ["--self-test-fences"]:
        return fences_selftest()
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("previous", help="対応表の変更前の版")
    parser.add_argument("current", help="対応表の変更後の版")
    parser.add_argument("files", nargs="+", help="分類又は書換えの対象文書")
    parser.add_argument("--apply", action="store_true", help="one に分類した参照を書き換える")
    parser.add_argument("--list-versioned", action="store_true",
                        help="変更前の版を名乗る versioned の参照も many / gone と同じ形で並べる (分類と終了コードは変えない)")
    try:
        options = parser.parse_intermixed_args(argv)
    except SystemExit as exc:
        return int(exc.code)
    cmap, total = load_map(options.previous, options.current), Counter()
    try:
        paths = distinct_input_paths(options.files)
        inputs = [(path, path.read_text(encoding="utf-8")) for path in paths]  # 全入力を読んでから書き換える (#5963)
    except (OSError, ValueError, UnicodeError) as exc:
        print(f"STOP: 入力ファイルの集合を確かめられない／入力文書をすべて読めないため書換えを開始しない: {exc}", file=sys.stderr)
        return 2
    for path, text in inputs:
        total += run(path, cmap, options.apply, text, options.previous if options.list_versioned else None)
    print(f"合計: one {total['one']}・many {total['many']}・gone {total['gone']}・versioned {total['versioned']}・quoted {total['quoted']}")
    return 1 if total["many"] or total["gone"] else 0


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test-inputs"]:
        sys.exit(inputs_selftest())
    if sys.argv[1:] == ["--read-inputs-self-test"]:
        from _selftest_renumber_inputs import main as input_self_test
        sys.exit(input_self_test())
    sys.exit(main(sys.argv[1:]))
