# ACD-1.6 — proposed legal amendment: patent reacquired control

AI-generated independent adversarial proposal, 2026-12-07. **Not adopted; not a legal opinion, not a gate result, not a change to the frozen text or submission target.** No five-party vote is claimed.

Baseline: [ACD-1.6-DRAFT.txt](https://github.com/yutapr0117-design/portfolio/blob/bfebe3bf79b2e0a87c383755fe7a7b428374e4d7/LICENSES/ACD-1.6-DRAFT.txt) at `bfebe3bf79b2e0a87c383755fe7a7b428374e4d7`. Relevant clauses and existing record: §§1.7, 2.3, 2.4; LH-28, closed LH-51.

## Reproducer / adverse reading

At t0 the Dedicator controls a claim via a sublicensable inbound licence; at t1 control ends before applying ACD at t2; at t3 the same claim is again sublicensable under a new inbound agreement. The claim was not controlled at t2, and a literal historical reading of 'later acquires or first controls it' may exclude t3 because it was first controlled at t0. This differs from preserving an already valid grant after control lapses (LH-28).

## Candidate operative wording (for the body editor and consensus)

Replace 'when the Dedicator later acquires or first controls it' in 2.3 with 'at any later time when the Dedicator comes to control it, including again after an earlier period of control'. Preserve the 1.7 authority/payment limitation and the two infringement-nexus paragraphs. If 'acquires' was meant to cover ownership before control, retain it only as 'later acquires and controls it'.

## Effect, counterexamples, and scope

Wider only on the historical-first-control reading; otherwise clarification. No grant during t1–t3 without control and no right to grant beyond inbound authority. Test t0 before dedication, t3 renewed control; first control after application; acquisition without sublicensing rights; already-valid grants protected by 2.4. Apache-2.0 §3 supplies a licensable-claims comparator, not a precedent for automatic reacquisition.

## Review and integration

- Compare the proposed text against the current draft and against ACD-1.4 (submission target), ACD-1.5 and ACD-1.0; record effect directions separately before any adoption.
- Cross-check the existing [legal-hole ledger](../ACD-1.6-LEGAL-HOLES.md), [trial](../ACD-1.6-SECOND-CLARITY-TRIAL.md) and [gate](../ACD-1.6-GATE.md). This is a supplementary candidate, not a new LH number or a closure assertion.
- If accepted, the body editor updates the draft, applicable CHANGES records and ledger together; rerun checks and reset any affected gate pin. If rejected, record the counterexample and reason. No recipient obligation, attribution or submission to OSI is proposed.
- Primary comparator: [OSI Open Source Definition](https://opensource.org/osd); [OSI Apache-2.0](https://opensource.org/license/apache-2-0) where relevant. A textual counterexample is not a judicial finding. Jurisdiction-specific effects remain unverified unless separately evidenced.
