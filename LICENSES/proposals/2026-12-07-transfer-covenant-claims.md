# ACD-1.6 candidate: Align transfer covenant with non-IP claim successor scope

Status: AI-generated drafting proposal, not adopted; not legal advice or independent legal review. Base: [ACD-1.6-DRAFT.txt](https://github.com/yutapr0117-design/portfolio/blob/bfebe3bf79b2e0a87c383755fe7a7b428374e4d7/LICENSES/ACD-1.6-DRAFT.txt). [Existing legal-hole ledger](https://github.com/yutapr0117-design/portfolio/blob/bfebe3bf79b2e0a87c383755fe7a7b428374e4d7/LICENSES/ACD-1.6-LEGAL-HOLES.md). Scope: §2.5(d), §7.2(b), §7.5, §8.2(c); LH-8 adjacent; OSD 7.

## Problem and legal effect

Section 7.2(b) covers transferable rights underlying other claims, but the affirmative transfer covenant in §7.5 omits them. A Dedicator could transfer an assignable non-IP claim basis without expressly preserving the covenant. Limit the addition to rights that are legally transferable and within §2.5(d), not personal or regulatory powers.

## Exact clause-level trial (not operative)

Replace (line wrapping may be normalized):

```text
The Dedicator covenants to transfer, exclusively license, or grant a security interest in a Covered Right, or a Patent Claim that Section 2.5(b) reaches, only subject to this Dedication.
```

with:

```text
The Dedicator covenants to transfer, exclusively license, or grant a security interest in a Covered Right, a Patent Claim that Section 2.5(b) reaches, or a transferable right on which a claim that Section 2.5(d) reaches then rests, only subject to this Dedication.
```

## Adversarial acceptance cases

- Assignment of an assignable claim basis covered by §2.5(d) triggers the preservation promise
- a nontransferable personality right is unaffected
- an unrelated trademark right outside §2.5(d) is not brought in.

## Effect direction and integration

Adds a Dedicator-side obligation and potentially invokes §8.2(c). Does not purport to bind a purchaser contrary to applicable law. Requires explicit comparison of remedies and transfer burden.

Before adoption: compare 1.4, 1.5 and current 1.6; reconcile all CHANGES-ACD-1.6 comparison files, legal-hole ledger and clause reference in the same integration; verify repository checks and independent reading. No frozen text, submission target or gate is changed. No consensus or CI result is claimed. Review criteria: https://opensource.org/osd and https://opensource.org/licenses/review-process.
