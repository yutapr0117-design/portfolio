---
file: docs/architecture/acd-1.8-trials/CANDIDATE-2.3B-2.7-INDEPENDENCE.md
audience: ai, human (起草者), 監査人, OSI review participants
last-updated: 2027-01-01
canonical-ref: docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt / docs/architecture/acd-1.8-trials/KNOWN-LIMITS-DELTA.md
---

# Candidate: separate processing from a learned or extracted feature

**未採用の試作資料。** This file does not change the ACD-1.8 draft, the applied ACD-1.6, the frozen files, or the ACD-1.4 submission target. It records a reproducible reading boundary for later independent review and consensus.

## Source clauses

- [Section 2.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L145-L158) grants the Covered Rights independently.
- [Section 2.3(b)](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L169-L190) distinguishes processing from a feature learned or extracted from the Work.
- [Section 2.7](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L242-L246) says that each grant, permission, waiver, and covenant is given in its own right.

## Reproduction table

| Case | Observable fact | Separate reading to test | What this file does not decide |
| :-- | :-- | :-- | :-- |
| Processing only | A system tokenises, indexes, or evaluates the Work, but no feature is shown to have been learned or extracted from its content. | The last sentence of §2.3(b) prevents the processing fact alone from establishing a patent-licence case. §2.2 remains a separate Covered-Rights question. | Whether a particular process legally infringes a patent or copyright. |
| Learned or extracted feature | A feature is traced to the Work's content and is present in a Result or computational act. | §2.3(b) is assessed on its own words, including the Patent Claim and act limits; §2.7 does not replace those limits with a grant merely because processing occurred. | Whether the evidence proves causation, infringement, or control of a Patent Claim. |
| Covered-Right-only use | The act concerns a Covered Right, while no learned or extracted patent feature is established. | §2.2 and §2.3(b) are evaluated independently; failure to establish the patent path does not by itself erase an otherwise applicable §2.2 path. | The scope of any third party's rights or any jurisdiction's statutory exception. |

## Normal examples and counterexamples

- **Normal 1:** An index is built from the Work, but the index records locations only and no feature from the Work is used in a patented act. Do not infer the §2.3(b) patent path from processing alone.
- **Normal 2:** A model feature is shown to have been learned from the Work. Record that fact separately from the fact that the Work was processed, then apply the remaining §2.3(b) limits.
- **Counterexample:** The Work was used as the starting point for a result, but the same feature was independently designed and no extraction or learning from the Work is shown. “Starting point” is not treated as proof of the missing fact.
- **Counterexample:** A copyright-relevant copy exists but the evidence does not establish a patent feature. The table must not collapse the independent §2.2 and §2.3(b) questions into “all permissions” or “no permissions.”

## Unadopted disclosure candidate

> Section 2.3(b)'s final sentence distinguishes the fact of processing from a feature learned or extracted from the Work. Processing alone does not establish the latter. If a feature is learned or extracted, Section 2.3(b) is assessed on its own terms; Section 2.7 does not turn that assessment into a separate patent grant. Section 2.2 remains independently assessed for Covered Rights. This explanation does not decide evidence or patent law.

This wording is a candidate for the next consensus round, not an adopted interpretation or legal opinion. Its effect is to make the three paths visible without adding a condition to the licence text.

## Effects, risks, and verification

- **Recipient:** can record the patent-feature path separately from a general processing event, while retaining an independent Covered-Rights path.
- **Dedicator:** avoids an implication that every processing event automatically creates a patent grant, but must not present this disclosure as resolving jurisdiction-specific patent law.
- **Automated system:** can require separate fields for `processed`, `feature_learned_or_extracted`, and `covered_right_path`; it must not infer a legal conclusion from a boolean alone.
- **Reverse risk:** separating the paths may be read as narrowing a permission that a reviewer believes the text already grants. The candidate therefore stays outside the draft until an independent reading and the repository's consensus procedure accept it.
- **Measured check:** the source clauses above were re-fetched from main `cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e`; the three cases, two normal examples, two counterexamples, and the unadopted wording are all present in this file.
- **Unverified:** no lawyer reviewed this material; no consensus vote, gate result, OSI decision, or full repository CI result is claimed.
- **Created by:** OpenAI Codex (ChatGPT) · AI-generated.
