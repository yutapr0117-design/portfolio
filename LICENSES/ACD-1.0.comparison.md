---
file: LICENSES/ACD-1.0.comparison.md
audience: ai, human (提出者), 監査人, 採用検討者, 第三者全般
last-updated: 2026-12-30
canonical-ref: LICENSES/ACD-1.0.txt (凍結中の本文・唯一の権威) / docs/architecture/acd-license-rationale.md (§2 に無条件系との比較と 0BSD/Apache 逐条差分) / LICENSES/ACD-1.0.review-responses.md (総論の想定問答・索引)
---

# ACD-1.0 — ライセンス族ごとの比較（「なぜ既存のあれではないのか」への答え）

> **この文書の "I" は誰か（2026-11-25）**: 英語の引用ブロックの一人称は、AI のモデル（Claude）が書いた想定の声で、オーナー（横井雄太）の言葉ではない。リストへ送る文でもない —— 投稿と返信は、オーナーが自分の言葉で書く（B14・`REVISION-PROTOCOL.md` ゲート 0）。**In English:** where a quoted block below says "I", an AI model wrote it as a possible line of answer. It is not the steward speaking, and it is not text to be sent to a list.

```
本書の役割 : 「X で足りるのでは」への答えを**族ごと**に置く
既にある比較 : docs/architecture/acd-license-rationale.md §2
             —— 無条件系 (CC0 / Unlicense / MIT-0 / 0BSD / WTFPL / PDDL) と
                Apache-2.0・MIT/BSD・CC-BY との 6 列比較、および
                0BSD / Apache-2.0 との**逐条差分**
本書が足すもの : 最も近い族との細かい比較と、族をまたぐ判断基準。遠い 4 族 (copyleft 系 /
                AI 用途制限系 / source-available 系 / データ系) は 2026-12-25 に
                ACD-1.0.comparison-families.md へ移した
本書の性質 : 非規範。齟齬があれば本文が勝つ
```

## 0. なぜ族ごとに分けるのか

「なぜ新しいライセンスが要るのか」への答えは、相手が**どの族を念頭に置いているか**で変わる。

- 無条件系を念頭に置く人 → 「条件ゼロなら 0BSD で足りるのでは」
- copyleft を念頭に置く人 → 「なぜ共有を要求しないのか」（**価値観の問い**）
- AI 用途制限系を念頭に置く人 → 「AI に触れるライセンスは制限のためのものでは」（**誤読**）
- source-available を念頭に置く人 → 「これも open source ではない類か」（**分類の誤り**）
- データ系を念頭に置く人 → 「データなら ODbL / CDLA では」

**同じ答えを繰り返すと噛み合わない。** 族ごとに答えを用意する。

---

## 1. 無条件系 —— **最も近い承認済みライセンスとの比較（この文書の主題）**

OSI が新規ライセンスの提出者に求めるのは、**最も近い承認済みライセンスとの比較**である。
以下がその節にあたる。他の族（copyleft / AI 用途制限 / source-available / データ）は、
承認済みではないか、そもそも「条件を課さない」という性質を共有しないので、比較としては
副次的である。**この節が最も厚くあるべきで、以前はここが最も薄かった。**

