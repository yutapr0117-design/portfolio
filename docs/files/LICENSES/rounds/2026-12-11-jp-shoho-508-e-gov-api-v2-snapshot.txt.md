---
file: LICENSES/rounds/2026-12-11-jp-shoho-508-e-gov-api-v2-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-11
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-11-jp-shoho-508-e-gov-api-v2-snapshot.txt

## What

商法（明治三十二年法律第四十八号） の 第五百八条 を 2026-12-11 00:49:06 UTC に WebFetch で取得した結果（bc76ee）。この写しは 2026-12-11 に保存した。バイト単位の写しではない。

## Why

Hermes の PR 8415 が API 第 1 版で引く商法 508 条 1 項（承諾の期間の無い商人間の申込みの失効）を、版の ID つきの第 2 版で写しにする。4.2 の申込みと時の経過。（当てる条: ACD-1.6 draft Sections 4.2）

## How

各条を 1 度ずつ取得し、道具が逐語で返した片だけを置いた（`add_law_snapshot.py`）。ヘッダに取得の日時 (UTC)・URL・取得した条・本文の sha256 を書いてある。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く節（§18 の行・jurisdictions）を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。
