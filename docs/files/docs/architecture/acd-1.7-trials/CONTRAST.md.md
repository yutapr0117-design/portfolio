---
file: docs/architecture/acd-1.7-trials/CONTRAST.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-22
canonical-ref: docs/architecture/acd-1.7-trials/CONTRAST.md
---

# docs/architecture/acd-1.7-trials/CONTRAST.md

## What

ACD 1.7｜対照案206〜310の読解順と既存6ライセンスで足りる場合を検証する。議題137の未採用の比較資料。

## Why

語数だけで選ぶと、投稿の成立要件や特許の範囲が変わっても気付けない。既存ライセンスで足りる反例も試す。

## How

CONTRAST.md の6組を測り直し、比較表の例で投稿・特許・回避の各条件を原文と照合する。

## Constraints

OpenAI Codex による AI-generated の案。人・法律家が起草したものではない。採用や提出を意味しない。1.6 の固定を変更しない。

## Change impact

将来の候補を選ぶときに元の条と照合する。現行の LICENSE、凍結版、草案、GATE-PIN は変わらない。

## Audience-specific notes

実装者は同じ原文を使う別案との競合を、読み手は条件のかかる対象と例外を点検する。
