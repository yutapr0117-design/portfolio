---
file: LICENSES/ACD-1.0.review-responses-clauses-2.md
audience: ai, human (提出者), 監査人, 第三者全般
last-updated: 2026-12-29
canonical-ref: LICENSES/ACD-1.0.review-responses-clauses.md (条項別の 1 冊目・§2〜§11) / LICENSES/ACD-1.0.review-responses.md (総論・索引) / LICENSES/ACD-1.0.txt (凍結中の本文・唯一の権威)
---

# ACD-1.0 — 想定問答（条項別・2 冊目: §12 MORAL RIGHTS とそれ以降の問い）

**この file は `ACD-1.0.review-responses-clauses.md` の続きである（2026-12-02 に、1 冊目が行数の予算 900 を越えたので §12 以降の問いを無改変で移した）。** 版の注・"I" が誰か・本書が非規範であることは 1 冊目の冒頭に従う。英語の引用ブロックの一人称は AI のモデルが書いた想定の声で、オーナーの言葉でもリストへ送る文でもない（B14・`REVISION-PROTOCOL.md` ゲート 0）。見出しが版を名乗らない答えの引用と条番号は **1.0 の本文の語**である（1 冊目の版の注の表）。

---
### §12 MORAL RIGHTS

**Q. 人格権は、在る国では放棄できない。§12.1 は空文ではないか。公有への献呈がどれもつまずく所ではないか。**

> **English (ACD-1.4):**
>
> **The premise is right for some countries, and Section 12 does not rest on the waiver.** Section
> 12.1 waives moral rights "to the fullest extent permitted by the law of each jurisdiction", so where
> the law permits no waiver it gives nothing. Section 12.2 stands beside it. It gives a covenant not
> to exercise those rights and a consent to acts that would otherwise infringe them, both "given for
> every jurisdiction, whether or not Section 12.1 has effect there". You need not find out which of
> them works where You are.
>
> **The law differs by country, so one sentence cannot answer for all.**
>
> - *Waiver is in the statute.* Canada: moral rights "may not be assigned but may be waived in whole or
>   in part" (Copyright Act s. 14.1(2)). United Kingdom: a signed written waiver may cover works
>   generally, future works included, and an act the rightholder has consented to is no
>   infringement (CDPA 1988 s. 87(1) to (3)).
> - *The statute lets the author make agreements.* Germany: the Copyright Act allows agreements about
>   changes to the work (ss. 29(2) and 39), within limits the courts set.
> - *The right cannot be given up as such.* France calls it inalienable (CPI L121-1), although, unless
>   terms more favourable to the author say otherwise, the author of software cannot object to a change by the
>   person the right to modify was assigned to, unless it harms the author's honour or reputation
>   (L121-7). In Japan the right is personal to the author and cannot be transferred (Copyright Act,
>   Article 59); authors there agree not to exercise it instead, and courts have rejected moral-rights
>   claims because of such an agreement in a contract.
>
> **An approved licence has a clause of the first kind.** EUPL-1.2 says that where moral rights apply
> "the Licensor waives his right to exercise his moral right to the extent allowed by law". Section
> 12.1 has that form. Section 12.2 goes further than EUPL-1.2, and nothing in that approval tested it.
>
> **What stays open, and is not in our favour.**
>
> 1. *Breadth.* The consent in Section 12.2 reaches "any act", and the Dedication is irrevocable
>    (Section 2.2). In 2023 Germany's Federal Court of Justice held that the right to be credited
>    cannot be waived in its core, and it counts a blanket and permanent waiver against validity
>    (I ZR 179/22; [extracts from a reprint](rounds/2026-11-29-bgh-i-zr-179-22-microstock-attribution-snapshot.txt)). Section 12 is on that side of the line. It is confined to the Work (Section 12.3)
>    and does not cover false attribution (Section 12.5), which narrows it but does not settle the point.
> 2. *A promise to the public.* The court decisions we hold concern contracts between identified
>    parties.
> 3. *If the clause fails somewhere*, the author could object to a use there on moral-rights grounds.
>    The copyright and patent licences would still stand (Sections 2.4, 12.6 and 15.2), but that is not
>    the same as freedom to modify.
>
> No lawyer has read Section 12, and a reader who needs certainty in one country should ask one there.
> A licence that says nothing about moral rights leaves the same question open. That is the case for
> having the clause, not proof that it works.

