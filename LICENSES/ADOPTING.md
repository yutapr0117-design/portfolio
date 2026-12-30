---
file: LICENSES/ADOPTING.md
audience: anyone thinking of applying ACD to their own work
last-updated: 2026-12-31
canonical-ref: LICENSE (names the version this repository applies) / LICENSES/FAQ.md (the adopter's questions in full) / LICENSES/ACD-1.0.comparison.md (the alternatives) / LICENSES/ACD-1.0.against.md (the adverse record)
---

# Before you apply ACD to your own work

**Read this first. It is short, and you should treat the decision as final.** ACD is written so that anyone
can apply it, without permission from or notice to the authors of this Dedication, to material in which they hold or may hold rights of their own (§16.3). If a release contains other people’s work, identify those parts and their terms before writing a package-wide notice. For most projects an approved licence is the better
choice. Section numbers below are the same in every version from ACD-1.0 to ACD-1.4 unless the page says otherwise.

## What you cannot get back

- **The text gives you no way to take it back.** Nothing in it lets you end the surrender in §3 or
  the licence in §4.1, and what you have given stays given (§2.2). The law may still leave an author a way
  out, and no wording removes it. Do not plan on one: each has its own conditions. In the United States, 17 U.S.C.
  §203 may let you end the licence in a five-year window that opens thirty-five years after the grant,
  unless the work was made for hire ([`ACD-1.0.jurisdictions.md`](ACD-1.0.jurisdictions.md) §5a). In
  Germany, an author whose convictions have changed may recall a right of use, and cannot waive that in
  advance; the recall takes effect once the author has covered the holder's expenses or given security
  for them, or once the holder lets three months pass without stating them (UrhG §42). A German author
  may also revoke a grant for types of use that were unknown when it was made (UrhG §31a); training a
  model is a known one. Neither section says whether it reaches a free licence offered to everyone. In
  France, the author of software cannot use the right to withdraw a work, unless a term more favourable
  to the author says so (CPI L121-7); for other works that right may apply. These rules concern any
  licence an author grants, so an approved one such as MIT meets them too. The copies we read are listed
  under [FAQ A9](FAQ.md); other countries' rules on unknown types of use are in
  [`ACD-1.6.known-limits.md`](ACD-1.6.known-limits.md) §3 item 5.
  If the law treats the act as a gift, Germany lets a donor revoke it against a recipient guilty of
  gross ingratitude, a right that cannot be waived in advance. France distinguishes failure of a gift's
  conditions, ingratitude and the birth of children, subject to further requirements (Civil Code
  articles 953–960). Notarisation is the rule in article 931, but indirect gifts can fall outside that
  formality (a 2007 Cour de cassation decision that another AI read through a search index; we have
  not read it); whether ACD is such a gift is unverified (§4 of the same file). Japan
  lets a gift not made in writing be cancelled except for what has already been delivered; we read the
  published text as a writing ([`QUESTIONS-FOR-COUNSEL.md`](QUESTIONS-FOR-COUNSEL.md) question 9). Whether
  a public ACD notice is that writing, and which rights have been granted through completed
  performance (in particular a licence of patent claims acquired later, §8.1), remain unsettled;
  receipt of a copy alone does not answer those questions. A gift
  revoked in any of these ways is revoked against that recipient only. No lawyer has checked how any
  rule in this item applies here.
- **You give up credit.** Nobody has to keep your name or any notice (§10.2). If they keep a notice that came with the work, ACD-1.4 §11.3 says that doing so does not represent that you endorsed their version. You may ask for credit, but a request creates no obligation (Section 10.3, in every version from ACD-1.0 to ACD-1.4); §11.3 leaves outside the Dedication’s reach a false claim that you made or endorsed something, and, read with Sections 9.4 and 12.5 of ACD-1.4, can be read to leave outside it also a false claim by somebody else to have made your work. **If you apply ACD-1.6, you give up more.** Its Section 6.3 keeps back only a false statement that *you* authored, endorsed, approved, sponsored or are associated with a work. Your moral-rights waiver and consent (its Section 2.6), and your promise not to assert those rights (its Section 2.5(c)), then also cover a person who says that *they* made your work, so far as your law lets you give that up, and the text does not let you take it back. If you want to be able to object to that, do not apply ACD-1.6: the zlib licence forbids such a claim, and MIT requires your notice to stay. The answer with its other side is in [`FAQ-2.md`](FAQ-2.md) A25.
- **You may also give up claims for uses that happened before you applied it.** §3.2 makes the surrender in §3.1, and any waiver under §3.3, for the full term, and has it include
  *"any right to compensation, remuneration, levy, or royalty arising from any use of the Work"*, and nothing in it
  limits that to uses after you apply ACD (errata [E96](ACD-1.0.errata-2.md); the third sentence of Section 2.1 of ACD-1.5 has the same reach). Whether a claim that has already arisen
  can be given up this way is for the law where you would bring it; no lawyer has checked it. If you have a claim
  against someone who used the work before, take advice before you apply the text. If you apply ACD-1.6, the question is settled in the
  text: its Section 2.1 says that the surrender and the waiver include a right to compensation whether it arose before or after the Dedication was applied (trial T174, decided 2026-12-04). A claim you want to keep should be brought or settled first, or the material it concerns left out of what you apply.
- **You give up more patent rights than most licences ask.** Section 8.1 reaches infringement caused by subject matter in the Work as you made it available; Section 8.4 separately reaches Computational Use and resulting data — check which claims and acts each covers. The patent licence has no condition
  and you cannot terminate it under the Dedication (§8.2), and it reaches models and outputs that result from Computational Use of the
  work where the infringing feature results, in whole or in part, from the content of the work (§8.4). In ACD-1.4, the amount used has no minimum threshold. For example, if one diagram teaches the feature, check the claim even if that diagram was a small fraction of the training set. If you hold a patent on a method your work explains, read
  [FAQ A32](FAQ-2.md) before you apply it. Under ACD's wording, a claim you own is granted even if you have already
  licensed it exclusively to someone else: §8.5's permission-to-license test applies only to
  claims you control. If you previously granted
  exclusivity, check the acts, territory and term it covers and any right you kept to license
  others. ACD's wording alone cannot establish what rights a recipient can enforce against
  the earlier licensee or whether a further grant breaches your agreement. See [E91](ACD-1.0.errata-2.md).
- **If you act for a university or a public laboratory, the grant is the institution's, not one team's.** In ACD-1.4 the licences of Sections 8.1 and 8.4 are under every claim the applying entity owns, whichever department made the invention, within what those Sections reach. If you can give only the author's own inventions, use ECL-2.0, an approved licence with that limit. Check your funding agreements and, for a US federal agency, 35 U.S.C. 209(f) before you apply ACD; the reasons are in [`ACD-1.0.review-responses-clauses.md`](ACD-1.0.review-responses-clauses.md) §8, the question on universities.
- **You give up some claims that are not about copyright.** In 1.2 to 1.4, §5.1 also promises not to
  assert claims that treat a permitted use as wrongful, with listed exceptions. In ACD-1.4 the exceptions cover patent infringement, trademark or name rights, false representations, and an agreed payment for providing a copy or a service other than permission to use the work. Read literally that reaches
  a claim against someone who attacks you with a tool you released
  ([`ACD-1.1-SELF-AUDIT.md`](ACD-1.1-SELF-AUDIT.md) §3zf, in Japanese). Many laws do not let a promise
  made in advance cover deliberate harm; no lawyer has checked how far this one goes. ACD-1.5, which this repository applied from 2026-12-04 to 2026-12-25, limits that promise to claims that treat the use as wrongful by reason of its being such a use or of what the Work contains (Section 2.5(d)); a reader at the gate of 2026-12-04 read that to leave outside it a claim against someone who attacks you with a tool you released, and no lawyer has checked that either (ACD-1.6, applied here since 2026-12-25, rewrote the clauses named in this sentence; `CHANGES-ACD-1.6-FROM-1.5.txt`, kept word for word in [`ACD-1.6-CHANGELIST-APPENDIX.md`](ACD-1.6-CHANGELIST-APPENDIX.md), lists what changed in effect). ACD-1.4, the version to be submitted, has no such limit. ACD-1.5 also narrows the exception for names: its Section 5.4(a) keeps rights in a name outside the promise only where they are not rights of privacy, publicity, or personality, so a reader at that gate read it to leave an individual unable to rely on a personality-based right in their name against commercial use of the work under that name; whether a use of the name is a use of the work is not settled by the words. A use that falsely claims you wrote or endorsed something stays outside the promise (Section 6.3). Under ACD-1.5 that promise also reaches a claim you do not hold but "control" (Section 2.5(d)), and ACD-1.5 defines control only for patent claims (its Section 1.7) — if you apply ACD-1.5 to material about your child, or as a company with affiliates, a reader may say you promised not to assert a claim of your child or of an affiliate, while Section 6.1 says the Dedication affects no right held by another person; the two pull apart ([`ACD-1.1-SELF-AUDIT.md`](ACD-1.1-SELF-AUDIT.md) §3zi, in Japanese). If you apply ACD-1.6, the words no longer pull apart: its Section 1.7 says you control a claim other than a patent claim only if you could make that promise about it without breaching an obligation to, or making a payment to, another person, and its Section 6.1 names Section 2.5(d) among the exceptions to affecting no right held by another person (agenda 86 and 102). In our reading, a guardian who could not give up a child's claim without breaching a duty to the child does not control it, so the child's own claim stays outside the promise; an affiliate's claim is inside only where you could make the promise about it in that way, so one you control only through shares may stay outside, and that affiliate could still bring it. That keeps to the "licensable" line of Apache-2.0 and MPL-2.0, on purpose. Which side a given guardian or parent company falls on is for the law that applies, and no lawyer has checked these readings ([`ACD-1.6.known-limits.md`](ACD-1.6.known-limits.md) item 1; ledger row LH-1).
- **You cannot answer a patent suit by ending the suer's rights.** Retaliation clauses are absent,
  and a competitor can take the work and still sue you: under §8.2, a recipient’s participation in patent litigation leaves its existing §8.1 and §8.4 permissions in place. For any disputed implementation, check that the claim and act were covered in the first place (`ACD-1.0.against.md` #174).
- **Leave out what you have already licensed exclusively or entrusted to a collecting society.** A dedication cannot give what you no longer hold: where you have assigned a right, granted an exclusive licence, or entrusted a right to a collecting society, ACD reaches nothing in that scope, and recipients cannot see that it does not. Patents differ on one point: a claim you still own is granted by ACD-1.4 even if you have licensed it exclusively to someone else (see the patent item above). No version warrants that you hold any right (ACD-1.4 Section 13.1 and ACD-1.5 Section 8.1 disclaim title), so the gap falls on them. Leave such material out of what you apply, or mark it with a notice that names the other terms it is under (ACD-1.4 Section 16.2; ACD-1.5 Section 10.2); a bare copyright line or "All rights reserved" may not be enough to keep it out. Some laws let a collecting society's members still permit non-commercial uses; ACD also permits commercial ones, so that route does not cover it. If you apply ACD-1.6 while an earlier mandate to a collecting society continues, it does not make you withdraw it while it stays *"on the terms then agreed or as later changed without the Dedicator's agreement"* (its Section 2.5(a)); the society may then still collect royalties or levies from recipients for the same work, so leaving that work out is still the safer course. If you agree to a change in that mandate, you may lose this exception and be in breach of Section 2.5. Silence may count as agreement: GEMA's 2026 model contract deems consent given to a change that needs it, such as one to the scope of the rights it manages, unless you object in writing within three months of notice (§ 27(3) and (4)); whether that is "agreement" in Section 2.5(a) is open. ACD-1.6 also has you waive any right to collect royalties directly from recipients, and promise to identify, when you apply it to or include the material, the society, the material, and the rights so entrusted, so that a person or a program can tell (its Section 2.5(a)).
- **If you hold patents and may later sell them, know where an unregistered licence loses.** In several countries a non-exclusive patent licence binds a later buyer or exclusive licensee of the patent only once it is registered: Korea (Patent Act Article 118(1)), Brazil (Industrial Property Law Article 62) and Australia (Patents Act 1990 section 189). India requires a patent licence to be in writing and duly executed, and as a rule does not admit an unregistered document as evidence of title to an interest in the patent (Patents Act 1970 sections 68 and 69(5)). In the United Kingdom an unregistered licence can still bind a later buyer who knew of it (Patents Act 1977 section 33: a later buyer takes free only if, when it bought, the earlier licence *"was not registered"* and the buyer *"did not know of the earlier transaction, instrument or event"*; whether a published notice shows that it knew is a question of fact, and an application to register counts as registration under subsection (4)). France is close to the United Kingdom: an act that changes rights in a patent must be entered in the register to be set up against third parties, but it can be set up without that against a buyer who knew of it when it bought (Intellectual Property Code Article L613-9; we hold only part of the article word for word). Japan and Germany go the other way: under Japan's Patent Act Article 99 and Germany's Patent Act section 15(3) an earlier non-exclusive licence binds later acquirers without registration. Nobody registers a dedication, so where registration is required the patent licence you gave may not survive your sale of the patent. ACD-1.5 Section 7.2 binds a later transferee only *"to the fullest extent the law permits"*, which does not reach past a registration rule. If you expect to sell, either keep the patent or tell the buyer in writing that it is subject to the dedication. If you apply ACD-1.6, that is no longer only advice: you promise to transfer, exclusively license, or give as security a patent claim that your promise in its Section 2.5(b) reaches only subject to the Dedication, your liability for breaking that promise is not limited (its Sections 7.5 and 8.2(c)). Its own list of changes (item 1.6-19 in [`CHANGES-ACD-1.6-ITEMS-1.6.txt`](CHANGES-ACD-1.6-ITEMS-1.6.txt)) says that no approved licence it compared has such a promise; it does not say which licences it compared, and we have not counted all approved licences for one. You also promise to sign, on request and at the requester's expense, any document that a public register requires to record a recipient's licence, without having to make public an identity you have not already made public (its Section 7.6); a recipient can then register where registration is required, but a licence that nobody registers is as weak there as above. No lawyer has checked these readings; the copies of the statutes are in `rounds/` and named in rows LH-8 (left to each country's registration and succession law, in [`ACD-1.6-LEGAL-HOLES-REMAINING.md`](ACD-1.6-LEGAL-HOLES-REMAINING.md)) and LH-69 (closed by its Section 7.6, in [`ACD-1.6-LEGAL-HOLES-CLOSED-2.md`](ACD-1.6-LEGAL-HOLES-CLOSED-2.md)) of the ledger [`ACD-1.6-LEGAL-HOLES.md`](ACD-1.6-LEGAL-HOLES.md) (in Japanese).
- **If you apply ACD-1.6, six things change how your notices work, and two change what you give.** (1) A notice that *adds* terms (for example the SPDX expression `ACD-1.6 AND MIT`) dedicates the file in full, and the added terms have no effect; to keep a file out, write that it is under other terms *instead of* the Dedication, and name them. A line that only says "not under ACD-1.6" may not keep the file out, and "All rights reserved" alone does not (its Section 10.2; [`ACD-1.6.known-limits.md`](ACD-1.6.known-limits.md), Section 2, item 14). The surest way is to say in the notice itself which files it covers. An `OR` expression keeps the file in. (2) If you are an exclusive licensee of a patent you can enforce, you promise not to assert that claim against users either (its Section 2.5(b)); the only thing outside that promise is helping the patent's owner as a contract you made before applying the Dedication requires, read as that contract stood when you applied the Dedication; a later change to the contract that asks for more help is not outside it. Read your licence before you apply. (3) Keeping another person's notice in place does not, by itself, dedicate your own changes or additions; if you want them dedicated, put your own notice on them in a way a reader would understand as applying it, and if you do not, mark them. (4) If you accept contributions: a contributor's statement, made when the material is submitted, in it or in a record published with it, that narrows the Dedication in any way (for example "ACD-1.6, non-commercial only") withholds all of the Dedication for the person it is made for, so that person dedicates nothing of that contribution (its Sections 10.2 and 10.4); it does not affect anyone else on whose authority the contribution was submitted (such as a co-author or an employer) who withheld nothing, and that person's dedication of it stands; so check such statements before you merge; and material counts as a contribution only where the notice is shown to the person submitting it, so if an automated agent submits for someone, the notice has to reach that person, not only the agent (for example in the instructions or configuration the person gives the agent). A contributor's mark that something is not a contribution counts only if it is in the material or in a record published with it, and keeps it out only as to that contributor and anyone on whose authority it was marked (its Section 1.11); a co-author's part stays in. If you include with the Work material that is kept out (by a contributor's statement, by such a mark, or because it was submitted but is not a contribution), you promise to identify it, and where it is kept out only as to some persons, which persons, and whether any of them is not identified, in a form that accompanies the Work; you may name them by the name, pseudonym, or other identifier they submitted under, and need not make public an identity they have not made public (its Section 10.4). (5) If you co-own a right and surrender would pass your share to another holder, your share is surrendered only once every other holder of that right has applied the Dedication to its share or is bound by it; until then the licence and the covenants, but not the surrender, stand for your share (its Sections 2.1, 2.2 and 2.5). (6) If the Work sits inside your own product or database, you promise not to assert any right you hold in that product or database (your database right, or a copyright in its selection or arrangement, for example) against taking out or re-using what is the Work, and you give up any power under a law against circumvention to forbid getting round your own measures in order to do, as to what is the Work, what the Dedication permits; and you promise to transfer, exclusively license, or give as security such a right, as far as these promises limit it, only subject to the Dedication (its Sections 5.6 and 7.5). Otherwise your rights in the product stay yours. (7) The limit of liability has fixed exceptions. Its Section 8.2(a) leaves outside the limit your *"liability for death or personal injury resulting from negligence, or for fraud, wilful misconduct, or gross negligence"*, whether or not the law would let you exclude it; ACD-1.4 Section 14.1 excepted those heads only where the law does not permit exclusion. (8) The patent licence reaches further than the Work alone. Its Section 2.3(a) reaches a claim infringed by subject matter in the Work *"alone or combined with material with which it is designed, documented, or reasonably expected to be used"*; "patent" includes *"a utility model and a registered design"* (its Section 1.12); and a claim *"later granted on an application that the Dedicator owned or controlled"* counts (its Section 1.7). If you hold patents, read those three places against your portfolio before you apply; a later buyer of those patents is bound as its Section 7.2(b) states. One of the two readers at the gate of 2026-12-25 rated (7) and (8) as high differences from ACD-1.4; the other rated (7) as medium and did not list (8). ACD-1.6 is fixed; no lawyer has checked these readings.
- **Check the promises you make as a dedicator.** ACD-1.4 Section 14.2 leaves your liability outside Section 14's limit if you assert a claim or exercise a right in breach of a covenant in Sections 2.5, 5, 8.6 or 12.2. This matters, for example, if you later assert a patent claim covered by Section 8.6. If you apply ACD-1.6, the same carve-out is its Section 8.2(c), and it also covers breaking your promise in Section 3.1 to make no opt-out reservation that identifies the Work and your promise in Section 7.5 on transfers; Section 8.2 also does not limit an order to do what you promised, such as signing a register's document under Section 7.6.
- **If you apply it as a business, do not count on the limit of liability against consumers.** ACD-1.4 Section 14 and ACD-1.5 Section 8.2 limit your liability as far as the law permits, and are written so that what cannot be excluded leaves the rest standing. Some laws do not trim an invalid limitation; they drop it. If the Dedication is read as standard terms in Germany, the statutory rule replaces an invalid term (BGB section 306(2)). Where Japan's Consumer Contract Act applies, a clause that partly excludes liability is void if it does not make clear that it covers only negligence short of gross negligence (Article 8(3)); that Act does not reach a person who applies the Dedication outside any business. Whether either rule reaches a public dedication is not settled, and no lawyer has checked ([`QUESTIONS-FOR-COUNSEL.md`](QUESTIONS-FOR-COUNSEL.md), question 9). The recipient's permissions do not depend on the limit, so what is at stake is your exposure, not theirs.
- **If you serve copies from your own server, read Section 5.2 first.** In 1.0 to 1.3 you covenant not to
  *apply* any technological measure that restricts access to the work. Read on its words, that reaches a
  rate limit, a proof-of-work check or a crawler block on your own download server (errata
  [E82](ACD-1.0.errata-2.md)). ACD-1.4, fixed on 2026-11-23, drops *apply* from §5.2(a), while retaining
  the covenant not to assert rights in measures that restrict access to or use of the work, or invoke
  against a recipient a law concerning their circumvention. The final paragraph of §5.2 limits the
  reach of Section 5 for other material and services that provide no copy, as described below.
  To the fullest extent the law permits, the paragraph after (d) also authorises circumvention of a
  measure applied at any time by you or on your behalf to a copy of the work, restricting access to or
  use of that copy, where the circumvention is effected in a use the Dedication permits or purports to
  permit, and waives any power under a law concerning that circumvention to forbid it. Server
  involvement alone does not decide whether this authorisation applies: a restriction only on access
  to a server need not be a measure applied to a copy, while DRM on a distributed copy may contact a
  server before allowing it to run. The copy, use and final-paragraph limits still have to be met
  ([`QUESTIONS-FOR-COUNSEL.md`](QUESTIONS-FOR-COUNSEL.md) question 5). If you apply 1.0 to 1.3, the safer course is still to let a host you do
  not operate serve the copies (`ACD-1.0.against.md` #171 reads a host's own measures as outside the covenant). In
  every version the covenant reaches *"any law concerning the circumvention of such measures"*;
  whether that includes the law against unauthorised access to a computer, if someone gets round
  your server's defences, is open and is one of our questions for a lawyer
  ([`QUESTIONS-FOR-COUNSEL.md`](QUESTIONS-FOR-COUNSEL.md)).
  **Set such a limit in the server, not in your terms.** The change in ACD-1.4 is to paragraph (a) only. A line in
  your terms of service such as "no more than 100 requests an hour" or "no bulk downloads" falls under §5.2(b)
  instead: where the server hands out copies of the work, it can be read as an obligation in respect of the work
  that the Dedication does not impose. ACD-1.4 excepts there only your trademarks or name and an agreed payment,
  and the final paragraph of §5.2 leaves alone only a service run *"without providing a copy of the Work"*.
  ACD-1.5 can be read the same way: its Section 5.5(b) leaves out terms *"other than as to a copy of the Work that the service provides"*.
  So under both versions, throttle in the server and leave the line out of the terms. There is another
  reading: a term that protects the server, whatever is on it, is not in respect of the work. The words do not
  settle which is right. If you later apply ACD-1.6, a term limiting only the rate of
  obtaining a copy is outside the promise where a service through which you run the work for others provides
  the copy (ACD-1.6 Section 5.5(b)). Those words do not name a server that only hands out copies, so there
  still leave the line out of the terms. A ban on automated collection, or a duty to
  register, is still inside the promise. This is our reading of the words (2026-12-25); no lawyer has checked it.

  **An app-store submission adds a separate contract question.** Apple’s public Standard EULA puts the end-user licence between the provider and the user and requires a non-transferable licence that bars transfer, redistribution and sublicensing. Google Play allows a developer to include a separate EULA, but its distribution agreement prevails where they conflict. If you apply ACD-1.4 to an app and submit it under those store terms, §5.2(b) may be read to forbid the provider-side restrictions as obligations in respect of the Work; on the other reading the store, not the Dedicator, imposes them. The text does not decide which. Record who imposes each condition and obtain a compatible custom agreement or leave the app out; this comparison is not legal advice (2026-12-30).
- **If you also run the work as a service, your terms cannot restrict a copy of it that reaches your users.**
  In ACD-1.4, §5 leaves alone your rights in other material you make or make available, and the terms or measures
  you apply to it or to the use of a service through which you run the work without handing out a copy. But where such material contains a copy of the work
  or of part of it, §5 reaches your terms to the extent they restrict what may be done with that copy
  (§5.2, final paragraph); we read a service's output as such material. The terms on the use of such a service stay yours (§5.2, final paragraph), and §5.2(b) excepts a payment
  You agreed to make for providing a copy or for a service that is not permission to use the work. *(2026-11-29: matched to the ACD-1.4 text.)* 1.0 to 1.3 have no such carve-out: their §5.2(b) bars any
  obligation in respect of the work imposed by terms of service, without exception for a service.
- **Check your site's terms of service before you apply it.** In every version you promise (§5.2(b) in ACD-1.0 to 1.4; Section 5.1 in ACD-1.5 and ACD-1.6, subject to their Sections 5.4 to 5.6) not to
  impose, by contract or terms of service, any obligation in respect of the work that the Dedication does
  not impose itself. ACD-1.4 excepts your trademarks or name and a payment; 1.0 to 1.3 except nothing; ACD-1.5 (Section 5.4(a)) excepts rights in a trademark or a name only where they are not rights of privacy, publicity, or personality, so for most individuals, whose rights in their own name are of that kind, a clause resting on that name breaks the promise under ACD-1.5. Under
  ACD-1.4 a clause such as "do not imply that we endorse you" is within that exception only if it rests on
  your name or marks, and under 1.0 to 1.3 even that would break the promise; a bare "do not
  misrepresent the work" breaks it in every version (errata
  [E87](ACD-1.0.errata-2.md)). You do not need such a clause: the law against false statements and false
  endorsement still applies, and the Dedication leaves it alone (§5.1, §11.3). If you want to say so, this repository's root [`LICENSE`](../LICENSE) shows a form that imposes nothing: it says that falsely claiming endorsement is not permitted by the dedication "not as a restriction placed on you, but because no licence can make a false statement true". We decided not to change
  the text, because the line it draws is that the law stays and no new contractual obligation is added.
  The same reading reaches a gate you switch on at a host. §5.2(b) names *"access condition, click-through,
  registration requirement"* among the means, so a gated repository or dataset that you set to ask users to log
  in or to agree to conditions before downloading can be read to break the promise; and because §5.2 authorises
  the circumvention of a technological measure *"applied at any time by or on behalf of the Dedicator to a copy of
  the Work"*, a gate you turn on can be read to be one your users may get round — but only to the fullest extent
  the law permits, only in a use the Dedication permits or purports to permit, and only if a login or a
  click-through counts as a technological measure where you are, which no lawyer has checked. Whether a host's own terms,
  which you do not set, count as your imposing them is not settled: the clause says the Dedicator will not
  impose. Read this as our reading of the words (2026-11-30); no lawyer has checked it.

- **Check who set any text-and-data-mining reservation.** Under ACD-1.4 §6.3 you withdraw a reservation made before or after application only to the extent you are able, and disclaim reliance on it in every case. If another rightsholder reserved their own rights, applying ACD gives you no power to withdraw that reservation.

## What nobody can tell you yet

- **Applying ACD does not establish rights in generated material.** Under ACD-1.4 §§9.2–9.3, existing freedom is preserved wherever no right subsists. If a right within ACD's scope does subsist, ACD applies to it. Recipients need not classify each part as machine-generated to use the permissions.
- **No lawyer has read this text**, and no court has tested it. If it matters to you, take advice.
- **It is not OSI-approved** and not on the SPDX License List, so scanners may call it unknown
  ([FAQ A11](FAQ.md)).
- **No independent project is known to use it.** You would not have anyone else's experience to
  rely on.
- **In the United Kingdom there is no procedure for abandoning copyright.** The Copyright,
  Designs and Patents Act 1988 lists the ways copyright passes — assignment, testamentary
  disposition, operation of law (s.90(1)) — and abandonment is not among them, and there is no
  register for recording one as there is in the United States. Whether §3.1 puts the Work in the
  public domain in the UK is not established; what protects a recipient there is the §4.1 licence
  and the covenants in Section 5 of ACD-1.4 (and, for moral rights, Section 12.2), not the surrender alone
  ([`ACD-1.0.jurisdictions.md`](ACD-1.0.jurisdictions.md) §7).

## If you act for a government, a city or another public body

**Check first whether you may give the rights away at all.** Section 16.3 of ACD-1.4 lets anyone apply it
to material in which they hold rights. It does not give a public body power that its own law
withholds. Many public bodies may not part with public property for nothing, and copyright and patents can be
public property. This is about the power to give; the [university item above](#what-you-cannot-get-back) is about whose patents are given.

**What goes wrong if you had no power.** The Dedicator does not warrant that it holds any right or that any Section is
effective (Section 13.2), so the people who relied on the notice carry the loss. Section 2.5 has the Dedicator
promise not to call the Dedication ineffective *"for want of consideration or formality"*. A missing power
is neither, and we do not claim that the promise cures it.

**Three parts of ACD-1.4 can meet different answers.** Section 4.1 is a licence, Section 3.1 surrenders the right
itself, and Sections 8.1 and 8.4 license patents. Section 3.1 goes only *"to the fullest extent permitted by the law of each jurisdiction"*, and
the licence is granted *"whether or not Section 3 is effective"* (Section 4.4). So a law that
allows the licence and forbids the surrender still leaves the recipient the licence.

| Where | What the rule says | What it means for ACD-1.4, as we read it |
|---|---|---|
| Japan, local governments | A notice of 6 February 2026 from the Ministry of Internal Affairs and Communications treats copyright as public property ([第238条第１項第５号](rounds/2026-12-30-public-bodies-giving-away-rights-jp-de-us-ca-fr-snapshot.txt#L23-L23)) and the work itself as outside the property rules ([制限には服しない](rounds/2026-12-30-public-bodies-giving-away-rights-jp-de-us-ca-fr-snapshot.txt#L24-L24)). It concludes that the Local Autonomy Act does not stop a local government from opening its software to other local governments ([地方自治法上の制約はないものである](rounds/2026-12-30-public-bodies-giving-away-rights-jp-de-us-ca-fr-snapshot.txt#L25-L25)). | **The licence looks possible; the surrender and the patents are open.** The notice describes open-sourcing as granting a licence *on certain conditions* ([一定の条件のもとでライセンスを付与し](rounds/2026-12-30-public-bodies-giving-away-rights-jp-de-us-ca-fr-snapshot.txt#L27-L27)). It is technical advice, and speaks of use by other local governments. We found nothing in it on giving up the copyright or licensing patents. Giving property away without fair payment needs an ordinance or a vote of the assembly ([適正な対価なくしてこれを譲渡し](rounds/2026-12-30-public-bodies-giving-away-rights-jp-de-us-ca-fr-snapshot.txt#L31-L31)). |
| Japan, the State | State property may not be transferred or lent without fair payment unless a statute allows it ([適正な対価なくしてこれを譲渡し若しくは貸し付けてはならない](rounds/2026-12-30-public-bodies-giving-away-rights-jp-de-us-ca-fr-snapshot.txt#L34-L34)). Copyright and patents are on the list of State property ([特許権、著作権、商標権](rounds/2026-12-30-public-bodies-giving-away-rights-jp-de-us-ca-fr-snapshot.txt#L36-L36)). | The notice says that its reading is the same for State property ([国有財産に係る取扱いと同様](rounds/2026-12-30-public-bodies-giving-away-rights-jp-de-us-ca-fr-snapshot.txt#L26-L26)). The same two points stay open. |
| Germany, the Federation | Assets may be disposed of only at full value, and the same goes for letting others use them ([nur zu ihrem vollen Wert](rounds/2026-12-30-public-bodies-giving-away-rights-jp-de-us-ca-fr-snapshot.txt#L39-L39); [gelten die Absätze 2 und 3 entsprechend](rounds/2026-12-30-public-bodies-giving-away-rights-jp-de-us-ca-fr-snapshot.txt#L42-L42)). The budget plan can make exceptions, and so can the finance ministry where the value is low or the federal interest is pressing. | The 2026 Budget Act lets federal offices give their software free to *domestic public bodies*, *where that is mutual* ([unentgeltlich an Stellen der öffentlichen Verwaltung im Inland abgegeben wird](rounds/2026-12-30-public-bodies-giving-away-rights-jp-de-us-ca-fr-snapshot.txt#L46-L46), [soweit Gegenseitigkeit besteht](rounds/2026-12-30-public-bodies-giving-away-rights-jp-de-us-ca-fr-snapshot.txt#L47-L47)). ACD gives to everybody and asks nothing back, so that exception alone does not cover it. |
| California | The Legislature may not make or authorise a gift of any public [money or thing of value](rounds/2026-12-30-public-bodies-giving-away-rights-jp-de-us-ca-fr-snapshot.txt#L49-L49). The section has provisos that we have not read. State policy also asks for a copyleft licence on code the State releases as open source ([must attribute Copyleft licenses](rounds/2026-12-30-public-bodies-giving-away-rights-jp-de-us-ca-fr-snapshot.txt#L53-L53)). | ACD is the opposite of copyleft, so it does not meet that policy. MIT and 0BSD do not either. |
| France | Administrations choose from a list of licences set by decree ([fixée par décret](rounds/2026-12-30-public-bodies-giving-away-rights-jp-de-us-ca-fr-snapshot.txt#L56-L56)). A licence outside the list must first be approved ([obtenir l'homologation](rounds/2026-12-30-public-bodies-giving-away-rights-jp-de-us-ca-fr-snapshot.txt#L57-L57)). | **ACD is not on the list.** Apache-2.0, MIT and the two- and three-clause BSD licences are. Approval by OSI would not add ACD to it. An administration may contribute to a project that already carries another licence, under that licence. |

**What we suggest.** If your legal office has not cleared a surrender of copyright and a patent grant to
everybody, use a licence your rules already name, or one that only licenses, such as Apache-2.0 or EUPL-1.2.
ACD-1.4 cannot be applied without its Section 3: a notice applies its terms *"in full"* (Section 16.2).

**The other side.** This makes public bodies a harder audience for ACD than for MIT, and we say so. Part of the difficulty is
not ACD's: the German rule on letting others use an asset is worded widely enough to reach any free licence, and
public bodies do publish open source software. We have not studied the grounds on which
they do. We read these rules in extracts, on 2026-12-30, in five places only, and no lawyer has checked
any of it. ([Extracts and addresses](rounds/2026-12-30-public-bodies-giving-away-rights-jp-de-us-ca-fr-snapshot.txt))

## When something else is better

- **Your work is ordinary software, you hold no patents, no text-and-data-mining opt-out is in play,
  and authorship is not in doubt**: 0BSD or MIT-0. They are shorter and approved, and scanners
  recognise them.
- **You want an express patent grant and can accept a notice condition**: BlueOak-1.0.0,
  UPL-1.0 or BSD-2-Clause-Patent. BlueOak-1.0.0 also makes agreeing to its rules a term of receiving
  the licence. Its patent grant has no causal limit, so for training on your work it can reach
  claims of yours that ACD-1.4 §8.4 does not.
- **You want changes to stay open**: a copyleft licence.

[`ACD-1.0.comparison.md`](ACD-1.0.comparison.md) gives the reasons. ACD earns its place only in the
narrow band where those assumptions fail together.

## How to apply it

1. **Identify the rightsholder and your authority.** Determine which rights you hold or may hold,
   and which your employer holds. If acting for the employer, establish that authority and identify
   whose rights the notice dedicates ([FAQ A20](FAQ.md)). Rights you retain yourself are a separate
   question. Under ACD-1.4 Section 1.4, each dedicator acts separately within the rights they hold or may hold. One person's ineffective application does not invalidate another's. If other people contributed, read [FAQ A13](FAQ.md).
   If a dataset includes another person's voice, likeness or personal data, identify any permissions needed for that material separately. Under ACD-1.4 Section 11.4, applying ACD to rights you own in the dataset does not supply those permissions; ACD-1.5 says the same in Section 6.4.
2. **Choose a version, and copy its text unchanged.** OSI has approved none of these. Approval, if it comes, will attach to one text: the chair of OSI's License Review Committee wrote in 2020, of a one-word variant of MIT, [*"We do not separately approve minor variations of a license, particularly one that hard codes a specific software program into the license."*](rounds/2020-09-license-review-mit-variant-chestek-no-separate-approval-of-variations-observed.txt#L29-L31) A numbered version is not a minor variation, but approvals are recorded version by version. Lawrence Rosen wrote in 2005 of their own earlier versions [*"Those earlier versions are still OSI approved, and software distributed under those licenses is still open source."*](rounds/2005-08-license-discuss-de-recommendation-rosen-earlier-versions-still-approved-observed.txt#L37-L39) In SPDX's list (version 4103e93; all 141 ids it marks OSI-approved are listed one per row in [`ACD-1.0.gap-census.md`](ACD-1.0.gap-census.md), in Japanese) AFL 1.1, 1.2, 2.0 and 2.1 and OSL 1.0, 2.0 and 2.1 each have a row of their own, and OSL 1.1 has none. Nor is OSL 1.1 among the eight licences that OSI's own list page showed and SPDX did not mark approved when we compared the two on 2026-11-04 (the same file names them). So the versions frozen before an approved one would stay unapproved unless each were approved itself (our reading), and an adopter who wants an approved text would need to apply that version; the plan recorded in [`REVISION-PROTOCOL.md`](REVISION-PROTOCOL.md) (in Japanese) is to apply here the version that is submitted (the readings numbered 1.593 to 1.595 in `ACD-1.0.review-readings-13.md`, in Japanese). The versions:
   - **ACD-1.4** ([`ACD-1.4.txt`](ACD-1.4.txt)) — frozen 2026-11-23; fixed before the one-time gate existed; the version to be submitted until a later version is submitted; open errata in [`ACD-1.0.errata.md`](ACD-1.0.errata.md) and [`ACD-1.0.errata-2.md`](ACD-1.0.errata-2.md).
   - **ACD-1.5** ([`ACD-1.5.txt`](ACD-1.5.txt)) — frozen 2026-12-04; applied here from 2026-12-04 to 2026-12-25; it rewrites ACD-1.4 in fewer words (3,479 words and 52 clauses, against 5,879 and 80); the rewrite was made in one day (2026-11-24) by AI models and has been checked for fewer days than ACD-1.4, which was worked on from 2026-10-25 ([`ACD-1.0.against-2.md`](ACD-1.0.against-2.md) #332), and, as with every version, no lawyer has read it; the version to be submitted is planned to be a later version that builds on it (ACD-1.8 since 2026-12-28, agenda 199; before that 1.7 or 1.8, and until 2026-12-21 1.6 or 1.7), and until then ACD-1.4 remains the version to be submitted; at a gate on 2026-12-04 one of two readers found two differences in effect from ACD-1.4 that its list of changes names but whose effect it does not state: patents that a successor or a merged company holds of its own fall outside the licence (Section 1.3; narrower for recipients), and contributors and their employers license patents for the contribution's combination with the project (Sections 2.3(a) and 10.4; heavier for them). ACD-1.5 also binds a later exclusive licensee (Section 7.2(b)). The cases are in errata E98, E99, E102 and E103; errata E98 to E105 record where its list of changes is inaccurate, and ACD-1.5 itself stays as frozen (ACD-1.6 closed E99 and E103 by changing its text).
   - **ACD-1.6** ([`ACD-1.6.txt`](ACD-1.6.txt)) — frozen 2026-12-25; applied to this repository from that day (root [`LICENSE`](../LICENSE)); it started from the text of ACD-1.5 and changed it to close errata of that version, and the open errata of ACD-1.5 that it did not close apply to it; what it leaves open is listed in [`ACD-1.6.known-limits.md`](ACD-1.6.known-limits.md); its Dedication text and its list of changes (`CHANGES-ACD-1.6.txt`, kept word for word in [`ACD-1.6-CHANGELIST-APPENDIX.md`](ACD-1.6-CHANGELIST-APPENDIX.md)) were held unchanged from 2026-12-18 until its one gate was read on 2026-12-25 ([`ACD-1.6-GATE.md`](ACD-1.6-GATE.md), in Japanese); the gate was not passed: one of the two readers rated one difference high and wrote that two items of the list of changes contradict each other on it (the successor rule of Sections 1.3 and 7.2(a): a company that succeeds the Dedicator licenses only what it holds from the Dedicator, not its own patents); the readers rated four more differences high, each of them in the list (the notice a Contribution needs, collective management organisations, the exceptions to the limit of liability, and the reach of the patent licence); the text was frozen as it stood when read, and the differences are recorded in [`ACD-1.6-EFFECT-DIFF.md`](ACD-1.6-EFFECT-DIFF.md) (in Japanese), with the readers' reports unedited in [`GATE-REPORTS-1.6.txt`](GATE-REPORTS-1.6.txt); as with every version, no lawyer has read it; it was frozen as a version to apply, not as the version to be submitted (agenda 136, 2026-12-21).
   - **ACD-1.7** ([`ACD-1.7-DRAFT.txt`](ACD-1.7-DRAFT.txt)) — a draft, begun on 2026-12-25 from the text of ACD-1.6. **Do not apply it.** It has been held unchanged since 2026-12-27 for its one gate reading (2027-01-03 at the earliest; [`ACD-1.7-GATE.md`](ACD-1.7-GATE.md), in Japanese), but it is not frozen, and since 2026-12-28 it is not the version planned for submission. Its own header says that it is not in force, not submitted, and not applied to this repository. It already prints an identifier and a notice ready to copy (its Section 10.1); do not copy them yet. ACD-1.4 (Section 16.4) and the draft (Section 10.5(c)) both keep one version number for one published text, and both leave a draft identified as such out of that rule, so the final ACD-1.7 can differ from the draft you read, under the same identifier. If you have already put `ACD-1.7` on something, keep a copy of the draft as you read it, and add a notice that names a frozen version. Which text the earlier notice applied is not settled by the words; that is our reading, and no lawyer has checked it. The draft's changes are listed in [`CHANGES-ACD-1.7-FROM-1.6.txt`](CHANGES-ACD-1.7-FROM-1.6.txt) (from ACD-1.6) and [`CHANGES-ACD-1.7.txt`](CHANGES-ACD-1.7.txt) (from ACD-1.4), and what it leaves open in [`ACD-1.7.known-limits.md`](ACD-1.7.known-limits.md).
   - **ACD-1.8** — no frozen text. A working draft has been public since 2026-12-28 in `docs/architecture/acd-1.8-trials/`; its first line says NOT IN FORCE. **Do not apply it**: its words are still being changed. ACD-1.8 is the version planned for submission since 2026-12-28 (agenda 199), after OSI's announced update to its Code of Conduct (the pages changed on 2026-12-09 in wording only, with nothing on AI; two readings stand, and the page decides neither whether that was the announced update). ACD-1.9 is kept for the case that 1.8 fails its gate, or that the update, or a reply the steward is waiting for, calls for other words. Before that this list named ACD-1.7 or ACD-1.8 as the version to submit, and until 2026-12-21 ACD-1.6 or ACD-1.7. *(2026-12-29: until this day the list said that ACD-1.8 had no text yet.)*

   What follows from the choice:
   - ACD has no clause that moves your material to a later version; it stays under the version you name.
   - To move it, apply the later version yourself.
   - You may apply a later version in addition to an earlier one.
   - An approval, if one comes, names a version.

   Two questions to choose by:
   - Do you want the text this repository's own files are under (ACD-1.6), or the text closest to what OSI will review (ACD-1.4 today, a later version on the day of submission)?
   - Do you need the version OSI approves? If so, wait for the version that is submitted.

   Record the version in your notice. Section numbers in this guide are ACD-1.4's; [`CLAUSE-MAP-1.4-1.5.tsv`](CLAUSE-MAP-1.4-1.5.tsv) maps them to ACD-1.5, and
   [`CLAUSE-MAP-1.5-1.6.tsv`](CLAUSE-MAP-1.5-1.6.tsv) from there to ACD-1.6, which keeps ACD-1.5's numbers and adds three clauses (1.13, 7.5, 7.6); the notes in both tables are in Japanese. The header above
   the dividing line describes this repository's file and is not part of the Dedication (§1.1), so
   your copy may leave it out. Keeping a local copy gives recipients a stable reference. Under ACD-1.4 Section 16.2, an accompanying identifier or reference by name and version is sufficient even if the full text does not travel with the material.
3. **Add the notice** from §16.1 of that text, with the location of your copy. If you only place the licence
   text in a `LICENSE` file, put the notice, or at least the line `SPDX-License-Identifier: LicenseRef-ACD-1.4`,
   at its head: the text speaks of applying the Dedication by a notice (§16.1). Put the notice where a
   later buyer of the copyright would see it — the head of the `LICENSE` file in the root of the
   repository, not a marker buried in one file of a large codebase. If you dedicate only one file or a
   marked portion, Section 16.2 of ACD-1.4 lets the notice identify that narrower material; keep a root index pointing to
   it so a buyer still sees it. In the United Kingdom a licence
   binds a later owner except a purchaser in good faith for value without notice of it, or a person
   deriving title from such a purchaser (CDPA 1988 s.90(4)), and a buyer who never saw the notice is
   the case the statute leaves to the law; whether a buyer who skipped the ordinary inquiries is fixed
   with constructive notice turns, in the land cases, on gross negligence — a test not verified for
   copyright, which no copyright case we have read decides ([`QUESTIONS-FOR-COUNSEL.md`](QUESTIONS-FOR-COUNSEL.md) question 1(l)).
4. **Mark anything the Dedication does not cover.** If your work includes material under other
   terms, mark it in a form that travels with the work (ACD-1.4 §2.6 binds the Dedicator who includes material excluded at submission or under §1.9 with the Work, or causes it to be included. The undertaking imposes nothing on a recipient. Marking other third-party material is good practice), so that a person or a
   program can tell what is excluded. The text names no standard; forms that say *which* material
   is excluded include a per-file `SPDX-License-Identifier`, REUSE's `.license` files or
   `REUSE.toml`, and the `license` field of a dataset or model card naming the files it covers. A
   single licence expression for a whole package says which licences are mixed in, not where.

**You may sign the notice, and in the United States you may record it (optional).** The Dedication
asks for no signature: an unsigned notice applies it (Section 16.2 of ACD-1.4; Section 10.2 of ACD-1.5). But a signed, dated
writing that identifies the Work can help where the law asks for one signature:

- **United States.** The priority rule in [17 U.S.C. §205(e)](https://www.copyright.gov/title17/92chap2.html)
  covers a non-exclusive licence and a conflicting transfer of copyright ownership. It requires a
  written instrument signed by the owner of the licensed rights or that owner's duly authorised
  agent, and either that the licence was taken before the transfer was executed, or that it was
  taken in good faith before the transfer was recorded and without notice of it. On its words, the second
  route can concern a transfer already executed when the licence was taken. (The wording is in
  `rounds/2026-11-30-us-17-usc-205-e-snapshot.txt`, from the Copyright Office's text of Title 17; it
  confirms the words of the statute, not ACD's effect.) The licence itself need not be recorded, and dating a public notice does not, by
  itself, establish when a particular recipient obtained the licence. A qualifying signed instrument is necessary to invoke this particular priority rule, but is
  not sufficient without one of its two timing and notice routes. Section 205(e) does not itself
  determine whether an unsigned non-exclusive licence was validly granted or whether an effective
  surrender left any copyright to transfer. Keep the grant, the recipient's acquisition evidence,
  and the competing transfer distinct; do not treat a signature as a guarantee of priority. On the history Muse reports (we have not read the sources), the signed-writing requirement
  was not in the 1965 bill: in 1967 the House committee, while recognising that transferees have
  practical problems with outstanding non-exclusive licences, concluded that the burdens of any
  requirement to record them would outweigh the limited advantages, and accepted a proposal of
  producers of audiovisual materials that such a licence be in writing and signed by the copyright
  owner before it could prevail over a conflicting transfer (H.R. Rep. No. 90-83, at 96 (1967), as
  quoted in Eric Priest, Copyright and the Harvard Open Access Mandate, 10 Nw. J. Tech. & Intell.
  Prop. 377, n.264 (2012); Muse also cites the HathiTrust scan of the report. The article's PDF
  refused our fetch on 2026-11-30, and we hold no copy in `rounds/`.) Whether a signed notice that incorporates the Dedication text by reference counts
  as a 'written instrument' evidencing the licence under §205(e) remains unverified: we have not
  identified a decision applying that section to an ACD notice. The
  nearest authority found is a §204(a) case — so it applies here only by analogy — in which the
  Ninth Circuit was 'reluctant to somehow deem [other writings] incorporated' where the signed
  writings made no reference to them (Radio Television Espanola S.A. v. New World Entertainment,
  Ltd., 183 F.3d 922 (9th Cir. 1999); quoted by Muse, not checked by us). A clear reference to
  the Dedication text in the signed notice is therefore the safer form. A waiver of the rights in 17 U.S.C. §106A (the Visual Artists Rights Act) must be in a
  signed writing that specifically identifies the work and the uses to which the waiver applies
  (§106A(e)(1)); a general waiver names no uses, so signing cures the form, not the specificity.
  The Copyright Office itself noted that the House Report 'merely echoes the statutory language,
  adding only that "The bill does not permit blanket waivers,"' and recommended that Congress
  clarify what specificity of uses the statute requires (Waiver of Moral Rights in Visual
  Artworks, Final Report of the Register of Copyrights, Mar. 1, 1996, ch. VII; quoted by Muse, not checked by us). No court has been
  found to have held a blanket waiver invalid; the boundary remains unsettled. For a joint work
  within the statutory definition of a work of visual art, an effective waiver by one co-author
  covers all co-authors' §106A(a) rights for the identified work and uses. Copyright ownership
  remains separate. See [17 U.S.C. §§101 and 106A(e)](https://www.copyright.gov/title17/92chap1.html#106a).
  In California, the
  rights under the California Art Preservation Act survive the author for 50 years (Civil Code
  §987(g)(1)) and cannot be waived except by a signed writing expressly so providing (§987(g)(3)),
  except that under §987(h)(1) the rights are deemed waived for a work that cannot be removed
  from a building without substantial physical defacement, mutilation, alteration, or destruction,
  unless the building owner expressly reserved them by a signed, recorded instrument containing a
  legal description of the property. (Muse says it checked this against the official text at
  leginfo.legislature.ca.gov on 2026-11-29; our own fetch of that page was refused the same day, and
  what we hold is a third-party copy, FindLaw, kept as `rounds/2026-11-29-us-ca-civil-code-987-capa-findlaw-snapshot.txt`, not the official text.)
  In Massachusetts, [M.G.L. c. 231, §85S(g)](https://malegislature.gov/Laws/GeneralLaws/PartIII/TitleII/Chapter231/Section85S)
  generally requires an express written waiver signed by the artist and identifying the works; it
  does not require identified uses as VARA does. **The statute expressly excepts §85S(h)(1).** For
  fine art that cannot be removed from a building without substantial physical damage of the kinds
  listed there, the section's rights and duties are deemed waived unless the building owner signed
  an express reservation that was properly recorded before installation. Signing an ACD notice is
  distinct from that reservation and recording. Subsection (g)'s protection otherwise continues
  until the fiftieth anniversary of the artist's death, and subsection (b)'s artist definition
  excludes art created by an employee within employment. Whether a signed notice incorporating
  ACD satisfies the express-waiver requirement remains unverified. Another AI (ChatGPT) read the
  official Legislature page's indexed text on 2026-11-30 through a search tool; direct retrieval
  timed out for it and refused our connection, so we have not read the live statute. Its record —
  two short verbatim passages, the rest marked as notes in its own words — is
  `rounds/2026-11-30-us-ma-85s-building-waiver-snapshot.txt`. Take advice before relying on any of
  this for a work of fine art.

- **United Kingdom.** The same signature can help if §3.1's surrender is read as an assignment,
  which is not effective unless in writing signed by or on behalf of the assignor (CDPA 1988
  s.90(3)), and a waiver of moral rights may be made by instrument in writing signed by the person
  giving up the right (s.87(2)); an informal waiver is not excluded, but rests on the general law
  of contract or estoppel (s.87(4)). Moral rights themselves cannot be assigned (s.94), and for a
  computer program the rights to be identified and to object to derogatory treatment do not apply
  at all (s.79(2)(a), s.81(2)).
- **Recording.** A signed ACD notice is not by itself a complete request to record an abandonment.
  The Copyright Office's [Compendium, 3rd ed., §2311](https://www.copyright.gov/comp3/chap2300/ch2300-recordation.pdf#page=74)
  (the chapter 2300 PDF was fetched on 2026-11-29 but its text could not be extracted, so Muse
  checked the wording of §2311 against the Wikisource text of the Compendium instead, which is not
  the Office's own copy; on 2026-11-30 another AI, the author of PR 5029, wrote that it read pages
  74–75 of the official PDF, chapter dated 2021-01-28; no copy is kept in `rounds/`, and we have not
  verified the requirements below against either) asks the document to identify
  the abandoned claim, name the signer, state the signer's current ownership and the abandonment,
  and satisfy the signature and filing-fee requirements. For a registered copyright still held by
  the claimant(s) named in the certificate, §2311 calls for their signatures or those of their
  authorised agents. Where the copyright is unregistered or
  has been transferred to a party not named in the registration, it calls for signatures from all
  owners or co-owners of the specified rights, or their authorised agent.
  [17 U.S.C. §205(a)](https://uscode.house.gov/us/usc/t17/s205/) requires an actual signature or
  a sworn or official certification that the submitted copy is a true copy of the signed original.
  Follow the Office's
  current filing instructions; the `Signed:` example below does not replace that process.
  The Office records the document and makes a public record, but gives no opinion on its legal
  effect. Recordation does not establish that the surrender is effective against heirs, successors
  or joint owners. Under [§205(c)](https://www.copyright.gov/title17/92chap2.html), constructive
  notice additionally requires registration of the work and identification in the document or its
  attachments sufficient for a reasonable title or registration-number search to find the indexed
  document. A public record alone does not establish those conditions.

What signing does **not** do: it does not defeat the termination right in 17 U.S.C. §203, which
applies "notwithstanding any agreement to the contrary" (§203(a)(5)); it does not make a general
waiver specific for §106A(e)(1) — the House Report says the bill does not permit blanket
waivers (H.R. Rep. No. 514, 101st Cong., 2d Sess. 18–19 (1990)), and courts have construed VARA
waivers strictly as to the uses and the person in whose favour they are made (Martin v. City of
Indianapolis, 982 F. Supp. 625, 636 (S.D. Ind. 1997), aff'd, 192 F.3d 608 (7th Cir. 1999);
Fields v. Baseline Props., LLC, No. CIV-19-864-D (W.D. Okla. June 23, 2021); all three cited by
Muse, not checked by us). The waiver in Section 12.1 names no use and no person and is given to the fullest extent each jurisdiction's law permits, so if the House Report says what
Muse quotes it as saying, it is the kind of waiver the Report describes. Section 12.2 is a different form — a covenant not
to exercise Moral Rights against You or anyone who receives the Work from You, and a consent — but whether VARA requires the same specificity of a
covenant and a consent has not been decided, so it may fail for the same reason; and whether a
signed git commit counts as a signed writing has
not been checked. A GitHub "Verified" badge shows only that the signature verifies
cryptographically against a key on the account; it does not show that the signer owns the rights,
had authority, or intended to sign the licence text, and commits made through the web interface
are signed by GitHub itself (GitHub Docs, "About commit signature verification"). E-SIGN
(15 U.S.C. §7001(a)) reaches only transactions in or affecting interstate or foreign commerce, and
a "transaction" under §7006(13) is conduct "between two or more persons", so whether it reaches a
unilateral public dedication is unsettled. One form that fits the notice in §16.1 is to add, under it,
`Signed: <name>, <date>`. That example does not by itself state the waiver expressly: the §16.1 notice
says that no rights are reserved and names no moral right and no waiver; the waiver's wording is in §12.1 of the text the notice
points to. Whether that satisfies California's requirement that a waiver be in a writing "expressly so
providing" (Civil Code §987(g)(3); https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?sectionNum=987.&lawCode=CIV) has not been checked, and no California case we have found decides
whether a signed notice that points to the text is enough. No lawyer has checked any of this.

**If you only mention ACD, say so.** In your own work, the identifier (`ACD-1.4`), an SPDX tag, or
the name with its version can be read as a notice that applies the text to the material it
identifies or, where it identifies none, to the material it accompanies (Section 16.2 of ACD-1.4). A README that names ACD only to compare it with other licences should name it without
a version, or say in the same sentence that the work is not under it. Section 16 speaks of a notice that
a Dedicator places, so an article or a comparison table about other people's work does not apply
ACD to that work; that is our reading, and no lawyer has checked it.

**If you pass on a file that carries someone else's ACD notice, say whose it is.** The text of 1.0 to 1.4
does not say that keeping or recording another person's notice leaves your own material outside it
(errata [E90](ACD-1.0.errata-2.md)); we read it that way ([FAQ A33](FAQ-2.md)). **If your project is
under another licence and includes an ACD file, state your terms for patches.** In 1.4 a patch to that file,
is by default a Contribution under ACD, and its author a Dedicator as to it, unless the author says
otherwise (§§1.9, 2.6): §1.9 reaches material intentionally submitted, for inclusion in the Work, to the Dedicator or to a
repository or forum that offers the Work with the ACD notice to the public or to those invited to contribute, and excludes material sent for
discussion only or marked as not a Contribution; §2.6 lets the person state otherwise at the time of
submission (`ACD-1.1-SELF-AUDIT.md` §3zg). **If you accept contributions and count on contributors'
patent licences, know where they stop.** In 1.0 to 1.4 a contributor is a Dedicator as to the contribution unless they say otherwise when submitting it, and
§8.1 reaches infringement caused by subject matter contained in the Work as made available by the Dedicator; a claim that the project infringes only
once the contribution is merged into it can be read to fall outside the contributor's licence (errata
[E95](ACD-1.0.errata-2.md)). Apache-2.0 names that case and ACD-1.4 does not; ACD-1.4's Section 15.1 takes the wider reading, and no
lawyer has checked which reading a court would take. ACD-1.5, which this repository applied from 2026-12-04 to 2026-12-25, changes all three: passing on or recording another person's notice with the material it applies to applies nothing unless done to apply it (Section 10.2); material submitted to a repository or forum that puts such submissions under other terms is not a Contribution (Section 1.11); and the patent licence reaches the combination of a Contribution with the material it was submitted for inclusion in (Section 2.3(a)), without saying whether that material is taken as it stood at submission or as it grows later (errata E99). That last change means that a contributor, and under Section 10.4 each person on whose authority the contribution is submitted, gives more; at the gate of 2026-12-04 a reader found that ACD-1.5's list of changes does not say so (errata E98 to E105). ACD-1.4, the version to be submitted, keeps the text described above. **If you apply ACD-1.6 and collect contributions, put the notice where contributors see it.** Under ACD-1.6, material submitted to your project is a Contribution only where the place of submission offers the Work with a notice that states that submitted material is dedicated under the Dedication, including its patent licence (Section 1.11, trial T196, decided 2026-12-05). The example notice in Section 10.1 of ACD-1.6 ends with such a sentence (*"Material submitted for inclusion in this work is dedicated under ACD-1.6, including its patent licence."*, added 2026-12-05), so a notice copied from the example is enough where contributors see it. Otherwise put that sentence in CONTRIBUTING, the pull-request template, or the list's guidance on the day you apply the new version, so that it is shown, where the material is submitted, to the person submitting it before it is submitted; a file that person is not shown, or an automatic reply sent afterwards, does not count, so check each route, e-mail included. Without a notice so shown, submissions are not Contributions under the Dedication, and carry whatever terms the contributor states or, if none, whatever the law gives. ACD-1.4 and ACD-1.5 ask only for a notice of the Dedication.

There is nothing to register, and you do not need to tell us.

**If you use it or plan to, and are willing to say so publicly,
[this form](https://github.com/yutapr0117-design/portfolio/issues/new?template=acd-use.yml) helps.** Use by a project is the
one thing the steward cannot supply. OSI's committee has said of another licence that one project
using it or expressing interest would lift a hold. Say so only if it is true. For actual use, name the
project, the ACD version and a public notice identifying the material; for planned use, describe the
intended release and mark it as planned, so reviewers have evidence they can check without counting
interest as adoption.

**This page is not legal advice.** It was written by an AI model (Claude, an Anthropic model)
working under the steward's delegation. The licence text was drafted the same way, to a goal the steward set, and they read
ACD-1.0 in full before posting it. Neither has been reviewed by a lawyer.
