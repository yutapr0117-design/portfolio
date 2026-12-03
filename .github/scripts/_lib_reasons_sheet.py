#!/usr/bin/env python3
"""_lib_reasons_sheet.py — Check 498 (j2) の読み口: 英文の理由の 1 枚 (LICENSES/REASONS-1.0-TO-1.4.md) の各項が、
ACD-1.1〜1.4 の変更一覧の和と 1 対 1 に当たること (議題 62・2026-12-03)。

照らす相手 (合議の条件 (f)・統合の集約の (8)):
  1.1 —— 809e66b6d^ の LICENSES/ACD-1.1-DRAFT.txt の冒頭の "Changes in this draft" の箇条 (24 項)。この文は凍結した歴史で
         tree には 1 枚の中にしか無く、CI は浅い clone で履歴を読めない。そこで、箇条の文 (空白を畳んだもの) を改行で
         つないだ SHA-256 を SOURCE_11_SHA256 に持ち、1 枚の 1.1 の項を同じ形でつないで照らす。
  1.2〜1.4 —— 各 ACD-1.N-CHANGELIST.md の「付録: 確定時点の草案ヘッダ（逐語）」の箇条 (tree に在る)。
見るもの: (a) 番号の抜け・余り・文の食い違い、(b) 1 枚の中の `](#v1N-M)` の link が在る項を指すこと、
(c) 引く errata の E 番号 (`- *E55:*` の行) が errata の表に在ること、(d) 1 枚が件数を名乗れば実数と一致すること、
(e) 「reverted in 1.N」と書いた項は、その項より後の版を名指すこと。ADVISORY (BLOCKING へは 1 週の様子を見て合議)。
"""
from __future__ import annotations

import hashlib
import re
from pathlib import Path

SHEET = "REASONS-1.0-TO-1.4.md"
VERSIONS = ("1.1", "1.2", "1.3", "1.4")
# git show 809e66b6d^:LICENSES/ACD-1.1-DRAFT.txt の冒頭の箇条 24 項 (change_items で読み、"\n" でつないだもの)
SOURCE_11_SHA256 = "af60a2890acd82cc01222f412336e89e805c6e86ddd39c857c53a02002c9f2e4"
SOURCE_11_COUNT = 24
_ITEM = re.compile(r'(?m)^- <a id="v1(\d)-(\d+)"></a>\*\*1\.(\d)#(\d+)\*\* — (.*)$')
_LINK = re.compile(r"\]\(#(v1\d-\d+)\)")
_ELINE = re.compile(r"(?m)^\s*- \*E(\d+)(?: \([^)*]*\))?:\*")
_ERRATA_ROW = re.compile(r"(?m)^\| E(\d+) \|")


def change_items(header: str) -> list[str]:
    """草案の冒頭の "Changes in this draft, relative to ACD-1.N:" の後の `    * ` の箇条を、空白を畳んで返す。

    >>> change_items("x\\n  Changes in this draft, relative to ACD-1.0:\\n\\n    * One change\\n      wrapped.\\n    * Two.\\n\\n  Word count: 5.\\n")
    ['One change wrapped.', 'Two.']
    >>> change_items("no list here")
    []
    """
    out, cur, on = [], None, False
    for line in header.splitlines():
        if re.match(r"^\s*Changes in this draft, relative to ACD-1\.\d", line):
            on = True
            continue
        if not on:
            continue
        m = re.match(r"^ {4}\* (.*)$", line)
        if m:
            if cur is not None:
                out.append(cur)
            cur = m.group(1)
        elif cur is not None and re.match(r"^ {6}\S", line):
            cur += " " + line.strip()
        elif line.strip() and (cur is not None or line.strip().startswith("```")):
            break  # 箇条の後の段落 (語数の行など) を最後の項に入れない
    if cur is not None:
        out.append(cur)
    return [" ".join(x.split()) for x in out]


def appendix_items(licenses: Path, version: str) -> list[str]:
    """ACD-<版>-CHANGELIST.md の「付録: 確定時点の草案ヘッダ（逐語）」の箇条。付録が無ければ空。"""
    path = licenses / f"ACD-{version}-CHANGELIST.md"
    text = path.read_text(encoding="utf-8") if path.is_file() else ""
    at = text.find("## 付録: 確定時点の草案ヘッダ")
    return change_items(text[at:]) if at >= 0 else []


