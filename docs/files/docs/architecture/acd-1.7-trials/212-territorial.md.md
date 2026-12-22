---
file: docs/architecture/acd-1.7-trials/212-territorial.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-22
canonical-ref: docs/architecture/acd-1.7-trials/212-territorial.md
---

# docs/architecture/acd-1.7-trials/212-territorial.md

## What

ACD 1.7 対照案 212｜§1.6 現在の保有と後発取得を全世界の範囲にそろえる。議題137の未採用の比較資料。

## Why

OpenAI Codex が生成した未採用の比較案で、人も法律家も起草していない。提出する本文 (どの版の ACD) の一部ではなく、1.7 は確定していない。議題 137 で形を変えずに材料として受けた。採否は 1.7 の作業場が議題 136 の物差しで決める。

配布後、献呈者が配布地の外で初めて放送の権利を取得した場合にも定義の対象として評価できるかを確認する。 now の基準時が読者ごとに動くなら原文を使う。

## How

`python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/212-territorial.md --version 1.6 --select 212`

## Constraints

OpenAI Codex による AI-generated の案。人・法律家が起草したものではない。採用や提出を意味しない。1.6 の固定を変更しない。

## Change impact

将来の候補を選ぶときに元の条と照合する。現行の LICENSE、凍結版、草案、GATE-PIN は変わらない。

## Audience-specific notes

実装者は同じ原文を使う別案との競合を、読み手は条件のかかる対象と例外を点検する。
