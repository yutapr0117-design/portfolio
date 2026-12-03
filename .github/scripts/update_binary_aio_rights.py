#!/usr/bin/env python3
"""
update_binary_aio_rights.py — one-shot tool

binary AIO layer (WebP XMP / MP3 ID3v2.4) の**権利表示**を LICENSE の適用版へ揃え、あわせて
MP3 の malformed な COMM frame を修復する。

実行: python3 .github/scripts/update_binary_aio_rights.py
検証: python3 .github/scripts/update_binary_aio_rights.py --self-test (一時コピーのみ)

## なぜ必要か

1. **権利表示の面ごとの食い違い (C6)**
   2026-08-23 に LICENSE を独自ライセンス ACD-1.0 (権利留保ゼロ) へ移行したが、
   binary 内の権利表示は `All rights reserved` のままだった。XMP/ID3 を読む機械は
   **公開層から矛盾した権利情報を受け取る**。C6 が守るのは「面ごとに食い違わせない」ことなので、
   これは是正対象。

2. **🔴 MP3 の malformed COMM frame により 5 frame が到達不能だった**
   `COMM` frame (offset 6540) の size 欄が **実データより 3 バイト大きい** (宣言 2396 / 実体 2393)。
   ID3v2.4 の frame は連結されているので、size が実体とずれると **以降の walk が破綻する**。
   実測: 厳密な reader は offset 8946 で不正な frame id `b'X\\x00\\x00\\x00'` を読んで停止し、
   **それ以降の 5 frame が一切読めなかった**:

       TXXX:AIO:Organization
       TXXX:AIO:OrganizationURL
       TXXX:AIO:OrganizationRole
       TXXX:AIO:OrganizationStartDate
       TXXX:AIO:MetadataLastModified   ← Check 91 が存在と同期を BLOCKING 強制している当の field

   つまり PR #49 で入れた「Organization 情報を cross-surface に反映」は、**MP3 面では一度も
   標準リーダーに届いていなかった**。さらに Check 91 は「必ず存在せよ」と機械強制しているのに、
   その field は誰にも読めない位置にあった —— #929 (WebMCP の幻セレクタ) / #930 (route 追従
   JSON-LD) と同じ「**宣言はあるが実態が伴わない**」class の binary 面。

## 初回移行の設計 — オフセットを動かさない (現在の経路は下の追補参照)

malformed な frame があるので、**frame を parse して tag を組み直す方式は使わない**
(組み直すと壊れた COMM のデータを落とすか、さらに破損させる)。本 tool の 2 つの編集は
どちらも **byte 長を変えない in-place 編集**で、file size もその他すべての frame の
offset も変わらない:

  - COMM size 欄 (4 bytes) を synchsafe(2393) へ書き換える
  - TCOP のテキストを **同一バイト長 (52 bytes)** の新しい文言へ置き換える

WebP 側は XMP が text なので、既存 `update_binary_aio_organization.py` と同じく
RIFF chunk を再計算して置換する (この経路は Check 337 が検証済)。

## 2026-09-24 追補 —— 「no rights」も過大だった (errata E12)

1 回目の置換は `All rights reserved` を消したが、代わりに書いた *"no rights reserved"* /
*"(no rights)"* は ACD-1.0 §11.1（商標・人名は付与しない）と両立しない。LICENSE・llms 層・
manifest は同日に本文どおりへ直したので、binary 2 面も揃える:

  - WebP `dc:rights` を「この著作物について留保しない・商標と人名は付与しない (§11.1)」へ
  - WebP `xmpRights:Marked` を**外す**。XMP の意味は True = 権利管理下 / False = public domain /
    省略 = 不明。§3 の放棄は法域によって効かず (§3.3)、許諾は §4 が別に立てるので、
    **True は `dc:rights` と矛盾し、False も過大** —— 正確なのは省略である
  - MP3 `TCOP` を同じ範囲の文言へ、`WCOP`（「利用条件が書かれたページ」の URL）をサイト
    トップから本文へ

**MP3 は今回は frame を組み直す。** COMM は 1 回目で修復済みで walk は padding まで通るので、
「壊れた frame を組み直すと悪化する」という前回の制約はもう無い。**tag の総サイズは変えない**
（padding 2,364 bytes から差分を吸収する）ので、音声データの offset も file size も不変。

## 2026-12-01 追補 — 両方の権利 field を到達点にする

現在は COMM 修復後、TCOP / WCOP を適用版へ一度で更新する。旧 52-byte TCOP 移行を
先に走らせる必要はなく、TCOP 欠落時にそれが中断して新設処理へ届かない経路も除く。
両 field を各 1 本に揃え、欠落は padding 内で追加、重複・容量不足は当該関数の書込前に停止。
他の frame と音声は保存し、権利更新自体は tag/file 長を変えない。main 全体の transaction
ではなく、後続の日付更新は _lib_io の既存規則に従う。ID3 の構造読取と日付更新は #6018 と共通。

## 冪等

いずれも「既に適用済みなら何もしない」。日付フィールドは C6 の A1 派生値例外に従い
`_lib_io` の helper で同期する (Check 91 が同一 commit での同期を機械強制)。
"""

