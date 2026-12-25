OLD clause(s) | NEW clause | change for a person in a concrete situation | direction | importance

PART A: OLD to NEW

1. OLD 1.4, 16.1 (notice placed "with the Work") | NEW 10.2 | A developer puts the notice in a private or internal repo. In OLD the Dedication applies on placement, and OLD 2.2 makes it irrevocable. In NEW it applies "only when that person ... makes the material available, with such a notice, to the public or to someone who receives it neither on that person's behalf nor under an obligation of confidence". Until then it can be withdrawn. | narrower for recipients (later start); lighter for the applier | HIGH

2. OLD 16.1, 16.2 (a notice "accompanies" material) | NEW 10.2 | B forks A's ACD repo, keeps A's LICENSE file and adds B's own code. NEW says "Leaving in place a notice that came with material received, even where one adds material of one's own beside it, is not, by itself, making anything available with such a notice". It also says passing on or "mentioning this Dedication" applies nothing "unless done in a way that a reasonable recipient would understand as applying it". OLD could treat B as having applied it to B's code. | narrower for recipients; lighter for forkers | HIGH

3. OLD 16.2 (a narrower notice "assigns to other terms") | NEW 10.2 | A file header reads "(c) Alice. All rights reserved" or "also under GPL". NEW says "a notice that adds terms to this Dedication ... puts nothing under other terms" and "a copyright notice, or a statement that rights are reserved ... that names no other licence or terms puts nothing under other terms". A narrower notice only counts if placed "no later than the time Section 10.2 states". OLD has no time limit and is silent on these notices. | wider for recipients | MEDIUM

4. OLD 1.9, 2.6 (Contribution as "work of authorship") | NEW 1.11 | NEW says "any material", so it includes non-copyright material such as an invention described in a patch. | wider for recipients | MEDIUM

5. OLD 1.9, 2.6 | NEW 1.11 | A pull request goes to a repo that only has an ACD LICENSE file. In OLD the contributor becomes a Dedicator unless they say otherwise. In NEW there must be a "notice, shown, where the material is submitted, to the person submitting it before it is submitted, that states that material submitted for inclusion is dedicated under this Dedication and that this includes its patent licence". Without that notice the contribution is not a Contribution and no patent licence arises. | narrower for recipients; heavier for maintainers | HIGH

6. OLD 1.9 | NEW 1.11 | A repo or forum "puts such submissions under other terms instead", for example a CLA. The submission is excluded. | narrower for recipients | MEDIUM

7. OLD 1.9, 2.6 ("the person making it") | NEW 10.4 | An employee submits a patch. NEW makes "Each person on whose authority, the submitter's own included," submit it a Dedicator. The employer is bound, including its patents. In OLD only the individual is. | wider for recipients | HIGH

8. OLD 2.6 ("state otherwise at the time of submission") | NEW 10.4, 1.11 | An opt-out in a PR comment or an email does not work. It must be "in the Contribution or a record published with it". | wider for recipients; heavier for contributors | MEDIUM

9. OLD 2.6 | NEW 10.4 | A contributor says "I grant copyright but not patent rights". NEW says "a statement withholding any part of what this Dedication gives withholds all of it". Under OLD a partial grant was arguable. | narrower or unsettled for recipients | MEDIUM

10. OLD 1.9 (2.6 silent) | NEW 10.4 | A contribution is made under an NDA. NEW treats it as submitted "when the material it was submitted for inclusion in is first made available by anyone, with it included". The Dedication "reaches every right the person held when it was submitted". Nothing in OLD covers this. | unsettled (it fills a gap) | LOW

11. OLD 2.6 (identify excluded material) | NEW 10.4 | The Dedicator must now also identify "those persons, and whether any of them is not identified". It must also identify material "submitted for inclusion but is not a Contribution". It need not disclose private identities. | heavier for the Dedicator | LOW

12. OLD 5.3 (2.6 undertaking not a beneficiary covenant) | NEW 7.4 | A downstream user can sue on the identification undertaking, as "every covenant and undertaking" can be relied on. | wider for recipients; heavier for the Dedicator | LOW

13. OLD 2.6 ("Whether the Dedicator asks a contributor for anything else is a matter of project governance"), 5.2(b) | NEW 5.4(d) | A project requires a sign-off or a DCO. NEW expressly permits "a term, asked of the person submitting a Contribution, about that Contribution, other than one restricting, or imposing an obligation in respect of, use of the Work or of any Result". Under OLD 5.2(b) this was arguably a forbidden collateral obligation. | lighter for the Dedicator | LOW

