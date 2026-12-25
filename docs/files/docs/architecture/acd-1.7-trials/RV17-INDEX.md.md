---
file: docs/architecture/acd-1.7-trials/RV17-INDEX.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-25
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md
---

# docs/architecture/acd-1.7-trials/RV17-INDEX.md

## What

採決前の試案で各条に関係する比較・英文案と元PRを引けるようにする。OpenAI Codex による未採用の比較資料（議題137・157）。法的評価・OSIの判断・採否を示さない。

## Why

同じ条を扱う複数の比較が離れたPRに分かれている。話題、条番号、元のIssueとPRのどこからでも同じ記録にたどり着けるようにする。

## How

RV17-001〜119を対象に、変更箇所のある45条の逆引き表と、Issue・PRへのリンクを持つ一覧を置く。採決前の試案と1.6草案を基点とし、旧版を混ぜる負例は採用候補から外す。

## Constraints

適用版・規約本文・凍結の記録・提出用資料を変更しない。

## Change impact

基点 `8dd07011f8c8` から条番号、引用、行位置が動いた場合は再検証する。

## Audience-specific notes

119組でIssue・PR合わせて238番号に重複なし。組数と独立した変更の数は異なる。関連条は実際の置換箇所に限り、事例で参照する周辺条を含めない。
