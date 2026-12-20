#!/usr/bin/env python3
"""pdf_text.py — 判決・法令の PDF から字を取り出す、標準ライブラリだけの小さな取り出し器 (2026-11-30・d7)。

**なぜ在るか**: 法令や判決の写しを `add_law_snapshot.py --pdf-tool` で置くとき、7f (欧文の判決) と 72 (courts.go.jp の和文の判決) が別々に
scratchpad で書いた取り出し器を使っていた。scratchpad は再起動で消え、写しのヘッダの `--pdf-tool` が名指す道具が後で辿れなくなるので、
1 本にまとめてここに置く。外の依存は無い (zlib と re だけ・C1 は配信するサイトの話で、この道具はサイトに載らない)。

**読むもの**: 無filterまたは対応する filter を指定順に解いた stream を開き、(1) ToUnicode の CMap (beginbfchar / beginbfrange) から字の表を作り、(2) Tj / TJ の
文字列を読む —— 欧文の `(…)` は括弧の入れ子と escape を読んで cp1252 で、和文の `<…>` は CMap の定義幅で解く。
Td / TD / T* / ET は改行、TJ の中の -200 より大きく詰める数は空白として扱う (7f の版の判定)。

**2026-11-30 に足した 2 つの型** (72 の依頼: legislation.gov.uk の EU 追及権指令 2001/84 の PDF 1.2 が「字の表 0」で化けた):
  (a) stream の filter の前段の ASCII85 (`/Filter [ /ASCII85Decode /FlateDecode ]`) —— ASCII85 を解いてから Flate を解く。
  (b) ToUnicode を持たず `/Encoding << /Differences [ 1 /E /N … ] >>` の字形名で字を決める Type1 / Type1C のフォント —— 資源の名 (/F1) から
      フォントの obj の Differences を引き、`/F1 9 Tf` で切り替わるフォントごとに `(…)` の byte を字形名 → 字 (GLYPHS) で読む。
  手元の PDF 4 本 (courts.go.jp の判決 3・欧文 1) は、足す前と出力が byte 単位で同じ (既定・--hex-only の両方)。

**LZWDecode と解けない filter の名指し (2026-12-20・採掘の依頼・機械層)**: WIPO Lex の ZA005 (南ア実演家保護法 1967・PDF-1.3) は
  本文の content stream が LZWDecode で、解かないまま「頁 5・font 0・stream 5・字化け 0」と rc 0 で出し、本文は 1 字も出なかった
  (無いと黙る型)。LZWDecode (9〜12 bit・EarlyChange 既定 1・`/DecodeParms << /EarlyChange 0 >>` も読む) を解くようにした。
  なお解けない filter の stream (画像・xref を除く) が在れば、stderr に filter の名と数を出す。本文が空なら rc 3 で止める。
  ZA005 は採掘の使い捨ての解き手と同じ逐語の 7 行を出す。手元の 4 本は 3 モードとも出力が byte で同じ。

**限り (結果の読み方)**:
  - Differences の表は資源の名ごとに 1 つで、名が頁ごとに別のフォントを指す PDF では後の頁の対応で上書きする。GLYPHS に無い字形名は字化けに数える。
  - 既定は font ごとの CMap を 1 つの表に合わせ、符号幅は最大のものを使う。同じ code に異なる Unicode が在るときは、合成できないので
    本文を出さず exit 2 で止める。そのときは `--per-font` で読む (下)。
    字化け 0 は完全な抽出の証明ではなく、写しは元の PDF と照らす。

**`--per-font` (2026-12-03・採掘の依頼・機械層)**: 頁ごとに資源の名 (`/F1`) → font の obj → その font の ToUnicode / Differences で字を解く。
  表を 1 つに合わせないので、同じ code に font ごとに別の字を当てる PDF でも止まらない (ベルギー下院の 55K2608007 ほか、手元の 26 本の
  うち 8 本が既定では CMapConflict で止まり、--per-font では 8 本とも字化け 0)。読み方は PDF 32000-1 に従う —— 頁は catalog → /Pages
  → /Kids の順、資源は /Parent から継ぐ、object stream (/ObjStm) の中の obj も開く、Form XObject の字は `Do` の位置に置く、
  単純フォント (Type1・TrueType) の code は ToUnicode の鍵が 4 桁でも 1 byte、Type0 は鍵の幅 (採掘の手の版の学び: codespacerange が
  1 byte を名乗り鍵が 2 byte の CMap が在る)。限り: xref を読まず file の順で後勝ち・Type3 の字形と段組みの読み順は直さない・
  暗号化は読めない。非衝突の 18 本で既定の出力との差は数 byte (頁の区切りの改行)・字化けは減るか同じ。
  既定の出力は、この取り込みの前後で手元の 26 本 × 2 モード (既定・--hex-only) が byte 単位で同じ。
  - 2 byte の字の表 (codespace が 16 進 4 桁) を持つ PDF の `(…)` の literal は、全部の 2 byte の code が字の表に在るときだけ
    字の表で読む (2026-12-01・EDPB の PDF で NUL が字の間に入った)。1 つでも無ければ従来どおり cp1252 で 1 byte ずつ読む。
  - 字の並びは content stream の順で、段組みや表の読み順は直さない。暗号化・画像だけの PDF は読めない (字化けの数を stderr に出す)。
  - 取り出した字はモデルを通していないが、バイト単位の写しでもない。add_law_snapshot.py の Form はそう書く (`--pdf-tool`)。

使い方: python3 .github/scripts/pdf_text.py <file.pdf> [--hex-only] [--per-font] > out.txt   (stderr に「字の表 N・stream N・字化け N」・
  --per-font は頭に「頁 N・font N」)
対照: python3 .github/scripts/pdf_text.py --self-test   (標準ライブラリの一時 PDF のみ・実際の法源は読み書きしない)
  courts.go.jp の判決は余白の行番号 (1・5・10 …) を欧文の `(…)` で持つので、既定の出力には行番号と段の印 (1)・(2) が混ざる。
  --hex-only は和文の `<…>` だけを読む (72 の版と同じ出力・段の印も落ちる)。逐語を照らすときは、行番号が文の間に入って一致を切らないよう
  --hex-only の出力で当て、段の印は既定の出力で確かめる。
文字列の構文: Adobe PDF Reference 1.7 §3.2.3 / §5.9.2。括弧・TJ 配列・命令の境界を分け、escape を左から1回読む。
実測 (2026-11-30): courts.go.jp の判決 3 本 (トーセ事件の 2 審・宇宙戦艦ヤマト事件) で主文から裁判官名まで字化け 0 (72 の版)。
"""
from __future__ import annotations

