---
file: LICENSES/rounds/2026-11-30-uk-pfizer-v-moderna-2024-ewhc-1648-paras-10-14-24-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-11-30-uk-pfizer-v-moderna-2024-ewhc-1648-paras-10-14-24-snapshot.txt

## What

Pfizer Inc & Anor v ModernaTX Inc [2024] EWHC 1648 (Pat) (The National Archives, Find Case Law) の paragraphs 10, 14 and 24 を 2026-11-30 に WebFetch で取得した結果（portfolio-72）。バイト単位の写しではない。

## Why

FAQ A35（Muse の PR 4887）が引く Moderna の不行使の言明の事案のうち、我々が読めた段（10・14・24）を写しに当てるために取った。183・186・197 は読めていない。（当てる条: ACD-1.4 Sections 2.2, 5.1 (ACD-1.5 draft Sections 2.5, 5.4, 7.1)）

## How

Pfizer v Moderna の当事者が前提とした期間・対象者と、相手方が誓約を信頼したかについての訴訟上の立場を特定する。抜粋に出た主張を裁判所の最終判断と取り違えず、草案 §5.3 の検討に使える。 [保存資料の該当行](https://github.com/yutapr0117-design/portfolio/blob/2d3fa36c3ec2a0552859bf306677a5b07be0918b/LICENSES/rounds/2026-11-30-uk-pfizer-v-moderna-2024-ewhc-1648-paras-10-14-24-snapshot.txt#L13-L19)。草案で対照する箇所は [1.5草案 §2.5](https://github.com/yutapr0117-design/portfolio/blob/2d3fa36c3ec2a0552859bf306677a5b07be0918b/LICENSES/ACD-1.5-DRAFT.txt#L176-L194) ／ [1.5草案 §5.3](https://github.com/yutapr0117-design/portfolio/blob/2d3fa36c3ec2a0552859bf306677a5b07be0918b/LICENSES/ACD-1.5-DRAFT.txt#L268-L270)。 [発行元の資料](https://caselaw.nationalarchives.gov.uk/ewhc/pat/2024/1648)。

各条を 1 度ずつ取得し、道具が逐語で返した片だけを置いた（`add_law_snapshot.py`）。ヘッダに取得の日時 (UTC)・URL・取得した条・本文の sha256 を書いてある。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く節（§18 の行・jurisdictions）を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。
