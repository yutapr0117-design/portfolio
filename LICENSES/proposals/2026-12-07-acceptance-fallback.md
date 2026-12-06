# ACD-1.6 candidate: Provide a narrowly scoped acceptance fallback (LH-70)

Status: AI-generated drafting proposal, not adopted; not legal advice or independent legal review. Base: [ACD-1.6-DRAFT.txt](https://github.com/yutapr0117-design/portfolio/blob/bfebe3bf79b2e0a87c383755fe7a7b428374e4d7/LICENSES/ACD-1.6-DRAFT.txt). [Existing legal-hole ledger](https://github.com/yutapr0117-design/portfolio/blob/bfebe3bf79b2e0a87c383755fe7a7b428374e4d7/LICENSES/ACD-1.6-LEGAL-HOLES.md). Scope: LH-70; §2.4, §4.2; OSD 7.

## Problem and legal effect

An unconditional grant may be treated as an offer where bilateral agreement is required. Avoid falsely declaring that an unaware person's act legally constitutes consent. BGB §151 concerns acceptance without notification, not automatic acceptance: https://www.gesetze-im-internet.de/bgb/__151.html.

## Exact clause-level trial (not operative)

Replace (line wrapping may be normalized):

```text
You need not know of or accept this Dedication, give attribution, reproduce a notice, state changes, disclose source, license anything on any terms, or inform anyone of anything.
```

with:

```text
You need not know of or accept this Dedication, give attribution, reproduce a notice, state changes, disclose source, license anything on any terms, or inform anyone of anything. Where applicable law nevertheless requires acceptance for a licence to take effect, the Dedicator offers the licence on these terms and waives notice of acceptance to the extent permitted by law; an act exercising the offered licence may constitute acceptance under that law.
```

## Adversarial acceptance cases

- A knowing user exercises a licence without notification
- an unaware recipient is not deemed to have accepted contrary to mandatory law
- a jurisdiction recognizing unilateral permission adds no acceptance step.

## Effect direction and integration

Fallback may improve formation without creating an ACD-imposed condition; pre-acceptance transfer risks remain. Compare with existing ledger suggestion, which says any use accepts.

Before adoption: compare 1.4, 1.5 and current 1.6; reconcile all CHANGES-ACD-1.6 comparison files, legal-hole ledger and clause reference in the same integration; verify repository checks and independent reading. No frozen text, submission target or gate is changed. No consensus or CI result is claimed. Review criteria: https://opensource.org/osd and https://opensource.org/licenses/review-process.
