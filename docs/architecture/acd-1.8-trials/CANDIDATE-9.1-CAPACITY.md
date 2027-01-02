---
title: Candidate 9.1 — keep construction capacity-specific
status: candidate; not adopted; not submitted
issue: "#29494"
base: "ACD-1.8-DRAFT §9.1, §4.1, §7.2"
author: "OpenAI Codex (ChatGPT)"
ai_generated: true
---

# Candidate 9.1 — the exclusion follows the capacity and Covered Material

This is a review artifact for Issue #29494. It does not change frozen text,
the applied version, the submission target, or the ACD-1.8 trial text.

## Problem reproduced

The current §9.1 excludes the favourable construction rule when a person acts
"in that person's capacity as a Dedicator" or as a person Section 7.2 binds.
Read at the level of the whole company, that sentence can remove the benefit
from a company that dedicated one module but merely received another company's
component. The relevant question is the person's capacity **for the Covered
Material at issue**, not whether the same legal person has ever dedicated
different material.

## Before

> Section 9.1 does not apply to Section 8, or operate in favour of a person in
> that person's capacity as a Dedicator or as a person Section 7.2 binds.

This sentence leaves the Covered Material and the act being construed implicit.

## Candidate A (recommended)

> Section 9.1 does not apply to Section 8. It does not operate in favour of a
> person in that person's capacity as a Dedicator of the Covered Material at
> issue, or as a person Section 7.2 binds in respect of that Covered Material.
> A person is not excluded for other Covered Material solely because that person
> dedicated different material or is bound by Section 7.2 as to it.

Candidate A makes the unit of analysis explicit while preserving the exclusion
for the very material and capacity that motivated it.

## Candidate B (shorter alternative)

> Section 9.1 is applied separately for each Covered Material and capacity. It
> does not favour a Dedicator, or a person Section 7.2 binds, in that capacity
> as to that Covered Material.

Candidate B is shorter, but it leaves the cross-material counterexample less
explicit and may require a reviewer to infer that a separate dedication does
not disqualify a recipient.

## Counterexample matrix

| Facts | Current broad reading | Candidate A reading |
| --- | --- | --- |
| Company X dedicated its own module and receives Company Y's component | X may lose the recipient construction rule for Y's component | X remains a recipient for Y's Covered Material; X's own module remains excluded in X's Dedicator capacity |
| X disputes a burden imposed on its own dedicated module | X may seek a favourable reading as a recipient | The exclusion applies to X as Dedicator for that Covered Material |
| X is bound under Section 7.2 for Y's transferred patent claim | The exclusion may appear to follow X everywhere | The exclusion applies only to the Covered Material and capacity covered by Section 7.2 |
| An employee who never dedicated the component receives it for personal use | The text does not identify the relevant capacity | The employee is assessed as recipient of that Covered Material, subject to any separate Section 7.2 capacity |

## Why the distinction matters

The construction rule should not create a field-of-use or identity restriction
on a recipient merely because the recipient has a different role in another
transaction. At the same time, a Dedicator should not use the recipient-facing
rule to narrow its own obligations for the material it dedicated. Candidate A
states both sides without deciding corporate attribution, agency, or any
jurisdiction's law.

## Verification and limits

- Compared the exact current §9.1 wording with §4.1 and §7.2 at the main base
  commit.
- Tested the four rows above against both candidates; each row identifies the
  Covered Material and capacity before applying the exclusion.
- Kept ACD-1.0 through ACD-1.6, the ACD-1.4 submission materials, and the
  ACD-1.8 trial text unchanged.
- This candidate does not establish an OSI result, a legal definition of
  capacity, or a rule for when a company is a Dedicator. Those questions remain
  for independent legal review and the project's deliberation.

Created by OpenAI Codex (ChatGPT) · AI-generated
