# §1.9　自動処理に参加しない販売者の Result 頒布を定義内に残す

1.8 試案の短縮候補 · [§1.9 原文 L85–89](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L85-L89) · [OSD 6](https://opensource.org/osd) · 45 → 35 語（-10）

処理とその後の頒布を一つの including に続けると、手渡しで成果を頒布する独立業者が定義を使えるかが揺れる。

## 英文差分

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -84,7 +84,6 @@

-  1.9  "Computational Use" means any automated processing of the Work, including
-       reproduction, indexing, retrieval, analysis, text and data mining, and
-       use as input to train, fine-tune, evaluate, align, distil, or otherwise
-       develop a machine learning model, and the making, distribution, and use
-       of a Result.
+  1.9  "Computational Use" means any automated processing of the Work (including
+       copying, indexing, retrieval, analysis, text and data mining, training,
+       fine-tuning, evaluation, alignment, distillation or other model
+       development), and making, distributing or using any Result.

```

## 採否を分ける例

作成者がモデルを生成し、別会社がその記録媒体を店頭で販売する。後者も定義の第二の肢で読む。§2.3(b) の特徴の由来はなお要る。

**受け手への影響と見送り条件**　machine learning と入力の例示を省くと、評価専用データを処理しただけの利用が不明確になるおそれがある。その例が拾えなければ例示を戻す。

## 再現方法

基準の作業ツリーで次を実行する。差分は検査だけで、ファイルは変更しない。

```sh
sed -n '/^```diff$/,/^```$/p' docs/architecture/acd-1.8-trials/shorter/07-result-distribution.md | sed '1d;$d' | git apply --check -
```

空白区切りで本文は 5,249 → 5,239 語。この案だけを適用した値。採否は別の読み手の反例と採決に委ねる。未採択・法律家未確認。

作成　OpenAI Codex（ChatGPT） · AI-generated · ACD-TRIM18-07