14. OLD 8.1, 8.5 (patent claims "owned or controlled") | NEW 1.7, 7.2(b) | A patent the Dedicator co-owns, or one it assigned after applying, or a patent later granted on a pending application, remains a "Patent Claim". NEW says a claim "remains a Patent Claim after the Dedicator ceases to own it" and covers a patent "later granted on an application the Dedicator owned or controlled". OLD is silent. | wider for recipients | MEDIUM

15. OLD (no equivalent; 1.5 covers only "any right of similar effect") | NEW 1.12 | "patent" includes "a utility model and a registered design". A registered design on a UI element in the Work is now licensed and covered by the covenant. | wider for recipients | MEDIUM

16. OLD 8.1 ("caused by subject matter contained in the Work as made available") | NEW 2.3(a) | A combination claim reads on the Work plus a library. NEW says "alone or combined with material with which it is designed, documented, or reasonably expected to be used". OLD arguably left such claims outside the licence. | wider for recipients | HIGH

17. OLD 8.1 ("that those acts would infringe") | NEW 2.3 ("on any theory") | Inducement and contributory claims are now covered. | wider for recipients | LOW

18. OLD 8.4 (feature "results, in whole or in part, from the content of the Work") | NEW 2.3(b) | A Result is made from the Work as a starting point. NEW says "A feature is not learned or extracted from the Work merely because the Work was processed, or was the starting point for what was made". OLD's "in part" causation could reach this. NEW also names "extracted" and "learned ... alone or with other material". | narrower or unsettled for recipients | MEDIUM

19. OLD 8.1 (no contributor-specific limit) | NEW 2.3 last paragraph | A contributor's patent licence is limited to combination with "the material that Contribution was submitted for inclusion in, taken as it stood at that Contribution's first inclusion". If the project later adds a module, a claim reading on the contribution plus that module is no longer licensed. | narrower for recipients; lighter for contributors | HIGH

20. OLD 8.6 (covenant limited to claims "Sections 8.1 and 8.4 reach", so owned or controlled by the Dedicator) | NEW 2.5(b) | NEW covers a Patent Claim "whether or not the Dedicator controls it". It also covers "any claim of a patent that the Dedicator is entitled to enforce", for example as exclusive licensee, and covers suits "against anyone who obtains, directly or indirectly, anything made by an act that Section 2.3 describes". | wider for recipients | HIGH

21. OLD 8.6 ("not to authorise or assist" absolute) | NEW 2.5(b) | The Dedicator may assist a patent owner "as required by a contract the Dedicator made before applying this Dedication". | narrower for recipients; lighter for the Dedicator | MEDIUM

22. OLD 8.3 (no reservation as to described acts) | NEW 6.1 | NEW says "no patent licence by implication beyond what its words give", leaves "exhaustion of rights" intact, and excludes no licence "the law implies from the Dedicator's own supply". Whether implied-licence arguments for an undescribed act survive is unclear. | unsettled | LOW

23. OLD 2.8, 5.3 (binds those to whom a right or claim is "transferred") | NEW 7.2(a)(b), 7.5 | A patent is exclusively licensed to a company that can enforce it, or pledged to a lender who becomes entitled to enforce. NEW binds them, and 1.6 keeps a right "Covered" after the Dedicator ceases to hold it. NEW 7.5 also makes the Dedicator covenant to transfer, exclusively license or pledge such rights "only subject to this Dedication". OLD only said "transferred". | wider for recipients; heavier for the Dedicator | HIGH

24. OLD 5.3 (beneficiaries of 2.5, 5.1, 5.2, 8.6, and only those who receive "the Work from You") | NEW 7.4 | NEW lets "Anyone receiving Covered Material or obtaining ... anything made by an act described in Section 2.3" rely on "every covenant and undertaking". This includes someone who gets a Result or derivative via a route that does not run through the Work. | wider for recipients | MEDIUM

25. OLD 3.1, 3.2 (surrender) | NEW 2.1 | Joint copyright owners. NEW says "A co-owner's share is excepted if surrender would pass it to another co-owner, but only until every other co-owner ... has applied". The licence and covenant still operate, but the public-domain effect is deferred. | narrower for recipients | MEDIUM

26. OLD 3.2 (waiver of "any right to compensation, remuneration, levy, or royalty") | NEW 2.1, 2.5(a) | A levy right held under a licence survives: "Neither reaches a right the Dedicator has under a licence". A collecting society that held rights before application need not be withdrawn from, and the Dedicator need only waive "so far as it can" direct collection. A society may still collect from the user. | narrower for recipients | MEDIUM

