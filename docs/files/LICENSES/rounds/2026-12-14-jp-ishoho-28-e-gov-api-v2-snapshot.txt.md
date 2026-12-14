---
file: LICENSES/rounds/2026-12-14-jp-ishoho-28-e-gov-api-v2-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-14
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-14-jp-ishoho-28-e-gov-api-v2-snapshot.txt

## What

意匠法（昭和三十四年法律第百二十五号） の 第二十八条 を 2026-12-14 05:12:01 UTC に WebFetch で取得した結果（bc76ee）。この写しは 2026-12-14 に保存した。バイト単位の写しではない。

## Why

同じオーナーの依頼を受け、台帳 LH-124 が「写しが無い」としていた意匠法 28 条（通常実施権・3 項の特許法の準用）を写しにする。（当てる条: ACD-1.6 draft Sections 1.12, 2.3）

## How

各条を 1 度ずつ取得し、道具が逐語で返した片だけを置いた（`add_law_snapshot.py`）。ヘッダに取得の日時 (UTC)・URL・取得した条・本文の sha256 を書いてある。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く節（§18 の行・jurisdictions）を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。
