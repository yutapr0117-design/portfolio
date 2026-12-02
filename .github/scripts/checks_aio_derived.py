"""
checks_aio_derived.py — AIO C6 derived-value & date-sync tooling integrity checks
(extracted from check_repository_consistency.py — check.py split track・category "AIO derived-value").

This module owns the contiguous cluster of Checks 91-95 that guard the C6 derived-value
machinery: binary metadata date freshness (91), the C6 derived-value exception canon presence
(92), aio-manifest last_metadata_update field (93), the update_aio_digests.py /
update_binary_aio_organization.py tool integrity (94), and the _lib_io.py date helpers (95).
Each Check reads its own target file(s) directly (WebP/MP3 via Path.read_bytes(), text/JSON via
Path.read_text()); none depends on the monolith's global html/style/mainjs content, so the
cluster is self-contained and needs no ctx enrichment. NOTE: like checks_entity.py these are
READ-ONLY integrity assertions — the module moves check *code* only and never edits AIO
semantic content or regenerates digests (no C6 concern).

Self-integrity: aggregated by _aggregate_check_numbers() via CHECK_SOURCE_FILES (Checks 45/70/105
span this file). run(ctx) receives shared check()/ROOT by reference (exec 不使用), so append
semantics / BLOCKING propagation / exit code are byte-equivalent to the monolith.

Check inventory (Check 45 enforces sync with the `# ── N.` sections in run()):
  91. binary metadata date freshness: WebP XMP の `xmp:ModifyDate` / `xmp:MetadataDate`、MP3 ID3 の
      `AIO:MetadataLastModified`、aio-manifest.json の `last_metadata_update` の 4 日付フィールドが
      全て同一日 (YYYY-MM-DD 一致) であることを機械強制。C6 derived-value 例外条項の運用契約 (binary
      の semantic 編集と日付同期更新) を pre-commit で構造保証。手動経路で日付更新を忘れた場合の
      fail-fast。(BLOCKING)
  92. C6 derived-value exception canon presence: CLAUDE.md と AI2AI.md の C6 説明に
      「derived-value auto-update」または「derived value」の文言が含まれることを機械強制。
      A 案 canon 文言の静かな revert を防止。(BLOCKING)
  93. aio-manifest.json last_metadata_update field present: top-level `last_metadata_update` が
      ISO-8601 形式で存在することを機械強制 (8 案・10 案 — Check 91 の central anchor)。(BLOCKING)
  94. B1/B2 tool date-sync responsibility: `update_aio_digests.py` と `update_binary_aio_organization.py`
      が `_lib_io` から `update_webp_xmp_dates` / `update_mp3_metadata_date` を import している
      ことを機械強制。「日付同期を tool が責務として持つ」契約を構造保護。(BLOCKING)
  442. **binary metadata が「書かれている」だけでなく「読める」こと** (BLOCKING):
       442a MP3 の ID3v2.4 frame walk が padding か tag 末尾まで完走する (malformed frame が
       無い) / 442b Check 91 が同期を要求する `AIO:MetadataLastModified` が **walk で到達可能な
       位置**にある / 442c WebP の RIFF chunk walk が EOF ちょうどで完走する。
       動機 (2026-08-23 実測): `COMM` frame (offset 6540) の size 欄が実データより 3 バイト
       大きく、ID3v2.4 の frame は連結されているため **offset 8946 以降の 5 frame が
       標準リーダーから一切読めなかった** —— `AIO:Organization` / `OrganizationURL` /
       `OrganizationRole` / `OrganizationStartDate` / **`MetadataLastModified`**。
       つまり PR #49 の「Organization 情報を cross-surface に反映」は MP3 面では一度も届いて
       おらず、しかも **Check 91 が「必ず存在せよ」と BLOCKING 強制している当の field が
       誰にも読めない位置にあった**。Check 91 は raw byte 検索なので walk の破綻を見抜けず、
       **「宣言はあるが実態が伴わない」class (#929 / #930) の binary 面**として素通りしていた。
       442c は本 increment で WebP の XMP chunk を resize したので、その構造健全性を対で守る。
       442d: WebP の `dc:rights` と MP3 の TCOP が名乗る版が、LICENSE の適用する版と一致し、
       WCOP の実 URL が LICENSE の `Full text:` を指す。TCOP は encoding byte を読み、WCOP は
       最初の NUL で終わる。重複 TCOP/WCOP、tag/frame の境界違反を拒否する。未対応の版・flags は
       検証不能として失敗し、ID3 一般の不正とは断定しない。同じ reader の正負対照も毎回実行する。
       (2026-11-06・版確定の予行で発見。Check 444 の面にバイナリが無く、適用する版を上げる日に更新を
       忘れても公開バイナリだけ前の版を名乗ったまま緑だった)。
  95. _lib_io.py date helpers: `_lib_io.py` に `now_iso8601` / `update_webp_xmp_dates` /
      `update_mp3_metadata_date` の 3 public helper が存在することを機械強制 (6 案)。(BLOCKING)
"""
import re
import json
from urllib.parse import urljoin


