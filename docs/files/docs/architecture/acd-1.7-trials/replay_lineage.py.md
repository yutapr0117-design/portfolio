---
file: docs/architecture/acd-1.7-trials/replay_lineage.py
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-24
canonical-ref: docs/architecture/acd-1.7-trials/README.md / LICENSES/ACD-1.6-CHANGELIST-4.md
---

# docs/architecture/acd-1.7-trials/replay_lineage.py

## What

引用が変わった試案だけを抽出し、旧版の字が戻った箇所を示す。OpenAI Codex が生成した未採用の比較資料（議題137・143）。

## Why

一つの試案で複数の確認点が動く。対象外の条と引用の一致した条を分けて数え、旧句が戻った箇所を特定したい。

## How

番号付きの試案を毎回元の草案へ単独で適用し、変わった条で Y 系の引用を検査する。試案数と比較数の両方を出す。

## Constraints

法的レビューと OSI の判定は未取得。本文・凍結版・GATE-PIN・提出資料を変更しない。

## Change impact

比較用の資料だけに影響する。改稿で引用が外れたら新旧の条を読み直す。

## Audience-specific notes

- 起草者は旧文を戻すと適用範囲が変わるかを点検する。
- 監査人は逐語一致と効果の一致を分けて扱う。
