---
file: LICENSES/ACD-1.7.review-responses.md
audience: ai, human (提出者), 監査人, OSI license-review participants, 第三者全般
last-updated: 2026-12-28
canonical-ref: LICENSES/ACD-1.7-DRAFT.txt (この冊の答えが引く草案・唯一の権威) / LICENSES/ACD-1.7.known-limits.md (残した隙の一覧) / LICENSES/ACD-1.0.review-responses.md (1.0〜1.4 の想定問答の索引)
---

# ACD-1.7 草案 — 想定問答（1.7 の条番号で答える冊）

**この冊は、1.7 草案の字に向けられうる問いへの、我々の答えの材料である。** 出す版はいま ACD-1.4 で（`FROZEN.md`）、1.4 の答えは [`ACD-1.0.review-responses.md`](ACD-1.0.review-responses.md) から引く。条番号が版で違うので、1.4 の答えを 1.7 へ、1.7 の答えを 1.4 へそのまま移さない。

- 問いの元: 2026-12-27 に、AI の読み手へ「審査者として 1.7 草案に異議を出す」よう頼んだ回（統合の workflow）。独立の審査ではなく、問いの数は何も示さない。条の字に当てて残った物だけを載せた。
- 英語の部分は AI のモデルが書いた答えの材料で、オーナーの言葉でも、リストへ送る文でもない（B14・`REVISION-PROTOCOL.md` ゲート 0）。法律家は見ていない（B1）。
- 2026-12-28 に、次の答えの強すぎる断定を条の字に当てて絞った: 特許を持たない人の負担と後から支配する特許（会社が与える物の問い）、2.5(a) の集中管理と表の 2.1・2.5(b) の行、死後の承継人と 6.3 の請求（声の問い）、出力と特許・Result の連なり、共有の特許、登録意匠と未登録意匠、ライブラリの例、6.5 の後半、8.2(c) の手伝いの除外。材料の作成: OpenAI Codex（ChatGPT）RULE17-0001〜0012・0015・0017・0018 と WEAVE17-0010・取り込みと条の照合: Claude（ドシエ c6f743）。
- 答えより隙が残る物は、この冊でなく [`ACD-1.7.known-limits.md`](ACD-1.7.known-limits.md) の第 2 節 32〜40 項に置いた。

## Words that look unnecessary

**Q. *"To the fullest extent the law permits"* stands in eight places, although Section 2.7 already says it for the whole text. Why?**

> **English (ACD-1.7 draft):** It is repeated, and a shorter text could say it less often. Section 2.7 applies the phrase to each *"surrender, grant, permission, waiver, consent, authorisation, withdrawal, disclaimer, limitation, and covenant"*. Five of the eight places are about something that list does not name: the estoppel in Section 5.3, the persons bound in Section 7.2, the reliance in Section 7.4, and the signatures in Sections 10.2 and 10.4. In Sections 8.1 and 8.2 the phrase does repeat Section 2.7. It is kept there because some laws strike out a whole limit of liability if its own words go further than the law allows. No difference in strength is meant: Section 5.3 has the phrase and Section 3.1 does not, and the covenant in Section 3.1 is as strong as Section 2.7 makes it.

**逆側**: 「言わなくても同じ」と言われた前例の句そのもので、2 か所は重なりだと認めている。1.6 までの記録は `objection-map-reasoning.md` の O33。

**Q. Section 10.4 ends *"obliges no one to submit or accept anything"*. Did anything suggest otherwise?**

> **English (ACD-1.7 draft):** Hardly, and it could go without changing what a recipient may do. There is one reason for it. Section 4.1 says that this Dedication imposes no obligation, but it leaves out what a person is bound to as a Dedicator, and Section 10.4 does bind a Dedicator who includes a submission to identify certain material. The last sentence tells a maintainer that this is not a duty to accept submissions. Section 9.3, which names no governing law or forum, is a decision stated openly: a reader looks for such a clause and should be told that its absence is meant.

**Q. Does Section 7.3 add anything to Sections 2.4 and 4.1?**

> **English (ACD-1.7 draft):** For the licences, very little: Section 4.1 already says that no permission ends or narrows *"under this Dedication, for any reason"*. Section 7.3 is wider in one way. It covers everything *"this Dedication gives"*, so the covenants, waivers and consents too, and it says that none of them *"is suspended"*. Section 7.2(d) also takes from it which proceedings bind a trustee or receiver. It does not claim to override insolvency law: it speaks *"Under its terms"*, and what a court may set aside is left to the law ([known limits](ACD-1.7.known-limits.md), Section 3, item 15).

