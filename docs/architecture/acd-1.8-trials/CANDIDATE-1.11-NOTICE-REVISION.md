# ACD 1.8 §1.11　自動投稿の予約後に寄与通知が差し替わった場合の基準を固定する

[PR #22414 の作業稿](https://github.com/yutapr0117-design/portfolio/pull/22414) に対する未採択の文案。[L97-111](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L97-L111) · [L557-569](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L557-L569)

## 読みが分かれる事例

自動投稿を予約した時は特許を含む寄与通知が表示されていた。実行時には運営者がそれを撤去し、何も表示していない。以前表示したという事実だけで §10.4 が働くと、署名対象となる現行の通知がない。

[OSI 新規基準 5・適用の全パターン](https://opensource.org/licenses/review-process)

## 英文の差し替え

原文（改行を空白に統一）

> operator) before it is submitted, that states

候補（空白区切りで +4 語）

> operator) before submission and still in effect at submission, that states

## 境界と反例

撤去した通知だけでは自動適用させない。同内容のまま表示ページのレイアウトを替えた場合は有効性が続く。投稿ごとのクリックを要求せず、事前表示と実行時の効力を別々に確かめる。

## 採用すると失うもの

受入側が過去の有効期間を示せないと寄与の扱いが不確かになる。ユーザーの独自の明示適用まで妨げないことを §10.2 と対照する。

作成者 OpenAI Codex (ChatGPT) · AI-generated。独立した読解と採決は未実施。
