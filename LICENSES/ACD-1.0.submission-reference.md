---
file: LICENSES/ACD-1.0.submission-reference.md
audience: OSI license-review participants / licence reviewers / 監査人 / 次のセッションの実装者
last-updated: 2026-12-31
clause-numbers: ACD-1.4
canonical-ref: LICENSES/ACD-1.0.submission.md (事実の箇条は §B.0・送る文はオーナーが書く。**これを貼らない**) / LICENSES/ACD-1.0.against.md / LICENSES/AS-OF.md
---

# ACD-1.0 — 提出文の背後にある参考資料（**貼らない**）

**2026-09-09 に `ACD-1.0.submission.md` から切り出した。** 節番号は変えていない
（`§1`〜`§5`）ので、既存の `submission.md §4c` 等の参照は**本書の同じ節へ解決する**。

**なぜ分けたか。** `submission.md` は「**書くために何を確かめるか**」（§A の要求情報・§B.0 の事実・
§C の SPDX 依頼の欄・§D の送信前チェック・§E の来歴の記録）で、読み手は**送る人**である。送る文面は持たない。
本書は「**送ったあとに、審査者が具体的な質問をしたときに指し示す先**」で、読み手は**審査者**で
ある。**同じ文書に置くと、送る人が貼ってはいけないものを貼る危険が残る** ——
`submission.md` §B.0 は 3 度にわたり「§1〜§5 を貼るな」と書いていたが、
それは**同居している限り必要な警告**だった。分けたので、その危険は構造的に消える。

**規模の理由もある**: 分割前の `submission.md` は 976 行で advisory (950) を越えていた。
**BLOCKING (1000) に当たってから動くのでは遅い**（`file-size-budget.md` の二層設計）。

---

### B.1a 送り状の項目を確認する場所

2026-11-23 の材料化に合わせ、ここに残っていた ACD-1.0 向けの完成メールを外した。現在の提出対象、本文の添付方法、steward、実使用、識別子は [`ACD-1.0.submission.md`](ACD-1.0.submission.md) §A・§A.0・§B.0 に集めてある。これらは事実の材料で、送信する語はオーナーが書く（`REVISION-PROTOCOL.md` ゲート 0）。旧メールは本ファイルの git 履歴に記録として残り、送信文の候補にはしない。

---

### 1. Why a new licence is necessary

*(Rewritten 2026-12-25, issue 21530. Until then this part gave three reasons, in the words of ACD-1.0: training, patents and machine-generated material. The facts for the submission ([`ACD-1.0.submission.md`](ACD-1.0.submission.md) §B.0 item 4), [`REVIEWERS.md`](REVIEWERS.md) and the prepared answer to the same question ([`ACD-1.0.review-responses.md`](ACD-1.0.review-responses.md) Q1) had already stopped counting the first and the third as reasons.)* Section numbers are those of **ACD-1.4**, the version to be submitted.

