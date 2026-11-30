---
file: LICENSES/rounds/2026-11-30-fr-cass-05-15472-name-omission-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-11-30-fr-cass-05-15472-name-omission-snapshot.txt

## What

Cour de cassation, premiere chambre civile, 12 juillet 2006, pourvoi 05-15.472 の 05-15.472 を 2026-11-30 に search_service の公式ドメイン検索 で取得した結果（legal-review）。バイト単位の写しではない。

## Why

フランスの氏名の尊重の権利と、ACDの虚偽帰属だけを対象にした除外の射程を分ける。（当てる条: ACD-1.4 Sections 10.2, 11.3, 12.5 (ACD-1.5 draft Sections 4.2, 6.3, 6.5)）

## How

公式判決全文を返す検索結果から、氏名省略についての短い逐語と、明示した要約・取得の限界を記録した（`add_law_snapshot.py`）。直接 open は Légifrance が 403、裁判所が JavaScript/cookie 頁だったため、直接ダウンロードしたとは扱わない。ヘッダに取得日・URL・範囲・本文の sha256 を書いてある。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く節（§18 の行・jurisdictions）を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。
