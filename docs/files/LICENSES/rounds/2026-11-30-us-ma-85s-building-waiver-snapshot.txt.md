---
file: LICENSES/rounds/2026-11-30-us-ma-85s-building-waiver-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-11-30-us-ma-85s-building-waiver-snapshot.txt

## What

Massachusetts General Laws, chapter 231, section 85S の section 85S を 2026-11-30 に search_service の検索結果が返した公式ページの索引で照合した結果（ChatGPT-legal-review）。バイト単位の写しではない。

## Why

採用者向けの書面による放棄の案内が省略していた、条文自身が参照する建物不可分美術の放棄擬制例外を戻す。（当てる条: ACD-1.4 Sections 12.1, 12.2 (ACD-1.5 draft Sections 2.5, 2.6)）

この索引取得の注記では、作品を大きく損なわずに撤去できない場合の例外と、建物所有者が明示的な留保に署名し設置前に記録する場合を区別している。著作者による通常の放棄書面との混同を避け、どの当事者の書面を探すべきかを示せる。例外の詳細は逐語の引用ではなく注記にある。 [保存した該当箇所](../../../../LICENSES/rounds/2026-11-30-us-ma-85s-building-waiver-snapshot.txt#L13-L17)・[ACD-1.4 §12.1](../../../../LICENSES/ACD-1.4.txt#L535)

## How

公式ページの索引から指定の条を読み、短い逐語片と、要約と明示した注記を置いた。直接のページ取得は timeout だった（`add_law_snapshot.py`）。ヘッダに取得の日時 (UTC)・URL・取得した条・本文の sha256 を書いてある。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く節（§18 の行・jurisdictions）を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。
