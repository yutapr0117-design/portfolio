---
file: LICENSES/rounds/2026-11-30-eu-directive-2001-84-resale-right-art-1-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-11-30-eu-directive-2001-84-resale-right-art-1-snapshot.txt

## What

Directive 2001/84/EC of the European Parliament and of the Council of 27 September 2001 on the resale right for the benefit of the author of an original work of art (as adopted; legislation.gov.uk PDF) の Article 1 を 2026-11-30 に WebFetch で取得した結果（portfolio-72）。バイト単位の写しではない。

## Why

jurisdictions §6a のフランスの追及権の段で、L122-8 の inaliénable が報酬の事前の放棄も封じるかを、L122-8 が実装する EU 指令の 1 条 1 項の語で確かめるために取った。（当てる条: ACD-1.4 Sections 3.2 (ACD-1.5 draft Sections 2.1)）

## How

美術の原作品の再販売について指令2001/84の1条が規定する権利・放棄の扱いを読み、デジタル画像のコピーを渡す事例と分ける。単に同じ作品を扱ったという理由で両者に同じ報酬を想定しない。 [保存資料の該当行](https://github.com/yutapr0117-design/portfolio/blob/2d3fa36c3ec2a0552859bf306677a5b07be0918b/LICENSES/rounds/2026-11-30-eu-directive-2001-84-resale-right-art-1-snapshot.txt#L13-L16)。草案で対照する箇所は [1.5草案 §1.6](https://github.com/yutapr0117-design/portfolio/blob/2d3fa36c3ec2a0552859bf306677a5b07be0918b/LICENSES/ACD-1.5-DRAFT.txt#L83-L90) ／ [1.5草案 §2.1](https://github.com/yutapr0117-design/portfolio/blob/2d3fa36c3ec2a0552859bf306677a5b07be0918b/LICENSES/ACD-1.5-DRAFT.txt#L39-L54)。 [発行元の資料](https://eur-lex.europa.eu/eli/dir/2001/84/oj)。

各条を 1 度ずつ取得し、道具が逐語で返した片だけを置いた（`add_law_snapshot.py`）。ヘッダに取得の日時 (UTC)・URL・取得した条・本文の sha256 を書いてある。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く節（§18 の行・jurisdictions）を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。
