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

**限り (結果の読み方)**:
  - Differences の表は資源の名ごとに 1 つで、名が頁ごとに別のフォントを指す PDF では後の頁の対応で上書きする。GLYPHS に無い字形名は字化けに数える。
  - font ごとの CMap を 1 つの表に合わせ、符号幅は最大のものを使う。同じ code に異なる Unicode が在るときは、合成できないので
    本文を出さず exit 2 で止める。font ごとの解釈はしないので、符号幅が異なる font などはなお未対応。
    字化け 0 は完全な抽出の証明ではなく、写しは元の PDF と照らす。
  - 2 byte の字の表 (codespace が 16 進 4 桁) を持つ PDF の `(…)` の literal は、全部の 2 byte の code が字の表に在るときだけ
    字の表で読む (2026-12-01・EDPB の PDF で NUL が字の間に入った)。1 つでも無ければ従来どおり cp1252 で 1 byte ずつ読む。
  - 字の並びは content stream の順で、段組みや表の読み順は直さない。暗号化・画像だけの PDF は読めない (字化けの数を stderr に出す)。
  - 取り出した字はモデルを通していないが、バイト単位の写しでもない。add_law_snapshot.py の Form はそう書く (`--pdf-tool`)。

使い方: python3 .github/scripts/pdf_text.py <file.pdf> [--hex-only] > out.txt   (stderr に「字の表 N・stream N・字化け N」)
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
    """ToUnicode の CMap を合わせる。同じ code の異値は後勝ちにせず拒否する。"""
    cmap: dict[int, str] = {}

    def put(code: int, value: str) -> None:
        if code in cmap and cmap[code] != value:
            raise CMapConflict(f"ToUnicode の code 0x{code:X} に異なる Unicode {cmap[code]!r} / {value!r} がある。"
                               "font を区別する抽出器を使い、元の PDF と照らす")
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


def text(data: bytes, hex_only: bool = False) -> tuple[str, dict[str, int]]:
    sts = streams(data)
    cmap = to_unicode(sts)
    diffs = font_differences(data)
    width = code_width(sts)   # 2 byte のコードは、値が 0x00FF 以下でも 16 進 4 桁。
    out = []
    for s in sts:
        if b"TJ" not in s and b"Tj" not in s:
            continue
        txt: list[str] = []
        table = None   # いまの Tf のフォントの Differences の表 (無ければ cp1252)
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
                table = diffs.get(operands[-2][1])
            elif value in (b"T*", b"Td", b"TD", b"ET"):
                txt.append(" " if value == b"Td" else "\n")
            segs = []
            if value == b"Tj" and operands and operands[-1][0] in ("literal", "hex"):
                segs = [operands[-1]]
            elif value == b"TJ" and operands and operands[-1][0] == "array":
                segs = operands[-1][1]
            for sk, sv in segs:
                if sk == "literal":
                    if not hex_only:
                        wide = _two_byte_literal(_unescape(sv), cmap) if table is None and width == 4 and cmap else None
                        txt.append(wide if wide is not None else _literal(sv, table))
                elif sk == "hex":
                    h = sv.decode()
                    if len(h) % 2:
                        h += "0"  # PDF §3.2.3: 最後の半 byte だけを0で補う。
                    for i in range(0, len(h) - width + 1, width):
                        txt.append(cmap.get(int(h[i:i + width], 16), REPL))
                elif sk == "number" and float(sv) < -200:
                    txt.append(" ")
            operands.clear()
        out.append("".join(txt))
    body = "\n".join(out)
    return body, {"cmap": len(cmap), "streams": len(sts), "repl": body.count(REPL), "diffs": len(diffs)}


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
    try:
        with open(argv[0], "rb") as fh:
            body, st = text(fh.read(), hex_only="--hex-only" in argv)
    except CMapConflict as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2  # 本文を書き出す前に止め、成功した引用の取り出しに見せない。
    sys.stderr.write(f"字の表 {st['cmap']}・Differences のフォント {st['diffs']}・stream {st['streams']}・字化け {st['repl']}\n")
    sys.stdout.write(body)
    return 0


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
    with redirect_stdout(StringIO()):
        result = doctest.testmod(sys.modules[__name__])
    count += result.attempted
    errors += [f"既存の構文 doctest が {result.failed} 件失敗"] * result.failed
    return errors, count


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
