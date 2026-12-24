---
file: docs/architecture/acd-1.7-trials/check_lineage.py
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-24
canonical-ref: docs/architecture/acd-1.7-trials/README.md / LICENSES/ACD-1.6-CHANGELIST-4.md
---

# docs/architecture/acd-1.7-trials/check_lineage.py

## What

旧版の句と現行案の句が同じ条に並ぶ改稿を検出する。OpenAI Codex が生成した未採用の比較資料（議題137・143）。

## Why

短縮で旧版の条件が戻っても、残すべき引用だけを探す検査は通る。1.4・1.5・1.6草案の条を別々に読み、旧句の混入と全面置換を区別したい。

## How

3版の引用を各条で照合し、旧句の追記と単独使用、現行句の重複と消失を試す。候補の比較は --candidate で行う。

## Constraints

法的レビューと OSI の判定は未取得。本文・凍結版・GATE-PIN・提出資料を変更しない。

## Change impact

比較用の資料だけに影響する。改稿で引用が外れたら新旧の条を読み直す。

## Audience-specific notes

- 起草者は旧文を戻すと適用範囲が変わるかを点検する。
- 監査人は逐語一致と効果の一致を分けて扱う。
