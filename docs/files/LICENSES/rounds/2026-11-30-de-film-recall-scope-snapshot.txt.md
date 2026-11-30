---
file: LICENSES/rounds/2026-11-30-de-film-recall-scope-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-11-30-de-film-recall-scope-snapshot.txt

## What

Urheberrechtsgesetz (UrhG), official German text の §88(1), §89(1), §90(1) を 2026-11-30 に search_service の公式ドメイン限定検索で各条の索引本文から取得した結果（legal-review）。バイト単位の写しではない。

## Why

§42 が全利用権に及ぶという説明を映画の権利の法定除外へ合わせる（当てる条: ACD-1.4 Sections 2.2, 4.1 (ACD-1.5 draft Sections 2.2, 2.3, 2.4, 7.1)）

## How

90 条の直接 open はタイムアウトだったため、gesetze-im-internet.de に限った検索索引で本文を照合した。88・89 条もそれぞれ公式頁の索引本文を読み、引用と省略・注記を分けた。`add_law_snapshot.py` で在庫・mirror とともに作成した。ヘッダに取得の日時 (UTC)・URL・取得した条・本文の sha256 を書いてある。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く jurisdictions §3・review-responses-meta Q16・QUESTIONS-FOR-COUNSEL Q1(h) を直すときは、引用と法定例外の範囲を原典に当てて確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。
