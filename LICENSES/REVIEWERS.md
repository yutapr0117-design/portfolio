---
file: LICENSES/REVIEWERS.md
audience: OSI license-discuss / license-review participants, licence reviewers, anyone arriving from the mailing list
last-updated: 2026-12-30
clause-numbers: ACD-1.4
canonical-ref: LICENSES/ACD-1.0.txt (the text posted) / LICENSES/ACD-1.4.txt (to be submitted) / LICENSES/ACD-1.6.txt (applied since 2026-12-25; not for submission) / LICENSES/FROZEN.md (freeze + venue, single source) / LICENSES/rounds/2026-08-26-license-discuss-sent.txt (what was actually sent) / LICENSES/ACD-1.0.submission.md (the packet prepared for license-review)
---

# Reviewing ACD — start here

## The short path, and what it costs you

**You are a volunteer. Nothing here is required reading.** Measured 2026-12-28, the analysis in
this directory — everything except `rounds/` — is **1,356,399 words**, **231 times the licence** (re-measured by `sync_stated_counts.py`), and
more, because Japanese is not space-delimited. `rounds/` holds the primary
sources verbatim so that most quotations can be checked (the [objection map](ACD-1.0.objection-map.md) lists its exceptions); **nobody
is asked to read it.** The whole of it exists so that a claim we make can be checked, **not so
that it must be**. *(Re-measure: `git ls-files -z LICENSES ':!LICENSES/rounds' | xargs -0 cat | python3 -c "import sys; print(len(sys.stdin.read().split()))"`. `wc -w` gives about 2% more, because it splits the Japanese text differently.)*

**If you read three things, you will have checked the parts that decide the question:**

