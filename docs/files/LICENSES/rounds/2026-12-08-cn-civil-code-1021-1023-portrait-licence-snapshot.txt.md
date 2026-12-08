---
file: LICENSES/rounds/2026-12-08-cn-civil-code-1021-1023-portrait-licence-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-08
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-08-cn-civil-code-1021-1023-portrait-licence-snapshot.txt

## What

中华人民共和国民法典（2020 年 5 月 28 日採択・2021 年 1 月 1 日施行） の 第一千零二十一条, 第一千零二十二条, 第一千零二十三条 を 2026-12-07 03:26:31 UTC に PDF を pdf_text.py (repo) で手元抽出した結果（bc76ee）。この写しは 2026-12-08 に保存した。バイト単位の写しではない。

## Why

3 回目の法域の読みの席が中 民法典 1021〜1022 条を挙げ、写しが rounds/ に無かった（2.6 の同意と人格の側）。肖像の許諾の読みが割れれば肖像権者に有利に、期限の定めが無ければいつでも解除でき、氏名と声に準用する。Work に人の肖像・氏名・声が含まれ、2.6 の同意を肖像の許諾と読まれれば不利。逆側: 2.6 は著作者人格権の同意で肖像権を許諾しない。（当てる条: ACD-1.6 draft Sections 2.6, 6.4）

## How

PDF のテキスト層を pdf_text.py (repo) で手元抽出し、モデルを通さずに片を置いた（`add_law_snapshot.py`）。ヘッダに取得の日時 (UTC)・URL・取得した条・本文の sha256 を書いてある。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く節（§18 の行・jurisdictions）を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。
