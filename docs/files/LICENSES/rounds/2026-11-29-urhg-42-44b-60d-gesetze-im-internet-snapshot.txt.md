---
file: LICENSES/rounds/2026-11-29-urhg-42-44b-60d-gesetze-im-internet-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-29
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-11-29-urhg-42-44b-60d-gesetze-im-internet-snapshot.txt

## What

Gesetz über Urheberrecht und verwandte Schutzrechte (Urheberrechtsgesetz - UrhG), §§ 42, 44b, 60d の § 42 UrhG, § 44b UrhG, § 60d UrhG を 2026-11-29 に WebFetch で取得した結果（portfolio-d7）。バイト単位の写しではない。

## Why

人格権の放棄と不行使の約束（1.5 草案 §2.5・§2.6・1.4 の §12）に当たる撤回権（42 条・事前に放棄できず行使を排除できない）と、TDM の留保をしない宣言（1.5 草案 §3.1・1.4 の §6.2・§6.3）に当たる TDM の例外（44b 条・機械可読の留保・60d 条・研究目的）の条文。ドシエは jurisdictions・clause-reference・BOTTLENECKS-B10・QUESTIONS-FOR-COUNSEL でこの 3 条を引いていたが、写しが rounds/ に無かった（Check 506 の ADVISORY・2026-11-29）。（当てる 1.5 草案の条: §2.5, §2.6, §3.1）

## How

UrhG §44b の権利留保と、科学研究を対象にする §60d を対照する。研究機関による利用と一般企業による利用で、草案の留保をしない約束を持ち出す前にどの法定例外を検討するかを明示できる。 [保存資料の該当行](https://github.com/yutapr0117-design/portfolio/blob/2d3fa36c3ec2a0552859bf306677a5b07be0918b/LICENSES/rounds/2026-11-29-urhg-42-44b-60d-gesetze-im-internet-snapshot.txt#L21-L29)。草案で対照する箇所は [1.5草案 §1.10](https://github.com/yutapr0117-design/portfolio/blob/2d3fa36c3ec2a0552859bf306677a5b07be0918b/LICENSES/ACD-1.5-DRAFT.txt#L110-L115) ／ [1.5草案 §3.1](https://github.com/yutapr0117-design/portfolio/blob/2d3fa36c3ec2a0552859bf306677a5b07be0918b/LICENSES/ACD-1.5-DRAFT.txt#L211-L217)。 [発行元の資料](https://www.gesetze-im-internet.de/urhg/__60d.html)。

各条を 1 度ずつ取得し、道具が逐語で返した片だけを置いた（`add_law_snapshot.py`）。ヘッダに取得の日時 (UTC)・URL・取得した条・本文の sha256 を書いてある。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く節（§18 の行・jurisdictions）を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。
