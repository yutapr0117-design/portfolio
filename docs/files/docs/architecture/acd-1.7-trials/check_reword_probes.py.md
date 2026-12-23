---
file: docs/architecture/acd-1.7-trials/check_reword_probes.py
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-23
canonical-ref: docs/architecture/acd-1.7-trials/README.md / LICENSES/ACD-1.6-CHANGELIST-4.md (議題 137)
---

# docs/architecture/acd-1.7-trials/check_reword_probes.py

## What

check_reword.py が反例を見落とす二重変更を数え、短い句で再検出する。原文・単独案と誤警報の有無を照合する。

## Why

OpenAI Codex が生成した未採用の比較案で、人も法律家も起草していない。提出する本文 (どの版の ACD) の一部ではなく、1.7 は確定していない。案の別の位置を編集したときも、限定や参照先の誤りを局所的に検出できるかを調べる。

## How

`python3 -I docs/architecture/acd-1.7-trials/check_reword_probes.py` で全件。--against に別の草案を渡すと条ごとに fault、local-match、review を表示する。fault があると終了値は1。local-match は周辺の語句を保証しない。

## Constraints

提出する本文の一部ではない。凍結した版・1.6 草案・GATE-PIN の対象には触れない。reject と also の挿入は診断専用。検出できない改変がある。短い句の一致だけで条全体を評価しない。

## Change impact

草案か試案の変更時に正例と負例の両方を検証し直す。照合の成功は法的効果を保証しない。

## Audience-specific notes

- 実装者は議題 136 の選定基準と照合する。
- 外部審査への提出文には転用しない。
