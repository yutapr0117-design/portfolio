---
file: docs/architecture/acd-1.7-trials/233-indirect-goods.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-22
canonical-ref: docs/architecture/acd-1.7-trials/233-indirect-goods.md
---

# docs/architecture/acd-1.7-trials/233-indirect-goods.md

## What

ACD 1.7 対照案 233｜§2.5 中間業者を通じて入手した製品にも不行使を結び付ける。議題137の未採用の比較資料。

## Why

OpenAI Codex が生成した未採用の比較案で、人も法律家も起草していない。提出する本文 (どの版の ACD) の一部ではなく、1.7 は確定していない。議題 137 で形を変えずに材料として受けた。採否は 1.7 の作業場が議題 136 の物差しで決める。

製造委託先から卸を経た部品を手にした組立業者の立場を検討する。行為そのものと入手品に関する約束を区別する。 recipients で購入者や転得者が落ちるなら obtains を残す。

## How

`python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/233-indirect-goods.md --version 1.6 --select 233`

## Constraints

OpenAI Codex による AI-generated の案。人・法律家が起草したものではない。採用や提出を意味しない。1.6 の固定を変更しない。

## Change impact

将来の候補を選ぶときに元の条と照合する。現行の LICENSE、凍結版、草案、GATE-PIN は変わらない。

## Audience-specific notes

実装者は同じ原文を使う別案との競合を、読み手は条件のかかる対象と例外を点検する。
