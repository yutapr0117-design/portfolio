# §8.1　保証の否定と献呈者自身の約束への依拠を両立させる

[1.8 草案 §8.1・L456–465](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L456-L465) · ACD-CUT18-41 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[新規基準 2・当事者間の公平性](https://opensource.org/licenses/review-process) / [新規基準 4・英文の明瞭性](https://opensource.org/licenses/review-process)

## 読みが分かれる点

条文の有効性を保証しない旨の直後まで読むと、方式不足を理由に献呈者が有効性を争う余地まで残したように見える。

## 提案

保証がない対象を列挙し、§5.3 と §7.1 はそのまま働くと明示する。保守や提供継続を引き受ける約束とも区別する。

## 境界事例

A distributor relies on the grant after the repository disappears. There is no hosting warranty. The Dedicator still cannot rely on the disclaimer to evade §5.3 and attack the grant solely for lack of formality.

## 採否と受け手への影響

権原に問題があった場合に利用者が補償を受けられるとの期待は満たさない。例示した保証項目と法による制限を残す。

## 試作用差分

本文 5,249 → 5,235 語（-14）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -455,12 +455,11 @@

-  8.1  TO THE FULLEST EXTENT THE LAW PERMITS, THE WORK IS PROVIDED "AS IS",
-       WITHOUT WARRANTY OR CONDITION OF ANY KIND, EXPRESS, IMPLIED, OR
-       STATUTORY, INCLUDING ANY WARRANTY OF TITLE, NON-INFRINGEMENT,
-       MERCHANTABILITY, OR FITNESS FOR A PARTICULAR PURPOSE, AND THE DEDICATOR
-       DOES NOT WARRANT ANY RIGHT'S EXISTENCE IN THE WORK, THE DEDICATOR'S
-       HOLDING OF SUCH A RIGHT, OR ANY SECTION'S EFFECTIVENESS IN ANY
-       JURISDICTION. Section 8.1 does not limit Section 5.3 or the reliance that
-       Section 7.1 invites, and neither of those Sections warrants that any
-       Section is effective. The Dedicator need not maintain, support, defend or
-       keep available the Work.
+  8.1  TO THE FULLEST EXTENT PERMITTED BY LAW, THE WORK COMES "AS IS", WITHOUT
+       EXPRESS, IMPLIED OR STATUTORY WARRANTY OR CONDITION OF ANY KIND,
+       INCLUDING TITLE, NON-INFRINGEMENT, MERCHANTABILITY OR FITNESS FOR A
+       PARTICULAR PURPOSE. THE DEDICATOR DOES NOT WARRANT THAT RIGHTS IN THE
+       WORK EXIST, THAT THE DEDICATOR HOLDS THEM OR THAT ANY SECTION IS
+       EFFECTIVE IN ANY JURISDICTION. This leaves Section 5.3 and the reliance
+       invited by Section 7.1 intact. Neither Section guarantees effectiveness.
+       The Dedicator need not maintain, support, defend or keep the Work
+       available.

```
