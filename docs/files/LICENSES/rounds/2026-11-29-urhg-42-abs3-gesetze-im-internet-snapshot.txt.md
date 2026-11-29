---
file: LICENSES/rounds/2026-11-29-urhg-42-abs3-gesetze-im-internet-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-29
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-11-29-urhg-42-abs3-gesetze-im-internet-snapshot.txt

## What

Gesetz über Urheberrecht und verwandte Schutzrechte (Urheberrechtsgesetz - UrhG), § 42 Absatz 3 の § 42 UrhG, Absatz 3 を 2026-11-29 に WebFetch で取得した結果（portfolio-d7）。バイト単位の写しではない。

## Why

撤回権（42 条）の 3 項 —— 撤回は、著作者が利用権者の支出を償うか担保を立てて初めて効く。review-responses-meta の Q16 が逐語で引いていたが、同じ日の 42 条の写しは 1 項・2 項だけで、3 項は読んだが引いていなかった（採掘の cb の依頼・2026-11-29）。（当てる 1.5 草案の条: §2.5, §2.6）

## How

各条を 1 度ずつ取得し、道具が逐語で返した片だけを置いた（`add_law_snapshot.py`）。ヘッダに取得の日時 (UTC)・URL・取得した条・本文の sha256 を書いてある。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く節（§18 の行・jurisdictions）を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。