def sheet_items(text: str) -> tuple[dict[str, dict[int, str]], list[str]]:
    """1 枚の §2 の項 `- <a id="v14-17"></a>**1.4#17** — <逐語>` を {版: {番号: 文}} で返す。錨と表示の食い違い・重複も返す。

    >>> sheet_items('- <a id="v14-2"></a>**1.4#2** — Two.\\n- <a id="v12-1"></a>**1.3#1** — One.\\n')
    ({'1.4': {2: 'Two.'}}, ['錨 v12-1 と表示 1.3#1 が食い違う'])
    """
    items: dict[str, dict[int, str]] = {}
    bad = []
    for m in _ITEM.finditer(text):
        anchor_v, anchor_n, shown_v, shown_n, body = m.groups()
        if (anchor_v, anchor_n) != (shown_v, shown_n):
            bad.append(f"錨 v1{anchor_v}-{anchor_n} と表示 1.{shown_v}#{shown_n} が食い違う")
            continue
        version, n = f"1.{shown_v}", int(shown_n)
        if n in items.setdefault(version, {}):
            bad.append(f"{version}#{n} が 2 度在る")
        items[version][n] = " ".join(body.split())
    return items, bad


def _errata_ids(licenses: Path) -> set[int]:
    ids = set()
    for path in sorted(licenses.glob("ACD-1.0.errata*.md")):
        ids |= {int(x) for x in _ERRATA_ROW.findall(path.read_text(encoding="utf-8"))}
    return ids


def problems(licenses: Path) -> list[str]:
    """Check 498 (j2) の不一致の一覧 (空なら一致)。"""
    path = licenses / SHEET
    if not path.is_file():
        return [f"{SHEET} が無い"]
    text = path.read_text(encoding="utf-8")
    got, bad = sheet_items(text)
    total = 0
    for version in VERSIONS:
        have = got.get(version, {})
        if version == "1.1":
            want_n = SOURCE_11_COUNT
            joined = "\n".join(have.get(i, "") for i in range(1, want_n + 1))
            if sorted(have) != list(range(1, want_n + 1)):
                bad.append(f"1.1 の項の番号が 1〜{want_n} でない (抜け・余り: {sorted(set(have) ^ set(range(1, want_n + 1)))[:5]})")
            elif hashlib.sha256(joined.encode("utf-8")).hexdigest() != SOURCE_11_SHA256:
                bad.append("1.1 の項の文が 809e66b6d^ の 1.1 草案の箇条と一致しない (SOURCE_11_SHA256)")
            total += want_n
            continue
        source = appendix_items(licenses, version)
        if not source:
            bad.append(f"ACD-{version}-CHANGELIST.md の付録の箇条を読めない")
            continue
        total += len(source)
        extra = sorted(set(have) - set(range(1, len(source) + 1)))
        missing = [i for i in range(1, len(source) + 1) if i not in have]
        differ = [i for i in range(1, len(source) + 1) if i in have and have[i] != source[i - 1]]
        if missing or extra or differ:
            bad.append(f"{version}: 抜け {missing[:5]}・余り {extra[:5]}・文の食い違い {differ[:5]} (付録の {len(source)} 項に対して)")
    anchors = {f"v1{v[-1]}-{n}" for v, ns in got.items() for n in ns}
    dangling = sorted({a for a in _LINK.findall(text) if a not in anchors})
    if dangling:
        bad.append(f"在る項を指さない link: {dangling[:5]}")
    errata = _errata_ids(licenses)
    unknown = sorted({int(e) for e in _ELINE.findall(text)} - errata)
    if errata and unknown:
        bad.append(f"errata の表に無い E 番号: {unknown[:5]}")
    for m in re.finditer(r"\b(\d+) (?:numbered )?(?:changes|change items)\b", text):
        if int(m.group(1)) != total:
            bad.append(f"1 枚が「{m.group(0)}」と名乗るが、照らした項は {total}")
    for m in _ITEM.finditer(text):
        for later in re.findall(r"reverted in (?:ACD-)?1\.(\d)", m.group(5)):
            if int(later) <= int(m.group(3)):
                bad.append(f"1.{m.group(3)}#{m.group(4)} が自分より前か同じ版 1.{later} で戻したと書く")
    return bad


if __name__ == "__main__":
    import doctest
    import sys
    if "-h" in sys.argv or "--help" in sys.argv:
        print(__doc__)
        sys.exit(0)
    result = doctest.testmod()
    found = problems(Path(__file__).resolve().parents[2] / "LICENSES")
    print(f"reasons-sheet: doctest {result.attempted - result.failed}/{result.attempted} passed; problems {len(found)}")
    for p in found:
        print("  " + p)
    sys.exit(1 if result.failed or found else 0)
