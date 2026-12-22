---
file: docs/architecture/acd-1.7-trials/310-authorisation-scope.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-22
canonical-ref: docs/architecture/acd-1.7-trials/310-authorisation-scope.md
---

# docs/architecture/acd-1.7-trials/310-authorisation-scope.md

## What

ACD 1.7 対照案 310｜§5.2 二つの許可に共通する出所と目的を独立の限定文に置く。議題137の未採用の比較資料。

## Why

OpenAI Codex が生成した未採用の比較案で、人も法律家も起草していない。提出する本文 (どの版の ACD) の一部ではなく、1.7 は確定していない。議題 137 で形を変えずに材料として受けた。採否は 1.7 の作業場が議題 136 の物差しで決める。

献呈者と第三者のどちらが手段を設け情報を添付したかを入れ替え、手段だけ該当・情報だけ該当・両方該当・両方非該当の四通りを読む。虚偽の推薦に書き換える場合は最後に除く。 Each でも手段と情報が同時に必要と解釈されたり、許可された利用に向けた準備行為を除いたりするなら元の限定文を保つ。

## How

`python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/310-authorisation-scope.md --version 1.6 --select 310`

## Constraints

OpenAI Codex による AI-generated の案。人・法律家が起草したものではない。採用や提出を意味しない。1.6 の固定を変更しない。

## Change impact

将来の候補を選ぶときに元の条と照合する。現行の LICENSE、凍結版、草案、GATE-PIN は変わらない。

## Audience-specific notes

実装者は同じ原文を使う別案との競合を、読み手は条件のかかる対象と例外を点検する。
