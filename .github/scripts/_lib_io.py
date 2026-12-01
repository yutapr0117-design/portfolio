"""
_lib_io.py — Pure I/O helpers extracted from check_repository_consistency.py

これらは Check 番号体系の外にある純関数の helper 群で、check-repository-
consistency-map.md §4 で予告された「helper-first 抽出」の第一歩。Check 45
(self-integrity) は番号付きセクションのみを対象とするため、ここに helper を
sibling file 化しても自己整合は壊さない。

設計指針:
- 純関数のみ (副作用なし)。`errors` / `warnings` への append は呼出側責務。
- `Path` ベース。文字列 path も受けるが内部で Path 化。
- 全関数は標準ライブラリのみで実装 (boring-technology 原則)。
- sibling import (`from _lib_io import ...`) で読めるよう、`.github/scripts/`
  直下に配置。sys.path 操作は不要 (Python は実行スクリプトのディレクトリを
  自動 import path に含めるため、check_repository_consistency.py からの sibling
  import が解決される)。
"""

from __future__ import annotations

import hashlib
import re
from pathlib import Path


def read(path: str | Path, root: Path | None = None) -> str:
    """テキストファイルを UTF-8 で読み出す。root 指定時は相対 path として resolve."""
    p = (root / path) if (root and not Path(path).is_absolute()) else Path(path)
    return p.read_text(encoding="utf-8")


def read_bytes(path: str | Path, root: Path | None = None) -> bytes:
    """バイナリファイルを読み出す。root 指定時は相対 path として resolve."""
    p = (root / path) if (root and not Path(path).is_absolute()) else Path(path)
    return p.read_bytes()


def extract(pattern: str, text: str) -> str | None:
    """text から正規表現 pattern の最初のキャプチャを返す。マッチ無しは None."""
    m = re.search(pattern, text)
    return m.group(1) if m else None


def csp_sri_hash(content: str) -> str:
    """CSP `sha256-...` directive 用の hash 文字列を生成。

    inline <script>/<style> の content から CSP nonce/hash 許可リスト用の
    `'sha256-<base64>'` 形式 (prefix 込み) で返す (元 `_csp_sri_hash` を public
    API として export — prefix 込みの方が既存呼出側の API と互換)。
    """
    import base64

    digest = hashlib.sha256(content.encode("utf-8")).digest()
    return "sha256-" + base64.b64encode(digest).decode("ascii")


