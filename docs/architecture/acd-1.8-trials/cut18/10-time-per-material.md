# §1.12　継続更新される作品で適用時刻の起点を素材ごとに置く

[1.8 草案 §1.12・L114–122](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L114-L122) · ACD-CUT18-10 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[新規基準 1・再利用性](https://opensource.org/licenses/review-process) / [新規基準 3・適用を左右する曖昧さ](https://opensource.org/licenses/review-process)

## 読みが分かれる点

後日の差分が加わるたびに既存ファイルの適用日まで更新すると、§2.5(b) の既存契約の境界が遡って動く。

## 提案

適用時点を当事者と素材の組で読む規則を独立させる。登録意匠、法律の改正、例示の非限定性も保持する。

## 境界事例

A dedicates file X, signs a support agreement and later adds file Y. For X the new agreement cannot become a pre-existing one merely because Y joined the release.

## 採否と受け手への影響

同じ素材を別の人が再公開した証拠から最初の適用日までは確定できない。複数回の独立した適用を勝手に一回にまとめない。

## 試作用差分

本文 5,249 → 5,229 語（-20）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -113,11 +113,10 @@

-  1.12 The singular includes the plural and the reverse; "person" includes an
-       entity, and so do "anyone", "everyone", "someone", and "whoever";
-       "patent" includes a utility model and a registered design, and the design
-       that a registered design protects is its claim; "include", "including",
-       and "in particular" are non-exhaustive. Laws include their amended and
-       replacement versions. In this Dedication, use of the Work or of a Result
-       includes every act that Section 2.2 or 2.3 names. A time stated by
-       reference to applying this Dedication is, as to any material, the time
-       the Dedicator applied it to that material.
+  1.12 References to application mean when the particular Dedicator applied
+       this Dedication to the material in question. Use of the Work or a Result
+       includes every act in Sections 2.2 and 2.3. Singular and plural include
+       each other. "Person", "anyone", "everyone", "someone" and "whoever"
+       include entities. "Patent" includes utility models and registered
+       designs. For a registered design the claim is the design it protects.
+       "Include", "including" and "in particular" are non-exhaustive.
+       References to laws include amendments and replacements.

```
