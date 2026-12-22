---
file: docs/architecture/acd-1.7-trials/252-result-status.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-22
canonical-ref: docs/architecture/acd-1.7-trials/252-result-status.md
---

# docs/architecture/acd-1.7-trials/252-result-status.md

## What

ACD 1.7 対照案 252｜§5.1 出力であることを理由とした制約にだけ理由句を置く。議題137の未採用の比較資料。

## Why

OpenAI Codex が生成した未採用の比較案で、人も法律家も起草していない。提出する本文 (どの版の ACD) の一部ではなく、1.7 は確定していない。議題 137 で形を変えずに材料として受けた。採否は 1.7 の作業場が議題 136 の物差しで決める。

処理結果の販売禁止と、別サービスを買う際の支払を区別する。結果であること以外の理由も併存するときに再確認する。 by virtue of being が行為者の属性に掛かる場合は理由句の主語を明示する。

## How

`python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/252-result-status.md --version 1.6 --select 252`

## Constraints

OpenAI Codex による AI-generated の案。人・法律家が起草したものではない。採用や提出を意味しない。1.6 の固定を変更しない。

## Change impact

将来の候補を選ぶときに元の条と照合する。現行の LICENSE、凍結版、草案、GATE-PIN は変わらない。

## Audience-specific notes

実装者は同じ原文を使う別案との競合を、読み手は条件のかかる対象と例外を点検する。