**Q. Why say in Section 4.4 that a request is not a condition, when Section 4.1 says there are no conditions?**

> **English (ACD-1.7 draft):** The two speak of different texts. Section 4.1 is about what this Dedication imposes. Section 4.4 is about what the Dedicator writes elsewhere, in a README for example, *"however phrased"*: "please cite us", and also "cite us". Section 10.2 uses the same description, so that such a line in a notice does not take the file out of the Dedication. The first half of Section 6.5 (*"Section 6 imposes no condition upon You"*) does repeat Section 4.1; the second half keeps the limits in Section 6, other than Section 6.3 on false representations, from taking back what another Section gives by its words.

**Q. Section 4.1 says no conditions, and then Section 4.2 lists what You need not do. Isn't that the same thing twice?**

> **English (ACD-1.7 draft):** Mostly, yes. The first sentence of Section 4.2 gives examples of Section 4.1, and the last one says again, for fields of endeavour and purposes, what Sections 1.4 and 2.2 already allow. They are kept so that a user who asks "must I give credit?" or "may I use it commercially?" finds the question answered in words, and so that a reviewer can point to one sentence for items 5 and 6 of the Open Source Definition. The part that does its own work is the one on offer and acceptance. The cost is length, and that a reader may look for an exception behind each repetition. There is none: the only exceptions are those Section 4.1 names.

## Who and what the words cover

**Q. Why is an automated system "You"? If an agent accepts the offer in Section 4.2, who is the party?**

> **English (ACD-1.7 draft):** People and companies are "You" without it: *"every person"* includes an entity (Section 1.12), and each holds the licences directly (Section 2.4). The words about systems close one argument, that a permission failed because the actor was not a person, and Section 1.4 says that a permission a system exercises *"extends equally to its operator and anyone it acts for"*. Taking them out would change little in practice. The text gives a system no legal status and does not say who the party is if a law requires acceptance: that law decides, and the operator and the person the system acts for are also "You" in their own right.

**逆側**: 1.0 と 1.4 の答え（`review-responses-boilerplate.md` Q33・`against.md` #170）が引く *so that no permission fails for want of a legal person to hold it* は、1.7 には無い。

**Q. "Computational Use" sounds like machine learning. Does it cover compiling and running a program, and does that change the patent licence?**

> **English (ACD-1.7 draft):** It covers them. Section 1.9 says *"any automated processing of the Work"*; training is an example, and the name does not narrow the definition. This matters in Section 2.3. Paragraph (a) reaches combinations with material that the Work is *"designed, documented, or reasonably expected to be used"* with. Paragraph (b), for Computational Use and Results, has no such words, but it reaches a claim only where the infringing feature comes from the Work: one the Work teaches or embodies, or that is extracted or learned from its content. So if someone runs a dedicated library inside an unexpected product, a claim the Dedicator controls on a feature that the library teaches or embodies is reached under (b), and a claim on a feature that only the rest of the product has is not. For a claim that needs both, a Dedicator could argue that the feature is the combination and is not in the Work. The text does not settle that case.

**逆側**: 普通の実行が (b) に入ることを起草者が意図したかの記録は見つけていない。1.8 で (a) と (b) の分け方を比べる材料である。

**Q. Is a registered design licensed? I searched the text for "design" and found it only in Section 1.12.**

> **English (ACD-1.7 draft):** Yes, on the patent side. Section 1.12 says that *"patent"* includes a registered design, so, where the Dedicator controls it, it is licensed by Section 2.3, within the limits of its paragraphs (a) and (b); where it does not, it is still covered by the promise in Section 2.5(b). It is not surrendered. An unregistered design right is, in our reading, a *"similar right"* under Section 1.6, so it is a Covered Right and is surrendered and licensed without those limits, though Sections 2.1 and 2.2 still limit what passes of a co-owner's share or of a right the Dedicator has only under a licence. A designer who has both for the same icon gives them in different Sections. The example notice in Section 10.1 shows only *"A patent licence is granted"*, and a user has to read Section 1.12 to know that this includes the registered design.

