---
file: LICENSES/rounds/2026-12-06-jp-tokkyoho-35-shokumu-hatsumei-e-gov-api-v2-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-06
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-06-jp-tokkyoho-35-shokumu-hatsumei-e-gov-api-v2-snapshot.txt

## What

特許法（昭和三十四年法律第百二十一号） の 第三十五条 を 2026-12-06 11:22:00 UTC に WebFetch で取得した結果（bc76ee）。この写しは 2026-12-06 に保存した。バイト単位の写しではない。

## Why

台帳 LH-67 (c)（職務発明の報酬の規程が許諾に支払いを生じさせる会社の請求項は 1.7 の control の外）と T232 の票で、特許法 35 条の写しが rounds/ に無かった。35 条 4 項の相当の利益は、使用者等に権利を取得させ・承継させ・専用実施権を設定したときに生じ、使用者等の許諾の行為には結ばれていない —— 無償の許諾そのものは法の上で支払いを生じさせない。支払いを生みうるのは会社の規程の中身で、LH-67 (c) の読みはその範囲に絞れる。（当てる条: ACD-1.6 draft Sections 1.7, 2.3, 2.5）

## How

各条を 1 度ずつ取得し、道具が逐語で返した片だけを置いた（`add_law_snapshot.py`）。ヘッダに取得の日時 (UTC)・URL・取得した条・本文の sha256 を書いてある。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く節（§18 の行・jurisdictions）を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。
