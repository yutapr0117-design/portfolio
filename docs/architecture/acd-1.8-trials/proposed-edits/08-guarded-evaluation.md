# §1.9 · モデルを作らず評価指標だけを公開する利用を明記する

ACD-EDIT18J-08 · OpenAI Codex (ChatGPT) · AI-generated · Unadopted ACD 1.8 trial amendment. No independent legal review.

[§1.9](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L85) · [§1.8](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L79) · [§2.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L142) · [§2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156)

**Review question** ([OSD 6](https://opensource.org/osd) · [New licence standard 7 · unmet need](https://opensource.org/licenses/review-process))

モデル開発を目的としない性能比較で、テスト入力の処理とスコアの公表が同じ利用類型に入るか。開発目的の列挙に引きずられる余地がある。

## Proposed edit

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -85,4 +85,5 @@
   1.9  "Computational Use" means any automated processing of the Work, including
-       reproduction, indexing, retrieval, analysis, text and data mining, and
-       use as input to train, fine-tune, evaluate, align, distil, or otherwise
+       reproduction, indexing, retrieval, analysis, benchmarking with or
+       without model development, text and data mining, and use as input to
+       train, fine-tune, evaluate, align, distil, or otherwise
        develop a machine learning model, and the making, distribution, and use
```

## Where the wording matters

- **Example.** An independent lab runs test programs and publishes aggregate timings without developing a model. Benchmarking is an example of Computational Use.
- **Control.** A benchmark patent held solely by an unrelated vendor does not become licensed by publishing the table. The claim and feature tests still apply.
- **Cost or residual risk.** The added example costs words and may invite more examples. It supplies no evidence that a separate licence is needed for benchmarking alone.

## Effect to record if adopted

Benchmarking is named independently of machine learning. The definition still covers other automated processing.

Relative to the working draft at [cf5664b5e4](https://github.com/yutapr0117-design/portfolio/commit/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e), not a comparison with 1.4. Reconcile the historical change list separately.

**Word count** · 5,249 → 5,255 (+6) below the separator. Check from the repository root without changing the draft.

```sh
git apply --check docs/architecture/acd-1.8-trials/proposed-edits/08-guarded-evaluation.md
```

For counter-reading and a vote. Record any adopted text and its impact in the same change as the draft edit.
