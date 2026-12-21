#!/usr/bin/env python3
r"""_lib_triage_dests.py — Check 471n (ADVISORY) の読み口: 外の AI の札を写した表 (いまは `ACD-1.6-CODEX-REVIEW-TRIAGE.md`) の
「行き先」の列の名指しが、名指した先に在ること (議題 140 の条件・2026-12-21・機械層 b4c023)。

議題 140 で Codex の「審査検証」102 本を札の木として入れず、事例と Reviewer note を 1 つの表に写して閉じた。表の各行は
「行き先」(異論表の O の行・台帳の LH・against-2 の番号・errata・1.7 の試案・1.6 草案の §) を名指し、そこで答えを足すか開いた
問いとして残す。行き先が後で動く (異論表の行の番号・台帳の分冊・試案の改名) と、表は緑のまま古くなる —— 札の木を入れなかった
理由 (sha256 の pin が黙って古くなる) と同じ型を、表の側で起こさないために照らす。

照らす形: (a) 行の「異論表の行」の O / J の番号が異論表に在る (b) 行き先の「異論表 ON」が行の O と同じ (c) LH-N が台帳の 4 冊に在る
(d) against-2 N が against-2 の表の行に在る (e) 「1.7 の NNN」が acd-1.7-trials に在る (f) §N.M が 1.6 草案に在る。
「候補」「取り置き」と書いた行き先 (まだ作られていない LH・errata の番号) は誤りに数えず、別に数える (作られたら消える)。
逆側: 行き先の文の中身 (その行で答えが出るか) は照らさない —— 判じはドシエの表の「照らし」の列が持つ。
"""
from __future__ import annotations

import re
from pathlib import Path

TABLES = ("ACD-1.6-CODEX-REVIEW-TRIAGE.md",)
LEDGERS = ("ACD-1.6-LEGAL-HOLES.md", "ACD-1.6-LEGAL-HOLES-REMAINING.md", "ACD-1.6-LEGAL-HOLES-CLOSED.md",
           "ACD-1.6-LEGAL-HOLES-CLOSED-2.md")


def dest_problems(table: str, orows: set[str], lhs: set[str], against2: set[str], trials: set[str],
                  secs: set[str]) -> tuple[int, list[str], list[str]]:
    r"""(照らした行の数, 外れ, まだ作られていない行き先)。

    >>> t = "| 1 | 9 | 8 | O1 | t | e | n | j | 異論表 O1 の答えに足す |\n| 2 | 7 | 6 | O2 | t | e | n | j | 台帳 LH-5 と against-2 341・1.7 の 033・§1.11 |\n"
    >>> dest_problems(t, {"O1", "O2"}, {"LH-5"}, {"341"}, {"033"}, {"1.11"})
    (2, [], [])
    >>> dest_problems(t.replace("異論表 O1 の", "異論表 O3 の"), {"O1", "O2", "O3"}, {"LH-5"}, {"341"}, {"033"}, {"1.11"})[1]
    ['行 1: 行き先の O3 が行の O1 と違う']
    >>> dest_problems(t, {"O1"}, set(), {"341"}, set(), set())[1]
    ['行 2: O2 が異論表に無い', '行 2: LH-5 が台帳の 4 冊に無い', '行 2: 試案 033 が acd-1.7-trials に無い', '行 2: §1.11 が 1.6 草案に無い']
    >>> dest_problems(t.replace("台帳 LH-5", "台帳 LH-9 の候補").replace("・1.7", "・取り置きの errata 108・1.7"), {"O1", "O2"}, {"LH-5"}, {"341"}, {"033"}, {"1.11"})[1:]
    ([], ['行 2: LH-9 (候補)', '行 2: errata 108 (取り置き)'])
    """
    n, bad, pending = 0, [], []
    for line in table.splitlines():
        if not re.match(r"\| \d+ \| \d+ \| \d+ \|", line):
            continue
        c = [x.strip() for x in line.rstrip().strip("|").split(" | ")]
        row, col, dest = c[0], c[3], c[-1]
        n += 1
        own = re.findall(r"\bO\d+\b", col)
        for o in sorted(set(own + re.findall(r"\bO\d+\b", dest)), key=lambda x: int(x[1:])):
            if o not in orows:
                bad.append(f"行 {row}: {o} が異論表に無い")
        for o in re.findall(r"異論表 (O\d+)", dest):
            if o not in own:
                bad.append(f"行 {row}: 行き先の {o} が行の {col} と違う")
        for x in re.findall(r"LH-\d+", dest):
            if x not in lhs:
                (pending.append(f"行 {row}: {x} (候補)") if "候補" in dest else bad.append(f"行 {row}: {x} が台帳の 4 冊に無い"))
        for x in re.findall(r"against-2 (\d+)", dest):
            if x not in against2:
                bad.append(f"行 {row}: against-2 の {x} が無い")
        for x in re.findall(r"errata (\d+)", dest):
            pending.append(f"行 {row}: errata {x} (取り置き)") if "取り置き" in dest else None
        for x in re.findall(r"1\.7 の (\d{3})", dest):
            if x not in trials:
                bad.append(f"行 {row}: 試案 {x} が acd-1.7-trials に無い")
        for x in re.findall(r"§(\d+\.\d+)", dest):
            if x not in secs:
                bad.append(f"行 {row}: §{x} が 1.6 草案に無い")
    return n, bad, pending


def triage_dest_problems(root: Path) -> tuple[int, list[str], list[str]]:
    """main の木の表・異論表・台帳・against-2・試案・草案を読んで dest_problems を当てる。表が無ければ (0, [], [])。"""
    lic = root / "LICENSES"
    read = lambda name: (lic / name).read_text(encoding="utf-8") if (lic / name).is_file() else ""
    orows = set(re.findall(r"(?m)^\| ([OJ]\d+) \|", read("ACD-1.0.objection-map.md")))
    lhs = set(re.findall(r"(?m)^\| (LH-\d+) \|", "".join(read(x) for x in LEDGERS)))
    against2 = set(re.findall(r"(?m)^\| (\d+) \|", read("ACD-1.0.against-2.md")))
    trials = {p.name[:3] for p in (root / "docs/architecture/acd-1.7-trials").glob("[0-9][0-9][0-9]-*.md")}
    secs = set(re.findall(r"(?m)^  (\d+\.\d+)\s", read("ACD-1.6-DRAFT.txt")))
    n, bad, pending = 0, [], []
    for t in TABLES:
        a, b, c = dest_problems(read(t), orows, lhs, against2, trials, secs)
        n, bad, pending = n + a, bad + [f"{t} {x}" for x in b], pending + [f"{t} {x}" for x in c]
    return n, bad, pending


if __name__ == "__main__":
    import doctest
    import sys
    if "-h" in sys.argv or "--help" in sys.argv:
        print(__doc__)
        sys.exit(0)
    result = doctest.testmod()
    n, found, pend = triage_dest_problems(Path(__file__).resolve().parents[2])
    print(f"triage-dests: doctest {result.attempted - result.failed}/{result.attempted} passed; rows {n}; bad {len(found)}; pending {len(pend)}")
    for p in found + pend:
        print("  " + p)
    sys.exit(1 if result.failed else 0)