**Q. Sections 1.7 and 2.3 define "controls" by pointing at each other. Is that circular?**

> **English (ACD-1.7 draft):** The Sections do point at each other, but the test is a fact outside the text: can the Dedicator license the claim without breaching a duty to someone else or paying them? Take a patent owned with a partner. Section 1.7: a claim the Dedicator owns *"solely or jointly"* is a Patent Claim. Section 2.3: it is licensed if the Dedicator may license it alone, without breaching an obligation to, or paying, the partner or anyone else, and then for acts that infringe it as paragraph (a) or (b) states. Section 2.5(b): if not, the Dedicator still promises not to assert it against those acts, *"whether or not the Dedicator controls it"*. That is why the definition is wider than the licence, and why one phrase such as "claims it can license" would give a recipient less.

**Q. Section 2.2 licenses "Computational Use", which includes using a Result. Does that mean I need permission to use a model's output?**

> **English (ACD-1.7 draft):** No. Section 2.2 licenses the exercise of Covered Rights, which are rights in the Work. If an output contains nothing in which such a right exists, Section 2.2 has nothing to license, and the text does not say otherwise: Section 8.1 does not warrant *"any right's existence in the Work"* (printed there in capitals), and Section 2.7 says You need not work out which permission has effect. For patents ask two further questions. Does the Dedicator control the Patent Claim within Section 2.3? Does the infringing feature meet paragraph (b)? An output can qualify as a Result even if its only infringing feature came entirely from a pre-existing tool and the Work neither taught nor embodied it. Processing alone would not bring that feature within paragraph (b). Section 6.1 preserves third-party rights subject to its stated exceptions. The definition of a Result goes on without end, *"directly or indirectly"*, so that a chain of models does not break it; the chain must still lead back to processing of the Work, and the text sets no rule for proving that link. It shows how far the promise goes, and not that a permission is needed at each step. ACD-1.4 said in words that it did not decide whether rights exist in outputs (its Section 6.4); this draft leaves that sentence out, so the answer has to be read from these Sections.

**逆側**: 学習を名指すこと自体が「許しが要る」という規範を育てうる、という批判は残る（1.4 の答え: `review-responses-clauses-2.md` の §6.1 の問い・`against-2.md` #360）。

**Q. The Work sits inside other material of the Dedicator's. To take the Work out, a tool copies the whole for a moment. Is that copy of the other material allowed?**

> **English (ACD-1.7 draft):** The words do not say so directly. Section 5.6 has the Dedicator promise *"not to assert rights in that material against extracting or re-utilising what is the Work"*, which covers the taking out, but it does not name a passing copy of the material around the Work. What covers it is outside this text: Section 6.1 *"excludes no licence that the law implies from the Dedicator's own supply of the Work or anything else"*, and many laws allow a transient copy made only to enable a lawful use; we have not checked each country.

**逆側**: 本文に 15 語ほど足して一時の複製を名指すと、献呈者のほかの素材の権利を一般に削る向きに読まれうる（開示 39 項・LH-156 の線とぶつかる）。だから字は足さず、ここで答える。*（材料の作成: OpenAI Codex（ChatGPT）JOIN28 の 16B3・取り込みと条文の照合: Claude（ドシエ c6f743）・2026-12-28）*

**Q. If I modify this text, may I say inside it that it is "based on ACD-1.7"?**

> **English (ACD-1.7 draft):** Yes, in our reading. Section 10.5 governs the name and identifier under which a modified text is distributed: *"never under a name containing "Autonomous Commons Dedication" or an identifier containing "ACD-" followed by a digit"*. Saying where a text came from does not distribute it under that name, as long as its own name and identifier are different. No lawyer has read this answer.

**逆側**: 字には「出所として挙げてよい」とは書いていない。足すと名の禁止の境界を列挙で狭めたと読まれうるので、ここで答える。*（材料の作成: OpenAI Codex（ChatGPT）JOIN28 の 32A3・取り込みと条文の照合: Claude（ドシエ c6f743）・2026-12-28）*

**Q. The example notice says "A patent licence is granted". Is every patent the Dedicator can enforce licensed?**

> **English (ACD-1.7 draft):** No. The licence in Section 2.3 reaches only Patent Claims the Dedicator controls (Section 1.7). A claim of a patent that the Dedicator is entitled to enforce but cannot license gets only the promise in Section 2.5(b) not to assert it, and that promise does not prevent help that a contract made before applying this Dedication requires. The notice summarises; the full text governs.

