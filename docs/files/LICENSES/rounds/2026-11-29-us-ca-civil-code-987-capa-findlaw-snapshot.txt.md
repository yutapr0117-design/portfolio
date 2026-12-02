---
file: LICENSES/rounds/2026-11-29-us-ca-civil-code-987-capa-findlaw-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-29
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-11-29-us-ca-civil-code-987-capa-findlaw-snapshot.txt

## What

California Civil Code § 987 (California Art Preservation Act) の Cal. Civ. Code § 987 を 2026-11-29 に WebFetch で取得した結果（portfolio-d7）。バイト単位の写しではない。

## Why

人格権の放棄と不行使の約束（1.5 草案 §2.5・§2.6・1.4 の §12）に当たる米国の州法。美術作品について毀損・改変・破壊の禁止と氏名表示の権利を与え、死後 50 年目まで存続し、著作者が署名した明示の書面でしか放棄できない（(h)(1) の場合を除く）。別の AI の PR（Muse・PR 4320・4321・4317）が review-responses-clauses・FAQ・ADOPTING で引いたが写しが無かった（Check 506 の ADVISORY・2026-11-29）。公式の頁は 403 で、第三者の FindLaw の写しから取った。（当てる 1.5 草案の条: §2.5, §2.6）

保存された第三者版で(c)(1)が対象とするのは fine art の物理的損壊等で、(g)(3)の明示書面と署名には(h)(1)への例外参照がある。ソフトウェアやデジタル複製へこの例を用いるには、まず対象作品・行為・未収録の例外を確認する必要がある。 [保存した該当箇所](../../../../LICENSES/rounds/2026-11-29-us-ca-civil-code-987-capa-findlaw-snapshot.txt#L15-L25)・[ACD-1.4 §12.1](../../../../LICENSES/ACD-1.4.txt#L535)

## How

各条を 1 度ずつ取得し、道具が逐語で返した片だけを置いた（`add_law_snapshot.py`）。ヘッダに取得の日時 (UTC)・URL・取得した条・本文の sha256 を書いてある。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く節（§18 の行・jurisdictions）を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。