def now_iso8601() -> str:
    """現在 UTC を ISO-8601 形式で返す (秒精度・末尾 Z)。

    binary metadata の derived-value 系日付フィールド (xmp:ModifyDate /
    xmp:MetadataDate / MP3 TXXX AIO:MetadataLastModified / aio-manifest.json
    last_metadata_update) の真値生成に使用する。C6 「derived value 自動更新」
    例外条項 (A 案) の中央 helper。
    """
    from datetime import datetime, timezone

    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def update_webp_xmp_dates(path: Path, iso_now: str) -> bool:
    """WebP XMP 内の `xmp:ModifyDate` と `xmp:MetadataDate` を `iso_now` に更新する。

    両 field が無い場合は xmp: namespace ブロックに追加する。RIFF 構造を保持し、
    chunk size を再計算する。冪等 (既に同じ値なら no-op)。返り値: 変更があったか。

    7 案 (xmp:MetadataDate 追加) と B 案 (binary 編集 tool に日付更新責務) の
    共通 helper として使用する。
    """
    import re
    import struct

    data = path.read_bytes()
    if data[:4] != b"RIFF" or data[8:12] != b"WEBP":
        raise RuntimeError(f"{path}: not a WebP file")
    xmp_pos = data.find(b"XMP ")
    if xmp_pos < 0:
        raise RuntimeError(f"{path}: XMP chunk not found")
    xmp_size = struct.unpack("<I", data[xmp_pos + 4 : xmp_pos + 8])[0]
    xmp_payload = data[xmp_pos + 8 : xmp_pos + 8 + xmp_size]
    xmp_text = xmp_payload.decode("utf-8")

    changed = False
    # xmp:ModifyDate を update or 追加
    if "<xmp:ModifyDate>" in xmp_text:
        new_text = re.sub(
            r"<xmp:ModifyDate>[^<]*</xmp:ModifyDate>",
            f"<xmp:ModifyDate>{iso_now}</xmp:ModifyDate>",
            xmp_text,
        )
        if new_text != xmp_text:
            changed = True
            xmp_text = new_text
    else:
        # xmp namespace ブロックに追加 (存在しない場合は新規 Description block)
        if "xmlns:xmp='http://ns.adobe.com/xap/1.0/'" in xmp_text:
            xmp_text = xmp_text.replace(
                "xmlns:xmp='http://ns.adobe.com/xap/1.0/'>",
                f"xmlns:xmp='http://ns.adobe.com/xap/1.0/'>\n  <xmp:ModifyDate>{iso_now}</xmp:ModifyDate>",
                1,
            )
            changed = True

    # xmp:MetadataDate を update or 追加 (7 案)
    if "<xmp:MetadataDate>" in xmp_text:
        new_text = re.sub(
            r"<xmp:MetadataDate>[^<]*</xmp:MetadataDate>",
            f"<xmp:MetadataDate>{iso_now}</xmp:MetadataDate>",
            xmp_text,
        )
        if new_text != xmp_text:
            changed = True
            xmp_text = new_text
    else:
        if "<xmp:ModifyDate>" in xmp_text:
            xmp_text = xmp_text.replace(
                "<xmp:ModifyDate>",
                f"<xmp:MetadataDate>{iso_now}</xmp:MetadataDate>\n  <xmp:ModifyDate>",
                1,
            )
            changed = True

    if not changed:
        return False

    new_xmp_payload = xmp_text.encode("utf-8")
    new_xmp_size = len(new_xmp_payload)
    new_xmp_chunk = (
        b"XMP "
        + struct.pack("<I", new_xmp_size)
        + new_xmp_payload
        + (b"\x00" if new_xmp_size % 2 else b"")
    )
    old_padded_size = xmp_size + (xmp_size % 2)
    old_chunk_total = 8 + old_padded_size
    new_data = data[:xmp_pos] + new_xmp_chunk + data[xmp_pos + old_chunk_total :]
    new_riff_size = len(new_data) - 8
    new_data = b"RIFF" + struct.pack("<I", new_riff_size) + new_data[8:]
    path.write_bytes(new_data)
    return True


def id3v24_frames(data: bytes) -> tuple[int, list[bytes]]:
    """Return (tag size, complete frames), excluding only structural padding.

    Writers support the leading ID3v2.4.0 tag with zero tag/frame flags used by
    this repository. Unsupported forms or broken boundaries fail before a write;
    this does not validate every frame's fields or the audio after the tag.
    """
    def size(raw: bytes) -> int:
        if len(raw) != 4 or any(b & 0x80 for b in raw):
            raise RuntimeError("invalid ID3v2.4 synchsafe size")
        return sum(b << shift for b, shift in zip(raw, (21, 14, 7, 0)))

    if len(data) < 10 or data[:6] != b"ID3\x04\x00\x00":
        raise RuntimeError("unsupported ID3 tag: require v2.4.0 with zero flags")
    tag_size = size(data[6:10])
    if 10 + tag_size > len(data):
        raise RuntimeError("ID3 tag extends past end of file")
    body, pos, frames = data[10:10 + tag_size], 0, []
    while pos < len(body) and body[pos] != 0:
        header = body[pos:pos + 10]
        if len(header) != 10 or not re.fullmatch(rb"[A-Z0-9]{4}", header[:4]):
            raise RuntimeError(f"invalid ID3 frame header at {pos}")
        length = size(header[4:8])
        end = pos + 10 + length
        if length == 0 or end > len(body):
            raise RuntimeError(f"ID3 frame exceeds tag or is empty at {pos}")
        if header[8:10] != b"\x00\x00":
            raise RuntimeError(f"unsupported ID3 frame flags at {pos}")
        frames.append(body[pos:end])
        pos = end
    if not frames or any(body[pos:]):
        raise RuntimeError("ID3 tag requires frames followed only by zero padding")
    return tag_size, frames