OSI asks the submitter of a new licence to [*"Describe what gap not filled by currently existing licenses that the new license will fill"*](rounds/2026-09-14-osi-normative-pages-snapshot.txt#L28), and among its standards is that the licence [*"must fill a gap that currently existing licenses do not fill"*](rounds/2026-09-14-osi-normative-pages-snapshot.txt#L28).

**The gap is one combination.** We found no approved licence that does all three of these:

1. **It licenses the licensor's patents past the work itself**, for models and outputs made by processing it (§8.4). The licence reaches a claim *"only where the feature that infringes it results, in whole or in part, from the content of the Work"*. A claim on a training method, or on a model structure, stays outside if the Work neither teaches nor embodies it and it does not come from the Work's content; if the Work teaches the method, §8.4 reaches the claim even when the recipient chose the method *(corrected 2026-12-29)*.
2. **It puts no condition on the recipient** in respect of the Work, other than in the recipient's capacity as a Dedicator (§10.1).
3. **It gives the licensor no way to end the patent licence under its own terms**, including when the recipient sues (§8.2).

**Where it would matter.** An author publishes code that teaches a method on which the author holds a patent. Someone trains a model on the code and sells the model, and the model, or what it writes, carries out the method. Under 0BSD, MIT-0 or the Unlicense nothing is said about patents, and whether a permission is implied, and whether it follows the method into a model that is sold, is left to the law of each country. Under ACD-1.4 the author has licensed the claim in words, with nothing for the seller or the buyers to comply with. The difference lies in what happens after training. For the training run alone, the patent grant of BlueOak-1.0.0 can be wider than ACD's ([`ACD-1.0.gap-measurements.md`](ACD-1.0.gap-measurements.md) §1.135). And if the seller passes on the model but no copy of any part of the code, that sale does not trigger the notice conditions of BlueOak-1.0.0 or UPL-1.0. What then differs from those two is the reach of the patent grant (for BlueOak, whether selling or using the model is something done *"with this software"*; for UPL, whether the model is listed in `lrgrwrks.txt`, and that the grant is made to a *"person obtaining a copy"*, which such a buyer is not), and BlueOak's requirement to agree to its rules.

**How it was checked.** The grant clauses of 149 texts were read: the 141 that SPDX marks as OSI-approved, and eight that are only on OSI's own page.

| Texts | Number | What is missing |
|---|---|---|
| No condition on the licensee: 0BSD, MIT-0, the Unlicense | 3 | item 1: none of them uses the word *patent* |
| A patent grant that names something beyond the work: CERN-OHL-P, S and W-2.0 (*Products*), UPL-1.0 (*Larger Works*) | 4 | item 2: each carries a condition. Item 3: all but UPL-1.0 also say when the permission ends. (Item 1: none of them names models, and UPL-1.0 reaches only what `lrgrwrks.txt` lists) |
| A patent grant tied to the work, but not limited to the claims that the licensor's own contribution infringes: BlueOak-1.0.0, EUPL-1.1 and 1.2 | 3 | items 2 and 3: each carries a condition, and each says when the permission ends. (Item 1: how near each comes is set out below the table) |
| The other texts SPDX marks | 131 | items 1 and 2: each carries a condition, and any express patent grant stays with the work, the contribution or, in some, works derived from it (below) |
| Only on OSI's page | 8 | item 2: each carries a condition |

**How near the three in the third row come to item 1.** BlueOak licenses *"everything with this software"*. That covers training on the software; whether it follows a model that is used apart from the software, the text does not say (part 2 below). EUPL's patent sentence stops at what is needed to use the rights granted *"on the Work"*. But EUPL-1.2 defines the Work as [the *Original Work* or its *Derivative Works*](https://opensource.org/license/eupl-1-2), and leaves how far that goes to the copyright law of the country that its Article 15 names. **So where that law treats a trained model as a derivative work, the EUPL patent licence can follow into the model, and it can then reach further than §8.4**: it has no limit like *"results, in whole or in part, from the content of the Work"*, so it could also cover a claim on the model's structure. We accept that reading as possible. What EUPL would still lack is items 2 and 3. Its Article 5 would then generally require a distributed model to be licensed under EUPL or a compatible licence, with its source, and its Article 12 ends the rights automatically on a breach.

**The same question reaches the row of 131.** AFL-3.0 and OSL-3.0, for example, license patents to make, use and sell the *Original Work* and *Derivative Works* (their section 2), though only for claims embodied in the original as the licensor furnished it. Each of the 131 carries a condition, so the result does not depend on how that question is answered.

*(Corrected 2026-12-29: this table put all seven in one row, as grants that "can reach past the work". That did not match the count of four and three in `ACD-1.0.submission.md` §B.0 and `REVIEWERS.md`, and the point about derivative works was missing.)*

The sorting is in `ACD-1.0.gap-measurements.md` §1.97 and §1.133, and the text-by-text table is in [`ACD-1.0.gap-census.md`](ACD-1.0.gap-census.md). It is a reading by AI models, not by a lawyer, and five of the last eight were read through a tool that returns a page's text, not as files. A different reading of one grant clause could change the result.

**What is not offered as a reason.** ACD-1.4 also speaks about training and data mining (§6.1), database rights (§7) and machine-generated material (§9). None of the 141 texts names machine learning or data mining. But a missing word is not a missing permission: *"for any purpose"* may well cover training, and §6.5 says itself that §6 *"states expressly what Sections 3 to 5 and 8 would in any event permit"*. Two parts have a limited effect of their own, and neither is needed for the case: §§6.2 and 6.3, on opt-out signals, matter where a recipient relies on a statutory exception instead of the licence, and §12, on moral rights, has a precedent in EUPL. The effects are compared one by one in `ACD-1.0.gap-measurements.md` §1.134.

**What stands against this gap.**

- **Each part has a neighbour.** CERN-OHL-P-2.0 licenses patents for *Products*, which can be read to include a trained model (part 2 below). What is left is that reach without its conditions and without its ending.
- **Another route gives much the same effect.** An author can publish 0BSD and a separate, unconditional patent promise. What ACD adds to that is one text that can be reviewed once, not an effect that could not be had otherwise.
- **A combination may not be enough.** Of the nearest recent proposal, a dedication with a permission behind it (PUWL), Richard Fontana wrote on 2025-10-01: *"I think the rationale you give for the license is fine, but I don't see the point of the license itself. As far as I can tell you are just combining a bunch of existing highly permissive permission grants, so OSI would have to end up examining each of them other than the Unlicense which has already been approved."* ([the message](rounds/2025-10-license-discuss-puwl-fontana-point-of-the-license-observed.txt#L42-L46)). The cost they name, that each part not already approved has to be examined, applies to all of ACD: it is written in its own words, so no part of it has been reviewed before. Our answer is item 1, a patent licence that follows the Work into models and outputs, which we did not find in any existing permission. It is the only answer we have.
- **We found no one close to the decision who has supported a patent grant that reaches models or outputs** ([`ACD-1.0.against-2.md`](ACD-1.0.against-2.md) #305), and no one but the steward has used ACD.
- **A text now under review comes close.** MG0-2.0 is also without conditions and also grants patent rights (part 1a below). If it is approved first, this comparison has to be made again with it in the set.

*(For the maintainers: the example above and item 1 quote §8.4 of ACD-1.4, which reaches a feature that results from the content of the Work. The 1.7 draft (its Section 2.3(b)) names four routes: a feature the Work teaches, one it embodies, one extracted from its content, and one learned from its content alone or with other material; and it reaches only a claim the Dedicator controls (`CHANGES-ACD-1.7.txt` items 1.7-18 and 1.7-19). *(2026-12-27: this named two of the four.)* On the day the version to be submitted changes, both have to be matched to its text again.)*

If one approved licence is shown to give the same combination, with the same reach and limits, that is a recorded ground for withdrawing this one ([`ACD-1.0.review-responses-meta.md`](ACD-1.0.review-responses-meta.md) Q20). Whether the combination is enough is for OSI to judge.

### 1a. Two other AI-native instruments are already before this list

Stated here because the gap argument above is weaker if it is read as "nobody else is working
on this," which was never true and is not claimed.

**OpenMDW-1.1** (Linux Foundation) and **ModelGo v2** (MG0-2.0 and MG-BY-2.0, National
University of Singapore) are in review. Both are drafted for machine learning model materials:
OpenMDW's subject matter is "one or more machine learning models (including architecture and
parameters); and all related artifacts (including associated data, documentation and software)";
ModelGo’s is the Model plus Complementary Materials, excluding datasets used for
pretraining, training, adapting or evaluation (the [9 December 2025 resubmission](https://lists.opensource.org/pipermail/license-review_lists.opensource.org/2025-December/005945.html)).

**Which question does the adopter need to answer?** For a model release, identify the weights, configuration, code, documentation and data being offered. Compare which components each text covers and which notices the adopter can maintain. Naming model artefacts is one selection criterion; it does not settle suitability for every release. On the criteria where the model licences are stronger, we say so: OpenMDW names the artefacts a model release consists of, has an institutional steward, and has been through counsel, which ACD does not (`against.md` #1, #4, #10). ACD's question is *how do I release any work so that machine processing of
it is unencumbered?*, and it reaches a model either as a Work released under it or, through §6.4 and §8.4,
as something resulting from Computational Use of a Work (2026-11-30: this sentence said "only because a model is a work",
which does not hold for ACD-1.4).

**Where their coverage exceeds ours.** OpenMDW licenses **trade secret rights** expressly;
ACD-1.4's Covered Rights (§1.5) do not name them, and whether "any right of similar effect" reaches them
is not settled by the text. For restricted weights, identify the holder of the alleged trade secret and any separate confidentiality undertaking. Naming trade secret rights in a grant does not itself establish authority to release a third party’s confidential material. (Whether licensing a trade secret has legal
effect was itself questioned in OpenMDW's review, so the point is contested, not settled.)

**Where ours differs.** ACD-1.4 imposes no condition upon a recipient in respect of the Work, other than in a recipient's capacity as a Dedicator (§10.1),
where OpenMDW requires the agreement and notices to be retained and MG-BY requires attribution and
a modification notice. ACD-1.4 has no patent retaliation (§8.2). OpenMDW-1.1 covers specified patent/copyright litigation with a response exception;
MG-BY-2.0 §5, as replaced on 2026-09-23, addresses specified patent actions against anyone over the Licensed Materials. The triggers and primary texts are set out in
[`ACD-1.0.comparison.md` §1.5](ACD-1.0.comparison.md). For ACD-1.4, the absence follows from the structure
(§8.2: a retaliation provision would be a condition, and §10.1 admits none), but many reviewers regard defensive
termination as a feature.
ModelGo’s definition excludes models developed by transferring patterns from Output.
That exclusion is not a use prohibition. ACD-1.4 §8.4’s express patent permissions for
computational results must be compared to ModelGo’s grants by the rights and acts they
cover; the definitions alone do not establish which instrument is more permissive.

**Neither of those two differences holds against MG0-2.0.** *(Added 2026-12-25; until then this part compared only OpenMDW and MG-BY.)* McCoy Smith called it [*"a -0 version of these licenses, with no"*](rounds/2026-09-07-license-review-modelgo-call-for-comments.txt#L35) *"obligations on licensee"*, its steward wrote that [*"MG0 has no obligations"*](rounds/2026-09-08-license-review-modelgo-duan-cites-us.txt#L42) and that it [*"does not contain a patent-assertion termination provision"*](rounds/2026-09-24-license-review-modelgo-final-call-observed-3of3.txt#L244), and it grants patent rights. An early draft did ask for a copy of the licence; that was removed. Our reading of its December 2025 text found one limit, on naming the Licensor in publicity without consent. So "unconditional, with patents, for the AI era" does not describe ACD alone among the texts under review. **What is left is the starting point.** MG0-2.0 is for someone releasing a model; training datasets are outside what it licenses, and models distilled from output are outside its derivatives. ACD-1.4 is for someone releasing any work, code or data included, and §8.4 licenses the Dedicator's patents for the models and outputs made from it. For releasing a model and nothing else, MG0-2.0 may well be enough, and a lawyer drafted it. If it is approved, the comparison in part 1 must be made again with it in the set.

**The proliferation question this raises.** Not "is ACD-1.0 different from OpenMDW and ModelGo"
— it is, in subject matter and in conditions. It is whether the adjacent question is worth a
separate instrument when two others are already in flight for the neighbouring one. That is a
judgement for the list. `ACD-1.0.comparison.md` §1.5 sets out the full comparison, and
`ACD-1.0.against.md` #28–#31 record what this comparison costs our case.

### 1f. A shorter no-notice licence, offered for its moral-rights clause, is also before this list

**PMP-SBsSL 1.1** went to `license-review` on 2026-12-15. It is the nearest text now in review on ACD's no-condition side, so a reviewer who followed that thread may ask what ACD adds to it. It is not approved, and in our copy of the archive (last fetched 2026-12-24 00:01 UTC) no decision on it appears; the comparison with approved licences is part 2 below.

| | PMP-SBsSL 1.1 (as submitted) | ACD-1.4 |
|---|---|---|
| Stated gap | [*"a simple no-attribution license with explicit, narrowly limited treatment of moral rights across jurisdictions"*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-observed.txt#L33-L35) | the combination in part 1 above; moral rights are not one of the reasons given |
| Conditions on a recipient | none on notices, licence text or stating changes | none in respect of the Work, other than as a Dedicator (§10.1) |
| Moral rights | waiver; where that is not effective, an authorisation to exercise and a promise not to assert, [*"solely to the limited extent strictly necessary"*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-observed.txt#L94) | waiver (§12.1); a covenant and a consent to *"any act"*, in every jurisdiction (§12.2); not for false attribution (§12.5) |
| Patents; machine learning; database rights; successors | not named | §8; §6; §7; §2.8 |
| Length (whitespace-separated words, title to last clause) | 569 | 5,879 |
| Legal help stated | [*"A lawyer assisted me"*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-observed.txt#L61); no separate formal review | none (part 5 below) |

**What this takes away from our case.** Moral rights cannot carry the argument for ACD. PMP-SBsSL covers them in one paragraph, and an approved licence, EUPL, already waives them (part 2). The steward of PMP-SBsSL asked the list whether its moral-rights clause [*"provides a meaningful gap"*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-observed.txt#L39); in the messages we hold, nobody has answered yes. If moral rights are all an author needs, ACD is ten times the reading for the same end.

**What is left** is the combination in part 1: a patent grant that reaches models and outputs, with no condition and no ending under the text (§§8.2, 8.4, 10.1). PMP-SBsSL does not name patents, or text and data mining, which ACD names (§6) but does not count as a reason. That is absence of words, not proof of absence of effect: its grant is *"for any purpose"*, which may well cover training, and Pamela Chestek wrote in the same thread that where a licence is silent on patents [*"it is a rationale belief that there is an implied license"*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-18-observed.txt#L190).

**What reviewers said there that lands on ACD too, or harder.**

- **Detail as a risk.** Chestek: [*"Sometimes specificity causes more problems than it solves."*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-observed.txt#L314) ACD is the longer and more specific text.
- **Object code named in the terms.** McCoy Smith read that as an OSD 2 problem; Richard Fontana and Chestek disagreed. ACD-1.4 §§1.3 and 4.2 name it as well (`against-2.md` #355).
- **Breadth of the moral-rights consent.** Shuji Sado wrote that under Japanese law an author [*"can consent to particular uses of a work"*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-18-observed.txt#L26). PMP-SBsSL's *"strictly necessary"* is nearer to that than the *"any act"* of ACD-1.4 §12.2. ACD also gives the covenant not to exercise, which they treat as a separate route.
- **No legal review.** Of the OSD 2 point, McCoy Smith wrote that [*"this is the sort of problem that legal review likely would have caught"*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-17-observed.txt#L403-L404), and that it was not clear to Smith what was meant by the statement about a lawyer quoted in the table above. No lawyer has drafted or reviewed ACD, so this lands harder on ACD.
- **A comparison with CC0 was asked for on the first day** ([Kevin P. Fleming](rounds/2026-12-license-review-pmp-sbssl-1-1-review-observed.txt#L129)). Ours is in [`ACD-1.0.comparison.md`](ACD-1.0.comparison.md) §1.4.

Two objections raised there do not reach ACD-1.4: neither its name nor its terms carry a company or project brand, and it has no "or any later version" clause for a steward to control. No lawyer has checked this comparison.

### 1c. Section 6 states the Dedicator's own position, not a policy

*(Rewritten 2026-12-25, issue 21532, in the words of **ACD-1.4**, the version to be submitted. Until then this part said that under Section 6 "no reservation is made, and none will be". The second half is not in the text: see the fourth row of the table.)*

**The warning.** In the review of OpenMDW, Stefano Maffulli wrote that the training-data question "is the center of the whole open source ai definition debate and IMO won't be solved by a license but needs to be solved at the policy level", and that a licence review should not be "encumbered by policy discussions" ([`ACD-1.0.against.md`](ACD-1.0.against.md) #38). Section 6 is the part of ACD that the warning could reach.

**The answer.** Section 6 does not say how text and data mining ought to be regulated. It says what one Dedicator does with that Dedicator's own rights, and Section 2.7 limits the whole text in the same way.

| Question | What ACD-1.4 says |
|---|---|
| Does the Dedicator reserve anything when applying the text? | No. The Dedicator *"makes no Reservation in respect of the Work and expressly declines to make one"* (§6.2) |
| What of a signal around the Work, such as a robots directive or a header a host adds? | So far as the Dedicator's own rights are concerned it is not *"to be read as a Reservation, whatever its form and whoever placed it there"* (§6.2) |
| What if a Reservation was made earlier, or is made later? | The Dedicator *"withdraws it and disclaims reliance on it, to the fullest extent the Dedicator is able"*, *"whether before or after this Dedication was applied"* (§6.3) |
| Does the Dedicator **promise** not to make one later? | **No.** Declining is not a covenant, and Section 14.2, which keeps breaches of the covenants outside the limit of liability, does not name Section 6 (errata [E113](ACD-1.0.errata-2.md)). An opt-out imposed as a contractual term is different: Section 5.2(b) is a covenant not to impose, by contract, terms of service or any other collateral means, an obligation in respect of the Work. ACD-1.6, which is not submitted, adds the promise in its Section 3.1 |
| What of another rightsholder's Reservation? | It stands. The Dedicator *"has no power to withdraw it"*, and only disclaims reliance (§6.3) |

**What the missing promise costs a recipient.** Little in law, as we read the text, and we have had no legal advice. The licence is granted for any purpose (§4.1), nothing permits the Dedicator to withdraw it (§2.2), and the Dedicator covenants not to assert the Covered Rights (§5.1). A later opt-out would matter where a recipient cannot rely on any of these and has to rely on a statutory exception instead, such as Article 4 of Directive (EU) 2019/790, whose paragraph 3 makes the exception depend on the rightholder not having expressly reserved the use (`rounds/2026-11-16-eu-tdm-and-conflict-of-laws-snapshot.txt`, a copy made through a tool). It would then turn on whether a court accepts a withdrawal made in advance. In practice there is a second cost: a crawler that obeys a signal without reading the licence will skip the Work, and under ACD-1.4 the Dedicator who placed that signal, if it imposes no obligation on anyone, has, in our reading, broken no promise.

**Why say any of this, if the licence already covers training?** Section 6.5 concedes that Section 6 *"states expressly what Sections 3 to 5 and 8 would in any event permit"*, and adds that it *"operates on its own footing"*. Where an opt-out is made by a signal, a signal that nobody can attribute leaves a reader unsure. Section 6.2 answers that for the Dedicator's own rights, for this Work, and for nothing else. It is not offered as a reason for a new licence.

**What the list is therefore not asked to decide.** Whether opt-out regimes are good policy, whether training on lawfully accessible material should need permission, and whether the Open Source AI Definition should require open training data. None of these is needed to judge whether a text that makes no reservation meets the Open Source Definition.

### 1d. What the text says about its own subject matter, measured

The jurisdictional question in §1a — whether this list reviews licences for works that are not
software — is usually argued from intent. It can also be measured, and the measurement cuts
against us more sharply than the argument does.

**The operative text does not describe itself as a software licence.**

| Term | Occurrences in the whole text |
|---|---|
| "program" | **0** |
| "executable" | **0** |
| "software" | **2**, both in the explanatory preamble; **none in the operative terms** (ACD-1.0 also used it once in §8.3's reasoning, which ACD-1.4 removed — trial T71, errata E85) |
| "source code" / "object code" | 1 each, inside §1.3's list (§1.2 in 1.0) of what a Work may be, alongside documentation, data, metadata and audiovisual material |

**For the ACD-1.4 text counted above, this is a scope objection.** The 1.0 count differs because its operative §8.3 also contained the word “software”. A reviewer reproducing the table should use the frozen 1.4 file. If the criterion is that OSI reviews software
licences, an instrument whose operative provisions never mention software is further from that
line than one that does. §1.3 (§1.2 in 1.0) places source code in a list where it is one item among six. A
reviewer inclined to draw the line strictly has the text on their side, and I am not going to
argue that "any Work" quietly means "software".

**Read the other way, the Work definition states the intended breadth.** The label
“software” alone does not establish another licence’s limits: [UPL-1.0](https://opensource.org/license/upl-1.0)
defines Software to include associated documentation and data, and
[GPL-3.0 §0](https://opensource.org/license/gpl-3.0) defines Program over copyrightable works.
Those definitions must be read before claiming that a dataset or documentation corpus needs
an extension. ACD §1.7 defines Computational Use over its broad Work definition; that is an
express drafting choice, not proof that incumbent licences cannot cover non-code material.

**What this does not resolve.** Whether the OSD, written for software, is the right instrument
to judge this by. That question is live in another review as this is written (§1a), and it will
not be settled by pointing at word counts in either direction. What the counts do settle is that
the question is not marginal here: **this is not a software licence with data provisions bolted
on, and it does not read as one.**

### 1e. Why one document, and what would have to be true for that to be wrong

A structural objection has been put to another AI-era submitter on this list, and read from a
table of contents it is the shape of ACD-1.0. Pamela Chestek, `license-discuss` 2026-03-29:

> *"It seems that you are trying to do **three different things with one document**: (1) create
> a system for identifying the provenance of code, (2) apply a license and (3) optionally state
> that someone is waiving a claim to copyright they might have. I don't see any reason why
> purpose (1) is tied to purposes (2) and (3)… **Doing (2), and (3) optionally in the same
> document, is unnecessarily complicating things.**"*

ACD-1.0 has a dedication (§3), a licence (§4), a covenant not to assert (§5), express permission
for text and data mining (§6), database rights (§7), patents (§8), a statement about
machine-generated material (§9), moral rights (§12), and rules governing the document itself
(§16). **That is a long list, and the objection is not answered by saying the list is long for
good reasons.** It is answered, if at all, by what kind of thing each item is.

**The objection has two parts, and the distinction below answers only the first.** The second is that applying a licence and optionally stating a waiver in the same document is an unnecessary complication. It can be read to reach ACD's dedication (§3) beside its licence (§4). The only reason this section gives for keeping those together is Section 2.4, below, and a reviewer may find that it does not answer the point.

**The distinction I am relying on is between a purpose and a right.** What the first part names
is a *provenance-identification system* — an informational mechanism that is not a grant, not a
waiver, not a covenant, and which could be attached to any licence or to none. Bundling it with
legal operations ties two things that need not travel together, and a reader has to decide which
of them a given sentence belongs to.

**Most of these sections concern the identified Work.** Section 16 also governs copying, naming and translating the licence document. Under §§10.5 and 16.6 those document rules impose no condition on use of the Work. §3 surrenders, §4 grants,
§5 covenants, §6 permits, §7 and §8 and §12 do the same over a different right, and §9 states
what is not represented. The Work identified in §1.3 (§1.2 in 1.0) anchors the grants. Section 16 also addresses a different object: the words of the instrument. **The nearest thing here to a declaration is §9.2, and
it is a refusal to represent rather than an information system**: it tells a recipient that the
Dedicator makes no representation that any right subsists in any part of the Work and asserts no right in Machine-Generated Material, which is a statement
about the grant's own reach.

**What would make this answer wrong.** If any section could be lifted out and applied to a
different work, or to no work, without changing what the others do, then it is a separate purpose
and belongs in a separate document. I do not think any of them can be, but that is the test, and
it is the reviewer's to apply rather than mine to assert. On that test Section 16 is the case the
text itself concedes: Sections 16.4 and 16.5 govern the licence text as a document, and a person
can copy or modify that document without applying it to any Work (Sections 10.5 and 16.6). What
keeps the grants in one file is Section 2.4, which gives each of them an independent footing over
the same Work; the distinct subject matter of the document rules, and the possibility of
separating them, remain costs of that choice.

**⚠ Two objections in this family pull in opposite directions, and I cannot satisfy both.** Rob
Landley has argued on this list that one instrument should carry one kind of right, which would
mean splitting §§3–8 apart. Chestek's objection is that unrelated purposes should not be bundled.
Elsewhere Piana and Chestek have both warned against leaving rights out, which is an argument for
keeping them together. **A submission cannot satisfy all three by rearranging the same material.
It can only say which principle it follows and why.** ACD-1.0 follows: one Work, one document,
distinct provisions for the rights in that Work, and separate rules for the instrument itself.

### 1b. Whether an instrument of this kind is reviewable at all

This question comes before the others, so it is answered first. The quotations are the words of **ACD-1.4**, the version to be submitted *(rewritten 2026-12-25, issue 21501; until then this part quoted ACD-1.0)*.

**The rule.** OSI does not approve a public-domain dedication by itself. The Committee's recommendation on the Unlicense ([the notice of June 2020](https://lists.opensource.org/pipermail/license-review_lists.opensource.org/2020-June/004890.html)) states the rule and the way past it in one sentence: the text "is an attempt to dedicate a work to the public domain (which, taken alone, would not be approved as an open source license) but it also has wording commonly used for license grants." If ACD-1.4 were only a dedication, the correct outcome would be that it falls outside what this list reviews.

**ACD-1.4 is not a dedication taken alone.** Section 3 surrenders the rights. Section 4.1 is a grant in the usual words: "The Dedicator grants You a worldwide, royalty-free, non-exclusive, irrevocable, perpetual, sublicensable, and transferable licence to exercise all Covered Rights in the Work for any purpose whatsoever." Section 4.4 joins the two: the licence "is granted independently of Section 3, and not as a fallback for it: it is granted whether or not Section 3 is effective", and "You are not required to determine whether Section 3 is effective in any jurisdiction, and no permission granted here depends on that question or on how it is answered." What a court would make of the pair is a question of its law, and no court has been asked.

**CC0 joins the two differently.** [CC0 §3](https://creativecommons.org/publicdomain/zero/1.0/legalcode.en#s3) grants its licence to the extent the waiver is judged invalid or ineffective, effective from the date CC0 was applied, and adds a promise not to exercise what remains. It does not make the recipient decide first whether the waiver failed. So the difference is one of wording, not a finding that ACD's form works better in court.

**The precedent for reviewing this form is the Unlicense**, a dedication with the words of a permission beside it, submitted in March 2020 and approved that June. It shows that the form can be reviewed. It does not show that ACD should pass: OSI's process says that [*"Approval of a license with the same or similar terms in the past does not bind the OSI to approval of a newly submitted license"*](rounds/2026-09-14-osi-normative-pages-snapshot.txt#L28) (`against-2.md` #239).

**Two arguments from that review reach this text.**

- **"This is not a license."** Stuart Langley, a lawyer who said they did not advise clients to use it, read the Unlicense's second paragraph ("Anyone is free to ...") as [*"a description of what the author thinks public domain means, not a clear intent to convey rights."*](rounds/2020-05-license-review-unlicense-veto-observed.txt#L312) Pamela Chestek had asked why the same paragraph was not [*"an expansive license"*](rounds/2020-03-to-04-license-review-unlicense-cited-observed.txt#L46) *"grant that covers all situations?"* The measure they gave, for a commercial licence they would let a client sign, was [*"conventional, well-trodden language of license such as"*](rounds/2020-05-license-review-unlicense-veto-observed.txt#L45) *"Licensor grants X rights"*, and Sections 4.1, 8.1 and 8.4 of ACD-1.4 each say that the Dedicator grants You a licence. They were not writing about ACD, and nothing shows that they would accept it. The wider form of the objection, that one text should not be both, was put to another submission in 2025 and is row O10 of [the objection map](ACD-1.0.objection-map.md).
- **If nobody has to pass the licence on, how good is the disclaimer?** Josh Berkus noted that the Unlicense has no such requirement, [*"making me wonder how effective the"*](rounds/2020-05-license-review-unlicense-veto-observed.txt#L351) *"warranty disclaimer is."* This lands on ACD at least as hard, because Section 10.2 says expressly that You need not "reproduce any notice" or "retain this file". The recipient's permissions do not depend on the notice (Sections 2.3 and 4.6). The Dedicator's protection may, and that loss is the Dedicator's (`ACD-1.0.review-responses-clauses.md`).

**No court has ruled on a text like this. Should approval wait until one does?** *(added 2026-12-29, issue 21954)* The OSI process and definition pages that we copied on 2026-09-14 do not ask for a ruling. But one reviewer has given the lack of one as a reason not to recommend a licence, so that case comes first.

- **Against ACD.** On 2018-05-04 Bruce Perens, who signed in the same thread as a [*"license review committee member"*](rounds/2018-05-license-review-nosa-resolution-perens-new-norms-observed.txt#L180), would not recommend NASA's NOSA 2.0. Perens described approval as advice that a licence is [*"otherwise reasonable and likely not to yield surprises in court"*](rounds/2018-05-license-review-nosa-resolution-perens-imprimatur-observed.txt#L74-L75). NOSA relied on a legal thesis, and Perens wrote: [*"Attorneys have opinions but courts have not ruled. So, I can't say that the license will behave as intended in court. Nor can I recommend before a court finds on the issue that OSI promote this interpretation over one that the software is unrestricted."*](rounds/2018-05-license-review-nosa-resolution-perens-imprimatur-observed.txt#L78-L81) We know of no ruling on several points that ACD-1.4 relies on. Examples are whether people whom the Dedicator never dealt with can hold the Dedicator to its promises (§5.3), and when a feature of a model *"results, in whole or in part, from the content of the Work"* (§8.4). What a surrender under §3.1 does differs by country.
- **What is different.** NOSA's open question was whether a contract can restrict material that is in the public domain. The reading Perens would not displace was the one that leaves the software unrestricted. ACD-1.4 imposes no duty on a recipient in respect of the Work, other than as a Dedicator (§10.1). If a surrender fails, the licence in §4.1 does not depend on it (§4.4). If no right subsists, §9.2 takes nothing from the freedom a recipient already has. So a court that rejects part of ACD-1.4 may leave a recipient with fewer permissions than the text states. That is a real loss to someone who relied on it, but it is not a duty that the text had hidden. The exception for a Dedicator is real: a person who submits a Contribution becomes one by default (§2.6; against #15).
- **What else is on record.** Lawrence Rosen, urging a decision on CC0 on 2012-03-08, wrote that CC0, [*"like most other of our FOSS licenses, I might add -- has never been tested in court"*](rounds/2012-03-license-review-cc0-incompliant-patents-observed.txt#L156-L157). CC0 was not approved. In the review of the Unlicense a lawyer wrote that [*"its uncertain whether a court would treat it as a license"*](rounds/2020-05-license-review-unlicense-veto-observed.txt#L43); it was approved the next month. In 2020 the Committee recommended the Cryptographic Autonomy License while saying that the reach of its copyleft [*"will be limited by how each country interprets copyright rights"*](rounds/2020-02-license-review-cal-chestek-text-severability-7-6-observed.txt#L75-L76).
- **What this leaves.** An open legal question has not stopped every approval. For the Unlicense, the Committee could record that the lawyers who opined agreed; ACD-1.4 has no lawyer's opinion at all (point 2 below). That, more than the missing ruling, is the gap a reviewer can press. The view of 2018 is one member's and not a decision, and no lawyer has checked this comparison (register: against #3, #14).

**Five ways in which the Unlicense precedent is stronger than ACD's case.**

1. **It was already in wide use, and that counted in the review, for the committee's chair among others.** It was a request for *legacy* approval. Berkus: [*"The Unlicense is already in wide use, as opposed to proposed but new"*](rounds/2020-05-to-06-license-review-unlicense-attorneys-cleared-observed.txt#L77) *"licenses"*. Chestek, then the chair, of ambiguity in the text: [*"also give more latitude to licenses in widespread use than new ones."*](rounds/2020-05-to-06-license-review-unlicense-attorneys-cleared-observed.txt#L129) ACD-1.4 is a new licence. One repository, the steward's own, applied it from 2026-11-23 to 2026-12-04, and none applies it now.
2. **It rested on legal advice.** The same recommendation says: "The lawyers who opined on the issue, both US and non-US, agreed that the document would most likely be interpreted as a license and that the license met the OSD." No lawyer has reviewed ACD-1.4 (§5). It offers the structure of its text instead, and that is less.
3. **It was measured by a lighter standard.** For a legacy licence the process today considers the [*"historical context of the license and the common understanding of its meaning"*](rounds/2026-09-14-osi-normative-pages-snapshot.txt#L28). For a new one it adds standards of its own, among them that it [*"must fill a gap that currently existing licenses do not fill"*](rounds/2026-09-14-osi-normative-pages-snapshot.txt#L28) (part 1 above, §4a). ACD-1.4 is judged by the second.
4. **It is short.** Its faults were those of a brief text. ACD-1.4 has 16 sections and 80 clauses and meets the opposite criticism, that it is too long for what it does (`ACD-1.0.review-responses-meta.md` Q17).
5. **It was not put in a general category.** The Committee recommended "Special Purpose", "because of its intended nature as a dedication to the public domain", and not the popular-licence category that the submitter had asked for. OSI has since revised the names. A narrow placement is the most that ACD could expect.

**If the list's view is that Section 4 does not make this a licence**, ACD-1.4 is not a candidate for approval in its present form. `ACD-1.0.review-responses-meta.md` Q20 records that as a ground for withdrawing, not for redrafting during the review.

### 2. How ACD-1.0 differs from the closest OSI-approved licences

**The gap, in one sentence, stated so that it can be falsified.** No OSI-approved instrument
grants all three of these at once (section numbers of ACD-1.4, as in part 1): **(i)** a **patent
licence that survives the transformation of the work into a model** and the outputs of that model
(§8.4); **(ii)** **no condition on the recipient in respect of the Work**, other than as a Dedicator
(§10.1); and **(iii)** **no way for the licensor to end that patent licence under the licence's own
terms** (§8.2). **Each has a neighbour among approved licences. The three together do not.** Naming
the EU sui generis database right with its own verbs (§7.2) differs in what is stated, not in what an
unrestricted permission may already reach (`ACD-1.0.gap-measurements.md` §1.134), and is not counted. This is
checkable from the grant clauses themselves rather than from what the texts omit, and the
clause-by-clause reading is in `ACD-1.0.gap-measurements.md` §1.96.

**What this does not claim.** MIT's *"deal in the Software without restriction"* may well reach
those rights by implication; this submission does not argue that it does not. It argues that the
question is **left to interpretation**, and that for a work meant to be learned from — read by
systems that cannot litigate an implication — an express grant and an implied one are not the
same thing. That is a design argument, not a legal opinion, and no legal opinion has been
obtained (§5).

**Closest on "zero conditions": 0BSD.** [0BSD](https://opensource.org/license/0bsd) grants permission to use, copy, modify and distribute software for any purpose. The comparison below uses **ACD-1.4, the submission target**. ACD-1.0 remains available as the historical text; its different numbering and mechanisms are not the current comparison. These are express textual provisions, not a finding that every silent comparator lacks the corresponding legal effect.

| | 0BSD | ACD-1.4 |
|---|---|---|
| Subject matter | software | Work includes source code, object code, documentation, data, metadata, audiovisual material and collections (§1.3) |
| Patents | no express patent term | §§8.1–8.5 provide licences with their stated claim and causal limits; §8.6 adds a covenant without waiting for either licence to be held ineffective |
| ML / TDM | not named | §§6.1–6.5 state permissions and treatment of reservations; §§2.7 and 6.2–6.3 preserve other rightsholders’ rights |
| Sui generis database right | not named | §§7.1–7.2 address extraction and re-utilisation, to the extent of the Dedicator’s Covered Rights |
| Moral rights | not named | §12.1 waives to the extent each jurisdiction permits; §12.2 gives a covenant and consent for every jurisdiction, whether or not the waiver has effect. §§12.3–12.6 provide their limits, including false attribution and the extent the law permits binding successors |
| Machine-generated material | not named | §§9.1–9.4 address uncertainty about subsistence and origin without creating rights where none exist |
| Irrevocability / successors | no express provisions on these matters | §§2.2 and 2.5 address withdrawal and reliance; §2.8 binds successors in respect of the Work to the extent the law permits; §2.9 creates no insolvency trigger under the Dedication’s terms. Unlike 1.0, 1.4 does not declare the arrangement non-executory or settle how insolvency law treats it |

**On the moral-rights row, against us**: 0BSD is silent, but the approved EUPL-1.1 and 1.2 are
not — *"In the countries where moral rights apply, the Licensor waives his right to exercise his
moral right to the extent allowed by law"*. That is a precedent for addressing moral rights expressly, not a determination that
ACD-1.4’s distinct waiver, covenant and consent will work in every jurisdiction. Section 12.2
gives the covenant and consent for every jurisdiction; Section 12.4 states whom they bind,
to the extent the law permits. EUPL — two of the 141
approved texts, its versions 1.1 and 1.2 — is the only approved licence that mentions moral rights
([`ACD-1.0.gap-census.md`](ACD-1.0.gap-census.md); re-measured 2026-09-28 with German, Italian,
Spanish and Quebec-French terms as well: no other text refers to them).

The enumerated acts differ: [0BSD](https://opensource.org/license/0bsd) uses the broad
verbs use, copy, modify and distribute, for any purpose. ACD-1.4 §4.2 additionally names
sublicensing, communication to the public, public performance and display, rental and adaptation.
That is a difference in express wording. In particular, 0BSD already permits modification;
the absence of the word adaptation, or of the other listed verbs, does not by itself prove
that the corresponding act falls outside its grant. The broader legal-effect claim would
need a jurisdiction-specific analysis.

*Would 0BSD plus a separate patent grant do?* A sufficiently broad additional grant
can provide the same patent permissions; that alternative is acknowledged in
[`REVIEWERS.md`](REVIEWERS.md), “Why not an approved licence plus an additional permission?”,
and [`ACD-OSI-BOTTLENECKS-B10.md`](ACD-OSI-BOTTLENECKS-B10.md). A separate grant can also be
published with the work and made directly available to downstream recipients. ACD puts its
terms in one instrument, which may make them easier to identify, but that is not proof that
the alternative cannot achieve the same legal effect. Neither arrangement guarantees that
a downstream copy retains its notice: ACD-1.4 §10.2 itself requires no notice retention.
Whether integration warrants another approved licence remains the reviewer’s question.

**The best-known express patent licence: Apache-2.0.** It is a useful comparator,
although UPL-1.0, BlueOak-1.0.0 and BSD-2-Clause-Patent below carry fewer kinds of conditions.
[Apache-2.0](https://opensource.org/license/apache-2.0) §2 grants copyright permission over
the Work and Derivative Works. Its **patent** grant is different: §3 licenses the listed acts
with the Work only under claims licensable by the Contributor and necessarily infringed by
the Contribution alone or by its combination with the Work to which it was submitted.
Section 3 terminates patent licences for that Work when the recipient institutes patent
litigation alleging direct or contributory infringement by the Work or an incorporated
Contribution; it does not terminate them for every unrelated patent suit. Section 4 separately
sets redistribution requirements, including a licence copy, change notices, retained notices
and, where applicable, NOTICE attribution.

ACD-1.4 §§8.1 and 8.4 state their own claim and causal limits, §8.2 has no patent
retaliation trigger, and §10.2 requires no notice retention. Whether a particular trained model
is covered by Apache’s terms requires applying its definitions and §3 to that model and claim.
It cannot be settled by borrowing the wording of Apache’s copyright grant.

**Closest on "reaches beyond copyright": CAL-1.0.** This is the comparison a reviewer who knows
the approved list will reach for, and it is the one that most narrows the claim above.
CAL-1.0 §3.1(a) grants permission to *"take any action with the Work that would infringe the
**non-patent intellectual property laws of any jurisdiction** to which You are subject"* — which
does reach a sui generis database right, expressly and without naming it. **So it is not true
that no approved licence reaches these rights.** (Nor is it true that none treats a database as licensed material:
WordNet grants *"Permission to use, copy, modify and distribute this software and database"*,
though it names no right beyond that list; a full-text scan of the 141 approved licences finds
`sui generis` and `database right` in none —
[`ACD-1.0.gap-census.md`](ACD-1.0.gap-census.md).) Two differences remain, and they are the ones
that matter here. First, CAL-1.0 §3.1 opens *"Conditioned on compliance with section 4"*, and
§4 carries attribution, source-availability and Recipient-Data obligations; ACD-1.0 imposes no
condition of any kind (4.3, 10.1). Second, [CAL-1.0](https://opensource.org/license/CAL-1.0) §3.1(b) limits the patent
permission to claims embodied in the Work as distributed, and §3.2(a) excludes claims infringed
only because of modification or combination with another component. A trained model is not
automatically an excluded combination: one must identify the relevant Work, modification or
combination, and patent claim. Those limitations may exclude a claim that ACD-1.4 §8.4 reaches,
but the comparison must establish that result for the particular case. CAL’s conditions and
ACD’s absence of recipient conditions remain a separate textual difference.

**Closest on "a patent grant that reaches things made from the work": CERN-OHL-P-2.0**
(and its S and W variants, which share the definition). **This is the comparison that most
narrows the claim that no approved licence carries a patent grant past the work itself, and
until 2026-09-25 this dossier had not made it.** CERN-OHL-P-2.0 §6.1 grants a patent licence
*"to Make, have Made, use, offer to sell, sell, import, and otherwise transfer the Covered
Source **and Products**"*, and §1.4 defines a Product as *"any device, component, **work** or
physical object, whether in finished or intermediate form, arising from the use, application
or **processing** of Covered Source"*. **A reviewer can fairly read a model trained on Covered
Source as such a Product**, and nothing in the text excludes that reading. **So "no approved
licence grants patents that reach a trained model" should not be asserted. What can be
asserted is narrower**: no approved licence *names* models, parameters or outputs (census,
[`ACD-1.0.gap-census.md`](ACD-1.0.gap-census.md)). The remaining differences are the same kind
as with CAL-1.0. First, conveying a Product is conditioned: CERN-OHL-P-2.0 §4 permits it
*"provided that You ensure that the recipient of the Product has access to any Notices
applicable to the Product"* — a duty to provide access to applicable notices when conveying such a model — whereas
ACD-1.0 imposes none (4.3, 10.1). Second, §6.2 terminates all rights on patent litigation
alleging that the Covered Source *or a Product* infringes; ACD-1.0 has no retaliation
provision (8.2). **Third, and against us**: CERN-OHL was drafted for hardware, where "things
made from the source" is the central case, so its authors had already solved in general terms
the structural problem Section 8.4 solves for one artefact, so the idea of a grant that
follows what is made is not ours. **Fourth (added 2026-11-03; narrowed 2026-11-04, after the clause was set against all 141 approved texts)**: CERN-OHL-P-2.0 §6.1 grants the licence
only for claims *"necessarily infringed by exercising rights under the Covered Source as
Conveyed by that Licensor"*. The straightforward reading makes that a limit tied to the source, of the same kind as
ACD-1.0's *"caused by subject matter contained in the Work as made available"* (§8.1), which
Section 8.4 leaves out on purpose (*"deliberately absent"*); on that reading a claim on a training
technique, or on a property of a resulting model that the source does not necessarily practise, is reachable under Section 8.4 and not
under CERN-OHL-P-2.0, even when the Product is made from the source. *(2026-11-04: that sentence describes 1.0. In ACD-1.4 a claim on a training technique is reached only where the Work teaches or embodies it, or the infringing feature results, in whole or in part, from the content of the Work; use of the Work alone is not enough. Corrected 2026-12-25: this note said "results from its use".)* **We do not rest the gap on that
reading alone**: if *"exercising rights under the Covered Source"* includes making and using Products, the difference
in claim scope narrows. **What holds on either reading is the combination** — a patent licence that reaches what is
made from the work, with no condition (CERN-OHL-P-2.0 §4 conditions conveying a Product) and no termination (§6.1
*"or where terminated by the Licensor for cause"*, §6.2) — and no approved licence has all three
(`ACD-1.0.gap-measurements.md` §1.133 partitions the 141 approved texts). The breadth is also the cost: it is recorded in `ACD-1.0.against.md`
#16, which a patent-holding organisation is likely to refuse.

**Who has to do what if the buyer only uses the model?** Assume a trained model qualifies as
a Product and both grants cover the same patented use. The seller gives access to applicable
Notices. The buyer exercises only the permission to use an already running model. Exclude
loading or configuring it (see [Make, 1.5](rounds/2026-12-24-approved-licences-cern-ohl-p-2-0-full-text-spdx-snapshot.txt#L55-L57)),
any further distribution and patent litigation. The buyer is neither a Dedicator nor a person
bound under ACD-1.4 §2.8. The buyer gets permission directly from the original grantor
([CERN-OHL-P-2.0, 1.7 and 2.2](rounds/2026-12-24-approved-licences-cern-ohl-p-2-0-full-text-spdx-snapshot.txt#L65-L84),
[6.1](rounds/2026-12-24-approved-licences-cern-ohl-p-2-0-full-text-spdx-snapshot.txt#L165-L174),
[ACD-1.4 §1.6](ACD-1.4.txt#L102-L106) and [§8.4](ACD-1.4.txt#L411-L425)).
The seller has no sublicensing step to perform for the buyer.

- **No onward delivery.** [CERN clause 4](rounds/2026-12-24-approved-licences-cern-ohl-p-2-0-full-text-spdx-snapshot.txt#L123-L127)
  gives the buyer no notice to pass on for use alone. Under [2.1 and 2.3](rounds/2026-12-24-approved-licences-cern-ohl-p-2-0-full-text-spdx-snapshot.txt#L76-L87),
  exercising a right counts as irrevocable acceptance, and the buyer must refrain from trying
  to restrict another licensee's rights. Clause 2.1 specifies no separate signature.
- **Change just one fact.** The buyer now tries, by contract, to stop another licensee exercising
  that same patent permission on its own copy of the model. CERN 2.3 addresses the attempt even if it fails.
  [Clause 7.4](rounds/2026-12-24-approved-licences-cern-ohl-p-2-0-full-text-spdx-snapshot.txt#L214-L216)
  reserves enforcement to a Licensor acting as such. The other licensee gains no third-party
  enforcement right from this prohibition.
- **ACD-1.4** requires [no acceptance](ACD-1.4.txt#L149-L152) and places
  [no corresponding duty on this buyer](ACD-1.4.txt#L357-L364). The [contract covenant](ACD-1.4.txt#L280-L294)
  binds the Dedicator, subject to [§2.8](ACD-1.4.txt#L190-L194). This gives the buyer more latitude
  but gives the other licensee less protection against the attempt. This comparison does not decide
  the separate contract's validity or establish a wider patent grant.

**Does the buyer have to cover the Licensor's costs?** Return to the buyer who makes no
attempt to restrict anyone. Assume the model is a Product but not itself
[Covered Source](rounds/2026-12-24-approved-licences-cern-ohl-p-2-0-full-text-spdx-snapshot.txt#L43-L53).
The Licensor is the seller. A third party sues the Licensor over the buyer's deployment. The
buyer's procurement rule bars even accepting a promise to hold a supplier harmless.
Under [CERN 2.1](rounds/2026-12-24-approved-licences-cern-ohl-p-2-0-full-text-spdx-snapshot.txt#L78-L81)
the buyer accepts the terms by exercising the patent permission. That includes the promise
at the end of [5.2](rounds/2026-12-24-approved-licences-cern-ohl-p-2-0-full-text-spdx-snapshot.txt#L147-L160).
This matters to procurement even if the Licensor never recovers a cent.

- **Use alone.** Does “such use” reach the buyer's operation alone?
  [5.1](rounds/2026-12-24-approved-licences-cern-ohl-p-2-0-full-text-spdx-snapshot.txt#L132-L145)
  puts the risk of Product use on the buyer, supporting a broad reading. But the nearer
  list in 5.2 names Making and Conveyance of a Product and omits mere use. On that narrower
  reading, ask how the claim relates to making or supplying the model before counting any costs.
- **The buyer also configures the model.** Configuration counts as
  [Making](rounds/2026-12-24-approved-licences-cern-ohl-p-2-0-full-text-spdx-snapshot.txt#L55-L57).
  A claim about that step now has an express link to the list. This does not settle liability.
- **ACD-1.4.** In either case [§§13–14](ACD-1.4.txt#L569-L599) disclaim warranties and limit
  liability without asking this buyer to cover the Dedicator's costs
  ([§6.4](ACD-1.4.txt#L357-L364), [§10.1](ACD-1.4.txt#L471-L473)).
  The Dedicator lacks that potential protection under ACD. The procurement rule is hypothetical,
  so this example alone cannot show demand for a new licence.

**Closest on "permissive, one condition, express patent grant": UPL-1.0, BlueOak-1.0.0 and
BSD-2-Clause-Patent.** **This is the question a reviewer is most likely to ask first — "why
not one of these?" — and until 2026-09-25 this section did not answer it.** All three are
approved and grant patents expressly. The shorthand "one condition" is misleading here.
The notices require different material, and BlueOak-1.0.0 also requires agreement to its
rules under *Acceptance*.

| | Condition | Patent grant reaches | Also |
|---|---|---|---|
| **UPL-1.0** | *"The above copyright notice and either this complete permission notice or at a minimum a reference to the UPL must be included in all copies or substantial portions of the Software."* | the unmodified Software, and the *"Larger Work(s)"* **listed in `lrgrwrks.txt`** | licensed material is *"software, associated documentation and/or **data**"* |
| **BlueOak-1.0.0** | Everyone receiving a copy of any part from you, modified or unchanged, must also get the licence text or a link to <https://blueoakcouncil.org/license/1.0.0>. Under [*Excuse*](rounds/2026-12-24-approved-licences-upl-blueoak-bsd-2-clause-patent-full-text-spdx-snapshot.txt#L64-L77), if anyone gives written notice of a *Notices* failure, taking all practical steps to comply within 30 days after notice preserves the licence. Failure to take those steps ends it immediately. | *"everything with this software that would otherwise infringe any patent claims they can license or become able to license"* | *"No contributor can revoke this license."* |
| **BSD-2-Clause-Patent** | Retain the copyright notice, conditions and disclaimer in source redistributions. For binaries reproduce all three in the documentation or other materials supplied with the distribution ([clauses 1–2](rounds/2026-12-24-approved-licences-upl-blueoak-bsd-2-clause-patent-full-text-spdx-snapshot.txt#L103-L105)). | Contributions alone, or in the combination they were added to *"at the time the Contribution is added"*; *"shall not apply to any other combinations"* | |

**When a short notice suffices.** Suppose a distributor passes on the entire unmodified binary.
Each copy carries the original copyright notice and the full name and version of the applicable
licence, with no link, licence text or other materials. Compare that delivery under each licence
separately. Naming the Universal Permissive License v1.0 gives the [reference the UPL allows](rounds/2026-12-24-approved-licences-upl-blueoak-bsd-2-clause-patent-full-text-spdx-snapshot.txt#L33).
The same format omits both alternatives under BlueOak and leaves out the conditions and disclaimer
under BSD-2-Clause-Patent. Adding the specified link meets BlueOak's *Notices* rule, leaving
*Acceptance* a separate question. If the distributor can keep that short notice, the UPL already
solves this notice problem. If even that notice must go, [ACD-1.4 §§10.1–10.2](ACD-1.4.txt#L471-L478)
require none from a distributor acting solely as a recipient. This tests only what must accompany
a copy, assuming the necessary patent permissions in each case.

**What this concedes on patents.** (i) **BlueOak's patent grant is not limited by activity**:
training a model on the software is something done *"with this software"*, so the act of
training is covered in terms — the difference from Section 8.4 is whether the grant also follows
the resulting model once it is used apart from the software, which BlueOak does not say. On
the act of training itself BlueOak can reach more: it has no causal limit, and ACD-1.4's
Section 8.4 reaches a claim only where the infringing feature *"results, in whole or in part, from the content of the Work"*, a feature the Work teaches or embodies being taken so to result *(2026-11-27: matched to the ACD-1.4 text.)* (`gap-measurements.md`
§1.135).
(ii) **UPL already names data as licensed material and already lets a licensor extend the patent
grant to designated downstream works** — a licensor could list a model in `lrgrwrks.txt`,
or use a designation covering future versions or a group of projects, as the
[official UPL FAQ](https://oss.oracle.com/licenses/upl/) explains. It need not be a separate act
for every future work. The difference is the need for that designation; Section 8.4 states its
own scope for Computational Use results. Neither text grants patents beyond its stated limits.
(iii) **The remaining difference on every row is the condition.**
ACD-1.0 has none (4.3, 10.1), and where the patent grants overlap, that is the whole of the case against these three — not the
patent grant, which they already have. *(Limit added 2026-12-27.)* The three notices attach to copies of the
software: UPL-1.0's to *"all copies or substantial portions of the Software"*, BlueOak's to *"a copy of any part of this software"*
passed on, BSD-2-Clause-Patent's to redistributions in source or binary form. Whoever passes on only a model that contains no such
copy may owe no notice for that delivery. What is then left is BlueOak's requirement to agree to its rules, and how far each patent
grant reaches (the table, (i) and (ii)). Whether a given model contains such a copy is a separate question. **A reviewer who thinks a single notice condition is not
a burden worth a new licence has answered the question against us, and that is a fair answer**
(see [`ACD-1.0.board-decisions.md`](ACD-1.0.board-decisions.md) on *"duplicative"*, and #84 on fungibility).

**Can a human contributor license a patent through a change that carries no copyright? (ACD-1.4, 2026-12-30)**

A developer adds a device routine. Running it alone necessarily infringes a claim only that developer owns and can license. Vary only the freedom to implement the same function. In A the developer writes original code and owns its copyright. In B the hardware dictates every instruction. Assume no copyright in B. The [US Copyright Office, Circular 61, p. 4](https://www.copyright.gov/circs/circ61.pdf#page=4) illustrates the distinction for revisions. It does not define a Contribution.

- **BSD+Patent.** Assume the developer grants under this licence, the routine is part of the licensed software and the recipient complies. [Paragraph (a)](rounds/2026-12-24-approved-licences-upl-blueoak-bsd-2-clause-patent-full-text-spdx-snapshot.txt#L107-L111) counts both licensed copyrights in A and *"non-copyrightable additions of contributors"* in B. No combination is needed. The [2016 review question about who grants](rounds/2016-01-license-review-bsd-plus-patent-approval-observed-1of10.txt#L280-L283) addressed [earlier wording](rounds/2016-01-license-review-bsd-plus-patent-approval-observed-1of10.txt#L71), which spoke only of copyrighted material in (a).
- **ACD-1.4 by submission alone.** In both cases the developer intentionally submits the addition to a repository offering the Work publicly with an ACD-1.4 notice, for inclusion in that Work. The developer neither opts out nor places a separate notice. In A, [§1.9](ACD-1.4.txt#L121-L128) and [§2.6](ACD-1.4.txt#L168-L170) make the developer a Dedicator of the routine, so [§8.1](ACD-1.4.txt#L388-L395) reaches the claim. In B, *"any modification"* and [§15.1](ACD-1.4.txt#L604-L607) favour inclusion. But if *"work of authorship"* requires expressive authorship even for a modification, submission alone supplies no grant from the developer. Lack of copyright alone does not settle that reading. [§2.7](ACD-1.4.txt#L184-L188) prevents reliance on the project’s own dedication for that claim.

**Practical limit.** The developer can apply ACD independently of §1.9 with a [notice on the routine](ACD-1.4.txt#L648-L667). [§§1.3–1.4](ACD-1.4.txt#L79-L89) refer to material and expressly count patent holders. BSD+Patent is clearer on B once granted. Neither this comparison nor receipt of the code proves the developer granted it.

### 3. Open Source Definition conformance → [`ACD-1.0.submission-osd.md`](ACD-1.0.submission-osd.md)

**この節は 2026-09-25 に `ACD-1.0.submission-osd.md` へ移した**（節番号はそのまま）。

### 3b. Where a reviewer could still argue, criterion by criterion → [`ACD-1.0.submission-osd.md`](ACD-1.0.submission-osd.md)

**この節は 2026-09-25 に `ACD-1.0.submission-osd.md` へ移した**（節番号はそのまま）。

### 3c. The OSI's own list of common reasons for rejection, item by item → [`ACD-1.0.submission-osd.md`](ACD-1.0.submission-osd.md)

**この節は 2026-09-25 に `ACD-1.0.submission-osd.md` へ移した**（節番号はそのまま）。

### 3d. Subject matter: why this is a software licence and where the overlap with an open-culture licence lies → [`ACD-1.0.submission-osd.md`](ACD-1.0.submission-osd.md)

**この節は 2026-09-25 に `ACD-1.0.submission-osd.md` へ移した**（節番号はそのまま）。

### 4. What is deliberately absent

Omissions are design decisions too, and the committee will ask about several of them.

**Each entry below now states what the absence costs, not only why it was chosen** (added
2026-09-20). Until then every item carried the favourable half alone, which was found by
auditing our own record after an adversarial reading pointed at one of them (`against.md`
#174). **An omission that only ever appears as a strength is being argued rather than
disclosed**, and this list is the wrong place to argue.

- **No patent retaliation.** Suppose R uses D’s program and counterclaims that the program directly infringes R’s patent when D runs it. Under [Apache-2.0 §3](https://www.apache.org/licenses/LICENSE-2.0), filing that counterclaim ends R’s patent licences under Apache for that Work. A suit over an unrelated product alone does not.
  [GPLv3 §10](https://opensource.org/license/gpl-3.0) prohibits a counterclaim alleging infringement by using the Program. Section 8 ties termination to unauthorised propagation or modification and provides for reinstatement. Filing alone does not establish that trigger.
  **What R keeps.** Under [ACD-1.4 §8.2](ACD-1.4.txt#L397-L405) and [§§10.1, 10.4](ACD-1.4.txt#L471-L490), neither suit costs R the patent permissions received from D. D loses that deterrent even against a competitor still using the program. Conversely, a user defending itself can counterclaim without forfeiting those permissions ([historical objection #174](ACD-1.0.against.md#L238)).
  **What R can assert is a separate question.** If R only received the program and has no [§2.8](ACD-1.4.txt#L190-L194) obligations as a successor or transferee, R made no patent promise by using it.
  Now suppose R intentionally submits its own patch for inclusion in the program through D’s public ACD-1.4 repository, without opting out ([§1.9](ACD-1.4.txt#L121-L128), [§2.6](ACD-1.4.txt#L168-L183)). R is a Dedicator for that patch.
  If D uses the patch as supplied and its content causes infringement of a claim R owns and can license, [§8.1](ACD-1.4.txt#L388-L395) licenses that use and [§8.6](ACD-1.4.txt#L435-L443) independently binds R not to assert that claim against D for that use. D can invoke the promise to the extent [§5.3](ACD-1.4.txt#L323-L328) allows. A counterclaim over that use can breach R’s promise without ending D’s grant to R. The patch alone gives D no such protection for an unrelated claim on D’s original code.
- **No attribution requirement.** Attribution is a real wish, so Section 10.3 separates the
  wish from the obligation: under this Dedication, any request the licensor makes in respect of the Work, however phrased and wherever
  expressed, is a request and not a condition *(2026-11-27: matched to the ACD-1.4 text.)*; not observing it is not a breach and narrows
  no permission. **Cost:** §10.2 allows redistribution without retaining an ACD notice, so nothing in the instrument carries provenance downstream. A later recipient may therefore have to look upstream for evidence of origin or dedication. A retained notice or a release record can still supply evidence, and §11.3 addresses false representations of authorship or endorsement.
- **No field-of-use restriction of any kind**, including the "ethical" restrictions now in
  circulation. Section 4.3 says expressly that the licence is not conditioned on them, and §5.2(b) is the Dedicator's promise not to impose, by contract or any other collateral means, an obligation in respect of the Work that the Dedication does not itself impose, other than under trademark rights or rights in a name or for a payment You agreed to make for providing a copy or for a service that is not permission to use the Work (OSD 6) *(2026-11-27: matched to the ACD-1.4 text.)*. **Cost:** a Dedicator who later
  objects to a particular use has no recourse under this instrument, and adopters who want
  such limits cannot get them here. **OSD 6 requires this; the cost is still real.**
- **No choice of law or forum.** Section 15.3 (15.7 in 1.0) supplies no agreed governing
  law or forum. **Cost:** the parties must assess the relevant jurisdiction, venue and
  conflict-of-laws rules for the dispute; this document does not settle the result. Silence
  does not give a plaintiff unrestricted choice or make the governing law unknowable in
  every case. For example, [28 U.S.C. §1391](https://uscode.house.gov/view.xhtml?req=granuleid:USC-prelim-title28-section1391&num=0&edition=prelim)
  limits venue for US federal civil actions, subject to other applicable provisions.
  The exposure is discussed in `review-responses-clauses.md`; §15.3 leaves those external
  rules in place rather than choosing one jurisdiction for all recipients.
- **No anti-DRM condition on the licensee.** Section 5.2 gives a different and
  narrower protection: in (a) the Dedicator promises not to assert the specified rights in
  technological measures or invoke anti-circumvention law against You, and its closing
  paragraph, to the fullest extent the law permits, authorises circumvention, in a use the Dedication permits, of measures applied
  by or on its behalf to a copy of the Work. ACD-1.0 to 1.3 instead promised not to apply such measures.
  **Cost:** this is not a prohibition on access controls imposed by every downstream
  recipient. A recipient may add controls, and a platform’s measure applied on its own
  account falls outside that authorisation (`against.md` #171). Section 2.7 also limits
  what the Dedicator can grant. The continuing permissions under ACD-1.4 therefore do not
  guarantee practical access to every copy or permission to defeat every third-party measure.

- **No barrier to translation.** Section 16.4 fixes the text that the name denotes, but
  Section 16.4 (16.5 in 1.0) makes a translation an express exception: it may carry the name and the
  identifier so long as it is identified as a translation and states that the English text
  prevails. A rule that kept translations out would have put Section 16.4 at odds with
  Section 15.4 (15.8 in 1.0) and would have kept the licence away from readers who do not read English.
  **Cost:** a translation may drift in meaning while carrying the same name and identifier.
  Section 15.4 makes English authoritative, but **a reader who relies on the translation is
  misled in fact even where the text is right in law.**
- **No trademark licence.** Section 11.1 grants no general right in the Dedicator’s
  marks or name. Section 11.2 nevertheless provides that Section 11.1 does not restrict truthful nominative reference,
  including identifying the Work, its origin and its maker. **Cost:** adopting the Work does
  not itself confer a separate branding right, and §11.3 does not authorise a false claim of
  endorsement or association. It is therefore too broad to say an adopter cannot identify
  what it adopted. The historical notice also named the trademark carve-out while omitting
  the wider limits in Section 11.4 until errata E29 (`against.md` #173).
- **No provenance or disclosure requirement for AI output.** Section 6.4 says that, to the fullest extent the law permits, no enforceable claim arises against You, under this Dedication or under any Covered Right of the Dedicator, in respect of a model, output or other data resulting from Computational Use of the Work *(2026-11-29: matched to the ACD-1.4 text.)*; requiring their labelling would contradict the licence's central purpose.
  **Cost:** it sits against the direction transparency regulation is moving, and a reviewer
  may read it as the licence declining a duty the law is about to impose. **The answer is that
  a licence condition and a statutory duty are different instruments — but the tension is
  real, and it is not resolved by pointing at OSD 6.**

### 4a. Which track this submission is on, and what it does not ask for

**This is a new licence, not a legacy one.** The review process distinguishes the two: a legacy
licence is one already in widespread use for several years by a number of unaffiliated entities;
everything else is a new licence. ACD-1.4 was fixed in 2026 and only the steward's own repository has applied it (§5), so it is
unambiguously in the new-licence track and is expected to answer the questions that track asks:

| What the track asks | Where it is answered |
|---|---|
| What gap do existing licences not fill, compared with the most similar approved licence(s)? | §1 and §2 of this message; clause-level comparison in `ACD-1.0.comparison.md` |
| What legal review has it had, and was it drafted by a lawyer? | §5 and §E.1 — **no legal review, not drafted by a lawyer**, stated without hedging |
| Can others use it, or is it usable only by the submitter? | §4b below, with commands that verify each claim |

**What is not being asked for.** Approval would place ACD-1.4 in the set of licences that meet
the Open Source Definition. It would not make it recommended, popular, or preferred; those are
separate designations driven by adoption data, and this submission makes no claim to them.
Saying so up front is not modesty — conflating "conforms to the OSD" with "should be widely
used" is a common way for a submission to overreach, and the honest position is the narrower one.

**Timeline expectations are the reviewers', not mine.** The published process normally sets the Decision Date at 60 days after
the first submission, or 30 days after a revision but no earlier than 60 days after the first submission, and says it may be extended
([the page, as fetched on 2026-09-14](rounds/2026-09-14-osi-normative-pages-snapshot.txt#L28)). The two licences for AI
models that were in review this year both took longer, and in the copy of the archive we last fetched
(2026-12-26 08:35 UTC) neither has an announced outcome. Both drew real review.

| | ModelGo (MG0-2.0, MG-BY-2.0) | OpenMDW-1.1 |
|---|---|---|
| First submitted | February 2025 | August 2026 |
| Revised | several times; the third resubmission was in December 2025, and one clause changed again on 2026-09-23 | no resubmission |
| What the list did | questions in each round; on 2026-09-07 McCoy Smith wrote that those interested should have [*"one more chance"*](rounds/2026-09-07-license-review-modelgo-call-for-comments.txt#L42) to comment, under the subject "FINAL CALL FOR COMMENTS", and on 2026-09-16 they suggested changing the termination clause of MG-BY-2.0 | 86 messages in August 2026; 105 from 20 people when we counted on 2026-09-10 |
| Last message we hold | 2026-10-25, the author: [*"Any word on the vote for MG0 and MG-BY?"*](rounds/2026-10-25-license-review-modelgo-vote-inquiry-observed.txt#L40) | 2026-09-14 |

**ModelGo's author did get an answer, and it explains part of the wait.** After follow-ups in January, May and July 2026,
McCoy Smith replied on 2026-08-27, signing [*"on behalf of the Licensing Committee"*](rounds/2026-08-28-license-review-mccoy-review-cycle-observed.txt#L76).
They wrote that the time taken was [*"in part as a result of how your initial submission has"*](rounds/2026-08-28-license-review-mccoy-review-cycle-observed.txt#L36)
progressed, that the committee works [*"on a two-month review cycle"*](rounds/2026-08-28-license-review-mccoy-review-cycle-observed.txt#L56)
counted from the final submission, that the Board does not meet in August, and that the licences were
[*"on the agenda for the September meeting"*](rounds/2026-08-28-license-review-mccoy-review-cycle-observed.txt#L63).
*(Corrected 2026-12-26, issue 21634: until then this part said the author's follow-ups "have gone unanswered". The reply
was already in the archive when that was written, and we held a copy from 2026-09-21. It also gave OpenMDW's thread as 48
messages, an early count.)*

**What we take from this.** A revision moves the date, so the text should be settled before it is sent. That may not be
enough: the reply treats the author's message of 26 May 2026 as what appears to be the last re-submission, while saying that it does
not appear to have changed the text. A quiet list is
not a verdict: the reply above came about a month after the author's last follow-up and three months after the one in
May, and it came with a date for the Board.
**What it does not show:** a date for the Board does not mean an announced result. After 2026-09-23 (UTC) the only message in the final-call
thread is the author's question of October. The minutes of the September 24 meeting, the one the reply pointed to, do not name
ModelGo: the committee's report there lists four other licences it had rejected
([our copy](rounds/2026-11-15-osi-board-minutes-2026-09-24-snapshot.txt)), and the minutes do not say whether ModelGo was discussed
or put off. The minutes of the October Board meeting record that the committee had no licence to approve that month, and as we
read them do not name it either ([our excerpt](rounds/2026-12-15-osi-board-minutes-2026-10-23-snapshot.txt#L14), fetched through a tool, not a
byte copy). Two cases are too few to predict a third, and the archive records discussion, not every decision.

This submission sets no deadline, asks for no expedited handling, **will not read silence as a verdict**, and does not
treat repeated revision as failure. If the outcome is rejection, §E.2 already states what would cause the licence to be
withdrawn rather than re-argued.

### 4b. That the licence is not usable only by me

OSI's announcement that its revised review process was live (2023-09-26) said that the submitter of a new licence
would be asked to [*"provide examples of others’ potential use of the license to demonstrate that it is not a license that is uniquely usable only by the license submitter"*](rounds/2026-12-23-osi-blog-2023-09-26-how-the-osi-checks-new-licenses-snapshot.txt#L29-L29), as the License Review Working Group had recommended ([*"Provide examples of others’ potential use of the license to demonstrate that it is not a license that is uniquely usable only by the license submitter."*](rounds/2026-12-23-osi-blog-2023-01-26-license-review-wg-recommendations-snapshot.txt#L40-L40), 2023-01-26).
**The current process page (last modified 2024-03-13) does not list this item**, and no record we have read says why
it is absent (`ACD-1.0.review-readings-13.md` §1.591). It is answered here anyway: the announcement is OSI's own
statement, and a reviewer may still ask. Richard Fontana, reviewing another licence in 2019, judged it unlikely that it [*"would see any adoption by any other licensors (perhaps not itself a reason for nonapproval but I think worth thinking about)"*](rounds/2019-04-license-review-cal-approval-observed-9of61.txt#L24-L26)
(`ACD-1.0.against-2.md` #349). Two kinds of evidence are offered: what the text structurally is, and who
else would plausibly reach for it.
*(Corrected 2026-12-23: this paragraph began "OSI's review process asks a submitter to show that a new licence is
not uniquely usable only by the submitter", which attributed the item to the current process page. The item is in
OSI's 2023 announcement and the Working Group's recommendation, not in that page; `ACD-1.0.review-readings-13.md`
§1.591, whose reading (3) quotes the earlier sentence.)*

**Structural evidence (verifiable in one command each).**

| Property | How to check | Result |
|---|---|---|
| Search the frozen file for the steward’s surname, the repository keyword, GitHub and HTTP(S) URLs. Other names or project-specific dependencies require separate inspection | `grep -icE "yokoi\|portfolio\|github\|https?://" LICENSES/ACD-1.4.txt` | **0** (the same in ACD-1.0, measured 2026-11-30) |
| No placeholder or replaceable text in the operative clauses (`<year>`, `[name]`, templates) | `grep -oE "<[^>]+>\|\[[^]]*\]\|YYYY" LICENSES/ACD-1.4.txt \| grep -c .` | **1** (the same in ACD-1.0, measured 2026-11-30) — the only hit is §16.1's recommended-notice template *"Full text: &lt;location of this file&gt;"*, a blank the adopter fills in **their own notice**, not in the licence; the licence text itself is never edited. *(Corrected 2026-09-24: this row used `<[a-z]+>`, which cannot match a multi-word placeholder, and reported **0**. Our own `spdx.xml` marks that blank as an `<alt>` variable.)* *(Corrected 2026-12-22: the command counted lines and saw only `<...>`, `[year]` and `[name]`. It gives 1 for every frozen version from 1.0 to 1.6 alike, but ACD-1.6's notice example in 10.1 has three blanks, `[Name or pseudonym]`, `[date]` and `<location of this file>`, two of them on one line. The command now counts each blank, in either bracket, and gives 1, 1 and 3 for 1.0, 1.4 and ACD-1.6. When the submitted version changes, this row, the "one blank" in §4b's summary rows, and the same words in `REVIEWERS.md` and `submission-osd.md` (OSD 8) say three. Blanks in a sample notice are not new: the revised Unicode licence was approved with its copyright notice and years as "fill in the blanks" (against #260); the other side, as #260 says, is that it was a revision of a licence already approved, and in ACD-1.6 the notice is introduced by "for example", so an adopter need not use it and a reader may ask what fills a blank the adopter leaves out.)* |
| No word in the clauses that points to one adopter's own material (*this repository*, *our project* and the like). One such word would make the next adopter edit the text before using it | `sed -n '/^-\{40,\}[[:space:]]*$/,$p' LICENSES/ACD-1.4.txt \| tr '\n' ' ' \| grep -oiE "\b(this\|our)[[:space:]]+(repository\|repo\|project\|website\|web[[:space:]]+site\|site\|package\|program\|software\|product\|codebase)\b" \| grep -c .` | **0** in ACD-1.4, and 0 in ACD-1.6 (measured on its draft, 2026-12-22). The command starts at the separator line because the header above it describes the file and *"is not part of the Dedication"*, as the header says. A header can hold such words: the header of the 1.6 draft said, in capitals, that the draft was not applied to this repository, and the header of the fixed ACD-1.6 says that it is, so a search over the whole file finds hits above the line only. ACD-1.0 has no separator line, so run as given the command prints 0 only because `sed` prints nothing; for ACD-1.0, drop the `sed` step and search the whole file (`tr '\n' ' ' < LICENSES/ACD-1.0.txt \| grep -oiE …`), which also gives 0. The line breaks are joined first, so a phrase split across two lines is still found; replacing every *the Work* with *this repository* in a copy of ACD-1.4 (`sed 's/the Work/this repository/g'`) makes the command report 79. CI applies the same pattern, below the line, to every version (Check 441g, since 2026-12-22). *(Added 2026-12-22, issue 10856: this table checked names, URLs and blanks but not words that point to the adopter's own material, which leave no name to search for.)* **Limit:** like the first row, this finds only the listed words. An indefinite *"a repository"*, in the definition of Contribution (ACD-1.4 Section 1.9), names no one's material and is not counted. |
| Defined terms are generic role names, not identities | every term defined in the form `"…" means`, including a lower-case *the* (`grep -oE '"[A-Za-z][A-Za-z -]*" means' LICENSES/ACD-1.4.txt \| sort -u`) | **11** in ACD-1.4 — Computational Use, Contribution, Covered Rights, Dedication, Dedicator, Machine-Generated Material, Moral Rights, Reservation, Work, You, and *the Steward* (§16.5, a role defined for §16.4); 10 in ACD-1.0, which has no Steward. None names a person or project. *(Corrected 2026-11-30: this row listed 7, counting "Your" — which is construed, not defined — and leaving out Covered Rights, Moral Rights, Computational Use and Machine-Generated Material.)* |
| The application declaration is a separate file | read the root `LICENSE`: it names one version and the path of its text, and does not contain that text. It names ACD-1.6 since 2026-12-25 (`SPDX-License-Identifier: LicenseRef-ACD-1.6`, `LICENSES/ACD-1.6.txt`); it named ACD-1.4 from 2026-11-23 to 2026-12-04 and ACD-1.5 from then until 2026-12-25. For ACD-1.4 the SPDX field is `LicenseRef-ACD-1.4` while it is unlisted (FAQ A10) | Applied **by reference**, never by editing. *(Corrected 2026-12-25: this row said that `LICENSE` carries ACD-1.4, which a reader who opened the file after 2026-12-04 would have found untrue.)* |

The practical consequence: adopting ACD-1.4 requires **no edit to the licence text at all**. This repository applied ACD-1.4 by reference from 2026-11-23 to 2026-12-04, applied ACD-1.5 the same way until 2026-12-25, and applies ACD-1.6 since. Section 16.4 also permits identified translations and machine-readable re-encodings on its stated terms, so identical bytes across all adopters are unnecessary. The name fits a rule proposed on `license-discuss` in 2005 that OSI did not adopt, [*""The name of the license may not include a the name of an individual,"*](rounds/2005-03-license-discuss-behlendorf-no-names-in-license-name-observed.txt#L26-L26) [*"corporation, or other trademark.""*](rounds/2005-03-license-discuss-behlendorf-no-names-in-license-name-observed.txt#L27-L27), on the view that a licence is an [*"abstract (and intended to be re-used) device"*](rounds/2005-03-license-discuss-behlendorf-no-names-in-license-name-observed.txt#L35-L35), while most companies are probably used to certification processes that validate the company itself. The name *Autonomous Commons Dedication* carries no person's, company's or product's name. (Brian Behlendorf, 2005-03-09; the message does not state their role, and they had written as a board member in 1999. A reply in the same conversation objected that good existing names, BSD, GNU and Apache among them, contain such names. The readings numbered 1.598 in `ACD-1.0.review-readings-13.md`, in Japanese.)

**Who else might value its express wording, and where an effect beyond approved licences is shown.**

| Possible adopter | What the comparison establishes, and what it does not |
|---|---|
| A research group publishing a corpus intended to be trained on | The nearest unconditional licences do not expressly name text-and-data-mining or the EU sui generis database right. That does not establish that their broad permission fails to cover the activity: [0BSD](https://opensource.org/license/0bsd) permits use for any purpose, and [`gap-measurements.md` §1.134](https://github.com/yutapr0117-design/portfolio/blob/76e30c3af72d0de86b0fc440c11ce67142094a2d/LICENSES/ACD-1.0.gap-measurements.md?plain=1#L440) excludes §6.1 from the effect-based gap. ACD-1.4 states permission expressly and adds the Dedicator’s treatment of Reservations (§6.2–§6.3); that additional effect matters in the limited reservation cases identified there, and does not defeat another rightsholder’s rights (§2.7) |
| A standards body publishing a reference implementation | The public-domain-like effect is wanted **together with** a patent grant. CC0's exclusion of patents is precisely what stopped it at OSI; ACD-1.4 §8 grants, and §8.4 reaches models and outputs resulting from Computational Use of the Work |
| A publisher of machine-generated artefacts | MIT/BSD do not expressly discuss machine generation; their silence does not establish a requirement that copyright exist. The [MIT grant](https://opensource.org/license/mit) is broad, and where a particular right does not exist there is no need to license that right. ACD-1.4 §9 expressly addresses both cases (§9.2) and does not make permission depend on identifying machine-generated parts (§9.3). This is explicit treatment, not an effect-based uniqueness claim ([`gap-measurements.md` §1.134](https://github.com/yutapr0117-design/portfolio/blob/76e30c3af72d0de86b0fc440c11ce67142094a2d/LICENSES/ACD-1.0.gap-measurements.md?plain=1#L440)) |
| A public-sector or civic-data publisher in a jurisdiction where waiver is ineffective | A bare dedication can fail outright in such jurisdictions. Under ACD-1.4, §3.3 waives where the law does not permit surrender but permits waiver, and §4 grants the same rights independently of §3 and not as a fallback for it (§4.4), so a recipient does not depend on the surrender working (2026-11-30: this row said "§3 falls back rather than failing") |
| Anyone shipping assets with embedded metadata (images, audio, models) | The status of embedded metadata is usually left unstated. ACD-1.4 §1.3 (§1.2 in 1.0) includes metadata among the kinds of material a Dedicator can identify as the Work. For a photograph containing an outside agency’s caption, check the notice (§16.2) and who holds rights in the caption (§2.7) |

These examples do not depend on the identity of this project, but they do not prove that every
approved alternative is insufficient. The effect-based gap claim is the patent combination in
[`gap-measurements.md` §1.133](https://github.com/yutapr0117-design/portfolio/blob/76e30c3af72d0de86b0fc440c11ce67142094a2d/LICENSES/ACD-1.0.gap-measurements.md?plain=1#L288); §1.134 distinguishes that from the explicit wording of §6.1 and §9.
**Corrected 2026-11-30:** this table had treated silence on training and machine-generated material
as absence of permission and a requirement that copyright exist, and then called every example a gap.
Those claims exceeded the comparison. None of the examples is evidence of actual third-party adoption.
Evidence of demand would identify an independent adopter, the material it wants to release, and
the specific requirement an existing licence leaves unmet.

**A falsifiable test.** In an unrelated repository, use a file whose rights the adopter holds. Apply the notice in ACD-1.4 §16.1 to that file, using `SPDX-License-Identifier: LicenseRef-ACD-1.4` while unlisted and pointing to the frozen [ACD-1.4 text](ACD-1.4.txt). Check whether this requires changing the licence body. This tests the application procedure; it does not establish actual third-party use. If any step required editing the licence body, the claim in this section
would be false. It does not.

**What this section does not claim.** It does not claim adoption. No project applies ACD-1.4
now: the only one that has is the steward's own repository, until 2026-12-04, as §5 below states. Reusability and adoption are different
properties, and the requirement here is the former.

**The published standard, in both halves, for ACD-1.4.** The first standard for new licences asks that a licence
[*"can be used by any licensor without changing the terms or having the terms achieve a different result for a different licensor"*](rounds/2026-09-14-osi-normative-pages-snapshot.txt#L28).

- **Without changing the terms: yes.** The table above is the evidence. Pamela Chestek, a member and former chair of the
  Committee, applied this half to another submission on `license-review` on 2026-04-18: [*"OSI will not approve licenses where the title refers to a particular"*](rounds/2004-to-2026-license-lists-rule-census-cited-observed-6of6.txt#L90)
  [*"person, entity or software or that have them "hard coded" into the"*](rounds/2004-to-2026-license-lists-rule-census-cited-observed-6of6.txt#L91) licence. ACD-1.4's title and terms name none.
- **Without a different result: not in every respect.** The terms are the same for every Dedicator, and none of the terms on the
  Work names or sorts Dedicators. What they give still depends on what the Dedicator holds and on the law: a Dedicator with no
  patents licenses none (§8.1, §8.5), and where moral rights cannot be waived the covenant and the consent do the work instead
  (§12.1, §12.2). The Committee's 2020 recommendation to approve CAL met the patent kind of difference and did not count it
  against the licence, but it was written before this standard existed. The quotation and its limits are in the
  standards table of [`REVIEWERS.md`](REVIEWERS.md) and in `ACD-1.0.against.md` #129.

**What this property was called on these lists, and the one point that does not come out clean.** The
OSI's own License Proliferation Report names a category of *"Non-reusable licenses"* —
*"licenses in this group are **specific to their authors and cannot be reused by others**. Many,
but not all, of these licenses fall into the category of **vanity licenses**"* — a definition
quoted on `license-discuss` in one 2020 thread by Richard Fontana (2020-03-31, from the report) and
McCoy Smith (2020-04-01, in a list of the OSI's current categories). On the same list in 2019, Marc Jones proposed four things a
reusable licence should not do (2019-02-11): three about reusing the licence text and one, the last row, about reusing the code under it. They added a point that is not in the table: a licence that in practice no company can comply with, such as one conditioned on a warranty disclaimer so broad that it would be void, should not be considered open source either. It is a proposal; we found no record that OSI adopted it. Measured against them:

| What Jones proposed excluding | ACD-1.4 |
|---|---|
| *"hard code a specific person/company as being the licensor and the code base being licensed"* | **Clear** — §16.3; the first grep above returns 0 and the second finds only the adopter's own notice blank in §16.1 |
| *"hard code the licensor being in an unreasonably privileged position"* | **Not clean: the Steward exception in §16.4 and §16.5. See below.** What runs the Dedicator's own way (§13, §14 and the last paragraph of §5.2) is in the standards table of [`REVIEWERS.md`](REVIEWERS.md) |
| *"required significant changes or modifications to the license text to be used by others"* | **Clear** — adoption requires no edit at all |
| *"If only the company sponsoring the license is capable of complying with the license"* | §10.1 imposes no condition on a recipient in that capacity. The Dedicator’s promises in §§5 and 12 are not limited to a named company; they still call for compliance by whoever undertakes them. **Corrected 2026-11-30:** this row said no one could fail to comply, which erased those promises. This answers the identity restriction in the question; it does not prove their legal enforceability |

**The Steward exception, stated here rather than left to be found.** ACD-1.4 §16.4 lets anyone copy the text
verbatim and lets anyone distribute a modified text under a different name. What it closes is the name
"Autonomous Commons Dedication" and any identifier in the `ACD-` number family, *"except by the Steward"*, and
only for *"a new version under a version number and identifier that no earlier text the Steward or a former Steward
has published, other than a draft identified as such, has borne"*. So the limit is not on every earlier text: a
number that only a labelled draft, or only a text published by someone else, has borne is still open to the Steward
*(corrected 2026-12-29; this said "no earlier published text", a tighter limit than §16.4 sets)*. §16.5
defines the Steward as whoever first published the text under its name and identifier, or the person to whom the
role was last assigned. That is a power held by one party and written into the licence.

**Approved licences write the same kind of power into their text.** MPL-2.0 names its holder: [*"Mozilla Foundation is the license steward."*](rounds/2011-12-license-review-mpl2-fogel-submission-text-contributor-version-observed.txt#L432)
It adds that, except as Section 10.3 provides, [*"no one other than the license steward has the right to modify or"*](rounds/2011-12-license-review-mpl2-fogel-submission-text-contributor-version-observed.txt#L433)
[*"publish new versions of this License."*](rounds/2011-12-license-review-mpl2-fogel-submission-text-contributor-version-observed.txt#L434) Section 10.3 then allows a modified version
[*"if you rename the license and remove"*](rounds/2011-12-license-review-mpl2-fogel-submission-text-contributor-version-observed.txt#L448) references to the steward's name. CPL-1.0 says
[*"No one"*](rounds/1999-to-2010-license-discuss-licence-name-and-steward-assignment-observed.txt#L186) [*"other than the Agreement Steward has the right to modify this"*](rounds/1999-to-2010-license-discuss-licence-name-and-steward-assignment-observed.txt#L187)
[*"Agreement. IBM is the initial Agreement Steward."*](rounds/1999-to-2010-license-discuss-licence-name-and-steward-assignment-observed.txt#L188) GPL-3.0 §14 says the Free Software Foundation may publish new versions.
Against those three, ACD-1.4 names no holder. It also has no clause that offers a recipient of an existing Work a later version's terms,
as MPL-2.0 §10.2 and the CPL do, so a new version by the Steward changes nothing about a Work already dedicated.

**What that does not settle.**

- The three were approved before the present standards were published, and we have not checked whether their reviews discussed the point.
- Mozilla, IBM and the FSF are organisations, and IBM has said that it assigned the CPL role to the Eclipse Foundation (quoted by Richard Fontana, `license-discuss` 2010-09-06, in the file cited above for the CPL). ACD's first Steward is one person, so the power passes on only if that person
  assigns it, and the text does not say what happens if no one does.
- Jones's words are about the *licensor*. The Steward is not the licensor of anyone else's Work, so on its words the criterion
  may not reach the exception; but it does when the Steward dedicates its own work, and a reviewer may read the criterion as being
  about the text. §16.6, which says that §16.4 and §16.5 are not terms of the Work, does not answer that wider reading, and we
  do not offer it as if it did. McCoy Smith has read OSD 5 as reaching asymmetry of roles (`ACD-1.0.objection-map.md` O22), and
  we have not refuted that.
- MIT, 0BSD and the Unlicense need no steward in the text. ACD-1.0 had none either: it closed the name and the one identifier
  `ACD-1.0` to everyone alike, and paid for it with errata E14, since a modified text could circulate as `ACD-1.1`. The exception was
  added in 1.1 to close that, and every version since carries it (ACD-1.6 in its Section 10.5). A reviewer may prefer the other choice.

*(Rewritten 2026-12-25. The table was headed ACD-1.0, a version that will not be submitted, and answered "Clear" on the second
row, where the version to be submitted does not come out clean. The text also said that writing a steward into the licence, and not
operating one outside it, is unusual. MPL-2.0 and CPL-1.0 show that it is not. The half of the standard about different results was
missing. The earlier wording, with its dated notes on the 1.1 to 1.4 drafts, is in the history of this file; see also
`ACD-1.0.against.md` #160 and #221.)*

**And the label has been tied to a missing explanation, which is not a promise that giving one removes it.** On `license-review`
(2023-01-18) Bradley M. Kuhn wrote of another submission, the Open Logistics License v1.3, in these
terms: *"absent that explanation, this really does still look like a vanity license to me at
the moment"* — the explanation being why someone would need this licence instead of an existing
one. That question is answered in §1 and §2 above; the answer here is only that it is the same
question.

### 4c. What was verified mechanically, since it was not verified legally

No lawyer has read this. That is stated plainly in §5 and it is the weakest point of the
submission. It cannot be repaired by asserting confidence, so what follows is the opposite: the
narrow set of properties that **can** be established without counsel, each with the command that
establishes it. None of these substitute for legal review. They report the results of the listed checks on the stated inputs.
They do not establish that every mechanically detectable defect is absent.
A clause reference can resolve while pointing to a provision about a different subject.

**Current measurement scope (2026-11-30).** The selected submission target is the frozen `ACD-1.4.txt`, not the November 1 draft measured below. Reproduce its structural measurements with `python3 .github/scripts/measure_section4c.py 1.4`. That tool's output labelled "terms" starts after the status separator and includes the informative preamble; it is not the narrower operative-text count. These explicit boundaries reproduce the three word counts used here:

```sh
python3 - <<'PYCOUNTS'
from pathlib import Path
text = Path('LICENSES/ACD-1.4.txt').read_text(encoding='utf-8')
instrument = text.split('\n' + '-' * 80 + '\n', 1)[1]
operative = instrument[instrument.index('1. DEFINITIONS'):instrument.index('END OF TERMS')]
print('repository file including status:', len(text.split()))
print('dedication including preamble:', len(instrument.split()))
print('operative sections 1-16:', len(operative.split()))
PYCOUNTS
```

The results are **6,087 / 5,879 / 5,542**. All count whitespace-delimited tokens, including headings and clause numbers within the chosen span. The second count includes the end marker; the third stops before it. The length comparison below uses the dedication and operative spans; `wc -w` on the complete frozen repository file returns the first count.

**The condition words in ACD-1.4, counted and sorted (2026-12-28).** A reader who doubts "no condition on You" will search the text for the words that make conditions. This does it for 22 of them, on the terms below the separator line:

```sh
python3 - <<'PYCONDITIONS'
import re
terms = ' '.join(open('LICENSES/ACD-1.4.txt', encoding='utf-8').read().split('\n' + '-' * 80 + '\n', 1)[1].split())
words = ('shall;must;required to;obliged;obligations?;provided that;on condition;only if;subject to;may not;agree to;'
         'undertake to;covenant to;in exchange;in consideration;conditioned on;so long as;unless you;failure to;'
         'is required;requirements?;condition(?:s|ed)?').split(';')
hits = {w: {m.start() for m in re.finditer(rf'\b{w}\b', terms, re.I)} for w in words}
print({w: len(h) for w, h in hits.items() if h}, 'places:', len(set().union(*hits.values())))
PYCONDITIONS
```

It prints 46 places (*conditioned on* is counted under two words). Each was read in its sentence:

| What the word does there | Places | Where |
|---|--:|---|
| Says that there is no condition, obligation or requirement, or that something is not one | 29 | Preamble; §§2.3, 2.4, 2.9, 4.3, 4.4, 4.5, 6.1, 7.2, 8.2, 8.6, 9.3, 10.1, 10.3, 10.4, 10.5, 11.3, 11.4, 12.2, 16.1; the heading of §10 |
| Binds the Dedicator or a person who takes the Dedicator's rights | 6 | §§2.2, 2.6, 2.8, 5.2(b) (three words) |
| Sets how far a patent grant or the limit of liability reaches | 4 | §8.5 (three words), §14.2 |
| Another use: terms You may set for Your own recipients (§4.5), the least obligation upon You as a rule of reading (§15.1), a warranty word (§13.1), and what other instruments do (preamble, §8.2) | 5 | as named |
| **Restricts a person who distributes something** | **2** | **§16.4, on copies of the licence text, not of the Work** |

- **The last line is a real restriction, and it can fall on a recipient.** Someone who distributes a modified text of the Dedication may not keep its name or identifier, and a translation or a re-encoding may keep them only if it is identified as one, with the words unchanged (re-encoding) or a statement that the English text prevails (translation). §16.4 itself calls the last two *"conditions upon distributing the text, not upon any use of the Work"*, and §§10.5 and 16.6 say the same. Passing on the Work needs no copy of the text (§10.2).
- **What a word search misses.** §16.4 also says *"provided the words are unchanged"* and *"if it is identified as a translation"*, which no word on the list finds. Three provisions can matter to a recipient without any of these words: a person who submits a Contribution becomes a Dedicator as to it unless they say otherwise at the time (§2.6); a person may not impose what Section 5 forbids on material of which they are a Dedicator (§4.5, last sentence); and a payment You agreed to make for a copy or a service stays payable (§§5.1 and 5.2(b)). We read none of them as a condition on using the Work. A reviewer may weigh the first differently, since it works by default ([against #15](ACD-1.0.against.md)).

| Property | Command | Result |
|---|---|---|
| Locate the ten §1 definitions and the document-specific Steward definition | `grep -nE '"[A-Za-z][A-Za-z -]*" means' LICENSES/ACD-1.4.txt` | 10 terms, all in §1.1–§1.10; one more, *"the Steward"*, is defined for Section 16.4 alone in §16.5 *(2026-11-29: matched to the ACD-1.4 text.)* |
| No defined term is dead (each is used outside its own definition) | count occurrences of each term outside the clause that defines it | 10/10 used; the lowest is **3**, `Machine-Generated Material` (`Contribution` is 4 in ACD-1.4; in ACD-1.0 both were 3) |
| Section numbering is contiguous with no gaps | `python3 .github/scripts/measure_section4c.py 1.4` (output item 2) | 16 sections, numbered 1–16 without a gap. Counting headings alone would miss a repeated number replacing a missing one |
| Internal references found by the text audit resolve | `python3 .github/scripts/measure_section4c.py 1.4` | 86 references to 37 distinct targets, zero unresolved (re-measured 2026-12-02 after the tool was changed to capture more reference forms; 83 / 34 on 2026-11-30 with the earlier tool). Separately, all 41 descriptor clause references exist in the text |
| The text is pure ASCII | byte scan for values > 127 | **0** non-ASCII bytes. **Corrected 2026-11-01**: this cell read *"values > 137"* from 2026-09-13, when the row was moved into this file; ASCII ends at 127, and the result was always measured at 127 |
| **Every promise §B.0 makes about the repository resolves** | 2026-09-10 に手で掃引 —— 「in the repository」型の 4 つ（OSD 逐条 / 反対の読み方の対 / 比較 / 不利な事実の一覧）、本文の URL、backtick で名指しした 2 path（`FROZEN.md` / `REVIEWERS.md`）| **全部在る。****1 件は同日に自分で作って同日に直した** ——「The command is in the repository」と書いた時点で `measure_gap_claim.py` は無かった。**Check は作らない**: 失敗したのは path ではなく散文の約束で、backtick path を検査する gate はこの class を捕まえない ——**捕まえない gate は名前だけの gate** |
| **The gap claim in §B.0 is reproducible** | `python3 .github/scripts/measure_gap_claim.py` —— SPDX の `isOsiApproved` 全件の本文を取得して主題語を数える | **149 件・4 語すべて 0 件、`output` が `patent` の 250 字以内に現れるものも 0 件**（2026-09-10・SPDX 3.28.0）。**2026-09-25 に 3.29.0 で再実行: 154 件（うち deprecated ID 13）・同じくすべて 0 件。** **⚠ この欄は 2026-09-19 に 149 → 150 → 151 と誤って書き換わっていた** —— 不利な事実の件数（#150 / #151）を更新した一括の数値更新が、たまたま同じ値だった承認済みライセンスの本数まで押し上げた（下の借用ゼロの行も同じ）。**script 自身が「語の不在は効果の不在ではない」を印字する** |
| **Every capitalised term used as if it were defined is defined — or is covered by the number clause** | scan every capitalised word-run that is not sentence-initial, subtract the ten §1 terms, and read what is left | **clean.** The residue is `Covered Right` (the singular of a defined plural, which **§15.5** expressly provides for; §15.2 in ACD-1.0), the literal `SPDX-License-Identifier` tag, and ordinary prose. **An undefined term was among the reasons given for not approving the Zeppelin Public License** — the Committee's rationale gives it as an example of poor drafting: *"A 'contribution' is not defined, which means it might not be a derivative work … which would violate OSD 9"* ([`review-corpus.md` §1.69](https://github.com/yutapr0117-design/portfolio/blob/76e30c3af72d0de86b0fc440c11ce67142094a2d/LICENSES/ACD-1.0.review-corpus.md?plain=1#L104)) |
| **The sentence-length profile, measured with the method stated here and re-run against the comparators** | `python3 .github/scripts/measure_clause_clarity.py --fetch` — split at `. ; :` before a capital **or a clause number**, count whitespace tokens per sentence, and run the same instrument over the SPDX `licenseText` of Apache-2.0, MPL-2.0, EPL-2.0, OSL-3.0 and CDDL-1.0 | **Re-measured 2026-09-28, and three of the four claims this row used to make do not survive the method it describes.** ACD-1.0: **175 sentences, mean 26.0, median 23, longest 81 words, 10.3% over 45 words**. Against the five: **mean is fourth shortest of six** (OSL-3.0 24.4, MPL-2.0 24.7, CDDL-1.0 25.4 are shorter; Apache-2.0 31.3 and EPL-2.0 34.2 longer), and **the longest sentence is second shortest** (OSL-3.0 76). **The earlier row said *only CDDL-1.0 is shorter* and *the shortest of the six*; neither holds under this method.** **⚠ The two instruments are not reconciled, and the difference runs our way.** A deliberately crude control — split only on a full stop followed by a capital — reproduces the earlier comparator figures (OSL-3.0 119, Apache-2.0 180) but not the earlier figure for this text, which means **the clause-number rule was applied to ACD-1.0 and not to the comparators**. Applying it to all six is what moves us down the ranking. **The earlier numbers are not called wrong here — they are called unreproducible**, because the method that produced them was never written down. **Share over 45 words is second lowest** (CDDL-1.0 10.2) — that ordering holds, though the figures differ (10.3 against the 11.7 published before). **And the subordinate-clause claim is withdrawn**: the earlier row said *none of them stacks two or more subordinate clauses*; under the definition this instrument writes down — a sentence over 45 words containing two or more subordinating words — ACD-1.0 is **61.1%**, second highest of the six behind EPL-2.0 at 61.5%. **Why the numbers moved**: the published figures were produced before the method was written down, and **a measurement whose method is not recorded cannot be re-run** ([`review-rules.md` §1.70](https://github.com/yutapr0117-design/portfolio/blob/76e30c3af72d0de86b0fc440c11ce67142094a2d/LICENSES/ACD-1.0.review-rules.md?plain=1#L23)a; `against.md` #274). **⚠ Short sentences are not clarity**: errors specific to a non-native drafter do not appear in this measurement at all. **Re-measured 2026-11-23 on the 1.4 text** (the same instrument and comparators): **191 sentences, mean 28.9, longest 93 words, 14.7% over 45 words**, 60.7% with two or more subordinating words. The mean and the share over 45 words are each **fourth of six**; the longest sentence is still second shortest (OSL-3.0 76). ACD-1.3 lies between (185 sentences, mean 27.5, longest 81, 11.9%). **The text we would submit has longer sentences than the text we posted** (`against-2.md` #329) |
| **No condition is placed on the output of a model** | read §6.4 and §9.2–§9.3, and check the text for any obligation attaching to output | **none.** §6.4: *"You owe nothing under this Dedication in respect of any of them. … Nothing in this Dedication requires You to license, disclose, or attribute any such thing."* **A Licensing Committee member and former chair (Pamela Chestek, 2025-12) has stated on this list that putting conditions on model output violates OSD 9 where the output is not a derivative work** (2025-12-05); ACD-1.4, like ACD-1.0, is on the opposite side of that line ([`review-corpus.md` §1.74](https://github.com/yutapr0117-design/portfolio/blob/76e30c3af72d0de86b0fc440c11ce67142094a2d/LICENSES/ACD-1.0.review-corpus.md?plain=1#L236)). **This removes a disqualifier; it is not a reason to approve** |
| **The patent grant uses a kind of limitation that two participants have each described as acceptable, and that one of them later refused in a similar wording; ours predates our reading of those messages** | compare §8.1's closing words with Chestek (`license-review`, 2025-02-14) and Perens (`license-discuss`, 2024-04-06); then `git log -S'as made available by the Dedicator' -- LICENSES/ACD-1.0.txt` and `git log --diff-filter=A -- LICENSES/rounds/` | **same kind, not the same words** (corrected 2026-11-08): §8.1 limits the grant to infringement *"caused by subject matter contained in the Work as made available by the Dedicator"*. Perens's *"necessarily practiced in the work as issued by the grantor"* can be read to require every element of the claim to be in the Work; *caused by* is wider for a claim that combines what the Work contains with what a modifier adds. §8.4 leaves the limit out on purpose (*"deliberately absent"*), and that is the gap. **The other side (added 2026-12-24)**: on 2025-10-23 Chestek wrote of a grant limited to claims infringed by the software *"as delivered by the Licensor"* that it can be read to license only direct recipients, and [*"That's not acceptable in an open source license."*](rounds/2025-10-license-review-orivex-chestek-as-delivered-by-and-non-binding-section-observed.txt#L45-L46) §8.1's closing words have that shape (errata E89); §1.6 and §4.6 make every recipient You in their own right, and whether that answers them is for the reviewer. Their 2025-02 form also covers the contribution *"alone or in combination with the preexisting software"*, which §8.1 does not name for a contributor (errata E95). Dates: **2026-08-23 vs 2026-09-06** — the clause was fixed two weeks before this project stored any list archive. **What this does not claim**: the drafter is an AI whose training includes licence literature, so this shows the wording predates **our reading of these messages**, not that it was reached in ignorance of such formulations ([`review-corpus.md` §1.79](https://github.com/yutapr0117-design/portfolio/blob/76e30c3af72d0de86b0fc440c11ce67142094a2d/LICENSES/ACD-1.0.review-corpus.md?plain=1#L471)) |
| The authoritative language is stated in the text itself | `grep -n "authoritative language" LICENSES/ACD-1.4.txt` | §15.4 — English governs; translations are convenience only (§15.8 in ACD-1.0) |
| No project-specific or replaceable text | see §4b | 0, and 1 in the notice template only (§16.1) |
| **The typography of the warranty disclaimer and liability limitation is observable** | `grep -n '^ *1[34]\.' LICENSES/ACD-1.4.txt` and read the case of the text | **§13.1, §13.2 and §14.1 are entirely upper-case.** This follows the convention McCoy Smith described on this list (2025-05-28): MPL-2.0 highlights those paragraphs in yellow to meet the US UCC requirement that such disclaimers be *conspicuous*, and plain-text renderings substitute capitals or rules of asterisks. §13.3 (no duty to maintain) and §14.2 are not capitalised, although §14.2's first sentence is itself a limitation: subject to §14.1, a liability the law does not allow to be excluded is limited to the greatest extent that law permits *(2026-11-29: matched to the ACD-1.4 text.)*. Measured 2026-09-08. **Legal conspicuousness remains unassessed.** For example, [Washington RCW 62A.1-201(b)(10)](https://app.leg.wa.gov/rcw/default.aspx?cite=62A.1-201) asks whether, in all the circumstances, a reasonable person ought to have noticed the term and leaves the decision to the court. The applicable law, its applicability to the grant, and the actual presentation must be assessed; capitals alone do not settle those questions (`rounds/2026-11-30-us-conspicuousness-scope-snapshot.txt`; clarified 2026-11-30) |
| **Observed overlap of eight-word sequences with the comparator texts** | word-normalise both texts (lower-case, strip punctuation) and intersect their 8-word runs | **Re-run on 2026-09-14 against all 149 OSI-approved licence texts, fetched from the SPDX License List rather than from web pages.** **ACD-1.0 shares seven distinct 8-word runs in total**, and every one of them is a standard formula rather than clause text: *"even if advised of the possibility of such"* and two neighbouring windows of the same liability sentence (37 licences), *"(be) reformed to the minimum extent necessary to make"* (8), *"grants you a worldwide royalty free non exclusive"* (6). **With MIT, MIT-0, 0BSD, Apache-2.0 and the Unlicense the intersection is empty**, and the longest shared run with any of them is seven words — *"for any purpose commercial or non commercial"*, once, with the Unlicense. **Control**: MIT ∩ MIT-0 = 124 runs, MIT ∩ Unlicense = 59, so the method detects those known shared sequences. That control tests sequence matching, not the drafting history of ACD. **The earlier measurement (2026-09-07) reported the same zero and the same seven-word run, but a control of 555 and 485** — it used the six licences' published web pages, and **its own caveat predicted that page furniture inflates the control and cannot deflate the zero. Re-running from clean texts confirms the caveat in both direction and magnitude.** CC0-1.0 is absent from this run because **it is not on the OSI-approved list**; it remains a relevant comparator and was tested in the 2026-09-07 measurement. **2026-11-30 correction:** the earlier heading, "No clause text is borrowed", was not established by this measurement. An eight-word threshold does not rule out shorter shared wording or paraphrase, and agreement or non-agreement of wording does not establish where the drafter obtained it. **ACD-1.4, the version to be submitted (measured 2026-12-24, the same method, below the text's line of 80 hyphens)**: all seven runs above are still in it, in the same sentences. Of its 5,940 distinct 8-word runs, 3,163 are not in ACD-1.0, so the September result does not cover them. Against 22 approved texts, ACD-1.4 shares **one** 8-word run, *even if advised of the possibility of such*, with BSD-3-Clause, BSD-2-Clause-Patent and CERN-OHL-P-2.0, and no 8-word run with the other 19. The 22: Apache-2.0, Artistic-1.0, BSD-3-Clause, GPL-1.0, GPL-2.0, GPL-3.0, LGPL-2.0, LGPL-2.1, LGPL-3.0, MPL-1.1 and MPL-2.0 (Debian's copies); MIT and ISC (copies shipped with npm packages); 0BSD, MIT-0 and the Unlicense (the parts kept in `rounds/2026-12-05-no-condition-licences-disclaimer-0bsd-mit0-unlicense-spdx-snapshot.txt`); BlueOak-1.0.0, BSD-2-Clause-Patent, CERN-OHL-P-2.0, MIT-CMU, NIST-Software and UPL-1.0 (whole texts in `rounds/`). With CC0-1.0, which is not approved, the longest shared run is seven words, *of action whether now known or unknown* (§5.1). Control: MIT ∩ MIT-0 = 124, as in September. A separate count of 6-word runs on 2026-12-20, against 13 texts, found one in 10 of the 80 clauses, the longest nine words, with CC-BY-4.0 (§15.2; `review-readings-10.md` §1.561). **The 1.7 draft, not the version to be submitted (measured 2026-12-27, the same method, on `ACD-1.7-DRAFT.txt` below its line of hyphens)**: none of the seven runs above is left in it, and it shares **five** others. Four are windows of one eleven-word formula in Apache-2.0's Section 7, *of title, non-infringement, merchantability, or fitness for a particular purpose* (the draft's §8.1); one is *liability for death or personal injury resulting from*, in MPL-1.1 and MPL-2.0 (the draft's §8.2(a)). ACD-1.6 has the same five. It was compared with the twelve texts in Debian's `/usr/share/common-licenses/` other than the GFDL: Apache-2.0, Artistic-1.0, BSD-3-Clause, CC0-1.0, GPL-1.0, GPL-2.0, GPL-3.0, LGPL-2.0, LGPL-2.1, LGPL-3.0, MPL-1.1 and MPL-2.0; the other nine gave none, CC0-1.0 (which is not approved) included. As a check, the same run gives ACD-1.4 its 5,940 distinct runs and the one match recorded above. So the sentence "no 8-word run with Apache-2.0" is true of ACD-1.0 and ACD-1.4 and false of ACD-1.6 and the 1.7 draft. Both formulas do in ACD the work they do in the source: a list of the warranties excluded, and an exception to a limit of liability. **Nineteen more approved texts (measured 2026-12-28, the same method, reproducing the 5,940 and 3,163 above)**: AFL-2.1, Artistic-1.0-Perl, Artistic-2.0, BSD-2-Clause, BSL-1.0, CDDL-1.0, EPL-2.0, MS-PL, NCSA, OFL-1.1, OLDAP-2.8, PHP-3.01, PostgreSQL, Python-2.0, Sleepycat, Unicode-3.0, Unicode-DFS-2016, W3C and Zlib, each in a copy that ships with a software package, not SPDX's own file. ACD-1.4 shares *even if advised of the possibility of such* with six of them, and with EPL-2.0 also two windows of *be reformed to the minimum extent necessary to make*; both are among the seven above. **None of the 3,163 runs that ACD-1.4 adds to 1.0 is in any of the 41 texts now compared.** The 1.7 draft shares no run beyond its five: EPL-2.0 has four of them, AFL-2.1 three, CDDL-1.0 one, so *none in the other nine* holds for the Debian twelve only. The copies used are listed below this table. **The words ACD-1.4 adds, against everything we have copied from the lists (measured 2026-12-28, the same method, reproducing the 5,940 and 3,163 above; issue 21814)**: the 1,366 text files in `LICENSES/rounds/` then on `main`, about 2.55 million words of list messages, texts submitted to OSI, statutes and licence passages, with quotation marks at the start of a line removed. 22 of the 3,163 runs occur there, in seven files, and in each of the seven they are ACD's own words, quoted or paraphrased in our note on why the file was kept or, in one file, by a reader of ACD-1.2. No run is shared with another submission or with a message about one. Control: the same files hold 5,651 of GPL-3.0's 5,668 runs, 2,388 of MPL-2.0's 2,412 and 1,302 of Apache-2.0's 1,561, so nearly the whole of those texts is in the collection and the method finds it. **What this does not show**: the files are what we chose to copy, not the archive; most hold passages, not whole texts; and it says nothing of a run shorter than eight words or of paraphrase. **What is still open**: every approved text outside those 41 has not been compared with the words ACD-1.4 adds, nor, outside the Debian twelve and these nineteen, with the 1.7 draft; and a run shorter than eight words is common (six with Apache-2.0, GPL-3.0 and MIT) |
| **The definition graph has no vicious circularity, and its forward references are named** | build the dependency graph of the ten §1 definitions (each definition against every other defined term) and look for cycles and for references to terms defined later | **In ACD-1.4: two mutual pairs and two forward references, all stated rather than denied** (recounted 2026-11-30: join wrapped lines, then search each of the ten §1 definitions for each other defined term; the same method gives the three forward references recorded for ACD-1.0). The pairs are **"Work" ⇄ "Dedicator"** — §1.3 defines the Work as *"the material to which **the Dedicator** has applied this Dedication"* and §1.4 defines the Dedicator as *"each person or entity **applying this Dedication to the Work**"* — and **"Covered Rights" ⇄ "Dedicator"** (§1.5 is *"every right that **the Dedicator** holds or may come to hold in the Work"*; §1.4 limits the Dedicator to one who *"holds or may hold **Covered Rights**, Moral Rights, or patent claims in it"*). **Our reading** ties both pairs to applying the Dedication to identified material under §16.1 and to the applicant's rights under §1.4; the graph alone does not establish those rights or the legal effect of that act. **Comparator correction (2026-11-30):** the [MIT text](https://opensource.org/license/mit) defines Software, with no Work or Licensor definition. [Apache-2.0 §1](https://www.apache.org/licenses/LICENSE-2.0.txt) defines Licensor by copyright ownership or authority and the act of granting the License; it defines Work by authorship, availability under the License and an attached copyright notice. Those two definitions do not refer to each other. Neither text therefore supplies the claimed precedent for these mutual definitions, and the earlier statement that they demonstrate an ordinary, non-vicious shape is withdrawn. **The two forward references are §1.3→§1.4 and §1.4→§1.5**, and two is the fewest any order of §1 allows, because both pairs share the Dedicator. ACD-1.0 had three (§1.2→§1.3, §1.3→§1.5, §1.5→§1.6); ACD-1.1 reordered §1 (errata E13). **This row used to say "one mutual pair" for ACD-1.0: the same method finds the second pair in ACD-1.0 as well, so that count was low** |
| **The drafting constructions this list has objected to are absent** | **read by hand with grep**, 2026-09-09: probe the text for each construction a `license-review` or `license-discuss` participant has raised against a submission | **`shall` 0 · `must` 0** (Bruce Perens, 2024-10: *"The word 'SHALL' must not be used in a license"* — the same message asks for "MUST" in its place, so it bears on `shall` only; on the same thread Aaron Williamson answered that this is *"certainly not ubiquitous practice amongst U.S. legal professionals"*, and McCoy Smith wrote *"I sort of agree with him on shall"*, of Bryan Garner, but expected the word to stay in legal drafting, so this is not settled practice); **`and/or` 0** (Pamela Chestek raised the *"collectively" vs "and/or"* ambiguity on ModelGo, 2025-03); **`hereby`/`herein`/`hereof` 0**; **`notwithstanding` 0**; **`deemed` 0**; **no "best efforts" or "reasonable efforts"**, and **no use of "reasonable" as a standard at all**; **no "including but not limited to"**; **no governing-law or venue clause** (§15.3 says so expressly; §15.7 in ACD-1.0 — McCoy Smith wrote on 2021-02-16, as a personal view, *"I could argue that they are indirectly discriminatory"* and that they should generally be disfavored in future reviews, while noting *"quite a bit of precedent on the OSI list going the other way"*; Josh Berkus says a licence breakable by a national embargo fails OSD 5); **no capitalised term used as if defined but missing from §1** (all ten are defined and all ten are used — Check 441c enforces the converse). Apart from §1.10, which names Article 4(3) of Directive (EU) 2019/790 to define a term, the only reference to an external legal source is §15.5's interpretation rule *(2026-11-27: matched to the ACD-1.4 text.)* — *"a reference to a law includes that law as amended, replaced, or re-enacted"* — which makes the text **more** durable rather than dependent on a moving document. **Caveat, the same one that governs every enumeration here: this catches the constructions it lists.** It is a floor, not a proof, and the list was assembled from what reviewers have actually objected to, not from a drafting manual |
| Each `clause` in the descriptor points to an existing clause | Run `python3 .github/scripts/measure_section4c.py 1.4` and read item 8. Check both the reference count and the number missing from the text. | **41 / 41**, machine-checked by Check 451d for ACD-1.4 (33 / 33 by Check 451a for ACD-1.0). Repeated references count separately. The next row tests what they mean. |
| Every clause pointer **also supports the claim it is attached to** | **read by hand**, 2026-09-09: each boolean and each `outOfScope` entry compared against the wording of the clause it cites | **41 / 41 for ACD-1.4**: each value of the draft descriptor was read against the 1.4 text on 2026-11-11, 11-12 and 11-21, and none changed meaning (`ACD-1.4-CHANGELIST.md`, the descriptor draft). **33 / 33 for ACD-1.0** (2026-09-09). **This row previously said "resolves and matches its subject" with only the existence check behind it** — resolution is mechanical, agreement of meaning is not, and the two were reported as one. The same audit on `clause-reference.md`'s 82 rows found **three** mismatches (`against.md` #34–#36), so a clean result here was not a foregone conclusion. **Repeat the pass if the descriptor changes; nothing enforces it** |
| Every clause in the text has a row in the clause-by-clause reference, and every row a clause | cross-check `ACD-1.4.clause-reference.md` against the text | **80 / 80**, no gaps either way (82 / 82 for ACD-1.0 and `ACD-1.0.clause-reference.md`) |
| Each row's description was read against its clause | manual pass over all 82 rows of `ACD-1.0.clause-reference.md`, 2026-09-04 (the 1.4 rows were rewritten trial by trial and have not had one such pass) | **3 mismatches found and corrected** (against.md #34–#36) |
| The adverse list is numbered without gaps or duplicates, and every cross-reference between the dossier documents resolves | count `#N` entries; check each `#N` and `EN` citation against the lists | **363 entries, 1–363, no gaps; all citations resolve** |
| Every defect called a "1.1 candidate" anywhere has an entry in the errata to point at | cross-check declarations against `errata.md` | **one was missing and has been added (E7)** |
| Inventory and scope of the text's negative self-claims | extract each "contains no / imposes no / grants no / reaches nothing / specifies no" statement, then read its scope and exceptions against the whole text; a word search alone cannot establish its truth | **ACD-1.4: 8 identified statements, not 8 established truths** (§4.5, §8.2, §10.1, §10.4, §11.1, §11.4 twice, §15.3). **2026-11-30 correction:** the former "8 claims, 8 true" conclusion omitted the known defect in `ACD-1.1-SELF-AUDIT.md` §3zd. Section 5.2's circumvention authorisation and waiver are not covenants, so they do not fall within Section 11.4's express covenant exception. Whether the relevant powers are Covered Rights is unresolved; if they are not, the sentence "It reaches nothing else" does not state the instrument's whole reach accurately. Sections 11.1 and 15.1 support preserving what the recipient receives, but do not make that exhaustive description accurate. **This defect remains uncorrected in frozen ACD-1.4.** The historical ACD-1.0 inventory contained 9 statements under the listed phrase forms; a count and a search for denied words do not prove every statement's meaning or legal effect |
| Subordination claims are consistent: every "is subject to / bounded by Section N" points at a clause that exists and is a general principle | read the full text and follow each cross-reference | **ACD-1.4: 4 found** — §6.2 and §8.5 point at §2.7, the general limitation clause, §2.6 makes the identification undertaking subject to §14, the limitation of liability (trial T116), and §14.2 opens *"Subject to Section 14.1"*, the liabilities Section 14 does not limit *(2026-11-29: matched to the ACD-1.4 text.)*. ACD-1.0 had the first 2 |
| The clauses disclaiming condition-status cross-reference into one mesh centred on §10.1 | trace §5.2(b), §8.2, §10.5, §11.3 and §11.4 (each names §10.1), §16.6 (through §10.5) and §10.3 (*"a request and not a condition"*, naming no section) | consistent in ACD-1.4; until 2026-11-29 this row listed six, including §4.6, which neither disclaims condition-status nor names §10.1, and left out §5.2(b) and §8.2; documented in `clause-reference.md` |
| **How long the text is, in the unit a reviewer uses** | The explicit ACD-1.4 scope command above; historical ACD-1.0 / GPL-3.0 comparison below retained with its stated boundaries | **4,896 words in full; 4,574 in the operative text** (clause 1 to the end). **GPL-3.0 is 5,644 and 4,617** by the same method (operative = `TERMS AND CONDITIONS` to `END OF TERMS AND CONDITIONS`). So ACD-1.0 is **43 words shorter than GPLv3's operative text and 748 shorter overall**; **the 1.4 draft, the version we will submit, is not: 5,658 words in full and 5,320 from clause 1, longer than GPL-3.0 on both counts (2026-11-11, `against.md` #6)**; **on 2026-11-12, after T54 removed 105 words of reasons from §8.4 (closing errata E78), it is 5,553 in full, 91 shorter than GPL-3.0, and 5,215 from clause 1, 598 longer: shorter overall, still longer in the operative text**; **as frozen on 2026-11-23, after the later trials restored qualifiers, ACD-1.4 is 5,879 words in full and 5,542 from clause 1, 235 and 925 longer than GPL-3.0** (where the words went: `ACD-1.4-CHANGELIST.md`, the breakdown of the word count); for scale, Apache-2.0 is 1,581 and MPL-2.0 2,435. **This row exists because length has been given on this list as a reason not to approve a licence**, and until 2026-09-09 we had described this text only in sections, clauses and lines. **It answers the number and not the whole argument**: the objection as stated was *wordy and proscriptive, therefore no one else will use it*, and only the first half is measurable. ACD-1.0 imposes no conditions (§10.1), but its adoption is one repository |
| **No condition is imposed on You in respect of the Work — measured over a deontic vocabulary wide enough to survive the reviewer's own grep** | the command and the table under "The condition words in ACD-1.4" above: 22 terms, each place read in its sentence | **ACD-1.4: `shall` 0, `must` 0, 46 places in all, and none of them puts a condition on using the Work.** Two are a restriction and a condition on distributing the licence text (§16.4). `condition` with its forms accounts for 24 of the 46. **Corrected 2026-12-28.** Until then this row gave the count of 2026-09-22, made on the text posted, not on the version to be submitted, and was wrong in two ways: it said that every place was a denial, a limit on the Dedicator or a description of another instrument, which leaves out §16.4; and it said that a search for `condition` alone gets more than forty hits, which is the figure for the whole list. **Why this row exists**: *"`shall` and `must` appear zero times"* is true and narrow. **What CI enforces**: Check 441d (BLOCKING) tests seven patterns on every frozen version — `You must`, `You shall`, `You may not`, `You are required`, `provided that`, `on condition`, `You agree` — and Check 468g tests those and more on the draft. Neither sorts the places above; that was done by hand, on a text that is frozen |
| **Every copy of the text a reviewer can reach is the same text** | four layers, each independently checkable: `Check 453` pins the sha256 of `ACD-1.0.txt`, its SPDX XML and its machine-readable descriptor (**and pins the set of pinned paths**, so dropping one is itself a failure); `REVISION-PROTOCOL.md` §2 freezes the text while it is under consideration; `check_deployed_freshness.py` fetches the published URL weekly and compares it with the pin; and **`Check 477` compares the body actually pasted into the message we sent (`rounds/2026-08-26-license-discuss-sent.txt`) with the pinned text** | **identical, word for word.** **This row exists because McCoy Smith told another submitter that OSI needs this** — *"the **canonical versions** of the license (which is what, ultimately, **OSI needs to be able to see** in order to ensure we know what it is is being approved/disapproved)"* (`license-review`, 2026-09-23, on ModelGo-BY-2.0; the message does not say that it speaks for the Committee), **and because a contemporary submitter is failing it right now**: the ModelGo steward updated the text on GitHub and said in the same message that a second published copy, on a university server they cannot update alone, remains stale ([`review-rules.md` §1.124](https://github.com/yutapr0117-design/portfolio/blob/76e30c3af72d0de86b0fc440c11ce67142094a2d/LICENSES/ACD-1.0.review-rules.md?plain=1#L507)). **⚠ What it does not claim**: the last layer was added on 2026-09-27, so until then the agreement was true but unchecked; it shows the text is the same, **not that the message arrived** (at least three of our posts were rejected by moderation — `against.md` #215 / #222); and our copies are few partly because this project is small, not only because the layers work |
| **The grant uses the conventional verb, in the words an attorney on the list gave as an example for a commercial licence** | `grep -nE 'grants You' LICENSES/ACD-1.0.txt` and read Section 4.1, 8.1 and 8.4 | **§4.1: *"The Dedicator **grants You** a worldwide, royalty-free, non-exclusive, irrevocable, perpetual, sublicensable, and transferable licence to exercise all Covered Rights in the Work for any purpose whatsoever."*** §8.1 and §8.4 use the same verb; twelve occurrences of the grant vocabulary in all. **This row exists because of an objection that ran against the Unlicense**: Stuart Langley, writing on `license-review` as an attorney, read its second paragraph as *"a description of what the author thinks public domain means, **not a clear intent to convey rights**"* (2020-05-17), and the day before had written of never advising a client to sign a commercial license that did not have *"conventional, well-trodden language of license such as '**Licensor grants X rights....**'"*. The second remark is advice about commercial licences, not a test stated for a dedication, and the verb "grant" was not treated as indispensable: the message of 2020-05-17 also accepts BSD's *"are permitted"* as sounding like a license (2020-05, [`review-doctrine.md` §1.128](https://github.com/yutapr0117-design/portfolio/blob/76e30c3af72d0de86b0fc440c11ce67142094a2d/LICENSES/ACD-1.0.review-doctrine.md?plain=1#L744)). **Section 4.4 also states that the licence is granted independently of Section 3 and does not depend on Section 3 being effective**, so the reading that a dedication is merely a statement of belief has less room here than it had there. **⚠ What this does not claim**: the same reviewer named a second factor — *"wide use without any problems is a big factor"* — and this submission cannot meet it; and the Unlicense was approved over their objection, which means an unresolved objection does not decide either way |
| **The dedication says, clause by clause, what CC0's waiver says — measured against it rather than asserted** | fetch CC0-1.0 from the SPDX License List, take Section 2 (Waiver), list the elements it states expressly, and locate each in this text | **In ACD-1.0, four of the five were present and one was not, and it is named; in ACD-1.4 all five are (see the end of this row).** All territories and the maximum term including extension and revival: **§3.1 and §3.2** — and §3.2 goes further than CC0 §2 by naming **compensation, remuneration, levy and royalty**, words CC0's waiver does not contain. Any medium or format now known or later devised: **§4.2**. Any purpose: **§4.1**. Binding on heirs and successors: **§2.8**. **Absent: CC0's waiver of *associated claims and causes of action, whether now known or unknown*.** Section 5.1's covenant not to assert is limited to Covered Rights, and Section 1.5 excludes patents from that set, so a claim outside it is not reached. **This is recorded as an open adverse fact rather than repaired, because the text is frozen while it is under discussion.** **That was true of ACD-1.0 and 1.1 only. From ACD-1.2 the element is present, and in ACD-1.4, the version to be submitted, §5.1 adds that the Dedicator *"further covenants not to assert against You any claim or cause of action, whether now known or unknown, that treats as wrongful, or as without legal basis, a use of the Work that this Dedication permits or purports to permit"*, with four named exceptions — so all five of CC0's elements are present, the fifth as a covenant rather than as a waiver.** CC0 §2 *waives* associated claims; ACD-1.4 §5.1 is a promise not to assert them, which binds the Dedicator's conduct and leaves the claim in existence (the same line as the overlap of §3's surrender and §5's covenants, register B4). *(2026-11-28: the difference in form was pointed out by the integrator.)* *(2026-11-27: this row had kept the 1.0 finding after the text it describes was replaced; the four exceptions — patent infringement, trademarks and names, a false statement, an agreed payment — are what remains of the adverse fact.)* **Why this row exists**: a member of this list made this comparison when questioning another public-domain submission ("Modified MIT License for Public Domain software") — *"the wording they use in CC0 is much more comprehensive in the language it uses (in Sec. 2). The language you use is quite brief and I'm curious if that's all that's required in the jurisdictions that allow public domain dedications."* (McCoy Smith, `license-review`, 2017-04-14). That is a question to the submitter, not a finding that the short text fails. **⚠ What it does not claim**: Section 3 is shorter than CC0's waiver (114 words against 173), and **a reviewer who reads Section 3 alone may ask the same question**; the answer is that four of the five live elsewhere in the text, which is a reading and not a guarantee |
| **The frozen submission target has a current mechanical measurement** | `python3 .github/scripts/measure_section4c.py 1.4` | **Re-measured 2026-12-02 against frozen ACD-1.4** (the tool changed on 2026-12-02; the 2026-11-30 run gave 10 terms and 83 / 34): 11 defined terms — the 10 in §1 plus *the Steward* defined in §16.5 — none unused (minimum 2 uses, *the Steward*); 16 contiguous sections; 0 non-ASCII bytes; 86 captured clause-reference occurrences naming 37 distinct targets, none unresolved; English-authority clause §15.4; `shall` 0 / `must` 0 below the status separator; 80 clauses; 41 descriptor clause references, all resolving. This checks reference targets, not whether they support the accompanying legal claims. **Historical measurements follow and are not the current result:** **clean, 2026-09-28** (measured on the draft that became `ACD-1.2.txt`): ten defined terms, none unused; sixteen sections numbered 1–16 with no gap; zero non-ASCII bytes; all forty-three internal cross-references resolve to a clause that exists; an authoritative-language clause is present; and the operative text contains no `shall` and no `must`. **This row exists because §4c asserted these properties of the text under discussion and never of the version this submission would actually become.** **⚠ Two caveats, both about the measurement.** `must` appears twice in the draft's own status block — *"Citations to 1.0 **must** keep …"* — which is the draft describing itself, not a term of the licence; the claim is about the operative text and the count is stated with its scope. And **the clause count is deliberately not given here**: an ad-hoc pattern counted 47 and 82 on the same file and both were wrong. **The authority for that number is the draft's own declaration, which `Check 468` compares against the text on every build** **Re-run 2026-11-01 against `LICENSES/ACD-1.4-DRAFT.txt`** — the working draft from which the version to be submitted will be finalized on the day of submission, so the row now covers the text a reviewer would actually receive: **clean** — ten defined terms, none unused; sixteen sections numbered 1–16; zero non-ASCII bytes; every internal reference resolves to a clause or section that exists (65 references to 31 clauses); the authoritative-language clause is present (§15.4); `shall` 0 and `must` 0 in the operative text (`must` appears three times in the draft's own status block, as above). **The finalized text must be re-measured on the day it is finalized**; this result does not carry over. **The whole row is reproduced by one command**, `python3 .github/scripts/measure_section4c.py <version>` (added 2026-11-01; it also reproduces the values this table records for ACD-1.0) |
| The machine-readable layer does not overstate its status | `grep -o 'isOsiApproved="[a-z]*"' LICENSES/ACD-1.4.spdx.xml` and `jq '.statusAtFixing.osiApproved, .statusAtFixing.spdxListed' LICENSES/ACD-1.4.machine.json` | all three fields are **false** in the 1.4 files. These commands report the repository’s declarations at fixing on 2026-11-23 |

**The copies used for the nineteen texts of 2026-12-28 (issue 21774).** Words counted by the method above: Debian packages, `/usr/share/doc/<package>/copyright` —— AFL-2.1 (dbus-daemon, 1,425 words), Artistic-1.0-Perl (perl, 962), BSD-2-Clause (libavfilter9, 155), BSL-1.0 (libopenmpt0t64, 205), CDDL-1.0 (libraw23t64, 2,628), MS-PL and Sleepycat (libdb5.3t64, 414 and 214), OFL-1.1 (libreoffice-uiconfig-calc, 637), OLDAP-2.8 (libgssapi-krb5-2, 300), PHP-3.01 (php8.3-redis, 442), PostgreSQL (libarchive13t64, 143), Unicode-DFS-2016 (tzdata-legacy, 256), W3C (openjdk-21-jre-headless, 278); the `LICENSE` of Node.js 22 —— Artistic-2.0 (1,383), Unicode-3.0 (310); others —— EPL-2.0 (Maven 3.9.11, sisu.plexus, 2,152), NCSA (playwright-core, 218), Python-2.0 (Python 3.12, its four parts, 1,554), Zlib (Rust's cargo, 133). Each was cut out by its opening and closing phrases and was not compared word for word with SPDX's file, which this session could not reach. **Against us**: a zero is not only a strength. The Board named the reuse of understood wording as a benefit when it approved 0BSD (`ACD-1.0.against.md` #184), and outside §14.1 and §15.2 a reviewer meets words that these texts have not already explained. The count does not see borrowing by paraphrase.

**Which checks ran?** The [validation workflow](https://github.com/yutapr0117-design/portfolio/blob/main/.github/workflows/architecture-validation.yml) targets pushes to `main` and pull requests into `main`. It skips the validation job for pull requests from `codex/` and `acd17/` branches. For those changes, inspect the result on the integration pull request. A skipped job supplies no evidence about the text.

[Check 460 (n)](https://github.com/yutapr0117-design/portfolio/blob/main/.github/scripts/checks_license_self_reporting.py) compares five counts in this table with the text and descriptor selected by `SUBMISSION-TARGET`. It counts definitions that open a clause, clauses, section headings, non-ASCII bytes and descriptor references. For ACD-1.4, the first count is 10. The measurement tool also finds *the Steward* inside §16.5, giving 11 definitions overall. [Check 451d](https://github.com/yutapr0117-design/portfolio/blob/main/.github/scripts/checks_license_surfaces.py) checks whether the cited clauses exist. Neither check decides whether a citation supports a claim.

**Historical check of ACD-1.0 (2026-09-10).** The corresponding figures were 10 terms, 82 clauses, 16 sections, 0 non-ASCII bytes and 33 descriptor references. On 2026-09-06, three results had proved wrong. The
entry count was stale. The clause-pointer count and the defined-term minimum were wrong when
written, since both of their inputs were frozen. A looser count of negative self-claims nearly produced a fourth error. A search with
a broader pattern gives 10 or 11 hits instead of 9 because "contains
nothing" contains the string "contains no". **Under the five phrase forms listed in that historical ACD-1.0 inventory, the count was 9.**
That counting result did not establish the truth of every denial. The ACD-1.4 row above now
separates its inventory from the known semantic defect; the counting rule must be stated
without turning a count into proof of meaning.

**Why this is worth stating rather than skipping.** Drafting defects that reviewers routinely
catch in new licences are disproportionately of the mechanical kind: a term used but never
defined, a definition left over from an earlier draft, a cross-reference to a clause that was
renumbered, a section that says "as set out below" with nothing below it. Those are exactly the
faults a machine can rule out, and ruling them out is not nothing — it means the review time you
spend can go to substance instead of bookkeeping.

**What it does not establish.** Whether §4's independent grant is given effect in a
jurisdiction that rejects waiver, and how a court there characterises the instrument as a whole. Whether §8.4's patent grant reaches what it says it reaches.
Whether §12's moral-rights construction is effective in France. Whether §13/§14 survive contact
with consumer-protection law. Every one of those is a legal question, none of them is answered
here, and `ACD-1.0.jurisdictions.md` deliberately records them as **questions rather than
conclusions**.

**Stability of these results.** The text is frozen for the duration of this discussion and CI
pins the SHA-256 of the three licence files (Check 453), so the properties above hold for exactly
the text under discussion. If the freeze is lifted, they must be re-measured — a property
verified once is not a property that stays true.

### 5. Honest disclosures

*(Facts in the third person since 2026-12-25. Until then these entries were written by the AI in the
owner's voice; what the owner says to the committee is written by the owner.)*

- **Legal review.** None: no lawyer has drafted or reviewed the text. Section 12 in particular depends
  on the position of moral rights under Japanese law (Copyright Act Articles 59 and 60), and its
  two-step structure is a point where a reviewer's scrutiny would help.
- **Evidence of use.** One repository, the steward's own, has applied ACD-1.4, from 2026-11-23 to
  2026-12-04; it applied ACD-1.5 until 2026-12-25 and applies ACD-1.6 since, so no project applies ACD-1.4 now, and no wider adoption is
  claimed. *(2026-12-24: this said that at the time of submission the licence is applied to one
  repository. That is true only if the version submitted is the one the root `LICENSE` names that day.)*
- **Provenance of the drafting.** The owner decided to have a licence of their own and said that it
  should aim at external approval; they gave the goal and the top-level direction, and did not
  write any clause. An AI agent generated the concrete legal design and the text. The recorded full reading by
  the owner is of ACD-1.0, before it was posted on 2026-08-26, not of ACD-1.4.
  A fuller statement is in section E.1. That section, in
  [`ACD-1.0.submission.md`](ACD-1.0.submission.md#e1-provenance-of-the-drafting), also says where the
  owner's own account is and what the CI checks do and do not establish.
- **Purpose: is this an experiment?** *(Added 2026-12-29, issue 21965.)* The repository is one; the request
  for approval is not meant as a test. A reviewer should have both halves before spending time on it.
  - **The experiment.** The root [`LICENSE`](../LICENSE) calls the repository *"a public experiment in AI
    orchestration"*. The owner gave the goal (external approval) and the top-level direction and answers for
    the text; an AI agent drafted the clauses, and AI sessions maintain them under the owner's standing
    delegation (section E.1). How far such person-led orchestration of AI can carry legal drafting is
    part of what the repository shows.
  - **The request.** The owner's recorded aim is approval (section E.1). The owner is to state the purpose on the
    list in their own words; an off-list exchange with a moderator on this point is not offered as
    evidence ([`ACD-1.0.review-responses-meta.md`](ACD-1.0.review-responses-meta.md) Q32e, in Japanese).
  - **Why it belongs at the start.** A submitter wrote in December 2026, after submitting, that they
    *"did not really expect it to be approved"*. Kevin P. Fleming, a participant, answered on 2026-12-08 that
    [*"it would have been appropriate to indicate that up front"*](rounds/2026-12-license-review-aidl-1-0-fleming-disclose-purpose-up-front-observed.txt#L28-L28),
    so that list members could decide whether to engage.
  - **What counts against us.** The moderators wrote on 2026-09-09, naming nobody, that the lists were
    [*"being used as a proof-of-concept"*](rounds/2026-09-09-license-review-osi-moderators-observed.txt#L33-L33)
    of an AI system that can engage on its own and draft a licence for review. The drafting half fits
    ACD. An approval would also be a result that the repository could show, so the two purposes cannot be
    fully separated. And until 2026-11-06 our own plan for the submission opened by calling approval
    unlikely ([`OSI-APPROVAL-PLAN.md`](OSI-APPROVAL-PLAN.md) §2, in Japanese).
  - **What this entry is not.** It reports the record. The purpose is for the owner to state to the
    committee in their own words, and nothing here shows that a reviewer will find it sufficient.
- **Form.** The instrument is styled a *dedication* and contains a public-domain dedication
  (Section 3). How earlier dedication-shaped instruments were received is recorded in
  `ACD-1.0.comparison.md` §1.4 (CC0, withdrawn) and `ACD-1.0.review-precedents.md` §1.57 (the Unlicense, approved over objections).
  Section 4 is a licence granted **independently** of Section 3 and expressly does not
  depend on Section 3 being ineffective (2.4, 4.4). Section 4 is granted *"whether or not Section 3 is effective"* (ACD-1.4 §4.4; the words "redundant but not void" were in 1.0 and were removed in 1.1) *(2026-11-27: matched to the ACD-1.4 text.)*. The licence is
  therefore a licence in its own right, and can be reviewed as one.

以上は審査者向けの参考資料であり、送信するメールではない。

---
