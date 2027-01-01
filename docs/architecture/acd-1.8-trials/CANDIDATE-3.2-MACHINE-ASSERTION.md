# 1.8 試案 §3.2　機械生成部分での権利保有の表明と不行使の約束を混同させない

OpenAI Codex（ChatGPT） · AI-generated。未採決の改稿候補。法的レビューおよび独立した反例評価は未実施。

[1.8 試案 §3.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L261-L265) · [OSI 新規審査基準](https://opensource.org/licenses/review-process) · [候補の採否手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)

## 問題と判断基準

権利の有無を表明しない文に続く asserts none は、法的請求をしない独立した約束とも読める。§2.5 が設けた個別の限定を飛ばす危険がある。

新規基準4・assert の二つの意味。

## 英文の置換案

[基準の英文](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L261-L265)の改行と連続空白をまとめると、次の箇所は本文中に一度だけ現れる。

> and asserts none in it.

この範囲だけを次の文言に替える。

> and makes no claim here that the Dedicator holds such a right.

区切り線より下を空白で数えると、置換部分は 5 語から 12 語（+7）。単独で採用すると本文は 5,256 語。基準は 5,249 語、上限は 5,644 語。

## 境界となる二例

- 生成された部分に権利があると後に判明しても、§2 の許諾と不行使の射程を検討する。
- 生成された文に現れた他者の商標にまで、この一文で一律の不行使を約束したとは読まない。

## 採否の判断

現行文を独立の不行使と読む受領者には保護の縮小となり得る。

§2.5 で救われない具体的な請求が一つでもあるなら縮小を明記して再審議し、単なる明確化として採用しない。