> **English:**
>
> **The nearest OSI-approved licences.** MIT-0 and 0BSD are the closest by effect: both are
> permissive grants with the notice condition removed, so like ACD-1.4 they ask nothing of a
> recipient (ACD-1.4 §10.1 excepts a recipient who is also a Dedicator). The Unlicense is the closest by *form*: it combines a public-domain dedication
> with a broad permission paragraph, approved in 2020 on a legacy request. That permission is not
> expressly conditioned on the dedication failing ([text](https://opensource.org/license/unlicense)).
> The FSF's licence list describes it as an *"additional lax license that helps cover any cases
> where the dedication is inadequate"* (`submission-osd.md`); that is the FSF's account of its
> purpose, while the Unlicense's own words attach no such condition. CC0 is the closest by *intent* but is
> not approved — Creative Commons withdrew it from review in 2012 over its express exclusion
> of patent rights.
>
> | | Conditions on You | Express patent grant | ML / TDM addressed | Reservation signals | Rights may not subsist | Moral rights | Binds successors |
> |---|---|---|---|---|---|---|---|
> | **MIT-0** | none | no | no | no | no | no | no |
> | **0BSD** | none | no | no | no | no | no | no |
> | **Unlicense** | none | no (silent) | no | no | dedication form only | no | the dedication only (*"to the detriment of our heirs and successors"*) |
> | **CC0** (not approved) | none | **expressly excluded** | no | no | dedication form only | waiver (§2); fallback licence and residual non-assertion (§3), each on its stated terms; moral rights are included in §1(ii) | the waiver only (*"to the detriment of Affirmer's heirs and successors"*) |
> | **Apache-2.0** | redistribution duties (section 4); specified patent litigation ends the patent licences for that Work (section 3); accepting additional warranty or liability obligations while redistributing requires acting for oneself and indemnifying Contributors (section 9) ([text](https://www.apache.org/licenses/LICENSE-2.0)) | yes, limited to claims necessarily infringed | no | no | no | no | no |
> | **ACD-1.4** (to be submitted) | none in respect of the Work, other than as a Dedicator (§10.1) | yes: the Work (§8.1), and computational use, models and outputs where the infringing feature results from the content of the Work (§8.4) | yes, affirmatively (§6.1), for the Dedicator's own rights and patent claims | declines to make one (§6.2) and withdraws any it made (§6.3) | permissions do not depend on whether a right subsists (§§9.2–9.3) | waiver (§12.1); covenant and consent in every jurisdiction (§12.2); none of these for false attribution (§12.5) | the whole Dedication (§2.8), and the moral-rights covenant and consent (§12.4), to the fullest extent the law permits |
>
> *(2026-12-26: the last row is now ACD-1.4's. Until then it was ACD-1.0's, and it differed from the text to be submitted in three places. In 1.0 the moral-rights covenant applied only where the waiver could not (1.0 §12.2); the row did not give the limit that 1.4 §8.4 puts on the patent grant; and it said "none" for conditions without the exception in 1.4 §10.1. The first makes ACD-1.4 look wider than the old row, the other two narrower.)*
>
> **CC0 moral-rights comparison, corrected 2026-11-30.** [CC0 1.0 §§1–3](https://creativecommons.org/publicdomain/zero/1.0/legalcode.en) include moral rights among Copyright and Related Rights. The text attempts a waiver, grants a fallback licence to the extent that waiver is judged invalid or ineffective, and affirms non-exercise of residual rights and associated claims contrary to its stated purpose if part of the licence is also judged invalid or ineffective. Describing only the waiver omitted those mechanisms. This does not establish that non-waivable moral rights can be licensed, or that the affirmation is effective, in any particular jurisdiction.
>
> **What ACD-1.4 adds, stated as narrowly as it can be.** Four differences relevant to this use case: a patent
> grant that names computational use, models and outputs, for claims whose infringing feature results from the content of the Work (§8.4); an affirmative statement about
> machine learning and text-and-data-mining, including a refusal to make a reservation (§6); a
> construction that does not assume any right subsists in the first place (§9); and provisions that
> follow the rights when they change hands, for the licence, the patent grant and the
> machine-learning statement and not only for the dedication (§2.8; the Unlicense and CC0 already say their
> dedication binds heirs and successors). These four points explain the comparison with MIT-0 and 0BSD. The table also identifies separate provisions on moral rights (§12); the four points do not exhaust the textual differences. Moral rights are not offered as a reason of their own: a shorter no-notice licence built around them, PMP-SBsSL 1.1, has been in review since 2026-12-15 ([`ACD-1.0.submission-reference.md`](ACD-1.0.submission-reference.md) 1f sets the two side by side), and the approved EUPL already waives them.
>
> **When the approved alternatives are the better choice — which is most of the time.** If the
> work is ordinary software, if the author holds no patents, if no text-and-data-mining opt-out
> regime is in play, and if authorship is not in doubt, then **MIT-0 or 0BSD is the better
> licence**, and this submission says so plainly. They are shorter, they are approved, licence
> scanners recognise them, and a reader's legal team has seen them before. ACD earns its
> existence only in the narrow band where those four assumptions fail together — which is not where most projects sit.
> This repository applies ACD (its LICENSE names the version) to demonstrate the choice; that does
> not show §8.4 matters to an implementation, which would need a claim the Dedicator owns or controls, an act it would cover, and an
> infringing feature that results from the content of the Work.
>
> **The nearest on the patent side (added 2026-12-24; section numbers are ACD-1.4's).** The table above leaves out the three approved licences that a reviewer is likely to name first if the question is patents: UPL-1.0, BlueOak-1.0.0 and BSD-2-Clause-Patent. All three are permissive and grant patents expressly, and each asks for a notice; BlueOak-1.0.0 also asks the recipient to agree to its rules. Their clauses are set side by side in [`ACD-1.0.submission-reference.md`](ACD-1.0.submission-reference.md) §2, with CERN-OHL-P-2.0, whose grant comes nearest to reaching a model. **Where they give more than ACD-1.4:** BlueOak's patent grant covers everything done *"with this software"* and has no causal limit, so a claim on a training technique that the recipient chose is inside it, while §8.4 reaches a claim only where the infringing feature results, in whole or in part, from the content of the Work. BSD-2-Clause-Patent names a contribution combined with the work it was added to, a case ACD-1.4 does not name (errata E95). A UPL licensor may be able to list a model among its Larger Works. **What is left, stated narrowly,** is two things together: no condition on a recipient in respect of the Work, other than as a Dedicator (§10.1), and a grant that names models and outputs (§8.4). For the act of training alone, the patent grant shows no advantage for ACD ([`ACD-1.0.gap-measurements.md`](ACD-1.0.gap-measurements.md) §1.135, in Japanese). **An author who holds patents, wants an express grant and does not mind a notice should use one of these three**, after checking that its grant reaches what will be shipped (a model or an output alone, for example). A reviewer who thinks one notice is not a burden worth a new licence has answered the question against us, and that is a fair answer. No lawyer has checked this reading.
>
> **Whose list covers the model? (ACD-1.4 and UPL-1.0, 2026-12-30)** Compare two sellers in
> alternative cases. Each obtains software S under UPL with the same `lrgrwrks.txt`
> naming model M and complies with the notice rule. Assume M qualifies as software,
> the licensor D contributed S to M, and D alone owns
> a patent claim covering sale of M but not S on its own. Keep the model, claim and
> sellers' acts fixed. Only the origin of the entry differs.
>
> - **D included M.** The [UPL grant](rounds/2026-12-24-approved-licences-upl-blueoak-bsd-2-clause-patent-full-text-spdx-snapshot.txt#L23-L29)
>   reaches sale of the listed Larger Work on those assumptions. UPL can suffice.
> - **A redistributor added M without D's authority.** D's own designation did not cover M.
>   Under [Oracle's UPL FAQ, question 9](https://oss.oracle.com/licenses/upl/), editing
>   the list cannot enlarge another licensor's grant. The redistributor can sublicense
>   only rights it has. The identical file alone does not establish permission from D.
>
> Check the designation that accompanied **D's** grant. It may already cover later
> versions. [Fontana's 2014 review question](rounds/2014-04-to-2015-02-license-review-upl-cited-observed-1of3.txt#L509-L515)
> concerned how a named project could evolve, a different issue from who added its name.
>
> Now suppose D instead dedicated S under ACD-1.4. Take M to be a distinct model
> resulting from [Computational Use](ACD-1.4.txt#L109-L115) of S, not a feature added
> to S. If S teaches the infringing feature, [§§8.4–8.6](ACD-1.4.txt#L411-L443) cover
> the sale without a list, subject to D’s ownership or control. Conversely, if the feature
> comes entirely from elsewhere and S neither teaches nor embodies it, §8.4 does not
> reach that claim. The first UPL case can still cover the sale. Neither comparison
> decides whether training alone counts as contributing S to M under UPL.
>
> **The cost of another entry in this category, in the terms the list itself uses.** On
> 2026-08-07 a solo author brought another public-domain-equivalent instrument to
> `license-discuss`. Rob Landley's reply put the category argument in a frame this document had
> not used: public-domain-equivalent licences are, on their understanding, **the only fungible
> category** — they do not require the licence text to be carried into derived works, so code
> from differently-licensed sources combines without listing each and without "the stuttering
> problem" — and 0BSD is in that category, in wide use, and authored under by Google, Microsoft
> and Facebook. Their question to the newcomer was *"could you explain why you're doing another
> one?"* (individual capacity, not an OSI position).
>
> **ACD-1.0 is fungible in exactly that sense, and so is ACD-1.4 (the version to be submitted, whose words the next sentence uses); this is checkable rather than argued.** §10.2
> states a recipient need not give attribution or reproduce any notice; §4.3 attaches no condition to the licence and §10.1 imposes none
> upon You in respect of the Work, other than in Your capacity as a Dedicator. *(2026-11-29: matched to the ACD-1.4 text.)* So code under ACD combines into a 0BSD project and the reverse without carrying an ACD notice:
> there is no ACD notice-retention step in either direction. Comparing components, checking which
> rights were dedicated, and documenting third-party terms can still take work, and this
> comparison has not measured that cost. **That is the honest answer to "why another one": not that
> it is better in the category, but that no ACD notice-retention step is added**. That does
> not measure the cost of admitting another licence or resolve the substantive comparison above. *(2026-11-30: this said the two
> costs a new licence usually imposes, compatibility analysis and notice bookkeeping, were near zero;
> only the notice step is shown by the text.)*
>
> **The absence of a notice requirement cuts both ways.** If no ACD notice must be carried
> when combining material, then an author who wants ACD-1.4's four properties for *their own*
> work is well served, but a *downstream* project gains little from the licence's presence in the
> world that it could not obtain by asking that author directly. Fungibility lowers the cost of
> another entry; it does not by itself create a benefit. Low lock-in does not work the same way for
> the adopter: §4.5 lets anyone distribute the Work or an adaptation on other terms (though not a
> Dedicator, to impose on its own material what §5 forbids), but for a copy
> already made available §2.2 permits the Dedicator neither to withdraw the Dedication nor to impose further terms, so a later choice leaves the earlier
> grant in place, and adopting ACD is not cheap to reverse. *(2026-11-30: this said until then that
> anyone who later regrets choosing ACD can relicense outward freely, which made adopting it cheap to
> reverse; that was wrong as to the copies already released.)*
>
> **Does a hosted user get a patent licence? (ACD-1.4, 2026-12-31)** Suppose running
> a sole author's program necessarily infringes that author's patent absent a licence.
> A host obtains the unmodified program and complies with the applicable licence.
> Its automated system runs the program on a customer's behalf and returns only
> a number. Assume the customer's own use would otherwise infringe, the customer
> obtains no copy even through an agent, and no separate or implied licence applies.
>
> - **ACD-1.4.** [§8.1](ACD-1.4.txt#L388-L395) covers use of the supplied algorithm.
>   [§1.6](ACD-1.4.txt#L102-L107) gives the system's permission equally to the
>   operator and the customer it acts for. [§2.3](ACD-1.4.txt#L149-L152) requires
>   no acceptance. Buying a number alone does not establish that the system
>   acted on the buyer's behalf.
> - **[UPL-1.0](rounds/2026-12-24-approved-licences-upl-blueoak-bsd-2-clause-patent-full-text-spdx-snapshot.txt#L23-L33).**
>   The host qualifies for the grant covering unmodified Software. The customer
>   lacks the copy specified for a direct grant. If the host actually sublicenses
>   the use, UPL can suffice. No Larger Work designation is needed.
> - **Blue Oak.** If the customer agrees to the [rules](rounds/2026-12-24-approved-licences-upl-blueoak-bsd-2-clause-patent-full-text-spdx-snapshot.txt#L50-L55),
>   the [patent grant](rounds/2026-12-24-approved-licences-upl-blueoak-bsd-2-clause-patent-full-text-spdx-snapshot.txt#L81-L83)
>   can cover that use without receipt of a copy. Sending only the number triggers
>   no [notice to the customer](rounds/2026-12-24-approved-licences-upl-blueoak-bsd-2-clause-patent-full-text-spdx-snapshot.txt#L64-L69).
> - **[BSD+Patent](rounds/2026-12-24-approved-licences-upl-blueoak-bsd-2-clause-patent-full-text-spdx-snapshot.txt#L101-L111).**
>   The author's contribution is the whole program. The grant goes to
>   those receiving **rights**, without expressly requiring receipt of a copy.
>   If the permission to use in binary form already includes the remote user,
>   this licence too can suffice. It does not expressly pair operator and customer.
>
> If only the host needs permission, all three alternatives can work. If the
> customer needs its own grant, §1.6 expressly identifies both parties without
> requiring a copy, a sublicense or agreement. That clarity alone proves neither
> a unique outcome nor demand for a new licence. It gives no right to service.
>
> **The lasting cost of an approval decision (discussion recorded 2026-09-15).** The absence
> of a notice-retention step does not establish that admitting an entry costs little. The
> discussion below adds a different consideration: removing an approved entry. Richard Fontana,
> `license-review` 2026-09-11: *"The OSI does not currently have a process for de-listing
> licenses ... there are actually worse licenses on the OSI-approved list."* Carlo Piana,
> 2026-09-14, replying to Preston Maness and declining to open the question: *"We have discussed
> internally many times and for the time being we defaulted to not take any action, even though
> revising ALL the approved licenses (which we have done recently), some approved licenses,
> fortunately some seldom if at all used, leave licensing experts scratching their heads as to how
> the heck..."* **A list that has no current process for
> removing entries, and whose approved licences were recently re-read, may have a reason to be
> slower at the door** (our inference; neither message says so)**.** So the honest answer
> to "why another one" must account for the lasting effect of admission as well as its
> unmeasured review cost. The participants' account supports the difficulty of removal at that
> time; it does not establish that admitting this licence would be inexpensive. The discussion does not establish what a future board will do, nor
> what reviewing ACD would cost. Neither speaker was
> addressing ACD-1.0 (`review-outcomes.md` §1.88, `against.md` #146).
>
> **The proliferation question is therefore not "is ACD different?"** — it demonstrably is,
> in the four respects above. It is "**is that difference worth another licence in the world?**"
> That is a judgement for the list, and the honest position is that the answer is not obviously
> yes. What can be said is that the gap is real on the measure the dossier recorded —
> no approved licence closes it (the 141 non-deprecated OSI-approved texts in SPDX License List
> 3.29.0, and eight more that stand only on OSI's own page (five of them read there through a summarising tool, not as text files), read against the criteria in [the gap measurements](ACD-1.0.gap-measurements.md) §1.133) — and
> that the combinations tested there do not close it either: offered as alternatives, a recipient
> gets only the licence it picks; taken together, the conditions stay attached to the patent grant
> (gap measurements §1.133, whose H1-g is 0BSD with BlueOak-1.0.0; its H1-f, a separate patent pledge, was not ruled out and can give the effect if its terms do). Any other combination has to be judged by naming the
> instruments and reading their conditions together (§5.5 addresses the CC0-plus-patent-pledge
> construction directly). **It can be closed by an approved licence plus an additional permission
> written for the purpose** — 0BSD with a patent grant on the terms of §8.1, §8.2 and §8.4, for instance
> (`ACD-OSI-BOTTLENECKS-B10.md`, H1-g; the committee asked exactly this of a 2026 submission,
> `against.md` #325). What such a combination adds is itself a new, unreviewed legal text with no
> identifier of its own, so the question becomes where the new text should sit, not whether one
> is needed. *(Added 2026-11-15: the sentence above had stopped at "combining approved licences does
> not close it either", which left out the form the committee now asks about; on 2026-11-30 it
> was limited to the combinations the gap measurements tested.)*

---

## 1.3 「既存の大型ライセンスが AI 対応すれば済むのでは」

**proliferation の反論として最も強い形**である。新しい instrument が要るかを問う代わりに、
**待てば済むのではないか**を問う。事実を確かめてから答える。

> **English:**
>
> **What the stewards of the incumbent licences are actually doing (checked 2026-09; checked again 2026-12-24).**
>
> | Steward | What they have done about AI | What they have not done |
> |---|---|---|
> | FSF | Announced work on **criteria for free machine learning applications**, taking the position that an ML application is not free unless its training data and processing scripts also respect the four freedoms; published analysis of code-generation tooling | **No announced GPLv4**, and no timeline (a web search on 2026-12-24 found none either). Asked about a GPLv4 at the 2025 GNU Tools Cauldron, Krzysztof Siewicz of the FSF's Licensing and Compliance Lab answered, as [LWN reported on 2025-10-14](https://lwn.net/Articles/1040888/), that no licence changes were under consideration and that the FSF was looking at the Free Software Definition first. The GPL family's forward mechanism is the "or later" clause, which routes future terms through a version that does not yet exist |
> | ASF | Published **generative-tooling guidance** for its projects, describing it as rapidly evolving; funded a Responsible AI initiative | **No announced amendment to the Apache License** for training or TDM. The Legal Affairs report in the [Board minutes of 2026-01-21](https://www.apache.org/foundation/board/minutes/2026/board_minutes_2026_01_21.html) says: *"Proposal for Updating Apache License 2.0 to Version 3.0 (brought by an outside contributor) has been rejected."* It gives no reason, and does not say whether the proposal was about AI |
> | Creative Commons | Began with signals for AI preferences (2025); since 2026 it is developing *"a separate, contract-based legal tool"* for organisations that give bulk access to collections, with a public alpha planned for 2027 ([2026-11-16](https://creativecommons.org/2026/11/16/advancing-cc-signals-preparing-for-public-alpha-testing-in-2027/)) | **No revision of the CC licences**: it *"explored whether updating the CC licenses themselves, in the current paradigm, could provide a solution"* and chose new tools ([2026-04-23](https://creativecommons.org/2026/04/23/update-on-cc-signals-what-changed-and-why/)); as we understood Creative Commons' pages, the tool is to leave the existing CC licences unchanged. CC0 remains as it was in 2012; the withdrawal was never reversed (this document's §1.4) |
>
> **What the three have in common, narrowed 2026-12-24.** None has announced a change to the text of an existing licence, and one looked at that route and took another. The FSF and the ASF work through **criteria, guidance and policy**; Creative Commons is writing **new legal text, as a separate contract**. (Until that day this paragraph said that all three worked through criteria, guidance and policy rather than licence text.)
> Leaving the licences alone is a defensible choice — arguably the better one for a steward with a large installed base, since amending a licence in wide use imposes migration costs on everyone using it.
> **The other side, at the same weight.** This answers "wait for the next version"; it does not show that ACD is the text to add. Creative Commons' tool goes the other way: it is to set terms (disclosing the collections used for training, giving source references) where ACD-1.4 §10.1 imposes none on a recipient in respect of the Work, and it rests, as we understood Creative Commons' pages, on the view that copyright licensing by itself does not answer all the questions AI raises. A reader who shares that view can say a grant without terms leaves out what the commons is asking for.
> *(The pages were read through a tool that returns excerpts, not the page source; no copy is kept in `rounds/`.)*
>
> **Express wording and the effect of a general grant are different comparisons.**
> The absence of the words "AI", "training" or "TDM" does not itself exclude those activities.
> [0BSD](https://opensource.org/license/0bsd) permits use, copying, modification and distribution
> for any purpose. [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0), sections 2 and 3,
> grants specified copyright and patent permissions. Whether a particular process or result is
> within a grant depends on its acts, material, rights and applicable conditions.
>
> | | question to compare | where ACD-1.4 addresses it expressly | what must be checked in an incumbent |
> |---|---|---|---|
> | **use** | is computational processing of the work permitted? | **§6.1** — Computational Use is named; the permission covers the Dedicator's Covered Rights and the patent claims Section 8 reaches, and nobody else's (§2.7) | the general grant's acts and scope; an AI-specific sentence is not necessary for a permitted act |
> | **output** | which rights reach a model, weights or output? | **§6.4** — no enforceable claim against You under this Dedication or under any Covered Right of the Dedicator, to the fullest extent the law permits; **§8.4** — a separate patent licence, reaching a claim only where the infringing feature results, in whole or in part, from the content of the Work | whether the result and its use fall within copyright or patent permissions, and whether conditions apply. Not every incumbent is silent: GPL-3.0 §2 and GPL-2.0 §0 say when a program's output is covered ([`gap-census.md`](ACD-1.0.gap-census.md)) |
> | **the right itself** | what if a relevant right does not subsist? | **§9** — addresses subsistence expressly | the rights under which permission is needed and granted; absence of an express subsistence provision does not create a right |
>
> *(Until 2026-12-29 this table quoted ACD-1.0, whose words set none of these limits.)*
>
> **This is not a claim to be freer than 0BSD on these axes, and none of the three is by itself our
> ground for a new licence.** (The one difference in effect that the submission claims is a
> combination; §1.35 below says which amendments would close it.) What the table shows is that ACD-1.4 is
> **explicit on three axes on which incumbent licences may rely on general grants** — and §6.5 states why
> legibility is the point: *"a permission that an automated system cannot determine is, for the purposes
> of a work meant to be learned from, no permission at all"*.
>
> **⚠ And the strongest counter, in the same breath.** A reviewer can answer that a grant of
> everything **already** reaches all three, so the explicit text buys nothing and costs length —
> **which is Landley's fungibility objection (#84) and B3 combined, and this framing does not
> defeat it.** It relocates the disagreement: **not "how much is permitted" but "whether the
> permission is readable by the party that has to act on it."** **If a reviewer does not accept
> that legibility has value, the three axes collapse back into redundancy** — and that is the
> form in which this argument actually loses.
>
> **Reservation wording is a separate textual difference.** Apache-2.0 does not expressly
> discuss TDM reservation signals. Its grants still have to be read when deciding what a
> recipient may do with the Work or a resulting model; a missing AI-specific provision is
> not proof that only an external policy can answer. ACD's express no-Reservation provision
> can be compared as such without treating Apache's general permissions as absent.
>
> **The honest shape of the argument, stated with the concession first.** If GPLv4 or a revised
> Apache License were announced tomorrow with TDM and model-output terms, the case for ACD-1.4
> would have to be reassessed against those actual texts, including their treatment of
> subsistence, conditions and patent scope. No conclusion about what an unpublished revision
> cannot address follows from its predecessor. **Nothing in this submission depends on the
> incumbents staying silent for ever.** What it depends on is that a work released today needs an
> answer today, and that "wait for the next version of a licence whose next version has not been
> announced" is not an answer a publisher can act on.
>
> **What would falsify this section.** A concrete announcement from any of the three stewards of
> licence-text changes addressing training, TDM reservation, or model outputs. If that happens,
> this section should be rewritten rather than defended (Creative Commons' separate contract leaves its licences as they are, so on 2026-12-24 this had not happened), and `PEER-REVIEW-WATCH.md` records the
> obligation to check.

## 1.35 取り込んだ後も残る差は何か（差別化とその代償）

この文書の §1.3 は「待てば済むのでは」に答えた。**ここは別の問いに答える** —— **既存ライセンスが
AI 条項を実際に取り込んだとして、そのとき何が残るのか。** 「根本が異なる」と述べるだけでは
主張であって説明ではないので、**AI の許可を足せば埋められる差**と、**既存の条件・定義を維持する限定的な追加なら残りうる差**を分ける。将来の改訂が後者を変えられないという分類ではない。

> **English:**
>
> ### First: the one difference the submission claims
>
> *(Added 2026-12-29, issue 21956. Until then this section counted the patent grant among the
> differences that an amendment closes, and did not say what that does to the claim in the
> submission materials.)*
>
> The materials claim one difference in effect, and it is a combination
> ([`submission.md`](ACD-1.0.submission.md) §B.0 item 4): a patent licence that reaches models and
> outputs of Computational Use (§8.4), no condition on You in respect of the Work other than in Your
> capacity as a Dedicator (§10.1), and no termination by the Dedicator under the Dedication (§8.2).
> Whether an amendment closes it depends on which licence is amended.
>
> - **Added to 0BSD or MIT-0, it closes.** Neither has a condition or a termination provision, so a
>   further patent permission written like §8.4, with none of its own, would give the same
>   combination. We have not found an answer to this, and our own register says so
>   ([B10](ACD-OSI-BOTTLENECKS-B10.md), H1-g, in Japanese). ACD-1.4 would then differ from the amended
>   licence in other terms, such as the covenant against adding obligations by contract (§5.2(b)), but
>   not in the difference we claim.
> - **Added to Apache-2.0 or the GPL, with the rest unchanged, it stays open.** Apache-2.0 section 3 ends
>   patent licences for a work when the recipient brings patent litigation of the kind it
>   describes over that work, and section 4 puts conditions on redistributing the work and
>   derivative works. GPL-3.0 has conditions and a termination section too. The amended text would
>   reach models and outputs, but not without conditions or termination.
>
> **The other side.** A permission added to 0BSD is a shorter path than a new licence, and a reviewer may
> prefer it: in January 2026 Shuji Sado asked another submitter why approved licences *"plus additional
> permissions/exceptions"* could not reach the same goals. A draft of 0BSD with a patent grant was put to
> `license-discuss` in October 2026. Rob Landley, the author of 0BSD, called it *"a bad idea"*, Josh Berkus
> agreed and wrote *"It's not the goal of the OSI to have licenses for every possible combination of conditions"*,
> and the submitter withdrew it ([`against-2.md`](ACD-1.0.against-2.md) #276). Those replies were not about ACD,
> but they reach any text whose case is a combination, this one included. What can be said for one
> text is a precedent: BSD-2-Clause-Patent, a known licence plus a patent grant, was approved as a
> licence of its own in 2017. In the messages of that review that we hold (three files in `rounds/`), nobody asked for an added permission instead.
>
> ### Differences an amendment closes
>
> These are the ones that would disappear if Apache-2.0 or the GPL added AI terms tomorrow, and
> it is worth saying so plainly rather than claiming a permanence they do not have.
>
> | Difference | Why an amendment closes it |
> |---|---|
> | Express permission for training and TDM | A clause can say this. Nothing structural prevents it |
> | A statement that no TDM reservation is made | Same |
> | Patent grant extending to models and outputs | Apache-2.0 already has the machinery; extending its scope is a drafting change. This closes the grant taken alone; for the combination, see above |
> | Database rights addressed | A clause can enumerate them |
>
> **Four of ACD-1.4's seven distinguishing features are of this kind.** If an amendment
> addresses those four on comparable terms and leaves everything else unchanged, a feature-by-feature
> list narrows to the remaining three. It does not follow that those three carry the argument: what the
> submission claims is the combination above, and the three are not offered as grounds one by one.
> A broader revision must be checked for changes to all seven.
>
> *(Corrected 2026-09-06. This section said "six" and "the remaining two" while enumerating
> four below one heading and three below the other. Both numbers were written in the same
> commit as the list they miscount, so this was wrong when written rather than gone stale —
> the third instance of that failure found in this dossier on one day. The arithmetic is now
> derived from the two lists on every CI run.)*
>
> ### Differences a limited AI amendment may leave open
>
> These are differences that adding an AI permission alone may leave in place. A broader
> revision can address them too; its content cannot be inferred from the current licence.
>
> **1. Express treatment of rights that may not subsist.**
> Apache-2.0, MIT and the GPL provide permissions under protected rights; a grant does not
> by itself establish that every part of a particular work is protected. ACD-1.4 addresses the
> question expressly: §9.2 makes no representation that any right subsists, and states that where
> a right does not, the Dedication "adds nothing to Your existing freedom as to that right and takes nothing away";
> §9.3 removes from the user any duty to determine which parts are machine-generated, and makes
> no permission depend on "how any jurisdiction answers it, or on whether the answer changes."
>
> *("As to that right" is not in ACD-1.0, whose sentence could be read of the whole Dedication: errata E37.)*
>
> **This grants nothing new**, and the submission does not offer it as a reason for a new licence.
>
> Adding an AI permission without addressing subsistence can leave that question implicit.
> A revision could instead expressly say what follows when a relevant right does not exist.
> The comparison must check that wording; it cannot establish ACD's continuing distinctiveness
> by declaring such a revision impossible or by calling it a different instrument.
>
> **2. "Conditions plus an exception" is not the same thing as no conditions.**
> Apache-2.0 and the GPL retain conditions in their current texts. If an AI amendment leaves
> those conditions applicable, permission to train remains subject to them. A revision could
> also change or remove conditions, so that outcome must be read rather than assumed. In ACD, §4.3 attaches no condition of any kind and §10.1 says so for everything in respect of the Work, other than in Your capacity as a Dedicator
> (outside that, the only conditions in the text are on distributing the licence text itself, §16.4) *(2026-11-29: matched to the ACD-1.4 text.)*, so **there is no condition in respect of the Work for a machine to satisfy, and no ACD attribution
> or notice-retention step to check.** A pipeline handling mixed inputs may still need to establish
> which material the Dedicator covered. **0BSD, MIT-0 and the Unlicense also impose no condition**, so
> this separates ACD from Apache-2.0 and the GPL, not from them.
>
> **3. Computational use is defined once, at the top, rather than added at the edge.**
> §1.7 defines Computational Use to include reproduction, extraction, normalisation, indexing,
> retrieval, analysis and TDM, *and* training, fine-tuning, evaluation, alignment and
> distillation, *and* the making, distribution and use of any resulting model, weights,
> embeddings or outputs. Because it is a defined term, §6.1 permits all of it in one sentence (so far as *"the Covered Rights of the Dedicator, and the patent
> claims Section 8 reaches, are concerned"*, in ACD-1.4's words) and
> §8.4 follows it into patents. In ACD-1.4 the term is used in §5.2, §6.1, §6.4 and §8.4.
> An amendment can introduce or change a shared definition as well as add a clause. Its
> operative uses and interactions must be checked before claiming that ACD alone has that structure.
>
> ### What this costs
>
> Structural difference is not free, and the costs are the mirror image of the advantages.
>
> - **No conditions means no attribution and no notice retention** — which some publishers want,
>   and which makes the warranty disclaimer weaker in practice (`against.md` #41).
> - **No patent retaliation** (§8.2, expressly) — OpenMDW-1.1 and MG-BY-2.0 have the scoped litigation triggers described in §1.5, and
>   many reviewers regard defensive termination as a feature.
> - **The patent permission is a cost to a patent holder.** Section 8.1 grants a non-exclusive
>   licence, not ownership of a patent. A Dedicator can retain its patents, but cannot withhold
>   the permissions ACD grants for the claims and acts within Sections 8.1 and 8.4. For the
>   submission candidate, ACD-1.4, Section 8.2 makes those licences unconditional and Section 8.6
>   adds a covenant not to assert the claims for those acts. The adoption question is whether
>   the holder accepts those permissions and promises, not whether it wishes to remain an owner
>   (`against.md` #16).
> - **Unfamiliarity.** Apache-2.0 with an AI clause is, apart from the clause, a document most legal
>   teams have already read. This is not, and that is a real adoption cost, not a rhetorical one. A
>   team familiar with Apache-2.0 would still have to examine the new clause and how it interacts
>   with the rest; how that effort compares with reviewing ACD would need evidence from adopters.
> - **One individual steward, one known adopter (this repository), and no legal review.**
>   Yuta Yokoi is the named steward; the limitation is the absence of an institutional
>   steward and independently maintained adoption, not the absence of a steward or use
>   (`against.md` #1, #4, #10; [`REVIEWERS.md`](REVIEWERS.md)).
>
> **The narrow claim.** If Apache-2.0 or the GPL adds only the four features listed above, the
> combination stated first is still open, and beside it three structural differences remain: **no
> presumption that a right exists; no condition on a recipient's permission to use the Work; and
> Computational Use defined once for the clauses that use it.** If 0BSD or MIT-0 adds them, the
> combination closes, the second of the three was already shared with them (above), and what is left is no ground on which
> we would ask for a new licence. No such amendment had been announced when §1.3 was last checked
> (2026-12-24). Whether any difference remains after a broader revision depends on the published
> text, which has to be read when it exists. The absence of recipient conditions does not erase the Dedicator's covenants
> (ACD-1.4 §10.1 excepts that capacity), or the rules for distributing the Dedication as a
> document (§16.4). Whether the combination warrants a separate instrument is the
> proliferation question, and this document does not claim the answer is obvious.

## 1.38 「なぜ新しいライセンスが要るのか」に、審査者が実際に使っている経験則（2026-07・一次資料）

`license-review` で 2026-07 に審査された新規提出に対し、Carlo Piana 氏がこう書いている
（**要約ではなくアーカイブ本文**）:

> "I am not even sure what shortcoming this license intends to cure compared to the hundreds of
> already existing non copyleft MIT-style licenses. … the idea to create a new type of condition …
> **creates additional friction in the compliance process** — which is already a nightmare for a
> medium-sized embedded software project. Therefore I urge license submitter to introduce one only
> where there is a strong rationale. **As a rule of the thumb, if in more than 25 years nobody
> thought of it, most likely it is not a perceived problem, unless something new has come around
> (see the SaaS model, or extensive AI model usage, etc.).**"

**この経験則は 2 つの部分からできており、ACD-1.0 に対して逆向きに働く。**

**(1) 「25 年誰も思いつかなかったなら、たぶん問題ではない —— *何か新しいことが起きていない限り*」。**
氏が挙げた例の 1 つが **"extensive AI model usage"** である。ACD の前文（と提出の参照の §1）の gap 主張は、
まさに「機械学習と機械による著作が新しい事情である」というものなので、**審査者が明示した
テストの、名指しされた例に当たる**。

**ただしこれは*カテゴリ*についての支持であって、*この instrument* についてではない。**
「AI が新しい事情である」と「ACD-1.0 がその事情に必要な instrument である」は別の命題で、
後者は §1.35 が扱っている（**7 つのうち 4 つは既存が改訂すれば閉じる**）。**1 参加者の
rule of thumb であって規則でもない。**

**(2) 「新しい *条件* を作ると compliance の摩擦が増える」。** ACD は受領者としての利用に
条件を課さないが、確認作業がゼロになるわけではない。対象素材、Dedicator の権利・権限、
第三者の権利、許諾範囲と例外を読む必要は残り、1.4 は Dedicator としての約束も残す
（§10.1）。条件がないことだけで、新しい本文を評価する費用への懸念を退けない。
この区別により、条件の新設への反論に答えても、proliferation 全体の負担への答えを済ませたことにはしない。

**逆に、この経験則が我々に突きつけるものもある。** 氏の最初の問いは
「**hundreds of already existing MIT-style licenses に比べて、何の欠点を治すのか**」だった。
それは `against.md` #28 / #33（proliferation）と同じ問いで、**この節の存在理由そのもの**である。
`comparison.md` §1 全体がその答えであり、**§1.35 はその答えのうち「改訂で消える部分」を
自分から先に切り出している。**

## 1.4 CC0 —— 同型で OSI の審査に入り、**否定的な反応のあとで取り下げられた**先例（2012・正式の否決は無い）

> **⚠ 見出しの 2 度目の訂正（2026-11-12）。** 2026-09-25 の見出しは「否決されずに取り下げられた」で、有利な側の語だけを見出しに置き、不利な側（否定的な反応のあとだったこと・Fontana 氏 2019 がそれを却下と同じ側に置いたこと）を注記に回していた。見出しは目次・リンク・grep の 1 行として単独で読まれるので、両方の事実を見出しに並べた（portfolio-aa の指摘）。

**審査の本体と意向調査（13 対 8）の読みは `review-precedents.md` §1.138 に在る（2026-11-07）。**

> **⚠ 逆側（2026-11-12 追加）。** 「否決されずに」は手続きの上の事実で、下の Phipps 氏 2014 の訂正に依る。だが審査の側にいた Richard Fontana 氏は 2019-08-22 に、OSI はほとんど正式に却下してこなかったが、承認しない処分は *"(at least arguably) equivalent to a rejection, and is often spoken of as a rejection"* だと書き、CC0 の取り下げを *"the "rejection" (i.e., withdrawal after negative license-review reaction) of CC0"* と呼んだ（`against.md` #236 の追記・`rounds/2017-04-and-2019-08-license-lists-bsd-patent-approval-and-cc0-disposition-observed.txt`）。この見出しを、CC0 が審査で否定されなかった、と読ませてはならない —— 否定的な反応の後に取り下げられ、その取り下げを却下と同じ側に置く審査者がいる。

> **⚠ 見出しの訂正（2026-09-25・#236）。** 旧見出しは「OSI で止まった先例」と述べていた。**当時の OSI 会長 Simon Phipps 氏は 2014-05 にリスト上で明言している** —— *"We did not decide against CC0. The discussion was certainly at a low point when Creative Commons withdrew it from the approval process, but that's what happened, **not an OSI denial**."* `review-corpus.md` は既にこれを訂正していたが、**この見出しは古いまま残っていた**（#222 の class）。**訂正で変わらないもの**: 争点が特許だったこと、CC0 が承認されていないこと、**そして「取り下げ」は「否決」ではないが「承認」でもないこと**（#139 の第 3 の帰結）。 **2026-12-17 追記（#344）**: 同じ取り下げを、Richard Fontana 氏は 2018-10-16 に「OSI は CC0 を明示的に拒否した」への返信で *"No it didn't."* と書いたうえで *"There was a discussion of CC0 on this list which was largely negative"* と書いた（`rounds/2018-10-license-review-rename-fpl-0bsd-fontana-cc0-name-observed.txt`）—— Phipps 氏の *"not an OSI denial"* と同じ重さで置く。Fontana 氏の文は何に否定的だったかを言わない。理由の側は上の Chestek 氏 2023-08 の文（FAQ `#cc-zero` を引く）と `review-precedents.md` §1.138（2012 年の審査の本体・反対は特許に集まった）が持ち、否定的な通がすべて特許についてだったかは §1.138 が読んだ範囲でしか確かめていない。

**ACD-1.0 に最も近い先例は CC0 であり、その顛末はこの提出にとって最も重要な事実である。**
同じ dedication 型で、同じく「権利を留保しない」ことを目指し、**OSI の審査で承認に至らず、提出者が取り下げた**。
> **⚠ 訂正（2026-09-25）**: 見出しは「同型で**唯一**」と述べていたが、**同じ類型の PBZC v2.0 も 2024-12 に審査に入り 2025-01 に撤回されている**（[`ACD-1.0.review-precedents.md`](ACD-1.0.review-precedents.md) §1.46）。同型で審査に入ったものには Unlicense（2020 承認）もある。CC0 が最も近い先例であることは変わらないが、**唯一ではない**。本文の「審査で止まった」も見出しと同じ理由（取り下げは否決ではない）で直した。
2012-02 のアーカイブを一次資料として読み、争点を正確に把握した。

> **English:**
>
> **What actually stopped it.** Creative Commons withdrew CC0 from OSI review in February 2012.
> The unresolved objection was not the dedication form — it was the patent language. Two
> distinct criticisms were made of the clause placing patents out of scope: that it **weakens
> equitable estoppel defences against patents**, and that it **heightens risk by putting a user
> "on notice" of patent exposure** in the associated code. CC explained that removing the text
> would require a new version, which they lacked the bandwidth to produce while CC 4.0 was in
> progress; the withdrawal was therefore procedural in form and substantive in cause.
>
> **How ACD-1.4 meets each criticism, and what it leaves (rewritten 2026-12-29, issue 21952).** Both are
> about patents, so the clauses that answer them are the patent clauses.
>
> | The 2012 objection to CC0 | ACD-1.4 |
> |---|---|
> | The patent carve-out **weakens estoppel defences**. Bruce Perens (2012-02-17): permission to act carries, by implication, the rights needed to act, including [*"those patent claims that are implemented in the version of the software you licensed"*](rounds/2012-01-to-04-license-review-cc0-cited-observed-1of2.txt#L413-L419); but a patent disclaimer beside an abandonment of copyright does [*"not add up to equitable estoppel regarding patents"*](rounds/2012-01-to-04-license-review-cc0-cited-observed-1of2.txt#L318-L320) | **Inside what Section 8 reaches, the recipient does not need an implied defence.** §8.1 and §8.4 grant a licence in words, and §8.6 adds a promise not to assert the same claims. **Outside it, a smaller form of the same problem remains.** §11.4 says of the Dedication *"It reaches nothing else"* (saving the promises in Section 5), and the general promise in §5.1 excepts claims *"for patent infringement (Section 8)"*. A recipient who argues there for an implied licence has three sentences against them (§1.5 also says *"Covered Rights exclude patent rights, which Section 8 addresses"*), although §4 is a licence on its own footing (§4.4), which is what Perens found missing in CC0 |
> | The carve-out **puts users on notice**. Richard Fontana (2012-02-18) read clause 4(a) as saying that the recipient [*"is on notice that he or she or it has no defense based on CC0 itself to a subsequent patent infringement claim"*](rounds/2012-02-license-review-cc0-submission-patent-statements-observed.txt#L172-L173) | **For a claim that §8.1 or §8.4 reaches, the recipient has a defence based on ACD-1.4 itself.** For any other claim of the Dedicator, the text does give notice that it is not covered. Two examples: a claim infringed only by a feature that the recipient added, and a claim on a training method that the recipient chose and the Work does not teach. §8.3 (*"Nothing in this Dedication, as to those acts, reserves, preserves, or leaves unaffected any patent claim they reach"*) is limited to the acts and claims those two Sections cover |
> | Fixing it would require a new version CC could not then produce | Not applicable: a patent licence has been in the text since ACD-1.0 |
>
> **Two answers that stood here until 2026-12-29 were wrong.** The first row relied on §2.5. That clause
> stops the Dedicator from saying that the Dedication is revocable or ineffective *"for want of
> consideration or formality"*. It protects what the text gives and adds nothing to it; it does not speak
> of a patent claim the text leaves out, so it is not the defence the 2012 reviewers had in mind. The
> second row said there was *"no carve-out to give notice of"*, which is too wide for ACD-1.4.
>
> **Does what remains stand in the way of approval?** We do not think so, but the other side is real.
> Approved licences that grant patents also say where the grant ends: BSD-2-Clause-Patent and EPL-2.0 give
> no further licence *"whether expressly, by implication, estoppel or otherwise"*
> ([`submission-osd.md`](ACD-1.0.submission-osd.md) §3c), and what OSI's published reasons name is a
> statement that no patent licence is granted (the same section takes up the wider wording that McCoy Smith
> used in 2023). **Against that,** Carlo Piana wrote in the CC0 review
> that licences which *"don't say anything"* leave estoppel to rely on, and that the ones which speak and
> withhold are [*"more dangerous, as you cannot construe against what it's clearly spelt out"*](rounds/2012-03-license-review-mxm-cc0-piana-agnostic-estoppel-observed.txt#L115-L119).
> Piana meant CC0 and MXM, which grant no patent licence. But for a claim outside Section 8, a recipient of
> ACD-1.4 may have less room to argue than a recipient of MIT or 0BSD, which are silent. ACD-1.6 and the 1.7
> draft change this both ways: their Section 6.1 says it *"gives no patent licence by implication beyond
> what its words give"*, and then that it *"excludes no licence that the law implies from the
> Dedicator's own supply of the Work or anything else"*. ACD-1.4 has no such sentence and is frozen. This
> is our reading; no lawyer has checked it.
>
> **A third objection, found on re-reading the archive in 2026-09, is the one this instrument was
> built against.** Bruce Perens, 2012-02-18:
>
> > "CC0 is an abandonment of rights, and then a backup license that would be considered
> > acquiescence, **but which is only in consideration *if your rights were not abandoned*.**
> > So, I am reading this as **either an abandonment of rights OR acquiescence, but not both**."
>
> That is an objection to the **fallback** shape: a licence whose operation is conditioned on the
> dedication having failed. **ACD-1.0 §4.4 chooses a different grant structure** ——
> the licence "is granted independently of Section 3 and does not depend on Section 3 being
> ineffective". Its further claim that §4 is "redundant but not void" where §3 is effective was
> removed in ACD-1.1 as an overstatement (errata E11); ACD-1.4 §4.4 retains the independent grant.
>
> **What CC0's steward said the dedication reaches (added 2026-12-20; `review-readings-10.md` §1.560).** Diane Peters, then General Counsel of Creative Commons, on `license-discuss` (*MakeHuman, CC0 and AGPL*), 2017-10-25: [*"The work itself -- in whatever form and whatever the number of copies -- is placed as nearly as possible in the public domain."*](rounds/2017-10-license-discuss-makehuman-cc0-peters-work-itself-backup-licence-observed.txt#L220-L222) On 2017-11-01, answering the view that a permissive licence reaches only the copies it is attached to: [*"If the expression is licensed under a CC license (or the CC0 back up license, as described here), then that license is available to anyone who reuses that expression as a matter of copyright and the closely related rights as defined in CC0 or the CC license."*](rounds/2017-10-license-discuss-makehuman-cc0-peters-work-itself-backup-licence-observed.txt#L429-L432) ACD-1.4 says the same of itself in its own words: §2.1 *"applies to the Work as a whole"* and §1.3 *"in any medium and in any form"*. **⚠ Converse, at the same weight:** (i) their second sentence is about a *back up* licence, one that operates where the waiver fails, and ACD-1.4 §4.4 grants its licence *"not as a fallback for it"* — so their words support whom such a licence reaches and that it works at the level of the work, not ACD's structure; the 2012 objection quoted above is to that same backup shape. (ii) They spoke as counsel to the instrument's steward, not for OSI; the thread reached no decision, and CC0 had been withdrawn from OSI review in 2012. (iii) Two other participants in the same thread read the pair differently — John Cowan, who corrected an earlier message the same day ([*"I oversimplified."*](rounds/2017-10-license-discuss-makehuman-cc0-peters-work-itself-backup-licence-observed.txt#L348-L348)) and wrote that an effective dedication affects all copies, still read the permissive licence as affecting only the copies it is attached to; Thorsten Glaser read CC0 as a licence of the right to act in the author's stead (§1.560; B3). (iv) The 2017-10-25 message begins *"It's the former if you're using CC0."*; which option *the former* names depends on how the question before it is read, so only the sentence that follows is relied on here.
>
> **The comparison must also account for the rest of [CC0 §3](https://creativecommons.org/publicdomain/zero/1.0/legalcode.en#s3).**
> Its fallback is conditional on the waiver being judged invalid or ineffective, but its stated
> effective date is the date CC0 was applied. If the licence is judged invalid or ineffective, the
> Affirmer also promises not to exercise remaining Copyright and Related Rights in the Work or
> assert associated claims contrary to the stated purpose. CC0 does not impose a duty on the
> recipient to choose which route operated. Perens's structural objection
> does not by itself establish such a duty or a period without permission before a court ruling.
> What *judged* requires and whether each route is effective remain legal questions. ACD's
> independent grant removes that textual dependency, without proving its own legal effect.
>
> **This also explains why `against.md` #24 mattered more than a wording slip.** That entry
> corrected our own documents for describing §3 as having a "fallback licence" —— i.e. for
> describing ACD-1.0 as having **exactly the structure objected to here**. The error did not
> merely misdescribe a clause; it handed a reviewer the 2012 objection, against an instrument
> drafted to avoid it.
>
> **The withdrawal itself, verbatim (found 2026-09-06).** Christopher Allan Webber, Creative
> Commons, license-review, 2012-02-24:
>
> > "We've discussed this internally, and unfortunately we agree that it's best to **withdraw CC0
> > from the OSI review process at this time.** There have been several issues raised around the
> > language declaring patents out of scope in the tool (**that they weaken equitable estoppel
> > defenses against patents or that they heighten risk by putting someone "on notice" about
> > patent risks in the associated code**)."
>
> **That confirms this section's account of the cause, in the withdrawing party's own words** ——
> the two criticisms named above are the two named there, and no other ground is given.
>
> **It also adds a fact this section did not have: why the carve-out existed at all.**
>
> > "The patent language that exists comes out of conversations with the **scientific data
> > community**, whom were a large target of adoption for the tool. This community felt strongly
> > that there was a need to clearly waive something into the public domain **without also waiving
> > patents in the process**."
>
> **Both halves of this section were confirmed by the then chair (2023-08), in a different thread, nine
> years later (found 2026-09-25).** Pamela Chestek, chairing the License Committee, on the Mulan
> Open Works Licenses, 10 August 2023:
>
> > "Two of the licenses ... are not likely to be approved because they **expressly state that they
> > do not grant a patent license**. **This is the reason that the CC-0 license is not an
> > OSI-approved license**, https://opensource.org/faq/#cc-zero, although **it has not been
> > definitively decided due to Creative Commons' withdrawal of the license from consideration**."
>
> **One sentence carries both.** The *cause* is the patent carve-out, which is what this section
> reconstructed from the 2012 archive. The *status* is that nothing was decided, which is the
> correction the heading above now carries — and which until today rested on Simon Phipps's 2014
> remark alone. **Two independent sources, a decade apart, and the later one is the chair at the time (2023-08)
> of the committee that would decide ours.**
>
> **What it does not establish.** That ACD-1.0 clears the bar. It says the bar CC0 failed to clear
> is the one ACD-1.0 was drafted against — **not that there is no other bar.** The same chair, in
> the same thread, declined the Mulan licences on a ground that has nothing to do with patents
> (`against.md` #237), and `comparison.md` cannot answer that one.

> So the carve-out was **a deliberate accommodation of a named constituency**, not an oversight.
> That matters for how ACD's opposite choice should be read. ACD-1.0 gave its reason in the text:
> a dedication that gives away copyright while withholding patent rights "leaves the recipient exposed, because software
> cannot be practised without practising whatever patent claims it embodies" (1.0 §8.3). ACD-1.4 keeps the choice and
> drops the reason: §8.3 says only that nothing reserves a patent claim that §§8.1 and 8.4 reach, as to the acts they describe. So the reason is ours to give here, not something the submitted text says. **It is a
> considered disagreement with a position someone held for a reason** —— and the reason was that
> the tool's target adopters were publishing data, not software. ACD is written for works
> meant to be learned from (ACD-1.4 §6.5), which includes both, and it resolves the tension the other way.
> **A reviewer is entitled to think the scientific-data community was right**; what this section
> claims is only that the choice was made knowingly.

> **What this does not mean.** It does not mean ACD-1.0 clears the bar CC0 did not. CC0's
> patent problem was one objection among several, the dedication-form question remains live
> (§1b), and CC0 had adoption and an institutional steward that this instrument does not. What
> it means is narrower and worth stating precisely: **the specific defect that ended the closest
> comparable review is one this text was built to avoid**, and the avoidance is visible in the
> clauses rather than asserted in the covering message, for the acts and claims that Section 8
> reaches. The table above says what is left outside them.
>
> **The uncomfortable half.** CC0's patent silence was requested by the scientific data
> community, who wanted to place material in the public domain **without** waiving patents. That
> is a real constituency with a real preference. ACD's different choice is an express patent
> licence, not a transfer or abandonment of patent ownership. A holder unwilling to grant the
> permissions in Section 8 should not apply it; merely wanting to keep ownership is not that
> objection. In ACD-1.4, Section 8.3 limits the no-reservation statement to the claims and acts
> Sections 8.1 and 8.4 reach. The cost recorded as `against.md` #16 is that permission and its
> accompanying promises, not a loss of title to every patent the Dedicator owns.

**⚠ 2026-12-29 に、上の表の 2 行の答えを書き直した（issue 21952）。** 旧文は 1.0 の字で書かれ、(1) 禁反言の異議に §2.5 で答えていた。2012 年に問われたのは**受け手が特許の請求に対して使う抗弁**で、§2.5 が止めるのは「約因や方式を欠くので撤回できる・無効だ」という**献呈者の主張**だけである。同じ「禁反言」の語で、別の問いに答えていた。(2) 「知らせることになる除外は無い」と言い切っていた。1.4 では §5.1 の例外・§8.4 の因果の限り・§11.4 の *"It reaches nothing else"* が、届かない請求項の境を受け手に知らせる。`ACD-1.0.review-readings-6.md` §1.466 と `ACD-1.0.submission-osd.md` §3c は残る部分を先に書いていて、この冊にだけ運ばれていなかった。旧文に在った 1.0 の §2.5 の語（*"revocable, unsupported, or otherwise ineffective"*・1.1 で圧縮）の経緯は errata E34 が持つ。**逆側**: 残る部分は、受け手が足した機能や、受け手が選んだ学習の手法のように、献呈者の作品から来ない請求項に限られる。だから「CC0 と同じ欠陥が残る」と書くのも誤りである。

**2026-11-28 追記（CC0 と同じ三段構えが、人格権の残る法域でどう読まれるか）**: CC0 は放棄（第 2 条）→フォールバックの公的ライセンス（第 3 条）→残された権利を行使しない確約（第 3 条末文）の三段構えである。ACD の §3・§4・§5 も 3 つの足場だが、順に控える段ではなく並置で、§4 の許諾は *"not as a fallback"* に与えられる（1.4 §4.4・§2.4。構造は同じでない —— この文書の §1.4（CC0 の 2012 年の先例）を見よ。2026-11-29 訂正: この文は「同じ構造」と書いていた）。日本では著作者人格権は放棄できないため、CC0 の著作物に対しても有効であると考えるのが一般的である（東京大学 utelecon の解説）。すなわち放棄が効かない法域でも許諾と約束が残るという結果では、ACD は CC0 と同じ所に着く（CC0 では放棄が落ちたときに許諾が働き、ACD では許諾が初めから並んで立つ）。2026-11-28 の調査で、その読みに次の裏づけが付いた。

- **日本**: 同一性保持権は「著作者の意に反して」改変を受けない権利（著作権法 20 条 1 項・`rounds/2026-11-19-jp-chosakukenho-19-20-30-4-tokkyoho-68-78-94-99-snapshot.txt`）なので、§12.2 の事前の同意は、侵害の成否そのものを消す方向に働く。放棄の文言を「行使しない旨の合意」と読み替えた裁判例は在る —— トーセ事件の原審（東京地裁 令和3年（ワ）第13311号）と控訴審（知財高裁 令和5年（ネ）第10073号）、宇宙戦艦ヤマト事件（東京地裁 平成11年（ワ）第17262号）。どれも対価のある契約の当事者の間の事案で、公衆への約束の成立までは裏づけない（`jurisdictions.md` §2・写しは `rounds/2026-11-30-jp-tose-2023-yamato-2001-moral-rights-nonexercise-snapshot.txt`。2026-11-29 には別の AI Muse の PR 4325 が挙げた知財高裁の判決の存在を確かめられなかったが、11-30 に Muse の PR 4594 が判決 PDF の在りかを挙げ、72 が取り出して照らした）。限界——名誉・声望を害する利用（113 条 11 項）への射程と、遺族（116 条）への拘束は未解決である。
- **中国**: [国家版权局が掲載する 2020 年改正著作権法](https://www.ncac.gov.cn/xxfb/flfg/flfg_532/202103/t20210309_50530.html)の第 10 条第 1 項第 3 号は、自分で改変し、他人に改変を授権することを修改权の内容とする。第 4 号は、歪曲・改竄から作品を守る保护作品完整权を別に置く。これは ACD-1.4 §12.2 の同意を検討する出発点であって、その包括的な事前同意の成立・範囲や、完整权に基づく請求に対する効力を確認したものではない。第 10 条末尾の許諾・譲渡の規定が列挙するのは第 1 項第 5〜17 号だが、第 3 号自身が他人への改変の授権を明記するため、「人格権は許諾・譲渡の対象外」と一括しない。第 22 条が保護期間を無制限とするのは署名权・修改权・保护作品完整权であり、同意の可否や範囲とは別の問いである。改変の授権と完整权の関係について Muse の PR 4325 が挙げた裁判例は、引き続き出典未確認で根拠にしない。
  **2026-11-30 照合**: 上記の条番号と語を公式の中国語に当て、[該当部分と第 22 条の抜粋](rounds/2026-11-30-cn-copyright-law-10-22-ncac-snapshot.txt)を取得方法つきで保存した。旧文の「中国の条文の写しは無い」は不正確で、[2026-11-19 の記録](rounds/2026-11-19-kr-copyright-act-14-cn-copyright-law-10-moral-rights-snapshot.txt)には第 10 条の参考英訳の片が既に在った。今回は公式の中国語を照合したもので、ACD の効力に関する法律家のレビューや判例の確認を得たものではない。
- **フランス**: Cour d'appel de Paris, 16 septembre 2009, Société Edu4 v AFPA (n° 04/24298) は、GPL の条件への適合を供給契約の適合性の基準として扱い、契約を旧民法典 1184 条により解除した。GPL 自体の有効性は判断しておらず、著作権侵害（contrefaçon）の請求も判断されていない。「条件の違反が著作権侵害の訴えにさらしうる」という言い方は、判決の説示ではなく、鑑定人の任務の文言と原告の主張の中にだけ現れるものである。TGI Paris, 28 mars 2007, Educaffix c/ CNRS もフランス初の無償ライセンスの判決である。同判決は GPL の派生物の条件を法的効果のある前提として扱ったが、GPL の有効性そのものは判断していない（caprioli の留保が全文で確認された）。無償のライセンスの条件がフランスの裁判所で法的な帰結のある前提として扱われたことは、ACD §4 の許諾の側の弱い裏づけにはなる。限界——どちらも GPL の事案で、献呈（§3）の事案ではなく、§3.1 の放棄の有効性については何も述べていない。判決本文は、別の AI Muse が読んだと書く（Edu4 は blog-nouveaumonde-avocats 掲載の PDF で公式の掲載ではなく、Légifrance での照合は未了。Educaffix は legalis.net の全文）—— `rounds/` に写しは無く、URL も記録されていないので、我々は本文に当てていない（2026-11-29・portfolio-7f が帰属を書いた）。この訂正は前の我々の言い過ぎ（「GPL を有効なライセンスと認め」）を狭める向きで、狭めた中身は残す。

ACD-1.5 では §3→§2.1、§4→§2.2、§5→§2.5、§12.1/§12.2→§2.6/§2.5(c) に当たる。

## 1.45〜1.50 は別ファイルへ移した

**審査アーカイブから還元した節（§1.45 AI-MIT / §1.46 PBZC / §1.47 MIT-I / §1.48 Modified 0BSD /
§1.49 人格権 / §1.50 著作権だけでは足りない）は [`ACD-1.0.review-precedents.md`](ACD-1.0.review-precedents.md)
に移動した**（2026-09-08）。**節番号は変えていない**ので、既存の `§1.4x` 参照はそのまま解決する。

**なぜ分けたか**: 本書は「既存ライセンスと ACD-1.0 を条項で比べる」文書で、移した側は「**審査の記録から何が言われたかを読み取る**」文書である。**読者も用途も違う**（前者は「どれを選ぶべきか」を知りたい人、後者は「この提出は何を言われるか」を知りたい人）。同じ file に置き続けると、2026-09-08 に advisory 予算（900 行）を越えた時点で**分けるか黙らせるかの二択**になる —— 予算はそのために在る。

## 1.5 AI-native な同時代 instrument（OSI 審査中・2026-09 時点）

**ACD-1.0 は、OSI の前にある唯一の AI-native instrument ではない。** 2026-09 時点で
**OpenMDW-1.1**（Linux Foundation 起草）と **ModelGo v2**（MG0-2.0 / MG-BY-2.0・
シンガポール国立大学）が license-review に係属している。proliferation の問いは、この節を
書く前は抽象的だったが、いまは**具体的な競合が 2 つある**状態で問われる。

> **English:**
>
> **What each is for.** OpenMDW and ModelGo answer *"how do I license a machine learning
> model?"* Both define their subject matter as model artefacts: OpenMDW's "Model Materials"
> are "one or more machine learning models (including architecture and parameters); and all
> related artifacts (including associated data, documentation and software)"; ModelGo's
> "Licensed Materials" are the Model plus Complementary Materials, with pretraining datasets
> expressly outside scope (the exclusion also covers training, adapting and evaluation
> datasets). The ModelGo comparison here uses the [9 December 2025 resubmission](https://lists.opensource.org/pipermail/license-review_lists.opensource.org/2025-December/005945.html),
> not the different May 2025 text still displayed on the NUS HTML pages, except for MG-BY-2.0 §5, which its steward replaced on 2026-09-23 (below). ACD answers a different question — *"how do I release any work
> so that machine processing of it is unencumbered?"* A model may itself be the [Work](ACD-1.4.txt#L79-L82).
> ACD-1.4 also addresses models and outputs made by processing that Work (§§1.7, 6.4, 8.4).
>
> | | OpenMDW-1.1 | MG0-2.0 | MG-BY-2.0 | ACD-1.4 |
> |---|---|---|---|---|
> | Subject matter | Model Materials (model + data + docs + software) | Model + Complementary Materials; **pretraining, training, adapting and evaluation datasets excluded** | same as MG0 | any material the Dedicator applies it to; data, metadata, audiovisual named (§1.3) |
> | Copyright | yes | yes | yes | §3 surrender, §4 licence |
> | Patent | yes, incl. indirect infringement | express grant, §2.1(a) | express grant, §2.1(a), subject to §2.2 | §8.1; and §8.4, reaching models and outputs where the infringing feature results, in whole or in part, from the content of the Work |
> | Database rights | yes | yes | yes | §§1.5, 7 (sui generis; extraction and re-utilisation) |
> | **Trade secret** | **yes, expressly** | not named | not named | **not expressly named** — §1.5 opens with every right held in the Work and an illustrative list, including "any right of similar effect"; whether it reaches a trade-secret right is unsettled (`against.md` #31); §5.1 adds a covenant not to assert other claims over a permitted use, with listed exceptions that do not name trade secrets |
> | Conditions on You | **retain agreement + notices** | trademark/publicity consent | **licence copy and existing notices when distributing Licensed or Derivative Materials, plus a dated change notice for Derivative Materials**. Trademark/publicity consent | none in respect of the Work, other than as a Dedicator (§10.1) |
> | Litigation-based termination | **specified patent/copyright litigation; response exception** | — | **patent action against anyone over the Licensed Materials ends the patent licence (§5, as replaced 2026-09-23)** | **none, expressly** (§8.2) |
> | Outputs | no restrictions or obligations | [§4 limits liability](https://github.com/Xtra-Computing/ModelGo/blob/8868837dc14a0dedb55e5fec1e97c549a36be990/MGL/V2/MG0/LICENSE#L75-L82) for Output | [§4 limits liability](https://github.com/Xtra-Computing/ModelGo/blob/8868837dc14a0dedb55e5fec1e97c549a36be990/MGL/V2/MG-BY/LICENSE#L93-L100) for Output. See §2.2(a) below for notices | no enforceable claim under the Dedication or the Dedicator's Covered Rights, to the fullest extent the law permits (§6.4). Patent grant as above (§8.4) |
> | Models developed by transferring patterns from Output | not addressed | **excluded from Derivative Materials** | same exclusion | not carved out; §8.4 reaches *"any model, parameter set, weight, embedding, output, or other data, in each case resulting from Computational Use of the Work"*, with the same causal limit |
>
> **The litigation triggers differ.** [OpenMDW-1.1](https://github.com/OpenMDW/OpenMDW/blob/main/1.1/LICENSE.OpenMDW-1.1)
> ends all grants for starting, continuing or voluntarily joining litigation alleging direct or indirect
> patent or copyright infringement by Model Materials, except a response to a corresponding suit first brought against You.
> MG-BY-2.0 §5, as its steward replaced it on 2026-09-23, ends the patent licence alone, for a legal action You initiate [*"against any person or entity alleging that the Licensed Materials infringe"*](rounds/2026-09-license-review-modelgo-duan-termination-revised-derivative-trigger-removed-observed.txt#L138) a patent; material breach ends the whole licence.
> The December 2025 text ended the whole licence, only for an action against the Licensor, and also over Derivative Materials. *(Corrected 2026-12-24: this passage and the table still gave that older wording. The new text is quoted from the steward's message; we have not read the GitHub copy.)* No decision on MG-BY-2.0 is known: its steward asked for *"Any word on the vote"* on 2026-10-25, and the Board minutes of 2026-10-23 record no licence to approve.
> Neither comparison should be shortened to termination for any lawsuit.
>
> *(2026-12-26: the ACD column is ACD-1.4's; until then it quoted ACD-1.0, with the 1.4 differences in a note here. ACD-1.4 §1.5 also excludes data-protection, privacy, publicity and personality rights, which §11.4 addresses.)*
>
> **Where they are better than ACD, stated plainly.**
>
> 1. **For releasing a model, OpenMDW is the better fit.** It names the artefacts a model
>    release actually consists of, it is drafted by the Linux Foundation, and it has been through
>    counsel. ACD-1.0 covers the same material only by generality. If the question is "what
>    licence do I put on my weights", the honest answer today is OpenMDW, not ACD-1.0.
> 2. **OpenMDW names trade secret rights; ACD-1.0 does not name them.** For model weights — where
>    protection may rest on confidentiality rather than copyright — that is a real gap on our side in
>    express terms: a reviewer or a company's counsel will not have to argue for OpenMDW's coverage,
>    and will have to argue for ours. ACD-1.0 §1.5's open definition supports competing readings, so
>    the gap is not proof of exclusion.
>    (Whether licensing a trade secret has legal meaning was itself questioned in OpenMDW's
>    review, so the advantage is contested rather than settled.) *(2026-11-29, for the version to be submitted: ACD-1.4 still names no trade-secret right, but §5.1's second sentence, present from 1.2, is a covenant not to assert *"any claim or cause of action, whether now known or unknown, that treats as wrongful, or as without legal basis, a use of the Work that this Dedication permits or purports to permit"*, whose listed exceptions (patent infringement, trademark rights or rights in a name, a false statement or representation, a payment You agreed to make for providing a copy or for a service that is not permission to use the Work) do not include trade secrets, so it reaches a trade-secret claim against a recipient's use. It is a covenant, not an express trade-secret grant. Calling a defendant a third party does not by itself preserve a claim: §1.6 defines You by exercising permission, and §5.1 contains no exception for that label. Claims about acquisition or other conduct require their own scope and timing analysis. The rights §2.7 leaves untouched are rights held by other rightsholders, not every claim the Dedicator holds against another person — `FAQ.md` A31.)*
> 3. **Both have institutional stewards.** ACD-1.0 has one individual (adverse fact #10).
>
> **Where ACD-1.4 differs, and it is not only in its favour.**
>
> 1. **ACD-1.4 imposes no condition on a recipient in respect of the Work, other than as a Dedicator (§10.1).** OpenMDW requires the agreement and notices to be
>    retained. MG-BY's notice duties depend on what is distributed (point 3). **MG0-2.0 does not differ here:** McCoy Smith described it as having [*"no"*](rounds/2026-09-07-license-review-modelgo-call-for-comments.txt#L35) *"obligations on licensee"* (2026-09-07), and the one limit we found in it is point 4 below. Whether "no condition" is
>    better depends on the adopter, not on the instrument.
> 2. **ACD-1.4 has no patent retaliation (§8.2).** OpenMDW and MG-BY have the scoped triggers above; MG0-2.0 [has none](rounds/2026-09-24-license-review-modelgo-final-call-observed-3of3.txt#L244), so this too is shared with it. §8.2 gives the reason:
>    a retaliation provision *"operates as a condition on permission already given"* and §10.1 admits none, so *"the absence follows from the
>    structure of this Dedication rather than from a policy preference expressed here"*. Many reviewers regard defensive termination as a feature,
>    and a reader who does can count its absence against ACD whatever the reason for it.
> 3. **What exactly did the recipient sell?** (2026-12-30) In [MG0](https://github.com/Xtra-Computing/ModelGo/blob/8868837dc14a0dedb55e5fec1e97c549a36be990/MGL/V2/MG0/LICENSE#L15-L38)
>    and [MG-BY](https://github.com/Xtra-Computing/ModelGo/blob/8868837dc14a0dedb55e5fec1e97c549a36be990/MGL/V2/MG-BY/LICENSE#L17-L40),
>    *Distribution* includes sharing Output. Section 2.1(a) grants patent rights to sell Licensed Materials (i)
>    and Derivative Materials (iii). Clause (ii) covers using the former to create the latter.
>    Compare three sales by the same recipient.
>
>    - **A generated report alone.** Assume the report is Output only, with no Licensed or Derivative Materials.
>      The buyer gets no access to the model. Sharing the report counts as Distribution, but the trigger in
>      [MG-BY §2.2(a)](https://github.com/Xtra-Computing/ModelGo/blob/8868837dc14a0dedb55e5fec1e97c549a36be990/MGL/V2/MG-BY/LICENSE#L64-L75) names only those two classes of material. No notice follows from this delivery alone.
>      Neither sale clause expressly lists Output as such. The liability limit in §4 cannot settle that question.
>    - **The same report with a modified model.** Assume the modification qualifies as Derivative Materials.
>      [MG0](https://github.com/Xtra-Computing/ModelGo/blob/8868837dc14a0dedb55e5fec1e97c549a36be990/MGL/V2/MG0/LICENSE#L47-L57) and [MG-BY](https://github.com/Xtra-Computing/ModelGo/blob/8868837dc14a0dedb55e5fec1e97c549a36be990/MGL/V2/MG-BY/LICENSE#L49-L60)
>      expressly cover selling that model. MG-BY now requires a licence copy, a prominent dated change notice
>      and retention of existing notices listed in §2.2(a)(iii). MG0 has no matching requirement.
>    - **The report with a separate model distilled solely from Output.** Assume no part of the original model
>      or accompanying materials passes to the buyer. Section 1 excludes that model from Derivative Materials.
>      MG-BY §2.2(a) no longer applies. Neither licence expressly covers this sale through §2.1(a)(iii).
>      That exclusion does not forbid distillation or decide whether permission is needed.
>
>    **Where ACD-1.4 makes a difference.** Let the original model be the Work. None of the three texts requires
>    a licence notice for the report alone ([§10.2](ACD-1.4.txt#L475-L478) for ACD). For the separate model,
>    [§1.7](ACD-1.4.txt#L109-L115) includes distillation.
>    Suppose its sale would infringe a patent claim the Dedicator owns. [§8.4](ACD-1.4.txt#L411-L425) covers the sale
>    if the infringing feature comes at least partly from the Work's content, including a feature it teaches or
>    embodies. A feature wholly independent of that content fails this test. A feature added to the Work itself
>    goes to §8.1 alone. [§6.4](ACD-1.4.txt#L357-L364) leaves the existence of rights in the result open.
> 4. **ModelGo restricts referring to the Licensor for publicity without prior written consent.**
>    ACD-1.4 grants no trademark right (§11.1) but imposes no such restriction; a false statement of endorsement is outside its reach (§11.3).
>
> **Do they compete?** Partly, including for related artefacts that are not themselves models.
> [OpenMDW-1.1's FAQ, question 2](https://github.com/OpenMDW/OpenMDW/blob/main/1.1/FAQ-1.1.md),
> includes data, documentation and metadata provided under it and does not require every component to be released.
> ModelGo's §1 includes model-related documentation as Complementary Materials while excluding the specified datasets.
> Neither subject-matter definition excludes material merely because its authorship is uncertain;
> that does not establish that rights subsist. ACD's Work definition does not require a model connection,
> and §9 expressly addresses machine-generated material. A standalone release said to fall outside the
> model licences must be checked against their definitions; "not itself a model" does not establish the gap.
> **Whether that broader Work definition and the different terms warrant a separate instrument remains
> the proliferation question.** §1 of this document argues for a narrow band, not every non-model artefact.

## 1.7 承認済みライセンスの条件・不許諾と、ACD の留保を対象ごとに比べる

**答える対象**: Pamela Chestek 氏の `license-discuss` 2025-10-16 の PUWL への発言（[保存した一通の原文](rounds/2025-10-license-discuss-puwl-chestek-chatgpt-statement-observed.txt)、against #110）—— 逐語: *"Which is it, a dedication to the public domain or a license? You can't have it both ways."* … *"The document is internally contradictory."*。発言は、公有への献呈なのか許諾なのかを問い、そのうえで、全権利を手放すとの宣言と個別の留保の食い違いを指摘している。**並置の問いを、個別留保だけの問いへ置き換えない。** ACD の §§3・4・4.4 の構造と、§§11・12 に残す利益は別々に説明する必要がある（`objection-map.md`、`ACD-OSI-BOTTLENECKS.md` B4）。以下は後者の比較であり、前者をこの比較だけで答えたとは扱わない。比較では、留保という呼び名だけでなく、対象の行為・権利と条文の働きを揃える。

**条文の比較（2026-12-01）**: [BSD-3-Clause の OSI 掲載本文](https://opensource.org/license/bsd-3-clause) の第 3 条と [Apache-2.0 の発行元本文](https://www.apache.org/licenses/LICENSE-2.0.html) の §6 を、提出対象の `ACD-1.4.txt` §§11.1〜11.3・12.5 に当てる。1.0 との違いは下に残す。

| instrument | 対象となる行為・権利 | 条文の働き |
|---|---|---|
| **BSD-3-Clause 第 3 条**（OSI 承認）| 著作権者・貢献者の名前を、派生製品の推奨・宣伝に使うこと。虚偽の表示だけに限定されていない | 特定の事前の書面による許可なくその名前を使わないという**許諾の条件** |
| **Apache-2.0 §6**（OSI 承認）| Licensor の商号・商標・サービスマーク・製品名の使用。ただし、Work の出所を説明し NOTICE の内容を再現するために必要な合理的・慣習的な使用を除く | その許可を**与えないという範囲の限定** |
| **ACD-1.4 §11.3** | Dedicator が著作・推奨・承認・後援した、または関係があるとの**虚偽の表示**。Work に伴う通知の維持はその表示に当たらない | Dedication の reach の限界であり、受領者への条件ではない。§11.1 の名前・商標等の不許諾、§11.2 の真実の出所等への言及は別の条 |
| **ACD-1.4 §12.5** | §11.3 に当たる行為について人格権が保護する利益 | §12.1 の放棄と §12.2 の約束・同意からその行為を外す。**法が与えていない人格権を新設する条ではない** |

**この表から一列の「強さの順」は導けない。** BSD の名前の使用条件には、表示が虚偽かどうかと独立した書面許可の要件がある。一方、ACD の虚偽の著作者表示には、派生製品の推奨・宣伝を伴わない行為も文言上入りうる。Apache §6 は商標等の許可の範囲を扱うので、それだけで ACD の人格権の例外と同じ範囲だとはいえない。**「条件」「利益を残す」「許可しない」は条文の働きの違いであり、対象の異なる条項の包含関係や法的な強弱の証明ではない。**

承認済みの本文に名前の使用条件や商標等の不許諾があることは、比較できる事実である。そこから ACD の各留保の妥当性を説明するには、当該行為と権利に即して検討し、残る利益を明示する必要がある。

### §12.5 について、正確に述べる

**§12.5 は「reach の限界」ではない。実際に利益を残す。** そう書くのが正しい
（`clause-reference.md` は最初からそう書いていた）。**ACD-1.4 では、条文上の例外は法域を問わず置かれている** ——
ACD-1.4 の §12.1 は各法域の法の許す限りで人格権を**放棄**し、§12.2 は不行使を約束して同意する。§12.2 の約束と同意は
*"given for every jurisdiction, whether or not Section 12.1 has effect there"*（§12.2 の語・T101）。§12.5 は、
§11.3 に当たる行為（Dedicator が著作し、推奨し、承認し、後援し、または関係があるとの偽りの表示・2026-11-29 に本文の列に揃えた）へ §12.1 の放棄も §12.2 の約束と同意も及ばないと定め、
その利益は *"survives all three"* と書く。

**1.0 の形（記録として・書き換えない読み）**: 1.0 の §12.2 は「人格権が著作者に一身専属し、譲渡不能であり、または放棄不能であると法が定める法域では
1.0 の §12.1 に代えて不行使を約束する」（2026-12-04: 1.0 の本文の 3 つの条件に合わせた。前は「放棄不能」だけを書いていた）で、1.0 の §12.5 が外すのはその約束だけだった。だから 1.0 では、
放棄が有効な法域で虚偽の帰属に対抗する利益も**放棄されていて**、残るのは**法そのものが放棄を
認めない法域だけ** ——つまり **どのみち渡せなかった場所でだけ残った**。

### この節が establish しないこと

- **B4 は解決しない。** 献呈と許諾を並置してよいかは OSI の判断であり（class 10）、
  承認済みライセンスに名前の使用条件や商標等の不許諾があることは **ACD-1.4 が OSD に適合する証明にはならない**。
  適合はライセンスごとに判断される。
- **1.0 には不利な読みが在った。** 虚偽の帰属に対抗する人格権が、パリでは残りカリフォルニアでは
  放棄される —— **法域による非対称は、審査者が「一貫していない」と読みうる。**
  1.0 の §12.1 / §12.2 の設計（人格権が一身専属・譲渡不能・放棄不能とされる法域以外では放棄し、そうした法域では不行使を約束する）から必然的に出るものだったが、
  **必然であることは、そう読まれないことを意味しない。** 偽りの著作者表示に対抗する利益については、ACD-1.4 は §12.5 でこの非対称を外した。
  **逆側**: §12.5 の外の人格権では、§12.1 の放棄が効くかどうかは今も法域で違う。ACD-1.4 の
  §12.2 の約束と同意は、§12.1 が効くかどうかに関わらずどの法域でも与えられる（*"whether or not Section 12.1 has effect there"*）ので、その差を埋めるが、約束・同意が放棄と同じ強さで効くかは法域の法による（B1）。

## 4 つの遠い族の比較（§2〜§5）は別ファイルへ移した

**§2 Copyleft 系 / §3 AI 用途制限系 / §4 Source-available 系 / §5 データ系は [`ACD-1.0.comparison-families.md`](ACD-1.0.comparison-families.md) に移動した**（2026-12-25・本書が advisory の 900 行を越えたため）。**節番号は変えていない。** 本書に残すのは、最も近い族（無条件系）との比較と、族をまたぐ判断基準（§6）である。移した 4 族への答えは「別の族であることの説明」なので、読む順の後でよい。

---

## 5.5 「CC0 と特許誓約を組み合わせればよいのでは」

**これは最も鋭い代替案**であり、Q13（CC0 + Apache-2.0）とは別に扱う価値がある。

> **English (ACD-1.4):** This is the strongest alternative recorded in this directory, and it can
> work. The idea is not ours. On `license-discuss` in October 2026 Rob Landley told another
> submitter to leave 0BSD alone and add a separate patent grant (`against.md` #276), and people on
> the lists have raised a public-domain text or CC0 with a patent promise since 2012
> ([REVIEWERS-RECORD.md](REVIEWERS-RECORD.md), "A dedication with a patent promise"). None of
> those messages is about ACD.
>
> **What it can give.** CC0 Section 4(a) leaves patents out
> ([text](https://creativecommons.org/publicdomain/zero/1.0/legalcode.en)), but it does not forbid
> a separate promise. A promise written with no condition and no way to end it, reaching models
> and outputs as well as the work, could give a recipient much the same permissions as ACD-1.4
> Sections 4 and 8. The two texts can be shipped together. Being two documents does not by itself
> defeat the pair.
>
> **What it does not give.**
>
> 1. **An approved licence.** CC0 is not OSI-approved: Creative Commons withdrew it from review in
>    2012 (§1.4 above). Someone who needs an approved licence would have to start from 0BSD, MIT-0
>    or the Unlicense instead. Even then, Henrik Ingo wrote of an approved licence with terms added
>    in a separate file that it *"results in a combination which as a whole is not OSI approved open
>    source license"*, and that adding them is *"only ok if the intent is to submit the new whole as
>    a new license for OSI certification"* (2016-12-06, their own view, not an OSI decision).
> 2. **One text to review.** The promise has its own list of patents, acts, beneficiaries, ending
>    and successors, and each promise has to be read for them.
>    [Google's Open Patent Non-Assertion Pledge](https://www.google.com/patents/opnpledge/pledge/),
>    for example, limits the patents and the acts it covers and can be ended defensively
>    ([gap measurements](ACD-1.0.gap-measurements.md) §1.136, R2). It is one example, not a survey.
>    ACD-1.4 states these points in Sections 8.1, 8.2, 8.4, 8.5 and 2.8, in the same document as
>    the dedication and the copyright licence.
>
> **Would [0BSD](https://opensource.org/license/0bsd) plus that pledge suffice?** (Checked 2026-12-30.)
> Consider two hypothetical releases of the same free software by Google, one under 0BSD
> with the OPN pledge and one under ACD-1.4 alone. Assume Google owns a listed patent. Running
> the unmodified program alone would infringe a claim because of the code Google supplied.
> A user runs it before either event below. In the first case Google promises not to sue for
> that use. In the second,
> [Sections 8.1–8.2](ACD-1.4.txt#L388-L405) license it and
> [Section 8.6](ACD-1.4.txt#L435-L443) adds a promise not to assert the claim.
> Now change one fact at a time.
>
> - **The user takes a direct share of the proceeds of someone else's patent suit against
>   Google over an unrelated product.** Even if the user never joins the suit, Google can
>   elect defensive termination against that user (see the [OPN FAQ](https://www.google.com/patents/opnpledge/faq/)
>   on financial interests and the pledge's Defensive Termination section). If exercised,
>   termination treats the pledge as never extended to that user, even for the earlier use.
>   It does not cancel 0BSD or decide infringement. Under Sections 8.2 and
>   [10.4](ACD-1.4.txt#L487-L490) the user keeps the licence. The Dedicator gives up that leverage.
> - **Instead, Google sells the patent and the buyer resells it.** In its pledge, Google
>   undertakes to obtain the buyer's written agreement to honour the pledge and require the
>   same of later buyers. [Section 2.8](ACD-1.4.txt#L190-L194) addresses transferees directly
>   and [Section 5.3](ACD-1.4.txt#L324-L329) extends the covenant as far as the law allows.
>   Neither requires that chain of written undertakings. The pledge adds a safeguard at sale.
>   If the seller fails to obtain the writing, neither text alone tells us whether the user
>   can enforce the promise against the buyer.
>
> These are differences in the promises. They leave open any independent patent defence
> and do not rule out writing a separate grant that preserves both protections.
>
> Richard Fontana, writing from opensource.org, said of explicit patent language that the US
> government might standardise on for use with CC0: *"I would welcome OSI review of that."*
> (2016-12-13). ACD asks for a review of that general shape, a dedication with a patent grant in one
> text. They were not speaking of ACD, or of a grant that reaches models and outputs.
>
> **What still stands against ACD here.** The effect can be had without ACD. What ACD adds is one
> text that can be reviewed once, not a legal result that is otherwise out of reach. Fontana also
> recorded that separate patent grants beside approved licences had been used by some companies
> *"without significant controversy"* (2016-12-01). ACD does not make its patent grant travel
> visibly either, because Section 10.2 lets a recipient pass the Work on without the notice or the
> text. Whether a later owner of a patent is bound is a question for a separate promise and for
> Section 2.8 alike, which binds successors only *"to the fullest extent the law permits"*. For
> someone content with two documents, an approved licence with no conditions and a promise of that
> width is a sound choice. Whether one text is worth another licence is for the committee to judge.

**⚠ 2026-12-25 に英語の答えを書き直した。** 旧文は次の 4 点で、手元の記録と食い違っていた。(1) **CC0 自身が OSI の承認を受けていないこと**を、この答えは書いていなかった（同じ冊の §1・§1.4 には在る）。承認済みのライセンスが要る人には、CC0 と誓約の組は出発点にならない。(2) *"the strongest alternative I have been offered"* と書いていたが、ACD にこの案を出した人の記録は無い。記録に在るのは、別の提出への発言と、CC0 をめぐる一般の議論である。(3) 差を「二文書に分かれること」に置いていたが、B10 の H1-f は、二文書だから効かないとは言えないと既に書いている。立つのは、審査の単位が 1 本の本文かどうかである（`SUBMISSION-MATERIALS-OBJECTIONS.md` の H1-f の行・`gap-measurements.md` §1.133・§1.160）。(4) 「そういう誓約が在れば自分は使う」と、AI が書いた一人称でオーナーの意思を約束していた。旧文は git の履歴に在る。

**なぜこう答えるか**: 効果の差を主張すると、「0BSD に誓約を足せばよい」の一言で崩れる（`against-2.md` #276 の (e)）。**効果は別の道でも出せると先に認め、残る差を「審査を受けた 1 本の本文かどうか」に絞る**と、相手が原文で確かめられる形になる。
**逆側**: 差は細くなる。Ingo 氏の文は条件を足した React の特許の文についての個人の見解で、条件の無い誓約を横に置く形まで否定したとは限らない。Fontana 氏が、良い慣行か・オープンソースとしての地位に影響するかを問う中で、一部の他社が大きな論争なく取ってきたと書き添えた道は、承認済みのライセンスだけを見れば OSI の承認のまま残る。1 本であることに新しいライセンス 1 つ分の値打ちが在るかは、この答えでは決まらない。

---

## 6. 族をまたぐ判断基準（読み手が自分で当てはめられる形）

> **English:**
>
> If you are deciding whether ACD-1.0 is the right choice, first check three reasons not to choose it:
>
> 1. **Do you want anything back?** If yes — attribution, source, share-alike — do not use
>    this. Use a permissive licence with a notice condition, or a copyleft licence. ACD-1.0
>    asks for nothing and Section 10.3 says that a request is not a condition.
> 2. **Do you want to restrict any use?** If yes — non-commercial, non-military, no-AI, no
>    managed service — do not use this. Sections 4.1–4.3 grant broad permissions and
>    do not reserve those uses. The scope of a grant and conditions on exercising it are
>    separate questions; ACD’s text answers both in favour of the recipient.
> 3. **Are you unwilling to make the patent grants in Sections 8.1 and 8.4?** If yes,
>    do not use this. Those grants reach claims you own or control now or in future,
>    within their stated scopes. Holding such patents is not itself a reason to reject
>    ACD if you are willing to grant those permissions. Section 8.3 says that, as to
>    the acts Sections 8.1 and 8.4 describe, nothing in the Dedication reserves or
>    preserves a claim they reach. *(2026-12-01: matched to the ACD-1.4 text.)*
>
> If all three answers are "no", the remaining question is whether an existing unconditional
> licence already covers your case. If your work is software only, and you do not care about
> patents, TDM reservation, or machine-generated authorship, **0BSD is simpler and I would
> recommend it over this**.

**なぜこの節を置くか**: 採用検討者への誠実さであり、同時に**「自分のライセンスを売り込んでいない」ことの証拠**になる。**条件が合うなら 0BSD を薦める**と書けることが、proliferation の指摘に対する最も強い姿勢である。

---

## 7. この比較で意図的に扱っていないもの

| 扱っていないもの | 理由 |
|---|---|
| 各ライセンスの**条文の正確な引用** | 引用は誤りが混入しやすく、本書の主張は**構造の違い**にあって字句の差ではない。字句が必要なら一次資料を見るべきである |
| OSI 承認の有無の一覧 | 時点依存で腐る。**承認一覧は OSI の公開ページが一次資料**であり、ここに写すと drift する |
| バージョン差（GPL-2 と GPL-3 の詳細等） | 本書の論点（条件の有無・方向）はバージョンを跨いで同じ |
| 「どちらが優れているか」 | 比較の目的は**別物であることの説明**であって優劣ではない |

**扱わない理由を書いておくのは、抜けではなく判断であることを示すため**である。

---

**Lost?** [`QUESTION-INDEX.md`](QUESTION-INDEX.md) indexes every worked entry in this directory by
the question it answers. [`AS-OF.md`](AS-OF.md) lists which claims about the outside world were
verified when. [`ACD-1.0.against.md`](ACD-1.0.against.md) is the case against approving this.

## gap の測定（§1.96 / §1.97 / §1.104）は別ファイルへ移した

**§1.96（grant を逐語で当てた）/ §1.97（承認済み 141 本の全数）/ §1.104（我々の主張を本文に当てた）は
[`ACD-1.0.gap-measurements.md`](ACD-1.0.gap-measurements.md) に移動した**（2026-09-25）。**節番号は変えていない。**
本書は条項の比較、移した側は **gap の主張の測定**で、同じ用途の全数表 [`ACD-1.0.gap-census.md`](ACD-1.0.gap-census.md) と読み手が重なる。
