---
file: .github/scripts/update_binary_aio_organization.py
audience: ai, human (新卒), 監査人, 採用担当, 学術研究者, 第三者全般
last-updated: 2026-12-01
canonical-ref: WebP XMP / MP3 ID3 / Check 81/82/91
---

# .github/scripts/update_binary_aio_organization.py

## What

WebP XMP / MP3 ID3v2.4 に Organization (株式会社日本経営 等) 情報を注入する one-shot tool。RIFF chunk 構造を保持しつつ XMP namespace に `aio:OrganizationName` / `URL` / `Role` / `StartDate` を追加。MP3 には TXXX `AIO:Organization*` を追加。

B2 案 (binary 編集 tool に日付更新責務) として、Organization 注入後に `_lib_io` 経由で xmp:ModifyDate / xmp:MetadataDate / MP3 TXXX `AIO:MetadataLastModified` も同期更新。

## Why

binary は手動編集が事実上不可能 (バイナリエディタを使うとしても XMP/ID3 仕様の synchsafe encoding 等を間違えやすい)。Python で安全に編集する tool を提供。冪等 (既存 field が同じなら no-op)。

MP3 の末尾 NUL を一律に padding とすると、WCOP の URL 終端や PRIV の有効データまで削り、新 frame が古い payload を上書きする。共通の `id3v24_frames()` で宣言長を歩き、frame 全体を保った後ろへ追加する。Organization の有無も実 TXXX 記述子で判定する。

## How (usage)

```
人間 (one-shot)
  └─ python3 .github/scripts/update_binary_aio_organization.py
       └─ WebP XMP に Organization 4 field 追加
       └─ MP3 ID3 に TXXX AIO:Organization* 4 frame 追加
       └─ _lib_io 経由で日付 4 軸同期 (xmp:ModifyDate / MetadataDate / MP3 / manifest)
       └─ 次に `update_aio_digests.py` で sha256 連鎖更新
```

`python3 .github/scripts/update_binary_aio_organization.py --self-test` は Check489 から実行する。実 CLI の 8 合成条件（2 writer × NUL/複数 NUL/余白なし/通常）を含む 29 対照。公開 WebP と MP3 の音声 tail は一時ディレクトリへコピーして使い、公開ファイルは変更しない。生成結果は別の frame walk と byte 比較で確認する。

## Constraints

- **Check 10**: Python 構文 valid
- **ID3 書込範囲**: 共通 helper が先頭 ID3v2.4.0 のゼロ flags の形式を検査する。未対応形式・壊れた境界は MP3 を書く前に停止し、全 ID3 形式への対応を主張しない。AIO の更新対象は生成した Latin-1/UTF-8 記述子。padding に収まれば tag size を保ち、不足時だけ拡張する。
- **Check 94**: `_lib_io` 日付 helper を import
- **C6 範疇**: 実行は binary の semantic 編集を伴う増分でのみ。`aio-guardian` を通し、日付・digest を同じ commit で同期する（Check 91・承認ゲートではない）

## Change impact

- Organization 値変更 → llms.txt / llms-full.txt / aio-manifest.json / index.html JSON-LD 等の対応箇所同期
- ロジック変更 → WebP RIFF / MP3 ID3v2.4 仕様準拠を維持

## Audience-specific notes

### For AI agents
- 役割タグ: `binary-editor`, `b2-tool`, `c6-orchestrator-only`

### For human engineers (新卒レベル)
- 普段は触らない — Organization 情報の bulk 注入用 one-shot tool
- 実行後は必ず `update_aio_digests.py` で digest 連鎖を更新

### For third parties
- binary metadata の semantic 編集を Python で安全に実装する例
