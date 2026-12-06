# ACD-1.6 candidate: Resolve whose Work determines Contribution status (LH-20)

Status: AI-generated drafting proposal, not adopted; not legal advice or an independent legal review. Base: [ACD-1.6-DRAFT.txt](https://github.com/yutapr0117-design/portfolio/blob/bfebe3bf79b2e0a87c383755fe7a7b428374e4d7/LICENSES/ACD-1.6-DRAFT.txt). Existing legal-hole ledger: [pinned record](https://github.com/yutapr0117-design/portfolio/blob/bfebe3bf79b2e0a87c383755fe7a7b428374e4d7/LICENSES/ACD-1.6-LEGAL-HOLES.md). Scope: LH-20; §1.3, §1.11, §10.4; OSD 7.

## Problem and legal effect

Section 1.3 makes Work relative to each Dedicator. A first-time contributor has not yet become a Dedicator for the patch; reading 'the Work' relative to that contributor makes §1.11 circular. Anchor the offered material to the existing Dedicator, not to the submitter. The venue notice, intent to include, exclusions and patent notice requirements remain unchanged.

## Exact clause-level trial (not operative)

Replace the following passage (line wrapping may be normalized):

```text
to a Dedicator,
       repository, or forum, in each case one that offers the Work, to the
       public or to those invited to contribute
```

with:

```text
to a Dedicator, repository, or forum, in each case one that offers material to which a Dedicator has applied this Dedication, to the public or to those invited to contribute
```

## Adversarial acceptance cases

- An outsider submits a patch to an existing ACD project with the prescribed venue notice: it can qualify before the submitter becomes a Dedicator.
- A general discussion forum merely mentioning ACD does not qualify without offering dedicated material and the prescribed notice.
- A patch marked discussion-only remains excluded.

## Effect direction and integration

Clarification on the intended reading; expands coverage relative to a circular restrictive reading, including contributor-side patent grants. Check the effect against 1.4 and 1.5; do not describe it as purely editorial.

Before adoption: compare 1.4, 1.5 and current 1.6; reconcile all CHANGES-ACD-1.6 comparison files, legal-hole ledger and clause reference in the same integration; verify with the repository checks and independent reading. No frozen text, submission target or gate is changed. No consensus or CI result is claimed.

Review criteria: https://opensource.org/osd and https://opensource.org/licenses/review-process (material ambiguity, all applications must satisfy OSD).
