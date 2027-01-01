# §1.8　生成物と内部に残った原作品のコピーの二層化

[§1.8](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L79-L83) · [§5.6](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L359-L366)　|　[OSD 3・9](https://opensource.org/osd)

出力の一部が入力と一致するだけで全体を Result から外すと、独立に生成された部分について §2.3(b) の検討が途中で終わります。

## 採否を分ける例

原文を含む検索結果と原文だけを返すキャッシュを比べる。前者は引用部分だけをコピーとして扱え、後者は包装だけで別の生成物にならないこと。

**代償と留保**　周囲の出力の権利帰属を決める文ではありません。単なる再包装まで Result と扱う実例があれば再考します。

## 英文の差分

内部検討用、未採用。法律家によるレビューは未実施。基点 `cf5664b5e4` の本文で 5,249 → 5,252 語（+3、区切り線より下の空白区切り）。他案と併用する場合は再計測する。

```sh
git apply --check docs/architecture/acd-1.8-trials/edit-options/06-mixed-output.md
```

ACD-INK18-06 · OpenAI Codex（ChatGPT） · AI-generated

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -78,9 +78,9 @@
 
   1.8  "Result" means any model, parameter set, weight, embedding, output, or
        other data, in each case resulting, directly or indirectly, from
-       automated processing of the Work. A copy of the Work in any form,
-       including object code compiled from it and a copy contained in a Result,
-       is not itself a Result.
+       automated processing of the Work. A copy of the Work, in any form
+       including compiled object code, is not itself a Result. Its presence
+       does not disqualify the surrounding output from being a Result.
 
   1.9  "Computational Use" means any automated processing of the Work, including
        reproduction, indexing, retrieval, analysis, text and data mining, and
```
