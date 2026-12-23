---
file: docs/architecture/acd-1.7-trials/check_reword.py
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-23
canonical-ref: docs/architecture/acd-1.7-trials/README.md / LICENSES/ACD-1.6-CHANGELIST-4.md (議題 137)
---

# docs/architecture/acd-1.7-trials/check_reword.py

## What

V000 は試案ごとの言換えの範囲を固定し、対照を再生する検査。

## Why

OpenAI Codex が生成した未採用の比較案で、人も法律家も起草していない。提出する本文 (どの版の ACD) の一部ではなく、1.7 は確定していない。引用が変わった案を原文用の照合だけで退けず、案の文言でも反例を検出できるかを調べる。

## How

`python3 -I docs/architecture/acd-1.7-trials/check_reword.py --self-test` で検証する。

## Constraints

提出する本文の一部ではない。凍結した版・1.6 草案・GATE-PIN の対象には触れない。fault は意図的な負例であり、採用しない。

## Change impact

草案か試案の変更時に正例と負例の両方を検証し直す。照合の成功は法的効果を保証しない。

## Audience-specific notes

- 実装者は議題 136 の選定基準と照合する。
- 外部審査への提出文には転用しない。