import base64
import re
import sys
import zlib

REPL = "�"


class CMapConflict(ValueError):
    """font を分けない抽出では、同じ code の異なる Unicode を決められない。"""


# stream の境界と filter の解き手 (LZWDecode を含む) は _lib_pdf_streams.py に在る (2026-12-20・1,000 行を越えて分けた)
from _lib_pdf_streams import (UNDECODED, _decode_stream, _lzw_decode, _lzw_encode,  # noqa: E402,F401
                              object_streams, streams)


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
        ("unknown filter", obj(flate, b"/Filter [/FlateDecode /RunLengthDecode]"), []),
        ("LZW", obj(_lzw_encode(plain), b"/Filter /LZWDecode"), [plain]),
        ("LZW EarlyChange 0", obj(_lzw_encode(plain, early=0), b"/Filter /LZWDecode /DecodeParms << /EarlyChange 0 >>"), [plain]),
        # 幅が 9 → 10 bit に変わる長さ。EarlyChange を無視すると変わり目が 1 つずれて化ける
        ("LZW EarlyChange 0 past 511", obj(_lzw_encode(bytes(range(256)) * 4, early=0), b"/Filter /LZWDecode /DecodeParms << /EarlyChange 0 >>"),
         [bytes(range(256)) * 4]),
        ("Flate then LZW", obj(_lzw_encode(flate), b"/Filter [/LZWDecode /FlateDecode]"), [plain]),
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
    out: dict[bytes, dict[int, str]] = {}
    for mf in re.finditer(rb"/Font\s*<<(.*?)>>", data, re.S):
        for name, num in re.findall(rb"/(\S+?)\s+(\d+) 0 R", mf.group(1)):
            t = _font_differences_of(objs.get(int(num), b""), objs)
            if t:
                out[name] = t
    return out


def _font_differences_of(font: bytes, objs: dict[int, bytes]) -> dict[int, str] | None:
    """フォントの obj の `/Encoding` (参照か inline) の Differences の表 (code → 字)。無ければ None。"""
    me = re.search(rb"/Encoding\s*(\d+ 0 R|<<.*?>>)", font, re.S)
    if not me:
        return None
    enc = me.group(1)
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


def to_unicode(sts: list[bytes]) -> dict[int, str]:
    """ToUnicode の CMap を合わせる。同じ code の異値は後勝ちにせず拒否する。"""
    cmap: dict[int, str] = {}

    def put(code: int, value: str) -> None:
        if code in cmap and cmap[code] != value:
            raise CMapConflict(f"ToUnicode の code 0x{code:X} に異なる Unicode {cmap[code]!r} / {value!r} がある。"
                               "--per-font (font ごとの表で読む) を使い、元の PDF と照らす")
        cmap[code] = value

    def u(h: bytes) -> str:
        return bytes.fromhex(h.decode()).decode("utf-16-be", "replace")
    for s in sts:
        for blk in re.findall(rb"beginbfchar(.*?)endbfchar", s, re.S):
            for src, dst in re.findall(rb"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>", blk):
                put(int(src, 16), u(dst))
        for blk in re.findall(rb"beginbfrange(.*?)endbfrange", s, re.S):
            for lo, hi, rest in re.findall(rb"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*(\[[^\]]*\]|<[0-9A-Fa-f]+>)", blk):
                lo_i, hi_i = int(lo, 16), int(hi, 16)
                if rest.startswith(b"["):
                    for i, d in enumerate(re.findall(rb"<([0-9A-Fa-f]+)>", rest)):
                        put(lo_i + i, u(d))
                else:
                    base = bytes.fromhex(rest[1:-1].decode())
                    n = int.from_bytes(base, "big")
                    for c in range(lo_i, hi_i + 1):
                        put(c, (n + c - lo_i).to_bytes(len(base), "big").decode("utf-16-be", "replace"))
    return cmap


def code_width(sts: list[bytes]) -> int:
    r"""文字コードの値でなく CMap の符号幅 (16進の桁数) を読む。

    >>> code_width([b'1 begincodespacerange <0000> <FFFF> endcodespacerange'])
    4
    >>> code_width([b'1 beginbfchar <0001> <0041> endbfchar'])
    4
    >>> code_width([b'1 beginbfrange <01> <02> [<0041> <0042>] endbfrange'])
    2
    """
    widths = []
    for s in sts:
        ranges = re.findall(rb"begincodespacerange(.*?)endcodespacerange", s, re.S)
        for block in ranges:
            widths += [len(src) for src in re.findall(rb"<([0-9A-Fa-f]+)>\s*<[0-9A-Fa-f]+>", block)]
        if not ranges:
            for block in re.findall(rb"beginbfchar(.*?)endbfchar", s, re.S):
                widths += [len(src) for src in re.findall(rb"<([0-9A-Fa-f]+)>\s*<[0-9A-Fa-f]+>", block)]
            for block in re.findall(rb"beginbfrange(.*?)endbfrange", s, re.S):
                widths += [len(src) for src in re.findall(
                    rb"<([0-9A-Fa-f]+)>\s*<[0-9A-Fa-f]+>\s*(?:\[[^\]]*\]|<[0-9A-Fa-f]+>)", block)]
    return max(widths, default=2)


