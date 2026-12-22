---
file: LICENSES/ACD-1.0.objection-map-reasoning.md
audience: OSI license-review / license-discuss participants, licence reviewers, auditors
last-updated: 2026-12-22
clause-numbers: ACD-1.4
reachable-via: ACD-1.0.objection-map.md
canonical-ref: LICENSES/ACD-1.0.objection-map.md (the map; each row id here is a row there)
---

# The full reasoning behind rows of the objection map

Each section below is the whole of the "Where it lands on ACD" cell of the row with the same id in [`ACD-1.0.objection-map.md`](ACD-1.0.objection-map.md), as it stood before that cell was cut to the verdict and the sentences that carry its cost (agenda 106, 2026-12-09). The text is moved unchanged. The verdict in bold is the same in both places. **This is our reasoning, not a reviewer's finding**; the map states which objections land, and this page only shows why we read each one as we do.

### O3

**§8 + §10.2 is that combination**, though neither message addresses ACD. The chain-of-custody cost is real and we admit it. To Berkus's question, what specific use needs this, we can describe one: a work published to be learned from, as this repository is, where a notice condition has no settled way through training. We document one example and cannot show a second, and we have no evidence of adopters exercising the patent rights. Recent permissive approvals (0BSD, BSD-2-Clause-Patent, MIT-0, OSC) each differ from a neighbour by one point, but all four reuse an existing text (`ACD-1.0.gap-measurements.md` §1.137)

### O5

