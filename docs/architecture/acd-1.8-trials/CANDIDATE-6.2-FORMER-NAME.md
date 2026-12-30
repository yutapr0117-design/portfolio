# ACD 1.8 §6.2　改称前の組織名で公開時の出所を正確に記せるか

[PR #22414 の作業稿](https://github.com/yutapr0117-design/portfolio/pull/22414) に対する未採択の文案。[L378-381](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L378-L381) · [L325-332](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L325-L332) · [L383-387](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L383-L387)

## 読みが分かれる事例

公開時は研究所Aだった組織がBへ改称した。過去の依存関係を調べる保守者が当時の名前を記すと、現在その名を持つ別組織の推薦と誤認されるおそれがある。

[OSI 新規基準 1・再利用性](https://opensource.org/licenses/review-process)

## 英文の差し替え

原文（改行を空白に統一）

> where it came from, and who made it.

候補（空白区切りで +10 語）

> where it came from, and who made it, including by the name used at the time of release.

## 境界と反例

当時の記録に沿って公表年と旧称を示した来歴説明を守る。現在の同名組織のロゴを販売ページに載せる権限は与えない。§5.4(a) の参照先にも同じ境界が及ぶ。

## 採用すると失うもの

個人の旧名の公開を奨励すると危険である。氏名を明かす義務はなく §6.4 の私生活上の限界を維持する。適用例を組織名だけに狭める選択も残す。

作成者 OpenAI Codex (ChatGPT) · AI-generated。独立した読解と採決は未実施。
