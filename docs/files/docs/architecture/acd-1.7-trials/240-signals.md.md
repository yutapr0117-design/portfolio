---
file: docs/architecture/acd-1.7-trials/240-signals.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-22
canonical-ref: docs/architecture/acd-1.7-trials/240-signals.md
---

# docs/architecture/acd-1.7-trials/240-signals.md

## What

ACD 1.7 対照案 240｜§3.1 第三者が後置したヘッダを作品の留保と混同しない。議題137の未採用の比較資料。

## Why

OpenAI Codex が生成した未採用の比較案で、人も法律家も起草していない。提出する本文 (どの版の ACD) の一部ではなく、1.7 は確定していない。議題 137 で形を変えずに材料として受けた。採否は 1.7 の作業場が議題 136 の物差しで決める。

配信業者が全ページに機械採掘を拒む信号を付けた。献呈者の信号と受託者の信号を別々に検討する。 origin がネットワーク上の由来だけを意味して設置者の違いを落とすなら見送る。

## How

`python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/240-signals.md --version 1.6 --select 240`

## Constraints

OpenAI Codex による AI-generated の案。人・法律家が起草したものではない。採用や提出を意味しない。1.6 の固定を変更しない。

## Change impact

将来の候補を選ぶときに元の条と照合する。現行の LICENSE、凍結版、草案、GATE-PIN は変わらない。

## Audience-specific notes

実装者は同じ原文を使う別案との競合を、読み手は条件のかかる対象と例外を点検する。
