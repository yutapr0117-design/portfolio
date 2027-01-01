# §2.3　不採用の寄与で組合せの基準版を失わないようにする

[1.8 草案 §2.3・L176–181](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L176-L181) · ACD-CUT18-15 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[新規基準 3・適用を左右する曖昧さ](https://opensource.org/licenses/review-process) / [新規基準 6・履行可能性](https://opensource.org/licenses/review-process)

## 読みが分かれる点

初回取込み時を原則にすると、取り込まれず別のフォークで再利用された寄与について比較対象が空になる恐れがある。

## 提案

§10.4 だけで適用された場合の対象を先に固定し、初回収録と未収録の時点を別の文で示す。単独侵害の経路は残す。

[BSD](https://opensource.org/license/bsd-2-clause-patent) との比較　BSD+Patent の組合せ規定は追加された時の対象に結び付く。ACD の未収録時の扱いを明示して比較できるようにする。

## 境界事例

A patch sent to project A is used only by fork B. Compare it with A as it stood at submission, not B's later extensions. If A subsequently includes it, the first inclusion rule takes over.

## 採否と受け手への影響

後から本家が収録すると基準版が替わり得る。基準版を永久に投稿時に固定する変更までは含めない。

## 試作用差分

本文 5,249 → 5,233 語（-16）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -175,8 +175,7 @@

-       Where the Dedicator applies this Dedication to a Contribution only as
-       Section 10.4 states, the only material in paragraph (a) with which
-       subject matter in that Contribution is combined is the material that
-       Contribution was submitted for inclusion in, taken as it stood at that
-       Contribution's first inclusion in it or, if never included in it, at that
-       Contribution's submission.
+       For a Contribution dedicated solely under Section 10.4, the only
+       combination partner under paragraph (a) is the material to which the
+       Contribution was submitted for inclusion. Use that material as it stood
+       on first inclusion of the Contribution or, if never included, at
+       submission.

```
