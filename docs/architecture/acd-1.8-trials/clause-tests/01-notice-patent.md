# 通知例で「特許許諾あり」を全請求項の保証と読ませない

ACD 1.8 の未採用案 · [§10.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L507-L524) · [§1.7](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L67-L77) · [§2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156-L181) · [§6.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L374-L380) · [新規基準 3](https://opensource.org/licenses/review-process)

**問題**　通知例の断言だけでは、該当特許がゼロの場合も実施に必要な全権利があるように見える。要約が配布画面の唯一の説明になると、本文末尾の優先規則まで読まれない。

**既存の選択肢**　[BlueOak-1.0.0 L40-44](https://github.com/spdx/license-list-data/blob/cc4fe1ac462bd3ad3c81a07234baf7d9541ee871/text/BlueOak-1.0.0.txt#L40-L44)　許諾できる請求項に対象を絞る。ACD ではこれに加えて行為と因果関係が要るため、同じ短い表示に圧縮すると情報が落ちる。

## 1. T1 —— 10.1 の試案

- 前 *"A patent licence is granted."* → 後 *"The patent licence covers only claims within Section 2.3, if any."*

## 読み分け

- 特許を持たず支配もしない配布者でも、この例を使って存在しない特許を示唆せずに済む。
- 自ら許諾できる該当請求項がある場合、if any は権利の有無にだけ掛かり、許諾するかを後から選ぶ余地を作らない。

**判断と代償**　例文だけの修正を推す。短い表示に参照先が増えるので、条件の一覧に転記せず、§2.5(b) の独立した不行使も消さない。

起案　OpenAI Codex（ChatGPT） · AI生成。法律家による審査前。
