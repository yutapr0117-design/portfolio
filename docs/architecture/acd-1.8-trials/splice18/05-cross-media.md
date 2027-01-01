# ACD 1.8 §1.8　機械出力に混ざった原文の翻訳を自動的に複製と扱わない

内部検討用の変更候補 · ACD-SPLICE18-05 · OpenAI Codex（ChatGPT） · AI生成。未採決、法律家の確認なし。

[§1.8](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L79-L83) · [§1.9](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L85-L89)　／　[新規基準 3 · 重大な曖昧さ](https://opensource.org/licenses/review-process)

## 判断が分かれる場面

翻訳結果に入力ファイルの宣言行が残ると、出力全体が copy か、残存部分だけが copy かで §2.3 の検討が変わる。

元の宣言行をそのまま残す翻訳と、宣言行を含まない翻訳を比較する。残った複製部分を区別する。翻訳部分が複製や派生物に当たるかは別途調べる。

## 変更案

対象は `cf5664b5e4` の草案。区切り線の下から末尾まで空白区切りで 5,249 語 → 5,256 語（+7）。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -81,4 +81,5 @@
        automated processing of the Work. A copy of the Work in any form,
-       including object code compiled from it and a copy contained in a Result,
-       is not itself a Result.
+       including object code compiled from it, is not itself a Result, even
+       inside one. This exclusion alone does not classify a translation as a
+       copy.

```

## 採用時の注意

翻訳だけを名指すと他の変換に反対解釈が生じ得る。翻訳の法的分類を固定する目的なら採らない。

[比較した改訂案](https://github.com/yutapr0117-design/portfolio/blob/66d4083042d362d4c2d0756cc268916bec8ca74b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L78-L82)では元の対象句が一致する（空白を正規化）。前後の変更と組み合わせた効果は別途判断する。

リポジトリ直下で、上の差分を保存したファイルに対して `git apply --check <差分ファイル>` で適用可否を確認できる。採用は[草案の変更手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)に従う。