def _literal(s: bytes, table: dict[int, str] | None = None) -> str:
    r"""PDF Reference 1.7 §3.2.3 の escape を、再解釈せず左から1回読む。

    >>> _literal(br'\101\\101\(\)\q')
    'A\\101()q'
    >>> _literal(br'one\ntwo\tthree')
    'one\ntwo\tthree'
    >>> _literal(b'one\\\r\ntwo\r\nthree')
    'onetwo\nthree'
    """
    out, i = bytearray(), 0
    escapes = {ord(k): ord(v) for k, v in zip("nrtbf", "\n\r\t\b\f")}
    while i < len(s):
        c = s[i]
        i += 1
        if c == 92:  # backslash
            if i == len(s):
                break
            c = s[i]
            i += 1
            if c in (10, 13):
                if c == 13 and i < len(s) and s[i] == 10:
                    i += 1
                continue  # 行継続は字を足さない。
            if 48 <= c <= 55:
                start = i - 1
                while i < min(start + 3, len(s)) and 48 <= s[i] <= 55:
                    i += 1
                c = int(s[start:i], 8) & 0xFF
            else:
                c = escapes.get(c, c)
        elif c == 13:
            if i < len(s) and s[i] == 10:
                i += 1
            c = 10  # escape でない CR / CRLF は LF 1つ。
        out.append(c)
    s = bytes(out)
    if table == "raw":
        return s  # type: ignore[return-value]  —— _unescape の経路 (2 byte の字の表で読むため)
    if table:   # Differences の字形名で字を決めるフォント (font_differences)
        return "".join(table.get(c, bytes([c]).decode("cp1252", "replace")) for c in s)
    return s.decode("cp1252", "replace")


def _unescape(s: bytes) -> bytes:
    r"""literal の escape だけを解いた byte 列 (字への変換はしない)。

    >>> _unescape(br'\000A\000B')
    b'\x00A\x00B'
    """
    return _literal(s, "raw")  # type: ignore[arg-type,return-value]


def _two_byte_literal(raw: bytes, cmap: dict[int, str]) -> str | None:
    r"""2 byte の字の表 (Identity-H の CID フォントなど) の `(…)` を 2 byte ずつ字の表で読む。全部の code が表に在るときだけ。

    2026-12-01 (ドシエ役 657c33 の観測): EDPB の PDF は 65536 字の表を持ち、本文を `(\000A\000B)` の literal で出す。
    cp1252 で 1 byte ずつ読むと字の間に NUL が入った。表に無い code が 1 つでも在れば None (従来どおり cp1252) —— 1 byte の
    欧文フォントと 2 byte のフォントが同じ PDF に在るとき、欧文の literal を 2 byte で誤読しないため。

    >>> _two_byte_literal(b'\x00A\x00B', {0x41: 'A', 0x42: 'B'})
    'AB'
    >>> _two_byte_literal(b'AB', {0x41: 'A'}) is None
    True
    >>> _two_byte_literal(b'\x00A\x00', {0x41: 'A'}) is None
    True
    """
    if not raw or len(raw) % 2:
        return None
    codes = [int.from_bytes(raw[i:i + 2], "big") for i in range(0, len(raw), 2)]
    if not all(code in cmap for code in codes):
        return None
    return "".join(cmap[code] for code in codes)


def _content_tokens(s: bytes):
    r"""literal を入れ子の括弧の終わりまで読み、中の Tj / ET を命令にしない。

    >>> list(_content_tokens(b'(A (nested) statement) Tj'))
    [('literal', b'A (nested) statement'), ('word', b'Tj')]
    >>> list(_content_tokens(b'[(A ] TJ) -250 (B)] TJ % (ignored) Tj'))
    [('word', b'['), ('literal', b'A ] TJ'), ('word', b'-250'), ('literal', b'B'), ('word', b']'), ('word', b'TJ')]
    >>> list(_content_tokens(b'(joined\\\nline) Tj'))
    [('literal', b'joined\\\nline'), ('word', b'Tj')]
    """
    token = re.compile(rb"%[^\r\n]*|\(|<[0-9A-Fa-f\s]*>|/[^\s\x00()<>\[\]{}/%]+|[^\s\x00()<>\[\]{}/%]+|[\[\]]")
    pos = 0
    while m := token.search(s, pos):
        value = m[0]
        pos = m.end()
        if value.startswith(b"%"):
            continue
        if value == b"(":
            start, depth = pos, 1
            while pos < len(s) and depth:
                c = s[pos]
                pos += 1
                if c == 92:  # escaped parenthesis / backslash / line ending
                    pos += 1
                elif c == 40:
                    depth += 1
                elif c == 41:
                    depth -= 1
            if depth:
                return  # 未対応・非テキストの流れは従来どおり完全性を保証しない。
            yield "literal", s[start:pos - 1]
        elif value.startswith(b"<"):
            yield "hex", re.sub(rb"\s", b"", value[1:-1])
        elif value.startswith(b"/"):
            yield "name", value[1:]
        else:
            yield "word", value


class _MergedFonts:
    """既定の読み方: 全 font の ToUnicode を 1 つの表に合わせ、Tf では Differences の表だけを切り替える。"""

    def __init__(self, cmap: dict[int, str], width: int, diffs: dict[bytes, dict[int, str]]):
        self.cmap, self.width, self.diffs, self.table = cmap, width, diffs, None

    def select(self, name: bytes | None) -> None:
        self.table = self.diffs.get(name) if name is not None else None

    def hex(self, h: str) -> list[str]:
        return [self.cmap.get(int(h[i:i + self.width], 16), REPL) for i in range(0, len(h) - self.width + 1, self.width)]

    def literal(self, sv: bytes) -> str:
        wide = _two_byte_literal(_unescape(sv), self.cmap) if self.table is None and self.width == 4 and self.cmap else None
        return wide if wide is not None else _literal(sv, self.table)

    def draw(self, name: bytes) -> str:
        return ""   # Form XObject の stream は streams() が全部を順に読むので、Do では足さない


