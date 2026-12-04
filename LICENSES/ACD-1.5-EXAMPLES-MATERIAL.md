---
file: LICENSES/ACD-1.5-EXAMPLES-MATERIAL.md
audience: 本文役（1.5 の試作）, ai
last-updated: 2026-12-04
canonical-ref: LICENSES/ACD-1.5.txt (2026-12-04 に本文を変えずに確定・凍結し、このリポジトリが適用している版) / LICENSES/ACD-1.4.txt (確定版・出す版・2026-12-04 まで適用) / LICENSES/EXAMPLES.md (1.4 だけを読む例)
---

# 1.5 草案と ACD-1.4 を比べる架空の例（材料・本文役の作業場）

> **この冊について（2026-12-03・合議「examples の 62 本」）**: 別の AI の 20 本（PR 6760〜6779）を、文を変えずにまとめた。**1.5 は確定も適用もしていない草案である。**（2026-12-04 追記: 1.5 はこの日に本文を 1 byte も変えずに確定・凍結し、このリポジトリに適用した —— 太字の文はこの冊をまとめた日の状態。例が引く条の語は凍結した ACD-1.5 と同じ。） ここに在るのは、門の読み（2026-12-04 以降）の後の試作の反例と、1.4 との効果の比較の材料で、まだ誰も試作に当てていない。採掘の照合（2026-12-03）では、20 本とも草案（`76e30c3` の版）の語どおりで、引く条の語は今の main でも変わっていない。草案は動くので、草案への link は持ち込まず条番号だけを残した（1.4 への link は相対）。入口の文書からは引かない（議題 2′・5）。1.4 だけを読む例は [`EXAMPLES.md`](EXAMPLES.md)。

## 版の比較（version review・PR 6760〜6769）

### Patent claim first infringed on integration

A patch works alone, but integrating it into its intended host first brings a patent claim into play. In 1.4 the reviewer must interpret the causal link to subject matter in the contributed Work. Draft §2.3(a) expressly names combination with the material the contribution was submitted for inclusion in. Record the intended host; a later combination with an unrelated project raises a different question.

