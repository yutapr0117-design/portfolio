# §7.6　登録費用の支払を利用許諾の条件に転化させない

[1.8 草案 §7.6・L448–452](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L448-L452) · ACD-CUT18-40 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[OSD 1・自由な再配布](https://opensource.org/osd) / [OSD 7・権利の自動的な到達](https://opensource.org/osd) / [新規基準 6・履行可能性](https://opensource.org/licenses/review-process)

## 読みが分かれる点

登録文書への署名に伴う費用を誰が負担するかと、費用を払わず利用できるかが同じ文にあり、登録料を事実上の許諾料と取り違え得る。

## 提案

署名の依頼に伴う費用負担を保存しつつ、登録と支払を本献呈の許諾条件から明示的に外す。

## 境界事例

A user declines to fund a register filing. The user cannot demand a cost-free signature under this clause. The licence does not lapse for declining to file.

## 採否と受け手への影響

法が登録の有無に対抗力を結び付ける可能性は残る。既に公開していない身元の開示も強制しない。

## 試作用差分

本文 5,249 → 5,253 語（+4）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -447,7 +447,7 @@

-  7.6  The Dedicator covenants to sign, on request and at the requester's
-       expense, any document that a public register requires to record the
-       requester's licence under Section 2.2 or 2.3. The Dedicator need not
-       thereby disclose publicly any identity the Dedicator has not already
-       disclosed publicly.
+  7.6  On request and at the requester's expense, the Dedicator covenants to
+       sign documents a public register requires to record the requester's
+       Section 2.2 or 2.3 licence, without having to make public any identity
+       the Dedicator has not already made public. Neither registration nor
+       payment is a licence condition here.

```
