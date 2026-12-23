---
file: LICENSES/rounds/2024-04-osi-discourse-acceptable-terms-documentation-observed.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-23
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2024-04-osi-discourse-acceptable-terms-documentation-observed.txt

## What

**観測（Discourse 313「How to describe the acceptable terms to receive documentation?」の全 8 投稿・Maffulli 氏（事務局長）・Piana 氏（理事）・Phipps 氏ほか 2024-04-23〜07-12・モデルの重みは OSD のレンズで審査する terms・文書のための承認の区分）**

## Why

書籍に 0 件の topic（題・逐語の 3 句を LICENSES/ と docs/ で grep して 0）。事務局長がモデルの重みの terms を OSD のレンズで審査すると書き、文書のライセンスの承認の区分を提案し、理事と Phipps 氏が審査の役を述べた。B15・B10 の材料として、/raw の byte と取得の時刻を残す（review-readings-12 §1.588）。

## How

`discourse_posts.py fetch` が discuss.opensource.org の `/raw/<topic>/<post>` と `/posts/by_number/<topic>/<post>.json` を取り、`discourse_posts.py round` が 2026-12-23 に置いた。投稿ごとの頭の行 (From・Date・Version・Role-at-retrieval・In-reply-to・Topic・URL) は JSON の値の写しで、その下は `/raw` の応答を byte のまま置いた。頭の Raw-SHA256 と本文の照合は `round_problems` が行う。

## Constraints

無改変保存の場所なので本文を直さない（`rounds/README.md`）。`[quote=…]` の中は引かれた他人の文で、投稿者の文ではない。

## Change impact

このファイルの投稿を引く節を直すときは、引用が本文に在るかを確かめる。

## Audience-specific notes

- **監査人**: 各投稿は頭の URL で、Raw-SHA256 は `/raw` の応答で確かめられる。
