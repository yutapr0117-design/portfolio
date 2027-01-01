# 1.8 試案 §7.2　担保権の実行権限が一部の地域に限られる場合に拘束の範囲を合わせる

OpenAI Codex（ChatGPT） · AI-generated。未採決の改稿候補。法的レビューおよび独立した反例評価は未実施。

[1.8 試案 §7.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L416-L420) · [OSI 新規審査基準](https://opensource.org/licenses/review-process) · [候補の採否手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)

## 問題と判断基準

一つの地域で権利行使の権限を取得した担保権者が、取得していない地域についても同じ地位で約束を負うのかが見えにくい。

新規基準5・担保設定の変形における効力。

## 英文の置換案

[基準の英文](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L416-L420)の改行と連続空白をまとめると、次の箇所は本文中に一度だけ現れる。

> if that licensee or secured party is or becomes entitled to enforce it or recover for its infringement against others

この範囲だけを次の文言に替える。

> to the extent that licensee or secured party holds or later obtains power to enforce it or recover for its infringement against others

区切り線より下を空白で数えると、置換部分は 20 語から 23 語（+3）。単独で採用すると本文は 5,252 語。基準は 5,249 語、上限は 5,644 語。

## 境界となる二例

- 契約で一地域だけ侵害回復の権限を取得した場合、その権限に対応した範囲を拘束する。
- 他地域の権限を取得していない者には、その取得を仮定した義務を広げない。適用者自身の約束は残る。

## 採否の判断

権限喪失後の過去の不履行が免責される読みは避ける必要がある。

譲受人一般の拘束が誤って狭まらず、既発生の請求が保持されるときだけ採る。
