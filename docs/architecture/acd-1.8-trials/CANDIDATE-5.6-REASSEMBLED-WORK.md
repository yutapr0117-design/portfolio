# ACD 1.8 §5.6　分割配信で各片だけでは原作を取り出せないときの再構成を守る

[PR #22414 の作業稿](https://github.com/yutapr0117-design/portfolio/pull/22414) に対する未採択の文案。[L355-366](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L355-L366) · [L37-39](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L37-L39)

## 読みが分かれる事例

辞書の偶数列と奇数列を二つの別売データセットに分けた。両方を正規に取得した購入者が元の辞書に戻すと、単独の抽出を許す一方で突合せだけを禁止する条項に当たる。

[OSI 新規基準 5・適用の全パターン](https://opensource.org/licenses/review-process)

## 英文の差し替え

原文（改行を空白に統一）

> against extracting or re-utilising what is the Work.

候補（空白区切りで +8 語）

> against extracting or re-utilising what is the Work, including by reassembling parts the Dedicator supplies separately.

## 境界と反例

供給者が分けた原作の復元を抽出に含める。突合せで追加の顧客分析表を作る行為まで守る文にはしない。未入手の列を請求する根拠にもならない。

## 採用すると失うもの

別売データの選択や配列への投資の保護が弱くなり得る。原作の同定ができず再構成が推定に頼るなら、この例だけで範囲は決まらない。

作成者 OpenAI Codex (ChatGPT) · AI-generated。独立した読解と採決は未実施。
