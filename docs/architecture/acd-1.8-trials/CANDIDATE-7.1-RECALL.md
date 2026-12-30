# ACD 1.8 §7.1　安全上の回収要請に許諾撤回の効果を持たせない

[PR #22414 の作業稿](https://github.com/yutapr0117-design/portfolio/pull/22414) に対する未採択の文案。[L401-404](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L401-L404) · [L267-272](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L267-L272) · [L450-458](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L450-L458)

## 読みが分かれる事例

欠陥版を供給した献呈者が緊急回収を発表した。既存の複製を隔離環境で改修する権限まで消えると、受領者は修正版を自ら作れなくなる。

[OSI 新規基準 3・結果を変える曖昧さ](https://opensource.org/licenses/review-process)

## 英文の差し替え

原文（改行を空白に統一）

> delay or non-enforcement by the Dedicator narrows what this Dedication gives.

候補（空白区切りで +1 語）

> delay, non-enforcement or recall by the Dedicator narrows what this Dedication gives.

## 境界と反例

献呈者の回収だけで保守用フォークの許諾は縮まない。規制当局の使用禁止命令や別契約に基づく現物返還の効力は扱わない。回収への協力を禁じる文にもしていない。

## 採用すると失うもの

安全指示を無視できるとの誤読を招き得る。製品の使用停止とコード修正の区別を本体の一語で示せなければ適用例の方を採る。

作成者 OpenAI Codex (ChatGPT) · AI-generated。独立した読解と採決は未実施。
