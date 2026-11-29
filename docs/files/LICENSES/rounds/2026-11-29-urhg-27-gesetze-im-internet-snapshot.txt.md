---
file: LICENSES/rounds/2026-11-29-urhg-27-gesetze-im-internet-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-29
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-11-29-urhg-27-gesetze-im-internet-snapshot.txt

## What

Gesetz über Urheberrecht und verwandte Schutzrechte (Urheberrechtsgesetz - UrhG), § 27 の § 27 UrhG を 2026-11-29 に WebFetch で取得した結果（portfolio-d7）。バイト単位の写しではない。

## Why

1.5 草案 §2.1 は報酬・徴収金・使用料（remuneration, levy, or royalty）も明け渡すと書くが、ドイツの UrhG 27 条は貸与・公貸の報酬請求権を放棄できず、集中管理団体を通してしか行使できないとする。jurisdictions.md の 2.6 の段が引いていたが写しが無かった（Check 506 の ADVISORY・2026-11-29）。（当てる 1.5 草案の条: §2.1）

## How

各条を 1 度ずつ取得し、道具が逐語で返した片だけを置いた（`add_law_snapshot.py`）。ヘッダに取得の日時 (UTC)・URL・取得した条・本文の sha256 を書いてある。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く節（§18 の行・jurisdictions）を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。
