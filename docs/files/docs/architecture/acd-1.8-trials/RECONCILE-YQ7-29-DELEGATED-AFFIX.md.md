---
file: docs/architecture/acd-1.8-trials/RECONCILE-YQ7-29-DELEGATED-AFFIX.md
audience: ACD 本文・検証・開示担当
last-updated: 2027-01-01
canonical-ref: docs/architecture/acd-1.8-trials/RECONCILE-YQ7-29-DELEGATED-AFFIX.md
---

# 投稿権限だけを持つ代理人が議論専用の指定もできるかを明らかにする

## What

ACD 1.8 §1.11 の比較と代替案（寄与と権限）。OpenAI Codex (ChatGPT) · AI-generated。

## Why

告知の受領者が自動的に全員分を議論専用へ切り替えられると、権限の限られた投稿代行者の一操作で他人の特許許諾の前提まで変わる。

## How

投稿代行者が同じ通知を見た二件で、議論専用と指定する権限の有無だけを変える。本人の明示的な除外は別に残す。 正本末尾の再検査を使い、試験対象と採用案を混同しない。

## Constraints

代理権の範囲は外から判別しにくい。受付側に本人確認という追加の許諾条件を課す読みや、元の献呈告知が省略可能になる読みは避ける。

## Change impact

比較元に対する差は -3 語。条番号と順序を保ち、§1.11 だけが変わる。効果の目印の新規欠落 0 件、and / or 混在の新規候補 0 件。

## Audience-specific notes

献呈と特許の告知を共に維持し、単なる送信権限と指定権限の差、各本人の個別除外の効果を説明できること。 判断が済むまで審査版の説明には反映しない。
