---
file: LICENSES/rounds/2026-12-11-jp-minpo-525-527-e-gov-api-v2-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-11
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-11-jp-minpo-525-527-e-gov-api-v2-snapshot.txt

## What

民法（明治二十九年法律第八十九号） の 第五百二十五条, 第五百二十七条 を 2026-12-11 00:49:06 UTC に WebFetch で取得した結果（bc76ee）。この写しは 2026-12-11 に保存した。バイト単位の写しではない。

## Why

Hermes の PR 8415 が引く民法 525 条（承諾の期間の無い申込み）と、その逆側の足場の 527 条（承諾の通知を要しない場合の成立）を、e-Gov API 第 2 版で写しにする。（当てる条: ACD-1.6 draft Sections 4.2）

## How

各条を 1 度ずつ取得し、道具が逐語で返した片だけを置いた（`add_law_snapshot.py`）。ヘッダに取得の日時 (UTC)・URL・取得した条・本文の sha256 を書いてある。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く節（§18 の行・jurisdictions）を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。