27. OLD 3.2 (as in line 26) | NEW 2.5(a) | NEW adds a duty to "identify, in a form that accompanies the Work, the organisation, the material, and the rights". | heavier for the Dedicator | LOW

28. OLD 4.1, 2.7 (licence of "all Covered Rights" held) | NEW 2.2 last sentence | The Dedicator holds the right under an inbound licence. NEW limits the grant to "only what ... the Dedicator may grant without breaching an obligation to, or incurring a payment to, another person". OLD purported to grant all of it. | narrower for recipients; lighter for the Dedicator | MEDIUM

29. OLD 2.3 (no acceptance needed) | NEW 4.2 | In a jurisdiction that requires acceptance, NEW adds "an irrevocable offer to everyone", with "notice of acceptance" waived, acceptance "by an act this Dedication permits", and "A response that proposes different terms does not end the offer". OLD relies only on "no acceptance". | wider for recipients | LOW

30. OLD 1.6 ("You" = someone "exercising permissions") | NEW 1.4 | "You" is now every person or automated system "whether or not exercising a permission". A covenant, or the no-conditions rule, protects someone who has not yet done anything. | wider for recipients | LOW

31. OLD 1.7 ("output or other data that results") | NEW 1.8 ("resulting, directly or indirectly") | A model distilled from a model trained on the Work is now a Result. OLD is unclear for second-generation outputs. | wider for recipients | MEDIUM

32. OLD 1.2 ("rights of an author") | NEW 1.5 ("authors or performers") | A performer's moral rights in a recording in the Work are now waived, consented to and covered. | wider for recipients | LOW

33. OLD 1.3, 1.4 (single "Work") | NEW 1.2, 1.3 | "For each Dedicator, the Work is the material to which that Dedicator has applied this Dedication". In a multi-author repo, A's covenants and patent licence do not reach B's files. A person applies "when it is applied by that person or with that person's authority", so a company applies through its employee. | unsettled or narrower for recipients (per-Dedicator scope); wider on authority | LOW

34. OLD 10.1, 10.3, 15.1 (conditions and construction "in respect of the Work") | NEW 4.1, 4.4, 9.1 ("Covered Material") | No conditions, and pro-recipient construction, now extend to derivatives and Results. | wider for recipients | MEDIUM

35. OLD 5.2(b) ("in respect of the Work") | NEW 5.1 | The ban on terms of service and contracts now reaches "anything derived from it, or any Result by reason of its being a Result". An AUP restricting redistribution of a model trained on the Work is barred. | wider for recipients | MEDIUM

36. OLD 5.2 closing paragraph (service terms excluded only where the Dedicator "runs the Work for others without providing a copy") | NEW 5.5(b) | A server throttles downloads of the Work. NEW lets the Dedicator impose "a term limiting only the rate of obtaining it" even where the service provides a copy. | narrower for recipients; lighter for the Dedicator | MEDIUM

37. OLD 5.2 closing paragraph | NEW 5.6 | New covenants cover the Dedicator's own compilation or DRM. The Dedicator will not assert "rights in that material against extracting or re-utilising what is the Work". It also waives anti-circumvention law "to the extent the circumvention is done in order to exercise, as to what is the Work, a permission". OLD reached only terms restricting the copy. | wider for recipients | MEDIUM

38. OLD 5.2(a) (circumvention authorised) | NEW 5.2 | NEW adds authorisation of "the removal or alteration of any information that identifies the Work, its author, a holder of a right in it, or terms of its use". Claims such as DMCA s.1202 for stripping rights-management information are waived, except for false representations (6.3). | wider for recipients | HIGH

39. OLD 5.1 and 11.1, 11.3 (all trademark and "rights in a name" claims excepted) | NEW 5.4(a), 6.3 | A fork drops the author's name or credit line. The trademark and name exception no longer covers "a claim that rests only on retaining a notice that came with the Work, on omitting attribution, or on nominative reference". It also covers only a name "used as an indication of origin". 6.3 adds "Omitting attribution alone ... is no false statement or representation". OLD 11.3 mentioned only retaining a notice. | wider for recipients | HIGH

40. OLD 5.2(c) (covenant not to assert that a permission is narrower than 15.1 requires) | NEW none (9.1 construction only) | The Dedicator argues for a narrow reading. In OLD this is a breach of covenant with uncapped liability (14.2 lists "5"). In NEW only the construction rule applies, unless 2.5(d) is read to catch it. | narrower or unsettled for recipients | MEDIUM

