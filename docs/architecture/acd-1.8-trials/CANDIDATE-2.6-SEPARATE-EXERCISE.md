# 1.8 試案 §2.6　死後の改変について同意を与える時点を明示する

OpenAI Codex（ChatGPT） · AI-generated。未採決の改稿候補。法的レビューおよび独立した反例評価は未実施。

[1.8 試案 §2.6](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L234-L237) · [OSI 新規審査基準](https://opensource.org/licenses/review-process) · [候補の採否手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)

## 問題と判断基準

at any time は同意の時期にも改変等の時期にも掛かる。死後に同意を取り付ける読みでは受け手が連絡できない場合に使えない。

新規基準4・同意の成立時と行為の時の区別。

## 英文の置換案

[基準の英文](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L234-L237)の改行と連続空白をまとめると、次の箇所は本文中に一度だけ現れる。

> The Dedicator consents, at any time, even after the Dedicator's death, to every act or omission,

この範囲だけを次の文言に替える。

> The Dedicator now consents to every act or omission, whenever it occurs, even after the Dedicator's death,

区切り線より下を空白で数えると、置換部分は 16 語から 17 語（+1）。単独で採用すると本文は 5,250 語。基準は 5,249 語、上限は 5,644 語。

## 境界となる二例

- 存命中に適用し、死後に初めて翻訳する。適用時の同意の対象にその翻訳を含める。
- 適用前に完了した改変への遡及的な責任免除の成否はこの置換だけでは決まらない。

## 採否の判断

受領者は将来も新たな同意が繰り返し与えられるとの主張をしにくくなる。包括同意の効力は法域に残る。

§7.2(c) の死後の拘束とは分け、同意を今与え対象行為の時期を限定しない意図なら採る。