| | words | why |
| :-- | --: | :-- |
| [`ACD-1.4.txt`](ACD-1.4.txt) | **5,879** | the licence that would be submitted. Nothing outside it fixes it. **No project applies it now** (see #4 below). [`ACD-1.0.txt`](ACD-1.0.txt) (4,896 words) is the text posted to `license-discuss` on 2026-08-26 and the base of [`REDLINE-1.0-TO-1.4.txt`](REDLINE-1.0-TO-1.4.txt), which shows every changed word |
| the two facts **#1 and #4** in [`ACD-1.0.against.md`](ACD-1.0.against.md) | ~220 | **no lawyer has read this text**, and **the only project known to have applied any version is the author's**. These are the strongest points against it. Neither is one of the eight published criteria, and the Licensing Committee's chair has called legal review *"not a blocker"*, but a reviewer may weigh both |
| [`ACD-1.0.objection-map.md`](ACD-1.0.objection-map.md) | **13,482** | every objection we found on these lists in 24 months, and whether it lands. The first table is the part that counts |

**≈ 19,580 words** *(`wc -w`, 2026-12-30.)* **What you give up by stopping there**: the clause-by-clause reasoning, the
jurisdiction analysis, and the archive measurements — **all of which are evidence for claims,
not claims themselves.** The four commands below check the licence text without trusting any
of it.

---

This page is in English because the discussion is. Most of the supporting analysis in this
directory is written in Japanese; this page tells you what each document contains so you can
decide what is worth translating, and gives you the commands to check the claims yourself.

## In one screen

- **What it is.** A dedication of copyright and neighbouring rights to the public, **plus a
  licence granted independently of it** (§4.4), for works meant to be learned from.
- **Why it should be approved.** OSI's own FAQ says of the public domain that it is
  *"still not a license"*, and that the *"most serious"* concern raised about CC0 had to do with its patent exclusion.
  An article on OSI's site (2017; one author) described *"a solution"*: *"disclaim ownership for the jurisdictions where
  that is possible, and then grant a copyright license"*. Its example, CC0, *"remains unapproved"*, and it finds
  MIT *"probably safer"*. ACD has both parts (§3, §4), with a licence
  granted worldwide, and licenses the Dedicator's patents (§8). Absence of recipient conditions
  (§10.1) does not establish OSD compliance.
- **The gap it claims.** **No OSI-approved instrument grants all three of these
  at once**: (i) a **patent licence reaching models and outputs whose feature comes from the Work** (§8.4); (ii) **no condition on you as a recipient** (§10.1); and (iii) **no way for the
  Dedicator to end that patent licence under the Dedication** (§8.2).
  **Naming the EU sui generis database right with its own verbs (§7.2) differs in what is stated, not in
  what an unrestricted permission may already reach, so it is not one of the three.**
- **Measured over 149 texts.** Of the **141 licences
  SPDX marks OSI-approved, exactly three impose no condition on the licensee**
  (**0BSD, MIT-0 and the Unlicense**), and **none says** *patent*. Four grant patents beyond the work, three on the work with looser limits; **all seven carry a condition**. Eight more, only on OSI's page, change nothing (five read through a tool)
  ([`ACD-1.0.gap-measurements.md`](ACD-1.0.gap-measurements.md) §1.97, §1.133).
- **What this does not claim:** that existing licences forbid training. MIT's *"deal in the
  Software without restriction"* may well reach these rights. §6.1, §7 and §9 state expressly what a broad permission may already
  give, so **they are not grounds of uniqueness** (§1.134).
- **Nearest approved licences.** In effect, the Unlicense, MIT-0 and 0BSD (and CC0,
  which is **not** OSI-approved); in patent terms, UPL-1.0, BlueOak-1.0.0 and
  BSD-2-Clause-Patent, which grant patents but ask for a notice (BlueOak also
  [agreement to its rules](rounds/2023-11-to-2024-01-license-review-blue-oak-approval-observed.txt#L339)).
  **Against those ACD adds less**: no such terms, and a grant naming models and outputs (§8.4);
  for training alone BlueOak's can be wider ([`gap-measurements.md`](ACD-1.0.gap-measurements.md) §1.133, §1.135).
- **The three weaknesses, first.** **No lawyer has read it**; **nobody applies
  ACD-1.4** (this repository uses 1.6); and **it is long**: its terms run longer than GPL-3.0's, a length a Committee
  member has held, with other faults, against another licence. None is repaired here. The first two are not published
  criteria: the chair called legal review *"not a blocker"*, and a Committee rationale (2020) calls
  non-use *"not a basis for rejection that the OSI has applied in the past"*.
- **Anyone can adopt it** for material they hold or may hold rights in (§16.3).
- **If you read one more thing**, read [`ACD-1.0.objection-map.md`](ACD-1.0.objection-map.md).

## The new language, next to the nearest approved text

*"It would probably be better for you to put up the language you think is innovative and we can
discuss those pieces."* (Bruce Perens, `license-discuss`, 2026-01-21, to the author of another
licence.) Each row tests one part of the claim for **[ACD-1.4](ACD-1.4.txt)**,
the submission target. A single approved licence matching **all three** would disprove that claim.

| ACD-1.4 | Nearest approved text | The difference |
| :-- | :-- | :-- |
| §8.4: *"grants You a licence on the terms of Section 8.1 to put the Work to Computational Use and to make, have made, use, offer, sell, lend, lease, import, export, keep, possess, and otherwise practise or transfer any model, parameter set, weight, embedding, output, or other data, in each case resulting from Computational Use of the Work"* For a resulting model, the infringing feature must come at least partly from the Work’s content. A feature the Work teaches or embodies qualifies on that point. §8.1 alone governs features added to the Work itself. The Dedicator must own or control the claim (§8.5). | UPL-1.0, one of the four approved licences whose patent grant names subject matter beyond the work ([`gap-measurements.md`](ACD-1.0.gap-measurements.md) §1.133), extends it to *"(ii) the Larger Works (as defined below)"*: *"(b) any piece of software and/or hardware listed in the lrgrwrks.txt file if one is included with the Software"* | Under UPL’s Larger Works provision the licensors must contribute the Software to the listed work. [Oracle’s UPL page](https://opensource.oracle.com/licenses/upl/index.html) says a listing may cover future versions (we hold no copy of that page, so this is unverified here). ACD §8.4 needs no listing. [UPL’s notice condition](https://opensource.org/license/UPL-1.0) covers copies or substantial portions of the Software. Listing a model alone does not establish that its weights contain either. |
| §10.1 of ACD-1.4: *"This Dedication imposes no condition, obligation, restriction, or requirement upon You in respect of the Work, other than in Your capacity as a Dedicator."* The closing words keep the promises a person makes as a Dedicator (§5, and for a Dedicator who includes excluded material or causes it to be included, §2.6's undertaking to identify it); none of them is a condition on using the Work | 0BSD: *"Permission to use, copy, modify, and/or distribute this software for any purpose with or without fee is hereby granted."* | **Nothing, in this sentence alone** — 0BSD is as unconditional. What is new is the pairing with the patent grant above: none of the three approved licences without a condition contains the word *patent* (§1.97) |
| §8.2: the patent licences are *"not terminable by the Dedicator under this Dedication on any ground"*. §10.4 also rules out automatic termination under the Dedication. | [CERN-OHL-P-2.0](https://opensource.org/license/cern-ohl-p-2.0) §6.1 allows for termination by the Licensor for cause as an exception to the patent grant’s irrevocability. Under §6.2, starting certain proceedings automatically ends all rights granted to You under that licence. | Assume the model qualifies as a Product (§1.4) and the claim meets §6.1. When conveying the model, You must ensure recipients can access applicable Notices (§4). If You seek a declaration that a patent licensed to You is invalid, §6.2 applies even without an infringement allegation. Under ACD §§8.2 and 10.4 that filing ends no permission. Patent expiry is separate. The converse: ACD keeps no deterrent; a recipient who sues the Dedicator keeps every permission (`ACD-1.0.against-3.md` #46, `ACD-1.0.against.md` #174). |

**Outside the claim — database rights.** ACD-1.4 §7.2 states *"You may extract and re-utilise the whole or any substantial part of the contents of the Work, repeatedly and systematically, without limit and without condition, so far as the Covered Rights of the Dedicator are concerned (Section 2.7)"*.
We found no approved licence that names this right. CC0 1.0, which is **not** OSI-approved, lists *"database rights (such as those arising under Directive 96/9/EC"* among the rights it waives.
An unrestricted permission may already reach this right. ACD-1.4 uses the Directive's own verbs. The right exists in the EU and the UK; the United States has no EU-style general sui generis database right, so there §7 has no such right to reach, and copyright in a compilation falls to §§3–6. Original selection, coordination or arrangement may be protected separately from copyright in individual contents; facts are not protected as such. Other independently applicable rights or claims are not thereby excluded ([U.S. Copyright Office, Automated Databases](https://www.copyright.gov/register/tx-databases.html)). Japan also protects "limited-provision data" under its Unfair Competition Prevention Act (Art. 2(7)); whether §1.5 / §7.1 reach it is not settled here.

**The defined terms.** *Work*, *You* and *Contribution* are Apache-2.0's words; *Moral Rights* is
one of CC0's listed rights; *the Steward* follows EPL's *Agreement Steward*; *Reservation* is tied to Article 4(3) of
Directive (EU) 2019/790. *Dedicator* plays the part of CC0's *Affirmer*: it surrenders rights (§3) and also licenses
them (§4, granted independently and not as a fallback) and its patents (§8). *Licensor* would
name only the second role. *Dedication* is CC0's
word. *Covered Rights* is ours: MPL's *Covered* names software, ours names the rights, so that one
term reaches copyright, neighbouring and database rights together. *Computational Use* and
*Machine-Generated Material* are new, and name what ACD adds.

**Why a new licence at all.** Bruce Perens wrote to submitters in 2018, as a personal view and not
an OSI rule, that licences *"duplicative of other licenses in their effect should not be accepted
any longer, unless it's to meet new developments in case law or solve an obvious legal deficit."*
ACD's claim is that it is not duplicative (the table above); these two exceptions are a second
line, not the claim itself. The deficit is the one OSI's FAQ calls CC0's most
serious concern: a dedication that withholds patents (ACD answers it with the patent licence in §8). The development is training on works
and the reservations made against it: in December 2025 the Hamburg Higher Regional Court held,
according to its press release, that an image agency's reservation against text and data mining
could be attributed to the rightsholder but failed for want of a machine-readable form (*Kneschke
v. LAION*). An AI examination of a third-party reproduction of the judgment on 1 December 2026
qualifies this: machine readability was not substantiated for the use in the second half of 2021,
and the requirement was technology-neutral. It does not establish that natural-language
reservations are invalid now or in future ([source record §9a(9)](ACD-1.0.jurisdictions-sources.md#L263-L269)).
The option to reserve rights comes from legislation. The dispute illustrates its use. The original
record relied on the court's press release; the later AI examination does not establish that the submitter or counsel has read the judgment. §10.1's absence of conditions matches 0BSD's in effect; and the same
message says *"If you have not made use of an attorney in drafting your license, you are very
unlikely to understand how the courts would actually execute your license."* No lawyer drafted
this one.

**A later “no training” signal.** Suppose a crawler sees those words on a file released under ACD-1.4.
Whose rights does that signal concern? [§6.1](ACD-1.4.txt#L333-L336) permits training within the grant.
Under [§§6.2–6.3](ACD-1.4.txt#L338-L355), readers are to disregard the signal as a reservation of the Dedicator's
rights, whoever placed it. The Dedicator disclaims reliance on it and withdraws it to the extent it can.
Whether withdrawal in advance works remains open. The Dedicator cannot withdraw another owner's
reservation of that owner's rights. If the Dedicator makes access to the copy conditional on a
promise to forgo training, [§5.2(b)](ACD-1.4.txt#L280-L293) bars imposing that obligation on the recipient.
[ACD-1.6 §3.1](ACD-1.6.txt#L269-L276) adds an express promise to make no Reservation identifying
the Work. ACD-1.4 has no such express promise ([E113](ACD-1.0.errata-2.md#L70)).

**One definition a reader may misread.** In ACD-1.4, §1.7 defines *Computational Use* to include
*"the making, distribution, and use of any model, parameter set, weight, embedding, output, or other
data that results from that processing"* (ACD-1.0 to 1.3 end the list at *"or output"*; quotation corrected 2026-11-27 —
it had carried the wording of a pre-freeze draft of 1.4). That defines acts so that §6.1 can permit them; it does not say outputs are
derivative works. §6.4 of ACD-1.4, in a sentence that opens *"To the fullest extent the law permits"*: *"You owe nothing under this Dedication in respect of any of them"*, and
*"Whether a right subsists in any such thing is not decided here and does not need to be."* A
licence that deems outputs derivative and puts its terms on them (TRPL, `license-discuss`
2025-12) runs the other way.



### Scope boundary: what the text grants, and what review still decides

The following is a reading aid, not an OSD determination or a legal opinion. It keeps four questions separate: what the Dedicator's text says, what rights the Dedicator does not hold, what follows from a Result, and what OSI must decide. The OSI [License Review Process](https://opensource.org/licenses/review-process) says that a new license must meet the OSD and its eight additional standards; the [OSD](https://opensource.org/osd) remains the source for those criteria.

| Surface | What ACD-1.4 says | What ACD-1.4 does not say | Review boundary |
| :-- | :-- | :-- | :-- |
| Work: code and non-code material | Section 1.3 defines the Work broadly, including source and object code, documentation, data, metadata and audiovisual material. Sections 3–4 operate only on rights the Dedicator can surrender or license. | A notice does not transfer a third party's copyright, database right, Moral Right, privacy right or patent. | The breadth of the definition is a design choice to be examined under the OSD; it is not a finding that every listed material is software. |
| Computational Use and Result | Sections 6.1 and 6.4 address automated processing and the making, distribution and use of a Result. Section 6.4 expressly leaves the existence of rights in a Result undecided. | Naming a model, weight, embedding or output does not declare it a derivative work, does not transfer a third party's rights, and does not settle whether a right subsists. | A reviewer still decides whether every application of the license meets the OSD and the new-license standards. |
| Patent claims | Section 8.4 names acts involving a model, parameter set, weight, embedding, output or other data resulting from Computational Use, subject to Section 8.1. Section 8.5 limits the grant to claims the Dedicator owns or controls. | Section 8 cannot license a patent held by another person, and the list of subject matter is not proof that a feature came from the Work or that a patent exists. | The patent-gap comparison is evidence for review, not an approval result and not a warranty of patent coverage. |
| External inputs and tools | The text can operate on the Dedicator's Work and the rights that person holds or controls. | A third-party dataset, library, model, tool or output is not covered merely because it was processed together with the Work. | A concrete adoption must identify separate rights and facts instead of treating the ACD notice as a clearance for the whole pipeline. |

**Normal and counterexample checks.** If a Dedicator owns the code and data placed in the Work, and a model is trained on that Work, the table directs the reader to §§6.1 and 6.4 for the computational use and to §8.4/§8.5 for the Dedicator's patent position. If the training run also uses a third-party dataset or tool, the ACD grant does not answer that third party's rights. If an output may have an independent right, §6.4 deliberately does not classify it. These examples clarify the boundary; they do not assert OSD compliance, OSI approval, legal clearance, or adoption.

**Why not an approved licence plus an additional permission?** Shuji Sado asked a submitter in
2026 for *"a brief explanation of why existing OSI-approved licenses plus additional
permissions/exceptions or guidance cannot achieve the same goals"*. For the patent grant, the
honest answer is that they could: an additional permission can grant a patent licence of any
reach, §8.4's included, and 0BSD plus a few hundred words would carry the first row of the table
above. The machine-readable form need not wait for exception-list registration: [SPDX 2.3.1,
Annex D.4.4](https://spdx.github.io/spdx-spec/v2.3.1/SPDX-license-expressions/#d44-exception-with-operator)
uses a listed exception with `WITH`, and directs an unlisted exception to a single `LicenseRef`
representing the combined terms. That still leaves a custom set of terms to identify and explain,
and the additional permission would itself be new, unreviewed legal text. Registration and a
particular scanner's recognition are separate questions; neither is guaranteed here. The approved precedent went the other way:
BSD-2-Clause-Patent was submitted as *"a simple permissive license that is compatible with the
GNU General Public License (GPL), version 2, but which also has an express patent grant
included"* and approved in 2017 as a licence of its own; we found no post in that thread asking
for BSD-2-Clause plus an exception instead (its stated reason was GPLv2 compatibility, which is
not ours). The rest of ACD — the surrender (§3), the covenants (§5), moral rights (§12) — is not
what the gap claim rests on; putting it in one instrument is a choice of form, not a claim of
difference. The question is being asked now, and a 2017 precedent may weigh less than it; and a short exception is easier to review than a long licence, which argues the other way.
([`ACD-OSI-BOTTLENECKS-B10.md`](ACD-OSI-BOTTLENECKS-B10.md), H1-g.)


## Which text you are looking at

**Three versions, kept apart.** ACD-1.5 rewrites ACD-1.4 in fewer words (3,479 words and 52 clauses, against 5,879 and 80, counted below the separator line); this repository applied it from 2026-12-04 to 2026-12-25, and since 2026-12-25 this repository applies ACD-1.6. The version to be submitted is planned to be a later version that builds on it (ACD-1.8 since 2026-12-28, agenda 199; before that 1.7 or 1.8, and until 2026-12-21 1.6 or 1.7), after the revision of OSI's Code of Conduct that OSI's moderators announced on 2026-09-09 (*"to better reflect the use of AI"*). The two Code of Conduct pages changed on 2026-12-09, in wording only (*members* became *participants*), and still say nothing about AI ([copy](rounds/2026-12-10-osi-code-of-conduct-both-pages-2026-12-09-revision-snapshot.txt), `review-readings-9.md` §1.541). Two readings stand, and the page decides neither: this is a separate edit and the announced AI update is still to come, or the update is finished and no new rule on AI was set. It is not evidence that the owner's condition (submit after the rule change, carrying it in) is met. Until then ACD-1.4 remains the version to be submitted. **ACD-1.8 has no frozen text yet, and its working draft is not text to review.** The order set on 2026-12-28 is: the 1.7 draft, held unchanged since 2026-12-27, is read once at its gate, on 2027-01-03 at the earliest, and what that reading finds is carried into 1.8; 1.8 goes through a gate of the same form, is frozen and is applied here; the owner posts its new words to `license-discuss` for at least 30 days before anything goes to `license-review`. If 1.8 fails its gate, or OSI's update or a reply the owner is waiting for calls for other words, the next number is 1.9. If the time to submit comes before 1.8 is frozen, whether to submit ACD-1.4 is decided then. Other side: this is the third change of plan since ACD-1.4 was fixed on 2026-11-23, and a reviewer may read it as a text that has not settled (`against-2.md` #320). ACD-1.6 was read once at its gate, on 2026-12-25, did not pass ([`ACD-1.6-GATE.md`](ACD-1.6-GATE.md), in Japanese), and was then frozen as a version to apply, not to submit, as had been decided before the reading; the 1.7 draft starts as its copy (agendas 136 and 166). The shorter length of ACD-1.5 has not carried over to that later version so far. ACD-1.6 has 5,395 words and 55 clauses, counted the same way, against 3,479 and 52 for ACD-1.5 and 5,879 and 80 for ACD-1.4: words were added to it to close rows of the legal-holes register ([`ACD-1.6-LEGAL-HOLES.md`](ACD-1.6-LEGAL-HOLES.md), in Japanese). Since 2026-12-13 a word limit caps the draft at 5,644 words, the length of GPL-3.0 counted from its title, and a gap that cannot be closed within it is disclosed in the errata of the version fixed instead (agenda 114); the limit was not derived from the gaps, and it does not answer the point about sentence length. Measured on 2026-12-25 on the frozen texts with the sentence splitter of `measure_clause_clarity.py`, ACD-1.6's sentences are shorter than ACD-1.4's on the mean (25.6 words against 28.9), the median (21 against 25) and the share over 45 words (12.0% against 14.7%), and longer than ACD-1.4's on the longest (110 words against 93); ACD-1.5 has 22.8 words, 6.0% and 58 (register B3, `against-2.md` #329). Other side: each added passage was adopted to close a reading that the shorter text left open, and splitting the longest sentences can open new readings (B3). At a gate on 2026-12-04 ([`ACD-1.5-GATE.md`](ACD-1.5-GATE.md)), one of two readers found two differences in effect from ACD-1.4 that the list of changes names but whose effect it does not state; they are recorded, with the list's other inaccuracies, as errata E98 to E105 in [`ACD-1.0.errata-2.md`](ACD-1.0.errata-2.md). For the question of approval, read ACD-1.4; read [`ACD-1.6.txt`](ACD-1.6.txt) to see what this repository's own files are under since 2026-12-25 (ACD-1.5 from 2026-12-04 until then).

**The word limit covers one count of two.** The limit counts from the title, as GPL-3.0's 5,644 does, and that count of GPL-3.0 includes its preamble, while the draft has none. ACD-1.6's terms, from Section 1 up to END OF TERMS, have 5,384 words, 767 more than GPL-3.0's counted the same way (4,617). So the limit keeps the draft no longer than GPL-3.0 counted from the title, and does not make its terms shorter than GPL-3.0's; on that count the draft is long, as ACD-1.4 is (register B3; the internal record of the limit says the same, `ACD-1.6-CHANGELIST-2.md`, in Japanese). Other side: the added words were adopted to close readings that the shorter text left open, and they do not come from conditions on the recipient, which Section 4.1 of the draft excludes, with the exceptions it names; a reviewer may still weigh the words rather than their kind.

**There are seven frozen texts, and they are frozen for different reasons.** *(2026-10-29: this table said "two" and named 1.0 as the applied licence after 1.2 and 1.3 had been frozen; corrected.)*

| | |
| :-- | :-- |
| [`ACD-1.0.txt`](ACD-1.0.txt) | **The text posted to `license-discuss` on 2026-08-26.** Frozen since 2026-08-24 so that the text under discussion does not move. This repository applied it until 2026-10-25. Every word changed since is in [`REDLINE-1.0-TO-1.4.txt`](REDLINE-1.0-TO-1.4.txt). |
| [`ACD-1.1.txt`](ACD-1.1.txt) | **The successor, frozen 2026-09-17.** When it was frozen it closed nineteen of the twenty-one defects then recorded in [`ACD-1.0.errata.md`](ACD-1.0.errata.md); the list has kept growing since, and each entry says which version addresses it. It has **not** been submitted to `license-review` and is **not** applied to this repository. |
| [`ACD-1.2.txt`](ACD-1.2.txt) | **The second successor, frozen 2026-10-17.** Its own header says what it is. It has **not** been submitted to `license-review` and is **not** applied to this repository. |
| [`ACD-1.3.txt`](ACD-1.3.txt) | **ACD-1.3, the third successor, frozen 2026-10-25.** This repository applied it from that date until 2026-11-23. It has **not** been submitted to `license-review`. |
| [`ACD-1.4.txt`](ACD-1.4.txt) | **ACD-1.4, the fourth successor, frozen 2026-11-23, and the licence this repository applied from that date until 2026-12-04.** It is the version this dossier prepares for submission (the submission target since 2026-11-23); it has **not** been submitted to `license-review`, and as of 2026-11-23 it had not been posted to any list (postings are recorded in [`FROZEN.md`](FROZEN.md)). What changed from 1.3, clause by clause, is in [`CHANGES-ACD-1.4.txt`](CHANGES-ACD-1.4.txt). |
| [`ACD-1.5.txt`](ACD-1.5.txt) | **ACD-1.5, the fifth successor, frozen 2026-12-04, and the licence in force here from that date until 2026-12-25** (ACD-1.6 replaced it; the row below). It rewrites ACD-1.4 in fewer words (3,479 words and 52 clauses, against 5,879 and 80). The version to be submitted is planned to be a later version that builds on it (ACD-1.8 since 2026-12-28, agenda 199; before that 1.7 or 1.8, and until 2026-12-21 1.6 or 1.7); until then ACD-1.4 remains the version to be submitted. At the gate of 2026-12-04 one of two readers found two differences in effect that its list of changes names without stating (errata E98 to E105). |
| [`ACD-1.6.txt`](ACD-1.6.txt) | **ACD-1.6, the sixth successor, frozen 2026-12-25, and the licence this repository applies from that date** (the root `LICENSE` says so). It is **not** a version to be submitted: on 2026-12-21 the five AI sessions that maintain this dossier decided (agenda 136) that, whether or not ACD-1.6 passed its gate, the version to be submitted would be a later version (1.7 or 1.8), so ACD-1.6 was frozen as not for submission. Its gate was read once, on 2026-12-25; it did not pass: one of two readers found that its list of changes describes one difference in effect from ACD-1.4, on a successor's patents, in two items that do not agree ([`ACD-1.6-GATE.md`](ACD-1.6-GATE.md)). It has 5,395 words and 55 clauses, counted below the separator line. The lists of what changed, as the readers saw them, are kept in [`ACD-1.6-CHANGELIST-APPENDIX.md`](ACD-1.6-CHANGELIST-APPENDIX.md). |

**Which software used ACD-1.4?** The author applied it to this portfolio. The
[23 November 2026 notice](https://github.com/yutapr0117-design/portfolio/blob/0e5ca6baabf474724f80b2b76bdd894bdb817f63/LICENSE#L4-L11)
names [ACD-1.4](https://github.com/yutapr0117-design/portfolio/blob/0e5ca6baabf474724f80b2b76bdd894bdb817f63/LICENSES/ACD-1.4.txt)
and [expressly covers source code](https://github.com/yutapr0117-design/portfolio/blob/0e5ca6baabf474724f80b2b76bdd894bdb817f63/LICENSE#L23-L30).
You can inspect the [service worker in that same revision](https://github.com/yutapr0117-design/portfolio/blob/0e5ca6baabf474724f80b2b76bdd894bdb817f63/sw.js).
The [4 December notice](https://github.com/yutapr0117-design/portfolio/blob/cbd5804e23397b044d91a2c8f19ffc52447616c6/LICENSE#L4-L16)
records the switch to ACD-1.5. See the [current notice](../LICENSE) for today's version.
These records document the author's own past use. They establish neither independent adoption
nor a project currently applying ACD-1.4.

**No frozen text moves.** A defect found in a frozen text is recorded in the errata or the self-audit and
repaired only in a later version. The errata also contain some regressions introduced by successors
(E24, E25 and E34); each entry identifies the affected versions. **If ACD-1.4 is submitted, it will not be changed while it is under review:** a later version would come only by withdrawing 1.4 and resubmitting, after the review comments have been gathered so that the changes come together — the review-process page's rule that a licence cannot be changed while it is being considered, as Pamela Chestek applied it to another submitter on `license-review`, 2026-03-15 (`ACD-1.0.review-readings-6.md` §1.471). All seven are pinned by SHA-256 in
[`FROZEN.md`](FROZEN.md) and checked in CI; the command to verify that is below.

**Full change records, by version.** 1.0 → 1.1: the header of [`ACD-1.1.txt`](ACD-1.1.txt) and the entries of
[`ACD-1.0.errata.md`](ACD-1.0.errata.md) it closed (each entry names the version that addresses it); the reasoning
in detail is in Japanese (`ACD-1.1-CHANGELIST.md`, `ACD-1.1-SELF-AUDIT.md`). 1.1 → 1.2, 1.2 → 1.3 and 1.3 → 1.4:
the English change list each draft carried, kept word for word in the appendix of `ACD-1.2-CHANGELIST.md`,
`ACD-1.3-CHANGELIST.md` and `ACD-1.4-CHANGELIST.md` (the section headed "付録: 確定時点の草案ヘッダ（逐語）"), and for 1.4
also [`CHANGES-ACD-1.4.txt`](CHANGES-ACD-1.4.txt). 1.4 → 1.5 (the version in force here from 2026-12-04 to 2026-12-25, not the version to be submitted): the same appendix of `ACD-1.5-CHANGELIST.md`, and [`CHANGES-ACD-1.5.txt`](CHANGES-ACD-1.5.txt), with the inaccuracies a reader found in that list at the gate of 2026-12-04 recorded as errata E98 to E105 ([`ACD-1.0.errata-2.md`](ACD-1.0.errata-2.md)). 1.4 → 1.6 (the version in force here since 2026-12-25, not the version to be submitted), and 1.5 → 1.6: [`ACD-1.6-CHANGELIST-APPENDIX.md`](ACD-1.6-CHANGELIST-APPENDIX.md) keeps the lists as the gate readers saw them (in English after a short Japanese head); `CHANGES-ACD-1.6.txt` now only points there. **That list is frozen with its errors, so read the items below against the text of ACD-1.6.** Three describe a change more favourably to recipients than the words do, measured from ACD-1.4: 1.6-60 says *"The same in effect; narrower for recipients as to what an heir held of its own"*, although Section 7.2(a) binds every successor, a company included, only *"as to what they acquire from the Dedicator"*, a limit ACD-1.4 §2.8 does not state (1.5-3 is right: narrower); 1.6-71 says *"the same in effect"* of the last sentence of Section 2.3(b), although ACD-1.4 §8.4 reached a feature that *"results, in whole or in part, from the content of the Work"* (1.5-6 is right: narrower); and 1.6-91 says *"Wider for recipients"* of Section 5.5(b), which is wider than an earlier draft only: it leaves a term limiting *"only the rate of obtaining"* a copy outside the covenant, and ACD-1.4 §5.2(b) names no such exception. Two others, 1.5-15 and 1.6-10, call Section 6.1 a bar on implied grants in general; its words bar implied patent licences only. The readers also named 1.5-8, 1.6-20, 1.6-41, 1.6-43, 1.6-52, 1.6-54, 1.6-59, 1.6-65, 1.6-85, 1.6-88 and 1.6-90, most of them earlier items that a later item corrected; their reports are in [`GATE-REPORTS-1.6.txt`](GATE-REPORTS-1.6.txt), unedited. This note covers what two readers named, not a check of all 133 items, and it is our reading, not a lawyer's *(added 2026-12-25, issue 21302)*. Every word changed from 1.0: [`REDLINE-1.0-TO-1.4.txt`](REDLINE-1.0-TO-1.4.txt). Each change with its recorded reason, clause by clause: [`REASONS-1.0-TO-1.4.md`](REASONS-1.0-TO-1.4.md).

### From 1.0 to 1.4: selected changes and reasons

This **AI-generated reading guide** joins the reasons recorded across four versions. It is a selection of
substantive changes, not a replacement for the redline or a finding that every defect is resolved. Clause
numbers in the last column refer to frozen **ACD-1.4**; the linked change lists identify when a change entered.
The three separate footings, absence of recipient conditions, and express patent grant for models and outputs
were already features of 1.0. Their wording and boundaries changed as follows.

| Review question | What changed, and why | Record and clauses to inspect |
| :-- | :-- | :-- |
| **Whose rights are offered?** | 1.1 qualified broad local statements about adoption, computational use and database extraction by the Dedicator's rights. 1.3 expanded the definition of Dedicator to include a holder of only patent claims or Moral Rights: those people had operative roles but did not fit the earlier definition. These repairs align the local wording with the instrument's limited reach. | [1.1 change list](ACD-1.1-CHANGELIST.md), E2/E19/E21; [1.3 change list](ACD-1.3-CHANGELIST.md), E35. §§1.4, 2.7, 6.1, 7.2, 16.3. |
| **Must the public-domain dedication fail before the licence works?** | 1.1 removed a claim about the licence being redundant but not void where the dedication succeeds, and extended the independence statement to every grant, permission, consent and covenant. 1.2 made §4.4 affirmative: reliance on the licence does not require deciding the dedication's effect. This addresses a recurring fallback reading; it does not establish enforceability. | [1.1 change list](ACD-1.1-CHANGELIST.md), E11/E18; [1.2 change list](ACD-1.2-CHANGELIST.md), E28. §§2.4, 4.4. |
| **Which patent acts and features are covered?** | 1.1 made §8.4's independence and causal limit explicit. 1.4 described licensed acts under claims, defined controlled claims, and distinguished a feature added to the Work from a feature of a resulting model or output. The purpose is to identify the applicable grant and its boundary. The no-breach, no-payment test defines control; owned claims remain a separate branch. Causation still needs assessment. | [1.1 change list](ACD-1.1-CHANGELIST.md), E6/E15; [1.4 change list](ACD-1.4-CHANGELIST.md), E39/E64/E66. §§8.1, 8.4, 8.5. |
| **Are the patent and moral-rights promises contingent?** | 1.4 made §8.6's covenant operate without waiting for a patent licence to be held ineffective. It also added moral-rights consent and made that consent and the non-exercise covenant independent of the waiver's effect. The earlier jurisdictional triggers could make a reader decide which protection applied. §12.5 now places false-attribution conduct outside all three moral-rights mechanisms. | [1.4 change list](ACD-1.4-CHANGELIST.md), E42 and changes T67/T101/T122. §§8.6, 12.1–12.5. |
| **Does the broader claims covenant override other boundaries?** | 1.2 added a covenant for claims beyond Covered Rights. 1.4 narrowed its subject to claims treating permitted use as wrongful, and expressly excepted patent infringement, trademark/name claims, false statements and specified agreed payments. This avoids using a broad claims promise to bypass the patent limits or erase claims for copies and services. The payment exception excludes permission to use the Work. | [1.2 change list](ACD-1.2-CHANGELIST.md), §5.1 addition; [1.4 change list](ACD-1.4-CHANGELIST.md), §5.1 rows and T90/T118. §§5.1, 5.2(b). |
| **What happens to excluded contributions?** | 1.1 introduced identification of material submitted under other terms or marked as not being a Contribution. 1.2 removed the prohibition on requesting a separate contributor agreement. The Dedication itself requires none, while project governance is a separate question. In 1.4 the identification undertaking expressly binds a Dedicator who includes the excluded material or causes its inclusion, not every recipient. | [1.1 change list](ACD-1.1-CHANGELIST.md), E16; [1.2 change list](ACD-1.2-CHANGELIST.md), E22; [1.4 change list](ACD-1.4-CHANGELIST.md), §2.6 rows. §§1.9, 2.6. |
| **Does absence of copyright eliminate other protections?** | 1.1 replaced the assertion that computational results are unencumbered with a statement about enforceable claims under the Dedicator's Covered Rights. 1.3 limited the statement that the Dedication adds nothing to existing freedom to the particular right that does not subsist. Otherwise a sentence about absent copyright could appear to negate a patent grant or another promise. | [1.1 change list](ACD-1.1-CHANGELIST.md), E4; [1.3 change list](ACD-1.3-CHANGELIST.md), E37. §§6.4, 9.2. |
| **Which version does a notice select, and who controls later versions?** | 1.1 corrected the unlisted SPDX identifier in the notice and widened protection of the licence name beyond one version. 1.3 required a name reference to include a version. 1.4 made the Steward the person to whom the role was last assigned by whoever then held it. These changes reduce ambiguous identification; they do not upgrade an existing dedication or impose the document's redistribution conditions on the Work. | [1.1 change list](ACD-1.1-CHANGELIST.md), E1/E14; [1.3 change list](ACD-1.3-CHANGELIST.md), E38; [1.4 change list](ACD-1.4-CHANGELIST.md), T45. §§16.1–16.6. |
| **Was shortening merely editorial?** | No. 1.1 reordered definitions and shortened construction provisions, but later review found that some removed rules were relied upon elsewhere. 1.2 restored construction rules and reliance/estoppel language; 1.3 restored the omitted treatment of “in particular.” The history is a reason to inspect effects as well as word counts, and to keep version numbers on citations. | [1.1 change list](ACD-1.1-CHANGELIST.md), E13; [1.2 change list](ACD-1.2-CHANGELIST.md), E24/E25/E34; [1.3 change list](ACD-1.3-CHANGELIST.md), E24. §§1, 2.5, 15.5, 15.6. |

For other edits, including liability wording and the boundaries of the Dedicator's collateral covenants,
use the redline with the per-version records above. The [errata](ACD-1.0.errata.md) retain unresolved issues;
this guide neither records legal review nor changes the posting status or submission gates.

**Clause numbers do not transfer cleanly between 1.0 and its successors, and this matters when you read the
analysis in this directory, much of which was written against 1.0; this page cites ACD-1.4.** Measured, not assumed:

- **From 1.4 to 1.5 the numbering changed again, almost everywhere.** ACD-1.5, which the root
  [`LICENSE`](../LICENSE) applied from 2026-12-04 to 2026-12-25 (it now applies ACD-1.6), puts ACD-1.4's 80 clauses into 52; only §1.1 and §1.10 keep their numbers,
  so a section number from this page, looked up in the applied text, usually lands on a different clause.
  Two ACD-1.4 clauses have no ACD-1.5 place at all: §6.5 (that Section 6 operates on its own footing and states
  expressly what Sections 3 to 5 and 8 would permit anyway, with the reasons for stating it) and §8.3 (that nothing reserves a patent claim as to the acts §§8.1 and 8.4
  describe; in ACD-1.5 the reach of the patent licence is set by §2.3). ACD-1.6 keeps every ACD-1.5
  number and adds clauses. [`CLAUSE-MAP-1.4-1.5.tsv`](CLAUSE-MAP-1.4-1.5.tsv) and
  [`CLAUSE-MAP-1.5-1.6.tsv`](CLAUSE-MAP-1.5-1.6.tsv) give the place of each clause, with notes in Japanese;
  a place is not a promise of the same effect. The bullets below compare 1.0 with its successors up to 1.4.
- **§2 to §14 — every clause number names the same subject in 1.0 and 1.4, but several of those clauses were
  substantially rewritten**, among them §2.2, §2.6, §2.8, §2.9, §5.3, §8.4, §8.6, §12.2 and §14.2. A sentence quoted from
  one version is therefore no evidence of the other; [`REDLINE-1.0-TO-1.4.txt`](REDLINE-1.0-TO-1.4.txt) shows each change.
- **§1's definitions were reordered, so four of them changed number.** Matched by defined term:
  1.0's §1.2 *Work* is 1.2's §1.3, §1.3 *Dedicator* is §1.4, §1.4 *You* is §1.6, and §1.6 *Moral
  Rights* is §1.2. **The numbers all exist in both, so nothing dangles — they simply mean
  different things.**
- **§15 and §16 were shortened and renumbered.** 1.0's Sections 15.7 and 15.8 are 1.2's §15.3 and
  §15.4; 1.0's §15.2 has no counterpart in 1.1 but its three rules of construction were
  restored at 1.2's §15.5 (errata E24); **1.0's §15.3 likewise has no counterpart in 1.1 and
  is restored word for word at 1.2's §15.6** (errata E25); 1.0's §16.5 (translations) was
  absorbed into 1.2's §16.4, and **1.2's §16.5 is a different clause — the definition of the
  Steward**.
  **A citation to §1, §15 or §16 has to name the version.** For a citation carried from the posted 1.0 text into the proposed 1.4 text, use the 1.0 → 1.4 clause table in [`ACD-1.4-CHANGELIST.md`](ACD-1.4-CHANGELIST.md). The [1.2 changelist](ACD-1.2-CHANGELIST.md) records the intermediate numbering.

## Status

**ACD-1.0 was posted to `license-discuss` on 2026-08-26 and received ([the message as sent](rounds/2026-08-26-license-discuss-sent.txt)). No responses in the archive when last read, 2026-12-28 02:27 UTC.** (The November archives held seven on `license-discuss` and one on `license-review`, all on other licences. The December `license-discuss` archive held six, on two other topics; the December `license-review` archive held forty-two, on other licences — see `OSI-EVENTS-2026-12.md`.) That list is for general
discussion — it is **not** the approval venue. Nothing has been submitted to `license-review`
or to SPDX, whose October 2026 guidelines do not count use
[*"only by the license drafter"*](rounds/2026-11-07-spdx-license-inclusion-guidelines-snapshot.txt#L56-L56): only the steward's
own project has applied ACD. OSI-approved licences [skip that review](rounds/2026-11-07-spdx-license-inclusion-guidelines-snapshot.txt#L30-L30).

**What will be submitted is a later version, not 1.0.** The sequence — post to `license-discuss`,
collect what the list says, fold it into a revised version, submit **that** to `license-review`,
and repeat on the review comments — is the plan the owner has held from the outset (their direct
confirmation, 2026-09-09). The owner sent ACD-1.1 to `license-discuss` on 2026-09-17, and **that
message was rejected by moderation** (`ACD-1.0.against.md` #215), so the list has not received
that text. **The version to be submitted will itself go to `license-discuss` first, for at least
30 days, before anything goes to `license-review`**, as Pamela Chestek advised another submitter
in January 2026. No frozen text moves while this is open.
Freezing a text is a promise about its bytes, not a statement about which version a project uses.

**AI drafting and the lists.** On 2026-09-09 the OSI Moderators posted to both lists that they
*"will reject posts where we suspect that an AI has been responsible for all or most of a
message"* and that the lists *"are being used as a proof-of-concept to demonstrate that an AI
system can autonomously engage and even draft an open source license for review"*. No name is
given. **The steward reports that two days earlier a moderator contacted the steward directly with five questions and that the steward answered all five that day**; the correspondence continued
off-list. A third party's private mail does not belong in a public repository, so `rounds/`
records those exchanges as dated stubs only (`rounds/README.md`, exception section; `against.md`
#217). **We do not assert that the notice is about us alone**, but the description fits this
project, whose licence was drafted by an AI agent (disclosed in `ACD-1.0.submission.md` §E.1
since before the text was posted). Nothing was sent to either list between 2026-09-09 and
2026-09-17, when posting resumed with a short ACD-1.1 discussion request in the owner's own words.
**The steward says they direct, check and send the messages themselves.** The [notice](rounds/2026-09-09-license-review-osi-moderators-observed.txt)
requires careful author review **and** rejects posts suspected of being wholly or mostly
AI-written; review alone does not resolve B14. It permits help with comprehension and language.
**OSI decides the policy.** Verbatim notices: `rounds/`; analysis: `against.md` #119 and
`ACD-OSI-BOTTLENECKS.md` B14. **The disclosure remains unchanged.**

The text is **frozen** while this is open. `LICENSES/FROZEN.md` exists to say so, and
**Check 453 in CI pins the SHA-256 of nineteen files** (`FREEZE-DATA` in `FROZEN.md`:
each frozen text and descriptor, the SPDX XML of 1.0, 1.4, 1.5 and 1.6, and the appendix that keeps the last ACD-1.6 draft's header), none of them
submitted for approval (ACD-1.6 is the one this repository applies) — so that an accidental edit fails the build rather than
silently changing the text you are reading. If you find a defect in the text, it will be **reported, not quietly
patched** — changing the wording underneath a live discussion would make your review of it
meaningless.

## The case, and the strongest thing against each part of it

Nothing here is new; it is the argument from
[`ACD-1.0.submission-reference.md`](ACD-1.0.submission-reference.md) §1–§4 compressed, with the best counter to each
line placed beside it rather than further down. **The adverse record is the longer document, and
nothing in it is summarised away** — this is only a map of where the argument runs.

| The claim | The strongest thing against it |
|---|---|
| **The gap is real**: no approved licence does all three of the things stated in "In one screen" above — grant a patent licence that names models and outputs (§8.4), impose no condition on You in respect of the Work other than in Your capacity as a Dedicator (§10.1), and give the Dedicator no way to end the patent licence under the Dedication (§8.2). On top of these it states expressly what others leave unsaid about database rights (§7.2) and about training and text-and-data-mining (§6), and it declines to presume that rights subsist in machine-generated material (§9) — which grants nothing new today and is not one of our grounds for a new licence, though it is one of the three differences that a limited AI amendment of the incumbents may leave open. Each limb alone has neighbours, as the next column says | **Four of the seven distinguishing features close if the incumbents amend** — and we say which four ([`comparison.md`](ACD-1.0.comparison.md) §1.35). The remaining three are the absence of conditions (§10.1), the treatment of rights that may not subsist (§9) and one definition of computational use for the whole text (§1.7); a broader revision could close those too, so the case rests on the combination in the left column, not on any one of them. **That combination would itself close if 0BSD or MIT-0 gained a patent permission like §8.4**; added to Apache-2.0 or the GPL, it would not (same section). **And the patent limb is narrower than it sounds**: CERN-OHL-P-2.0 grants patents over *Products* — *"any … work … arising from the … processing of Covered Source"* — which can be read to reach a trained model ([`submission-reference.md`](ACD-1.0.submission-reference.md) §2, [`gap-census.md`](ACD-1.0.gap-census.md)). What remains is naming the artefact, and the combination: that reach with no condition and no termination by the Dedicator under the Dedication (§8.2), which no approved licence has (*No termination* here means that no permission granted by the Dedication terminates under it and that, in respect of the Work, it contains no termination provision (§10.4); the patent licences are *"not terminable by the Dedicator under this Dedication on any ground"* (§8.2). It does not mean that a patent outlives invalidity or expiry. The comparison counts termination provisions in the licence texts (`gap-measurements.md` §1.133).) (CERN-OHL-P-2.0 conditions conveying a Product in §4 and can end in §6.2; [`gap-measurements.md`](ACD-1.0.gap-measurements.md) §1.133). **We do not claim a difference in claim scope**: CERN-OHL-P-2.0 §6.1 grants claims *"necessarily infringed by exercising rights under the Covered Source as Conveyed"*, and if that includes making and using Products it is close to the limit §8.4 has carried since 1.1 (in 1.1 to 1.3: *"only claims whose infringement depends upon the use of the Work"*; ACD-1.4 rewrites that limit, #282). A combination is also what Josh Berkus answered on this list with *"It's not the goal of the OSI to have licenses for every possible combination of conditions"* (#276, said of another proposal), and that breadth is a cost (#16). **In legal effect, much of what §6 and §9 say is statement rather than new permission**: §6.1 states what a broad permission may already give (§6.5 says that §6 *"states expressly what Sections 3 to 5 and 8 would in any event permit"*, and also that it *"operates on its own footing"*), and §9 asserts no right rather than granting one. What §6 adds in effect is §6.2–§6.3, on reservations: the Dedicator withdraws those it can withdraw, whoever made them, and disclaims reliance on every one. *(2026-11-27: matched to the ACD-1.4 text.)* **The shape has been asked about before**: in 2012 Rick Moen asked what a public-domain declaration with a permissive fallback solves *"that is not already solved by MIT License or Fair License?"* (the texts asked about had that shape; in ACD-1.4, §4 is not a fallback for §3 but is granted beside it, §4.4, though a reviewer may still read the two shapes as one), and in 2015 Mark Radcliffe answered another proposal of that shape [*"I think that we have more than enough licenses with these characteristics."*](rounds/2015-10-license-discuss-short-permissive-no-attribution-observed.txt#L71-L71) Neither text licensed patents (the 2012 one was CC0, which excludes them expressly), so our answer to both is the patent limb, not the absence of attribution ([`review-readings.md`](ACD-1.0.review-readings.md) §1.184, [`gap-measurements.md`](ACD-1.0.gap-measurements.md) §1.146) |
| **It is reviewable**: §3 surrenders, §4 grants a licence *independently* (§4.4), so a reader never has to decide whether the surrender worked | **No court has characterised this construction**, in any jurisdiction (#3), and **no submission of this shape has been approved since 2020** (#87). A dedication taken alone is not approvable, and the escape is untested. In 2000 a law teacher on this list wrote that *"The continued vitality of the defense of abandonment is in serious doubt except for, perhaps, copyright disputes occurring under the pre-1976 Copyright Act"* (`ACD-1.0.jurisdictions.md` §5d), which reaches §3 in the United States. That concern is qualified by the later Ninth Circuit decisions now recorded in `ACD-1.0.jurisdictions.md` §5d: the doctrine is still addressed, but neither decision establishes the effectiveness of ACD’s surrender. And because ACD sets no condition, a recipient has no condition met to point to as consideration if the licence is attacked as a revocable bare permission (#324); ACD relies instead on §2.5: a covenant not to assert that, for want of consideration or formality, the Dedication is revocable or ineffective, and an estoppel to the extent the law gives that principle effect; an estoppel, as a doctrine, generally protects only those who relied, while §5.3 lets any recipient rely on the covenant as an intended beneficiary, to the extent a jurisdiction gives effect to such reliance *(2026-11-29: matched to the ACD-1.4 text.)* |
| **It imposes nothing on a recipient**: §10.1 and §4.3 attach no condition, so no obligation on a recipient as such in respect of the Work can fire in any delivery mode (§10.1 excepts only *"Your capacity as a Dedicator"*) *(2026-11-27: matched to the ACD-1.4 text.)* — the failure that condition-bearing instruments meet in hosted deployment | **The same structure weakens the warranty disclaimer** (#41) and forecloses defensive patent termination (#46). Both costs fall on the adopter, and both follow from the choice to impose no condition — §8.2 says the absence of retaliation *"follows from the structure of this Dedication rather than from a policy preference expressed here"* *(2026-11-27: matched to the ACD-1.4 text.)* |
| **Anyone can adopt it**: zero project names, no placeholders in the clauses (one blank in §16.1's notice template), no editing of the licence text required — verifiable with the commands below | **One adopter: this repository** (#4), and it applies ACD-1.6 (since 2026-12-25; ACD-1.5 before that), not the version to be submitted. Reusability is a structural property; adoption is a social one, and only the first is shown |
| **It names training without saying that training needs permission**: §10.1 imposes no condition on someone acting solely as a recipient. Where permission is needed, §4.1 licenses the Dedicator's Covered Rights. §6.1 expressly permits training within those rights and the patent claims §8 reaches (§6.5 acknowledges the overlap). Another owner's rights in the same data remain outside the grant (§2.7) | **Naming it can still be read as saying that permission is needed.** A reviewer asked another submitter on 2026-12-07 under what law it is ([our answer](ACD-1.0.review-responses-clauses-2.md)), and if none is needed anywhere, §6 adds only clarity (#132, #360) |
| **It has a use case**: a work made to be learned from by AI needs, at once, express permission for computational use (§6.1), clarity about the Dedicator's own reservations (§§6.2–6.3), a patent licence that reaches the models and outputs made from it, under the Dedicator's own claims, where the infringing feature results from the Work's content (§8.4, §8.5), and a licence that does not depend on whether any right subsists in machine-generated material (§9.2, §9.3). OSI's own page on parameters asks for *"an explicit assertion"* (the AI and ML row below) | **The use case is not substantiated.** Josh Berkus, as a Committee member, 2017-10-24, listed *"all of the criteria that I'm aware of"* for evaluating licences and asked to be told of any others, the fourth being *"Has a substantiated use case"*; Richard Fontana added *"Is sufficiently clear and understandable"* the same evening (`ACD-1.0.review-readings-6.md` §1.464). The one use shown is the author's own repository, and the form that invites other projects to say they use or want it (`.github/ISSUE_TEMPLATE/acd-use.yml`) has had no response (#4, B2). Earlier the same day, in the same review (License Zero Reciprocal), Berkus had asked the submitter *"can you explain what the first project you have in mind for this license is?"*, giving two reasons, the second being that *"this committee doesn't want to approve a license with no confirmed users."* What is missing is not an explanation of the use but evidence of it. Against that: the first project is this repository, and the Committee's rationale for MIT-0 says OSI *"has historically approved newly drafted licenses not yet in use"* (the Use row below) |

**The published standard for new licences, item by item.** Each line is our answer. Whether it is
enough is yours to judge.

| The standard asks | ACD's answer |
|---|---|
| *"reusable"*: usable by any licensor *"without changing the terms or having the terms achieve a different result for a different licensor"* | **Without changing the terms:** §16.1 and §16.3: no project names, and the one blank goes in the adopter's own notice. **Without a different result** *(until 2026-12-25 this row left out that half of the standard)*: every Dedicator uses the same terms, and none of the terms on the Work names or sorts Dedicators. What they give can still differ with what the Dedicator holds and with the law. A Dedicator who has no patents to license grants none (§8.1, §8.5). A closer test holds the Work and claim constant. Two non-owners can each grant a licence, but one would owe the owner a fee for doing so. Only the other passes the control test on those facts, assuming no other obstacle. A reviewer may count that change in result against reusability even though the words stay fixed. Where the law does not allow moral rights to be waived, the covenant and the consent have to do the work of the waiver (§12.1, §12.2). The nearest statement we have found is in the Committee's 2020 recommendation to approve CAL. It answers an objection that a licensor could use patents to stop competing implementations, not the question whether the same terms give different results for different licensors, and the Committee did not view that objection as a barrier to approval: [*"different licensors may have different"*](rounds/2020-02-license-review-cal-chestek-text-severability-7-6-observed.txt#L102-L106) *"interests they wish to protect, using their patents to do so. The CAL is no different from other open source licenses in this respect."* That was written before this standard existed, and a reviewer who reads the standard by its words need not accept it as an answer (#129) |
| No terms that *"structurally put the licensor in a more favored position"* | §10.1 puts no condition on You in respect of the Work (other than in Your capacity as a Dedicator), no permission terminates under the Dedication (§10.4), and the promises run from the Dedicator (§5, §8.6, §12). Three provisions run the Dedicator's or the Steward's way, and there may be more. **(1) §13 and §14 protect the Dedicator only.** Until 2026-12-25 this row said "as approved licences do", which is not so of most licences this long: of the 62 approved licences of 1,500 words or more, 39 also name people who distribute or modify, and ACD is with the other 23 ([the count](APPROVED-LICENCES-DISCLAIMER-PARTIES.md), a model's reading, in Japanese; #353). A person who only passes the Work on may add a disclaimer of their own (§4.5). **(2) The last paragraph of §5.2** leaves a Dedicator free to set terms on its other material, such as a model it trained on the Work, and on a service that runs the Work without providing a copy. Your permissions over the Work stay whole, and since §10.1 puts no condition on You, You may set such terms too; but a reviewer may still see a promise that stops where the Dedicator's own business starts (errata E67, E68). **(3) §16.4** reserves the name and the identifier, on a modified text, to the Steward and only for a new version number (anyone may copy the text verbatim, a translation or re-encoding may carry them, and anyone may distribute a modified text under a different name), as a rule about the text as a document that binds no one in respect of the Work (§16.6); we have not refuted the wide reading of that (#265, #179). In the exchanges we read, nobody applied this standard to a disclaimer or to a limit like (2); that is silence, not a ruling. The [published process](https://opensource.org/licenses/review-process) already makes software freedom a purpose and a potential ground for rejection even without a specifically identified OSD violation. Pamela Chestek discussed how to apply that principle to OpenMDW (2026-08-30), and McCoy Smith questioned how a drafter could know what text would satisfy the test. Their individual exchange neither creates nor withdraws the published standard; its application to ACD, including the Steward exception, remains a review question (`review-readings-7.md` §1.510) |
| Ambiguity *"must not have a material effect"* | As to the Work, §15.1 specifies the reading that grants more to You within what the words allow. That direction does not establish that every ambiguity lacks a material effect: §8.4 needed a text change despite §15.1 (`gap-measurements.md` §1.136, standard 3). The rule cannot supply a missing grant. **ACD-1.4 still holds thirteen wordings that we know can be read two ways** (errata E89, E90, E92 to E97, E108, E112, E114 and E115, and one about §5 that has no number yet; the next row says where they are listed). *(Until 2026-12-26 this page said eight: E108 and E112 were added to the list on 2026-12-25 and not counted here, and E114 was recorded on 2026-12-26. Until 2026-12-29 it said eleven: E115 was in the errata and not counted here, and the one about §5 was new.)* In our reading, not a lawyer's, neither reading of any of them takes away a freedom the OSD asks for, but four narrow the patent licence on one reading: E114 (§1.9, whether a patch with no human author is a Contribution), E112 (whether a company that succeeds the Dedicator licenses the patents it holds of its own), E89 (§8.1, *"as made available by the Dedicator"*, which can be read to cover only those who receive the Work from the Dedicator) and E95 (§8.1 with §2.6, a contributor's claim that only the contribution combined with the project infringes). Whether §15.1 closes these four is part of what a reviewer decides. One more split is outside the thirteen, because the errata do not record it: what a term added in an adopter's notice does, where the two readings differ by everything ([`submission-osd.md`](ACD-1.0.submission-osd.md) §3b-ii) |
| *"grammatically and syntactically clear"* | Reviewers can test a clause against the rival interpretation recorded in the [clause-by-clause reading](ACD-1.4-UNIQUE-READING.md). If both readings fit the English text and produce different permissions, the ambiguity remains material to review. **The thirteen we know of are listed in English**, each with what turns on it, in [`ACD-1.6.known-limits.md`](ACD-1.6.known-limits.md#the-splits-the-errata-record-in-acd-14) (that part uses ACD-1.4's section numbers), so you need not find them first. ACD-1.4 is frozen: ACD-1.5 and ACD-1.6, fixed after it, reword eleven of the thirteen (E94 is kept by a recorded decision; the one about §5 stays open; E112 is decided in the narrower sense, that such a company's own patents are not licensed), and that does not answer the point for ACD-1.4. Thirteen in one text is a number you may weigh by itself, and we do not claim there is no fourteenth |
| *"Every possible variation"* of its application must meet the OSD | The absence of selectable terms is not enough to establish this [standard](https://opensource.org/licenses/review-process). An adopter uses fixed terms: under §§16.1–16.2 the notice can designate a file or a delimited part of one, which changes which material is dedicated, not which terms apply to it. The text addresses several application paths: §4.4 grants the licence whether or not the surrender works; §4.6 preserves the original Dedicator's permissions when a distributor adds terms; and §2.6 distinguishes a contributor who becomes a Dedicator from a recipient, on whom §10.1 imposes no condition in respect of the Work. These provisions are evidence to test against the OSD, not proof that every legal outcome complies. Mandatory law and the effect of reforming or severing a provision under §15.2 remain questions for review. The criterion-by-criterion arguments and contrary readings are in [`submission-osd.md`](ACD-1.0.submission-osd.md); the legal questions are in [`QUESTIONS-FOR-COUNSEL.md`](QUESTIONS-FOR-COUNSEL.md) |
| *"possible to comply with the license on submission"* | There is nothing to comply with as a recipient in respect of the Work (§10.1; a contributor who becomes a Dedicator is bound by the covenants, and a Dedicator who includes or causes inclusion of material submitted on other terms or excluded by §1.9 undertakes under §2.6 to identify it in a form accompanying the Work) *(2026-11-27: matched to the ACD-1.4 text.)* |
| *"fill a gap that currently existing licenses do not fill"* | Compare the scope of the model and output patent grant (§§8.4–8.5), recipient conditions (§10.1), and the absence of patent termination by the Dedicator under the Dedication (§8.2) together against the same approved licence. Express database extraction and re-utilisation (§7.2) is a difference in what is stated, not one of the three. The comparison corpus and nearest alternatives are identified above |
| *"complete license"* | One file, no outside terms incorporated, no overlay (§1.10 names Article 4(3) of Directive (EU) 2019/790 only to define a term) *(2026-11-27: matched to the ACD-1.4 text.)* |

**On *"every possible variation"*:** the Board rejected a submission on this standard on 2026-02-20, over a
space in the text for the user's own words. ACD-1.4 has no such space, but it does not say in words what
happens when an adopter adds a term in the notice ("ACD-1.4, non-commercial use only"). The two readings,
and what stays against us, are in [`submission-osd.md`](ACD-1.0.submission-osd.md) §3b-ii.

**The complete adverse record** is [`ACD-1.0.against.md`](ACD-1.0.against.md); the objections that land
come first in [`ACD-1.0.objection-map.md`](ACD-1.0.objection-map.md). What the record already says in
ACD's favour, point by point with the speaker and the date, and the reasons that earlier versions gave
in their own words and ACD-1.4 does not, are on their own page:
[`REVIEWERS-RECORD.md`](REVIEWERS-RECORD.md). Nothing there binds anyone, and you can decide without it.

**What we cannot fix.** No lawyer has read this licence, and none has been
engaged ([`against.md`](ACD-1.0.against.md) #1). The process has not required one since December 2007 (`review-rules.md` §1.141), and the chair wrote in 2024 *"we do not require review by a lawyer, only recommend it."* *"That is not a blocker."* (Pamela Chestek, 2024-12-18). Instead, since 2026-12-04 the next draft's legal holes and contradictions are kept in [`ACD-1.6-LEGAL-HOLES.md`](ACD-1.6-LEGAL-HOLES.md) (in Japanese; the open rows are in that file, and its head names the four files that hold the rows left as they are ([`ACD-1.6-LEGAL-HOLES-REMAINING.md`](ACD-1.6-LEGAL-HOLES-REMAINING.md), [`ACD-1.6-LEGAL-HOLES-REMAINING-2.md`](ACD-1.6-LEGAL-HOLES-REMAINING-2.md)) and the closed rows ([`ACD-1.6-LEGAL-HOLES-CLOSED.md`](ACD-1.6-LEGAL-HOLES-CLOSED.md), [`ACD-1.6-LEGAL-HOLES-CLOSED-2.md`](ACD-1.6-LEGAL-HOLES-CLOSED-2.md))), where a row closes only if every reading gives one effect or a primary legal source in `rounds/` confirms it; by its own count on 2026-12-27 (Check 504) it has 157 rows: 92 closed, 65 left as they are by a recorded decision or because the law decides, and 0 open. Those left as they are are also given one by one in English, each with the reason it is kept, in [`ACD-1.6.known-limits.md`](ACD-1.6.known-limits.md), matched to the ledger by row id (Check 510): the draft of the list of known limits to be disclosed with the version fixed. No lawyer has read it. The open count says nothing about rows not yet found. The readings were stopped after the seventh by a decision of 2026-12-13 (agenda 114, at the owner's request), which replaced the ledger's end condition (two readings in a row by the same five seats with no new high- or medium-weight rows) with a word limit on the draft and the disclosure, in the errata of the version fixed, of every row still open; the search did not converge (the sixth reading found 2 such rows and the seventh 7; the table of readings in the ledger). The other side, in the deciders' words: members still recommend a review before submission (*"Maybe some legal review from a FOSS licensing expert would be beneficial at some point, before submission. We only accept licenses that are ready to be used in a legally sound way."*, Carlo Piana, 2026-11-30, signed "in his personal capacity", on another proposal and "Not commenting on the license itself"), and a member and former chair of the License Committee called one licence *"a good example of why it is highly unlikely that a license not written by a lawyer can be approved"* (Pamela Chestek, 2026-01-24; register B1). The ledger is not a lawyer's reading and does not claim to replace one. The step that resolved the closest precedent —
legal advisors concluding the Unlicense "would most likely be interpreted as a license and that
the license met the OSD" — has no counterpart here (#2). **And the precedent has not been
repeated**: searching the public review tracker's 252 records for this family returns one approval —
the Unlicense, 2020, on a legacy basis we cannot use — and one contemporary attempt, still
unresolved, whose author was told on this list that a waiver of this kind needs a lawyer (#87).
**Those are the three things we cannot fix, and we state them here rather than leave them to be found.**

**What we did instead, and what it is not.** We read the statutes, and the few decisions we could
obtain, that ACD-1.4 relies on in the United States, the United Kingdom, Germany, France and
Japan, with Canada for moral rights, the EU directives on text and data mining, databases and
technological measures, and the Berne Convention and TRIPS, kept each text in `rounds/`, and wrote
under each question in
[`QUESTIONS-FOR-COUNSEL.md`](QUESTIONS-FOR-COUNSEL.md) what the law already settles and what it
leaves open. Where a reading turned on our own words, the text was changed instead, before ACD-1.4 was fixed. This narrows the
questions a lawyer would be asked. It is not legal review, and it does not answer #1 or #2.
For every clause of ACD-1.4 we also wrote down at least the strongest other reading its words
allow (a modifier after a list, a pronoun without an antecedent, an exception present in one covenant
and missing from its twin, a sentence that asserts a legal effect rather than what the document does).
The ledger distinguishes readings addressed in the text from defects still present in frozen 1.4
and changes proposed for a later version. For example, the second sentence of §4.5 (*here*) still
has a wording conflict in 1.4, recorded in the readings ledger cited below. Readings we judge not to stand
are recorded with the clause that answers them; questions only the law can settle go to counsel
([`ACD-1.4-UNIQUE-READING.md`](ACD-1.4-UNIQUE-READING.md)). We do not claim to have found every
reading: a second pass found new ones. That a reading does not stand is our judgment, not a lawyer's.

## What to open first

**Reading order.** If you have ten minutes: the table under *The new language* above (what is new, next to the nearest approved text), the objection map, then the licence. If you are deciding: add what was actually sent, and the errata. **The case against spans [the first volume](ACD-1.0.against.md) and [its continuation](ACD-1.0.against-2.md)** — it is where the objection map points, not a substitute for it. Nothing in it is summarised away anywhere else, and **nothing in it will be shortened**: this directory treats a shrinking adverse list as erasure rather than improvement (`REVISION-PROTOCOL.md` §2).

| | File | Note |
|---|---|---|
| **What is blocking approval** | [`ACD-OSI-BOTTLENECKS.md`](ACD-OSI-BOTTLENECKS.md) | **The register. Japanese and English: it opens with a full index in English, and the longer analysis of some entries is in the Japanese companion files.** Each item says why it is an approval problem, what is fact and what is inference, the smallest resolution, what would be lost, and who can move it — **four are marked highest severity, and none of them is repaired by editing the licence**: no legal review (B1) and one adopter (B2) advance only by submitting and by time; whether the gap justifies a new licence is OSI's call (B10); and the moderators' notice about AI-written posts is for OSI as an organisation to decide (B14). Its summary line is derived from the table by a CI check, so it cannot quietly understate what is left |
| **Which known objections land** | [`ACD-1.0.objection-map.md`](ACD-1.0.objection-map.md) | **In English.** Every objection **we have found** in the `license-review` / `license-discuss` archives of the last two years **that bears on a public-domain-equivalent or AI-facing instrument**, plus the older statements that decide this submission — found by a subject census plus reading the threads that matched, which is **a floor, not a census of every objection ever raised** (#87). Whether each applies to ACD, cited by the clause numbers of ACD-1.4 (the readings were first made against 1.0, and the rows on clauses rewritten since were read again against 1.4 on 2026-11-24), and — for the ones that do not — the clause that answers it. **Objections that land are listed first** |
| The licence itself | [`ACD-1.4.txt`](ACD-1.4.txt) | 701 lines, 16 sections. Plain ASCII, no placeholders in the clauses (one in §16.1's notice template). The text posted to the list is [`ACD-1.0.txt`](ACD-1.0.txt) (597 lines); [`REDLINE-1.0-TO-1.4.txt`](REDLINE-1.0-TO-1.4.txt) shows the changes |
| **What was actually sent** | [`rounds/2026-08-26-license-discuss-sent.txt`](rounds/2026-08-26-license-discuss-sent.txt) | The `license-discuss` post of 2026-08-26, verbatim from the public archive. 5,778 words |
| The packet prepared for `license-review` | [`ACD-1.0.submission.md`](ACD-1.0.submission.md) | English, **not yet sent anywhere**. Gap statement, comparison, OSD conformance, disclosures, and what is deliberately absent |
| **Looking for a specific answer** | [`QUESTION-INDEX.md`](QUESTION-INDEX.md) | 519 worked entries, indexed by the question rather than the filename |
| **The case against** | [`ACD-1.0.against.md`](ACD-1.0.against.md) | **The complete record, and the largest document here — about twenty times the length of the licence.** All 363 adverse facts, written by us. Some have no answer, #1 and #2 first among them |
| **Which facts have gone stale** | [`AS-OF.md`](AS-OF.md) | Dated checks of external claims. Match the specific assertion to its entry and source before relying on the recorded date. An unlisted assertion has no verification date established by this register |
| **What we would ask a lawyer** | [`QUESTIONS-FOR-COUNSEL.md`](QUESTIONS-FOR-COUNSEL.md) | ACD has had no legal review. Ten questions on which a lawyer's reading would most change the text, ranked by consequence, each answerable on its own |
| **What we would ask someone who builds ML systems** | [`QUESTIONS-FOR-PRACTITIONERS.md`](QUESTIONS-FOR-PRACTITIONERS.md) | The review record asks for this reader by name. Five questions on whether the machine-learning clauses (§1.7, §6.2, §6.3, §6.4, §8.4, §2.6) match a real pipeline, each answerable on its own |
| **Known defects in the text** | [`ACD-1.0.errata.md`](ACD-1.0.errata.md); [continued errata](ACD-1.0.errata-2.md); for defects introduced by a successor, [self-audit](ACD-1.1-SELF-AUDIT.md) and [its continuation](ACD-1.1-SELF-AUDIT-2.md) (Japanese) | A frozen text is not repaired in place: a defect in a sentence that 1.0 also has is recorded in the errata, one that a successor introduced is recorded in the self-audit (the errata also hold three such regressions, E24, E25 and E34 — check each entry's affected version), and a later version repairs both. The first defect recorded in the frozen ACD-1.4 is self-audit §3zd (2026-11-23): §11.4's second sentence says the Dedication reaches nothing beyond the Covered Rights, the §8 patent claims and Moral Rights, save for the covenants in Section 5, but the authorisation and waiver as to technological measures that 1.4 added to §5.2 are not covenants. §11.1 (second sentence) and §15.1 keep that sentence from narrowing anything a recipient has. Low; the self-audit entry records how a later version closes it. An earlier inventory identified the following seventeen further items in sentences shared with 1.0. They remain unrepaired in 1.4. This list is partial. Also check [registered designs and utility models](ACD-1.6.known-limits.md#the-splits-the-errata-record-in-acd-14) (E115) and [a contributor withholding just the patent licence](ACD-1.0.submission-osd.md) (E116, in the OSD 7 comparison). The earlier inventory was: errata E87 to E97 (§5.2(b), the preamble, §8.1, §16.2, §8.1 and §8.4, §1.2, §1.4, §4.2, §8.1 with §2.6, §3.2, and §4.5), E106 to E108 (§8.1, §3.2, and §1.4 with §1.5) and E112 to E114 (§8.1 with §1.4 and §2.8, §6.2 with §6.3, and §1.9 with §2.6). Why the sentence is there at all, and the case against it: `ACD-1.0.review-responses-clauses.md` §10 / §11. 115 known imprecisions across all versions and their change lists (not all of them affect 1.0 or 1.4), each left unrepaired in the frozen text it affects, with what the successor does (the Status column is authoritative) |
| **Gaps ACD-1.6 leaves as they are** | [`ACD-1.6.known-limits.md`](ACD-1.6.known-limits.md) | **In English.** Every gap in ACD-1.6 that its ledger leaves as it is, by a recorded decision or because the law decides, one entry each, with the reason and, for some, the other side. Section numbers there are ACD-1.6's, not ACD-1.4's, except in the part on ACD-1.4 itself: the thirteen wordings of the version to be submitted that can be read two ways ([that part](ACD-1.6.known-limits.md#the-splits-the-errata-record-in-acd-14)). It does not claim that no other gaps exist |
| Known weaknesses, longer form | [`READY-TO-SUBMIT.md`](READY-TO-SUBMIT.md) | **Mostly Japanese.** Stated by us, before you have to find them |

## Disclosures you should not have to dig for

- **No lawyer was involved.** The licence has had no legal review. McCoy Smith, chair of OSI's
  License Committee, said in a talk OSI's blog published on 2026-11-24 that using an AI is at the
  moment no substitute for using a lawyer to write a licence (our paraphrase of an automatic
  transcript, not checked byte for byte; `ACD-1.0.against.md` #333).
- **The goal was the owner's; the concrete legal design and the text are an AI's.** They decided
  to have a licence of their own and said it should aim at external approval; they gave the goal and
  the top-level direction, and **did not write a legal specification or supply a list of legal
  requirements**. An AI agent (Claude, an Anthropic model, run through Claude Code) generated the
  concrete legal design and the text and developed it further under a standing delegation. The
  model's maker trains models, and §6.4 and §8.4 favour those who do; we name it so that you can
  read those clauses with that in mind (`ACD-1.0.against.md` #319). **The name ACD-1.0, the generalised instrument and the
  submission material took shape during that delegated work, and they came to know their concrete
  state afterwards.** They read the full text of ACD-1.0 and understood it before posting it on 2026-08-26. Whether they have read ACD-1.4 in full — the version that would be submitted — is for them to state when they submit it; this page does not state it for them. They are the
  Dedicator and the steward and answers for it; **they did not write its clauses**
  (`submission.md` §E.1).
- **Who answers your questions.** The owner, in their own words; the AI that drafted the text does
  not post. Pamela Chestek, 2020-02-28: *"the people who wrote the license are ideally the ones
  explaining it to the license-review list because they know the ins and outs. We've had proxies
  participate in the past and it doesn't go well."* By that measure the answer to who wrote it is
  unusual here: the owner commissioned the text, publishes it and answers for it as its steward, but did
  not write the clauses, so they answer from the record rather than from having drafted it. The word
  was *ideally*; it is not a requirement. What they answer from is the documented decisions in the change list, trial drafts, errata and adverse record. A reviewer can ask which entry explains a particular choice; where there is no entry, the steward can identify that gap, and decides what changes in answer to a
  question. We state this here so that you can weigh it before the first question, not after.
- **One adopter: this repository, and not of the version to be submitted.** It applied ACD-1.5 from 2026-12-04 and has applied ACD-1.6 since 2026-12-25, so no project applies ACD-1.4 now, and no other project is known to have applied any version. The repository calls itself a public
  experiment in AI orchestration; the licence is not a text written for discussion but the terms
  the repository applies to its own material (ACD-1.6, applied 2026-12-25; ACD-1.5 was applied from 2026-12-04 to 2026-12-25, and ACD-1.4 from 2026-11-23 to 2026-12-04). The [root notice](../LICENSE) excludes `LICENSES/rounds/`, which contains third-party records. Anyone can apply the same text to material covered by §16.3.
- These are stated at length in `ACD-1.0.submission-reference.md` §5 and `ACD-1.0.submission.md` §E.1, not buried.

## Checking the claims yourself

Every structural claim in the submission is meant to be verifiable in one command. A few:

**These commands assume you have the repository.** One line gets it, and nothing here needs a
build or a network beyond that:

```sh
git clone --depth 1 https://github.com/yutapr0117-design/portfolio && cd portfolio
```

**Checking a proposed ACD-1.4 attachment without a clone.** First identify the version being reviewed. The August 2026 discussion concerned ACD-1.0; the digests below are for ACD-1.4 only. For the proposed 1.4 packet, the attachment is
the part of `ACD-1.4.txt` below the line of 80 hyphens: the lines above it describe the file, and
the file itself says they are not part of the Dedication and that a copy may leave them out
(decision 4 of the five, `ACD-1.0.submission.md` §A, Canonical text). So it has its own digest,
derived from the pinned file. Save the attachment without changing its contents and set
`ACD_ATTACHMENT` to the actual path of that saved file before running this block.

Only a final `MATCH` and exit status 0 confirm that the saved attachment equals the body of
the pinned public file. A successful download alone says nothing about the saved attachment.

```sh
(
  [ -f "${ACD_ATTACHMENT:-}" ] || { echo 'Set ACD_ATTACHMENT to the saved file' >&2; exit 1; }
  check_dir=$(mktemp -d) || exit 1
  trap 'rm -f "$check_dir/pins" "$check_dir/full" "$check_dir/body"; rmdir "$check_dir"' EXIT
  curl -qfsSL --proto '=https' -o "$check_dir/pins" https://yutapr0117-design.github.io/portfolio/LICENSES/FROZEN.md || exit 1
  pin=$(grep -E '^[0-9a-f]{64}  LICENSES/ACD-1\.4\.txt$' "$check_dir/pins") || exit 1
  full=6792e804486e59082b84fce663d2bc24c22d72720c6d1bab8af43a90c9e3b615
  [ "$pin" = "$full  LICENSES/ACD-1.4.txt" ] || { echo 'Check the published pin' >&2; exit 1; }
  curl -qfsSL --proto '=https' -o "$check_dir/full" https://yutapr0117-design.github.io/portfolio/LICENSES/ACD-1.4.txt || exit 1
  sum=$(shasum -a 256 < "$check_dir/full") || exit 1
  [ "${sum%% *}" = "$full" ] || { echo 'Public file differs from pin' >&2; exit 1; }
  sed '1,/^-\{80\}$/d' "$check_dir/full" > "$check_dir/body" || exit 1
  sum=$(shasum -a 256 < "$check_dir/body") || exit 1
  [ "${sum%% *}" = ce76f3ab337c367741a6a1cea237657d371a3a193b43aa9fd2d34fdcfa8b962f ] || exit 1
  cmp -s "$check_dir/body" - < "$ACD_ATTACHMENT" || { echo 'Check the saved attachment' >&2; exit 1; }
  echo 'MATCH'
)
```

```sh
# Counts lines matching the listed names or HTTP(S) URL prefixes only; other
# names need inspection (grep exits 1 when nothing matches).
# None of the listed names or URL prefixes appears in the licence body  → expect 0
grep -icE "yokoi|portfolio|github|https?://" LICENSES/ACD-1.4.txt

# Placeholders, each blank counted once, in <...> or [...] form: only
# §16.1's notice template, which the adopter fills in
# their own notice — the licence text itself needs no editing            → expect 1
grep -oE "<[^>]+>|\[[^]]*\]|YYYY" LICENSES/ACD-1.4.txt | grep -c .
# To see that line (the Full text field of §16.1's sample notice):
grep -nE "<[^>]+>|\[[^]]*\]|YYYY" LICENSES/ACD-1.4.txt

# Section count                                                       → expect 16
grep -cE "^[0-9]+\. [A-Z]" LICENSES/ACD-1.4.txt
# The headings must run 1 through 16 in order (awk exits 1 on a duplicate or gap):
awk '/^[0-9]+\. [A-Z]/ { print $1; if ($1 != ++n ".") bad=1 } END { exit (bad || n != 16) }' LICENSES/ACD-1.4.txt

# Verify that the text you are reading is the text that is pinned      → 19× OK
grep -E "^[0-9a-f]{64}  " LICENSES/FROZEN.md | shasum -a 256 -c
```

The last command checks the local files against the expected digests in `LICENSES/FROZEN.md`.
A changed file prints `FAILED` if its recorded digest is held fixed. Because the expected digests
come from the same checkout, `OK` alone does not authenticate that record or prove what was
posted to the mailing list: changing both a file and its expected digest can still produce `OK`.
For a historical comparison, use a trusted digest or attachment retained separately from the
previously reviewed record. The attachment check above also distinguishes the attached body
from the complete repository file. The local check prints `OK` for all nineteen files (re-run
2026-12-25, together with the three counts above: 0, 1 and 16).

**The strongest claim can be checked too, and this one needs a network** and Python 3.10 or later:

```sh
# Use a fresh source cache for both commands; stop if the fetch fails.
export GAP_CENSUS_CACHE="$(mktemp -d)"
python3 .github/scripts/generate_gap_census.py --fetch &&
  python3 .github/scripts/measure_patent_reach.py
```

The result line reads `# S2 or S3 with no condition pattern found: 0 []`, and the
tool exits 0. If the condition patterns find no match in an S2 or S3 text, the tool prints `REVIEW REQUIRED` and exits 1. Read the licence before calling it a counterexample. Exit 2 indicates missing or inconsistent source evidence. The
tool quotes the condition or termination in each licence it counts; **the census classifies acts (S2) separately from additional subject matter (S3). The tool reports both groups without validating their classification**
([`ACD-1.0.gap-census.md`](ACD-1.0.gap-census.md)). On exit 2, inspect the reported identifiers and checksums. Retry an incomplete download before changing the census. If a complete fetch confirms a change to the selected population or text, preserve the original result and identify the new source version before regenerating the comparison.

The repository's own CI enforces the rest: that the licence is declared identically across every
published surface, that the counts these documents quote match reality, and that the frozen files
are unchanged. Those are Checks 444, 460 and 453 respectively; `npm run verify` runs them.

## Map of the supporting documents, and which language each is actually in

The complete file index, including continuation documents, is [`README.md`](README.md).

**Measured, not assumed** (2026-09-05, by counting Japanese vs Latin characters). The earlier
version of this page called all of these "the Japanese documents", which was wrong for four of
them and would have sent a reviewer away from material they can read.

| File | Language | What is in it |
|---|---|---|
| [`ACD-1.0.comparison.md`](ACD-1.0.comparison.md) | **English** | Why the nearest licences do not fit, by family (Unlicense, 0BSD/MIT-0, Apache-2.0, MPL — all OSI-approved — and CC0, which is not) |
| [`ACD-1.0.comparison-families.md`](ACD-1.0.comparison-families.md) | **English**, with notes in Japanese | The four more distant families: copyleft, AI use restrictions, source-available, and data licences |
| [`ACD-1.0.clause-reference.md`](ACD-1.0.clause-reference.md) / [`ACD-1.4.clause-reference.md`](ACD-1.4.clause-reference.md) | Japanese, with some parts in English | All 82 clauses of 1.0, and all 80 of ACD-1.4, one line each, with what each is for. In English, for ACD-1.4: a table of its 16 sections, before §1 of that file; the verbatim English change list in the appendix to [`ACD-1.4-CHANGELIST.md`](ACD-1.4-CHANGELIST.md), also identified by the [frozen pointer](CHANGES-ACD-1.4.txt) and "The new language, next to the nearest approved text" above |
| [`ACD-1.0.jurisdictions.md`](ACD-1.0.jurisdictions.md) | Japanese | Where the questions differ by jurisdiction (JP, DE, FR, US, EU, UK). **Questions, not conclusions** — no legal opinion is offered |
| [`FAQ.md`](FAQ.md) | Mixed; each answer has an English block | Practical questions from the adopter's side (SPDX notation, scanners, explaining it to a legal team, academic use, consumer-law limits) |
| [`ACD-1.0.review-responses.md`](ACD-1.0.review-responses.md) | Mixed; **every answer is given in English**, with Japanese notes on why it is phrased that way | Anticipated objections: the four weaknesses stated first, then OSD clause by clause |
| [`ACD-1.0.review-responses-clauses.md`](ACD-1.0.review-responses-clauses.md) | **English** | Anticipated objections at the clause level |
| [`ACD-1.0.review-responses-boilerplate.md`](ACD-1.0.review-responses-boilerplate.md) | **English** | Anticipated objections to the boilerplate and construction provisions — whether a court will give them the effect they claim |
| [`ACD-1.0.review-responses-meta.md`](ACD-1.0.review-responses-meta.md) | Mixed; answers in English | Objections about the instrument's provenance, name, stewardship, versioning and machine-readability |
| [`ACD-1.7.review-responses.md`](ACD-1.7.review-responses.md) | **English**, with short Japanese notes | Anticipated objections to the 1.7 draft, which is not the version to be submitted |
| [`ACD-1.0.discussion-log.md`](ACD-1.0.discussion-log.md) | Japanese | Reserved for **actual** feedback once it arrives. Deliberately not filled with guesses |

**The documents a reviewer is most likely to want are already in English**: the objection map, the
adverse case, the errata, this page, the question index, the submission packet, and both of the
anticipated-response files that deal with clauses and with comparison. What is Japanese is mostly
the clause-by-clause reference, the jurisdiction map, the analysis in the register, and
`READY-TO-SUBMIT.md`.

If something you need is only in Japanese and matters to your review, say so on the list and it
will be translated. Nothing here is withheld — the language is an artefact of who wrote it, not
a choice about who should read it.

### The rest of the directory, in one line each

The table above is where to start. It is not the inventory, and until 2026-09-20 this page did
not mention the following files at all — including the register of what we believe stands
between this instrument and approval, which is the most self-critical thing here.

| File | Language | What is in it |
|---|---|---|
| [`ACD-OSI-BOTTLENECKS.md`](ACD-OSI-BOTTLENECKS.md) | Mixed | **The register of what we think blocks approval** — fifteen entries with severity, who can move each, and none marked resolved |
| [`ACD-OSI-BOTTLENECKS-EXTERNAL.md`](ACD-OSI-BOTTLENECKS-EXTERNAL.md) | Japanese | The entries whose answer is not ours to give (legal review, adoption, the gap question, the moderator decision) |
| [`ACD-1.0.review-precedents.md`](ACD-1.0.review-precedents.md) | Japanese, quoting English verbatim | What this list has actually done to submissions of our shape, read from the archives. Two parts were split out by subject: [`ACD-1.0.review-doctrine.md`](ACD-1.0.review-doctrine.md) (doctrine argued on the lists, applied to particular ACD clauses) and [`ACD-1.0.review-outcomes.md`](ACD-1.0.review-outcomes.md) (what OSI did and said: votes, practice, handling after approval, holding back) — both Japanese, quoting the archive in English. |
| [`ACD-1.0.review-corpus.md`](ACD-1.0.review-corpus.md) | Japanese, quoting English verbatim | Measurements over the archives as a whole, as distinct from readings of single threads |
| [`ACD-1.0.review-rules.md`](ACD-1.0.review-rules.md) | Japanese, quoting English verbatim | The OSI's own published pages, read at source and applied criterion by criterion |
| [`ACD-1.0.board-decisions.md`](ACD-1.0.board-decisions.md) | Japanese, quoting English verbatim | The board's published minutes, read alongside the Chair's decision notices on `license-review`. Distinguish the decision from earlier recommendations and individual discussion; neither source alone is assumed complete |
| [`ACD-1.0.reviewer-positions.md`](ACD-1.0.reviewer-positions.md) / [`ACD-1.0.review-labels.md`](ACD-1.0.review-labels.md) | Japanese | Positions taken by named participants, and the labels this list uses for licences like this one |
| [`AUDIT-LEDGER.md`](AUDIT-LEDGER.md) | Japanese | How each class of claim in this dossier was verified, with the counts and the residue |
| [`BLIND-SPOTS.md`](BLIND-SPOTS.md) | Japanese | The dimensions we have used to look for our own defects, and the ones we have not |
| [`PEER-REVIEW-WATCH.md`](PEER-REVIEW-WATCH.md) | Japanese | Contemporary instruments under review, and what we would change if each is approved, rejected, revised or stalls |
| [`ACD-1.1-CHANGELIST.md`](ACD-1.1-CHANGELIST.md) / [`ACD-1.2-CHANGELIST.md`](ACD-1.2-CHANGELIST.md) / [`ACD-1.3-CHANGELIST.md`](ACD-1.3-CHANGELIST.md) / [`ACD-1.4-CHANGELIST.md`](ACD-1.4-CHANGELIST.md) / [`ACD-1.5-CHANGELIST.md`](ACD-1.5-CHANGELIST.md) / [`ACD-1.6-CHANGELIST.md`](ACD-1.6-CHANGELIST.md) / [`ACD-1.7-CHANGELIST.md`](ACD-1.7-CHANGELIST.md) | Japanese | What each successor changes, and why, one erratum at a time |
| [`ACD-1.1-SELF-AUDIT.md`](ACD-1.1-SELF-AUDIT.md) | Japanese | Defects the successor drafts introduce themselves |
| [`ACD-1.4-ADVERSARIAL-TRIAGE.md`](ACD-1.4-ADVERSARIAL-TRIAGE.md) | Japanese | An external adversarial audit of the 1.4 draft (172 points, supplied 2026-11-01), triaged one row at a time: what was already known, what is a deliberate trade, what needs counsel, and what was new and repaired in the draft. **An AI-written review, not a legal review** |
| [`ACD-1.0.dig-2026-09.md`](ACD-1.0.dig-2026-09.md) | Japanese | The record of one archive excavation, kept because the method is reusable |

## What is not being asked for

Approval would mean the licence conforms to the Open Source Definition. It would not mean it is
recommended, popular or preferred. This submission makes no claim to those, and the honest
position is the narrow one.
