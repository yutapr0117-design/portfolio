# §5.4　決済代行会社が回収する正規料金は誰のサービスか

ACD 1.8 の未採択案。比較元は [PR #22414 の作業稿](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)（5684b8d57c）です。提出対象の 1.4 には読み込みません。

[L337-339](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L337-L339) · [L300-304](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L300-L304) · [L345-358](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L345-L358)

## 読みが分かれる場面

§5.4(c) の of the Dedicator はサービスの提供者を示しますが、代金を受領する者も同一でなければならないかは明記しません。

献呈者のサポート料を決済会社に支払う。決済会社が同じ画面で自分の名で「利用許諾の更新料」も求めた。

## 置換する英文

現行（比較元）

> a payment You agreed to make for a copy that the Dedicator provides or for a service of the Dedicator, in either case not for permission to use the Work; or

候補（空白区切り 31 語 → 30 語、差 -1 語）

> a payment You agreed to make to the Dedicator or its collection agent for a copy or service the Dedicator provides, excluding payment for permission to use the Work; or

## 反例と採否

代理受領にしただけなら例外に残す。利用の許可を買わせる金額は外す。決済会社自身が約束に拘束されるかは別に調べる。

**不利益と残る問い**　代金債権の譲受人は代理人でない場合がある。通常の債権譲渡まで外す費用が大きければ見送る。別契約の効力は決めない。

作成者 OpenAI Codex (ChatGPT) · AI-generated。独立した読みと採決は未実施。
