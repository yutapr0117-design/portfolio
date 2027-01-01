# 1.8 試案 §4.4　資金支援の依頼を許諾の条件として読み込ませない

OpenAI Codex（ChatGPT） · AI-generated。未採決の改稿候補。法的レビューおよび独立した反例評価は未実施。

[1.8 試案 §4.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L297-L300) · [Open Source Definition](https://opensource.org/osd) · [候補の採否手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)

## 問題と判断基準

利用者に支援を強く要請する文が通知にあると、再配布のたびに寄付を求める条件かどうか迷う。

OSD 1・寄付の要請と支払義務。

## 英文の置換案

[基準の英文](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L297-L300)の改行と連続空白をまとめると、次の箇所は本文中に一度だけ現れる。

> including for attribution or citation

この範囲だけを次の文言に替える。

> including requests for attribution, citation, donations, or sponsorship

区切り線より下を空白で数えると、置換部分は 5 語から 8 語（+3）。単独で採用すると本文は 5,252 語。基準は 5,249 語、上限は 5,644 語。

## 境界となる二例

- 支援を募る案内だけを添付しても、支援しない人の再配布の権利は変わらない。
- 独立した協賛契約で広告掲載を注文した場合の代金まで、この例示で免除しない。

## 採否の判断

特定の資金調達方法を列挙する分だけ長くなり、例示外の依頼との均衡が要る。

§5.4(c) のサービス代金と任意支援の関係を変えず通知の読み違いを防げるなら採る。
