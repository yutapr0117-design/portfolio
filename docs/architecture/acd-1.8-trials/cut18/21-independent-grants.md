# §2.7　公有化が不成立でも別の許諾を直ちに使える構造にする

[1.8 草案 §2.7・L243–248](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L243-L248) · ACD-CUT18-21 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[OSD 7・権利の自動的な到達](https://opensource.org/osd) / [新規基準 8・本文の完結性](https://opensource.org/licenses/review-process)

## 読みが分かれる点

surrender の結論を待ってから許諾に切り替えると読むと、国ごとに公有化の成否の調査が先に必要になる。

## 提案

各法域で各手段が同時に独立して働くと表現し、法的効果の順位を受け手に決めさせない。

## 境界事例

A mirror serves two countries. In one the surrender fails. A distributor there can invoke the licence without first establishing that failure. Where no right remains, the clause does not create one.

## 採否と受け手への影響

独立性は無効原因を治癒しない。許諾そのものに同じ方式上の問題があれば両方が失敗し得る。

## 試作用差分

本文 5,249 → 5,235 語（-14）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -242,8 +242,7 @@

-  2.7  Independence. Each surrender, grant, permission, waiver, consent,
-       authorisation, withdrawal, disclaimer, limitation, and covenant in this
-       Dedication is given in its own right, cumulatively, for every
-       jurisdiction, and to the fullest extent the law permits, whether or not
-       another is effective. You need not determine which of them is effective
-       anywhere. None depends on the answer.
+  2.7  Independence. In every jurisdiction each surrender, grant, permission,
+       waiver, consent, authorisation, withdrawal, disclaimer, limitation and
+       covenant operates independently and cumulatively to the fullest extent
+       permitted by law. You need not decide which is effective. None depends
+       on another's effectiveness or failure.

```
