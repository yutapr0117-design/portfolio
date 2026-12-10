---
file: LICENSES/rounds/2026-12-08-jp-minpo-95-mistake-e-gov-api-v2-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-08
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-08-jp-minpo-95-mistake-e-gov-api-v2-snapshot.txt

## What

民法（明治二十九年法律第八十九号） の 第九十五条 を 2026-12-08 01:53:00 UTC に WebFetch で取得した結果（bc76ee）。この写しは 2026-12-08 に保存した。バイト単位の写しではない。

## Why

3 回目の法域の読みの席が民法 95 条（錯誤）を挙げた（T268・10.2 と錯誤は変えない）。写しが rounds/ に無かった。取消しは善意・無過失の第三者に対抗できない（4 項）—— 献呈者が通知を誤って置いても、善意・無過失の受け手には取消しを主張できない読み（有利）。（当てる条: ACD-1.6 draft Sections 10.1, 10.2）

## How

各条を 1 度ずつ取得し、道具が逐語で返した片だけを置いた（`add_law_snapshot.py`）。ヘッダに取得の日時 (UTC)・URL・取得した条・本文の sha256 を書いてある。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く節（§18 の行・jurisdictions）を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。

**当てる条の取り下げ**: §10.1（注の「版を誤った通知」を扱う行が台帳に無く、LH-91 は 10.2 の付加条件の通知の行 —— 2026-12-09・ドシエ。版を誤った通知を行に立てるなら、この取り下げを外す）
