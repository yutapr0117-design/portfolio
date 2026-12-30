# ACD 1.8 §10.4　除外素材を完全に取り除いた新版にも旧版の除外表が必要か

[PR #22414 の作業稿](https://github.com/yutapr0117-design/portfolio/pull/22414) に対する未採択の文案。[L575-586](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L575-L586) · [L267-272](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L267-L272) · [L345-353](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L345-L353)

## 読みが分かれる事例

旧版は外部の画像を含み、除外一覧も配った。新版は画像を除去したが、一覧だけを引き継ぐと同じパスの新作画像まで除外されたと見える。誰がどの版の識別を担うのか。

[OSI 新規基準 6・現実に履行できるか](https://opensource.org/licenses/review-process)

## 英文の差し替え

原文（改行を空白に統一）

> will identify that material and, where it is excluded only as to some persons,

候補（空白区切りで +6 語）

> will identify that material in each release that includes it and, where it is excluded only as to some persons,

## 境界と反例

削除済みの画像を新版の一覧に載せ直す必要はない。旧版も配っていれば旧版の記録を維持する。画像を別名で同梱し続けるだけなら削除にはならない。受領者一般に更新義務を移さない。

## 採用すると失うもの

リリースが連続的なサービスでは版境界が不明で、each release が配信の度の確認を意味し得る。履歴を破棄してよいという意味も避けたい。固定版だけでしか運用できないなら例文に回す。

作成者 OpenAI Codex (ChatGPT) · AI-generated。独立した読解と採決は未実施。
