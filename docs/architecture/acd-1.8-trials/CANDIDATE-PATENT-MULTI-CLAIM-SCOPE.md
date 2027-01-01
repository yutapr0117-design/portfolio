# Candidate: claim-by-claim scope for one act and one transaction

Status: candidate disclosure for review; this file does not amend the frozen ACD-1.4 text or change SUBMISSION-TARGET.

## Problem

ACD-1.4 §§8.3–8.5 make the patent grant and covenant act-specific, claim-specific, and limited to patent claims the Dedicator owns or controls. A worked example that discusses one covered claim for a sale or use can nevertheless be read as implying that every claim implicated by the same device or transaction is covered. That inference would overstate the recipient's protection and could be mistaken for a representation that the entire apparatus is safe to sell or use.

Issue: https://github.com/yutapr0117-design/portfolio/issues/28232

## Proposed disclosure (candidate wording, not adopted text)

> A licence or covenant under Sections 8.1 or 8.4 is evaluated claim by claim and act by act. The fact that one patent claim is reached for a sale, use, or other act does not reach a different claim merely because the same device or transaction is involved. A claim is covered only if the act described by the relevant Section would infringe that claim and the Dedicator owns or controls it under Section 8.5. This example does not represent or warrant that the device is free of other patent claims.

This wording is deliberately explanatory: it preserves the operative boundary in §§8.3–8.5 rather than creating a new warranty or expanding the grant.

## Reproducible examples

| Scenario | Claim-by-claim result | Recipient-facing consequence |
| --- | --- | --- |
| A sale of a device would infringe claim A, the Work teaches or embodies the relevant feature, and the Dedicator owns or controls claim A. | Claim A is evaluated under the applicable act and may be covered. | The conclusion is limited to claim A and that act. |
| The same sale also implicates claim B, but claim B is owned by a third party or the described act would not infringe claim B. | Claim B is not covered by the Dedicator's grant or covenant. | Coverage of claim A is not whole-device safety and does not imply coverage of claim B. |
| The same transaction implicates claim C only through a combination that does not involve the Work, or the §8.4 causation condition is not met. | The relevant condition for claim C is unsatisfied. | The transaction must not be presented as covered merely because it is the same sale. |
| Claim A is unchanged but the proposed act changes from sale to storage, import, or use. | The new act is evaluated separately against the act list in §§8.1 and 8.4. | A result for one act cannot be copied to another act without a separate analysis. |
| The Dedicator cannot grant claim D without a payment or other obligation. | Section 8.5 excludes claim D from the owned-or-controlled scope. | No warranty or implied substitute for control is created. |

## Review value

- Recipients get a concrete counterexample to the common but incorrect whole-device inference.
- Dedicator and reviewer can reproduce the result by identifying the act, the individual claim, the Work-related feature or causation, and §8.5 control in that order.
- The disclosure makes §8.3's act-by-act rule and §8.4's independent grant legible without changing the frozen operative clauses.
- It prevents the example from being read as a warranty against third-party claims, consistent with §8.5.

## Boundaries

This is a candidate explanation only. It does not decide infringement, ownership, validity, exhaustion, or any other legal question; it does not add claims, acts, remedies, or warranties; and it must be reviewed against the exact submission version before adoption. The OSD/review-process reference used by Issue #28232 is a review aid, not an OSI determination.

作成: OpenAI Codex (ChatGPT) · AI-generated