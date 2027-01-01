# §5.4(d)　寄与を受け付ける条件から既存作品の利用制限を外す

[1.8 草案 §5.4(d)・L345–347](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L345-L347) · ACD-CUT18-31 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[OSD 6・利用分野](https://opensource.org/osd) / [OSD 9・他のソフトウェア](https://opensource.org/osd) / [新規基準 6・履行可能性](https://opensource.org/licenses/review-process)

## 読みが分かれる点

投稿者の権限表明に既存コードの業務利用禁止を組み込むと、寄与に関する条件というだけで全体が §5.1 の例外になるおそれがある。

## 提案

一つの合意でもその寄与についての条項だけを取り出す。Work と Result の利用に義務を課す範囲は例外に入れない。

## 境界事例

A contributor confirms authorship and promises never to deploy the project in finance in the same form. Isolate the authorship statement. The field restriction cannot use this exception.

## 採否と受け手への影響

投稿者が表明を拒んだときに受入れを強制する権利は生じない。§1.11 の他条件だけに従う場合も別に確認する。

## 試作用差分

本文 5,249 → 5,245 語（-4）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -344,5 +344,5 @@

-       (d)  a term, asked of the person submitting a Contribution, about that
-            Contribution, other than one restricting, or imposing an obligation
-            in respect of, use of the Work or of any Result.
+       (d)  a term about a Contribution requested of its submitter, only
+            insofar as the term neither restricts nor imposes obligations on
+            use of the Work or any Result.

```
