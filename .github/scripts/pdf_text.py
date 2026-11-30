#!/usr/bin/env python3
"""pdf_text.py — 判決・法令の PDF から字を取り出す、標準ライブラリだけの小さな取り出し器 (2026-11-30・d7)。

**なぜ在るか**: 法令や判決の写しを `add_law_snapshot.py --pdf-tool` で置くとき、7f (欧文の判決) と 72 (courts.go.jp の和文の判決) が別々に
scratchpad で書いた取り出し器を使っていた。scratchpad は再起動で消え、写しのヘッダの `--pdf-tool` が名指す道具が後で辿れなくなるので、
1 本にまとめてここに置く。外の依存は無い (zlib と re だけ・C1 は配信するサイトの話で、この道具はサイトに載らない)。

**読むもの**: FlateDecode の stream を開き、(1) ToUnicode の CMap (beginbfchar / beginbfrange) から字の表を作り、(2) Tj / TJ の
文字列を読む —— 欧文の `(…)` は 8 進の escape を戻して cp1252 で、和文の `<…>` は字の表で 2 byte (または 1 byte) ずつ解く。
Td / TD / T* / ET は改行、TJ の中の -200 より大きく詰める数は空白として扱う (7f の版の判定)。

**限り (結果の読み方)**:
  - font ごとの CMap を 1 つの表に合わせる。同じ code を別の字に当てる font が 2 つ在る PDF では字が混ざる —— 写しの照合は逐語の一致で
    見るので、混ざっても偽の一致にはならず、一致しないだけ (72)。
  - 字の並びは content stream の順で、段組みや表の読み順は直さない。暗号化・画像だけの PDF は読めない (字化けの数を stderr に出す)。
  - 取り出した字はモデルを通していないが、バイト単位の写しでもない。add_law_snapshot.py の Form はそう書く (`--pdf-tool`)。

使い方: python3 .github/scripts/pdf_text.py <file.pdf> [--hex-only] > out.txt   (stderr に「字の表 N・stream N・字化け N」)
  courts.go.jp の判決は余白の行番号 (1・5・10 …) を欧文の `(…)` で持つので、既定の出力には行番号と段の印 (1)・(2) が混ざる。
  --hex-only は和文の `<…>` だけを読む (72 の版と同じ出力・段の印も落ちる)。逐語を照らすときは、行番号が文の間に入って一致を切らないよう
  --hex-only の出力で当て、段の印は既定の出力で確かめる。
実測 (2026-11-30): courts.go.jp の判決 3 本 (トーセ事件の 2 審・宇宙戦艦ヤマト事件) で主文から裁判官名まで字化け 0 (72 の版)。
"""
from __future__ import annotations

import re
import sys
import zlib

REPL = "�"


def streams(data: bytes) -> list[bytes]:
    """FlateDecode で開ける stream を順に。開けないもの (画像など) は飛ばす。"""
    out = []
    for m in re.finditer(rb"stream\r?\n", data):
        a = m.end()
        b = data.find(b"endstream", a)
        if b < 0:
            continue
        try:
            out.append(zlib.decompressobj().decompress(data[a:b]))
        except zlib.error:
            continue
    return out


def to_unicode(sts: list[bytes]) -> dict[int, str]:
    """ToUnicode の CMap (bfchar / bfrange) を 1 つの表へ合わせる (font ごとには分けない —— 限りは docstring)。"""
    cmap: dict[int, str] = {}

    def u(h: bytes) -> str:
        return bytes.fromhex(h.decode()).decode("utf-16-be", "replace")
    for s in sts:
        for blk in re.findall(rb"beginbfchar(.*?)endbfchar", s, re.S):
            for src, dst in re.findall(rb"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>", blk):
                cmap[int(src, 16)] = u(dst)
        for blk in re.findall(rb"beginbfrange(.*?)endbfrange", s, re.S):
            for lo, hi, rest in re.findall(rb"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*(\[[^\]]*\]|<[0-9A-Fa-f]+>)", blk):
                lo_i, hi_i = int(lo, 16), int(hi, 16)
                if rest.startswith(b"["):
                    for i, d in enumerate(re.findall(rb"<([0-9A-Fa-f]+)>", rest)):
                        cmap[lo_i + i] = u(d)
                else:
                    base = bytes.fromhex(rest[1:-1].decode())
                    n = int.from_bytes(base, "big")
                    for c in range(lo_i, hi_i + 1):
                        cmap[c] = (n + c - lo_i).to_bytes(len(base), "big").decode("utf-16-be", "replace")
    return cmap


def _literal(s: bytes) -> str:
    s = re.sub(rb"\\([0-7]{1,3})", lambda x: bytes([int(x.group(1), 8) & 0xFF]), s)
    s = s.replace(rb"\(", b"(").replace(rb"\)", b")").replace(rb"\\", b"\\")
    return s.decode("cp1252", "replace")


def text(data: bytes, hex_only: bool = False) -> tuple[str, dict[str, int]]:
    sts = streams(data)
    cmap = to_unicode(sts)
    width = 4 if any(k > 0xFF for k in cmap) else 2   # 和文の CID は 2 byte (16 進 4 桁)
    out = []
    for s in sts:
        if b"TJ" not in s and b"Tj" not in s:
            continue
        txt: list[str] = []
        for tm in re.finditer(rb"\[(.*?)\]\s*TJ|\(((?:\\.|[^\\)])*)\)\s*Tj|<([0-9A-Fa-f]+)>\s*Tj|(T\*|Td|TD|ET)", s, re.S):
            if tm.group(4):
                txt.append("\n" if tm.group(4) in (b"T*", b"ET", b"TD") else " ")
                continue
            seg = (tm.group(1) if tm.group(1) is not None
                   else b"(" + tm.group(2) + b")" if tm.group(2) is not None else b"<" + tm.group(3) + b">")
            for sm in re.finditer(rb"\(((?:\\.|[^\\)])*)\)|<([0-9A-Fa-f]+)>|(-?\d+(?:\.\d+)?)", seg):
                if sm.group(1) is not None:
                    if not hex_only:
                        txt.append(_literal(sm.group(1)))
                elif sm.group(2) is not None:
                    h = sm.group(2).decode()
                    for i in range(0, len(h) - width + 1, width):
                        txt.append(cmap.get(int(h[i:i + width], 16), REPL))
                elif float(sm.group(3)) < -200:
                    txt.append(" ")
        out.append("".join(txt))
    body = "\n".join(out)
    return body, {"cmap": len(cmap), "streams": len(sts), "repl": body.count(REPL)}


def main(argv: list[str]) -> int:
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if argv else 2
    with open(argv[0], "rb") as fh:
        body, st = text(fh.read(), hex_only="--hex-only" in argv)
    sys.stderr.write(f"字の表 {st['cmap']}・stream {st['streams']}・字化け {st['repl']}\n")
    sys.stdout.write(body)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
