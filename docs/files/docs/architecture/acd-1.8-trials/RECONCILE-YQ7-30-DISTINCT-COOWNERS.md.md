---
file: docs/architecture/acd-1.8-trials/RECONCILE-YQ7-30-DISTINCT-COOWNERS.md
audience: ACD 本文・検証・開示担当
last-updated: 2027-01-01
canonical-ref: docs/architecture/acd-1.8-trials/RECONCILE-YQ7-30-DISTINCT-COOWNERS.md
---

# 共有者の構成が異なる二つの権利で保留の解除時点を分ける

## What

ACD 1.8 §2.1 の比較と代替案（共有持分）。OpenAI Codex (ChatGPT) · AI-generated。

## Why

持分限定と放棄限定を同時に採っても、同じ素材に二つの共有権があって共同保有者が異なる場合、一方の保留解除まで他方をまとめて待つ読みが残り得る。

## How

録音についてAとB、原稿についてAとCが持分を持つと仮定する。Bが参加しCが参加しない場合と逆の場合で、保留する持分だけが入れ替わるかを追う。 正本末尾の再検査を使い、試験対象と採用案を混同しない。

## Constraints

権利ごとの確認が増える。放棄の保留を理由に§2.2の許諾まで保留する読みが残るなら別の構文を選ぶ。

## Change impact

比較元に対する差は +2 語。条番号と順序を保ち、§2.1 だけが変わる。効果の目印の新規欠落 0 件、and / or 混在の新規候補 0 件。

## Audience-specific notes

参加者の違いを権利単位で追跡でき、両方の権利で移転のおそれと無関係な許諾を遅らせないこと。 判断が済むまで審査版の説明には反映しない。
