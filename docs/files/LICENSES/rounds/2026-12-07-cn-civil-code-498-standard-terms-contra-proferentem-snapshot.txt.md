---
file: LICENSES/rounds/2026-12-07-cn-civil-code-498-standard-terms-contra-proferentem-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-07
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-07-cn-civil-code-498-standard-terms-contra-proferentem-snapshot.txt

## What

中华人民共和国民法典（2020 年 5 月 28 日採択・2021 年 1 月 1 日施行） の 第四百九十八条 を 2026-12-07 03:26:31 UTC に PDF を pdf_text.py (repo) で手元抽出した結果（bc76ee）。この写しは 2026-12-07 に保存した。バイト単位の写しではない。

## Why

台帳 LH-13（2 回目の席 4 M2）は「作成者に不利な解釈の強行 —— 中 498 条・写しは無い」と書いていた。約款は通常の理解で解し、二通り以上に読めれば提供した側に不利に、約款と個別の条項が食い違えば個別の条項による。ACD を約款と読めば、割れる所は受け手に有利に解され、9.1 と同じ向き（有利）。逆側: 8.1・8.2 の免責の語は狭く解される。（当てる条: ACD-1.6 draft Sections 8.1, 8.2, 9.1）

## How

PDF のテキスト層を pdf_text.py (repo) で手元抽出し、モデルを通さずに片を置いた（`add_law_snapshot.py`）。ヘッダに取得の日時 (UTC)・URL・取得した条・本文の sha256 を書いてある。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く節（§18 の行・jurisdictions）を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。