def _show_text(s: bytes, hex_only: bool, fonts) -> str:
    """content stream の Tj / TJ の字を、fonts (select / hex / literal / draw を持つ) で解いて並べる。"""
    txt: list[str] = []
    operands, arrays = [], []
    for kind, value in _content_tokens(s):
        if kind == "word" and value == b"[":
            arrays.append([])
            continue
        if kind == "word" and value == b"]":
            if not arrays:
                continue
            kind, value = "array", arrays.pop()
        elif kind == "word" and re.fullmatch(rb"[+-]?(?:\d+(?:\.\d*)?|\.\d+)", value):
            kind = "number"
        if kind != "word":
            (arrays[-1] if arrays else operands).append((kind, value))
            continue
        if value == b"Tf" and len(operands) >= 2 and operands[-2][0] == "name":
            fonts.select(operands[-2][1])
        elif value in (b"T*", b"Td", b"TD", b"ET"):
            txt.append(" " if value == b"Td" else "\n")
        elif value == b"Do" and operands and operands[-1][0] == "name":
            txt.append(fonts.draw(operands[-1][1]))
        segs = []
        if value == b"Tj" and operands and operands[-1][0] in ("literal", "hex"):
            segs = [operands[-1]]
        elif value == b"TJ" and operands and operands[-1][0] == "array":
            segs = operands[-1][1]
        for sk, sv in segs:
            if sk == "literal":
                if not hex_only:
                    txt.append(fonts.literal(sv))
            elif sk == "hex":
                h = sv.decode()
                if len(h) % 2:
                    h += "0"  # PDF §3.2.3: 最後の半 byte だけを0で補う。
                txt.extend(fonts.hex(h))
            elif sk == "number" and float(sv) < -200:
                txt.append(" ")
        operands.clear()
    return "".join(txt)


def text(data: bytes, hex_only: bool = False) -> tuple[str, dict[str, int]]:
    sts = streams(data)
    cmap = to_unicode(sts)
    diffs = font_differences(data)
    width = code_width(sts)   # 2 byte のコードは、値が 0x00FF 以下でも 16 進 4 桁。
    fonts = _MergedFonts(cmap, width, diffs)
    out = []
    for s in sts:
        if b"TJ" not in s and b"Tj" not in s:
            continue
        fonts.select(None)   # stream ごとに Differences の表を外して始める (cp1252)
        out.append(_show_text(s, hex_only, fonts))
    body = "\n".join(out)
    return body, {"cmap": len(cmap), "streams": len(sts), "repl": body.count(REPL), "diffs": len(diffs)}


# ── --per-font (2026-12-03・採掘の依頼): 頁の資源の名 → font の obj → その font の ToUnicode で字を解く ──
#   同じ code に font ごとに別の字を当てる PDF (ベルギー下院の 55K2608007・EU 指令の PDF 1.2 ほか、手元の 26 本のうち 8 本) は、
#   既定の読み方 (表を 1 つに合わせる) では CMapConflict で止まる。採掘の手の版 (acd-compact/tools/pdf_perfont_7ffc.py) を取り込んだ。

def pdf_objects(data: bytes) -> tuple[dict[int, bytes], dict[int, bytes]]:
    """(object 番号 → dict の部分, object 番号 → 解いた stream)。object stream (/Type /ObjStm) の中の object も開く。

    限り: xref を読まず file の順で後勝ち (増分更新の古い版は新しい版に上書きされる)。ObjStm の中の object は、同じ番号が
    file の地に在ればそちらを採る。"""
    dicts: dict[int, bytes] = {}
    for m in re.finditer(rb"\b(\d+)\s+\d+\s+obj\b(.*?)\bendobj\b", data, re.S):
        body = m.group(2)
        cut = re.search(rb"\bstream(?:\r\n|\r|\n)", body)
        dicts[int(m.group(1))] = body[:cut.start()] if cut else body
    decoded: dict[int, bytes] = {}
    for num, dict_part, dec in object_streams(data):
        decoded[num] = dec
        if re.search(rb"/Type\s*/ObjStm\b", dict_part):
            first = re.search(rb"/First\s+(\d+)", dict_part)
            count = re.search(rb"/N\s+(\d+)", dict_part)
            if not first or not count:
                continue
            head = [int(x) for x in re.findall(rb"\d+", dec[:int(first.group(1))])][:2 * int(count.group(1))]
            pairs = list(zip(head[::2], head[1::2]))
            for i, (obj, off) in enumerate(pairs):
                a = int(first.group(1)) + off
                b = int(first.group(1)) + pairs[i + 1][1] if i + 1 < len(pairs) else len(dec)
                dicts.setdefault(obj, dec[a:b])
    return dicts, decoded


def _entry(d: bytes, key: bytes) -> bytes | None:
    r"""dict の `/key` の値 (参照 `N G R`・`<< … >>` の入れ子・`[ … ]`・名前や数の 1 語)。

    >>> _entry(b'<< /Resources << /Font << /F1 5 0 R >> >> /Contents 4 0 R >>', b'Font')
    b'<< /F1 5 0 R >>'
    >>> _entry(b'<< /Contents [4 0 R 9 0 R] /Type /Page >>', b'Contents'), _entry(b'<< /Parent 2 0 R >>', b'Parent')
    (b'[4 0 R 9 0 R]', b'2 0 R')
    >>> _entry(b'<< /FontFile 7 0 R >>', b'Font') is None
    True
    """
    m = re.search(rb"/" + re.escape(key) + rb"(?![^\s/<>\[\]()])\s*", d)
    if not m:
        return None
    rest = d[m.end():]
    ref = re.match(rb"\d+\s+\d+\s+R\b", rest)
    if ref:
        return ref.group(0)
    if rest.startswith(b"<<"):
        depth, i = 0, 0
        while i < len(rest) - 1:
            if rest[i:i + 2] == b"<<":
                depth, i = depth + 1, i + 2
                continue
            if rest[i:i + 2] == b">>":
                depth, i = depth - 1, i + 2
                if depth == 0:
                    return rest[:i]
                continue
            i += 1
        return None
    if rest.startswith(b"["):
        end = rest.find(b"]")
        return rest[:end + 1] if end >= 0 else None
    word = re.match(rb"/?[^\s/<>\[\]()]+", rest)
    return word.group(0) if word else None


