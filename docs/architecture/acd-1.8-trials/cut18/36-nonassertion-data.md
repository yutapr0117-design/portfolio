# §6.4　個人データの処理許可を請求しない約束から導かせない

[1.8 草案 §6.4・L393–398](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L393-L398) · ACD-CUT18-36 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[新規基準 3・適用を左右する曖昧さ](https://opensource.org/licenses/review-process) / [新規基準 5・全適用形態での OSD 適合](https://opensource.org/licenses/review-process)

## 読みが分かれる点

§2.5(d) の不行使を処理許可そのものと読むと、第三者の録音に関連するデータと、録音そのものの権利の双方を誤って処理する。

## 提案

禁止される推論を先に述べ、permission が掛かる法領域を名指しする。自身のデータについても積極的な許可を与えない。

## 境界事例

The Dedicator owns a recording and appears on it with a guest. A covenant can affect claims by the Dedicator. It supplies no data-processing permission for either voice. Check §1.6 separately for recording rights.

## 採否と受け手への影響

実演の例示を残し、否定する許可の範囲をデータ保護等に絞る。既存の CANDIDATE-6.4-PERFORMANCE.md の短縮案と択一で比較する。

## 試作用差分

本文 5,249 → 5,236 語（-13）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -392,8 +392,7 @@

-  6.4  This Dedication grants no permission under data protection law or under a
-       right of privacy, publicity, or personality. For another person's
-       personal data, likeness, voice, or performance in the Work, the Dedicator
-       cannot grant any permission required by that law merely by being the
-       Dedicator. Section 2.5(d) is a promise not to assert; it grants no such
-       permission.
+  6.4  No permission under data protection law or privacy, publicity or
+       personality rights follows from this Dedication, including the
+       non-assertion covenant in Section 2.5(d). Merely being the Dedicator
+       gives no authority to grant such permission for another's personal data,
+       likeness, voice or performance in the Work.

```
