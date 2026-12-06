#!/usr/bin/env python3
r"""compare_changes_items.py — 英語の変更の一覧 (CHANGES-ACD-*.txt) を締める前と後で、項ごとに突き合わせる (2026-12-06・議題 96・機械層)。

**なぜ在るか**: 議題 96 (CHANGES-ACD-1.6.txt が 961 行・Check 365 の 1,000 行の手前) で、項を締める (言い換えて縮める) 甲を採った。条件は
「締めた項ごとに、効果の記述が前と同じであること」。機械が読める最小の照らしとして、項の番号 (1.5-N / 1.6-N) の集合、項ごとの向きの語
(Wider / Narrower / Heavier / Lighter for …・neither)、項が名指す条 (Section N.M・ACD-1.4's Section N.M を区別) が前と同じかを見る。
向きの中身 (誰に・何について) は道具が読めない —— そこは人の比べ読み。

使い方:
    python3 .github/scripts/compare_changes_items.py BEFORE.txt AFTER.txt   # 違いを並べる (違いが在れば rc=1)
    python3 .github/scripts/compare_changes_items.py --self-test
"""
from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path

ITEM = re.compile(r"(?m)^ {3}(1\.\d+-\d+)\. ")
DIRECTION = re.compile(r"\b(wider|narrower|heavier|lighter)(?: for ([a-z ]+?))?(?=[:.,;)]|\s+(?:and|but|in|as|where|than)\b)|\b(neither|the same in effect)\b", re.I)
# 「The same in effect」だけを向きに数える。並べの語 (1.6-1 の *draws the same line*) は向きでない (2026-12-07・本文と決めた)
SECTION = re.compile(r"(?:(ACD-\d+\.\d+)'s )?Sections? (\d+\.\d+(?:\([a-z]\))?)")


def items(text: str) -> dict[str, str]:
    """項の番号 → 項の文 (空白を均す)。次の項か、字下げの無い行 (段落の切れ目) までを 1 項とする。"""
    out = {}
    ms = list(ITEM.finditer(text))
    for i, m in enumerate(ms):
        end = ms[i + 1].start() if i + 1 < len(ms) else len(text)
        chunk = text[m.end():end]
        stop = re.search(r"\n(?=\S)|\n[ \t]*\n(?=  \S)", chunk)
        out[m.group(1)] = " ".join((chunk[:stop.start()] if stop else chunk).split())
    return out


def profile(body: str) -> tuple[Counter, Counter]:
    dirs = Counter(" ".join(x for x in (m.group(1) or m.group(3) or "", m.group(2) or "") if x).lower() for m in DIRECTION.finditer(body))
    secs = Counter(f"{m.group(1) or 'this'}:{m.group(2)}" for m in SECTION.finditer(body))
    return dirs, secs


def compare(before: str, after: str) -> list[str]:
    b, a = items(before), items(after)
    out = []
    if set(b) != set(a):
        out.append(f"項の番号が違う: 消えた {sorted(set(b) - set(a))} / 増えた {sorted(set(a) - set(b))}")
    for k in sorted(set(b) & set(a), key=lambda s: tuple(map(int, re.split(r"[.-]", s)))):
        (db, sb), (da, sa) = profile(b[k]), profile(a[k])
        if db != da:
            out.append(f"{k}: 向きの語が違う: 前 {dict(db)} / 後 {dict(da)}")
        if sb != sa:
            gone, new = sorted(set(sb) - set(sa)), sorted(set(sa) - set(sb))
            if gone or new:
                out.append(f"{k}: 名指す条が違う: 消えた {gone} / 増えた {new}")
    return out


def selftest_errors() -> list[str]:
    before = ("  head\n\n   1.5-1. A thing (Section 2.2). Wider for recipients: more. Heavier for the Dedicator.\n"
              "       It goes on (ACD-1.4's Section 5.2(c)).\n\n   1.6-2. Other (Section 9.1). Neither.\n\n  tail\n")
    errs = []
    same = before.replace("A thing (Section 2.2). Wider", "A shorter thing (Section 2.2). Wider")
    if compare(before, same):
        errs.append(f"言い換えだけの締めを外れと読む: {compare(before, same)}")
    if not any("向きの語" in x for x in compare(before, before.replace("Wider for recipients", "Narrower for recipients"))):
        errs.append("向きの語の入れ替えを拾わない")
    if not any("名指す条" in x for x in compare(before, before.replace("ACD-1.4's Section 5.2(c)", "Section 5.2(c)"))):
        errs.append("ACD-1.4 の条をこの版の条に変えたのを拾わない")
    if not any("項の番号" in x for x in compare(before, before.replace("   1.6-2. Other (Section 9.1). Neither.\n\n", ""))):
        errs.append("項を落としたのを拾わない")
    same = ("   1.6-3. It draws the same line as BSD+Patent (Section 2.3). The same in effect.\n")
    if dict(profile(items(same)["1.6-3"])[0]) != {"the same in effect": 1}:
        errs.append(f"「The same in effect」だけを向きに数え、並べの the same を数えない: {dict(profile(items(same)['1.6-3'])[0])}")
    if items(before).get("1.6-2") != "Other (Section 9.1). Neither.":
        errs.append(f"項の切り出し: {items(before)}")
    return errs


def main(argv: list[str]) -> int:
    if any(a in ("-h", "--help") for a in argv):
        print(__doc__)
        return 0
    if "--self-test" in argv:
        e = selftest_errors()
        for x in e:
            print(x, file=sys.stderr)
        print(f"compare-changes-items self-test: {6 - len(e)} passed / 6")
        return 1 if e else 0
    a = [x for x in argv if not x.startswith("--")]
    if len(a) != 2:
        print(__doc__)
        return 2
    before, after = (Path(x).read_text(encoding="utf-8") for x in a)
    diff = compare(before, after)
    nb = items(before)
    print(f"# 項 {len(nb)} → {len(items(after))}・違い {len(diff)}")
    for d in diff:
        print(f"- {d}")
    return 1 if diff else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