41. OLD 5.1 second sentence (any claim treating a permitted use as wrongful) | NEW 2.5(d) | The Dedicator sues on a separate contract, for example an NDA. NEW bars only claims "by reason of its being such a use or of what the Work contains", and only those the Dedicator "holds or controls, or that another person holds through the Dedicator". OLD barred any claim treating the use as wrongful. | narrower for recipients | MEDIUM

42. OLD 6.2 (Dedicator "makes no Reservation") | NEW 3.1 | The Dedicator later adds a robots.txt or TDM opt-out naming the Work. NEW adds a covenant to "make none that identifies the Work", with uncapped liability under 8.2(c). | heavier for the Dedicator; wider for recipients | MEDIUM

43. OLD 12.2 (consent for "You or ... any such person who receives the Work from You") | NEW 2.6 | Someone who gets a derivative from a stranger. Consent extends to "anyone who receives Covered Material from anyone", and examples list "omitting authors' names ... training models". | wider for recipients | MEDIUM

44. OLD 14.1 (carve-outs only "where applicable law does not permit it to be excluded") | NEW 8.2(a) | Gross negligence or wilful misconduct in a jurisdiction that would allow exclusion. NEW does not limit "liability for death or personal injury resulting from negligence, or for fraud, wilful misconduct, or gross negligence" unconditionally. It adds fraud. | wider for recipients; heavier for the Dedicator | MEDIUM

45. OLD 14.2 (uncapped for 2.5, 5, 8.6, 12.2) | NEW 8.2(c) | NEW adds uncapped liability for "a breach of a covenant in Section 3.1, 5.1, or 7.5". It also removes liability for "authorising or assisting another person" when "the law requires" it, for example under a subpoena. | wider for recipients on 3.1 and 7.5; lighter for the Dedicator on compelled assistance | MEDIUM

46. OLD 15.1 (pro-recipient reading applies to the whole text) | NEW 9.1 | NEW says 9.1 "does not apply to Section 8, or operate in favour of a person in that person's capacity as a Dedicator or as a person Section 7.2 binds". An ambiguity in the warranty or liability text is not resolved for You, and a Dedicator who is also a "You" gets no benefit. | narrower for recipients | MEDIUM

47. OLD 15.2 | NEW 9.2 | NEW adds that "Reformation narrows Your permissions only as that jurisdiction requires" and severs "any part of one that can stand alone". | wider for recipients | LOW

PART B: NEW with no source in OLD

48. none | NEW 7.6 | A licensee can require the Dedicator to "sign, on request and at the requester's expense, any document that a public register requires to record the requester's licence". The Dedicator need not reveal an undisclosed identity. | heavier for the Dedicator; wider for recipients | MEDIUM

49. none | NEW 10.2 ("The Dedicator adopts such a notice as the Dedicator's signature") and 10.4 (the submitter's signature) | Jurisdictions that require a signed writing for a waiver, exclusive-licence terms or moral-rights consent. | wider for recipients | LOW

50. none | NEW 2.4 | "Each person holds these licences directly from the Dedicator, whoever supplied Covered Material". This matches OLD 2.3/4.6 in effect. Not a real difference. | none | LOW

51. NEW 6.1, 6.5 (no real difference from OLD 2.7, 11.1, 11.4) | | NEW 6.1 now lists the exceptions to the rule that the Dedication affects nobody else's rights. They are patent controlled by the Dedicator, claims held "through the Dedicator", and persons bound by 7.2. This is the same effect as the corresponding OLD clauses. | none | LOW

Walking NEW clause by clause found no further point with a source in neither text. NEW 1.13, 3.2, 4.3, 4.4, 5.3, 7.1, 7.3, 8.1, 9.3 and 10.1, 10.3, 10.5 to 10.7 match OLD in effect.

OLD clauses unchanged in effect: Preamble (informative only); 1.1; 1.10; 2.1; 2.2; 2.4; 2.5 (moved to NEW 5.3 and 7.1); 2.7 (but see 6.1 and the partial overlap in line 51); 2.9; 3.3; 4.1 to 4.6 (core grant, no-conditions, own-terms rule, recipients as "You"); 6.1; 6.4; 6.5; 7.1; 7.2; 8.2 (no retaliation, no termination); 9.1 to 9.4 (the OLD 9.2 sentence "adds nothing to Your existing freedom" and the "substantial part" threshold produce no usable difference); 10.2; 10.3; 10.4; 10.5; 11.2; 11.4; 12.1; 12.3 to 12.6; 13.1 to 13.3; 15.3; 15.4; 15.5; 15.6; 16.3; 16.4 and 16.5 and 16.6 (name and identifier restriction, translation and re-encoding exceptions, Steward exception).
