#!/usr/bin/env python3
"""
update_binary_aio_organization.py — one-shot tool

WebP XMP と MP3 ID3v2.4 に「株式会社日本経営」Organization 情報を追加する。
既存 JSON-LD / llms.txt / aio-manifest.json と整合する形で、binary AIO layer に
散在欠落していた所属組織情報を補完する。

実行: python3 .github/scripts/update_binary_aio_organization.py
検証: python3 .github/scripts/update_binary_aio_organization.py --self-test (一時コピーのみ)

設計:
- WebP: 既存 RIFF 構造を保持しつつ 'XMP ' chunk の payload を rewrite。
  既存の <rdf:Description xmlns:aio='...'> ブロックに Organization* field を追加。
- MP3:  既存 ID3v2.4 tag を読み、TXXX frame を 4 件追加 (Organization name/URL/Role/StartDate)。
  既存 TXXX:AIO:* との命名整合性を保つ。
- 冪等: 既に追加済みなら再追加しない。
- ID3 synchsafe encoding を厳密に維持。
"""

from __future__ import annotations

import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

WEBP = ROOT / "yuta-yokoi-ai-pm-orchestration-system.webp"
MP3 = ROOT / "yuta-yokoi-sakura-swing-ai-generated-portfolio-bgm.mp3"

ORG_NAME_JA = "株式会社日本経営"
ORG_NAME_EN = "Nihon Keiei / Japan Management Co., Ltd."
ORG_URL = "https://nkgr.co.jp/"
ORG_ROLE = "シェアデータベース事業部 主幹（課長格）"
ORG_START = "2026-06-11"


# ── WebP XMP rewriter ──────────────────────────────────────────────────────────

def update_webp(path: Path) -> bool:
    data = path.read_bytes()
    assert data[:4] == b"RIFF" and data[8:12] == b"WEBP", "not a WebP file"

    # XMP chunk locate
    xmp_pos = data.find(b"XMP ")
    if xmp_pos < 0:
        raise RuntimeError("XMP chunk not found")
    xmp_size = struct.unpack("<I", data[xmp_pos + 4 : xmp_pos + 8])[0]
    xmp_payload = data[xmp_pos + 8 : xmp_pos + 8 + xmp_size]
    xmp_text = xmp_payload.decode("utf-8")

    # 冪等チェック
    if "aio:OrganizationName" in xmp_text and ORG_NAME_JA in xmp_text:
        print("WebP XMP: Organization fields already present — skipping")
        return False

    # 既存 aio: namespace ブロックを発見し、その閉じ </rdf:Description> の直前へ追記する
    aio_block_start = xmp_text.find("xmlns:aio='https://yutapr0117-design.github.io/portfolio/aio-schema/1.0/'")
    if aio_block_start < 0:
        raise RuntimeError("aio namespace block not found in XMP")
    # この Description の閉じタグを探す
    desc_close = xmp_text.find("</rdf:Description>", aio_block_start)
    if desc_close < 0:
        raise RuntimeError("</rdf:Description> not found after aio: namespace block")

    # 挿入する Organization fields
    new_fields = (
        f"  <aio:OrganizationName>{ORG_NAME_JA} ({ORG_NAME_EN})</aio:OrganizationName>\n"
        f"  <aio:OrganizationURL>{ORG_URL}</aio:OrganizationURL>\n"
        f"  <aio:OrganizationRole>{ORG_ROLE}</aio:OrganizationRole>\n"
        f"  <aio:OrganizationStartDate>{ORG_START}</aio:OrganizationStartDate>\n "
    )

    new_xmp_text = xmp_text[:desc_close] + new_fields + xmp_text[desc_close:]
    new_xmp_payload = new_xmp_text.encode("utf-8")

    # padding 末尾の whitespace 領域 (元 XMP には拡張余白がある) を活用するため、
    # 長さを既存と同じ payload size に近づける必要はない (RIFF chunk size を再計算するため可変)。
    # WebP RIFF は chunk size を 4-byte LE で持つ。chunk が odd-size の場合 1 byte の padding。
    new_xmp_size = len(new_xmp_payload)
    new_xmp_chunk = (
        b"XMP "
        + struct.pack("<I", new_xmp_size)
        + new_xmp_payload
        + (b"\x00" if new_xmp_size % 2 else b"")
    )

    # 既存 XMP chunk の terminator (padding) も考慮した置換
    old_padded_size = xmp_size + (xmp_size % 2)
    old_chunk_total = 8 + old_padded_size  # header (8) + payload + padding

    new_data = data[:xmp_pos] + new_xmp_chunk + data[xmp_pos + old_chunk_total :]

    # RIFF top-level size を更新
    new_riff_size = len(new_data) - 8
    new_data = b"RIFF" + struct.pack("<I", new_riff_size) + new_data[8:]

    path.write_bytes(new_data)
    print(f"WebP XMP: updated — size {len(data)} -> {len(new_data)} bytes")
    return True


