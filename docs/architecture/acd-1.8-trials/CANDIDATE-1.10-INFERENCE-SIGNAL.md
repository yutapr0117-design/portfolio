# ACD 1.8 §1.10　既存モデルの推論入力だけを禁じる機械可読信号を扱う

[PR #22414 の作業稿](https://github.com/yutapr0117-design/portfolio/pull/22414) に対する未採択の文案。[L90-95](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L90-L95) · [L249-256](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L249-L256) · [L345-353](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L345-L353)

## 読みが分かれる事例

学習も採掘も認めつつ、既に訓練したモデルへの質問文にこのコードを渡すことだけを拒む信号を献呈者が付けた。開発を伴わない推論では §3.1 の撤回対象に入らない読みが残る。

[OSI 新規基準 5・適用の全パターン](https://opensource.org/licenses/review-process)

## 英文の差し替え

原文（改行を空白に統一）

> or for the development of a machine learning model.

候補（空白区切りで +8 語）

> or for developing a machine learning model or supplying the Work as input to one for inference.

## 境界と反例

ローカルでコードを要約する入力への留保なら対象にする。同じ運営者の有償推論サービスを呼べる権利は増やさない。第三者の信号を消せるかは §3.1 の権限要件を残す。

## 採用すると失うもの

機械学習の開発を対象とする法定留保より定義が広がる。契約上の信号まで撤回できるかの判断が難しくなるので、§5.1 だけで同じ実益が得られるなら追加しない。

作成者 OpenAI Codex (ChatGPT) · AI-generated。独立した読解と採決は未実施。
