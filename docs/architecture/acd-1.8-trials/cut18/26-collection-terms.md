# §4.3　同じ条件での派生物配布と同梱物の別条件を両立させる

[1.8 草案 §4.3・L291–295](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L291-L295) · ACD-CUT18-26 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[OSD 3・派生物](https://opensource.org/osd) / [OSD 9・他のソフトウェア](https://opensource.org/osd) / [新規基準 5・全適用形態での OSD 適合](https://opensource.org/licenses/review-process)

## 読みが分かれる点

incompatible という強い語から、元の条件のまま派生物を配れない、あるいは他のソフトウェアに同じ条件を及ぼす必要があると読む可能性がある。

## 提案

同一条件での配布を選べることを先に示す。別の条件が支配する対象を配布者が付与する権利に限り、§5 の留保を消さない。

## 境界事例

A fork uses the same terms for its edits and ships a proprietary debugger beside them. No shared licence is required. The debugger's independent terms cannot shrink the original grant.

## 採否と受け手への影響

他のライセンスとの両立を一括で保証しない。配布者自身が献呈者でもある場合は §5 の制約が残る。

## 試作用差分

本文 5,249 → 5,246 語（-3）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -290,7 +290,7 @@

-  4.3  You may distribute the Work, and any adaptation or collection containing
-       it, on any terms You choose, including terms incompatible with this
-       Dedication. Those terms govern what You give and do not narrow what the
-       Dedicator gives. Section 4.3 permits no person to impose what Section 5
-       forbids that person to impose.
+  4.3  You may distribute the Work, adaptations and collections containing it
+       on these or any other terms, even incompatible ones. Your terms govern
+       only what You grant. They cannot narrow the Dedicator's grants. Other
+       software need not share those terms. Nothing here permits anyone to
+       impose what Section 5 forbids.

```
