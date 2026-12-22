---
file: docs/architecture/acd-1.7-trials/211-author-performer.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-22
canonical-ref: docs/architecture/acd-1.7-trials/211-author-performer.md
---

# docs/architecture/acd-1.7-trials/211-author-performer.md

## What

ACD 1.7 対照案 211｜§1.5 実演家の初回公表と将来の権利を同じ定義に残す。議題137の未採用の比較資料。

## Why

OpenAI Codex が生成した未採用の比較案で、人も法律家も起草していない。提出する本文 (どの版の ACD) の一部ではなく、1.7 は確定していない。議題 137 で形を変えずに材料として受けた。採否は 1.7 の作業場が議題 136 の物差しで決める。

音源の実演家が初回公開後に別の人格的権利を得る場合を想定する。列挙外の権利も時間にかかわらず検討できること。 personal rights が一般の私生活上の権利まで一律に取り込む読みなら棚上げする。

## How

`python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/211-author-performer.md --version 1.6 --select 211`

## Constraints

OpenAI Codex による AI-generated の案。人・法律家が起草したものではない。採用や提出を意味しない。1.6 の固定を変更しない。

## Change impact

将来の候補を選ぶときに元の条と照合する。現行の LICENSE、凍結版、草案、GATE-PIN は変わらない。

## Audience-specific notes

実装者は同じ原文を使う別案との競合を、読み手は条件のかかる対象と例外を点検する。
