#!/usr/bin/env python3
r"""lint_external_rows.py — 外の AI の行を取り込む前に、471・460 (k)・UNIQUE-READING の行の形で引っかかりやすい型を、足した行だけに当てる
(ADVISORY・手で回す・2026-12-12・統合の依頼)。

**なぜ在るか**: 外の AI の流れが 9 時間で 100 本あり、取り込みのたびに同じ型を手で拾った (統合)。
  (s) 法令の条の項 `§33(7)`・`§21(3)` —— Check 471 (e) は `§33` を裸の節の参照と読み、別の冊の見出し「33」に黙って解決する
      (赤にならない)。数字の項は main の 51 か所がどれも法令の条だった (英字の項 `§3(b)`・`§4(a)` は冊の節や他のライセンスの条)。
  (b) 法令の名 (Act・Code・UrhG・〜法 など) の直後の、項の無い裸の整数の `§25`・`§8` —— 同じく別の冊の見出しへ
      解決しうる。
  (p) PR・issue・Hermes・Muse の語の在る行の `#N` —— Check 460 (k) は `#N` を不利な事実の行番号として照らすので、小さい PR 番号は
      黙って別の行に解決し、大きい番号は赤になる。PR は「PR 8434」の形で書く。
  (u) UNIQUE-READING の §19 の区域で `- §` で始まらない箇条 (字下げした子項目ほか) —— reading_rows が数えない (Check 468ai と同じ)。
  どれも候補で、判定は読む人がする (exit 0)。

使い方:
    python3 .github/scripts/lint_external_rows.py                 # origin/main からの差分で足した行 (LICENSES/ と docs/files/LICENSES/)
    python3 .github/scripts/lint_external_rows.py --since HEAD~3  # 比べる元を変える
    python3 .github/scripts/lint_external_rows.py FILE …          # 渡した file の全部の行
    python3 .github/scripts/lint_external_rows.py --self-test
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
STATUTE_ITEM = re.compile(r"§\s?(\d{1,3})\((\d{1,3})\)")
BARE_INT = re.compile(r"§\s?(\d{1,2})(?![0-9.(a-zA-Z])")
# 法令の名が裸の §N の直前に在るとき (「UrhG §8」「Copyright Act 1968 §10」「著作権法 §21」)。行のどこかの「法」「条」では決めない
#   (初版は「1.0 §2」のような版を名乗る ACD の節まで拾った —— 日本語の行は「条」「法」を普通に含む)
STATUTE_BEFORE = re.compile(r"(?:\bAct(?: \d{4})?|\bCode|\bGesetz|\bUrhG|\bBGB|\bCDPA|\bCPI|\bLPI|U\.S\.C\.|[\u4e00-\u9fff]法)\s*$")
PR_CUE = re.compile(r"\b(?:PR|pull|issue|Hermes|Muse)\b|プルリク", re.I)
HASH_N = re.compile(r"(?<![\w/&])#(\d{1,5})\b")


def line_findings(line: str) -> list[tuple[str, str]]:
    """1 行の候補 [(型, 句)]。

    >>> line_findings("UrhG §31(5) と著作権法 §8 の読み、1.0 §2 の語")
    [('s', '§31(5)'), ('b', '§8')]
    >>> line_findings("see §1.49 and §B.0 and QUESTIONS-FOR-COUNSEL §3(b)")
    []
    >>> line_findings("Hermes の PR #8434 と against #12")
    [('p', '#8434'), ('p', '#12')]
    >>> line_findings("against #12 を見る")
    []
    """
    out = [("s", m.group(0)) for m in STATUTE_ITEM.finditer(line)]
    out += [("b", m.group(0)) for m in BARE_INT.finditer(line) if STATUTE_BEFORE.search(line[max(0, m.start() - 24):m.start()])]
    if PR_CUE.search(line):
        out += [("p", m.group(0)) for m in HASH_N.finditer(line)]
    return out


def stray_bullets(text: str) -> list[tuple[int, str]]:
    r"""UNIQUE-READING の §19 の区域で `- §` で始まらない箇条 (Check 468ai と同じ読み方)。

    >>> stray_bullets("## 19. x\n- §2.3 | 別の読み: a | 一意 | 根拠: b\n  - **題。** 本文\n## 20. z\n- 外\n")
    [(3, '- **題。** 本文')]
    """
    out, inside = [], False
    for i, line in enumerate(text.splitlines(), 1):
        if line.startswith("## "):
            inside = line.startswith("## 19.")
            continue
        if inside and re.match(r"\s*(?:[-*+]|\d+[.)])\s", line) and not line.startswith("- §"):
            out.append((i, line.strip()[:80]))
    return out


def added_lines(since: str) -> dict[str, set[int]]:
    """{path: 足した行番号} (LICENSES/ と docs/files/LICENSES/ の .md)。"""
    diff = subprocess.run(["git", "diff", "-U0", f"{since}...HEAD", "--", "LICENSES/*.md", "docs/files/LICENSES/*.md"],
                          cwd=ROOT, capture_output=True, text=True, check=True).stdout
    out: dict[str, set[int]] = {}
    path = None
    for ln in diff.splitlines():
        if ln.startswith("+++ b/"):
            path = ln[6:]
        elif ln.startswith("@@") and path:
            m = re.search(r"\+(\d+)(?:,(\d+))?", ln)
            a, n = int(m.group(1)), int(m.group(2) or 1)
            out.setdefault(path, set()).update(range(a, a + n))
    return out


def lint(targets: dict[str, set[int] | None]) -> list[str]:
    out = []
    for rel, lines in sorted(targets.items()):
        p = ROOT / rel if not Path(rel).is_absolute() else Path(rel)
        if not p.exists():
            continue
        text = p.read_text(encoding="utf-8")
        for i, line in enumerate(text.splitlines(), 1):
            if lines is not None and i not in lines:
                continue
            for kind, frag in line_findings(line):
                out.append(f"{rel}:{i} ({kind}) {frag} —— {line.strip()[:90]}")
        if "UNIQUE-READING" in p.name:
            for i, head in stray_bullets(text):
                if lines is None or i in lines:
                    out.append(f"{rel}:{i} (u) 冊の行の形でない箇条 —— {head}")
    return out


def main(argv: list[str]) -> int:
    if argv == ["--self-test"]:
        import doctest
        r = doctest.testmod(sys.modules[__name__])
        print(f"lint-external-rows self-test: {r.attempted - r.failed} passed / {r.attempted}")
        return 1 if r.failed else 0
    if "-h" in argv or "--help" in argv:
        print(__doc__)
        return 0
    if argv and not argv[0].startswith("--"):
        targets: dict[str, set[int] | None] = {a: None for a in argv}
    else:
        since = argv[argv.index("--since") + 1] if "--since" in argv else "origin/main"
        targets = dict(added_lines(since))
    found = lint(targets)
    print(f"# 外の行の候補 {len(found)}（s = 法令の条の項・b = 法令の行の裸の §N・p = PR の行の #N・u = §19 の区域の箇条）")
    for f in found:
        print(f)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
