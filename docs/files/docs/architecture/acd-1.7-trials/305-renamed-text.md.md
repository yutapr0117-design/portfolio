---
file: docs/architecture/acd-1.7-trials/305-renamed-text.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-22
canonical-ref: docs/architecture/acd-1.7-trials/305-renamed-text.md
---

# docs/architecture/acd-1.7-trials/305-renamed-text.md

## What

ACD 1.7 対照案 305｜§10.5 文書の変更版で名称と識別子に別々の留保を掛ける。議題137の未採用の比較資料。

## Why

変更文書の名称だけが元の名称を含む場合と、識別子だけに小文字の接頭辞と数字が入る場合の両方を読む。 both が両方に抵触するときだけ禁止するように読めたら元の either を残す。

## How

`python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/305-renamed-text.md --version 1.6 --select 305`

## Constraints

OpenAI Codex による AI-generated の案。人・法律家が起草したものではない。採用や提出を意味しない。1.6 の固定を変更しない。

## Change impact

将来の候補を選ぶときに元の条と照合する。現行の LICENSE、凍結版、草案、GATE-PIN は変わらない。

## Audience-specific notes

実装者は同じ原文を使う別案との競合を、読み手は条件のかかる対象と例外を点検する。