def _id3_synchsafe(data):
    """An ID3v2.4 size is four 7-bit bytes, not a masked arbitrary integer."""
    if len(data) != 4 or any(byte & 0x80 for byte in data):
        raise ValueError("invalid ID3v2.4 synchsafe size")
    return sum(byte << shift for byte, shift in zip(data, (21, 14, 7, 0)))


def _id3_text(body):
    """Decode the encoding byte of TCOP/TXXX without replacement characters."""
    if not body or body[0] not in range(4):
        raise ValueError("unknown or missing ID3 text encoding")
    encoding, text = body[0], body[1:]
    if encoding == 1 and text[:2] not in (b"\xff\xfe", b"\xfe\xff"):
        raise ValueError("UTF-16 ID3 text requires a BOM")
    return text.decode(("latin1", "utf-16", "utf-16-be", "utf-8")[encoding])


def _id3_license_fields(data):
    """Read the leading, unflagged v2.4 tag used by this repository.

    This is a bounded reader for TCOP/WCOP and TXXX descriptions, not a general
    ID3 validator. Other versions, tag flags and frame flags are unsupported and
    fail verification explicitly. Unrelated frame bodies are skipped by size.
    Sources: https://id3.org/id3v2.4.0-structure §§3–4 and
    https://id3.org/id3v2.4.0-frames §§4.2–4.3.
    """
    if len(data) < 10 or data[:3] != b"ID3":
        raise ValueError("missing or truncated ID3 header")
    if data[3] != 4 or data[4] == 0xff:
        raise ValueError(f"unsupported ID3 version {data[3]}.{data[4]}")
    if data[5]:
        raise ValueError(f"unsupported ID3 tag flags 0x{data[5]:02x}")
    end = 10 + _id3_synchsafe(data[6:10])
    if end > len(data):
        raise ValueError(f"ID3 tag end {end} exceeds file size {len(data)}")
    pos, count, fields, descriptions = 10, 0, {}, set()
    while pos < end:
        if data[pos] == 0:
            if any(data[pos:end]):
                raise ValueError(f"nonzero ID3 padding at offset {pos}")
            break
        if pos + 10 > end:
            raise ValueError(f"truncated ID3 frame header at offset {pos}")
        frame_id = data[pos:pos + 4]
        if not re.fullmatch(rb"[A-Z0-9]{4}", frame_id):
            raise ValueError(f"invalid ID3 frame id {frame_id!r} at offset {pos}")
        size = _id3_synchsafe(data[pos + 4:pos + 8])
        frame_end = pos + 10 + size
        if size == 0 or frame_end > end:
            raise ValueError(f"invalid ID3 frame size {size} at offset {pos} (tag end {end})")
        flags = data[pos + 8:pos + 10]
        if flags != b"\0\0":
            raise ValueError(f"unsupported ID3 frame flags {flags.hex()} at offset {pos}")
        body = data[pos + 10:frame_end]
        if frame_id in (b"TCOP", b"WCOP"):
            name = frame_id.decode("ascii")
            if name in fields:
                raise ValueError(f"duplicate ID3 {name} frame at offset {pos}")
            # URL-link frames have no encoding byte. Bytes after their first
            # terminator are ignored, unlike the multiple strings in TCOP.
            fields[name] = (_id3_text(body).rstrip("\0") if name == "TCOP"
                            else body.split(b"\0", 1)[0].decode("latin1"))
        elif frame_id == b"TXXX":
            description, terminator, _value = _id3_text(body).partition("\0")
            if not terminator:
                raise ValueError(f"unterminated ID3 TXXX description at offset {pos}")
            descriptions.add(description)
        count += 1
        pos = frame_end
    if count == 0:
        raise ValueError("ID3 tag has no frames")
    return fields, descriptions, count


