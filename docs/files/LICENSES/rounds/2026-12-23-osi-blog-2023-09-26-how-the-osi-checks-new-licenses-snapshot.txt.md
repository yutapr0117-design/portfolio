---
file: LICENSES/rounds/2026-12-23-osi-blog-2023-09-26-how-the-osi-checks-new-licenses-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-23
canonical-ref: LICENSES/rounds/README.md (置き方の規約) / LICENSES/ACD-1.0.review-readings-13.md §1.591 (読んだ節)
---

# LICENSES/rounds/2026-12-23-osi-blog-2023-09-26-how-the-osi-checks-new-licenses-snapshot.txt

## What

OSI の blog の記事「How the OSI checks if new licenses comply with the Open Source Definition」（2023-09-26・byline は Stefano Maffulli 氏）の本文。新しい手順が有効になったと告げ、主な変更を挙げる。

## Why

`ACD-1.0.review-readings-13.md` §1.591 の一次資料として置く。新しい手順が遅くとも 2023-09-26 に有効だったと OSI が告げた文と、告知が挙げる要件（他の人が使いうる例を含む）を持つ。

## How

2026-10-17 の掘削（Mac の監視セッション portfolio-66）が opensource.org から 1 回取った HTML の byte の写し（branch `claude/osi-oct-fetch-raw`・commit 26f05f3111ce・`fetch/2026-10-17/MANIFEST.md` に URL・byte 数・sha256・取得時刻）から、2026-12-23 に本文を取り出した。script と style とタグを外し、実体参照を戻し、空白を畳んだ。`<li>` は行頭の「- 」で示した。語は足しても削っても並べ替えてもいない。サイトのメニュー・関連記事・フッタは外した。モデルを通していない。

## Constraints

- 無改変保存の場所なので本文を直さない（`rounds/README.md`）。
- 告知はその時点の OSI の説明である。告知が挙げる要件の 1 つはいまの頁に無いので、告知の日の頁がいまの頁と同じ文だったとは言えない。

## Change impact

このファイルを引く節を直すときは、引用が本文に在るかを確かめる。いまの手順と比べるときは、いまの頁の写し（2026-09-14）か、週次の取得を使う。

## Audience-specific notes

- **監査人**: ヘッダの sha256 で、掘削の branch の byte の写しと照らせる。取り出し方はヘッダの Form に書いた。
