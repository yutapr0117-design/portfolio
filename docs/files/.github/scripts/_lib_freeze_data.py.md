---
file: .github/scripts/_lib_freeze_data.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: .github/scripts/identify_reviewed_text.py (受領本文の版特定) / LICENSES/FROZEN.md
---

# .github/scripts/_lib_freeze_data.py

## What

`freeze_rows` は完了した一意の `FREEZE-DATA` 表から SHA-256 と対象 path の組を返す。
受領本文の版特定から再利用する reader。Check 453 / 453d への接続は既存 PR #5661 の提案であり、
この変更ではその Check の現在の実装を替えない。

## Why

文書全体から hash 行を拾うと、表から外れた pin も凍結対象に数え、同じ表が2つ在っても合格する。
提出前の CI で凍結表の破損を検出し、審査者に示す固定対象を一意にする。

## How

開始マーカーと完了した表を各1件要求する。表のすべての行を検証し、SHA-256・版の成果物の
path が不正、path が重複、表が空の場合は `ValueError`。表外の hash 行は証拠に加算しない。
実在・必要な候補集合・ファイルの byte との照合は呼出側が担当する。
`identify_reviewed_text.py` は全宣言済み pin の raw SHA-256 と本文ファイル集合を照合してから、受領物を照らす。

## Constraints

- 読み取り専用。凍結本文、sha256、草案、正式なゲートの資料を変更しない。
- 新しい版の本文・記述子・SPDX XML の正当な追記は許す。版や件数を固定しない。
- `freeze_record_selftest_errors` の13条件も #5661 の reader 本体と同じ形で保持する。Check 453 からの実行は #5661 の提案。
  この変更で配線する Check 489 は、版特定CLIの52条件を通じて表の正常・不正・重複・欠落も対照する。

## Change impact

再利用先の `identify_reviewed_text.py` と、その Check 489 の実CLI自己対照に接続する。
Check 453 / 453d の切替えは #5661 の側で扱う。reader 本体はその公開 head と byte 同一で、mirror だけは現在の接続状態を補正した。

## Audience-specific notes

- **改修者**: 表から取り出すことと、取り出した hash の一致を別々に確認する。
- **監査人**: reader の成功は表の形の検証であり、ライセンスの法的な正しさの承認ではない。
