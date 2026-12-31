---
file: LICENSES/EXAMPLES.md
audience: reviewers, adopters, legal, ai, human
clause-numbers: ACD-1.4
last-updated: 2026-12-31
canonical-ref: LICENSES/ACD-1.4.txt (the text these examples read; where an example and the text differ, the text governs) / LICENSES/ACD-1.0.txt (the text posted to license-discuss, compared in section 4) / LICENSES/FAQ.md (questions and answers)
---

# ACD-1.4 — worked examples (hypothetical)

These short cases show how the text of ACD-1.4, the version to be submitted, reads when it meets particular facts (this repository has applied ACD-1.6 since 2026-12-25, and applied ACD-1.5 from 2026-12-04 until then; [`REVIEWERS.md`](REVIEWERS.md) sets the versions apart). Each case names the clauses it relies on and links to them. On 2026-12-03 every claim in these cases was checked sentence by sentence against the frozen ACD-1.4 text (and, in section 4, ACD-1.0), and no discrepancy was found; every link reaches the start of the clause it names. The case “A patch written by an AI agent with no human author” was added on 2026-12-26, “An AI agent puts the notice on a release” on 2026-12-28, and “A competitor writes its own version of a patented feature” on 2026-12-31, after that check.

The facts are invented. These are examples of reading the text, not legal advice, and they do not decide how a court in any jurisdiction would apply it. Where an example and the text differ, the text governs.

Section numbers are those of ACD-1.4 unless a case says otherwise. Comparisons with ACD-1.5 (frozen 2026-12-04) are kept in [`ACD-1.5-EXAMPLES-MATERIAL.md`](ACD-1.5-EXAMPLES-MATERIAL.md), not here.

Examples of reading the fields of the machine-readable descriptor ([`ACD-1.4.machine.json`](ACD-1.4.machine.json)) are in [`EXAMPLES-DESCRIPTOR.json`](EXAMPLES-DESCRIPTOR.json).

## 1. Applying ACD in a release

### Applying ACD to one directory

Consider a hypothetical distribution containing an author's own parser in `parser/` and a third-party dependency in `vendor/`. The author wants to apply ACD-1.4 only to the parser. A scope notice could read:

> ACD-1.4 applies to the files in parser/. The third-party files in vendor/ retain their existing licences.

A reviewer can check the named paths against the actual release tree and inspect the dependency's notice independently. The notice identifies the material under §16.2. Section 2.7 limits what the author can grant in incorporated material. For example, if the author placed a narrower notice assigning `parser/table.c` to other terms, §16.2 preserves that exception. If a supplier owns code copied into `parser/token.c`, §2.7 preserves the supplier’s rights even when that file has no notice of its own.

