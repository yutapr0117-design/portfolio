# §8.2(c)　不行使違反の賠償と約束の履行を命じる救済を切り分ける

[1.8 草案 §8.2(c)・L477–483](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L477-L483) · ACD-CUT18-42 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[新規基準 2・当事者間の公平性](https://opensource.org/licenses/review-process) / [新規基準 3・適用を左右する曖昧さ](https://opensource.org/licenses/review-process)

## 読みが分かれる点

法による強制の例外と条番号のリストが交錯し、権利行使そのものの責任まで強制協力の例外に入るおそれがある。

## 提案

権利行使、任意の協力、列挙した約束違反を分ける。履行命令は賠償の例外一覧と独立して残す。

## 境界事例

A Dedicator supplies evidence under compulsion and later voluntarily asserts the claim. Assess the two acts separately. A request for an order to sign under §7.6 does not depend on either damages exception.

## 採否と受け手への影響

履行命令の請求が可能でも実際に認められる保証はない。§7.6 の違反全般を損害賠償の例外に広げない。

## 試作用差分

本文 5,249 → 5,252 語（+3）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -476,9 +476,9 @@

-       (c)  liability for asserting a claim or exercising a right, or, other
-            than as the law requires, authorising or assisting another person to
-            do either, in breach of Section 2.5, 5.1, 5.2, 5.3, or 5.6, or for a
-            breach of a covenant in Section 3.1, 5.1, or 7.5.
-
-       Section 8.2 does not limit an order to perform a covenant or undertaking
-       in this Dedication.
+       (c)  liability for asserting a claim or exercising a right in breach of
+            Section 2.5, 5.1, 5.2, 5.3 or 5.6, for authorising or assisting
+            another to do so in breach of any of those Sections unless legally
+            required to give that authorisation or assistance, or for breaching
+            a covenant in Section 3.1, 5.1 or 7.5.
+
+       Section 8.2 limits no order to perform any covenant or undertaking here.

```
