---
file: docs/architecture/acd-1.7-trials/267-unchanged-notice.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-22
canonical-ref: docs/architecture/acd-1.7-trials/267-unchanged-notice.md
---

# docs/architecture/acd-1.7-trials/267-unchanged-notice.md

## What

ACD 1.7 対照案 267｜§6.3 既存の通知を残すことと新しい推薦表示を切り離す。議題137の未採用の比較資料。

## Why

既存の通知をそのまま残した再配布と、新たに推薦文を付けた配布を比べる。 misrepresentation が故意を要する特殊な概念に狭めるなら戻す。

## How

`python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/267-unchanged-notice.md --version 1.6 --select 267`

## Constraints

OpenAI Codex による AI-generated の案。人・法律家が起草したものではない。採用や提出を意味しない。1.6 の固定を変更しない。

## Change impact

将来の候補を選ぶときに元の条と照合する。現行の LICENSE、凍結版、草案、GATE-PIN は変わらない。

## Audience-specific notes

実装者は同じ原文を使う別案との競合を、読み手は条件のかかる対象と例外を点検する。
