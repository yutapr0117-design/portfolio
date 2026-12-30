# ACD 1.8 §9.2　同じ法域で無効判断が覆された後も切離しが残るか

[PR #22414 の作業稿](https://github.com/yutapr0117-design/portfolio/pull/22414) に対する未採択の文案。[L487-492](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L487-L492) · [L494-495](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L494-L495)

## 読みが分かれる事例

一審である約束が切り離され、後に上級審が無効判断を取り消した。いったん切り離した文がその法域で永久に戻らないのか、利用者には判断しにくい。

[OSI 新規基準 3・結果を変える曖昧さ](https://opensource.org/licenses/review-process)

## 英文の差し替え

原文（改行を空白に統一）

> If it cannot be reformed, it is severed there only.

候補（空白区切りで +14 語）

> If it cannot be reformed, it is severed there only. Reformation or severance under this Section lasts only while the holding has effect there.

## 境界と反例

取り消された判断だけを根拠とする将来の切離しは続けない。別の有効な判断が残る場合は独立に確認する。取消し前に確定した取引の遡及的処理は指定しない。

## 採用すると失うもの

判決の効力の始期・終期を追う負担がある。単なる上訴で停止したと読まれないよう、提起日ではなく効力を使う。既判力を上書きしない。

作成者 OpenAI Codex (ChatGPT) · AI-generated。独立した読解と採決は未実施。