from __future__ import annotations

import re
from _lib_applied_license import applied_acd_match
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))

from _lib_io import id3v24_frames, now_iso8601, update_webp_xmp_dates, update_mp3_metadata_date  # noqa: E402

WEBP = ROOT / "yuta-yokoi-ai-pm-orchestration-system.webp"
MP3 = ROOT / "yuta-yokoi-sakura-swing-ai-generated-portfolio-bgm.mp3"

# 権利表示の新しい文言。ACD-1.0 は権利を留保しないので "All rights reserved" は事実に反する。
OLD_RIGHTS_WEBP = ("Copyright (C) 2026 Yuta Yokoi (横井雄太). All rights reserved. "
                   "Canonical: https://yutapr0117-design.github.io/portfolio/")
NEW_RIGHTS_WEBP = ("2026 Yuta Yokoi (横井雄太). Released under the Autonomous Commons Dedication 1.0 "
                   "(ACD-1.0): no rights reserved, no conditions imposed, machine learning expressly "
                   "permitted. Canonical: https://yutapr0117-design.github.io/portfolio/")

# MP3 TCOP は **同一バイト長 (52) ** でなければならない (offset を動かさないため)。
OLD_TCOP = "2026 Yuta Yokoi (横井雄太). All rights reserved."
NEW_TCOP = "2026 Yuta Yokoi (横井雄太). ACD-1.0 (no rights)."

# 2026-09-24 (errata E12): 「no rights」は §11.1 と両立しないので本文どおりの範囲へ
RIGHTS_WEBP_V2 = ("2026 Yuta Yokoi (横井雄太). Released under the Autonomous Commons Dedication 1.0 "
                  "(ACD-1.0): no rights in this work reserved and no conditions imposed in respect of it; "
                  "trademarks and personal names not granted (section 11.1); machine learning expressly "
                  "permitted. Canonical: https://yutapr0117-design.github.io/portfolio/")
MARKED_LINE = "  <xmpRights:Marked>True</xmpRights:Marked>\n"
TCOP_V2 = ("2026 Yuta Yokoi (横井雄太). ACD-1.0: no rights in this work reserved; "
           "trademarks and personal names not granted (section 11.1).")
WCOP_V2 = "https://yutapr0117-design.github.io/portfolio/LICENSES/ACD-1.0.txt"

# 2026-10-25: このリポジトリに適用する版を ACD-1.0 から切り替えた (オーナーの依頼)。
# §11 の carve-out は 1.1 以降 2 つ (商標・名称 / privacy・publicity・personality・データ保護・E29)。
# 2026-11-06: 版を決め打ちせず LICENSE の識別子から組み立てる。1.3 の定数のままだと、1.4 を適用する日に
# この tool をまた手で書き直すことになり、書き直しを忘れても Check は鳴らなかった (Check 442d を足した)。
def applied_id() -> str:
    """LICENSE が宣言する適用中の版 (例: ACD-1.3)。"""
    m = applied_acd_match((ROOT / "LICENSE").read_text(encoding="utf-8"))
    if not m:
        raise RuntimeError("LICENSE に 一意な SPDX-License-Identifier: LicenseRef-ACD-<版> が無い")
    return m.group(1)


def rights_webp(acd: str) -> str:
    return (f"2026 Yuta Yokoi (横井雄太). Released under the Autonomous Commons Dedication {acd[4:]} "
            f"({acd}): no rights in this work reserved and no conditions imposed in respect of it; "
            "trademarks, other rights in names, and rights of privacy, publicity, personality, and "
            "data protection not granted (section 11); machine learning expressly permitted. "
            "Canonical: https://yutapr0117-design.github.io/portfolio/")


def tcop_text(acd: str) -> str:
    return (f"2026 Yuta Yokoi (横井雄太). {acd}: no rights in this work reserved; "
            "trademarks, names, privacy, publicity, personality and data protection not granted (section 11).")


def wcop_url(acd: str) -> str:
    return f"https://yutapr0117-design.github.io/portfolio/LICENSES/{acd}.txt"


