# ACD 1.8 §2.3　参照先の書誌番号だけを学習に使うと、参照先の発明まで許諾されるか

[PR #22414 の作業稿](https://github.com/yutapr0117-design/portfolio/pull/22414) に対する未採択の文案。[L167-172](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L167-L172) · [L78-88](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L78-L88)

## 読みが分かれる事例

機能の実装を教えるのは別の標準書で、Work はその書誌番号だけを含んでいた。検索システムがこの番号から標準書を見つけたとき、発見への因果関係と機能の取得を区別できるか。

[OSI 新規基準 3・結果を変える曖昧さ](https://opensource.org/licenses/review-process)

## 英文の差し替え

原文（改行を空白に統一）

> the Work was processed, or was the starting point for what was made.

候補（空白区切りで +6 語）

> the Work was processed, identified a source of the feature, or was the starting point for what was made.

## 境界と反例

裸の参照番号しかないときは到達経路だけでは足りない。番号自体がパラメーターの順序を符号化し、その順序を使う機能なら内容を再度調べる。リンク先に対する権利を取り込まない。

## 採用すると失うもの

索引付けそのものが発明であるときに除外が広く読まれ得る。merely because を必ず残し、索引の構造が機能を教えている反例で判断する。

作成者 OpenAI Codex (ChatGPT) · AI-generated。独立した読解と採決は未実施。
