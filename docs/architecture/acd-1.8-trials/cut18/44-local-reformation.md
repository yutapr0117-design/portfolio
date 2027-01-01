# §9.2　条文の修正が不可能なとき無効部分の切離しを当該法域に限る

[1.8 草案 §9.2・L495–500](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L495-L500) · ACD-CUT18-44 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[新規基準 5・全適用形態での OSD 適合](https://opensource.org/licenses/review-process) / [新規基準 3・適用を左右する曖昧さ](https://opensource.org/licenses/review-process)

## 読みが分かれる点

ある国で約束の一部が無効とされ、かつ裁判所による修正も許されない場合、他の法域にまで削除の効果が及ぶ読みは保護を縮める。

## 提案

修正と切離しに同じ地域的な範囲を付ける。単独で成立する単位と、許諾を狭められる限度を残す。

## 境界事例

A local court rejects a stand-alone part of a waiver and cannot reform it. Sever there only. A distributor elsewhere still evaluates the original wording under the law applicable there.

## 採否と受け手への影響

許諾の縮小が現地法上避けられない場合は残る。契約により裁判所に新たな修正権限を与える趣旨ではない。

## 試作用差分

本文 5,249 → 5,243 語（-6）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -494,8 +494,8 @@

-  9.2  A Section, or any part of one that can stand alone, held invalid or
-       unenforceable in a jurisdiction is, where lawful, reformed there as
-       little as necessary for validity and enforceability while preserving its
-       purpose. Reformation narrows Your permissions only as that jurisdiction
-       requires. If it cannot be reformed, it is treated as severed there only.
-       The rest remains fully effective everywhere.
+  9.2  Where a Section or part capable of standing alone is held invalid or
+       unenforceable, reform it in that jurisdiction alone, if lawful, as
+       little as necessary to make it valid and enforceable while preserving
+       its purpose. Narrow permissions only as local law requires. If
+       reformation is impossible, sever it there alone. The remainder stays
+       effective everywhere.

```
