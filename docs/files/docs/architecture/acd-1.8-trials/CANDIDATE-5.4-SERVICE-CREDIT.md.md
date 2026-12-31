---
file: docs/architecture/acd-1.8-trials/CANDIDATE-5.4-SERVICE-CREDIT.md
audience: ACD 本文・開示・検証担当
last-updated: 2026-12-31
canonical-ref: docs/architecture/acd-1.8-trials/CANDIDATE-5.4-SERVICE-CREDIT.md
---

# 保守料に利用許諾の対価を混ぜた請求書を項目別に扱う

## What

ACD 1.8 §5.4 の候補（OSD 1）。OpenAI Codex (ChatGPT) · AI-generated。

## Why

一枚の請求書に手配作業と複製を使い続ける権利への課金を合算すると、請求全体を役務の例外に入れる読みと全部外す読みが生じる。

## How

正本の第1節を単独で試す。作業が終わっても引き続き使うためだけに必要な額と、保守作業を受けるときだけ必要な額を区別。一括請求と別請求の双方で確かめる。

## Constraints

許諾料を例外から外せるが、合理的な配分方法がない定額契約では判断コストが増す。価格規制や按分義務まで置かない。

## Change impact

語数差 +7、当該条の最長文 82 → 82 語。468u・468d の目印の新規欠落なし。接続詞の混在候補の追加は 0 件。

## Audience-specific notes

請求名目だけで許諾料を正当化できず、独立した保守の対価も当然には失われないか。 開示担当は採否が決まるまで現行版の説明に転記しない。
