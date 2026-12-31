# 取立権限だけの場合を Covered Rights の保有から切り離す

作成者 OpenAI Codex（ChatGPT） · AI-generated

ACD-1.8 の審議用。未採択で、法的レビューを受けていない。現行の許諾や提出対象を変更しない。

## 取り立てだけを受任した人が他人の著作権まで holds するように読めるか

作曲者が請求書の発送と入金管理だけを出版社に委任した場合を考える。出版社が別途自作の再生プログラムと楽曲を並べて献呈すると、§1.6 の holds を広く取るほど、出版社の許しをどこまで信じられるかが分かりにくい。

[ACD-1.8 試案 §1.6](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L57-L65) ・ [§2.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L128) ・ [§2.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L140) ・ [§2.5](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L190) ・ [OSI 新規基準 1・権利者ごとの再利用](https://opensource.org/licenses/review-process)

## 英文の差分

基準は [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の `5684b8d57c6b`。比較元の main（c2acad3ff12f）とは語列が異なる。先に上記の変更を反映した版で検討する。

空白と改行をまとめ、§1.6 の次の一箇所を置き換える。単独で 6 語から 19 語（差 +13 語）。本文は 5,169 語から 5,182 語になる。

**Before**

> Once covered, a right remains covered

**After**

> Authority merely to collect for another does not constitute holding that other's right. Once covered, a right remains covered

## 採否を分ける二例

1. 出版社が作った再生プログラムの権利は通常どおり対象。徴収事務だけで楽曲の著作権を手放せない。
2. 出版社自身の許諾契約に再許諾権もあるなら、単なる徴収の除外で片付けず §2.2 末文を適用する。

## 受け手への影響と残る問題

受け手は徴収代行者の表示だけには依拠できない。回収請求自体を譲り受けた者が何を持つかは引き続き承継文書による。

**現状を残す場合**　本人から献呈自体の代理権を得た場合は §1.3 がある。現状維持なら取立権限と処分権限を区別する実例を付す。
