---
file: LICENSES/rounds/2026-12-26-osi-board-minutes-2015-10-14-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-26
canonical-ref: LICENSES/rounds/README.md (置き方の規約) / LICENSES/ACD-1.0.board-decisions.md §8.6 (読んだ節)
---

# LICENSES/rounds/2026-12-26-osi-board-minutes-2015-10-14-snapshot.txt

## What

OSI の理事会の議事録（2015-10-14）の本文のうち、日付の行から最後の議決まで。0BSD（当時の名は Free Public License 1.0.0）を 8 対 0 で承認した回。

## Why

条件の無いライセンスを承認した、ACD に一番近い先例の一次資料。入口の冊が何度も引くのに、写しが無かった。

## How

2026-10-17 の掘削（Mac の監視セッション portfolio-66）が opensource.org から 1 回取った HTML の byte の写し（branch `claude/osi-oct-fetch-raw`・commit 26f05f3111ce・`fetch/2026-10-17/MANIFEST.md` に URL・byte 数・sha256・取得時刻）から、2026-12-26 に本文を取り出した。script と style とタグを外し、実体参照を戻し、空白を畳んだ。`<li>` は行頭の「- 」で示した。語は足しても削っても並べ替えてもいない。サイトのメニュー・前後の議事録への link・フッタは外した。モデルを通していない。

## Constraints

- 無改変保存の場所なので本文を直さない（`rounds/README.md`）。
- 箇条は議論の記録で、決議は議決の行だけである。議決には、この形式がコミュニティに与えうる害を評価する見直しをする、という注が付いている（綴りの誤りは原文のまま）。付録（会計の報告・申請者の書類）は、ライセンスの話でないので外した。

## Change impact

このファイルを引く節を直すときは、引用が本文に在るかを確かめる。

## Audience-specific notes

- **監査人**: ヘッダの sha256 で、掘削の branch の byte の写しと照らせる。取り出し方はヘッダの Form に書いた。
