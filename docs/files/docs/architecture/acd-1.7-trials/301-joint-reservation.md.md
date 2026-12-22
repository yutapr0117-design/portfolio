---
file: docs/architecture/acd-1.7-trials/301-joint-reservation.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-22
canonical-ref: docs/architecture/acd-1.7-trials/301-joint-reservation.md
---

# docs/architecture/acd-1.7-trials/301-joint-reservation.md

## What

ACD 1.7 対照案 301｜§10.4 一人の不適用表明が他の人の適用を妨げないことを独立させる。議題137の未採用の比較資料。

## Why

二人のうち片方だけが投稿時に一部を留保する。もう一人が独自に行った適用には影響させない。 represented が代理人を立てた本人に限られ自己表明が抜けるなら原文を使う。

## How

`python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/301-joint-reservation.md --version 1.6 --select 301`

## Constraints

OpenAI Codex による AI-generated の案。人・法律家が起草したものではない。採用や提出を意味しない。1.6 の固定を変更しない。

## Change impact

将来の候補を選ぶときに元の条と照合する。現行の LICENSE、凍結版、草案、GATE-PIN は変わらない。

## Audience-specific notes

実装者は同じ原文を使う別案との競合を、読み手は条件のかかる対象と例外を点検する。