*(Dossier note, 2026-12-19; extended 2026-12-25 and 2026-12-26 — not part of the answer above.)* The question came up on `license-review` in December 2026, on another no-attribution licence with a moral-rights clause (PMP-SBsSL 1.1). Carlo Piana, writing in a personal capacity and as a practitioner of Italian law, said that moral rights, where they exist, are as far as they can tell all non-waivable, and called this [*"one of the stumbling points of all PD dedication deeds"*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-observed.txt#L251) (2026-12-15). That lands on §12.1; ACD-1.4 does not rest on §12.1 alone, because §12.2 is given *"whether or not Section 12.1 has effect there"*. Pamela Chestek then asked [*"Is there any reason that there shouldn't be a license provision that waives them where possible?"*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-17-observed.txt#L94-L95) (2026-12-17). On 2026-12-18 Shuji Sado replied that under Japanese law an author [*"can consent to particular uses of a work or agree not to exercise their moral rights"*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-18-observed.txt#L26-L27), and [*"I do not see any particular harm in providing for a waiver where legally possible, or for non-assertion to the extent permitted by law where waiver is not possible."*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-18-observed.txt#L43-L45) ACD-1.4 §12.2 gives both a covenant not to exercise and a consent. Their words are *particular uses*; §12.2 consents *"to any act by You or by any such person that would otherwise infringe those rights"*, so whether a consent that wide holds in Japan stays open (`ACD-1.0.jurisdictions.md` §2b, the Yamato paragraph; `review-readings-10.md` §1.559). The same message also says that, when an author releases their own software under the MIT License, which has no express moral-rights provision, it is reasonable to infer consent to modifications or an implied agreement not to exercise moral rights [*"to the extent necessary for the uses contemplated by the license"*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-18-observed.txt#L32-L33), and that there is Japanese case law supporting this kind of interpretation, [*"although not specifically in the context of Open Source licenses"*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-18-observed.txt#L34-L35). It does not name the cases.

**なぜこう答えるか**（2026-12-26 に書き直した・issue 21565）: 旧い答えは日本だけの問いとして答え、*"the prevailing view is"* と *"would be more likely to be struck down"* を根拠なしに書き、契約の実務の話を AI の一人称で述べていた。Piana 氏の問いは「在る国ではどこでも放棄できない」なので、放棄できる国（英国・カナダ）を先に示して前提を絞り、できない国では §12.2 が答える、と分けた。前提の全部は否定しない —— イタリア法は同氏の専門で、我々は条文の写しを持たない。

**根拠**: 英国は [写し](rounds/2026-11-16-cdpa-1988-s87-s90-legislation-gov-uk-snapshot.txt)、カナダは [写し](rounds/2026-11-19-canada-copyright-act-14-1-moral-rights-snapshot.txt)、フランスは [写し](rounds/2026-11-16-cpi-l121-1-l121-7-legifrance-snapshot.txt)、ドイツは [29 条](rounds/2026-11-16-urhg-29-gesetze-im-internet-snapshot.txt)・[39 条](rounds/2026-11-16-urhg-14-30-39-bgb-1922-1967-gesetze-im-internet-snapshot.txt) と [BGH I ZR 179/22](rounds/2026-11-29-bgh-i-zr-179-22-microstock-attribution-snapshot.txt)（転載からの逐語の片）、日本は [59 条](rounds/2026-11-16-minpo-chosakukenho-e-gov-api-snapshot.txt) と [判決 3 件](rounds/2026-11-30-jp-tose-2023-yamato-2001-moral-rights-nonexercise-snapshot.txt)、EUPL-1.2 は [*"the Licensor waives his right to exercise his moral right to the extent allowed"*](rounds/2026-12-10-approved-licences-licensor-non-assertion-recount-spdx-snapshot.txt#L28)。承認済みで人格権の語を持つのは EUPL の 2 版だけである（`ACD-1.0.gap-census.md`）。

**逆側**: (1) EUPL-1.2 の審査で放棄の文がどう論じられたかは読んでいない。承認は、その文が各国で効くことを示さない。(2) BGH の事案は、有償の素材サイトの規約で写真の氏名表示を手放した件で、無償の公衆への献呈ではない。衡量の結果は放棄を有効とした（B8）が、有効とした理由のうち「作品を外せば将来に向け権利が戻る」は、撤回できない ACD には無い。(3) Piana 氏は同じ通で、帰属は許諾の条件として書くべきだとも述べた。ACD は条件を置かないので、その道は取れない。(4) 英国法は計算機プログラムに氏名表示権も同一性保持権も与えない（B8 の 2026-11-20 の段）ので、英国のコードでは §12 の働きは小さい。(5) 同氏は 2023-11 に、人格権の定めが無くても気にならないと書いた（`ACD-1.0.review-readings-7.md` §1.504）。条を置いたこと自体が余計と読まれうる。

**合否**: (1) 放棄が効かない国が在ることを、先に認めているか。(2) EUPL-1.2 の承認を、§12.2 の先例として使っていないか。(3) 「包括的・恒久的」が不利に数えられることを、答えの中で述べているか。

**Q. §12.4 が遺族・遺言執行者まで拘束すると言うのは無理では。**

> **English (ACD-1.4):**
>
> It may not bind them everywhere, and the clause is written with that limit. Section 12.4 says that
> the covenant and the consent bind the persons Section 2.8 names, and anyone entitled to exercise or
> enforce Moral Rights in the Work after the Dedicator's death, "to the fullest extent the law
> permits".
>
> Two groups need different answers. An heir who takes the right from the author takes something the
> author had already limited; whether that limit passes with it is a question of succession law. A
> relative or a public body whose right to object comes from the statute itself takes nothing from the
> author, and a promise the author made may not bind them. In Japan, for example, the protection
> after death does not apply to acts found not to be against the author's wishes (Copyright Act,
> Article 60). A consent given in life is evidence on that question; it does not decide it.
>
> The clause is there because moral rights outlive the author in many countries. Without it, a
> recipient could be told that the promise ended with the person who made it. What it cannot do is
> override the law that gives those people their rights, and we do not say that it does.

**なぜこう答えるか**（2026-12-26 に書き直した・issue 21565）: 旧い答えは「長く残る危険が開いたままになる」という理由を *"Section 12.4 says exactly that as its reason"* と条文に帰していた。その文は 1.0 の §12.4 に在り、**出す版 1.4 の §12.4 には無い** —— 審査者が条文を引けば、答えの方が外れる。理由は我々の説明として書き、条文の語とは分けた。*"Its reliable effect is notice and construction"* も、確かめた根拠が無いので外した。**根拠**: 60 条は [写し](rounds/2026-11-16-minpo-chosakukenho-e-gov-api-snapshot.txt)、フランスの相続の語は [L121-1 の写し](rounds/2026-11-16-cpi-l121-1-l121-7-legifrance-snapshot.txt) の *"transmissible à cause de mort"*。**逆側**: 「受け継いだ人」と「法が直に権利を与えた人」の線は国ごとに引き方が違い、遺族が両方に当たることもある。どちらに当たるかを決めないと、この答えは使えない。

**Q. 自分の声や写真、日記を ACD-1.4 で出した人が亡くなった後、遺族は、その利用や、それで学習したモデルの利用を止められるか。（2026-12-27 追加・issue 21664）**

> **English (ACD-1.4):**
>
> **In some countries, perhaps yes, and the licence does not claim otherwise.** The copyright, database
> and patent licences do not end when the Dedicator dies. The open part is the law on a person's name,
> voice and likeness.
>
> While alive, the Dedicator is held by a promise. Section 5.2(d) covers "a right of privacy, publicity,
> or personality held by the Dedicator", and says that it is "a covenant about the Dedicator's own conduct
> and not a grant". After the death, two groups need different answers.
>
> 1. *Those who take the Dedicator's own right.* Section 5.3 extends the promise to the persons Section 2.8
>    names, heirs included, "to the fullest extent the law permits". California, for example, calls the
>    rights in a dead person's voice and likeness "property rights, freely transferable or descendible"
>    (Civil Code 3344.1(b)). They need a voice or likeness with commercial value at, or because of, the
>    death. They belong to the persons the Dedicator transferred them to, and otherwise to the family, and they
>    also cover some digital replicas. Whether a
>    right that the statute gives "after the death" is one taken from the Dedicator is not settled.
> 2. *Those whose say comes from the statute itself.* In Germany, distributing or publicly
>    showing a person's picture needs the consent of the relatives for ten years after that person's death (KunstUrhG, section 22, third
>    sentence). Nothing in ACD-1.4 gives that consent. Section 5.2(d) says that "rights of this kind held by any
>    other person are untouched", and Section 11.4 grants no permission "under any right held by a person
>    other than the Dedicator".
>
> An heir could be told that Section 5.1's second sentence, which Section 5.3 also extends to heirs, covers
> "any claim or cause of action", the heir's own included. We do not rely on that reading, because Section 5.2(d)
> speaks to this kind of right directly. Section 12.4 does not help either: it names those who enforce Moral
> Rights, which are the rights of an author and not of the person pictured.
>
> **So treat ACD-1.4 as a licence for the material, and not as a release from the person in it.** Someone who
> publishes their own voice, picture or diary, and wants it used after their death, should also leave a
> written consent and speak to the family. For source code the question hardly arises. A licence that says
> nothing about these rights leaves the same question open.

**なぜこう答えるか**: §12.4 の問いは人格権（著作者の権利）だけを扱い、写っている人・話している人の権利の死後には、どの冊も答えていなかった。前文が「学習されるための著作物」と言い、§1.3 が音声や映像まで Work に入れるので、音声の素材を持つ審査者は先にここを訊きうる。**法の字**: 独 KunstUrhG 22 条 3 文 [*"Nach dem Tode des Abgebildeten bedarf es bis zum Ablaufe von 10 Jahren der Einwilligung der Angehörigen des Abgebildeten."*](rounds/2026-12-27-de-kunsturhg-22-relatives-snapshot.txt#L15-L15)（4 文が Angehörige を配偶者・パートナーと子、どちらも無ければ親と定める・[gesetze-im-internet.de](https://www.gesetze-im-internet.de/kunsturhg/__22.html)）。加州民法 3344.1 条 (a)(2)・(b)〜(d)（[FindLaw の掲載・2026-01-01 時点と表示](https://codes.findlaw.com/ca/civil-code/civ-sect-3344-1/)）。どちらも 2026-12-27 に、要約の道具を通して読んだ。byte の写しは置いていない。依る前に公式の本文を読む。〔同日 補い（採掘）: 独の 1 文と 3 文は公式の頁の片を `rounds/` に置き、字が合うことを確かめた。加州の公式の頁は自動の取得を断った（HTTP 403）ので、加州の引用は私的な掲載の字のままで、公式の本文には当てていない〕**次に出す候補の 1.7 草案では、届かないことが語から読める**: 草案の §2.5(d) は *"a claim that the Dedicator holds or controls, or that another person holds through the Dedicator"* に限り、草案の §7.2(a) は相続人を *"as to what they acquire from the Dedicator"* だけで縛る。1.4 の §5.1 の広い読みに頼っていた受け手には、狭くなる。

**逆側**: 審査者は、受け手に別の同意が要るなら OSD 7（追加のライセンスを要しない）に触れると言いうる。同意を求めるのは人についての法で、このライセンスの条件ではない、が答えだが、学習用の素材を名指して売り込む文書が黙っていれば弱く見える。独の 22 条は肖像の条で、声と日記は別の法（一般的人格権）の問いになり、確かめていない。生前の同意が死後も続くか、日本の扱い、加州の (a)(2) の例外も読んでいない。法律家は見ていない。

**Q. AI 生成物の法的地位が定まっていないのに、それを前提にしたライセンスを作るのは時期尚早ではないか。存在しない権利をライセンスすると、偽の IP 規範を作ることにならないか。**

> **English:**
>
> This objection was raised on license-discuss in March 2026 against a different instrument
> (an "AI-MIT" proposal), in terms worth repeating: that we "should be extremely wary of setting
> licensing norms around AI-generated code, when the underlying ip rights themselves lack
> clarity", and that licensing non-copyrightable material risks creating false IP norms. It is
> the strongest objection to Section 9 and I think it is largely right — as an objection to
> instruments that **assume** a right exists.
>
> Section 9 is built the other way round. It does not assert that any right subsists in
> machine-generated material, and §9.2 says so in terms: the Dedicator "makes no representation
> that any right subsists in any part of the Work, and asserts no right in Machine-Generated
> Material." What follows is a conditional, not a claim:
>
> - **Where no right subsists**, §9.2 states that this Dedication "adds nothing to Your existing
>   freedom and takes nothing away." Nothing is licensed, because there is nothing to licence.
>   *(Note, 2026-11-03: "nothing is licensed" holds for that right only. §8 still licenses the
>   Dedicator's patent claims, and §5.2 still has the Dedicator forgo technological measures (in 1.4,
>   forgo asserting them) and collateral terms (in 1.4 with the exceptions §5.2(b) names), where no copyright subsists — errata E37; the 1.3 text reads "adds nothing to
>   Your existing freedom as to that right".)*
> - **Where a right subsists, or is later held to subsist**, Sections 3 to 8 and Section 12 apply
>   to it in full. *(ACD-1.4 note.)* 1.4 §9.2 applies the Dedication to *"a right that this Dedication reaches"*. Identify the right and its holder under §2.7, then use the provision that addresses it. Later recognition of a third party’s right does not supply the Dedicator with authority to grant it.
> - **§9.3** removes the question as a prerequisite to any permission granted here: You "are not required to
>   determine which parts of the Work are Machine-Generated Material", and no permission granted here depends
>   on that question "or on how any jurisdiction answers it, or on whether the answer changes."
>
> That last clause is the point. The jurisdictional divergence is real — the UK's CDPA s.9(3)
> and China's approach differ from the human-authorship requirement elsewhere, and the position
> may move. An instrument that **presumed** an answer would be premature and would go stale. An
> instrument that is **indifferent to the answer** is not: §9.3 removes classification of machine-generated parts as a prerequisite to exercising ACD permissions. A jurisdiction’s decision can still affect what rights exist, who holds them and what claims a third party has.
>
> So I would put it this way: the objection is correct that a licence should not predetermine the
> legal status of AI-generated material. §9 does not predetermine it. It is drafted so that the
> question need never be answered for the permissions to operate.

**なぜこう答えるか**: この反論は **§9 に対する最も強いもの**で、しかも**大筋で正しい**。
否定してはならない。答えは「その批判が当たる instrument とは**構造が逆**である」ことを
条文で示すことに尽きる —— §9.2 は権利の存在を主張せず、§9.3 は判定義務を利用者から外す。

**Perens が述べた「存在しない素材をライセンスすると偽の IP 規範を作る」は、この文書群が
最も注意すべき批判でもある。** ACD は「学習を許諾する」と言うが、許諾できるのは自分が
**持っている**ものだけである（§2.7）。持っていないものについて許諾のふりをすれば、まさに
その偽の規範を作ることになる。§9.2 の「何も足さず何も奪わない」という一文は、そこを
避けるために置かれている。

**この危険には名前と条文がある（2026-09-27 に一次資料で確認）。** 米国では
**17 U.S.C. §506(c)**（*"Any person who, **with fraudulent intent, places on any article a notice
of copyright** or words of the same purport **that such person knows to be false** ..."*）が
**copyfraud** を定めており、`license-discuss` では 2017 年に、米陸軍研究所の Cem Karan 氏が、
著作権の無い著作物に著作権を前提とするライセンスを使うときの *"potential problems"* の 1 つとしてこの条を挙げた。
同氏が引いた同所の弁護士の注記は、そのライセンスで出すことが著作権表示と同じに扱われ、この条の違反になるかを問い、
*"Don't know."* と答えている（`against.md` #258・一次資料は
`rounds/2013-06-license-review-nosa-2-0-limbo-observed-*.txt`）。

**ACD-1.0 がこの危険を負わない理由は、条文の形にある** —— §2.7 により
**Dedicator が保持する権利にしか及ばず**、§3 も §4 も、存在する権利にしか作用しない（引用ではない。権利が存在しない所は §9.2 が扱う・2026-11-29 に鉤括弧を外した）。
**存在しない権利を主張する構造を持っていない。**
**⚠ ただし「構造上そうなっている」ことと「そう読まれる」ことは別で、
本 Q&A がその読みを保証するわけではない。**

**Q. §6.1 が学習を「明示的に」許すこと自体が、学習には許可が要るという規範を育てないか。モデルや出力に権利が在るという前提を広めないか。（2026-11-11 追加）**

問いの元は Bruce Perens 氏（`license-discuss` 2026-03-19、上と同じ AI-MIT のスレッド）—— *"One is CREATION OF NORMS. Capitalized because I want Open Source folks to keep it in mind. Courts look at informal norms and codify them, and this is a tremendous risk to us."*（`license-discuss` の公開アーカイブの 2026 年 3 月分。写しは `rounds/` に置いていない）。

> **English (ACD-1.4):**
>
> The draft is written so as not to assert either premise. The Preamble says "silence is not
> refusal"; Section 6.5 says Section 6 "operates on its own footing (Section 2.4) and also states
> expressly what Sections 3 to 5 and 8 would in any event permit"; Section 6.4 says whether a right subsists in a model or output "is not decided
> here and does not need to be"; and Section 9.2 "makes no representation that any right
> subsists" and "asserts no right in Machine-Generated Material". What the text cannot control
> is how express statements are read in aggregate: whether courts would treat many express
> training permissions as evidence that permission is needed, and whether Section 8.4's patent
> licence over models and outputs, or Section 16.3's "may hold", would be read as asserting that
> such rights exist. We kept Section 6 express as a deliberate trade, for automated readers and
> for the EU Article 4(3) reservation question, and we accept that this warning weighs against
> that choice.

**なぜこう答えるか**: 本文はどちらの前提も述べないように書いてある。それでも、明示の許可が集まると規範に見える、という懸念（同氏の警告を学習の許可に当てた我々の読みで、同氏のこの通は学習の許可に触れていない）は、条文の外の問題で本文には答えられない。§6 を明示にした理由（自動の読み手、DSM 指令 4 条 3 項の留保の問い）と、その理由の代償をこの警告として同じ場所に置く（`review-responses.md` A4、`against.md` #132・#133）。portfolio-aa が審査者の問いを当てて残った 1 件である。

**Q. 学習に別の許しが要るのは、どの知的財産の制度の下か。学習を名指すことは、許しが要ると言うことにならないか。（2026-12-24 追加・`objection-map.md` O72・`against-2.md` #360）**

問いの元は McCoy Smith 氏（委員長 —— OSI の 2026-11-24 の頁が *Chair of OSI’s License Committee* と書く。「2026-01〜」という始まりの月は我々の読み・`ACD-1.0.reviewer-positions.md` の 2026-12-22 の補い）が 2026-12-07 に、別の提出（AIDL-1.0）の「学習の利用には明示の許しが要る」という説明へ向けた一文である —— [*"Under what intellectual property regime is a separate permission needed"*](rounds/2026-12-license-review-aidl-1-0-mccoy-smith-origin-legal-editors-observed.txt#L83-L83)。

> **English (ACD-1.4):**
>
> ACD does not say that training needs a permission, and we know of no law that gives a separate
> right called "training". What some laws give is a right over acts that training can involve:
> making copies (in the United States, 17 U.S.C. 106, which is subject to sections 107 through 122,
> fair use among them), and extraction from a protected database (in the EU). Whether those acts are
> excused differs from law to law. Article 4 of Directive (EU) 2019/790 excuses them for text and data
> mining, on condition that the rightsholder has not expressly reserved the use. Japan's Copyright Act
> Article 30-4 excuses use for information analysis, unless it would unreasonably prejudice the
> copyright owner's interests. Section 29A of the United Kingdom's 1988 Act excuses it only for
> non-commercial research.
>
> Where the law already lets You train on the Work, You need nothing from ACD, and ACD takes nothing
> away: Section 10.1 puts no restriction on You in respect of the Work. Where the law would ask for a
> permission, Section 4.1 already gives it for any purpose, and Section 6.1 says so in words. Section
> 6.5 admits this: Section 6 "states expressly what Sections 3 to 5 and 8 would in any event permit".
> The Preamble gives the reason for saying it: "silence is not refusal, but neither is it permission
> that an automated system can rely on".
>
> One part does not depend on this question. An exception to copyright or database rights is not a
> patent licence, so the grant in Section 8.4 does work that no text-and-data-mining exception does.
>
> The cost stays. A reader can still take an express permission as a sign that one is needed, and the
> text cannot prevent that. If it becomes settled that no permission is needed anywhere, what Section 6
> adds is only clarity, and that weakens this part of the gap we claim.

**なぜこう答えるか**: 問いは「どの制度の下で」と聞いているので、制度の名と条で答え、「許しが要る」とは言わない。条文の語は写しに当てた（`rounds/2026-11-19-us-17-usc-101-wmfh-106-201-snapshot.txt`・`rounds/2026-11-16-eu-tdm-and-conflict-of-laws-snapshot.txt`・`rounds/2026-11-19-jp-chosakukenho-19-20-30-4-tokkyoho-68-78-94-99-snapshot.txt`・`rounds/2026-11-19-uk-database-regulations-1997-cdpa-29a-snapshot.txt`）。米国の fair use が学習に当たるかの判決は写しが無いので、当たるとも当たらないとも書かない。学習の写しは侵害でないという善意の議論が在ることは `against.md` #132 が記録している。**逆側**: 最後の段は、我々の gap の一部が法の動きで縮みうることを自分から述べる。氏の問いは別の提出への問いで、ACD への発言ではない。

**続きの問い（2026-12-28・issue 21752）: AI が書いたソフトウェアには、承認済みのライセンスでは足りないと言うのか。学習と機械の著作を名指すと、MIT や Apache-2.0 では駄目だという印象を残さないか**

問いの元は 2 つある（近い指摘は反論の地図 O28 にも在る）。McCoy Smith 氏は同じ 2026-12-07 の通で、「AI の助けで作った物は既存のライセンスに合わない」と書いた提出者に、なぜ承認済みのどのライセンスも（*every* を強めて）当てはまらないのかと尋ねた —— [*"license not be applicable to any software or documentation developed"*](rounds/2026-12-license-review-aidl-1-0-mccoy-smith-origin-legal-editors-observed.txt#L39-L39)。Lawrence Rosen 氏は 2010-11-24 に、MPL 2 の案の 11 条（GPL のコードと組み合わせる許し）を [*"entirely unnecessary"*](rounds/2010-11-license-review-mpl2-rosen-section-11-entirely-unnecessary-observed.txt#L31-L31) と呼び、その組み合わせだけが許されるという誤った印象を残すと書いた —— [*"it leaves the incorrect impression that"*](rounds/2010-11-license-review-mpl2-rosen-section-11-entirely-unnecessary-observed.txt#L32-L32)。どちらも ACD 宛てではない。

> **English (ACD-1.4; reference material, the owner answers in their own words):**
>
> **The approved licences can be used for software made with AI tools, and ACD-1.4 does not say that
> they cannot. About training it says that they are silent, not that they refuse.** A licence gives
> permission under the rights its licensor has. Where a person holds copyright in the result, MIT or
> Apache-2.0 licenses it. Where nobody does, copyright stops nobody, and no licence is needed for
> that. A permission as broad as theirs may well cover training too. We do not count training or
> machine authorship as reasons for a new licence.
>
> Richard Fontana put the general point on `license-discuss` in April 2026, about files that instruct
> an AI agent: the traditional licences are appropriate if the material is copyrightable, and Fontana was
> [*"starting to come around to the view"*](rounds/2026-04-06-license-discuss-agent-skills-licensing-observed.txt#L134) that
> they are [*"appropriate even in situations where copyrightability is relatively"*](rounds/2026-04-06-license-discuss-agent-skills-licensing-observed.txt#L136)
> dubious. That is the situation Section 9 describes.
>
> **The preamble invites the other reading, and that is a fault in how it is written.** It says that
> the common legal tools "were drafted for a world in which a human author held rights", and that
> this assumption "now fails in three places at once". It means the assumption, not the licences:
> the first of the three is that it is "unclear whether rights subsist in machine-generated material
> at all", which is as true under ACD as under MIT. The preamble is "not part of the operative
> terms". A reader who stops there can still come away thinking that MIT does not work for
> AI-generated code. It does.
>
> **What Section 9 adds is words, not a result that an approved licence cannot give.**
>
> - **No claim to a right that may not exist.** The Dedicator "makes no representation that any
>   right subsists in any part of the Work" (Section 9.2).
> - **No sorting.** You need not find out which parts a machine made (Section 9.3). As we read them,
>   0BSD, MIT-0 and the Unlicense give the same practical answer without saying so: they put no
>   condition on the recipient, so there is nothing to sort the parts for.
>
> An author who wants only that should use one of those three, which are approved and far shorter.
> What we claim as different is the patent licence in Section 8.4 together with the absence of
> conditions.
>
> **Naming a permission can cast doubt on licences that do not name it, and part of that cost
> stays.** Lawrence Rosen raised this about a draft of MPL-2.0 in 2010. The text later submitted
> kept a permission to combine with GPL-family code, and put the general rule in front of it: ["You
> may create and distribute a Larger Work under terms of Your
> choice"](rounds/2011-12-license-review-mpl2-fogel-submission-text-contributor-version-observed.txt#L290-L290).
> ACD-1.4 has the same order: Section 4.1 licenses the Work "for any purpose whatsoever", and
> Section 6.5 says that Section 6 states "what Sections 3 to 5 and 8 would in any event permit".
> That answers the wrong impression about ACD. It does not answer a wrong impression about other
> licences, because the operative text says nothing about them. This answer and
> [`REVIEWERS.md`](REVIEWERS.md) ("What this does not claim") say it, but they do not travel with
> the licence.

**なぜこう答えるか**: Smith 氏の一文は、提出の理由が「AI の開発という種類」だと読まれたときに最初に来る問いになりうる（`ACD-1.0.review-readings-9.md` §1.539）。想定問答 Q1 は学習と機械生成物を理由から外しているが、前文は *machine learning, patents, and machine authorship* の 3 つを並べたままなので、本文だけを読む人には外したことが見えない。先に「足りている」と言い、前文の書き方を自分の落ち度として認める方が、§9 を守るより崩れにくい。

**逆側**: (1) §9 が結果を足さないと認めるので、「では 1.4 はなぜ長いのか」（A3）が重くなる。(2) 0BSD・MIT-0・Unlicense が同じ実際の答えを与えるというのは我々の読みで、法律家は見ていない。条件の有る MIT や Apache-2.0 では、権利の無い部分に表示の条件が働くかという別の問いが残り、ここでは答えていない。(3) MPL-2.0 の 3.3 が Rosen 氏の指摘に応えて書かれたと示す記録は読んでいない。言えるのは、案への指摘の後に出た本文が一般の文を先に置く、という順だけである（写しは 2011-12 の提出の本文）。(4) Fontana 氏の文は個人の見方で、言い切っていない（*come around to*）。Chestek 氏は同じ日に [*"Can you elaborate?"*](rounds/2026-04-06-license-discuss-agent-skills-licensing-observed.txt#L165) と尋ね、写しに答えは無い（全 3 通・`against.md` #211・反論の地図 O28）。この答えはその文を我々の不利な側として引いた。(5) 前文は 1.4 では直せない。1.5 から後の版は前文を持たない（[errata E88](ACD-1.0.errata-2.md)）が、出す版は 1.4 である。

**Q. 献呈した者と書いた人が違うとき、書いた人の人格権はどうなるのか。会社が献呈すれば、社員や委託先の人格権も片づくのか。（2026-12-26 追加・issue 21638）**

問いの元は Shuji Sado 氏が 2026-12-18 に、人格権の条を持つ別の提出（PMP-SBsSL 1.1）について書いた文である —— [*"where the copyright holder and the author are not the same person, the copyright holder cannot make such an agreement on behalf of the author merely by virtue of holding the economic rights."*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-18-observed.txt#L39-L41)

> **English (ACD-1.4):**
>
> **No. A Dedicator cannot give up another person's moral rights, and ACD-1.4 does not claim to.**
> Section 2.7 says that the Dedication "reaches only rights the Dedicator holds, now or in future", and
> Section 11.4 that it grants no permission under "any right held by a person other than the
> Dedicator". If a company applies ACD-1.4 to material whose author kept the moral rights, the waiver,
> the covenant and the consent in Section 12 are the company's. The author's rights stay with the
> author.
>
> **How often two people are involved depends on the law and on the contract.**
>
> - *Japan.* A program made at a company's initiative, by a person engaged in its business and in the
>   course of duties, has the company as its author unless a contract or work rule says otherwise
>   (Copyright Act, Article 15(2)). Then the Dedicator and the author are the same. For other works the
>   company must also publish the work under its own name (Article 15(1)).
> - *Germany.* The employer alone may exercise the economic powers in an employee's program, unless
>   otherwise agreed (Copyright Act, section 69b(1)). The section does not give it the moral rights.
> - *United Kingdom.* The rights to be identified and to object to derogatory treatment do not apply to
>   a computer program (CDPA 1988, sections 79(2)(a) and 81(2)). They can apply to its manual or
>   artwork, the first of them only if the author has asserted it (section 78(1)); we have not checked
>   whether the Act has further exceptions for work made by employees.
>
> **Three things in ACD-1.4 help where there are two people.** An author who submits a Contribution
> becomes a Dedicator of it, unless they state otherwise (Section 2.6), and a person can be a Dedicator
> while holding only Moral Rights (Section 1.4), so the author's own waiver, covenant and consent come
> with the patch. Any author may also apply the Dedication directly (Section 16.3). And a company that
> is the Dedicator promises "not to authorise or assist any other person to exercise" Moral Rights in
> the Work (Section 12.2), so it may not use its author to do what it promised not to do.
>
> **What stays open.** If a company releases work without asking its author, an author who kept moral
> rights can still object where the law allows it, and the text warns You only in general terms:
> Section 2.7 makes no representation that material in which another person holds rights is
> unencumbered, Section 13.2 gives no warranty that the Dedicator holds any right or that use of the
> Work does not infringe another person's rights, and Section 2.6 does not require the
> company to name such an author. Where an employee sends a patch for an employer, it can also be argued
> which of them is "the person making it". This is a limit on the freedom to modify that comes from the
> author's rights and not from a condition of ACD-1.4. We do not say that Section 12 removes it.
>
> EUPL, the only approved licence we found that names moral rights, has the same limit in its words:
> under version 1.2 "the Licensor waives his right to exercise his moral right". No lawyer has checked
> this answer.

**なぜこう答えるか**: §12 を見た審査者は「人格権は片づいている」と読みやすい。片づくのは献呈した者自身の分だけなので、先に「いいえ」と言う。§2.6・§12.2・§16.3 は助けになる範囲だけを述べ、穴が閉じたとは書かない。読みの記録（`ACD-1.0.review-readings-10.md` §1.559）はこの文を「新しい不利ではない」と書いた —— ACD だけの弱点ではないという意味では今もそうだが、答えを持たない理由にはならない。
**根拠**: 日本とドイツは [写し](rounds/2026-11-19-jp-chosakukenho-15-urhg-43-69b-employee-works-snapshot.txt)、英国は [写し](rounds/2026-11-20-cdpa-1988-s9-s78-s79-s81-s84-s94-legislation-gov-uk-snapshot.txt)、EUPL-1.2 は [L28](rounds/2026-12-10-approved-licences-licensor-non-assertion-recount-spdx-snapshot.txt#L28)。国ごとの帰属の細かい点は `FAQ.md` A20 が持つ。
**逆側**: (1) 人格権の条の働きが、前より狭く見える。(2) 同氏は同じ通で、著作者が自分のソフトウェアを MIT License で出せば、改変への同意か不行使の合意を推し量るのが合理的だと書いた —— 条が無くても足りる場面が在るということで、§12 の値打ちを下げる側にも読める。(3) §12.2 の「助力しない」は、雇用主が社員の権利の行使を支える義務を負う国では、その義務とぶつかりうる（`ACD-1.6-CLARITY-TRIAL.md` が記録・独と仏の法は確かめていない）。(4) 1.7 草案でも限界は残る。10.4 は提出を許した者のそれぞれを Dedicator にするが、提出もせず提出を許してもいない委託先はならない（`CHANGES-ACD-1.7.txt` の 1.7-61）。
**合否**: (1) 「いいえ」を先に言っているか。(2) §2.6 と §12.2 を、残った穴を塞ぐものとして書いていないか。(3) 出す版を替える日に、条番号（§1.4・§2.6・§2.7・§11.4・§12・§13.2・§16.3）を当て直したか。

**Q. §13 / §14 は Dedicator の側にしか利益が無い。公表されている新規ライセンスの基準は「licensor を構造的に優位に置く条項を持たない」と述べているが、これは当たらないのか。（2026-09-27 追加）**

> **English:**
>
> **The asymmetry is real.** Sections 13 and 14 of ACD-1.4 protect the Dedicator and nobody else. A
> person who applies the Dedication to changes of their own becomes a Dedicator as to those changes
> (§1.4, §16.3) and is protected as one. A person who only passes the Work on is not protected. That
> person may add a disclaimer of their own (§4.5); where they add none, the law of each place decides
> what they answer for. Most other one-sided provisions run against the Dedicator: §3 gives up
> rights, §§4 and 8 grant them, §12 gives up the enforcement of moral rights, and under §§10.1 and
> 10.4 a recipient is asked for nothing in respect of the Work and can lose no permission under the
> Dedication. Section 14.2 limits the protection: it leaves in
> place the Dedicator's liability for asserting a claim, or exercising a right, in breach of the
> covenants it lists.
>
> **Those two are not all that stays on the Dedicator's side.** In the text of ACD-1.4 we find four more
> things (the limits of the patent licence, such as §8.5, are answered under §8):
>
> - *Names and trademarks.* §11.1 grants no right in them, and §§5.1 and 5.2(b) leave the Dedicator free to
>   rely on them.
> - *Agreed payments.* The same two covenants except a payment You agreed to make for a copy, or for a
>   service that is not permission to use the Work.
> - *The Dedicator's other material and its own service.* The last paragraph of §5.2 keeps Section 5 off the
>   terms the Dedicator sets there, for example on a model it trained on the Work (errata E67, E68).
> - *Answers to a false statement.* §§5.1, 5.2(d) and 12.5 leave the Dedicator's own claims open where someone
>   says falsely that the Dedicator made or endorsed something (§11.3).
>
> The first three leave the Dedicator where every recipient already is. No covenant binds a recipient as such, and
> §4.5 lets a recipient distribute the Work under any terms, so a recipient may also keep its marks, charge
> for a copy, and set terms on its own model or service. The fourth is about truth, not about the Work. None
> of the four takes back a permission. A reviewer may still count them.
>
> §16.4 is a different matter. It reserves the name and the identifier, on a modified text, to **the Steward**:
> whoever first published the text, or the person the role was last assigned to (§16.5). A Dedicator who is
> not the Steward gets nothing from it. It is the one term that lets a role do what nobody else
> may, and it concerns the text as a document (§16.6).
>
> **Approved licences do not all have this form.** Until 2026-12-25 this answer said that every
> approved licence carries the same disclaimers. That was wrong. Of the 141 OSI-approved licences on
> the SPDX list, 2 have no disclaimer clause (Multics and NGPL), 81 protect only the authors or rights
> holders, 18 protect contributors as the licence defines them, and 40 also name people who distribute
> or modify. Among the 62 of 1,500 words or more, which is the group ACD-1.4 belongs to by length, 39
> name them (31 counted strictly), so on this point ACD is with the minority of 23. GPL-3.0, for
> example, extends its limit of liability to "ANY OTHER PARTY WHO MODIFIES AND/OR CONVEYS THE PROGRAM
> AS PERMITTED ABOVE" (section 16). The counts are a model's reading of the SPDX texts, made on 2026-12-17
> ([`APPROVED-LICENCES-DISCLAIMER-PARTIES.md`](APPROVED-LICENCES-DISCLAIMER-PARTIES.md)). Carlo Piana
> made the same contrast about another licence, in their personal capacity, on 2024-04-20:
> [*"the disclaimer only benefits copyright holders and not all who distribute"*](rounds/1999-2024-license-review-w3c-software-license-observed-5of7.txt#L616).
> They added that it was [*"not meant to raise any objection"*](rounds/1999-2024-license-review-w3c-software-license-observed-5of7.txt#L618).
>
> **In 2017 Piana had asked for more, and the text does not give it.** On an earlier version of the same
> licence, Piana wrote: [*"I would like to see this point addressed by all submitters"*](rounds/2017-08-license-review-w3c-piana-contra-proferentem-observed.txt#L44-L45).
> Piana doubted that it bears on the OSD, and named three people who can be liable without holding copyright.
> Under ACD-1.4:
>
> - *Someone who only hosts the Work* is not protected by Section 14.1, which names the Dedicator alone.
>   Section 13.1 says that the Work is provided "AS IS" without saying by whom; we do not count on it for a host.
> - *Someone whose changes are too small for copyright* is protected only as a Dedicator. Section 1.4 makes a
>   person one to the extent that they hold "or may hold" rights in the material. Where it is clear that they
>   hold none, that is open to dispute (errata E93).
> - *Someone who builds the Work into a separate project* is in the position of the host as to the Work.
>
> **A disclaimer of their own is a weaker answer than it looks.** Piana wrote that such terms would rest
> [*"on contractual or quasi-contractual grounds"*](rounds/2017-08-license-review-w3c-piana-contra-proferentem-observed.txt#L43), on [*"much less solid terrain"*](rounds/2017-08-license-review-w3c-piana-contra-proferentem-observed.txt#L44).
> That applies to ACD-1.4 with full force: a recipient holds the permission without accepting anything (Section
> 2.3), so nothing in ACD-1.4 makes a recipient agree to a host's terms. Section 4.5 allows a host's notice; it
> does not make the notice effective. A Dedicator who wants hosts and packagers covered by the licence itself
> should choose one that names them, such as GPL-3.0 (section 16) or MPL-2.0 (section 7).
>
> **The gap is a choice, and the later drafts keep it.** On 2026-12-17 the AI sessions that maintain the text
> considered naming distributors in the 1.6 draft and voted not to. A Dedicator would then be disclaiming for
> people who are not parties to the Dedication, and two questions would open: whether the exceptions for wilful
> misconduct and personal injury bind those people too, and what happens when a distributor has promised more.
> GPL-3.0 and MPL-2.0 show that such wording can be approved. The 1.7 draft (Section 8.2) still names only the Dedicator.
>
> **Why the requirement is thought not to reach them, and how far that goes.** In the one application
> read for this dossier (ModelGo Attribution 2.0, 2026-09-22), the requirement was about the **rights
> the licence deals in**: a termination fired on claims against the Licensor and not on claims against
> a licensee. (The next day its steward
> replaced the clause with one that applies [*"regardless of who is sued"*](rounds/2026-09-license-review-modelgo-duan-termination-revised-derivative-trigger-removed-observed.txt#L145).)
> ACD-1.4 has no condition on a recipient in respect of the Work (§10.1) and no termination (§10.4), so
> no recipient's permission depends on whom they sue. A disclaimer does not allocate the rights
> granted. It says that nothing is promised about them, and a recipient who is promised nothing has
> lost nothing they were given.
>
> **What this does not show.** Nobody in that exchange, as read, applied the requirement to a
> disclaimer; that is silence and not a ruling. Eleven of the 62 longer licences protect only the
> rights holder and are approved, but the [published process](https://opensource.org/licenses/review-process)
> says that earlier approval of similar terms does not bind OSI, and the requirement is written for new
> licences. A reviewer may also ask why a text that gives up everything else keeps this. Section 13.2
> disclaims warranties about title, third-party infringement and effectiveness, and those matters can
> affect a recipient's practical risk even where the grant is broad.

**日本語（要旨・2026-12-25 に出す版 1.4 の語と実測へ書き直した）**: **非対称は実在する。** §13 / §14 が守るのは Dedicator だけで、
自分の変更に ACD を当てた人はその変更の Dedicator として守られ、**渡すだけの人は守られない**（自分の否認は §4.5 で足せる）。
**旧文の「承認済みのすべてが同じ免責を持つ」は誤りだった** —— 冊は「真だが依拠しない」と書いていたが、2026-12-17 の実測
（`APPROVED-LICENCES-DISCLAIMER-PARTIES.md`・モデルの読み）では、否認の無いものが 2 本、配る者や改変者まで名指して守るものが 40 本あり、
長い側 62 本では 39 本がそうで、**ACD は少数派の 23 本の側**である（`against.md` #353 は 1.6 の番号で同じ事実を記録している）。
Piana 氏の 2024-04-20 の指摘（個人の資格・異議ではないと添える）も同じ所を突く。
**2026-12-28 の補い（issue 21801）**: 上の英語は、同じ Piana 氏の弱い方の通（2024 年・異議ではない）だけを引いていた。2017-08-09 の通は、すべての提出者がこの点に答えることを望み、「配る者が自分の否認を足せばよい」という逃げ道を、契約の上の弱い地盤だと退けている —— 我々の答えが頼っていた所そのものである。3 つの場合（置くだけ・著作権に足りない変更・部品として組み込む）に 1 つずつ答え、足りない所を先に書いた。
**逆側**: (1) 氏は同じ段で OSD への影響は *"arguably no impact"*（ただし *"or has it?"* と続く）と書き、承認の条件にはしていない。その W3C のライセンスの審査の結果は、この答えの根拠に使っていない。(2) 「配る者を守りたければ GPL-3.0 か MPL-2.0 を」と書くので、ACD を選ばない理由を 1 つ渡している。(3) §13.1 が誰の提供かを言わないことを、配る者に有利に読む余地は在る。我々はそれに頼らないと書いただけで、読めないとは言っていない。(4) 直すかは 1.8 の材料で、議題 128 が挙げた 2 つの割れに答える形が要る。
**基準が当たらないと考える理由は、当てられた形にある** —— 2026-09-22 の適用
（`review-doctrine.md` §1.123）は**許諾する権利の配分**についてのもので、ACD には条件も終了も無い。
**この答えが示さないこと**: 免責にこの基準を当てた判断は見つかっていないだけで、当たらないと決まったのではない。承認済みの前例は OSI を縛らない。
一人称の文は、合議 議題 30 により事実の文へ替えた。
**2026-12-29 訂正（issue 21917）**: 旧文は、免責のほかに献呈者の側に残る物を「もう 1 つ、§16.4」とだけ書いていた。誤りは 2 つ。(1) 1.4 の字では、名前と商標（§11.1・§5.1・§5.2(b)）、合意した支払い（§5.1・§5.2(b)）、献呈者の他の素材と自分の役務（§5.2 の末の段）、虚偽の表示への請求（§5.1・§5.2(d)・§12.5）も残る。(2) §16.4 は Steward の物で、Steward でない献呈者には何も残さない。入口（`REVIEWERS.md`）の基準の表と `submission-osd.md` §3b-i の表は §5.2 の末の段を既に挙げており、この答えだけが少なく数えていた。**逆側**: 優位に見える項を自分から増やして渡すことになる。「受け手も同じことができる」は我々の読みで、この基準をこの 4 つに当てた記録は見つけていない。

**Q. EU のサイバーレジリエンス法は、製造者と *open-source software steward* に脆弱性への対処を求める。ACD を当てると、そのどちらかになるのか。§13.3 はその義務を外すのか。（2026-12-27 追加・issue 21722）**

規則 (EU) 2024/2847 の製造者の報告の義務は 2026-09-11 から始まっていて、残りの多くは 2027-12-11 から始まる。§13.3 は保守も修正もしなくてよいと言うので、会社の法務は 2 つを並べて読む。ACD-1.4 の §16.5 が *"the Steward"* という同じ語を別の意味で使うことも、混同の元になる。

> **English (ACD-1.4):**
>
> **Applying ACD-1.4 creates no duty under that law, and Section 13.3 removes none.** Section 13.3 says
> what this text asks of the Dedicator: "no duty to maintain, update, correct, support, defend, or
> continue to make the Work available". It is a statement between the Dedicator and the people who use
> the Work. A duty owed to the public under a regulation is outside it, and no licence can waive one.
>
> **What decides is what the person does with the software, not which licence they chose.** As we read
> the Regulation and the examples in the Commission's guidance:
>
> - *An individual who publishes a library and actively maintains it, without charging for it*, has no
>   duty under it (Example 34). A link for voluntary donations does not change that.
> - *Someone who only contributes code* to software that is not under their responsibility is outside
>   it (recital 18).
> - *A company that publishes a component free of charge and also builds it into its own product* can be
>   an "open-source software steward" for that component (Examples 25 and 29). A steward has to have a
>   documented cybersecurity policy, among other duties (Article 24). **This is the case a company
>   considering ACD should check first, and Section 13.3 is no answer to it.**
> - *Whoever markets a product containing the Work under their own name* can be the manufacturer of that
>   product (Article 3(13)), and has to use due diligence with the free software in it (recital 34).
>   Section 13.1 gives them no warranty to rely on. Section 4.2 lets them modify the Work, so as far as
>   the Dedicator's rights go they can correct it without asking.
>
> **"The Steward" in ACD-1.4 is a different thing.** In Sections 16.4 and 16.5 it means whoever keeps the
> name and the version numbers of this licence text. Section 16.6 says that those Sections "are not
> terms of the Work". Being that Steward says nothing about whether someone is a steward of software
> under the Regulation, and a Dedicator does not become either one by applying the text.
>
> **What stays against us.**
>
> 1. *The text gives no warning.* A company that reads only Section 13.3 may conclude that it owes
>    nothing. Section 14 says that some liability cannot be excluded; nothing in ACD-1.4 says that
>    duties owed to the public remain. MIT and Apache-2.0 do not say so either, but neither has a clause
>    of its own saying that there is no duty to maintain.
> 2. *The lighter treatment is for free and open-source software.* The Regulation's definition asks that
>    the source code be openly shared. ACD-1.4 does not require that, so a release without source may
>    fall outside these examples.
> 3. *Using one word for two roles invites confusion*, and the 1.7 draft keeps it (Section 10.6).
> 4. *We have not read the official text of the guidance.* We read four of its examples as another site
>    quotes them. Two sites that describe the guidance give its number as C/2026/6013, and one says
>    that it is not binding. No lawyer has checked this.

**なぜこう答えるか**: 「無償なら関係ない」と答えるのがいちばん楽だが、手引きの例 25 と 29 は、無償で公開した自社の部品を自社の製品に組み込む会社を steward と呼ぶ。ACD を当てる会社にいちばん起きやすい形なので、有利な例（個人・寄与者）と同じ所で先に言う。
**根拠**: 法の片と例の片は [写し](rounds/2026-12-27-eu-cra-manufacturer-steward-guidance-examples-snapshot.txt)。steward の定義は [ここ](rounds/2026-12-27-eu-cra-manufacturer-steward-guidance-examples-snapshot.txt#L23)、前文 18 の寄与者は [ここ](rounds/2026-12-27-eu-cra-manufacturer-steward-guidance-examples-snapshot.txt#L40)、例 25 は [ここ](rounds/2026-12-27-eu-cra-manufacturer-steward-guidance-examples-snapshot.txt#L59)、例 29 は [ここ](rounds/2026-12-27-eu-cra-manufacturer-steward-guidance-examples-snapshot.txt#L64)、例 34 は [ここ](rounds/2026-12-27-eu-cra-manufacturer-steward-guidance-examples-snapshot.txt#L68)。適用の日は [2026-12-01 の写し](rounds/2026-12-01-eu-cra-support-and-reporting-snapshot.txt) に在り、steward の報告の開始は 2027-12-11 と委員会の頁が説明している。ACD の側は §4.2・§13.1・§13.3・§16.4〜§16.6。
**逆側**: (1) 例は手引きの例で、法の文ではない。どの会社が当たるかは、供給と支援の形を 1 つずつ見て決まる。(2) steward は法人だけなので、個人の Dedicator の答えをそのまま会社に渡すと誤る。(3) 会社が義務を果たすために受け手へ登録を求めれば、§5.2(b) の約束に触れうる。この法が登録を求めるとは読んでいないが、確かめてはいない。(4) 英国などの似た法には触れていない。
**合否**: (1) 「§13.3 は外さない」を最初に言っているか。(2) 会社が steward になりうる例を落としていないか。(3) 手引きを公式の本文で読んだように書いていないか。(4) 出す版を替える日に条番号を当て直したか —— 1.7 草案では §13.3 が 8.1 の末の文、§16.5 が 10.6、§5.2(b) が 5.1。

**Q. 再頒布時に本文を同梱する義務が無いなら、§13 / §14 の免責はどこまで実効的なのか。下流の受領者は、免責を見ないまま作品を受け取ることになるのでは。**

> **English:**
>
> This was raised against the Unlicense in its 2020 review — the observation that "there's no
> requirement to include the license on redistribution, making me wonder how effective the
> warranty disclaimer is." It applies to ACD-1.0 with equal force: §10.2 says You need not
> "reproduce any notice … retain this file, or inform anyone of anything."
>
> **The honest answer has two halves, and the second is a cost we accept.**
>
> **On the permissions**, retaining a notice is not a condition in the text. §1.4
> (§1.6 in ACD-1.4) defines You, §4.1 grants directly to that person, and §2.3
> states that acceptance is not required (ACD-1.4 §2.3 adds that You need not know of this Dedication). A recipient who never sees the text still
> holds the grant, because it does not travel through a chain of assent. This is the same structure
> that MIT-0 and 0BSD rely on, both approved. Losing the notice does
> not create a new condition under the Dedication. It can, however, deprive a
> recipient of evidence identifying the Work, its Dedicator and the grant.
> The chain-of-custody answer above accepts the same cost for §8.1: the recipient
> may need to show the connection to subject matter the Dedicator made available.
> Stating an unconditional grant does not supply that missing provenance.
>
> **On the disclaimer**, the objection lands. A disclaimer of warranty generally works better
> when the person it is asserted against has seen it — and in the United States, conspicuousness
> is a doctrine with teeth. If a redistributor strips the notice, §13 and §14 are being asserted
> against someone who never read them. §16.2 helps only where an identifier, a tag, or a reference to the Dedication by name travels; where
> nothing travels, nothing helps.
>
> **Why the trade was made this way.** A condition requiring notice retention is a condition, and
> §10.1 exists precisely to have none. The choice is between a disclaimer that is easier to
> assert and an instrument that asks nothing of its users, and this text takes the second. The
> risk of an unenforced disclaimer falls on the **Dedicator**, not on the recipient: an unenforced
> disclaimer exposes the person who gave the work away, not the person who received it. That
> asymmetry is what makes the trade defensible under the OSD, and it is why the point belongs in
> the disclosures rather than in the conformance argument. *Converse:* that particular
> risk must not be confused with the full cost of notice loss: missing provenance
> can also disadvantage the recipient trying to establish permission. Both costs
> belong in the disclosures; this answer does not establish that notice removal
> is harmless to recipients or that it settles the OSD assessment.

**なぜこう答えるか**: この反論は Unlicense の審査で実際に出たもので、**ACD にはより強く
当たる** —— Unlicense と違い ACD は §10.2 で「保持しなくてよい」と**明示的に述べている**
からである。

答えの構造は「**許諾の側は無傷、免責の側は本当に弱くなる**」であり、後者を認めることが
要点になる。ここで「§16.2 があるから大丈夫」と言うのは誤り —— 識別子も名称による言及も伝わらない場合を
救わない。**そのうえで、弱くなることの損は Dedicator が被る**（免責が効かなければ困るのは
渡した側であって受け取った側ではない）。**利用者に不利にならない形の欠陥**なので OSD 適合
の議論ではなく開示に属する、という切り分けを明示する。

**2026-11-30 訂正（逆側として併記）**: 旧答えの「許諾の側は無傷」「利用者に不利にならない」は、本文の条件と
依拠するための証拠を混同していた。通知を失っても本文上の保持条件は生まれないが、受領者が Work・
Dedicator・許諾の来歴を示せなくなる費用は残る。同じ文書の chain-of-custody 問答は、§8.1 の許諾を
支える事実を写しから示しにくくなることを既に認めている。§16.2 は識別子・タグ・名称による言及のいずれも伝わらない場合の来歴を
補わない。免責が効かないという特定のリスクは Dedicator にあるが、通知を失う選択の費用全体が
Dedicator だけに掛かるわけではない。両方を開示し、受領者の不利益が無いという OSD 適合の根拠にしない。

**Q. EU の製造物責任の法は、契約で責任を外すことを許さない。§14 は何を外しているのか。欠陥のある ACD の部品で人が傷ついたら、誰が責任を負うのか。（2026-12-27 追加・issue 21678）**

問いの元は 2 つ在る。Mike Milinkovich 氏は 2023-02-23 に `license-discuss` で、EU のこの指令の改正が、オープンソースの共同体に責任を負わせうると書いた。McCoy Smith 氏は 2022-12-11 に、多くのライセンスの免責は地域の法が許す分だけ効くと書いた（どちらも言い換え・`ACD-1.0.review-readings-11.md` の 8）。改正された指令 (EU) 2024/2853 は、2026-12-09 から市場に出る製品に当たる。

> **English (ACD-1.4):**
>
> **Section 14 does not exclude that liability, and does not say that it does.** Article 15 of
> Directive (EU) 2024/2853 says that liability under it is not to be, "in relation to the injured
> person, limited or excluded by a contractual provision". No licence can change that. Section 14.1
> excludes liability only "TO THE FULLEST EXTENT PERMITTED BY APPLICABLE LAW", and Section 14.2 limits
> what cannot be excluded only "to the greatest extent that law permits". For this liability, towards
> an injured person, that extent is nothing.
>
> **Who is liable is decided by the Directive, not by ACD.**
>
> - *Someone who releases free and open-source software outside a commercial activity* is not covered:
>   Article 2(2) says that the Directive "does not apply" to such software. Recital 14 adds that
>   putting it on an open repository is not, in general, making it available on the market.
> - *A manufacturer that builds such software into a product it sells* can be liable for harm the
>   software causes. Recital 15 says so, and says that the maker of the software is not.
> - *A business that releases software in the course of a commercial activity* can be covered even if
>   it charges nothing: Article 4(7) counts supply "in return for payment or free of charge". Applying
>   ACD-1.4 does not take it out.
>
> A recipient's permissions do not depend on any of this. A manufacturer that uses the Work should
> plan on carrying this liability itself; Section 13.1 gives it no warranty to rely on.
>
> **Three points where we have no complete answer.**
>
> 1. *The exclusion is for software whose source is openly shared.* ACD-1.4 does not require source, and
>    it can be applied to data and to model weights. A release without source, or one that is not
>    software, may fall outside the words of Article 2(2). Recital 13 says that information is not a
>    product; where a dataset or a set of weights falls is not something we can say.
> 2. *A small company needs more than Section 14.* Under Article 12(2), a manufacturer that built in the
>    software has no claim to recover from a software maker that is a micro or small enterprise, if it
>    has "contractually agreed" to waive that claim. ACD-1.4 needs no acceptance (Section 2.3), so we
>    would not count on Section 14.1 as that agreement. The Dedicator can ask a manufacturer for one, but
>    cannot make it a condition of getting or using the Work: Section 5.2(b) promises not to impose
>    obligations of that kind. Whether an agreement freely made on the side is "imposed" is not settled
>    by the text; we read it as not.
> 3. *The list at the head of Section 14.1 is shorter than the Directive's.* It names death and personal
>    injury. Article 6(1) also covers damage to property and the loss of data, with exceptions such as
>    those used only for professional purposes. For those, the reader has to rely on "TO THE FULLEST
>    EXTENT PERMITTED" and on Section 14.2. The 1.7 draft says it in one line: its limit does not reach
>    "any other liability that the law does not permit to be limited" (Section 8.2(b)).
>
> No lawyer has checked this. We read the English text of the Directive in extracts, and none of the
> national laws that carry it out.

**なぜこう答えるか**: 「法の許す限り」と書いてあるから大丈夫、で止めると、この法の下で許される限度が被害者に対しては 0 だという帰結を言わないことになる。先に 0 だと言い、次に誰が負うかを言う。多くの読み手（部品として組み込む会社の法務）が知りたいのは後者で、前文 15 が答えを持つ。
**根拠**: 指令の片は [写し](rounds/2026-12-27-eu-product-liability-2024-2853-integrator-recourse-snapshot.txt)（第 15 条は [ここ](rounds/2026-12-27-eu-product-liability-2024-2853-integrator-recourse-snapshot.txt#L47)、第 15 条と第 2 条 2 項の片は、別の日に取った [2026-11-16 の写し](rounds/2026-11-16-eu-product-liability-and-digital-content-foss-snapshot.txt)とも合う。前文 15 と第 12 条の片を持つ写しは 1 つだけで、2026-12-27 に取り直そうとしたが、EUR-Lex の頁は本文を返さなかった。前文 15 は [ここ](rounds/2026-12-27-eu-product-liability-2024-2853-integrator-recourse-snapshot.txt#L68)、第 12 条 2 項 (b) は [ここ](rounds/2026-12-27-eu-product-liability-2024-2853-integrator-recourse-snapshot.txt#L43)）。適用の日は、第 2 条 1 項の元の字が *"after 9 December 2026"* で、2026-05-07 の訂正文が *"after 8 December 2026"* に替えた（訂正文は別の AI が読んだもので、我々は読んでいない・[2026-11-30 の写し](rounds/2026-11-30-eu-de-foss-scope-and-transition-snapshot.txt)）。
**逆側**: (1) 3 つの弱い所を自分から並べるので、§14 は前より弱く見える。(2) 2 は設計から来る費用である。受け入れを求めない形（§2.3）と、脇に義務を置かない約束（§5.2(b)）が、小さな会社が法の用意した守りを取りにくくしている。署名を取る形のライセンスなら、この費用は小さい。(3) 指令は加盟国の法を通して働く。国内の文は 1 つも読んでいない（ドイツの法は 2026-10-22 付けで BGBl. 2026 I Nr. 321 と、[弁護士の解説](https://www.anwalt.de/rechtstipps/neues-produkthaftungsgesetz-was-ab-dem-9-dezember-2026-gilt-289684.html)が書く）。(4) 前文は条ではなく、裁判所を縛る字ではない。(5) 指令の外の責任（各国の不法行為の法など）は、ここでは答えていない。
**合否**: (1) 「被害者に対しては何も制限しない」を先に言っているか。(2) 「無償なら外れる」と書いていないか。(3) 国内の法を読んだように書いていないか。(4) 出す版を替える日に、条番号（§2.3・§5.2(b)・§13.1・§14.1・§14.2）を当て直したか —— 1.7 草案では 8.1・8.2 と 5.1。

**Q. 許諾の射程と、終了トリガーの射程が食い違っていないか。複数の権利を許諾しておいて、
そのうち一部の権利についてだけ効果が生じるのはなぜか。**

> **English:**
>
> This question was put to another submission in the September 2026 review — a licence granting
> "copyright, patent, trade secret, and database rights" whose termination clause fires only on a
> patent or copyright assertion. The reviewer asked what principle explains the boundary: would a
> database-right claim leave the grants intact? A trade-secret claim? It is a good question and
> it generalises: **wherever a licence grants over set A and reacts over set B, the difference
> between A and B has to be explicable.**
>
> ACD-1.4 does not have the asymmetry, because it has no B. §10.4 states: "No permission
> granted by this Dedication terminates under it, for any reason. This Dedication, in respect of
> the Work, contains no termination provision and no revival provision, because it attaches no
> condition to any permission in respect of the Work." §8.2 says that the patent licences "are
> not terminable by the Dedicator under this Dedication on any ground", and that "This
> Dedication contains no patent retaliation provision." What the law itself can end, in spite of
> those words, is set out in [`review-responses-clauses.md`](ACD-1.0.review-responses-clauses.md) §8.
>
> The design cost is real and is stated elsewhere: **no defensive termination** means a recipient
> who sues the Dedicator retains the permissions ACD already granted, and many reviewers regard defensive termination as a
> feature (`against.md` #16 and the comparison in §1.5 of `comparison.md`). What the structure
> buys is that the set-A/set-B question cannot arise here — there is no second set to explain.

**Q. 輸出規制や制裁の法を、この本文はどう扱うのか。受け手への注意も書いていないが、配る側が特定の国からの入手を止めなければならないとき、§5.2(b) の約束に反しないか。（2026-12-28 追加・issue 21756）**

ACD に向けて問われた記録は無い。物差しは OSD の側に在る。OSD 5 の注釈は輸出規制を名指して、注意は書いてよいが本文に組み込んではならないとし、Lawrence Rosen 氏は 2002-08-05 に RealNetworks の提出の草案へ、この注釈を引いて [*"Section 13.7 is problematic"*](rounds/2002-08-license-discuss-rpsl-rosen-severability-harsh-observed.txt#L229) と書いた。

> **English (ACD-1.4; reference material, the owner answers in their own words):**
>
> **The text has no export or sanctions term, neither a restriction nor a reminder.** The
> annotation to OSD 5 draws the line there: a licence may warn recipients that such laws exist,
> [*"however, it may not incorporate such restrictions itself."*](rounds/2026-12-27-osd-5-annotation-export-cddl-9-rpsl-12-7-snapshot.txt#L20)
> ACD-1.4 stays on the permitted side by saying nothing. Section 4.3 conditions the licence on no
> "restriction as to persons, groups, technologies, endeavours, or jurisdictions", and Section 10.1
> imposes no obligation on You in respect of the Work, other than in Your capacity as a Dedicator.
>
> **Two approved licences say more.** CDDL-1.0 has the recipient agree that
> [*"You alone are responsible for compliance"*](rounds/2026-12-27-osd-5-annotation-export-cddl-9-rpsl-12-7-snapshot.txt#L23)
> with export rules, and RPSL-1.0 makes the recipient
> [*"solely responsible"*](rounds/2026-12-27-osd-5-annotation-export-cddl-9-rpsl-12-7-snapshot.txt#L29)
> for not exporting unlawfully. So a clause of that kind has not always stopped an approval, and we
> do not say that it would. We leave it out because a duty to obey the law is a doubtful thing to
> put on a recipient. In the 2021 review of the 3D Slicer License, whose text had one, Pamela
> Chestek wrote that if the phrase is a condition, the licence ends when the licensee fails to act
> lawfully, and that this [*"is a violation of OSD 6"*](rounds/2021-06-license-review-3d-slicer-chestek-condition-question-observed.txt#L108).
> Whether it was a condition was the question Chestek was asking.
>
> **Silence has a cost.** ACD-1.4 says that it "reaches nothing else" beyond the Dedicator's own
> rights (Section 11.4), but it does not mention export law, so a reader who meets "for any purpose
> whatsoever" (Section 4.1) is not told that such laws still apply. They do. A Dedicator can say so
> beside the files. A reminder there is not a condition, and it imposes nothing.
>
> **Can a Dedicator who must block some downloads keep the promise in Section 5.2(b)?** That
> promise is not to impose on You "an obligation in respect of the Work" by an access condition, a
> click-through or similar means. As we read it:
>
> - *Refusing to serve a country or a listed person* imposes no obligation on anyone. Nobody is owed
>   a copy: under Section 13.3 the Dedicator has no duty to "continue to make the Work available".
>   People who get the Work elsewhere hold the same permission. The Dedicator has also promised not
>   to invoke "any law concerning the circumvention of such measures" against someone who gets round
>   the block (Section 5.2(a)); whether that includes the law on unauthorised access to a computer is
>   open. A government is not bound by that promise.
> - *A page that makes You promise something first*, such as "I will not re-export this", is the kind
>   of click-through that Section 5.2(b) names. The clause has no exception for what a law requires,
>   so a Dedicator who is ordered to ask for that promise is in an unsettled position. The person who
>   downloads is not: the permission does not depend on agreeing to anything (Section 2.3).
> - *A host or mirror that is not a Dedicator* has promised nothing, and may set its own terms
>   (Section 4.5).
>
> **One question we leave open** is whether sanctions law can treat the permission itself, given to
> everyone and never withdrawn, as something supplied to a listed person. Every public licence meets
> that question. ACD-1.4 does not claim an answer, and no lawyer has looked at it for us.

**なぜこう答えるか**: OSD 5 の答え（`ACD-1.0.submission-osd.md`）は §4.3 の *"jurisdictions"* を引いて終わり、「特定の配布者の server へ入れるかは別の問い」と 1 文で分けている。`FAQ.md` の A14 は、公法の義務は消えないと答える。どちらも、OSD 5 の注釈が置いた線と、止める側の Dedicator が自分の約束を守れるかには答えていなかった。§5.2(b) の文は *access condition* を名指すので、地域の遮断も違反だと読まれやすい。禁じているのは義務を課すことだ、と先に分ける。

**逆側**: (1) 注意の 1 文は、注釈が明文で許し、承認済みの本文にも在る。書かないのは選択で、法の不知を招く費用は受け手に落ちる。(2) Rosen 氏は 2021-06-08 に、法を守ると約束させるのは OSD を越えるとしつつ、注意を添えることは害にならないと書いた（[*"hurt to do so"*](rounds/2021-06-license-discuss-3d-slicer-rosen-drafting-not-for-amateur-observed.txt#L44) を否定する文）。氏の同じ通の *"OSI rejected"*（輸出の条の提出を退けた）は、CDDL-1.0 と RPSL-1.0 が承認されている事実とそのままでは合わない。退けられた提出の名は、氏の通からは分からない。(3) 遮断は義務を課さないという読みは我々のもので、*access condition* の語に重みを置けば逆にも読める。§15.1 は受け手に広い読みを選ばせるが、写しを受け取る権利までは与えない。(4) **1.7 草案では重くなる。** その 5.1 は課さないものに *"restriction"* を足しているので、遮断も「入手の条件による制限」だと読む余地が 1.4 より広い。出す版を替える日に、この答えの 1 つ目の点を書き直す。(5) CDDL と RPSL の語はモデルを通した取得の片で、原文を開いて確かめていない。承認の理由を述べた記録も読んでいない。

**合否**: (1) 「輸出の条を持つ本文は承認されない」と書いていないか（2 本が承認済み）。(2) 遮断と、約束を求める頁とを分けているか。(3) 制裁の法についての結論を書いていないか。

**Q. ソースコード・モデル・データを 1 つの定義に束ねるのは問題ではないか。（2026-12-26 追加・issue 21648）**

問いの元は、委員長の McCoy Smith 氏が 2026-09-07 に ModelGo の 2 件について出した公開の意見募集の 2 つ目の問いである（*"approval of AI-directed licenses"* か *"approval of licenses in general"* に関心の在る人へ意見を募り、リストの参加者へ向けた 4 問のうち）。1 つ目（ホスト型の提供）は下の問い、3 つ目と 4 つ目（終了）は上の問いが扱う。

> **English (ACD-1.4):**
>
> ACD-1.4 does this, and more of it than the licences they were asking about. McCoy Smith asked whether ["combining these two types of material together"](rounds/2026-09-07-license-review-modelgo-call-for-comments.txt#L69), a model and the software used with it, in the definition of what is licensed is a problem. Section 1.3 of ACD-1.4 puts *"source code, object code, documentation, data, metadata, audiovisual material"* in one Work.
>
> **The harm named in the OpenMDW review does not follow here.** Richard Fontana expected repositories holding things that are hard to fit into ["the notion that there is one clear set"](rounds/2026-08-license-review-openmdw-fontana-model-materials-categorically-broad-observed.txt#L52-L53), which would make the reach of the *termination* clause hard to understand. ACD-1.4 has no termination clause (Section 10.4) and puts no condition on You in respect of the Work, other than in Your capacity as a Dedicator (Section 10.1). A dispute about one file ends nothing for the others. That does not answer Fontana's next paragraph. Fontana allowed that the problem may have been latent in widely used open source licences all along, and said that what sets the OpenMDW term apart is that it is ["designed to sweep in a categorically broad set"](rounds/2026-08-license-review-openmdw-fontana-model-materials-categorically-broad-observed.txt#L61) of items. The kinds of material that Section 1.3 lists are broad too. The difference is that the Work is what the Dedicator applied this Dedication to, and not whatever is related to a model; how clear that is depends on the notice, as the first point below says.
>
> **What does follow, and is not in our favour:**
>
> 1. *You may not be able to tell which files are in the Work.* A notice covers the material it identifies or, if it identifies none, the material it accompanies (Section 16.2). One notice at the top of a mixed repository says little about any single file, and it dedicates nothing that belongs to someone else (Section 2.7).
> 2. *The promise to mark what is outside is narrower than it sounds.* Section 2.6 has a Dedicator identify material that a person submitted while stating otherwise, or that Section 1.9 excludes from being a Contribution. A library that the Dedicator copied in from elsewhere was never submitted, so the text does not ask for it to be marked. File-by-file tags solve this. Section 16.2 gives effect to them, and nothing requires them.
> 3. *The person applying it gives more.* Someone who puts code and a model in one Work licenses the patent claims that Sections 8.1 and 8.4 describe for both. To keep the weights under other terms, that person has to say so from the start, with a notice that identifies only the code or with a narrower notice on the weights (Section 16.2). Once this Dedication has been applied to the weights, a later notice does not withdraw it (Section 2.2).
>
> One licence over a mixed package is common practice. The OpenMDW steward put it as ["The unit of open source licensing has always been the work as provided"](rounds/2026-09-14-license-review-openmdw-bundling-defence-observed.txt#L75). That is a submitter's defence and not a finding of the committee. In the messages of the ModelGo call that this repository keeps, the submitter responded to the chair's question with [a list of earlier exchanges about the definition](rounds/2026-09-08-license-review-modelgo-duan-cites-us.txt#L53), and we found no message that argues it either way. Before the call, in the OpenMDW thread, Richard Fontana had written that at least the "sharealike" ModelGo licence, which was no longer under consideration when the call went out, ["seems to raise the same sort of issue"](rounds/2026-08-license-review-openmdw-fontana-model-materials-categorically-broad-observed.txt#L90).
>
> The 1.7 draft, which is not the version to be submitted, does not change this. Its Section 1.2 drops the list of examples, and its Section 1.13 adds a wider term, *Covered Material*, for the Work, anything derived from it and any Result. That term appears where permissions, promises and the absence of conditions are stated, and in the rule of construction. Its Section 10.4 extends the promise to mark to anything submitted for inclusion that is not a Contribution, and still not to what the Dedicator copied in.

**なぜこう答えるか**: 記録（`PEER-REVIEW-WATCH.md`）は、この問いを「当たらない。ACD-1.0 は材料を束ねる定義を持たない」としていた。1.0 §1.2 も 1.4 §1.3 も 6 種の素材を 1 つの Work に置くので、そのまま答えれば定義の条を開かれた所で崩れる。`against-2.md` #266 と `review-doctrine.md` §1.125 は「当たる」と書いていたが、英語の答えは無かった。約束の範囲は `ACD-1.5-UNIQUE-READING.md` が 10.4 について記録した読み（提出されたのでない vendored library は入らない・1.4 §2.6 と同じ）に合わせた。
**逆側**: (1) 弱い所を 2 つ、自分から言う。どちらも、どのファイルが対象かを言わない承認済みの短いライセンスにも在る性質だが、ACD は §2.6 と §6.5 で判定できることを約束の形で述べるので、期待が高い分だけ目立つ。(2) *submitted* を広く読み、献呈者が自分の repository に入れる行為も「提出」だとすれば、2 の範囲は広がる。§2.6 の *"a Dedicator who includes that material"* が含める人と提出する人を分けているので、この読みは採らない（我々の読み・法律家は見ていない）。(3) Fontana 氏は 2026-09-11 に *"flawed in its basic conception, as a consequence of the termination provision"* と書き、続けて 1 本で全部を覆うという狙いそのものを挙げた。終了が無いことは前半への答えにはなるが、後半を終了と切り離して読む批判への答えにはならない（反論の地図 O27）。
**合否**: (1) 「当たる」から始めているか。(2) §2.6 の約束を、第三者の素材の全部に及ぶと書いていないか。(3) Dolan 氏の文を委員会の判断として書いていないか。

**Q. 意匠権と実用新案は、放棄されるのか、特許として許されるのか（§1.5 / §8.1）。（Perens 氏 2019-03-16・Piana 氏 2024-12-18・2026-12-27 追加・issue 21748）**

**問いの出所**: ACD に向けて問われた記録は無い。Bruce Perens 氏と Carlo Piana 氏が、別の提出の許諾に「著作権と特許の外の権利が抜けている」と書いた。1.4 はその型の答えを §1.5 に持つが、意匠と実用新案は §1.5 にも §8 にも名が無い。

> **English (ACD-1.4):**
>
> **ACD-1.4 names neither, and its words leave three readings. For most software nothing turns on it.
> For icons, screen layouts, a drawing of an enclosure or a chip layout, it can.**
>
> The general point has been put to other submitters. In March 2019 Bruce Perens wrote of a draft of
> the Cryptographic Autonomy License that there would be necessary rights
> *"separate from copyright and patent in various jurisdictions, such as moral rights, mask rights, broadcast rights"*,
> and that [*"you should make a general grant of other necessary rights excluding trademark"*](rounds/2019-04-license-review-cal-approval-observed-1of61.txt#L225-L229).
> In December 2024 Carlo Piana faulted another text for giving a grant
> [*"only for copyright and not under every right that encumbers the free use of the software"*](rounds/2024-12-license-review-pbzc-chestek-lawyer-review-not-required-not-a-blocker-observed.txt#L43).
>
> **The general grant is there.** Section 1.5 begins with *"every right that the Dedicator holds or may come to hold in the Work anywhere in the world"*
> and ends its list with *"any right of similar effect"*. Section 3 surrenders those rights and
> Section 4 licenses them. Patent rights are taken out of that definition and given in Section 8.
>
> **The difficulty is which side of that line a design is on.** The Paris Convention lists patents,
> utility models and industrial designs [as separate objects](rounds/2026-12-26-utility-model-paris-1-5-jp-jitsuyo-1-2-3-14-de-gebrmg-1-11-snapshot.txt#L18).
>
> | If the right is | ACD-1.4 | What You get |
> | :-- | :-- | :-- |
> | A patent, as a design patent is in the United States | Section 8.1: a *"patent claim owned or controlled by the Dedicator"* | A licence and a covenant, where subject matter in the Work as made available causes the infringement |
> | A separate right, and a right *in the Work* | Section 1.5: a Covered Right | Everything: surrender, licence and covenant, for any use |
> | A separate right, but a right in the product made from the drawing and not *in the Work* | Neither by name | Only the second promise in Section 5.1: not to assert a claim that treats as wrongful *"a use of the Work that this Dedication permits or purports to permit"* |
>
> Section 15.1 prefers the reading that grants more among those the words allow, so we read the second
> row as the better one for a right of that kind. That is our reading and not a settled one.
>
> **Where the third reading would hurt.** Whether making the thing is *"a use of the Work"* is itself
> open. And Section 2.8 names a person to whom *"a Covered Right, or a patent claim that Section 8 reaches, is transferred"*.
> Someone who buys only the registered design holds neither on that reading, and could say that the
> Dedicator's promise does not bind them. Section 2.8 also names the Dedicator's *"assigns"*, which
> points the other way.
>
> **Approved licences have dealt with this in more than one way.** The Open Logistics License, approved as version
> 1.3 [in March 2023](rounds/2026-12-23-osi-board-minutes-2023-03-17-snapshot.txt#L32), says that its right of use includes
> [*"design rights, where applicable"*](rounds/2022-04-license-review-open-logistics-license-observed-13of15.txt#L309-L311).
> The Cryptographic Autonomy License describes the act and not the right: any action that would infringe
> [*"the non-patent intellectual property laws of any jurisdiction"*](rounds/2019-04-license-review-cal-approval-observed-59of61.txt#L236-L238).
> That wording does not raise the question of what is *in the Work*; ACD-1.4's does. MPL-2.0 and
> CDDL-1.0 license intellectual property rights other than patent or trademark, without a list
> ([`gap-census.md`](ACD-1.0.gap-census.md)).
>
> **What this does not answer.** ACD-1.4 is frozen, so the split stays in it; it is errata E115. ACD-1.6
> and the ACD-1.7 draft say that *"patent"* includes a utility model and a registered design. That
> settles the side, and for a recipient who relied on the second row it gives less, because the patent
> licence has limits that the copyright side does not. We have not counted how many approved licences
> name design rights. No lawyer has read this answer.

**なぜこう答えるか**: Piana 氏の文には、`ACD-1.0.review-precedents.md` の表が「当たらない」と 1 語で答えていた。§1.5・§7・§8・§12 を挙げるだけでは、意匠と実用新案がどれに入るかを言っていない。1.7 の変更の一覧の 12 項と 13 項は 3 通りの読みを既に書いているので、出す版の側で黙っていると、次の版の資料が先に欠陥を告げる形になる。

**逆側**: (1) 自分から割れを 1 つ増やす答えである。ソフトウェアだけの Work では実害の場面が出にくい（ドイツの実用新案はプログラムそのものを除く —— GebrMG 1 条 2 項 3 号・上の写し）。(2) 3 行目の読みは §1.5 の *"however arising"* と *"any right of similar effect"* に反するとも言える。だから 2 行目を推す。(3) 意匠を持ち出すと「ソフトウェアの外の作品のためのライセンスか」（B15）を呼ぶ。Mulan の Open Works License の提出者は [design patent を理由に挙げた](rounds/2023-02-license-review-mulanowl-open-works-observed-1of11.txt#L50)が、その提出は承認されなかった（反論の地図 O38）。不承認の理由は対象の範囲で、意匠ではない。(4) Perens 氏は同じ通で、自分の指摘は承認の妨げになるとは限らないと断っている（[L200〜L201](rounds/2019-04-license-review-cal-approval-observed-1of61.txt#L200-L201)）。

**限り**: 米国の design patent（35 U.S.C. §171）と EU の登録意匠の公式の本文は写しを持たない。日本の意匠法は 28 条だけ写しが在る。CAL の語は 2019 年の審査の中の版で読んだ。承認された版が同じ語を持つことは `ACD-1.0.gap-census.md` の一致の記録に拠る。

**Q. 条件を課すライセンスは、条件を果たしようがない形態の頒布にどう対応するのか。**

> **English:**
>
> Also from the September 2026 review, and the sharpest of the exchanges: a licence defined
> "Distribution" to include hosted and API access expressly, but its attribution condition
> required notices to be provided "with" the distribution. Asked what compliance looks like when
> only outputs reach the user and no materials are transferred, the submitter conceded that
> hosted access "falls within 'Distribution' as defined" and then concluded that **no obligation
> arises**, because "there is no Licensed Material to attach the License to."
>
> That answer is defensible and it is also an admission: the condition is inert in a delivery
> mode the licence expressly contemplates. The submitter declined to add an output-notice
> requirement — correctly, since such requirements have been treated as incompatible with open
> source — and said future drafting should address "the method of satisfying attribution, not as
> a condition on use."
>
> **The general principle is worth stating, because it is a failure mode rather than a defect of
> that licence.** A condition has to be satisfiable in every mode of distribution the licence
> defines, or it decays into a rule that binds some distributors and not others depending on
> delivery mechanism. An API that returns only predictions and a download that supplies the weights are two concrete ways to test the condition. The question arises whenever the delivery mode changes what the recipient receives.
>
> ACD does not encounter this because §10.1 imposes no condition in respect of the Work and §4.3
> attaches none to the licence, so there is nothing whose satisfiability depends on how the Work
> reaches someone. §16.4 (and, in 1.0, the translation proviso of §16.5) does place limits on distributing the text, but §10.5 and §16.6
> confine them to the licence text as a document: they "are not terms of the Work, they bind no
> one in respect of the Work" (ACD-1.4's words; ACD-1.0 said "they bind no recipient of the Work"). An operator running an ACD-covered model owes no attribution under §10.2 merely for serving predictions. If it dedicates its own model changes, its undertakings as Dedicator apply to those changes. Check separately whether a response contains a copy of material subject to other terms.

**⚠ 2026-11-01 注**: 引用した *"they bind no recipient of the Work"* は 1.0 の §16.6 の字面だが、
§16.4 は改変した本文を名前・識別子の下で頒布する誰でもを制限し、§16.5 は翻訳の頒布に条件を置くので、
受領者はそのどちらにもなりうる —— errata **E48**。**この答えの結論は変わらない**: 制限が及ぶのは
本文という文書の扱いだけで、Work の利用（ホスト型サービスでの提供を含む）には条件が無い。
ACD-1.4 の §16.6 は *"they bind no one in respect of the Work"* と述べる。

**なぜこの 2 問を置くか**: どちらも **2026 年 9 月の実際の審査で他の instrument に向けられた
問い**であり、条項が違っても**判断軸は同じ**である —— 「許諾した集合と反応する集合が違うなら、
その差を説明できるか」「定義した頒布形態のすべてで、条件は満たしうるか」。

ACD はどちらも構造的に回避しているが、**回避していることと、それを説明できることは別**で
ある。訊かれてから §10.4 や §10.5 を指すのでは、読み手はそこへ辿り着くまでに疑いを持つ。

**なお §10.5 / §16.6 の存在は、`against.md` #45 の記述を訂正する** —— あの項目は
「§11.1 と §16 を結ぶ 1 文が紙面に無い」と書いたが、**§10.5 と §16.6 が §16 を Work から切り離す文**で
ある。見落としだったので #45 に注記した。ただし §10.5 も §16.6 も §11.1 を名指さない —— 結びを語で明記したのは 1.4 の §11.1 第 3 文（*"Where Section 16 speaks of the name and the identifier of this Dedication, it speaks of the text of this Dedication as a document and not of the Work"*）である（2026-11-30 に本文で当て直した）。

#### §4.1 と §4.2 —— なぜ行為を並べるのか・動詞は著作権だけのものに見えないか（Chestek 氏 2022-07-04・McCoy Smith 氏 2025-09-22・2026-12-27 追加・issue 21710）

> **English (ACD-1.4):**
>
> Two reviewers have put this to other submitters, from opposite sides.
>
> Pamela Chestek asked in 2022, about the Open Logistics License: [*"Why is the grant so detailed? Why is it not simply a grant of all the rights of the copyright owner"*](rounds/2022-04-license-review-open-logistics-license-observed-6of15.txt#L275).
> The message was concerned about "unintentional loopholes", and suggested granting all the rights first and then
> adding "including, but not limited to," the ones the drafter wanted to name. Chestek wrote in a personal
> capacity, while chairing the committee. McCoy Smith, who chairs it now, wrote in 2025 of a grant
> *"intended to cover things other than copyright"* that it [*"probably shouldn't use only the verbs that come from 17 USC (US copyright law), as it could otherwise be construed as just a copyright license"*](rounds/2025-09-license-review-mgb-smith-inconsistent-terminology-observed.txt#L71-L74).
>
> **ACD-1.4 has the order the first message asks for.** Section 4.1 is the grant: *"to exercise all Covered Rights in the Work for any purpose whatsoever"*.
> Section 4.2 says what that *"includes, without limitation"*. A verb missing from Section 4.2 is not
> missing from the licence. Section 15.5 says the same of the word "including".
>
> **It also goes beyond the verbs of the United States statute.** The scope is set by Section 1.5, which
> names rights in performances, broadcast and recording rights, sui generis database rights and rights
> against unfair extraction beside copyright. Section 4.2 has *"communicate to the public"* and *"reverse engineer"*,
> and Section 7.2 has the database verbs: *"extract and re-utilise the whole or any substantial part of the contents of the Work"*.
> Patents have a grant of their own in Section 8.
>
> **An approved licence took the same path.** The first Open Logistics text only listed acts. After the
> message above, the submitter put a general grant first and wrote [*"This right of use includes but is not limited to the right"*](rounds/2022-04-license-review-open-logistics-license-observed-13of15.txt#L297)
> before the list. The Board [approved version 1.3](rounds/2026-12-23-osi-board-minutes-2023-03-17-snapshot.txt#L32) with those words in 2023. The record
> does not say that this change was the reason.
>
> **What this does not answer.** If the list adds nothing to Section 4.1, a reviewer can ask us to delete
> it, and it is a long one. We keep it so that a reader who looks for "sell" or "modify" (OSD 1 and 3)
> finds the word. The list is also uneven: it does not say "broadcast" or name the recording of a
> performance, although Section 1.5 names both kinds of right, and the database verbs stand in Section 7.
> Section 4.1 covers those acts, but a reader who takes the scope from the verbs would not see it there.
> One clause also pulls the other way on performances. Section 11.4 says of another person's performance that
> *"any permission those laws require is not the Dedicator's to give and this Dedication does not purport to give it"*.
> Take a producer who holds the performers' rights by assignment and dedicates the recording. We read the licence as covering those rights:
> Section 1.5 names them, Section 11.4 opens by saying that the Dedication *"reaches Covered Rights"*, and *"those laws"* are the ones the sentence before lists, which are data protection, privacy,
> publicity, personality, and rights *"held by a person other than the Dedicator"*. A reader could take
> the sentence to cover the performers' rights as well, and nothing in Section 11 says expressly that it takes nothing from Section 4.
> ACD-1.4 is frozen, so this stays. No lawyer has read this answer.

**1.7 草案では**: 許諾は 2.2 の 1 つの条にまとまり、*"exercise all Covered Rights for any purpose"* の後に *"It includes the right to use, study, reverse engineer, reproduce, extract, re-utilise, adapt, …"* と続く。1.4 に無かった *broadcast* が入り、データベース権の動詞も同じ列に在る。上の「列が不揃い」のうち 2 つはこれで消え、実演の固定に当たる動詞は無いままである。

**なぜこう答えるか**: 2 通とも原文は `rounds/` に在ったが、この文はどこにも引いていなかった。2 つは逆向きに見えて、答えは同じ 1 つの構造である —— 全部を与える文が先に在り、列は例である。§15.5 の答え（下）は「列が何かを落としていないか」に答えるもので、「なぜ列が在るのか」「動詞が著作権だけに見えないか」には答えていなかった。

**逆側**: (1) Chestek 氏の問いは「なぜ細かいのか」で、長さへの不満（B3）と同じ向きである。「先に全部を与えている」は、隙が無いことの答えであって、列が要ることの答えではない。(2) Smith 氏の文は著作権の外まで及ぼそうとする別のライセンスへの忠告で、ACD の動詞を見て述べたものではない。(3) Open Logistics の版 1.3 は特別な目的の区分で承認された。直しが承認の理由だったとは、議事録に書いていない。

#### §15.5 —— 列挙は隙を作っていないか —— ACD-1.4 の列を全部当てた（Chestek 氏 2026-12-15・2026-12-26 追加・issue 21606）

> **English (ACD-1.4):**
>
> On 2026-12-15 Pamela Chestek asked another submitter: [*"What is the purpose of distinguishing source code and object code?"*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-observed.txt#L298)
> They pointed out that a licence which defines two forms, and then grants some rights form by form, may
> leave out whatever is neither, and ended: [*"Sometimes specificity causes more problems than it solves."*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-observed.txt#L314)
> ACD-1.4 is longer and more specific than that text, so the question reaches it.
>
> **On source and object code: the text draws no line between them.** It defines neither term, and no
> permission turns on which one a copy is. Section 1.3 covers material *"in any medium and in any form"*.
> Section 4.2 names two forms and then *"any other form"*, and that phrase follows the whole list of
> acts, so no act is granted for one form and not for another. An intermediate or obfuscated form is
> covered. The words are examples, and could be left out with the same result.
>
> **On lists in general.** Most lists in ACD-1.4 cannot leave a gap: they follow "including" or "in
> particular", which Section 15.5 says introduce examples, or they end in general words (*"any other collateral means"*
> in Section 5.2(b), *"or other measure"* in Section 1.10). We went through the
> operative Sections on 2026-12-26 for lists that are closed and where an omission costs a recipient
> something. We found five:
>
> | Section | What the list names | What it leaves out | In the 1.7 draft |
> | :-- | :-- | :-- | :-- |
> | §1.9 | *"any work of authorship"* | A submission that is not one, for example if no human wrote it | *"any material"* (1.11) |
> | §2.5 | A promise not to call the Dedication revocable *"for want of consideration or formality"* | Any other ground for revoking it. Section 2.2 makes the Dedication irrevocably and Section 4.1 grants an irrevocable licence, but there is no separate promise for other grounds | The same two grounds (5.3) |
> | §2.8 | Successors, assigns, heirs, personal representatives, and a person to whom a right *"is transferred"* | A later exclusive licensee, if the law does not treat that licence as a transfer | Names exclusive licensees who can enforce, and holders of a security interest who become entitled to (7.2(b)) |
> | §5.3 and §14.2 | The covenants a downstream recipient may rely on, and those whose breach is outside the limit of liability | The undertaking in Section 2.6 to identify material that is not covered, which Section 2.6 itself makes subject to Section 14 | Reliance covers *"every covenant and undertaking"* (7.4); the limit no longer stops an order to perform one (8.2) |
> | §8.4 | *"any model, parameter set, weight, embedding, output, or other data"* | A result that is not data, such as a physical product; whether generated code counts is open | The same words (1.8) |
>
> None of the five narrows the copyright licence that a Dedicator gives. Section 4.1 covers *"all Covered Rights in the Work for any purpose whatsoever"*
> without relying on a list. Section 1.9 decides who becomes a Dedicator by submitting something;
> the next three concern promises and who is bound by them; the last concerns patents in models and
> outputs.
>
> **What this does not answer.** ACD-1.4 cannot be corrected, so its closed lists stay. Section 15.1 prefers
> the reading that grants more only among readings the words allow, so it does not add a person or a
> thing to a closed list. A court may also read general words at the end of a list as limited to
> things of the same kind as those before them. And length is a separate complaint, which this does not
> meet. No lawyer has read this answer.

**なぜこう答えるか**: 氏の文は、読んだ節（`ACD-1.0.review-readings-9.md` §1.543）では「短くする側の材料」として、提出の参考資料（`ACD-1.0.submission-reference.md`）では「ACD の方が長く細かい」という 1 行としてだけ残っていて、「では ACD の列は何かを落としているのか」に答えた所が無かった。委員が実際に挙げたのは長さへの不満ではなく、**定義した 2 つの形のどちらでもない物が許諾から落ちる**という具体的な型である。だから型を本文に当て、落ちる所を自分から挙げる。形の語を名指すこと自体が OSD 2 に反するか（McCoy Smith 氏）は別の問いで、`ACD-1.0.review-responses.md` の OSD 2 の答えと `ACD-1.0.against-2.md` #355 が扱う。

**逆側**: (1) 閉じた列を 5 つ自分から挙げることになる。うち 3 つ（1.9・2.8・5.3 と 14.2）は 1.7 草案で動いているので、「なぜ直した版でなく 1.4 を出すのか」を呼ぶ。(2) 数えたのは我々で、語を順に読んだだけである。6 つ目が無いとは言えない。(3) 形の語は「例なので外しても同じ」なら、氏は「では外せばよい」と返せる。1.4 は凍結で外せず、1.7 草案 2.2 も *source and object code* を例として残す。残す理由の 1 つは、逆の読みをした委員がいることである（McCoy Smith 氏は 2020-10-16 に、ソースに触れない提出を [*"would seem to violate OSD 2"*](rounds/2020-10-license-review-anti-ip-smith-source-code-osd-2-observed.txt#L18-L19) と書いた）。(4) 1.7 草案 1.8 は、object code を「作品の写しであって Result ではない」と言うために使う。そこでは形の語が働いているので、「区別しない」という上の答えは 1.4 についてだけ言える。

#### §2.6 / §1.9 —— ACD は、寄与の同意書（CLA）や署名（DCO）が無いと働かないのか。DCO を使うプロジェクトで採れるか（2026-12-29 追加・issue 22105）

**問いの出所**: ACD に向けて問われた記録は無い。Richard Fontana 氏が 2016-01-14 に BSD+Patent の審査で、*contributor* の語が「このライセンスには CLA が要る」と論じる足場になると書いた（`ACD-1.0.review-readings-11.md` §1.574）。ACD-1.4 の §2.6 と §8 も寄与した人を扱うので、同じ問いが向く。DCO は、いちばん広く使われている寄与の手続きの 1 つなのに、審査者向けの答えのどこにも無かった。

> **English (ACD-1.4; reference material, the owner answers in their own words):**
>
> **No, it does not need either one. A project may still use the DCO, and it adds something that ACD-1.4 lacks.**
>
> **Why the question matters.** In the review of the licence that became BSD-2-Clause-Patent, Richard Fontana gave a personal
> view: if [*"a license actually requires the use of a CLA to be operative, it is inconsistent with the Open Source Definition"*](rounds/2016-01-license-review-bsd-plus-patent-approval-observed-1of10.txt#L569).
> Their worry was the word "contributor" in a permission taken from Apache-2.0. OSI approved that licence in 2017.
>
> **What ACD-1.4 says.** A Contribution *"is submitted under this Dedication, and the person making it becomes a Dedicator"*, unless
> they state otherwise when they submit it. The same Section adds that the Dedication *"requires no separate instrument,
> assignment, or agreement"* (Section 2.6). So a contributor's permission comes from submitting the patch, not from a form. If a contributor
> states otherwise, that material stays outside and the rest of the Work is unaffected.
>
> **What the DCO does.** The [Developer Certificate of Origin 1.1](https://www.eclipse.org/legal/DCO.html) is a statement that a contributor makes to a project. The usual sign is a
> *Signed-off-by* line. It says where the patch came from and that the contributor has the right to submit it. It grants nothing itself. The
> permission comes from the licence that the file names.
>
> | Point | With ACD-1.4 |
> |---|---|
> | Does a sign-off "state otherwise" under Section 2.6? | No. It says the opposite: that the patch is submitted under the licence named in the file |
> | The DCO speaks of the *open source license* in the file. ACD is not OSI-approved | The DCO does not define the phrase and does not mention OSI. A careful contributor may still decline to certify until ACD is approved, and we have no answer to that except approval |
> | What does it add? | ACD-1.4 gives no assurance that a contributor holds any right (Sections 2.7 and 13.2). A sign-off is that contributor's own statement, made to the project. It is also some evidence that they knew which licence applies, which Section 2.6 alone does not give |
> | Do the two contradict each other, one asserting a right and the other warranting none? | No. They speak to different people. The project has a statement from its contributor; the recipient has no warranty from the Dedicator. Apache-2.0 projects that use the DCO are in the same position |
> | A machine wrote the patch | **They can come apart.** The DCO's first ground is that the contribution was created *in whole or in part by me*, and [the Linux kernel's rules](https://docs.kernel.org/process/coding-assistants.html) let only a human certify. ACD-1.4 is meant for machine-made work, although its word *"any work of authorship"* leaves a patch with no human author open ([errata E114](ACD-1.0.errata-2.md)). A project that asks for both may refuse a patch that ACD alone would take |
> | A patch copied from another project under another licence | The DCO allows it if the file says so. Under ACD-1.4 a narrower notice that the Dedicator places in the file keeps it under other terms (Section 16.2), and the first author's rights are untouched in any case (Section 2.7) |
> | The project keeps the sign-off, with a name and an e-mail address, for good | That is the project's record. It is not a term of the Work, and a recipient may drop it (Section 10.2) |
>
> **May a Dedicator insist on a sign-off or a CLA?** Yes. Section 2.6 calls it *"a matter of project governance"* and leaves it alone. ACD-1.0 and
> ACD-1.1 forbade making a separate agreement a condition of accepting a patch, and did not say whether a sign-off was one
> ([errata E22](ACD-1.0.errata.md)). ACD-1.4 no longer has that rule. A requirement of this kind falls on people who send
> material in. It may not be turned into a requirement for using the Work: Section 5.2(b) forbids the Dedicator to do that.
>
> **Where this is weak.** A default that acts on submission is thinner evidence than a signature. A contributor who never saw the notice may say that they
> never agreed, and some countries ask for a signed writing for some acts. For a project that worries about this, a sign-off is a
> cheap improvement and we would not argue against it. ACD-1.6 moved part of the way: Section 1.11 counts a submission only where
> the place it is sent to shows a notice first.

**なぜこう答えるか**: 2.6 の「書面は要らない」だけを引くと、Fontana 氏の懸念には答えるが、「では DCO は邪魔か、余分か」に答えない。採用者は既に DCO を回していることが多いので、両立と、食い違う 1 点（機械が書いた patch）を並べる。

**逆側**: (1) 「DCO は 1.4 に無い物を足す」と書くと、本文が足りないと読まれる。承認済みの MPL-2.0 は、寄与者の表明を本文の中に持つ（§2.5）。(2) Fontana 氏の文は個人の見方で、OSI の決まりではない。同じ氏は、Apache-2.0 が CLA を要するという読みを退けている。(3) DCO の本文は Eclipse と GitLab の掲載を、カーネルの決まりは docs.kernel.org の頁を、読む道具を通して 2026-12-29 に見ただけで、写しは `rounds/` に置いていない。(4) 「OSI を名指さないので、承認の前でも署名できる」とは書いていない。決めるのは署名する人である。(5) 法律家は見ていない。

#### §1.1 / §2.2 / §16.2 —— 条件は全部この本文の中に在るのか。外の文書が後から条件を変えることは無いか（2026-12-26 追加・issue 21660）

**問いの出所**: ACD に向けて問われた記録は無い。ほかの提出では 3 回問われている。Carlo Piana 氏が 2018 年に SSPL で、Pamela Chestek 氏（当時の委員長・*"in my personal capacity"*）が 2025 年に ModelGo Zero License 2.0 の書き足せる附属書で、Roland Turner 氏（参加者）が 2026-12-03 に Apertus の利用方針で問題にした（`ACD-1.0.review-readings-9.md` §1.538）。審査の基準 8 も [*"The text must be the complete license"*](rounds/2026-09-14-osi-normative-pages-snapshot.txt#L28) と書く。

> **English (ACD-1.4; reference material, the owner answers in their own words):**
>
> **The terms are all in the text. Which files they cover is not, and a reader should know the
> difference.**
>
> Section 1.1 defines the Dedication as "this document, comprising Sections 1 to 16". It has no annex,
> no option to choose and no space for a licensor's own terms, and it makes no policy or web page part
> of its terms. The reason reviewers ask was given by Pamela Chestek in 2025, of a submission with annexes that a licensor could
> fill in: OSI will not approve licences that are ["not self-contained because of the high likelihood that
> the added content will not comply with the OSD or OSAID"](rounds/2025-02-license-review-modelgo-zero-chestek-undefined-annexes-observed.txt#L40-L41).
>
> **Can a term be added later?** Not under the Dedication. Section 2.2 permits the Dedicator to impose no further
> term on a copy that has been made available. Section 10.3 makes a request outside the text a request
> and no more. In Section 5.2(b) the Dedicator promises not to add obligations through terms of service,
> an acceptable-use policy or a click-through, with stated exceptions for trademarks and names and for a payment agreed for a copy or a service. A
> new version published by the Steward is another text and changes nothing in this one. In December 2026
> Roland Turner wrote on `license-discuss` that where terms incorporated by reference can be altered,
> ["the incorporating licence cannot be considered OSD compliant in the first place"](rounds/2026-12-license-discuss-apertus-aup-turner-incorporation-by-reference-observed.txt#L82-L83).
> ACD-1.4 has no such terms.
>
> **What does depend on something outside the text:**
>
> - **Which material is covered.** A notice beside the files decides that (Section 16.2). So does a
>   contributor's statement that a submission is not under ACD (Section 2.6). In that case the Dedicator who includes it has
>   promised to mark it. If the mark is missing, the text alone will not tell a reader.
> - **Finding the text.** A tag is enough notice even when no copy comes with the files (Section 16.2).
>   The reader then has to look the text up. Section 16.4 is there so that one name leads to one fixed text.
> - **The law.** Phrases such as "to the fullest extent the law permits" reach as far as each country
>   allows, and a reference to a law includes later amendments (Section 15.5). The one law cited by
>   number, Article 4(3) of Directive (EU) 2019/790, is an example inside the definition of a
>   Reservation (Section 1.10). That word is used only to say what the Dedicator does not reserve and
>   that a notice which is only a Reservation puts nothing under other terms, so a change to that
>   Article would add no obligation for a recipient.
>
> **The weak place is the notice.** Someone can write "ACD-1.4, non-commercial use only". Under
> the Dedication that line is not a condition (Section 10.1), but the text does not say in so many
> words whether the material is then under ACD-1.4 at all. ACD-1.4 is fixed and cannot be repaired. The 1.7 draft
> answers it: a notice that adds terms to the Dedication "puts nothing under other terms" (Section 10.2).
>
> Our own FAQ and clause notes are not part of the licence. Carlo Piana's rule in the SSPL review was that a
> licence ["must be approved for its text, not for its context"](rounds/2004-to-2026-license-lists-rule-census-cited-observed-1of6.txt#L350-L350),
> and that is how this one should be read.

**なぜこう答えるか**: 「参照で取り込む別文書は無い」だけなら短いが、審査者は次に「では何が外に在るのか」と問う。条件（本文の中）と、対象・本文の在りか・法（本文の外）を分けて先に言う方が、後から 1 つずつ見つけられるより崩れない。

**逆側**:

- **対象が外で決まることは、弱い所である。** 条件が本文に揃っていても、どのファイルに当たるかが分からなければ、受け手は使えるかを決められない。MIT でも同じだと言えるが、ACD-1.4 は寄与の申告（§2.6）と狭い通知（§16.2）で、外の記録が効く場面を自分で増やしている。§2.6 の約束は §14 に服するので、印が抜けたときに責任を問えるとは限らない。
- **「書き足せない」は本文の読みで、起きないという意味ではない。** 通知に条件を書き足した場合の 2 つの読みは issue 21613 が並べている。ここでは結論を足していない。
- **1.0 の側は同じではない。** この答えは 1.4 の条で書いた。`license-discuss` に出した 1.0 には §2.6 の印の約束も、§16.2 の狭い通知の規則も、いまの形では無い。
- **Chestek 氏と Piana 氏の文は個人の立場で、Turner 氏は決める側ではない。** 委員会の決定ではない。Piana 氏は 2019-01-29 に、つなげた複数の文書でも足りうると書いた（[*"even though made of"*](rounds/2004-to-2026-license-lists-rule-census-cited-observed-1of6.txt#L421-L421) *multiple documents linked together*）ので、氏の物差しは「1 つの file」ではない。
- **法に合わせて伸び縮みする条は、§6 と免責だけではない。** §2.8・§3.1・§5.2・§5.3・§12 も「法の許す限り」と書く。どこまで届くかは本文だけでは決まらない（[`jurisdictions.md`](ACD-1.0.jurisdictions.md)）。
