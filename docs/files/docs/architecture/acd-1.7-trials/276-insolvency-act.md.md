---
file: docs/architecture/acd-1.7-trials/276-insolvency-act.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-22
canonical-ref: docs/architecture/acd-1.7-trials/276-insolvency-act.md
---

# docs/architecture/acd-1.7-trials/276-insolvency-act.md

## What

ACD 1.7 対照案 276｜§7.3 倒産自体と手続担当者の行為を並べて保護する。議題137の未採用の比較資料。

## Why

OpenAI Codex が生成した未採用の比較案で、人も法律家も起草していない。提出する本文 (どの版の ACD) の一部ではなく、1.7 は確定していない。議題 137 で形を変えずに材料として受けた。採否は 1.7 の作業場が議題 136 の物差しで決める。

倒産の申立てだけの場合と管財人が行為をした場合を比べる。停止だけが例外として許されないかも点検する。 insolvency が手続外の単なる支払不能にまで広がれば戻す。

## How

`python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/276-insolvency-act.md --version 1.6 --select 276`

## Constraints

OpenAI Codex による AI-generated の案。人・法律家が起草したものではない。採用や提出を意味しない。1.6 の固定を変更しない。

## Change impact

将来の候補を選ぶときに元の条と照合する。現行の LICENSE、凍結版、草案、GATE-PIN は変わらない。

## Audience-specific notes

実装者は同じ原文を使う別案との競合を、読み手は条件のかかる対象と例外を点検する。
