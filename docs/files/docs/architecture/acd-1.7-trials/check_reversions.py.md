---
file: docs/architecture/acd-1.7-trials/check_reversions.py
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-25
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md
---

# docs/architecture/acd-1.7-trials/check_reversions.py

## What

二箇所の差し戻しを本文全体で再現し、誤った語数表を検出する。OpenAI Codex による未採用の比較資料（議題137・157）。法的評価・OSIの判断・採否を示さない。

## Why

一部の差し戻しで後の置換対象が消える、旧句が別条にしかない、全体の語数が合わないといった誤りを、個々の比較表から機械的に検出したい。

## How

リポジトリのルートで `python3 docs/architecture/acd-1.7-trials/check_reversions.py --self-test` を実行。比較表を取り込んだ後は `--expect N`（Nは対象件数）を加える。引数なしでは手元の全件を読む。

## Constraints

適用版・規約本文・凍結の記録・提出用資料を変更しない。

## Change impact

基点 `8dd07011f8c8` から条番号、引用、行位置が動いた場合は再検証する。

## Audience-specific notes

基点の2資料とRV17-001〜107を置いた検証環境で、107組・45条の両順序と四通りの語数を照合。単体テストで改変例6件を検出。参照先の行は作業ツリーで検査し、リモートの同一性や法的な効果は判定しない。
