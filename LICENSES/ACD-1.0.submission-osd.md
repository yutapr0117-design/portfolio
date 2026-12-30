---
file: LICENSES/ACD-1.0.submission-osd.md
audience: OSI license-review participants / licence reviewers / 監査人 / 次のセッションの実装者
last-updated: 2026-12-30
clause-numbers: ACD-1.4
reachable-via: ACD-1.0.submission-reference.md
canonical-ref: LICENSES/ACD-1.0.submission-reference.md (切り出し元・§1〜§2 / §4〜§5) / LICENSES/ACD-1.0.submission.md (事実の箇条は §B.0・送る文はオーナーが書く。**これを貼らない**)
---

# ACD-1.0 — 提出参考資料のうち OSD の節（§3 / §3b / §3c / §3d・**貼らない**）

**2026-11-23（5 人の合議・議題 3）: 提出対象を ACD-1.4 へ切り替えた。** 条の中身を現在形で述べる行（OSD 5・OSD 7 の項、表の §5.2・§12.2・§16.4、§3d の Work の定義）は ACD-1.4 の語と番号で書き直し、1.0 の番号が違う所は括弧で添えた。1.0 について書いた日付つきの訂正と記録は書き換えていない。1.4 で変わった条への OSD 1〜10 の当て直しは `ACD-1.4-THIRD-CLARITY-TRIAL.md` §15.52（立つもの 0）。**2026-12-21 追記（issue 10141）**: 出す版を 1.7 か 1.8（議題 136）へ替える日に、この節の OSD 1〜10 の行のうち、1.4 の条と語に頼っていて出す版では言えなくなるもの（OSD 5・7・8・10 と冒頭の段）と、新しく読まれうる点（OSD 1・10）は、`ACD-1.6-CHANGELIST-3.md` の「出す版を 1.7 か 1.8 へ替える日の OSD 逐条」の節に表で置いた。替える日はその表から当て直す —— 語だけを写し替えない。

**`ACD-1.0.submission-reference.md` から 2026-09-25 に切り出した**（899 行で advisory 900 の 1 行手前に達したため・
予算表が事前に宣言していた分割計画どおり）。**節番号は動かしていない。** 切り出し元には各節の案内見出しを残してあるので、
既存の `submission-reference.md §3b` などの参照は案内を経てここへ着く。
**本文中の裸の `§4c` / `§2` などは、切り出し元（`submission-reference.md`）の節を指す。**

**なぜこの節だけか**: ここは「審査者が OSD の話をしに来たとき」という単一の用途で読まれ、
他の節（なぜ新しいライセンスが要るか・既存との差・開示）とは読み手が分かれる。

### 3. Open Source Definition conformance

