---
file: docs/architecture/acd-1.7-trials/307-possible-issue.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-22
canonical-ref: docs/architecture/acd-1.7-trials/307-possible-issue.md
---

# docs/architecture/acd-1.7-trials/307-possible-issue.md

## What

ACD 1.7 対照案 307｜§7.5 出願から生じ得る請求項に仮定形を残し、移転の三行為を照合する。議題137の未採用の比較資料。

## Why

OpenAI Codex が生成した未採用の比較案で、人も法律家も起草していない。提出する本文 (どの版の ACD) の一部ではなく、1.7 は確定していない。議題 137 で形を変えずに材料として受けた。採否は 1.7 の作業場が議題 136 の物差しで決める。

保有中の出願について、譲渡・独占許諾・担保設定を一つずつ仮定する。将来の請求項が該当し得る時点で、末尾の only subject to this Dedication が三行為すべてに及ぶかを別々に読む。 may issue がある法域で特許の付与と別の手続に限定されるなら granted を残す。O47 の引用が一致してもこの読解は省けない。

## How

`python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/307-possible-issue.md --version 1.6 --select 307`

## Constraints

OpenAI Codex による AI-generated の案。人・法律家が起草したものではない。採用や提出を意味しない。1.6 の固定を変更しない。

## Change impact

将来の候補を選ぶときに元の条と照合する。現行の LICENSE、凍結版、草案、GATE-PIN は変わらない。

## Audience-specific notes

実装者は同じ原文を使う別案との競合を、読み手は条件のかかる対象と例外を点検する。
