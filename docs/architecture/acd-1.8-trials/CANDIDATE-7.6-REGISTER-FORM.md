# 1.8 試案 §7.6　登録用の署名に新たな権原保証を抱き合わせない

OpenAI Codex（ChatGPT） · AI-generated。未採決の改稿候補。法的レビューおよび独立した反例評価は未実施。

[1.8 試案 §7.6](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L448-L452) · [OSI 新規審査基準](https://opensource.org/licenses/review-process) · [候補の採否手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)

## 問題と判断基準

公開登録の書式に権利の完全保有や他の許諾が存在しないとの保証が入っている場合、署名の約束と §8.1 が異なる方向を向く。

新規基準6・現時点で実行できる登録協力。

## 英文の置換案

[基準の英文](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L448-L452)の改行と連続空白をまとめると、次の箇所は本文中に一度だけ現れる。

> any document that a public register requires to record the requester's licence under Section 2.2 or 2.3.

この範囲だけを次の文言に替える。

> any document a public register requires solely to record the requester's Section 2.2 or 2.3 licence, without additional warranties or grants.

区切り線より下を空白で数えると、置換部分は 17 語から 21 語（+4）。単独で採用すると本文は 5,253 語。基準は 5,249 語、上限は 5,644 語。

## 境界となる二例

- 既存の非独占許諾を確認するだけの記録用書式には、他の要件も満たすなら協力する。
- 未許諾の隣接権の譲渡や追加保証まで求める書式への署名は自動的に約束しない。

## 採否の判断

追加保証を外せない地域の受領者は、登録に必要な協力を得られなくなるコストがある。

保証を除外しても登録目的を満たす代替書式を利用できるかを踏まえ、登録不能の損失が大きければ見送る。
