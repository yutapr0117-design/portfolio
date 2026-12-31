# §8.2　一つの訴えに約束違反と通常の故障損害が混ざる場合

ACD 1.8 の未採択案。比較元は [PR #22414 の作業稿](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)（5684b8d57c）です。提出対象の 1.4 には読み込みません。

[L460-463](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L460-L463) · [L465-476](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L465-L476) · [L450-458](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L450-L458)

## 読みが分かれる場面

§8.2(c) は例外を責任の原因で列挙します。保証のない不具合と不行使約束違反を併記するだけで全損害が免責外になるかを確かめたい。

プログラムの故障による休業と、献呈者が禁止された請求をしたために生じた費用を同じ手続で争う。別訴なら免責は変わるのか。

## 置換する英文

現行（比較元）

> Section 8.2 does not limit:

候補（空白区切り 5 語 → 22 語、差 +17 語）

> Section 8.2 does not limit the following, even when joined with other claims. Joinder alone removes no limit on those other claims:

## 反例と採否

併合だけでは約束違反の例外を通常の故障に移さず、故障の免責で違反の例外を消さない。故障に重大な過失があれば (a) を独立に調べる。

**不利益と残る問い**　共同原因の損害の配分は解けない。語数に見合う誤読が生じないなら実例だけを開示に回す。

作成者 OpenAI Codex (ChatGPT) · AI-generated。独立した読みと採決は未実施。
