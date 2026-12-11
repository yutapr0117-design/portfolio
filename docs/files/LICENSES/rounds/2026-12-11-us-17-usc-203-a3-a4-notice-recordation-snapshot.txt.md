---
file: LICENSES/rounds/2026-12-11-us-17-usc-203-a3-a4-notice-recordation-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-11
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-11-us-17-usc-203-a3-a4-notice-recordation-snapshot.txt

## What

17 U.S.C. (United States Code, Title 17) の §203(a)(3), §203(a)(4) を 2026-12-11 17:50:16 UTC に WebFetch で取得した結果（bc76ee）。この写しは 2026-12-11 に保存した。バイト単位の写しではない。

## Why

台帳の LH-7 の行（PR 8630）が「写しに無い」とした 17 U.S.C. 203 条の終了の期間・通知の時期・記録の要件を写しにする。前の写しは (a)(3)・(a)(4) の冒頭の 1 片だけだった。（当てる条: ACD-1.6 draft Sections 2.1, 2.4）

## How

各条を 1 度ずつ取得し、道具が逐語で返した片だけを置いた（`add_law_snapshot.py`）。ヘッダに取得の日時 (UTC)・URL・取得した条・本文の sha256 を書いてある。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く節（§18 の行・jurisdictions）を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。
