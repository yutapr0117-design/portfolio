#!/usr/bin/env python3
"""OpenAI Codex の 24 系列 51,189 組 (153,655 file) を、圧縮した元の文書から取り出す (議題 178 の形・2026-12-26・ドシエ 5c09fc)。

元の文書の作成: OpenAI Codex。オーナーが 24 の zip (未投稿の issue と PR と差分) で渡した。読む物は隣の `<系列>.md` か `<系列>-1.md` (手書きの冊) に在る。

  python3 -I docs/architecture/acd-1.7-trials/packs-1226/extract_packs.py RX17-0001             # 1 組を出す
  python3 -I docs/architecture/acd-1.7-trials/packs-1226/extract_packs.py RX17-0001 pr.md       # その 1 つだけ
  python3 -I docs/architecture/acd-1.7-trials/packs-1226/extract_packs.py --grep EQ17 管財人     # 題 (issue の 1 行目) を探す
  python3 -I docs/architecture/acd-1.7-trials/packs-1226/extract_packs.py --out <空の dir>      # 全部を書き出す
  python3 -I docs/architecture/acd-1.7-trials/packs-1226/extract_packs.py --self-test           # 全部を取り出し、元の zip の指紋と照らす

置き方: 系列ごとに、どの組も持つ 3 つの file を番号の順に、続けて一部の組だけが持つ差分 (extras) を、NUL でつないで xz で圧縮した。
指紋は「<番号>/<file 名> <sha256>」の行を並べた物の sha256。packs-1225-2/ の道具との違いは、番号が 1 から始まらない系列と extras を持つこと。
限り: 中身 (法的な読み) の正しさは見ない。元と同じ字が出ることだけを見る。ネットワークは使わない。
"""
import hashlib
import json
import lzma
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PACKS = json.loads((HERE / "packs.json").read_text(encoding="utf-8"))


def load(name):
    """系列の [(番号, file 名, 本文)]。並びは圧縮した時と同じ。"""
    info = PACKS[name]
    text = lzma.decompress((HERE / f"{name.lower()}.xz").read_bytes()).decode("utf-8").split("\0")
    names, first = info["files"], info["first"]
    keys = [(first + i, f) for i in range(info["sets"]) for f in names] + [tuple(x) for x in info["extras"]]
    if len(text) != len(keys):
        raise SystemExit(f"{name}: file の数が合わない ({len(text)})")
    return [(f"{name}-{n:04}", f, t) for (n, f), t in zip(keys, text)]


def digest(rows):
    h = hashlib.sha256()
    for i, f, t in rows:
        h.update(f"{i}/{f} {hashlib.sha256(t.encode()).hexdigest()}\n".encode())
    return h.hexdigest()


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if argv[0] == "--self-test":
        bad = 0
        for name, info in PACKS.items():
            rows = load(name)
            same = digest(rows) == info["digest"]
            bad += not same
            print(name, f"{info['sets']:,} 組・{len(rows):,} file", "元の zip と同じ" if same else "元と違う")
        return 1 if bad else 0
    if argv[0] == "--grep":
        for i, f, t in load(argv[1]):
            if f.lower() == "issue.md" and argv[2] in t.split("\n", 1)[0]:
                print(i, t.split("\n", 1)[0].lstrip("# "))
        return 0
    if argv[0] == "--out":
        root = Path(argv[1])
        if root.exists() and any(root.iterdir()):
            raise SystemExit("空の dir を指す (上書きしない)")
        for name in PACKS:
            for i, f, t in load(name):
                (root / name / i).mkdir(parents=True, exist_ok=True)
                (root / name / i / f).write_bytes(t.encode("utf-8"))
        return 0
    name = argv[0].rpartition("-")[0]
    if name not in PACKS:
        raise SystemExit("番号は " + "・".join(f"{n}-{v['first']:04}〜{v['first'] + v['sets'] - 1}" for n, v in PACKS.items()))
    hit = [(f, t) for i, f, t in load(name) if i == argv[0] and (len(argv) < 2 or f == argv[1])]
    if not hit:
        raise SystemExit("その番号か file が無い")
    for f, t in hit:
        print(t if len(argv) > 1 else f"===== {f}\n{t}", end="")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
