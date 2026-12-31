---
file: docs/architecture/acd-1.8-trials/CANDIDATE-4.2-NO-CONTACT.md
audience: ACD 本文・開示・検証担当
last-updated: 2026-12-31
canonical-ref: docs/architecture/acd-1.8-trials/CANDIDATE-4.2-NO-CONTACT.md
---

# 受諾通知を免除する文が使用前の連絡まで求める読みを防ぐ

## What

ACD 1.8 §4.2 の候補（OSD 7・10）。OpenAI Codex (ChatGPT) · AI-generated。

## Why

受諾を要する場合に、行為での受諾とそれに先立つ照会を別の手続と捉える余地がある。

## How

正本の第1節を単独で試す。ネットワークに接続できない工場で初めて実行する人と、事前に問い合わせてから実行する人を比較。同じ行為が両者の受諾になり得る。

## Constraints

無連絡の利用者を保護するが、行為による受諾の可否は法域次第。may を残し一律の黙示の合意と読ませない。

## Change impact

語数差 +1、当該条の最長文 33 → 33 語。468u・468d の目印の新規欠落なし。接続詞の混在候補の追加は 0 件。

## Audience-specific notes

行為に先立つ通信を求めずに済み、単なる受領を合意の擬制に変えないか。 開示担当は採否が決まるまで現行版の説明に転記しない。
