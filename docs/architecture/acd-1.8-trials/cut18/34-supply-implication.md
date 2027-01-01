# §6.1　特許の黙示許諾が文面から生じる場合と供給行為から生じる場合を分ける

[1.8 草案 §6.1・L374–380](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L374-L380) · ACD-CUT18-34 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[新規基準 3・適用を左右する曖昧さ](https://opensource.org/licenses/review-process) / [新規基準 8・本文の完結性](https://opensource.org/licenses/review-process)

## 読みが分かれる点

黙示許諾を否定する冒頭だけを読むと、献呈者が別途製品を供給したことに法が与える効果まで排除したように見える。

## 提案

黙示の特許許諾を広げない主語を本文に限定し、供給による法の作用を直後に保存する。第三者の権利と無保証も残す。

## 境界事例

An equipment maker supplies a device and dedicates its driver. The text alone adds no implied patent grant. Any licence inferred from supplying the device is tested separately, even where the driver grant is narrow.

## 採否と受け手への影響

特定の供給からどんな黙示許諾が生じるかは判断しない。消尽を許諾の存在と同義にしない。

## 試作用差分

本文 5,249 → 5,234 語（-15）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -373,9 +373,8 @@

-  6.1  This Dedication gives no patent licence by implication beyond what its
-       words give, and leaves exhaustion, statutory exceptions and statutory
-       limitations on rights intact. It nevertheless excludes no licence that
-       the law implies from the Dedicator's own supply of the Work or of
-       anything else. Except as Sections 2.3, 2.5(d), and 7.2 state, this
-       Dedication affects no right held by anyone other than the Dedicator. It
-       makes no representation that the Work is free of such rights.
+  6.1  This text implies no patent licence beyond its express terms. It
+       preserves any licence the law implies from the Dedicator's own supply of
+       the Work or anything else, as well as exhaustion, statutory exceptions
+       and statutory limitations. Except as Sections 2.3, 2.5(d) and 7.2
+       provide, it affects no other person's rights. It does not represent that
+       the Work is free of them.

```