def _id3_license_url_matches(value, full_text):
    """Resolve a WCOP URL at the published root MP3, then compare its target."""
    # Same public base as Check 444; the license path comes from LICENSE.
    site = "https://yutapr0117-design.github.io/portfolio/"
    if not value or not full_text or any(ord(char) < 0x20 for char in value):
        return False
    try:
        return urljoin(site, value) == urljoin(site, full_text)
    except ValueError:
        return False


def _id3_license_selftest():
    """Positive/negative field-reading controls; no published bytes are edited."""
    def size(value):
        return bytes((value >> shift) & 127 for shift in (21, 14, 7, 0))

    def frame(name, body, flags=b"\0\0", declared=None):
        return name + size(len(body) if declared is None else declared) + flags + body

    def tag(frames, padding=b"", flags=0, version=4, declared=None):
        body = b"".join(frames) + padding
        return b"ID3" + bytes((version, 0, flags)) + size(len(body) if declared is None else declared) + body

    path = "LICENSES/ACD-9.9.txt"  # Synthetic version, independent of the applied version.
    url = ("https://yutapr0117-design.github.io/portfolio/" + path).encode()
    text = "2000 Example. ACD-9.9"
    date = frame(b"TXXX", b"\x03AIO:MetadataLastModified\x00" + b"2000-01-01")
    tcop = frame(b"TCOP", b"\x03" + text.encode())
    wcop = frame(b"WCOP", url)
    base = [date, tcop, wcop]
    cases = [
        ("plain", tag(base), True, url.decode()),
        ("short padding", tag(base, b"\0\0"), True, url.decode()),
        ("URL terminator", tag([date, tcop, frame(b"WCOP", url + b"\0ACD-0.0")]), True, url.decode()),
        ("hidden URL", tag([date, tcop, frame(b"WCOP", b"https://example.invalid/\0" + url)]), True, "https://example.invalid/"),
        ("duplicate WCOP", tag(base + [wcop]), False, ""),
        ("duplicate TCOP", tag(base + [tcop]), False, ""),
        ("unknown encoding", tag([date, frame(b"TCOP", b"\x04" + text.encode()), wcop]), False, ""),
        ("bad UTF-8", tag([date, frame(b"TCOP", b"\x03" + text.encode() + b"\xff"), wcop]), False, ""),
        ("no UTF-16 BOM", tag([date, frame(b"TCOP", b"\x01" + text.encode("utf-16-le")), wcop]), False, ""),
        ("frame beyond tag", tag([date, tcop, frame(b"WCOP", url, declared=len(url) + 4)]) + b"tail", False, ""),
        ("frame beyond file", tag([date, tcop, frame(b"WCOP", url, declared=len(url) + 4)]), False, ""),
        ("tag beyond file", tag(base, b"\0", declared=sum(map(len, base)) + 100), False, ""),
        ("zero frame size", tag(base + [frame(b"TIT2", b"")]), False, ""),
        ("nonzero padding", tag(base, b"\0not padding"), False, ""),
        ("short frame header", tag(base, b"TIT2\0"), False, ""),
        ("tag flags", tag(base, flags=128), False, ""),
        ("frame flags", tag([date, tcop, frame(b"WCOP", url, flags=b"\0\x08")]), False, ""),
        ("version", tag(base, version=3), False, ""),
        ("truncated tag header", b"ID3\x04", False, ""),
    ]
    for name, encoding, encoded in (
        ("Latin1", 0, text.encode("latin1")),
        ("UTF16 LE", 1, b"\xff\xfe" + text.encode("utf-16-le")),
        ("UTF16 BE", 1, b"\xfe\xff" + text.encode("utf-16-be")),
        ("UTF16BE", 2, text.encode("utf-16-be")),
    ):
        cases.append((name, tag([date, frame(b"TCOP", bytes((encoding,)) + encoded), wcop]), True, url.decode()))
    for name, offset in (("tag size MSB", 6), ("frame size MSB", 14)):
        data = bytearray(tag(base))
        data[offset] |= 128
        cases.append((name, bytes(data), False, ""))
    failures = []
    for name, data, expected, expected_url in cases:
        try:
            fields, descriptions, count = _id3_license_fields(data)
            if not expected or fields != {"TCOP": text, "WCOP": expected_url} or count != 3 or descriptions != {"AIO:MetadataLastModified"}:
                failures.append(name)
        except ValueError:
            if expected:
                failures.append(name)
    url_cases = [(url.decode(), True), (path, True), ("https://example.invalid/" + path, False),
                 (url.decode().replace("9.9", "9.8"), False), ("\t" + url.decode(), False)]
    for value, expected in url_cases:
        if _id3_license_url_matches(value, path) != expected:
            failures.append(f"URL target {value!r}")
    return len(cases) + len(url_cases), failures


