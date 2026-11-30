---
file: LICENSES/rounds/2026-11-16-shohisha-keiyaku-ho-2-8-e-gov-api-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-16
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-11-16-shohisha-keiyaku-ho-2-8-e-gov-api-snapshot.txt

## What

消費者契約法 2 条 1〜3 項・8 条 1 項（柱書き・1 号・2 号）・8 条 3 項の条文を、2026-11-16 に e-Gov 法令 API から WebFetch で取得した結果。バイト単位の写しではなく、道具が返した逐語の片の並び。

## Why

1.4 草案の §14.1（T82 の後の責任の制限）に日本の消費者契約法が及ぶかを、事業者と消費者の定義と 8 条（3 項の「軽過失にのみ適用されることを明らかにしていない」条項の無効を含む）で確かめるため。

## How

個人への無償配布でも、まず2条の当事者と消費者契約の要件を確かめる。8条については責任の全部免除と一部免除、軽過失に限る旨の明示を区別して草案 §8.2 と対照する。 [保存資料の該当行](https://github.com/yutapr0117-design/portfolio/blob/2d3fa36c3ec2a0552859bf306677a5b07be0918b/LICENSES/rounds/2026-11-16-shohisha-keiyaku-ho-2-8-e-gov-api-snapshot.txt#L15-L26)。草案で対照する箇所は [1.5草案 §8.2](https://github.com/yutapr0117-design/portfolio/blob/2d3fa36c3ec2a0552859bf306677a5b07be0918b/LICENSES/ACD-1.5-DRAFT.txt#L371-L382)。 [発行元の資料](https://laws.e-gov.go.jp/law/412AC0000000061)。

WebFetch で取得し、先頭に取得の方法と限界を書いた。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。条文であって ACD への判断ではない。§14 が日本でどこまで効くかは問い 9 の領分。

## Change impact

`ACD-1.0.jurisdictions.md` の日本の節がこの写しを引く。直すときは写しを取り直して比べる。

## Audience-specific notes

- **監査人**: 出典で取り直して比べられる。
