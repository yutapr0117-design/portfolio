# ACD-1.6 candidate: Prevent database-layer rights from re-restricting ACD material (LH-46)

Status: AI-generated drafting proposal, not adopted; not legal advice or an independent legal review. Base: [ACD-1.6-DRAFT.txt](https://github.com/yutapr0117-design/portfolio/blob/bfebe3bf79b2e0a87c383755fe7a7b428374e4d7/LICENSES/ACD-1.6-DRAFT.txt). Existing legal-hole ledger: [pinned record](https://github.com/yutapr0117-design/portfolio/blob/bfebe3bf79b2e0a87c383755fe7a7b428374e4d7/LICENSES/ACD-1.6-LEGAL-HOLES.md). Scope: LH-46; §1.6, §5.5–5.6; Directive 96/9/EC Arts 7, 10(3); OSD 1, 3, 9.

## Problem and legal effect

A Dedicator republishes dedicated records in an updated database, then invokes its independent sui generis database right against bulk extraction of those records. Existing §5.6 protects copies and contractual or technical terms, not expressly the independent database right reserved by §5.5(a). The narrowly scoped covenant targets that route without licensing the structure or independent additions. Statutory third-party rights remain unaffected (§6.1). Source: https://eur-lex.europa.eu/eli/dir/1996/9/oj (the statute is a review reference; no assertion that the draft overrides mandatory law).

## Exact clause-level trial (not operative)

Replace the following passage (line wrapping may be normalized):

```text
A copy of any part of the Work contained in that material remains the Work, and nothing in Section 5.5 lets the terms or measures it names restrict what may be done with that copy.
```

with:

```text
A copy of any part of the Work contained in that material remains the Work, and nothing in Section 5.5 lets the terms or measures it names restrict what may be done with that copy. The Dedicator covenants not to assert an independently arising database right in that material against the extraction or re-utilisation of the Work from it, to the extent the act extracts or re-utilises the Work and not other protected material.
```

## Adversarial acceptance cases

- Bulk extraction solely of identifiable dedicated rows: no assertion by that Dedicator under the new covenant.
- Extraction also of independently added records: their rights are not waived.
- A different database maker with its own rights is not bound merely because it incorporated the Work.

## Effect direction and integration

Wider freedom for recipients and narrower rights of a Dedicator maintaining a mixed database; a substantive change. Evaluate mixed extractions and §8.2(c) remedies explicitly before adoption.

Before adoption: compare 1.4, 1.5 and current 1.6; reconcile all CHANGES-ACD-1.6 comparison files, legal-hole ledger and clause reference in the same integration; verify with the repository checks and independent reading. No frozen text, submission target or gate is changed. No consensus or CI result is claimed.

Review criteria: https://opensource.org/osd and https://opensource.org/licenses/review-process (material ambiguity, all applications must satisfy OSD).
