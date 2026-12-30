#!/usr/bin/env python3
r"""compare_objection_rows.py — objection-map の表を縮める前と後で、行ごとに鍵・判定・記録の番号を突き合わせる (2026-12-09・議題 106 の条件 (5)・機械層)。

**なぜ在るか**: 議題 106 (c′) で、objection-map の 3 つの表の行を全部残したまま「原文の引用・誰・いつ・判定・1 文」に縮め、長い理由づけを
別の file へ移す。統合の条件 (5) は「判定の列の前後を機械で突き合わせる (ドシエの自己申告にしない)」。照らすのは、表 (### の見出し) ごとに
  (i)   行の集合 —— 鍵は Objection / Statement 列の全文 (空白を均す)。対応した行の Source 列 (人と日付) も照合する。行を落とさない・表をまたいで動かない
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


OBJ = ("Objection", "Statement")
VERDICT = ("Where it lands", "Why it matters", "Why it does not land")


def _col(cols: list[str], names: tuple[str, ...]) -> int | None:
    return next((i for i, c in enumerate(cols) if any(c.startswith(n) for n in names)), None)


def tables(text: str) -> dict[str, list[dict]]:
    """{表の見出し: [{"key": Objection の列 (空白を均す), "id", "verdict": 太字の頭, "full": 判定の列の全文, "refs": Record の番号 | None}]}。
    列は見出しの名で読む (先頭の id の列 —— 議題 106 の後の形 —— でずれない)。"""
    out: dict[str, list] = {}
    head, cols = None, None
    for line in text.splitlines():
        if line.startswith("### "):
            head, cols = line[4:].strip(), None
            continue
        if head is None or not line.startswith("| "):
            if head is not None and cols is not None and not line.strip():
                cols = None
            continue
        cells = _cells(line)
        if cols is None:
            cols = cells
            continue
        if set(line.replace("|", "").strip()) <= {"-", ":", " "}:
            continue
        get = lambda i: cells[i] if i is not None and i < len(cells) else ""
        io, iv, ir, ii = _col(cols, OBJ), _col(cols, VERDICT), _col(cols, ("Record",)), _col(cols, ("id",))
        full = get(iv)
        v = re.match(r"\*\*(.+?)\*\*", full)
        out.setdefault(head, []).append({
            "source": " ".join(get(_col(cols, ("Source",))).split()),
            "key": " ".join(get(io).split()), "id": get(ii), "verdict": v.group(1).strip() if v else "", "full": full,
            "refs": frozenset(re.findall(r"#\d+|§1\.\d+", get(ir))) if ir is not None else None})
    return out


def _pair(rb: list[dict], ra: list[dict]):
    """前後の行を Objection の列の文字列で組にする (同じ文字列は表の中の順)。組めない行も返す。"""
    pool: dict[str, list[dict]] = {}
    for r in ra:
        pool.setdefault(r["key"], []).append(r)
    pairs, lost = [], []
    for r in rb:
        if pool.get(r["key"]):
            pairs.append((r, pool[r["key"]].pop(0)))
        else:
            lost.append(r)
    return pairs, lost, [r for rs in pool.values() for r in rs]


def compare(before: str, after: str, reasoning: str | None = None) -> list[str]:
    b, a = tables(before), tables(after)
    out = []
    if set(b) != set(a):
        out.append(f"表の見出しが違う: 消えた {sorted(set(b) - set(a))} / 増えた {sorted(set(a) - set(b))}")
    sections = {}
    if reasoning is not None:
        for m in re.finditer(r"(?ms)^### (O\d+)\s*\n(.*?)(?=^### |\Z)", reasoning):
            sections[m.group(1)] = " ".join(m.group(2).split())
    for h in sorted(set(b) & set(a)):
        pairs, lost, new = _pair(b[h], a[h])
        for r in lost:
            moved = [x for x in a if x != h and any(y["key"] == r["key"] for y in a[x])]
            out.append(f"[{h}] 行が消えた{'（' + moved[0] + ' へ動いた）' if moved else ''}: {r['key'][:60]}")
        for r in new:
            out.append(f"[{h}] 行が増えた: {r['key'][:60]}")
        for rb_, ra_ in pairs:
            if rb_["source"] != ra_["source"]:
                out.append(f"[{h}] 出典が違う: {rb_['key'][:40]} — {rb_['source']} → {ra_['source']}")
            if rb_["verdict"] and rb_["verdict"] != ra_["verdict"]:
                out.append(f"[{h}] 判定が違う: {rb_['key'][:40]} —— 前 **{rb_['verdict']}** / 後 **{ra_['verdict']}**")
            if rb_["refs"] is not None and rb_["refs"] != ra_["refs"]:
                out.append(f"[{h}] 記録の番号が違う: {rb_['key'][:40]} —— 前 {sorted(rb_['refs'])} / 後 {sorted(ra_['refs'] or [])}")
            # 節を求めるのは、判定の列が理由の file の #o<n> へリンクする行だけ (縮めた行・#8304 の形)。id だけの行は前の列のまま
            link = re.search(r"\]\([^)]*#(o\d+)\)", ra_["full"]) if reasoning is not None else None
            if link:
                sec = sections.get(link.group(1).upper())
                if sec is None:
                    out.append(f"[{h}] 理由の file に ### {ra_['id']} の節が無い: {rb_['key'][:40]}")
                elif " ".join(rb_["full"].split()) not in sec:
                    out.append(f"[{h}] 理由の file の ### {ra_['id']} が前の判定の列の全文を無改変で持たない: {rb_['key'][:40]}")
    return out


def selftest_errors() -> list[str]:
    before = ("### Objections that land\n\n| Objection | Source | Where it lands on ACD | Record |\n|---|---|---|---|\n"
              '| *"you need a lawyer"* | A, list 2026-08-07 | **No legal review.** A long reasoning follows here. | #5 / §1.52 |\n'
              '| *"why another one?"* | B, list 2026-08-07 | **The reason to add one more.** More reasoning. | #6 |\n\n'
              "### Objections that do not land\n\n| Objection | Source | Why it does not land |\n|---|---|---|\n"
              '| *"partial licenses"* | C, list 2026-08-03 | The text stands alone. |\n')
    short = before.replace("A long reasoning follows here.", "True; see reasoning.").replace("More reasoning.", "Short.")
    errs = []
    if not any("出典が違う" in x for x in compare(before, short.replace("A, list", "C, list"))):
        errs.append("発言者だけの差を拾わない")
    if compare(before, short.replace("A, list", "A,   list")):
        errs.append("出典の空白だけで差が出た")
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
    after = (short.replace("| Objection | Source | Where it lands on ACD | Record |\n|---|---|---|---|\n",
                           "| id | Objection | Source | Where it lands on ACD | Record |\n|---|---|---|---|---|\n")
             .replace('| *"you need a lawyer"*', '| O1 | *"you need a lawyer"*').replace('| *"why another one?"*', '| O2 | *"why another one?"*'))
    after = after.replace("True; see reasoning.", "True. [Full reasoning](r.md#o1)")  # O1 は縮めた行 (リンクあり)・O2 は id だけ
    reason = "### O1\n\n**No legal review.** A long reasoning follows here.\n"
    if compare(before, after, reason):
        errs.append(f"id の列を足した後の形と理由の file で違いを出す: {compare(before, after, reason)}")
    if not any("無改変" in x for x in compare(before, after, reason.replace("A long reasoning", "An edited reasoning"))):
        errs.append("理由の file の節が前の判定の列の全文を持たないのを拾わない")
    return errs


def main(argv: list[str]) -> int:
    if any(a in ("-h", "--help") for a in argv):
        print(__doc__)
        return 0
    if "--self-test" in argv:
        e = selftest_errors()
        for x in e:
            print(x, file=sys.stderr)
        print(f"compare-objection-rows self-test: {len(e)} error(s)")
        return 1 if e else 0
    a = [x for x in argv if not x.startswith("--")]
    if len(a) not in (2, 3):
        print(__doc__)
        return 2
    rp = argv[argv.index("--reasoning") + 1] if "--reasoning" in argv else None
    a = [x for x in a if x != rp]  # 先に --reasoning の path を除く (初版は 3 つを 2 つへ unpack して落ちた・ドシエ)
    if len(a) != 2:
        print(__doc__)
        return 2
    before, after = (Path(x).read_text(encoding="utf-8") for x in a)
    diff = compare(before, after, Path(rp).read_text(encoding="utf-8") if rp else None)
    tb = tables(before)
    print("# 表 " + " / ".join(f"{h[:30]} {len(r)} 行" for h, r in tb.items()) + f"・違い {len(diff)}")
    for d in diff:
        print(f"- {d}")
    return 1 if diff else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
