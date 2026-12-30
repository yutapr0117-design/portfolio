---
file: docs/architecture/acd-1.8-trials/CANDIDATE-CONTRIBUTION-EFFECT-NOTICE.md
audience: OSI license-review participants, contributors, maintainers, 監査人
last-updated: 2026-12-30
canonical-ref: docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt (working text) / LICENSES/ACD-1.7.known-limits.md (LH-157)
---

# ACD-1.8 trial candidate: disclose the effects of a Contribution notice

**Status: comparison material only. This file is not the licence text, is not adopted, and is not in force.**

**Author:** OpenAI Codex (ChatGPT) · AI-generated

## Question

The current ACD-1.8 working text requires the pre-submission notice for a Contribution to say that the material is dedicated and that the dedication includes its patent licence (§1.11). The same submission can nevertheless make the submitter, and each person on whose authority it is submitted, a Dedicator under §10.4. The operative consequences can include:

- the Dedicator's waiver and consent concerning Moral Rights (§2.6);
- the covenant about privacy, publicity, personality and related claims (§2.5(d));
- Patent Claims acquired later or granted on an application owned or controlled at the relevant time (§1.7); and
- the requirement to deal with rights and claims subject to the Dedication when transferring, exclusively licensing or encumbering them (§7.5).

The example notice in §10.1 says that a Contribution is dedicated and includes its patent licence, but does not label those other effects. This leaves an important boundary hidden from the person asked to submit a patch.

This is the same boundary recorded as LH-157 for the non-Dedicator author case, but this candidate does not claim that an acquired author's Moral Rights become waived. It distinguishes an author whose work is merely acquired by a company from a person who actually applies the Dedication through §10.4.

## Existing text and measured gap

At base commit `1b135bb55e5f3172aaa8daec851cd3bdc3dab89c`, the relevant text is:

- §1.11: the notice must state that the submitted material is dedicated and that this includes its patent licence.
- §2.6: the Dedicator waives and consents concerning the Dedicator's Moral Rights.
- §10.4: each person on whose authority the Contribution is submitted applies the Dedication and becomes a Dedicator, unless that person states otherwise at submission.
- §10.1: the sample notice repeats the dedication and patent-licence statements, but not the other effects.

The gap is therefore about disclosure and attribution of effect, not about silently expanding §2.6 to authors who are not Dedicators.

## Candidate A — a gating effect label

This is a candidate replacement for the notice condition in §1.11. It is deliberately not applied to the working text by this PR:

> with a notice, shown, where the material is submitted, before it is submitted to the person submitting it and, where the submission is made on another person's authority, to that person or the person acting for that authority, that states that material submitted for inclusion is dedicated under this Dedication and that this includes its patent licence, and that, subject to Section 2.7, the Dedication contains the waiver and consent in Section 2.6, the covenant in Section 2.5(d), and the rules in Sections 1.7 and 7.5 concerning later Patent Claims and transfers.

**Reading the two addressees.** The words “submitted to the person submitting it” can make the sender sound like the destination of the patch. An alternative opening, up to “that states”, is:

> with a notice shown at the place of submission, before submission, both to the submitter (for an automated system, its operator) and, if the submitter acts on another person's authority, to that person or an agent authorised to receive the notice for that person,

A build operator may be authorised to upload a patch without being authorised to receive notices for its owner. On this wording, showing the operator the notice once suffices for both roles only if the operator also has that second authority. Keeping the operator language is a separate drafting choice. Neither the upload nor the display proves that authority.

### Effect

- A contributor can see that the patent sentence is not the whole legal effect.
- An employer or other authority-holder is not silently treated as a Dedicator merely because an employee submitted material under its authority without a notice reaching the authority-holder.
- Section 2.7 remains the boundary; the label does not promise that a waiver or covenant is effective where mandatory law does not permit it.
- The candidate does not say that an outside author whose copyright was acquired by a company is a Dedicator. That case remains governed by §6.1 and the actual chain of authority.

### Cost and reverse risk

The condition is longer and may cause a Contribution not to qualify when a project cannot show the notice to the authority-holder. That may reduce the rights downstream recipients receive. A project that prefers the existing broader capture can choose Candidate B, but then the legal effect is easier to miss.

## Candidate B — a non-gating sample-notice label

If the committee does not want the notice condition to determine whether a Contribution qualifies, add the following sentence to the §10.1 example only:

> For a person whose submission applies this Dedication under Section 10.4, the submission may also waive or consent concerning that person's Moral Rights, make the covenant in Section 2.5(d), and cause the rules in Sections 1.7 and 7.5 to apply, subject to Section 2.7; the full text governs.

This improves the sample's disclosure without making the summary itself the legal test. Its limitation is material: a project that uses a different notice can still leave the contributor unaware, and the sentence uses “may” because the actual effect depends on §10.4, authority, and applicable law.

## Reproduction and normal cases

| Case | Current reading before this candidate | Candidate A / B check |
|---|---|---|
| Individual submits a patch directly | §10.4 can make the submitter a Dedicator; the notice visibly mentions only dedication and patent licence | A discloses the additional effects before submission; B discloses them in the canonical sample |
| Employee submits on a company's authority | §10.4 can bind the company, while §1.11 only requires the notice to be shown to the submitter | A requires the authority-holder or its agent to receive the label; B warns the submitter but does not solve proof of authority |
| Company acquired an illustrator's copyright and dedicates the image | The illustrator is not thereby a Dedicator; the company's §2.6 waiver does not automatically waive the illustrator's non-transferable Moral Rights | Both candidates preserve this distinction and must not be described as an author waiver |
| Contribution is submitted confidentially | §10.4 applies the timing rule when the material is first made available with the Contribution included | Neither candidate changes that timing; the disclosure must be shown before the confidential submission |
| Contributor states that the material is not a Contribution | §1.11 and §10.4 leave it outside for that person and those with whose authority the statement is made | Neither candidate overrides the explicit exclusion |

## Primary materials and limits

- Japan, Copyright Act, Article 20 (e-Gov): https://laws.e-gov.go.jp/law/345AC0000000048
- United States, 17 U.S.C. §106A (GovInfo): https://www.govinfo.gov/app/details/USCODE-2024-title17/USCODE-2024-title17-chap1-sec106A
- Repository legal snapshot already cited by LH-157: `rounds/2026-11-30-us-vara-formality-scope-snapshot.txt`
- Repository's current known-limit record: `LICENSES/ACD-1.7.known-limits.md`, item 40 / LH-157

These sources show why attribution/integrity interests can be distinct from economic copyright. They do not prove that either candidate is legally effective in every jurisdiction. No lawyer has reviewed this candidate, and no conclusion is made about whether OSI would accept the added disclosure or prefer the shorter existing notice.

## Verification performed

- Fetched the exact ACD-1.8 draft at base `1b135bb55e5f3172aaa8daec851cd3bdc3dab89c`.
- Confirmed the four cited regions (§1.11, §2.6, §10.1 and §10.4) and the current sample's explicit “patent licence” language.
- Checked all five cases above against the text, including the negative case in which an acquired outside author is not a Dedicator.
- Confirmed that this candidate adds no change to `LICENSES/FROZEN.md`, the ACD-1.4 submission target, the applied version, or the ACD-1.7 fixed text.

## Adoption gate

Before any text is adopted into ACD-1.8, the five-person review must decide between Candidate A, Candidate B, and retaining the current wording. The decision should record the effect on contributors, authority-holders and downstream recipients, the word-count delta, and the reverse risk that a longer notice excludes otherwise useful Contributions.

