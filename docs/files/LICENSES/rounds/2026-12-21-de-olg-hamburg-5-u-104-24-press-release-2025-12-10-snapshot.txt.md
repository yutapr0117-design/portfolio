---
file: LICENSES/rounds/2026-12-21-de-olg-hamburg-5-u-104-24-press-release-2025-12-10-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-21-de-olg-hamburg-5-u-104-24-press-release-2025-12-10-snapshot.txt

## What

Hanseatisches Oberlandesgericht Hamburg, Gerichtspressestelle (5 U 104/24) — the court's press release, not the judgment の Pressemitteilung vom 10. Dezember 2025 を 2026-12-20 11:58:58 UTC に PDF を pdf_text.py --per-font (repo) で手元抽出した結果（portfolio-94cc）。この写しは 2026-12-21 に保存した。バイト単位の写しではない。

## Why

jurisdictions-sources.md §9a の独語の 3 句の一次資料（判決ではなく裁判所の press release）。（当てる条: ACD-1.6 draft Sections 3.1）

## How

PDF のテキスト層を pdf_text.py --per-font (repo) で手元抽出し、モデルを通さずに片を置いた（`add_law_snapshot.py`）。ヘッダに取得の日時 (UTC)・URL・取得した条・本文の sha256 を書いてある。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く節（§18 の行・jurisdictions）を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。
