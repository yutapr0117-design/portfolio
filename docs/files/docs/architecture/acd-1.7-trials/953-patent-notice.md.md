---
file: docs/architecture/acd-1.7-trials/953-patent-notice.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-24
canonical-ref: docs/architecture/acd-1.7-trials/README.md / LICENSES/ACD-1.6-CHANGELIST-4.md
---

# docs/architecture/acd-1.7-trials/953-patent-notice.md

## What

案953 §1.11 特許を含む旨を通知の二つ目の目的節にする。OpenAI Codex が生成した未採用の比較資料（議題137・143）。

## Why

同じ提出先が、事前には版名だけを表示し特許を含む旨は提出後に表示する。別例では事前に両方を示す。

## How

081 の末尾 including を that 節で受け、特許も通知すべき中身だと明示する。投稿前の表示は定義の成立要件として分ける。 提出場所が不明になる、又は特許も通知に含める旨が落ちるなら採らない。LH-74 と LH-96 を再確認する。

## Constraints

法的レビューと OSI の判定は未取得。本文・凍結版・GATE-PIN・提出資料を変更しない。

## Change impact

比較用の資料だけに影響する。改稿で引用が外れたら新旧の条を読み直す。

## Audience-specific notes

- 起草者は旧文を戻すと適用範囲が変わるかを点検する。
- 監査人は逐語一致と効果の一致を分けて扱う。
