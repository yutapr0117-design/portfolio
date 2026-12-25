---
file: docs/architecture/acd-1.7-trials/compare_qx17.py
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-25
canonical-ref: docs/architecture/acd-1.7-trials/README.md / LICENSES/ACD-1.6-CHANGELIST-4.md
---

# docs/architecture/acd-1.7-trials/compare_qx17.py

## What

QX17-119　12組の短縮候補を併用したとき再読する例を重複なく数える。任意実行の検査。

## Why

1.7 作業草案と議題157の試案を別々に照合し、根拠の欠落と読み直しの対象を特定する。OpenAI Codex 作成の未採用資料（議題137）。

## How

条番号と語句を両方の原文で確かめ、反例の結論を人が読み直す。語句の一致から法的な効果を推定しない。

## Constraints

提出本文・凍結版・審査結果は変更しない。法的レビューではない。

## Change impact

関連条の改訂時は英文の説明と反例を再確認する。許諾条件に影響しない。

## Audience-specific notes

- 実装者は採否と根拠を別に記録する。