**逆側**: 通知の一文だけを読む人は、支配していない請求項も許諾されると読みうる（開示の第 2 節 38 項）。約束は許諾ではなく、2.5(b) の終わりの「前の契約が求める助け」で、権利者が別の人の手で主張されうる。材料の作成: OpenAI Codex（ChatGPT）SCOPE28 の 90001 と事例 91134・取り込みと条の照合: Claude（ドシエ c6f743）。

**Q. Can a notice name two versions, for example "ACD-1.6 or ACD-1.7"?**

> **English (ACD-1.7 draft):** Name one. If a notice names two, on our reading ACD-1.7 still applies to the material: Section 10.2 takes material out only where a narrower notice puts it under other terms *"instead of this Dedication"*, and a notice offering a choice does not do that. Whether the other version applies too is for that version's text.

**逆側**: 「or」を「どちらか一方だけを、受け手が選ぶ」と読めば、1.7 だけを当てにする受け手は、選ばなかった側の条を持たないのかが問われる。どちらの版も条件を課さないので、受け手が失う物は小さいと読むが、確かめた判例は無い。材料の作成: OpenAI Codex（ChatGPT）RULING28 の A13・A14（案の字は、そうした通知を無効にするので受け手が失う。採らない）・取り込みと条の照合: Claude（ドシエ c6f743）。
**Q. A Dedicator sells a boxed copy of the Work and also asks resellers for a fee per copy resold. Can it charge both?**

> **English (ACD-1.7 draft):** Only the first. Section 5.4(c) leaves outside the promises *"a payment You agreed to make for a copy that the Dedicator provides … not for permission to use the Work"*. A fee for permission to resell is a fee for permission, and the licences are *"royalty-free"* (Section 2.4), so Section 5.1 forbids imposing it.

**逆側**: 値段の中で「写しの代金」と「許諾の対価」が分かれていなければ、どちらかは事実で決まる。管理団体が自分の権利で取る分は 5.1 の外の問いになりうる（開示の第 2 節 3 項）。材料の作成: OpenAI Codex（ChatGPT）JOIN27-0013（12-27 の受けで「見送り」とした設例）・取り込みと条の照合: Claude（ドシエ c6f743）。

**Q. A mirror drops the list of excluded material that came with the Work. Do people who receive from the mirror lose anything?**

> **English (ACD-1.7 draft):** Not the licences. Each person holds them *"directly from the Dedicator, whoever supplied Covered Material … even without that person's prior receipt or action"* (Section 2.4), and no Section makes keeping the list a condition. What they lose is the evidence: without the list they cannot tell from the copy which parts Section 10.4 left out, and have to trace where those parts came from.

**逆側**: 除外の一覧を同梱する約束（10.4）は Dedicator を縛るだけで、ミラーを縛らない（開示の第 2 節 43 項）。一覧が落ちた写しを受けた人が、除外された部分も献呈されていると信じて使えば、その部分の権利者には何も約束していない。材料の作成: OpenAI Codex（ChatGPT）JOIN27-0019（12-27 の受けで「見送り」とした設例）・取り込みと条の照合: Claude（ドシエ c6f743）。

**Q. Must a contributor who uses only a pseudonym reveal who they are, for the list of excluded material?**

> **English (ACD-1.7 draft):** No. The undertaking in Section 10.4 *"does not require the Dedicator to make public an identity that those persons have not made public"*, and the Dedicator *"may identify those persons by the name, pseudonym, or other identifier under which they submitted the material"*. A person who only receives the Work need not *"inform anyone of anything"* (Section 4.2), a name included.

**逆側**: 仮名だけでは、後でその人の権利の承継者を探す人が誰を探せばよいか分からない。一覧はその限りで弱い証拠になる。材料の作成: OpenAI Codex（ChatGPT）JOIN27-0017（12-27 の受けで「見送り」とした設例）・取り込みと条の照合: Claude（ドシエ c6f743）。

**Q. I modified the Work and edited the licence text too. Must I rename my build?**

