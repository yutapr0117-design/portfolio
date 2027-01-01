# §10.4　除外された寄与を表示する責任を採録した献呈者に限定する

[1.8 草案 §10.4・L581–592](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L581-L592) · ACD-CUT18-49 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[新規基準 6・履行可能性](https://opensource.org/licenses/review-process) / [OSD 7・権利の自動的な到達](https://opensource.org/osd) / [新規基準 2・当事者間の公平性](https://opensource.org/licenses/review-process)

## 読みが分かれる点

非公開名義の寄与を含む配布物について、下流のミラーまで本人を調べ直す責任を負うように読まれると再配布が難しくなる。

## 提案

収録した献呈者に限定した通知義務を短い文に分け、部分除外の当事者、識別できない人の有無と使用可能な識別子を明示する。

## 境界事例

An editor incorporates a discussion-only snippet and a joint submission with one opt-out. Identify the snippet and the partial exclusion. A passive mirror need not unmask the contributor or repeat that investigation.

## 採否と受け手への影響

除外を記した情報が複製から失われるおそれは残る。匿名性を守るため表示を実名義務にせず、§7.2 による承継の問題は別に判断する。

## 試作用差分

本文 5,249 → 5,207 語（-42）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -580,14 +580,12 @@
        submitted, and Sections 7.2 and 7.5 then apply as from its submission. A
-       Dedicator who includes with the Work, or causes to be included with it,
-       material as to which a person stated otherwise, or that Section 1.11
-       excludes, or that was submitted for inclusion but is not a Contribution
-       will identify that material and, where it is excluded only as to some
-       persons, those persons, and whether any of them is not identified, in a
-       form that accompanies the Work, so that a person or an automated system
-       can determine what this Dedication does not cover. That undertaking binds
-       that Dedicator, does not require the Dedicator to make public an identity
-       that those persons have not made public, and imposes nothing upon anyone
-       else. The Dedicator may identify those persons by the name, pseudonym, or
-       other identifier under which they submitted the material. Section 10.4
-       obliges no one to submit or accept anything.
+       Dedicator who includes or causes inclusion with the Work of material
+       excluded under Section 1.11, declined under Section 10.4 or otherwise
+       submitted for inclusion without qualifying as a Contribution will
+       identify that material in a form accompanying the Work intelligible to
+       people or automated systems. Where exclusion applies only to some
+       persons, that Dedicator will identify them and state whether any remain
+       unidentified. Submission names, pseudonyms or other submission
+       identifiers suffice. No identity need be made public unless those
+       concerned made it public. This undertaking binds that Dedicator alone.
+       No one must submit or accept anything under Section 10.4.

```
