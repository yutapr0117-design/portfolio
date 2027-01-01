---
file: LICENSES/ACD-1.4-POTENTIAL-USE-CASES.md
audience: OSI license-review participants, licence reviewers, and the steward
status: hypothetical evidence map; not an adoption claim, submission message, or legal opinion
canonical-ref: LICENSES/ACD-1.0.submission.md / LICENSES/ACD-1.4.txt / LICENSES/FROZEN.md
prepared-by: OpenAI Codex (ChatGPT) · AI-generated
last-updated: 2027-01-02
---

# ACD-1.4 — potential use cases by independent project type

## Purpose and evidentiary boundary

The OSI [License Review process](https://opensource.org/licenses/review-process) asks a new-license submission to provide examples of potential use by others, so that the instrument is not shown as uniquely usable only by its submitter.

This file supplies **hypothetical, reproducible use cases** for that purpose. It does not claim that any named project, organisation, or person has adopted ACD-1.4. It does not establish demand, OSD compliance, patent validity, or legal effect in any jurisdiction. It must not be read as a substitute for the steward's own submission statement.

The current adoption record remains separate: `LICENSES/ACD-1.0.submission.md` says that no project currently applies ACD-1.4 and that the steward's repository used it only during an earlier period. The frozen text, current applied version, submission target, and draft version are unchanged by this document.

## How to read the table

- **Potential user** describes a project type, not a real adopter.
- **Concrete act** is the activity the hypothetical project wants to permit.
- **ACD-specific reason to consider** identifies the combination that the project would have to want; it is not a conclusion that an existing licence cannot be used.
- **Existing-licence control** is the question to ask before choosing ACD. If an existing approved licence supplies the needed rights with the same scope and limits, ACD's claimed gap is not established for that example.
- **Do not apply ACD when** records a boundary condition rather than a sales argument.

| Potential user (hypothetical) | Concrete act to reproduce | ACD-specific reason to consider | Existing-licence control | Do not apply ACD when |
|---|---|---|---|---|
| A dataset author who owns the rights in a training corpus and also owns or controls patent claims directed to an operation the corpus teaches | Publish the corpus for commercial or non-commercial computational use; a recipient trains a model and distributes the resulting weights or output | Compare ACD-1.4 §6.1 (Computational Use) and §8.4 (model, parameter set, weight, embedding, output, or resulting data) with the author's preferred permissive licence. The project must first specify which acts and which patent claims are actually in scope; the text does not give rights held by third parties | Apply the same example under Apache-2.0, BSD-2-Clause, or another candidate and record whether the requested patent scope, model/output scope, and limits are already supplied. “Different wording” alone is not a gap | The dataset contains third-party material outside the author's authority, the author cannot make the relevant patent grant, or an ethics, consent, or funding obligation makes this form of unrestricted use impermissible |
| An open machine-learning library author whose own implementation is intended to be used in training pipelines and whose own patent claims may be practised by distributing a resulting model | Release the library; a recipient uses it in a pipeline, then offers, sells, or transfers a model or parameter set that results from that Computational Use | Test whether the combination of ordinary software use and the ACD-1.4 §8.4 model/output acts is the actual project requirement. Keep the library's copyright permissions, patent claims, and claims arising only from a recipient's added feature as separate questions | First run the same facts against the closest approved patent-bearing licence and document any material difference in scope. If the existing licence covers the intended acts without ACD's special model/output treatment, prefer the existing licence | The author wants to retain a right to terminate or retaliate for patent litigation, or the requested result depends on patents owned solely by another contributor or vendor |
| A research-data project that wants broad reuse but does not want to grant patent rights concerning models or outputs | Publish data for analysis and model training while keeping patent licensing under a separate instrument | This is a **negative control**. It tests whether ACD is being selected only because the project uses machine learning, even though the project does not want the ACD-1.4 §8.4 combination | Compare a normal approved data/software licence and a separate patent policy. If those satisfy the project, ACD is not shown to fill a gap | Do not use ACD merely to advertise “AI-friendly” reuse, to convert an ethics condition into a licence condition, or to imply that a data provider owns rights in every model or output |
| A downstream packager or platform operator that redistributes material from several upstream parties | Package upstream files, metadata, and local patches while preserving each upstream notice and each party's authority | This is a **scope control**. A package label or copied notice must not be treated as proof that the operator can dedicate upstream material or patent claims. ACD-1.4 §1.3 and §16.3 are relevant only to rights the applying party holds or may hold | Test whether the upstream licence terms already determine the package's rights. Compare an explicit per-file notice and contributor record against any ACD use; do not count a metadata convention as an ACD adoption or patent grant | The operator cannot identify the applying party, the source of the rights, or the boundary between upstream material and its own patch. Treat the patch as separately licensed or unresolved until authority is shown |

## Reviewer checklist

For each hypothetical row, a reviewer can reproduce the analysis without treating it as an adoption claim:

1. Identify the hypothetical user's own rights and the exact Work, model, output, or other result.
2. Write down the acts requested (for example, training, making, selling, or transferring).
3. Identify the ACD-1.4 clauses being tested, without changing the frozen text.
4. Run the same facts against at least one existing approved licence that the project would otherwise choose.
5. Record the result as **ACD needed**, **existing licence sufficient**, or **authority/conditions unresolved**; do not use “potential use” as a synonym for adoption.
6. Re-check third-party rights, ethics or funding obligations, and jurisdiction-specific legal questions independently.

## Limits and maintenance

This map is a planning and disclosure aid for the submission materials. The examples are not evidence that another project wants ACD, and the controls are not a legal comparison or a promise that any licence grants a particular patent right. If a real project reports use, record it separately with its own identity, version, date, and scope; do not convert that report into one of these hypothetical rows.

The canonical sources remain:

- [OSI License Review process](https://opensource.org/licenses/review-process)
- [ACD submission materials](ACD-1.0.submission.md)
- [ACD-1.4 frozen text](ACD-1.4.txt)
- [ACD freeze record](FROZEN.md)
