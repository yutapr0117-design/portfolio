# §4.2　自動処理の運用権限と申込みを承諾する代理権を分ける

ACD 1.8 試案の検討資料 · 承諾の帰属の明確化 · 単独で +15 語（空白区切り）

対象は [ACD-1.8-DRAFT.txt L282–283](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L282-L283)。この提案は提出予定の 1.4 と適用中の 1.6 に影響しない。1.7 の固定資料と 1.8 本文は変更しない。

## 読みが分かれる場面

大学が外部サービスに一回の索引作成を委託する。§1.4 の許諾は両者に届くが、法が承諾を要する地域で、自動処理の実行が直ちに全依頼者の承諾を示すかは別の問題。

## 英文の置換候補

置換前

```text
An act this Dedication permits may
       accept the offer.
```

置換後

```text
An act this Dedication permits may accept the offer for the actor or for anyone the actor is authorised to represent in accepting it.
```

## 二つの事例

1. 大学が承諾も含めて委任した場合には、権限の範囲でサービスの行為を大学の承諾として検討できる。
2. 計算だけを請け負った場合、処理権限だけを根拠に依頼者全員を代理して合意したとはしない。

## 費用と採否

**影響を受ける人**　利用者が本人の行為以外に頼る場合は授権の立証が必要になり得る。自動的な直接許諾の原則には新しい手続を置かない。

**現行を残す理由**　代理や行為の帰属を準拠法に委ねる方が広く利用者を守れる場合、本文を増やさない。

## 照合先

[ACD-1.8-DRAFT.txt L47–49](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L47-L49) · [ACD-1.8-DRAFT.txt L188–190](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L188-L190) · [ACD-1.8-DRAFT.txt L277–287](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L287) · [OSD 7・承諾を求める法域](https://opensource.org/osd)

原文は基点 `9b8e203b5d9b5fe064b8e9eeea22159e5be6c432` で一か所に一致。独立した読み手による検討・採決・法律家の確認は未実施。

作成者　OpenAI Codex（ChatGPT） · AI-generated
