# §1.6　一つの記録に重なるデータベース権と個人情報の扱いを分ける

[1.8 草案 §1.6・L57–65](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L57-L65) · ACD-CUT18-04 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[新規基準 3・適用を左右する曖昧さ](https://opensource.org/licenses/review-process) / [新規基準 5・全適用形態での OSD 適合](https://opensource.org/licenses/review-process)

## 読みが分かれる点

混合データの一行に除外対象の権利があると、その行に及ぶ別の権利も丸ごと外れると読む余地がある。

## 提案

対象権を列挙した後、除外の単位を権利ごとに固定する。移転後の定義を残し、§6.4 の許可を補わない。

## 境界事例

The same row carries a database interest and personal data. Extraction may be covered as a database act while reuse of the personal data remains unresolved.

## 採否と受け手への影響

権利の分類自体が争われる場合は判断が残る。人格権の除外が競合する法域で著作権の全範囲を保証しない。

## 試作用差分

本文 5,249 → 5,238 語（-11）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -56,11 +56,10 @@

-  1.6  "Covered Rights" means every right in the Work the Dedicator holds or may
-       later hold anywhere, whether or not presently known or subsisting. These
-       include copyright, rights in performances, recordings and broadcasts, sui
-       generis database rights, rights against unfair extraction, and any
-       similar right. Covered Rights exclude patent rights, Moral Rights, rights
-       in trademarks and names, and data protection, privacy, publicity and
-       personality rights. A right that is a Covered Right when the Dedicator
-       applies this Dedication or at any later time remains one after the
-       Dedicator ceases to hold it.
+  1.6  "Covered Rights" are all rights in the Work the Dedicator holds now or
+       later, anywhere, whether known or subsisting now or not. They include
+       copyright, rights in performances, recordings and broadcasts, sui
+       generis database rights, rights against unfair extraction and similar
+       rights. Patent rights, Moral Rights, rights in trademarks and names, and
+       data protection, privacy, publicity and personality rights are excluded.
+       These exclusions leave other rights in the same material covered. A
+       Covered Right stays covered after disposal or loss.

```
