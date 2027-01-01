# §1.9　完成した出力を人が手渡しする場合の計算利用

[§1.9](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L85-L89) · [§2.3(b)](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L169-L174)　|　[新規基準 3・4](https://opensource.org/licenses/review-process)

列挙末尾の配布まで automated が修飾すると、同じ生成物を人が渡した場合だけ §2.3 の入口が変わります。

## 採否を分ける例

同じ重みを自動配信する場合と記録媒体で直接渡す場合の双方を含め、入力処理の自動性を生成物の配布に要求しないこと。

**代償と留保**　生成物であることの立証や §2.3(b) の特徴の由来は残ります。人だけが作った資料に計算利用の範囲を広げません。

## 英文の差分

内部検討用、未採用。法律家によるレビューは未実施。基点 `cf5664b5e4` の本文で 5,249 → 5,252 語（+3、区切り線より下の空白区切り）。他案と併用する場合は再計測する。

```sh
git apply --check docs/architecture/acd-1.8-trials/edit-options/07-manual-use.md
```

ACD-INK18-07 · OpenAI Codex（ChatGPT） · AI-generated

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -82,11 +82,11 @@
        including object code compiled from it and a copy contained in a Result,
        is not itself a Result.
 
-  1.9  "Computational Use" means any automated processing of the Work, including
-       reproduction, indexing, retrieval, analysis, text and data mining, and
-       use as input to train, fine-tune, evaluate, align, distil, or otherwise
-       develop a machine learning model, and the making, distribution, and use
-       of a Result.
+  1.9  "Computational Use" means any automated processing of the Work
+       (including reproduction, indexing, retrieval, analysis, text and data
+       mining, and use as input to train, fine-tune, evaluate, align, distil,
+       or otherwise develop a machine learning model) and any making,
+       distribution or use of a Result, automated or otherwise.
 
   1.10 "Reservation" means any measure (including acts, notices, metadata,
        protocol elements, signals and contractual terms) whereby a rightsholder
```
