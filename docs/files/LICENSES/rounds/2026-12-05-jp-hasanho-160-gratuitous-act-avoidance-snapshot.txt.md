---
file: LICENSES/rounds/2026-12-05-jp-hasanho-160-gratuitous-act-avoidance-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-05
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-05-jp-hasanho-160-gratuitous-act-avoidance-snapshot.txt

## What

破産法（平成十六年法律第七十五号）・e-Gov 法令 API 第 2 版の現行の版 の 第百六十条 を 2026-12-05 14:10:00 UTC に WebFetch で取得した結果（bc76ee）。この写しは 2026-12-05 に保存した。バイト単位の写しではない。

## Why

2 回目の法域の読みの確かめ（席 3 M4・M5）。無償行為の否認（160 条 3 項）を置く —— 支払の停止等の後か前 6 か月以内の無償の献呈は、破産手続で否認されうる。（当てる条: ACD-1.6 draft Sections 2.4, 7.3）

## How

各条を 1 度ずつ取得し、道具が逐語で返した片だけを置いた（`add_law_snapshot.py`）。ヘッダに取得の日時 (UTC)・URL・取得した条・本文の sha256 を書いてある。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く節（§18 の行・jurisdictions）を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。
