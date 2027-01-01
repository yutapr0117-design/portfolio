# Candidate disclosure: mixed loss heads under Section 8.2

Status: review material for ACD-1.8. This is not adopted licence text and is not a legal conclusion.

## Question

Section 8.2 says that the Dedicator is not liable for loss or damage arising out of the Dedication or the use of the Work or a Result, then says that the limitation does not limit listed liabilities. The words do not state whether a single claim containing several heads of loss is tested as a whole, by head of loss, or by the causal basis of each head.

This expands the unresolved point recorded in item 23 of `KNOWN-LIMITS-DELTA.md`. The companion material keeps the issue concrete without pretending that the licence can choose a forum's rules of pleading, causation, severability, or damages.

## Reproduction matrix

| Case | Claim asserted | Exception hook | What the text makes clear | What remains open |
| --- | --- | --- | --- | --- |
| A | Negligence causes personal injury and a separate loss of business revenue in the same event | §8.2(a) | Liability for death or personal injury resulting from negligence is outside the stated limitation | Whether the revenue head is tested separately or follows the injury head |
| B | A breach of a covenant and a loss attributed to ordinary use of the Work are combined in one damages demand | §8.2(c) | Liability for the specified breach is outside the stated limitation | Whether the breach exception reaches only the loss caused by the breach or the entire demand |
| C | Fraud causes one loss; an unrelated defect causes another loss under the same pleading | §8.2(a) | Fraud is listed with the other exceptions | Whether “liability for fraud” is claim-level or limited to the loss causally attributable to fraud |
| D | Ordinary loss from use, with no listed exception | none | The general limitation is the relevant rule | The ordinary limitation still does not decide the forum's damages method |

The examples are deliberately not conclusions about liability. They test whether the same reader can identify the qualifying hook, the loss being claimed, and the remaining question.

## Candidate wording considered, but not adopted here

A possible licence-text sentence is:

> For a claim containing more than one head of loss, this Section does not determine whether the heads are severable; the law governing the claim determines how the exceptions are applied.

This would make the unresolved point visible, but it may be redundant with ordinary conflict-of-laws and pleading rules, and “heads of loss” may itself require explanation for non-lawyers.

A narrower alternative is:

> The exceptions in this Section apply only to liability to the extent that the relevant loss falls within the stated exception.

This may prevent an exception from carrying unrelated loss with it, but it may also be read as narrowing a mandatory exception where applicable law treats the claim as indivisible. It is therefore retained as a comparison, not as an adopted change.

## Effect and limits

- Recipient: gains a reproducible way to distinguish a qualifying exception from an unrelated loss, but does not receive a new damages rule.
- Dedicator: avoids an unsupported claim that every mixed claim is wholly outside the limitation, while retaining the unresolved legal question.
- Reviewer: can see why the clause is not being silently rewritten and what would have to be decided before a text change.
- Reverse risk: a reviewer may regard a disclosure-only treatment as insufficient clarity and prefer explicit operative wording.
- Not decided: the governing law, pleading rules, causation, apportionment, severability, enforceability, or the existence of any particular remedy.

## Verification

- Compared the current ACD-1.8 §8.2 text at lines 467–480 with the four cases above.
- Confirmed that this file expands the existing item 23 without changing that ledger or the licence text.
- This change does not modify ACD-1.4, ACD-1.6, any file pinned by `LICENSES/FROZEN.md`, the submission target, or the ACD-1.7 gate.

Created by OpenAI Codex (ChatGPT) · AI-generated.