def update_mp3_metadata_date(path: Path, iso_now: str) -> bool:
    """Add/update the generated UTF-8 AIO date without trimming frame payloads.

    Existing Latin-1/UTF-8 TXXX descriptions are matched only at a real frame
    boundary. Other frames remain byte-identical; this is not a general ID3 editor.
    """
    data = path.read_bytes()
    tag_size, frames = id3v24_frames(data)
    description = b"AIO:MetadataLastModified\x00"
    payload = b"\x03" + description + iso_now.encode("utf-8")
    new_size = len(payload)
    frame = b"TXXX" + bytes((new_size >> shift) & 0x7F for shift in (21, 14, 7, 0)) + b"\x00\x00" + payload
    matches = [i for i, old in enumerate(frames)
               if old[:4] == b"TXXX" and old[10:11] in (b"\x00", b"\x03")
               and old[11:].startswith(description)]
    if len(matches) > 1:
        raise RuntimeError("duplicate AIO:MetadataLastModified frames")
    if matches:
        if frames[matches[0]] == frame:
            return False
        frames[matches[0]] = frame
    else:
        frames.append(frame)
    body = b"".join(frames)
    # Reuse real padding; a same-size date update must not grow the tag (#1265).
    target_size = tag_size if len(body) <= tag_size else len(body) + 64
    if target_size >= 1 << 28:
        raise RuntimeError("updated ID3 tag exceeds the synchsafe size limit")
    size_bytes = bytes((target_size >> shift) & 0x7F for shift in (21, 14, 7, 0))
    new_data = data[:6] + size_bytes + body + b"\x00" * (target_size - len(body)) + data[10 + tag_size:]
    path.write_bytes(new_data)
    return True


_JS_REGEX_PREV_KEYWORDS = frozenset(
    "return typeof instanceof in of new delete void throw case do else yield await".split()
)


