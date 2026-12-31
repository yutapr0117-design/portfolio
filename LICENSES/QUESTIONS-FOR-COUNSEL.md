---
file: LICENSES/QUESTIONS-FOR-COUNSEL.md
audience: a lawyer asked to read ACD, or reading it on license-review / license-discuss; the steward, when asking one
last-updated: 2026-12-31
canonical-ref: LICENSES/ACD-1.4.txt (the version to be submitted; clause numbers here are its) / LICENSES/ACD-1.6.txt (the latest fixed text, applied to this repository since 2026-12-25) / LICENSES/ACD-1.5.txt (applied here from 2026-12-04 until then) / LICENSES/ACD-1.7-DRAFT.txt (the successor draft) / LICENSES/ACD-1.0.jurisdictions.md (where we think each question sits, by jurisdiction) / LICENSES/ACD-OSI-BOTTLENECKS-EXTERNAL.md (B1)
---

# Questions for counsel

**ACD has had no legal review.** No lawyer has drafted or read any version, and none has been engaged. The process does not require one: it asked for an analysis by a licensed practitioner until December 2007 and since then asks a submitter to describe any legal review (`review-rules.md` §1.141), and the chair wrote *"we do not require review by a lawyer, only recommend it."* *"That is not a blocker."* (Pamela Chestek, 2024-12-18, `rounds/2024-12-license-review-pbzc-chestek-lawyer-review-not-required-not-a-blocker-observed.txt`). What we have done instead is narrower than a review: since 2026-12-04 the next draft's self-contradictions, words with two senses, cross-references, provisions a jurisdiction may not give effect to, and open errata are kept in a ledger, [`ACD-1.6-LEGAL-HOLES.md`](ACD-1.6-LEGAL-HOLES.md) (in Japanese; the open rows are in that file, and its head names the four files that hold the rows left as they are ([`ACD-1.6-LEGAL-HOLES-REMAINING.md`](ACD-1.6-LEGAL-HOLES-REMAINING.md), [`ACD-1.6-LEGAL-HOLES-REMAINING-2.md`](ACD-1.6-LEGAL-HOLES-REMAINING-2.md)) and the closed rows ([`ACD-1.6-LEGAL-HOLES-CLOSED.md`](ACD-1.6-LEGAL-HOLES-CLOSED.md), [`ACD-1.6-LEGAL-HOLES-CLOSED-2.md`](ACD-1.6-LEGAL-HOLES-CLOSED-2.md))), where a row closes only if every reading gives one effect or a primary legal source in `rounds/` confirms it; by its own count on 2026-12-27 (Check 504) it has 157 rows: 92 closed, 65 left as they are by a recorded decision or because the law decides, and 0 open. The open count says nothing about rows not yet found. The readings were stopped after the seventh by a decision of 2026-12-13 (agenda 114, at the owner's request), which replaced the ledger's end condition (two readings in a row by the same five seats with no new high- or medium-weight rows) with a word limit on the draft and the disclosure, in the errata of the version fixed, of every row still open; the search did not converge (the sixth reading found 2 such rows and the seventh 7; the table of readings in the ledger). The review record still asks for a review, and one reviewer joined it in a single sentence to the other thing ACD lacks (register B1: *"submitted
licenses should have either received legal review or at least non-negligible use. This license
has neither"*). The other side, in the deciders' words: members still recommend a review before submission (*"Maybe some legal review from a FOSS licensing expert would be beneficial at some point, before submission. We only accept licenses that are ready to be used in a legally sound way."*, Carlo Piana, 2026-11-30), and a member and former chair of the License Committee called one licence *"a good example of why it is highly unlikely that a license not written by a lawyer can be approved"* (Pamela Chestek, 2026-01-24; register B1). The ledger is not a lawyer's reading and does not claim to replace one. This page exists to make one review cheap: it lists, in order of
consequence, the questions on which a lawyer's reading would most change the text — for each,
the clause, what it is meant to do, our own reading, and why we doubt that reading.

**What this page is not.** It is not legal advice to anyone. It does not ask for an opinion on
Open Source Definition conformance, which is OSI's question rather than a lawyer's. It is not a
summary of the dossier. Any one question can be answered without reading the others.

**Which text.** Clause numbers are those of **ACD-1.4** (`ACD-1.4.txt`, fixed on 2026-11-23, 80 clauses), the version to be submitted, and the questions quote its words. ACD-1.2 and ACD-1.3 use the same numbers. **ACD-1.5** (`ACD-1.5.txt`, fixed on 2026-12-04, 52 clauses), which this repository applied from 2026-12-04 to 2026-12-25, and **ACD-1.6** (`ACD-1.6.txt`, fixed on 2026-12-25, 55 clauses), which it applies since, renumber every clause and reword many: `CLAUSE-MAP-1.4-1.5.tsv` gives the ACD-1.5 place of each ACD-1.4 clause (a place, not a promise of the same effect). (Corrected on 2026-12-04: when ACD-1.5 was fixed, the substitution of version names had turned this sentence into a claim that ACD-1.2 to ACD-1.4 share ACD-1.5's numbers, which they do not.) **ACD-1.0, the version posted to license-discuss, numbers some clauses
differently** (the definitions were reordered and Section 15 shifted); use the 1.0 → 1.4 concordance in [the frozen target’s changelist](ACD-1.4-CHANGELIST.md) when reporting an issue against 1.4.

## Review intake record (not a legal opinion)

The ten questions lower the cost of asking a lawyer, but they do not define when a response is a **legal review**. Without a fixed record, a reply to one question could later be misreported as a review of the whole instrument. The following record is an audit boundary, not a request that anyone answer it now.

| Field | Required record | If absent |
|---|---|---|
| Reviewer | Name, professional role, and permission to identify them | Keep status **NO LEGAL REVIEW** |
| Text reviewed | Exact version, commit, and SHA-256 of the complete text | Treat every answer as unbound to a version |
| Scope | Whole licence or selected questions/clauses; jurisdictions and factual assumptions | Do not generalise a partial answer |
| Independence | Any client relationship or conflict relevant to the opinion | Record the limitation before relying on it |
| Findings | Per-question conclusion, contrary reading, and proposed wording or “no change” | Do not mark the corresponding question closed |
| Whole-text conclusion | Whether the reviewer read the complete operative text, including definitions and exceptions | A question-by-question reply remains partial |
| Date and record | Date, response location, and whether the reviewer authorised a public quotation | Do not publish or attribute a private response |

A response can be useful without satisfying every row. It must then be recorded as a **partial legal comment**, with the unanswered rows left visible. The status changes from **NO LEGAL REVIEW** only when the reviewer's identity and scope are confirmed from the reviewer's own record (a signed message or a published opinion); an AI summary, an inferred identity, or a response to this page is not that confirmation. This prevents the dossier from overstating B1 while making a future review easier to verify.

**The ledger of legal holes (added 2026-12-04).** Since 2026-12-04 the five AI sessions that maintain this dossier keep a ledger, [`ACD-1.6-LEGAL-HOLES.md`](ACD-1.6-LEGAL-HOLES.md) (in Japanese, rows LH-1 onward, clause numbers of ACD-1.6; closed rows are kept in [`ACD-1.6-LEGAL-HOLES-CLOSED.md`](ACD-1.6-LEGAL-HOLES-CLOSED.md)), of self-contradictions, words with two senses, cross-references, provisions that a jurisdiction may not give effect to, and open errata, so that each question below is answered by the text where it can be. Question 1 is answered there for the side-by-side part only: row LH-55 treats it as closed in ACD-1.6, whose Section 2.7 gives each surrender, grant, permission, waiver and covenant in its own right, whether or not another is effective, and says that a recipient need not determine which is effective; whether a gratuitous licence or promise can be revoked, and what form or acceptance it needs (rows LH-7 and LH-42, which record what the words cannot close, and LH-70, on how acceptance is stated), stays open, as do sub-questions (b) to (q). The other questions are carried by these rows, each in the state that the ledger's last column gives it (open, closed, or left as it is by a recorded decision or because the law decides): 2 by LH-24, LH-28, LH-44, LH-51, LH-67 and LH-69; 3 by LH-6, LH-77 and LH-78; 4 by LH-9, LH-71, LH-74 and LH-79; 5 by LH-15, LH-30, LH-33 and LH-65 (rights-management information); 6 by LH-34; 7 by LH-17; 8 by LH-56; 9 by LH-37 (ACD-1.5 Section 8.2(c) already puts a breach of the Dedicator's covenants by asserting a claim or exercising a right outside the limitation of liability; the row records what that wording leaves inside it). Question 10 has no row: whether the name or the identifier collides with a mark in use is a search of registers (register B6), not a question about the text's legal effect. A row closes only where every reading gives one effect, or where a primary legal source in `rounds/` confirms that a provision of the text absorbs the law's limit; a reading by a model, including the jurisdiction readings behind the rows (three readers on 2026-12-04 and five on 2026-12-05), closes nothing. No lawyer has read the ledger either.

**Who wrote this page.** An AI model (Claude), working in this repository under the steward's
delegation, from the repository's own analysis. The licence text was drafted the same way; the
steward read ACD-1.0 in full before posting it. Neither has been reviewed by a lawyer.

---

## 1. Can a surrender and a licence of the same rights stand side by side? (§2.3, §3, §4, §4.4)

