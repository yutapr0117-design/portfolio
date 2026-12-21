---
file: LICENSES/rounds/2026-12-21-us-scotus-duguid-2021-alito-concurrence-reading-law-150-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-21-us-scotus-duguid-2021-alito-concurrence-reading-law-150-snapshot.txt

## What

Facebook, Inc. v. Duguid, 592 U.S. ___ (2021), No. 19-511 の concurrence を 2026-12-21 18:03:04 UTC に PDF を pdf_text.py (repo) で手元抽出した結果（94cc3c）。この写しは 2026-12-21 に保存した。バイト単位の写しではない。

## Why

1.6 草案 8.1 末文の短縮案 177（PR 10074）の列の末の補語の掛かり —— Hermes の PR 10124 が jurisdictions-2 の段の逆側 (1) に引いた Alito 判事の補足意見の文を、rounds/ で逐語に照らせるようにする。（当てる条: ACD-1.6 draft Sections 8.1）

## How

PDF のテキスト層を pdf_text.py (repo) で手元抽出し、モデルを通さずに片を置いた（`add_law_snapshot.py`）。ヘッダに取得の日時 (UTC)・URL・取得した条・本文の sha256 を書いてある。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く節（§18 の行・jurisdictions）を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。
