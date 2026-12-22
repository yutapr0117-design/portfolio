---
file: docs/architecture/acd-1.7-trials/226-theory.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-22
canonical-ref: docs/architecture/acd-1.7-trials/226-theory.md
---

# docs/architecture/acd-1.7-trials/226-theory.md

## What

ACD 1.7 対照案 226｜§2.3 侵害主体の判断と侵害理論の範囲を分ける。議題137の未採用の比較資料。

## Why

OpenAI Codex が生成した未採用の比較案で、人も法律家も起草していない。提出する本文 (どの版の ACD) の一部ではなく、1.7 は確定していない。議題 137 で形を変えずに材料として受けた。採否は 1.7 の作業場が議題 136 の物差しで決める。

委託製造を始める前に、想定した行為がどの理論で侵害になるかを確認する。現実に行為を完了していなくても判断できること。 however characterised が行為の呼び方のみを示し、侵害理論を限定するなら元の表現を残す。

## How

`python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/226-theory.md --version 1.6 --select 226`

## Constraints

OpenAI Codex による AI-generated の案。人・法律家が起草したものではない。採用や提出を意味しない。1.6 の固定を変更しない。

## Change impact

将来の候補を選ぶときに元の条と照合する。現行の LICENSE、凍結版、草案、GATE-PIN は変わらない。

## Audience-specific notes

実装者は同じ原文を使う別案との競合を、読み手は条件のかかる対象と例外を点検する。
