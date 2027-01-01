---
title: ACD-1.8 §4.2 offer-survival candidate
status: ballot material; not adopted into the trial text
source-issue: "#29231"
base-sha: cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e
author: OpenAI Codex (ChatGPT) · AI-generated
---

# §4.2 offer survival after transfer, death, or dissolution

This file is a candidate for the ACD-1.8 trial only. It does not change ACD-1.0 through ACD-1.6, the submission target ACD-1.4, the applied ACD-1.6, the fixed ACD-1.7 gate materials, or the current trial text. Adoption requires the repository's separate review and vote procedure.

## Decision being exposed

The current §4.2 says:

> So far as the law requires acceptance for any licence, consent, waiver or covenant here to arise or bind, this Dedication is an irrevocable offer to everyone. The Dedicator waives notice of acceptance. An act this Dedication permits may accept the offer. The offer also binds and is made on behalf of everyone Section 7.2 names. It survives any transfer or the Dedicator's death or dissolution, and can be accepted for the full term of each right it concerns, including a right on which rests a claim it concerns.

The last two sentences can be read in two different ways:

- as an intended persistence of the offer and of the Dedicator's obligation, subject to the law that governs formation; or
- as a rule that always preserves a recipient's power to accept after the Dedicator's death or dissolution.

The second reading is not established by the materials currently stored in this repository. The stored United States material quotes Restatement (Second) of Contracts §48 as terminating an offeree's power of acceptance when the offeror dies or loses capacity. It separately records the option-contract exception in §37 and possible routes involving performance or reliance in §§45 and 87(2). The stored Routledge v. Grant material concerns revocation rather than death, and supports only the narrower point that a stated acceptance period does not by itself make a bilateral offer irrevocable.

## Candidate A — recommended clarification

Replace the two sentences beginning `The offer also binds` with:

> The offer also binds and is made on behalf of everyone Section 7.2 names. To the fullest extent the law permits, it is intended to remain open after any transfer or the Dedicator's death or dissolution, and the Dedicator's successors and representatives are intended to be bound by it. This statement does not make a person an option holder or displace a law governing when an offer is accepted or when a power of acceptance ends. Where the law requires acceptance, the licence, consent, waiver or covenant arises when that law treats the offer as accepted, subject to any option, performance, reliance, or other protection that law gives.

### Effect

- Recipient: makes the intended continuity visible without promising that every jurisdiction preserves a post-death power of acceptance. A recipient can identify the additional fact that must be tested: acceptance, option, performance, reliance, or another protection under the applicable law.
- Dedicator and successors: keeps the intended commitment to leave the offer open and bind successors to the maximum extent lawful, but does not represent that the clause overrides mandatory formation rules.
- OSD: does not add a field-of-endeavor, recipient-identity, attribution, source, or downstream condition. It makes the boundary of the formation fallback more explicit; it is not a substitute for proving that the primary licence already operates without acceptance.
- Cost: a recipient loses the simple but unsupported inference that `survives ... death` always preserves acceptance. The text becomes less rhetorically absolute and more reproducible across jurisdictions.

### Word count

The current two sentences contain 47 words after normalizing line breaks. The proposed replacement contains 108 words. Net change: +61 words. Count method: ASCII whitespace split over the quoted paragraphs; punctuation remains attached to tokens.

## Candidate B — shorter disclosure

Replace the two sentences beginning `The offer also binds` with:

> The offer also binds and is made on behalf of everyone Section 7.2 names. To the fullest extent the law permits, it survives any transfer or the Dedicator's death or dissolution. That statement records the Dedicator's intention; it does not itself determine whether a jurisdiction preserves a power of acceptance, creates an option contract, or treats performance or reliance as protecting the recipient.

### Effect

- Recipient: provides a short warning that the word `survives` is not a universal choice-of-law rule.
- Dedicator and successors: preserves more of the existing promise but leaves the phrase `can be accepted for the full term` out. That omission reduces the apparent promise to keep every acceptance route open.
- OSD: has the same intended non-discrimination effect as Candidate A, but leaves more of the formation mechanics to external law.
- Cost: less explicit about when the licence, consent, waiver, or covenant arises and therefore less useful for a reviewer testing a concrete post-death scenario.

### Word count

The proposed replacement contains 63 words. Net change against the current two sentences: +16 words using the same whitespace method.

## Controlled examples and counterexamples

| Scenario | Candidate A/B result | What it does not prove |
|---|---|---|
| D publishes a Work; R uses it while D is alive and the applicable law treats the primary licence as not requiring acceptance | The primary licence may operate; §4.2's fallback is not needed | It does not prove the primary licence is valid in every jurisdiction |
| D dies before R's first use; the applicable law requires acceptance and applies a death rule | The text discloses that the law may end the power of acceptance | It does not decide the jurisdiction's law or create a new right |
| R began invited performance or substantially relied before D's death | The relevant option or reliance doctrine may protect R under the applicable law | It does not claim that every performance or reliance qualifies |
| A successor receives a right after the Dedication | The successor is intended to be bound to the extent the text and applicable law permit | It does not bind a person beyond a rule the Dedication can lawfully reach |
| D's notice merely prints a date and R accepts after a private, confidential circulation | No public application or acceptance is inferred from the printed date alone; §10.2 still controls application | It does not alter the existing notice and Contribution rules |

## Evidence and limits

- [ACD-1.8 trial text at the base SHA](../acd-1.8-trials/ACD-1.8-DRAFT.txt) is the text being compared.
- [ACD-1.7 known limits](../../../LICENSES/ACD-1.7.known-limits.md) records LH-88 as an unresolved formation limit.
- [United States contract-law snapshot](../../../LICENSES/rounds/2026-12-18-us-restatement-2d-contracts-36-37-45-48-87-snapshot.txt) contains court-opinion quotations and explicitly says it is not a byte copy of the ALI publication. Its notes limit the conclusions that may be drawn from each case.
- [Routledge v. Grant snapshot](../../../LICENSES/rounds/2026-12-18-uk-routledge-v-grant-1828-4-bing-653-130-er-920-snapshot.txt) is an OCR-based reproduction and expressly limits the case to the revocation point.
- The [OSI License Review Process](https://opensource.org/licenses/review-process) describes public consensus review, the need for a responsive submitter, and withdrawal/resubmission when a reviewed licence is changed. This candidate therefore does not alter text under review and does not claim approval.

No lawyer reviewed this candidate. No jurisdiction-specific legal conclusion, OSI decision, or OSD conclusion is claimed. The next step is an independent counterexample read and a recorded vote on whether Candidate A, Candidate B, the current text, or another formulation best preserves the intended permission without overstating the effect of death or dissolution.

作成: OpenAI Codex (ChatGPT) · AI-generated
