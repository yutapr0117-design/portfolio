#!/usr/bin/env python3
r"""backfill_read_through.py — READ-THREADS の旧い行に 3 列目「どの通まで読んだか」を埋める (2026-12-07・統合の案・機械層)。

**なぜ在るか**: 3 列目 (#8193) より前に書いた読了の行には「どの通まで読んだか」が無く、census はそれらの会話の「読了の後に届いた通」を
判定できない (950 行)。行を足した commit の時刻 (その行が初めて READ-THREADS*.txt に現れた commit) を「読んだ時点」とみなし、その時刻
以前の、その会話の最後の通の時刻を 3 列目に入れる —— 読んだ時点で在った通まで。commit は読んだ後なので、読んだ時点より後で commit
の前に届いた通も「読んだ」に入る (逆側: 甘い向き)。commit の時刻より前に通が 1 つも無い会話は埋めない (知らせる)。

使い方:
    DOSSIER_ARCHIVE_CACHE=~/osi-archive-cache python3 .github/scripts/backfill_read_through.py           # 埋める値と、埋めた後の N を出す
    DOSSIER_ARCHIVE_CACHE=~/osi-archive-cache python3 .github/scripts/backfill_read_through.py --apply   # 書く
"""
from __future__ import annotations

import datetime
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".github" / "scripts"))


def first_added(root: Path = ROOT) -> dict[str, int]:
    """READ-THREADS*.txt の各行 (日付<TAB>件名) が初めて足された commit の時刻 (epoch)。分冊の移動 (2026-11-16) は初出を変えない。"""
    log = subprocess.run(["git", "-C", str(root), "log", "--reverse", "-p", "--no-color", "--format=@@COMMIT %ct",
                          "--", "LICENSES/READ-THREADS*.txt"], text=True, capture_output=True, check=True).stdout
    seen: dict[str, int] = {}
    ct = 0
    for ln in log.splitlines():
        if ln.startswith("@@COMMIT "):
            ct = int(ln.split()[1])
        elif ln.startswith("+") and not ln.startswith("+++") and "\t" in ln and not ln.startswith("+#"):
            parts = ln[1:].split("\t")
            seen.setdefault("\t".join(parts[:2]), ct)
    return seen


def plan(root: Path = ROOT) -> tuple[list[tuple[Path, int, str, str, float]], list[str]]:
    """[(file, 行番号, 旧い行, 新しい行, commit と最後の通の差 (時間))] と、埋められない行。"""
    from census_decision_statements import conv_for, conversations, title_key
    from _lib_census_rows import _split, split_files
    convs = conversations()
    added = first_added(root)
    out, skipped = [], []
    for path in split_files("READ-THREADS", root / "LICENSES"):
        if not path.exists():
            continue
        for i, line in enumerate(path.read_text(encoding="utf-8").split("\n")):
            if not line.strip() or line.startswith("#") or "\t" not in line:
                continue
            date, title, through = _split(line)
            if through:
                continue
            ct = added.get(f"{date}\t{title}")
            conv = conv_for(convs, title_key(title), date)  # 切れた件名・後置きを落とした件名は前方一致で 1 つに決まるとき (2026-12-08)
            if ct is None or conv is None:
                skipped.append(f"{date}\t{title[:60]} ({'commit が見つからない' if ct is None else '写しに会話が無い'})")
                continue
            at = datetime.datetime.fromtimestamp(ct, datetime.timezone.utc)
            times = [m[0] for m in conv[2] if m[0] is not None and m[0] <= at]
            if not times:
                skipped.append(f"{date}\t{title[:60]} (commit より前の通が無い)")
                continue
            last = max(times).astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
            gap = (at - max(times)).total_seconds() / 3600
            out.append((path, i, line, f"{line}\t{last}", gap))
    return out, skipped


def main(argv: list[str]) -> int:
    if any(a in ("-h", "--help") for a in argv):
        print(__doc__)
        return 0
    changes, skipped = plan()
    print(f"# 3 列目を埋める行 {len(changes)}・埋められない行 {len(skipped)}")
    # 甘い向きの見直しの順 (2026-12-07・統合の依頼): commit と、埋める最後の通の差が小さい行ほど、読んだ後・commit の前に届いた通を
    #   「読んだ」に入れている見込みが高い。差の小さい順に出す (採掘がその行だけを、読みの節と突き合わせて見直す)
    near = sorted((c for c in changes if c[4] < 72), key=lambda c: c[4])
    print(f"# commit との差が 72 時間未満の行 {len(near)}（甘い向きの見直しの候補・差の小さい順）")
    for _p, _i, old, new, gap in near[:40]:
        print(f"  差 {gap:6.1f} 時間: {old.split(chr(9))[0]}\t{old.split(chr(9))[1][:60]}  → {new.split(chr(9))[-1]}")
    for s in skipped[:20]:
        print(f"  埋めない: {s}")
    if "--apply" in argv:
        by_file: dict[Path, list[str]] = {}
        for path, i, _old, new, _gap in changes:
            lines = by_file.setdefault(path, path.read_text(encoding="utf-8").split("\n"))
            lines[i] = new
        for path, lines in by_file.items():
            path.write_text("\n".join(lines), encoding="utf-8")
        print(f"書いた: {len(changes)} 行 ({len(by_file)} 冊)。census の threads で「読了の後に届いた通のある会話」を見る")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
