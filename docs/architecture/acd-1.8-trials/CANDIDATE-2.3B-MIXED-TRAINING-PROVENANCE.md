# Candidate: provenance of a feature in mixed training

Status: candidate disclosure for review. This file does not amend the frozen ACD-1.4 text, change SUBMISSION-TARGET, or decide whether a patent claim is infringed.

Issue: https://github.com/yutapr0117-design/portfolio/issues/29200

## Problem

Section 2.3(b) reaches a feature that is learned from the Work by processing it alone or with other material, while also saying that processing the Work or using it as a starting point is not enough by itself. A mixed training set exposes the missing boundary: the Work and an independent source may both be capable of supplying the same feature F. Without a counterexample, an evaluator may treat mere inclusion of the Work as proof that every occurrence of F was learned from it, or may demand that the Work be the sole or quantitatively dominant source.

That ambiguity can either extend the patent licence to a model unrelated to the Work or exclude a legitimate mixed result even though the Work made a work-specific contribution. It also risks conflating the 1.8 trial's §2.3(b) scope with the separate ACD-1.4 §8.4 grant. The references below keep those versions distinct.

## Proposed candidate wording (not adopted text)

> If a feature is also supplied by other material in the same Computational Use, the fact that the Work was included in the input set or processed first does not by itself establish that the feature was learned from the Work. Treat the feature as learned from the Work when the available account identifies a Work-specific teaching, representation, or extraction contribution to that feature. If other material is the only identified source, do not attribute the feature to the Work. If both the Work and other material contribute, do not require the Work to be the sole or quantitatively dominant source; record the Work-specific contribution and apply this Section to the feature it supports.

This is an explanatory candidate. It does not create a quantitative threshold, a new proof burden, or a rule that provenance must be scientifically certain. It makes the existing words testable by requiring the examples to distinguish inclusion from a Work-specific contribution.

## Reproducible controls and mixed cases

| Case | Record about feature F | Candidate result | Boundary protected |
| --- | --- | --- | --- |
| Control 1: Work teaches F; independent material does not contain or teach F. | The Work-specific teaching is the only identified source. | F may be treated as learned from the Work under §2.3(b). | A legitimate Work-derived feature is not excluded merely because other material was processed too. |
| Control 2: Work does not contain or teach F; independent material teaches F. | Only the independent source supplies F. | Processing the Work in the same run does not attribute F to the Work. | A model is not pulled into the patent scope merely because the Work was present in the input set. |
| Mixed 1: both sources can supply F and the record identifies a Work-specific contribution. | The Work contributes teaching, representation, or extraction of F, even if it is not the only source or the largest source. | Treat the supported feature as learned from the Work; do not impose a quantity threshold. | Mixed training remains covered where the Work actually contributes, without inventing a sole-source requirement. |
| Mixed 2: both sources can supply F, but the record only says that the Work was included or processed first. | No Work-specific contribution is identified. | Do not infer that F was learned from the Work from inclusion or order alone. | The rule does not become an automatic licence for every model trained on a mixed set. |
| Control 3: the Work was processed, but a later independent transformation supplies F. | The Work is a starting point, not an identified source of F. | Do not attribute F solely from the starting-point fact. | The second sentence of §2.3(b) remains operative. |

## Cross-version references

- **ACD-1.8 §1.7:** identifies the patent-claim control boundary; this candidate does not decide whether a claim is owned or controlled.
- **ACD-1.8 §1.8:** defines a Result; a Result classification does not by itself establish feature provenance.
- **ACD-1.8 §2.3(b):** supplies the operative phrases about teaching, embodying, extracting, learning, processing with other material, and the no-quantity rule.
- **ACD-1.8 §6.1:** states that the trial text gives no patent licence by implication beyond its stated sections; this candidate must not be read as adding an implied grant.
- **ACD-1.4 §8.4:** is the frozen submission-target comparison for a separate patent grant and its causation language. It is not changed by this 1.8 trial candidate.

## Review value and limits

Reviewers can hold the Work, independent material, and feature F constant while toggling only the provenance record. Recipients can see both the risk of over-inclusion and the cost of requiring the Work to be the sole source. The candidate is not a legal conclusion, does not determine infringement or patent ownership, and requires human/legal review before adoption. The OSD and review-process links in Issue #29200 are review criteria, not an OSI determination.

作成: OpenAI Codex (ChatGPT) · AI-generated