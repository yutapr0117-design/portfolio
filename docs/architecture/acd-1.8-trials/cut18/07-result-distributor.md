# §1.9　自動処理をしていない人による生成物の販売を定義に収める

[1.8 草案 §1.9・L85–89](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L85-L89) · ACD-CUT18-07 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[OSD 1・自由な再配布](https://opensource.org/osd) / [OSD 6・利用分野](https://opensource.org/osd)

## 読みが分かれる点

自動処理の例示に Result の流通行為が続くため、人が既成の出力を販売する行為まで自動化を要するかが読み取りにくい。

## 提案

処理と生成物の取扱いを二文で独立させ、作成者と配布者が一致する前提を取り除く。

## 境界事例

A shop sells a model on physical media. Distribution is a Computational Use even if the shop never trained a model. For patents the shop must still satisfy §2.3(b).

## 採否と受け手への影響

定義が明確になると §5.5 のサービス例外も手作業に及ぶ読みが強まる。第三者であるモデル作者の許諾を補う文ではない。

## 試作用差分

本文 5,249 → 5,252 語（+3）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -84,7 +84,7 @@

-  1.9  "Computational Use" means any automated processing of the Work, including
-       reproduction, indexing, retrieval, analysis, text and data mining, and
-       use as input to train, fine-tune, evaluate, align, distil, or otherwise
-       develop a machine learning model, and the making, distribution, and use
-       of a Result.
+  1.9  "Computational Use" means any automated processing of the Work,
+       including reproduction, indexing, retrieval, analysis, text and data
+       mining, and use as input to train, fine-tune, evaluate, align, distil or
+       otherwise develop a machine learning model. It also includes making,
+       distributing or using a Result by any means.

```