[§16.2](ACD-1.4.txt#L648) · [§2.7](ACD-1.4.txt#L184).

### Checking the editable source of a generated parser

Suppose a project distributes a generated parser and its compiled binary under ACD-1.4. Its developers make changes in a grammar file. To review a particular release, record its version, the location of the matching grammar, how recipients obtain it, and whether the supplied grammar is the form developers actually edit.

A download containing only the binary and generated parser leaves the grammar's availability unresolved. Section 4.2 permits distribution in source and object form. Section 10.2 allows a distributor to omit source. If the download links to the grammar on the development branch, follow the release tag and compare the grammar revision used to generate the shipped parser. A link that only exposes a later grammar leaves the preferred source for this release unaccounted for.

[§4.2](ACD-1.4.txt#L226) · [§10.2](ACD-1.4.txt#L475) · [Open Source Definition, criterion 2](https://opensource.org/osd)

### A patch submitted for discussion

A maintainer receives a patch in an issue marked “for discussion only” and later decides to ship it. Under §1.9 the original message is excluded from the definition of Contribution. The default in §2.6 therefore supplies no permission to ship that patch. Identify any later permission from the author and check the including Dedicator’s undertaking to identify excluded material. A later intentional submission for inclusion would require its own assessment.

Suppose the author later grants a separate licence for the patch and the maintainer includes it on those terms. The maintainer who includes it as Dedicator undertakes to identify the excluded material in a form accompanying the Work. An unchanged mirror receiving the release does not acquire that undertaking merely by redistributing it (§2.6).

ACD-1.4: [§1.9](ACD-1.4.txt#L121) · [§2.6](ACD-1.4.txt#L168).

### Redistributing a proprietary extension

A vendor ships an ACD library alongside an extension it wrote and offers a paid licence for the extension. Trace the original library, the vendor’s new code and the contract separately. Under §§4.5–4.6 the vendor can choose distribution terms, while the library’s original Dedicator has already granted rights to each recipient. Suppose the vendor also applies ACD to a connector it wrote for the extension. The last sentence of §4.5 refers back to §5 for material the vendor itself dedicated. A paid licence for the vendor’s remaining code therefore raises a different question from a fee the vendor demands for permission to use that connector.

ACD-1.4: [§4.5](ACD-1.4.txt#L248) · [§4.6](ACD-1.4.txt#L257) · [§5.2](ACD-1.4.txt#L280).

### A reservation made by another rightsholder

A repository contains a table supplied by a partner. The partner reserved mining rights in material it owns. The repository maintainer later applies ACD to its own material. Under §6.3 the maintainer disclaims reliance on the reservation, but cannot withdraw the partner’s independent reservation. Identify which rows, rights and parties the reservation concerns before drawing a conclusion about the combined table.

Change the facts so that the mirror operator supplied the header but holds no rights in the table. Under §6.2, the header alone cannot reserve the maintainer’s rights. To assess the partner’s position under §6.3, look for a reservation made in exercise of the partner’s own rights. The identity of the server sending the header does not settle that question.

ACD-1.4: [§2.7](ACD-1.4.txt#L184) · [§6.3](ACD-1.4.txt#L348) · [§6.2](ACD-1.4.txt#L338).

### Tracing a model feature to the Work

A training set contains a short ACD manual. A resulting model implements a feature covered by a claim the manual’s Dedicator owns. Identify the act covered by the claim and whether the feature resulted at least in part from the manual’s content. A passage teaching the feature can supply that causal link under §8.4. Mere presence in the training corpus leaves it unresolved, and the clause sets no minimum share of training material. If a developer instead adds the feature to the Work itself, §8.4 directs the reviewer to assess that addition under §8.1 alone.

ACD-1.4: [§8.1](ACD-1.4.txt#L388) · [§8.3](ACD-1.4.txt#L407) · [§8.4](ACD-1.4.txt#L411).

### Testing authority over an affiliate’s patent

A subsidiary publishes a library. Its parent owns a patent practised by the library. Compare two agreements: one authorises the subsidiary to grant the relevant licence without a payment or breach; the other requires payment to the parent for each grant. Section 8.5 makes decisive whether, at the relevant time, the Dedicator has the right to grant the licences without breaching an obligation to, or incurring a payment to, another person. Verify the agreement and the particular claim before attributing the parent’s rights to the subsidiary.

Even under the first agreement, identify the subject matter of the library as supplied. If infringement arises solely from a downstream engineer’s independently designed addition, authority over the parent’s claim answers the §8.5 question but leaves §8.1’s requirement that infringement be caused by subject matter in the supplied Work unsatisfied.

ACD-1.4: [§8.1](ACD-1.4.txt#L388) · [§8.5](ACD-1.4.txt#L427).

### An upstream notice in a downstream fork

A fork retains an upstream author notice and adds a banner claiming the author approved its new release. Check those statements separately. Section 11.3 specifically addresses retaining an existing notice; approval of the fork is a separate factual assertion. Section 12.5 preserves the false-attribution boundary even where the waiver, covenant, or consent might otherwise apply. Record evidence for any claimed endorsement.

ACD-1.4: [§11.3](ACD-1.4.txt#L511) · [§12.5](ACD-1.4.txt#L557).

### A citation request in a dataset README

A researcher asks downstream users to cite an ACD dataset in publications. A recipient distributes a processed copy without the requested citation. Even if the Dedicator writes “please cite this dataset in every publication”, §10.3 treats that language as a request. Omitting the citation creates no breach under ACD and leaves the permission to redistribute the dataset in force. Section 10.2 also permits omission of the notice itself. If the distribution also includes an independently licensed dataset, inspect its terms separately before applying the conclusion to the entire package.

ACD-1.4: [§10.2](ACD-1.4.txt#L475) · [§10.3](ACD-1.4.txt#L480) · [§2.7](ACD-1.4.txt#L184).

### A transfer during insolvency proceedings

A company makes an ACD release before insolvency proceedings begin. A receiver then transfers the relevant rights. Identify the rights transferred, who received them and the jurisdiction of the proceeding. Section 2.9 treats the receiver as a transferee for §2.8 and specifies that opening proceedings does not itself suspend the Dedication under its terms. Trace the subsequent transfer to the buyer. Section 2.8 addresses a transferee of a Covered Right or a patent claim reached by §8, to the extent the law permits. Whether mandatory insolvency law gives effect to that result requires a jurisdiction-specific assessment.

ACD-1.4: [§2.8](ACD-1.4.txt#L190) · [§2.9](ACD-1.4.txt#L196).

### A claim made in breach of a covenant

A recipient alleges two losses: downtime caused by faulty code and litigation costs after the Dedicator asserted a claim covered by its patent covenant. For downtime arising from use of the Work, assess §14.1 and any limits applicable law places on exclusion. If the Dedicator asserted the patent claim in breach of §8.6, §14.2 expressly leaves the Dedicator’s liability for that assertion outside the limitation in §14. Whether that covenant was breached, what loss was caused and what relief local law permits remain separate questions.

ACD-1.4: [§8.6](ACD-1.4.txt#L435) · [§14.1](ACD-1.4.txt#L585) · [§14.2](ACD-1.4.txt#L594).

### Distributing a translated licence text

A distributor ships a Japanese rendering of ACD-1.4 with a software package. For use of the original licence name and identifier, check whether the document is identified as a translation and states that the English text prevails. Section 16.4 spells out those requirements. Section 16.6 confines the document rules to the licence text. Review the package’s own coverage notice separately.

For example, a Japanese rendering might say recipients must preserve a copyright notice. A reviewer can compare that sentence with §10.2 in the English text. Section 15.4 gives the English wording priority in a conflict, so the translated sentence supplies no ACD notice-retention condition for the software.

ACD-1.4: [§15.4](ACD-1.4.txt#L618) · [§16.4](ACD-1.4.txt#L669) · [§16.6](ACD-1.4.txt#L696) · [§10.2](ACD-1.4.txt#L475).

## 2. Cases on particular facts

### Who receives permission when a hosted indexer runs?

A university hires a service to index an ACD collection. The service operates the indexer on the university’s behalf. Section 1.6 expressly includes both the operator and the party on whose behalf the system acts. Section 1.7 names indexing and retrieval. Identify those parties and the material actually indexed before addressing rights in a separately supplied collection.

ACD-1.4: [§1.6](ACD-1.4.txt#L102) · [§1.7](ACD-1.4.txt#L109) · [§2.7](ACD-1.4.txt#L184).

### Charging for a copy distributed on physical media

A publisher sells a drive containing an ACD program. The buyer agrees to pay for delivery and then redistributes the program. Section 5.2(b) preserves an agreed payment for providing a copy or for a service that is not permission to use the Work. Section 4.1 describes a royalty-free licence. Check what the invoice charges for: a delivery fee and a recurring charge for permission to exercise ACD rights raise different questions.

ACD-1.4: [§4.1](ACD-1.4.txt#L222) · [§4.2](ACD-1.4.txt#L226) · [§5.2](ACD-1.4.txt#L280).

### Repeated exports of a changing database

A maintainer publishes a catalogue under ACD. A downstream project takes a complete snapshot each week. Sections 7.1 and 7.2 address database rights and repeated extraction. For a snapshot containing supplier photographs, identify who holds the rights in the photographs as well as who controls the database right. Authority to extract the catalogue alone cannot establish permission from a separate photographer.

Suppose the relevant jurisdiction recognises no database right in this catalogue. Section 7.1 operates only where such a right subsists. The exporter can set aside that particular right while still checking copyright in individual entries. Neither a weekly export schedule nor the size of a snapshot establishes that any database right exists.

ACD-1.4: [§7.1](ACD-1.4.txt#L376) · [§7.2](ACD-1.4.txt#L380) · [§2.7](ACD-1.4.txt#L184).

### A voice recording supplied for model training

A producer applies ACD to a recording it owns. A developer proposes to train on the recording and publish a recognisable imitation of a speaker. Identify the producer’s rights in the recording and the person whose voice is used. Section 11.4 expressly excludes privacy, publicity, personality and data-protection permissions. What other authority the developer may need depends on the use and the applicable law.

Change one fact: the speaker is also the Dedicator. Section 5.2(d) then matters for a claim the speaker brings under their own publicity rights over a permitted use of the Work. It contains a false-representation exception. Check what the published imitation claims about the speaker’s endorsement before relying on that promise.

ACD-1.4: [§6.1](ACD-1.4.txt#L333) · [§11.4](ACD-1.4.txt#L519) · [§5.2](ACD-1.4.txt#L280).

### A recipient brings a patent suit

A recipient already practising an ACD-licensed invention brings an unrelated patent claim against the Dedicator. Section 8.2 supplies no litigation-triggered termination of the licences granted by §§8.1 and 8.4. To assess any particular continued use, identify the claim and act within the original grant. Continued permission under ACD answers neither the merits of the lawsuit nor the scope of another patent holder’s rights.

Now suppose the recipient joins litigation against a third party concerning the same invention. Section 8.2 also names participation in patent litigation against any other person. The change of defendant and the subject of the dispute therefore supply no ACD termination trigger. The separate question of which acts were licensed still turns on §§8.1 and 8.4.

ACD-1.4: [§8.1](ACD-1.4.txt#L388) · [§8.2](ACD-1.4.txt#L397) · [§8.5](ACD-1.4.txt#L427) · [§8.4](ACD-1.4.txt#L411).

### A competitor writes its own version of a patented feature

A company owns a patent on a cache and the method it uses, and releases a library that practises it under ACD-1.4. May it still enforce the patent against a competitor that does not use the library? The patent licence follows the library, so the answer depends on where the competitor's product came from.

- **Written without the library, and without a tool that processed it.** Not licensed. Section 8.1 covers acts with *"the Work or anything derived from it"*, and Section 8.4 covers Computational Use of the Work and what results from it. The company can still sue.
- **Written with an AI tool that was given the library.** Licensed. That is automated processing of the Work (Section 1.7), and Section 8.4 reaches a feature that *"results, in whole or in part, from the content of the Work"*, including one that the Work *"teaches or embodies"*.
- **Written with an AI tool whose model was trained on the library.** Arguably licensed too, even if the competitor never saw the library. Training is Computational Use, and Section 8.4 sets *"no threshold of how much of the Work was used"*. The feature must still result from the library's content, and who has to prove that is not settled. The company should expect this defence.
- **Written by a person who read the library.** Not settled. Section 8.4 probably does not apply, because the new code came from the person and not clearly from automated processing. Whether it is *"derived from"* the library in Section 8.1 is open; Section 15.1 favours the reading that grants more.
- **The competitor drops its own version and ships the library.** Licensed from then on for what the library contains, with no condition (Sections 8.1 and 8.2; Section 4.3 for copyright), even in a closed product. Its earlier sales of its own version are not cleared, and neither is a claim infringed only by what it adds.

**What the company really gives up.** Anyone can take the last route, so in practice the patent is left for use against those who will not use the library, and for past sales.

**A cost in the United States, where the patent covers a product.** A patent owner whose patented products are sold without a patent marking recovers no damages for the time before the infringer was notified ([*"In the event of failure so to mark, no damages shall be recovered"*](rounds/2026-12-31-us-35-usc-287-a-arctic-cat-marking-licensees-snapshot.txt#L16)), and [*"A patentee's licensees must also comply with § 287."*](rounds/2026-12-31-us-35-usc-287-a-arctic-cat-marking-licensees-snapshot.txt#L22) In that case the licence itself said that the licensee had [*"no obligation to mark."*](rounds/2026-12-31-us-35-usc-287-a-arctic-cat-marking-licensees-snapshot.txt#L24) ACD-1.4 does not require recipients to mark (Sections 10.1 and 10.2), and the company may not add that duty by contract (Section 5.2(b)). It may ask, but nobody has to comply (Section 10.3). So if recipients' unmarked products count, the company may lose damages against the independent competitor too, up to the day it gives notice or sues. Courts [*"may consider whether the patentee made reasonable efforts"*](rounds/2026-12-31-us-35-usc-287-a-arctic-cat-marking-licensees-snapshot.txt#L23) to have others mark; whether asking would be enough is not known.

We know of no judgment that applies this rule to people who received software under a public licence. The rule does [*"not apply to patents directed to processes or methods."*](rounds/2026-12-31-us-35-usc-287-a-arctic-cat-marking-licensees-snapshot.txt#L20) How it treats a patent that claims both a product and a method, as here, we have not checked. This is not special to ACD: we know of no common permissive licence that requires recipients to mark. Apache-2.0 Section 4(c) does have existing patent notices kept, in the source form only; ACD-1.4 lets even those go (Section 10.2).

A company that needs its patent for more than this should not apply ACD to code that practises it. We read the statute and the judgment in extracts, looked at no other country, and no lawyer has checked this case.

ACD-1.4: [§1.7](ACD-1.4.txt#L109) · [§5.2](ACD-1.4.txt#L280) · [§8.1](ACD-1.4.txt#L388) · [§8.2](ACD-1.4.txt#L397) · [§8.4](ACD-1.4.txt#L411) · [§10.2](ACD-1.4.txt#L475) · [§10.3](ACD-1.4.txt#L480) · [§15.1](ACD-1.4.txt#L604).

### Uncertain authorship in a generated module

A repository contains an automatically generated module with subsequent human edits. A recipient cannot reconstruct who wrote each line. Sections 9.2 and 9.3 explain why permissions granted under ACD do not depend on classifying every line as human or machine generated. If the generator copied a separately owned fragment, the ownership limit in §2.7 still matters. Record the fragment’s provenance if known. If a distributor credits a named engineer with writing the entire module, §9.4 directs the reviewer to the facts of origin and to §11.3 for a false claim of authorship. Permission to reuse the module does not establish the truth of the credit.

ACD-1.4: [§9.2](ACD-1.4.txt#L451) · [§9.3](ACD-1.4.txt#L458) · [§2.7](ACD-1.4.txt#L184) · [§9.4](ACD-1.4.txt#L463) · [§11.3](ACD-1.4.txt#L511).

### A successor objects to an edit

An editor adapts a work after its author’s death. A successor invokes a moral right. Identify the right asserted, who may exercise it in that jurisdiction, and the conduct complained of. Section 12.4 addresses persons entitled to exercise or enforce moral rights after death, to the extent law permits. Section 12.5 separately preserves the boundary for false attribution. Those facts affect which question counsel must answer.

ACD-1.4: [§12.2](ACD-1.4.txt#L538) · [§12.4](ACD-1.4.txt#L553) · [§12.5](ACD-1.4.txt#L557).

### A court finds one provision unenforceable

Assume a court holds a particular promise unenforceable in its jurisdiction. Section 15.2 directs a sequence: first consider minimum reform preserving the provision’s purpose; if that fails, sever it for that jurisdiction. Identify the provision, the jurisdiction, and the other permissions, each of which has independent footing under §2.4. A conclusion about this court’s treatment should state those limits.

For a concrete instance, suppose only the consent in §12.2 is held invalid in one jurisdiction. Section 12.6 expressly sends even partial invalidity to §15.2 and treats it as affecting no other Section. The reviewer should identify the affected consent and jurisdiction before extending the finding to a copyright licence exercised elsewhere.

ACD-1.4: [§2.4](ACD-1.4.txt#L154) · [§15.2](ACD-1.4.txt#L609) · [§15.3](ACD-1.4.txt#L616) · [§12.6](ACD-1.4.txt#L562).

### Encoding the licence text as JSON

A tool packages the English licence as an array of strings and labels the result as a re-encoding. Compare the decoded words with the frozen text and check that the label survives export. Section 16.4 distinguishes formatting changes from changed wording. An exporter that silently drops a negation cannot rely on the unchanged-words proviso. Section 16.6 identifies the document to which that distribution rule applies.

ACD-1.4: [§16.4](ACD-1.4.txt#L669) · [§16.6](ACD-1.4.txt#L696).

### An author changes the notice in a later release

A maintainer publishes version A with an ACD-1.4 notice, then ships version B with a different notice. Preserve both release identifiers and compare the files and notices. Section 2.2 addresses copies already made available; §16.2 identifies what material a notice covers. A new notice alone is insufficient evidence that permissions over the earlier copy vanished or that newly added material was previously covered.

If the maintainer also removes version A from its download server, §13.3 imposes no duty to keep hosting it. A recipient who saved A can still identify the original notice and invoke §2.2 for that copy. The missing download therefore answers a question about availability, while the archived notice supplies evidence of the permission already given.

ACD-1.4: [§2.2](ACD-1.4.txt#L143) · [§16.2](ACD-1.4.txt#L648) · [§13.3](ACD-1.4.txt#L579).

## 3. Where the text stops

### Two authors apply ACD with different authority

Two authors each apply ACD to a shared manual. One controls the rights in her diagrams; the other later discovers that his employer owns his chapter. Section 1.4 treats the two acts separately. Trace each asserted right to its holder and record who applied ACD for that holder. Failure of one act does not itself undo the other. Reuse of the complete manual still depends on rights in both components.

If the employer challenges reuse of the chapter, the recipient may ask the contributor to defend the claim. Section 13.2 disclaims a warranty of title or non-infringement, and §13.3 imposes no duty to defend. A separate undertaking by the contributor would need its own evidence; the other author’s act concerning the diagrams supplies none.

ACD-1.4: [§1.4](ACD-1.4.txt#L84) · [§2.7](ACD-1.4.txt#L184) · [§13.2](ACD-1.4.txt#L574) · [§13.3](ACD-1.4.txt#L579).

### A recipient invests before a withdrawal demand

A recipient commissions a port after reading the release notice. The Dedicator later alleges the grant is revocable for lack of consideration. Preserve the notice, the timeline and the recipient’s expenditures. Section 2.5 addresses that specific assertion and makes the effect of estoppel depend on local law. Whether the port was commissioned in reliance on this release is a factual question distinct from the text’s statement of intent.

ACD-1.4: [§2.2](ACD-1.4.txt#L143) · [§2.5](ACD-1.4.txt#L160).

### A right can be waived but cannot be surrendered

Assume the relevant jurisdiction permits waiver of the particular Covered Right but rejects its surrender. Section 3.3 expressly addresses that combination. Change just one assumption: if the right cannot be waived either, §3.3 supplies no waiver. In both cases the reviewer must separately assess the licence in §4.1, which §4.4 grants independently. Identify the right and jurisdiction before stating the result.

ACD-1.4: [§3.1](ACD-1.4.txt#L205) · [§3.3](ACD-1.4.txt#L216) · [§4.1](ACD-1.4.txt#L222) · [§4.4](ACD-1.4.txt#L242).

### An indirect recipient seeks to enforce a promise

A maintainer gives a copy to a distributor, who passes it to a laboratory. The lab invokes a promise made by the original Dedicator. For a threat to assert a patent, check whether §8.6 covers the claim and the proposed act. Section 5.3 lists that covenant. If the lab instead complains about a failure to identify excluded contributions, the undertaking appears in §2.6 and falls outside §5.3’s list. That paragraph alone supplies no beneficiary route for this second complaint. Record the chain of receipt and whether the forum recognises the asserted beneficiary status. Whether or not enforcement on that basis succeeds, §§3 and 4 operate in the recipients' favour independently of §5.3.

ACD-1.4: [§5.3](ACD-1.4.txt#L324) · [§2.8](ACD-1.4.txt#L190) · [§4.1](ACD-1.4.txt#L222) · [§8.6](ACD-1.4.txt#L435) · [§2.6](ACD-1.4.txt#L168).

### A download portal imposes an account condition

The Dedicator’s portal requires an account to download a copy and purports to require ongoing registration for use of every copy. A recipient instead obtains the same release from a mirror. Identify the obligation asserted in respect of the Work. Sections 2.3 and 5.2(b) address acceptance and collateral conditions. Permission to use the mirrored copy does not establish a right to receive hosting services from the portal.

ACD-1.4: [§2.3](ACD-1.4.txt#L149) · [§5.2](ACD-1.4.txt#L280) · [§10.1](ACD-1.4.txt#L471).

### A portrait contains the Dedicator and a bystander

A photographer applies ACD to a self-portrait that also shows another identifiable person. Compare a claim based on the photographer’s own likeness with a claim by the bystander. Section 5.2(d) is a promise about the Dedicator’s own conduct, with an exception for false representation. Section 11.4 excludes a grant of privacy or publicity rights. Identify the claimant as well as the proposed use before relying on the promise.

ACD-1.4: [§5.2](ACD-1.4.txt#L280) · [§11.3](ACD-1.4.txt#L511) · [§11.4](ACD-1.4.txt#L519).

### Must a recipient first challenge the patent licence?

A manufacturer facing a demand from the Dedicator invokes §8.6 without first asking a court to invalidate the patent licence. Under the text, the covenant is given independently of a finding that either patent licence is ineffective. Its scope still depends on the claim and act described by §§8.1 and 8.4. Record those facts before considering remedies or enforceability.

ACD-1.4: [§8.1](ACD-1.4.txt#L388) · [§8.4](ACD-1.4.txt#L411) · [§8.6](ACD-1.4.txt#L435).

### Editing an author’s separately published sequel

An author publishes an illustrated guide under ACD and releases a sequel separately. A publisher relies on the first release’s moral-rights consent when editing both books. Section 12.3 limits that consent and covenant to the Work. Check each release notice and identify which illustrations were carried over. The same author and series title do not establish that newly created illustrations fall within the earlier consent.

ACD-1.4: [§1.3](ACD-1.4.txt#L79) · [§12.2](ACD-1.4.txt#L538) · [§12.3](ACD-1.4.txt#L548).

### A computational use absent from the list of examples

A researcher automatically converts an ACD text corpus into phonetic transcriptions for search. The named examples in §1.7 do not mention that exact transformation. Start with the definition’s general category of automated processing, then apply the treatment of illustrative lists in §15.5. Check separately whose rights are involved under §6.1; classifying a process does not establish ownership of its inputs.

ACD-1.4: [§1.7](ACD-1.4.txt#L109) · [§6.1](ACD-1.4.txt#L333) · [§15.5](ACD-1.4.txt#L622).

### Truthfully identifying upstream in a compatibility report

A vendor publishes benchmark results that identify the upstream library and its author. Section 11.2 addresses truthful statements about origin even though §11.1 grants no trademark right. Check the factual attribution and any separate use of logos in marketing. A truthful source credit does not establish that the author endorses the vendor or its performance figures.

ACD-1.4: [§11.1](ACD-1.4.txt#L499) · [§11.2](ACD-1.4.txt#L507) · [§11.3](ACD-1.4.txt#L511).

### A patch written by an AI agent with no human author

A contributor lets a coding agent write a patch and submits it, unedited, to a project offered with an ACD-1.4 notice. The contributor submits it for inclusion without opting out and owns a patent that the patch practises. Section 2.6 makes the person who submits a Contribution a Dedicator as to it, but §1.9 defines a Contribution as a “work of authorship”. In a jurisdiction where that term requires a human author, one reading leaves the patch outside the definition, and with it the contributor’s patent licence. The other reading takes the words to name the kind of material submitted; §9.3 supports it, because no permission is to depend on which parts of the Work are Machine-Generated Material. The text does not settle which reading prevails.

The contributor can apply ACD-1.4 directly to the new code. Section 1.3 speaks of material, so this route bypasses the dispute over authorship. But what does the contributor identify in the notice?

Suppose the submitted file contains two independent routines. The patch adds a decoder. An encoder written by someone else was already there. The contributor owns two previously unlicensed patent claims. Running just the decoder would infringe only claim D. Running just the encoder would infringe only claim E. Neither routine uses or derives from the other. Keep the file and the contributor fixed and vary only the scope of the notice they place under §16.2.

| Material identified by the contributor | Running the decoder (§8.1) | Running the encoder (§8.1) |
|---|---|---|
| Only the new decoder, delimited by markers | D is licensed | This grant does not reach E |
| The entire file, with no narrower notice | D is licensed | E is licensed too, since the contributor now makes the encoder available as part of their Work |

The contributor can hold patent rights in the encoder without owning its copyright (§1.4). Neither notice grants the other author's copyright. If an independent company instead owns E and the contributor cannot license it, neither notice reaches E (§§2.7 and 8.5). Preserve the marked version and the identity of the person who applied it to check the scope. Recipients need not reproduce the notice (§10.2).

ACD-1.4: [§1.9](ACD-1.4.txt#L121) · [§2.6](ACD-1.4.txt#L168) · [§9.3](ACD-1.4.txt#L458) · [§1.3](ACD-1.4.txt#L79) · [§1.4](ACD-1.4.txt#L84) · [§16.2](ACD-1.4.txt#L648) · [§8.1](ACD-1.4.txt#L388) · [§2.7](ACD-1.4.txt#L184) · [§8.5](ACD-1.4.txt#L427) · [§10.2](ACD-1.4.txt#L475).

### An AI agent puts the notice on a release

A developer lets a coding agent work on a repository of their own code. The agent adds the notice of §16.1 and publishes a release. The text answers who receives permission when a machine acts: §1.6 grants it to the system, to the person it acts for and to the person who operates it. It does not say the same about who gives. Section 1.4 makes a Dedicator of each person or entity applying the Dedication, to the extent that person or entity holds or may hold rights or patent claims in the Work, and names no automated system. As we read it, the agent is not the Dedicator; the question is whether the developer is.

Suppose the developer told the agent to release the code under ACD-1.4. The notice is then the developer’s act done through a tool, and the developer is the Dedicator. ACD-1.4 does not say this in words. ACD-1.6 (its Section 1.3) and the 1.7 draft do: a person applies the Dedication “when it is applied by that person or with that person’s authority”.

Now suppose the developer gave no such instruction and did not notice the file. A recipient sees the same notice in both cases. ACD-1.4 does not settle whether the developer applied it. Section 2.2 makes a Dedication irrevocable once made and does not say whether one was made, and §13.2 warrants no right to the recipient. The answer comes from outside the text: the law on acting through another, on appearances, and on leaving a notice in place after learning of it. The later wording does not help this recipient. It makes plain that without the developer’s authority there is no Dedicator. The [UNCITRAL Model Law on Automated Contracting](https://uncitral.un.org/sites/uncitral.un.org/files/mlac_en.pdf) (2024) shows one direction: where the parties have agreed no procedure, Article 7 attributes a system’s action to the person who uses the system for that purpose, and an unexpected outcome alone does not prevent it. But it covers the forming and performing of contracts, it is a model for legislatures, and whether a dedication falls within it is a further question (read through a fetching tool on 2026-12-28; no copy is kept here).

A developer can close the gap by naming in the notice the person who applies the Dedication, and by keeping the instruction with the record of the release. A recipient can look for the same two things. This repository is a case of the first kind: an AI working under the owner’s standing delegation wrote the notice, and the root [`LICENSE`](../LICENSE) names the owner as the Dedicator who answers for it.

ACD-1.4: [§1.4](ACD-1.4.txt#L84) · [§1.6](ACD-1.4.txt#L102) · [§2.2](ACD-1.4.txt#L143) · [§13.2](ACD-1.4.txt#L574) · [§16.1](ACD-1.4.txt#L635) · [§16.2](ACD-1.4.txt#L648).

## 4. The text posted for discussion (ACD-1.0) and ACD-1.4

### A patch sent through an independent forge

A project invites fixes through a forge operated by a volunteer. A contributor submits a patch for inclusion. In the public-discussion text, the repository or forum route names a place maintained by the Dedicator. The candidate asks whether the Work was offered there with the dedication notice to the public or to invited contributors. Preserve the invitation and the notice visible at submission time. The forge operator’s identity alone cannot settle the candidate’s test.

[ACD-1.0 §1.9](ACD-1.0.txt#L90) · [ACD-1.4 §1.9](ACD-1.4.txt#L121).

### Indexing when another grant is disputed

A publisher indexes a manual while the validity of a surrender is disputed. The public-discussion text points from computational use to Sections 3 through 5. The candidate expressly gives Section 6 independent footing and also points to Section 8. A reviewer can therefore examine permission for indexing while the surrender question remains open, then identify any patent claim and test it under Section 8.

[ACD-1.0 §6.5](ACD-1.0.txt#L286) · [ACD-1.4 §6.5](ACD-1.4.txt#L366).

### A term extension following a waiver

Suppose a jurisdiction permits waiver of a Covered Right in an archive and later extends its term. The public-discussion duration clause names surrender under §3.1. The candidate expressly includes any waiver under §3.3 in the same duration language, including extensions, restorations and revivals. A reviewer still needs to determine whether the particular right could be waived under the applicable law.

[ACD-1.0 §3.2](ACD-1.0.txt#L178) · [ACD-1.4 §3.2](ACD-1.4.txt#L210).

### A service passes a usage threshold

A service using an ACD library grows from a pilot to a million users. A procurement reviewer asks whether crossing that threshold triggers a licence payment. Both texts grant the §4.1 licence without conditions. The candidate specifically names revenue, scale of use and number of users served. Those additions give the reviewer direct wording for the procurement question without implying that the earlier version imposed a threshold.

[ACD-1.0 §4.3](ACD-1.0.txt#L202) · [ACD-1.4 §4.3](ACD-1.4.txt#L234).

### Invoking the patent covenant before a ruling

A manufacturer receives a demand under a claim within §8.1. No court has held the patent licence ineffective. The public-discussion covenant opens with a finding of ineffectiveness in a jurisdiction. The candidate expressly gives the covenant for every jurisdiction without waiting for such a finding. Check which text accompanied the release before treating a prior ruling as a prerequisite.

[ACD-1.0 §8.6](ACD-1.0.txt#L352) · [ACD-1.4 §8.6](ACD-1.4.txt#L435).

### A Dedicator supplies a locked copy

A Dedicator distributes a copy on locked media. The public-discussion text expressly promises in §5.2(a) that the Dedicator will not apply a restrictive technological measure. The candidate removes that verb from paragraph (a) and separately authorises circumvention, to the extent the law permits, for a permitted use of a copy protected by or on behalf of the Dedicator. Identify who applied the lock and what use the recipient proposes before invoking that authorisation.

[ACD-1.0 §5.2](ACD-1.0.txt#L238) · [ACD-1.4 §5.2](ACD-1.4.txt#L280).

### An altered illustration carries a false credit

A gallery changes an illustration and falsely credits the original artist with creating the altered version. The public-discussion exception expressly names the covenant in §12.2. The candidate applies the false-attribution boundary to three mechanisms: waiver, covenant and consent. When assessing a complaint, identify the statement alleged to be false and the mechanism invoked to justify it.

[ACD-1.0 §12.5](ACD-1.0.txt#L472) · [ACD-1.4 §12.5](ACD-1.4.txt#L557).

### An indirect recipient relies on the patent covenant

A laboratory receives a tool through a reseller and seeks to rely on the original Dedicator’s patent covenant. The public-discussion beneficiary clause enumerates §§5.1 and 5.2. The candidate also names §§2.5 and 8.6 and qualifies beneficiary reliance by the effect given to it in the jurisdiction. This gives the laboratory two separate questions to document: which covenant it invokes and whether the forum recognises reliance on that basis.

[ACD-1.0 §5.3](ACD-1.0.txt#L253) · [ACD-1.4 §5.3](ACD-1.4.txt#L324).

### The recipient learns of ACD after receiving the code

A recipient first learns which dedication the upstream author applied after finding the original release tag. Both versions dispense with an act of acceptance. The candidate additionally says that holding a permission requires no knowledge of the Dedication. The tag can supply evidence of what was dedicated and when, while the date the recipient first saw it answers a different question.

[ACD-1.0 §2.3](ACD-1.0.txt#L116) · [ACD-1.4 §2.3](ACD-1.4.txt#L149).

### Adopting the instrument for a mixed collection

An editor wants to apply ACD to a collection containing her own annotations and a supplier’s photographs. The public-discussion adoption clause says anyone may apply it to any work and refers to permission from its authors. The candidate specifies material in which adopters hold or may hold rights of their own and explicitly identifies the authors of the Dedication. Permission to use the instrument therefore answers a different question from the editor’s authority over the photographs.

[ACD-1.0 §16.3](ACD-1.0.txt#L570) · [ACD-1.4 §16.3](ACD-1.4.txt#L663).

### A newly recognised author’s right

An archive releases a score. Years later, a jurisdiction creates a personal right for authors concerning first publication. The public-discussion definition describes rights conferred by law. The candidate expressly includes rights conferred now or in future. Before applying the moral-rights provisions, identify the holder, the right and the law’s commencement rules. The version change supplies no answer about retroactivity under that law.

[ACD-1.0 §1.6](ACD-1.0.txt#L71) · [ACD-1.4 §1.2](ACD-1.4.txt#L72).

### A patent holder joins a software release

A programmer owns the code and a separate company holds a patent claim covering it. Both apply the Dedication. The public-discussion definition identifies a Dedicator by Covered Rights. The candidate also names patent claims and Moral Rights. For the company, trace its own act of dedication and the scope of the claim under Section 8. The programmer’s release notice alone cannot establish the company’s participation.

[ACD-1.0 §1.3](ACD-1.0.txt#L48) · [ACD-1.4 §1.4](ACD-1.4.txt#L84).

### Distributing intermediate search data

A search project distributes normalisation offsets computed from an ACD corpus together with a manually written deployment checklist. The public-discussion definition lists outputs resulting from processing. The candidate expressly includes other data resulting from that processing. Trace how each file was produced: the offsets have an identified computational source, while packaging the checklist in the same archive establishes no such link.

[ACD-1.0 §1.7](ACD-1.0.txt#L78) · [ACD-1.4 §1.7](ACD-1.4.txt#L109).

### An editor later acquires a supplier’s rights

An editor applies ACD to a catalogue containing a supplier’s photograph, then acquires specified rights in that photograph a year later. Both versions preserve rights held by another person. The candidate expressly includes rights the Dedicator holds now or in future. Record which rights the transfer conveyed, its effective date and whether the notice identified the photograph as part of the Work. The later transfer alone cannot establish permission at the earlier release date.

[ACD-1.0 §2.7](ACD-1.0.txt#L142) · [ACD-1.4 §2.7](ACD-1.4.txt#L184).

### Inspecting a legacy executable for interoperability

A developer studies an old ACD executable to reproduce its file format. The public-discussion licence introduces a non-exhaustive list of acts. The candidate expressly adds study, inspection, analysis and reverse engineering. Their omission from the earlier list alone does not prove a prohibition. Determine the version applied to the executable before citing the express permission, then check separately the rights in any embedded third-party code.

[ACD-1.0 §4.2](ACD-1.0.txt#L194) · [ACD-1.4 §4.2](ACD-1.4.txt#L226).

### A demand for the value of a permitted use

After a business profits from permitted reuse, the Dedicator demands a share on the theory that the use lacked a legal basis. The public-discussion covenant addresses assertion of Covered Rights. The candidate also addresses a cause of action treating a permitted or purportedly permitted use as wrongful or without legal basis, and expressly excepts certain claims. Ask what the demand is for: an agreed payment for a supplied copy falls within a stated exception; a demand based solely on profitable reuse needs its own analysis.

[ACD-1.0 §5.1](ACD-1.0.txt#L234) · [ACD-1.4 §5.1](ACD-1.4.txt#L268).

### A patent administrator needs the owner’s approval

An agreement authorises a patent administrator to collect royalties, while reserving new licensing decisions to the owner. The public-discussion text refers to claims owned or controlled by the Dedicator. The candidate defines control by the right, at the relevant time, to grant the licences without breaching an obligation or incurring a payment to another person. Check whether approval for this grant was actually given and on what terms. Collection authority alone leaves that question open.

[ACD-1.0 §8.5](ACD-1.0.txt#L346) · [ACD-1.4 §8.5](ACD-1.4.txt#L427).

### A publisher combines separately released editions

A publisher combines passages from an ACD first edition and a separately released supplement by the same author. The public-discussion scope clause expressly limits the moral-rights covenant to the Work. The candidate names both the covenant and the consent in that limit. Identify the edition from which each passage came and the notice covering it before relying on consent for edits to the combined volume.

[ACD-1.0 §12.3](ACD-1.0.txt#L459) · [ACD-1.4 §12.3](ACD-1.4.txt#L548).

### A later audit changes a file’s origin label

An audit reclassifies a module previously marked machine-generated as human-written. A reviewer asks whether recipients had to perform that classification before exercising an ACD permission. The wording of §9.3 is identical in both versions: each dispenses with determining which parts are machine-generated and addresses changing answers. The audit may still uncover third-party ownership. Record that finding separately from the revised origin label.

[ACD-1.0 §9.3](ACD-1.0.txt#L376) · [ACD-1.4 §9.3](ACD-1.4.txt#L458).

### A procurement form asks for a title warranty

A buyer asks whether moving a component from ACD-1.0 to ACD-1.4 supplies its requested warranty that the supplier owns the necessary rights and that use is free of third-party infringement. Compare the frozen texts: §13.2 has identical wording on both points. The buyer must identify a separate assurance if it needs one. A licence-version update in the bill of materials supplies no evidence that the supplier made that assurance.

[ACD-1.0 §13.2](ACD-1.0.txt#L488) · [ACD-1.4 §13.2](ACD-1.4.txt#L574).

### Testing two permissions for a restoration

A museum restoring a film invokes both a copyright licence and the author’s consent to alterations. The public-discussion independence clause names Sections 3 through 6. The candidate expressly extends independence to every grant, permission, consent and covenant. Assess the consent on its own terms, including its subject matter and applicable law; evidence that the copyright licence operates does not establish that the consent is enforceable.

[ACD-1.0 §2.4](ACD-1.0.txt#L121) · [ACD-1.4 §2.4](ACD-1.4.txt#L154).

### A distributor relies on an unsigned release

A distributor spends money localising a release. Its author later argues that the dedication was ineffective because no separate agreement was signed. Both texts state an intention to induce reliance and qualify estoppel by the law that gives it effect. The candidate expressly describes the promise about lack of consideration or formality as a covenant. Record the ground the author asserts and the distributor’s actual reliance separately; the wording alone cannot prove the expenditure or its cause.

[ACD-1.0 §2.5](ACD-1.0.txt#L126) · [ACD-1.4 §2.5](ACD-1.4.txt#L160).

### A project requires an agreement before accepting a patch

A maintainer asks an author to sign an additional contributor agreement before accepting a patch. The public-discussion text expressly bars requiring a separate instrument as a condition of acceptance. The candidate says ACD itself needs no separate instrument to place a Contribution under it and leaves additional requests to project governance. Check which version the project offered at submission. The candidate does not establish that the author accepted the proposed agreement.

[ACD-1.0 §2.6](ACD-1.0.txt#L135) · [ACD-1.4 §2.6](ACD-1.4.txt#L168).

### Relying on the licence where surrender succeeds

A recipient is asked to produce a finding that surrender failed before it may rely on the copyright licence. The public-discussion text calls the licence redundant but still available where surrender is effective. The candidate states expressly that the licence is granted whether or not surrender succeeds. Under either wording, asking the recipient to prove failure adds a prerequisite the clause does not impose.

[ACD-1.0 §4.4](ACD-1.0.txt#L209) · [ACD-1.4 §4.4](ACD-1.4.txt#L242).

### A reseller closes its account before a downstream audit

A reseller supplies an ACD component, then closes its customer portal. A buyer still has the component and its upstream release record. Both versions give a person exercising a granted permission the standing of a recipient in their own right. The candidate expressly ties that reliance to the terms §5.3 states (the public-discussion text cites §5.3 in a parenthesis). For the audit, identify whether the buyer relies on the original copying permission or seeks to enforce a particular promise. The missing portal proves neither question.

[ACD-1.0 §4.6](ACD-1.0.txt#L223) · [ACD-1.4 §4.6](ACD-1.4.txt#L257).

### Leasing a device that implements the Work

A distributor leases devices implementing a design supplied under ACD. The public-discussion patent clause lists making, using, selling and other acts, including otherwise transferring. The candidate expressly names lending, leasing, keeping and possessing. Identify the specific claim, who owns or controls it, and whether the supplied design causes the infringement. The candidate’s express reference to leasing answers the question about the act; it does not establish claim coverage.

[ACD-1.0 §8.1](ACD-1.0.txt#L306) · [ACD-1.4 §8.1](ACD-1.4.txt#L388).

### Naming the upstream project in a migration guide

A migration guide names the upstream project to identify the source of an example. The public-discussion clause describes nominative reference as unaffected. The candidate identifies §11.1 as the provision that does not restrict that reference. Check that the source statement is accurate. A separate advertising statement that upstream recommends the guide needs its own factual basis; permission to identify a source does not verify a recommendation.

[ACD-1.0 §11.2](ACD-1.0.txt#L421) · [ACD-1.4 §11.2](ACD-1.4.txt#L507).

### A catalogue describes a waiver as effective everywhere

A catalogue labels an artwork as carrying an unconditional worldwide waiver of all moral rights. Section 12.1 has the same wording in the two releases. Both limit the Dedicator’s waiver and agreement not to assert to the extent permitted by the law of each jurisdiction and to Moral Rights in the Work. The catalogue entry should identify the textual undertaking while leaving its effect in a particular jurisdiction open.

[ACD-1.0 §12.1](ACD-1.0.txt#L450) · [ACD-1.4 §12.1](ACD-1.4.txt#L535).

### A cross-border release is said to select the server’s courts

A distributor hosts files in one country for users in several others and asserts that ACD selects the courts at the server’s location. Both versions expressly specify no governing law and no forum. The public-discussion text also describes the intention that the dedication operate under the law of each place of use. The candidate omits that explanation. Neither wording supplies the claimed choice of court; check separately for an agreement between the parties.

[ACD-1.0 §15.7](ACD-1.0.txt#L543) · [ACD-1.4 §15.3](ACD-1.4.txt#L616).

### Following a translation checklist after a version change

A distributor’s checklist points translators to §16.5 for the conditions on using the ACD name. That locator works for the public-discussion text. In the candidate, the translation proviso appears in §16.4 and §16.5 identifies the Steward. Update the locator and check the two visible statements in the distributed rendering: it identifies itself as a translation and says that English prevails. These checks concern distribution of the translation.

[ACD-1.0 §16.5](ACD-1.0.txt#L582) · [ACD-1.4 §16.4](ACD-1.4.txt#L669).

### A museum dedicates its catalogue metadata

A museum names its metadata export in the ACD notice. Each row links to a digital image held elsewhere. Both definitions of Work explicitly include metadata and turn on the material to which the Dedicator applied the instrument. The public-discussion text also says in whole or in part. Its omission in the candidate does not itself add the linked images to the notice. Inspect what the museum actually identified before treating the collection as a single licensed object.

[ACD-1.0 §1.2](ACD-1.0.txt#L43) · [ACD-1.4 §1.3](ACD-1.4.txt#L79).

### An editor selects generated illustrations

An editor selects three generated illustrations for a book and writes the captions herself. Both definitions apply to a part produced wholly or substantially by an automated system and expressly allow for human selection. Selecting an illustration therefore does not, by itself, remove it from this definition. Nor does selecting it classify the separately written caption. This is a question about the defined term, separate from whether copyright subsists.

[ACD-1.0 §1.8](ACD-1.0.txt#L86) · [ACD-1.4 §1.8](ACD-1.4.txt#L117).

### A repairer extracts a separable calibration table

A manufacturer dedicates a firmware image that includes a separable calibration table. A repairer copies only that table into a diagnostic tool. In both texts, §2.1 extends the dedication to every separable part of the Work. Compare the extracted bytes with the identified release. If the repairer instead obtained a different table from a separately supplied service, the firmware notice and §2.1 alone do not establish its coverage.

[ACD-1.0 §2.1](ACD-1.0.txt#L109) · [ACD-1.4 §2.1](ACD-1.4.txt#L140).

### An archive exports one public-domain status for every country

An archive converts an ACD notice on a recording into a single worldwide public-domain flag. In each version the surrender concerns Covered Rights, reaches the extent each jurisdiction permits and places the Work in the public domain where that act has effect. Preserve the notice and version in the export. A recipient assessing public-domain status in two countries still needs to identify the right and whether each country gives effect to surrender.

[ACD-1.0 §3.1](ACD-1.0.txt#L173) · [ACD-1.4 §3.1](ACD-1.4.txt#L205).

### A rights register labels an interest non-transferable

A register says that an interest in a collection cannot be transferred. A reviewer concludes ACD has waived it. In both texts §3.3 asks two narrower questions: does the jurisdiction disallow surrender of this Covered Right, and does it permit waiver? A statement about transfer answers neither by itself. Record the legal basis for each proposition before marking the right waived in the register.

[ACD-1.0 §3.3](ACD-1.0.txt#L184) · [ACD-1.4 §3.3](ACD-1.4.txt#L216).

### A paid evaluation processes a customer’s separate input

A testing service evaluates a model using an ACD benchmark and a customer’s separately supplied prompts. Both versions expressly permit commercial computational use of the Work. The candidate also names the boundary of the Dedicator’s Covered Rights and the patent claims reached by Section 8. Identify the benchmark notice and the terms for the customer’s prompts separately. A single evaluation job supplies no evidence that the benchmark’s Dedicator controlled both inputs.

[ACD-1.0 §6.1](ACD-1.0.txt#L261) · [ACD-1.4 §6.1](ACD-1.4.txt#L333).

### A distributor dedicates only its own plug-in

A company distributes an upstream ACD application and applies ACD to its own plug-in. The public-discussion no-conditions clause speaks of You in respect of the Work. The candidate expressly qualifies that statement for a person acting as a Dedicator. Assess a purported undertaking against the company’s role for the specific component: receiving the application and making a dedication for the plug-in are two different acts.

[ACD-1.0 §10.1](ACD-1.0.txt#L390) · [ACD-1.4 §10.1](ACD-1.4.txt#L471).

### A purchaser requests a change log for a patched binary

A purchaser requests a change log before accepting a patched binary. Both texts expressly dispense with stating that the Work was modified. A reviewer can therefore distinguish two records: the ACD release notice identifies the permission to redistribute, while a purchase order may separately describe what the supplier promised to deliver. The absence of a change log alone establishes no ACD breach.

[ACD-1.0 §10.2](ACD-1.0.txt#L393) · [ACD-1.4 §10.2](ACD-1.4.txt#L475).

### A user reports an injury involving a licensed device

A user alleges injury from a device running ACD software. The public-discussion limitation opens with a general applicable-law qualification. The candidate expressly names death, personal injury, wilful misconduct and gross negligence, qualifying each by whether applicable law permits exclusion. Identify the alleged harm and governing rule before describing the limitation. Naming an injury in the candidate does not itself establish fault, causation or liability.

[ACD-1.0 §14.1](ACD-1.0.txt#L499) · [ACD-1.4 §14.1](ACD-1.4.txt#L585).

### A foundation is described as a person in a review

A foundation reviewing an ACD release encounters a clause referring to a person. The public-discussion construction rule addresses singular and plural wording, examples and references to laws. The candidate adds an express rule that person includes an entity. That resolves a question about the wording in the candidate. Whether the foundation owns the particular right or a representative could act for it still requires evidence.

[ACD-1.0 §15.2](ACD-1.0.txt#L517) · [ACD-1.4 §15.5](ACD-1.4.txt#L622).

### A partner’s mining reservation

An archive includes a partner’s table carrying a mining reservation. The public-discussion text ends its withdrawal and disclaimer with a general limit on the Dedicator’s ability. The candidate expressly addresses another rightsholder exercising its own rights and separates withdrawal from declining to rely on the reservation. Record which party made the signal, which rights it holds, and who proposes to rely on it.

Compare the public-discussion and candidate texts: [1.0 §6.3](ACD-1.0.txt#L275) · [1.4 §6.3](ACD-1.4.txt#L348).

### An output incorporates licensed material

A generated report incorporates a diagram supplied by someone other than the Dedicator. The 1.0 output clause describes an output as unencumbered by the Dedication or the Dedicator’s Covered Rights. The 1.4 clause frames the assurance in terms of enforceable claims and leaves subsistence undecided. Identify the claimant and right before using either formulation to assess reuse of the diagram.

Compare the public-discussion and candidate texts: [1.0 §6.4](ACD-1.0.txt#L280) · [1.4 §6.4](ACD-1.4.txt#L357).

### Reusing an entire catalogue

A publisher extracts an entire catalogue containing independently licensed entries. The public-discussion extraction clause ends after granting repeated, unconditional extraction. The candidate expressly limits that sentence to the Dedicator’s Covered Rights and refers to §2.7. Test the database maker’s rights and rights in individual entries independently when evaluating the publisher’s proposed release.

Compare the public-discussion and candidate texts: [1.0 §7.2](ACD-1.0.txt#L299) · [1.4 §7.2](ACD-1.4.txt#L380).

### An unprotected fact beside a protected illustration

A release combines a measurement and an illustration. Assume no exclusive right subsists in the measurement in the relevant jurisdiction. Version 1.4 expressly ties its existing-freedom statement to that right; its next sentence concerns a subsisting right the Dedication reaches. Specify the material and the right each time instead of treating the status of the measurement as a conclusion about the whole release.

Compare the public-discussion and candidate texts: [1.0 §9.2](ACD-1.0.txt#L369) · [1.4 §9.2](ACD-1.4.txt#L451).

### Tracing a purported termination to its source

A distributor invokes a separate agreement and says ACD permissions have ended. The public-discussion text opens with an unqualified statement about termination. The candidate adds an instrument-specific limit in its first sentence and confines its description of termination provisions to the Work. Ask which instrument and which permission the distributor means before assessing the demand.

Compare the public-discussion and candidate texts: [1.0 §10.4](ACD-1.0.txt#L405) · [1.4 §10.4](ACD-1.4.txt#L487).

### A claim invoking the Dedicator’s own likeness

A Dedicator features in footage alongside another participant. Version 1.0 describes the limits on rights granted and then says the instrument reaches nothing else. The candidate expressly preserves the Dedicator’s own conduct promises in §5, while retaining the exclusion of privacy permissions. Analyse each participant’s asserted right separately from a promise made by the Dedicator.

Compare the public-discussion and candidate texts: [1.0 §11.4](ACD-1.0.txt#L432) · [1.4 §11.4](ACD-1.4.txt#L519).

### An indirect recipient alters an illustration

A recipient receives an illustration through two intermediaries. The public-discussion text describes non-exercise as an alternative where waiver is unavailable and refers to persons receiving the Work from You. The candidate expressly covers indirect receipt and consent as well as non-exercise. Identify the alleged act and the forum before drawing any conclusion about enforceability.

Compare the public-discussion and candidate texts: [1.0 §12.2](ACD-1.0.txt#L453) · [1.4 §12.2](ACD-1.4.txt#L538).

### Using the construction rule in a licence-name dispute

A distributor cites the general rule favouring broad permissions to justify distributing a modified licence text under its original name. Compare the subject of the construction rule in both versions. The candidate expressly scopes the rule to the Work. Identify the permission actually in dispute and read the document-distribution rules in §16 separately.

Compare the public-discussion and candidate texts: [1.0 §15.1](ACD-1.0.txt#L512) · [1.4 §15.1](ACD-1.4.txt#L604).

### A notice naming ACD without a version

An old release contains the words Autonomous Commons Dedication without a number or identifier. The public-discussion notice provision refers to the Dedication by name. The candidate specifies name and version for that route. Recover the release history and any accompanying text before assigning a version in a software inventory.

Compare the public-discussion and candidate texts: [1.0 §16.2](ACD-1.0.txt#L564) · [1.4 §16.2](ACD-1.4.txt#L648).

### A renamed licence retaining the original name

A fork distributes edited terms under a longer title containing Autonomous Commons Dedication. The public-discussion clause names a specific title and identifier. The candidate expressly addresses a name containing the protected name and an identifier containing the protected prefix followed by a digit. A fork that changes the title but keeps the identifier `fork-acd-14` still uses the reserved sequence under §16.4 of version 1.4, which matches without regard to case. If the distributor invokes the Steward exception, §16.5 identifies who holds that role and §16.4 requires checking the proposed number and identifier against earlier texts published by the current or a former Steward, with an exception for identified drafts. A change confined to the software’s own name falls outside these document rules under §16.6.

Compare the public-discussion and candidate texts: [1.0 §16.4](ACD-1.0.txt#L575) · [1.4 §16.4](ACD-1.4.txt#L669) · [1.4 §16.5](ACD-1.4.txt#L691) · [1.4 §16.6](ACD-1.4.txt#L696).
