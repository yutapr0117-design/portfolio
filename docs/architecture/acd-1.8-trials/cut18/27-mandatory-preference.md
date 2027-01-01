# §4.4　命令形で記した引用希望が義務になるかを文の機能で判断する

[1.8 草案 §4.4・L297–300](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L297-L300) · ACD-CUT18-27 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[新規基準 3・適用を左右する曖昧さ](https://opensource.org/licenses/review-process) / [OSD 1・自由な再配布](https://opensource.org/osd)

## 読みが分かれる点

配布物に MUST cite と書いた謝辞欄があると、命令形だけを根拠に販売時の追加条件としてしまう恐れがある。

## 提案

Covered Material についての献呈者の希望に対象を絞り、語調によらず本献呈の条件を変えないことを明記する。

## 境界事例

A package asks every reseller to cite a paper in capitals. A reseller may omit the citation under this Dedication. A distinct notice actually excluding a file still falls under §10.2.

## 採否と受け手への影響

希望に見える有効な範囲指定まで無効にはしない。外部契約の強制力をこの一文だけで決めることもできない。

## 試作用差分

本文 5,249 → 5,247 語（-2）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -296,6 +296,6 @@

-  4.4  Under this Dedication, the Dedicator's requests, preferences and
-       expectations about Covered Material, however phrased, including for
-       attribution or citation, constitute no condition, create no obligation
-       and limit no permission.
+  4.4  However worded, the Dedicator's requests, preferences and expectations
+       concerning Covered Material, including attribution and citation, impose
+       no condition or obligation and limit no permission under this
+       Dedication.

```
