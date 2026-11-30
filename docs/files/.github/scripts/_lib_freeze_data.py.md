---
file: .github/scripts/_lib_freeze_data.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: .github/scripts/checks_license_surfaces.py (Check 453 / 453d) / LICENSES/FROZEN.md
---

# .github/scripts/_lib_freeze_data.py

## What

`freeze_rows` は完了した一意の `FREEZE-DATA` 表から SHA-256 と対象 path の組を返す。
CI の凍結照合と、入口に述べる pin 件数が同じ表を使うための reader。

## Why

文書全体から hash 行を拾うと、表から外れた pin も凍結対象に数え、同じ表が2つ在っても合格する。
提出前の CI で凍結表の破損を検出し、審査者に示す固定対象を一意にする。

## How

開始マーカーと完了した表を各1件要求する。表のすべての行を検証し、SHA-256・版の成果物の
path が不正、path が重複、表が空の場合は `ValueError`。表外の hash 行は証拠に加算しない。
実在・期待する対象の下限・ファイルの byte との照合は Check 453 の既存処理が担当する。

## Constraints

- 読み取り専用。凍結本文、sha256、草案、正式なゲートの資料を変更しない。
- 新しい版の本文・記述子・SPDX XML の正当な追記は許す。版や件数を固定しない。
- `freeze_record_selftest_errors` は13条件を対照し、既存 Check 453 が毎回実行する。

## Change impact

Check 453 と453dの読取り元を表に限定する。提出日・確定の道具の処理には依存しない。

## Audience-specific notes

- **改修者**: 表から取り出すことと、取り出した hash の一致を別々に確認する。
- **監査人**: reader の成功は表の形の検証であり、ライセンスの法的な正しさの承認ではない。
