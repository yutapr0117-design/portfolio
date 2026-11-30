#!/usr/bin/env python3
"""pdf_text.py — 判決・法令の PDF から字を取り出す、標準ライブラリだけの小さな取り出し器 (2026-11-30・d7)。

**なぜ在るか**: 法令や判決の写しを `add_law_snapshot.py --pdf-tool` で置くとき、7f (欧文の判決) と 72 (courts.go.jp の和文の判決) が別々に
scratchpad で書いた取り出し器を使っていた。scratchpad は再起動で消え、写しのヘッダの `--pdf-tool` が名指す道具が後で辿れなくなるので、
1 本にまとめてここに置く。外の依存は無い (zlib と re だけ・C1 は配信するサイトの話で、この道具はサイトに載らない)。

**読むもの**: 無filterまたは対応する filter を指定順に解いた stream を開き、(1) ToUnicode の CMap (beginbfchar / beginbfrange) から字の表を作り、(2) Tj / TJ の
文字列を読む —— 欧文の `(…)` は 8 進の escape を戻して cp1252 で、和文の `<…>` は字の表で 2 byte (または 1 byte) ずつ解く。
Td / TD / T* / ET は改行、TJ の中の -200 より大きく詰める数は空白として扱う (7f の版の判定)。

**2026-11-30 に足した 2 つの型** (72 の依頼: legislation.gov.uk の EU 追及権指令 2001/84 の PDF 1.2 が「字の表 0」で化けた):
  (a) stream の filter の前段の ASCII85 (`/Filter [ /ASCII85Decode /FlateDecode ]`) —— ASCII85 を解いてから Flate を解く。
  (b) ToUnicode を持たず `/Encoding << /Differences [ 1 /E /N … ] >>` の字形名で字を決める Type1 / Type1C のフォント —— 資源の名 (/F1) から
      フォントの obj の Differences を引き、`/F1 9 Tf` で切り替わるフォントごとに `(…)` の byte を字形名 → 字 (GLYPHS) で読む。
  手元の PDF 4 本 (courts.go.jp の判決 3・欧文 1) は、足す前と出力が byte 単位で同じ (既定・--hex-only の両方)。

**限り (結果の読み方)**:
  - Differences の表は資源の名ごとに 1 つで、名が頁ごとに別のフォントを指す PDF では後の頁の対応で上書きする。GLYPHS に無い字形名は字化けに数える。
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

import base64
import re
import sys
import zlib

REPL = "�"


def _decode_stream(dict_part: bytes, body: bytes) -> bytes | None:
    """Filter が無ければ生の stream、在れば指定の順で解く (PDF 32000-1 §7.3.8.2)。

    対応する filter は ASCII85Decode と FlateDecode。未対応の filter / DecodeParms は
    推測して解かない。画像などもあるので None は「この stream を取り出せない」を表す。
    """
    declared = re.search(rb"/Filter\s*(\[[^\]]*\]|/[A-Za-z0-9]+)", dict_part)
    if re.search(rb"/(?:F|FFilter|FDecodeParms)\b", dict_part):
        return None
    # null は既定値を指定する。予測器等のパラメータ付き filter は実装しない。
    params = re.search(rb"/DecodeParms\b", dict_part)
    if params and not re.match(rb"\s+null(?=[\s/>])", dict_part[params.end():]):
        return None
    if declared is None:
        return None if re.search(rb"/Filter\b", dict_part) else body
    filters = re.findall(rb"/([A-Za-z0-9]+)", declared.group(1))
    if any(f not in (b"ASCII85Decode", b"FlateDecode") for f in filters):
        return None
    for filt in filters:
        try:
            if filt == b"ASCII85Decode":
                raw = re.sub(rb"\s", b"", body)
                if raw.startswith(b"<~"):
                    raw = raw[2:]
                body = base64.a85decode(b"<~" + raw, adobe=True)
            else:
                body = zlib.decompress(body)
        except (ValueError, zlib.error):
            return None
    return body


def streams(data: bytes) -> list[bytes]:
    """stream の Length (直値または整数 object への参照) で境界を決める。

    本文に endstream の文字が現れても切らず、終端語の一部を次の stream と読まない。
    未対応の filter / 壊れた長さは飛ばす。PDF 全体の完全性はこの道具では証明しない。
    """
    out = []
    integers = {(int(n), int(g)): int(v) for n, g, v in re.findall(
        rb"\b(\d+)\s+(\d+)\s+obj\s+(\d+)\s+endobj\b", data)}
    pattern = rb"\b\d+\s+\d+\s+obj\s*(<<(?:(?!\bendobj\b).)*?>>)\s*stream(?:\r\n|\r|\n)"
    end = 0
    for m in re.finditer(pattern, data, re.S):
        if m.start() < end:
            continue
        dict_part = m.group(1)
        length = re.search(rb"/Length\s+(\d+)(?:\s+(\d+)\s+R)?(?=[\s/>])", dict_part)
        if length is None:
            continue
        size = (integers.get((int(length.group(1)), int(length.group(2))))
                if length.group(2) is not None else int(length.group(1)))
        if size is None:
            continue
        a = m.end()
        b = a + size
        tail = re.match(rb"(?:\r\n|\r|\n)?endstream\b", data[b:])
        if tail is None:
            continue
        end = b + tail.end()
        dec = _decode_stream(dict_part, data[a:b])
        if dec is not None:
            out.append(dec)
    return out


def stream_self_test() -> int:
    """法源の取得に必要な stream の対照。実際の法源は読み書きしない。"""
    plain = b"BT (does not grant permission) Tj ET"

    def obj(body: bytes, filters: bytes = b"", length: bytes | None = None) -> bytes:
        value = str(len(body)).encode() if length is None else length
        return (b"1 0 obj\n<< /Length " + value + b" " + filters + b" >>\nstream\n"
                + body + b"\nendstream\nendobj\n")

    a85 = base64.a85encode(plain, adobe=True)
    flate = zlib.compress(plain)
    cases = [
        ("unfiltered", obj(plain), [plain]),
        ("empty filter array", obj(plain, b"/Filter []"), [plain]),
        ("Flate", obj(flate, b"/Filter /FlateDecode"), [plain]),
        ("ASCII85", obj(a85, b"/Filter /ASCII85Decode"), [plain]),
        ("ASCII85 PDF EOD", obj(a85[2:], b"/Filter /ASCII85Decode"), [plain]),
        ("ASCII85 then Flate", obj(base64.a85encode(flate, adobe=True),
                                   b"/Filter [/ASCII85Decode /FlateDecode]"), [plain]),
        ("Flate then ASCII85", obj(zlib.compress(a85[2:]),
                                   b"/Filter [/FlateDecode /ASCII85Decode]"), [plain]),
        ("indirect length", obj(plain, length=b"7 0 R")
         + b"7 0 obj\n" + str(len(plain)).encode() + b"\nendobj\n", [plain]),
        ("literal endstream", obj(b"BT (endstream) Tj ET"), [b"BT (endstream) Tj ET"]),
        ("large dictionary", obj(flate, b"/Filter /FlateDecode /Note (" + b"x" * 700 + b")"), [plain]),
        ("mixed streams", obj(flate, b"/Filter /FlateDecode") + obj(plain), [plain, plain]),
        ("unknown filter", obj(flate, b"/Filter [/FlateDecode /LZWDecode]"), []),
        ("unsupported parameters", obj(flate, b"/Filter /FlateDecode /DecodeParms << /Predictor 12 >>"), []),
        ("truncated compressed data", obj(flate[:-2], b"/Filter /FlateDecode"), []),
        ("short declared length", obj(plain, length=b"2"), []),
        ("long declared length", obj(plain, length=b"99999"), []),
        ("missing length object", obj(plain, length=b"7 0 R"), []),
        ("default parameters", obj(flate, b"/Filter /FlateDecode /DecodeParms null"), [plain]),
    ]
    for label, data, want in cases:
        got = streams(data)
        if got != want:
            raise AssertionError(f"{label}: {got!r} != {want!r}")
    # 実際の本文の取り出しにも無filterと順序を通し、「字化け0・本文なし」の成功を検出する。
    for label, data, want in cases[:8]:
        body, _ = text(data)
        if body.strip() != "does not grant permission":
            raise AssertionError(f"{label}: text={body!r}")
    print(f"stream-self-test: {len(cases) + 8} passed")
    return 0


# Differences の字形名 → 字 (2026-11-30・72 の依頼): Type1 / Type1C のフォントが ToUnicode を持たず、`/Encoding << /Differences [ 1 /E /N … ] >>`
#   の字形名で字を決める PDF のため。1 字の名 (A〜Z・a〜z) はその字。ほかは Adobe Glyph List のよく使う名だけを持つ (無い名は REPL)
GLYPHS = {
    "space": " ", "period": ".", "comma": ",", "colon": ":", "semicolon": ";", "hyphen": "-", "endash": "–", "emdash": "—",
    "parenleft": "(", "parenright": ")", "bracketleft": "[", "bracketright": "]", "braceleft": "{", "braceright": "}",
    "slash": "/", "backslash": "\\", "quoteright": "’", "quoteleft": "‘", "quotesingle": "'", "quotedbl": '"',
    "quotedblleft": "“", "quotedblright": "”", "percent": "%", "ampersand": "&", "asterisk": "*", "question": "?",
    "exclam": "!", "section": "§", "paragraph": "¶", "degree": "°", "plus": "+", "equal": "=", "less": "<", "greater": ">",
    "numbersign": "#", "dollar": "$", "at": "@", "underscore": "_", "bar": "|", "bullet": "•", "ellipsis": "…",
    "zero": "0", "one": "1", "two": "2", "three": "3", "four": "4", "five": "5", "six": "6", "seven": "7", "eight": "8", "nine": "9",
    "fi": "fi", "fl": "fl", "ff": "ff", "ffi": "ffi", "ffl": "ffl",
    "eacute": "é", "egrave": "è", "ecircumflex": "ê", "edieresis": "ë", "agrave": "à", "aacute": "á", "acircumflex": "â",
    "adieresis": "ä", "ccedilla": "ç", "odieresis": "ö", "oacute": "ó", "ocircumflex": "ô", "udieresis": "ü", "uacute": "ú",
    "ugrave": "ù", "ucircumflex": "û", "iacute": "í", "icircumflex": "î", "idieresis": "ï", "ntilde": "ñ", "germandbls": "ß",
    "Eacute": "É", "Adieresis": "Ä", "Odieresis": "Ö", "Udieresis": "Ü", "euro": "€", "sterling": "£",
}


def glyph_char(name: str) -> str:
    if len(name) == 1:
        return name
    if name in GLYPHS:
        return GLYPHS[name]
    m = re.fullmatch(r"uni([0-9A-Fa-f]{4})", name)
    return chr(int(m.group(1), 16)) if m else REPL


def font_differences(data: bytes) -> dict[bytes, dict[int, str]]:
    """フォントの資源の名 (/F1 …) → Differences の表 (code → 字)。資源の dict (`/Font << /F1 27 0 R … >>`) → フォントの obj の
    `/Encoding` (参照か inline) → Differences。限り: 資源の名が頁ごとに別のフォントを指す PDF では、後の頁の対応で上書きする。"""
    objs = {int(m.group(1)): m.group(2) for m in re.finditer(rb"(\d+) 0 obj(.*?)endobj", data, re.S)}

    def diff_of(enc: bytes) -> dict[int, str] | None:
        mr = re.match(rb"\s*(\d+) 0 R", enc)
        if mr:
            enc = objs.get(int(mr.group(1)), b"")
        md = re.search(rb"/Differences\s*\[(.*?)\]", enc, re.S)
        if not md:
            return None
        table, code = {}, 0
        for tok in re.findall(rb"\d+|/[^\s/\[\]<>()]+", md.group(1)):
            if tok[:1] == b"/":
                table[code] = glyph_char(tok[1:].decode("latin-1"))
                code += 1
            else:
                code = int(tok)
        return table
    out: dict[bytes, dict[int, str]] = {}
    for mf in re.finditer(rb"/Font\s*<<(.*?)>>", data, re.S):
        for name, num in re.findall(rb"/(\S+?)\s+(\d+) 0 R", mf.group(1)):
            fo = objs.get(int(num), b"")
            me = re.search(rb"/Encoding\s*(\d+ 0 R|<<.*?>>)", fo, re.S)
            t = diff_of(me.group(1)) if me else None
            if t:
                out[name] = t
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


def _literal(s: bytes, table: dict[int, str] | None = None) -> str:
    s = re.sub(rb"\\([0-7]{1,3})", lambda x: bytes([int(x.group(1), 8) & 0xFF]), s)
    s = s.replace(rb"\(", b"(").replace(rb"\)", b")").replace(rb"\\", b"\\")
    if table:   # Differences の字形名で字を決めるフォント (font_differences)
        return "".join(table.get(c, bytes([c]).decode("cp1252", "replace")) for c in s)
    return s.decode("cp1252", "replace")


def text(data: bytes, hex_only: bool = False) -> tuple[str, dict[str, int]]:
    sts = streams(data)
    cmap = to_unicode(sts)
    diffs = font_differences(data)
    width = 4 if any(k > 0xFF for k in cmap) else 2   # 和文の CID は 2 byte (16 進 4 桁)
    out = []
    for s in sts:
        if b"TJ" not in s and b"Tj" not in s:
            continue
        txt: list[str] = []
        table = None   # いまの Tf のフォントの Differences の表 (無ければ cp1252)
        for tm in re.finditer(rb"\[(.*?)\]\s*TJ|\(((?:\\.|[^\\)])*)\)\s*Tj|<([0-9A-Fa-f]+)>\s*Tj|(T\*|Td|TD|ET)|/(\S+?)\s+-?[\d.]+\s+Tf", s, re.S):
            if tm.group(5) is not None:
                table = diffs.get(tm.group(5))
                continue
            if tm.group(4):
                txt.append("\n" if tm.group(4) in (b"T*", b"ET", b"TD") else " ")
                continue
            seg = (tm.group(1) if tm.group(1) is not None
                   else b"(" + tm.group(2) + b")" if tm.group(2) is not None else b"<" + tm.group(3) + b">")
            for sm in re.finditer(rb"\(((?:\\.|[^\\)])*)\)|<([0-9A-Fa-f]+)>|(-?\d+(?:\.\d+)?)", seg):
                if sm.group(1) is not None:
                    if not hex_only:
                        txt.append(_literal(sm.group(1), table))
                elif sm.group(2) is not None:
                    h = sm.group(2).decode()
                    for i in range(0, len(h) - width + 1, width):
                        txt.append(cmap.get(int(h[i:i + width], 16), REPL))
                elif float(sm.group(3)) < -200:
                    txt.append(" ")
        out.append("".join(txt))
    body = "\n".join(out)
    return body, {"cmap": len(cmap), "streams": len(sts), "repl": body.count(REPL), "diffs": len(diffs)}


def main(argv: list[str]) -> int:
    if argv == ["--stream-self-test"]:
        return stream_self_test()
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if argv else 2
    with open(argv[0], "rb") as fh:
        body, st = text(fh.read(), hex_only="--hex-only" in argv)
    sys.stderr.write(f"字の表 {st['cmap']}・Differences のフォント {st['diffs']}・stream {st['streams']}・字化け {st['repl']}\n")
    sys.stdout.write(body)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