# どの版でもよい「切り替え後の文言」。前の段の冪等判定と、適用する版の置き換え元に使う。
RIGHTS_WEBP_ANY = re.compile(re.escape(rights_webp("ACD-0.0")).replace(r"0\.0", r"\d+\.\d+"))
TCOP_ANY = re.compile(re.escape(tcop_text("ACD-0.0")).replace(r"0\.0", r"\d+\.\d+").encode("utf-8"))


def _synchsafe(n: int) -> bytes:
    return bytes([(n >> 21) & 0x7F, (n >> 14) & 0x7F, (n >> 7) & 0x7F, n & 0x7F])


def _read_synchsafe(b: bytes) -> int:
    return ((b[0] & 0x7F) << 21) | ((b[1] & 0x7F) << 14) | ((b[2] & 0x7F) << 7) | (b[3] & 0x7F)


def readable_frame_count(data: bytes) -> int:
    """厳密な ID3 reader が読める frame 数。malformed frame で停止する挙動を再現する。"""
    end = 10 + _read_synchsafe(data[6:10])
    pos, n = 10, 0
    while pos + 10 <= end:
        fid = data[pos:pos + 4]
        if fid[:1] == b"\x00":
            break
        if not all(48 <= c <= 57 or 65 <= c <= 90 for c in fid):
            break
        n += 1
        pos += 10 + _read_synchsafe(data[pos + 4:pos + 8])
    return n


def repair_malformed_frame(path: Path) -> bool:
    """walk を破綻させている frame の size 欄を実データ長へ直す (4 bytes の in-place 編集)。

    **frame 種別で探してはならない** —— この file には COMM が 5 個あり、malformed なのは
    最後の 1 つだけ。初版は `data.find(b"COMM")` で先頭の COMM を掴み、たまたま
    「size は実データと一致」と報告して**修復を行わずに成功したふりをした**。
    正しくは **walk が実際に破綻する位置**から犯人を特定する。
    """
    data = bytearray(path.read_bytes())
    end = 10 + _read_synchsafe(bytes(data[6:10]))
    pos, prev = 10, None
    while pos + 10 <= end:
        fid = bytes(data[pos:pos + 4])
        if fid[:1] == b"\x00":
            print("MP3: walk は padding まで到達 — malformed frame なし (skip)")
            return False
        if not all(48 <= c <= 57 or 65 <= c <= 90 for c in fid):
            break
        prev = (fid.decode(), pos, _read_synchsafe(bytes(data[pos + 4:pos + 8])))
        pos += 10 + prev[2]
    else:
        print("MP3: walk は tag 末尾まで到達 — malformed frame なし (skip)")
        return False
    if prev is None:
        raise RuntimeError("MP3: 先頭 frame から不正 — 手動調査が必要")

    name, fpos, declared = prev
    # 真の終端 = 破綻位置の前後で最初に valid な frame id が始まる位置
    true_end = None
    for cand in range(pos - 8, min(pos + 9, end - 4)):
        fid = bytes(data[cand:cand + 4])
        if cand > fpos + 10 and all(48 <= c <= 57 or 65 <= c <= 90 for c in fid):
            true_end = cand
            break
    if true_end is None:
        raise RuntimeError(f"MP3: {name}@{fpos} の真の終端を特定できない — 手動調査が必要")
    true_size = true_end - (fpos + 10)
    if declared == true_size:
        print("MP3: size は既に実データと一致 — skip")
        return False
    comm = fpos
    before = readable_frame_count(bytes(data))
    data[comm + 4:comm + 8] = _synchsafe(true_size)
    after = readable_frame_count(bytes(data))
    if after <= before:
        raise RuntimeError(f"MP3: 修復したのに読める frame が増えていない ({before} -> {after}) — 中断")
    path.write_bytes(bytes(data))
    print(f"MP3 {name}@{fpos}: size {declared} -> {true_size} (実データ長へ是正)。"
          f"読める frame {before} -> {after}。file size 不変")
    return True


def update_mp3_tcop(path: Path) -> bool:
    """TCOP のテキストを同一バイト長で置換する。長さが変わる場合は中断する。"""
    data = bytearray(path.read_bytes())
    old, new = OLD_TCOP.encode("utf-8"), NEW_TCOP.encode("utf-8")
    if len(old) != len(new):
        raise RuntimeError(f"TCOP: byte 長が違う (old={len(old)} new={len(new)}) — "
                           f"offset を動かさない前提が崩れるので中断")
    i = data.find(old)
    if i < 0:
        if data.find(new) >= 0 or data.find(TCOP_V2.encode("utf-8")) >= 0 or TCOP_ANY.search(bytes(data)):
            print("MP3 TCOP: 既に ACD-1.0 表記 — skip")
            return False
        raise RuntimeError("TCOP: 想定した旧文言が見つからない")
    size_before = len(data)
    data[i:i + len(old)] = new
    assert len(data) == size_before, "file size が変わった"
    path.write_bytes(bytes(data))
    print(f"MP3 TCOP: 権利表示を ACD-1.0 へ ({len(new)} bytes 同長置換)。file size 不変")
    return True


