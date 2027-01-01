# §1.3 · 一人が二つの権限で行った献呈の効力を切り分ける

ACD-EDIT18J-02 · OpenAI Codex (ChatGPT) · AI-generated · Unadopted ACD 1.8 trial amendment. No independent legal review.

[§1.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L40) · [§10.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L526) · [§10.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L564) · [1.7 change 2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/CHANGES-ACD-1.7.txt#L44)

**Review question** ([New licence standard 3 · material ambiguity](https://opensource.org/licenses/review-process) · [New licence standard 1 · reusability](https://opensource.org/licenses/review-process))

同じ保守者が個人の修正と雇用主のコードを同時に公開した。雇用主の代理権に欠陥がある場合、別人間の独立性だけで個人の行為を救えるか。

## Proposed edit

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -41,5 +41,6 @@
        through another with that person's authority. For each Dedicator the Work
-       is the material to which that person has applied it. This Dedication
-       operates severally. Failure of one Dedicator's act does not affect
-       another's. Neither succession to a Dedicator nor inclusion in Section 7.2
+       is the material to which that person has applied it. Each application
+       stands separately. Failure of one does not invalidate another, even by
+       the same person acting in another capacity. Neither succession to a
+       Dedicator nor inclusion in Section 7.2
        makes a person a Dedicator.
```

## Where the wording matters

- **Example.** A maintainer applies the notice to her own fix and purports to act for a company. Lack of company authority alone leaves her own effective act intact.
- **Control.** If the company owns the fix too, independence supplies no missing rights or authority.
- **Cost or residual risk.** A publisher has less room to unwind both acts together. A single indivisible act may still raise a question of construction.

## Effect to record if adopted

An ineffective application in one capacity does not itself defeat a separate application by the same actor.

Relative to the working draft at [cf5664b5e4](https://github.com/yutapr0117-design/portfolio/commit/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e), not a comparison with 1.4. Reconcile the historical change list separately.

**Word count** · 5,249 → 5,256 (+7) below the separator. Check from the repository root without changing the draft.

```sh
git apply --check docs/architecture/acd-1.8-trials/proposed-edits/02-independent-acts.md
```

For counter-reading and a vote. Record any adopted text and its impact in the same change as the draft edit.
