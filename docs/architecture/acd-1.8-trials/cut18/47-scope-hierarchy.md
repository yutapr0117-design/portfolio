# §10.2　ファイル内の部分指定と全体通知が競合したときの優先順位を明示する

[1.8 草案 §10.2・L539–558](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L539-L558) · ACD-CUT18-47 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[OSD 9・他のソフトウェア](https://opensource.org/osd) / [新規基準 3・適用を左右する曖昧さ](https://opensource.org/licenses/review-process) / [新規基準 5・全適用形態での OSD 適合](https://opensource.org/licenses/review-process)

## 読みが分かれる点

マーカーで一部を別条件にしたファイルへ全体通知を添えるとき、範囲の指定方法と適用を除外するための条件が一続きで読みにくい。

## 提案

最初に通知の対象を確定し、次に期限内の狭い通知だけを評価する。権利留保、希望、追加条件と、明示的な除外を区別する。

## 境界事例

A file has a whole-file notice and a timely marker assigning a block wholly to another licence. Exclude the block. Replace the marker with an attribution request or a bare copyright line and the exclusion disappears.

## 採否と受け手への影響

明示的な対象外表示がある部分に下流の許諾は届かない。曖昧なマーカーの優先順位は推測で補わず、§10.4 の個別拒否も維持する。

## 試作用差分

本文 5,249 → 5,174 語（-75）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -538,22 +538,21 @@
        material, even when adding material of one's own beside it, is not by
-       itself making anything available with such a notice. At the time Section
-       10.2 states, a notice that a Dedicator places applies this Dedication to
-       the material it identifies, whether by its words, by its place in a
-       comment within a file, by a filename referring to other material, or by
-       markers delimiting part of a file, and, if it identifies none, to the
-       material it accompanies. Neither it nor Section 10.4 applies this
-       Dedication to material a narrower notice puts wholly under other terms
-       instead of this Dedication or, other than by a request, preference or
-       expectation, states, identifying this Dedication, is wholly outside this
-       Dedication. This holds only for a narrower notice that the Dedicator
-       concerned placed with the material no later than the time Section 10.2
-       states, or, for a Contribution, the time it is submitted. Except as to a
-       statement that Section 10.4 describes, a notice that adds terms to this
-       Dedication, or expresses anything Section 4.4 describes, puts nothing
-       under other terms. A notice that is only a Reservation puts nothing under
-       other terms, and a copyright notice, or a statement that rights are
-       reserved, that the Dedicator placed and that names no other licence or
-       terms puts nothing under other terms. In Section 10.2, a notice placed
-       with a Dedicator's authority is placed by that Dedicator. Section 10.1
-       identifiers match regardless of case.
+       itself making anything available with such a notice.
+
+       At the time Section 10.2 states, a Dedicator's notice covers the
+       material it identifies by words, file comment, referring filename or
+       boundary markers, or otherwise the material it accompanies.
+
+       Neither that notice nor Section 10.4 covers material a narrower notice
+       puts wholly under other terms instead, or that such a notice expressly
+       places wholly outside this Dedication by naming this Dedication. A
+       request, preference or expectation cannot make that exclusion. Only a
+       narrower notice placed with the material by that Dedicator no later than
+       the time specified in Section 10.2 (submission for a Contribution)
+       counts.
+
+       Except for statements under Section 10.4, added terms and Section 4.4
+       expressions do not put material under other terms. Neither do
+       Reservations alone or the Dedicator's copyright or rights-reserved
+       notices naming no other licence or terms. Authorised placement counts as
+       the Dedicator's own. Case is immaterial for Section 10.1 identifiers.

```
