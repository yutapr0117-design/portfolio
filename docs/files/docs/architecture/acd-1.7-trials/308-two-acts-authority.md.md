---
file: docs/architecture/acd-1.7-trials/308-two-acts-authority.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-22
canonical-ref: docs/architecture/acd-1.7-trials/308-two-acts-authority.md
---

# docs/architecture/acd-1.7-trials/308-two-acts-authority.md

## What

ACD 1.7 対照案 308｜§10.4 適用と献呈者資格を止める意思表示に代理人の肩書を要求しない。議題137の未採用の比較資料。

## Why

OpenAI Codex が生成した未採用の比較案で、人も法律家も起草していない。提出する本文 (どの版の ACD) の一部ではなく、1.7 は確定していない。議題 137 で形を変えずに材料として受けた。採否は 1.7 の作業場が議題 136 の物差しで決める。

甲が会社乙の権限で一部留保を表明したとき、肩書がない甲でも乙について二つの効果が止まり、共同投稿者丙には影響しないか確認する。その後、乙自身による §10.2 の通知を独立に評価する。 that person の指示先が表明者に移る場合、または anyone authorised by that person が表明する権限のない人まで含むなら取り下げる。

## How

`python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/308-two-acts-authority.md --version 1.6 --select 308`

## Constraints

OpenAI Codex による AI-generated の案。人・法律家が起草したものではない。採用や提出を意味しない。1.6 の固定を変更しない。

## Change impact

将来の候補を選ぶときに元の条と照合する。現行の LICENSE、凍結版、草案、GATE-PIN は変わらない。

## Audience-specific notes

実装者は同じ原文を使う別案との競合を、読み手は条件のかかる対象と例外を点検する。
