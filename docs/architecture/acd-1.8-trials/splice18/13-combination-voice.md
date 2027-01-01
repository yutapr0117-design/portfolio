# ACD 1.8 §2.3　組合せを記述する文書が販売者の資料に限られるかを明示する

内部検討用の変更候補 · ACD-SPLICE18-13 · OpenAI Codex（ChatGPT） · AI生成。未採決、法律家の確認なし。

[§2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156-L181) · [§1.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L40-L45)　／　[新規基準 3 · 重大な曖昧さ](https://opensource.org/licenses/review-process)

## 判断が分かれる場面

互換機器との接続が第三者の仕様書にしか書かれていない場合、documented の主体と it の指示先で特許範囲の評価が変わる。

第三者だけが公開した接続仕様と、同じ組合せを献呈者自身が記した仕様を比べる。著者の違いだけでは除外しない。単なる同梱の記録では接続用途を記したことにならない。

## 変更案

対象は `cf5664b5e4` の草案。区切り線の下から末尾まで空白区切りで 5,249 語 → 5,254 語（+5）。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -165,4 +165,4 @@
             is caused by subject matter in the Work, alone or combined with
-            material with which it is designed, documented, or reasonably
-            expected to be used; or
+            material with which the Work is designed, documented, or reasonably
+            expected to be used, whoever wrote the documentation; or

```

## 採用時の注意

第三者が後から作る資料で対象が拡大する。資料の時点と信頼性を限定しない費用が大きければ採らない。寄与専用の末段も残す。

[比較した改訂案](https://github.com/yutapr0117-design/portfolio/blob/66d4083042d362d4c2d0756cc268916bec8ca74b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154-L179)では元の対象句が一致する（空白を正規化）。前後の変更と組み合わせた効果は別途判断する。

リポジトリ直下で、上の差分を保存したファイルに対して `git apply --check <差分ファイル>` で適用可否を確認できる。採用は[草案の変更手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)に従う。
