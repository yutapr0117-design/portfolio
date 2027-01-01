# §10.4　寄与者が一部の許諾を拒んだとき本人分だけ全部を外す

[1.8 草案 §10.4・L564–573](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L564-L573) · ACD-CUT18-48 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[新規基準 3・適用を左右する曖昧さ](https://opensource.org/licenses/review-process) / [新規基準 5・全適用形態での OSD 適合](https://opensource.org/licenses/review-process) / [OSD 7・権利の自動的な到達](https://opensource.org/osd)

## 読みが分かれる点

複数名義の投稿で一人が特許許諾だけを拒むと、著作権だけの別版が成立したのか、投稿者全員の献呈が消えたのか混乱しやすい。

## 提案

対象者を授権した本人ごとに確定し、部分拒否を本人ごとの全体拒否にする。既存の通知を付けて単に転送した素材は外す。

## 境界事例

Two authors authorise submission. One writes 'no patent grant' at submission for herself alone. No truncated dedication arises from her. An independent application by the other remains assessable for that author's rights.

## 採否と受け手への影響

一人の特許拒否によりその人の著作権許諾もこの経路では得られない。対象外の明示が受け手に欠かせない。

## 試作用差分

本文 5,249 → 5,213 語（-36）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -563,12 +563,10 @@

-  10.4 Each person on whose authority, the submitter's own included, a
-       Contribution is submitted applies this Dedication to it, other than to
-       material that the person only passed on with another person's notice of
-       this Dedication, and becomes a Dedicator as to it, unless that person, or
-       another with that person's authority, states at submission, in the
-       Contribution or a record published with it, that that person does not
-       apply this Dedication to it. For Section 10.4, a statement withholding
-       any part of what this Dedication gives withholds all of it for the person
-       on whose behalf it is made, and does not affect another person's
-       application of this Dedication. The submitter adopts the submission and
+  10.4 Each person authorising submission of a Contribution, including a
+       submitter acting for themselves, applies this Dedication and becomes a
+       Dedicator for it, except for material that person merely forwarded with
+       another person's notice of this Dedication. A person may decline
+       personally or through an authorised representative at submission in the
+       Contribution or a record published with it. Withholding any part
+       withholds all for that person alone and leaves every other person's
+       application unaffected. The submitter adopts the submission and
        the notice of the place to which it is submitted as the submitter's
```
