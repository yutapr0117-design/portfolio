---
file: LICENSES/rounds/2026-11-16-eu-product-liability-and-digital-content-foss-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-16
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-11-16-eu-product-liability-and-digital-content-foss-snapshot.txt

## What

EU の新しい製造物責任指令（2024/2853）の第 2 条 2 項（商業活動の外で開発・供給される自由でオープンなソフトウェアには適用しない）・前文 14・第 15 条（契約で責任を制限・排除できない）と、デジタルコンテンツ指令（2019/770）の第 3 条 1 項（価格を払う契約に適用）・第 3 条 5 項 (f)（価格を払わず個人データも限られた目的にしか使わない自由でオープンなソフトウェアは適用外）を、2026-11-16 に WebFetch で取得した結果。バイト単位の写しではない。

## Why

1.4 草案の §13（保証の否認）と §14（責任の制限）は、否認と制限が効くことに頼る。EU では、否認を読む前に、無償の供給者がそもそも責任を負うかを 2 つの指令が決め、両指令で無償・オープンソースのソフトウェアに関する除外の条件は異なる。ドシエはどちらの文も持っていなかった。オーナーの依頼（2026-11-16「法的解釈の不確実性を 5 人で減らし続けて」）の、portfolio-2f の受け持ち（米国と EU の法源）。

取得記録によれば EUR-Lex の取得では本文が返らず、製造物責任指令2条2項は二つの掲載元で一致を確認できたが、前文14・15条ともう一方の指令の文言は各一つの掲載元による。§14.1 の説明を逐語で支えるときは、すべての箇所が二重に確認済みと扱わない。 [保存資料の該当箇所](../../../../LICENSES/rounds/2026-11-16-eu-product-liability-and-digital-content-foss-snapshot.txt#L10-L16)・[ACD-1.4 §14.1](../../../../LICENSES/ACD-1.4.txt#L585)。

## How

無償ソフトを商業活動中に提供する場合と、利用者が個人データを提供する場合を別々に置く。製造物責任指令2条2項とデジタルコンテンツ指令3条5項(f)の入口を取り違えると、免責文を検討すべき事例自体が変わる。 [保存資料の該当行](https://github.com/yutapr0117-design/portfolio/blob/2d3fa36c3ec2a0552859bf306677a5b07be0918b/LICENSES/rounds/2026-11-16-eu-product-liability-and-digital-content-foss-snapshot.txt#L25-L56)。草案で対照する箇所は [1.5草案 §8.1](https://github.com/yutapr0117-design/portfolio/blob/2d3fa36c3ec2a0552859bf306677a5b07be0918b/LICENSES/ACD-1.5-DRAFT.txt#L362-L369) ／ [1.5草案 §8.2](https://github.com/yutapr0117-design/portfolio/blob/2d3fa36c3ec2a0552859bf306677a5b07be0918b/LICENSES/ACD-1.5-DRAFT.txt#L371-L382)。 [発行元の資料](https://eur-lex.europa.eu/eli/dir/2024/2853/oj)。

EUR-Lex は道具に空の頁を返したので、EUR-Lex の文ではない。2024/2853 の第 2 条 2 項は 2 つの別の公開元で同じ文を得た。前文 14 と第 15 条、2019/770 の文は 1 つの公開元ずつ。片と片の間は "[...]" で示した。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。EUR-Lex で取り直して比べるまで、逐語として引くときはこの限界を併記する。指令は加盟国の国内法への置き換えを要する。どちらの指令も ACD を扱っていない。ACD がソフトウェア以外も覆う部分（データ・文書）が「自由でオープンなソフトウェア」に当たるかは、指令の文からは決まらない。

## Change impact

この写しを引く THIRD §18 の §13・§14 の当て、`jurisdictions.md` の EU の節、法律家への問い 9 を直すときは、ここの番号の片を取り直して確かめる。

## Audience-specific notes

- **監査人**: 「商業活動の過程」の範囲は前文 14 が例を挙げるが、Dedicator が会社である場合の線は指令の文からは引けない。