def strip_js_comments(src: str) -> str:
    """JS/MJS/CJS のコメントを、文字列・テンプレート文字列・正規表現リテラルを壊さずに消す。

    コメントは**改行を残して空白に置き換える**ので、出力は入力と同じ長さ・同じ行番号になる
    (位置を報告する Check がそのまま使える)。

    **なぜ要るか** (2026-11-01 に実測): repo 内の Check は「ブロックコメント → 行コメント」の
    2 段の正規表現で消していた。この形は `//` コメントの中の `js/quiz/*-quiz-data.js` を
    ブロックコメントの始まりと読み、次の `*/` まで**実コードごと消す** (main.js で 74 行、
    e2e spec 2 本で 52 行と 84 行)。消えた範囲に違反が入っても Check は見ない。
    逆向きに、文字列と正規表現を左から 1 回で走査する素朴な形は `/[...`]/` のバッククォートを
    テンプレート文字列の始まりと読む (js/store.js / js/apps.js で実測)。ここでは字句を順に読む。
    """
    out = list(src)
    n = len(src)
    i = 0
    # stack の要素: "code" / "tpl" (テンプレート本体)。code の要素には ${ の深さを対で持つ
    stack: list[list] = [["code", 0]]
    prev = ""  # 直前の意味のある字句 (正規表現リテラルと除算の判別に使う)

    def blank(a: int, b: int) -> None:
        for k in range(a, b):
            if out[k] != "\n":
                out[k] = " "

    if src.startswith("#!"):  # shebang は先頭の 1 行だけ許される注釈 (espree も comment として扱う)
        j = src.find("\n")
        i = n if j == -1 else j
        blank(0, i)

    while i < n:
        mode = stack[-1]
        ch = src[i]
        if mode[0] == "tpl":
            if ch == "\\":
                i += 2
                continue
            if ch == "`":
                stack.pop()
                prev = "`"
                i += 1
                continue
            if ch == "$" and i + 1 < n and src[i + 1] == "{":
                stack.append(["code", 1])
                prev = "{"
                i += 2
                continue
            i += 1
            continue
        # code mode
        nx = src[i + 1] if i + 1 < n else ""
        if ch == "/" and nx == "/":
            j = src.find("\n", i)
            j = n if j == -1 else j
            blank(i, j)
            i = j
            continue
        if ch == "/" and nx == "*":
            j = src.find("*/", i + 2)
            j = n if j == -1 else j + 2
            blank(i, j)
            i = j
            continue
        if ch in "\"'":
            j = i + 1
            while j < n and src[j] != ch and src[j] != "\n":
                j += 2 if src[j] == "\\" else 1
            i = j + 1
            prev = ch
            continue
        if ch == "`":
            stack.append(["tpl", 0])
            i += 1
            continue
        if ch == "/":
            word = re.search(r"([A-Za-z_$][\w$]*)$", prev) if prev else None
            is_regex = (not prev) or prev[-1] in "(,=:[!&|?{};+-*%<>~^" or (
                word is not None and word.group(1) in _JS_REGEX_PREV_KEYWORDS)
            if is_regex:
                j, in_cls = i + 1, False
                while j < n and src[j] != "\n":
                    c = src[j]
                    if c == "\\":
                        j += 2
                        continue
                    if c == "[":
                        in_cls = True
                    elif c == "]":
                        in_cls = False
                    elif c == "/" and not in_cls:
                        break
                    j += 1
                j += 1
                while j < n and (src[j].isalnum() or src[j] == "_"):
                    j += 1
                prev = "/re/"
                i = j
                continue
            prev = "/"
            i += 1
            continue
        if ch == "{":
            mode[1] += 1 if len(stack) > 1 else 0
        elif ch == "}" and len(stack) > 1:
            mode[1] -= 1
            if mode[1] == 0:
                stack.pop()
                prev = "}"
                i += 1
                continue
        if not ch.isspace():
            if ch.isalnum() or ch in "_$":
                m = re.match(r"[\w$]+", src[i:i + 64])
                prev = m.group(0)
                i += len(prev)
                continue
            prev = ch
        i += 1
    return "".join(out)


# robots.txt の parser は _lib_robots.py へ移した (2026-11-15・advisory 450)。読み手のために名前を export し直す
from _lib_robots import parse_robots_groups, robots_full_site_disallow  # noqa: E402,F401


# 属性の区切りは空白か `/` (2026-11-11・監査 #49): HTML の tokenizer は属性名の前の `/` を区切りとして読むので、
#   `<svg/onload=…>` は onload の属性を持つ要素になる。空白だけを区切りにすると、このタグは文法に合わず列挙から落ちた
_HTML_TAG = re.compile(
    r"<([a-zA-Z][\w:-]*)((?:[\s/]+[^\s=>/]+(?:\s*=\s*(?:\"[^\"]*\"|'[^']*'|[^\s>]+))?)*)[\s/]*>")
_HTML_ATTR = re.compile(r"([^\s=>/]+)(?:\s*=\s*(\"[^\"]*\"|'[^']*'|[^\s>]+))?")


def html_attributes(src: str) -> list[tuple[str, str, str | None, str]]:
    """HTML の開始タグの属性を、ブラウザと同じ規則に近い形で列挙する。

    返り値は ``[(要素名 (小文字), 属性名 (小文字), 値 (引用符を外したもの / 値なしは None), 原文), ...]``。
    コメントの中と、``<script>`` / ``<style>`` の中身 (JSON-LD を含む) はタグとして読まない。

    HTML の要素名・属性名は大文字小文字を区別せず、値は二重引用符・一重引用符・引用符なしの
    3 通りで書ける。2026-11-02 まで Check 242 (inline handler の allowlist) と 323
    (style 属性の禁止) は ``on[a-z]+\\s*=\\s*"..."`` / ``style\\s*=\\s*"..."`` で探しており、
    ``ONLOAD="…"`` / ``style='…'`` / ``onclick=x`` を素通りしていた。
    """
    s = re.sub(r"<!--.*?-->", lambda m: " " * len(m.group(0)), src, flags=re.S)
    s = re.sub(r"(<(script|style)\b[^>]*>)(.*?)(</\2\s*>)",
               lambda m: m.group(1) + " " * len(m.group(3)) + m.group(4), s, flags=re.S | re.I)
    out: list[tuple[str, str, str | None, str]] = []
    for t in _HTML_TAG.finditer(s):
        for a in _HTML_ATTR.finditer(t.group(2)):
            raw = a.group(2)
            val = raw[1:-1] if raw and raw[0] in "\"'" else raw
            out.append((t.group(1).lower(), a.group(1).lower(), val, a.group(0)))
    return out


