---
file: docs/architecture/acd-1.7-trials/RV17-WORD-COUNTS.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-25
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md
---

# docs/architecture/acd-1.7-trials/RV17-WORD-COUNTS.md

## What

語数が増えない差し戻し九組から意味の変化を拾う。OpenAI Codex による未採用の比較資料（議題137・157）。法的評価・OSIの判断・採否を示さない。

## Why

試案の語数だけを採否の目安にすると、移転先の限定を解く変更や旧版の混入まで通ってしまう。語数が減る三例のうち、二例には共通の差分がある。

## How

RV17-001〜107の併用欄が5,197語以下の組を抽出し、両方が同数・片方ずつの増減が相殺・全体が短くなる場合を分ける。

## Constraints

適用版・規約本文・凍結の記録・提出用資料を変更しない。

## Change impact

基点 `8dd07011f8c8` から条番号、引用、行位置が動いた場合は再検証する。

## Audience-specific notes

両方が同数2組、相殺4組、短くなる3組。残り98組では併用欄が増える。組ごとに再利用した句があり、独立した変更の件数や累積の節約語数には換算できない。
