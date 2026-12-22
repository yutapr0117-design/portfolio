---
file: docs/architecture/acd-1.7-trials/306-only-if-notice.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-22
canonical-ref: docs/architecture/acd-1.7-trials/306-only-if-notice.md
---

# docs/architecture/acd-1.7-trials/306-only-if-notice.md

## What

ACD 1.7 対照案 306｜§1.11 二文目の必要条件を only if で定義に明示的に接続する。議題137の未採用の比較資料。

## Why

OpenAI Codex が生成した未採用の比較案で、人も法律家も起草していない。提出する本文 (どの版の ACD) の一部ではなく、1.7 は確定していない。議題 137 で形を変えずに材料として受けた。採否は 1.7 の作業場が議題 136 の物差しで決める。

招待された初回投稿者が送信前に通常の献呈通知だけを見て、特許については送信直後に知らされた。案201・206とも比べ、通知を欠く投稿が一文目だけで成立しないか判定する。 qualifies が投稿先と事前通知を定義に結び付けられない場合は、means の中に両方を収める案206を先に読む。

## How

`python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/306-only-if-notice.md --version 1.6 --select 306`

## Constraints

OpenAI Codex による AI-generated の案。人・法律家が起草したものではない。採用や提出を意味しない。1.6 の固定を変更しない。

## Change impact

将来の候補を選ぶときに元の条と照合する。現行の LICENSE、凍結版、草案、GATE-PIN は変わらない。

## Audience-specific notes

実装者は同じ原文を使う別案との競合を、読み手は条件のかかる対象と例外を点検する。
