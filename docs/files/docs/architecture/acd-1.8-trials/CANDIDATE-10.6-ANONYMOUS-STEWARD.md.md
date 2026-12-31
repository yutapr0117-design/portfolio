---
file: docs/architecture/acd-1.8-trials/CANDIDATE-10.6-ANONYMOUS-STEWARD.md
audience: ACD 本文・開示・検証担当
last-updated: 2026-12-31
canonical-ref: docs/architecture/acd-1.8-trials/CANDIDATE-10.6-ANONYMOUS-STEWARD.md
---

# 同時公開したミラーの運営者を管理者と数える読みを排除する

## What

ACD 1.8 §10.6 の候補（基準1・B12）。OpenAI Codex (ChatGPT) · AI-generated。

## Why

配信基盤が発行者より早く公開状態を記録した場合に、最初の配信者が §10.5(c) の新版発行権を得たと読まれるおそれがある。

## How

正本の第1節を単独で試す。複数の同期ミラーに発行を指示した組織と、内容も識別子も決めず配信するだけの運営者を分ける。権限移転後の正当な承継は後半に委ねる。

## Constraints

利用者が正本を辿りやすくなる反面、共同で発行判断をした人が複数いれば first の問題は残る。記録時刻で決着させない。

## Change impact

語数差 +15、当該条の最長文 25 → 27 語。468u・468d の目印の新規欠落なし。接続詞の混在候補の追加は 0 件。

## Audience-specific notes

配信基盤を替えただけで管理権が移らず、明示した譲渡だけで管理者を替えられるか。 開示担当は採否が決まるまで現行版の説明に転記しない。
