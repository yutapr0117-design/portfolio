---
file: .github/scripts/update_binary_aio_rights.py
audience: ai, human (新卒), 監査人, 採用担当, 学術研究者, 第三者全般
last-updated: 2026-12-01
canonical-ref: .github/scripts/update_binary_aio_organization.py / .github/scripts/_lib_io.py / LICENSES/ACD-1.0.txt / AI2AI.md
---

# .github/scripts/update_binary_aio_rights.py

## What

one-shot tool。binary AIO 層（WebP XMP / MP3 ID3v2.4）の権利情報を LICENSE の適用版へ揃える:

1. **WebP `dc:rights`** の権利表示を適用版へ（既存の段階的な移行と RIFF chunk の再計算）
2. **MP3 `TCOP` / `WCOP`** を各 1 本に揃える（既存 frame は更新、欠落は padding 内で追加）
3. **MP3 の malformed frame の修復**を権利 frame の組み直し前に実施（size 欄 4 bytes の in-place 是正）

実行後は `update_aio_digests.py` で digest を再生成する（tool の出力が案内する）。

## Why

**(1)(2) 権利表示の面ごとの食い違い**: 2026-08-23 に LICENSE を ACD-1.0（権利留保ゼロ）へ
移行したが、binary 内の権利表示は `All rights reserved` のままだった。XMP / ID3 を読む機械は
**公開層から矛盾した権利情報を受け取る**。C6 が守るのは「面ごとに食い違わせない」ことなので
是正対象。

**(3) が本 tool の最も重い部分**: `COMM` frame（offset 6540）の size 欄が実データより
**3 バイト大きく**（宣言 2396 / 実体 2393）、ID3v2.4 の frame は連結されているため
**以降の walk が破綻していた**。実測: 厳密な reader は offset 8946 で不正な frame id
`b'X\x00\x00\x00'` を読んで停止し、**それ以降の 5 frame が一切読めなかった**:

    TXXX:AIO:Organization
    TXXX:AIO:OrganizationURL
    TXXX:AIO:OrganizationRole
    TXXX:AIO:OrganizationStartDate
    TXXX:AIO:MetadataLastModified   ← Check 91 が存在と同期を BLOCKING 強制している当の field

つまり **PR #49 の「Organization 情報を cross-surface に反映」は MP3 面では一度も標準リーダーに
届いていなかった**。さらに Check 91 は「必ず存在せよ」と機械強制しているのに、その field は
誰にも読めない位置にあった —— #929（WebMCP の幻セレクタ）/ #930（route 追従 JSON-LD）と同じ
**「宣言はあるが実態が伴わない」class の binary 面**。修復で **読める frame が 33 → 38** になった。

## How (usage)

```
python3 .github/scripts/update_binary_aio_rights.py --self-test
python3 .github/scripts/update_binary_aio_rights.py
python3 .github/scripts/update_aio_digests.py
```

冪等。既に適用済みなら各ステップが skip する。**到達点の版は LICENSE の `SPDX-License-Identifier` から導出する**（2026-11-06）ので、適用する版を上げる日はこの tool を書き直さず、LICENSE を更新してから回す。回し忘れは Check 442d が RED にする。

## Constraints

- 現在は COMM の修復後に実 frame 境界で tag を組み直す。初回移行の 52-byte 固定置換を先に走らせる必要はない。`main()` はその旧呼出を外し、旧 TCOP 値も欠落も現行 writer が扱う。
- `update_mp3_rights_v2()` は両 field が各 1 本で要求値に一致する場合だけ skip する。重複は勝手に選ばず、容量不足も含め、この関数の書込前に止める。先頭 ID3v2.4.0 / tag・frame flags ゼロの対応範囲は `_lib_io.id3v24_frames()` と共通で、未対応形式を無効な ID3 全般と断定しない。
- 権利更新は既存 padding だけを使い、tag 総長・file 長・音声の offset を変えない。非対象 frame は byte 単位で保つが、tag 内の各 frame の offset が不変とは限らない。空/NUL 入りの更新値は単一の権利文字列・URLとして受け取らない。
- TCOP と WCOP の両方を要求するのは本リポジトリの公開契約。ID3 が全タグへ両 field を必須とする、という主張ではない。形式と同種 frame の一意性は [ID3v2.4 frames §§4.2・4.3](https://id3.org/id3v2.4.0-frames)、padding は [structure §3.3](https://id3.org/id3v2.4.0-structure) に基づく。
- 日付フィールドは C6 の A1 派生値例外に従い `_lib_io` の helper で同期する（Check 91）。共通構造 reader と日付 writer は #6018 の同内容再利用で、その既済の改善を本件の新規根には数えない。日付追加時の tag 容量規則は同 helper に従う。
- `main()` 全体を transaction にはしていない。後段が失敗すると、前段の COMM 修復や WebP 編集が残り得る。
- Check 489 が `--self-test` を実行する。36 対照を実装: 両 field の欠落・旧値・既存一致、重複・容量不足時の write 呼出ゼロ、非対象 frame / 音声の保全、9 種の実 CLI fixture を各 2 回、COMM / 旧 TCOP / WebP の既存移行と別適用版、公開 MP3 の一時コピーを含む。検証は一時ファイルだけを書き、公開 binary は変更しない。
- root `LICENSE` の適用版は `_lib_applied_license.applied_acd_match()` から読む。一意な `SPDX-License-Identifier: LicenseRef-ACD-N.M` 行だけを受け入れ、本文・path・凍結 pin との照合には `ACD-N.M` を使う。凍結した歴史本文の識別表記は読み替えない。

- **frame を parse して tag を組み直してはならない。** この file には malformed frame があり、
  組み直すとデータを落とすか、さらに破損させる。本 tool の MP3 側 2 編集はいずれも
  **byte 長を変えない in-place 編集**で、file size もすべての frame の offset も変わらない。
- **TCOP の新文言は必ず 52 bytes**。長さが変わる場合、tool は書き込まずに中断する。
- 日付フィールドは C6 の A1 派生値例外に従い `_lib_io` の helper で同期する（Check 91）。

## Change impact

- **malformed frame を「種別」で探してはならない。** この file には `COMM` が 5 個あり、
  malformed なのは最後の 1 つだけ。初版は `data.find(b"COMM")` で先頭の COMM を掴み、
  **修復を行わずに「既に一致」と報告した**（成功したふりをした）。現行版は **walk が実際に
  破綻する位置**から犯人を特定し、修復後に「読める frame が増えたこと」を検証してから書き込む。
- 権利文言が長くなる場合、MP3 の権利 writer は padding で収まるか確認する。52-byte 固定という説明は初回移行の履歴であり、現行処理の制約ではない。

## Audience-specific notes

### For AI agents
- 役割タグ: `one-shot-tool`, `binary-metadata`, `id3v2.4`, `webp-xmp`, `c6-derived-values`
- 教訓: **「書き込んだ」と「読める」は別**。binary metadata は書き込みが成功しても、
  前方の frame が壊れていれば読み手には存在しないのと同じ。

### For human engineers (新卒レベル)
- ID3v2.4 の frame size は **synchsafe（7 bit/byte）**。普通の 32bit 整数と読み違えると
  全く違う値になる。そして frame は連結されているので、**1 つでもサイズが狂うと以降が全滅する**。

### For third parties
- 公開バイナリのメタデータが「宣言と実態」で乖離していた実例と、その検出・修復の記録。
