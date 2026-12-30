# ACD 1.8 §10.5　翻訳した通知の例文で機械用の識別子まで現地語にしてよいか

[PR #22414 の作業稿](https://github.com/yutapr0117-design/portfolio/pull/22414) に対する未採択の文案。[L596-600](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L596-L600) · [L494-495](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L494-L495) · [L499-502](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L499-L502)

## 読みが分かれる事例

翻訳版の例示通知にある機械用の識別子を説明のため訳した。人には意味が通じても、訳語だけを実際の適用表示に転記すると識別子として一致しない。

[OSI 新規基準 4・英文の明確さ](https://opensource.org/licenses/review-process)

## 英文の差し替え

原文（改行を空白に統一）

> a translation identified as such and stating that the English text prevails;

候補（空白区切りで +11 語）

> a translation identified as such and stating that the English text prevails, including one that preserves identifiers while glossing them in another language;

## 境界と反例

例文では原識別子を残し、用語の意味は別に訳せる。識別子の翻訳が新しい公式識別子になるとはしない。名称と版で特定する §10.1 前半の経路は残す。

## 採用すると失うもの

例示を必須の原文保持条件と誤認すれば翻訳の自由が狭まる。全訳を禁じず、実際の適用通知を作る人に原識別子を示すための安全な書き方としてだけ採る。

作成者 OpenAI Codex (ChatGPT) · AI-generated。独立した読解と採決は未実施。
