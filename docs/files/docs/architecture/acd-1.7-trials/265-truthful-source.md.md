---
file: docs/architecture/acd-1.7-trials/265-truthful-source.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-22
canonical-ref: docs/architecture/acd-1.7-trials/265-truthful-source.md
---

# docs/architecture/acd-1.7-trials/265-truthful-source.md

## What

ACD 1.7 対照案 265｜§6.2 由来と作成者の真実の説明を商標の許諾から分ける。議題137の未採用の比較資料。

## Why

OpenAI Codex が生成した未採用の比較案で、人も法律家も起草していない。提出する本文 (どの版の ACD) の一部ではなく、1.7 は確定していない。議題 137 で形を変えずに材料として受けた。採否は 1.7 の作業場が議題 136 の物差しで決める。

配布者の所在地と元の製作者が違う配布物で、由来の説明と作者の同定を区別する。 provenance が出所の説明を超えて全履歴の開示まで求めるなら戻す。

## How

`python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/265-truthful-source.md --version 1.6 --select 265`

## Constraints

OpenAI Codex による AI-generated の案。人・法律家が起草したものではない。採用や提出を意味しない。1.6 の固定を変更しない。

## Change impact

将来の候補を選ぶときに元の条と照合する。現行の LICENSE、凍結版、草案、GATE-PIN は変わらない。

## Audience-specific notes

実装者は同じ原文を使う別案との競合を、読み手は条件のかかる対象と例外を点検する。
