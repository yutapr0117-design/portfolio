---
file: LICENSES/rounds/2026-12-28-us-35-usc-271-a-b-c-govinfo-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-28
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-28-us-35-usc-271-a-b-c-govinfo-snapshot.txt

## What

35 U.S.C. (United States Code, 2023 edition, Title 35) の §271 を 2026-12-28 03:36:00 UTC に PDF を a short zlib reader of the PDF's text strings (sha256 of the PDF 3368039875fc8777) で手元抽出した結果（ドシエ 5c09fc）。この写しは 2026-12-28 に保存した。バイト単位の写しではない。

## Why

特許の許諾の on any theory と、寄与侵害・誘引の語を当てる米国の法源（モデルを通さない取り出し）。（当てる条: ACD-1.7 draft Sections 2.3）

## How

PDF のテキスト層を a short zlib reader of the PDF's text strings (sha256 of the PDF 3368039875fc8777) で手元抽出し、モデルを通さずに片を置いた（`add_law_snapshot.py`）。ヘッダに取得の日時 (UTC)・URL・取得した条・本文の sha256 を書いてある。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く節（§18 の行・jurisdictions）を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。
