# §5.1　追加条件を禁じる理由の限定を生成物だけに掛ける

[1.8 草案 §5.1・L304–308](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L304-L308) · ACD-CUT18-28 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[OSD 6・利用分野](https://opensource.org/osd) / [新規基準 2・当事者間の公平性](https://opensource.org/licenses/review-process) / [新規基準 3・適用を左右する曖昧さ](https://opensource.org/licenses/review-process)

## 読みが分かれる点

by reason of its being a Result が列挙の最後にあり、改変したプログラムが Result でもある場合に限って迂回条件を禁じるとの誤読を招く。

## 提案

Work と派生物への条件を一文で禁じ、生成物であることを理由にした制限を別の文にする。

## 境界事例

The Dedicator demands a sector pledge for an ordinary port. The port need not be a Result. A separately developed service with its own access terms still requires the §5.5 analysis.

## 採否と受け手への影響

独立の生成物に関する約束の範囲は狭く残る。派生物かどうかの認定自体を自動化するものではない。

## 試作用差分

本文 5,249 → 5,243 語（-6）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -303,7 +303,7 @@

-  5.1  The Dedicator covenants not to impose, by contract, terms of service,
-       acceptable-use policy, access condition, registration requirement or any
-       other collateral means, in respect of the Work, anything derived from it,
-       or any Result by reason of its being a Result, a condition, obligation,
-       or restriction that this Dedication does not itself impose.
+  5.1  The Dedicator covenants not to impose any further condition, obligation
+       or restriction concerning the Work or anything derived from it through
+       contracts, service terms, acceptable-use policies, access conditions,
+       registration or other collateral means. The same prohibition applies to
+       a Result by reason of its being a Result.

```
