# §6.3　改変版に残した原著者の通知と新たな推奨表示を分ける

[1.8 草案 §6.3・L387–391](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L387-L391) · ACD-CUT18-35 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[OSD 3・派生物](https://opensource.org/osd) / [OSD 4・改変したソースからの配布](https://opensource.org/osd) / [新規基準 3・適用を左右する曖昧さ](https://opensource.org/licenses/review-process)

## 読みが分かれる点

原著者の表示を残した改変版に虚偽の推薦文を追加したとき、既存の通知を保つだけで全体を免責する読みを避けたい。

## 提案

通知保持と表示省略はそれぞれ単独では虚偽にならないとする。別途付け加えた推薦文は独立に評価する。

## 境界事例

A fork reproduces an old copyright line and adds a fabricated endorsement on its cover. The line standing alone remains safe. Evaluate the added endorsement without treating the line as permission.

## 採否と受け手への影響

既存通知自体に虚偽が含まれる場合、保持だけなら除外が働く。第三者の虚偽表示に対する一般の救済を保証しない。

## 試作用差分

本文 5,249 → 5,244 語（-5）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -386,7 +386,6 @@

-  6.3  Sections 2.5(c), 2.5(d), and 2.6 do not reach a false representation that
-       the Dedicator authored, endorsed, approved, sponsored or is associated
-       with a work. Omitting attribution alone, or retaining a notice that
-       accompanied or was contained in the Work, is no false statement or
-       representation here.
+  6.3  Sections 2.5(c), 2.5(d) and 2.6 exclude false representations that the
+       Dedicator authored, endorsed, approved, sponsored or is associated with
+       a work. Omitting attribution alone is no such representation. Neither is
+       merely keeping a notice supplied with or contained in the Work.

```
