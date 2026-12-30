# ACD 1.8 §10.5　英語の逐語音声版で条番号や句読点を読み上げられるか

[PR #22414 の作業稿](https://github.com/yutapr0117-design/portfolio/pull/22414) に対する未採択の文案。[L588-600](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L588-L600) · [L494-495](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L494-L495) · [L611-614](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L611-L614)

## 読みが分かれる事例

読み上げ用の音声版で 2.5(b) を section two point five, paragraph b と発声すると、語が増える。改変扱いで名称を落とせば、聞き手はどの許諾の音声なのか特定できない。

[OSI 新規基準 4・英文の明確さ](https://opensource.org/licenses/review-process)

## 英文の差し替え

原文（改行を空白に統一）

> Line breaks, indentation and markup are not modifications.

候補（空白区切りで +19 語）

> Line breaks, indentation and markup are not modifications. Anyone may distribute a faithful audio reading under the same name and identifier, pronouncing numbers and punctuation as words.

## 境界と反例

番号・句読点を音にする英語版は同じ版と扱える。解説や短縮を読み込んだものはこの例外では救わない。翻訳を音声化するときも §10.5(a) の表示と英語優先は残す。

## 採用すると失うもの

音声が忠実かの照合は文字比較より難しい。音声版を独立の正文にする意図はなく、誤読への明確な優先則が必要なら本文外の利用許可で扱う。

作成者 OpenAI Codex (ChatGPT) · AI-generated。独立した読解と採決は未実施。
