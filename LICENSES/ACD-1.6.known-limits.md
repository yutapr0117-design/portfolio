---
file: LICENSES/ACD-1.6.known-limits.md
audience: OSI license-review participants, adopters, 監査人, ai
last-updated: 2026-12-15
reachable-via: README.md
canonical-ref: LICENSES/ACD-1.6-LEGAL-HOLES-REMAINING.md (台帳の残る行 —— この一覧は LH の番号で 1 対 1・Check 510)
---

# ACD-1.6: known limits (draft)

This list gives every gap in the ACD-1.6 draft that the drafters know of and have left as it is, with the ledger row (LH id) where each is recorded. It is not a claim that no other gaps exist. No lawyer has drafted or reviewed the licence or this list. We found no earlier submission to license-review in which the submitter attached such a list (a search of 2,837 submission messages; counted 2026-12-13); the absence of a precedent is not a rule against it.

## 1. Not closed because of the word limit

None at present: the three gaps first left here for the word limit were closed in the text on 2026-12-14 (agenda 117), except part of one, listed in Section 3.

## 2. Left by a recorded decision

1. _Claims the Dedicator only controls_ (Section 2.5(d); LH-1). Section 2.5(d) reaches *"a claim that the Dedicator holds or controls"*, with control judged by whether the Dedicator could make the promise without breaching a duty or paying, so a claim of an affiliate controlled only through shares may fall outside it and be brought by that affiliate. This keeps within the "licensable" line of Apache-2.0 and MPL-2.0; the conflict with Section 6.1 was closed in the words (agenda 86).

2. _Who made a copy available_ (Sections 5.2 and 7.1; LH-4). *"a copy of the Work that has been made available"* does not say by whom, so it is split whether Sections 5.2 and 7.1 reach a leaked private copy, and a reader could argue the Dedicator may narrow terms for copies not yet released. The actor is not named so that a recipient need not establish who provided their copy; only two existing licences compared name one (agenda 95).

3. _Earlier exclusive grants_ (Sections 1.6, 2.5(a), 6.1 and 8.1; LH-16). An author who already assigned rights to a collecting society or publisher gives nothing, and that body could sue the recipient. As in a CC0-type dedication, the Dedicator makes no representation of title (Section 8.1; Section 6.1, second sentence) (agenda 90). For rights assigned or entrusted to a collective management organisation, Section 2.5(a) has the Dedicator identify the organisation, the material and the rights in a form that accompanies the Work (agendas 105 and 112), so a recipient can tell whom a royalty claim would come from. What is left is an earlier exclusive disposal to anyone else, such as a publisher, and a Dedicator who does not give that identification. Other side: in those cases the recipient cannot check, and the OSL-3.0 §7 type of representation exists among listed licences.

4. _No governing law or forum_ (Section 9.3; LH-17). Without a choice of law, formation and revocation may follow each Dedicator's habitual residence, so a Work with several authors may fall under several contract laws. The draft deliberately chooses neither law nor forum (agenda 109). Other side: predictability is lower, and licences that choose a law are also listed, so this is a choice, not a requirement.

5. _Proving that a feature was learned_ (Section 2.3(b); LH-24). A user may be unable to prove that a model learned a feature from one Work among many, so the patent licence for Results may give little. The text does not decide the burden of proof, following the errata E6 line; none of 56 existing licences compared has such a sentence (agenda 95). Other side: readers independently proposed a presumption.

