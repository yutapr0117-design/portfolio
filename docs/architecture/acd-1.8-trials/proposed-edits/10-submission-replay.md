# §1.11 · 自動再送で事前通知を後付けできる読みを閉じる

ACD-EDIT18J-10 · OpenAI Codex (ChatGPT) · AI-generated · Unadopted ACD 1.8 trial amendment. No independent legal review.

[§1.11](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L98) · [§10.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L526) · [§10.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L564) · [1.7 change 10](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/CHANGES-ACD-1.7.txt#L99)

**Review question** ([OSD 10](https://opensource.org/osd) · [New licence standard 6 · present feasibility](https://opensource.org/licenses/review-process))

投稿キューが同じ内容を再送する間に初めて献呈の告知を出したとき、サーバー上の最後の受信を新規投稿と扱うと特許許諾の有無が逆転する。

## Proposed edit

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -104,3 +104,5 @@
        states that material submitted for inclusion is dedicated under this
-       Dedication and that this includes its patent licence. Material is
+       Dedication and that this includes its patent licence. For that notice,
+       an automatic retry counts as part of the original submission. Material
+       is
        excluded if it is marked, when sent, in the material or a record
```

## Where the wording matters

- **Example.** A queue retries an unchanged message after a notice first appears. The retry alone cannot supply pre-submission notice.
- **Control.** The author reads the notice and deliberately initiates a new submission. Apply the ordinary test to that act.
- **Cost or residual risk.** Recipients cannot treat a later delivery timestamp as evidence of new authority. Distinguishing a retry from a deliberate resubmission may require records.

## Effect to record if adopted

Automatic redelivery does not reset the time for advance notice of dedication and patent licensing.

Relative to the working draft at [cf5664b5e4](https://github.com/yutapr0117-design/portfolio/commit/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e), not a comparison with 1.4. Reconcile the historical change list separately.

**Word count** · 5,249 → 5,262 (+13) below the separator. Check from the repository root without changing the draft.

```sh
git apply --check docs/architecture/acd-1.8-trials/proposed-edits/10-submission-replay.md
```

For counter-reading and a vote. Record any adopted text and its impact in the same change as the draft edit.