**How an AI-drafted text may be received.** Chestek quoted AFN’s restriction on direct monetisation as the basis for her OSD concern; the “AI slop” judgment before it gives no separate basis, so a text without that restriction can still meet the first reaction. ACD says how it was drafted, and by which model (Claude, an Anthropic model; #319), and asks to be read as text

### O6

**Lands on how ACD is first read.** Atkinson continued with other reasons: the licence is not reusable (it is specific to the submitter’s company and names its products), and its structure is unclear. Before he wrote, Josh Berkus (then committee chair; replying to the submitter from his personal account on 2025-12-29) had cited OSD 6; no decider’s reply to Atkinson’s point about AI drafting is in the archive copy. ACD discloses its drafting. Its [§16.3](ACD-1.4.txt) lets unrelated projects adopt the text, and no company or product is named as a prerequisite for doing so.

### O10

**The §3 + §4 + §4.4 structure itself.** The answer takes four clauses (§2.4, §3, §4, §4.4); §4.4 grants the licence independently of whether §3 is effective. *(2026-11-29: this cell said "§11.3 anticipates it"; neither version's §11.3 is about this question.)* Her message also challenges the consistency of a full-release statement with retained rights. That additional question does not replace the structural question. `ACD-1.0.comparison.md` §1.7 compares the acts, rights and effects of BSD-3-Clause's name-use condition, Apache-2.0 §6 and ACD's retained interests; it does not rank them as stronger or weaker or treat the comparison as resolving the §3 + §4 question. An article on OSI's site named these two parts in 2017: *"disclaim ownership for the jurisdictions where that is possible, and then grant a copyright license that has the same practical effect"*. It is one author's article, not a decision

### O24

**§2.6 is such a clause.** Pamela Chestek answered in the same thread: *"I am in favor of an express statement in the license and agree that the statement should be inbound=outbound"*. §2.6 is inbound=outbound and leaves the rest to project governance. It also makes a contributor a Dedicator as to that Contribution, unless they state otherwise at the time of submission, which asks more than the usual clause *(2026-11-29: matched to the ACD-1.4 text.)*

### O26

**The opening of ACD is read hardest.** An unclear §1 definition propagates wherever clauses use it. In the revised OSCL, Chestek no longer saw a clear grant of a copyright licence. Trace ACD’s defined rights through the acts in [§4.2](ACD-1.4.txt).

### O27

**§1.3 (§1.2 in 1.0) also puts many kinds of material under one text.** The harm he names needs a clause that some of the material cannot justify; ACD's material-specific clauses only remove duties or add permissions (§1.125). That is our reading, and the steward's defence he was answering is not a committee finding. The chair said in 2024 that the area *"needs room to develop"*, which may not happen if OSI dictates *"whether that is a single license for all components or separate licenses"*. His objection is later

### O33

*(Written 2026-12-22 for this row (issue 10584), not moved from the map under agenda 106; the cell in the map is cut from it. Clause numbers in this entry are those of the 1.6 draft (main 8976ec2), not ACD-1.4.)* **Lands on the version to be submitted: the phrase is there eight times, and each place has to be answered.** Chestek wrote of PUWL that [*"The phrase "to the fullest extent permitted by applicable law" is surplusage too; it goes without saying that's the extent to which it can be enforced."*](rounds/2025-10-license-discuss-puwl-chestek-fullest-extent-surplusage-observed.txt#L42-L44) Counted below the dividing line of the 1.6 draft (whitespace collapsed, case ignored), *to the fullest extent the law permits* appears eight times, in one form. What each one limits, and whether Section 2.7 of the draft already reaches it:

| Place in the 1.6 draft | What the phrase limits | In Section 2.7's list? | Why it is there |
| :-- | :-- | :-- | :-- |
| Section 2.7 | Every surrender, grant, permission, waiver, consent, authorisation, withdrawal, disclaimer, limitation and covenant, each *"in its own right, cumulatively, for every jurisdiction"* | It is the list | The general clause; it makes each effect stand alone where another fails |
| Section 5.3 | Estoppel of the Dedicator from saying the Dedication is revocable | No (estoppel is not a covenant: the covenant is the sentence before) | Agenda 108 (T170 (ii)), one form instead of several |
| Section 7.2 | Binding successors, assignees and others who take a right | No | Same |
| Section 7.4 | Reliance by a recipient, as intended beneficiary, on the covenants and undertakings | No | Same (T204 folded into it) |
| Section 8.1 | The capitalised warranty disclaimer | **Yes** (*disclaimer*) | Agenda 94 (T236): where a business supplies the Work with goods or services, a disclaimer with no limit of its own can be read as void as a whole, or as a misleading representation (UK Consumer Rights Act 2015 ss 31 and 47; Australian Consumer Law ss 64 and 29(1)(m)); Section 2.7 is far from the clause |
| Section 8.2 | The capitalised limitation of liability | **Yes** (*limitation*) | Present, in another wording, since ACD-1.0 (its Section 14.1); agenda 108 kept it in the one form |
| Section 10.2 | The Dedicator's adoption of a notice as signature | No | Agenda 108 (T170 (ii)) |
| Section 10.4 | A contributor's adoption of the notice and the submission as signature | No | Same |

Two other phrases do a different job and are not counted: Section 4.2 (*"So far as the law requires acceptance"*, a condition on whether acceptance is needed at all) and Section 9.2 (*"where lawful"*, a condition on where reformation is allowed). The moral-rights waiver Chestek was reading has no qualifier in the 1.6 draft (Section 2.6).

**What approved licences do.** A byte copy of 56 approved texts as SPDX holds them, counted by script on 2026-12-09 ([the copy and the counts](rounds/2026-12-09-approved-licences-evidence-scope-and-extent-of-law-spdx-snapshot.txt#L70-L109)): 22 of the 56 limit a provision by what the law permits, 33 times in all, **at most three times and in at most two forms in one text**, each at the provision it limits; none gathers the limit in one general clause. GPL-3.0 places it at the warranty disclaimer ([Section 15](rounds/2026-12-09-approved-licences-evidence-scope-and-extent-of-law-spdx-snapshot.txt#L44-L44)) and at the limitation of liability ([Section 16](rounds/2026-12-09-approved-licences-evidence-scope-and-extent-of-law-spdx-snapshot.txt#L48-L48)), GPL-2.0 in the same two places — **where Sections 8.1 and 8.2 of the draft put it.** That answers the two places Section 2.7 already reaches: approved text keeps the limit at the disclaimer even though it would go without saying.

**What does not go away, at the same weight.** (1) Eight is outside the range of the 56: the highest count there is three, and GPL-3.0, whose length (5,644 words) is the cap the 1.6 draft is held to, has two. (2) Section 2.7 is a general clause carrying the phrase, a form none of the 56 uses, and the phrase is then repeated at two places that Section 2.7's own list names. Read by Chestek's rule (*"every word is necessary and meaningful"*, 2026-06-08), a reviewer can ask what Section 2.7's phrase adds where the clause itself carries one, or what the phrase at Sections 8.1 and 8.2 adds where Section 2.7 applies; our answer is consumer law at the clause, not a difference in effect. (3) The reasons for the four places outside Section 2.7's list (estoppel, binding, reliance, signature) are ours, written in the trial drafts; no reviewer has accepted them. (4) The 56 are not all 141 approved licences, and a text with more occurrences may be among the rest.

**This entry does not establish** that eight occurrences will be accepted, or that the objection will not be raised. ACD-1.4, the frozen text, has the phrase nine times (`ACD-1.0.against-2.md` #337); the answers above are for the 1.6 draft, which is not the version yet submitted.

### O34

**ACD has no upgrade clause**, and a new version does not reach a work already dedicated. Rosen answered the same distrust of one person with section 16 of AFL and OSL, which §16.4 resembles. Kuhn also says OSI should consider *"who the license steward is"*, and [§16.5](ACD-1.4.txt) provides for assignment, but no successor is named

### O35

**The outcome to prepare for, and it is not a rejection.** The two parts are joined by *and*, and the hold lifts if *"one or more projects begin using this license or express an interest in doing so"*. A lack of shared wording does not establish that ACD is not a close variant in its grants, conditions or legal effect. The patent combination in the first table is the substantive gap offered for review; whether the difference is sufficient remains for OSI. It has one use, this repository, which is the steward's own. The OSC License was approved on use its submitter's client had planned, but Piana in 2026 (*"not having an active project"*) points the other way. Non-use alone has not been a ground: the Committee wrote in its rationale for MIT-0 (2020) that it is *"not a basis for rejection that the OSI has applied in the past"*

### O38

**§1.3 (§1.2 in 1.0) lists audiovisual material, and expressly includes software: both source and object [code](ACD-1.4.txt).** The Committee stated a test for CERN-OHL in 2021: *"they are written such that they can be used for software, so they are appropriate for the OSI's review"*, though software was not their primary use. In 2024 OSI's Executive Director said review may reach *"non-software artifacts like datasets, documentation, and model parameters"*. Mulan's definition had no software in it. ACD's list is wider than CERN's, and the list cannot be narrowed without losing non-code assets

### O42

**The form ACD takes.** §8.1 goes straight from the Dedicator to You, depends on no copyright licence (§2.4), and does not travel with a copy or a notice (§2.3, §10.2). It reaches what is derived from the Work where the infringement is caused by subject matter contained in the Work as made available by the Dedicator, not what someone reinvents or adds. *(2026-11-29: matched to the ACD-1.4 text.)* No review has tested this form

### O44

**§8.5 reaches an affiliate's patent only if the Dedicator controls it** —— that is, can license it without breaching an obligation to, or incurring a payment to, another person; separate ownership alone does not settle [control](ACD-1.4.txt) under this definition, but a separate owner that withholds that power puts the patent outside. *(2026-11-29: matched to the ACD-1.4 text.)* Apache-2.0 counts affiliates in its Legal Entity, so ACD is narrower here; UPL-1.0, BlueOak-1.0.0 and BSD-2-Clause-Patent do not reach affiliates either

### O62

**ACD asks for no assent (§2.3), so where this holds its disclaimers may not bind.** The cost falls on the Dedicator, as for every approved licence that asks for no assent. Where applicable law does not permit a liability to be excluded, Section 14.2 limits it to the greatest extent that law permits. Whether a warranty disclaimer binds without assent remains a separate question for local counsel

### O63

**Approval is a floor, not a place on an adopter's list.** ACD asks to be judged against the OSD and is on no downstream list we know of, so each adopter would review it under its own policy (B2). The dedication type itself is already on at least one foundation's accepted list (`review-readings.md` §1.181)

### O64

**Lands in part.** ACD has one recorded adoption (B2), no demonstrated community answering this concern, and no legal review (B1). The statement names a combination of concerns; it does not make legal soundness the sole approval criterion. It names *obvious* problems, not the absence of review. MirOS was approved the next year without a community (`review-readings.md` §1.182). Explanation corrected 2026-12-01

### O66

**Lands in part.** 0BSD plus a patent grant and a note on machine learning would do most of what ACD does. The additional text still needs legal review; SPDX representation does not require a listed exception in every format (see `REVIEWERS.md`, which cites SPDX 2.3.1 Annex D.4.4: the machine-readable form need not wait for exception-list registration). Scanner support is a separate, unmeasured question

### O67

**Mostly answered.** [§10.2](ACD-1.4.txt) expressly permits recipients to omit notices. The committee weighed it and approved 0BSD (2015, noting CC0 has it too), and in 2020 named the property and approved MIT-0 because *"no one raised a substantive objection"*. Earlier, the chair recommended Boost, which drops the notice from binaries (Russ Nelson, 2008-01-09: *"Recommend: Approval"*), and in 2015 the chair answered the provenance objection: *"I don't actually think this is a problem, in practice"* (`review-readings-6.md` §1.458). No board policy was ever adopted, so a prominent instrument could still be the first to raise it

### O70

**Lands in part, on a different word.** In ACD-1.4 *"term"* is used for how long the Covered Rights subsist (§3.2), once as *"contractual term"* in the list of what may be a Reservation (§1.10), and in §2.2's *"impose any further term, condition, or restriction"*; none is a duration of the licence. *(2026-11-29: matched to the ACD-1.4 text.)* The nearer target is *"perpetual"* in §4.1 and §8.1, the stated duration of the copyright and patent grants. He added that the point was *"not probably something relevant to the approval of the license"*, and Apache-2.0 carries the same word

### O72

**Lands in part.** No law gives a separate right in training; ACD-1.4 §6.1 names Computational Use because, where no text-and-data-mining exception applies, training involves reproduction and extraction that copyright and database rights reach. Naming it can still be read as implying that a separate permission is needed, and the answer belongs in the clause-by-clause notes and the FAQ rather than in the licence; the answer is now in the row for Section 2.2 of [`ACD-1.5.clause-reference.md`](ACD-1.5.clause-reference.md) (in Japanese)

### O87

*(Written 2026-12-21 for this row (issue 10139), not moved from the map under agenda 106; the cell in the map is cut from it.)* **B2 and B10 from the deciding side.** Berkus wrote it to a submitter who proposed to split the space between the existing permissive, weak-copyleft, copyleft and network-copyleft licences more finely; it does not discuss dedications, where the approved choices are few. The objection has two halves, and ACD answers them in different places. To "there is no point in writing your own license", the answer is the gap in register B10: no approved text carries a patent grant beyond the work with no condition and no termination provision (ACD-1.4 §8.4, §8.2), and [`ACD-OSI-BOTTLENECKS-B10.md`](ACD-OSI-BOTTLENECKS-B10.md) tests that claim against the approved texts that come nearest (BlueOak-1.0.0, CERN-OHL-P, UPL-1.0, Apache-2.0, BSD-2-Clause-Patent, and 0BSD, MIT and MIT-0 with an implied grant). To his question the same day, whether the submitter had examined all the approved licences, the dossier has set the claim against all 141 approved texts ([`ACD-1.0.gap-census.md`](ACD-1.0.gap-census.md)). To "strange unfamiliar licenses discourage adoption", the answer is that ACD does not ask anyone to use it whom an approved text serves: [`ADOPTING.md`](ADOPTING.md), under *When something else is better*, sends ordinary software with no patents, no text-and-data-mining opt-out and no doubt about authorship to 0BSD or MIT-0, and a need for an express patent grant with one notice condition to BlueOak-1.0.0, UPL-1.0 or BSD-2-Clause-Patent. When a reviewer raises it, point to B10 and to that section of `ADOPTING.md`, and do not claim adoption that does not exist: the only user known to us is this repository (B2). The cost does not go away. ACD is a new and unfamiliar text with one adopter, and a reviewer can say exactly this of it. The comparison with 141 texts is our own measure, and a reviewer need not accept that the difference is material (B10). Berkus himself, on 2026-02-13, told another submitter to adopt an already approved licence on non-proliferation grounds (B10), and on the KLLSD licence in 2010 he also asked whether an attorney had advised on the drafting; no lawyer drafted or reviewed ACD (B1).

### O88

*(Written 2026-12-22 for this row (issue 10143), not moved from the map under agenda 106; the cell in the map is cut from it.)* **Lands on the 1.6 draft's Section 2.3 time limit.** Behlendorf asked, in the negative, whether a licence that made recipients work out [*"who the employers of contributors are, and whether the contributions were on the clock or off"*](rounds/2007-05-license-discuss-ecl-1-0-behlendorf-patent-scope-burden-recipients-observed.txt#L31-L32) merited approval. The 1.6 draft's Section 2.3, where the Dedicator applies the Dedication only as Section 10.4 states, fixes the material a Contribution is combined with as that material *"taken as it stood when that Contribution was first included in it"*, so a recipient has to know when each contribution went in. When a reviewer raises it, the answer has three parts. (1) The deciding side has named this type as acceptable: Pamela Chestek wrote in the review of MGB 1.0 that [*"The OSI will accept a patent grant that is limited to only the claims that are necessarily infringed by the patentee's contribution (alone or in combination with the preexisting software) and temporally limited to only what was granted at the time of the contribution."*](rounds/2025-02-license-review-mgb-chestek-combination-temporal-limit-observed.txt#L87-L90) (2025-02-14; `review-readings-8.md` §1.524). (2) Approved texts use the same limit: CPL 1.0 as submitted in 2001, [*"if, at the time the Contribution is added by the Contributor, such addition of the Contribution causes such combination to be covered by the Licensed Patents"*](rounds/2001-01-license-discuss-cpl-ibm-text-combination-at-time-added-observed.txt#L81-L81), and BSD+Patent, [*"if, at the time the Contribution is added, such addition causes such combination to be necessarily infringed"*](rounds/2017-03-license-review-bsd-patent-smith-brackets-removed-hereafter-acquired-observed.txt#L41-L41), whose approval Richard Fontana recommended on 2017-03-31, [*"I recommend that the OSI approve this license."*](rounds/2011-to-2017-license-lists-cc0-patents-and-bsd-patent-cited-observed-2of2.txt#L70-L70) (`review-readings-8.md` §1.533, type (B)). (3) The burden he named lies outside any repository: an employer and working hours are not recorded with the code, while the time a contribution was included is usually in the version-control history. Agenda 124 chose the limit so that later changes by others cannot widen one contributor's patent licence.

**Converse, at the same weight.** (1) Chestek signed *"(in my personal capacity)"*, and her sentence gives an example of what will be accepted; it does not say a broader or a differently limited grant will not be. Her example is also narrower than ACD on another axis: it reaches claims *"necessarily infringed"* by the contribution alone or with the preexisting software, while the 1.6 draft's Section 2.3(a) reaches infringement by subject matter combined with material with which the Work is *"designed, documented, or reasonably expected to be used"*. The time limit alone does not make ACD her example. (2) The CPL copy is the text posted to `license-discuss`, not checked byte for byte against the approved version; the BSD-2-Clause-Patent text on the SPDX list was compared with Smith's 2017-03-14 text in `review-readings-8.md` (the follow-up check of 2026-12-08). EPL-2.0 is seen here only in Weinstock's quotation, and he read that wording as applying [only when the contribution adds the last element](rounds/2023-03-license-discuss-apache-scope-weinstock-situations-abc-observed.txt#L31-L31), which shows the time-of-addition form can be read narrowly. (3) The thread in which Behlendorf wrote was a request for approval of the Educational Community License, and ECL-2.0 is among the 141 approved texts (`gap-census.md`); whether the approved text kept the limit by employer that he objected to is not checked in this session. (4) Where no history is kept, or a contribution was included more than once, the recipient bears the question, and nothing here removes that cost.

**This entry does not establish** that the time limit will be accepted in ACD's review, or that the objection will not be raised.

### O92

*(Written 2026-12-21 for this row (issue 10137), not moved from the map under agenda 106; the cell in the map is cut from it.)* **Lands on ACD's machine-learning terms (B15).** CERN-OHL and the IPA Font Licence were approved despite it. The terms are there because what ACD adds over approved texts acts on those things (ACD-1.4 §6.1, §6.4, §8.4); the answer is the definition in §1.7, not a claim that the category is settled. ACD-1.4's Section 1.7 defines Computational Use as automated processing of the Work, names training, fine-tuning, evaluation, alignment and distillation of a machine learning model among it, and includes the making, distribution and use of any model, parameter set, weight, embedding, output or other data that results. Section 6.1 permits that use expressly, Section 6.4 says that, to the fullest extent the law permits, no enforceable claim arises against a recipient in respect of what results from it, and Section 8.4 grants a patent licence to make, use and transfer what results; register B10 finds that no approved text carries a patent grant beyond the work with no condition and no termination provision. A text that left the terms out would leave those three effects with nothing to act on. When a reviewer asks, the answer is to point to those clauses and §1.7, and to say that OSI's review has not settled how far models and their outputs are in scope (B15). Both objections were made on licences that were approved, and Tiemann's sentence predicted a slower review, not a refusal. The cost does not go away. Reviewers who read ACD as software lawyers may find the terms unfamiliar, the list in §1.7 is long, and naming models may be where a reviewer starts to ask whether ACD is still a software licence (Piana 2026-08-31, B15). No one close to the decision has supported a patent reach to a model or its output (#305), so pointing to Section 8.4 explains the terms without answering that objection.
