# 1.8 試案 §2.1　持分放棄による移転先が途中で変わった場合の例外を限定する

OpenAI Codex（ChatGPT） · AI-generated。未採決の改稿候補。法的レビューおよび独立した反例評価は未実施。

[1.8 試案 §2.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L131-L135) · [OSI 新規審査基準](https://opensource.org/licenses/review-process) · [候補の採否手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)

## 問題と判断基準

他の共有者全員が適用することだけを終点とすると、持分の帰属先が変わり、放棄で未参加者に移る危険がなくなっても例外が続き得る。

新規基準3・持分移転を回避する例外の終了時点。

## 英文の置換案

[基準の英文](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L131-L135)の改行と連続空白をまとめると、次の箇所は本文中に一度だけ現れる。

> A co-owner's share is excepted if surrender would pass it to another co-owner, but only until every other co-owner of that right has applied this Dedication to its share or is bound by it under Section 7.2.

この範囲だけを次の文言に替える。

> A co-owner's share is excepted while surrender would pass it to a co-owner whose share is neither dedicated here nor bound under Section 7.2.

区切り線より下を空白で数えると、置換部分は 37 語から 24 語（-13）。単独で採用すると本文は 5,236 語。基準は 5,249 語、上限は 5,644 語。

## 境界となる二例

- 未参加の共有者に持分が帰属する間は放棄を留保する。
- 唯一の帰属先の持分が既に拘束され、別の未参加者には移らないと仮定した場合、留保は続かない。

## 採否の判断

共有者全員の状態だけでなく実際の帰属経路を調べる費用がかかる。複数人への移転なら一人でも未参加の帰属先がある間は留保する。

放棄後の持分が元に戻る読みを生じないことと、§2.2 の許諾に待機を持ち込まないことを条件に判断する。
