---
file: LICENSES/rounds/2026-11-osi-discourse-whats-next-osaid-salons-observed.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-23
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-11-osi-discourse-whats-next-osaid-salons-observed.txt

## What

**観測（Discourse 1458「What's next for OSAID 1.0: The First Open Source AI Salons」の全 5 投稿・Toscano 氏（事務局）・Suehle 氏（理事）ほか 2026-11-10〜12-02・OSAID の見直し）**

## Why

review-readings-7 §1.475 は web-fetch の agent の断片でこの topic を引き、rounds/ に原文が無く逐語の照合の対象外だった。全 5 投稿の /raw の byte と取得の時刻を残し、§1.475 の 4 句と、そこで引かなかった理事の Suehle 氏の投稿（1458/2）を本文に当てられるようにする（review-readings-12 §1.587 の逆側 8 の補い）。

## How

`discourse_posts.py fetch` が discuss.opensource.org の `/raw/<topic>/<post>` と `/posts/by_number/<topic>/<post>.json` を取り、`discourse_posts.py round` が 2026-12-23 に置いた。投稿ごとの頭の行 (From・Date・Version・Role-at-retrieval・In-reply-to・Topic・URL) は JSON の値の写しで、その下は `/raw` の応答を byte のまま置いた。頭の Raw-SHA256 と本文の照合は `round_problems` が行う。

## Constraints

無改変保存の場所なので本文を直さない（`rounds/README.md`）。`[quote=…]` の中は引かれた他人の文で、投稿者の文ではない。

## Change impact

このファイルの投稿を引く節を直すときは、引用が本文に在るかを確かめる。

## Audience-specific notes

- **監査人**: 各投稿は頭の URL で、Raw-SHA256 は `/raw` の応答で確かめられる。