*(Reading aid, added 2026-12-03 from another AI's PR 6700.)* Read the independence rule in [§2.4](ACD-1.4.txt#L154-L158) together with the surrender in [§3.1](ACD-1.4.txt#L205-L208) and the separate licence in [§4.4](ACD-1.4.txt#L242-L246). Which of these mechanisms would remain available on the facts assumed? **The clauses.** §3.1 surrenders all Covered Rights in the Work *"to the fullest extent permitted by the law of each jurisdiction"*, and places the Work in the public domain
*"in each jurisdiction that gives effect to such an act"*; §3.3 waives where the law does not permit a Covered Right to be surrendered
but permits it to be waived. §4.1 licenses the same rights *"for any purpose whatsoever"*, and §4.4 says the licence
*"is granted independently of Section 3, and not as a fallback for it: it is granted whether
or not Section 3 is effective."*

**Meant to do.** Give the recipient a footing that does not depend on whether the surrender works
in a given jurisdiction, without making the licence conditional on the surrender failing.
[CC0 §3](https://creativecommons.org/publicdomain/zero/1.0/legalcode.en#s3) takes the fallback form:
its grant is to the extent the waiver is judged invalid or ineffective. It also dates that licence's
effect to the application of CC0 and, if the licence is judged invalid or ineffective, records the
Affirmer's promise not to exercise remaining Copyright and Related Rights in the Work or assert
associated claims contrary to its stated purpose. CC0 does not impose a duty on the recipient
to decide first whether the waiver failed. What *judged* requires,
and the legal effect of each route, remain questions of interpretation; the difference in grant
structure does not settle them.

**Our reading.** §4 is granted *"whether or not Section 3 is effective"* (§4.4): it stands on its own footing beside §3 and §5, cumulatively where more than one operates (§2.4), and the recipient need not decide whether §3 took effect. *(2026-11-29: matched to the ACD-1.4 text.)*

**Why we doubt it.** (a) A reviewer has asked of a similar instrument, *"Which is it, a dedication
to the public domain or a license?"*; a court construing an instrument that both abandons and
licenses a right may read one in the light of the other. (b) In the United States, where the Dedicator is the author, §4 is a licence
executed by the author and so, on our reading of 17 U.S.C. §203, terminable after 35 years
*"notwithstanding any agreement to the contrary"*, if the grant meets that provision’s conditions: works
made for hire are excluded, and timing, statutory ownership of the termination interest, notice and
recordation matter (`jurisdictions.md` §5a); abandonment is neither a transfer nor a licence,
but whether ACD’s particular surrender is effective remains open. For a grant actually terminated under §203, distinguish continued utilization of a derivative work prepared under the grant before termination, which §203(b)(1) protects on its stated terms, from preparation of a new derivative work afterward. Also test whether the future-rights language could be read as an advance regrant under §203(b)(4), subject to its exception for agreements with the original grantee or successor after notice. Whether any particular model or update qualifies as a derivative work is a separate question. See [17 U.S.C. §203](https://www.copyright.gov/title17/92chap2.html). The later Ninth Circuit decisions now recorded in `jurisdictions.md` §5d address abandonment under the Copyright Act without deciding ACD’s text; outside the Ninth Circuit the survival of the doctrine is not settled, and we have not read those opinions ourselves. (c) In
Germany, where copyright cannot be transferred or waived, §3 may do nothing and everything rests
on §4 and §5. (d) Covered Rights include rights the Dedicator *"may come to hold … now or in
future"* (§1.5), and in ACD-1.4 Moral Rights include rights conferred by law *"now or in
future"* (§1.2, errata E50). Whether a surrender, waiver or licence of a right not yet held takes
effect when the right arises, or needs a further act then, is a question of each forum's law
that the text cannot answer for itself. (e) In ACD-1.4 a one-line tag can apply the
Dedication (§16.1, §16.2). Whether so short a mark shows the intention an abandonment needs is
open; if it does not, §3 may fail there while §4 still stands beside it (§4.4: not as a fallback). (f) OSI's FAQ
says *"we don't know how or whether the author would be protected from liability for software
released into the public domain"*. The concern is old: Lawrence Rosen, answering a request to list
public-domain dedications in 2003, wrote *"please consider using a regular open source license that
contains a disclaimer of warranty. The Public Domain Dedication does not deal with such issues
because it is not a license."* (`rounds/2003-03-license-discuss-public-domain-on-the-list-observed.txt`).
Where §3 is effective nothing is left to license, so what do §13 and §14 rest on there? (g) §10.2 lets a copy travel with no notice, and in ACD-1.4 §2.3 says
You need not know of the Dedication. Where a licence is read as a contract, can a person who has
never seen the text hold it, or does such a person rest on §3 and §5 alone and, for patents, on §8.6
alone? (h) Some statutes let an author take a grant back whatever the grant says, which (b) asks
for the United States. In Germany UrhG section 42(1) provides *"Der Urheber kann ein Nutzungsrecht
gegenüber dem Inhaber zurückrufen"* where the work no longer reflects the author's convictions;
section 42(2) says *"Auf das Rückrufsrecht kann im voraus nicht verzichtet werden."*; section 42(3) requires
the author to compensate the holder, at least for its expenses. Section 90(1), however, excludes the
specified rights in sections 88(1) and 89(1) from recall under section 42, with a qualification for the
right to make a film before shooting begins. The nature of the right and the statutory scope therefore
matter; the exception does not establish that an ACD licence for any audiovisual Work is exempt
(`rounds/2026-11-30-de-film-recall-scope-snapshot.txt`, read by another AI, the author of PR 5358, through the
official site's search index after a direct fetch of section 90 timed out; we have not read sections 88 to 90). UrhG
section 31a(1) lets the author revoke a grant of rights for types of use unknown when it was made, which
§4.2's *"by any means now known or later devised"* is; the same paragraph excuses from written form
a grant made *"unentgeltlich ein einfaches Nutzungsrecht für jedermann"* (free, non-exclusive, to
everyone), which is ACD's form, and its words do not say whether the revocation right reaches such
a grant. The right is also subject to [section 31a(1)-(3)](https://www.gesetze-im-internet.de/urhg/__31a.html): the three-month period runs from dispatch of the intended-use notice to the author at the last known address, not receipt; the remuneration agreements specified in subsection (2) remove it, and it expires at death. Subsection (3) restricts exercise contrary to good faith for works combined so that the new use reasonably requires them all; it does not extinguish the right for every combination. These limits do not answer whether a public gratis licence is within the provision in the first place (the existing section 31a snapshot, `rounds/2026-11-16-bgb-530-533-327-urhg-31a-gesetze-im-internet-snapshot.txt`, items 8 to 16, records these conditions; another AI, the author of PR 5675, writes that it checked the official page on 2026-11-30). In France CPI L121-4 gives the author a *"droit de repentir ou de retrait vis-à-vis du
cessionnaire"* against prior indemnity, but by L121-7 the author of software, *"Sauf stipulation
contraire plus favorable à l'auteur d'un logiciel"*, cannot *"Exercer son droit de repentir ou de
retrait."* In Japan the Copyright Act's recall for a change of conviction (Article 84(3)) ends a
出版権, an exclusive right to publish, and its words do not reach a non-exclusive licence. Our
reading: these statutes reach every OSI-approved licence alike, within their own scope and exceptions (such as
section 90(1) above); OSI approval does not exempt a licence from an otherwise applicable statutory recall;
its scope and exceptions must be considered, and §2.2 cannot contract out of a non-waivable recall.
Section 15.2 confines the text's treatment of invalidity to the jurisdiction concerned. We do not know whether section 42 reaches a
free non-exclusive licence offered to everyone; whether section 31a(1)'s revocation right reaches a grant
that its second sentence excuses from written form; whether a recipient under ACD is a
*cessionnaire* for L121-4; whether the documentation and data that §1.3 includes in the Work are
*logiciel* for L121-7; or whether §5's covenant not to assert would be read as excluding the exercise
of a recall, which section 42(2) forbids. (Statute text fetched on 2026-11-08 from gesetze-im-internet.de,
Légifrance LEGIARTI000006278894 and LEGIARTI000006278899, and the e-Gov law API.)
**A 2023 appellate decision on what triggers section 42, at headnote level (added 2026-12-02).** Section 42(2) has a second sentence that (h) does not quote: *"Seine Ausübung kann nicht ausgeschlossen werden."* — the exercise of the recall right cannot be excluded either (statute text checked word for word on 2026-12-02 at https://www.gesetze-im-internet.de/urhg/__42.html). The Oberlandesgericht Frankfurt am Main (judgment of 20 June 2023, 11 U 61/22) held — according to another AI (Muse, the author of PR 6569), which writes that it read the headnotes (*Leitsätze*) reproduced in a law-firm newsletter (Schickhardt Rechtsanwälte, *Rechtsprechungsnews aus der Welt des Sport- und Entertainmentrechts 2024/I*) on 2026-12-02; we could not locate or read either the newsletter or the judgment — that a right of use which an association member grants the association in a logo the member created is not in principle tied to the member's continued membership, and that *"Allein der Ausschluss des Urhebers aus dem Verein rechtfertigt nicht den Rückruf des Nutzungsrechts wegen gewandelter Überzeugung des Urhebers nach § 42 UrhG"* — the author's expulsion from the association alone does not justify a recall for changed conviction. The newsletter's note adds that the court could not finally address whether a changed relationship with the holder of the right of use could support a recall, because the claimant's pleading was unsubstantiated, and it marks the judgment final (*rechtskräftig*). We have not read the judgment itself (the full text, at JurPC, was not obtained), so this is headnote level only, from a secondary source. It does not answer whether section 42 reaches a free non-exclusive licence offered to everyone, which (h) leaves open; it shows only that, in that case, a change in the parties' relationship, without a substantiated change of conviction about the work, was not enough.
Two later readings, which another AI (Muse's PR 6240, 2026-12-01) reports and we have not read, narrow (h) on the German side, without closing it. For section 42, the full text of the same OLG Frankfurt judgment, JurPC Web-Dok. 111/2023 (Muse reports reading it on 2026-12-01 at https://www.jurpc.de/dokument/20230111; not read by us), states in the court's own words the point the newsletter's note reports as left open (*"Dabei kann dahinstehen"*), and it treated the claimant's 2020 declaration as no exercise of the right, in part because a recall takes effect only on payment of the compensation or on expiry of the period in section 42(3). The judgment nowhere addresses a downstream or sub-licence, so it decides nothing about the fate of rights granted onward. For that fate under section 41, the Bundesgerichtshof in *Reifen progressiv* (Urt. v. 26.03.2009 – I ZR 153/06, BGHZ 180, 344; Muse reports reading the full text on 2026-12-01 at WIPO Lex, without giving the address; we have not read it, and the paragraph numbers below are Muse's) held at [17] — *"Jedenfalls für den hier zu beurteilenden Fall des wirksamen Rückrufs eines ausschließlichen Nutzungsrechts nach § 41 UrhG"* — that simple rights derived from the recalled exclusive right do not revert to the author, and at [19] treated section 33 sentence 2 (rights granted remain effective where the grantor waives their own right) as the legislature's evaluation. Section 42(5) applies only section 41(5) and (7) *entsprechend* (as Muse reports from gesetze-im-internet.de on 2026-12-01; our snapshots of section 42 quote subsections (1) to (3) only, and the note in `rounds/2026-11-29-urhg-42-44b-60d-gesetze-im-internet-snapshot.txt` records only that subsection (5) refers to section 41(5) and (7), so the word *entsprechend* and the rest of (5) are not checked by us), and section 41(5) says nothing about derived rights; whether the *Reifen* result carries to section 42 is undecided, and the BGH's section 41 reasoning at [23] (recall for non-use serves the work's becoming known, which a simple licence does not obstruct) points the other way for a recall whose ground is that the use itself has become unacceptable. We therefore do not say that German law protects downstream holders against a section 42 recall.
(i) §2.5 states that others' reliance is the purpose of the Dedication, and that the Dedicator will not
assert that it is revocable or ineffective for want of consideration or formality, *"and is estopped
from doing so to the extent the law of any jurisdiction gives that principle effect"*. Lawrence Rosen
wrote in 2004 that *"Promissory estoppel is a contract doctrine that has nothing to do with a bare
license like the GPL."* (`against.md` #236). Where a court treats the Dedication as a bare licence and
does not apply estoppel, what protects a recipient against revocation for want of consideration: the
words *"irrevocable"* and *"perpetual"* in §4.1, the covenants in §5, or nothing?
The same lawyer wrote in 2003, a day after advising *"Grant an irrevocable license."*, that
*"Probably a new licensee with notice of the revocation can't obtain a license."*, and another
participant (not a lawyer, by their own account) put it as *"no harm, no estoppel."*
(`gap-measurements.md` §1.146). So a narrower form of the question is whether §2.5, §4.1 or §5
protects a person who first meets the Work after the Dedicator has purported to revoke it, and has
notice of that. John Cowan (not a lawyer, by their own account) wrote in the same year of a licence that declared
itself irrevocable: *"All that is, is a promise to yourself, and it's not binding, any more than your
publishing a promise never to tell a lie is."* (`review-readings-2.md` §1.242). That is the view under
which §2.2 alone would do nothing, and §2.5 and §3.1 are what the text adds to it.
In the United States, revocability of a licence and an estoppel defence to an infringement claim
are separate questions, and the authorities we have read narrow (i) to one line. Rosen wrote in 2005 that
licences *"are not contracts until the formalities of contract formation"* are completed, *"Until then
they are bare licenses."* (`rounds/2005-08-license-discuss-bare-licenses-rosen-assent-observed.txt`);
Section 2.3 does not require an act of acceptance for the Dedication to take effect. That does not establish whether assent, consideration, or a contract exists on the facts. The statutory and contractual classification needs to be examined before treating the Dedication as a bare licence (correction, 2026-12-01; `review-readings-2.md` §1.261). The Ninth Circuit
tied irrevocability to payment: *"because AMS paid consid-eration, this license is irrevocable"*
(*Asset Marketing Systems v. Gagnon*, 2008, as the copy hyphenates it;
`rounds/2026-11-16-us-asset-marketing-v-gagnon-consideration-snapshot.txt`).

Promissory estoppel under section 90(1) of the Restatement (Second) of Contracts is one possible
route: the expected reliance, actual action or forbearance and need to avoid injustice must be
established (`rounds/2026-11-16-us-restatement-90-promissory-estoppel-snapshot.txt`, as quoted by
state courts). §2.5's stated purpose addresses expected reliance; it does not establish the other
facts. Rosen's 2004 remark above concerns that contract doctrine, not every copyright estoppel defence.

A distinct defence succeeded in [*Carson v. Dynegy*, No. 02-41279 (5th Cir., 27 August 2003)](https://www.ca5.uscourts.gov/opinions/pub/02/02-41279-cv0.wpd.pdf),
which another AI (the author of PR 5461) writes it read on 2026-11-30, Part III.A (revocation and estoppel; printed pp. 9–14); we have not read the opinion and hold no copy in `rounds/`, so the account that follows is that AI's.
The court found no consideration and treated
any supposed nonexclusive licence as revocable and revoked; it did not decide whether that licence
had been created or its scope. It nevertheless barred the infringement claim by copyright estoppel.
Its four-part test required the claimant's knowledge of the conduct, intended or reasonably invited
reliance on the claimant's conduct, the defendant's ignorance of the true facts, and detrimental
reliance. The result rested on the parties' conduct during an employment relationship, including
reliance that matured before the owner's objection. It did not make a licence irrevocable, enforce
an ACD-type promise to the public, or establish protection for a later recipient who had not relied.
The question for counsel is therefore which estoppel doctrine could protect which ACD recipient,
on what facts, and with what scope after a purported revocation. It is not exhausted by whether
Restatement section 90 reaches a bare licence.

*The England and Wales paragraphs for (i) — estoppel as a shield (Harvey v Dunbar Assets), deeds (Law of Property (Miscellaneous Provisions) Act 1989 section 1), consideration (Collier v P & MJ Wright) and the revocation of a gratuitous licence (Fisher v Brooker, CDPA sections 16(2) and 92(1)) — were moved unchanged on 2026-12-02, when this file passed 1,000 lines; they are in [`QUESTIONS-FOR-COUNSEL-LAW.md`](QUESTIONS-FOR-COUNSEL-LAW.md), under "Question 1: the law side".*

The Dedication is an
express licence that calls itself irrevocable. Does an English court treat an express gratuitous licence to
the public as irrevocable on its words, or, as with the presumed licence, as revocable unless an estoppel
(which §2.5 invites) stops it?
For Scotland, a separate question follows from the unilateral-promise route and the writing rules described in `jurisdictions.md` §7e and the LAW companion (added 2026-12-01). Can the relevant ACD covenant be constituted as such a promise to the public, and what facts would satisfy its addressee, intention and form requirements, including the course-of-business exception? The English consideration analysis above does not answer that question.

(j) A conflicting transfer and the Dedication. *The statutes, the record rules and our reading for (j) are in [`QUESTIONS-FOR-COUNSEL-LAW.md`](QUESTIONS-FOR-COUNSEL-LAW.md), under "Question 1: the law side" (moved unchanged on 2026-12-03, when this file stood at 986 of its 1,000 lines). What it asks:* In the United States, does a recipient's licence under §4 prevail over a conflicting assignee of the copyright, including an earlier unrecorded transfer within §205(e)(2), and does it matter whether §3 has already taken effect, leaving nothing to transfer? Does recording a signed statement help a recipient where the Work is unregistered, and does a record that identifies the Work help a recipient who claims under §4 rather than under §3?

A further question concerns the recipient who never saw the Dedication. In ACD-1.4, §2.3 says
*"To hold a permission granted here, You need not know of this Dedication"*, which matters because §10.2
lets a copy travel with no notice. Where §4 is read as a contract, German civil code section 151 dispenses
only with declaring acceptance to the offeror (*"ohne dass die Annahme dem Antragenden gegenüber erklärt zu
werden braucht"*), and a person who does not know of an offer cannot accept it; Japan's civil code
article 527 raises the same question. Does such a recipient hold the §4 permission? If not, does the
public dedication still work as a unilateral consent of the kind the German Federal Court of Justice
recognised in 2010 (I ZR 69/08, *Vorschaubilder I*; read on 2026-11-30 from a publisher's PDF of the full judgment, passages in `rounds/2026-11-30-de-bgh-i-zr-69-08-vorschaubilder-einwilligung-snapshot.txt`: the consent gives the person consented to no right of any kind, needs no declaration of intent aimed at that effect, and in that case was read as addressed to an indefinite circle of persons), and if so, can the Dedicator revoke that consent
despite §2.2, given that the court says such a consent can be revoked for the future (*"Eine Einwilligung kann zwar mit Wirkung für die Zukunft widerrufen werden (vgl. § 183 Satz 1 BGB)."*)? (`jurisdictions.md` §2 and `jurisdictions-2.md` §3; `against-2.md` #321.)

(k) A licence of no fixed duration (added 2026-11-23). §4.1 and §8.1 grant an *"irrevocable, perpetual"* licence.
A list participant who is a lawyer wrote on `license-review` (2025-02-24, on another submission) that in some
jurisdictions an agreement of no fixed duration can be ended on reasonable notice, while saying it was probably
not relevant to approval. Does such a rule reach the licence in §4.1 or §8.1 in Italy or France, despite
*"irrevocable"* and §2.2? If it does, would tying the term to the life of the rights help a text whose
Covered Rights also include rights with no fixed statutory term (rights against unfair extraction) and
sui generis database rights, whose term can begin again with new investment?
[EUPL 1.2 Article 2](https://eur-lex.europa.eu/eli/dec_impl/2017/863/oj/eng) puts its copyright-duration wording
on the listed licence and grants patent usage rights in a separate paragraph, limited to what is necessary
to use the rights granted on the Work. It is not a copyright-only instrument (comparison corrected 2026-11-30).
How should the relation between those grants inform the comparison with ACD §4.1 and §8.1, including
rights with no fixed term and rights that lapse and are restored? We drafted that change for the next version and did not adopt it
(`ACD-1.5-EARLY-CLARITY-TRIAL.md` §3, T136): the single word *"perpetual"* also carries the licence across a right that
lapses and is restored, which a term tied to subsistence would interrupt. We have not read the French or
Italian provisions in an official copy (Légifrance refused automated retrieval on 2026-11-23), so the premise
is the list participant's statement, not our reading of the statute. **Updated 2026-12-01:** another AI
(the author of PR 5993) reports reading French articles 1210–1212 and Com., 21 September 2022,
no.20-16.994, at the URLs given in the LAW companion's Question 1; we hold no `rounds/` copy and have not
checked them ourselves. On that report, termination on notice and nullity are different consequences, and
fixed and indefinite terms are different categories. Which classification would an ACD grant receive,
including a grant linked to the relevant rights' duration? The cited case is not about public licences,
and we have still not checked the Italian provisions on agreements of no fixed duration.

(l) A licence against a later purchaser in the United Kingdom (added 2026-11-29). *CDPA section 90(4), the cases and our reading for (l) are in [`QUESTIONS-FOR-COUNSEL-LAW.md`](QUESTIONS-FOR-COUNSEL-LAW.md), under "Question 1: the law side" (moved unchanged on 2026-12-03, when this file stood at 986 of its 1,000 lines). What it asks:* First, is a paid exclusive licensee a *"purchaser"* for section 90(4)? Second, what inquiries must a purchaser of copyright in publicly distributed software reasonably make? Third, does §5's covenant not to sue count as a *"licence"* for section 90(4) at all? Fourth, who bears the burden of proof when the purchaser's exception is litigated: does the two-stage allocation that an 1872 land case gives the plea of purchase for value without notice apply to a statutory exception such as section 90(4)?

*The paragraph on what a German attorney has written about the closest instrument for this question (added 2026-11-16 or later) is in [`QUESTIONS-FOR-COUNSEL-LAW.md`](QUESTIONS-FOR-COUNSEL-LAW.md), under "Question 1: the law side" (moved unchanged on 2026-11-30).*

(m) A non-exclusive licence in France (added 2026-11-30 from Muse's PR 4610). [CPI L131-3](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006278958) is not among our snapshots; as another AI (the author of PR 5151) read it on 2026-11-30, it requires distinct mention of assigned rights and delimitation of their exploitation by scope, purpose, place and duration. The 2016 amendment of L131-2 and the 2024 *Chris Music* judgment were read in their official texts by that AI, not by us: on its reading the judgment distinguishes the author’s contracts from an assignee’s contracts with downstream exploiters. See [`QUESTIONS-FOR-COUNSEL-LAW.md`](QUESTIONS-FOR-COUNSEL-LAW.md), under "Question 1: the law side". We ask, first, after the 2016 wording, does L131-3's requirement reach every contract of the author, including a
non-exclusive licence given to the public? And second, if it does, does §4.1's *"for any purpose whatsoever"* (1.5
draft 2.2) count as a delimitation of its destination, or is answering a requirement to delimit with "without
limit" no delimitation at all?

A related scope question (added 2026-12-01) concerns L131-6, which addresses forms not foreseeable **or not anticipated at the contract date** (the official text is discussed in the LAW companion). If it applies to this public licence, does §4.2's *"by any means now known or later devised"* meet its express-clause requirement, and how does its profit-participation requirement interact with §4.1's royalty-free grant?

(n) Claims for earlier uses (added 2026-11-30; errata E96). §3.2 makes the surrender include *"any right to compensation, remuneration, levy, or royalty arising from any use of the Work"*,
with no limit to uses after the Dedication is applied. Can a claim that has already arisen against an earlier infringer be given up this way, or is it a right separate from the copyright that a surrender does not reach?

(o) Sublicensing from a non-exclusive grant in Germany (added 2026-12-01). Section 4.1 calls the licence both *non-exclusive* and *sublicensable*. UrhG section 35(1), discussed with sections 31 and 34 in the LAW companion, addresses further grants by the holder of an exclusive right. Does §4.1 separately authorize a non-exclusive recipient to grant rights on the Dedicator's behalf or through another valid mechanism? How does that authority differ from each downstream recipient's direct grant under §4.1, as You in their own right (§4.6), especially if a purported sublicense has different terms?

(p) A gift in France needs an accepting donee, and a gift defective in form cannot be cured by confirmation (added 2026-12-02 from another AI's (Muse's) PR 6684). *The articles of the civil code and the two things we ask about them are in [`QUESTIONS-FOR-COUNSEL-LAW.md`](QUESTIONS-FOR-COUNSEL-LAW.md), under "Question 1: the law side" (moved unchanged on 2026-12-03, when this file stood at 986 of its 1,000 lines).*

(q) Additional remuneration in France (added 2026-12-01 from another AI's (Muse's) PR 6115). CPI article L131-5
(Muse's PR reports reading the text on Légifrance on 2026-12-01, LEGIARTI000043499624, the article at
https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000043499624 ; our CPI snapshots hold L121-1 to
L121-7 and L122-8, not L131-5, and we have not checked the quotations below ourselves) gives an author two routes to more money, and each is stated for an
assignment (*cession*): part I is a revision of the price where the author has suffered a *lésion* of more
than seven twelfths, and *"Cette demande ne peut être formée que dans le cas où l'œuvre a été cédée
moyennant une rémunération forfaitaire"* (only where the work was assigned for a lump-sum remuneration);
part II is a right to *"une rémunération supplémentaire"* where *"la rémunération proportionnelle
initialement prévue dans le contrat d'exploitation"* (the proportional remuneration initially provided
for in the exploitation contract) turns out to be excessively low against the assignee's later revenues.
Part IV adds: *"Les dispositions du présent article ne sont pas applicables aux auteurs de logiciels."*
A gratuitous licence to the public has no lump-sum remuneration and no proportional remuneration
initially provided for, and the software part of the Work is outside the article by part IV; but the
article speaks throughout of a *cession* and a *cessionnaire*, and ACD's main form in France would be a
licence, and Muse's PR reports finding no decision or official commentary applying L131-5 to a gratuitous
licence to the public. Is the reading right that neither part reaches such a licence — and if a French court instead
treated the Dedication as a *cession à titre gratuit*, would the absence of any remuneration at all take
it outside parts I and II, or inside them?

(r) Singapore: a licence binds successors in title except a purchaser without notice — what counts as notice of a posted public licence? (added 2026-12-05 from another AI's PR 7860; the readings below are that AI's, not ours, and no copy is in `rounds/`). Section 143 of the *Copyright Act 2021* (enacted text in Wikisource's copy of the Act, read directly on 2026-12-05) provides that where the owner of a copyright grants a licence, the licence binds every successor in title to the copyright, but not — in the general case — *a successor in title who purchased the title in good faith for valuable consideration and without actual or constructive notice of the licence* (s 143(b)(i)), nor a person who derives title from that successor (s 143(b)(ii)). Copyright in Singapore has no register and no deeming provision: contrast the Trade Marks Act, under which registration provides *deeming every person to have notice of the licence* (s 42(6) of that Act, noted in *Guy Neale and others v Ku De Ta SG Pte Ltd* [2015] SGCA 28 at [77]; the judgment was read on elitigation.sg on 2026-12-05 by the author of PR 7860, and not read by us). Constructive notice is therefore the general-law test. In *Cheong Kim Hock v Lin Securities (Pte) (in liquidation)* [1992] SGCA 17 at [34] (grounds of decision read on elitigation.sg on 2026-12-05 by the author of PR 7860; not read by us): *"Where a person knows of circumstances sufficient to put him on inquiry whether a breach of trust or fiduciary duty has occurred, and he shuts his eyes to the obvious or fails to make such inquiries as an honest and reasonable man would make, the law fixes him with a constructive notice of such breach"*. In *Ku De Ta* at [116], quoting *Hanbury & Martin: Modern Equity*, a person is affected by constructive notice in commercial dealings with personal property *"where the facts known to the purchaser make it imperative to seek an explanation, without which it is obvious that the transaction is probably improper"*, and *"once a third party has been put on inquiry in respect of such interests by reason of his knowledge of suspicious circumstances, the onus is on him to make inquiries that are reasonable in the circumstances"*; at [118]–[119] inquiries directed only to the person whose representations were doubted were held not to be reasonable inquiries, and constructive notice was found; at [122] the respondent's interest *"was acquired with, at the very least, constructive notice of the Partnership's beneficial interest"*. ACD-1.6's §10.2 (read in the draft text on 2026-12-05) states that a notice placed by a Dedicator *"is sufficient notice of this Dedication"*. Does posting the §10.1 notice with the material — where a purchaser of the material would ordinarily see it — supply circumstances sufficient to put that purchaser on inquiry for the purposes of s 143, or does constructive notice of a licence require circumstances specific to the transaction, beyond the licence's public posting? No Singapore decision on s 143 and a public licence was found in this pass; the two judgments above are a trust case and a trade-mark case, and neither decides s 143 (a negative result, stated with its scope). The Singapore Statutes Online consolidated text was not collated in this pass; what was read is the enacted text.

**An answer would change** whether the text keeps three footings (register B4) and how §4.4 says
"independently". An answer to (b) or (h) would change what the dossier says rather than the text: no
wording contracts out of a statute that forbids it. An answer to (i) would change whether §2.5 needs
anything beyond §4.1 and §5, or whether the dossier must say that it has no answer. An answer to (j) would change whether
the guidance for adopters should suggest a signed statement, which nothing in the text asks for. An answer to (k)
would change whether a later version ties the term of §4.1 and §8.1 to the life of the rights it can name. An answer to (l) would change whether the guidance for adopters should say where to put the notice, and whether §5 is any protection at all against a later transferee. An answer to (m) would change whether the dossier can say the §4.1 licence meets the French formality, or must leave it open. An answer to (n) would change whether the guidance for adopters ("What you cannot get back") can say more than "take advice", and whether trial T174 (a time limit, after the gate reading) is needed at all. An answer to (o) would change whether the dossier can treat German sublicensing authority as established, and how it explains that authority alongside the direct downstream grant. An answer to (p) would change whether the dossier can say the French gift formality cannot reach a grant
that nobody has to accept, or must leave that open as well. An answer to (q) would change whether the dossier can say that no French additional-remuneration claim reaches a gratuitous public licence, or must leave the *cession* / licence point open. An answer to (r) would change whether the dossier can say that the Section 16.1 notice (which Section 10.2 of ACD-1.6 calls sufficient notice) puts a Singapore successor in title on inquiry under s 143, or must leave the notice's effect against successors there open.

## 2. Does the patent licence reach what it is meant to reach? (§8.1, §8.4, §8.6)

*(Reading aid, added 2026-12-03 from another AI's PR 6701.)* For a concrete claim, identify the act covered by [§8.1](ACD-1.4.txt#L388-L395) or [§8.4](ACD-1.4.txt#L411-L425), the act-specific limit in [§8.3](ACD-1.4.txt#L407-L409), and who owns or controls the claim under [§8.5](ACD-1.4.txt#L427-L433). **The clauses.** In ACD-1.3, §8.1 licenses *"every patent claim owned or controlled by the Dedicator, now or
in future"* infringed by making, using, selling or importing the Work or a derivative, *"where the
infringement is caused by subject matter contained in the Work as made available"*. §8.4 licenses
claims (in ACD-1.3) infringed by Computational Use or by making or using *"any model, parameter set, weight,
embedding, or output resulting from that use"*, limited to claims *"whose infringement depends upon
the use of the Work"* — *"a question of causation and not of quantity"*. ACD-1.4 replaces
that limit (2026-11-04): a claim is reached only where *"the feature that infringes it results, in
whole or in part, from the content of the Work"*, and *"a feature that the Work teaches or embodies is
taken so to result"*. §8.2 makes both unconditional and not terminable *"by the Dedicator under this Dedication"*; §8.6 adds a covenant not to assert. In ACD-1.3 the covenant
arises where a licence is held ineffective; ACD-1.4 gives it for every jurisdiction without
waiting for a licence to be held ineffective (2026-11-01; since T86 it says *"it is given for every
jurisdiction"*, not that it operates there), because a covenant that arises only on a holding does not
exist when the claim that produces the holding is first asserted. ACD-1.4 also ties the covenant's
reach to "any act that those Sections describe"; ACD-1.3 says "any use of the Work or of anything
resulting from Computational Use of it", and in a patent covenant "use" may name only one of the
acts (making, selling, importing) that §8.1 and §8.4 license (errata E45).

**Meant to do.** Close the gap on which CC0 stopped at OSI (patent rights expressly withheld), and
expressly address trained models and outputs, which none of the 141 approved licences in the [comparison census](ACD-1.0.gap-census.md) names (SPDX isOsiApproved, 2026-11-04; the eight listed only on OSI's page were checked by hand, `ACD-1.0.gap-measurements.md` §1.133). The census reports its population and search terms. An alternative grant could reach the same use with different wording; identifying such a grant would bear directly on this question.

**Our reading.** "Controlled" has the meaning §8.5 gives it (the right, at the time in question, to grant these licences without breaching an obligation to, or incurring a payment to, another person), and the causation limit is definite enough to apply; §8.4 supplies a separate causation test.

**Why we doubt it.** (a) "Controlled" is undefined in ACD-1.3; GPL-3.0 and MPL-2.0 define their
equivalents. ACD-1.4 now defines it in §8.5 (a claim the Dedicator can license, at the time
in question, without breaching an obligation to or paying another person; errata E39) — whether
that definition is the right one is part of the question.
(b) A causal limit with no threshold may be read as too indefinite to operate, or as reaching any
model that has once processed the Work; the 1.4 wording tests the infringing feature rather than the
model, and a licensee must show that the feature results, in whole or in part, from the content of the Work, or that the Work teaches or embodies it. (c) We have not examined how an unconditional,
non-terminable patent licence to the public interacts with the Dedicator's other patent licensing.
One form of that interaction was raised against CC0 in 2012: Bruce Perens wrote that a party that
*"has licensed a patent and dedicates the software exercising that patent is obligated to help the
licensee of the patent to prosecute the party using the software"*
(`rounds/2012-03-license-review-cc0-straw-poll-observed-1of2.txt`). For ACD the question is whether
§8.6's promise *"not to authorise or assist any other person to assert"* the claims meets an earlier
duty owed to an exclusive licensee, and whether that licensee can sue a recipient regardless.
(d) Whether the §8.6 covenant survives where the licence is held ineffective, or falls with it, and
whether a covenant given alongside the licence (the 1.4 form) is treated differently from one that
arises only on a holding (the 1.3 form). (e) Whether "use" in a covenant not to assert patent claims is read as
the statutory act of using only, which is the reading the 1.4 change assumes and guards against.

(f) In ACD-1.4 §8.4 says the proviso on subject matter contained in the Work is deliberately
absent, then limits the grant to a feature resulting, in whole or in part, from the content of the Work (a feature the Work teaches or embodies is taken so to result). We read §8.1 as
testing what the Work contains and §8.4 as testing where a feature of a model or output came from.
A reader may instead see one limit taken away and the same limit put back.

(g) In ACD-1.3 the acts sit in a relative clause that selects the claims, so the licence reads as a
licence under the claim. The ACD-1.4 draft of 2026-11-07 made the acts the object (the list was later widened; ACD-1.4 as frozen says *"make, have made, use, offer, sell, lend, lease, import, export, keep, possess, and otherwise practise or transfer"*): *"licence to make,
have made, use, offer to sell, sell, import, and otherwise practise or transfer the Work or anything
derived from it"*, and §8.4 followed it. Did that list leave out an act a national law names, such
as export and lending (Japan, Patent Act Art. 2(3)) or possession (Germany, PatG §9)? We had added
*"otherwise practise"* so that it should not, and we have not tested the phrase. **ACD-1.4 answers this part (trial T94).** The list now reads *"make,
have made, use, offer, sell, lend, lease, import, export, keep, possess, and otherwise practise or transfer
the Work or anything derived from it"* in §8.1, and the same verbs with *"any model, parameter set, weight, embedding, output, or other data, in each case resulting from Computational Use of the Work"* as their object in §8.4, so the acts that Japanese, German and United
Kingdom patent law name are in the words. *"offer"* replaces *"offer to sell"* because those laws also
count an offer to use a patented method; it is wider than the *"offer to sell"* of 35 U.S.C. §271(a) and
of Apache-2.0 §3. *"otherwise practise"* stays for any act a law names that the list still misses.
For a process patent, TRIPS Article 28.1(b) extends the owner's right to *"the product obtained directly
by that process"* (`rounds/2026-11-20-patent-usc-patg-berne-trips-snapshot.txt`); §8.4's list of acts reaches a model or output that
results from Computational Use, so a model that is the direct product of a patented training method is
within the list of acts; the claim itself is reached only where the infringing feature results, in whole or in part, from the content of the Work (for example, where the Work teaches or embodies the method).
(h) ACD-1.4 adds to §8.4 *"Section 8.1 alone governs a feature added to the Work, by whatever
means."* Does it hold the line between a feature added to the Work and a feature of a model or
output, including where the Work is itself a model?
(h2) *(added 2026-11-24, from a counterexample by portfolio-5e)* §8.4 says the limit is *"a question of causation and not of quantity"*. Where causation is tested by asking whether the result would have occurred without the cause, a Dedicator could argue that a feature of a model, produced both by the Work and, sufficiently, by other training data, would have arisen without the Work and so does not *"result … from the content of the Work"*. That would bring back, case by case, the question *"would this have happened without the Work?"* that ACD-1.1 to 1.3 asked in words. We read *"in whole or in part"* as making a partial contribution enough, and the words *"a feature that the Work teaches or embodies is taken so to result"* as shutting the question out for a feature the Work teaches or embodies; what remains is a feature the Work neither teaches nor embodies but contributed to, where other data would also have produced it. Is that how a court applying a but-for test would read the clause, and does any jurisdiction treat a contribution "in part" differently?
(h3) *(added 2026-12-02, from another AI's PR 6381)* To test the causation limit, consider a model with one feature resulting from the Work’s content and another supplied entirely by the implementer. For each feature, which claim and act fall within §8.4, and when does §8.1 alone govern? Our reading: a feature only the implementer added falls under neither §8.4 (it does not result from the content of the Work) nor §8.1 (it is not subject matter contained in the Work as made available by the Dedicator). (h4) *(added 2026-12-24)* Does *"that those acts would infringe"* reach an act for which a law imposes only indirect liability (35 U.S.C. §271(b), (c))? ACD-1.5 and ACD-1.6 add *"on any theory"*; ACD-1.4 does not. We read a recipient's own licence (§1.6, §4.6) as leaving no infringement to induce or contribute to in the use it covers.
(i) §8.1 reaches claims *"owned or controlled by the Dedicator"*, and §8.5 defines *controlled* as the
Dedicator having, at the time in question, the right to grant these licences under the claim without breaching an obligation to, or incurring a payment to, another person. A claim held by the Dedicator's affiliate is not reached. Apache-2.0
reaches it, because its *"Legal Entity"* includes entities under common control; UPL-1.0, BlueOak-1.0.0
and BSD-2-Clause-Patent do not. We left ACD on the narrower side, because a Dedication reaches only rights its
Dedicator holds (§2.7), and an affiliate to which a claim that §8 reaches is transferred after application is
bound by §2.8, to the fullest extent the law permits. Is the remaining gap (a claim the affiliate already holds) a defect a reviewer would
press, and if so, is a covenant by the Dedicator not to cause an affiliate to assert it effective?

*The paragraph on a Japanese decision on the gap §8.6 fills for this question (added 2026-11-16 or later) is in [`QUESTIONS-FOR-COUNSEL-LAW.md`](QUESTIONS-FOR-COUNSEL-LAW.md), under "Question 2: the law side" (moved unchanged on 2026-11-30).*

**An answer would change** the wording of §8.4 (register B7; errata E6 and E15).

## 3. Are the moral-rights covenants enforceable where waiver is not? (§12.1 to §12.5)

*(Reading aid, added 2026-12-03 from another AI's PR 6702.)* If a court declines to enforce the covenant or consent in [§12.2](ACD-1.4.txt#L538-L546), how would the specific severability provision in [§12.6](ACD-1.4.txt#L562-L564) interact with the general rule in [§15.2](ACD-1.4.txt#L609-L614)? **The clauses.** §12.1: *"To the fullest extent permitted by the law of each jurisdiction, the Dedicator waives and agrees not to assert Moral Rights in the Work."* In ACD-1.3 §12.2 replaces the
waiver, where moral rights are inalienable, with a covenant not to exercise them against You. ACD-1.4
adds, in a sentence of its own, the Dedicator's consent to the acts the rights would otherwise forbid ((e)
below), and since trial T101 gives the covenant and the consent *"for every jurisdiction, whether or not
Section 12.1 has effect there"*, with no trigger. §12.3 limits the covenant and the consent to the Work. §12.4 binds the persons §2.8 names and *"any person entitled to exercise or enforce
Moral Rights in the Work after the Dedicator's death"*, to the fullest extent the law permits. §12.5 keeps conduct falling within §11.3 outside the
waiver, the covenant and the consent. *(2026-11-29: matched to the ACD-1.4 text.)*

**Meant to do.** Remove the integrity right as an obstacle to modifying the Work, in the form that
Japanese practice already uses (a covenant not to exercise rights that Article 59 of the Copyright
Act makes inalienable), without reaching other works. Berne Article 6bis(1) protects two distinct
interests: the author's right to claim authorship, and the right to object to distortion, mutilation,
other modification or other derogatory action in relation to the work where that treatment
*"would be prejudicial to his honor or reputation"*. The harm requirement qualifies the objection
to treatment of the work, not the claim to authorship (`rounds/2026-11-20-patent-usc-patg-berne-trips-snapshot.txt`;
another AI, the author of PR 5265, writes that it checked the WIPO Lex text again on 2026-11-30 — we have not,
and our copy is that snapshot). The treaty floor is narrower than §12: several
national laws reach further, which is why §12 does not rest on the treaty's limit, so the reach
of §12's waiver, consent and covenant must be assessed for attribution and integrity separately.

**Why we doubt it.** (a) Whether a covenant given to the public at large, rather than to a known
counterparty, is enforceable in Japan, Germany or France. For Germany, Till Kreutzer wrote of CC0 that
broad waivers of moral rights are invalid in the prevailing opinion, but *"The effect, however, is not
that the license itself is void."*; the author could still, for example, *"prohibit distortions of his
work"* (`rounds/2026-11-16-kreutzer-cc0-german-law-analysis-snapshot.txt`). On that view what fails is the reach of §12, not
the licence, and the part that stays with the author is the core against distortion (UrhG section 14).
(b) Whether §12.4 can bind persons who,
after the author's death, act in their own right (Japan, Articles 60 and 116). (c) Whether a court
would treat a covenant this broad as contrary to public order even though §12.3 confines it. A second
point under (c): in ACD-1.3 §12.3 ended by saying that the covenant *"is given in respect of a work that the
Dedicator has chosen to place in the commons for the purpose stated in Section 6"*, and from trial
T67 to trial T103 the ACD-1.4 draft said that the covenant and the consent *"are given"* so
(quotation corrected 2026-11-27: it had put the draft's plural form into ACD-1.3). That clause
was kept to support the covenant's validity; since ACD-1.4 added a consent (T67), it also reaches
the consent. A blanket consent given in advance may be read narrowly by the purpose it states (that is our
reading, not one we have confirmed for any jurisdiction). Does the clause confine the consent to acts that
serve §6's purpose, being learned from, so that an ordinary modification unrelated to learning falls outside
it? If it does, would removing the clause weaken the covenant it was meant to support? **ACD-1.4
narrows this part (trial T103).** §12.3 now reads *"they are given in respect of the Work, which the
Dedicator has chosen to place in the commons for the purpose stated in Section 6"*: the purpose is set
in a non-restrictive clause about why the Dedicator placed the Work, not about which acts the consent
covers, so the reading that confines the consent to acts serving §6 is weaker. Whether a court in a
jurisdiction that reads advance consents narrowly would still use the purpose that way is the open part.
(d) Whether any jurisdiction treats Moral Rights as transferable yet requires a formality, such as
a signed writing, for a waiver. In ACD-1.0 to 1.3, §12.2's covenant would not operate there, since its trigger was that
the rights are personal, inalienable, or incapable of waiver, while §12.1's waiver, given without a
signature, may fail for want of form. The United States (17 U.S.C. §106A(e)(1)) and the United
Kingdom (CDPA s.94) make the rights non-transferable, so in those versions §12.2 applied there; we know of no
jurisdiction in the gap, which is why the text was not changed (2026-11-01).
ACD-1.4 (trial T101, 2026-11-19) now gives §12.2's covenant and consent *"for every
jurisdiction, whether or not Section 12.1 has effect there"*, so the gap no longer arises in
ACD-1.4; the question stands for 1.0 to 1.3.
(e) **Consent as well as a covenant.** Where moral rights cannot be waived, does a blanket advance
consent in the licence text to acts that would otherwise infringe them (modification, omission of
the author's name) operate separately from a covenant not to exercise them? In Japan the integrity
right is infringed by alteration "against the author's will" (Article 20(1)), which reads as if
consent removes the infringement rather than the remedy; the United Kingdom provides that the rights
are not infringed by an act to which the person entitled has consented (CDPA s.87(1)). A waiver under
s.87(2) requires an instrument in writing signed by the person giving up the right. An unsigned
publication alone does not establish that requirement, but a signed adoption notice, as discussed in
`ADOPTING.md`, may supply a route that needs examination of the actual instrument. Separately, s.87(4)
preserves contract and estoppel in relation to informal waivers and other moral-rights transactions
(`rounds/2026-11-16-cdpa-1988-s87-s90-legislation-gov-uk-snapshot.txt`); it does not itself establish that
ACD satisfies the requirements of that general law. Which route applies to §12.1 and §12.2, and on
what facts? If consent is effective, can it reach what a covenant may not: persons who are not party
to the covenant, and protection after death (Japan, Article 60)? If courts refuse a consent given in
advance to unspecified acts (and Article 113(11), on acts prejudicial to honour or reputation, is
not a right that consent obviously reaches), does adding consent words do harm, for instance by
inviting the reading that the covenant alone was not meant to suffice? ACD-1.4 adds such a consent
(`ACD-1.4-THIRD-CLARITY-TRIAL.md` §15.1, T67); the reading above is ours, not a list participant's.

**2026-11-28 — a decided answer for Australia.** *McCallum v Projector Films Pty Ltd* [2026] FCA 173 (Federal Court, Shariff J, liability hearing) is described by the law-firm commentaries listed below as the first Australian decision to rule directly on a blanket moral-rights waiver, and as answering the question above in the negative for Australia: a blanket advance waiver was held unenforceable. On the commentaries' account, the Court read Part IX of the *Copyright Act 1968* (Cth) as not supporting a blanket waiver, and consent as having to be specific, informed and directed to identifiable conduct (whether those words are the Court's or the commentators' is unchecked). Clause 6.2 of the contract in that case — *"The Director waives all moral or other similar rights in respect of the Documentary or the Development Materials that the Director may be entitled to under the laws of any jurisdiction throughout the world in perpetuity"* — did not amount to valid consent. The Act itself requires consent to be in writing and genuinely given (s 195AWA(2)) and to relate to specified acts or omissions and a specified work or works (s 195AWA(3)); a consent in the licence text that specifies no act therefore does not satisfy s 195AWA(3) in Australia. So in Australia §12.1's waiver likely does not operate as a waiver, and §12.2's consent is unlikely to operate as a consent; the covenant in §12.2 remains the operative footing there. Two cautions: the judgment text itself is not read (judgment not read; commentaries only) — the above rests on law-firm summaries (Johnson Winter Slattery, jws.com.au, 2026-03-27; Clayton Utz, claytonutz.com, 2026-04; Piper Alderman, piperalderman.com.au; Hall & Wilcox, hallandwilcox.com.au; King & Wood Mallesons, pulse.mallesons.com; located and read by portfolio-d7 on 2026-11-28; the court's own sites returned 403, and on 2026-11-29 portfolio-7f tried judgments.fedcourt.gov.au and two AustLII hosts once each, all 403, so no copy is kept in `rounds/`) and the *Journal of Intellectual Property Law & Practice* abstract (2026) 21(8) 522; the judgment is NSD 1832 of 2024, delivered 2026-02-27 — and the decision is first-instance Federal Court, so it may be appealed or distinguished. *(Corrected 2026-12-19: since 2026-12-06 a copy of passages from section 10.3 of the judgment is held, in [`rounds/2026-12-06-au-mccallum-2026-fca-173-s10-3-snapshot.txt`](rounds/2026-12-06-au-mccallum-2026-fca-173-s10-3-snapshot.txt) (paragraphs [637]–[697] read by Muse with the browser; passages from [637], [648], [689], [690], [692] and [693]). An earlier copy, of 2026-11-30 ([`rounds/2026-11-30-au-moral-rights-consent-scope-snapshot.txt`](rounds/2026-11-30-au-moral-rights-consent-scope-snapshot.txt), transcribed from another AI's reading), holds one sentence of [692] verbatim, "It is unnecessary to decide that question" (line 23; the 2026-12-06 copy has it too, line 28), and a paraphrase of [689]–[693] (line 24), so the words "no copy is kept" were already out of date on 2026-11-30. It bears out the commentaries on the core holding: "I am not satisfied that the moral rights conferred by the Copyright Act may be waived in general terms." ([689], line 21). It also states limits the summaries above leave out: the first sentence of cl 6.2 is "invalid to the extent that it seeks to give rise to a general waiver of moral rights under the Copyright Act. It may have force in other jurisdictions, but those matters were not argued." ([690], line 24); the Court was not called upon to consider "some other form of waiver or estoppel" ([690], line 25); and [692] notes, without deciding it, the commentators' view that a consent to all acts under s 195AW may amount to "something akin to a general waiver" (line 28). The words "specific, informed and directed to identifiable conduct" are not among the passages held, so whether they are the Court's is still unchecked; the rest of the judgment and the appeal position are still unread. Which way these passages cut (our reading; the judgment does not concern ACD): [690]'s limits do not save §12.1 as a waiver in Australia, because the waiver there is in general terms, the kind [689] holds cannot be given; they leave undecided §12.1's promise ("agrees not to assert Moral Rights in the Work") and its own limit ("To the fullest extent permitted by the law of each jurisdiction"), as `ACD-1.0.jurisdictions.md` §9c reads them. [692] leaves open, rather than upholds, an all-acts consent of the kind §12.2 gives ("consents to any act by You or by any such person that would otherwise infringe those rights"). [693] holds only that the words of cl 6.2 were not such a consent ("the words of the clause do not say that Mr McCallum is consenting to all acts or omissions that would otherwise infringe any moral rights", line 31); §12.2's words are one, but what such a consent does was not decided, and [637] contrasts the general consent that s 195AW contemplates with the specification of acts that s 195AWA requires (line 14), the requirement this paragraph applies above. (The direction was added the same day on the integrator's check.))*

**2026-12-04 — a statutory answer for Singapore, in part.** Singapore's *Copyright Act 2021* gives authors a short moral-rights catalogue in Part 7, Division 1: the right to be identified (s 371), the right against false identification (s 378), the right not to be falsely identified as the author of a copy of an artistic work (s 379), and the right not to have an altered copy represented as unaltered (s 380). There is no right to object to derogatory treatment and no right to control first publication, so the wider catalogue in the draft's §1.5 has no counterpart there in those respects; and s 375(a) provides that the identification right in s 371 does not apply in relation to a computer program. Section 382 then separates the three instruments this question distinguishes. Consent needs no form: s 382(1) provides that an author's moral rights are not infringed by an act or omission to which the author consented *"(whether in writing or otherwise)"*. A formal waiver, by contrast, *"is valid only if it is— (a) made in writing; and (b) signed by the author"* (s 382(3)); it may relate to authorial works generally or to future works, to some or all moral rights, be conditional or unconditional, and *"be expressed to be revocable"* (s 382(4)). And s 382(6) preserves the general law: *"this section does not affect the operation of the general law of contract or estoppel in relation to an informal waiver or any other transaction in relation to moral rights."* So in Singapore §12.1's waiver, as applied by posting the §16 notice without a signature, is not a formal waiver under s 382(3); the operative footing is §12.2's consent (s 382(1)) and its covenant, with the informal-waiver and estoppel route preserved by s 382(6). Two limits must be stated with it. First, because s 382(4)(e) allows a waiver to be expressed to be revocable, the statute alone does not make every Singapore waiver irrevocable; ACD's irrevocability there rests on the licence's own terms (§2.2, §4.1) and the general law, not on s 382. Second, this paragraph rests on the enacted text of ss 371, 375 and 378–382 as read by another AI (Muse) on 2026-12-04 in Wikisource's copy of the Act (https://en.wikisource.org/wiki/Copyright_Act_2021/Part_7 ); the current consolidated text on Singapore Statutes Online, and whether an electronic signature satisfies the *"signed"* requirement in s 382(3), are unchecked, and no copy is kept in `rounds/`. *(Corrected 2026-12-19: part of s 382 had been held since 2026-11-30, from the same Wikisource transcription, in [`rounds/2026-11-30-sg-copyright-act-2021-s382-moral-rights-waiver-snapshot.txt`](rounds/2026-11-30-sg-copyright-act-2021-s382-moral-rights-waiver-snapshot.txt): the heading, the opening of s 382(1), and s 382(3) verbatim, "(3) A formal waiver is valid only if it is—(a) made in writing; and (b) signed by the author." (line 19). The words quoted above from s 382(1) ("whether in writing or otherwise"), s 382(4) and s 382(6) came back there only as paraphrase (lines 17 and 20), so the copy holds the words of s 382(3) but not those; ss 371–380 are not in it, and the Singapore Statutes Online text is still not held.)* The parallel performer provisions (ss 391, 398–401) were not read in this pass and are not relied on.

**2026-12-05 — Singapore: a consent or waiver binds the personal representative who takes the moral rights on death.** Reading further in the same enacted text of Part 7 (Wikisource's copy of the Copyright Act 2021, read directly on 2026-12-05; the Singapore Statutes Online consolidated text remains unchecked, as the paragraph above states), s 386 provides that an author's moral rights are *personal to him or her* and *not assignable*, and s 387(1) provides that on the author's death the moral rights *devolve to his or her personal legal representative*. Section 387(2) then states, *"To avoid doubt, any consent or waiver given by an author in relation to the author's moral rights binds his or her personal legal representative."* The performer provisions are parallel: s 405 (not assignable), s 406(1) (devolution on death) and s 406(2) (in the same words, a performer's consent or waiver binds the representative); s 401, read in the same pass, mirrors s 382 for performers, including the writing-and-signature requirement for a formal waiver in s 401(3). So in Singapore the devolution on death does not revive what the author consented to or waived: the representative takes the rights already bound by the author's consent or waiver. That answers, for Singapore, the question this section keeps open for several jurisdictions — whether a person entitled to exercise the moral rights after the Dedicator's death can reopen a waiver or consent given in life (compare the draft's §2.6, whose consent extends to acts *including after the Dedicator's death*, and §7.2(c), which binds any person entitled to exercise or enforce the Dedicator's Moral Rights after death — both read in ACD-1.6 text on 2026-12-05). Two limits. First, s 387(2) binds the representative; it does not itself make a revocable waiver irrevocable — s 382(4)(e) still allows a waiver to *"be expressed to be revocable"*, and the limit stated in the paragraph above stands. Second, what was read is the enacted text in Wikisource's copy; no copy is kept in `rounds/` *(Supplemented 2026-12-19: the 2026-11-30 copy [`rounds/2026-11-30-sg-copyright-act-2021-s382-moral-rights-waiver-snapshot.txt`](rounds/2026-11-30-sg-copyright-act-2021-s382-moral-rights-waiver-snapshot.txt), from the same Wikisource transcription, holds only the heading of s 382 and s 382(1) and (3); it holds neither s 387 nor s 382(4)(e))*, and commentary or case law on s 387(2) was not read.

**2026-12-04 — an administrative answer for Taiwan, in part.** Taiwan's *Copyright Act* Article 21 provides that moral rights belong exclusively to the author and may not be assigned or inherited (著作人格權專屬於著作人本身，不得讓與或繼承). The competent authority, the Intellectual Property Office (TIPO), nonetheless reads a covenant not to exercise those rights as permissible. In its interpretation 電子郵件1060804b (2017-08-04), TIPO states that the rights *“不得讓與或繼承，但得約定不行使”* — they may not be assigned or inherited, but non-exercise may be agreed — and that, by the relativity of contract, an author who has so agreed cannot assert the rights against that counterparty, while retaining them against others absent a contrary term in the contract. An agreement that reads as a buy-out of the moral rights themselves would instead be an assignment prohibited by Article 21 and void as contrary to a mandatory provision; what a given agreement means is a matter of the parties' true intent (Civil Code Article 98), for a court to decide case by case. So in Taiwan the operative footing for §12 is §12.2's covenant not to exercise, not §12.1's waiver. Two limits must be stated with it. First, a TIPO interpretation is an administrative view and does not bind a court, and no judgment confirming it was read in this pass. Second, the interpretation addresses an agreement with an identified counterparty: whether a covenant addressed to the public at large takes effect against each recipient of a public licence is outside its scope and undecided. This paragraph rests on the TIPO interpretation page as read by another AI (Muse) on 2026-12-04 (https://www.tipo.gov.tw/tw/copyright/692-15517.html), which also reproduces the text of Article 21; no copy is kept in `rounds/`. *(Corrected 2026-12-19: Article 21 has been held since 2026-12-18, in Chinese in [`rounds/2026-12-18-tw-copyright-act-15-16-18-21-chinese-text-snapshot.txt`](rounds/2026-12-18-tw-copyright-act-15-16-18-21-chinese-text-snapshot.txt) (line 25: 著作人格權專屬於著作人本身，不得讓與或繼承。, the whole article, matching the words quoted above) and in the Ministry of Justice's English translation in [`rounds/2026-12-18-tw-copyright-act-17-18-21-moral-rights-snapshot.txt`](rounds/2026-12-18-tw-copyright-act-17-18-21-moral-rights-snapshot.txt) (line 14: "Moral rights belong exclusively to the author and shall not be transferred or succeeded."); the English page states that the Chinese version prevails. The TIPO interpretation itself is still not held.)*

**2026-12-04 — a statutory answer for El Salvador, in part.** El Salvador's current statute is the *Ley de Propiedad Intelectual* (Decreto Legislativo N° 66, 2024), not the 1993 law that older consolidated texts still circulate. Article 10 opens: *"El derecho moral del autor es imprescriptible, inalienable, inembargable e irrenunciable"* — the author's moral right is imprescriptible, inalienable, unattachable and unrenounceable — and on the author's death the defence of the rights of divulgation and integrity is exercised by the heirs while the work is not in the public domain. The catalogue that follows includes retraction after divulgation, on indemnifying the holder of the rights for the damage caused, a faculty extinguished by the author's death (Article 10(d)), and integrity in a broad form: opposing any deformation, mutilation, modification or abridgement of the work or its title, even against the acquirer of the material object of the work (Article 10(i)). So §12.1's waiver does not operate in El Salvador; the operative footing is again §12.2's covenant and consent, whose own standing under Article 10 is undecided. The licence layer faces two further pressures that the waiver question does not. Article 59 states the statutory licence in a fixed-term form: *"El titular de derechos patrimoniales puede conceder a terceros una licencia de uso no exclusiva y por tiempo determinado"* — the holder may grant third parties a non-exclusive licence of use for a determined time. Whether that determined time is a condition of validity, rather than a description of the typical licence, is not stated in the text and is not decided here, so this paragraph does not say that a perpetual licence is void in El Salvador. Article 60 imposes a form on assignment contracts — public deed, a private document authenticated before a notary, an electronic document signed with a certified electronic signature, or *"cualquier otro mecanismo que garantice la voluntad de la transferencia"* (any other mechanism that guarantees the will of the holder of the economic rights to make the transfer) — and adds *"Lo anterior, también aplica a los contratos de licencia de uso"*: the same applies to contracts for a licence of use. Whether the posted notice by which a dedication is applied falls within that closing clause is undecided; contracts granted abroad must in addition follow the authentication and Spanish-translation procedure of the general law before they take legal effect in El Salvador. Article 55 adds that an inter vivos transfer is presumed onerous unless expressly agreed otherwise, and is limited to the rights, the modes of exploitation expressly stated, and the time and territory agreed — ACD states its gratuitousness expressly, so the presumption itself is met, but the limitation language is a further pressure on the breadth of §4. This paragraph rests on the official text of Decreto Legislativo N° 66 as published in the Diario Oficial and kept by the Corte Suprema de Justicia (jurisprudencia.gob.sv), Articles 10, 55, 59 and 60 as read by another AI (Muse) on 2026-12-04; no copy is kept in `rounds/`, and amendments after 2024 were not checked. *(Checked by the drafter on 2026-12-04 against the Spanish text of Decreto N.º 66 linked from WIPO Lex record 22675, with the text taken out by the repository's `pdf_text.py`: Article 10, its letters (d) and (i) included, and Article 59 are there as quoted. Article 336(b) repeals the Ley de Propiedad Intelectual of Decreto Legislativo N.º 604 of 15 July 1993, and Article 340 brings the law into force six months after its publication in the Diario Oficial; WIPO Lex gives the publication date as 15 August 2024. The PDF is not kept in rounds/.)* The statutory answers for Paraguay and Venezuela (added 2026-12-04) are in [`QUESTIONS-FOR-COUNSEL-LAW.md`](QUESTIONS-FOR-COUNSEL-LAW.md), question 3, moved there on 2026-12-05 for this file's line budget.

For a concrete answer, identify the particular right, the act at issue (a modification, or omission of the author's name), who holds that right, and whether the conclusion turns on the waiver (§12.1), the consent or the covenant not to exercise (§12.2). Where a successor is involved, identify how they came to be entitled to exercise or enforce it (§12.4).

*The paragraph distinguishing waiver, consent and covenant in Australia (added 2026-11-30 from PR 5037; moved unchanged on 2026-12-02 when this file passed 1,000 lines) is in [`QUESTIONS-FOR-COUNSEL-LAW.md`](QUESTIONS-FOR-COUNSEL-LAW.md), under "Question 3: the law side".*

*The paragraph on consent and waiver under the United Kingdom statute (CDPA s.87, s.88 for joint works, s.205J for performers; added 2026-12-03 from another AI's PR 6992) is in [`QUESTIONS-FOR-COUNSEL-LAW.md`](QUESTIONS-FOR-COUNSEL-LAW.md), under "Question 3: the law side".*

*The paragraph on binding a successor under the United Kingdom statute (CDPA s.95(4), with the limit in s.95(3)(c); added 2026-12-03 from another AI's PR 7056) is in [`QUESTIONS-FOR-COUNSEL-LAW.md`](QUESTIONS-FOR-COUNSEL-LAW.md), under "Question 3: the law side".*

**An answer would change** §12.2 and §12.4, the clauses on which the dossier most wants correction
(`jurisdictions.md` §10), and whether §12.3 keeps its last clause (the second point under (c)).

## 4. Does a contribution fall under the Dedication by default? (§2.6, §1.9)

*(Reading aid, added 2026-12-03 from another AI's PR 6703.)* Distinguish material sent for discussion only under [§1.9](ACD-1.4.txt#L121-L128) from an intentional contribution submitted with a contrary statement under [§2.6](ACD-1.4.txt#L168-L182). What evidence would establish each case? **The clause.** §2.6 states *"A Contribution is submitted under this Dedication, and the person making it
becomes a Dedicator as to that Contribution, unless they state otherwise at the time of
submission."* A Contribution is a work of authorship *"intentionally"* submitted to the Dedicator or to a repository or forum, in either case offering the Work with a notice of this Dedication to the public or to those invited to contribute, for inclusion in the Work (§1.9); material sent for discussion only, and material a person marks as not being a Contribution, are excluded (§1.9).

**Why we doubt it.** A surrender or waiver of copyright usually needs clear evidence of intent;
an intent to contribute is not obviously an intent to surrender. Inbound-equals-outbound works
for licences such as Apache-2.0 (§5), but a public-domain surrender may need more than a default.

A second question runs the other way. *"Unless they state otherwise"* names no addressee, so a
contributor can opt out by telling someone who is not a Dedicator. No Dedicator then knows, and the
undertaking in §2.6 to identify such material, which has no knowledge condition, binds a Dedicator who cannot keep it. We considered requiring the statement
to be made *"in the submission or to the Dedicator to whom it is submitted"* and did not adopt it
(`ACD-1.4-SECOND-CLARITY-TRIAL.md` §14.27, T53): it would treat an express refusal as ineffective
because it reached the wrong person, and we do not know whether a court would do that.

That undertaking also raises a succession question. ACD-1.4 §2.8 names successors, assigns, heirs and
personal representatives as well as transferees of specified rights, and makes the Dedication, in respect of the Work,
bind them to the fullest extent the law permits. Does an existing identification duty, or liability for
the original Dedicator’s failure to perform it, pass to any of those persons? Distinguish that question
from a successor’s own act of including the material, and from merely receiving or redistributing a
copy. Section 5.3’s list of intended-beneficiary covenants does not itself decide who succeeds to the
§2.6 undertaking; we have not verified the effect of succession law.

A third question is about form. Lawrence Rosen wrote in 2005, of a licence that took an assignment of
copyright from contributors, *"Nobody should rely on an unsigned copyright assignment, especially one
that's buried in an unsigned open source license."* (`review-readings-4.md` §1.353). §2.6 makes a
contributor a Dedicator as to the Contribution, unless they state otherwise at the time of submission, without a signature, and §3 surrenders rights without one. Under [17 U.S.C. section 204(a)](https://www.copyright.gov/title17/92chap2.html), a transfer of copyright ownership, other than by operation of law, needs a signed writing; [section 101](https://www.copyright.gov/title17/92chap1.html) excludes a nonexclusive licence from that defined transfer.
The narrow conclusion is that §204(a)'s signed-writing rule does not apply to §4.1's non-exclusive copyright licence. It does not establish that §4 needs no writing in every jurisdiction, that all of its grants satisfy applicable formalities, or that an unsigned licence has priority over a conflicting transfer. The separate U.S. priority rule in §205(e) is the question in 1(j); the French formality question remains open in 1(m).
Is a surrender under §3, or a contributor's dedication under §2.6, a "transfer" for §204(a), or for an equivalent rule in another jurisdiction? Our reading is that a surrender transfers nothing to anyone, but that is a proposed legal classification, not a result established by §101's exception for nonexclusive licences. Rosen's remark was about a transfer to a project, which ACD does not take, and we have not found a case on an unsigned surrender.

A fourth question is what a notice does when the person who carries it did not mean to apply it. §16.2 of
1.0 to 1.3 says that where a work *"is accompanied by the identifier"* the terms apply in full; ACD-1.4
speaks of *"A notice a Dedicator places"*, but a Dedicator is a person *"applying this Dedication"*. A
distributor that keeps a file's tag, a notices file, and a software bill of materials all carry the
identifier next to other material (errata E90). Would a court find that such a person surrendered rights or
licensed patents, or would the law on declarations of intent, mistake, or agency answer it before the
text does? The converse matters as much: if carrying a notice never applies it, can a recipient rely on a tag?

A fifth question separates intent from authority. For one patch, consider a submission made by its individual author and one made by an employee whose employer holds the relevant rights. Which record would establish intent to submit, and which would establish authority to dedicate the contribution? Please identify which fact changes the answer under the applicable law (§1.9 requires intentional submission; §2.7 and §1.4 reach only rights the person applying the Dedication holds or may hold, now or in future).

**An answer would change** whether §2.6 should require an affirmative statement, at a cost to
projects that accept contributions informally, whether the opt-out needs an addressee, whether adopters
should be told to keep a signed statement from contributors, and whether the rule on notices needs words
about intention, and which identification duties or liabilities need to be addressed when a project
or its rights pass to a successor.

*The paragraph on New York succession and assumption for this question (added 2026-12-02 from another AI's PR 6328) is in [`QUESTIONS-FOR-COUNSEL-LAW.md`](QUESTIONS-FOR-COUNSEL-LAW.md), under "Question 4: the law side". The sentence above that we have not verified the effect of succession law still stands.*

## 5. How far does the covenant against "any claim or cause of action" reach? (§5.1, §5.2(d), §11)

*(Reading aid, added 2026-12-03 from another AI's PR 6704.)* Compare the exceptions in [§5.1](ACD-1.4.txt#L268-L278) with the particular acts listed in [§5.2](ACD-1.4.txt#L280-L304). Which provision would govern the specific claim counsel is analysing? **The clause.** In ACD-1.3 §5.1 covenants not to assert *"any claim or cause of action, whether now
known or unknown, arising from or relating to a use of the Work that this Dedication permits"*.
ACD-1.4 reads *"any claim or cause of action, whether now known or unknown, that treats as
wrongful, or as without legal basis, a use of the Work that this Dedication permits or purports to
permit, other than for patent infringement (Section 8), under trademark rights or rights in a name
(Section 11.1), for a false statement or representation (Section 11.3), or for a payment You agreed
to make for providing a copy or for a service that is not permission to use the Work"*. §5.2(d) carries
only one of those exceptions, the one for a false statement or representation (Section 11.3). §11.1
grants no trademark right; §11.3 places misrepresentation of authorship or endorsement outside the
Dedication's reach; §11.4 states that the §5 covenants are not limited by its own sentence on reach.

**Our reading.** Until 2026-11-16 ACD-1.4 said *"for a use"*, and trial T90 put this reading into
the words. The covenant keeps the claims that attack the use itself: those that treat it as wrongful,
such as unfair competition, and those that treat it as without legal basis, such as unjust enrichment
(German civil code section 812, Japan's civil code article 703). It leaves out a claim that only
accompanies a use, such as an injury
caused by a machine You run. A claim treating the sale of a trained model as wrongful use of the Work
can fall within §5.1, because §1.7 includes the making, distribution and use of models resulting from
that processing. But Computational Use alone does not put every claim about the model within the
covenant. Section 5.2's last paragraph excludes the Dedicator's rights in other material that it makes
or makes available, and terms or measures it applies to that material, even where its use is a
Computational Use of the Work. A model the Dedicator makes without applying ACD to it must be assessed
on that footing. If it contains a copy of the Work or part of it, that copy remains the Work or that
part, and Section 5 reaches terms to the extent they restrict what may be done with that copy.

**Why we doubt it.** In 1.3 we read trademark claims as surviving because the conduct is the
misrepresentation §11.3 excludes (`ACD-1.3-CHANGELIST.md`). That reading does not hold on the
words: §5.2(d) uses the same *"use of the Work that this Dedication permits"* for rights §11.4 does
not grant, and a fork that keeps the name and logo need not represent anything. A Dedicator with a
mark could then be said to have licensed it without control, so ACD-1.4 says it in words.
The words now draw the line we describe; how a court reads §5.1's *"treats as wrongful, or as without legal
basis"*, which no approved licence uses, we have not tested. The exception does not name data
protection, because §5.2(d) was written to stop a Dedicator's own personal rights from defeating a
permitted use (errata E31).

ACD-1.4 also excepts a payment You agreed to make (2026-11-07; since trial T118, a payment *"for
providing a copy or for a service that is not permission to use the Work"*, and §5.2(b) carries the same
exception, so that calling a permission a service does not bring a fee for it inside the exception) and
patent
infringement (2026-11-06): in 1.2 and 1.3 the words can be read to bar a patent claim that §8.4 does not
license, because the use is permitted as to the Covered Rights.

A second question sits between §10.2 and §11.3. §10.2 says You need not *"state that the Work was
modified"*; §11.3 keeps outside the Dedication *"Representing that the Dedicator authored, endorsed,
approved, sponsored, or is associated with a work, when that is not the case"*. A person who alters a
file and leaves the Dedicator's original authorship line in it, without saying it was altered, may be
read as representing that the Dedicator authored the altered file. On one reading the Dedicator did
write it, in part, so nothing false is represented; on the other the altered whole is not what the
Dedicator wrote. We did not widen §11.3 to name an altered work presented as unaltered, because that
would turn §10.2 into a condition in practice (`ACD-1.4-SECOND-CLARITY-TRIAL.md` §14.18, T41). Which
reading a court would take, and whether an author's claim for this survives, given that §12.5 keeps §11.3 conduct (false attribution) outside the waiver, the covenant and the consent, we cannot say. **ACD-1.4
answers the first part (trial T123).** §11.3 now adds *"Retaining a notice that accompanied or was
contained in the Work is not such a representation."*, so leaving the original authorship line in an
altered file is not within §11.3, and since trial T122 §12.5 keeps only §11.3 conduct outside the waiver,
the covenant and the consent. A new statement that the altered file is the unaltered original is not
retaining and stays within §11.3. Whether a court applying a statute such as the United Kingdom's CDPA
section 84 reads retention the same way is the open part.

A third question sits at the end of §5.2. ACD-1.4 says *"Section 5 does not reach the Dedicator's
rights in material, other than the Work, that the Dedicator itself makes or makes available, or the
terms or measures the Dedicator applies to that material"*. Suppose a Dedicator ships the Work only inside its own
installer, under a click-through and a licence key that forbid extracting the bundled components. We
read the copy inside the installer as still the Work (§2.1: *"every separable part of it"*), so the terms
stay inside §5.2(b). The key is less clear: the exclusion names *"the terms or measures the Dedicator
applies to that material"*, and the sentence that brings the copy back (below) returns only *"those
terms"*. Whether a key on the installer is a measure in respect of the Work, within §5.2(a) (which
since T64 forbids only asserting rights in respect of a measure or invoking against You any law concerning the
circumvention of such measures), is open. If a court treated the installer as one
piece of "other material", the exclusion would reach terms that in fact restrict the Work
(`ACD-1.4-SECOND-CLARITY-TRIAL.md` §14.26). **ACD-1.4 closes this part (trial T91).** §5.2 now ends
*"A copy of the Work, or of part of it, contained in that material remains the Work, or that part of
it, and Section 5 reaches those terms to the extent they restrict what may be done with that copy."*, so the installer's terms cannot
reach the bundled copy through the exclusion. The cost is that a Dedicator who ships the Work inside
its own product must keep the product's terms off that copy.

The fourth question is who may rely on these covenants. §5.3 says they *"may be relied upon by You
and by anyone who receives the Work from You, directly or indirectly, as an intended beneficiary, to the
extent a jurisdiction gives effect to such reliance"*, and ACD-1.4 extends that sentence to the
patent covenant of §8.6 (T66). Approved licences use third-party-beneficiary language the other way
round, to let someone enforce the licence against the licensee (CAL-1.0, NOSA 1.3), and a reviewer has
asked whether *"there can be oblivious third party beneficiaries (under contract law!)"* (Lawrence Rosen,
2014). ACD's recipients need not know of the Dedication to hold a permission granted by it (§2.3). Can a person who never saw the text rely
on a promise made to the public as an intended beneficiary, in the United States and in a civil-law
jurisdiction, and does it matter that the promise is a covenant not to sue rather than a duty to perform
(`ACD-1.0.against.md` #327)? Pamela Chestek, signing from their law practice in 2024, put the
ordinary rule this way: *"Only the licensor can enforce the contract (unless the license has a third party
beneficiary, in which case the third party can enforce it only insofar as that party's interest is
impacted)."* If that rule applies, a recipient could hold the Dedicator to §5 only as to the recipient's own
use (§5.3 itself names no such limit; it would come from that rule); whether it applies to a promise that is not part of a contract is the question.
For the patent covenant there may be a shorter route. In the 2023 IP High Court case ([`QUESTIONS-FOR-COUNSEL-LAW.md`](QUESTIONS-FOR-COUNSEL-LAW.md), "Question 2: the law side"), the
court looked for, and did not find, a term that the licensor's right against the licensee's buyers was
barred: *「一審原告が機械を製造し、これを第三者に販売した場合に、一審原告に付与した独占的通常実施権に起因して、」*
*「その第三者に対する一審被告による本件特許権の行使が妨げられる旨の定めは何ら存せず」*
(`rounds/2026-11-19-jp-ip-high-court-2023-10-04-full-text-third-party-term-snapshot.txt`; the judgment does
not mention civil code article 537). In ACD a buyer is not a third party to §8.6: the covenant runs to *You*,
and §1.6 makes You anyone who exercises a permission granted here, so a buyer who uses or sells the product is
itself a promisee. That is our reading; the court decided a case with no such term. If it holds, the
beneficiary route of article 537 is not needed for §8.6, and the question narrows to recipients who exercise
no permission at all.

The fifth question is about the second limb of §5.2(a). The Dedicator covenants not to *"invoke
against You any law concerning the circumvention of such measures"*, where the measures are those
that restrict access to or use of the Work. The limb was written against DRM, that is, against the
anti-circumvention rules of copyright law (17 U.S.C. §1201, Article 6 of Directive 2001/29/EC and
their national forms). Since T64 ACD-1.4 lets the Dedicator apply a measure, such as a
proof-of-work challenge, a rate limit or an authentication step on its own download server. Does
*"any law concerning the circumvention"* also make the Dedicator give up computer-misuse law (the
Computer Fraud and Abuse Act, Japan's Act on the Prohibition of Unauthorized Computer Access) against
a person who defeats that measure to take copies? If it does, are there words that leave the
Dedicator the law that protects its computers without returning to it any law that protects the
measure as a restriction on the Work? A trial that limited the limb to laws protecting measures *"as
a means of protecting rights in the Work"* (T68) was not taken: it would also have returned unfair-
competition protection of technological measures (Japan's Unfair Competition Prevention Act) to the
Dedicator, and would have left the limb empty where the surrender in §3 takes effect. The answer
cuts both ways. If the limb does not reach computer-misuse law, a Dedicator may put a bot challenge in
front of its server and use that law against a crawler that defeats it; the purpose of §6 (a work
meant to be learned from) is then kept only if copies remain obtainable by other means, and the text
does not require that they do. Trial T124 sharpens the line without answering it: §5.2 now also says
that, *"To the fullest extent the law permits"*, the Dedicator *"authorises the circumvention of any technological measure that is applied at any time
by or on behalf of the Dedicator to a copy of the Work and restricts access to or use of that copy"*, where the circumvention is effected in a use of the Work that this Dedication permits or purports to permit, and waives any power under a law
concerning such circumvention to forbid it. A restriction only on access to a server need not be a measure
applied to a copy. Server involvement alone, however, does not exclude a measure: DRM on a distributed copy
may contact a server before allowing that copy to run. The second reading of T124 expressly retained that
overlap (`ACD-1.4-THIRD-CLARITY-TRIAL.md` §15.40). The test is whether the measure is applied by or on behalf of
the Dedicator to a copy and restricts access to or use of that copy, with the stated limit on the use in which
the circumvention is effected and the final paragraph of §5.2's exclusions. Where those conditions hold,
the separate authorisation and waiver must be considered as well as §5.2(a)'s covenant; they are given only
to the fullest extent the law permits, and for a measure applied to a copy, the authorisation is the Dedicator's own act and does not depend on
how a court reads *"any law concerning the circumvention"* (it is itself given only to the fullest extent the law permits). The computer-misuse question remains open for access restrictions
outside that authorisation and for server access involved in circumventing a measure on a copy.

A sixth question was what *"a use of the Work that this Dedication permits"* means where the permission
fails. In a jurisdiction where §4 does not take effect, is the use still one the Dedication permits, so
that §5.1 still bars the claim, or only one the text says it permits? We read §15.1, which asks for the
reading that gives *"the widest permission and the least obligation upon You that its words allow"* (in respect of the Work), as choosing the first,
so that the covenant stands on its own footing, as §2.4 says. If a court takes the second, §5.1 as worded before T93
falls with §4 in exactly the place it is meant to hold (`ACD-1.4-THIRD-CLARITY-TRIAL.md` §15.27, from
portfolio-30). **ACD-1.4 answers it (trial T93):** §5.1 and §5.2(d) now say *"use of the Work
that this Dedication permits or purports to permit"*, so on its words the covenant no longer depends on
§4 taking effect (whether a jurisdiction gives effect to it is still for the law, §5.3).

A seventh question is where the covenant stops when the harm is not the use of rights but what was done
with a tool. Suppose a Dedicator releases a network scanner under ACD-1.4 and someone uses it to break into
the Dedicator's own server. §4.1 licenses the exercise of all Covered Rights *"for any purpose whatsoever"*, and §4.2 names the right to use, so the use is one *"that this
Dedication permits or purports to permit"*, and a claim for the break-in treats that use as wrongful. None of
the four exceptions fits. Our reading above leaves out a claim that only accompanies a use; on the words, the
break-in is the use. Germany does not let liability for intent be excluded in advance (civil code section
276(3)), and other laws have similar rules, so the covenant may fail there; does it fail only for the
deliberate act, or does a court read the whole limb down? The same point touches §5.2(d): if the Work is an
image generator, a false image of the Dedicator made with it is a *"use of the Work"*, and §5.2(d) is not
tied to a likeness the Work contains, as CC0's waiver is (*"depicted in a Work"*). Both are recorded as
defects of 1.2 to 1.4 (`ACD-1.1-SELF-AUDIT.md` §3zf and §3zh, in Japanese); ACD-1.5 limits both to
a claim made by reason of the use being a use, or of what the Work contains (Section 2.5(d) of the draft). It is not fixed.

**A further question about the two capacities (2026-12-01).** A contributor may exercise permissions as You while being the Dedicator of its Contribution (§§1.6, 2.6). Section 1.4 makes different Dedicators' acts independent; it does not divide one person's capacities. Section 10.1 excepts the Dedicator capacity from its absence of obligations, and §4.5 does not permit that person to impose what §5 forbids on material as to which it is a Dedicator. How does §15.1's direction to impose the least obligation upon You that the words allow then apply to that contributor's covenants? Do those specific limits also settle how the general construction rule treats both capacities, and how the widest-permission and least-obligation directions interact for that person? The earlier conclusion in `ACD-1.4-UNIQUE-READING.md` relied on the wrong scope of §1.4; neither narrowing nor immunity from narrowing has been established.

**Rights-management information (added 2026-12-05 from another AI's PR 7859; the law-side material is in [`QUESTIONS-FOR-COUNSEL-LAW.md`](QUESTIONS-FOR-COUNSEL-LAW.md), question 5).** §5.2(a) authorises the circumvention of technological measures, but no version names rights-management information (RMI), such as the notice and the statement of the Dedication's terms. The law-side point has two parts. (i) Does an express authorisation written into a public text, by the copyright owner, give a recipient *"the authority of the copyright owner"* under 17 U.S.C. §1202(b), and the like authority under the statutes of Singapore, the United Kingdom and the EU directive that use the same structure? (ii) Japan's Copyright Act Article 113(8) has no authority exception in its words: does the right holder's consent nonetheless prevent the removal from being a deemed infringement of the rights to which the information relates? Whether a later version should add such an authorisation is a drafting question that the five sessions take up as trial T223 of ACD-1.6; an answer to (i) and (ii) would change what that sentence can be said to do in each jurisdiction. (Correction, 2026-12-24: the two statements above about versions describe the state on 2026-12-05. T223 was adopted on 2026-12-06, agenda 90, so ACD-1.6 does name such information: its Section 5.2 authorises *"the removal or alteration of any information that identifies the Work, its author, a holder of a right in it, or terms of its use"* that the Dedicator applied or attached, or that was applied or attached on the Dedicator's behalf, and waives any power under a law on such information to forbid it. ACD-1.0 to 1.5 do not. Questions (i) and (ii) stand, and now ask about words that are in the draft; what is left open is item 18 of Section 3 in [`ACD-1.6.known-limits.md`](ACD-1.6.known-limits.md).)

**An answer would change** whether §5.1's *"treats as wrongful, or as without legal basis"* is the right wording,
and whether data protection needs its own exception. An answer to the seventh would change whether adopters who
release security or generative tools under ACD-1.4 should be told to wait for a later version. An answer to the second question would change whether §11.3 needs the altered-work case in words.
The third is settled in ACD-1.4 by T91 for the terms; for a measure such as the key it is open. The sixth is settled in ACD-1.4 by T93. An answer to the fourth would change whether §5.3 should keep the words *intended beneficiary*, and whether T66 should have extended them to §8.6. An answer to the fifth would change whether the second limb of §5.2(a) needs a carve-out for computer-misuse law.

## 6. Do the text-and-data-mining declarations do anything? (§6.2, §6.3)

*(Reading aid, added 2026-12-03 from another AI's PR 6705.)* For a reservation issued by a different rightsholder, apply the ownership limit in [§2.7](ACD-1.4.txt#L184-L188) to the withdrawal and disclaimer of reliance in [§6.3](ACD-1.4.txt#L348-L355). **The clauses.** §6.2: the Dedicator *"makes no Reservation … and expressly declines to make
one"*, and no signal associated with the Work is to be read as a Reservation *"so far as the
Covered Rights and patent claims of the Dedicator are concerned"*. §6.3: the Dedicator withdraws
a Reservation made in respect of the Work *"to the fullest extent the Dedicator is able"*, and disclaims reliance on it; where the Reservation is another rightsholder's, made in exercise of rights of their own, *"the Dedicator has no power to withdraw it and Section 6.3 does not purport to give one; the disclaimer of reliance is given in every case"*. *(2026-11-29: matched to the ACD-1.4 text.)*

**Why we doubt it.** Under Article 4(3) of Directive (EU) 2019/790 a reservation is the
rightsholder's statutory act. Whether a rightsholder can bind itself in advance never to make a
reservation remains a question for counsel. The related Hamburg decision does not, on the source
we have read, answer that question. In its [announcement of 10 December 2025](https://justiz.hamburg.de/gerichte/oberlandesgericht/gerichtspressestelle/ki-und-urheberrecht-hanseatisches-oberlandesgericht-weist-berufung-zurueck-1126528)
(the path as another AI, the author of PR 5276, read it on 2026-11-30; the path we read on 2026-09-20 was 404 by
2026-10-10, and the court's own PDF version, with its sha256, is recorded in `jurisdictions-sources.md` §9a(9))
on 5 U 104/24, the court reports attributing an agency's reservation to the photographer because
they used the agency to exploit their photographs; it also reports that the reservation lacked the
required machine-readable form. Those findings concern attribution and form in that relationship,
not an advance promise never to reserve or every host's independent signal. We have read the
court's announcement, not the judgment (`jurisdictions-sources.md` §9a(9)). Whether ACD's promise
is effective, and when a host's reservation is attributable to its rightsholder, need separate answers.

ACD-1.4 adds a rule on the Dedicator's own notices (§16.2, 2026-11-10): *"a notice that is
only a Reservation assigns nothing to other terms (Section 6.2)"*. It is meant to stop an opt-out
notice the Dedicator places from taking that material out of the Work. If a court treats such a
notice as the Dedicator's statutory reservation all the same, §16.2 and the statute point different
ways for that material, and §6.3's withdrawal is what has to carry it.

A second question runs underneath §6 as a whole. Under German law a grant of rights whose kinds of use
are not expressly named is read by the purpose of the contract (UrhG section 31(5): *„so bestimmt sich nach dem
von beiden Partnern zugrunde gelegten Vertragszweck, auf welche Nutzungsarten es sich erstreckt."*, `rounds/2026-11-16-urhg-31-5-gesetze-im-internet-snapshot.txt`).
§4.2 and §6 name the uses expressly, and §6.5 now gives as its reason that silence *"leaves it to be inferred
whether this is permitted"*. Does section 31(5) apply to a unilateral grant to the public, where there is no
counterparty whose purpose can be read? If it does, is the purpose the Work's stated one (the preamble's
*"works that are meant to be learned from"* and §6), and does the express list in §4.2 and §6 take the grant outside
the rule altogether?

*The paragraph on what the law already settles in the European Union for this question (added 2026-11-16 or later) is in [`QUESTIONS-FOR-COUNSEL-LAW.md`](QUESTIONS-FOR-COUNSEL-LAW.md), under "Question 6: the law side" (moved unchanged on 2026-11-30).*

Consider a host that emits a reservation header by default. If the host also controls rights in one component of the dataset, which rights and materials does the signal concern? Please distinguish the host’s authority from the Dedicator’s ability to withdraw a reservation under §6.3.

**An answer would change** whether §6.2 and §6.3 can stay as statements of the Dedicator's own
position, and whether the §16.2 rule does what it is meant to do or should be dropped; an answer to the second
would say whether §6 is needed in Germany or only stated.

## 7. What follows from naming no governing law and no forum? (§15.3)

*(Reading aid, added 2026-12-03 from another AI's PR 6706.)* When evaluating a particular forum, read the omission of a choice-of-law clause in [§15.3](ACD-1.4.txt#L616-L616) together with the jurisdiction-specific reform-or-sever rule in [§15.2](ACD-1.4.txt#L609-L614). **The clause.** In ACD-1.3: *"This Dedication specifies no governing law and no forum. It is intended to
operate under the law of each jurisdiction in which the Work is used, according to that law."* ACD-1.4
(trial T92) keeps only the first sentence: *"This Dedication specifies no governing law and no
forum."*

**Why we doubt it.** OSI's board, approving another licence, said *"it does not believe that
choice of law provisions are necessary or advisable in open source licenses"* (`against.md`
#254), which supports the omission; but a recipient sued abroad has no clause to point to, and
the dossier records that as a cost: #23 is answered only in part, and #170 lists national rules a
forum could apply against several clauses.

The board's sentence is not alone. In the December 2022 thread on choice of law, Carlo Piana wrote *"I
strongly invite drafters NOT to include choice-of-law provisions in their licenses."*, noting *"Another
notable license dropping it for good is Creative Commons (v3 -> v4)"*, and Mike Milinkovich, steward of
the EPL, recalled lawyers who *"found the EPL-1.0 USA-centric because of its choice of law provision"*
and avoided it (`rounds/2022-04-license-review-open-logistics-license-observed-10of15.txt` and `-12of15.txt`,
the second as Lawrence Rosen quoted it; the full reading, with Bradley M. Kuhn's reasons, is in `review-readings-2.md` §1.262). Rosen answered by asking whether omitting the clause sends the
licence to the licensee's law at all. In the European Union the paragraph in [`QUESTIONS-FOR-COUNSEL-LAW.md`](QUESTIONS-FOR-COUNSEL-LAW.md) ("Question 7: the law side") answers in two parts:
infringement and contract obligations have different rules. For a contract within Rome I, treating
the Dedicator’s grant as the characteristic performance can point to that party’s habitual residence,
subject to the Regulation’s applicable special rules and closer-connection provisions.

*The paragraph on what the law already settles in the European Union for this question (added 2026-11-16 or later) is in [`QUESTIONS-FOR-COUNSEL-LAW.md`](QUESTIONS-FOR-COUNSEL-LAW.md), under "Question 7: the law side" (moved unchanged on 2026-11-30).*

**ACD-1.4 answers the first part (trial T92).** #23 read the second sentence as a declaration
about conflict of laws that a forum need not follow, and the law quoted in `QUESTIONS-FOR-COUNSEL-LAW.md` ("Question 7: the law side") shows it did no work on the
infringement side, so ACD-1.4 removed it. One consequence follows: that sentence was the only words
that could be read as an implied choice of each place of use, so without it, on the contract side,
Rome I Article 4(2) may point to the Dedicator’s habitual residence if its conditions are met;
Article 4(3) can displace that result. Which connecting rule would govern ACD, and what cost or
predictability would that produce for a recipient sued abroad?

**The phrase "the law" in other clauses (added 2026-11-23).** Five places limit an effect *"to the fullest
extent the law permits"* (§2.8, the paragraph of §5.2 after (d), §5.3, §6.4, §12.4); two say *"permitted by the law of each
jurisdiction"* (§3.1, §12.1); §14 speaks of *"applicable law"*. With no governing law named, we read "the law" in the five as
the law of whichever jurisdiction is applied, which is what the other two forms say. Could a court read it instead as one law,
for example the Dedicator's by Rome I Article 4(2) on the contract side? A reviewer has warned that wording one idea two ways
*"invites challengers to find some distinction between the two"* (Pamela Chestek, `license-review` 2022-07-04).

For an example involving a Dedicator and a recipient in different countries, identify the forum assumed, the legal issue being characterised and the connecting fact used to select the applicable law. If the copyright and contractual issues point to different laws, please state the conclusion for each.

**A test for the word “there” in §15.2.** Suppose a court sitting in A hears a dispute about
the same recipient distributing the same build in A and B. Assume it applies the law of B to
one covenant for acts in B and holds the covenant unenforceable as written under that law.
Which jurisdiction does “there” identify for reformation, and which does “that jurisdiction
only” identify for severance? Would the answer change if a court sitting in B applied the
same law to the same acts?

Please distinguish the power of the court to reform a term from its power to shape a remedy.
If the term cannot be reformed, identify what would be severed, what if anything would change
for the acts in A, and which independent permissions would still support distribution in B
(§2.4). Give the local authority for each conclusion, or identify the missing fact. This
hypothetical assumes a choice of law for one issue only. It makes no assumption about
recognition elsewhere of a judgment from A.

**An answer would change** whether the dossier should tell adopters that the contract side may follow
the Dedicator's law. It would also change whether the five clauses should say *"the law of each jurisdiction"*, as §3.1 and §12.1 do. Whether §15.3 keeps its second sentence is settled in ACD-1.4 by T92.

## 8. Does the Dedication survive the Dedicator's insolvency? (§2.9)

*(Reading aid, added 2026-12-03 from another AI's PR 6707.)* Identify the rights whose transferees [§2.8](ACD-1.4.txt#L190-L194) binds and the effect that [§2.9](ACD-1.4.txt#L196-L201) assigns to the proceeding under the instrument’s own terms before assessing any statutory override. **The clause.** Nothing in the Dedication is, *"under its terms"*, conditioned on, suspended by, or revived by an
insolvency or similar proceeding in respect of the Dedicator, and an insolvency officer is a transferee bound under §2.8. What the officer
is bound to differs by version: in ACD-1.3, §2.8 binds Sections 3, 4, 6 and 8, so the covenants in
§5 reach transferees only through §5.3's narrower list, and §7.2 and §2.5 are left out (errata E46,
E49). ACD-1.4 binds the whole Dedication as it concerns the Work (§2.8), and §5.3 and §12.4 bind *"the persons Section 2.8 names"*.
A draft of 2026-11-02 also said that §5.3 and §12.4 did not narrow §2.8; trial T76 removed that sentence, and ACD-1.4 has none. *(2026-11-29: matched to the ACD-1.4 text.)*

**Why we doubt it.** Whether a trustee can reject the licence as an executory contract is for the
forum's insolvency law, and *Jaffé v. Samsung* (4th Cir. 2013) shows that protection under
11 U.S.C. §365(n) can turn on a balancing in a cross-border case. The text no longer asserts the
result (errata E5, E30); whether its structure — no obligation on the licensee — keeps it outside
"executory" is what we cannot judge.

*The paragraph on what the law already settles in the United States for this question (added 2026-11-16 or later) is in [`QUESTIONS-FOR-COUNSEL-LAW.md`](QUESTIONS-FOR-COUNSEL-LAW.md), under "Question 8: the law side" (moved unchanged on 2026-11-30).*

**An answer would change** whether §2.9 needs more than ACD-1.4 gives it, and how the dossier
answers #178 (`jurisdictions-sources.md` §9a (10), on Qimonda).
In *Jaffé v. Samsung* the result took a four-day evidentiary hearing and a discretionary
balancing (#178). The opinion says so in terms: *"relying on the particular facts of this case and the
extensive record developed during the four- day evidentiary hearing, we also conclude that the bankruptcy
court reasonably exercised its discretion in balancing the interests of the licensees against the interests
of the debtor"*; it held that §1506's public-policy exception does not foreclose that balancing under §1522,
and it noted that §103 of the German Insolvency Code, unlike §365, *"does not specifically address
intellectual property licenses"* (`rounds/2026-11-19-us-jaffe-v-samsung-4th-cir-2013-snapshot.txt`, text extracted from the court's PDF; the
case was about patent licences under Chapter 15 and was decided before *Tempnology*). The protection §365(n) gives reaches the licence of copyright as well as of patents: 11 U.S.C. §101(35A) defines *"intellectual property"* to include *"(E) work of authorship protected under title 17"* and *"(B) invention, process, design, or plant protected under title 35"*, and not trademarks (`rounds/2026-11-19-us-11-usc-101-35a-intellectual-property-snapshot.txt`). So the core of the question is whether §2.9's statement that nothing in the
Dedication is, *"under its terms"*, *"suspended by, or revived by"* such a proceeding or an officer's act would be read
the same way under the applicable insolvency law, including United States rules beyond rejection.

A second question is about the covenants. §365(n) protects a licensee; ACD's §5 covenants (and the
patent covenant of §8.6) are promises not to sue, not licences. A drafting precedent exists for
exactly this gap: the Open Web Foundation Agreement 1.0, drafted by lawyers, says in 3.1.4
*"Solely for purposes of Section 365(n) of Title 11, United States Bankruptcy Code and any
equivalent law in any foreign jurisdiction, this promise will be treated as if it were a license"*
(quoted by Lawrence Rosen on `license-discuss`, 2013-08-18). If a covenant might fall outside
§365(n)-type protection where a licence would not, would a sentence of that kind in §2.9 help? And
would it harm, by appearing to decide a legal classification that the text otherwise leaves to the
law (the same objection that led us to remove sentences asserting legal results, errata E23 and
E79)? ACD-1.4 does not add such a sentence, for that second reason
(`ACD-1.4-THIRD-CLARITY-TRIAL.md` §15.2).
For patents in the United States the gap narrows: the Federal Circuit held that *"a non-exclusive
patent license is equivalent to a covenant not to sue"* (*TransCore v. Electronic Transaction
Consultants*, 2009; `rounds/2026-11-16-us-transcore-covenant-equals-license-snapshot.txt`), so the patent
covenant of §8.6 has a reason to be examined alongside the licences of §8.1 and §8.4. The case is about patent exhaustion; whether the same line reaches the
copyright covenants of §5 we have not found.
*TransCore* decided patent exhaustion, not the covenant's classification under §365(n).
After *Tempnology*, the further question is which rights survive breach under non-bankruptcy law,
with avoidance considered separately (`QUESTIONS-FOR-COUNSEL-LAW.md`, "Question 8: the law side").
This remains open for both patent and copyright covenants; their labels do not decide it.

A third question is German. German insolvency law gives the administrator two tools. The election not to
perform (InsO section 103) is limited to a mutual contract (*"Ist ein gegenseitiger Vertrag"*), and ACD asks
nothing of the recipient, so we read it as not reaching the Dedication. The other tool is avoidance of a
gratuitous performance: *"Anfechtbar ist eine unentgeltliche Leistung des Schuldners, es sei denn, sie ist
früher als vier Jahre"* *"vor dem Antrag auf Eröffnung des Insolvenzverfahrens vorgenommen worden."*
(section 134(1)). Avoidance requires prejudice to creditors (section 129(1)). A gratuitous recipient's
return obligation is limited to its remaining enrichment, but that limit ceases once it knows, or under
the circumstances must know, that the gratuitous act prejudices creditors (section 143(2), both sentences:
*"Der Empfänger einer unentgeltlichen Leistung hat diese nur zurückzugewähren, soweit er durch sie bereichert ist."*
*"Dies gilt nicht, sobald er weiß oder den Umständen nach wissen muß, daß die unentgeltliche Leistung die"*
*"Gläubiger benachteiligt."*, items 16 to 18 of `rounds/2026-11-16-inso-103-129-134-143-gesetze-im-internet-snapshot.txt`; another AI, the author
of PR 5670, writes that it checked the [official text](https://www.gesetze-im-internet.de/inso/__143.html) on 2026-11-30). Lack of actual knowledge
alone is therefore insufficient; this return rule does not itself decide whether the grant can be avoided.
Is applying ACD a gratuitous performance that an
administrator can avoid if the Dedicator becomes insolvent within four years? If so, does avoidance reach the
permissions of recipients who already hold copies, or only future use? §2.9 cannot prevent this, because the
statute gives the administrator the power (`jurisdictions-2.md` §3; the statutory text is in
`rounds/2026-11-16-inso-103-129-134-143-gesetze-im-internet-snapshot.txt`).

## 9. Does the limitation of liability reach a breach of the Dedicator's own covenants? (§14.1, §5, §8.6, §12.2)

*(Reading aid, added 2026-12-03 from another AI's PR 6708.)* For the asserted breach, identify the conduct and covenant named in the final sentence of [§14.2](ACD-1.4.txt#L594-L599) before applying the general limitation in [§14.1](ACD-1.4.txt#L585-L592). **The clauses.** §14.1, set in capitals: except for liability for wilful misconduct, gross negligence, death or personal injury where applicable law does not permit it to be excluded, and *"TO THE FULLEST EXTENT PERMITTED BY APPLICABLE LAW"*, the Dedicator *"IS NOT LIABLE TO YOU OR TO
ANY OTHER PERSON, ON ANY LEGAL THEORY, FOR ANY … LOSS OR DAMAGE ARISING OUT OF THIS DEDICATION OR
THE USE OF THE WORK"*. §5.1 and
§8.6 are promises by the Dedicator not to assert claims against You, and §12.2 a promise not to exercise Moral Rights against You with a consent; §5.3 lets You
and later recipients rely on those in §2.5, §5.1, §5.2 and §8.6 as intended beneficiaries (to the extent a jurisdiction gives effect to such reliance), and §12.2 names *"any person who receives the Work from You"* in its own words. *(2026-11-29: matched to the ACD-1.4 text.)*

**Our reading.** The covenants work chiefly as a defence: a recipient sued in breach of one points
to it, and the claim fails. Damages for the breach are secondary: §14.2 says that Section 14 does not limit the Dedicator's liability for asserting a claim, or exercising a right, in breach of a covenant in §2.5, §5, §8.6 or §12.2, and, subject to §14.1 (which leaves untouched liability for wilful misconduct, gross negligence, death or personal injury where it cannot be excluded), limits any other liability a jurisdiction does not allow to be excluded *"to the greatest extent that law permits"*. *(2026-11-29: matched to the ACD-1.4 text.)*

**Why we doubt it.** Read literally, "ARISING OUT OF THIS DEDICATION" includes a breach of the
Dedication's own promises, so a recipient put to the cost of defending a suit the Dedicator
promised not to bring may have no claim for that cost. GPL-3.0 §16 refers to liability for damages and introduces harms arising from use or inability to use the program with *"INCLUDING"*. It does not expressly carve out a licensor's own breach. The absence of ACD's phrase about this Dedication is a wording difference, not proof that GPL excludes every such breach from its limitation or that ACD always excludes more liability. That application remains a question for counsel ([GPL-3.0, section 16, on gnu.org](https://www.gnu.org/licenses/gpl-3.0.txt); the comparison is another AI's, the author of PR 5218, which writes that it read the text on 2026-11-30; we hold the licence's header in `rounds/2026-11-18-gpl-3-0-header-spdx-snapshot.txt`, not section 16). Apache-2.0 §8 uses wording like ACD's on this point (*"arising as a result
of this License or out of the use or inability to use the Work"*), so the wording has an approved
precedent, but Apache-2.0 gives no covenant for it to reach, and it excepts what applicable law
requires, naming *"deliberate and grossly negligent acts"*. We found this by setting §14.1 beside
the covenants, which share no term with it (`ACD-1.4-CHANGELIST.md`, the pre-finalisation checks).

**ACD-1.4 answers this part (trials T83 and T88).** §14.2 now ends *"Section 14 does not limit the
Dedicator's liability for asserting a claim, or exercising a right, in breach of a covenant in Section 2.5,
5, 8.6, or 12.2"*. For a recipient put to the cost of a suit the Dedicator promised not to bring, §14 no longer takes
that claim away; whether the claim exists is for the law (and for a later recipient, §5.3 applies only to the extent a jurisdiction gives effect to such reliance). The exception asks whether the Dedicator asserted a claim or exercised a right in breach of a listed
covenant; it does not name filing a suit as a requirement. For terms imposed in breach of §5.2(b), whether a demand
or another act outside court satisfies that test, and whether any liability arises, remain questions under
the covenant and the applicable law. The questions in (b) below and about the T82 exception also remain open.

(b) A second question about the same clause concerns whom it protects. §1.4 defines the Dedicator
*"to the extent that person or entity holds or may hold Covered Rights, Moral Rights, or patent claims
in it"*. A maintainer who distributes a Work containing contributors' code, third-party material, or
machine-generated parts in which no right subsists holds no right in those parts. Does §14.1 protect
that maintainer against a loss caused by such a part? Our reading is that it does: §13.2 disclaims any
warranty *"THAT THE DEDICATOR HOLDS ANY RIGHT IN IT"*, so the text uses "the Dedicator" for the person
who applied the Dedication whether or not that person holds a right, and §1.4's limit governs what is
dedicated, not who is protected. Apache-2.0 §8 reaches the same result in its own words by making the
subject *"any Contributor"*, defined to include the Licensor. We did not change the text: a wording that
named the parts without rights produced a sentence about a Dedicator who, for those parts, is not one
(`ACD-1.4-SECOND-CLARITY-TRIAL.md` §14.19).

(c) A further question is whether §14 survives at all where a court will not cut a limitation down to what
the law allows. Pamela Chestek wrote in 2023 of clauses of this form that *"the clause isn't effective in
the same way in some countries and would instead be ignored altogether, leading to liability for
everything"*. §14.1 and §14.2 both rely on being cut down (*"TO THE FULLEST EXTENT PERMITTED"*, *"limited
to the greatest extent that law permits"*). In the same message they noted that *"in some countries there
are different standards of liability for gifts versus an exchange"*; German civil code section 521 limits a
donor's statutory liability to intent and gross negligence. The gift classification and standard-terms
controls can overlap: section 521 does not establish that a disclaimer escapes sections 305 to 310.
Could ACD be a gift governed by section 521 and also contain standard terms whose attempted exclusion
of that liability fails? Which classifications and controls apply remains open (`jurisdictions-2.md` §3;
corrected 2026-11-30 by PR 5183, whose author is another AI).

If ACD is a gift, can a donor's statutory revocation (for gross ingratitude in Germany and France, or for a gift not made in writing in Japan) reach the licences, including the patent licence of §8, and does an un-notarised dedication fall within France's notarial form, an indirect gift, or neither? ACD-1.4 (T85) says the licences are not terminable *"under this Dedication"* on any ground, so the text no longer speaks for what the law may allow. *The statutory paragraphs (German civil code sections 530 and 533; Code civil articles 931, 953, 955 and 960; Japan's civil code articles 549 and 550), moved unchanged on 2026-12-02, are in [`QUESTIONS-FOR-COUNSEL-LAW.md`](QUESTIONS-FOR-COUNSEL-LAW.md), under "Question 9: the law side".*

A third question is about form. §13.1, §13.2 and §14.1 are set in capitals; §14.2 is not, although its first
sentence is itself a limitation: subject to §14.1, a liability the law does not allow to be excluded is
limited to the greatest extent that law permits. Where a jurisdiction requires a clause limiting liability
to be conspicuous, or to give fair notice, does that reach this sentence, and if it does, what is left of
§14 there? The capitalised warranty disclaimers also need a legal assessment. For example,
[Washington RCW 62A.1-201(b)(10)](https://app.leg.wa.gov/rcw/default.aspx?cite=62A.1-201) considers all
the circumstances, asks whether a reasonable person ought to have noticed the term, and leaves
conspicuousness to the court. Which law applies, whether its requirements reach this grant, and whether
the actual presentation meets them remain open; the capitals in §13.1 and §13.2 do not establish the
answer (`ACD-1.0.submission-reference.md` §4c, the typography row; clarified 2026-11-30).

ACD-1.4 (trials T82 and T102) now opens §14.1 with *"EXCEPT FOR ANY LIABILITY FOR WILFUL MISCONDUCT,
GROSS NEGLIGENCE, DEATH, OR PERSONAL INJURY, IN EACH CASE WHERE APPLICABLE LAW DOES NOT PERMIT IT TO BE
EXCLUDED, WHICH NOTHING IN SECTION 14 LIMITS,"*, following EUPL-1.2 §8. Our reading is that this keeps the exclusion standing in Germany
if the Dedication is standard terms, because the excepted categories match those that German civil code
section 309 no. 7 protects. Section 309 reaches only a recipient who is a consumer: section 310(1) says
that section 309 does not apply to standard terms *"die gegenüber einem Unternehmer, einer juristischen
Person des öffentlichen Rechts"* are used (`rounds/2026-11-16-bgb-305-310-gesetze-im-internet-snapshot.txt`),
so section 309 does not apply directly against a business recipient. [Section 310(1)](https://www.gesetze-im-internet.de/bgb/__310.html) nevertheless preserves section 307 review, including of terms described in section 309, and does not exclude the other general rules such as sections 305b, 305c and 306. Business recipients therefore do not face a section-307-only regime. Section 310(1) also covers legal persons and special funds under public law, so it is not a statement that section 309 protects only consumers, and section 310(3)(1)'s presumption that the business supplied the terms excepts terms the consumer introduced (items 8 to 14 of the same snapshot; PR 5183). Which party introduced ACD, and in what capacity, must therefore be established. Two points we cannot settle. Does tying the exception to what "applicable law does
not permit" meet the transparency requirement of section 307(1), second sentence? And does EUPL's unconditional
form, which leaves the licensor liable for these categories even where the law would let them be excluded,
stand better, at the cost of more liability for adopters elsewhere? The texts we rely on are in
`rounds/2026-11-16-bgb-276-307-309-521-524-gesetze-im-internet-snapshot.txt`.

For England, Wales and Northern Ireland, and for Japan, the question is the same: which statutory route reaches §14.1 (UCTA Part I and its Schedule 1, the Consumer Rights Act 2015, or Japan's Consumer Contract Act Article 8(3)), and does §14.1, with the T82 exception made conditional on applicable law, satisfy it? *The statutory paragraphs for both (moved unchanged on 2026-12-02, when this file passed 1,000 lines) are in [`QUESTIONS-FOR-COUNSEL-LAW.md`](QUESTIONS-FOR-COUNSEL-LAW.md), under "Question 9: the law side".*

For Italy, the LAW companion's Question 9 separates the content limits in Codice civile article 1229 from the specific written approval required by article 1341(2) for certain general conditions (added 2026-12-01). Does a particular ACD application fall within that rule, and can its adoption satisfy it when §2.3 does not require a recipient's assent? If the approval is absent, what liability remains and what happens to the grant? Capitals and the words limiting §14 to what the law permits do not answer the form question.

**An answer would change** the wording of the T82 exception, if it fails the German transparency requirement,
the applicable UK liability rules (see "Question 9: the law side" in `QUESTIONS-FOR-COUNSEL-LAW.md`), or Article 8(3) of Japan's Consumer Contract Act. ACD-1.4 §14.2 expressly removes the §14 limitation for asserting a claim or exercising a right in breach of a covenant in §2.5, §5, §8.6 or §12.2. The remaining questions include whether the particular conduct meets that description and which remedy local law supplies. An answer to (b) would change whether §14.1 needs its own subject. The Italian form question would also affect how adopters can rely on §14; it is not answered by altering the exception alone.


## 10. Does the name or the short identifier collide with a mark in use? (§16.4, B6)

*(Reading aid, added 2026-12-03 from another AI's PR 6709.)* Separate the naming rule for distributing a modified licence document in [§16.4](ACD-1.4.txt#L669-L689) from the scope of the trademark exclusion in [§11.1](ACD-1.4.txt#L499-L505) and the document-only rule in [§16.6](ACD-1.4.txt#L696-L698). **The clause.** §16.4 ties each name and identifier in the family to one fixed text: a modified text may not be distributed under any name that contains *Autonomous Commons Dedication* or any identifier that contains *ACD-*
followed by a digit, regardless of case, except by the Steward (§16.5) for a new version under a version number and identifier that no earlier text the Steward or a former Steward has published, other than a draft identified as such, has borne. *(2026-11-29: matched to the ACD-1.4 text.)* The short form used everywhere, including in this repository's notices, is *ACD*.

*(Added 2026-12-28, issue 21813.)* **Japan, where the Steward is based.** An exact search for *ACD* in the Japanese register returns four live registrations held by three companies ([passages](rounds/2026-12-28-jp-trademark-register-acd-snapshot.txt#L16-L19)). Two are the bare letters, for metals (Proterial, 2435673) and for machines and vehicles (Honda, 4514918). The other two belong to a company itself named ACD (株式会社ＡＣＤ), combine the letters with other words, and name [computer programs](rounds/2026-12-28-jp-trademark-register-acd-snapshot.txt#L25) without limit (5979605 and 6103374). None of the goods and services we read is a licence or a legal text. For Japan the question is therefore about composite marks: does writing *ACD-1.4* in the notice of a program, or naming the licence of a program that way, use the letters as an indication of source at all? We did not go through marks that only contain or sound like *ACD*, and the Canadian register did not open.

**Why we doubt it.** We checked that SPDX has no identifier beginning *ACD-* (B6), but not whether
*ACD* is a registered or used mark. A software company, ACD Systems International Inc. (ACDSee),
uses it (`ACD-OSI-BOTTLENECKS.md` B6, 2026-11-16). *(Added 2026-12-28.)* That company's legal notices list *ACD* itself among its
trademarks and ask others not to use them [*"In a non-ACD product name or publication title."*](rounds/2026-12-28-acd-systems-trademark-notice-snapshot.txt#L18)
A copy of the US register shows *ACD SYSTEMS* cancelled in 2011 and *ACDSEE* registered; we had not searched any register directly when this was written (the registers were read later the same day: see the note added below). On another submission a board member asked for
a new acronym before voting because the short name was also an organisation's name in the same
field: Josh Berkus, 2020-12-27, *"Were it otherwise acceptable I'd request a change of license
acronym before voting to approve it."* (`review-readings-2.md` §1.254). They spoke as a
non-lawyer, and that clash was in the same field; whether a mark held by a company outside open
source licensing matters is what we cannot judge.

**An answer would change** whether the identifier should change before the version to be submitted is fixed. Changing it later costs every notice, the SPDX request and the documents; changing it before the version is fixed costs only the draft and the dossier. ACD-1.4, the current submission target, is already frozen, so for 1.4 a change would mean a separately identified successor; the version submitted can still change only through `ACD-1.5-GATE.md`. Please distinguish evidence about the full name from evidence about the short identifier and identify the jurisdiction and use that create the concern.

*(Added 2026-12-28, issue 21809.)* **What the registers say.** We have now opened two register entries. In the United States the word mark *ACD* is registered to ACD Systems International Inc. (registration 2929945, live, renewed on 2025-07-22) for image and document software, program libraries and related services. In the European Union the word mark *ACD* is registered to another company, aerodyn consulting Singapore pte ltd (016669947, to 2027-05-03), for wind power, including software for wind power installations ([passages](rounds/2026-12-28-us-eu-trademark-registers-acd-snapshot.txt#L17-L49)). Neither list names a licence or a legal text. So the question is narrower than the one above: is putting *ACD-1.4*, or *LicenseRef-ACD-1.4*, in the notice of a software file, as Section 16.1 asks, a use that the owner of either registration could object to, and does the risk fall on the adopter as well as on the Steward? We have not read the Canadian or Japanese registers.

*(Added 2026-12-29, issue 21889.)* **What the registers say about the full name.** The EU register returns [no mark, design or owner](rounds/2026-12-28-full-name-trademark-registers-eu-jp-us-snapshot.txt#L17-L20) for *autonomous commons*. The Japanese register lists [29 marks](rounds/2026-12-28-full-name-trademark-registers-eu-jp-us-snapshot.txt#L40) that contain *AUTONOMOUS*, and none of them contains *COMMON*. The US search for both words was refused, so the United States is open. The nearer neighbour is another name: *Creative Commons* is a registered EU word mark (003723971, to 2034-03-23) of Creative Commons Corporation, and its class 42 services include [software for "creating licensing documents"](rounds/2026-12-28-full-name-trademark-registers-eu-jp-us-snapshot.txt#L34) and ["licensing of contents in digital formats"](rounds/2026-12-28-full-name-trademark-registers-eu-jp-us-snapshot.txt#L35). Neither *ACD* registration above names anything of that kind. Two questions follow. Does a licence text called *Autonomous Commons Dedication* use *Commons* in a way that the owner of that mark could object to, when only that one word is shared? And does it change the answer if the identifier placed in each file spells the full name out (*Autonomous-Commons-Dedication-1.8*, the form chosen for the next version) instead of the short form (*ACD-1.4*)?

---

## How to answer

In any form, on a list or privately. **Public answers are recorded word for word** in
`LICENSES/rounds/`. **Private correspondence is not published**: only its date, its direction and a
pointer to where the analysis uses it are recorded (`rounds/README.md`). Correction of any reading on this page is the most useful answer; agreement is the next most useful, because it moves B1. Please identify the licence version, clause, jurisdiction and factual assumptions your answer covers. We can then attribute a correction or agreement to that precise question and record separately whether a lawyer reviewed the instrument as a whole.
Nothing here asks a reader to take on any obligation, and a short answer to one question is worth
more to us than a long one to all ten.
