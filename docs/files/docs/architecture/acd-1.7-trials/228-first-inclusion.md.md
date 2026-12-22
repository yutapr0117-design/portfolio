---
file: docs/architecture/acd-1.7-trials/228-first-inclusion.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-22
canonical-ref: docs/architecture/acd-1.7-trials/228-first-inclusion.md
---

# docs/architecture/acd-1.7-trials/228-first-inclusion.md

## What

ACD 1.7 対照案 228｜§2.3 採用と不採用で組合せを測る基準版を明記する。議題137の未採用の比較資料。

## Why

試験版に収録して一度削除した投稿と、一度も収録されなかった投稿を比較する。再収録日を初回日としない。 if never included の主語が投稿から受け手の作品に変わるなら見送る。

## How

`python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/228-first-inclusion.md --version 1.6 --select 228`

## Constraints

OpenAI Codex による AI-generated の案。人・法律家が起草したものではない。採用や提出を意味しない。1.6 の固定を変更しない。

## Change impact

将来の候補を選ぶときに元の条と照合する。現行の LICENSE、凍結版、草案、GATE-PIN は変わらない。

## Audience-specific notes

実装者は同じ原文を使う別案との競合を、読み手は条件のかかる対象と例外を点検する。
