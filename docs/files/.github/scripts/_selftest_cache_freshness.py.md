---
file: .github/scripts/_selftest_cache_freshness.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: .github/scripts/verify_dossier_quotations.py / .github/scripts/checks_ci_verify.py
---

# .github/scripts/_selftest_cache_freshness.py

## What

同じ保存済み Maffulli 氏の公開発言を一時 cache へ写し、名前と合成 mtime を変えた 8 対照で引用照合 CLI の鮮度警告を確かめる。

## Why

引用に使える数字月や任意名の写しが鮮度の判定から黙って漏れ、同じリストの別名が別々の最新月を作ると、未確認の引用を調べる際に cache の状態を誤解する。

## How

`python3 .github/scripts/_selftest_cache_freshness.py`。任意の repo 引数、`--json`、`--require-pass` を持ち、Check 489 が既定の 8 対照を実行する。実 CLI の警告、一致した引用 1 件、入力 bytes と mtime の不変を確認する。

## Constraints

- 原文は `2024-09-license-review-ai-process-maffulli-no-practice-observed.txt` の保存 bytes。元の SHA256 も固定して変更を検知する。
- 名前と mtime は対照用の合成条件。新しい外部取得や全月の読了、本文に書かれた事実の正しさ、承認結果を証明しない。
- `--fetch` / `--record-entry` は呼ばず、正式な台帳や manifest を書き換えない。

## Change impact

正常な英語月・数字月の静穏と、部分月・遅れ・未評価の表示を一緒に守る。数字月や任意名の引用照合そのものを拒否する変更ではない。

## Audience-specific notes

- 監査人: 元の保存原文と一時 cache の入力 SHA を別々に確認できる。
- 実装者: 8 対照を変更するときは警告の有無だけでなく、その根拠と引用一致数も保持する。
