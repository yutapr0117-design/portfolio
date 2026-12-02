---
file: LICENSES/rounds/2026-11-30-eu-directive-2001-29-art-5-2-fair-compensation-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-11-30-eu-directive-2001-29-art-5-2-fair-compensation-snapshot.txt

## What

Directive 2001/29/EC of the European Parliament and of the Council of 22 May 2001 on the harmonisation of certain aspects of copyright and related rights in the information society (as adopted; legislation.gov.uk PDF) の Article 5(2) を 2026-11-30 に pdf_text.py (repo) で PDF から手元で抽出した結果（portfolio-72）。バイト単位の写しではない。

## Why

jurisdictions §6a と 1.4 の逐条 §3.2 が「私的複製の補償金は別の指令の問題で、原典を読んでいない」と書いていた穴を、5 条 2 項 (a)(b) の語で閉じるために取った。（当てる条: ACD-1.4 Sections 3.2 (ACD-1.5 draft Sections 2.1)）

資料が収める第5条2項(a)(b)の例外には権利者への公正な補償が条件として付く。抜粋は著作者個人が事前に補償請求を放棄できるかを答えていない。ACD §3.2 の報酬請求を例示するときは、その次の問いを残せる。 [保存した該当箇所](../../../../LICENSES/rounds/2026-11-30-eu-directive-2001-29-art-5-2-fair-compensation-snapshot.txt#L13-L17)・[ACD-1.4 §3.2](../../../../LICENSES/ACD-1.4.txt#L210)

## How

PDF のテキスト層を pdf_text.py (repo) で手元で取り出し、改行・柱・頁番号を整理した。モデルを通していない。写しの登録は `add_law_snapshot.py`。ヘッダに取得の日時 (UTC)・URL・取得した条・本文の sha256 を書いてある。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く節（§18 の行・jurisdictions）を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。
