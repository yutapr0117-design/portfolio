---
file: docs/architecture/acd-1.7-trials/249-supplier.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-22
canonical-ref: docs/architecture/acd-1.7-trials/249-supplier.md
---

# docs/architecture/acd-1.7-trials/249-supplier.md

## What

ACD 1.7 対照案 249｜§4.3 再配布者の提示条件が上流の許可を狭めないと明示する。議題137の未採用の比較資料。

## Why

顧客が販売者から追加の保証を受ける。販売条件が元のライセンスの範囲まで制限するように読めないかを調べる。 offer が既に成立した許諾を含まないなら what You give を保つ。

## How

`python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/249-supplier.md --version 1.6 --select 249`

## Constraints

OpenAI Codex による AI-generated の案。人・法律家が起草したものではない。採用や提出を意味しない。1.6 の固定を変更しない。

## Change impact

将来の候補を選ぶときに元の条と照合する。現行の LICENSE、凍結版、草案、GATE-PIN は変わらない。

## Audience-specific notes

実装者は同じ原文を使う別案との競合を、読み手は条件のかかる対象と例外を点検する。
