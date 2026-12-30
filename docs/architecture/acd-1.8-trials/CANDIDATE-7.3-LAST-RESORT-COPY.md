# ACD 1.8 §7.3　倒産時に許諾が残ることと管財人からソースを受け取れることを分ける

[PR #22414 の作業稿](https://github.com/yutapr0117-design/portfolio/pull/22414) に対する未採択の文案。[L426-428](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L426-L428) · [L450-458](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L450-L458) · [L288-291](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L288-L291)

## 読みが分かれる事例

資産の清算時、最後の編集可能なソースが清算中の会社の社内サーバーにだけある。許諾が存続するという文を、管財人がその原本を必ず引き渡す約束として読めるか。

[OSI 新規基準 5・適用の全パターン](https://opensource.org/licenses/review-process)

## 英文の差し替え

原文（改行を空白に統一）

> an officer's act in one.

候補（空白区切りで +10 語）

> an officer's act in one. This Section alone does not require delivery of a copy.

## 境界と反例

既にソースを持つミラーの配布権限は存続する。一方、社内の原本を出させる根拠は納品契約や適用法で調べる。実際のソース入手性が足りない配布を正当化しない。

## 採用すると失うもの

受領者への実物供給の弱さが明確になる。独立の引渡請求を失わせないため alone を維持する。OSD 2 の説明では現存する入手経路を別に示す必要がある。

作成者 OpenAI Codex (ChatGPT) · AI-generated。独立した読解と採決は未実施。