# ── MP3 ID3v2.4 TXXX rewriter ──────────────────────────────────────────────────

def _synchsafe(n: int) -> bytes:
    """4-byte synchsafe (7-bit per byte) integer encoding."""
    return bytes([(n >> 21) & 0x7F, (n >> 14) & 0x7F, (n >> 7) & 0x7F, n & 0x7F])


def _txxx_frame(description: str, value: str) -> bytes:
    """ID3v2.4 TXXX frame: 1-byte encoding + description \\x00 + value."""
    encoding = b"\x03"  # UTF-8
    body = encoding + description.encode("utf-8") + b"\x00" + value.encode("utf-8")
    header = b"TXXX" + _synchsafe(len(body)) + b"\x00\x00"  # flags 2 bytes
    return header + body


def update_mp3(path: Path) -> bool:
    from _lib_io import id3v24_frames

    data = path.read_bytes()
    tag_size, frames = id3v24_frames(data)
    tag_end = 10 + tag_size

    # Only a real generated TXXX description is an Organization marker.
    if any(frame[:4] == b"TXXX" and frame[10:11] in (b"\x00", b"\x03")
           and frame[11:].startswith(b"AIO:Organization\x00") for frame in frames):
        print("MP3 ID3: AIO:Organization TXXX already present — skipping")
        return False

    new_frames = (
        _txxx_frame("AIO:Organization", f"{ORG_NAME_JA} ({ORG_NAME_EN})")
        + _txxx_frame("AIO:OrganizationURL", ORG_URL)
        + _txxx_frame("AIO:OrganizationRole", ORG_ROLE)
        + _txxx_frame("AIO:OrganizationStartDate", ORG_START)
    )
    # Payload-ending NULs belong to their frame; padding starts after its size.
    new_body = b"".join(frames) + new_frames
    target_size = tag_size if len(new_body) <= tag_size else len(new_body) + 256
    if target_size >= 1 << 28:
        raise RuntimeError("updated ID3 tag exceeds the synchsafe size limit")
    new_body += b"\x00" * (target_size - len(new_body))
    new_data = data[:6] + _synchsafe(target_size) + new_body + data[tag_end:]
    path.write_bytes(new_data)
    print(f"MP3 ID3: updated — tag_size {tag_size} -> {target_size}, file {len(data)} -> {len(new_data)} bytes")
    return True


def update_timestamps(iso_now: str) -> None:
    """B2 案: binary 編集 tool に日付更新責務を持たせる。

    Organization 注入と同 invocation で xmp:ModifyDate / xmp:MetadataDate /
    MP3 TXXX AIO:MetadataLastModified を同期更新する。`_lib_io.py` の helper
    (6 案・統一実装) を経由するので、複数 tool 間で実装重複しない。
    """
    import sys
    sys.path.insert(0, str(ROOT / ".github" / "scripts"))
    from _lib_io import update_webp_xmp_dates, update_mp3_metadata_date

    if update_webp_xmp_dates(WEBP, iso_now):
        print(f"WebP XMP dates updated to {iso_now}")
    else:
        print("WebP XMP dates already current")
    if update_mp3_metadata_date(MP3, iso_now):
        print(f"MP3 ID3 AIO:MetadataLastModified updated to {iso_now}")
    else:
        print("MP3 ID3 AIO:MetadataLastModified already current")


