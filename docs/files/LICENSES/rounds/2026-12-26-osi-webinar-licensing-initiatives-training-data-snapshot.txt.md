---
file: LICENSES/rounds/2026-12-26-osi-webinar-licensing-initiatives-training-data-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-26
canonical-ref: LICENSES/rounds/README.md (置き方の規約) / LICENSES/REVIEWERS-RECORD.md（需要の行）
---

# LICENSES/rounds/2026-12-26-osi-webinar-licensing-initiatives-training-data-snapshot.txt

## What

OSI のサイトに載った講演のまとめ（Ramya Chandrasekhar 氏・学習データのための新しいライセンス・頁の更新は 2025-10-08）の全文。

## Why

既存のライセンスと学習データについて入口が引く文の一次資料。写しが無かった。

## How

2026-10-17 の掘削（Mac の監視セッション portfolio-66）が opensource.org の WordPress の API から取った JSON の byte の写し（branch `claude/osi-oct-fetch-raw`・commit 26f05f3111ce）から、2026-12-26 に頁の本文の欄を取り出した。タグを外し、実体参照を戻し、空白を畳んだ。語は足しても削っても並べ替えてもいない。モデルを通していない。

## Constraints

- 無改変保存の場所なので本文を直さない（`rounds/README.md`）。
- 講演者の見方のまとめで、OSI の見解ではない。

## Change impact

このファイルを引く節を直すときは、引用が本文に在るかを確かめる。

## Audience-specific notes

- **監査人**: ヘッダの sha256 で、掘削の branch の byte の写しと照らせる。取り出し方はヘッダの Form に書いた。
