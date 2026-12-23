---
file: LICENSES/rounds/2025-03-osi-discourse-comparison-ai-licenses-observed.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-23
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2025-03-osi-discourse-comparison-ai-licenses-observed.txt

## What

topic 921 の全 8 投稿（Vidal 氏「new licenses and terms are being evaluated following the standard OSI License Review Process」・Smith 氏「Everything that is submitted for approval … can be seen in the archives」）。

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
