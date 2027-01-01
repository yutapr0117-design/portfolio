# §9.1　自分も寄与した利用者に有利な解釈規則を役割ごとに適用する

[1.8 草案 §9.1・L487–493](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L487-L493) · ACD-CUT18-43 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[新規基準 2・当事者間の公平性](https://opensource.org/licenses/review-process) / [OSD 5・人・集団](https://opensource.org/osd)

## 読みが分かれる点

同じ人が一行の献呈者でもあると、他人から受けた全コードについても受け手に有利な解釈規則を使えないように読める。

## 提案

適用しない範囲を条文と当人の立場に分け、受領と献呈を兼ねる場合にも立場ごとに評価できるようにする。

## 境界事例

A maintainer contributes a header but uses a third party's engine. Test the maintainer's own duties as Dedicator separately from the permissions received for the engine. Section 8 remains outside the rule.

## 採否と受け手への影響

最も広い許諾と最も軽い負担が別の読みになる場合はなお判断が要る。条文にない権利を作る解釈にはしない。

## 試作用差分

本文 5,249 → 5,230 語（-19）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -486,9 +486,8 @@

-  9.1  As to Covered Material, this Dedication is to be construed to give the
-       widest permission and impose the least obligation upon You that its words
-       allow. For Covered Material, the reading giving You more prevails. No
-       rule construing this Dedication against its drafter or construing grants
-       narrowly against grantees applies. Section 9.1 does not apply to Section
-       8, or operate in favour of a person in that person's capacity as a
-       Dedicator or as a person Section 7.2 binds.
+  9.1  For Covered Material, choose the reading the words allow that gives You
+       the widest permissions and fewest obligations. Disregard rules
+       construing this Dedication against its drafter or grants narrowly
+       against grantees. Section 9.1 does not apply to Section 8. For a
+       Dedicator or someone bound by Section 7.2, this Section does not operate
+       in that person's favour in that capacity.

```
