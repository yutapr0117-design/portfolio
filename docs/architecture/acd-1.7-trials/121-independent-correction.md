## ACD 1.7 trial 121 — independent correction after a test or selection signal

**Status:** comparison material only. This file is not part of the Dedication, does not change ACD-1.7-DRAFT.txt, and does not change the frozen text or submission target.

**Base:** main `cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e`  
**Issue:** #25849  
**Existing adjacent trial:** `006-learned-feature.md` (general “processed / starting point” boundary)

### Exact clause under test

Current ACD-1.7 §2.3(b), after the positive routes:

> A feature is not learned or extracted from the Work merely because the Work was processed, or was the starting point for what was made.

Candidate wording for the same sentence:

> A feature is not learned or extracted from the Work merely because the Work was processed, was the starting point for what was made, or supplied only a test result, error report, or selection signal.

The candidate adds one narrow guard. It does not remove the positive routes “teaches”, “embodies”, “extracted from its content”, or “learned from its content”. The word **only** is deliberate: a test result does not exclude a feature when the feature was also learned from the Work’s content.

### Reproduction matrix

| Case | Facts held fixed | §2.3(b) reading under test | Expected result |
|---|---|---|---|
| A — positive | The Work contains a sorting algorithm and its documentation; the recipient implements that algorithm after reading the Work | The feature is taught or embodied by the Work | The patent route remains in scope |
| B — independent correction | The Work is run only as a test input. A failing assertion and error log identify a defect. The recipient designs a different correction from an independent specification; the Work does not teach or embody the correction | The Work supplied an error signal only | The signal alone does not make the correction learned or extracted from the Work |
| C — independent selection | The Work is used to rank three independently designed implementations. The recipient selects one using the score, but the selected implementation’s feature came from a separate specification and is not in the Work | The Work supplied a selection signal only | The signal alone does not make the selected feature learned or extracted |
| D — mixed provenance | The Work contains examples that teach the feature, and the same run also supplies a failing test result | The feature is learned from content and the signal is only an additional fact | The positive route is preserved; the candidate must not erase coverage merely because a signal also occurred |

### Why this is separate from trial 006

Trial 006 tests the broad proposition that processing a Work or using it as a starting point is not, by itself, proof of learning or extraction. This trial fixes a different observable boundary: a test failure, error report, or selection score can be the **reason to investigate or choose** an independently supplied feature without being the feature’s source. The two trials should not be counted as one change or silently combined.

### Effects and limits

- **Recipient:** clearer protection against treating an independent correction or selected implementation as learned from the Work solely because the Work generated a signal.
- **Dedicator:** clearer exclusion of patent coverage for a feature that the Work neither teaches, embodies, nor supplies as content; the Dedicator cannot use this candidate to exclude a feature actually learned from the content.
- **§2.3(a) boundary:** unchanged. A Work or a derivative that itself practices a claim remains tested through paragraph (a); this trial must not move that case into paragraph (b).
- **Adoption risk:** “error report” and “selection signal” may be too narrow for a different court’s description of provenance, and “feature” still requires a legal/factual determination. The candidate must not be adopted merely because these examples are convenient.
- **Negative control:** replacing “supplied only a test result, error report, or selection signal” with “supplied a test result, error report, or selection signal” would exclude a feature even when the Work’s content also taught it; that variant is rejected.

### Reproduction checks

1. Fetch the base §2.3(b) from the pinned main SHA and assert the current sentence occurs exactly once.
2. Assert the candidate sentence occurs exactly once in this file.
3. Run the four rows above with the same Work, claim, and recipient while changing only provenance:
   - A and D have a content route;
   - B and C have signal-only provenance;
   - none of B or C changes the §2.3(a) Work/derivative route.
4. Confirm that the frozen files, `SUBMISSION-TARGET: ACD-1.4`, and `LICENSE` application notice are outside the diff.

Created by OpenAI Codex (ChatGPT) · AI-generated. No legal review or OSI determination is claimed.