**Stated first, because the archive says it should be.** Conformance with the Definition is the
floor of this process and not the whole of it. Russ Nelson, then chair of the OSI's license
approval committee (their own words in the reports they posted to the list, 2004 to 2010), put the
reason on the list in 2009: *"There are reasons beyond OSD conformance why we might not want to
approve the license. Why? Because we have a trademark to preserve. If you can figure out some way to comply
with the OSD in a way that does not achieve the desired open source effect ... then we MUST deny
your license OSI approval."* I am not offering the clause-by-clause analysis below as a
sufficient condition, and the question I take to be live is the one behind it: whether this
instrument achieves the effect, not merely the form. **Section 10.1 addresses recipient
conditions in respect of the Work; it does not by itself establish software freedom.** A grant
can still fall short through its scope or legal effect, and a particular release may omit
source. The provisions below therefore need to establish the relevant permissions and be
tested against each criterion; absence of conditions is one part of that argument.
(2026-11-30: this sentence said "no conditions at all". Section 10.1 of ACD-1.4 is narrower — *"upon You in respect
of the Work, other than in Your capacity as a Dedicator"* — and what it leaves are a Dedicator's own undertakings: the one described next (§2.6), and the covenants of §5 as to material of which You are a Dedicator (§4.5).)

In ACD-1.4, a mirror may redistribute an unchanged copy without carrying a notice (§§4.2, 10.1–10.2). A person who
submits a Contribution becomes a Dedicator as to it, unless they state otherwise at the time of submission (§2.6).
A Dedicator who includes material that this Dedication does not cover — because the person submitting it stated otherwise
at the time of submission, or because §1.9 excludes it from being a Contribution — undertakes to identify it in a form that accompanies the Work (§2.6). That undertaking binds that Dedicator and
*"imposes nothing upon You"*: a downstream mirror does not take it on by copying. The same words, read for a Dedicator who is also You (for example a project owner who includes another person's opted-out contribution), say that the undertaking binds that person and that nothing is imposed on that person; that clash, and the matching one in §15.1 (*"the least obligation upon You"*), are recorded as a defect that ACD-1.1 and ACD-1.4 brought in (`ACD-1.1-SELF-AUDIT.md`, the entry headed 3zj, in Japanese). The better reading is that the specific undertaking governs, and no lawyer has checked it.

The following analysis tests those provisions against the [Open Source Definition](https://opensource.org/osd).

- **OSD 1 (Free redistribution).** <a id="acd-osd-1-rationale"></a>[Reviewer objection](#acd-osd-1-objection). Consider a vendor selling a collection containing an ACD utility and independently licensed programs. Section 4.2 expressly permits collective works and sale, so inclusion in the collection requires no separate sale permission from the Dedicator;
  Section 4.1 makes the licence royalty-free and Section 4.3 attaches no condition to it. *(2026-11-27: matched to the ACD-1.4 text.)*
  **"Any party" includes the Dedicator** *(added 2026-12-27)*. The vendor above only received the utility. OSD 1 says the licence *"shall not restrict any party"*,
  and ACD-1.4 does bind one party: the Dedicator, which a contributor becomes for what they contributed (§2.6). Take a company that sends a patch to an ACD project and later
  sells that project inside a product, under its own licence agreement. It may sell the collection (§4.2). Section 5.2(b) leaves it free to ask for [*"a payment You agreed to make for providing a copy or for a
  service that is not permission to use the Work"*](ACD-1.4.txt#L287-L289). It may not charge for permission to use its own patch, or use the agreement to
  [*"restrict what may be done with that copy"*](ACD-1.4.txt#L319-L322) of the patch (§5.2(b), the end of §5, and [the end of §4.5](ACD-1.4.txt#L254-L256)). The company's terms may cover the rest of the
  product, and the parts that other people dedicated (§4.5); recipients keep what those people granted (§4.6).
  We read that as within OSD 1: every party may still sell or give the software away in a collection, no fee is required for the sale, and the limit is on terms and not on selling. The approved GPL-3.0 also limits
  terms, for everyone who passes a copy on: [*"You may not impose any further restrictions on the exercise of the rights granted or affirmed under this License"*](rounds/2007-06-license-discuss-gplv3-dibona-submission-patent-downstream-recipients-observed.txt#L494-L495) (its Section 10).
  **What stays against us.** (1) The GPL leaves the owner of the code free to sell it under other terms as well. ACD-1.4 takes that from its Dedicator, even one who sent a single patch
  (the cost is [`against.md`](ACD-1.0.against.md) #17). Someone who wants to sell permissions in their own code should not dedicate it. (2) The company has to leave its own patch out of the
  restrictions in its agreement. A standard agreement that bans reverse engineering of the whole product would break the promise so far as it reaches the patch, so the company needs a record of what it contributed.
  (3) The text does not say how one price for a whole product divides between the copy and a permission. We read the price of a product as payment for the copy and for the company's other material; the words do not say so expressly.
- **OSD 2 (Source code).** <a id="acd-osd-2-rationale"></a>[Reviewer objection](#acd-osd-2-objection). Section 4.2 permits distribution in source and object form.
  Suppose developers edit a grammar to generate a parser. A free download of the generated listing alone omits the grammar they edit.
  If the binary ships without source, [OSD 2](https://opensource.org/osd) calls for a well-publicized way to get that version's editable source at no more than a reasonable cost of reproduction.
  A prominent link to a free download of the complete source, including the grammar, meets that test.
  If the only route is an unadvertised link known to insiders, it fails on publicity. Access only through a support plan priced above the reproduction limit fails on cost.
  Section 10.2 permits redistribution without disclosing
  source, so the licence alone does not establish that a particular release supplies it. That is the line
  Lawrence Rosen drew on `license-discuss` (2008-09-27, on Apache-2.0): *"If some other company were to apply the Apache License 2.0 to their own software but then not actually provide you with source code to that software, that's not open source as I understand it."*
  **An article on OSI's own site says that the Definition does not require it** *(added 2026-12-27)*. Simon Phipps wrote on the OSI blog on 2024-04-26, of the openly shared source that a new EU law asks for:
  [*"it is not a requirement either of the OSD or of the FSF's Free Software Definition (FSD)"*](rounds/2026-12-27-osi-blog-openly-shared-cra-3-48-foss-definition-snapshot.txt#L17), and [*"the most popular open source licenses do not require it"*](rounds/2026-12-27-osi-blog-openly-shared-cra-3-48-foss-definition-snapshot.txt#L18).
  The law is the EU Cyber Resilience Act. Its Article 3(48), in our copy from an unofficial publisher, counts software as free and open-source only if its source code [*"is openly shared"*](rounds/2026-12-27-osi-blog-openly-shared-cra-3-48-foss-definition-snapshot.txt#L26) and its licence [*"provides for all rights to make it freely accessible, usable, modifiable and redistributable"*](rounds/2026-12-27-osi-blog-openly-shared-cra-3-48-foss-definition-snapshot.txt#L27).
  The two parts fall where we put them: §4.1 and §4.2 are our answer to the second, and only the person who publishes can meet the first. A binary released alone under ACD-1.4 would not meet it, whether or not OSI approves the text.
  **What stays against us.** (1) It is one author's article, not a decision of the Board, and it does not discuss a licence that names object form or says that source need not be made available, which are the points raised in December 2026 (below).
  (2) The article's own example asks more than ACD does: under the GPL [*"those receiving the binaries must be able to request the corresponding source code"*](rounds/2026-12-27-osi-blog-openly-shared-cra-3-48-foss-definition-snapshot.txt#L20), and §10.2 gives them no such claim.
  (3) OSD 2 itself opens with *"The program must include source code"*; the article reads that as no demand on the licence's words, and a reviewer may read it otherwise.
  Whether a release is open source is a question about the release; the licence's part is to permit source
  distribution, and §4.2 names it expressly (*"in source form, in object form, or in any other form"*). This makes the permission easy to identify, but is not a mandatory formula: OSD 2 does not prescribe those words, and the [OSI-approved MIT text](https://opensource.org/license/MIT) grants permission without either the phrase *source code* or *source form*. A change in wording must be assessed against the permission conveyed by the whole text. One participant raised a concern about a particular text:
  reviewing the Anti-IP License (in the same message, *"something like an attempt to do a copyleft public domain dedication"*) on `license-review` (2020-10-16), McCoy Smith wrote [*"Another is that it doesn't anywhere discuss source code (which would seem to violate OSD 2)."*](rounds/2020-10-license-review-anti-ip-smith-source-code-osd-2-observed.txt#L17-L19) ([`review-readings-7.md` §1.479](https://github.com/yutapr0117-design/portfolio/blob/76e30c3af72d0de86b0fc440c11ce67142094a2d/LICENSES/ACD-1.0.review-readings-7.md?plain=1#L69)). That criticism is not a published requirement to retain one phrase. **The same member read the other way on 2026-12-17** (`license-review`, *PMP-SBsSL 1.1*): a licence whose own terms name object form [*"specifically provides for an option for non-source distribution"*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-17-observed.txt#L579-L580), which in their reading conflicts with OSD 2. ACD-1.4 names object form in §1.3 and §4.2, so that reading reaches it. Richard Fontana disagreed the same day ([*"I've never seen that as somehow a requirement that has consequences for licenses"*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-17-observed.txt#L525-L526)), and so did Pamela Chestek the next day ([*"I've never understood the OSD to require an assurance of the availability of source code expressly in the license."*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-18-observed.txt#L182-L183)); approved licences such as the Unlicense and Apache-2.0 name both forms, and the thread has no outcome yet (against #355). A more recent approved text is Mulan PSL v2, whose Section 4 says [*"You may distribute the Software in any medium with or without modification, whether in source or executable forms"*](rounds/2019-12-license-review-mulan-psl-v2-chinese-prevails-observed.txt#L482) and does not ask for source: McCoy Smith sent a few comments on it (on two definitions, the patent grant and the disclaimer, not on Section 4) on 2020-01-01 [without raising the point](rounds/2020-01-license-review-mulan-psl-smith-party-bare-license-observed.txt), and the Board approved it the next month, nine to none. Their silence then is not agreement; none of the 27 messages of that review (December 2019 to February 2020) raises the point; they may class Mulan with the BSD licences, which they set aside because they speak of redistribution and not of the licensed work itself (and, in the second message that day, because BSD is [*"silent on the matter"*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-17-observed.txt#L569) of object or binary use, which Mulan's Section 4 is not), and then it answers for §4.2 and not for the definition in §1.3; and ACD-1.4 goes further than Mulan does, because §10.2 says expressly that source need not be made available (against #355 (viii)). Their patent analogy — an express exclusion defeats the inference that silence supports — cuts two ways here: for the Dedicator's own release nothing excludes source (§4.2); for a downstream binary, §10.2 (*"You need not … make source available"*) expressly removes the inference, which is close to their express-exclusion case; and they do not read the OSD to require that assurance in the licence at all, but [*"to be a matter of practice, not a condition of the license"*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-18-observed.txt#L184-L185) (against #355 (vi)). In the 2009 review of the IPA Font License, Michael Tiemann (listed as President in the Board minutes of 2009-04-01) wrote that Bruce Perens had made strong points on OSD 4 and OSD 2, and Bruce Perens had read OSD 2 as requiring that a licence allow distribution in compiled form ([*"OSD #2 requires that the license allow distribution in compiled form as well as source form."*](rounds/2009-02-license-review-ipa-font-license-observed-1of3.txt#L542-L543) — Bruce Perens, 2009-02-17); in a count of the deciders' own lines carrying both an OSD 2 term and a form word (`review-readings-10.md` §1.558), no earlier decider stated the 2026 criterion. The two can both hold: §4.2 meets the first, and the second reaches it.
- **OSD 3 (Derived works).** <a id="acd-osd-3-rationale"></a>[Reviewer objection](#acd-osd-3-objection). Section 4.2 permits modification and derivative works;
  Section 4.3 says the licence is not conditioned on reciprocal or compatible licensing *(2026-11-27: matched to the ACD-1.4 text.)*; and Section 4.5 states the
  consequence positively — the Work and any adaptation or collection containing it may be
  distributed under any terms the recipient chooses, **including terms incompatible with
  these**, with no obligation on the distributor in respect of their recipients (§4.5; a distributor may not use this to impose what §5 forbids on material of which it is a Dedicator), who still hold the Dedication's own grant (§4.6). A recipient may therefore
  include the Work in a copyleft project as far as ACD's Covered Rights are concerned. Rights in third-party material still need separate review (§2.7). **The criterion's second limb
  is met expressly as well**: OSD 3 requires that derived works be allowed *"to be distributed
  **under the same terms as the license of the original software**"*, and §16.3 permits anyone
  to apply this text to *"any material in which they hold or may hold rights of their own"*. Thus a modifier may distribute
  their changes under ACD-1.4 alongside the original code under ACD-1.4. **Checked word for word against the source on 2026-09-13**; the earlier rendering
  answered the first limb only. We read the second limb as a permission the licence must give, not a term it must
  impose. Two individual messages on `license-discuss`, neither written as a statement by OSI, bear on this: Russ Nelson, 2004-09-21, *"#3 says explicitly that a license has to allow redistribution under the same terms as the license of the original software."*;
  and, on a separate point, Bruce Perens, 2022-09-19, that the OSD does not require a licence to permit *all* modifications, since a licence may limit them to those that can be distributed under the original licence
  (`ACD-1.0.review-readings-7.md` §1.477). In ACD-1.4, §16.3 reaches the parts in which the modifier holds
  rights, and §4.6 keeps the original parts under the original Dedication.
- **OSD 4 (Integrity of the author's source code).** <a id="acd-osd-4-rationale"></a>[Reviewer objection](#acd-osd-4-objection). A fork may ship a complete modified source tree under §4.2. ACD requires neither a separate patch file nor a change notice (§10.2). Section
  16.4 concerns the text of the licence *as a document*, not the licensed work; Sections
  10.5 and 16.6 state this expressly. *(Corrected 2026-11-01: this said "10.5 and 16.5"; in
  ACD-1.0 §16.5 is the translation rule and §16.6 is the clause that says §16.4 and §16.5 are not
  terms of the Work. In 1.1 and later the same clause is §16.6 as well.)*
- **OSD 5 (No discrimination against persons or groups).** <a id="acd-osd-5-rationale"></a>[Reviewer objection](#acd-osd-5-objection). §4.3 states the licence is not
  conditioned "on the identity, character, size, revenue, or purpose of the user, on the scale of use or the number of users served, or on any restriction as to
  persons, groups, technologies, endeavours, or jurisdictions." §2.3 adds that the grant takes
  effect without any act of acceptance, while §§1.6 and 4.1 identify the recipient and grant the licence. A large commercial operator and a volunteer receive the same grant. Access to a particular distributor's server is a separate question. The annotation to OSD 5 lets a licence warn about export restrictions but not incorporate them; ACD-1.4 does neither. What that costs, and what a Dedicator who must block some downloads has promised, is answered in [`review-responses-clauses-2.md`](ACD-1.0.review-responses-clauses-2.md) (the question on export control and sanctions).
- **OSD 6 (No discrimination against fields of endeavour).** <a id="acd-osd-6-rationale"></a>[Reviewer objection](#acd-osd-6-objection). The same sentence of §4.3 excludes
  conditioning "on field of use." §6 goes further in one direction only — it permits Computational Use, which §1.7
  defines to include text and data mining and developing a machine learning model, expressly in order to **permit** them, not to single them out
  for a condition. A developer using the Work in a conventional accounting program can rely directly on §§4.1–4.2 without fitting the use into a computational category in §6.
- **OSD 7 (Distribution of licence).** <a id="acd-osd-7-rationale"></a>[Reviewer objection](#acd-osd-7-objection). Section 2.3 makes the licence effective without any
  act of acceptance, and Section 4.6 makes each person who exercises a permission You in
  their own right, so rights attach to every recipient without further action. Section 16.2
  makes an identifier or SPDX tag sufficient notice for material to which a Dedicator has applied it. If a mirror drops the tag, §10.2 permits that omission and §4.6 preserves the original grant. Establishing which version was applied can still require evidence from upstream.
- **OSD 8 (Licence must not be specific to a product).** <a id="acd-osd-8-rationale"></a>[Reviewer objection](#acd-osd-8-objection). The Work is the material the Dedication
  was applied to, not a distribution (§1.2 in 1.0, §1.3 from 1.1). Section 2.1 applies it to the
  Work as a whole and to every separable part of it, and Section 4.6 makes each person who
  exercises a permission You in their own right *(2026-11-27: matched to the ACD-1.4 text.)*, so the rights do not depend on the Work staying in any
  particular distribution. For example, a recipient may extract a separable parser and ship it in a different product. Section 2.1 identifies the parser as covered, and §4.2 supplies the distribution permission. Section 16.3 adds that the text itself is not specific to any project. *(Corrected 2026-11-06: this line cited only §16.3, which speaks of
  the instrument, not of the rights in a program.)*
  **What stays against us on patents** *(added 2026-12-27)*. OSD 8 asks that someone who receives a part taken out of a distribution has the same rights as with the original. Section 8.1 reaches a claim where
  the infringement is [*"caused by subject matter contained in the Work as made available by the Dedicator"*](ACD-1.4.txt#L388-L395). A claim infringed only by two parts of the Work together can be read to fall outside once one part is used alone in another product.
  A patent grant tied to its surroundings has met this objection before: on `license-discuss` in 2001 David Johnson, a participant, quoted OSD 8 against a grant limited to a GPL operating system
  ([the message](rounds/2001-11-license-discuss-intel-bsd-patent-observed-4of4.txt#L66-L69)). Our answer is that Section 8.1 looks at what the subject matter is and not at which product or distribution carries it, and that Apache-2.0 §3 also stops at the contribution and
  its combination with the work it was submitted to. That is our reading and not a lawyer's. The 1.7 draft names combinations in words (its Section 2.3(a)); ACD-1.4 is frozen and does not.
- **OSD 9 (Licence must not restrict other software).** <a id="acd-osd-9-rationale"></a>[Reviewer objection](#acd-osd-9-objection). Sections 4.3 and 10.1 impose no
  requirement on anything distributed alongside the Work, other than on a Dedicator acting as one (§2.6). If an installer contains an ACD command-line tool and an independently written editor, §4.5 permits the collection, and §10.2 asks nothing about the editor (You need not *"license anything under this Dedication or any other terms"*); the editor's terms are its rightsholder's, and packaging them together supplies no grant in the editor (§2.7). *(2026-11-30: lines in OSD 1 to 10 take the examples of another AI's review PRs 4667 to 4676, checked against the ACD-1.4 text.)*
  **Where OSD 9 has decided a case** *(added 2026-12-25)*. The Board declined the Zeppelin Public License on 2024-01-19. Its text put
  contributions under the licence without defining the word, and the Committee's rationale, among its reasons, said that a contribution [*"might not be a derivative
  work of the original work, which would violate OSD 9"*](rounds/2024-02-license-review-zeppelin-chestek-contribution-not-defined-observed.txt#L50-L51). ACD-1.4 has a sentence of the same kind (§2.6), so the question comes to us, and
  a definition does not answer it by itself: §1.9 says *"any work of authorship"*, which includes a separate work that is not derivative. Our answer is whose
  rights move. A person who sends material on purpose *"for inclusion in the Work"* (§1.9) dedicates only the rights that person holds in it (§1.4), and
  can keep those out by saying so when sending it (§2.6). Anyone else's rights in the material are untouched (§2.7), so the sender dedicates
  nobody else's rights. Software that is only shipped beside the Work is never a Contribution. The approved Apache-2.0
  is close in form: its definition also begins [*"any work of authorship"*](rounds/2026-12-09-approved-licences-contributor-origin-on-behalf-spdx-snapshot.txt#L19), and its Section 5
  covers what is [*"intentionally submitted for inclusion in the Work"*](rounds/2005-08-license-discuss-ovpl-verbatim-reuse-observed.txt#L57) unless the sender states otherwise. In the
  Zeppelin review Pamela Chestek gave Apache's definition as the example of [a licence that defines the word](rounds/2023-11-license-review-zeppelin-chestek-contributions-not-defined-observed.txt#L28-L30).
  **Where Apache's definition is tighter** *(corrected 2026-12-29)*. Apache counts only what is submitted [*"by the copyright owner or by an individual or Legal Entity authorized to submit on behalf of the copyright owner"*](rounds/2026-12-09-approved-licences-contributor-origin-on-behalf-spdx-snapshot.txt#L19).
  §1.9 of ACD-1.4 says *"a person"*, and does not ask for ownership or authority. Until 2026-12-29 this answer said that only the person who holds the rights brings the material in; that describes Apache's words and not ours. What follows from the
  difference is set out below under "What still counts against us under OSD 9".
- **OSD 10 (Licence must be technology-neutral).** <a id="acd-osd-10-rationale"></a>[Reviewer objection](#acd-osd-10-objection). **Can the Dedicator comply offline?** A sender marks `extras/read.c` as *not a Contribution* under [§1.9](ACD-1.4.txt#L121-L128) and separately permits distribution. The Dedicator ships it alongside the Work’s `src/read.c` on a disc.
  [Section 2.6](ACD-1.4.txt#L168-L182) requires the Dedicator to identify excluded material in a form accompanying the Work. Listing the bare filename `read.c` matches both files. Listing the path `extras/read.c` from the disc root in plain text lets a person and a script pick out just one.

  **Would the same path on paper alone suffice?** Section 2.6 says *"a person or an automated system"*. A human reader may suffice, though the reference to [§6.5](ACD-1.4.txt#L366-L371) suggests a program should also be able to identify the file.
  The list on disc works on either reading. We see no conflict here with [OSD 10](https://opensource.org/osd) because [§16.2](ACD-1.4.txt#L648-L661) gives examples and §2.6 prescribes no particular technology or interface.

  **What must the recipient do?** Section 2.3 requires no click-through
  or other individual act of assent. A recipient who obtains a copy on physical media can exercise the same permissions as one using a web download: §4.2 covers any medium and means of distribution. In Section 5.2(b) the Dedicator promises not to impose, by click-through or any other collateral means, an obligation
  in respect of the Work that the Dedication does not itself impose, other than under trademark rights or rights in a name or for a payment
  You agreed to make for a copy or for a service that is not permission to use the Work. *(2026-11-27: matched to the ACD-1.4 text.)*

### 3b. Where a reviewer could still argue, criterion by criterion

The list above says why each criterion is met. This one says where the meeting is arguable, so
that the two are read together rather than one being discovered after the other.

| Criterion | The argument against | Why it is nonetheless met |
|---|---|---|
| **OSD 1** Free redistribution <a id="acd-osd-1-objection"></a>([full rationale](#acd-osd-1-rationale)) | §4.5 lets You redistribute "under any terms You choose, including terms that impose conditions upon Your own recipients." A reviewer may ask whether an instrument that permits proprietary relicensing satisfies a criterion about free redistribution | A distributor may sell copies under §4.2, and the §4.1 licence is royalty-free. Section 4.5 permits the distributor to choose its own terms (a distributor who is a Dedicator may not impose what §5 forbids on its own material); §4.6 preserves the original grant for recipients. The relevant test is whether ACD itself forbids resale or requires a fee for it. The harder case is a contributor who sells the Work inside a product: they may sell it and charge for the copy, but may not charge for permission to use their own contribution or restrict it (the [full rationale](#acd-osd-1-rationale) gives the example and three points against us). ACD-1.4: [§4.1](ACD-1.4.txt#L222-L224), [§4.2](ACD-1.4.txt#L226-L232), [§4.6](ACD-1.4.txt#L257-L263). |
| **OSD 2** Source code <a id="acd-osd-2-objection"></a>([full rationale](#acd-osd-2-rationale)) | The instrument never requires source to be available. §10.2 says You "need not ... make source available" | Section 4.2 permits distribution "in source form, in object form, or in any other form." For a release without bundled source, check how the distributor publicises access to the preferred form for modification and what it costs. OSD 2 caps the charge for obtaining source at reasonable reproduction cost and prefers a free download. The licence alone establishes neither availability nor price (ACD-1.4: [§4.2](ACD-1.4.txt#L226-L232), [§10.2](ACD-1.4.txt#L475-L478)). The express naming in §4.2 aids clarity; OSD 2 does not require that exact phrase (see §3 above and the MIT text). McCoy Smith, 2020-10-16, said of a particular short dedication that *"it doesn't anywhere discuss source code (which would seem to violate OSD 2)"* ([`review-readings-7.md` §1.479](https://github.com/yutapr0117-design/portfolio/blob/76e30c3af72d0de86b0fc440c11ce67142094a2d/LICENSES/ACD-1.0.review-readings-7.md?plain=1#L69)); their next sentence, *"I'd say this is one that really needs a lawyer's involvement"*, is against us (B1). Lawrence Rosen, 2008-09-27, separated the two questions: a distributor who withholds source is not offering open source, whatever its licence says. On 2026-12-17 McCoy Smith read a licence that names object form in its own terms as conflicting with OSD 2 ([*"As such, it violates OSD 2."*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-17-observed.txt#L397)); ACD-1.4's §1.3 and §4.2 name it; Richard Fontana disagreed the same day, and Pamela Chestek the next ([*"I've never understood the OSD to require an assurance of the availability of source code expressly in the license."*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-18-observed.txt#L182-L183)); their analogy also reads §10.2 (*"You need not ... make source available"*) as close to an express exclusion for a downstream binary ([full rationale](#acd-osd-2-rationale); against #355 (vi)) |
| **OSD 3** Derived works <a id="acd-osd-3-objection"></a>([full rationale](#acd-osd-3-rationale)) | A modifier wants to distribute a patch together with upstream code under ACD-1.4. Can it do so without purporting to dedicate upstream rights it does not own? | §4.2 grants adaptation, modification and derivative works expressly, and §4.3 attaches no condition to them (ACD-1.4: [§4.2](ACD-1.4.txt#L226-L232), [§4.3](ACD-1.4.txt#L234-L240); for the next sentence, [§4.5](ACD-1.4.txt#L248-L255), [§4.6](ACD-1.4.txt#L257-L263), [§16.3](ACD-1.4.txt#L663-L667)). The second limb (distribution *"under the same terms as the license of the original software"*) is met by §4.5 and §16.3 (§16.3 for the parts in which the modifier holds rights; §4.6 keeps the original parts under the original Dedication), as the paragraph above shows |
| **OSD 4** Integrity of the author's source code <a id="acd-osd-4-objection"></a>([full rationale](#acd-osd-4-rationale)) | §16.4 says that a modified **licence text** may not be distributed under a name containing "Autonomous Commons Dedication" or an identifier containing "ACD-" followed by a digit, except by the Steward (§16.5), and then only for a new version under a version number and identifier that no earlier text the Steward or a former Steward has published has borne, subject to §16.4’s express exception for drafts identified as such. *(2026-11-27: matched to the ACD-1.4 text.)* A reviewer skimming may read that as a restriction on the Work | It is not: §10.1 is limited to conditions "in respect of the Work," and §16.4 governs the licence text only. The GPL and Apache materials offer analogies, not identical clauses: their stewards’ guidance on modified licence texts differs from ACD’s protected-name test and Steward exception (discussed below). The looseness is in the notice wording, recorded as errata E3 ACD-1.4: [§16.4](ACD-1.4.txt#L669-L689). |
| **OSD 5** Persons or groups <a id="acd-osd-5-objection"></a>([full rationale](#acd-osd-5-rationale)) | §11.3 places one thing outside the Dedication's reach — a false representation that the Dedicator authored, endorsed, approved, sponsored, or is associated with a work *(2026-11-27: matched to the ACD-1.4 text.)* | §11.3 says in terms that it "states a limit of the Dedication's reach; it is not a condition upon You, and Section 10.1 is unaffected by it." A false representation stays false whatever the Dedicator permits, and the limit applies to the representation regardless of the speaker. The affirmative basis for equal access to the Covered Rights licence is §4.3, which expressly excludes identity, character and group membership as eligibility criteria. (Until 2026-11-16 this line said that misrepresentation was never the Dedicator's to permit. That is wrong for a false claim of authorship: in the United Kingdom the right not to have a work falsely attributed belongs to the person named (CDPA s.84) and is not infringed by an act that person has consented to (s.87(1)); trial T77, proposed the same day, drops the same reason from the 1.4 draft's §11.3.) **A wider reading of OSD 5 is live on the list**: on 2026-09-16 McCoy Smith argued that a termination trigger firing only on claims "against the Licensor" "puts Licensors & Licensees in different positions vis a vis patent assertions, and therefore arguably violates OSD 5". **This instrument has no trigger to point in either direction** — §10.4 states that no permission "terminates under it, for any reason" and that the Dedication, in respect of the Work, "contains no termination provision and no revival provision", and §8.2 makes the patent licences non-terminable by the Dedicator under the Dedication. **The wider reading is not established** (its author wrote "arguably", the steward contested it, and no committee or board has ruled), **but it was not idle**: after Pamela Chestek applied the published criterion on favouring the licensor to the same clause, the steward replaced it on 2026-09-23 with one that applies whoever is sued, while still denying that the old one breached OSD 5 (§3b-i below). We record our own exposure to it at `against.md` #179 ACD-1.4: [§4.3](ACD-1.4.txt#L234-L240), [§11.3](ACD-1.4.txt#L511-L517). |
| **OSD 6** Fields of endeavour <a id="acd-osd-6-objection"></a>([full rationale](#acd-osd-6-rationale)) | §6 permits Computational Use, which §1.7 defines to name text and data mining and machine learning specifically. Naming a field at all can look like singling it out | The naming is entirely permissive: §6 grants and disclaims reservation. §4.3 excludes conditioning on field of use. A developer using the Work for an unrelated purpose can invoke the general §4.1 grant without qualifying as a Computational Use under §1.7. Section 6 therefore supplies no field-of-use prerequisite for that developer ACD-1.4: [§4.1](ACD-1.4.txt#L222-L224), [§4.3](ACD-1.4.txt#L234-L240), [§6.1](ACD-1.4.txt#L333-L336). |
| **OSD 7** Distribution of licence <a id="acd-osd-7-objection"></a>([full rationale](#acd-osd-7-rationale)) | **The sharpest one.** §10.2 says You need not "reproduce any notice ... retain this file, or inform anyone of anything," and §4.5 adds that nothing requires Your terms to reproduce this text. A downstream recipient may therefore never see that the Work is under ACD | Trace a copy whose distributor removed its notice. Section 4.6 preserves what the Dedicator granted, and §2.3 requires no acceptance from the new recipient. Establishing which upstream material was dedicated may require provenance evidence; an evidentiary gap does not create a requirement to execute another licence (ACD-1.4: [§2.3](ACD-1.4.txt#L149-L152), [§4.6](ACD-1.4.txt#L257-L263)). Its drafter gave the reason as [*"The license must be automatic, no signature required."*](rounds/2000-11-license-discuss-osd7-perens-automatic-no-signature-observed.txt#L29-L31) (Bruce Perens, 2000-11-02, `ACD-1.0.review-readings-7.md` §1.478). §1.6 (§1.4 in 1.0) defines You as **any** person exercising permissions, §4.1 grants to You directly, and §2.3 makes the grant effective "without any act of acceptance." Every recipient holds the grant from the Dedicator, not through a chain. **Precedent is squarely on point:** MIT-0 and 0BSD are approved and likewise require no notice retention. The practical gap — a recipient who does not know what they hold — is real and is recorded as adverse fact #20 rather than argued away |
| **OSD 8** Not specific to a product <a id="acd-osd-8-objection"></a>([full rationale](#acd-osd-8-rationale)) | A recipient extracts a separable utility and distributes it outside the original product. Section 2.1 extends the Dedication to that part and §4.6 preserves the original grant. This tests product independence for an existing recipient; §16.3 addresses the separate question of who may adopt the instrument | §16.3 states the instrument "is not specific to any project, person, organisation, jurisdiction, or field of endeavour," and the structural evidence is in §4b: no project name, no URL, no placeholder in the clauses (the one blank is in §16.1's notice template, filled in the adopter's own notice), no edit to the licence text required to adopt ACD-1.4: [§2.1](ACD-1.4.txt#L140-L141), [§4.6](ACD-1.4.txt#L257-L263), [§16.3](ACD-1.4.txt#L663-L667). |
| **OSD 9** Must not restrict other software <a id="acd-osd-9-objection"></a>([full rationale](#acd-osd-9-rationale)) | (1) §5.2(b) is a wide covenant about collateral obligations, and §4.5 speaks to what You may add. (2) §2.6 puts contributions under the Dedication, and §1.9 lets a contribution be a separate work: that possibility was one of the reasons given when a licence was declined in 2024. (3) §2.6 also makes a Dedicator identify material that is not covered, which is a duty about other people's software shipped with the Work | (1) Both point away from restricting other software: §5.2 binds the **Dedicator**, and §4.5 expressly permits Your other terms to be "incompatible with this Dedication" (a Dedicator may not use them to impose what §5 forbids on its own material). For an independent program on the same medium, §10.2 expressly disclaims any duty to license anything under ACD or other terms. The last paragraph of §5.2 says where the covenant stops: it *"does not reach the Dedicator's rights in material, other than the Work, that the Dedicator itself makes or makes available"*. If that program belongs to someone else, §2.7 also limits what the Dedicator can grant in it. (2) Whoever submits material on purpose, without stating otherwise, dedicates only the rights they hold in it; another person's rights in it are untouched (§2.7), and software that is only distributed alongside is not a Contribution. *(Corrected 2026-12-29: this said that the rightsholder decides; §1.9 does not ask whether the sender is one.)* (3) The duty is to say what the Dedication does **not** cover. It sets no term for that material, binds only the Dedicator who includes it, and *"imposes nothing upon You"* (§2.6). ACD-1.4: [§1.9](ACD-1.4.txt#L121-L128), [§2.6](ACD-1.4.txt#L168-L182), [§2.7](ACD-1.4.txt#L184-L188), [§5.2](ACD-1.4.txt#L314-L322), [§10.2](ACD-1.4.txt#L475-L478). What still counts against us on (2) and (3) is set out below the table |
| **OSD 10** Technology-neutral <a id="acd-osd-10-objection"></a>([full rationale](#acd-osd-10-rationale)) | §2.3 makes click-through unnecessary (no act of acceptance is needed) *(2026-11-27: matched to the ACD-1.4 text.)*, but §6 is written around a particular technology | §2.3 is the operative provision for OSD 10 and it removes the acceptance ritual entirely (ACD-1.4: [§2.3](ACD-1.4.txt#L149-L152), [§4.2](ACD-1.4.txt#L226-L232)). §6's subject matter is technological; its **effect** is a grant with no technological predicate. [OSD 10](https://opensource.org/osd) prohibits dependence on an individual technology or style of interface; its [annotations](https://opensource.org/definition-annotated) protect non-Web distribution and non-GUI operation. It does not require all assent procedures to be removed: approved [OSL-3.0](https://opensource.org/license/OSL-3.0) and [AFL-3.0](https://opensource.org/license/AFL-3.0) §9 require reasonable efforts in the circumstances to obtain recipients' express assent when copies are distributed or communicated. Removing acceptance entirely is ACD's design choice. Whether a warranty disclaimer binds a recipient who never assented remains a separate question that OSD 10 does not answer (`ACD-1.0.against.md` #321). On the lists, the OSD 10 question put to an AI licence by a participant who is not on the Committee concerned a condition triggered by training: Shuji Sado, chairman of Open Source Group Japan, `license-review` 2026-03-14, [*"AIAL-1.0 at least raises a substantial question under OSD #10, because its Transparency clause is triggered not only by redistribution, but also by use as input for further AI training."*](rounds/2004-to-2026-license-lists-rule-census-cited-observed-5of6.txt#L546-L549) (`ACD-1.0.review-readings-7.md` §1.473; it carries the weight of a participant, not of the Committee, whose one such record we found is on another point). §6 permits training (a Computational Use, §1.7) and names it only to permit it, and §10.1 attaches no condition to it. Against that: OSD 10 says *"No provision of the license"*, not "no condition", so a reviewer may still ask whether a clause that names a technology at all is predicated on it |

**A live reading of OSD 9 that bears on this submission (read at source, license-review 2026-08).**
In the OpenMDW review a participant argued that OSD 9 reaches further than the "same medium"
example: *"I don't think it's much of a stretch to think of **defensive termination provisions as
'restrictions'**"*, anchoring that in the history where Apache-2.0's patent-termination clause was
treated as a source of GPLv2 incompatibility, and in OSD 9's role in the SSPL discussion.

**Two things follow, and only the first is ours to claim.** Under ACD-1.4, permissions do not terminate under the Dedication (§10.4), and patent litigation does not make the patent licences terminable by the Dedicator under the Dedication (§8.2), so **whatever that reading decides, this
instrument has nothing in the class being argued about**. That is not a virtue claimed after the
fact —— it is the same design choice recorded as a **cost** in `against.md` #46, where a recipient
who sues the Dedicator keeps every permission. The second thing is what we must not say: **this
does not establish that ACD-1.4 satisfies OSD 9.** Our OSD 9 exposure, if any, is elsewhere ——
§5.2's covenants, the contribution rule and the duty to identify uncovered material (both §2.6) —— and it is argued in
the row above on its own terms. (§16.4's restriction on distributing a modified licence text under the ACD name or identifier is argued in
the OSD 4 row: it is about the licence text, not about other software. Until 2026-12-25 this sentence said that the OSD 9 row argued it, and it did not.) **The reading quoted here is one participant's position in a live
thread, not a settled rule**, and it is recorded because a submission that ignores how the criterion
is currently being argued is answering a question nobody is asking.

**What still counts against us under OSD 9** *(added 2026-12-25, replacing a table that had a heading and no rows)*:

- **Another approved licence draws the line that ACD-1.4 does not.** EPL-1.0 keeps out of its *Contributions* additions that [*"are separate modules of software distributed in conjunction with the Program under their own license agreement, and (ii) are not derivative works of the Program"*](rounds/2026-12-09-approved-licences-contributor-origin-on-behalf-spdx-snapshot.txt#L32). Under ACD-1.4 the sender of such a module has to say so. A person who sends a separate library in a pull request and says nothing has dedicated the rights they hold in it, patents included.
- **One reviewer's test is stricter than our answer.** McCoy Smith wrote in 2017 that a licence must not try to [*"dictate the license of software when that software does not exercise of any of the rights licensed"*](rounds/2017-09-license-review-license-zero-reciprocal-observed-15of22.txt#L739). A contributed separate work need not exercise any right in the Work. We answer that the Dedication reaches such a work only through a person who submits it, and only as to the rights that person holds; we have not put that to them.
- **ACD-1.4 does not ask whether the sender holds the rights** *(added 2026-12-29)*. Someone who sends another person's library in a pull request, with no notice of the library's own and no word about it, has made a Contribution under §1.9. The library's owner loses nothing (§2.7). The recipient is left without a specific warning (§§2.7 and 13.2 warn only in general): the duty in §2.6 to identify uncovered material starts only where the sender *"states otherwise"* or §1.9 excludes the material, and neither has happened. The sender also becomes a Dedicator as to it (§2.6), for whatever rights they hold, patents included. Under Apache-2.0 the same library is not a Contribution, because neither its owner nor someone the owner authorised sent it. No licence can stop a false or careless submission; what differs is that ACD-1.4 does not say that such material falls outside.
- **The duty to identify uncovered material is about accompanying software on its face,** and its *"imposes nothing upon You"* clashes with itself where the Dedicator is also You (the second paragraph of §3 above).
- **The later draft is wider here.** ACD-1.7 as drafted defines a Contribution as *"any material"* (its Section 1.11) and asks for a notice shown to the sender beforehand. This answer has to be matched to that text on the day the version to be submitted changes.

**Model output is the other place where OSD 9 has been raised, and there the text helps.** On `license-discuss` in December 2025 Pamela Chestek, writing about a licence that put terms on what a program produces, said that where the output is not a derivative work they [*"would consider a violation of OSD9 - but maybe not even then, at least not by the letter of OSD9, if the Output isn't software per se"*](rounds/2025-12-license-discuss-trpl-functional-output-observed.txt#L357-L359). ACD-1.4 puts no term on output: *"You owe nothing under this Dedication in respect of any of them"* (§6.4). That removes an objection; it is not a reason to approve.

**OSD 7 is a specific objection for which we have prepared an answer.** Section 10.2 permits
recipients to omit the notice, and the direct-grant provisions above explain why we consider the
criterion met. MIT-0 and 0BSD supply examples of approved texts without notice-retention duties;
the resulting evidentiary cost remains recorded as an adverse fact. This does not predict which
criterion a reviewer will question, or displace the other open issues in the bottleneck register.

#### 3b-i. The wide reading of OSD 5, applied

A criterion is a text, and the people who vote are still arguing about how wide some of them
are. On 2026-09-16 McCoy Smith read OSD 5 as reaching **asymmetry between roles**, not only
discrimination between persons and groups: a termination trigger firing only on claims
"against the Licensor" "puts Licensors & Licensees in different positions vis a vis patent
assertions, and therefore arguably violates OSD 5". The reading is contested — its author wrote
"arguably", the steward of the instrument in question answered that "Licensor is a role in the
license, not a person", and no committee or board has ruled on it. We had applied OSD 5 only in
its narrow sense, so we have now applied the wide one as well.

**What happened next** *(added 2026-12-24; this section had stopped at the steward's first answer)*. On
2026-09-22 Pamela Chestek called the steward's answer [*"quite troubling"*](rounds/2026-09-license-review-modelgo-duan-termination-revised-derivative-trigger-removed-observed.txt#L161) and also cited a published criterion for new licences, that no
term may [*"structurally put the licensor in a more favored position"*](rounds/2026-09-license-review-modelgo-duan-termination-revised-derivative-trigger-removed-observed.txt#L175): [*"This does put the licensor in a more favored position"*](rounds/2026-09-license-review-modelgo-duan-termination-revised-derivative-trigger-removed-observed.txt#L176). The next day the steward called
that criterion [*"directly relevant"*](rounds/2026-09-license-review-modelgo-duan-termination-revised-derivative-trigger-removed-observed.txt#L95), replaced the clause with one that applies
[*"regardless of who is sued"*](rounds/2026-09-license-review-modelgo-duan-termination-revised-derivative-trigger-removed-observed.txt#L145), and kept the view that the old one was not
[*"discrimination under OSD 5"*](rounds/2026-09-license-review-modelgo-duan-termination-revised-derivative-trigger-removed-observed.txt#L96). The steward added that this did not settle the criterion: [*"A condition can apply to all licensees and"*](rounds/2026-09-license-review-modelgo-duan-termination-revised-derivative-trigger-removed-observed.txt#L98) [*"still raise the question of whether it structurally favors the Licensor."*](rounds/2026-09-license-review-modelgo-duan-termination-revised-derivative-trigger-removed-observed.txt#L99), and that OSI may still need to assess the difference that remains, under the new wording, between a licensee and the Licensor. McCoy Smith answered that the change [*"may address what may be the"*](rounds/2026-09-license-review-modelgo-smith-revision-may-address-last-concern-observed.txt#L43) last concern. **For ACD this cuts both ways.** In our favour: the
fault was a trigger pointing one way, and ACD-1.4 has no trigger (§10.4). Against us: a submitter did
not get past the point by arguing that a role is not a person, so an answer of that shape will not
carry §16.4, where the Steward may do what no one else may, or §13 and §14, which protect the
Dedicator. For those the question is the criterion on favouring the licensor, and `REVIEWERS.md`
answers it there. No decision on that submission is known (its steward asked about the vote on 2026-10-25).

| Asymmetric provision | What it does one way | Under the wide reading |
| :-- | :-- | :-- |
| **§5.2** | The Dedicator covenants not to assert rights in technological measures that restrict access to or use of the Work, or invoke against You anti-circumvention law concerning such measures (and, to the fullest extent the law permits, authorises the circumvention, in a use the Dedication permits, of a measure applied by or on behalf of the Dedicator to a copy of the Work), not to impose collateral obligations in respect of the Work other than under trademark rights or rights in a name or for a payment You agreed to make for providing a copy or for a service that is not permission to use the Work, not to argue for a narrow construction, and, other than for a false statement or representation, not to assert its own rights of privacy, publicity or personality against a permitted use *(2026-11-27: matched to the ACD-1.4 text.)* | **The asymmetry runs against the grantor and in favour of every recipient equally.** No recipient is placed in a different position from any other, and the party disadvantaged is the one making the grant. *(Added 2026-12-25)* **The last paragraph of §5.2 limits this in the grantor's favour:** Section 5 does not reach the Dedicator's rights in material other than the Work, or the terms it sets on that material or on a service through which it runs the Work *"without providing a copy of the Work"*. A recipient was never bound by the covenants and may set such terms too (§§4.5, 10.1), so the limit puts the Dedicator where every recipient already is, not above; but a reviewer may read it as a reservation for the grantor (errata E67, E68) |
| **§11.3** | Places a false representation that the Dedicator authored, endorsed, approved, sponsored, or is associated with a work *(2026-11-27: matched to the ACD-1.4 text.)* outside the Dedication's reach | **Applies identically to every recipient.** It is a limit of reach, not a condition (§10.1 is unaffected); the Dedication does not make a false statement true |
| **§12.2** | The Dedicator covenants not to exercise, or authorise or assist anyone to exercise, Moral Rights in the Work against You or anyone who receives the Work from You, and consents to acts that would otherwise infringe them, in every jurisdiction | **Runs one way only, in the recipient's favour, and reaches downstream recipients as well.** Nobody is worse off than anybody else |
| **§13, §14** | The warranty disclaimer and the limit of liability protect the Dedicator only *(row added 2026-12-25; the table had listed only the provisions that cost the grantor something, and §16.4)* | **This one runs in the grantor's favour.** It treats every recipient alike, but a recipient who only passes the Work on gets no protection from it; that person may add a disclaimer of their own (§4.5), and one who applies the Dedication to changes of their own is protected as the Dedicator of those changes (§1.4, §16.3). Of the 62 OSI-approved licences of 1,500 words or more, 39 name distributors or modifiers in the disclaimer or the limit of liability (31 counted strictly) and ACD is with the 23 that do not ([`APPROVED-LICENCES-DISCLAIMER-PARTIES.md`](APPROVED-LICENCES-DISCLAIMER-PARTIES.md), a model's reading, 2026-12-17). It takes no permission away from anyone (§§10.1, 10.4), which is the ground of our answer; the full answer and its limits are in [`review-responses-clauses-2.md`](ACD-1.0.review-responses-clauses-2.md) |
| **§16.4** | A modified licence text may not be distributed under any name containing "Autonomous Commons Dedication" or any identifier containing "ACD-" followed by a digit, except by the Steward, whose exception reaches only a new version under a version number and identifier that no earlier text the Steward or a former Steward has published, other than a draft identified as such, has borne *(2026-11-27: matched to the ACD-1.4 text.)* | **The one difference in what a role may do, and it concerns the licence text as a document, not the Work** (§10.5, §16.6). The Steward may issue new versions, in the shape of GPL-3.0 §14; no one may make an existing identifier denote a different text, and no distributor of the Work is touched. ACD-1.0 had no Steward exception; it entered in 1.1 to close errata E14 (see below) |

*(2026-12-23: this table and the paragraphs below use ACD-1.4's clause numbers, because ACD-1.4 is the version to be submitted, and for ACD-1.4 the conclusion stands. The version to be submitted is planned to be ACD-1.8 (since 2026-12-28, agenda 199; 1.7 or 1.8 before that), built on ACD-1.6 through the 1.7 draft, and the table cannot be carried over by renumbering. ACD-1.6 has, besides the Steward exception, a second role-based difference: its Section 5.4(d) lets a Dedicator that receives a Contribution ask the person submitting it for a term about that Contribution, outside the covenant in its Section 5.1, unless the term restricts or imposes an obligation on use of the Work or of any Result. Its own change list calls this heavier for a contributor (item 1.5-13). Carlo Piana measured OSD 5 between kinds of copyright holder rather than between grantor and recipient (license-review, 2025-10-21, OSN-1.0: different treatment of Licensor and Contributor is potentially against #5). Where each row above goes in ACD-1.6, that difference, the lighter patent pairing for contributors in the last paragraph of its Section 2.3, and the grantor-favouring limits it adds are tabulated in `ACD-1.6-CHANGELIST-3.md`, section on OSD 5 read widely (issue 12382). This section is to be rewritten from that table on the day the version to be submitted changes.)*

**On §16.4**, three things are true at once. It concerns **the licence text as a document, not
the Work**: §10.5 and §16.6 say so in terms, so it places no person in a different position with
respect to the licensed work, which is what OSD 5 governs. There are **analogies, not
identical approved terms**: the [FSF’s FAQ](https://www.gnu.org/licenses/gpl-faq.html#ModifyGPL)
permits using GPL terms in a differently named licence subject to further requirements; the
[ASF’s FAQ](https://www.apache.org/foundation/license-faq.html#mod-license) describes permitted
reuse and naming of modified Apache licence texts. These are the stewards’ rules for the
licence documents, not proof that ACD’s substring test and Steward exception satisfy the OSD.
The [review process](https://opensource.org/licenses/review-process) expressly says earlier
approval of similar terms does not bind OSI. OSD 4 contemplates name restrictions of a
similar shape for a different subject, the modified **software**: a licence may require derived
works to carry a different name or version number. §16.4 names the licence **text**, which OSD 4
does not address; Bruce Perens, 2019-08-23, in a reply about trademark terms during the CAL review, not about the name of a licence text, wrote: [*"The last sentence of OSD #4
is specific to trademark and branding."*](rounds/2019-04-license-review-cal-approval-observed-32of61.txt#L342-L343) We cite OSD 4 for the idea, not as authority for §16.4
([`review-readings-7.md` §1.479](https://github.com/yutapr0117-design/portfolio/blob/76e30c3af72d0de86b0fc440c11ce67142094a2d/LICENSES/ACD-1.0.review-readings-7.md?plain=1#L69); corrected 2026-11-24 — this sentence had said that OSD 4 "expressly
contemplates" restrictions of this shape). **In ACD-1.0 there is no role-based difference at all**: §16.4 closes
the name and the identifier, for a modified text, to every distributor alike. **What remains, and we state it rather
than resolve it, belongs to the successor**: to close errata E14 (1.0 protects the name in general
but only the one identifier `ACD-1.0`), ACD-1.1, ACD-1.2, ACD-1.3 and ACD-1.4 (all frozen; ACD-1.4 remains the version to be submitted; from 2026-12-04 to 2026-12-25 this repository applied ACD-1.5, which rewrites ACD-1.4 in fewer words and carries the same rule; since 2026-12-25 this repository applies ACD-1.6, which keeps that rule in its Section 10.5; and the version to be submitted is planned to be a later version, ACD-1.8 since 2026-12-28) protect the whole `ACD-N` /
`ACD-N.N` family and let **the Steward alone** issue a modified text under it. *(2026-11-01: this sentence named only "ACD-1.1 and the 1.2 draft"; 1.2 and 1.3 have since been frozen with §16.4 and §16.5 unchanged, and 1.3 is the version applied here, so the Steward exception is now in the licence this repository uses.)* *(Later on 2026-11-01: the 1.4 draft now protects any identifier that begins with "ACD-" followed by a digit, and lets the Steward distribute a modified text under the name and such an identifier "only as a new version under a version number and identifier that no earlier text has borne". *(2026-11-02: the draft now adds ", other than a draft identified as such" after "no earlier text", because a successor drafted in public under its own number could otherwise never be finalised under it; a text labelled as a draft is the one text that may share a final version's identifier.)* The privilege that remains in 1.4 is the power to issue new versions, the shape of GPL-3.0 §14 ("The Free Software Foundation may publish revised and/or new versions"); it no longer includes changing what an existing identifier denotes, which 1.1 to 1.3 did not rule out. The criterion still applies to what remains.)* That is a *(2026-11-12: the 1.4 draft has changed again since the notes above. In the 1.4 draft, the name and the identifier are tested by "contains", regardless of case ("any name that contains "Autonomous Commons Dedication"" and "any identifier that contains "ACD-", regardless of case, followed by a digit"). In the 1.4 draft, the earlier texts that block a version number are those "the Steward or a former Steward has published". In the 1.4 draft, the limit on the Steward's exception is its own sentence, "That exception reaches only a new version under a version number and identifier that no earlier text … has borne". The wording that counts is the one in `ACD-1.4.txt` §16.4; these notes describe it only as it stood on their dates.)*
role-based difference on the face of the document, and a reviewer taking the wide reading at full
strength is entitled to ask about it. Our answer there is the subject-matter limit, not a denial
that the difference exists. *(Corrected 2026-09-24: this paragraph and the row above had
attributed 1.1's Steward exception to ACD-1.0, whose §16.4 has none — `against.md` #160.)*

**The closest decided case is the OVPL (2005). As we read it, the ground of that refusal reaches neither the Steward exception nor §2.6. One
sentence of the announcement describes a position like the Steward's, though, and until 2026-12-29 this passage left it out.** At its meeting of 2005-11-09 the
board passed a motion for Russell Nelson to draft a statement turning the Open Vendor Public License down
[*"for non-compliance with no-discrimination clause of OSD"*](rounds/2026-12-24-osi-board-minutes-2005-11-09-snapshot.txt#L52) (the same minutes also say that
[*"no quorum present so no motions passed"*](rounds/2026-12-24-osi-board-minutes-2005-11-09-snapshot.txt#L50)), and Nelson announced the decision on 2005-11-11. Under the OVPL
[*"there is forever one Original"*](rounds/1999-to-2026-license-lists-unread-threads-cited-observed-2of5.txt#L473) [*"Contributor who gets a license to any and all modifications."*](rounds/1999-to-2026-license-lists-unread-threads-cited-observed-2of5.txt#L474)
The announcement says that this [*"creates a situation that discriminates against parties who wish to make their own distribution"*](rounds/2026-12-29-osi-ovpl-decision-2005-original-contributor-snapshot.txt#L18)
[*"of OVPL-licensed code."*](rounds/2026-12-29-osi-ovpl-decision-2005-original-contributor-snapshot.txt#L19) It goes on:
[*"These parties can never be an "Original Contributor"."*](rounds/2026-12-29-osi-ovpl-decision-2005-original-contributor-snapshot.txt#L20)
[*"No matter how large their contribution, they will always be required to give their code back"*](rounds/2026-12-29-osi-ovpl-decision-2005-original-contributor-snapshot.txt#L21)
[*"to the Original Contributor."*](rounds/2026-12-29-osi-ovpl-decision-2005-original-contributor-snapshot.txt#L22)

A reviewer who remembers that case has two places in ACD-1.4 to look at. Nelson's reply of 2005-11-14 to questions from the submitter's side speaks to both. It is one director's answer, not the
board's statement.

- **Contributions (§2.6), the nearer comparison.** ACD also says what licence a contribution comes in under. Asked whether a licence that puts every contribution under a BSD-style licence would
  still discriminate, Nelson wrote [*"Probably not, because anybody could then do what they wanted with them."*](rounds/1999-to-2026-license-lists-unread-threads-cited-observed-2of5.txt#L479)
  That is the shape of §2.6: the contributor becomes a Dedicator, and what they give goes to every You (§§1.6, 4.1, 8.1), so the project owner, a fork and a stranger receive the same rights in it.
  The contributor can keep it out by saying so when submitting it, and a person who forks sends nothing back to anyone (§§10.1, 10.2). The text leaves to the project whether it asks a contributor for more
  (§2.6), as any licence without such a clause does.
- **The Steward (§§16.4, 16.5).** Asked about *"can never be"*, Nelson wrote:
  [*"It's not the existance of an Original Contributor. Many licenses name"*](rounds/1999-to-2026-license-lists-unread-threads-cited-observed-2of5.txt#L486)
  [*"one such. It's the rights granted to the contributor."*](rounds/1999-to-2026-license-lists-unread-threads-cited-observed-2of5.txt#L487) As Steward, a person receives no code, and no right in anyone's Work beyond what every
  You receives. The exception burdens nobody's distribution of the Work and asks nothing of contributors (§16.6); it concerns only who may issue a new text under the name.

**What stays against us.**

1. The words of the announcement fit the Steward: the role passes only if its holder assigns it (§16.5), so nobody earns it, however much they give to the text. No statement of the board says that a fixed role
   which concerns only the licence text would pass. Approved licences reserve new versions to one named holder ([`submission-reference.md`](ACD-1.0.submission-reference.md) §4b), which shows
   that the term is not new and not that it passes: they were approved before the present standards.
2. Opinions that a difference in rights is acceptable did not save the OVPL. Mark Radcliffe, whom the same minutes list as
   [General Counsel](rounds/2026-12-24-osi-board-minutes-2005-11-09-snapshot.txt#L20), had written on 2005-09-14
   [*"I agree that such differences in rights is not discrimination under the OSD."*](rounds/2026-12-29-osi-ovpl-decision-2005-original-contributor-snapshot.txt#L38)
   Bruce Perens (2005-04-11) had called the relationship asymmetrical [*"but not outside of Open Source"*](rounds/2026-12-29-osi-ovpl-decision-2005-original-contributor-snapshot.txt#L49), because a
   further grant to one party does not discriminate [*"if the parties to whom the rights are NOT granted"*](rounds/2026-12-29-osi-ovpl-decision-2005-original-contributor-snapshot.txt#L50)
   [*"are still getting sufficient rights for it to otherwise be considered an Open Source license."*](rounds/2026-12-29-osi-ovpl-decision-2005-original-contributor-snapshot.txt#L51)
   Lawrence Rosen thought that under the OSD of the day [*"the OVPL should be approved"*](rounds/2026-12-29-osi-ovpl-decision-2005-original-contributor-snapshot.txt#L43), and added
   [*"I don't like such special privileges in open source licenses"*](rounds/2026-12-29-osi-ovpl-decision-2005-original-contributor-snapshot.txt#L44). The board decided the other way, so we
   do not offer any of the three as support.
3. Pointing to an approved licence did not save it either. The submitter's side named the QPL, and Nelson answered: [*"What if we made a mistake *then*?"*](rounds/2026-12-29-osi-ovpl-decision-2005-original-contributor-snapshot.txt#L30)
   [*"Should we be required to make the same mistake forever on?"*](rounds/2026-12-29-osi-ovpl-decision-2005-original-contributor-snapshot.txt#L31)

Two remarks from the same years are about keeping a licence text fixed at all. Nelson, 2005-11-01:
[*"You cannot change a single word of a license without losing approval."*](rounds/2026-12-29-osi-ovpl-decision-2005-original-contributor-snapshot.txt#L54) Nelson called this no official position, but a restatement of things
the board had already voted on. Brian Behlendorf, 2004-11-07: [*"most Open Source licenses are themselves not subject to"*](rounds/2026-12-29-osi-ovpl-decision-2005-original-contributor-snapshot.txt#L59)
[*"modification without the consent of the author of the licenses."*](rounds/2026-12-29-osi-ovpl-decision-2005-original-contributor-snapshot.txt#L60) Neither is about reserving a name to one
person. Apart from the reply of 2005-11-14, the passages from the list are pieces returned by a fetch tool, not a byte copy; the reading is in `ACD-1.0.review-readings-4.md` §1.350 and §1.352.

**⚠ And the converse.** Under the wide reading this instrument is *unusually* well placed in the
vulnerable place — in respect of the Work it has no termination provision (§10.4: no permission
"terminates under it, for any reason") and a patent licence the Dedicator cannot terminate under it (§8.2), so there is no trigger
whose direction could be asymmetric. **But that immunity and a recorded weakness are the same
fact**: the absence of patent retaliation is listed as a cost at `against.md` #174. Being
unreachable by an objection is not the same as having made the better choice.

#### 3b-ii. "Every possible variation", applied (added 2026-12-26, issue 21613)

This is not a criterion of the Definition but the fifth of the OSI's
[standards for new licences](https://opensource.org/licenses/review-process), and it has decided a
submission. On 2026-02-20 the Board rejected IDCIYMI-1.0 [*"since it does not comply with the OSD in
every possible variation"*](rounds/2026-09-13-osi-board-meeting-minutes-2025-06-to-2026-06.txt#L51).
Its text had a space for the user's own words, marked [*"Add your note here"*](rounds/2004-to-2026-license-lists-rule-census-cited-observed-4of6.txt#L245), and Pamela
Chestek had written of that space that [*"Anything at all could be added here"*](rounds/2004-to-2026-license-lists-rule-census-cited-observed-4of6.txt#L300), "you cannot
use it for profit" being the one example given, and that neither this standard nor the one on ambiguous terms is met [*"where there is a possibility
that more terms"*](rounds/2004-to-2026-license-lists-rule-census-cited-observed-4of6.txt#L305) could be added.

**ACD-1.4 has no such space.** No clause is optional and none leaves a blank. The one blank is in the
example notice of §16.1, for the location of the text. Someone who edits the clauses themselves may not
distribute the result under the ACD name or an ACD identifier (§16.4).

**What an adopter can still do is write more in the notice**, "ACD-1.4, non-commercial use only" for
example. ACD-1.4 says what follows only where the addition is a request (§10.3) or a Reservation
(§16.2). For any other added term, two readings are open:

| Reading | What the recipient has | Is there a limit on use under the Dedication? |
|---|---|---|
| The notice applies the Dedication, and the addition does nothing: §10.1 imposes no condition, §2.2 permits the Dedicator to add none to a copy that has been made available, and §16.2 says the terms *"apply in full"* | Everything the Dedication gives | No |
| The addition makes it *"a narrower notice"* that *"assigns"* the material *"to other terms"* (§16.2), so the Dedication was not applied to it | Nothing under the Dedication | No; the material is not under it |

So in our reading, which is not a lawyer's, every notice that applies ACD-1.4 gives either the whole
Dedication or none of it, and none gives a Dedication with a field of use taken out. That is why we say
the standard is met for notices. The same holds for two other ways an application can differ: a part of a file left out by a
notice (§16.2), and a Dedicator who holds fewer rights (§1.4, §8.5). What differs is which material and
which rights are covered, not the terms. A contributor's statement under §2.6 is less certain, and is the second point below.

**What stays against us.**

- A recipient who sees "ACD-1.4, non-commercial use only" cannot tell from the text which reading
  holds, and the two differ by everything. Another standard says that ambiguity
  *"must not have a material effect"*, and Chestek's message of 2026-01-16 said that IDCIYMI-1.0, with its space for added words, did not meet that one either; a reviewer may say the same here. We have no
  answer in the words of ACD-1.4.
- **A contributor's statement that holds back only part is not provided for** *(added 2026-12-29; until then this section listed §2.6 among the
  cases that give all or nothing)*. Take "I submit this under ACD-1.4, but I give no patent licence". §2.6 says that the sender becomes a Dedicator
  *"unless they state otherwise at the time of submission"*, and does not say what happens when they state otherwise about one part. Three readings are open: the
  person dedicates nothing; the statement does nothing and they dedicate everything; or they dedicate everything except that part. The third is a
  Dedication with a piece taken out, which is the variation this standard asks about. For the first: §2.6 goes on
  to treat *"that material"*, where a person states otherwise, as something the Dedication does not cover, with no middle case. For the second: §16.2 says that the terms
  *"apply in full"*, and §15.1 prefers the reading that grants more, but both speak of the Dedication and not of what the sender said. The narrower-notice sentence in §16.2
  does not settle it either: it is about a notice that *"assigns"* material *"to other terms"*. We think the first reading is the best one, and the words do not say so. Apache-2.0 §5 has the same opening (*"Unless You explicitly state otherwise"*) and does not say either. It is row E116 of our errata ([`ACD-1.0.errata-2.md`](ACD-1.0.errata-2.md)); ACD-1.6 (Section 10.4) closes it on the first reading, saying that a statement withholding any part withholds all of it for that person.
- Chestek's sentence can be read more widely than the space in that text: any licence can be handed over with
  a line written beside it. Read that way MIT fails too, and we know of nobody who has said so; but that
  is our inference, not something the Committee has written.
- A right the author entrusted to a collecting society before applying the Dedication is outside it, and
  a recipient may be asked to pay the society (#341). The Dedication asks for no royalty, which is what OSD 1
  speaks of, but the recipient's position differs from one Work to another, and ACD-1.4 does not say so.

**The 1.7 draft settles the first point in words**: Section 10.2 says that *"a notice that adds terms to
this Dedication, or expresses anything Section 4.4 describes, puts nothing under other terms"*, so the
first reading holds, and only a notice that puts the material under other terms in place of the
Dedication keeps it out. A contributor's statement has its own rule (Section 10.4: withholding part
withholds all). ACD-1.4 is frozen, and a repair in a later text is no answer about ACD-1.4.

#### 3b-iii. The open questions recorded in ACD-1.4, set against the ten criteria (added 2026-12-28)

**Why this is asked.** Allison Randal of the OSI Board wrote in June 2018 that one of the two reasons the Board
asks for changes is a text that is [*"ambiguous, and while it might comply with the"*](rounds/2018-06-license-review-board-change-requests-and-unique-value-observed.txt#L32)
[*"OSD, it also might not, and so we can't approve it"*](rounds/2018-06-license-review-board-change-requests-and-unique-value-observed.txt#L33).
In February 2026 the Board rejected Project Tick GPL because [*"ambiguities in drafting make it impossible to determine whether or not it complies with the OSD"*](rounds/2026-09-13-osi-board-meeting-minutes-2025-06-to-2026-06.txt#L51).
The table covers sixteen [numbered entries](ACD-1.0.errata-2.md) and one [unnumbered question about service terms](ACD-1.0.errata.md#L26-L29).
These are seventeen questions about the frozen ACD-1.4 text. Some have more than two possible answers.

**What we found.** E89 is the one case where changing only the supplier of a copy could cost a recipient a right.
We argue against that reading below. E116 raises a different [OSD 7](https://opensource.org/osd) question. Could **every** recipient
need a separate licence? We cannot rule this out by comparing recipients with one another.

<a id="acd-e116-patch"></a>**E116. Keep the patch and the patent fixed.** A contributor submits an original, independently
runnable program for inclusion in a project. As in 3b-ii, the sender says on submission,
“I submit this under ACD-1.4, but I give no patent licence”.
The project wants to redistribute that file unchanged.
Assume it qualifies under [§1.9](ACD-1.4.txt#L121-L128), the sender owns the copyright and a patent that running the program
as submitted would infringe, and the sender has given no separate permission. No combination with project code is needed (unlike E95).
Read [§2.6](ACD-1.4.txt#L168-L182) three ways, as in [E116](ACD-1.0.errata-2.md#L73).

1. **Nothing from this sender.** Our preferred reading. The project cannot rely on ACD to distribute the patch.
   Under §2.6 a Dedicator who includes it must identify the exclusion. Identification supplies no permission. Other Dedicators' grants
   stand [independently](ACD-1.4.txt#L84-L89).
2. **The statement has no effect.** The sender gives both the [copyright licence](ACD-1.4.txt#L222-L232) and the
   [patent licence](ACD-1.4.txt#L388-L405). The recipient need sign [nothing further](ACD-1.4.txt#L149-L152).
3. **Only the patent licence is withheld.** The copyright licence still permits distribution, but
   [Covered Rights exclude patents](ACD-1.4.txt#L91-L100). Does the claim still count as one the patent sections *reach*? If scope is tested
   by the acts and claims described in §§8.1 and 8.4, the independent [§8.6 promise](ACD-1.4.txt#L435-L443) may still protect the user,
   and [§6.1](ACD-1.4.txt#L333-L336) separately permits Computational Use within that scope. If an actual grant is
   required, neither provision supplies patent protection here. [§8.3](ACD-1.4.txt#L407-L409) itself uses the disputed
   test. [§2.4](ACD-1.4.txt#L154-L157) separates the promises from the grants but does not define their scope.

[Chestek's objection on Mulan OWLs, 15 August 2023](rounds/2023-08-license-review-mulan-owl-chestek-patent-withholding-osd-6-7-8-observed.txt#L25-L43) bears on that last outcome.
If running the program requires fresh permission from the contributor, redistribution alone does not give the recipient freedom to run it. The contrary argument is that OSD 7 passes on rights already
attached to the program. The objection was not a ruling on ACD. Even on that narrower view, whether the project can
distribute the patch at all is material under [new licence standard 3](https://opensource.org/licenses/review-process).
Under standard 5, a partial grant allowed by §2.6 would itself have to meet the OSD. [ACD-1.6 §10.4](ACD-1.6.txt#L583-L592)
selects the first outcome for that sender. It does not settle the question for 1.4.

| Errata row | The reading that is worse for the recipient | Criterion it comes nearest to | Does that reading fail it? |
|---|---|---|---|
| **E89** §8.1, *"as made available by the Dedicator"* | The patent licence covers only a copy that came from the Dedicator | **OSD 7** | **Yes, if it were right.** See below |
| **E95** §8.1 with §2.6 | A contributor's patent that is infringed only when the patch is combined with the project is not licensed | OSD 7 | No. The gap is the same for every recipient, and no criterion names patents |
| **E106** §8.1 | A patent whose application was assigned away before grant, or the right that arises before grant, is not reached. The first follows from the words, since the Dedicator never owns that patent; only the second has two readings | OSD 7 | No, for the same reason. The Dedicator can license only what it holds |
| **E112** §8.1 with §2.8 | A company that absorbs the Dedicator does not license the patents it held on its own | OSD 7 | No, for the same reason |
| **E115** §1.5 with §8.1 | A registered design is neither surrendered nor licensed | OSD 3 and 7 | No for the drawing itself. Under the Dedicator’s Covered Rights, every recipient may modify and redistribute it (§§4.1–4.2) without further assent (§2.3). Making the depicted product is a different question. Even §5.1 may offer no protection if the design right falls under the [separate material exclusion](ACD-1.4.txt#L314-L322). A later buyer of the design alone may also dispute being bound (§2.8) |
| **E114** §1.9 with §2.6 | A patch that a machine wrote, with no human author, is not a *"work of authorship"*, so submitting it applies nothing and the submitter's own patent licence (§§8.1 and 8.4) is not given | OSD 7 | No, for the same reason as E95. The gap is the same for every recipient. ACD-1.4 names machine authorship in its preamble, so a reader may expect more of it |
| **E116** [§2.6](ACD-1.4.txt#L168-L182) | The sender withholds only the patent licence. The patch may be outside this sender's dedication, fully covered, or covered without that licence | OSD 7 | **Unresolved on the third reading.** Equal treatment does not tell us whether everyone needs a further licence. [Compare all three outcomes](#acd-e116-patch) |
| **E94** §4.2 | A *"derivative"* work is not an *"adaptation"*, the word §4.2 uses for passing it on | OSD 3 | No. §4.1 licenses all Covered Rights *"for any purpose whatsoever"*, and §4.2 only gives examples, *"without limitation"* |
| **E97** §4.5, *"Nothing here limits"* | None is worse for a recipient. The doubt is about a distributor who is also a Dedicator | OSD 1 and 7 | No |
| **E113** §§6.2 and 6.3 | The Dedicator may later add an opt-out signal without breaking a promise | OSD 6 | No. The permission in §6.1 stays, because §2.2 lets no further restriction be put on a copy already made available |
| **No number yet** §5, closing paragraph | The contract for the Dedicator's own paid service may tell the customer not to run, sell, or compete with a copy of the Work that the customer got elsewhere | OSD 1 and 6 | No. The licence itself carries no such limit: the permissions of §§4 and 8 stay on both readings, and so does every other person's. What would be lost is a promise about the Dedicator's separate contracts, which MIT and Apache-2.0 do not make at all. We think the words of §5.2(b) and §2.2 forbid the term, but a reviewer who looks for a ban on competing will stop here (added 2026-12-29) |
| **E107** §3.2 | A society to which the author had entrusted the right may still ask for payment. This is a point the text leaves undecided, not one that has two readings: §3.2 cannot surrender what the author no longer holds | OSD 1 | No. The Dedication asks for no fee. The recipient's position can still be worse, as 3b-ii says |
| **E96** §3.2 | None is worse for a recipient. The doubt is whether the Dedicator keeps claims for the past | OSD 1 | No |
| **E92** §1.2 | A performer's moral rights are not waived | OSD 3 | No. The text asks for nothing, and many approved licences do not mention moral rights |
| **E90** §16.2, **E108** §1.4 | Some material, or some person's rights, turn out not to be under the Dedication | None directly | No. What is not covered gives nothing, and what is covered carries the whole Dedication (3b-ii). The recipient may not know which |
| **E93** §1.4 | A person who publishes material in which no right subsists is a Dedicator to no extent, so the promise in §5.2(b) binds nobody and the disclaimers of §§13 and 14 protect nobody | None directly | No. No permission is lost; what is lost is a promise and a disclaimer. *"May hold"* answers most of it, because nobody can be sure that no right subsists anywhere |

**E89, the one that matters.** The phrase was meant to fix *which content* counts: what was in the Work when the
Dedicator released it. It can also be read to fix *who handed over the copy*. Pamela Chestek read a
similar phrase that way in October 2025, *"as delivered by the Licensor"*, and wrote that someone who took
the code from a mirror site [*"would not have the patent license. That's not acceptable"*](rounds/2025-10-license-review-orivex-chestek-as-delivered-by-and-non-binding-section-observed.txt#L45).
OSD 7 says that the rights must apply to everyone to whom the program is redistributed, without a further
licence. Under the second reading, §8.1 would not do that. Four things in ACD-1.4 point the other way:

- §8.1 grants the licence to *"You"*, and §1.6 makes that anyone who exercises a permission given here. Neither clause asks where the copy came from.
- In §8.1 the phrase follows *"subject matter contained in the Work"*. It describes the Work, not the person who receives it.
- §4.6 says that a later recipient *"is You in their own right"*.
- §8.4, the patent licence for Computational Use, leaves the phrase out and says so.

So we read ACD-1.4 as meeting OSD 7 here. We do not rest that on §15.1, the rule that the reading granting
more prevails: a former chair of the License Committee wrote that [*"Canons of contract interpretation do not save the day."*](rounds/2026-06-license-review-mutual-drafting-and-canons-observed.txt#L178)
ACD-1.4 is frozen, so the phrase stays in the text that would be submitted. ACD-1.5 and later texts drop it.

**What stays against us.**

- In August 2023 Chestek argued that the [*"express withholding of a patent license"*](rounds/2023-08-license-review-mulan-owl-chestek-patent-withholding-osd-6-7-8-observed.txt#L29) breaches OSD 6, 7 and 8. ACD-1.4 withholds nothing expressly: §8.3 says that it reserves no claim the licences reach. But a reviewer who holds that view may say that a gap left by unclear words has the same effect, and E95, E106, E112, E114 and E115 are such gaps. We know of no decision that says so, or that says the opposite.
- This inventory is open. Count numbered questions, not table rows (E90 and E108 share one), and include the unnumbered service question separately.
- This is a reading by AI models. No lawyer has checked it, and whether an ambiguity stops approval is for the Board.

#### 3b-iv. Six defects that later versions brought into ACD-1.4, set against the same criteria (added 2026-12-29)

**Why this is a separate list.** The table in 3b-iii is drawn from the errata. A defect in words that
ACD-1.0 does not have is recorded elsewhere, in a [self-audit](ACD-1.1-SELF-AUDIT.md) written in
Japanese. Four of its entries are mentioned one at a time on other English pages, but the table did not say that six more stand in the version prepared for submission. The Board's
reason in 3b-iii, that a text whose compliance cannot be determined is not approved, applies to them in the same way.

**What we found.** On our reading, none of the six takes from a recipient a freedom that the Definition asks for, even
when it is read the worse way. The licence of §4.1 and the permission of §6.1 stand on every reading. But the six are not
harmless: three of them cost the person who dedicates or contributes, and that is a reason not to use the text.

| Self-audit entry, and the words | The worse reading | Who bears it | Criterion it comes nearest to | Does that reading fail it? |
|---|---|---|---|---|
| **3zd** (from 1.4) §11.4, [*"It reaches nothing else"*](ACD-1.4.txt#L521) | §5.2 also permits getting round a technical lock the Dedicator put on a copy of the Work. That is not a covenant, so §11.4 seems to deny it | Recipient | OSD 3 | No. §11.1 says that nothing in Section 11 *"reduces what any other Section of this Dedication gives"*, and §5.2(a) promises not to assert the lock |
| **3ze** (from 1.4) the last sentence of §4.5, and §10.1, [*"other than in Your capacity as a Dedicator"*](ACD-1.4.txt#L472-L473) | Someone who buys the rights and also uses the Work is not named in either exception, so may claim to be free to impose terms that §5.2(b) forbids the Dedicator to impose | Recipient, against a later owner | OSD 1 and 7 | No. §2.8 says that a transferee *"takes subject to it to that extent"*, and the permissions already given are neither withdrawn (§2.2) nor ended (§10.4). What would be weaker is a promise about the new owner's contracts |
| **3zf** (from 1.2) §5.1, a claim [*"that treats as wrongful"*](ACD-1.4.txt#L272) a permitted use | The Dedicator of a testing tool has promised not to sue someone who attacks the Dedicator's own server with it | Dedicator | None | No. The recipient is promised more, not less |
| **3zg** (from 1.4) §1.9, [*"a repository or forum, in either case offering the Work with a notice of this Dedication"*](ACD-1.4.txt#L123-L124) | An MIT project holds one ACD file with its notice. Someone who sends that project a patch to that file, thinking in MIT terms, becomes a Dedicator without noticing, patents included | Contributor | OSD 1 and 9 | No. It reaches only what was sent in for the ACD file, not the MIT project's own code, and it takes no use of the Work away |
| **3zh** (from 1.2) §5.2(d), [*"in respect of any use of the Work"*](ACD-1.4.txt#L301) | The Work is a tool that makes pictures or voices. The Dedicator has promised not to sue over a fake of themselves made with it, though their likeness is not in the Work | Dedicator | None | No, for the reason given at 3zf. A fake that states a falsehood is outside the promise (§11.3) |
| **3zj** (from 1.1 and 1.4) §2.6, [*"imposes nothing upon You"*](ACD-1.4.txt#L177), and §15.1 | Where one person is both Dedicator and You, the promise to mark material that the Dedication does not cover seems to bind that person and not to | Recipient, who may not learn what is not covered | None directly | No. What is not covered gives nothing, and what is covered carries the whole Dedication (3b-ii) |

**What stays against us.**

- **§15.1 makes three of them worse.** It prefers the reading that grants more to You. For 3zf, 3zg and 3zh that is the reading that costs the Dedicator or the contributor.
- **3zg resembles an objection already made to another licence on OSI's review list.** In April 2014 Gervase Markham asked about UPL whether [*"a one-line patch"*](rounds/2014-04-to-2015-02-license-review-upl-cited-observed-1of3.txt#L443) would freely license the contributor's or an employer's patents in a much larger product, and Henrik Ingo named [*"the surprise element"*](rounds/2014-04-to-2015-02-license-review-upl-cited-observed-2of3.txt#L322). There the surprise was a separate file that a developer would not think to check; here the notice is in the file being patched, which is easier to see but does not say that a patch gives a patent licence. UPL narrowed its grant before it was approved ([`against-2.md`](ACD-1.0.against-2.md) #313). ACD-1.4 is not narrowed; the way out is to state otherwise when sending the patch (§2.6) or to mark it as not a Contribution (§1.9). [`ADOPTING.md`](ADOPTING.md) tells projects under other licences to state their terms for patches, which helps only where a project does so.
- **For 3zf and 3zh there is no answer in the words of ACD-1.4.** Many laws do not let someone give up in advance a claim for deliberate harm, but that is the law's limit, not the text's, and no lawyer has checked how far it goes.
- ACD-1.5 closed 3zd to 3zh and ACD-1.6 closed 3zj. ACD-1.4 is frozen, so none of that answers for ACD-1.4.
- The six are what we have found, and an AI model did the sorting. If a reviewer holds that a promise the drafter did not intend is itself a drafting fault, all six count, whatever the last column says.

### 3c. The OSI's own list of common reasons for rejection, item by item

**Source, read 2026-09-07**: `https://opensource.org/licenses/common-reasons-for-rejection-of-licenses`,
linked from the review-process page. It names five patterns. Each is answered from the text.

| Reason OSI publishes | Submission target: [ACD-1.4](ACD-1.4.txt) |
|---|---|
| **"An express statement that no patent license is granted"** — fails OSD 6, 7 and 8; a licence that says nothing about patents *may* be acceptable if the grant can be read as implied | **The opposite.** §8.1 grants an express, irrevocable, worldwide patent licence, and §8.4 is a separate grant *"in its own right and not a clarification of Section 8.1"* that reaches computational use, models and outputs where the infringing feature results from the content of the Work. §8.2 states there is no retaliation provision and that the absence *"follows from the structure of this Dedication rather than from a policy preference expressed here"*. *(2026-11-27: matched to the ACD-1.4 text.)* The published rule distinguishes an express refusal from silence that may permit an implied grant. ACD makes express grants, but their actual scope still needs assessment; the rule is not a requirement that every acceptable licence expressly name patents |
| **Badgeware** — requiring a trademark to be displayed; fails OSD 3 and 10 | **Not present.** §10.2 states You need not give attribution or reproduce any notice. §11.1 grants no trademark rights, and §11.2 leaves nominative reference unrestricted, including naming the Dedicator to state truthfully who made the Work (the absence of any requirement to name is §10.2's) *(2026-11-29: matched to the ACD-1.4 text.)* *(2026-11-02: this cell said §11.2 "disclaims any requirement to use a name"; §11.2 permits naming, and the absence of any requirement is §10.2's)* |
| **Non-commercial and ethical clauses** — restrict where, why and how; fails OSD 6 | **Not present.** §4.3 states the licence is not conditioned on who You are or what You use the Work for. §10.1 imposes no condition, obligation, restriction or requirement upon You in respect of the Work, other than in Your capacity as a Dedicator *(2026-11-27: matched to the ACD-1.4 text.)* |
| **Conditional licensing** — "variable outcomes like BUSL that delay availability of full software freedom"; SISSL-style condition-selected *approved* licences have been approved | **Not present, and the nearby-sounding structure is different.** §3 (dedication) and §4 (licence) are not alternatives selected by a condition: §4.4 grants §4 **independently of §3, and not as a fallback for it**, whether or not §3 is effective, so §4 operates either way and the recipient is not required to determine whether §3 is effective (ACD-1.0's §4.4 said the licence does not depend on §3 being ineffective). The instrument does not schedule a later conversion to a different licence or select a grant according to a recipient condition. Section 10.4 states that no permission granted by the Dedication terminates under it, for any reason, and that **in respect of the Work** it contains no termination or revival provision. That is not a statement that legal effects never change: rights the Dedicator comes to hold later are included (§1.5, §8.1), rights expire, and mandatory law is a separate matter. **A reviewer may still raise this** — the relevant distinction is the absence of a timed or condition-selected licence switch, not legal effects invariant over time |
| **Phone-home provisions** — require interaction with a specific organisation, website or API; fails OSD 5, sometimes 8 and 10 | **Not present.** There is no interaction requirement in respect of the Work (other than in a recipient's capacity as a Dedicator); §10.1 and §10.2 exclude the category *(2026-12-23, issue 12428: what this answer does not say.)* ACD-1.4 does not forbid, as an act, a Dedicator from shipping a Work that contacts a server and stops working when told to: §2.2 says only that *"Nothing in this Dedication permits the Dedicator … to impose any further term, condition, or restriction"*, and §5.2(b) reaches *"an obligation"* imposed by *"collateral means"*, not code inside the Work. What ACD-1.4 removes is the legal force: no permission *"terminates under it, for any reason"* (§10.4); the Dedicator may not *"assert rights in respect of any technological measure"* or invoke circumvention law against You (§5.2(a)); circumvention of a measure *"applied at any time"* is authorised (§5.2, closing paragraph); and removing the code is a modification §4.2 permits. MIT, BSD and Apache-2.0 likewise contain no promise by the licensor not to ship such code; the published reason concerns licences that require interaction. The harm the page names — that the software cannot be used should the contact entity cease operation — is answered only by the recipient's freedom to remove the code. ACD-1.6 states the effect expressly (Section 7.1), and whether its Section 5.1 (*"any other collateral means"*, now with *"restriction"*) also forbids the act is a split reading (`ACD-1.1-SELF-AUDIT.md` §3za) |

**Why this section exists.** Until 2026-09-07 this dossier had never read this page, although it is
two clicks from the process page a reviewer cited that morning and is 1,822 characters long
(`against.md` #98). Four of the five are clean by construction — an instrument that imposes no
conditions cannot impose *those* conditions — but **the first is not a negative result at all**: it
is the OSI distinguishing an express refusal to grant patents from a permission that may carry an implied grant. Section 8 supplies express grants to assess on their terms; their presence does not decide approval.

**The first reason has a wider form, and two sentences of ours meet it (added 2026-12-26, issue 21601).** The published reason is about a statement that *no* patent licence is granted. McCoy Smith, whom OSI's blog names as chair of the License Committee in November 2026, put it more broadly in January 2023, before holding that role, on another submission (MAPOD4D): [*"Given that I believe it is the policy of OSI to deny approval of licenses that purport to disclaim grants of at least patent licenses (expressly and impliedly), this also seems a fatal flaw"*](rounds/2023-01-license-review-mapod4d-smith-policy-deny-patent-disclaim-observed.txt#L59-L59). The sentence goes on: [*"although this could be corrected with a proper disclaimer (or removal of the disclaimer)"*](rounds/2023-01-license-review-mapod4d-smith-policy-deny-patent-disclaim-observed.txt#L59-L59). The clause under review read [*"Any right not specifically expressed in this license is not granted to the licensee."*](rounds/2023-01-license-review-mapod4d-piana-other-rights-not-granted-observed.txt#L54-L54) Until this date the dossier read Smith's sentence only as support for having a patent grant. Its words *"(expressly and impliedly)"* also reach a sentence that closes *implied* licences, and we have one in each text:

| Text | The sentence | What the same text grants first |
|---|---|---|
| [ACD-1.4](ACD-1.4.txt), the version to be submitted | §11.4: *"It reaches nothing else, save that the covenants in Section 5 are promises about the Dedicator's own conduct and are not limited by this sentence."* | §8.1 and §8.4 grant patent licences in words; §8.6 adds a promise not to assert the same claims |
| [ACD-1.7 draft](ACD-1.7-DRAFT.txt) | ACD-1.7 draft §6.1: *"This Dedication gives no patent licence by implication beyond what its words give"* | §2.3 grants the patent licence; §2.5(b) adds the promise. ACD-1.7 draft §6.1 goes on: *"It nevertheless excludes no licence that the law implies from the Dedicator's own supply of the Work or anything else."* |

**Our answer.** (1) By Carlo Piana's account in that thread MAPOD4D did not mention patents, so as to patents its sentence left the recipient with nothing, and Piana asked: [*"Can I later go after my licensees under the patent regime if they use the software to compete against me?"*](rounds/2023-01-license-review-mapod4d-piana-other-rights-not-granted-observed.txt#L56-L56) Under ACD-1.4 the Dedicator may not, for an act §8.1 or §8.4 describes and a claim either of them reaches (§8.6). (2) An approved licence has the same sentence, and Smith submitted it. BSD+Patent grants a patent licence and then says: [*"Except as expressly stated above, no rights or licenses from any copyright holder or contributor is granted under this license, whether expressly, by implication, estoppel or otherwise."*](rounds/2017-03-license-review-bsd-patent-smith-brackets-removed-hereafter-acquired-observed.txt#L43-L43) (the submitted text of 2017-03-14; the [approved text](rounds/2026-12-24-approved-licences-upl-blueoak-bsd-2-clause-patent-full-text-spdx-snapshot.txt#L113-L113) has the same words, and its approval was [announced on 2017-04-05](rounds/2017-04-and-2019-08-license-lists-bsd-patent-approval-and-cc0-disposition-observed.txt#L16-L17)). EPL-2.0 Section 7 has [the same kind of sentence](rounds/2026-12-05-approved-licences-transfer-covenant-beneficiary-spdx-snapshot.txt#L61-L61). We therefore read the 2023 sentence as aimed at a licence that withholds patents, and not at one that grants them and then marks where the grant ends.

**What this does not settle, at the same weight.** (i) That reading is ours; Smith has not said it, and *"impliedly"* is Smith's word. (ii) A claim outside §8.1 and §8.4 stays with the Dedicator, for example one infringed only by a feature the recipient added. There ACD-1.4 says that nothing more is given, where MIT or BSD would say nothing and leave room to argue. (iii) BSD+Patent and EPL-2.0 are licences. ACD also surrenders copyright, and Bruce Perens wrote of CC0 in 2012 that a patent disclaimer beside an abandonment may not add up to estoppel ([`ACD-1.0.review-readings-6.md`](ACD-1.0.review-readings-6.md) §1.466); ACD-1.4 answers that with an express grant, which helps only as far as the grant reaches. (iv) Only ACD-1.7 says that a licence the law implies from the Dedicator's own supply is left alone; ACD-1.4 does not, and is frozen. (v) One approved precedent does not bind the committee, and MAPOD4D never reached a decision: its submitter stopped answering ([minutes of 2023-05-19](rounds/2026-12-23-osi-board-minutes-2023-05-19-snapshot.txt#L40-L40)). Why the sentence is there at all is answered in [`ACD-1.0.review-responses-clauses.md`](ACD-1.0.review-responses-clauses.md), under the question on §11.4.

**The same person asked for the first reason to be a fixed rule, and said what the rule would leave open (added 2026-12-27, issue 21730).** On 2023-08-15, in the review of the Mulan licences, McCoy Smith agreed [*"that licenses that disclaim patent grants are not approvable"*](rounds/2023-08-license-review-mulan-owl-smith-content-patent-observed.txt#L24), called it *"the lesson of CC"*, and wrote that OSI should state it [*"as a hard-and-fast rule about approvable licenses"*](rounds/2023-08-license-review-mulan-owl-smith-content-patent-observed.txt#L24). The message goes on to a case that such a rule does not decide: whether a licence that [*"doesn't disclaim patent licenses but doesn't articulate any express patent license is approvable (at least, going forward)"*](rounds/2023-08-license-review-mulan-owl-smith-content-patent-observed.txt#L24).

| What a text says about patents | In that message | ACD-1.4 |
|---|---|---|
| It refuses them | Not approvable | It has no such refusal, and §8.3 says that *"Nothing in this Dedication, as to those acts, reserves, preserves, or leaves unaffected any patent claim they reach"*. The sentence that closes §11.4 is discussed just above |
| It is silent | Open, and *"probably also should be addressed"* | It is not silent |
| It grants them in words | Not questioned | §8.1 and §8.4 grant, and §8.6 adds a promise not to assert |

So if OSI came to require an express patent licence, ACD-1.4 would not have to change to have one. CC0 stopped at the first row. A dedication with only a copyright licence beside it would stand in the second.

**What this does not give us, at the same weight.** (i) **Silence still passes, and the example is Smith's own submission.** Eight days later Smith submitted the Unicode License v3 for the Unicode Consortium. The [text the committee recommended](rounds/2017-11-license-review-unicode-data-files-observed-3of3.txt#L252-L291) does not contain the word *patent*, and the Board approved it on [2023-11-17](rounds/2017-11-license-review-unicode-data-files-observed-3of3.txt#L184-L186). It revised a text already on the list, and the rationale says that none of the changes affect the rights granted. An express grant is therefore not something approval has needed, and it is not by itself a reason to approve one more licence (B10). (ii) We have found no later statement by OSI that adopts the rule asked for there or settles the question left open. The published reason, in the table above, still says that silence may be acceptable. (iii) Smith wrote as one participant; OSI's blog names Smith as chair three years later. The same message doubts that a licence for content is unapprovable, and a month later the Board declined the Mulan licences as open culture licences (§3d). (iv) The message is about whether a patent grant is there, not how far it goes. It says nothing for or against §8.4, which reaches models and outputs.

### 3d. Subject matter: why this is a software licence and where the overlap with an open-culture licence lies

**The decision this answers.** On 15 September 2023 the OSI Board declined the four Mulan Open
Works Licenses. The recommendation carried to the Board did not find any Open Source Definition
failure. It reads: [*"Resolved that it is the opinion of the OSI that the licenses, **as open
culture licenses, are not appropriate for OSI approval**."*](rounds/2023-02-license-review-mulanowl-open-works-observed-3of11.txt#L122-L123) The rationale quotes the licences'
own definition — *"a written work, a musical work, a fine art work, an architecture work, a
photographic work, **an audiovisual work**, a graphic work, and a model work"* — and concludes
that *"open culture licenses are outside the purview of the Open Source Initiative."*

**The overlap, stated before it is found.** ACD-1.4 §1.3 (§1.2 in 1.0): *"'Work' means the material to which the
Dedicator has applied this Dedication, in any medium and in any form,
including source code, object code, documentation, data, metadata, **audiovisual material**, and
any collection or compilation of these."* (1.0 also had *"in whole or in part"*, removed in 1.4 to close errata E61.) One of the words the 2023 rationale names appears in our
definition.

**Where the committee's chair and two others on the list drew the line, before the committee's recommendation.** Pamela Chestek, chairing the License Committee, on
10 August 2023: *"the OSI is not in the practice of approving licenses that are not
software-specific. ... Sometimes an OSI license will **cross over into data or hardware when tied
to software**, but not a license altogether unrelated to software."* Carlo Piana, 5 July 2023:
[*"In general, all the licenses should be rejected for not being (Open Source) software licenses."*](rounds/2023-02-license-review-mulanowl-open-works-observed-2of11.txt#L698-L698)（Piana 氏は個人の資格で、理事会に上がったときの票を約束せずに書き、結論を暫定的と断り、特許除外への指摘は BY と BY-SA の二版に、ソフトウェア向けかという指摘は全版に向けた。2023-08-17 の通では、内容のライセンスだから承認できないのではなく、ごく広く一般的なものを除き、一般にソフトウェアに当てるのに向かないからだと書いた（`ACD-1.0.review-readings-13.md` §1.595））
Josh Berkus, 1 March 2023: *"OSI has not previously approved content licenses. ... That doesn't mean that we might not do it in the future, just that it would be an
organizational policy change and therefore not a routine license approval."*
**Not everyone on the thread agreed.** Chestek's message ended by asking whether anyone disagreed, and on 15 August 2023 Chestek called the response on the list
*"somewhat equivocal"*. The same day McCoy Smith wrote *"I'm not sure I agree that a "content" license is not approvable"*: unless such a license
expressly says that it must not or cannot be used for software, Smith saw *"no reason why it shouldn't be approved if it could be used with software equally with content."*

**Why we say this falls on the near side of that line, and what is our reading rather than theirs.**
The Mulan definition does not name software, though its list is open too (the words before the ones quoted above are
*"including but not limited to"*), and the submitter wrote that the licences *"can be used for software (but not suggested)"*; §1.3 begins with source code and object code, the
preamble's first sentence is *"Software and the works that surround it"*, and the work the
instrument is applied to is a software repository. Chestek's carve-out — a licence that crosses
over into data *when tied to software* — describes that shape. **But that is our reading of them
sentence, not a ruling, and the risk is not structural: it is that §1.3, read on its own, is hard
to distinguish from the definition that was declined.**

**Why we have not narrowed §1.3, stated as a cost rather than a defence.** The gap this instrument
claims is about material that is trained on and produced by machines: datasets (§1.3 names data and metadata) are in that enumeration, and model weights and
outputs are reached through §1.7, §6.4 and §8.4. *(2026-11-29: matched to the ACD-1.4 text.)* The words *"audiovisual material"* are an example in §1.3's non-exhaustive list: the definition
first reaches material in any medium and form. Removing that example alone would not exclude such
material or establish software-specific scope. An actual narrowing would require changing the
operative definition and checking its effect on the intended uses. **The current definition stays
broad, and we carry the subject-matter objection on that basis.**
**The cost is real and is not cured by saying so:** a reviewer may conclude, as the Board did in
2023, that the subject matter places the instrument outside the OSI's purview, and nothing in this
section prevents that conclusion.

**The Committee has given its reason for reviewing one family of hardware licences (added 2026-11-07).** The reason was given for those three licences, which it recommended in the Special Purpose category; it was not stated as a general rule. Its rationale for CERN-OHL in 2021 reads:
*"Although software is not the primary use case for the license, and the licenses include some unusual
terminology that make the licenses more difficult to interpret, they are written such that they can be
used for software, so they are appropriate for the OSI's review."* §1.3 names source code and object
code, and this text is applied to a software repository. These facts support examining its use for
software; they do not by themselves show that every operative provision is usable for software or
settle the boundary described in Mulan. §16.3 also permits use beyond this repository. Three limits: §1.3 is wider than
CERN's [*"designs that includes both hardware and software"*](rounds/2021-01-09-license-review-cern-ohl-committee-rationale-observed.txt#L59-L60), the statement predates the 2023 refusal, and
being appropriate for review is not approval.

**OSI's Executive Director wrote in 2024 about the documents OSI was likely to be asked to approve for open source AI works**: these documents [*"may apply, not just to copyrighted software,
but to non-software artifacts like datasets, documentation, and model parameters"*](rounds/2024-09-01-license-review-maffulli-ai-terms-observed.txt#L18-L20), and the chair of the Committee
said [*"the documents may assure the necessary rights through the use of legal mechanisms other than a license"*](rounds/2024-09-10-license-review-chestek-other-mechanisms-observed.txt#L39-L41)
(`license-review`, 2024-09-01 and 2024-09-10). That was said of OSAID terms, and it is not a published rule. The first message also asked the list [*"Do you believe that this group should be the one to review the new documents, or should a separate group be created for it?"*](rounds/2024-09-01-license-review-maffulli-ai-terms-observed.txt#L28-L29); the second says that the OSI [*"expects the review process will function as the software license approval currently does, through submission"*](rounds/2024-09-10-license-review-chestek-other-mechanisms-observed.txt#L28-L30).

**Which of these answers would survive a change of version (added 2026-12-26, issue 21599).** Everything above is
about ACD-1.4, the version to be submitted. The text drafted to follow it, ACD-1.7, has no preamble and no list of
kinds of material in its definition of the Work, and the word *software* does not occur in it (twice in 1.4, both in
the preamble). If that version, or one built on it, is submitted instead:

- **No longer available:** that the definition begins with source code and object code, and that the first sentence
  speaks of software. The 2023 rationale quoted a definition with no software in it; on the words alone, that
  difference from the Mulan licences would be gone.
- **No longer needed:** the paragraph on *audiovisual material*. The word the 2023 rationale also used is gone.
- **Still true:** the work the text is applied to is a software repository, and the 2021 CERN-OHL rationale looked at whether those licences
  were written so that they could be used for software; it says nothing about whether the word has to appear. The draft's Section 2.2 licenses use
  in source and object code and names reverse engineering; its Section 1.8 counts object code compiled from the Work as a
  copy of it; its Section 10.2 deals with notices in comments and file names.
- **Precedent:** the MirOS Licence, approved in 2008, was submitted with the choice to
  [*"use the term ?work? instead of ?software?"*](rounds/2008-07-to-09-license-review-miros-licence-approval-observed.txt#L44-L44)
  stated as a design goal (the question marks are quotation marks lost in the archive). It is a short permission in the BSD form, so it shows that the word is not required, not
  that a long text about machine learning will be read as generously.

The kinds of material covered are the same in both texts; what changes is how much a reviewer has to infer. Rewrite this section from the
list above on the day the version changes. The counts, and why the words went, are in
[`ACD-OSI-BOTTLENECKS-B15.md`](ACD-OSI-BOTTLENECKS-B15.md) (entry of 2026-12-26, in Japanese).

### 3e. Pre-flight: would the FSF and Debian accept it as well? (2026-11-15)

**Why this section exists.** Simon Phipps, then on the OSI board, `license-review` 2017-10-25: *"Seems to me
any license that is approved by only one of {OSI, FSF, Debian} is an indicator of an unaddressed issue. So,
simply as an exercise of reflection, asking if one's license will be approved by all is a great pre-flight
check."* ([`review-readings-2.md` §1.229](https://github.com/yutapr0117-design/portfolio/blob/76e30c3af72d0de86b0fc440c11ce67142094a2d/LICENSES/ACD-1.0.review-readings-2.md?plain=1#L197)). Neither the FSF nor Debian has looked at ACD. **What follows is our
own reading of ACD-1.4 against their published tests, not their assessment**, and it should be
weighed as such. Clause numbers are those of ACD-1.4. The table was first written on the 1.4 draft on 2026-11-15 and 16; on 2026-11-23 every clause and quotation it cites was checked again against the frozen text and holds there. The FSF's positions are taken from its licence list
(`https://www.gnu.org/licenses/license-list.html`, read on 2026-11-15 and again on 2026-11-16 with the owner's
permission to fetch from gnu.org). The entries for CC0, the Unlicense and *Public Domain*, and the Debian Wiki's public-domain note, are quoted below from `rounds/2026-11-16-fsf-license-list-and-debian-dfsg-public-domain-snapshot.txt` (portfolio-2f): the fetch tool's verbatim quotes, not a byte copy of the page, and to be re-fetched before anything relies on the exact wording. The 0BSD and Expat0 (MIT-0) entries were added to the same file later the same day and are quoted from it too.

| Test | What it asks | ACD-1.4 |
|---|---|---|
| FSF freedom 0 | Run the program for any purpose | §4.1 *"for any purpose whatsoever"*; §4.3 excludes conditions on field of use and on the user |
| FSF freedoms 1 and 3 | Study and change it; distribute changed versions; access to source is a precondition | §4.2 includes study, adaptation and distribution *"in source form, in object form, or in any other form"*. Section 10.2 imposes no source-delivery duty on You. To assess freedoms 1 and 3 for an actual release, identify the source recipients can obtain and modify. The permission in §4.2 alone cannot establish that they have access |
| FSF freedom 2 | Redistribute copies | §4.2, §4.5 |
| FSF: the stated reason it does not recommend CC0 for software | The list: [*"For works of software it is not recommended, as CC0 has a term expressly stating it does not grant you"*](rounds/2026-11-16-fsf-license-list-and-debian-dfsg-public-domain-snapshot.txt#L30) *"any patent licenses."*, and [*"If the developer is refusing users patent licenses, the program is in effect a trap for users"*](rounds/2026-11-16-fsf-license-list-and-debian-dfsg-public-domain-snapshot.txt#L34) | ACD contains express patent grants (§§8.1, 8.4) and a covenant (§8.6), so the stated objection to an express refusal does not carry over on that ground. For a particular implementation, identify the claim and the act covered. Section 8.5 limits the grants to claims the Dedicator owns or controls and gives no assurance about third-party claims |
| FSF: what it says of 0BSD | The list says that if someone removes the notices from the program, *"it is not possible to safely rely on the license and users might even face liability."* It recommends that developers choose a licence that requires notices to be kept, *"because of the confusion and antisocial effect that is the result of the 0BSD License."* It applies the same comments to MIT-0. It also accepts 0BSD as a free software licence compatible with the GPL, and sees no reason to avoid software already released under it as long as the notices are still there (paraphrased, except the two quotations; [fetched passages](rounds/2026-11-16-fsf-license-list-and-debian-dfsg-public-domain-snapshot.txt)) | **Applies to ACD as much as to 0BSD.** §10.2 lets a recipient drop every notice. §2.3 holds that a recipient has every permission without knowing of the Dedication, and §16.2 makes an identifier sufficient notice for material to which a Dedicator has applied the Dedication, but neither establishes the provenance of an unmarked copy. A recipient might match it against an identifiable upstream release carrying the notice. That evidence can support reliance without making preservation of the notice a condition (`against.md` #41, #326) |
| FSF: what "public domain" is | The FSF distinguishes public-domain status from a licence and describes CC0 and the Unlicense as dedications with additional permission. Its [Unlicense entry](https://www.gnu.org/licenses/license-list.html#Unlicense) calls the latter an *"additional lax license that helps cover any cases where the dedication is inadequate"*. | **The additional permission is relevant; the wording does not establish a common failure condition.** CC0 §3 expressly makes its licence contingent on waiver failure. The [Unlicense text](https://opensource.org/license/unlicense) instead states permission to copy, modify and distribute without an express dedication-failure condition; the FSF's description of what that permission helps with does not add one. ACD-1.4 §4.4 expressly states that §4 is independent of §3. That express drafting is the distinction we can show, not a demonstrated absence of permission under the Unlicense wherever its dedication works. *(2026-11-30: the FSF's description checked in the official search index; direct retrieval timed out.)* |
| FSF: GPL compatibility | No condition that the GPL forbids adding | ACD imposes no condition on You in respect of the Work, other than in Your capacity as a Dedicator (§10.1), and §4.5 lets a distributor apply any terms, including the GPL, except that a Dedicator may not impose on its own material what §5 forbids *(2026-11-29: matched to the ACD-1.4 text.)* |
| DFSG 1–3 | Free redistribution; source; derived works under the same terms allowed | Section 4.2 permits sale and redistribution. For a binary package, verify access to the source separately (§10.2 imposes no duty to supply it). A modifier may distribute changes under the same terms (§§4.5, 16.3), while recipients retain the original grant for upstream material (§4.6) |
| DFSG 4 | Integrity of the author's source code (a licence may require patches) | A maintainer may distribute modified source directly under §4.2. No separate patch file or change notice is required (§10.2). The naming rules for modified licence documents (§16.4) do not attach to the program (§16.6) |
| DFSG 5–6 | No discrimination against persons, groups or fields | §4.3 |
| DFSG 7 | Rights apply to all to whom the program is redistributed | A recipient exercising a permission qualifies as You (§1.6) even after redistribution through a mirror. Added terms cannot narrow the Dedicator’s existing grant (§4.6), and no separate act of acceptance is needed (§2.3) |
| DFSG 8 | Not specific to Debian | A recipient who extracts a separable tool from a Debian package retains the grant for that part (§§2.1, 4.6). Exercising it outside Debian requires no new notice of adoption. Section 16.3 separately permits others to adopt ACD for material in which they hold or may hold rights |
| DFSG 9 | Must not contaminate other software | A separately licensed utility can travel on the same medium. Section 10.2 imposes no requirement to license anything under ACD or other terms, and §4.5 permits distribution of a collection under terms of the distributor’s choice, subject to its final sentence. Section 12.3 separately limits the moral-rights covenant and consent to the Work |
| Debian practice (desert island, dissident, tentacles-of-evil tests) | No obligation to send changes, to identify oneself, or that can be altered by a licensor later | §10.1 imposes nothing in respect of the Work (other than in Your capacity as a Dedicator) and §10.2 lists what You need not do; §2.2 makes the Dedication irrevocable and says that nothing in it permits the Dedicator to impose later terms on copies made available; the promise not to impose them by collateral means (other than under trademark rights or rights in a name, or for an agreed payment for a copy or a service that is not permission) is §5.2(b) *(2026-11-27: matched to the ACD-1.4 text.)* |

**Where we expect a question rather than a refusal.** (1) The FSF discourages new licences that duplicate
existing ones; whether it would treat ACD as a new licence or as a public-domain dedication with a patent grant
is not ours to predict (`ACD-OSI-BOTTLENECKS-B10.md` H1-g). (2) Debian's reviewers have asked of dedications
whether the surrender works where the author's country does not recognise it; ACD answers with §4 (an
independent licence, §4.4, granted *"not as a fallback"*), where CC0 answers with a fallback licence. *(2026-11-29: matched to the ACD-1.4 text.)* The Debian Wiki's licence page says *"Generally, a CC0-style PD dedication is viewed as sufficient for all jurisdictions, and can satisfy the DFSG "* *"if source is available."* (`rounds/2026-11-16-fsf-license-list-and-debian-dfsg-public-domain-snapshot.txt`); it is a wiki FAQ, not Debian's policy text, and it does not name ACD. (3) §6.2 and §6.3, on
reservations for text and data mining, have no counterpart in either test and would be read as statements, not
conditions.

**⚠ Converse.** The pre-flight cuts against us if it is run by them rather than by us: Phipps's test treats a
licence approved by only one of the three as a sign of trouble, and if the FSF or Debian were to reach a
different answer on any row above, that answer would itself be an adverse fact (`against.md` #328). A
self-assessment is also the kind of statement that a reviewer may discount as the drafter's view of its own
text.

**The step after a self-assessment is to ask them.** Mozilla did so while MPL 2.0 was still a draft, about a year before its formal submission: Luis Villa,
for Mozilla, `license-review` 2010-11, [*"Just as we're asking OSI, we're also asking FSF to be on
their lists of Libre and compatible licenses, and have spoken with them to that end."*](rounds/2010-11-license-review-mpl2-s11-villa-fsf-too-observed.txt#L43-L45) (`review-readings-2.md`
§1.235). Asking the FSF's licensing team and `debian-legal` in parallel answers the discount above with their
view rather than ours. Under the moderators' notice (register B14) the owner, not the AI, would send those
questions.

**Added 2026-11-16 — a lead to the FSF's own record, not the FSF's words.** Mike Linksvayer, who said in the message to be then working at Creative Commons, on `license-discuss` 2011-08-08: [*"The exception that proves the rule is the CC0 public domain dedication, which is GPL-compatible and with the FSF we recently recommended for software if public domain is the intention."*](rounds/2011-08-license-discuss-dual-licence-linksvayer-cc0-fsf-observed.txt#L49-L52) ([`review-readings-2.md` §1.253](https://github.com/yutapr0117-design/portfolio/blob/76e30c3af72d0de86b0fc440c11ce67142094a2d/LICENSES/ACD-1.0.review-readings-2.md?plain=1#L594), portfolio-2f). This is Linksvayer mentioning a joint recommendation by CC and the FSF in a list discussion, not a statement issued by CC; the FSF's own statement of 2011, and what it said later about CC0's patent exclusion, are still to be read from FSF sources before the self-check above relies on them. **Checked against the list on 2026-11-16**: the FSF's current entry for CC0 says (in the fetch tool's summary, not word for word) that it does not recommend CC0 for software because CC0 expressly grants no patent licences. If the 2011 joint recommendation happened as Linksvayer described it, the FSF's position has since moved on CC0 for software, and the reason it gives is the one ACD's §8 answers.

### 3f. The same pre-flight for Fedora: would it accept code under ACD-1.4? (added 2026-12-30, issue 23140)

**Why Fedora has a section of its own.** OSI's review page gives
[*"approval of the license by Debian, the FSF or the Fedora Project"*](rounds/2026-09-14-osi-normative-pages-snapshot.txt#L28)
as an example of helpful information, and §3e covers only the first two. Fedora also matters more to
our argument than the others: its 2022 decision to stop accepting CC0 for code is the clearest harm we can point to when asked
why another text is needed ([`objection-map.md`](ACD-1.0.objection-map.md) O50). A reviewer can fairly ask
whether the project we cite would accept ours.

**The short answer: as far as we know, nobody at Fedora has looked at it. On the one ground Fedora gave for dropping CC0, ACD-1.4 is on
the other side of the line. On the general test Fedora keeps the judgement to itself, and we cannot say how it would come out.**
This is our own reading, not Fedora's. The passages are from Fedora's licence documentation and data as
fetched on 2026-11-07 ([copy](rounds/2022-07-fedora-legal-cc0-classification-observed.txt)); that copy holds some passages and not the whole page.

| What Fedora says | ACD-1.4 | Our reading |
|---|---|---|
| The 2022 reason, as LWN prints it: [*"licenses that preclude any form of patent licensing or patent forbearance cannot be considered FOSS"*](rounds/2022-07-fedora-legal-cc0-classification-observed.txt#L7) | It licenses patent claims (§§8.1, 8.4) and promises not to assert them (§8.6) | **On the right side.** One sentence needs reading to the end: §1.5 says that Covered Rights [*"exclude patent rights, which Section 8 addresses"*](ACD-1.4.txt#L91-L104). Someone looking for CC0's exclusion may stop at the first three words |
| Fedora asks whether a licence [*"provides software freedom"*](rounds/2022-07-fedora-legal-cc0-classification-observed.txt#L224) without [*"burdens on users' exercise of its permissions"*](rounds/2022-07-fedora-legal-cc0-classification-observed.txt#L225-L226) that depart from community norms | No condition on You in respect of the Work, other than in Your capacity as a Dedicator (§10.1) | **No burden that we can find.** The norms are Fedora's to judge, and it calls them *"evolving"* |
| All code in Fedora [*"must be governed by an _allowed_ license"*](rounds/2022-07-fedora-legal-cc0-classification-observed.txt#L230-L231) | It is not on Fedora's list | **Not met today.** A package under ACD-1.4 could not go in until Fedora had classified it |
| Dedications to the public domain | §3 surrenders, §4 licenses independently (§4.4) | **The form is no bar.** The Unlicense and [Fedora's own public-domain entry](rounds/2022-07-fedora-legal-cc0-classification-observed.txt#L115) are `allowed` |
| A trademark exclusion | §11.1 grants no trademark right | **No bar.** The same exclusion in CC0 is called [*"nonproblematic from a FOSS licensing norms standpoint"*](rounds/2022-07-fedora-legal-cc0-classification-observed.txt#L41) in the press report of the announcement |
| Content, which for Fedora includes [*"machine learning model files containing trained parameters"*](rounds/2022-07-fedora-legal-cc0-classification-observed.txt#L248), may be under a licence that gives no patent licence | §8.4 gives one for models | **More than Fedora asks for.** For model files this criterion gives §8.4 no support |

**What stays against us.**

- **Fedora's decision does not show that a text like ours is needed.** Asked what to use in place of CC0, Richard Fontana named
  [MIT-0](rounds/2022-07-fedora-legal-cc0-classification-observed.txt#L27-L29), which says nothing about patents. The word in the criterion is *"preclude"*, and silence does not preclude
  ([`against.md`](ACD-1.0.against-2.md) #290). ACD-1.4 clears a bar that approved licences already clear.
- **OSI approval would not carry Fedora with it.** CERN-OHL-P-2.0 is approved by OSI, and Fedora's data lists it as
  [`allowed-content`](rounds/2022-07-fedora-legal-cc0-classification-observed.txt#L210-L213), not for code. The two bodies do differ.
- **A classification can change.** Fedora writes that its treatment of a licence [*"may change as"*](rounds/2022-07-fedora-legal-cc0-classification-observed.txt#L266) community
  standards evolve. CC0 itself went from `allowed` to content only.
- **The patent licence reaches only what the Dedicator can give without breaching a duty to someone else or paying them** (§8.5). A packager cannot tell from the
  text whether a given author holds any claim, or one that they cannot license.
- **There is no package to classify.** As we understand it, Fedora looks at a licence when a contributor brings it with something meant for Fedora
  ([`OSI-APPROVAL-PLAN.md`](OSI-APPROVAL-PLAN.md) §3.6, in Japanese). No project uses ACD-1.4 now, so that door is closed until one does.

**How to use this.** State that Fedora has not reviewed ACD. Cite the 2022 decision for what it shows: a widely used text was
dropped for code because it withheld patents. Do not cite it as Fedora's support for this one.
