#!/usr/bin/env python3
r"""compare_changes_items.py — 英語の変更の一覧 (CHANGES-ACD-*.txt) を締める前と後で、項ごとに突き合わせる (2026-12-06・議題 96・機械層)。

**なぜ在るか**: 議題 96 (CHANGES-ACD-1.6.txt が 961 行・Check 365 の 1,000 行の手前) で、項を締める (言い換えて縮める) 甲を採った。条件は
「締めた項ごとに、効果の記述が前と同じであること」。機械が読める最小の照らしとして、項の番号 (1.5-N / 1.6-N) の集合、項ごとの向きの語
(Wider / Narrower / Heavier / Lighter for …・neither)、項が名指す条 (Section N.M・ACD-1.4's Section N.M を区別) が前と同じかを見る。
向きの中身 (誰に・何について) は道具が読めない —— そこは人の比べ読み。

使い方:
    python3 .github/scripts/compare_changes_items.py BEFORE.txt AFTER.txt   # 違いを並べる (違いが在れば rc=1)
    python3 .github/scripts/compare_changes_items.py --audit-directions LIST.txt [ITEMS.txt ...]
    python3 .github/scripts/compare_changes_items.py --self-test

--audit-directions は指定した全冊の各項に向きの語か効果不変の明記があるかを調べる。要確認の項・読める項の無い冊・番号の重複で rc=1。
一覧の冒頭や他の項にある語は補わない。比較対象の二つの文がともに向きを欠く場合も調べられる。
"""
from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path

ITEM = re.compile(r"(?m)^ {3}(1\.\d+-\d+)\. ")
# ACD-1.0 から測った一覧 (CHANGES-ACD-1.6-FROM-1.0.txt) の項は「 1.」〜「 33.」の通し番号 (2 桁は字下げ 2)。
#   その冊も冒頭で *"Each item states which way its effect goes compared with ACD-1.0"* と約束するが、ITEM では 0 項に読め、
#   --audit-directions は「読める項が無い」で止まっていた (2026-12-18・機械層)。1.N-M の項が 1 つも無い冊だけ、この形で読む
NUMBERED = re.compile(r"(?m)^ {2,3}(\d+)\. ")
DIRECTION = re.compile(r"\b(wider|narrower|heavier|lighter)(?: for ([a-z ]+?))?(?=[:.,;)]|\s+(?:and|but|in|as|where|than)\b)|\b(neither|the same in effect)\b", re.I)
# 「The same in effect」だけを向きに数える。並べの語 (1.6-1 の *draws the same line*) は向きでない (2026-12-07・本文と決めた)
SECTION = re.compile(r"(?:(ACD-\d+\.\d+)'s )?Sections? (\d+\.\d+(?:\([a-z]\))?)")


def items(text: str, pattern: re.Pattern = ITEM) -> dict[str, str]:
    """項の番号 → 項の文 (空白を均す)。次の項か、字下げの無い行 (段落の切れ目) までを 1 項とする。"""
    out = {}
    ms = list(pattern.finditer(text))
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


# 差分の計測と区別する。この二つは同じ効果を明記する文の冒頭だけを認める。
SAME_EFFECT = re.compile(r"(?:^|[.!?] )(?:The same as intended|No difference in what is given)(?=[:.])", re.I)


def audit_directions(books: list[tuple[str, str]]) -> tuple[int, list[str]]:
    """複数冊を一緒に調べる。項が無い入力と番号の重複も報告する。"""
    locations: dict[str, str] = {}
    findings = []
    for path, text in books:
        pattern = ITEM
        hits = list(ITEM.finditer(text))
        if not hits:
            pattern, hits = NUMBERED, list(NUMBERED.finditer(text))
        if not hits:
            findings.append(f"{path}: 読める項が無い")
        # 通し番号は冊の中だけの名なので、冊ごとに数える (別の冊の「1.」とは重複にしない)
        name = (lambda k: k) if pattern is ITEM else (lambda k: f"項 {k}")
        for m in hits:
            key = m.group(1) if pattern is ITEM else f"{path}\0{m.group(1)}"
            if key in locations:
                findings.append(f"{path}: {name(m.group(1))} が重複 (初出 {locations[key]})")
            else:
                locations[key] = path
        for key, body in items(text, pattern).items():
            if not profile(body)[0] and not SAME_EFFECT.search(body):
                findings.append(f"{path}: {name(key)} の効果の向きを要確認")
    return len(locations), findings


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
    neutral = ("   1.5-22. A notice. No difference in what is given: example.\n"
               "   1.6-57. A correction. The same as\n       intended: the order changes.\n")
    if audit_directions([("a", before), ("b", neutral)]) != (4, []):
        errs.append("向きの明記・効果不変の明記を取りこぼす")
    if audit_directions([("a", same.replace("The same in effect.", ""))]) != (1, ["a: 1.6-3 の効果の向きを要確認"]):
        errs.append("同じ線を引くという比較を効果の向きと読む")
    if audit_directions([("a", ""), ("b", same + same), ("c", same)]) != (
            1, ["a: 読める項が無い", "b: 1.6-3 が重複 (初出 b)", "c: 1.6-3 が重複 (初出 b)"]):
        errs.append("空の冊か、冊内・冊間の番号の重複を見落とす")
    numbered = ("  Each item states which way.\n\n   1. Section 2.3: wider for recipients.\n\n"
                "   2. Section 9.1: a change.\n\n  10. Section 5.2: The same in effect.\n")
    if audit_directions([("f", numbered), ("g", numbered.replace("a change", "narrower for recipients"))]) != (
            6, ["f: 項 2 の効果の向きを要確認"]):
        errs.append(f"通し番号の項 (FROM-1.0 の形) を読まない: {audit_directions([('f', numbered)])}")
    return errs


def main(argv: list[str]) -> int:
    if any(a in ("-h", "--help") for a in argv):
        print(__doc__)
        return 0
    if "--self-test" in argv:
        e = selftest_errors()
        for x in e:
            print(x, file=sys.stderr)
        print(f"compare-changes-items self-test: {10 - len(e)} passed / 10")
        return 1 if e else 0
    if argv[:1] == ["--audit-directions"]:
        if len(argv) < 2 or any(x.startswith("--") for x in argv[1:]):
            print(__doc__, file=sys.stderr)
            return 2
        count, findings = audit_directions([(x, Path(x).read_text(encoding="utf-8")) for x in argv[1:]])
        print(f"# {len(argv) - 1} 冊・項 {count}・要確認 {len(findings)}")
        for finding in findings:
            print(f"- {finding}")
        return 1 if findings else 0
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
