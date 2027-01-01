# §1.7　特許の所有歴と許諾権限を別の判定にする

[1.8 草案 §1.7・L67–77](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L67-L77) · ACD-CUT18-05 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[新規基準 3・適用を左右する曖昧さ](https://opensource.org/licenses/review-process) / [新規基準 7・既存ライセンスとの差](https://opensource.org/licenses/review-process)

## 読みが分かれる点

共同保有で第三者への支払を要する場合、Patent Claim に入るかと §2.3 で許諾できるかが混同されると §2.5(b) の不行使まで見落とす。

## 提案

所有・支配の履歴、出願、control の判定を分ける。無償での許諾権限を持たない所有者への不行使論点を残す。

[UPL](https://opensource.org/license/upl-1.0) との比較　UPL 1.0 は所有と自由に許諾できる特許を選言で挙げる。ここで保有歴を定義に入れても、ACD の許諾は §2.3 の支配要件を別に通る。

## 境界事例

A joint owner owes a co-owner a fee for licensing. Ownership puts the claim in the definition. Only a separate finding of control can support the §2.3 grant. Check §2.5(b) even if control fails.

## 採否と受け手への影響

過去に支配だけをした請求項の扱いも履歴として読める。支配喪失後の不行使まで含める負担を受け入れるか確認する。

## 試作用差分

本文 5,249 → 5,200 語（-49）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -66,13 +66,11 @@

-  1.7  "Patent Claims" means claims of patents that the Dedicator owns, solely
-       or jointly, or controls, when applying this Dedication or at any later
-       time. The Dedicator controls a claim or right if, and only if, at the
-       time in question, the Dedicator has the right, without breaching an
-       obligation to, or incurring a payment to, another person, to license it
-       as Sections 2.3 and 2.4 state if it is a claim of a patent, and otherwise
-       to make as to it the covenant in Section 2.5. A claim the Dedicator owns,
-       solely or jointly, when applying this Dedication or at any later time
-       remains a Patent Claim after the Dedicator ceases to own it, and a claim
-       of a patent later granted on an application the Dedicator owned or
-       controlled at such a time is a Patent Claim.
+  1.7  "Patent Claims" are claims of patents the Dedicator owns (alone or
+       jointly) or controls at any time from application of this Dedication.
+       They include claims later granted on applications owned or controlled
+       during that period. Loss of ownership does not remove a claim.
+
+       The Dedicator controls a claim or right exactly when, without breaching
+       an obligation or incurring a payment to another, the Dedicator can
+       license that claim as Sections 2.3 and 2.4 provide (for a patent claim)
+       or give the Section 2.5 covenant as to that right (otherwise).

```
