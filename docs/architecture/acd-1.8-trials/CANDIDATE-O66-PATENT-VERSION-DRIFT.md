---
file: docs/architecture/acd-1.8-trials/CANDIDATE-O66-PATENT-VERSION-DRIFT.md
audience: OSI reviewers and the five-person ACD trial decision
last-updated: 2027-01-01
canonical-ref: docs/architecture/acd-1.8-trials/KNOWN-LIMITS-DELTA.md
---

# O66 — patent permission and version drift

<!-- acd-continuous:O66PatentVersionDrift -->

作成: OpenAI Codex (ChatGPT) · AI-generated

This is an **unadopted trial note**, not licence text and not submission material. It does not
change the frozen texts, `SUBMISSION-TARGET: ACD-1.4`, or the applied ACD-1.6. Legal review
and the five-person decision are still absent.

## Question

Issue #27891 asks whether the proposed gap survives a versioned release. A separate patent
addendum beside a zero-condition licence can name a claim and a release, but a later release
may add a contributor or change the covered material. The addendum then has to identify both
the authority for the new claim and the exact release to which it applies. This is distinct
from #27097, which compares UPL with a 0BSD-style arrangement; this note tests synchronization
and reproducibility, not whether UPL is a substitute.

The question is deliberately narrower than “does 0BSD grant or deny patents?” Patent silence
does not settle the legal effect of an implied licence. The test asks whether a reviewer can
reproduce the claimed coverage from the public artefacts and whether the result changes when
only the release/addendum relationship changes.

## Controlled comparison

Keep one code body, one patent claim, and one intended computational use fixed. Record the
following four releases:

| case | release event | separate addendum |
| --- | --- | --- |
| A | v1, one Dedicator A | none |
| B | v1, A's claim is named | addendum v1 names A and the v1 digest |
| C | v2 adds contributor B and new material | addendum v1 is left unchanged |
| D | v2 adds B and the addendum is revised | addendum v2 names the authority for A and B and the v2 digest |

For every case, record: the Dedicator and contributor, the date each person applied the
Dedication, the claim owner or controller at that date and later, the addendum identifier
and digest, the public lookup path, and the act being tested (distribution, a model, or a
Result). Do not infer a grant merely from a version label.

## Reproduction and decision rule

Run the same comparison after changing only one input at a time:

1. remove the addendum while retaining the code and version;
2. retain the addendum but change the release digest;
3. add B without changing the addendum;
4. change only the claim controller.

A useful result must state whether the recipient reaches the same conclusion in B, C and D,
and whether an independent reviewer can locate the evidence without relying on an unpublished
agreement. If C and D cannot be distinguished from the public record, the synchronisation
argument is not evidence for a gap and should be withdrawn. If ACD's direct, per-Dedicator
grant in trial §2.3–§2.4 gives a different, reproducible result, report that as an operational
difference only; it is not a legal conclusion or a prediction of OSI approval.

## Acceptance limits

- Do not state that 0BSD, MIT-0, or the Unlicense grants or withholds a patent licence.
- Do not treat a separate addendum as part of an approved licence without a separate review.
- Keep the result in this trial directory until the owner and the five-person decision select it.
- If the controlled comparison fails to isolate version drift, record the failure and remove the
  synchronisation claim instead of adding another example.

Sources: [Issue #27891](https://github.com/yutapr0117-design/portfolio/issues/27891),
[O66](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.objection-map.md#L109),
[ACD-1.8 §2.3–§2.4](ACD-1.8-DRAFT.txt#L156-L205), and the B10 comparison in
[REVIEWERS.md](../../LICENSES/REVIEWERS.md).
