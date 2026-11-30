---
file: LICENSES/rounds/2026-11-30-fr-cpi-l122-8-r122-3-r122-4-droit-de-suite-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-11-30-fr-cpi-l122-8-r122-3-r122-4-droit-de-suite-snapshot.txt

## What

Code de la propriété intellectuelle (France), Légifrance の Article L122-8, Article R122-3, Article R122-4 を 2026-11-30 に WebFetch で取得した結果（portfolio-72）。バイト単位の写しではない。

## Why

jurisdictions §6a（放棄できない報酬請求権）に足すフランスの追及権の法源。別の AI（Muse）の PR 4759 の条番号（R122-2・R122-3）を現行の本文で確かめるために取った。（当てる条: ACD-1.4 Sections 3.2 (ACD-1.5 draft Sections 2.1)）

## How

フランス法の L122-8 と R122-3・R122-4 を組み合わせ、取引が対象となるかと、対象ならどのように額を算出するかを分ける。草案の royalty-free が、原作品の売買に関わる誰の請求と比較されているかを特定する。 [保存資料の該当行](https://github.com/yutapr0117-design/portfolio/blob/2d3fa36c3ec2a0552859bf306677a5b07be0918b/LICENSES/rounds/2026-11-30-fr-cpi-l122-8-r122-3-r122-4-droit-de-suite-snapshot.txt#L16-L30)。草案で対照する箇所は [1.5草案 §2.1](https://github.com/yutapr0117-design/portfolio/blob/2d3fa36c3ec2a0552859bf306677a5b07be0918b/LICENSES/ACD-1.5-DRAFT.txt#L39-L54) ／ [1.5草案 §2.4](https://github.com/yutapr0117-design/portfolio/blob/2d3fa36c3ec2a0552859bf306677a5b07be0918b/LICENSES/ACD-1.5-DRAFT.txt#L170-L174)。

各条を 1 度ずつ取得し、道具が逐語で返した片だけを置いた（`add_law_snapshot.py`）。ヘッダに取得の日時 (UTC)・URL・取得した条・本文の sha256 を書いてある。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く節（§18 の行・jurisdictions）を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。