> **English (ACD-1.7 draft):** Not because of Section 10.5. That Section concerns *"this text as a document"* (Section 10.7): an edited licence text may not be distributed under a name containing *"Autonomous Commons Dedication"* or an identifier containing *"ACD-"* followed by a digit. It says nothing about the name of a program built from the Work, which the licences in Sections 2.2 and 2.3 cover. Whether the program's name may be used is a question of trademark and of false representation (Sections 5.4(a), 5.4(b) and 6.2); Section 6.2 grants no right in a trademark or trade name.

**逆側**: 改変した本文を同梱すると、受け手はどれが Work の条件かを本文の名で見分ける。改変本文の名を変えずに配れば、10.5 に反するのは本文の配布で、プログラムの配布ではない —— 審査者が「名の保護が改変物の配布を縛る」と読むなら、この区別を示す。材料の作成: OpenAI Codex（ChatGPT）FORK17-0020（12-27 の受けで「見送り」とした設例）・取り込みと条の照合: Claude（ドシエ c6f743）。

**Q. Patches reach the project by email or by an automated upload, with no notice shown before they are sent. What follows?**

> **English (ACD-1.7 draft):** Those patches are not Contributions: Section 1.11 requires a notice *"shown, where the material is submitted, to the person submitting it before it is submitted"*. So Section 10.4 does not dedicate them, and a Dedicator who includes them must list them as material *"submitted for inclusion but … not a Contribution"* (Section 10.4). Nothing changes for people who only receive the Work: their licences do not depend on any screen (Sections 2.4 and 4.2).

**逆側**: メールの経路で、宛先の頁や自動返信が通知を「送る前に」見せたと言えるかは事実で決まる。言えなければ、取り込んだ patch は寄与者が別に Dedication を当てるまで献呈されず、一覧に載せる手間がプロジェクトに残る。材料の作成: OpenAI Codex（ChatGPT）FORK17-0026（12-27 の受けで「見送り」とした設例）・取り込みと条の照合: Claude（ドシエ c6f743）。

## What each layer is for, and what it costs

**Q. A surrender, a licence, a covenant and a waiver over the same work: what does each add?**

> **English (ACD-1.7 draft):** Section 2.7 tells a user not to worry about it. For a reviewer, this is what each does that the others do not:
>
> | Section | What it adds |
> |---|---|
> | 2.1 Surrender | Where the law lets rights end, they end; nobody holds them later. Not a co-owner's share while its exception lasts, or a right held under a licence |
> | 2.2 Licence | Works where rights cannot be surrendered, and is the layer most likely to hold against a later owner |
> | 2.3 Patent licence | Patents, which Section 2.1 leaves out |
> | 2.5(a) | Also forbids authorising or helping someone else to assert the right |
> | 2.5(b) | Reaches a patent claim the Dedicator owns and is not free to license, and one it is entitled to enforce without owning, for acts that infringe as Section 2.3(a) or (b) states |
> | 2.5(c) and 2.6 | Moral rights, which Sections 2.1 and 2.2 leave out |
> | 2.5(d) | Claims of another kind, such as publicity or personality |
>
> If Section 2.2 has full effect in a country, Section 2.5(a) still adds its rule about helping others and, for rights already with a collective management organisation, the waiver of direct collection and the duty to identify them. We know of no court decision that needed all of them. CC0 has a waiver with a licence behind it; the added parts here are patents, claims of other kinds, and the promise not to help others.

**Q. What does a company that holds patents give by using this? Can it know on the day of release?**

> **English (ACD-1.7 draft):** Not completely, and its lawyers should be told so. Four things go together. (1) Under Section 2.3(b) the licence reaches a feature that someone's model *"learned from its content"*, and the company cannot list those in advance; processing the Work, or starting from it, is not enough by itself. (2) Patents it comes to control later are included, on the same tests in Section 2.3(a) and (b). (3) A claim it owned stays within the promise of Section 2.5(b) after it no longer owns the patent, and under Section 7.5 it may sell, exclusively license or pledge such a patent *"only subject to this Dedication"*. (4) Section 8.2 does not limit the liability for breaking these promises, other than for help the law requires (Section 8.2(c)). A company that cannot accept that should not apply this text to work its patents read on; Apache-2.0 asks for less. A person with no patents today still gives those it later owns or controls, and those granted on an application it owns (Section 1.7), and promises not to assert a patent it is entitled to enforce without owning, as an exclusive licensee may be (Section 2.5(b)); for one with none of these, these Sections cost reading time and nothing else. For a recipient they are the point of the text.