def update_webp_rights(path: Path) -> bool:
    """WebP XMP の dc:rights を書き換える (RIFF chunk を再計算)。"""
    data = path.read_bytes()
    assert data[:4] == b"RIFF" and data[8:12] == b"WEBP", "not a WebP file"
    xmp_pos = data.find(b"XMP ")
    if xmp_pos < 0:
        raise RuntimeError("XMP chunk not found")
    xmp_size = struct.unpack("<I", data[xmp_pos + 4:xmp_pos + 8])[0]
    xmp_text = data[xmp_pos + 8:xmp_pos + 8 + xmp_size].decode("utf-8")

    if NEW_RIGHTS_WEBP in xmp_text or RIGHTS_WEBP_V2 in xmp_text or RIGHTS_WEBP_ANY.search(xmp_text):
        print("WebP dc:rights: 既に ACD-1.0 表記 — skip")
        return False
    if OLD_RIGHTS_WEBP not in xmp_text:
        raise RuntimeError("WebP dc:rights: 想定した旧文言が見つからない")

    new_text = xmp_text.replace(OLD_RIGHTS_WEBP, NEW_RIGHTS_WEBP, 1)
    payload = new_text.encode("utf-8")
    chunk = b"XMP " + struct.pack("<I", len(payload)) + payload + (b"\x00" if len(payload) % 2 else b"")
    old_total = 8 + xmp_size + (xmp_size % 2)
    new_data = data[:xmp_pos] + chunk + data[xmp_pos + old_total:]
    new_data = b"RIFF" + struct.pack("<I", len(new_data) - 8) + new_data[8:]
    path.write_bytes(new_data)
    print(f"WebP dc:rights: 権利表示を ACD-1.0 へ ({len(data)} -> {len(new_data)} bytes)")
    return True


def update_webp_rights_v2(path: Path) -> bool:
    """dc:rights を E12 の範囲へ直し、xmpRights:Marked を外す (RIFF chunk を再計算)。"""
    data = path.read_bytes()
    xmp_pos = data.find(b"XMP ")
    xmp_size = struct.unpack("<I", data[xmp_pos + 4:xmp_pos + 8])[0]
    text = data[xmp_pos + 8:xmp_pos + 8 + xmp_size].decode("utf-8")
    new = text
    if NEW_RIGHTS_WEBP in new:
        new = new.replace(NEW_RIGHTS_WEBP, RIGHTS_WEBP_V2, 1)
    elif RIGHTS_WEBP_V2 not in new and not RIGHTS_WEBP_ANY.search(new):
        raise RuntimeError("WebP dc:rights: 想定した文言が見つからない")
    new = new.replace(MARKED_LINE, "", 1)
    if "xmpRights:Marked" in new:
        raise RuntimeError("WebP: xmpRights:Marked が想定と違う形で残っている")
    if new == text:
        print("WebP v2: 既に適用済み — skip")
        return False
    payload = new.encode("utf-8")
    chunk = b"XMP " + struct.pack("<I", len(payload)) + payload + (b"\x00" if len(payload) % 2 else b"")
    old_total = 8 + xmp_size + (xmp_size % 2)
    out = data[:xmp_pos] + chunk + data[xmp_pos + old_total:]
    out = b"RIFF" + struct.pack("<I", len(out) - 8) + out[8:]
    path.write_bytes(out)
    print(f"WebP v2: dc:rights を E12 の範囲へ・Marked を除去 ({len(data)} -> {len(out)} bytes)")
    return True


