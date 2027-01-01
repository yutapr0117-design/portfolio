# §1.8　生成物に埋め込まれた複製を部分ごとに判定する

[1.8 草案 §1.8・L79–83](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L79-L83) · ACD-CUT18-06 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[OSD 8・特定製品からの独立](https://opensource.org/osd) / [新規基準 3・適用を左右する曖昧さ](https://opensource.org/licenses/review-process)

## 読みが分かれる点

モデルと同梱された復元用コードが複製に当たるとき、出力全体が Result から外れる読みと、複製まで Result に吸収される読みが競合する。

## 提案

複製を除く単位をその部分に限定する。オブジェクトコードも複製の例に残す。

## 境界事例

A generated bundle contains an unchanged executable and new weights. The executable stays a copy. The weights are assessed on their own origin, with no automatic grant of rights in them.

## 採否と受け手への影響

分離不能な表現が複製かどうかはこの定義で決められない。独自部分の権利は §5.6 に残す。

## 試作用差分

本文 5,249 → 5,235 語（-14）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -78,7 +78,6 @@

-  1.8  "Result" means any model, parameter set, weight, embedding, output, or
-       other data, in each case resulting, directly or indirectly, from
-       automated processing of the Work. A copy of the Work in any form,
-       including object code compiled from it and a copy contained in a Result,
-       is not itself a Result.
+  1.8  "Result" means any model, parameter set, weight, embedding, output or
+       other data resulting directly or indirectly from automated processing of
+       the Work. Exclude each copy of the Work itself, including compiled
+       object code, even within a Result.

```
