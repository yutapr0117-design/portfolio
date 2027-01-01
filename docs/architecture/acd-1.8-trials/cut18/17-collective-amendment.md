# §2.5(a)　管理団体との契約を変更したとき従前の例外が残る範囲を示す

[1.8 草案 §2.5(a)・L196–208](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L196-L208) · ACD-CUT18-17 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[新規基準 2・当事者間の公平性](https://opensource.org/licenses/review-process) / [新規基準 6・履行可能性](https://opensource.org/licenses/review-process)

## 読みが分かれる点

献呈前の管理委託に後で同意した変更が加わると、団体への対抗を免れる範囲や識別義務までまとめて消えるように読める。

## 提案

団体に対する措置だけを例外にし、許容する変更の条件と、利用者からの直接徴収放棄・識別を別の文にする。

## 境界事例

A society changes its tariff unilaterally. Contrast a signed extension of the mandate. In either case do not suppress the identity of the affected material or infer a licence from the society.

## 採否と受け手への影響

署名した軽微な変更でも例外が終わり得る。団体が保有する権利自体は消えず、利用者が団体から請求される可能性は残る。

## 試作用差分

本文 5,249 → 5,222 語（-27）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -195,15 +195,13 @@

-       (a)  any Covered Right for any use of the Work or any Result. Paragraph
-            (a) does not require the Dedicator to withdraw a right from, or to
-            act against, a collective management organisation to which the
-            Dedicator assigned or entrusted it before applying this Dedication,
-            while that assignment or entrustment continues on the terms then
-            agreed or as later changed without the Dedicator's agreement. The
-            Dedicator nevertheless waives, so far as it can, any right to
-            collect royalties directly from You for the use of the Work. The
-            Dedicator will identify, in a form that accompanies the Work, the
-            organisation, the material, and the rights it so assigned or
-            entrusted, when it applies this Dedication to, or includes in the
-            Work, that material, so that a person or an automated system can
-            determine them;
+       (a)  any Covered Right for any use of the Work or a Result. The
+            Dedicator need not withdraw rights from or act against a collective
+            management organisation for rights assigned or entrusted to it
+            before application, while that arrangement continues on its
+            original terms or on terms changed without the Dedicator's
+            agreement. The Dedicator still waives, as far as possible, direct
+            collection of royalties from You for use of the Work. On applying
+            this Dedication to the material or including it in the Work, the
+            Dedicator will identify the organisation, material and rights
+            concerned in a form accompanying the Work that people or automated
+            systems can read;

```
