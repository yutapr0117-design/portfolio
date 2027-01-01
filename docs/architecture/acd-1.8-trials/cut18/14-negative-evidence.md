# §2.3(b)　学習で得た特徴と教材から直接教示された特徴を別々に扱う

[1.8 草案 §2.3(b)・L169–174](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L169-L174) · ACD-CUT18-14 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[新規基準 3・適用を左右する曖昧さ](https://opensource.org/licenses/review-process) / [新規基準 7・既存ライセンスとの差](https://opensource.org/licenses/review-process)

## 読みが分かれる点

学習による獲得の証明に失敗した場合、教材自体が明示する実装まで同時に許諾範囲から落とすと、選言が機能しない。

## 提案

教示・具現と抽出・学習を別の経路として残し、単に処理したという事実で足りないのは後者だと特定する。

[BSD](https://opensource.org/license/bsd-2-clause-patent) との比較　BSD+Patent の必要侵害を軸とする範囲と、ここで扱う教示・抽出の判定は異なる。この違いだけから後者の優越は導けない。

## 境界事例

A source file specifies the algorithm verbatim. Training logs are inconclusive. Test what the file teaches independently. A file that merely launched the unrelated training job does not establish learning.

## 採否と受け手への影響

教示の経路では独立実装にも特許許諾が及び得る。これが広過ぎるなら因果要件を全経路へ拡張する政策判断が必要。

## 試作用差分

本文 5,249 → 5,231 語（-18）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -168,8 +168,8 @@

-       (b)  as to Computational Use or a Result, where the infringing feature is
-            one that the Work teaches or embodies, that is extracted from its
-            content, or that is learned from its content by processing it alone
-            or with other material, however much or little of the Work was used.
-            A feature is not learned or extracted from the Work merely because
-            the Work was processed, or was the starting point for what was made.
+       (b)  for Computational Use or a Result, if the Work teaches or embodies
+            the infringing feature, or the feature is extracted or learned from
+            its content, however little is used and whether processed alone or
+            with other material. Neither processing the Work nor using it as a
+            starting point suffices by itself to establish extraction or
+            learning.

```
