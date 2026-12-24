---
file: docs/architecture/acd-1.7-trials/gap-cern-trigger.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-24
canonical-ref: docs/architecture/acd-1.7-trials/README.md / LICENSES/ACD-1.6-CHANGELIST-4.md
---

# docs/architecture/acd-1.7-trials/gap-cern-trigger.md

## What

CERN-OHL-P で足りる場合を通知と特許訴訟の二軸で特定する。OpenAI Codex による未採用の比較資料。

## Why

モデルも Product に含まれると仮定したとき、出力の名称以外にどんな差が残るか。

## How

同じ重みを渡す例で、通知へのアクセスだけを変える場合と、無効確認の請求だけを変える場合を独立に比べる。

## Constraints

比較元は 1.6 草案。議題136・137の検討用。凍結版、GATE-PIN、提出対象は変更しない。法的判断、採用実績、OSI の評価は未確認。

## Change impact

CERN §§4・6 と ACD §§2.3・4 を照合。通知へのアクセスと現物同封、訴えの開始と特許自体の失効を分け、必要性の主張を撤回する条件を示す。

## Audience-specific notes

- 起草者は事実を一つ変えて結論を比較する。
- 監査人は比較の前提と、判断を保留した範囲を確かめる。
