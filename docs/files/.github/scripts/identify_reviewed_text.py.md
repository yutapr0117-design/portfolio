---
file: .github/scripts/identify_reviewed_text.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-31
canonical-ref: LICENSES/REVISION-PROTOCOL.md (ゲート1b) / LICENSES/FROZEN.md / .github/scripts/_lib_freeze_data.py
---

# .github/scripts/identify_reviewed_text.py

## What

受領したレビュー対象の現物を、凍結済みの全版の全文またはヘッダ区切り線より下の byte 列へ逆引きする読み取り専用の道具。版を入力で指定せず、ファイル名・申告版・現在の提出版から推定しない。

## Why

REVISION-PROTOCOL ゲート1bには、読まれた現物を確かめるより先に現行草案へ15点を分類した記録がある。手動の shasum 照合は可能だが、候補の選び方と全文／添付本文の範囲をその都度決める。固定対象全体の健全性と、どの範囲が一致したかを一つの診断で確かめる。

## How (usage)

~~~bash
python3 .github/scripts/identify_reviewed_text.py --file /path/to/received.txt
python3 .github/scripts/identify_reviewed_text.py --file /path/to/received.txt --json
python3 .github/scripts/identify_reviewed_text.py --check
~~~

`--root` は照合する checkout を指定する。`--check` は候補集合だけを検証・表示する。FREEZE-DATA の全行について raw SHA-256 を確かめ、版の本文ファイル集合と表の本文集合が等しいことも要求する。本文・記述子・XML のどれかが欠けたり変わった場合、一致を報告しない。

候補は全文と、一意の80ハイフン区切り線の直後から EOF まで。区切り線のない1.0は全文だけ。切断・改行変換・Unicode正規化・空白圧縮・近似一致をしない。結果は公開元の path、版、範囲の先頭行と EOF、照合した範囲と全文の SHA-256 を示す。

## Constraints

- 凍結版に付随する記述子・SPDX XML があれば台帳への記録を求める。1.1〜1.3 のように XML が存在しない版にも対応する。台帳の付随物に対応する本文がなければ停止する。版の全ファイルと全記録が同時に消えた場合は、この照合だけでは検出できない。
- 終了0は一意の byte 一致、終了1は一致なし／複数一致、終了2は入力または候補集合の検証不能。`--check` の終了0は候補集合の検証だけで、受領物を照らした意味ではない。
- `ACD-1.5-DRAFT.txt` などの草案は候補外。GATE-PIN の空白をつぶした本文指紋を、全文の raw pin として扱わない。該当なしでも、未知版・草案・変換・部分引用のどれかを推定しない。現物の版と完全な範囲を別途確かめてから分類する。
- 入力本文・入力の実パスを出さず、不一致入力の hash も出さない。読み取り上限は2 MiB。受領現物、凍結本文、台帳、正式な読了や門の印を変更しない。成功は人間が読んだこと、配信、法的効果、提出可能性の証明ではない。
- `freeze_rows` の reader 本体は既存PR #5661 の公開 head c0e50152fadfcf489188758a07f6166c38ecd192 と byte 同一で再利用する。mirror は現在の接続状態を補正した。#5661 が提案する Check453/453d の切替えは、この変更には含めない。共通readerの再利用を独立した改善件数には数えない。

## Change impact

Check489 が `_selftest_reviewed_identity.py` を実行する。合成43条件と公開資料12条件で、版・範囲・複数候補・入力や原本の byte 不変を実CLIへ当てる。既存の添付生成は現在の提出版を順方向に作る作業、EML照合は送る添付を検査する作業で、この道具の受領現物の逆引きとは入口が異なる。

## Audience-specific notes

- **監査人**: `--json` は候補の版集合、検査したpinと形の数、状態を返す。草案を見ないことを常に明記する。
- **実装者**: pin表の構文は共有reader、実ファイルとhash・候補の範囲はこの道具が担当する。照合中の入力変化も検出して再実行を求める。
