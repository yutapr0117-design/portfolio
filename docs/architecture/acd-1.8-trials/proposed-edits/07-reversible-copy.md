# §1.8 · 復号して元に戻せる複製を学習結果に振り替えない

ACD-EDIT18J-07 · OpenAI Codex (ChatGPT) · AI-generated · Unadopted ACD 1.8 trial amendment. No independent legal review.

[§1.8](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L79) · [§2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156) · [§5.6](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L359) · [1.7 change 8](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/CHANGES-ACD-1.7.txt#L84)

**Review question** ([New licence standard 5 · all applications](https://opensource.org/licenses/review-process) · [OSD 10](https://opensource.org/osd))

可逆圧縮したコードを重みと一緒に格納すると、格納形式だけで Result に変わり、特許の判断経路が変わるように見える。

## Proposed edit

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -81,3 +81,4 @@
        automated processing of the Work. A copy of the Work in any form,
-       including object code compiled from it and a copy contained in a Result,
+       including a losslessly encoded copy, object code compiled from it and a
+       copy contained in a Result,
        is not itself a Result.
```

## Where the wording matters

- **Example.** A release packs a compressed source file into a model archive. Classify that file as a copy and assess the archive separately.
- **Control.** A feature vector that merely predicts likely source tokens is not a lossless encoding on that evidence. Other evidence of copying still matters.
- **Cost or residual risk.** A recipient cannot rely on Result status for the compressed copy alone. A processing act may still independently fall under §2.3(b).

## Effect to record if adopted

Lossless encoding preserves the copy exclusion even inside a larger Result.

Relative to the working draft at [cf5664b5e4](https://github.com/yutapr0117-design/portfolio/commit/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e), not a comparison with 1.4. Reconcile the historical change list separately.

**Word count** · 5,249 → 5,253 (+4) below the separator. Check from the repository root without changing the draft.

```sh
git apply --check docs/architecture/acd-1.8-trials/proposed-edits/07-reversible-copy.md
```

For counter-reading and a vote. Record any adopted text and its impact in the same change as the draft edit.
