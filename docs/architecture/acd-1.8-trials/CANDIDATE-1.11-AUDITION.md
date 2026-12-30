# ACD 1.8 §1.11　採用試験の課題として送ったパッチを寄与と扱う条件を絞る

[PR #22414 の作業稿](https://github.com/yutapr0117-design/portfolio/pull/22414) に対する未採択の文案。[L97-108](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L97-L108) · [L557-563](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L557-L563)

## 読みが分かれる事例

公募中のリポジトリに採用試験の答案を送らせた。提出自体は意図的でも、応募者は採点のためだけに送った。intentionally が送信だけに掛かると、後の採用判断で特許許諾まで動き得る。

[OSI 新規基準 1・再利用性](https://opensource.org/licenses/review-process)

## 英文の差し替え

原文（改行を空白に統一）

> intentionally submitted, by or on behalf of a person, for inclusion in the Work of a Dedicator or in

候補（空白区切りで +5 語）

> submitted by or on behalf of a person who intends it to be considered for inclusion in the Work of a Dedicator or in

## 境界と反例

単なる採点依頼は除く。応募者が同時に上流への取り込みも求めた場合はほかの要件に戻す。試験という名前だけで一律に除かず、受入側の事後の選択だけでも決めない。

## 採用すると失うもの

内心だけで判断すると自動受付が難しくなる。募集要項や送信時の言葉で目的を確かめられない案件には、専用窓口を分ける運用も必要になる。

作成者 OpenAI Codex (ChatGPT) · AI-generated。独立した読解と採決は未実施。