def noncanonical_jsonld_contexts(value, path="$") -> list[str]:
    """Find local contexts outside this repository's literal Schema.org profile.

    JSON-LD allows nested contexts to reset or redefine `license`; reading only
    the root context cannot establish what the nested property means. This is a
    profile guard, not a JSON-LD expander. The caller also requires a root context.

    >>> noncanonical_jsonld_contexts({'@context': 'https://schema.org', '@graph': [{'license': 'ACD'}]})
    []
    >>> noncanonical_jsonld_contexts({'nested': {'@context': 'https://schema.org'}})
    []
    >>> noncanonical_jsonld_contexts({'nested': {'@context': None, 'license': 'ACD'}})
    ['$/nested/@context']
    >>> all(noncanonical_jsonld_contexts({'@graph': [{'@context': c}]}) for c in (
    ...     {'license': None}, {'license': {'@id': None}}, {'license': 'https://example.invalid/other'},
    ...     {'@vocab': 'https://example.invalid/'}, ['https://schema.org', {'license': None}], False))
    True
    >>> noncanonical_jsonld_contexts({'description': '@context: null'})
    []
    """
    out = []
    if isinstance(value, dict):
        for key, child in value.items():
            child_path = f"{path}/{key}"
            if key == "@context":
                if child != "https://schema.org":
                    out.append(child_path)
            else:
                out.extend(noncanonical_jsonld_contexts(child, child_path))
    elif isinstance(value, list):
        for i, child in enumerate(value):
            out.extend(noncanonical_jsonld_contexts(child, f"{path}[{i}]"))
    return out


def html_tags(src: str, inert: tuple[str, ...] = ("template",)) -> list[tuple[str, dict[str, str | None]]]:
    """開始タグを ``(要素名 (小文字), {属性名 (小文字): 値})`` で列挙する。属性の順・引用符の種類を問わない。

    コメントと ``<script>`` / ``<style>`` の中身に加え、``inert`` の要素 (既定は ``<template>``) の中身も読まない
    (文書の木に入らない)。同じ属性が 2 度あれば最初の値を採る (ブラウザと同じ)。2026-11-08 まで
    Check 154 / 163 / 281 は ``name="…" content="…"`` の順と引用符を決め打ちしており、値の中の ``'``
    で取り出しが切れ、``sizes=`` を挟む link を読まず、``<template>`` の中の meta で満たされていた。
    """
    s = re.sub(r"<!--.*?-->", lambda m: " " * len(m.group(0)), src, flags=re.S)
    s = re.sub(r"(<(script|style)\b[^>]*>)(.*?)(</\2\s*>)",
               lambda m: m.group(1) + " " * len(m.group(3)) + m.group(4), s, flags=re.S | re.I)
    for name in inert:
        s = re.sub(rf"<{name}\b[^>]*>.*?</{name}\s*>", lambda m: " " * len(m.group(0)), s, flags=re.S | re.I)
    out: list[tuple[str, dict[str, str | None]]] = []
    for t in _HTML_TAG.finditer(s):
        attrs: dict[str, str | None] = {}
        for a in _HTML_ATTR.finditer(t.group(2)):
            raw = a.group(2)
            attrs.setdefault(a.group(1).lower(), raw[1:-1] if raw and raw[0] in "\"'" else raw)
        out.append((t.group(1).lower(), attrs))
    return out
