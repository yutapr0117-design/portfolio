# §2.5(d)　利用自体を理由とする請求と独立した加害行為を切り分ける

[1.8 草案 §2.5(d)・L225–231](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L225-L231) · ACD-CUT18-19 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[OSD 6・利用分野](https://opensource.org/osd) / [新規基準 3・適用を左右する曖昧さ](https://opensource.org/licenses/review-process)

## 読みが分かれる点

利用が許諾された業種で発生した損害なら、無関係な取引上の虚偽まで不行使の対象になるという読みは広過ぎる。

## 提案

請求の法的名称よりも違法とする根拠を問う形にする。許そうとした行為、未知の請求、第三者の権限の限界を保持する。

## 境界事例

A seller is challenged for using a dataset in commerce and separately for fabricating customer invoices. Test the first ground under the covenant. The second has an independent basis.

## 採否と受け手への影響

複合的な請求で利用分だけ分離できるかは残る。プライバシー法上の積極的な許可を与える効果はない。

## 試作用差分

本文 5,249 → 5,233 語（-16）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -224,8 +224,7 @@

-       (d)  any other claim, known or unknown, treating a use of the Work or of
-            any Result, which this Dedication permits or purports to permit, as
-            wrongful, or as without legal basis, by reason of its being such a
-            use or of what the Work contains, including claims under a right of
-            privacy, publicity, or personality. Paragraph (d) reaches only a
-            claim that the Dedicator holds or controls, or that another person
+       (d)  any other known or unknown claim treating a use of the Work or a
+            Result that this Dedication permits or purports to permit as
+            wrongful or without legal basis because of that use or the Work's
+            contents. This includes privacy, publicity and personality claims.
+            It covers only claims the Dedicator holds or controls or another
             holds through the Dedicator.
```
