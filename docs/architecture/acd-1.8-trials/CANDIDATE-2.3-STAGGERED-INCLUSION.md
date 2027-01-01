# 1.8 試案 §2.3　分割して取り込んだ寄与で特許の組合せを判定する版を定める

OpenAI Codex（ChatGPT） · AI-generated。未採決の改稿候補。法的レビューおよび独立した反例評価は未実施。

[1.8 試案 §2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L176-L181) · [OSI 新規審査基準](https://opensource.org/licenses/review-process) · [候補の採否手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)

## 問題と判断基準

同じ提出の前半を今月、後半を翌月に採用した場合、後半の組合せにも前半採用時の状態を使うかが不明確になる。

新規基準3・一つの提出を段階的に採用した場合の基準時。

## 英文の置換案

[基準の英文](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L176-L181)の改行と連続空白をまとめると、次の箇所は本文中に一度だけ現れる。

> taken as it stood at that Contribution's first inclusion in it or, if never included in it, at that Contribution's submission.

この範囲だけを次の文言に替える。

> taken, for each part submitted, as it stood at that part's first inclusion or, if never included, at submission.

区切り線より下を空白で数えると、置換部分は 21 語から 19 語（-2）。単独で採用すると本文は 5,247 語。基準は 5,249 語、上限は 5,644 語。

## 境界となる二例

- 二つの独立した修正を別々に取り込むなら、各修正と組み合わせる対象はそれぞれの初回採用時を使う。
- 不採用の部分について、将来更新され続ける本体を無期限に参照することはない。

## 採否の判断

部品単位の履歴が必要になり、同じ機能に不可分な変更をどう扱うかが残る。

不可分な変更を恣意的に分割して許諾を拡張できるなら見送り、現行の提出単位を維持する。
