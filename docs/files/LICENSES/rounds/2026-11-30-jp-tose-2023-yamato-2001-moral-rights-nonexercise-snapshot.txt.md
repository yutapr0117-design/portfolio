---
file: LICENSES/rounds/2026-11-30-jp-tose-2023-yamato-2001-moral-rights-nonexercise-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-11-30-jp-tose-2023-yamato-2001-moral-rights-nonexercise-snapshot.txt

## What

Japanese court judgments on clauses that waive or promise not to exercise moral rights (courts.go.jp) の 令和3年（ワ）第13311号, 令和5年（ネ）第10073号, 平成11年（ワ）第17262号 を 2026-11-30 に WebFetch で取得した結果（portfolio-72）。バイト単位の写しではない。

## Why

日本で「放棄する」と書いた人格権の条項を裁判所が不行使の合意として読んだ例。§12.2 の不行使の約束（1.5 の 2.5(c)・2.6）が日本で働く向きの裏づけと、その限り（通常の利用に限る・対価のある契約の事案）。（当てる条: ACD-1.4 Sections 12.1, 12.2 (ACD-1.5 draft Sections 2.5, 2.6)）

## How

トーセ事件の契約相手・約定と、ヤマト事件で留保された利用態様を対照する。「不行使合意が認められた」と書く場合、対象作品、誰に対する合意か、どの行為に及ぶかを併記して草案と比較できる。 [保存資料の該当行](https://github.com/yutapr0117-design/portfolio/blob/2d3fa36c3ec2a0552859bf306677a5b07be0918b/LICENSES/rounds/2026-11-30-jp-tose-2023-yamato-2001-moral-rights-nonexercise-snapshot.txt#L15-L25)。草案で対照する箇所は [1.5草案 §2.5](https://github.com/yutapr0117-design/portfolio/blob/2d3fa36c3ec2a0552859bf306677a5b07be0918b/LICENSES/ACD-1.5-DRAFT.txt#L176-L194) ／ [1.5草案 §2.6](https://github.com/yutapr0117-design/portfolio/blob/2d3fa36c3ec2a0552859bf306677a5b07be0918b/LICENSES/ACD-1.5-DRAFT.txt#L196-L200)。 [発行元の資料](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-92550.pdf)。

各条を 1 度ずつ取得し、道具が逐語で返した片だけを置いた（`add_law_snapshot.py`）。ヘッダに取得の日時 (UTC)・URL・取得した条・本文の sha256 を書いてある。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く節（§18 の行・jurisdictions）を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。
