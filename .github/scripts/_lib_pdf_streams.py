"""pdf_text.py の stream の取り出し: Length で境界を決め、filter を指定の順で解く (2026-12-20・pdf_text.py が LZWDecode を足して
1,000 行を越えたので本体から分けた・LZWDecode と解けない filter の数え以外は byte の移し替え)。

対応する filter は ASCII85Decode・FlateDecode・LZWDecode (PDF 32000-1 §7.4)。解けない filter の stream (画像・xref を除く) は
`UNDECODED` に filter の名で数え、本体の main が stderr に名指す (本文が空なら rc 3)。

`python3 .github/scripts/pdf_text.py --self-test` が本体とこの module の doctest を合わせて数え、`--stream-self-test` が境界と
filter の組合せを回す。
"""
from __future__ import annotations

import base64
import re
import zlib


def _lzw_decode(data: bytes, early: int = 1) -> bytes:
    """LZWDecode (PDF 32000-1 §7.4.4): 上位 bit から 9〜12 bit の code、256 = 表の初期化、257 = 終わり。`early` は EarlyChange
    (既定 1: 表の次の番号が 2**幅 - 1 に達した時点で幅を 1 増やす)。表に無い code が来れば ValueError (推測して解かない)。

    2026-12-20 (採掘の依頼・機械層): WIPO Lex の ZA005 (南ア実演家保護法 1967・PDF-1.3・1997 年作成) は本文の content stream が
    LZWDecode で、解かないまま「stream 5・字化け 0」と出して本文を 1 字も出さなかった。

    >>> _lzw_decode(bytes([0x80, 0x0B, 0x60, 0x50, 0x22, 0x0C, 0x0C, 0x85, 0x01]))  # 32000-1 §7.4.4.2 の例 (45 45 45 45 45 65 45 45 45 66)
    b'-----A---B'
    >>> _lzw_decode(_lzw_encode(b"TOBEORNOTTOBEORTOBEORNOT" * 40)) == b"TOBEORNOTTOBEORTOBEORNOT" * 40
    True
    >>> _lzw_decode(_lzw_encode(bytes(range(256)) * 30, early=0), early=0) == bytes(range(256)) * 30
    True

    表が 4096 に満ちると符号化の側が 256 で表を初期化する。初期化の後は表を 258 へ戻して読む (戻さないと字が化ける):

    >>> noise = bytes((i * 7919 + i * i * 31) % 251 for i in range(100000))
    >>> _lzw_decode(_lzw_encode(noise)) == noise
    True
    """
    out = bytearray()
    table: list[bytes] = [bytes([i]) for i in range(256)] + [b"", b""]
    width, acc, nbits, prev = 9, 0, 0, None
    for byte in data:
        acc = (acc << 8) | byte
        nbits += 8
        while nbits >= width:
            nbits -= width
            code = (acc >> nbits) & ((1 << width) - 1)
            acc &= (1 << nbits) - 1
            if code == 256:
                table, width, prev = table[:258], 9, None
                continue
            if code == 257:
                return bytes(out)
            if prev is None:
                if code >= 256:
                    raise ValueError("LZW: 初めの code が字ではない")
                entry = table[code]
            elif code < len(table):
                entry = table[code]
                table.append(prev + entry[:1])
            elif code == len(table):
                entry = prev + prev[:1]
                table.append(entry)
            else:
                raise ValueError(f"LZW: 表に無い code {code}")
            out += entry
            prev = entry
            if len(table) + early >= (1 << width) and width < 12:
                width += 1
    return bytes(out)


def _lzw_encode(data: bytes, early: int = 1) -> bytes:
    """自己検査のための LZW の符号化 (_lzw_decode の逆・道具の読みには使わない)。"""
    table = {bytes([i]): i for i in range(256)}
    nxt, width, acc, nbits, out = 258, 9, 0, 0, bytearray()

    def put(code: int) -> None:
        nonlocal acc, nbits
        acc = (acc << width) | code
        nbits += width
        while nbits >= 8:
            nbits -= 8
            out.append((acc >> nbits) & 0xFF)
        acc &= (1 << nbits) - 1
    put(256)
    w = b""
    for c in data:
        wc = w + bytes([c])
        if wc in table:
            w = wc
            continue
        put(table[w])
        table[wc] = nxt
        nxt += 1
        if nxt + early > (1 << width) and width < 12:
            width += 1
        if nxt >= 4096 - early:
            put(256)
            table, nxt, width = {bytes([i]): i for i in range(256)}, 258, 9
        w = bytes([c])
    if w:
        put(table[w])
        nxt += 1
        if nxt + early > (1 << width) and width < 12:
            width += 1
    put(257)
    if nbits:
        out.append((acc << (8 - nbits)) & 0xFF)
    return bytes(out)


