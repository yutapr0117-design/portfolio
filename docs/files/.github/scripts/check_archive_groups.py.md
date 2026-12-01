---
file: .github/scripts/check_archive_groups.py
audience: ai, human, 監査人
last-updated: 2026-11-30
canonical-ref: .github/scripts/archive_census.py / .github/scripts/census_license_review_archive.py
---

# .github/scripts/check_archive_groups.py

## What

2つのアーカイブ集計器が、正規化した件名群の通数を外部の返信率として表示しないことを確認する Check 489 の対照。

## Why

件名だけを読む集計は、他者の返信と提出者自身の再投稿を区別できず、別年の同じ件名も束ねる。
旧出力の「返信ゼロ」はこの限界を隠すため、現在の測定範囲と数値を一緒に固定する。

## How

一時mboxを使う単独投稿・他者返信・自己再投稿・年をまたぐ別会話の4条件を、両方の実入口へ通す計8対照。
件名群・1通だけの群・通数を検査する。全期間側の月次索引だけを一時データに置き換え、外部取得は行わない。

## Constraints

実アーカイブ、過去の測定表、候補や読了記録は変更しない。返信関係や差出人を推測する新しい集計定義も追加しない。

## Change impact

集計器の表示語や定義を変えるときは、2つの実入口の対照も更新する。数え方そのものを変更する場合は、自己再投稿と他者返信を同じ値としている現在の限界を再評価する。

## Audience-specific notes

- AI・開発者: 一時mboxはネットワークを使わず、合成データだけで実際の出力を検査する。
- 監査人: 成功は表示と集計範囲の一致を示す。実アーカイブの値や外部返信の有無を保証しない。
