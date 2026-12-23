---
file: LICENSES/rounds/2024-05-osi-discourse-certify-open-source-ai-observed.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-23
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2024-05-osi-discourse-certify-open-source-ai-observed.txt

## What

topic 349 の 1・2・10・11（Zacchiroli 氏「For the OSD, OSI has been such a judge, via the license-review process.」・Maffulli 氏「the OSI License Committee hasn't been asked …」・Berkus 氏）。

## Why

OSI の Discourse の決める側の投稿は、メールのアーカイブに無い層で、書籍の census に入っていない（`review-readings-12.md` §1.587）。引く節が本文に当てられるように、/raw の byte と取得の時刻を残す。

## How

`discourse_posts.py fetch` が discuss.opensource.org の `/raw/<topic>/<post>` と `/posts/by_number/<topic>/<post>.json` を取り、`discourse_posts.py round` が 2026-12-23 に置いた。投稿ごとの頭の行 (From・Date・Version・Role-at-retrieval・In-reply-to・Topic・URL) は JSON の値の写しで、その下は `/raw` の応答を byte のまま置いた。頭の Raw-SHA256 と本文の照合は `round_problems` が行う。

## Constraints

無改変保存の場所なので本文を直さない（`rounds/README.md`）。`[quote=…]` の中は引かれた他人の文で、投稿者の文ではない。

## Change impact

このファイルの投稿を引く節を直すときは、引用が本文に在るかを確かめる。

## Audience-specific notes

- **監査人**: 各投稿は頭の URL で、Raw-SHA256 は `/raw` の応答で確かめられる。
