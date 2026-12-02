---
file: LICENSES/rounds/2026-11-16-minpo-chosakukenho-e-gov-api-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-16
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-11-16-minpo-chosakukenho-e-gov-api-snapshot.txt

## What

日本の民法 527 条・549 条・550 条と著作権法 59 条・60 条・63 条（1〜4 項）・63 条の 2 の条文を、2026-11-16 に e-Gov 法令 API から WebFetch で取得した結果。バイト単位の写しではなく、道具が返した逐語の片の並び。

## Why

1.4 草案の §2.3・§2.2・§8.2・§2.8・§12.2・§12.4 を、日本の条文に当てるため（jurisdictions §2）。

63条3項は既存の利用権を他人に譲渡する場合の著作権者の承諾、63条の2は利用権の第三者への対抗を扱う。再配布先が §4.6 により献呈者から直接許諾を受けたかを問う場合は、元の利用者が持つ利用権を受領者へ譲渡した場合と経路が異なる。 [保存資料の該当箇所](../../../../LICENSES/rounds/2026-11-16-minpo-chosakukenho-e-gov-api-snapshot.txt#L32-L39)・[ACD-1.4 §4.6](../../../../LICENSES/ACD-1.4.txt#L257)。

## How

著作権の譲受人に利用権を対抗する場面では著作権法63条の2を、著作者死亡後の行為を検討する場面では60条を引く。財産権を承継した人と人格的利益の保護に関わる人を区別して草案 §7.2 の各号を読む。 [保存資料の該当行](https://github.com/yutapr0117-design/portfolio/blob/2d3fa36c3ec2a0552859bf306677a5b07be0918b/LICENSES/rounds/2026-11-16-minpo-chosakukenho-e-gov-api-snapshot.txt#L25-L39)。草案で対照する箇所は [1.5草案 §2.6](https://github.com/yutapr0117-design/portfolio/blob/2d3fa36c3ec2a0552859bf306677a5b07be0918b/LICENSES/ACD-1.5-DRAFT.txt#L196-L200) ／ [1.5草案 §7.2](https://github.com/yutapr0117-design/portfolio/blob/2d3fa36c3ec2a0552859bf306677a5b07be0918b/LICENSES/ACD-1.5-DRAFT.txt#L337-L350)。 [発行元の資料](https://laws.e-gov.go.jp/law/345AC0000000048)。

WebFetch で取得し、先頭に取得の方法と限界を書いた。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。条文であって ACD への判断ではない。当て方の読みは jurisdictions §2 に在り、法律家の確認は無い。

## Change impact

`ACD-1.0.jurisdictions.md` の日本の節がこの写しを引く。直すときは写しを取り直して比べる。

## Audience-specific notes

- **監査人**: 出典で取り直して比べられる。
