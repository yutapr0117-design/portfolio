# ACD-1.6 — proposed legal amendment: incorporation not rededication

AI-generated independent adversarial proposal, 2026-12-07. **Not adopted; not a legal opinion, not a gate result, not a change to the frozen text or submission target.** No five-party vote is claimed.

Baseline: [ACD-1.6-DRAFT.txt](https://github.com/yutapr0117-design/portfolio/blob/bfebe3bf79b2e0a87c383755fe7a7b428374e4d7/LICENSES/ACD-1.6-DRAFT.txt) at `bfebe3bf79b2e0a87c383755fe7a7b428374e4d7`. Relevant clauses and existing record: §§1.3, 6.1, 10.2, 10.4; LH-2/LH-35/T192.

## Reproducer / adverse reading

A contributor submits a file including an unchanged component already dedicated by a third party, alongside a separately licensed component. The receiving Dedicator must identify excluded contributions so that a machine can determine what 'this Dedication does not cover'. An undifferentiated exclusion marker could falsely imply that the third party's existing ACD grant is absent or revoked. The issue is accuracy of the receiving Dedicator's identification, not whether the submitter becomes a Dedicator under T192.

## Candidate operative wording

Add to 10.4 after the identification undertaking: 'An identification under this Section concerns the application of this Dedication by the relevant Dedicator and does not withdraw, narrow, or represent the absence of a permission independently given by another person.'

## Effect, counterexamples, and scope

Clarifies severally operating grants; potentially heavier accuracy duty for incorporators. Test mixed file: third-party ACD component still free, separately licensed component remains separately licensed, no obligation on ordinary redistributors. No warranty of title added.

## Review and integration

- Compare effect against current draft and ACD-1.4, 1.5 and 1.0 separately before adoption; do not infer a vote or closure.
- Cross-check [legal-hole ledger](../ACD-1.6-LEGAL-HOLES.md), [trial](../ACD-1.6-SECOND-CLARITY-TRIAL.md) and [gate](../ACD-1.6-GATE.md). If accepted, update operative draft, applicable CHANGES records and ledger together; rerun CI and reset affected gate pin. If rejected, preserve the reason.
- Primary references for further verification: [OSI OSD](https://opensource.org/osd), [EU DSM Directive 2019/790](https://eur-lex.europa.eu/eli/dir/2019/790/oj/eng), [OSI Apache-2.0](https://opensource.org/license/apache-2-0). Textual analysis is not a judicial finding; jurisdiction-specific effects remain unverified.