def run(ctx):
    ROOT = ctx.ROOT
    check = ctx.check

    # ── 91. binary metadata date freshness (BLOCKING) ────────────────────────────
    # (C 案 + 9 案) WebP XMP の xmp:ModifyDate と xmp:MetadataDate、MP3 ID3 の
    # AIO:MetadataLastModified、aio-manifest.json の last_metadata_update が全て
    # 同一日 (YYYY-MM-DD 一致) であることを機械強制する。binary の semantic 編集と
    # 日付フィールドの同期更新を pre-commit で構造的に保証 (C6 derived-value 例外
    # 条項の運用契約)。手動経路で binary を編集して日付を忘れた場合、本 Check が
    # fail で気づく。
    import re as _re91
    _webp91 = ROOT / "yuta-yokoi-ai-pm-orchestration-system.webp"
    _mp3_91 = ROOT / "yuta-yokoi-sakura-swing-ai-generated-portfolio-bgm.mp3"
    _man91 = ROOT / ".well-known" / "aio-manifest.json"
    _dates91 = {}
    if _webp91.exists():
        import struct as _struct91
        _wdata91 = _webp91.read_bytes()
        _xp91 = _wdata91.find(b"XMP ")
        if _xp91 >= 0:
            _xs91 = _struct91.unpack("<I", _wdata91[_xp91 + 4 : _xp91 + 8])[0]
            _xtext91 = _wdata91[_xp91 + 8 : _xp91 + 8 + _xs91].decode("utf-8", errors="ignore")
            _m_modify = _re91.search(r"<xmp:ModifyDate>(\d{4}-\d{2}-\d{2})", _xtext91)
            _m_metadata = _re91.search(r"<xmp:MetadataDate>(\d{4}-\d{2}-\d{2})", _xtext91)
            if _m_modify: _dates91["webp:ModifyDate"] = _m_modify.group(1)
            if _m_metadata: _dates91["webp:MetadataDate"] = _m_metadata.group(1)
    if _mp3_91.exists():
        _mdata91 = _mp3_91.read_bytes()
        _m_id3 = _re91.search(rb"AIO:MetadataLastModified\x00(\d{4}-\d{2}-\d{2})", _mdata91)
        if _m_id3: _dates91["mp3:AIO:MetadataLastModified"] = _m_id3.group(1).decode("ascii")
    if _man91.exists():
        try:
            _md91 = json.loads(_man91.read_text(encoding="utf-8"))
            _lmu91 = _md91.get("last_metadata_update", "")
            _m_lmu = _re91.match(r"(\d{4}-\d{2}-\d{2})", _lmu91)
            if _m_lmu: _dates91["manifest:last_metadata_update"] = _m_lmu.group(1)
        except json.JSONDecodeError:
            pass
    _unique_dates91 = set(_dates91.values())
    check(
        len(_unique_dates91) == 1 and len(_dates91) >= 4,
        f"Check 91: all {len(_dates91)} binary/manifest date fields share one date ({list(_unique_dates91)[0] if _unique_dates91 else 'none'})",
        f"Check 91: binary/manifest date drift — {_dates91}. C6 derived-value 例外条項に従い、"
        f"`update_binary_aio_organization.py` または `update_aio_digests.py` を再実行して日付を同期せよ",
    )

    # ── 92. C6 derived-value exception canon presence (BLOCKING) ─────────────────
    # (A 案 canon check) CLAUDE.md と AI2AI.md の両方の C6 説明に「derived-value
    # auto-update」「Exception」の文言が含まれることを機械強制する。canon 文言の
    # 静かな revert を防止。
    _c6_canon_files = [(ROOT / "CLAUDE.md", "CLAUDE.md"), (ROOT / "AI2AI.md", "AI2AI.md")]
    _c6_canon_missing = []
    for _p, _label in _c6_canon_files:
        if not _p.exists():
            _c6_canon_missing.append(f"{_label}: missing")
            continue
        _src = _p.read_text(encoding="utf-8")
        if "derived-value auto-update" not in _src and "derived value" not in _src.lower():
            _c6_canon_missing.append(f"{_label}: no derived-value clause")
    check(
        not _c6_canon_missing,
        "Check 92: CLAUDE.md + AI2AI.md C6 both document the derived-value auto-update exception",
        f"Check 92: C6 canon missing derived-value clause: {_c6_canon_missing} — "
        f"canon 文言が静かに revert された可能性。A 案 例外条項を再記述せよ",
    )

    # ── 93. aio-manifest.json last_metadata_update field present (BLOCKING) ──────
    # (8 案 + 10 案) aio-manifest.json に top-level `last_metadata_update` が存在する
    # ことを機械強制 (Check 91 が真値として使う central anchor)。
    _man93 = ROOT / ".well-known" / "aio-manifest.json"
    if _man93.exists():
        try:
            _md93 = json.loads(_man93.read_text(encoding="utf-8"))
            _lmu93 = _md93.get("last_metadata_update", "")
            _ok93 = bool(_lmu93 and _re91.match(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z", _lmu93))
            check(
                _ok93,
                f"Check 93: aio-manifest.json last_metadata_update = {_lmu93} (ISO-8601)",
                f"Check 93: aio-manifest.json last_metadata_update missing or malformed: {_lmu93!r}",
            )
        except json.JSONDecodeError as _e93:
            check(False, "Check 93: aio-manifest.json parses", f"Check 93: parse error: {_e93}")
    else:
        check(False, "Check 93: aio-manifest.json exists", "Check 93: aio-manifest.json missing")

    # ── 94. update_aio_digests.py / update_binary_aio_organization.py tool integrity (BLOCKING) ─
    # (B1 + B2 案) 両 tool が `_lib_io` から helper を import していることを機械強制。
    # 「日付同期を tool が責務として持つ」契約を構造的に保護。
    _tools94 = [
        (ROOT / ".github" / "scripts" / "update_aio_digests.py", "update_aio_digests.py"),
        (ROOT / ".github" / "scripts" / "update_binary_aio_organization.py", "update_binary_aio_organization.py"),
    ]
    _tool_missing94 = []
    for _p, _label in _tools94:
        if not _p.exists():
            _tool_missing94.append(f"{_label}: missing")
            continue
        _src = _p.read_text(encoding="utf-8")
        # 名前の文字列が在るかでなく、自己検査でない関数の中で両 helper を「呼んでいる」か (2026-12-02・ec91d6):
        #   #6018 が B2 tool の自己検査 (_self_test) に `from _lib_io import update_mp3_metadata_date` を足したので、本処理から
        #   MP3 の日付同期の呼び出しを外す mutation が文字列の照合では黙り、別の Check だけが拾った (MISATTR)。
        import ast as _ast94
        try:
            _tree94 = _ast94.parse(_src)
        except SyntaxError:
            _tool_missing94.append(f"{_label}: cannot parse")
            continue
        _called94 = set()
        for _fn94 in _ast94.walk(_tree94):
            if isinstance(_fn94, (_ast94.FunctionDef, _ast94.AsyncFunctionDef)) and not re.search(r"self_?test", _fn94.name):
                for _c94 in _ast94.walk(_fn94):
                    if isinstance(_c94, _ast94.Call):
                        _f94 = _c94.func
                        _called94.add(_f94.id if isinstance(_f94, _ast94.Name) else getattr(_f94, "attr", ""))
        _miss94 = [h for h in ("update_webp_xmp_dates", "update_mp3_metadata_date") if h not in _called94]
        if _miss94:
            _tool_missing94.append(f"{_label}: does not call {', '.join(_miss94)} outside its self-test")
    check(
        not _tool_missing94,
        "Check 94: B1/B2 tools (update_aio_digests / update_binary_aio_organization) both reference date sync helpers",
        f"Check 94: tools missing date-sync responsibility: {_tool_missing94}",
    )

    # ── 95. _lib_io.py date helpers (BLOCKING) ───────────────────────────────────
    # (6 案) `_lib_io.py` に `now_iso8601`, `update_webp_xmp_dates`,
    # `update_mp3_metadata_date` の 3 public helper が存在することを機械強制。
    _lib95 = ROOT / ".github" / "scripts" / "_lib_io.py"
    if _lib95.exists():
        _lsrc95 = _lib95.read_text(encoding="utf-8")
        _req95 = ["now_iso8601", "update_webp_xmp_dates", "update_mp3_metadata_date"]
        _missing95 = [fn for fn in _req95 if not _re91.search(rf"^def {fn}\b", _lsrc95, _re91.MULTILINE)]
        check(
            not _missing95,
            f"Check 95: _lib_io.py exports all 3 date helpers ({_req95})",
            f"Check 95: _lib_io.py missing date helpers: {_missing95}",
        )
    else:
        check(False, "Check 95: _lib_io.py exists", "Check 95: _lib_io.py が消失")

    # ── 442. binary metadata が「書かれている」だけでなく「読める」こと (BLOCKING) ──────
    # Check 91 は raw byte 検索で日付 field の**存在**を見るが、**その field に到達できるか**は
    # 見ていない。ID3v2.4 の frame は連結されているので、途中の frame の size 欄が実データと
    # ずれると **以降が全部読めなくなる**。実測 (2026-08-23): COMM@6540 の size が実体より
    # 3 バイト大きく、offset 8946 で walk が破綻して 5 frame が到達不能だった (その中に
    # Check 91 が強制している AIO:MetadataLastModified が含まれていた)。
    # 「書き込みが成功した」と「読み手に届く」は別 —— #929 / #930 の binary 面。
    _mp3_442 = ROOT / "yuta-yokoi-sakura-swing-ai-generated-portfolio-bgm.mp3"
    _webp_442 = ROOT / "yuta-yokoi-ai-pm-orchestration-system.webp"
    _rights442 = {}

    if _mp3_442.exists():
        _d442 = _mp3_442.read_bytes()
        _reach442, _n442, _parse442 = set(), 0, None
        try:
            _fields442, _reach442, _n442 = _id3_license_fields(_d442)
            _rights442.update({f"MP3 {_key}": _value for _key, _value in _fields442.items()})
        except ValueError as _error442:
            _parse442 = str(_error442)
        check(
            _parse442 is None,
            f"Check 442a: MP3 の ID3 frame 境界と権利 field を検証 ({_n442} frames walked)",
            f"Check 442a: MP3 の ID3 を検証できない: {_parse442}。境界・文字コード・重複を確認せよ。"
            "unsupported はこの reader の未対応形式であり、ID3 仕様違反との断定ではない",
            blocking=True,
        )
        _need442 = "AIO:MetadataLastModified"
        check(
            _need442 in _reach442,
            f"Check 442b: Check 91 が同期を要求する {_need442} が walk で到達可能",
            f"Check 442b: {_need442} への到達を確認できない。まず 442a の検証結果を確認せよ",
            blocking=True,
        )
    else:
        check(False, "", "Check 442: canonical MP3 が存在しない", blocking=True)

    # 442c — 正式な RIFF chunk と XMP property から権利表示を読む。
    # byte 検索では別 chunk の中の偽 header、XML comment、別 namespace も表示として通った。
    import _lib_webp_rights as _webp442
    if _webp_442.exists():
        _bad442 = None
        try:
            _rights442["WebP dc:rights"] = _webp442.webp_rights(_webp_442.read_bytes())
        except ValueError as _error442:
            _bad442 = str(_error442)
        _controls442 = _webp442.selftest()
        check(
            _bad442 is None and not _controls442,
            "Check 442c: WebP の RIFF 境界と正式な XMP rights を検証し、合成対照も一致",
            f"Check 442c: WebP の権利表示を検証できない: {_bad442 or _controls442}。"
            "unsupported は限定 reader の未対応形式であり、XMP 全般の仕様違反との断定ではない",
            blocking=True,
        )
    else:
        check(False, "", "Check 442c: canonical WebP が存在しない", blocking=True)

    # 442d — binary が名乗る版が LICENSE の適用する版と一致すること。Check 444 はテキストの面しか見ないので、
    #   適用する版を上げる日に `update_binary_aio_rights.py` を回し忘れても、公開バイナリだけ前の版を
    #   名乗ったまま全部緑だった (2026-11-06 の 1.4 確定の予行で発見・#2 の面の抜けと同じ形)。
    _lic442 = ROOT / "LICENSE"
    _license_text442 = _lic442.read_text(encoding="utf-8") if _lic442.exists() else ""
    _m442 = re.search(r"^SPDX-License-Identifier: (ACD-\d+\.\d+)$",
                      _license_text442, re.M)
    _full442 = re.search(r"^Full text:\s*(\S+)$", _license_text442, re.M)
    _id442 = _m442.group(1) if _m442 else "?"
    _bad442d = [f"{_k}: {sorted(set(re.findall(r'ACD-[0-9.]*[0-9]', _v))) or '版の表示が無い'}"
                for _k, _v in sorted(_rights442.items())
                if _k != "MP3 WCOP" and set(re.findall(r"ACD-[0-9.]*[0-9]", _v)) != {_id442}]
    # The precise target is this repository's licensing contract, not a rule
    # requiring every ID3 WCOP frame to point at a particular license.
    if not _full442 or not _id3_license_url_matches(_rights442.get("MP3 WCOP", ""), _full442.group(1)):
        _bad442d.append(f"MP3 WCOP の URL {_rights442.get('MP3 WCOP')!r} が LICENSE の Full text を指さない")
    check(
        bool(_m442) and len(_rights442) == 3 and not _bad442d,
        f"Check 442d: WebP dc:rights / MP3 TCOP の版と WCOP の全文 URL が LICENSE の {_id442} と一致",
        (f"Check 442d: binary の権利表示が LICENSE の適用する版 {_id442} と違う: {_bad442d or sorted(_rights442)}。"
         "`python3 .github/scripts/update_binary_aio_rights.py` のあと `update_aio_digests.py` を回せ。"
         "**XMP / ID3 を読む機械は公開層から矛盾した権利情報を受け取る** (C6)"),
        blocking=True,
    )
    _cases442, _failures442 = _id3_license_selftest()
    check(
        not _failures442,
        f"Check 442 (reader self-test): ID3 field reader の正負対照 {_cases442} 件が期待どおり",
        f"Check 442 (reader self-test): ID3 field reader の回帰: {_failures442}",
        blocking=True,
    )
