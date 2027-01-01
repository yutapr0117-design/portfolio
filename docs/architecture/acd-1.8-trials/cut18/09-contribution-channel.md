# §1.11　投稿先が複数あるとき特許を含む事前告知をどこで見るか定める

[1.8 草案 §1.11・L98–112](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L98-L112) · ACD-CUT18-09 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[新規基準 6・履行可能性](https://opensource.org/licenses/review-process) / [新規基準 4・英文の明瞭性](https://opensource.org/licenses/review-process) / [OSD 10・技術中立性](https://opensource.org/osd)

## 読みが分かれる点

招待制の投稿と公開投稿で経路が分かれると、別の経路にだけ掲示した告知を今回の寄与にも流用できるように読める。

## 提案

提出先、収録目的、実際の経路における事前告知を三段階に分ける。全体除外と個人だけの拒否は別に保つ。

[Apache](https://opensource.org/license/apache-2.0) との比較　Apache 2.0 §5 の意図的提出と除外を参照する際も、ここでは経路別の事前告知が入口になる。

## 境界事例

A web form displays the patent notice, but a mail gateway for the same project does not. A patch sent only through that gateway fails this route to dedication. A notice actually shown in the mail workflow can qualify.

## 採否と受け手への影響

リポジトリが一括掲示を頼りにしていた場合、下流が期待した特許許諾を失い得る。承諾ボタンやログ保存を新要件にしない。

## 試作用差分

本文 5,249 → 5,205 語（-44）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -97,17 +97,16 @@

-  1.11 "Contribution" means any material intentionally submitted, by or on
-       behalf of a person, for inclusion in the Work of a Dedicator or in
-       material offered with a notice of this Dedication, to a Dedicator,
-       repository, or forum offering that Work or material to the public or to
-       those invited to contribute, with a notice, shown, where the material is
-       submitted, to the person submitting it before it is submitted, that
-       states that material submitted for inclusion is dedicated under this
-       Dedication and that this includes its patent licence. Material is
-       excluded if it is marked, when sent, in the material or a record
-       published with it, as being for discussion only, or is submitted to a
-       repository or forum that puts such submissions wholly under other terms
-       instead. A Section 5.4(d) term alone does not do so. Material that a
-       person marks, when submitted, in the material or a record published with
-       it, as not being a Contribution is excluded as to that person and anyone
-       with whose authority that person marks it.
+  1.11 A "Contribution" is material intentionally submitted by or for a person
+       for inclusion in a Dedicator's Work or in material offered with notice
+       of this Dedication. The receiving Dedicator, repository or forum must
+       offer that target to the public or invited contributors. Before
+       submission, the submitter must be shown a notice at the point of
+       submission stating that submissions for inclusion are dedicated under
+       this Dedication, including its patent licence.
+
+       Exclude material marked for discussion only when sent and submissions a
+       repository or forum puts wholly under other terms instead. A Section
+       5.4(d) term alone does not suffice. A mark declining Contribution status
+       at submission excludes the material for the marker and those authorising
+       that mark. Either mark must appear in the material or a record published
+       with it.

```