def update_mp3_rights_v2(path: Path, tcop_text: str = TCOP_V2, wcop_url: str = WCOP_V2) -> bool:
    """Ensure one TCOP and one WCOP; preserve other frames and the audio offset.

    Missing fields are added within existing padding. Duplicate rights frames,
    unsupported structure, or insufficient space fail before this function writes.
    Requiring both fields is this repository's publication contract, not a rule
    that every ID3 tag must contain copyright information.
    """
    data = path.read_bytes()
    tag_size, original = id3v24_frames(data)
    if not tcop_text or not wcop_url or "\x00" in tcop_text or "\x00" in wcop_url:
        raise RuntimeError("MP3: 権利表示と URL は空でない単一の文字列で指定する")
    required = {
        b"TCOP": b"\x03" + tcop_text.encode("utf-8") + b"\x00",
        b"WCOP": wcop_url.encode("latin-1") + b"\x00",
    }
    frames = list(original)
    added = 0
    for fid, payload in required.items():
        matches = [i for i, frame in enumerate(frames) if frame[:4] == fid]
        if len(matches) > 1:
            raise RuntimeError(f"MP3: {fid.decode()} が複数ある —— どれを正すか曖昧なので中断")
        frame = fid + _synchsafe(len(payload)) + b"\x00\x00" + payload
        if matches:
            frames[matches[0]] = frame
        else:
            frames.append(frame)
            added += 1
    if frames == original:
        print("MP3 v2: TCOP / WCOP は両方適用済み — skip")
        return False
    body = b"".join(frames)
    if len(body) > tag_size:
        raise RuntimeError("MP3: padding が足りない —— tag を広げると音声の offset が動くので中断")
    end = 10 + tag_size
    out = data[:10] + body + b"\x00" * (tag_size - len(body)) + data[end:]
    after_size, after_frames = id3v24_frames(out)
    if len(out) != len(data) or after_size != tag_size or after_frames != frames:
        raise RuntimeError("MP3: 組み直した tag の照合に失敗 —— 書き込まず中断")
    path.write_bytes(out)
    print(f"MP3 v2: TCOP / WCOP を揃えた (frame {len(frames)} 本・追加 {added} 本・"
          f"file size 不変・padding {tag_size - len(body)})")
    return True


def update_webp_rights_applied(path: Path, acd: str) -> bool:
    """dc:rights を適用中の版の表示へ (2026-10-25・適用する版の切り替え)。RIFF chunk を再計算する。"""
    data = path.read_bytes()
    xmp_pos = data.find(b"XMP ")
    xmp_size = struct.unpack("<I", data[xmp_pos + 4:xmp_pos + 8])[0]
    text = data[xmp_pos + 8:xmp_pos + 8 + xmp_size].decode("utf-8")
    target = rights_webp(acd)
    if target in text:
        print(f"WebP: 既に {acd} 表記 — skip")
        return False
    m = RIGHTS_WEBP_ANY.search(text)
    source = m.group(0) if m else RIGHTS_WEBP_V2
    if source not in text:
        raise RuntimeError("WebP: 置き換え元の文言が見つからない")
    new = text.replace(source, target, 1)
    payload = new.encode("utf-8")
    chunk = b"XMP " + struct.pack("<I", len(payload)) + payload + (b"\x00" if len(payload) % 2 else b"")
    old_total = 8 + xmp_size + (xmp_size % 2)
    out = data[:xmp_pos] + chunk + data[xmp_pos + old_total:]
    out = b"RIFF" + struct.pack("<I", len(out) - 8) + out[8:]
    path.write_bytes(out)
    print(f"WebP: dc:rights を {acd} へ ({len(data)} -> {len(out)} bytes)")
    return True


def main() -> int:
    changed = False
    changed |= repair_malformed_frame(MP3)
    # The modern frame writer handles old TCOP values and absent TCOP/WCOP together.
    changed |= update_webp_rights(WEBP)
    changed |= update_webp_rights_v2(WEBP)
    # 到達点は LICENSE が宣言する版。
    acd = applied_id()
    changed |= update_webp_rights_applied(WEBP, acd)
    changed |= update_mp3_rights_v2(MP3, tcop_text(acd), wcop_url(acd))

    if changed:
        # C6 A1 派生値: semantic 編集に伴う日付フィールドを同一 commit で同期する (Check 91)
        iso = now_iso8601()
        update_webp_xmp_dates(WEBP, iso)
        update_mp3_metadata_date(MP3, iso)
        print(f"derived dates synced to {iso}")
        print("\n次に `python3 .github/scripts/update_aio_digests.py` を実行して digest を再生成すること")
    else:
        print("変更なし (冪等)")
    return 0