# 解けなかった stream の filter の名 → 数 (main が読み、本文の無い取り出しを成功に見せない)。画像・xref の stream は数えない
UNDECODED: dict[str, int] = {}
_IMAGE_FILTERS = {b"DCTDecode", b"JPXDecode", b"CCITTFaxDecode", b"JBIG2Decode"}


def _undecoded(dict_part: bytes, filters: list[bytes]) -> None:
    if re.search(rb"/Subtype\s*/Image\b|/Type\s*/XRef\b", dict_part) or _IMAGE_FILTERS & set(filters):
        return
    name = "・".join(f.decode("latin-1") for f in filters) or "?"
    UNDECODED[name] = UNDECODED.get(name, 0) + 1


def _decode_stream(dict_part: bytes, body: bytes) -> bytes | None:
    """Filter が無ければ生の stream、在れば指定の順で解く (PDF 32000-1 §7.3.8.2)。

    対応する filter は ASCII85Decode・FlateDecode・LZWDecode (2026-12-20〜)。未対応の filter / DecodeParms は
    推測して解かない。画像などもあるので None は「この stream を取り出せない」を表す。画像・xref でない stream を解けなければ、
    filter の名を UNDECODED に数える (main が stderr に名指し、本文が空なら止める)。
    """
    declared = re.search(rb"/Filter\s*(\[[^\]]*\]|/[A-Za-z0-9]+)", dict_part)
    filters = re.findall(rb"/([A-Za-z0-9]+)", declared.group(1)) if declared else []
    if re.search(rb"/(?:F|FFilter|FDecodeParms)\b", dict_part):
        _undecoded(dict_part, filters)
        return None
    # null は既定値を指定する。LZWDecode の EarlyChange だけの辞書は読む。予測器等のパラメータ付き filter は実装しない。
    early = 1
    params = re.search(rb"/DecodeParms\b", dict_part)
    if params and not re.match(rb"\s+null(?=[\s/>])", dict_part[params.end():]):
        ec = re.match(rb"\s*<<\s*/EarlyChange\s+([01])\s*>>", dict_part[params.end():])
        if not (ec and filters == [b"LZWDecode"]):
            _undecoded(dict_part, filters)
            return None
        early = int(ec.group(1))
    if declared is None:
        return None if re.search(rb"/Filter\b", dict_part) else body
    if any(f not in (b"ASCII85Decode", b"FlateDecode", b"LZWDecode") for f in filters):
        _undecoded(dict_part, filters)
        return None
    for filt in filters:
        try:
            if filt == b"ASCII85Decode":
                raw = re.sub(rb"\s", b"", body)
                if raw.startswith(b"<~"):
                    raw = raw[2:]
                body = base64.a85decode(b"<~" + raw, adobe=True)
            elif filt == b"LZWDecode":
                body = _lzw_decode(body, early)
            else:
                body = zlib.decompress(body)
        except (ValueError, zlib.error):
            _undecoded(dict_part, filters)
            return None
    return body


def streams(data: bytes) -> list[bytes]:
    """stream の Length (直値または整数 object への参照) で境界を決める。

    本文に endstream の文字が現れても切らず、終端語の一部を次の stream と読まない。
    未対応の filter / 壊れた長さは飛ばす。PDF 全体の完全性はこの道具では証明しない。
    """
    return [dec for _, _, dec in object_streams(data)]


def object_streams(data: bytes) -> list[tuple[int, bytes, bytes]]:
    """streams() と同じ境界で、(object 番号, dict の部分, 解いた stream) を file の順に返す (--per-font が番号で引くため)。"""
    out = []
    integers = {(int(n), int(g)): int(v) for n, g, v in re.findall(
        rb"\b(\d+)\s+(\d+)\s+obj\s+(\d+)\s+endobj\b", data)}
    pattern = rb"\b(\d+)\s+\d+\s+obj\s*(<<(?:(?!\bendobj\b).)*?>>)\s*stream(?:\r\n|\r|\n)"
    end = 0
    for m in re.finditer(pattern, data, re.S):
        if m.start() < end:
            continue
        dict_part = m.group(2)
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
            out.append((int(m.group(1)), dict_part, dec))
    return out
