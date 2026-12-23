---
file: LICENSES/rounds/2026-12-23-osi-blog-2024-05-07-datasets-public-domain-not-enough-for-ai-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-23
canonical-ref: LICENSES/rounds/README.md (置き方の規約) / LICENSES/ACD-1.0.review-readings-13.md §1.599 (読んだ節)
---

# LICENSES/rounds/2026-12-23-osi-blog-2024-05-07-datasets-public-domain-not-enough-for-ai-snapshot.txt

## What

OSI の blog の記事「Why datasets built on public domain might not be enough for AI」（2024-05-07・区分は Opinions・byline は Stefano Maffulli 氏）の本文。公有の素材だけで作った学習のデータについての意見。

## Why

`ACD-1.0.review-readings-13.md` §1.599 の一次資料として置く。当時の事務局長が、open なデータを公有の素材に限れば独占的なデータの大きさに届かないと書いた文を持つ。

## How

2026-10-17 の掘削（Mac の監視セッション portfolio-66）が opensource.org から 1 回取った HTML の byte の写し（branch `claude/osi-oct-fetch-raw`・commit 26f05f3111ce・`fetch/2026-10-17/MANIFEST.md` に URL・byte 数・sha256・取得時刻）から、2026-12-23 に本文を取り出した。script と style とタグを外し、実体参照を戻し、空白を畳んだ。`<li>` は行頭の「- 」で示した。語は足しても削っても並べ替えてもいない。サイトのメニュー・関連記事・フッタは外した。モデルを通していない。

## Constraints

- 無改変保存の場所なので本文を直さない（`rounds/README.md`）。
- 区分は Opinions で、一人称の意見である。OSI の決定でも、ライセンスの審査の基準でもない。氏が勧めるのは政策の提案（Books Data Commons）で、ライセンスではない。

## Change impact

このファイルを引く節を直すときは、引用が本文に在るかを確かめる。記事のいまの字と比べるときは、opensource.org から取り直す（1 並列で間隔を空ける）。

## Audience-specific notes

- **監査人**: ヘッダの sha256 で、掘削の branch の byte の写しと照らせる。取り出し方はヘッダの Form に書いた。
- **新卒**: これは OSI の blog の記事で、ライセンスの審査の決定そのものではない。記事の区分（News・Opinions・Press Releases）はヘッダと本文の頭に在る。
