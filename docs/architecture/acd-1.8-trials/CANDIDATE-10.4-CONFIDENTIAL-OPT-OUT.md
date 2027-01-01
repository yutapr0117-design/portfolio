# 1.8 試案 §10.4　秘密保持下の寄与で適用の発効日と適用を断る期限を切り分ける

OpenAI Codex（ChatGPT） · AI-generated。未採決の改稿候補。法的レビューおよび独立した反例評価は未実施。

[1.8 試案 §10.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L575-L580) · [OSI 新規審査基準](https://opensource.org/licenses/review-process) · [候補の採否手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)

## 問題と判断基準

秘密保持下の提出だけを公開まで遅らせる規定が、提出時に必要な適用除外の表示期限まで動かすように読める。

新規基準3・公開まで猶予される効力と寄与者の意思表示。

## 英文の置換案

[基準の英文](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L575-L580)の改行と連続空白をまとめると、次の箇所は本文中に一度だけ現れる。

> A Contribution submitted under an obligation of confidence is, for Section 10.2, submitted when

この範囲だけを次の文言に替える。

> For the time of application under Section 10.2 alone, without moving the deadline for an exclusion, a Contribution submitted under an obligation of confidence is submitted when

区切り線より下を空白で数えると、置換部分は 14 語から 27 語（+13）。単独で採用すると本文は 5,262 語。基準は 5,249 語、上限は 5,644 語。

## 境界となる二例

- 秘密の修正を送る時点で適用を断った人は、後に公開してもその意思表示を繰り返す必要がない。
- 初回提出時に何も示さず、公開直前に初めて異議を述べた場合、発効時期の繰下げだけから新しい期限を得ない。

## 採否の判断

公開までに撤回できるとの期待を狭め得る。発効前の権利移転を扱う後段の基準時は独立に確認する。

§1.11 と §10.4 で対象外を示す機会が実際の送信までに保障され、非公開のままなら発効しない場合を保つことが採用条件。
