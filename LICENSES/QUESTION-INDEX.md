---
file: LICENSES/QUESTION-INDEX.md
audience: OSI license-discuss / license-review participants, licence reviewers
last-updated: 2026-11-26
clause-numbers: ACD-1.4
canonical-ref: LICENSES/REVIEWERS.md (entry point) / LICENSES/ACD-1.0.against.md (the adverse case) / LICENSES/ACD-1.4.txt (the licence applied here and prepared for submission) / LICENSES/ACD-1.0.txt (the text posted for discussion)
---

# If you were going to ask — where the answer already is

There are **450** worked entries across this directory (the number is kept equal to the count by Check 460 on every build; the list is append-only, so treat it as a floor). This page exists so that you do not have to
find them by guessing which filename they are in. **It is organised by the question, not by the
document.**

If your question is not here, that is our omission and worth saying on the list.

## The ones most likely to come first

| Question | Where |
|---|---|
| If nobody has to keep the notice, is your warranty disclaimer worth anything? | **Weaker, yes — and the loss is ours.** `review-responses-boilerplate.md` §15/§16; `submission-reference.md` §1b. Permissions are unaffected; the disclaimer is |
| Isn't this "not a licence" at all? | `submission-reference.md` §1b — the argument made against the Unlicense in 2020. §4.1 says "grants You a licence" in terms, which is more than the Unlicense had to work with |
| Is this even a software licence? | **Measured, and the answer is unhelpful to us**: "program" and "executable" appear 0 times, "software" twice and never in an operative clause. `submission-reference.md` §1d; the risk is `against.md` #37, #50 |
| Isn't a public domain dedication outside what OSI reviews? | `submission-reference.md` §1b — with the Unlicense precedent and the two ways it cuts against us |
| So this is a dedication with a licence bolted on as a fallback? | **No.** §4 is granted independently of §3 and does not wait for it to fail (§4.4). `clause-reference.md` §4.4 row; `review-responses.md` §2 |
| Has a lawyer read it? | **No.** `submission-reference.md` §5 and §4c; `against.md` #1 — it is the weakest point and is stated without hedging |
| Who wrote it? | **The goal was the owner's; every clause is an AI's.** He decided to have a licence of his own and said it should aim at external approval, and gave the goal and the top-level direction; an AI generated the concrete legal design and the text under a standing delegation, and the name, the generalised instrument and the packet took shape during that delegated work, whose concrete state he came to know afterwards. He read the full text before sending, and he answers for it as Dedicator and steward. `submission.md` §E.1; `against.md` #5, #187 |
| How many people use it? | **One repository.** `submission-reference.md` §5; `against.md` #4. Reusability is shown structurally in §4b — a different property from adoption |
| CC0 was stopped by OSI — why would this be different? | `comparison.md` §1.4 — the 2012 objection was the **patent carve-out** (weakening estoppel; putting users on notice), and §2.5 and §8.3 are built against exactly those two. **It does not follow that this clears the bar CC0 did not** |
| Why not just use MIT-0, 0BSD, CC0 or Apache-2.0? | `comparison.md` §1 — including **when those are the better choice**, which is most of the time |
| 0BSD already exists and is fungible — why another one in this category? | `comparison.md` §1 — **answered in the frame the list actually used** (Rob Landley, `license-discuss` 2026-08-07). ACD-1.0 is fungible in the same sense (§10.2), so the cost of another entry is low; that is the whole of the answer, and **the same fact cuts against us** |
| Other AI licences have been submitted and none approved — why would this one differ? | `comparison.md` §1.45 — **the three objections that stopped the nearest comparator (AI-MIT / AIAL-1.0, withdrawn one day after submission) mapped clause by clause**. They do not fire here because ACD-1.0 removes conditions where the others add them. **What that does not establish** is also stated there |
| Doesn't OpenMDW or ModelGo already do this? | `comparison.md` §1.5 — adjacent, not the same question; and where they are better than this one. `against.md` #28, #31 |
| Suppose they do add AI terms — what is left? | `comparison.md` §1.35 — **four of seven distinguishing features would close**; three would not (it does not presume a right exists; it imposes no condition; computational use is defined once at the top rather than added at the edge). With the costs of that structure listed beside them |
| Won't GPL or Apache just add AI terms in their next version? | `comparison.md` §1.3 — **checked**: FSF and ASF are responding through criteria and guidance, not licence text, and no GPLv4 is announced. **If that changes, the section gets rewritten, not defended** |
| Is this just licence proliferation? | The honest answer is that it is not obviously not. `comparison.md` §1 closing; `against.md` #28, #33. **§1.38 quotes the heuristic a reviewer actually applied in 2026-07** — "if in more than 25 years nobody thought of it … unless something new has come around (see the SaaS model, or extensive AI model usage)" — which speaks to the category, not to this instrument |

