#!/usr/bin/env python3
r"""compare_objection_rows.py — objection-map の表を縮める前と後で、行ごとに鍵・判定・記録の番号を突き合わせる (2026-12-09・議題 106 の条件 (5)・機械層)。

**なぜ在るか**: 議題 106 (c′) で、objection-map の 3 つの表の行を全部残したまま「原文の引用・誰・いつ・判定・1 文」に縮め、長い理由づけを
別の file へ移す。統合の条件 (5) は「判定の列の前後を機械で突き合わせる (ドシエの自己申告にしない)」。照らすのは、表 (### の見出し) ごとに
  (i)   行の集合 —— 鍵は最初の列の最初の引用 *"…"* (空白を均した頭の 60 字) と Source の列 (人と日付)。行を落とさない・表をまたいで動かない
  (ii)  判定 —— 3 列目の頭の太字 **…** (無い行は照らさない)
  (iii) 記録の番号 —— Record の列が在る表では、その列の #N と §1.NN の集合
縮めた 1 文が原文の言い換えか我々の判定か (条件 (6)) は道具が読めない —— ドシエの比べ読みと 472n。

使い方:
    python3 .github/scripts/compare_objection_rows.py BEFORE.md AFTER.md   # 違いを並べる (違いが在れば rc=1)
    python3 .github/scripts/compare_objection_rows.py --self-test
"""
from __future__ import annotations

import re
import sys
from pathlib import Path


def _cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split(" | ")]


def tables(text: str) -> dict[str, dict[tuple[str, str], dict]]:
    """{表の見出し: {(引用の頭, Source): {"verdict": 太字の頭, "refs": 記録の番号の集合 | None}}}。"""
    out: dict[str, dict] = {}
    head, cols = None, None
    for line in text.splitlines():
        if line.startswith("### "):
            head, cols = line[4:].strip(), None
            continue
        if head is None or not line.startswith("| "):
            if head is not None and cols is not None and not line.strip():
                cols = None  # 表の終わり
            continue
        cells = _cells(line)
        if cols is None:
            cols = cells
            continue
        if set(line.replace("|", "").strip()) <= {"-", ":", " "}:
            continue
        q = re.search(r'\*"(.+?)"\*', cells[0])
        key = (" ".join((q.group(1) if q else cells[0]).replace("**", "").split())[:60],
               " ".join(cells[1].split()) if len(cells) > 1 else "")
        third = cells[2] if len(cells) > 2 else ""
        v = re.match(r"\*\*(.+?)\*\*", third)
        rec = None
        if "Record" in cols and cols.index("Record") < len(cells):
            rec = frozenset(re.findall(r"#\d+|§1\.\d+", cells[cols.index("Record")]))
        out.setdefault(head, {})[key] = {"verdict": v.group(1).strip() if v else "", "refs": rec}
    return out


def compare(before: str, after: str) -> list[str]:
    b, a = tables(before), tables(after)
    out = []
    if set(b) != set(a):
        out.append(f"表の見出しが違う: 消えた {sorted(set(b) - set(a))} / 増えた {sorted(set(a) - set(b))}")
    for h in sorted(set(b) & set(a)):
        rb, ra = b[h], a[h]
        for k in sorted(set(rb) - set(ra)):
            moved = [x for x in a if x != h and k in a[x]]
            out.append(f"[{h}] 行が消えた{'（' + moved[0] + ' へ動いた）' if moved else ''}: {k[0][:50]} / {k[1][:40]}")
        for k in sorted(set(ra) - set(rb)):
            out.append(f"[{h}] 行が増えた: {k[0][:50]} / {k[1][:40]}")
        for k in sorted(set(rb) & set(ra)):
            if rb[k]["verdict"] and rb[k]["verdict"] != ra[k]["verdict"]:
                out.append(f"[{h}] 判定が違う: {k[0][:40]} —— 前 **{rb[k]['verdict']}** / 後 **{ra[k]['verdict']}**")
            if rb[k]["refs"] is not None and rb[k]["refs"] != ra[k]["refs"]:
                out.append(f"[{h}] 記録の番号が違う: {k[0][:40]} —— 消えた {sorted(rb[k]['refs'] - (ra[k]['refs'] or frozenset()))} / "
                           f"増えた {sorted((ra[k]['refs'] or frozenset()) - rb[k]['refs'])}")
    return out


def selftest_errors() -> list[str]:
    before = ("### Objections that land\n\n| Objection | Source | Where it lands on ACD | Record |\n|---|---|---|---|\n"
              '| *"you need a lawyer"* | A, list 2026-08-07 | **No legal review.** A long reasoning follows here. | #5 / §1.52 |\n'
              '| *"why another one?"* | B, list 2026-08-07 | **The reason to add one more.** More reasoning. | #6 |\n\n'
              "### Objections that do not land\n\n| Objection | Source | Why it does not land |\n|---|---|---|\n"
              '| *"partial licenses"* | C, list 2026-08-03 | The text stands alone. |\n')
    short = before.replace("A long reasoning follows here.", "True; see reasoning.").replace("More reasoning.", "Short.")
    errs = []
    if compare(before, short):
        errs.append(f"縮めただけで違いを出す: {compare(before, short)}")
    if not any("判定が違う" in x for x in compare(before, before.replace("**No legal review.**", "**Answered.**"))):
        errs.append("判定の入れ替えを拾わない")
    if not any("記録の番号" in x for x in compare(before, before.replace("#5 / §1.52", "#5"))):
        errs.append("記録の番号の落としを拾わない")
    moved = before.replace('| *"why another one?"* | B, list 2026-08-07 | **The reason to add one more.** More reasoning. | #6 |\n', "")
    moved = moved.replace("| The text stands alone. |\n", '| The text stands alone. |\n| *"why another one?"* | B, list 2026-08-07 | x |\n')
    if not any("動いた" in x for x in compare(before, moved)):
        errs.append(f"表をまたいで動いた行を拾わない: {compare(before, moved)}")
    return errs


def main(argv: list[str]) -> int:
    if any(a in ("-h", "--help") for a in argv):
        print(__doc__)
        return 0
    if "--self-test" in argv:
        e = selftest_errors()
        for x in e:
            print(x, file=sys.stderr)
        print(f"compare-objection-rows self-test: {4 - len(e)} passed / 4")
        return 1 if e else 0
    a = [x for x in argv if not x.startswith("--")]
    if len(a) != 2:
        print(__doc__)
        return 2
    before, after = (Path(x).read_text(encoding="utf-8") for x in a)
    diff = compare(before, after)
    tb = tables(before)
    print("# 表 " + " / ".join(f"{h[:30]} {len(r)} 行" for h, r in tb.items()) + f"・違い {len(diff)}")
    for d in diff:
        print(f"- {d}")
    return 1 if diff else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
