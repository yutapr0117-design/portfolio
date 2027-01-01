# §4.1　免責規定を利用者の履行条件と読ませない

[1.8 草案 §4.1・L270–275](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L270-L275) · ACD-CUT18-24 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[新規基準 2・当事者間の公平性](https://opensource.org/licenses/review-process) / [OSD 5・人・集団](https://opensource.org/osd) / [OSD 7・権利の自動的な到達](https://opensource.org/osd)

## 読みが分かれる点

§8 が §4.1 の例外列挙に入っているため、無保証に同意することが利用許諾の条件であるように読める。

## 提案

献呈者・承継人にかかる義務を先に閉じ、免責の効力を別の文で保存する。訴訟による権利喪失も明示的に排除する。

[Apache](https://opensource.org/license/apache-2.0) との比較　Apache 2.0 §3 は所定の特許訴訟で特許許諾が終了する。ここでは訴訟による終了を設けず、免責の成否も許諾の存否と分ける。

## 境界事例

A user contests the warranty disclaimer in court. Section 8 is still assessed on its own terms. The lawsuit neither terminates nor narrows permissions, even where the user also dedicated an unrelated file.

## 採否と受け手への影響

免責の効力が必ず認められるとはいえない。献呈者の立場で負う義務の履行まで免除しない。

## 試作用差分

本文 5,249 → 5,237 語（-12）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -269,8 +269,7 @@

-  4.1  This Dedication imposes no condition, obligation, or restriction upon You
-       in respect of Covered Material, other than in Your capacity as a
-       Dedicator or, even if You are not one, so far as Section 7.2 binds You,
-       or as Section 8 states. No permission given here terminates or narrows,
-       under this Dedication, for any reason, including litigation by You
-       against anyone.
+  4.1  This Dedication imposes no condition, obligation or restriction on You
+       regarding Covered Material except as Dedicator or to the extent Section
+       7.2 binds You. Section 8 remains effective on its own terms. Nothing
+       under this Dedication, including litigation by You against anyone, ends
+       or narrows any permission it gives.

```
