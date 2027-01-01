---
file: docs/architecture/acd-1.8-trials/CANDIDATE-JOINT-RESEARCH-PATENT-CONTROL.md
audience: OSI reviewers and the five-person ACD trial decision
last-updated: 2027-01-01
canonical-ref: docs/architecture/acd-1.8-trials/KNOWN-LIMITS-DELTA.md
---

# Patent authority under a joint-research restriction

<!-- acd-continuous:JointResearchPatentControl -->

作成: OpenAI Codex (ChatGPT) · AI-generated

This is an **unadopted trial note**, not licence text and not submission material. It leaves the
frozen texts, `SUBMISSION-TARGET: ACD-1.4`, and the applied ACD-1.6 unchanged. It does not
supply legal advice or decide whether any contributor can grant a patent permission.

## Question

Issue #28717 asks whether a party that is the sole registered owner of a Patent Claim can
nevertheless lack authority to make the unrestricted dedication described in the 1.8 trial
when a joint-research agreement imposes a consent or payment obligation. This is distinct
from the co-owner comparison (#24126), the patent-only Dedicator comparison (#28423), and
the release/addendum synchronization test (#27891). The controlled variable here is a
contractual restriction, not title, release identity, or wording.

Do not treat “owns or controls” as a conclusion from the register alone. Record the
permission source and the burden that would make the tested act unavailable.

## Controlled comparison

Keep one claim, one code body, one intended computational use, and one Dedicator fixed.
Change only the research agreement:

| case | registered title | agreement state | proposed act |
| --- | --- | --- | --- |
| A | Dedicator A is sole owner | no restriction on licensing the claim | direct dedication |
| B | Dedicator A is sole owner | consent of research partner R is required | same direct dedication |
| C | Dedicator A is sole owner | R's consent is required, and R gives it in a dated record | same dedication with evidence |
| D | Dedicator A is sole owner | no consent, but a royalty is owed for this act | dedication with payment obligation |

For each case record: the claim identifier and owner; the agreement clause and governing date;
whether R has a veto, a payment right, or only a notice right; the person who applied the
Dedication; the public evidence available to a recipient; and the act being tested
(distribution, a model, or a Result). Keep a separate field for later transfer or loss of
control. A title change must not be used as a proxy for the contract change.

## Reproduction and decision rule

Run the same comparison after reversing one input at a time:

1. remove the consent clause while keeping title and code fixed;
2. keep the clause but replace veto with notice only;
3. keep the veto and add a dated consent record;
4. keep consent unchanged but change only the claim controller.

The result must state whether the recipient can trace a concrete authority for the act in B,
C and D. If B cannot be reproduced from public evidence, record that as an evidence-access
failure, not as proof that the claim is unlicensed. If C and D differ, state whether the
difference is contractual control or a payment condition and do not collapse them into
ownership. If the same conclusion holds in A–D, withdraw the proposed “joint-research”
distinction rather than adding an example.

The comparison may inform whether the explanatory material should ask for authority beyond
title. It is not a conclusion about the legal effect of a covenant, an implied licence, or
OSI approval.

## Acceptance limits

- Do not claim that a sole owner can or cannot license a claim without legal review.
- Do not infer consent, payment, or a patent grant from a repository record alone.
- Do not treat a private agreement as part of an approved licence or as public evidence.
- Keep this result in the trial directory until the owner and five-person decision select it.
- If the controlled comparison fails to isolate contractual control, record the failure and
  remove the distinction.

Sources: [Issue #28717](https://github.com/yutapr0117-design/portfolio/issues/28717),
[ACD-1.4 §8.5](../../LICENSES/ACD-1.4.txt#L427-L433), [ACD-1.8 §1.7](ACD-1.8-DRAFT.txt#L67-L77),
and the B10 discussion in [REVIEWERS.md](../../LICENSES/REVIEWERS.md).
