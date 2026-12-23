---
file: LICENSES/rounds/2026-12-23-osi-website-archive-2023-03-approval-page-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-23
canonical-ref: LICENSES/rounds/README.md (置き方の規約) / LICENSES/rounds/2026-09-14-osi-normative-pages-snapshot.txt (いまの手順の頁の写し)
---

# LICENSES/rounds/2026-12-23-osi-website-archive-2023-03-approval-page-snapshot.txt

## What

OSI の旧い（Drupal の）サイトの手順の頁（`approval.html`）の本文。OSI 自身の GitHub の repo `OpenSourceOrg/osi_website_archive`（"Archive of OSI's website (March 2023)"・commit は 1 本、2023-03-27、Nick Vidal 氏）に在る。HTML 自身が、2023-03-22 10:55:30 GMT に `archive.opensource.org/approval` から HTTrack で写したと書いている。

## Why

`ACD-1.0.review-readings-13.md` §1.590 の一次資料として置く。`review-rules.md` §1.141 は「旧い手順のページは手元に無い」と書いていた。2007 年の版は web.archive.org にしか無く、そこは取得の経路が拒否する（2026-11-27 と 2026-12-23）。この写しは 2019-01 に理事会が採った決定の手順（4 つの決定）を持つ、いまの頁の直前の版である。

## How

2026-12-23 11:14 UTC に `gh api`（GitHub の contents API・raw）で HTML を 1 本、byte のまま取った（40,785 B・git blob と sha256 はヘッダに在る）。script と style とタグを外し、実体参照を戻し、空白を畳んだ。`<li>` は行頭の「- 」で示した。語は足しても削っても並べ替えてもいない。本文だけを置き、メニューとログインの欄とフッタは外した。モデルを通していない。

## Constraints

- 無改変保存の場所なので本文を直さない（`rounds/README.md`）。
- 写しが示すのは、移した後の旧いサイトの頁の形である。その日に OSI が適用していた規則ではない（写しの元はすでに archive の host だった）。
- いつまで効いていたか、なぜ変えたかは、この写しからは言えない。

## Change impact

このファイルを引く節を直すときは、引用が本文に在るかを確かめる。いまの手順と比べるときは、いまの頁の写し（2026-09-14）か、週次の取得を使う。

## Audience-specific notes

- **監査人**: ヘッダの blob の hash と sha256 で、GitHub の repo の file と照らせる。タグの外し方はヘッダの Form に書いた。