Texts compared: [1.4 §8.1](ACD-1.4.txt#L388) · 1.5 draft §2.3.

### Evidence that training produced the infringing feature

A model was trained on a corpus containing the Work. In 1.4, identify how the infringing feature results from the Work’s content or what the Work teaches or embodies. Draft §2.3(b) expressly addresses learning from mixed material and says processing or using the Work as a starting point alone does not establish extraction or learning. Compare evidence about the feature itself across the two readings.

Texts compared: [1.4 §8.4](ACD-1.4.txt#L411) · 1.5 draft §2.3.

### A citation request directed at an output

A dataset README asks anyone publishing a trained model to cite the dataset. The request clause in 1.4 speaks of the Work; read it alongside the output protection in §6.4. The draft request clause also expressly names a Result. When reporting the objection, identify the object of the request and which version supplies the quoted wording.

Texts compared: [1.4 §10.3](ACD-1.4.txt#L480) · 1.5 draft §4.4.

### Whether omitted credit implies false authorship

A fork omits the upstream notice without claiming that the fork author wrote the original. Section 11.3 of 1.4 addresses false representations and retaining a notice; §10.2 separately permits omission. Draft §6.3 expressly addresses omission of attribution alone. If a fork adds a false authorship statement, assess that statement separately from removal of the notice.

Texts compared: [1.4 §11.3](ACD-1.4.txt#L511) · 1.5 draft §6.3.

### Who is bound after an exclusive licence

A Dedicator exclusively licenses a relevant patent claim to another company. Examine the transaction before treating it as an assignment under the successor wording of 1.4. Draft §7.2(b) expressly lists a later exclusive licensee of a Patent Claim reached by §2.3. Whether local law binds that party remains a separate issue in the draft’s opening qualification.

Texts compared: [1.4 §2.8](ACD-1.4.txt#L190) · 1.5 draft §7.2.

### A patch submitted on an employer’s authority

An employee sends a patch on behalf of an employer. In 1.4, identify who makes the Contribution and who holds the underlying rights. Draft §10.4 specifically names the person on whose authority it is submitted and provides for a contrary statement at submission. Record authorship, authority and any contrary statement separately.

Texts compared: [1.4 §2.6](ACD-1.4.txt#L168) · 1.5 draft §10.4.

### A hosted service supplies a downloadable copy

A hosted service charges for computation and also offers a copy of the Work. Section 5.2(b) of 1.4 distinguishes an agreed service payment from payment for permission to use the Work. Draft §§5.5–5.6 expressly address service terms and copies supplied by the service. Identify whether the disputed restriction governs the hosted operation or what the customer may do with a delivered copy.

Texts compared: [1.4 §5.2](ACD-1.4.txt#L280) · 1.5 draft §5.5.

### Loss allegedly caused by use of a Result

A customer alleges loss from using a model output. Section 14.1 of 1.4 frames the exclusion around the Dedication or use of the Work; examine the claimed connection and §14.2’s exceptions. Draft §8.2 expressly includes use of any Result. Keep the asserted cause of loss and the applicable mandatory liability rules visible when comparing the texts.

Texts compared: [1.4 §14.1](ACD-1.4.txt#L585) · 1.5 draft §8.2.

### An ambiguous permission concerning a Result

Two plausible readings give different permissions to a recipient using an output. In 1.4 the opening of §15.1 speaks of the Work; examine the particular permission and §6.4. Draft §9.1 expressly applies the construction rule to the Work or any Result. In either comparison, identify the competing readings that the actual words can bear.

Texts compared: [1.4 §15.1](ACD-1.4.txt#L296) · 1.5 draft §9.1.

### A forwarded notice in a dependency inventory

An inventory reproduces the dependency’s ACD notice alongside unrelated entries. Under 1.4, look for the Dedicator’s act of application and the material identified. Draft §10.2 expressly distinguishes recording or passing on a notice from acting to apply it. Preserve the inventory entry and the upstream notice when checking whether anyone actually applied ACD to another component.

Texts compared: [1.4 §16.2](ACD-1.4.txt#L648) · 1.5 draft §10.2.

## 定義の範囲（scope review・PR 6770〜6779）

### Performer credit on a spoken recording

An actor reads text written by someone else. Identify whether the disputed interest belongs to the writer as author, the actor as performer, or the producer of the recording. The 1.4 Moral Rights definition names authors; its Covered Rights definition separately lists rights in performances. The draft expressly names performers in Moral Rights. Classification and the local effect of a waiver remain separate inquiries.

Texts compared: [1.4 §1.2](ACD-1.4.txt#L72) · 1.5 draft §1.5.

### A utility model asserted against a device

A manufacturer receives a demand based on a utility model rather than a conventional patent. The draft interpretation rule expressly includes utility models within “patent”. The corresponding 1.4 interpretation rule contains no such equation. In a 1.4 review, identify the instrument and jurisdiction before assuming the patent grant reaches it; in the draft, still check ownership, control and the particular act.

Texts compared: [1.4 §15.5](ACD-1.4.txt#L622) · 1.5 draft §1.12.

### A compiler produces an executable

A compiler processes ACD source automatically. The draft expressly treats object code compiled from the Work as a copy, outside the definition of Result. Use the Work permissions when assessing redistribution of that executable. Version 1.4 instead expressly permits distribution in object form in §4.2; its Computational Use definition is not the draft’s copy exclusion.

Texts compared: [1.4 §1.7](ACD-1.4.txt#L109) · 1.5 draft §1.8.

### A generated report embeds an entire source file

A report generated from a project includes an unchanged copy of one of its source files. In the draft, a copy contained in a Result is itself excluded from Result. Trace the embedded file and the generated commentary separately. Under 1.4, examine the Work permissions alongside §6.4’s treatment of computational outputs. An output label alone does not identify the provenance of every component.

Texts compared: [1.4 §6.4](ACD-1.4.txt#L357) · 1.5 draft §1.8.

### A contribution forum publishes separate inbound terms

A repository publishes its project under ACD but places issue-tracker submissions under separate inbound terms. Draft §1.11 expressly excludes submissions to a forum that puts them under other terms instead. Under 1.4, read the definition together with the submission-time exception in §2.6. Preserve the forum notice and the contributor’s statement as separate pieces of evidence.

Texts compared: [1.4 §1.9](ACD-1.4.txt#L121) · 1.5 draft §1.11.

### A contributor submits a table of measurements

The 1.4 definition starts with a work of authorship; the draft starts with any material intentionally submitted for inclusion. For a table of measurements, distinguish whether the submission fits that definition from whether particular facts, selection or arrangement attract any rights. Calling the table a Contribution cannot establish that the submitter owns an exclusive right in each measurement.

Texts compared: [1.4 §1.9](ACD-1.4.txt#L121) · 1.5 draft §1.11.

### A successor holds an independently acquired portfolio

A purchaser acquires an ACD project and already owns unrelated material. Draft §1.3 expressly separates succession from applying the Dedication to things held otherwise than from the Dedicator. For 1.4, identify each act of application and the rights actually transferred under §2.8. Record the two chains of title before deciding whether the earlier release reaches the other material.

Texts compared: [1.4 §1.4](ACD-1.4.txt#L84) · 1.5 draft §1.3.

### The licence file is bundled with the source

A project archive contains program files and the ACD licence itself. In 1.4 the final document provision identifies which rules govern the licence text and distinguishes them from terms of the Work. The draft also excludes the Dedication text in the definition of Work. Changing a program file and distributing an edited licence file therefore call for separate readings.

Texts compared: [1.4 §16.6](ACD-1.4.txt#L696) · 1.5 draft §1.2.

### A contractor runs a customer’s automated pipeline

A customer commissions an automated pipeline operated by a contractor. Identify the operator and the principal before asking who receives a permission. Both definitions expressly address these roles. The draft uses “person” and defines it to include an entity in §1.12; 1.4 explicitly uses “person or entity” in its automation sentence. A change in terminology alone is insufficient evidence that companies lost access.

Texts compared: [1.4 §1.6](ACD-1.4.txt#L102) · 1.5 draft §1.4.

### A second processing step transforms an embedding

An ACD text is processed into embeddings, which are then aggregated into another dataset. The draft definition expressly includes data resulting directly or indirectly from automated processing. Document the input and output of each step. In 1.4 the definition instead speaks of data that results from that processing. Under either wording, classification alone does not establish that an asserted patent claim falls within the grant.

Texts compared: [1.4 §1.7](ACD-1.4.txt#L109) · 1.5 draft §1.8.