def _deref(value: bytes | None, dicts: dict[int, bytes]) -> bytes:
    """参照なら参照先の dict、そうでなければ値そのもの (無ければ空)。"""
    if value is None:
        return b""
    ref = re.fullmatch(rb"\s*(\d+)\s+\d+\s+R\s*", value)
    return dicts.get(int(ref.group(1)), b"") if ref else value


def _refs(value: bytes | None) -> list[int]:
    return [int(n) for n in re.findall(rb"(\d+)\s+\d+\s+R\b", value or b"")]


def key_width(st: bytes) -> int:
    r"""font の ToUnicode の符号幅 (16 進の桁数)。bfchar / bfrange の鍵の長さを先に読み、無ければ codespacerange (採掘の手の版の学び:
    codespacerange が 1 byte を名乗り鍵が 2 byte の CMap が在り、codespacerange を先に読むと字が化けた)。

    >>> key_width(b'1 begincodespacerange <00> <FF> endcodespacerange 1 beginbfchar <0001> <0041> endbfchar')
    4
    >>> key_width(b'1 begincodespacerange <0000> <FFFF> endcodespacerange'), key_width(b'')
    (4, 2)
    """
    keys = [len(k) for blk in re.findall(rb"beginbf(?:char|range)(.*?)endbf(?:char|range)", st, re.S)
            for k in re.findall(rb"<([0-9A-Fa-f]+)>\s*<[0-9A-Fa-f]+>", blk)]
    return max(keys) if keys else code_width([st])


class _Font:
    def __init__(self, cmap: dict[int, str], width: int, table: dict[int, str] | None):
        self.cmap, self.width, self.table = cmap, width, table

    def char(self, code: int) -> str:
        if code in self.cmap:
            return self.cmap[code]
        if self.table and code in self.table:
            return self.table[code]
        return bytes([code]).decode("cp1252", "replace") if self.width == 2 and code < 256 else REPL


class _PageFonts:
    """--per-font の読み方: 頁 (または Form XObject) の資源の名で font を選び、その font の表だけで字を解く。"""

    def __init__(self, resources: bytes, ctx: "_PerFontContext", depth: int = 0):
        self.ctx, self.depth, self.cur = ctx, depth, None
        self.fonts = {name: ref for name, ref in re.findall(rb"/([^\s/<>\[\]()]+)\s+(\d+)\s+\d+\s+R",
                                                             _deref(_entry(resources, b"Font"), ctx.dicts))}
        self.xobjects = {name: ref for name, ref in re.findall(rb"/([^\s/<>\[\]()]+)\s+(\d+)\s+\d+\s+R",
                                                                _deref(_entry(resources, b"XObject"), ctx.dicts))}
        self.resources = resources

    def select(self, name: bytes | None) -> None:
        self.cur = self.ctx.font(int(self.fonts[name])) if name in self.fonts else None

    def hex(self, h: str) -> list[str]:
        f = self.cur or _Font({}, 2, None)
        return [f.char(int(h[i:i + f.width], 16)) for i in range(0, len(h) - f.width + 1, f.width)]

    def literal(self, sv: bytes) -> str:
        f = self.cur
        if f is None or (not f.cmap and f.width == 2):
            return _literal(sv, f.table if f else None)
        raw, n = _unescape(sv), f.width // 2
        return "".join(f.char(int.from_bytes(raw[i:i + n], "big")) for i in range(0, len(raw) - n + 1, n))

    def draw(self, name: bytes) -> str:
        num = self.xobjects.get(name)
        if num is None or self.depth >= 8:
            return ""
        num = int(num)
        form = self.ctx.dicts.get(num, b"")
        if not re.search(rb"/Subtype\s*/Form\b", form) or num not in self.ctx.decoded:
            return ""
        res = _deref(_entry(form, b"Resources"), self.ctx.dicts) or self.resources
        self.ctx.used += 1
        return _show_text(self.ctx.decoded[num], False if not self.ctx.hex_only else True, _PageFonts(res, self.ctx, self.depth + 1))


class _PerFontContext:
    def __init__(self, data: bytes, hex_only: bool):
        self.data, (self.dicts, self.decoded) = data, pdf_objects(data)
        self.hex_only, self.used, self.cache = hex_only, 0, {}

    def font(self, num: int) -> _Font:
        if num not in self.cache:
            fo = self.dicts.get(num, b"")
            refs = _refs(_entry(fo, b"ToUnicode"))
            st = self.decoded.get(refs[0], b"") if refs else b""
            cmap = to_unicode([st]) if st else {}
            # 単純フォント (Type1・TrueType・Type3) の code は常に 1 byte (PDF 32000-1 §9.6.6)。ToUnicode の鍵が <0001> の 4 桁でも
            #   1 byte で読む —— EU 指令の PDF 1.2 は鍵が 4 桁で、鍵の幅で読むと字が 2 つずつ組になって全部化けた。
            #   複合フォント (Type0) だけ鍵の幅 (無ければ 2 byte) で読む。
            width = (key_width(st) if st else 4) if re.search(rb"/Subtype\s*/Type0\b", fo) else 2
            self.cache[num] = _Font(cmap, width, _font_differences_of(fo, self.dicts))
        return self.cache[num]

    def pages(self) -> list[bytes]:
        """頁の dict を、catalog → /Pages → /Kids の順で。木を辿れなければ /Type /Page の obj を番号の順で。"""
        out, seen = [], set()

        def walk(num: int) -> None:
            if num in seen or len(seen) > 100000:
                return
            seen.add(num)
            d = self.dicts.get(num, b"")
            if re.search(rb"/Type\s*/Pages\b", d):
                for kid in _refs(_entry(d, b"Kids")):
                    walk(kid)
            elif re.search(rb"/Type\s*/Page\b", d):
                out.append(d)
        # trailer (古典的な xref) は object でないので data 全体から /Root を引き、無ければ /Type /Catalog の obj (最後のもの)
        roots = [int(n) for n in re.findall(rb"/Root\s+(\d+)\s+\d+\s+R", self.data)]
        roots += [n for n, d in self.dicts.items() if re.search(rb"/Type\s*/Catalog\b", d)][-1:] if not roots else []
        for root in roots[-1:]:
            for top in _refs(_entry(self.dicts.get(root, b""), b"Pages")):
                walk(top)
        if not out:
            out = [d for _, d in sorted(self.dicts.items()) if re.search(rb"/Type\s*/Page\b", d)]
        return out

    def content_refs(self, page: bytes) -> list[int]:
        """頁の /Contents の stream の番号。値が間接の配列 (`/Contents 36811 0 R` → `36811 0 obj [38584 0 R] endobj`) なら、その
        配列の参照を辿る (PDF 32000-1 §7.7.3.3: Contents は stream か stream の配列で、配列も間接 object でよい)。

        2026-12-11 (採掘・issue 8430): 豪 ACL の公式の第 4 巻の PDF 2.0 は全頁の /Contents が間接の配列で、初版は配列の object を
        stream として引いて空を返し、--per-font の本文が 591 頁で 590 byte (改行だけ) になった。"""
        out = []
        for n in _refs(_entry(page, b"Contents")):
            if n in self.decoded:
                out.append(n)
            else:
                body = self.dicts.get(n, b"").strip()
                out += _refs(body) if body.startswith(b"[") else []
        return out

    def resources(self, page: bytes) -> bytes:
        """頁の /Resources。無ければ /Parent を辿って継いだもの (PDF 32000-1 §7.7.3.4)。"""
        d, hops = page, 0
        while d and hops < 64:
            res = _entry(d, b"Resources")
            if res is not None:
                return _deref(res, self.dicts)
            d, hops = _deref(_entry(d, b"Parent"), self.dicts), hops + 1
        return b""


