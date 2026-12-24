---
file: LICENSES/rounds/2026-12-24-osi-board-minutes-2007-06-06-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-24
canonical-ref: LICENSES/rounds/README.md (置き方の規約) / LICENSES/ACD-1.0.review-readings-14.md §1.606 (読んだ節)
---

# LICENSES/rounds/2026-12-24-osi-board-minutes-2007-06-06-snapshot.txt

## What

OSI の理事会の議事録（2007-06-06）の本文。GPLv3 について「誰が OSI に出す資格を持つか」と問い、Simple Public License の承認を見送り、Common Pre-Certification Development and Distribution License を商用の制限を理由に却下した回。

## Why

`ACD-1.0.review-readings-14.md` §1.606 の一次資料として置く。誰が出せるか、という問いが理事会で立った一次資料として置く。

## How

2026-10-17 の掘削（Mac の監視セッション portfolio-66）が opensource.org から 1 回取った HTML の byte の写し（branch `claude/osi-oct-fetch-raw`・commit 26f05f3111ce・`fetch/2026-10-17/MANIFEST.md` に URL・byte 数・sha256・取得時刻）から、2026-12-24 に本文を取り出した。script と style とタグを外し、実体参照を戻し、空白を畳んだ。`<li>` は行頭の「- 」で示した。語は足しても削っても並べ替えてもいない。サイトのメニュー・前後の議事録への link・フッタは外した。モデルを通していない。

## Constraints

- 無改変保存の場所なので本文を直さない（`rounds/README.md`）。
- Simple Public License の行は `ACD-1.0.board-decisions.md` が既に引いている。

## Change impact

このファイルを引く節を直すときは、引用が本文に在るかを確かめる。

## Audience-specific notes

- **監査人**: ヘッダの sha256 で、掘削の branch の byte の写しと照らせる。取り出し方はヘッダの Form に書いた。
