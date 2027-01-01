# §1.9　計算処理を最後まで走らせずに中断した場合を許可の文言に残す

ACD-FOLD18-07 · 採決前の候補 · 作成　OpenAI Codex（ChatGPT） · AI-generated

[草案 §1.9](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L85-L89) · [関連条文](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156-L174) · [OSD 6](https://opensource.org/osd) · [OSD 10](https://opensource.org/osd)

途中結果を破棄した学習試行では、完成したモデルの有無が計算利用の許諾や特許の適用を左右するように見えやすい。

## 置換案

> automated processing of the Work, even if interrupted, including

**判定例**　一回の入力読込み後に中止した試行も計算利用とする。何も読み込まない予約ジョブには処理実績を仮定せず、§2.3 の侵害要件も残す。

**受け手への影響と反対理由**　受け手は完成を立証せずに済む。any の削除で対象が狭まる読みや、未実施の工程にまで特許許諾が及ぶ読みが強ければ原文を残す。

## 単独で試す差分

基準 `cf5664b5e4`。区切り線以下を空白で数えて 5,249 語 → 5,251 語（+2）。差分を取り出し、基準版で `git apply --check` を実行できる。採用時は別の読み手による反例と採決を経て、変更一覧と本文を同時に更新する。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -84,7 +84,7 @@

-  1.9  "Computational Use" means any automated processing of the Work, including
-       reproduction, indexing, retrieval, analysis, text and data mining, and
-       use as input to train, fine-tune, evaluate, align, distil, or otherwise
-       develop a machine learning model, and the making, distribution, and use
-       of a Result.
+  1.9  "Computational Use" means automated processing of the Work, even if
+       interrupted, including reproduction, indexing, retrieval, analysis, text
+       and data mining, and use as input to train, fine-tune, evaluate, align,
+       distil, or otherwise develop a machine learning model, and the making,
+       distribution, and use of a Result.

```
