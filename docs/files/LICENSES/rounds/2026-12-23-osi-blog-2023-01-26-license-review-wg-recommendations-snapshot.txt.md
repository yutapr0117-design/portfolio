---
file: LICENSES/rounds/2026-12-23-osi-blog-2023-01-26-license-review-wg-recommendations-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-23
canonical-ref: LICENSES/rounds/README.md (置き方の規約) / LICENSES/ACD-1.0.review-readings-13.md §1.591 (読んだ節)
---

# LICENSES/rounds/2026-12-23-osi-blog-2023-01-26-license-review-wg-recommendations-snapshot.txt

## What

OSI の blog の記事「The License Review working group asks for community input on its recommendations」（2023-01-26・byline は Pamela Chestek 氏）の本文。作業部会の勧告（提出の手順・承認の基準・カテゴリをやめてタグにする案）を持つ。

## Why

`ACD-1.0.review-readings-13.md` §1.591 の一次資料として置く。手順を変えた理由として作業部会が書いた文（審査の list の役割がわかりにくい・増殖のカテゴリはもう要らない）と、新しいライセンスの提出者に「他の人が使いうる例」を求めた項を持つ。いまの頁はこの項を持たない。

## How

2026-10-17 の掘削（Mac の監視セッション portfolio-66）が opensource.org から 1 回取った HTML の byte の写し（branch `claude/osi-oct-fetch-raw`・commit 26f05f3111ce・`fetch/2026-10-17/MANIFEST.md` に URL・byte 数・sha256・取得時刻）から、2026-12-23 に本文を取り出した。script と style とタグを外し、実体参照を戻し、空白を畳んだ。`<li>` は行頭の「- 」で示した。語は足しても削っても並べ替えてもいない。サイトのメニュー・関連記事・フッタは外した。モデルを通していない。

## Constraints

- 無改変保存の場所なので本文を直さない（`rounds/README.md`）。
- 記事は勧告であって、採られた手順ではない。理事会は 2023-06-16 に修正つきで承認した（議事録の写し）。どこが修正されたかは、この写しからは言えない。

## Change impact

このファイルを引く節を直すときは、引用が本文に在るかを確かめる。いまの手順と比べるときは、いまの頁の写し（2026-09-14）か、週次の取得を使う。

## Audience-specific notes

- **監査人**: ヘッダの sha256 で、掘削の branch の byte の写しと照らせる。取り出し方はヘッダの Form に書いた。
