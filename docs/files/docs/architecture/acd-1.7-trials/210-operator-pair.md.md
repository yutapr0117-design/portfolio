---
file: docs/architecture/acd-1.7-trials/210-operator-pair.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-22
canonical-ref: docs/architecture/acd-1.7-trials/210-operator-pair.md
---

# docs/architecture/acd-1.7-trials/210-operator-pair.md

## What

ACD 1.7 対照案 210｜§1.4 代理先と運用者を両方とも許可の到達先にする。議題137の未採用の比較資料。

## Why

OpenAI Codex が生成した未採用の比較案で、人も法律家も起草していない。提出する本文 (どの版の ACD) の一部ではなく、1.7 は確定していない。議題 137 で形を変えずに材料として受けた。採否は 1.7 の作業場が議題 136 の物差しで決める。

計算サービスの運営会社が顧客二社のために一回だけ索引を作る。三者が同じ許可の範囲に入るか調べる。 単なる受益者も含み、代理先であることが不要になるなら戻す。

## How

`python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/210-operator-pair.md --version 1.6 --select 210`

## Constraints

OpenAI Codex による AI-generated の案。人・法律家が起草したものではない。採用や提出を意味しない。1.6 の固定を変更しない。

## Change impact

将来の候補を選ぶときに元の条と照合する。現行の LICENSE、凍結版、草案、GATE-PIN は変わらない。

## Audience-specific notes

実装者は同じ原文を使う別案との競合を、読み手は条件のかかる対象と例外を点検する。