def text_per_font(data: bytes, hex_only: bool = False) -> tuple[str, dict[str, int]]:
    """頁ごとに、資源の名 → font の obj → その font の ToUnicode (鍵の幅) / Differences で字を解く。表を 1 つに合わせないので、
    同じ code に font ごとに別の字が当たる PDF でも止まらない。限り: 頁の順は木の順・段組みは直さない・Type3 の字形は読まない。"""
    ctx = _PerFontContext(data, hex_only)
    out = []
    pages = ctx.pages()
    for page in pages:
        content = b"\n".join(ctx.decoded.get(n, b"") for n in ctx.content_refs(page))
        ctx.used += 1
        out.append(_show_text(content, hex_only, _PageFonts(ctx.resources(page), ctx)))
    body = "\n".join(out)
    return body, {"cmap": sum(len(f.cmap) for f in ctx.cache.values()), "streams": ctx.used, "repl": body.count(REPL),
                  "diffs": sum(1 for f in ctx.cache.values() if f.table), "fonts": len(ctx.cache), "pages": len(pages)}


def main(argv: list[str]) -> int:
    if argv == ["--self-test"]:
        errors, count = self_test()
        for error in errors:
            print(error, file=sys.stderr)
        print(f"pdf text self-test: {count - len(errors)} passed / {count}")
        return bool(errors)
    if argv == ["--stream-self-test"]:
        return stream_self_test()
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if argv else 2
    UNDECODED.clear()
    try:
        with open(argv[0], "rb") as fh:
            body, st = (text_per_font if "--per-font" in argv else text)(fh.read(), hex_only="--hex-only" in argv)
    except CMapConflict as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2  # 本文を書き出す前に止め、成功した引用の取り出しに見せない。
    pages = f"頁 {st['pages']}・font {st['fonts']}・" if "pages" in st else ""
    sys.stderr.write(f"{pages}字の表 {st['cmap']}・Differences のフォント {st['diffs']}・stream {st['streams']}・字化け {st['repl']}\n")
    if UNDECODED:
        names = "・".join(f"{k} ×{v}" for k, v in sorted(UNDECODED.items()))
        if not body.strip():
            # 「stream N・字化け 0」と出して本文が空なのは、無いと黙る型 (2026-12-20・採掘の ZA005)。成功に見せない
            print(f"ERROR: 解けない filter の stream が在り、本文が空: {names}", file=sys.stderr)
            return 3
        print(f"WARNING: 解けない filter の stream が在る (その stream の字は出ていない): {names}", file=sys.stderr)
    sys.stdout.write(body)
    return 0


def _per_font_fixture() -> bytes:
    """--per-font の自己検査の PDF: 頁 2 枚 (/Kids は番号と逆順)・資源は /Pages に・font 7 は object stream の中・font 5 は Type0
    (codespacerange は 1 byte を名乗り鍵は 2 byte)・頁 3 の末尾で Form XObject を描く。期待する字の並びは B / A / B。"""
    def stream(data: bytes, extra: bytes = b"") -> bytes:
        return b"<< /Length " + str(len(data)).encode() + extra + b" >>\nstream\n" + data + b"\nendstream"

    def cmap(body: bytes, low: bytes, high: bytes) -> bytes:
        return (b"/CIDInit /ProcSet findresource begin\n12 dict begin\nbegincmap\n1 begincodespacerange\n<" + low + b"> <"
                + high + b">\nendcodespacerange\n" + body + b"\nendcmap\nend\nend\n")
    font7 = b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /ToUnicode 8 0 R >>"
    objs = {
        1: b"<< /Type /Catalog /Pages 2 0 R >>",
        2: b"<< /Type /Pages /Kids [4 0 R 3 0 R] /Count 2 /Resources << /Font << /F1 5 0 R /F2 7 0 R >> /XObject << /X1 9 0 R >> >> >>",
        3: b"<< /Type /Page /Parent 2 0 R /Contents 10 0 R >>",
        4: b"<< /Type /Page /Parent 2 0 R /Contents [11 0 R] >>",
        5: b"<< /Type /Font /Subtype /Type0 /BaseFont /Fixture /Encoding /Identity-H /ToUnicode 6 0 R >>",
        6: stream(cmap(b"1 beginbfchar <0001> <0041> endbfchar", b"00", b"FF")),
        8: stream(cmap(b"1 beginbfchar <41> <0042> endbfchar", b"00", b"FF")),
        9: stream(b"BT /F9 1 Tf <41> Tj ET", b" /Type /XObject /Subtype /Form /Resources << /Font << /F9 7 0 R >> >>"),
        10: stream(b"BT /F1 1 Tf <0001> Tj ET /X1 Do"),
        11: stream(b"BT /F2 1 Tf <41> Tj ET"),
        12: stream(b"7 0 " + font7, b" /Type /ObjStm /N 1 /First 4"),
    }
    body = b"%PDF-1.5\n" + b"".join(f"{n} 0 obj\n".encode() + o + b"\nendobj\n" for n, o in objs.items())
    return body + b"trailer\n<< /Size 13 /Root 1 0 R >>\n%%EOF\n"


