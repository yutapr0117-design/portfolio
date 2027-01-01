# §3.1　代理人としてのみ撤回できる留保を本人の留保と混同させない

[1.8 草案 §3.1・L252–259](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L252-L259) · ACD-CUT18-22 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[新規基準 1・再利用性](https://opensource.org/licenses/review-process) / [新規基準 3・適用を左右する曖昧さ](https://opensource.org/licenses/review-process)

## 読みが分かれる点

同じ運営者が自分の作品と預かった作品を管理すると、撤回権限の例外が不依拠の約束にも及ぶように読める。

## 提案

信号の解釈、撤回できる範囲、依拠しない約束を区切る。代理権だけの場合の例外は撤回にだけ付ける。

## 境界事例

A host acts as agent for one catalogue and in its own right for another. A single header covers both. The host cannot use the agency exception to retain its own opt-out or erase the other owner's independent rights.

## 採否と受け手への影響

共通の信号から他人の権利が消えるわけではない。後日の新しい留保を現時点の撤回で処理できるかは法域に依存する。

## 試作用差分

本文 5,249 → 5,231 語（-18）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -251,10 +251,10 @@

-  3.1  The Dedicator makes no Reservation in respect of the Work, and covenants
-       to make none that identifies the Work. No notice, metadata, protocol
-       element, header, robots directive, or other signal associated with the
-       Work, whoever placed it, is to be read as a Reservation of the Covered
-       Rights or Patent Claims. The Dedicator withdraws any Reservation in
-       respect of the Work that the Dedicator has the power to withdraw
-       otherwise than solely as another person's representative, whenever made,
-       and disclaims reliance on every Reservation in respect of the Work.
+  3.1  The Dedicator makes no Reservation for the Work and covenants to make
+       none identifying it. No associated signal, including notices, metadata,
+       headers, protocol elements or robots directives, whoever supplied it,
+       reserves Covered Rights or Patent Claims. The Dedicator withdraws every
+       Reservation for the Work, whenever made, within the Dedicator's power to
+       withdraw except where that power arises solely from representing
+       another. The Dedicator disclaims reliance on every Reservation for the
+       Work.

```
