---
file: docs/architecture/acd-1.7-trials/285-narrow-grant.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-22
canonical-ref: docs/architecture/acd-1.7-trials/285-narrow-grant.md
---

# docs/architecture/acd-1.7-trials/285-narrow-grant.md

## What

ACD 1.7 対照案 285｜§9.1 狭い許諾解釈と起草者に不利な解釈を並列に否定する。議題137の未採用の比較資料。

## Why

OpenAI Codex が生成した未採用の比較案で、人も法律家も起草していない。提出する本文 (どの版の ACD) の一部ではなく、1.7 は確定していない。議題 137 で形を変えずに材料として受けた。採否は 1.7 の作業場が議題 136 の物差しで決める。

受領者に不利な狭い許諾解釈と起草者不利の解釈を別々に提示して読む。 後半が許諾以外のあらゆる文言に広がるなら元の grant を戻す。

## How

`python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/285-narrow-grant.md --version 1.6 --select 285`

## Constraints

OpenAI Codex による AI-generated の案。人・法律家が起草したものではない。採用や提出を意味しない。1.6 の固定を変更しない。

## Change impact

将来の候補を選ぶときに元の条と照合する。現行の LICENSE、凍結版、草案、GATE-PIN は変わらない。

## Audience-specific notes

実装者は同じ原文を使う別案との競合を、読み手は条件のかかる対象と例外を点検する。
