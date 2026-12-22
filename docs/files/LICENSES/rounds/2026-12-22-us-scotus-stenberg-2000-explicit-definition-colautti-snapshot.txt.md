---
file: LICENSES/rounds/2026-12-22-us-scotus-stenberg-2000-explicit-definition-colautti-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-22
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-22-us-scotus-stenberg-2000-explicit-definition-colautti-snapshot.txt

## What

Stenberg v. Carhart, 530 U.S. 914 (2000) の Opinion of the Court を 2026-12-22 00:26:30 UTC に PDF を pdf_text.py (repo) で手元抽出した結果（94cc3c）。この写しは 2026-12-22 に保存した。バイト単位の写しではない。

## Why

1.6 草案 1.11 の短縮案 201（定義の文を 2 文に分ける）の割れ —— Hermes の PR 10154 が jurisdictions-2 の段に引いた「means の定義は述べていない意味を外す」準則（Colautti を引く）を、rounds/ で逐語に照らせるようにする。（当てる条: ACD-1.6 draft Sections 1.11）

## How

PDF のテキスト層を pdf_text.py (repo) で手元抽出し、モデルを通さずに片を置いた（`add_law_snapshot.py`）。ヘッダに取得の日時 (UTC)・URL・取得した条・本文の sha256 を書いてある。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く節（§18 の行・jurisdictions）を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。
