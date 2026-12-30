# ACD 1.8 §2.5　保険代位で移った請求と保険者固有の請求を区別する

[PR #22414 の作業稿](https://github.com/yutapr0117-design/portfolio/pull/22414) に対する未採択の文案。[L223-229](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L223-L229) · [L190-193](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L190-L193) · [L374-376](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L374-L376)

## 読みが分かれる事例

許された出力の利用を理由にした請求を、保険金を支払った保険者が代位取得したと仮定する。契約譲渡がないため through を狭く読むと、献呈者がその請求を支援できる範囲が事故前後で変わる。

[OSI 新規基準 3・結果を変える曖昧さ](https://opensource.org/licenses/review-process)

## 英文の差し替え

原文（改行を空白に統一）

> holds through the Dedicator.

候補（空白区切りで +6 語）

> holds through the Dedicator, including by subrogation to that claim.

## 境界と反例

代位した同一請求を献呈者が手助けする場合には不援助の約束を残す。保険者自身への虚偽申告に基づく独立請求は、代位の一語では拾わない。保険者を当然に署名者とする案も採らない。

## 採用すると失うもの

献呈者の保険契約上の協力義務と衝突し得る。誰がどの権利に代位したかを確認できない取引では、例示にとどめる方が安全な場合がある。

作成者 OpenAI Codex (ChatGPT) · AI-generated。独立した読解と採決は未実施。
