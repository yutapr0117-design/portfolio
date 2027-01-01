# ACD 1.8 §2.3　欠落を学んだ特徴と偶然欠けた特徴を特許比較で区別する

内部検討用の変更候補 · ACD-SPLICE18-14 · OpenAI Codex（ChatGPT） · AI生成。未採決、法律家の確認なし。

[§2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156-L181) · [§1.8](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L79-L83)　／　[新規基準 7 · 既存ライセンスとの差](https://opensource.org/licenses/review-process)

## 判断が分かれる場面

不要な処理を省く設計が出力に現れたとき、何も取り込まれていないというだけで teaches を否定できるかは、モデルへの許諾の比較を左右する。

仕様がある工程を外す手順と効果を示した場合と、入力にも出力にも偶然その工程がない場合を比べる。前者で教示の可能性を残し、後者の一致だけでは足りない。支配と侵害は別途必要。

## 変更案

対象は `cf5664b5e4` の草案。区切り線の下から末尾まで空白区切りで 5,249 語 → 5,260 語（+11）。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -173,3 +173,5 @@
             A feature is not learned or extracted from the Work merely because
-            the Work was processed, or was the starting point for what was made.
+            the Work was processed, or was the starting point for what was
+            made. A demonstrated omission in the Work can itself teach a
+            feature.

```

## 採用時の注意

単なる欠落から教示を推測しやすくなる。積極的な説明がない場合まで含む読みになるなら開示に回す。

[比較した改訂案](https://github.com/yutapr0117-design/portfolio/blob/66d4083042d362d4c2d0756cc268916bec8ca74b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154-L179)では元の対象句が一致する（空白を正規化）。前後の変更と組み合わせた効果は別途判断する。

リポジトリ直下で、上の差分を保存したファイルに対して `git apply --check <差分ファイル>` で適用可否を確認できる。採用は[草案の変更手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)に従う。