6. _One subject in several sections_ (Sections 5.4(a), 6.2 and others; LH-25). Groups of sections address one subject (personality and privacy, irrevocability, the law's limits, liability, patents), so a reviewer could argue subtle contradictions; Sections 5.4(a) and 6.2, for example, use two expressions for names. The groups are not merged into one place (agenda 109). Other side: earlier audits raised this three times.

7. _Lower-case "work"_ (whole text; LH-49). Lower-case words spelled like defined terms (Work, Reservation) leave the reader to decide which meaning applies. One use in Section 2.6 was reworded; the remaining six uses of *work* are kept because each has a different, general meaning (agenda 108).

8. _Derivative and collective works_ (Section 2.2; LH-52). Section 2.2 lists making derivative and collective works but lets a recipient distribute *"the Work and any adaptation of it"*, without saying whether those count as adaptations (errata E94). The four modification words and the one distribution word are deliberately left unchanged (agenda 34).

9. _Reach to outputs_ (Section 2.3(b); LH-54). A recipient could argue that Section 2.3 does not reach a Result infringing a claim through a feature not learned from the Work; this reach has changed across versions (errata E6). It is recorded as a drafting choice, and the reach is not narrowed (agenda 74).

10. _No promise against narrow readings_ (Sections 5.3 and 9.1; LH-58). ACD-1.0 to 1.4 had a promise not to assert a narrow reading of the permission; it was dropped in 1.5, so where the Section 9.1 reading rule gives way, nothing stops such an assertion. It is not restored because that would make even permitted readings a breach, with no precedent (agenda 85).

11. _Which claims Section 2.5(d) covers_ (Section 2.5(d); LH-60). *"treats a use"* … *"as wrongful, or as without legal basis, by reason of its being such a use or of what the Work contains"* is not found in existing licences and leaves to reading which kinds of claim are covered. Kinds of claim are not named, because a list invites a contrary reading and adds length (agenda 86). Other side: whether a UK breach-of-confidence claim falls within it has not been checked against the law.

12. _Consent to unforeseen acts_ (Section 2.6; LH-77). Consent to *"every act or omission"* … *"whether foreseen or not"* may be argued to be no consent where the law requires consent to specified or foreseeable acts. The wording is kept so the consent works as far as it can, with Sections 2.7 and 9.2 taking over where it does not (agenda 95).

13. _Warranty disclaimer and Results_ (Sections 8.1 and 8.2; LH-84). Section 8.1 says *THE WORK IS PROVIDED "AS IS"* while Section 8.2 says *"OF ANY RESULT"*, so it is split whether the warranty disclaimer reaches the Dedicator's own Results; the practical harm is recorded as small. Naming Results would suggest the Dedicator supplies them, so the disclaimer stays with the Work and Section 8.2 covers liability for Results (agenda 97).

14. _A notice that adds terms_ (Section 10.2; LH-91). A Dedicator who writes "ACD-1.6, non-commercial only" could seek to rescind the whole dedication for mistake (Japan), and a recipient who saw the condition may not be protected as a good-faith third party. The text keeps reading such a notice as a dedication without the added terms and leaves mistake to the law (agenda 100). Other side: in Japan rescission for mistake cannot be set up against a third party in good faith and without fault.

15. _"Derived" is not defined_ (Section 2.3; LH-95). *"anything derived from it"* has no definition, so a new implementation of a method the document teaches could be argued not derived. A definition would tend to narrow the scope, and Sections 9.1 and 2.3(b) already bear on it (agenda 105). Other side: what counts as derived differs by law.

16. _A cross-reference in Section 4.1_ (Section 4.1; LH-98). *"or as Section 8 states"* points to a section that imposes nothing on You, and how *"so far as Section 7.2 binds You"* attaches is split. The reference is left unchanged (agenda 105).

17. _Authors and Steward_ (Sections 10.3, 10.6 and 10.7; LH-109). Section 10.3 speaks of *"the authors of this Dedication"* and Section 10.6 of *"The Steward"*, so after the Steward role passes on it is split who gives the Section 10.5 permission. They are different layers, and a permission already given stays with the authors who gave it (agenda 111).

18. _The physical original_ (Sections 1.2 and 1.6; LH-115). Where the Dedicator attaches the notice to an original they hold, *"in any medium and form"* and *"every right in the Work"*, read with Section 9.1, allow a reading that ownership of the object is within Covered Rights. Naming it as an exclusion would invite the reading that other unnamed rights are included (agenda 112). Other side: room remains to argue the words reach physical objects.

19. _Licences that allow sublicensing on conditions_ (Section 2.2; LH-135). Where a Dedicator holds a right under a licence that allows sublicensing only on conditions (an MIT notice, for example), Section 2.2 reaches *"only what … the Dedicator may grant without breaching an obligation"*, and it is split whether that is nothing or a licence on those conditions. A recipient's position towards the owner is the same on either reading, because the owner's conditions apply directly (Section 6.1); words were not added (agenda 126).

20. _Disclaimers protect only Dedicators_ (Sections 8.1 and 8.2; LH-137). The disclaimers and the limit of liability protect each Dedicator. A person who applies this Dedication to an adaptation becomes, under Section 1.3, a Dedicator of that adaptation and is protected as one. A person who only passes the Work on, without applying the Dedication, is not protected by Sections 8.1 and 8.2; this Dedication puts no condition on passing the Work on (Sections 4.1 and 4.2), and that person may add a disclaimer of their own (Section 4.3). Where they add none, their liability is for each country's law. Among approved licences of similar length, most name such persons: of the 62 OSI-approved licences of 1,500 words or more, 39 protect distributors or modifiers by name in the disclaimer or the limit of liability (31 counted strictly). Shorter ones such as MIT, like this Dedication, do not. Like 49 of the 62, this Dedication lets a distributor set its own terms, though in general words (Section 4.3) rather than by naming warranties or liability. The count is a model's reading of the SPDX texts, made on 2026-12-17 (`APPROVED-LICENCES-DISCLAIMER-PARTIES.md`). This list does not say whether passing the Work on with its notice kept is applying the Dedication under Section 10.2.

## 3. Left because the law decides

1. _Core of moral rights_ (Sections 2.5(c), 2.6, 7.2(c) and others; LH-6). Where moral rights cannot be waived or consent is limited to foreseeable changes, a reviewer could ask what the freedom to modify rests on, and surviving relatives may act in their own right. The law of France, Germany, Japan, the UK and the US decides (copy: rounds/2026-11-16-minpo-chosakukenho-e-gov-api-snapshot.txt). Other side: where an author's consent binds those holding the rights after death, Sections 2.6 and 7.2(c) are supported.

2. _Revocability of a gratuitous permission_ (Sections 2.4, 7.1, 5.3 and others; LH-7). Because the recipient gives nothing, the permission may be argued revocable for the future and a promise without consideration or deed unenforceable. Section 2.4 now has a term, but revocation and the form of promises are for the law of France, Germany, the US, the UK and Japan (copy: rounds/2026-11-16-minpo-chosakukenho-e-gov-api-snapshot.txt).

3. _Later owners of the rights_ (Sections 4.2, 2.4, 7.2(b) and others; LH-8). A promise may not bind a later assignee and only permissions arising before an assignment may be protected, so a user who first acts after a sale may have no permission against the new owner. The law of Germany, France, the UK, the US and Japan decides (copy: rounds/2026-11-19-jp-chosakukenho-19-20-30-4-tokkyoho-68-78-94-99-snapshot.txt). Other side: in Japan a non-exclusive patent licence takes effect against a later acquirer.

4. _Contributions deemed by a notice_ (Sections 10.4, 1.11 and 10.2; LH-9). Against a contributor the notice may be treated as standard terms, so consent by silence (including a moral-rights waiver and patent licence) may fail as a surprise term or not be incorporated, leaving the grant unprovable. The notice is seen before submission and names the patent licence, but the law of Germany, France, the US and Japan decides (copy: rounds/2026-12-04-jp-minpo-548-2-chosakukenho-18-116-snapshot.txt).

5. _Unforeseen forms of exploitation_ (Sections 2.2 and 2.4; LH-10). French law requires an express clause with a profit share for unforeseeable forms of exploitation, and strict interpretation may shrink the grant to forms known at dedication. Section 2.2's wording on forms later devised does not remove this; the law of France decides (copy: rounds/2026-12-04-fr-code-civil-1190-cpi-l131-6-l122-7-conso-r212-1-snapshot.txt).

6. _Form of gifts_ (Sections 5.3, 7.2(a) and others; LH-11). Invalidity of a gift for lack of form cannot be waived in advance, so unperformed promises and future Patent Claims are exposed, and heirs' and creditors' own claims are not bound by Section 7.2. The text cannot create the form; the law of France and Germany decides (copy: rounds/2026-12-04-de-bgb-12-125-528-2325-inso-134-snapshot.txt). Other side: one reading treats the Section 2.1 waiver as a unilateral act outside the rule on unwritten gifts (Japan).

7. _Disclaimers against consumers and non-accepting persons_ (Sections 8.1, 8.2 and 4.2; LH-12). A total disclaimer may be void or treated as unwritten against consumers, and a disclaimer binds only those who agreed or had notice, while Section 4.2 says recipients need not know. The law of Germany and France decides (copy: rounds/2026-11-16-bgb-276-307-309-521-524-gesetze-im-internet-snapshot.txt).

8. _The Dedicator's data-protection rights_ (Sections 2.5(d), 6.4 and 10.1; LH-15). Data-subject rights and the core of personality rights cannot be waived, so the part of Section 2.5(d) that reaches data-protection claims may fall away under Section 2.7, and a reviewer could say the text tries to hold back unwaivable rights by a promise. The law of the EU decides (copy: rounds/2026-12-05-eu-gdpr-7-17-21-as-adopted-snapshot.txt).

9. _Unwaivable remuneration_ (Sections 2.1 and 2.5(a); LH-18). Statutory remuneration and resale rights that cannot be waived in advance stay with the author. They fall outside the waiver under Section 2.7; the law of Germany and France decides (copy: rounds/2026-12-04-unwaivable-remuneration-de-uk-fr-db-art10-snapshot.txt).

10. _Consumers who receive only a translation_ (Section 9.3; LH-21). For such a consumer the priority of the English text may not apply, for reasons of transparency. This is mandatory law; the law of Germany and France decides (copy: rounds/2026-11-18-loi-toubon-94-665-art-2-5-legifrance-snapshot.txt).

11. _Purpose-of-transfer rule_ (Sections 9.1 and 2.2; LH-22). The German rule reads a permission's scope by its purpose, and Section 9.1 does not exclude it. Section 2.2's list of acts and "any purpose" wording leave less room to narrow, but the law of Germany decides (copy: rounds/2026-11-16-urhg-31-5-gesetze-im-internet-snapshot.txt).

12. _Unsigned notice_ (Sections 10.1, 2.6 and others; LH-42). A moral-rights waiver may need a signed writing (UK) or identification of the work and its uses (US), which a general notice may not meet. General words cannot meet these; the law of the US, the UK and Japan decides (copy: rounds/2026-11-30-us-vara-formality-scope-snapshot.txt).

13. _Database rights of others_ (Sections 5.5(a) and 5.6; LH-46). A continuously updated database has its own sui generis right and may sue for extraction even where the contents are the Work, leaving users to prove item by item. It is another holder's right, left to Section 6.1; the law of the EU decides (copy: rounds/2026-12-04-unwaivable-remuneration-de-uk-fr-db-art10-snapshot.txt).

14. _No procedure for giving up copyright_ (Sections 2.1, 2.2 and others; LH-47). Where no statutory procedure for giving up copyright was found, Section 2.1 falls outside *"in each jurisdiction that gives effect to such an act"*, and it is asked whether the Section 2.2 permission takes effect instead. Whether it works without formality is for the law of Australia and Canada (copy: rounds/2026-11-30-ca-copyright-act-13-14-14-1-snapshot.txt). Other side: India has a route for giving up rights by notice (a candidate).

15. _Insolvency of the Dedicator_ (Sections 2.4, 4.1 and others; LH-56). Gratuitous acts may be avoided in insolvency, and US protection for licences presupposes an executory contract, which Section 4.1, where the recipient gives nothing, may not meet. The law of Germany, the US and Japan decides (copy: rounds/2026-12-05-jp-hasanho-160-gratuitous-act-avoidance-snapshot.txt).

16. _Anti-circumvention law_ (Section 5.2; LH-61). Section 5.2 may not lift circumvention bans, in particular the criminal side and measures applied by others, such as a distribution platform. The US ban on offering circumvention means has no wording for a rights holder's permission, and the promise binds only the Dedicator; the law of the US, the UK, the EU and Japan decides (copy: rounds/2026-11-19-us-17-usc-203-1201-snapshot.txt).

17. _Third-party beneficiaries_ (Section 7.4; LH-62). Recipients rely on promises *"as an intended beneficiary, to the fullest extent the law permits"*, but in Japan that route presupposes a contract, which may not fit a form in which the recipient gives nothing. The promises themselves remain under Section 2.7; the law of Japan, the UK and Germany decides (copy: rounds/2026-11-16-third-party-beneficiary-minpo-537-crtpa-1999-bgb-328-snapshot.txt).

18. _Rights management information_ (Section 5.2; LH-65). Section 5.2 does not name removal of rights management information, and Japanese law treats knowing removal as infringement with no permission exception. The law of Japan, the US, Singapore, the UK, the EU and Germany decides (copy: rounds/2026-12-05-jp-chosakukenho-113-8-2-1-22-rights-management-information-snapshot.txt).

19. _Co-owned rights_ (Sections 1.6, 2.1 and others; LH-68). Co-owned copyright and patent licences need the other owners' agreement, so one co-owner's dedication does not license the Work, and in Japan an abandoned share passes to the other co-owners. These are other persons' rights, left to Section 6.1; the law of Japan, Germany, France and Korea decides (copy: rounds/2026-12-06-de-urhg-8-fr-cpi-l113-3-coauthors-share-waiver-snapshot.txt). Other side: German law bars refusing consent against good faith, and French law lets each contributor exploit a different kind of contribution separately.

20. _Formation where acceptance is required_ (Sections 4.2, 2.4 and 2.2; LH-70). Section 4.2 says only *"You need not know of or accept this Dedication"*, so where a usage right arises by agreement the time before first use and whether an unaware person accepted stay open. The offer and waiver of notice are now in the words, but the law of Germany decides (Japan has the same type of rule) (copy: rounds/2026-11-16-minpo-chosakukenho-e-gov-api-snapshot.txt).

21. _Writing and signature for contributions_ (Sections 1.11, 10.2 and 10.4; LH-71). Contributors sign nothing, so laws requiring a written licence, consent or specification may not be met. Whether text adopted as a signature satisfies such a form is for the law of India, Brazil, Australia, Germany and France (copy: rounds/2026-11-28-au-copyright-act-1968-s33-s40-s195am-s195an-s195awa-s195ax-s196-s197-snapshot.txt).

22. _An offer after the Dedicator's death_ (Section 4.2; LH-88). Where acceptance is required, the offer may lapse on death, dissolution or transfer, leaving nothing to accept, and an irrevocable offer without consideration may be revocable in England. A no-lapse sentence was added, but US common law ends the power of acceptance on the offeror's death and whether words can exclude that is unsettled; the law of the US and the UK decides (no US or UK copy; German rule: rounds/2026-11-16-bgb-151-gesetze-im-internet-snapshot.txt).

23. _A waiver read as a transfer_ (Sections 2.1, 2.2 and 7.6; LH-102). If the Section 2.1 waiver is read as a transfer, transfer rules such as payment and term limits, witnesses or registration may apply. Where the law does not recognise the waiver, the law of Mexico, Costa Rica and Argentina decides (copy: rounds/2026-12-08-cr-ley-6683-13-14-16-89-snapshot.txt).

24. _Contributions by minors_ (Sections 1.11 and 10.4; LH-120). A minor's dedication by submission without a legal representative's consent may be ineffective or voidable, and downstream users cannot tell which contribution is affected. The text cannot create that consent; the law of Germany, Japan and other jurisdictions decides (copy: rounds/2026-12-13-de-bgb-107-108-minor-consent-snapshot.txt).

25. _Claims while a patent application is pending_ (Sections 1.7 and 7.5; LH-117). The draft now reaches a patent granted on an application the Dedicator owned or controlled, and binds a person to whom such an application is assigned, but it does not name a claim for compensation for acts while the application is pending. That claim is left to each country's law (copy: rounds/2026-12-13-us-35-usc-154-d-provisional-rights-snapshot.txt; and rounds/2026-12-14-jp-tokkyoho-33-34-34-3-65-e-gov-api-v2-snapshot.txt, where Patent Act Article 65(1) gives the same type of claim in Japan, exercisable only after registration under Article 65(2) (copy: rounds/2026-12-14-jp-tokkyoho-65-2-3-34-2-e-gov-api-v2-snapshot.txt)); it is also recorded as errata E106 because ACD-1.0 has the same gap.

26. _A sublicence after the upstream licence ends_ (Sections 1.6 and 2.2; LH-136). Section 1.6 says a right that was a Covered Right remains one after the Dedicator ceases to hold it, but whether a recipient's licence survives the end of the licence under which the Dedicator held the right is for each country's law, and the text cannot bind the owner (Section 6.1). No copy of the law is held.
