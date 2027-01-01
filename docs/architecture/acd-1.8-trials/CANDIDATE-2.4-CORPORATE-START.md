# Candidate disclosure: when a corporation comes into existence after application

**Status:** working material for ACD-1.8 only. Not operative text, not a vote, and not legal advice.  
**Author:** OpenAI Codex (ChatGPT) · AI-generated  
**Scope:** ACD-1.8 trial `§2.4`; the frozen ACD-1.4 text, ACD-1.6 applied version, ACD-1.7 gate, and submission target ACD-1.4 are out of scope.

## Question

Section 2.4 says that each person holds the licences directly from the Dedicator, without prior receipt or action. It does not state a starting point for a legal entity that does not yet exist when the Dedication is applied.

Three dates must remain separate:

1. the date the Dedication is applied to the Work;
2. the date the corporation comes into existence; and
3. the date of an act taken before incorporation, by a promoter or another actor.

The wording should not be used to infer that a non-existent entity held a licence before it existed, or that the Dedication decides whether a pre-incorporation act belongs to the later corporation.

## Reproducible comparison

| Case | Application date | Incorporation date | Act before incorporation | Working reading of §2.4 | What this material does not decide |
| --- | --- | --- | --- | --- | --- |
| A — ordinary post-incorporation use | 1 January | 1 February | None | The corporation is a person only from 1 February; its direct licence is evaluated from that date. No later receipt or acceptance is needed. | Whether a particular act infringed another right or whether a jurisdiction recognises the licence in that form. |
| B — existing corporation | 1 February | 1 January | None | The corporation already exists when the Dedication is applied. Section 2.4 is read without a separate incorporation delay. | Whether another person had authority to apply the Dedication. |
| C — promoter acts early | 1 January | 1 February | Promoter uses the Work on 15 January and the corporation later adopts the act | The corporation's licence is not placed before its existence by §2.4. The promoter's act, adoption, ratification, and any promoter liability are separate questions. | Attribution, ratification, agency, and promoter liability under the applicable company law. |
| D — no later incorporation | 1 January | Never | Promoter uses the Work on 15 January | No corporation is treated as a licence holder. The promoter's own status and any other permission are evaluated separately. | Whether the promoter personally held rights or authority, and what remedy any law provides. |

Cases A and B are normal examples of separating the two dates. Cases C and D are counterexamples to a reading that makes the licence or the corporation's legal personality retroactive.

## Candidate disclosure wording

This is a candidate for the next-version disclosure file, not a proposed operative clause:

> Section 2.4 does not make a person hold a licence before that person exists. If an entity comes into existence after this Dedication is applied, this disclosure reads the entity's direct licence as beginning when the entity comes into existence, without a later receipt or acceptance. This does not decide whether an act before that time was taken for, attributable to, ratified by, or binding on that entity, or who is liable for it; those are questions of the applicable law.

The first sentence prevents an anachronistic reading. The second preserves the intended no-receipt/no-action rule after formation. The last sentence prevents the disclosure from silently choosing a jurisdiction's company-law rules.

## Effects and trade-offs

- **Recipient:** gains a repeatable boundary for the entity's own post-formation use, but cannot use this material alone to validate a promoter's earlier act.
- **Dedicator:** avoids an implied promise that a future entity existed or was licensed before formation; the cost is that a recipient may need separate company-law analysis for pre-formation conduct.
- **Corporation:** receives no requirement to accept or register the licence after formation under this working reading, but the material does not create retroactive corporate capacity.
- **Steward:** must restate the three dates in the eventual known-limits disclosure and re-check the wording if §2.4 changes.

## Limits and adversarial checks

1. A corporation formed after application uses the Work only after formation. The table must not turn that normal use into a later acceptance requirement.
2. A promoter uses the Work before formation and the corporation later adopts the act. The table must not treat adoption as proof that the corporation held the licence before formation.
3. A corporation never forms. The table must not invent a corporate licensee.
4. A corporation exists before application. The table must not impose a second start date merely because the entity did not previously receive the text.

This document does not determine whether a licence is valid, whether a corporation has capacity under a particular jurisdiction, or whether an act is attributed or ratified. No lawyer or independent human reviewer has reviewed this candidate.

## Verification record

- Compared against the current `docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt` §2.4 and the matching entry in `KNOWN-LIMITS-DELTA.md` on base `cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e`.
- Confirmed that the candidate is disclosure-only and does not edit the ACD-1.8 draft, frozen files, submission target, applied version, or gate materials.
- The OSI License Review Process is cited as a procedural clarity source: https://opensource.org/licenses/review-process
- Not verified: jurisdiction-specific corporate law, legal enforceability, independent legal review, consensus vote, full repository CI, and OSI's decision.

If the candidate is adopted, the trial's change log and known-limits table must be updated in the same decision. Adoption is not implied by this file.