## Conformance

| Question | Where |
|---|---|
| Does it meet each OSD criterion? | `submission-reference.md` §3 — all ten, individually |
| Where is each criterion arguable? | `submission-reference.md` §3b — the counter-argument for all ten, written by us. **OSD 7 is the one we expect to be litigated** |
| You grant over several kinds of right — do you react to litigation over all of them? | **There is nothing to react with.** §10.4 terminates nothing; §8.2 says the absence is deliberate. `review-responses-boilerplate.md` §15/§16; the cost is `against.md` #16, #46 |
| With no notice obligation, how does a downstream recipient show the patent licence covers them ("chain of custody")? | The patent licence is granted directly to each person exercising the permission. In ACD-1.4, §1.6 defines You and §1.4 defines the Dedicator. An intermediary may remove notices. A recipient may therefore need independent evidence connecting its copy to this Dedicator and the claim to the patented subject matter. [§1.6](https://github.com/yutapr0117-design/portfolio/blob/2256510d2bb315aa8b069505b679758d055b3d36/LICENSES/ACD-1.4.txt#L102-L107) [§8.1](https://github.com/yutapr0117-design/portfolio/blob/2256510d2bb315aa8b069505b679758d055b3d36/LICENSES/ACD-1.4.txt#L388-L395) [§8.5](https://github.com/yutapr0117-design/portfolio/blob/2256510d2bb315aa8b069505b679758d055b3d36/LICENSES/ACD-1.4.txt#L427-L433) |
| Why not just add a separate patent grant to 0BSD? | **That route exists; a per-project grant is an unreviewed text each time, and it answers one gap of three.** `review-responses-clauses.md` 帰属ゼロ + 明示特許; `against.md` #276 |
| Doesn't zero attribution feed provenance loss in AI supply chains? | **It does not solve it, and says so; provenance is carried outside the licence (SPDX / CycloneDX).** Authors who want attribution should pick a licence that requires it. `review-responses-clauses.md`; `against.md` #277 |
| How would your conditions work for a hosted API where nothing is transferred? | **There are no conditions to work.** §10.1 / §4.3; §16's conditions bind the licence text only (§10.5, §16.6). `against.md` #47 |
| Does §5.2's anti-DRM covenant restrict the user? | No — it binds the Dedicator. `review-responses-boilerplate.md` Q26 |
| Does §16.4's name restriction breach OSD 4? | No — §10.1 is limited to conditions "in respect of the Work"; §16.4 governs the licence text. `against.md` #27; the loose shorthand is errata E3 |
| §11 says no trademark right, but §16 makes the name carry meaning — which is it? | **Both, and §10.5 / §16.6 are the join.** §16's conditions bind the licence text, not the Work. `clause-reference.md` — the six clauses that disclaim being conditions form one mesh |
| Does §11.3 (no false attribution) discriminate? | No — it states a limit of reach, and says so in terms. `clause-reference.md` §11.3 row |

## The text itself

| Question | Where |
|---|---|
| Does distributing the licence document itself have conditions? | Yes. Under ACD-1.4, a translation distributed under the ACD name must identify itself as a translation and state that English prevails. A re-encoding under that name must be identified as such and preserve the words. Both rules concern distribution of the document. [§16.4](https://github.com/yutapr0117-design/portfolio/blob/2256510d2bb315aa8b069505b679758d055b3d36/LICENSES/ACD-1.4.txt#L669-L689) [§16.5](https://github.com/yutapr0117-design/portfolio/blob/2256510d2bb315aa8b069505b679758d055b3d36/LICENSES/ACD-1.4.txt#L691-L694) [§10.5](https://github.com/yutapr0117-design/portfolio/blob/2256510d2bb315aa8b069505b679758d055b3d36/LICENSES/ACD-1.4.txt#L492-L494) |
| Why is the same protection expressed three different ways? | Deliberate layering: surrender (§3), licence (§4), covenant (§5) — and §8.6 gives patents the second footing, §12.2 does the same for moral rights. `clause-reference.md` |
| Where is the explanation for each clause of the submission candidate? | The [ACD-1.4 clause reference](ACD-1.4.clause-reference.md) covers all 80 clauses of the frozen candidate. The [82-clause commentary](ACD-1.0.clause-reference.md) uses the numbering of the earlier discussion text. |
| Didn't you say the text was finished? | **We said "zero findings" and were wrong to put it that way.** `READY-TO-SUBMIT.md` now records what the word meant and what the standard for submitting actually was. `against.md` #52 |
| Are there known defects? | **Yes — the count is the one `errata.md` states** (Check 460 compares it). `errata.md` — with severity, what the successor does (1.1 frozen 2026-09-17; later fixes in the 1.2 draft), and why none is fixed in 1.0 |
| §16.1 tells adopters to write an unregistered SPDX identifier | **Correct, and it is the highest-severity item.** `errata.md` E1; `review-responses-boilerplate.md` §15/§16 |
| Does an assertion of patent infringement terminate an ACD-1.4 permission? | Section 8.2 denies the Dedicator a termination power, including upon patent litigation. Section 10.4 extends the absence of termination under the instrument to every permission. Neither provision warrants enforceability in every jurisdiction. [§8.2](https://github.com/yutapr0117-design/portfolio/blob/2256510d2bb315aa8b069505b679758d055b3d36/LICENSES/ACD-1.4.txt#L397-L405) [§10.4](https://github.com/yutapr0117-design/portfolio/blob/2256510d2bb315aa8b069505b679758d055b3d36/LICENSES/ACD-1.4.txt#L487-L490) [§13.2](https://github.com/yutapr0117-design/portfolio/blob/2256510d2bb315aa8b069505b679758d055b3d36/LICENSES/ACD-1.4.txt#L574-L577) |
| Does ACD-1.4 classify itself under insolvency law? | Section 2.9 lists events that do not trigger suspension or revival under ACD's terms. It treats the officeholder as a transferee for §2.8, whose effect is limited by applicable law. It does not decide a court's classification. The [historical objection](ACD-1.0.against.md) concerned the earlier text. [§2.8](https://github.com/yutapr0117-design/portfolio/blob/2256510d2bb315aa8b069505b679758d055b3d36/LICENSES/ACD-1.4.txt#L190-L194) [§2.9](https://github.com/yutapr0117-design/portfolio/blob/2256510d2bb315aa8b069505b679758d055b3d36/LICENSES/ACD-1.4.txt#L196-L201) |
| §6.4 says outputs are "not encumbered" in absolute form | `against.md` #22 — §6.5 makes §6 declaratory, so the effect is right and the phrasing is loose |
| §8.4 drops §8.1's proviso — does it reach claims unrelated to the Work? | **It reaches wider, and the clause says so itself.** Two limits remain (ownership, causation); the subject-matter link is what was deliberately removed. `review-responses-clauses.md` §8; open question at `errata.md` E6 |
| §8.4's patent grant looks very broad | It is, and that is a cost to adopters with patents. `against.md` #16 |
| §16.3 invites applying the notice to anyone's work | `against.md` #20; errata E2 — §2.7 bounds the effect, but the wording is wider than needed |
| Isn't it premature to licence AI-generated material when its legal status is unsettled? | `review-responses-boilerplate.md` §15/§16 — the strongest objection to §9, and largely right **against instruments that assume a right exists**. §9 is built the other way round |
| Do you meet the practical submission requirements (existing users, SPDX id, endorsements)? | **Three of them, no.** `review-responses-meta.md` Q32b — stated as not met rather than argued around |
| Is the name misleading? | `review-responses-meta.md` Q14 and Q32c — no existing licence's name or identifier is used, and §16.4 applies the same rule to this one |
| Why is it 16 sections and 82 clauses? | `review-responses-meta.md` Q17 — an accepted cost, argued against the opposite failure |
| If a typo is found after approval, will you fix the text? | `review-responses-meta.md` Q38 — not in a frozen version; errata and the next version. Stricter than OSI's past practice after approval (`review-readings-7.md` §1.492), which has no written policy |
| Is your own SPDX XML a "modified form" under §16.4? | **Open, and we raised it against ourselves.** `errata.md` E8; `against.md` #56. The registration path requires a re-encoded rendering carrying the identifier, and the 1.0 text does not say whether that counts. **ACD-1.1 and later say it does not**: a re-encoding with the words unchanged, identified as one, is not a modified text (§16.4) |
| Does anything in it impose an obligation on *anyone*? | **On a recipient of the Work, no.** On a person redistributing the licence *text*, §16.4 and §16.5 do — and in 1.0 §10.4's second sentence omits the qualifier its six neighbours carry (ACD-1.1 and later add *"in respect of the Work"*). `errata.md` E9; `against.md` #57 |
## Machine learning, TDM, patents, data

| Question | Where |
|---|---|
| Is §6 a policy position about AI training? | **No** — it is a statement about the Dedicator's own rights. `submission-reference.md` §1c |
| Does it purport to defeat someone else's TDM reservation? | No. §6.2 is limited to the Dedicator's rights; §6.3 handles others' within §2.7. `review-responses-clauses.md` §6 |
| Has the question §6.2 turns on actually been litigated? | Yes — HansOLG 5 U 104/24 (10 Dec 2025), on attribution of an agency's reservation and on machine-readable form; **not final, and read from the court's press release**. `jurisdictions-sources.md` §9a (9) / `review-responses-clauses.md` §6 |
| Does it license trade secrets? | **No** — §1.5 does not name them, and whether "any right of similar effect" reaches them is not settled by the text. OpenMDW does name them. Publishing the weights ends the secrecy either way. `against.md` #31 / `faq.md` A31 |
| The Work contains personal data — does this make training on it lawful? | **No, and the text says so.** §11.4: permissions required by data-protection, privacy and publicity law "are not the Dedicator's to give" — said in 1.0 to 1.3 of every person, which overstates it where the person is the Dedicator; the 1.4 draft limits it to others and leaves the Dedicator's own rights to §5.2(d) (`errata.md` E43). Consent under data-protection law can be withdrawn, so the answer to this row does not change. `faq.md` A28 splits the two questions and says which one this licence answers |
| Can the Dedicator also distribute the same Work under the GPL or a commercial licence? | **Yes, but those terms do not narrow this Dedication.** §4.5 lets anyone, the Dedicator included, distribute on any terms; §2.2 and §5.2(b) stop the Dedicator's own terms from binding the Work, so they bind only material the Dedicator has not dedicated (§1.3). The answer is not in §4.5 itself. `faq.md` A30 / `against.md` #279 |
| What about sui generis database rights? | §7, in the Database Directive's own vocabulary. `clause-reference.md` §7 rows |
| Does it reach models, weights and outputs? | Yes — §8.4 for patents, §6.4 for encumbrance. `comparison.md` §1.5 |
| Does it carve out distillation? | **No**, unlike ModelGo. `comparison.md` §1.5 — the one axis where the three are in real tension |
## Jurisdictions and effect

| Question | Where |
|---|---|
| What happens where abandonment is ineffective? | `jurisdictions.md` — questions, not conclusions, by jurisdiction |
| **Has a lawyer looked at it, and what would you ask one?** | **No legal review yet.** `QUESTIONS-FOR-COUNSEL.md` — ten questions on which a lawyer's reading would most change the text, ranked by consequence, each answerable on its own |
| Germany specifically? | `jurisdictions.md` §3 — including that §15.4's reformation may not be available there, and why the outcome holds anyway |
| Moral rights in France? | `jurisdictions.md` §4; §12.1/§12.2 are a two-step, not a single waiver |
| Does it warrant that it works? | **No** — §13.2 says so expressly. `against.md` #26 |
| What if the Dedicator dies, or the rights are sold? | §2.8 and §12.4 bind successors. `faq.md` A27 |
| Consumer-protection law? | `faq.md` A24 — some of §13/§14 may not survive contact with it, and §14.2 anticipates that |
| Does this licence make anyone else give up a claim? | **No, and §11.4 says so in terms.** It reaches the Dedicator's Covered Rights, the §8 patent claims and §12 moral rights, and it "reaches nothing else", and grants no permission under any right held by another person (1.0's "reaches nothing else" is unqualified while §16 reaches the licence text itself —— errata E44; the 1.4 draft adds *"in respect of the Work"*). `review-responses-clauses.md` §11 — with the honest carve-out that §13/§14 *are* a contractual disclaimer, of the ordinary kind |
## Using it

| Question | Where |
|---|---|
| How do I apply it? | §16.1 — but see errata E1 for the SPDX line |
| How do I write it in an SBOM while unregistered? | `faq.md` A10, A16 — `LicenseRef-ACD-1.0` |
| Can I relicense derivatives under anything? | Yes. `faq.md` A23 — and what that does *not* change upstream |
| Multiple rightsholders? | `faq.md` A26 — each applies for what they hold; §2.7 keeps it honest |
| Research and teaching? | `faq.md` A25 — nothing required, but licence terms are not citation norms |
| Images, audio, embedded metadata? | `faq.md` A22 — all in scope; fonts loaded from elsewhere are not |
## Process

| Question | Where |
|---|---|
| Is any of this out of date? | **`AS-OF.md`** — every claim about the outside world (submission status, SPDX, adoption, other instruments) with the date it was last verified and how to re-check it. **If a date is old, treat the claim as unverified** |
| What has actually been submitted, and where? | `REVIEWERS.md` — **the licence**: discussion only; no version has been submitted to license-review (the version prepared for submission is ACD-1.4), nothing to SPDX. **The steward** is a different question — see the next row |
| Does a small unknown submitter get ignored on license-review? | **No, measured.** All 12 small solo submissions in the 2023–2026 archives drew replies — median 4 responders, median 27.7 h to the first. `AS-OF.md`; table in `PEER-REVIEW-WATCH.md`. **Read with the caveat that our own post is on the other list** |
| Has anyone on the OSI lists replied to you? | **Two answers, and conflating them flatters us.** To *ACD-1.0*: nobody, since 2026-08-26 (`AS-OF.md`). To *the steward*, on `license-review`, in other people's threads: three people between 2026-09-03 and 09-05, including both stewards of the instruments this dossier watches. Full texts in `rounds/`; what that is and is not evidence of is in `AS-OF.md` |
| Why does a message of yours only exist inside someone else's quotation? | `against.md` #91 — the 2026-09-05 message is not in the archive on its own. Either it went to an individual instead of the list, or the archive dropped it; from the archive the two cannot be told apart |
| **Who decides what the text says, and when to submit?** | Since 2026-10-24, the AI working in this repository, under the owner's delegation — each decision recorded with its reasons and its converse. **What goes to a list is written and sent by the owner** (B14). `against.md` #278 |
| Why discussion first? | OSI's guidance, not our foresight. `discussion-log.md` §3.5 — including that we described this wrongly once |
| What happens when feedback arrives? | `REVISION-PROTOCOL.md` — verbatim archive, then decomposition; **1.0 is never mutated** |
| **What is actually blocking approval, and who can move each one?** | **`ACD-OSI-BOTTLENECKS.md`** — the single canonical register: 14 items, each with the analysis (why it is an approval problem / fact vs inference vs prediction / minimal resolution / what is lost / what survives / whether external confirmation is needed). **The summary line is derived from the table by Check 460 (m), so it cannot drift below the truth** |
| **Are you revising the text that is under discussion?** | **No. ACD-1.0 is frozen and pinned by SHA-256; a CI check fails the build if it moves.** A successor exists as a separate file — `ACD-1.1.txt`, frozen 2026-09-17, whose first line says **FROZEN TEXT. NOT SUBMITTED FOR APPROVAL. NOT APPLIED TO THIS REPOSITORY.** — a second successor, `ACD-1.2.txt`, was frozen the same way on 2026-10-17, a third, `ACD-1.3.txt`, on 2026-10-25, and a fourth, `ACD-1.4.txt`, on 2026-11-23 — **this repository has applied ACD-1.4 since that date** (root `LICENSE`), and ACD-1.4 is the version prepared for submission; ACD-1.0 stays frozen and published as the text posted for discussion. Every word changed from 1.0 is in `REDLINE-1.0-TO-1.4.txt`. **Clause numbers differ from 1.0 in §1 (reordered definitions) and in §15–§16**, so cite 1.0 from the 1.0 text (1.1's own header says only "after Section 15" — `ACD-1.1-SELF-AUDIT.md` §3n). What changed, and what each change cost, is in `ACD-1.1-CHANGELIST.md` and the change record of each later version; the clause-by-clause mapping is in `ACD-1.1-CHANGELIST.md` §0.5 |
| **Are you posting to the lists right now?** | **Posting resumed on 2026-09-17**, when the owner sent a short ACD-1.1 discussion request to `license-discuss` in his own words; **it was rejected by moderation and did not reach the list** (`against.md` #215, from a verbatim transcript the steward provided on 2026-09-23; the 2026-09-21 state, "not yet confirmed", is #192). **At least three of our posts have been rejected this way**, so "no reply" and "not delivered" are different facts here. **It was paused from 2026-09-09 to 2026-09-17**, after the OSI Moderators announced that posts an AI wrote most of will be rejected (`against.md` #119 / register B14; the verbatim notices are in `rounds/`). The single source is `FROZEN.md`'s `POSTING-STATUS` marker; **Check 467 requires the status face to agree with it in both directions, and Check 467c forbids a present-tense "paused" anywhere in this directory while it reads `active`** |
| **Is the gap claim measured, or asserted?** | **Measured, and reproducible in one command**: `python3 .github/scripts/measure_gap_claim.py` searches every OSI-approved text on the SPDX List. **The script prints its own limit** — absence of the words is not absence of effect. Results and date: `AS-OF.md` |
| **What would show that your reading is wrong?** | **`AS-OF.md`** — a table of six readings (silence, B14, the gap, dedication-plus-licence, length, "B1 is a product of submitting") with **the observation that would falsify each**. Written before any reply arrived, so it cannot be fitted to one afterwards |
| What would make you withdraw? | `submission.md` §E.2; `against.md` closing section |
| How long do you expect this to take? | We do not set a figure. `submission-reference.md` §4a — the two comparable submissions point opposite ways |
| Why is copyright, patents, trademarks and moral rights all in one document? | **`against.md` #102** — Rob Landley (author of 0BSD) holds they belong in separate instruments. §1.5 does separate them: Covered Rights excludes patents (§8), trademarks (§11) and moral rights (§12) by name. The live question is whether separate must mean a separate **document** — Apache-2.0 says no |
| Why is another public-domain-equivalent needed when 0BSD and the Unlicense exist? | **The most concrete answer is `review-precedents.md` §1.57.** The 2020 veto against the Unlicense failed because a lawyer argued that the enumerated permissions operate even if the dedication fails — **an argument the Unlicense's text does not make. §4.4 states it.** The rest of the answer (TDM, patents on models and outputs, machine-generated material) is `submission.md` §B.0 |
| Has anything in this category actually been reviewed? | **Yes, once, and it was withdrawn.** PBZC v2.0 (2024-12 → 2025-01, 17 messages). All eight recorded objections worked through in `review-precedents.md` §1.46 — five do not apply by construction, **two endorse the §3/§4 structure**, one is live (`against.md` #100) |
| I still think you need a lawyer for a waiver like this. | **So does McCoy Smith, and we have no rebuttal** (`review-precedents.md` §1.51 — *"trying to do this on your own isn't likely to result in something functional"*, said of exactly this category). **The practical answer is §1.52**: the reviewers on this list are volunteer attorneys working pro bono, so **submitting is how a solo author gets legal scrutiny**. What that supplies is critique, not drafting, and only after submission |
| How long does examination take, and what happens then? | **About two months, then you are asked to choose.** Josh Berkus to another submitter: *"approaching 2 months… our usual interval for examination… Do you plan to revise the license submission, or keep it as it is?"* Our answer to that question is fixed in advance (`REVISION-PROTOCOL.md` §1–§2) |
| Does OSI require a lawyer to have reviewed the licence? | **No — recommended only**, per the chair of the Licensing Committee on the record (2024-12-18), with the contrary claim retracted the same day. `AS-OF.md`. **Recommended still means weighed** |
| Does §12's two-tier structure discriminate by jurisdiction (OSD 5)? | `against.md` #100 — the objection was raised against another instrument and is cheap to raise again. PBZC varied the **outcome**; ACD-1.0 varies only the **mechanism**, and §4.4 / §10.1 / §10.4 keep the outcome identical everywhere |
| Does it hit any of the OSI's published reasons for rejection? | **`submission-reference.md` §3c** — the five patterns, item by item, read at source 2026-09-07. Four are clean by construction; the patent one is the opposite of a failure (the OSI treats patent *silence* as the risk, and §8 grants expressly). "Conditional licensing" is named as a nearby-sounding risk and answered from §4.4 and §10.4 |
| How does this stand in relation to OSAID? | **Read at source 2026-09-06, and the answer is adverse.** OSAID v1.0 conditions all three required components on OSI approval in terms, so an AI system cannot be OSAID-conformant while its data information, code or parameters are under ACD-1.0 until ACD-1.0 is approved — and those three are what §6, §7 and §9 were written for. `review-responses-meta.md` Q32d; `against.md` #62 |