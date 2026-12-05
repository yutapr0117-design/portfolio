---
file: .github/scripts/measure_trial.py
audience: ai, human, auditors
last-updated: 2026-12-05
canonical-ref: .github/scripts/measure_clause_overlap.py (語数・重複・guard) / .github/scripts/scan_draft_integrity.py (候補の欄の判定)
---

# .github/scripts/measure_trial.py

## What

試作の置き換え（JSON の一覧）を草案に当て、測りを 1 つの報告にまとめる: 語数の差（条の本文の split）・重複・そろえ残し・全称の句・許可の声・guard の消え・468u の目印の消え（前からある句だけ）・scan_draft_integrity --compare の候補の欄の判定。

## Why

本文の試作の測り（議題 85〜91）を機械層が毎回手で組み、大文字の条（8.2）や読点つきの形の取りこぼし、大文字小文字を区別しない file 名の上書き（B.txt が b.txt を消した）を踏んだ。同じ手順を道具にし、本文も自分で回せるようにする。

## How (usage)

- 入力: `[{"old": "…", "new": "…", "clause": "7.2", "nocase": true, "count": 1}, …]`（clause・nocase・count は任意）
- `python3 .github/scripts/measure_trial.py --edits trial.json [--draft X] [--out AFTER]`
- `python3 .github/scripts/measure_trial.py --self-test` —— 4 対照（Check 489 の表）

## Constraints

- old は空白を均して当てる。当たる回数が count と違えば STOP（取りこぼしと当てすぎを止める）。
- 測りは読む候補で、採否は合議が決める。

## Change impact

measure_clause_overlap / scan_draft_integrity の出力の行の形を変えたら、report() の拾う行を合わせる。

## Audience-specific notes

- 本文: 試作の節の「測定」の欄に、この報告の行をそのまま写せる。
