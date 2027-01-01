# 1.8 試案 §7.5　特許本体を残して過去の侵害請求だけを譲る場合の留保を明記する

OpenAI Codex（ChatGPT） · AI-generated。未採決の改稿候補。法的レビューおよび独立した反例評価は未実施。

[1.8 試案 §7.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L440-L446) · [OSI 新規審査基準](https://opensource.org/licenses/review-process) · [候補の採否手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)

## 問題と判断基準

特許を保有したまま既発生の請求だけを処分できると仮定する。現在の行使権に過去分の金銭請求が含まれない読みでは §7.5 を外れ得る。

新規基準6・分離して処分できる請求の引継ぎ。

## 英文の置換案

[基準の英文](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L440-L446)の改行と連続空白をまとめると、次の箇所は本文中に一度だけ現れる。

> a right to enforce one,

この範囲だけを次の文言に替える。

> a right to enforce one, a separately transferable claim for past infringement of one by conduct after this Dedication was applied,

区切り線より下を空白で数えると、置換部分は 5 語から 21 語（+16）。単独で採用すると本文は 5,265 語。基準は 5,249 語、上限は 5,644 語。

## 境界となる二例

- 適用後の対象行為についての請求だけを後で譲渡する。切り離しても効力を留保して処分する約束が及ぶ。
- §2.5(b) が扱わない特許や、侵害に基づかない物品代金の未収金は含めない。

## 採否の判断

受領者が後に債権を買えば §7.2(b) により拘束を受け得る。個別譲渡の可否は法域の判断に残る。

適用前から継続する行為を区分できるかを確認し、過去分の請求を個別に処分できる法域での必要性が認められる場合に採る。