def self_test() -> tuple[list[str], int]:
    """標準ライブラリの合成 PDF で抽出と CLI を確認し、既存の構文 doctest も回す。"""
    from contextlib import redirect_stderr, redirect_stdout
    import doctest
    from io import StringIO
    from pathlib import Path
    from tempfile import TemporaryDirectory

    def fixture(maps: list[bytes], content: bytes) -> bytes:
        def stream(data: bytes) -> bytes:
            compressed = zlib.compress(data)
            return (f"<< /Filter /FlateDecode /Length {len(compressed)} >>\nstream\n".encode()
                    + compressed + b"\nendstream")

        fonts = b" ".join(f"/F{i + 1} {5 + 2 * i} 0 R".encode() for i in range(len(maps)))
        objects = [b"<< /Type /Catalog /Pages 2 0 R >>", b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
                   b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 240 150] /Resources << /Font << " + fonts
                   + b" >> >> /Contents 4 0 R >>", stream(content)]
        for i, mapping in enumerate(maps):
            objects += [f"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /ToUnicode {6 + 2 * i} 0 R >>".encode(),
                        stream(mapping)]
        data = bytearray(b"%PDF-1.3\n")
        offsets = [0]
        for i, obj in enumerate(objects, 1):
            offsets.append(len(data))
            data += f"{i} 0 obj\n".encode() + obj + b"\nendobj\n"
        start = len(data)
        data += f"xref\n0 {len(offsets)}\n0000000000 65535 f \n".encode()
        data += b"".join(f"{n:010d} 00000 n \n".encode() for n in offsets[1:])
        data += f"trailer\n<< /Size {len(offsets)} /Root 1 0 R >>\nstartxref\n{start}\n%%EOF\n".encode()
        return bytes(data)

    def cmap(body: bytes, high: bytes = b"FF") -> bytes:
        low = b"0" * len(high)
        return (b"/CIDInit /ProcSet findresource begin\n12 dict begin\nbegincmap\n"
                b"/CIDSystemInfo << /Registry (Adobe) /Ordering (UCS) /Supplement 0 >> def\n"
                b"/CMapName /Fixture def\n/CMapType 2 def\n1 begincodespacerange\n<" + low
                + b"> <" + high + b">\nendcodespacerange\n" + body
                + b"\nendcmap\nCMapName currentdict /CMap defineresource pop\nend\nend\n")

    a = cmap(b"1 beginbfchar <41> <0041> endbfchar")
    b = cmap(b"1 beginbfchar <41> <0042> endbfchar")
    ab = cmap(b"1 beginbfrange <41> <42> <0041> endbfrange")
    pair = b"BT /F1 12 Tf <41> Tj /F2 12 Tf <41> Tj ET"
    cases = [
        ("single map", [a], b"BT /F1 12 Tf <41> Tj ET", "A"),
        ("same-value overlap", [a, a], pair, "AA"),
        ("disjoint maps", [a, cmap(b"1 beginbfchar <42> <0042> endbfchar")],
         b"BT /F1 12 Tf <41> Tj /F2 12 Tf <42> Tj ET", "AB"),
        ("same-value range", [a, ab], pair, "AA"),
        ("conflicting bfchar", [a, b], pair, None),
        ("conflicting linear range", [ab, cmap(b"1 beginbfrange <41> <42> <0058> endbfrange")], pair, None),
        ("conflicting array range", [ab, cmap(b"1 beginbfrange <41> <42> [<0041> <0043>] endbfrange")],
         b"BT /F1 12 Tf <42> Tj /F2 12 Tf <42> Tj ET", None),
        ("two-byte low value", [cmap(b"1 beginbfchar <0001> <0041> endbfchar", b"FFFF")],
         b"BT /F1 12 Tf <00 01> Tj ET", "A"),
        ("odd hex padding", [cmap(b"2 beginbfchar <41> <0041> <40> <0040> endbfchar")],
         b"BT /F1 12 Tf <414> Tj ET", "A@"),
    ]
    errors, count = [], 0
    for name, maps, content, expected in cases:
        for hex_only in (False, True):
            count += 1
            try:
                body, stats = text(fixture(maps, content), hex_only=hex_only)
                if expected is None or body.strip() != expected or stats["repl"]:
                    errors.append(f"{name} hex_only={hex_only}: {body!r}, {stats}")
            except CMapConflict:
                if expected is not None:
                    errors.append(f"{name} hex_only={hex_only}: 正常な map を拒否した")
    # 2 byte の字の表の literal (EDPB の PDF の型・2026-12-01): NUL を混ぜず字の表で読む。hex_only は literal を読まない設計なので対象外
    identity = cmap(b"1 beginbfrange <0000> <FFFF> <0000> endbfrange", b"FFFF")
    for name, maps, content, expected in (
            ("two-byte literal", [identity], b"BT /F1 12 Tf (\\000A\\000B) Tj ET", "AB"),
            ("two-byte literal in TJ", [identity], b"BT /F1 12 Tf [(\\000A) -300 (\\000B)] TJ ET", "A B")):
        count += 1
        body, stats = text(fixture(maps, content))
        if body.strip() != expected or "\x00" in body:
            errors.append(f"{name}: {body!r}")
    with TemporaryDirectory(prefix="acd-pdf-cmap-") as directory:
        path = Path(directory) / "collision.pdf"
        path.write_bytes(fixture([a, b], pair))
        for options in ([], ["--hex-only"]):
            count += 1
            stdout, stderr = StringIO(), StringIO()
            with redirect_stdout(stdout), redirect_stderr(stderr):
                rc = main([str(path), *options])
            if rc != 2 or stdout.getvalue() or "ERROR: " not in stderr.getvalue():
                errors.append(f"collision CLI {options}: rc={rc}, out={stdout.getvalue()!r}, err={stderr.getvalue()!r}")
        # --per-font: 同じ code に font ごとに別の字を当てる PDF を、止まらずに font の表で読む (2026-12-03)
        for options in (["--per-font"], ["--per-font", "--hex-only"]):
            count += 1
            stdout, stderr = StringIO(), StringIO()
            with redirect_stdout(stdout), redirect_stderr(stderr):
                rc = main([str(path), *options])
            if rc != 0 or stdout.getvalue().strip() != "AB" or "頁 1" not in stderr.getvalue():
                errors.append(f"collision CLI {options}: rc={rc}, out={stdout.getvalue()!r}, err={stderr.getvalue()!r}")
    for name, pdf, expected in (
            ("per-font conflicting bfchar", fixture([a, b], pair), ["AB"]),
            # 単純フォントの code は 1 byte。鍵が 4 桁 (<0041>) でも hex と literal を 1 byte で読む (EU 指令の PDF 1.2 の型)
            ("per-font simple font with 4-digit keys",
             fixture([cmap(b"1 beginbfchar <0041> <0058> endbfchar", b"FFFF")], b"BT /F1 12 Tf <41> Tj (A) Tj ET"), ["XX"]),
            # 頁の順は /Kids の順・資源は /Pages から継ぐ・font の obj は object stream の中・Type0 は鍵の幅 (codespacerange は 1 byte を
            #   名乗る)・Form XObject の字は Do の位置に。番号の順に読むと A B B、資源を継がないと空、Type0 を 1 byte で読むと化ける
            ("per-font page tree / inherited resources / ObjStm / Type0 key width / Form XObject", _per_font_fixture(), ["B", "A", "B"]),
            # /Contents が間接の配列 (`/Contents 13 0 R` → `13 0 obj [11 0 R] endobj`)。配列の object を stream として引くと頁 4 が空になり
            #   B / B だけになる (2026-12-11・issue 8430・豪 ACL の第 4 巻の PDF 2.0 の型)
            ("per-font indirect /Contents array",
             _per_font_fixture().replace(b"/Contents [11 0 R] >>", b"/Contents 13 0 R >>").replace(
                 b"trailer\n", b"13 0 obj\n[11 0 R]\nendobj\ntrailer\n"), ["B", "A", "B"])):
        for hex_only in (False, True):
            count += 1
            body, stats = text_per_font(pdf, hex_only=hex_only)
            want = expected if not (hex_only and expected == ["XX"]) else ["X"]
            if body.split() != want or stats["repl"]:
                errors.append(f"{name} hex_only={hex_only}: {body!r}, {stats}")
    # LZWDecode と、解けない filter の名指し (2026-12-20・採掘の ZA005): Flate の stream を LZW に符号化し直すと同じ字が出る。
    #   解けない filter (RunLengthDecode) だけの本文は、空で成功せず rc 3 で名指す。本文の外の解けない stream は WARNING で名指して続ける
    def refilter(pdf: bytes, name: bytes, encode) -> bytes:
        def one(m: re.Match) -> bytes:
            body = encode(zlib.decompress(m.group(2)))
            return b"<< /Filter /" + name + b" /Length " + str(len(body)).encode() + b" >>\nstream\n" + body + b"\nendstream"
        return re.sub(rb"<< /Filter /FlateDecode /Length (\d+) >>\nstream\n(.*?)\nendstream", one, pdf, flags=re.S)
    plain_pdf = fixture([cmap(b"2 beginbfchar <41> <0041> <42> <0042> endbfchar")], b"BT /F1 12 Tf <4142> Tj ET")
    extra = b"trailer\n", b"20 0 obj\n<< /Filter /RunLengthDecode /Length 3 >>\nstream\nabc\nendstream\nendobj\ntrailer\n"
    with TemporaryDirectory(prefix="acd-pdf-lzw-") as directory:
        for name, pdf, want_rc, want_out, want_err in (
                ("LZW content", refilter(plain_pdf, b"LZWDecode", _lzw_encode), 0, "AB", None),
                ("undecodable content", refilter(plain_pdf, b"RunLengthDecode", lambda b: b), 3, "", "ERROR: 解けない filter の stream が在り、本文が空: RunLengthDecode ×2"),
                ("undecodable extra stream", plain_pdf.replace(*extra), 0, "AB", "WARNING: 解けない filter の stream が在る (その stream の字は出ていない): RunLengthDecode ×1"),
                # 画像 (JPEG) の stream は字を持たないので数えない —— 数えると、画像を持つ PDF が全部 WARNING を出す
                ("image stream", plain_pdf.replace(extra[0], b"21 0 obj\n<< /Type /XObject /Subtype /Image /Filter /DCTDecode /Length 3 >>\n"
                                                   b"stream\nabc\nendstream\nendobj\ntrailer\n"), 0, "AB", None)):
            path = Path(directory) / "f.pdf"
            path.write_bytes(pdf)
            for options in ([], ["--per-font"]):
                count += 1
                stdout, stderr = StringIO(), StringIO()
                with redirect_stdout(stdout), redirect_stderr(stderr):
                    rc = main([str(path), *options])
                err = stderr.getvalue()
                if rc != want_rc or stdout.getvalue().strip() != want_out or (want_err and want_err not in err) or (not want_err and "filter" in err):
                    errors.append(f"{name} {options}: rc={rc}, out={stdout.getvalue()!r}, err={err!r}")
    import _lib_pdf_streams
    for module in (sys.modules[__name__], _lib_pdf_streams):
        with redirect_stdout(StringIO()):
            result = doctest.testmod(module)
        count += result.attempted
        errors += [f"既存の構文 doctest が {result.failed} 件失敗 ({module.__name__})"] * result.failed
    return errors, count


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
