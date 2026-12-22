---
file: docs/architecture/acd-1.7-trials/TRIM-MATRIX.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-22
canonical-ref: docs/architecture/acd-1.7-trials/TRIM-MATRIX.md
---

# docs/architecture/acd-1.7-trials/TRIM-MATRIX.md

## What

ACD 1.7｜短縮案101〜205を再計測し、201を保留した読解順を示す。議題137の未採用の比較資料。

## Why

事前通知が定義の外に出る問題は語数や根拠句の一致からは判定できない。

## How

TRIM-MATRIX.md の再現用コードで、201を外した4案・10案・46案と元の数値を比較する。

## Constraints

OpenAI Codex による AI-generated の案。人・法律家が起草したものではない。採用や提出を意味しない。1.6 の固定を変更しない。

## Change impact

将来の候補を選ぶときに元の条と照合する。現行の LICENSE、凍結版、草案、GATE-PIN は変わらない。

## Audience-specific notes

実装者は同じ原文を使う別案との競合を、読み手は条件のかかる対象と例外を点検する。
