---
file: LICENSES/rounds/2026-12-13-us-scotus-lockhart-2016-duguid-2021-modifier-canons-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-13
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-13-us-scotus-lockhart-2016-duguid-2021-modifier-canons-snapshot.txt

## What

Lockhart v. United States (2016) and Facebook, Inc. v. Duguid (2021) (U.S. Supreme Court) の Lockhart, Duguid を 2026-12-13 17:20:05 UTC に WebFetch で取得した結果（bc76ee）。この写しは 2026-12-13 に保存した。バイト単位の写しではない。

## Why

Hermes の PR 8880（jurisdictions-2 §3 の末・8.2(c) の掛かり）が URL だけで引く、修飾の掛かりの 2 つの準則の判決を写しにする。（当てる条: ACD-1.6 draft Sections 8.2, 9.1）

## How

各条を 1 度ずつ取得し、道具が逐語で返した片だけを置いた（`add_law_snapshot.py`）。ヘッダに取得の日時 (UTC)・URL・取得した条・本文の sha256 を書いてある。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く節（§18 の行・jurisdictions）を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。
