# 1.8 試案 §9.2　一部無効を切り離す効果を他の条項の有効性保証に広げない

OpenAI Codex（ChatGPT） · AI-generated。未採決の改稿候補。法的レビューおよび独立した反例評価は未実施。

[1.8 試案 §9.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L495-L500) · [OSI 新規審査基準](https://opensource.org/licenses/review-process) · [候補の採否手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)

## 問題と判断基準

残部が世界中で完全に有効との断定は、一つの判断が波及しないことと、別の原因による無効が起こらないことを混同させる。

新規基準3・各法域で別々に生じる無効事由。

## 英文の置換案

[基準の英文](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L495-L500)の改行と連続空白をまとめると、次の箇所は本文中に一度だけ現れる。

> The rest remains fully effective everywhere.

この範囲だけを次の文言に替える。

> The decision alone changes nothing else here or in any other jurisdiction.

区切り線より下を空白で数えると、置換部分は 6 語から 12 語（+6）。単独で採用すると本文は 5,255 語。基準は 5,249 語、上限は 5,644 語。

## 境界となる二例

- ある国で同意の一部が効力を欠いても、そのことだけで他国の著作権許諾に変更を及ぼさない。
- 別の国で別の理由から同じ条項が無効とされる余地は閉じない。

## 採否の判断

切り離しの積極的な効力を短く表す分、直前の更正と分離の規定を続けて読む必要がある。

§8.1 の無保証と整合し、§2.7 の各許諾の独立性も落とさない場合に採る。
