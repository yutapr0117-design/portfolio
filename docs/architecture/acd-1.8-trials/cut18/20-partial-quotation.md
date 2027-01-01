# §2.6　作品に引用された部分だけに人格権同意を及ぼす

[1.8 草案 §2.6・L233–241](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L233-L241) · ACD-CUT18-20 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[OSD 3・派生物](https://opensource.org/osd) / [新規基準 5・全適用形態での OSD 適合](https://opensource.org/licenses/review-process)

## 読みが分かれる点

別著作の一章を組み込んだ教材の翻訳で、同意が原著全体へ広がる読みと組込み部分にも届かない読みの両方がある。

## 提案

放棄と同意の対象を Work に置き、その他の素材との境界を §2.5(c) にも共通の一文で示す。

## 境界事例

An author dedicates a tutorial that contains a chapter from her own book. Translating the tutorial can rely on the consent for that chapter as included. Translating the rest of the book cannot.

## 採否と受け手への影響

同じ部分を別の原本から得た場合の一致までは保証しない。強行法が許す範囲は §2.7 に委ねる。

## 試作用差分

本文 5,249 → 5,230 語（-19）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -233,10 +233,8 @@
   2.6  Moral Rights. The Dedicator waives all the Dedicator's Moral Rights in
-       the Work. The Dedicator consents, at any time, even after the Dedicator's
-       death, to every act or omission, by You or by anyone who receives Covered
-       Material from anyone, that would otherwise infringe them, whether
-       foreseen or not. Examples include omitting authors' names, modifying,
-       translating, training models and combining with other material. This
-       waiver, this consent and Section 2.5(c)'s covenant exclude the
-       Dedicator's other material, except as to any part of it as contained in
-       the Work.
+       the Work and consents, even after death, to any act or omission by You
+       or any recipient of Covered Material that would otherwise infringe them,
+       foreseen or not. Examples include omitting names, modifying,
+       translating, training models and combining materials. This waiver,
+       consent and the Section 2.5(c) covenant reach the Dedicator's other
+       material only as contained in the Work.

```
