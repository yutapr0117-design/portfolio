# §2.2　改変したソースから作ったバイナリの配布を許諾文で明示する

[1.8 草案 §2.2・L142–154](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L142-L154) · ACD-CUT18-12 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[OSD 2・ソースコード](https://opensource.org/osd) / [OSD 3・派生物](https://opensource.org/osd) / [OSD 4・改変したソースからの配布](https://opensource.org/osd)

## 読みが分かれる点

改変、ソース配布、バイナリ配布を列挙しても、変更したソースからビルドした版を配れることを一つの文から引用できない。

## 提案

適用対象に派生物とそのビルドを明示し、配布権と販売権を両方に結び付ける。末尾の上流許諾の上限を残す。

[0BSD](https://opensource.org/license/0bsd) との比較　0BSD の短い許可でも改変と配布は読める。今回の加筆の価値は改変ソース由来のビルドを直接指し示せる点に限る。

## 境界事例

A distributor patches a parser and sells the resulting executable. The grant covers distribution in both forms to the extent of the Dedicator's rights. It supplies no rights in a separately linked dependency.

## 採否と受け手への影響

権限の範囲内で改変版の配布を認めても、個々の配布物が変更に適したソースを伴うとはいえない。§4.2 に開示義務を追加しない。

## 試作用差分

本文 5,249 → 5,238 語（-11）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -141,15 +141,14 @@

-  2.2  Licence. The Dedicator grants You a licence to exercise all Covered
-       Rights for any purpose, in any form (including source and object code),
-       by any present or future means. The licence includes any Computational
-       Use of the Work. It includes the right to use, study, reverse engineer,
-       reproduce, extract, re-utilise, adapt, modify, translate, arrange,
-       prepare derivative and collective works of, perform, display, broadcast,
-       communicate to the public, publish, distribute, lend, rent, sell, and
-       sublicense the Work and any adaptation of it. The purpose of this
-       Dedication is to permit every use, known or unknown, as fully as if no
-       Covered Right subsisted. As to a Covered Right the Dedicator has under a
-       licence, Section 2.2 reaches only what, when Section 2.2 first reaches
-       that right or at any later time, the Dedicator may grant without
-       breaching an obligation to, or incurring a payment to, another person.
+  2.2  Licence. The Dedicator licenses You to exercise all Covered Rights for
+       any purpose, in any form and by any present or future means. You may
+       distribute and sell the Work and adaptations as source or object code,
+       including builds from modified source. You may also use, study, reverse
+       engineer, reproduce, extract, re-utilise, adapt, modify, translate,
+       arrange, prepare derivative and collective works of, perform, display,
+       broadcast, communicate to the public, publish, lend, rent and sublicense
+       the Work and adaptations. All Computational Use of the Work is included.
+       The aim is to permit every use, known or unknown, as if no Covered Right
+       existed. For rights held under licence, this grant reaches only what the
+       Dedicator can grant, when this Section first reaches the right or later,
+       without breaching an obligation or incurring a payment to another.

```
