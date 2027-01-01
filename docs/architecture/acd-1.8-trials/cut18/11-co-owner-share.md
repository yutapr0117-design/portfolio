# §2.1　持分が共有者に移る場合の放棄延期を対象持分だけに限る

[1.8 草案 §2.1・L129–140](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L129-L140) · ACD-CUT18-11 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[新規基準 3・適用を左右する曖昧さ](https://opensource.org/licenses/review-process) / [新規基準 5・全適用形態での OSD 適合](https://opensource.org/licenses/review-process)

## 読みが分かれる点

一部の国で共有持分の放棄が他の共有者を利する場合、全権利の献呈やフォールバック許諾まで延期される読みは利用を萎縮させる。

## 提案

延期する行為を surrender と明記し、持分別の終了条件を一文で示す。独立に働く §2.2 と §2.7 はそのまま使う。

[Unlicense](https://opensource.org/license/unlicense) との比較　The Unlicense は著作権の公有化を打ち出す。共有持分が移る場面での延期と、延期中に別に読める許諾の組に比較を限定する。

## 境界事例

Two people share one module. Surrender would enlarge the second share. Postpone surrender of the first share only. Test the licence independently and leave the first author's separate manual unaffected.

## 採否と受け手への影響

他の共有者の協力が得られない限り完全な公有化には届かない。個別の許諾がどこまで可能かは別途判断が残る。

## 試作用差分

本文 5,249 → 5,210 語（-39）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -128,14 +128,12 @@

-  2.1  Dedication. Subject to the exception that follows, the Dedicator
-       irrevocably surrenders all Covered Rights, for their full terms including
-       any extension, restoration or revival, and places the Work in the public
-       domain wherever such an act is given effect. A co-owner's share is
-       excepted if surrender would pass it to another co-owner, but only until
-       every other co-owner of that right has applied this Dedication to its
-       share or is bound by it under Section 7.2. Surrender transfers no rights.
-       The Dedicator likewise waives any Covered Right the law permits to be
-       waived but not surrendered. The surrender and the waiver include any
-       right, whether it arose before or after this Dedication was applied,
-       under the Covered Rights to compensation, remuneration, levy, or royalty.
-       Neither reaches a right the Dedicator has under a licence.
+  2.1  Dedication. The Dedicator irrevocably surrenders all Covered Rights for
+       their full terms, including extensions, restorations and revivals,
+       placing the Work in the public domain wherever effective. Surrender
+       transfers nothing. Where it would pass a share to another co-owner,
+       surrender of that share is deferred until all other co-owners of that
+       right have applied this Dedication to their shares or are bound under
+       Section 7.2. The Dedicator waives Covered Rights waivable but not
+       surrenderable. Both acts include past and future rights under Covered
+       Rights to compensation, remuneration, levies or royalties. Neither
+       reaches rights held under licence.

```
