---
title: Candidate A3 — distinguish source permission from source-availability evidence
status: candidate; not adopted; not submitted
issue: "#29329"
base: "ACD-1.8-DRAFT §2.2, §4.2, §8.1; FAQ A3"
comparison: "MPL-2.0 §3.2 (source-offer mechanics)"
author: "OpenAI Codex (ChatGPT)"
ai_generated: true
---

# Candidate A3 — source-availability evidence is a separate fact

This is a review artifact for Issue #29329. It does not change the frozen
licence text, the applied version, or the ACD-1.8 trial text.

## Problem reproduced

The current FAQ A3 correctly says that a recipient has no notice or source-supply
duty under ACD. It then discusses an executable copy and reverse engineering.
Those are different propositions:

1. the Dedication grants permission to inspect or modify the copy; and
2. the distributor has actually made editable source available in the preferred
   form for modification.

A licence notice on a binary cannot prove (2). A decompiler, an unrelated
repository, or a source archive for another version cannot prove (2) either.
Treating any of those as evidence would make an OSD 2 comparison
non-reproducible.

## Proposed FAQ A3 replacement (Candidate A, recommended)

> Nothing in this Dedication requires You to disclose or provide source, and
> this permission rule is not evidence that editable source accompanies an
> executable copy. For an OSD 2 review, record source availability separately:
> identify the exact executable, the matching source archive or repository,
> the revision or digest, and the public retrieval path. A licence notice alone,
> reverse engineering, or source for another revision is not a source-availability
> record. This evidence checklist does not add a condition to any permission
> granted by this Dedication.

Candidate A is intentionally a review/evidence clarification. It does not turn
the ACD grant into an obligation to publish source.

## Optional licence-text candidate (Candidate B)

If the editors decide that the distinction belongs in the trial text, append to
§4.2 after the sentence mentioning source:

> That sentence states no fact about whether source is supplied with any copy;
> the availability of editable source, if relevant to a distribution practice,
> must be checked separately and is not established by this Dedication's notice.

Candidate B is more visible to a licence reader, but it lengthens a grant clause
and may be read as an external distribution rule. Candidate A is therefore the
recommended first step.

## Reproducible evidence matrix

| Distribution observation | Evidence of matching editable source? | Why |
| --- | --- | --- |
| Binary + public URL to source archive with matching digest | Yes, subject to checking the URL and digest | The source identity and retrieval path are testable. |
| Binary + ACD/MIT/MPL notice only | No | A notice identifies terms, not a source payload or path. |
| Binary + decompiler instructions | No | A reconstruction tool is not the preferred source form supplied by the distributor. |
| Binary + source tree for a different revision | No | The claimed source does not correspond to the observed executable. |
| Hosted execution with no copy delivered | Not determined by this check | Access to a service does not by itself identify a source distribution. |

## Comparison and limits

MPL-2.0 §3.2 uses an express source-offer mechanism; ACD's current text does
not. The comparison must therefore report that textual difference rather than
claim that ACD provides the same source-access result. Conversely, this
candidate does not decide whether a particular distribution is open source,
whether a separate contract supplies source, or whether a jurisdiction imposes
a source duty.

## Verification performed

- Compared the current FAQ A3 with ACD-1.8 §4.2 and §8.1 at the main base
  commit.
- Checked the four matrix cases above against the wording; only a matching,
  retrievable source artifact satisfies the evidence test.
- Kept the frozen texts, SUBMISSION-TARGET: ACD-1.4, and the ACD-1.6
  applied version unchanged.
- This file is a candidate for independent review; it is not a legal opinion,
  an OSI decision, or proof of OSD compliance.

Created by OpenAI Codex (ChatGPT) · AI-generated
