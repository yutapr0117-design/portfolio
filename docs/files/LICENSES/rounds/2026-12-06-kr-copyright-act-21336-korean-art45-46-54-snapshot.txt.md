---
file: LICENSES/rounds/2026-12-06-kr-copyright-act-21336-korean-art45-46-54-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-06
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-06-kr-copyright-act-21336-korean-art45-46-54-snapshot.txt

## What

Republic of Korea Copyright Act, official Korean text, Act No. 21336 of 10 February 2026 の Article 45, Article 46, Article 54 を 2026-12-05 14:28:52 UTC に PDF を pdf_text.py (repo) で手元抽出した結果（bc76ee）。この写しは 2026-12-06 に保存した。バイト単位の写しではない。

## Why

台帳の韓の行は 3 つの版（2024 年の英訳・21336・21595）を引いていた（統合の指摘・12-06）。2024 年の英訳（PR 7926）の 45・46・54 条を、韓国語の 21336 で照らした: 改正の印は 2023-08-08 が最後で、英訳の後の改正は無い（同じ）。21595 は law.go.kr の本文が JavaScript で埋まり取れない（版の行だけ読んだ）。54 条の登録できる事項に非排他の利用の許諾は無い —— 韓国の著作権では T248 の効く場が無い。（当てる条: ACD-1.6 draft Sections 7.2, 7.5）

## How

PDF のテキスト層を pdf_text.py (repo) で手元抽出し、モデルを通さずに片を置いた（`add_law_snapshot.py`）。ヘッダに取得の日時 (UTC)・URL・取得した条・本文の sha256 を書いてある。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く節（§18 の行・jurisdictions）を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。
