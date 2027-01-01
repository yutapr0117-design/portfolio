# 1.8 試案 §6.3　過去に存在しなかった提携を示す虚偽表示も対象に含める

OpenAI Codex（ChatGPT） · AI-generated。未採決の改稿候補。法的レビューおよび独立した反例評価は未実施。

[1.8 試案 §6.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L387-L389) · [OSI 新規審査基準](https://opensource.org/licenses/review-process) · [候補の採否手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)

## 問題と判断基準

提携関係だけが is associated と現在形で書かれる。過去の共同運営を装う虚偽の紹介が、執筆・推薦・承認・資金提供のいずれにも当たらない場合が残る。

新規基準3・時制で変わる不行使の例外。

## 英文の置換案

[基準の英文](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L387-L389)の改行と連続空白をまとめると、次の箇所は本文中に一度だけ現れる。

> the Dedicator authored, endorsed, approved, sponsored or is associated with a work.

この範囲だけを次の文言に替える。

> the Dedicator authored, endorsed, approved or sponsored a work, or was or is associated with it.

区切り線より下を空白で数えると、置換部分は 12 語から 16 語（+4）。単独で採用すると本文は 5,253 語。基準は 5,249 語、上限は 5,644 語。

## 境界となる二例

- 無関係の移植版を以前は共同運営していたと偽る。過去形だけで例外を免れない。
- 実際に共同運営した期間を正確に書き、今は関係がないと示す。真実の表示は例外に繰り入れない。

## 採否の判断

受領者は従来の現在形による狭い読みを失う。虚偽の認定が別途必要である。

§5.4(b) にも連動するので、真実の記述への萎縮が上回れば採らない。後段の通知保持と氏名省略の保護は維持する。