**Q. I put my voice in the Work. Someone's model now says things in my voice that I would never say. Can I stop it?**

> **English (ACD-1.7 draft):** As against that person, probably not on the ground that your voice was used: Section 2.5(d) promises not to bring a claim that treats a use as wrongful *"by reason of its being such a use or of what the Work contains"*, and names privacy, publicity and personality. It covers a living person, and after death those who take a right from the Dedicator (Section 7.2(a) and (b)); Section 7.2(c), which binds anyone entitled however the entitlement arose, is only for Sections 2.5(c) and 2.6, so on our reading a relative who has a claim of their own after death is not bound by this promise. What you keep: a claim, where the law gives one, that the output falsely says you made, approved, endorsed or sponsored it or are associated with it (Section 6.3); any right the law does not let you give up, data-protection rights among them (Section 2.7); and claims that rest on something other than the use, for example threats made with it. No permission is granted either (Section 6.4), so a platform that asks for proof of consent will find a promise and not a consent. **Do not apply this text to recordings of your voice or face if this result is not acceptable to you.**

**逆側**: 受け手にも献呈者にも重い答えである。`QUESTION-INDEX.md` の個人データの行は 1.4 の字（5.2(d) にデータ保護は無い）で書かれていて、1.7 では逆になりうる（known-limits 第 3 節 8 項）。出す版を替える日に直す。

## Distribution without an additional licence (OSD 7)

**Q. Does a person who receives the Work through a redistribution have to sign a new licence, or accept a distributor's terms, before the ACD rights apply?**

> **English (ACD-1.7 draft):** The text is designed so that the answer is no. Open Source Definition 7 says that rights attached to a program must reach every recipient without an additional licence execution. Section 2.4 gives each person the licences directly from the Dedicator, whoever supplied the Covered Material, from the moment the Dedicator applies this Dedication, even without the person's prior receipt or action. Sections 4.1 and 4.2 add that the recipient need not know of or accept this Dedication, and, if a law requires acceptance, the Dedication is an irrevocable offer to everyone. Section 4.3 permits redistribution on terms chosen by the distributor; those terms govern what that distributor gives and do not narrow what the Dedicator gave. Thus a downstream recipient is not asked to sign a second ACD agreement merely because the Work was passed on.

> That conclusion has limits which a reviewer should test rather than assume away. Section 10.2 is the rule for when a person applies this Dedication to material. Merely copying another person's notice does not, by itself, make the copier a new Dedicator; a notice must be used in a way a reasonable recipient would understand as applying it. A narrower notice can also place identified material under other terms. Section 10.4 separately governs Contributions and requires excluded material to be identified. If the original application, notice, or scope cannot be established, the recipient cannot infer an ACD grant from the presence of a file alone. This is a traceability risk, not a requirement that a recipient execute an additional licence.

**確認表（条文から追試できる境界）**

| 場面 | 追う条 | 読める帰結 | 残る確認点 |
|---|---|---|---|
| Dedicator が有効な notice と共に公開 | §2.4, §10.2 | 受領者は Dedicator から直接、追加署名なしで権利を持つ | notice が対象物を特定しているか |
| 受領者が再配布 | §4.1〜§4.3 | 再配布者の条件は「その人が与える物」に限られ、元の許諾を狭めない | 実際に何を同梱・表示したか |
| notice をただ残すだけ | §10.2 | それだけでは新たな適用にならない | reasonable recipient が適用と理解できる形か |
| Contribution に除外部分がある | §10.4 | 除外範囲を伴う形で示す必要がある | 除外者・範囲が識別可能か |

OSI の [OSD 7](https://opensource.org/osd) と [License Review Process](https://opensource.org/licenses/review-process) の観点では、この区別を「追加ライセンス不要」と「適用・範囲の証拠不足」に分けて提示する。これは承認を保証する主張ではなく、提出者が実際の配布経路と反例を示すための回答材料である。

## 出す版を替える日にすること

1. この冊の引用と条番号を、確定した 1.7 の字に当て直す。
2. `QUESTION-INDEX.md` の行のうち 1.4 の条で答えている物に、この冊と known-limits の項を並べる。
3. 1.4 の冊の答えで、1.7 に無い文に頼る物（1.4 の 6.4・9.2・1.6 の結び）を外す。
