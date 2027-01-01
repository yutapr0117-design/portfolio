---
file: docs/architecture/acd-1.8-trials/CANDIDATE-2.3-MIXED-TRAINING-FEATURE.md
audience: 票の材料 / 審査者 / 次のセッションの実装者
status: candidate only; not adopted; not submitted
canonical-ref: ACD-1.8-DRAFT.txt §1.7, §1.8, §2.3(b)
---

# Candidate: mixed-training feature boundary in §2.3(b)

This is a candidate for the ACD-1.8 trial only. It does not alter a
frozen text, the submission target, the applied version, or the result of
any review. The question is whether a model feature can be treated as
learned from the Work when the same feature is independently supplied by
other material in the same processing run.

## Version boundary

ACD-1.8's operative patent-grant clause is §2.3(b). ACD-1.4's
submission-target comparison may use a different clause numbering,
including §8.4 in its comparison materials. Those clause numbers are not
interchangeable. This candidate analyzes only the ACD-1.8 §2.3(b) boundary
and does not amend any ACD-1.4 submission text.

## The existing boundary

ACD-1.8 §2.3(b) reaches a Patent Claim for a Computational Use or Result
when the infringing feature is one that the Work teaches or embodies, is
extracted from its content, or is learned from its content by processing it
alone or with other material. The next sentence says that a feature is not
learned or extracted from the Work merely because the Work was processed or
was the starting point for what was made.

That pair of sentences gives two clear endpoints but leaves a mixed case:
the Work and independent material both contain a route to the same feature.
Input-set membership is not causation, but a mixed run can still contain a
real contribution from the Work. The record must not silently choose either
extreme.

## Reproducible comparison

| Case | Work contains or teaches F | Independent material contains or teaches F | Work-specific evidence in the record | Proposed reading |
| --- | --- | --- | --- | --- |
| A — Work-specific | yes | no | the model's F is traceable to the Work's content | §2.3(b) may reach F, subject to the other limits in §2.3 and the Dedicator's control under §1.7 |
| B — unrelated input | no | yes | no Work-specific route to F | processing the Work in the same run does not, by itself, bring F within §2.3(b) |
| C — mixed supply | yes | yes | the record does not isolate the Work's contribution | do not infer F from input-set membership alone; preserve both the possibility of a genuine Work contribution and the limit against automatic extension |

Case C is the unresolved point. It is not enough to say that the Work was
present, and it is also not sound to assume that a mixed result never
contains a feature taught by the Work.

## Candidate wording options

These are alternatives for a later vote, not adopted text.

### Option 1 — keep the text and add an explanatory test

> For a mixed processing run, the presence of the Work in the input set
> does not by itself establish that a feature was learned from the Work.
> Compare the feature's content-level source and the other material
> processed with it. If the record identifies a contribution from the Work,
> apply the ordinary words of this paragraph; if it does not, do not infer
> that contribution from co-processing alone.

This preserves the current words while giving reviewers a repeatable
classification. Its cost is that “identifies a contribution” is evidentiary
language, not a new legal test.

### Option 2 — narrow the second sentence expressly

> A feature is not learned or extracted from the Work merely because the
> Work was processed, was the starting point for what was made, or was
> processed with other material that independently supplies that feature.

This blocks the clearest automatic-extension reading. Its cost is that
“independently supplies” may be difficult to establish for a distributed
training process, and it must not exclude a feature to which the Work made
a real contribution.

### Option 3 — leave the text unchanged and disclose the unresolved limit

State in the known-limits record that §2.3(b) does not define a causal
attribution method for mixed training. Require any comparison to identify
the Work, the independent material, the claimed feature, and the evidence
for each side, without treating the table as a legal conclusion.

This is the least text-changing option, but leaves the reviewer to decide
whether the existing words are sufficiently clear.

## Reverse risks and boundaries

- A record that only lists files in a training set is not evidence that the
  Work taught the claimed feature.
- A record that cannot isolate a single source is not evidence that the Work
  contributed nothing; shared or redundant sources can still matter.
- A model's output being similar to the Work is not, without more, proof
  that a patent feature was learned from the Work.
- This candidate does not license a Patent Claim the Dedicator does not
  control, does not turn a Result into a copy of the Work, and does not
  decide whether a claim is infringed under applicable law.
- The candidate does not create an additional ACD-1.4 §8.4 grant, or extend
  the ACD-1.8 §2.3(b) grant to a model whose relevant feature is supplied
  only by independent material. Conversely, it does not promise that a
  Work-specific contribution can be disproved merely because the run was
  mixed.

## Verification performed

At the base commit cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e:

1. Read the operative text of ACD-1.8 §1.7, §1.8, and §2.3(b) in
   docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt. The draft has no
   §8.4; any ACD-1.4 §8.4 reference is kept explicitly version-scoped.
2. Confirmed that this file is under docs/architecture/acd-1.8-trials/,
   so it is a trial note and not a LICENSES/ text.
3. Confirmed that LICENSES/FROZEN.md, LICENSE, and
   ACD-1.0.submission.md are not modified by this candidate.
4. Searched open Issue/PR titles and bodies for the exact mixed-training
   root cause before creating Issue #29200; no same-root-cause open pair
   was found.

Local checks to run on the PR branch:

~~~
git diff --check cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e..HEAD
rg -n "1\.7|1\.8|2\.3|8\.4|mixed|independent" docs/architecture/acd-1.8-trials/CANDIDATE-2.3-MIXED-TRAINING-FEATURE.md
~~~

The first command checks whitespace; the second checks that the
cross-references and the three comparison cases remain present. No legal
review or external OSI submission has been performed.

Candidate prepared by OpenAI Codex (ChatGPT) · AI-generated.
