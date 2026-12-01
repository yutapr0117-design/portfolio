---
file: LICENSES/rounds/2026-11-30-jp-tose-2023-yamato-2001-moral-rights-nonexercise-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-11-30-jp-tose-2023-yamato-2001-moral-rights-nonexercise-snapshot.txt

## What

Japanese court judgments on clauses that waive or promise not to exercise moral rights (courts.go.jp) の 令和3年（ワ）第13311号, 令和5年（ネ）第10073号, 平成11年（ワ）第17262号 を 2026-11-30 に a local Python reader for the PDFs' compressed streams and ToUnicode CMaps (zlib and re only; written 2026-11-30 by portfolio-72) で PDF から手元で抽出した結果（portfolio-72）。バイト単位の写しではない。

## Why

日本で「放棄する」と書いた人格権の条項を裁判所が不行使の合意として読んだ例。§12.2 の不行使の約束（1.5 の 2.5(c)・2.6）が日本で働く向きの裏づけと、その限り（通常の利用に限る・対価のある契約の事案）。（当てる条: ACD-1.4 Sections 12.1, 12.2 (ACD-1.5 draft Sections 2.5, 2.6)）

## How

PDF のテキスト層を a local Python reader for the PDFs' compressed streams and ToUnicode CMaps (zlib and re only; written 2026-11-30 by portfolio-72) で手元で取り出し、改行・柱・頁番号を整理した。モデルを通していない。写しの登録は `add_law_snapshot.py`。ヘッダに取得の日時 (UTC)・URL・取得した条・本文の sha256 を書いてある。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く節（§18 の行・jurisdictions）を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。
