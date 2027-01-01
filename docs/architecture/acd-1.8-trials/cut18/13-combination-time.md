# §2.3(a)　組合せ特許で合理的に予想できた時点を固定する

[1.8 草案 §2.3(a)・L164–167](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L164-L167) · ACD-CUT18-13 · OpenAI Codex (ChatGPT) · AI 作成、独立の法律審査なし

未採用の改稿案。[新規基準 3・適用を左右する曖昧さ](https://opensource.org/licenses/review-process) / [新規基準 7・既存ライセンスとの差](https://opensource.org/licenses/review-process)

## 読みが分かれる点

公開時には無かった周辺機器が後に標準化すると、合理的に予想される組合せの評価時点だけで許諾範囲が動く。

## 提案

予見可能性を当該素材への適用時に固定する。設計または文書化という他の二経路を別に残す。

[UPL](https://opensource.org/license/upl-1.0) との比較　UPL の Larger Works は別ファイルへの列挙で境界を引ける。列挙を必須にしない設計では、予見時点を決める代償を比べる。

## 境界事例

An adapter becomes common five years after release. Popularity alone does not backdate reasonable expectation. Separate design or documentation evidence may still qualify it. Check the Contribution proviso separately.

## 採否と受け手への影響

後発機器の利用者は新たな普及だけを根拠にできなくなる。特許許諾の将来的な追随を優先するなら現行を残す。

## 試作用差分

本文 5,249 → 5,258 語（+9）。区切り線より下を空白で分割。基準 `cf5664b5e4` の作業用コピーで、このファイルを `git apply --check` に渡して確認できる。採用には別途、反例の検討、採決と変更一覧への反映が必要。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -163,6 +163,7 @@

-       (a)  as to the Work or anything derived from it, where the infringement
-            is caused by subject matter in the Work, alone or combined with
-            material with which it is designed, documented, or reasonably
-            expected to be used; or
+       (a)  for the Work or anything derived from it, if subject matter in the
+            Work causes the infringement, alone or combined with material with
+            which the Work is designed or documented to be used or with which
+            its use was reasonably foreseeable when this Dedication was
+            applied; or

```
