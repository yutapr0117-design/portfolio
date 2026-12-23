---
file: LICENSES/rounds/2024-10-osi-discourse-community-guidelines-moderation-observed.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-23
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2024-10-osi-discourse-community-guidelines-moderation-observed.txt

## What

**観測（Discourse 664「Respect the Community Guidelines or appropriate actions will be taken」の全 11 投稿・Vidal 氏の moderation の告知・Zacchiroli 氏ほか 2024-10-11〜13・投稿の頻度と繰り返し）**

## Why

書籍に 0 件の topic（題の slug と告知の句を LICENSES/ と docs/ で grep して 0）。事務局が moderation の根拠に投稿の頻度・同じ論の繰り返し・新しい topic の立てすぎを挙げた記録で、2026-12-22 の「リストを溢れさせない」と同じ物差しが 2 年前に在ったことを示す。応じた参加者の反論（答えの無さが繰り返しを生む・moderation で論点を避けるな）も同じ topic に在る（review-readings-12 §1.589）。

## How

`discourse_posts.py fetch` が discuss.opensource.org の `/raw/<topic>/<post>` と `/posts/by_number/<topic>/<post>.json` を取り、`discourse_posts.py round` が 2026-12-23 に置いた。投稿ごとの頭の行 (From・Date・Version・Role-at-retrieval・In-reply-to・Topic・URL) は JSON の値の写しで、その下は `/raw` の応答を byte のまま置いた。頭の Raw-SHA256 と本文の照合は `round_problems` が行う。

## Constraints

無改変保存の場所なので本文を直さない（`rounds/README.md`）。`[quote=…]` の中は引かれた他人の文で、投稿者の文ではない。

## Change impact

このファイルの投稿を引く節を直すときは、引用が本文に在るかを確かめる。

## Audience-specific notes

- **監査人**: 各投稿は頭の URL で、Raw-SHA256 は `/raw` の応答で確かめられる。
