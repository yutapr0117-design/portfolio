#!/usr/bin/env python3
"""_lib_agenda_refs.py — Check 471m (ADVISORY) の読み口: 「ACD-1.N-CHANGELIST(-K).md の議題 M」と冊と議題を並べて名指す所が、
その議題の行か見出しを持つ冊を指すこと (2026-12-03・統合の問い・本文の設計)。

合議の記録の冊は byte の advisory を超えるたびに分かれる (#6877 / #6905 で議題 0〜30 を 3 冊目へ移した)。移すと、他の冊や
docs/files の写しの canonical-ref が「CHANGELIST.md の議題 20」と名指したまま古くなる。どの Check もこの名指しを照らさないので
緑のまま残る (2026-12-03 に GATE.md・写し 4 つ・逐条の下書き・OSI-APPROVAL-PLAN で実測)。

照らす先 (本文の設計): 名指した冊に、その議題の **行** (`| YYYY-MM-DD | M.` で始まる表の行) か、「議題 M」を含む **見出し** が在ること。
本文の中の言及だけでは数えない (議題 50 の文が議題 20 に触れても、議題 20 の行が在ることにはならない)。
付表 (「## 議題 47 の付表」) と「議題 16 の条件」の節の見出しは見出しとして数える (2026-12-03 の誤検出 4 件はこの形)。
外すもの: docs/session-records/ (当時の記録で、名指した時点では正しかった)。
逆側: 冊の名を書かない「議題 N」(約 300 か所) は照らさない。どの冊かを言わないので、正しい冊を決められない。
"""
from __future__ import annotations

import re
import subprocess
from pathlib import Path

_BOOK = r"ACD-1\.\d+-CHANGELIST(?:-\d+)?\.md"
_PAIR = re.compile(rf"({_BOOK})([^\n]{{0,60}}?)議題 ?(\d+)(?!\d)|議題 ?(\d+)(?!\d)[^\n]{{0,40}}?({_BOOK})")
# 冊の名の直後に節の名が来る名指し (「CHANGELIST.md 方針 4 の (c)・議題 20」「CHANGELIST-2.md の『議題 58 の付表』」) は、議題の行でなく
#   その節を指す。議題の名指しと読まない (2026-12-03・統合の指摘: 方針 4 は元の冊の「## 方針」の節に在り、誤って直しかけた)
_SECTION_WORDS = ("方針", "付表", "「", "『", "§", "節")
_SKIP = ("docs/session-records/",)


def owned_agendas(text: str) -> set[str]:
    """冊が持つ議題: `| 日付 | M.` の行と、「議題 M」を含む見出し。

    >>> sorted(owned_agendas("| 2026-12-01 | 58. 別の AI の …\\n## 議題 47 の付表\\n本文で議題 20 に触れる。\\n"))
    ['47', '58']
    """
    rows = set(re.findall(r"(?m)^\| \d{4}-\d{2}-\d{2} \| (\d+)[′a-z]?\.", text))
    heads = {n for line in re.findall(r"(?m)^#{1,6} .*$", text) for n in re.findall(r"議題 ?(\d+)(?!\d)", line)}
    return rows | heads


def pairs(text: str) -> list[tuple[int, str, str]]:
    """(行番号, 冊, 議題) の組。冊が先でも議題が先でも読む。

    >>> pairs("x\\ncanonical-ref: LICENSES/ACD-1.5-CHANGELIST.md（合議の記録・議題 20・24）\\n")
    [(2, 'ACD-1.5-CHANGELIST.md', '20')]
    >>> pairs("議題 56 から） | [`ACD-1.5-CHANGELIST-2.md`]")
    [(1, 'ACD-1.5-CHANGELIST-2.md', '56')]
    >>> pairs("`ACD-1.5-CHANGELIST.md` 方針 4 の (c)・議題 20（議題 20 の行は `ACD-1.5-CHANGELIST-3.md`）")
    [(1, 'ACD-1.5-CHANGELIST-3.md', '20')]
    """
    out = []
    for i, line in enumerate(text.split("\n"), 1):
        for m in _PAIR.finditer(line):
            if m.group(1) and any(w in m.group(2) for w in _SECTION_WORDS):
                continue
            out.append((i, m.group(1) or m.group(5), m.group(3) or m.group(4)))
    return out


def _markdown_files(root: Path) -> list[str]:
    """git が追う *.md。git の外 (Check の自己検査が作る一時の tree) では root の下を歩く (2026-12-03・統合の観測: #6972 の
    _selftest_case_local_sources が git でない一時の dir で Check 471 を回し、ここの git ls-files が 128 で落ちて Check 489 が赤)。

    >>> import tempfile
    >>> with tempfile.TemporaryDirectory() as d:
    ...     _ = (Path(d) / "a.md").write_text("x", encoding="utf-8")
    ...     _markdown_files(Path(d))
    ['a.md']
    """
    try:
        out = subprocess.run(["git", "-C", str(root), "ls-files", "-z", "--", "*.md"], capture_output=True, check=True,
                             env={k: v for k, v in __import__("os").environ.items() if not k.startswith("GIT_")}).stdout
        return [x for x in out.decode().split("\0") if x]
    except (OSError, subprocess.CalledProcessError):
        return sorted(p.relative_to(root).as_posix() for p in root.rglob("*.md") if ".git" not in p.parts)


def agenda_ref_problems(root: Path) -> tuple[int, list[str]]:
    """(照らした名指しの数, 指す冊にその議題の行も見出しも無い名指し)。"""
    lic = root / "LICENSES"
    owners = {p.name: owned_agendas(p.read_text(encoding="utf-8")) for p in lic.glob("ACD-1.*-CHANGELIST*.md")}
    seen, bad = 0, []
    for rel in sorted(x for x in _markdown_files(root) if not x.startswith(_SKIP)):
        path = root / rel
        if not path.is_file():
            continue
        for line, book, agenda in pairs(path.read_text(encoding="utf-8", errors="replace")):
            seen += 1
            if book not in owners:
                bad.append(f"{rel}:{line} {book} が無い")
            elif agenda not in owners[book]:
                held = sorted(b for b, a in owners.items() if agenda in a)
                bad.append(f"{rel}:{line} {book} の議題 {agenda} —— 行か見出しが在る冊: {held or 'どれにも無い'}")
    return seen, bad


if __name__ == "__main__":
    import doctest
    import sys
    if "-h" in sys.argv or "--help" in sys.argv:
        print(__doc__)
        sys.exit(0)
    result = doctest.testmod()
    n, found = agenda_ref_problems(Path(__file__).resolve().parents[2])
    print(f"agenda-refs: doctest {result.attempted - result.failed}/{result.attempted} passed; refs {n}; stale {len(found)}")
    for p in found:
        print("  " + p)
    sys.exit(1 if result.failed else 0)
