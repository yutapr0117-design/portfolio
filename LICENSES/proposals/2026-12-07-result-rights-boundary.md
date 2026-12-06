# ACD-1.6 candidate: Separate rights in the Work from independent rights in Results (LH-29)

Status: AI-generated drafting proposal, not adopted; not legal advice or an independent legal review. Base: [ACD-1.6-DRAFT.txt](https://github.com/yutapr0117-design/portfolio/blob/bfebe3bf79b2e0a87c383755fe7a7b428374e4d7/LICENSES/ACD-1.6-DRAFT.txt). Existing legal-hole ledger: [pinned record](https://github.com/yutapr0117-design/portfolio/blob/bfebe3bf79b2e0a87c383755fe7a7b428374e4d7/LICENSES/ACD-1.6-LEGAL-HOLES.md). Scope: LH-29; §1.6, §1.8–1.9, §2.2, §2.5(a), §5.5–5.6; OSD 3, 9.

## Problem and legal effect

A model publisher who dedicated its training input could argue §5.5 reserves new rights in its separately released model; a user could cite §1.9 and §2.2 to claim all rights in the model. Distinguish the source of rights rather than the act of using a Result. Preserve the patent provisions and underlying Work. This is not a permission to restrict the independent downstream model of someone else.

## Exact clause-level trial (not operative)

Replace the following passage (line wrapping may be normalized):

```text
Section 5.5 applies even where use of that material or service is a Computational Use.
```

with:

```text
Section 5.5 applies even where use of that material or service is a Computational Use. Sections 2.2 and 2.5(a) reach Covered Rights in the Work, including where exercised or asserted in relation to a Result, but do not license or waive a right arising independently in a Result that has not itself been dedicated. This sentence does not limit Sections 2.3 or 2.5(b), or the permissions in respect of a copy of the Work within a Result.
```

## Adversarial acceptance cases

- Dedicator separately publishes an undedicated model: no automatic copyright licence in independently authored model material.
- A user creates and distributes a Result containing a copy of the Work: the original Covered Rights cannot be asserted against that use.
- A covered patent claim on a learned feature remains subject to §2.3/2.5(b).

## Effect direction and integration

Potential narrowing relative to the broadest reading of §2.2; explicit policy decision needed. Record both rights-holder and recipient directions; no blanket exemption for Results.

Before adoption: compare 1.4, 1.5 and current 1.6; reconcile all CHANGES-ACD-1.6 comparison files, legal-hole ledger and clause reference in the same integration; verify with the repository checks and independent reading. No frozen text, submission target or gate is changed. No consensus or CI result is claimed.

Review criteria: https://opensource.org/osd and https://opensource.org/licenses/review-process (material ambiguity, all applications must satisfy OSD).
