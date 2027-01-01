# §5.4(a)　商標の例外から通知保持・表示省略・出所説明を左右対称に除く

[1.8 草案 §5.4(a)・L330–336](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L330-L336) · ACD-CUT18-30 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[新規基準 4・英文の明瞭性](https://opensource.org/licenses/review-process) / [OSD 3・派生物](https://opensource.org/osd)

## 読みが分かれる点

other than が重なり、商標を理由に出所の真実の説明を禁じる義務と、その説明だけを理由とする請求が違う結果になり得る。

## 提案

特許の例外を先に終え、出所表示としての権利について、請求と禁止義務に同じ三つの行為を一度ずつ対応させる。

## 境界事例

A vendor keeps an upstream notice, then separately brands a new product with the upstream mark. Isolate the notice-only claim and any term forbidding the notice. Do not immunise the new branding.

## 採否と受け手への影響

行為を組み合わせた請求について only を外すと正当な権利行使も奪い得るので維持する。§6.2 の商標の許諾は増やさない。

## 試作用差分

本文 5,249 → 5,235 語（-14）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -329,9 +329,9 @@

-       (a)  a claim for patent infringement outside what Sections 2.3 and 2.5(b)
-            reach, or anything done under rights in a trademark or a name used
-            as an indication of origin (other than a right of privacy,
-            publicity, or personality), other than a claim that rests only on
-            retaining a notice that came with the Work, on omitting attribution,
-            or on nominative reference that Section 6.2 describes, or other than
-            an obligation not to do any of those things;
+       (a)  patent infringement claims beyond Sections 2.3 and 2.5(b), or acts
+            under rights in trademarks or names used as indications of origin,
+            excluding privacy, publicity and personality rights. The trademark
+            and name exception does not cover claims based solely on, or
+            obligations forbidding, any of these acts: retaining a notice
+            supplied with the Work, omitting attribution or making a nominative
+            reference under Section 6.2;

```
