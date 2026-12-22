---
file: docs/architecture/acd-1.7-trials/260-separate-service.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-22
canonical-ref: docs/architecture/acd-1.7-trials/260-separate-service.md
---

# docs/architecture/acd-1.7-trials/260-separate-service.md

## What

ACD 1.7 対照案 260｜§5.5 別素材本体と運用サービスの区別を保つ。議題137の未採用の比較資料。

## Why

OpenAI Codex が生成した未採用の比較案で、人も法律家も起草していない。提出する本文 (どの版の ACD) の一部ではなく、1.7 は確定していない。議題 137 で形を変えずに材料として受けた。採否は 1.7 の作業場が議題 136 の物差しで決める。

献呈者が自ら提供する実行サービスと第三者だけが提供するサービスを対比する。複製を渡した場合の例外も別に追う。 受動形でサービスに条件を課す主体が献呈者以外に広がるなら元の能動形に戻す。

## How

`python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/260-separate-service.md --version 1.6 --select 260`

## Constraints

OpenAI Codex による AI-generated の案。人・法律家が起草したものではない。採用や提出を意味しない。1.6 の固定を変更しない。

## Change impact

将来の候補を選ぶときに元の条と照合する。現行の LICENSE、凍結版、草案、GATE-PIN は変わらない。

## Audience-specific notes

実装者は同じ原文を使う別案との競合を、読み手は条件のかかる対象と例外を点検する。
