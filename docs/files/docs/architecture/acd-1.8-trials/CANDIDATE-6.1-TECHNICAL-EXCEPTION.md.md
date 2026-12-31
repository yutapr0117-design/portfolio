---
file: docs/architecture/acd-1.8-trials/CANDIDATE-6.1-TECHNICAL-EXCEPTION.md
audience: ACD 本文・開示・検証担当
last-updated: 2026-12-31
canonical-ref: docs/architecture/acd-1.8-trials/CANDIDATE-6.1-TECHNICAL-EXCEPTION.md
---

# 法定例外に依拠する利用まで許諾の成立判定を必要としない文にする

## What

ACD 1.8 §6.1 の候補（OSD 2・基準8）。OpenAI Codex (ChatGPT) · AI-generated。

## Why

無許諾でも適法な調査を想定すると、例外を保持する文を使うために本人が You に該当しなければならないという循環が疑われる。

## How

正本の第1節を単独で試す。相互運用性を調べる技術者が法定例外のみを主張する場合と、同じ調査に §2.2 を援用する場合を分ける。前者に受諾の有無の判断を足さない。

## Constraints

例外の成立は各法域次第。§1.4 が許諾を行使しない人を既に含むため効果が同じなら、短い現行文を残す余地が大きい。

## Change impact

語数差 +9、当該条の最長文 24 → 33 語。468u・468d の目印の新規欠落なし。接続詞の混在候補の追加は 0 件。

## Audience-specific notes

法定例外の要件を変更せず、利用者が許諾に依拠しないという選択を保てるか。 開示担当は採否が決まるまで現行版の説明に転記しない。
