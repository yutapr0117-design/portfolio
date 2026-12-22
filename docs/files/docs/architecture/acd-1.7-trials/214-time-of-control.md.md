---
file: docs/architecture/acd-1.7-trials/214-time-of-control.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-22
canonical-ref: docs/architecture/acd-1.7-trials/214-time-of-control.md
---

# docs/architecture/acd-1.7-trials/214-time-of-control.md

## What

ACD 1.7 対照案 214｜§1.7 支配と保有の基準時を定義の主語に近付ける。議題137の未採用の比較資料。

## Why

OpenAI Codex が生成した未採用の比較案で、人も法律家も起草していない。提出する本文 (どの版の ACD) の一部ではなく、1.7 は確定していない。議題 137 で形を変えずに材料として受けた。採否は 1.7 の作業場が議題 136 の物差しで決める。

過去にだけ支配した請求項と適用直後から共同保有した請求項を対比する。後者のみこの入口に入る。 時点の限定が所有にだけ掛かり、支配の時点が自由になるなら戻す。

## How

`python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/214-time-of-control.md --version 1.6 --select 214`

## Constraints

OpenAI Codex による AI-generated の案。人・法律家が起草したものではない。採用や提出を意味しない。1.6 の固定を変更しない。

## Change impact

将来の候補を選ぶときに元の条と照合する。現行の LICENSE、凍結版、草案、GATE-PIN は変わらない。

## Audience-specific notes

実装者は同じ原文を使う別案との競合を、読み手は条件のかかる対象と例外を点検する。
