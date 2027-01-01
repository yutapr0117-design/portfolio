# 1.8 試案 §1.7　前払ロイヤルティ残高の消費を支配の判定に含める

OpenAI Codex（ChatGPT） · AI-generated。未採決の改稿候補。法的レビューおよび独立した反例評価は未実施。

[1.8 試案 §1.7](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L69-L73) · [OSI 新規審査基準](https://opensource.org/licenses/review-process) · [候補の採否手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)

## 問題と判断基準

第三者の特許を再許諾すると前払の使用料残高が減る。追加の現金移動がないため、無償で許諾できるとも読める。

新規基準6・許諾者が負担する外部コスト。

## 英文の置換案

[基準の英文](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L69-L73)の改行と連続空白をまとめると、次の箇所は本文中に一度だけ現れる。

> or incurring a payment to, another person,

この範囲だけを次の文言に替える。

> or incurring a payment to, another person (including by debiting a prepaid royalty balance),

区切り線より下を空白で数えると、置換部分は 7 語から 14 語（+7）。単独で採用すると本文は 5,256 語。基準は 5,249 語、上限は 5,644 語。

## 境界となる二例

- 一件につき残高を取り崩す契約なら支払条件があるものとして §2.3 の支配を判定する。
- 再許諾回数を問わない定額契約では既払額だけで将来の支配を否定しない。

## 採否の判断

受領者は前払分について得られた可能性のある特許許諾を失う。社内の会計処理まで外すと狭すぎる。

第三者との契約で残高が実際に減る例だけを含める意図なら採る。§2.5(b) の不行使は別に検討する。