def _self_test() -> int:
    """Exercise both real writers and the actual CLI only on temporary copies."""
    import contextlib
    import io
    import re
    import shutil
    import subprocess
    import sys
    import tempfile
    from _lib_io import update_mp3_metadata_date

    def size(raw):
        if len(raw) != 4 or any(x > 127 for x in raw):
            raise ValueError("bad test size")
        return sum(x * 128 ** (3 - i) for i, x in enumerate(raw))

    def encoded(n):
        return bytes((n // 128 ** i) % 128 for i in (3, 2, 1, 0))

    def frame(name, payload):
        return name + encoded(len(payload)) + b"\0\0" + payload

    def txxx(description, value):
        return frame(b"TXXX", b"\x03" + description + b"\0" + value)

    def tag(frames, padding=0, audio=b"\xff\xfbfixture-audio"):
        body = b"".join(frames) + b"\0" * padding
        return b"ID3\x04\0\0" + encoded(len(body)) + body + audio

    def walk(data):
        if len(data) < 10 or data[:6] != b"ID3\x04\0\0":
            raise ValueError("bad test header")
        end, pos, found = 10 + size(data[6:10]), 10, []
        if end > len(data):
            raise ValueError("test tag exceeds file")
        while pos < end and data[pos]:
            if pos + 10 > end or not re.fullmatch(b"[A-Z0-9]{4}", data[pos:pos + 4]):
                raise ValueError("bad test frame")
            length = size(data[pos + 4:pos + 8])
            following = pos + 10 + length
            if not length or following > end or data[pos + 8:pos + 10] != b"\0\0":
                raise ValueError("bad test frame size or flags")
            found.append(data[pos:following])
            pos = following
        if not found or any(data[pos:end]):
            raise ValueError("bad test padding")
        return found, data[end:]

    date, org = b"AIO:MetadataLastModified", b"AIO:Organization"
    stamp = "2026-12-01T00:00:00Z"
    public_mp3, public_webp = MP3.read_bytes(), WEBP.read_bytes()
    _, audio = walk(public_mp3)
    count = 0
    with tempfile.TemporaryDirectory(prefix="id3-writer-") as temporary:
        fixture = Path(temporary)
        scripts = fixture / ".github" / "scripts"
        scripts.mkdir(parents=True)
        for name in ("_lib_io.py", "_lib_robots.py", Path(__file__).name):
            shutil.copy2(Path(__file__).parent / name, scripts / name)
        mp3 = fixture / MP3.name
        # WCOP terminator / opaque PRIV payload / no padding / non-NUL control:
        # independently walk the output and compare the entire protected frame.
        for mode in ("date", "organization"):
            for name, kind, payload, padding in (
                ("url-nul", b"WCOP", b"https://example.test/ACD-1.4.txt\0", 512),
                ("private-nuls", b"PRIV", b"https://example.test/contact\0payload\0\0\0", 512),
                ("no-padding", b"WCOP", b"https://example.test/ACD-1.4.txt\0", 0),
                ("normal", b"WCOP", b"https://example.test/ACD-1.4.txt", 512),
            ):
                marker = txxx(org, b"existing") if mode == "date" else txxx(date, b"2026-11-30T00:00:00Z")
                protected = frame(kind, payload)
                mp3.write_bytes(tag([marker, protected], padding, audio))
                (fixture / WEBP.name).write_bytes(public_webp)
                result = subprocess.run([sys.executable, str(scripts / Path(__file__).name)],
                                        cwd=fixture, capture_output=True, text=True, timeout=15)
                if result.returncode:
                    raise AssertionError(f"{mode}/{name}: CLI failed: {result.stderr[-240:]}")
                found, tail = walk(mp3.read_bytes())
                if protected not in found or tail != audio:
                    raise AssertionError(f"{mode}/{name}: changed frame payload or audio")
                for description in (date, org):
                    if sum(f[:4] == b"TXXX" and f[10:].startswith(b"\x03" + description + b"\0") for f in found) != 1:
                        raise AssertionError(f"{mode}/{name}: missing/duplicate {description!r}")
                count += 1

        protected = frame(b"PRIV", b"https://example.test/contact\0payload\0\0")
        for writer in (lambda p: update_mp3_metadata_date(p, stamp), update_mp3):
            mp3.write_bytes(tag([protected], 512))
            with contextlib.redirect_stdout(io.StringIO()):
                if not writer(mp3):
                    raise AssertionError("first update was skipped")
                first = mp3.read_bytes()
                if writer(mp3) or mp3.read_bytes() != first:
                    raise AssertionError("same update is not byte-idempotent")
            count += 1

        # Marker-like bytes inside an opaque frame do not become TXXX headers.
        for description, writer in ((date, lambda p: update_mp3_metadata_date(p, stamp)), (org, update_mp3)):
            opaque = frame(b"PRIV", b"https://example.test/contact\0" + description + b"\0value\0")
            mp3.write_bytes(tag([opaque], 512))
            with contextlib.redirect_stdout(io.StringIO()):
                if not writer(mp3):
                    raise AssertionError("opaque payload was mistaken for a target frame")
            found, _ = walk(mp3.read_bytes())
            if opaque not in found or not any(f[:4] == b"TXXX" and f[11:].startswith(description + b"\0") for f in found):
                raise AssertionError("target frame absent or opaque payload damaged")
            count += 1

        # Existing date update must retain later NUL-ending frames and tag size.
        mp3.write_bytes(tag([txxx(date, b"2026-11-30T00:00:00Z"), protected], 512))
        old_size = size(mp3.read_bytes()[6:10])
        update_mp3_metadata_date(mp3, stamp)
        found, tail = walk(mp3.read_bytes())
        if found != [txxx(date, stamp.encode()), protected] or size(mp3.read_bytes()[6:10]) != old_size:
            raise AssertionError("existing date update changed another frame or grew the tag")
        count += 1

        # Rebuilding is unsafe when the frame/padding boundary is indeterminate.
        valid = tag([protected], 64)
        bad = (
            b"ID3",
            valid[:5] + b"\x40" + valid[6:],
            valid[:6] + b"\x80" + valid[7:],
            valid[:6] + encoded(len(valid)) + valid[10:],
            valid[:14] + encoded(len(valid)) + valid[18:],
            valid[:18] + b"\0\x02" + valid[20:],
            tag([protected, b"\0broken"]),
        )
        for source in bad:
            for writer in (lambda p: update_mp3_metadata_date(p, stamp), update_mp3):
                mp3.write_bytes(source)
                try:
                    with contextlib.redirect_stdout(io.StringIO()):
                        writer(mp3)
                except RuntimeError:
                    if mp3.read_bytes() != source:
                        raise AssertionError("invalid input was modified before rejection")
                else:
                    raise AssertionError("unsupported or malformed tag was rewritten")
                count += 1
        duplicate = tag([txxx(date, stamp.encode()), txxx(date, b"2026-11-30T00:00:00Z")])
        mp3.write_bytes(duplicate)
        try:
            update_mp3_metadata_date(mp3, stamp)
        except RuntimeError:
            if mp3.read_bytes() != duplicate:
                raise AssertionError("duplicate date was changed before rejection")
        else:
            raise AssertionError("ambiguous duplicate dates were rewritten")
        count += 1
        # Normal public-file copy: Organization is already present; date changes
        # only its generated frame. The repository files are never write targets.
        mp3.write_bytes(public_mp3)
        with contextlib.redirect_stdout(io.StringIO()):
            if update_mp3(mp3) or mp3.read_bytes() != public_mp3:
                raise AssertionError("public Organization no-op changed the file")
        old_frames, old_audio = walk(public_mp3)
        update_mp3_metadata_date(mp3, stamp)
        new_frames, new_audio = walk(mp3.read_bytes())
        non_date = lambda fs: [f for f in fs if not (f[:4] == b"TXXX" and f[11:].startswith(date + b"\0"))]
        if non_date(old_frames) != non_date(new_frames) or old_audio != new_audio:
            raise AssertionError("public-file copy lost an unrelated frame or audio")
        count += 1
    if MP3.read_bytes() != public_mp3 or WEBP.read_bytes() != public_webp:
        raise AssertionError("self-test modified a repository binary")
    print(f"self-test: {count} passed (8 actual CLI fixtures; temporary copies only)")
    return 0


if __name__ == "__main__":
    import sys
    if sys.argv[1:] == ["--self-test"]:
        raise SystemExit(_self_test())
    # --help は本処理を走らせずに docstring を出して終わる (2026-11-30・d7: 25 本の道具が --help で本処理を走らせていた —— 書き込む道具も含む)
    import sys as _sys_help
    if any(_a in ("-h", "--help") for _a in _sys_help.argv[1:]):
        print(__doc__ or 'update_binary_aio_organization.py (docstring なし)')
        _sys_help.exit(0)
    import sys
    sys.path.insert(0, str(ROOT / ".github" / "scripts"))
    from _lib_io import now_iso8601

    print("== WebP XMP Organization ==")
    update_webp(WEBP)
    print("== MP3 ID3 Organization ==")
    update_mp3(MP3)
    print()
    print("== Derived-value timestamps (C6 A 案 例外条項) ==")
    update_timestamps(now_iso8601())
    print()
    print("Done. Next steps:")
    print("  1. python3 .github/scripts/update_aio_digests.py  # sha256 連鎖更新 + manifest last_metadata_update")
    print("  2. python3 .github/scripts/check_aio_digests.py    # 検証")
    print("  3. python3 .github/scripts/check_binary_aio_metadata.py")