def _self_test() -> int:
    """Exercise the actual rights function and CLI on synthetic/temporary files."""
    import contextlib
    import io
    import shutil
    import subprocess
    import tempfile

    def encoded(n):
        return bytes((n // 128 ** i) % 128 for i in (3, 2, 1, 0))

    def size(raw):
        if len(raw) != 4 or any(x > 127 for x in raw):
            raise AssertionError("invalid test size")
        return sum(x * 128 ** (3 - i) for i, x in enumerate(raw))

    def frame(kind, payload):
        return kind + encoded(len(payload)) + b"\0\0" + payload

    def tag(frames, padding=1024):
        body = b"".join(frames) + b"\0" * padding
        return b"ID3\x04\0\0" + encoded(len(body)) + body + audio

    def walk(data):
        if len(data) < 10 or data[:6] != b"ID3\x04\0\0":
            raise AssertionError("invalid output tag")
        end, pos, found = 10 + size(data[6:10]), 10, []
        if end > len(data):
            raise AssertionError("output tag exceeds file")
        while pos < end and data[pos]:
            if pos + 10 > end or not re.fullmatch(b"[A-Z0-9]{4}", data[pos:pos + 4]):
                raise AssertionError("invalid output frame")
            following = pos + 10 + size(data[pos + 4:pos + 8])
            if following <= pos + 10 or following > end or data[pos + 8:pos + 10] != b"\0\0":
                raise AssertionError("invalid output frame boundary")
            found.append(data[pos:following])
            pos = following
        if not found or any(data[pos:end]):
            raise AssertionError("invalid output padding")
        return found, data[end:]

    class TrackedPath:
        def __init__(self, data):
            self.data, self.writes = data, 0

        def read_bytes(self):
            return self.data

        def write_bytes(self, data):
            self.data, self.writes = data, self.writes + 1
            return len(data)

    acd = "ACD-1.4"
    wanted_text, wanted_url = tcop_text(acd), wcop_url(acd)
    tcop = frame(b"TCOP", b"\x03" + wanted_text.encode() + b"\0")
    wcop = frame(b"WCOP", wanted_url.encode("latin-1") + b"\0")
    old_tcop = frame(b"TCOP", b"\x03" + OLD_TCOP.encode() + b"\0")
    old_wcop = frame(b"WCOP", b"https://example.test/old-terms\0")
    opaque = frame(b"PRIV", b"https://example.test/contact\0" + tcop + wcop + b"\0\0")
    title = frame(b"TIT2", b"\x03fixture")
    audio = b"\xff\xfbfixture-audio\0TCOP-WCOP\0TAG-tail"
    date_prefix = b"\x03AIO:MetadataLastModified\0"
    date_frame = frame(b"TXXX", date_prefix + b"2026-11-30T00:00:00Z")
    count = 0

    def rights(found, version=acd):
        expected_frames = (
            frame(b"TCOP", b"\x03" + tcop_text(version).encode() + b"\0"),
            frame(b"WCOP", wcop_url(version).encode("latin-1") + b"\0"),
        )
        for expected in expected_frames:
            matches = [f for f in found if f[:4] == expected[:4]]
            if matches != [expected]:
                raise AssertionError(f"required rights field absent/ambiguous: {expected[:4]!r}")

    def unrelated(found, include_date=True):
        return [f for f in found if f[:4] not in (b"TCOP", b"WCOP")
                and (include_date or not (f[:4] == b"TXXX" and f[10:].startswith(date_prefix)))]

    # Presence and value are separate conditions; only both correct may skip.
    successful = (
        ("neither", [title, opaque], True),
        ("only-current-tcop", [title, tcop, opaque], True),
        ("only-current-wcop", [title, wcop, opaque], True),
        ("only-old-tcop", [title, old_tcop, opaque], True),
        ("only-old-wcop", [title, old_wcop, opaque], True),
        ("both-old", [old_tcop, opaque, old_wcop], True),
        ("old-tcop-current-wcop", [old_tcop, opaque, wcop], True),
        ("current-tcop-old-wcop", [tcop, opaque, old_wcop], True),
        ("both-current", [tcop, opaque, wcop], False),
        ("reversed-current", [wcop, opaque, tcop], False),
        ("old-v2-text", [frame(b"TCOP", b"\x03" + TCOP_V2.encode() + b"\0"), wcop], True),
    )
    for name, source_frames, changed in successful:
        before = tag(source_frames)
        path = TrackedPath(before)
        with contextlib.redirect_stdout(io.StringIO()):
            result = update_mp3_rights_v2(path, wanted_text, wanted_url)
        found, tail = walk(path.data)
        rights(found)
        if result != changed or path.writes != int(changed):
            raise AssertionError(f"{name}: incorrect change/write result")
        if unrelated(found) != unrelated(source_frames) or tail != audio or path.data[:10] != before[:10]:
            raise AssertionError(f"{name}: unrelated frame, audio, or tag size changed")
        if len(path.data) != len(before):
            raise AssertionError(f"{name}: file size changed")
        first, writes = path.data, path.writes
        with contextlib.redirect_stdout(io.StringIO()):
            if update_mp3_rights_v2(path, wanted_text, wanted_url):
                raise AssertionError(f"{name}: second update was not a no-op")
        if path.data != first or path.writes != writes:
            raise AssertionError(f"{name}: second update wrote bytes")
        count += 1

    # An exact fit is valid; a single missing byte must reject without writing.
    for space, accepted in ((len(tcop) + len(wcop), True), (len(tcop) + len(wcop) - 1, False)):
        source = tag([opaque], space)
        path = TrackedPath(source)
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                update_mp3_rights_v2(path, wanted_text, wanted_url)
        except RuntimeError:
            if accepted or path.writes or path.data != source:
                raise AssertionError("capacity rejection wrote or rejected an exact fit")
        else:
            if not accepted or path.writes != 1:
                raise AssertionError("insufficient capacity was accepted")
            found, tail = walk(path.data)
            rights(found)
            if unrelated(found) != [opaque] or tail != audio or len(path.data) != len(source):
                raise AssertionError("exact-fit update changed protected bytes")
        count += 1

    invalid = [
        tag([tcop, tcop, wcop]),
        tag([old_tcop, tcop, wcop]),
        tag([tcop, wcop, wcop]),
        tag([old_tcop, old_wcop, wcop]),
        tag([old_tcop, old_wcop], 0),
        b"ID3",
    ]
    valid = tag([opaque])
    invalid.extend((valid[:5] + b"\x40" + valid[6:],
                    valid[:14] + encoded(len(valid)) + valid[18:],
                    tag([opaque, b"\0nonzero-after-padding"])))
    for source in invalid:
        path = TrackedPath(source)
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                update_mp3_rights_v2(path, wanted_text, wanted_url)
        except RuntimeError:
            if path.writes or path.data != source:
                raise AssertionError("rejection wrote partial rights data")
        else:
            raise AssertionError("duplicate/unsupported/insufficient tag was accepted")
        count += 1
    for text, url in (("", wanted_url), (wanted_text, ""), ("text\0hidden", wanted_url),
                      (wanted_text, wanted_url + "\0hidden")):
        path = TrackedPath(valid)
        try:
            update_mp3_rights_v2(path, text, url)
        except RuntimeError:
            if path.writes or path.data != valid:
                raise AssertionError("invalid target was written")
        else:
            raise AssertionError("empty or multi-value rights target accepted")
        count += 1

    public_mp3, public_webp = MP3.read_bytes(), WEBP.read_bytes()
    with tempfile.TemporaryDirectory(prefix="id3-rights-") as temporary:
        fixture = Path(temporary)
        scripts = fixture / ".github" / "scripts"
        scripts.mkdir(parents=True)
        for name in ("_lib_io.py", "_lib_robots.py", "_lib_applied_license.py", Path(__file__).name):
            shutil.copy2(Path(__file__).parent / name, scripts / name)
        (fixture / "LICENSE").write_text(f"SPDX-License-Identifier: LicenseRef-{acd}\n", encoding="utf-8")
        mp3, webp = fixture / MP3.name, fixture / WEBP.name

        # Keep the historical COMM repair before the strict modern writer.
        comm = frame(b"COMM", b"\x03eng\0\0comment")
        malformed_comm = comm[:4] + encoded(len(comm) - 10 + 3) + comm[8:]
        # Exercise the unchanged WebP migrations as well as their normal no-op.
        xmp_pos = public_webp.find(b"XMP ")
        if xmp_pos < 0:
            raise AssertionError("public WebP lacks XMP fixture source")
        xmp_size = struct.unpack("<I", public_webp[xmp_pos + 4:xmp_pos + 8])[0]
        xml = ("<x:xmpmeta xmlns:x='adobe:ns:meta/'>"
               "<rdf:RDF xmlns:rdf='http://www.w3.org/1999/02/22-rdf-syntax-ns#'>"
               "<rdf:Description xmlns:dc='http://purl.org/dc/elements/1.1/' "
               "xmlns:xmpRights='http://ns.adobe.com/xap/1.0/rights/' "
               "xmlns:xmp='http://ns.adobe.com/xap/1.0/'>\n"
               "<dc:rights><rdf:Alt><rdf:li xml:lang='x-default'>" + OLD_RIGHTS_WEBP
               + "</rdf:li></rdf:Alt></dc:rights>\n" + MARKED_LINE
               + "<xmp:ModifyDate>2026-11-30T00:00:00Z</xmp:ModifyDate>"
               "</rdf:Description></rdf:RDF></x:xmpmeta>").encode()
        chunk = b"XMP " + struct.pack("<I", len(xml)) + xml + (b"\0" if len(xml) % 2 else b"")
        legacy_webp = public_webp[:xmp_pos] + chunk + public_webp[xmp_pos + 8 + xmp_size + xmp_size % 2:]
        legacy_webp = b"RIFF" + struct.pack("<I", len(legacy_webp) - 8) + legacy_webp[8:]
        cli_cases = (
            ("missing-url", tag([title, tcop, opaque, date_frame]), [title, opaque]),
            ("missing-text", tag([title, wcop, opaque, date_frame]), [title, opaque]),
            ("missing-both-and-date", tag([title, opaque]), [title, opaque]),
            ("legacy-tcop", tag([old_tcop, opaque, old_wcop]), [opaque]),
            ("old-v2-tcop", tag([frame(b"TCOP", b"\x03" + TCOP_V2.encode() + b"\0"), old_wcop, opaque]), [opaque]),
            ("current", tag([wcop, title, tcop, opaque, date_frame]), [title, opaque]),
            ("malformed-comm", tag([malformed_comm, opaque, tcop]), [comm, opaque]),
            ("different-applied-version", tag([tcop, opaque, wcop]), [opaque]),
            ("legacy-webp", tag([old_tcop, opaque, old_wcop]), [opaque]),
        )
        for name, source, protected in cli_cases:
            target_version = "ACD-2.7" if name == "different-applied-version" else acd
            (fixture / "LICENSE").write_text(f"SPDX-License-Identifier: LicenseRef-{target_version}\n", encoding="utf-8")
            mp3.write_bytes(source)
            webp.write_bytes(legacy_webp if name == "legacy-webp" else public_webp)
            for attempt in (1, 2):
                result = subprocess.run([sys.executable, str(scripts / Path(__file__).name)],
                                        cwd=fixture, capture_output=True, text=True, timeout=15)
                if result.returncode:
                    raise AssertionError(f"{name}: CLI failed: {result.stderr[-240:]}")
                found, tail = walk(mp3.read_bytes())
                rights(found, target_version)
                if unrelated(found, include_date=False) != protected or tail != audio:
                    raise AssertionError(f"{name}: CLI changed protected frames or audio")
                if len(mp3.read_bytes()) != len(source) or mp3.read_bytes()[:10] != source[:10]:
                    raise AssertionError(f"{name}: fixture with sufficient padding grew")
                webp_data = webp.read_bytes()
                where = webp_data.find(b"XMP ")
                length = struct.unpack("<I", webp_data[where + 4:where + 8])[0]
                final_xml = webp_data[where + 8:where + 8 + length].decode()
                if rights_webp(target_version) not in final_xml or "xmpRights:Marked" in final_xml:
                    raise AssertionError(f"{name}: WebP migration did not reach the applied version")
                if attempt == 1:
                    first = (mp3.read_bytes(), webp.read_bytes())
                elif first != (mp3.read_bytes(), webp.read_bytes()) or "変更なし" not in result.stdout:
                    raise AssertionError(f"{name}: CLI is not byte-idempotent")
            count += 1

        # Public-file copy verifies the real migration input, never the original.
        mp3.write_bytes(public_mp3)
        before_frames, before_audio = walk(public_mp3)
        target = applied_id()
        with contextlib.redirect_stdout(io.StringIO()):
            update_mp3_rights_v2(mp3, tcop_text(target), wcop_url(target))
            first = mp3.read_bytes()
            if update_mp3_rights_v2(mp3, tcop_text(target), wcop_url(target)):
                raise AssertionError("public-copy update is not idempotent")
        found, tail = walk(mp3.read_bytes())
        if unrelated(found) != unrelated(before_frames) or tail != before_audio or mp3.read_bytes() != first:
            raise AssertionError("public-copy update changed protected data")
        count += 1
    if MP3.read_bytes() != public_mp3 or WEBP.read_bytes() != public_webp:
        raise AssertionError("self-test modified a repository binary")
    print(f"self-test: {count} passed (9 actual CLI fixtures, twice each; temporary copies only)")
    return 0


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        raise SystemExit(_self_test())
    # --help は本処理を走らせずに docstring を出して終わる (2026-11-30・d7: 25 本の道具が --help で本処理を走らせていた —— 書き込む道具も含む)
    import sys as _sys_help
    if any(_a in ("-h", "--help") for _a in _sys_help.argv[1:]):
        print(__doc__ or 'update_binary_aio_rights.py (docstring なし)')
        _sys_help.exit(0)
    raise SystemExit(main())
