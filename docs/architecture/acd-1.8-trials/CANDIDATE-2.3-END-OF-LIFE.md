# ACD 1.8 §2.3　廃棄時の分解工程に特許許諾が及ぶかを製造と別に示す

[PR #22414 の作業稿](https://github.com/yutapr0117-design/portfolio/pull/22414) に対する未採択の文案。[L154-165](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154-L165) · [L208-214](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L208-L214)

## 読みが分かれる事例

公開設計どおりに製造した機器を廃棄する際、ねじを外す決まった順序だけに特許があると仮定する。製造時に侵害がないため、使用後の分解を動詞の列から落としやすい。

[OSI 新規基準 3・結果を変える曖昧さ](https://opensource.org/licenses/review-process)

## 英文の差し替え

原文（改行を空白に統一）

> keep, possess, and otherwise practise or transfer Covered Material.

候補（空白区切りで +2 語）

> keep, possess, dismantle, recycle, and otherwise practise or transfer Covered Material.

## 境界と反例

設計が分解手順を含み、献呈者がその行為について支配する請求項なら §2.3(a) を試せる。回収業者が独自に追加した溶解工程は、同じ機器を扱うだけでは足りない。

## 採用すると失うもの

廃棄物処理法上の認可まで与えるとは書けない。実施行為の包括句で同じ結論なら、列挙を増やす利益は分解を特に想定する利用者に限られる。

作成者 OpenAI Codex (ChatGPT) · AI-generated。独立した読解と採決は未実施。
