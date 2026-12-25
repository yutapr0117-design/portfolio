# ACD-1.7 の試案の全文 —— 草案でも候補でもない（議題 157・採る組は議題 141 で決まった）

**この file は `LICENSES/ACD-1.7-DRAFT.txt` ではなく、その代わりにもならない。ライセンスの本文でもない。何にも適用しない。**

- **何か**: 1.6（確定した本文は `LICENSES/ACD-1.6.txt`・2026-12-25 に凍結）に、議題 141 の動議の 79 組（発議 G1〜G4 から、採決の前に発議 9〜11 で外し、発議 5・6 の 2 組を足した）を全部当てたら、本文がどうなるかを 1 か所で読むための写しである。**5 人は 2026-12-25 に、この 79 組を採ると決めた（議題 141・5 / 0 / 0）。**ただし 1.7 草案にはまだ入っていない。1.7 草案は 1.6 の byte の写しとして開き、採用の PR で同じ組を当てる。採用の時に直しが入れば、この全文と 1.7 草案の字は違う —— その時は草案が正しい。
- **1.7 草案との関係**: 1.7 草案は、1.6 を確定・凍結した後に、1.6 の byte の写しとして開く（議題 136）。それまで 1.7 草案は存在しない。この file は、その作業場が開いたら凍らせる（議題 157 の条件）。
- **作り方（手で書いていない）**: 道具 `27-adopt-17.py`（本文 27cebe の作業の道具・repo の外）を、1.6 草案に、4 つの組の一覧で順に当てた出力である。下の fence の中は、その出力の区切り線より下を、そのまま置いた。同じ入力から、同じ字を作り直せる。
- **数（道具と日付つき）**:
  - 元: main `ba4de9d4c` の `LICENSES/ACD-1.6-DRAFT.txt`。区切り線より下の sha256（空白を畳む・`moved_clauses.body_sha`）は `aa5a039b7827ed33bf55a552fc6ef327e3a3f2a928a00b8871eea14619f4e8a6` で、`ACD-1.6-GATE.md` の GATE-PIN の body-sha256 と同じ。
  - 当てた組: 79（G1 16・G2 12・G3 24・G4 25・発議 5 と 6 で 2。一覧の 1 項が 2 組以上を持つことがあるので、一覧の項は 73）。道具の出力: 16 組を当てた: 5395 -> 5363 (-32) / 12 組を当てた: 5363 -> 5341 (-22) / 24 組を当てた: 5341 -> 5302 (-39) / 25 組を当てた: 5302 -> 5250 (-52) / 2 組を当てた: 5250 -> 5251 (+1)。
  - 語数: 5,251（1.6 草案は 5,395。`prepare_version_freeze.size` と同じ空白区切り・2026-12-25）。条は 55（1.6 草案と同じ番号の並び）。
  - この全文の sha256（下の fence の中の字に、区切り線より下と同じ数えを当てた値。fence の中に区切り線は無い）: `24e7256c4b28fba7bf63e2e2d654f5a4e2ce4275076687b3f37747e170981e32`。
- **組のほかに変えた字は、版の名だけ**: 識別子（ACD-1.6 → ACD-1.7）、題の *Version 1.6* → *Version 1.7*、10.1 の通知の例の *Autonomous Commons Dedication 1.6* → *1.7*。確定の道具が 1.7 草案を開く時と同じ置き換えである。〔2026-12-24 訂正: 最初に置いた形は識別子だけを替えていて、題と通知の例の長い名が 1.6 のまま残っていた。作り直して、sha256 も書き直した。〕
- **採決の前に動議を直した 7 件が入っている**: (1) 1.7 の冊 §293（T459）の組 2 の前半を 1.6 の形へ戻した（射程照合 S195）。(2) Codex 134 を、並べ替えた直しの形（§418・T583）に替えた（議題 151 の条件 (d)）。(3) 射程照合 S200 の 5.1 の形は採っていない（Issue 13191）。(4) 2026-12-24 に発議 5・6 を足した。発議 5 は 2.1 の *another holder*・*every other holder of that right* を *co-owner* にする（Issue 11750・台帳 LH-140）。main の `LICENSES/ACD-1.6.known-limits.md` の項 22 が「次の版で取り上げる」と書いた直しで、動議に入っていなかった。語数は ±0 だが、効果は同じではない: *another holder* が共有者でない者を指しえた読みを 1 つ減らす（反例の担当の読み）。発議 6 は 10.6 の *from its holder* を *from the role's holder* にする（+1・errata E27 の型が 1.5 で戻った所）。2 つとも、反例は 1 人の読みで、読み手は回していない。(5) 2026-12-24 に発議 9 で、Codex（作成: OpenAI Codex）の短縮の案 189 を G4 から外した（合議 5 / 0 / 0）。189 は 10.2 の *as the Dedicator's signature* を *as their signature* にする組（−1 語）で、反例は「効果は同じ」だった。外した理由: この本文が Dedicator を *their* で受けるのは、その 1 か所だけになる（*the Dedicator's* は 18 回・ほかは *it / its*）。署名が誰のものかを決める文で、先行詞を探させない。出どころは Codex の検査の記録 RD17-094（作成: OpenAI Codex）。10.2 のその文は、1.6 草案の字のまま。 (6) 2026-12-25 に発議 10 で、4 か所を直した（合議・+8 語）。(a) 10.1 の通知の例は、1.6 の *No conditions are imposed on the work.* のまま（*The work carries no conditions.* は作品の状態の言明に読め、他人の素材を含む作品では偽になりうる）。(b) 2.2 は、1.6 の *The purpose of this Dedication is to permit* のまま（9.2 の *preserving its purpose* とのつながり）。(c) 2.3 の末は *at that Contribution's submission*（*its* の指す先が作品と寄与で割れていた）。(d) 7.1 は、1.6 の字のまま（*the Dedicator's further terms* は、*by the Dedicator* の掛かり方の 1 つの読みと比べて狭い）。逆側: (b) は、反例の担当が「同じ効果」と読んだ組を外している。(d) は、出す版 1.4 の §2.2 が初めから Dedicator の条件だけを言うので、1.4 と比べれば狭まりではない。 (7) 2026-12-25 に発議 10 の (e) と発議 11 で、「1.6 より狭くなる読みが在るか」だけを独立の読み手 2 体（opus と sonnet・模型）に読ませ、読みを書けた所を 1.6 の字へ戻した（25 か所・「強い」と印したものは 2 体とも 0）。丸ごと戻った 10 組は外し、残りは後の字を直した。戻さなかった所が 2 つ在る: 2.1 の *co-owner*（発議 5）と 10.2 の *the time it is submitted*（発議 3）。どちらも短縮ではなく、`LICENSES/ACD-1.6.known-limits.md` の項 22 と 21 が「次の版で直す」と書いた直しで、狭くなる場面が在ることを承知で入れる。逆側: 語が戻り、短さでは負ける。読み手は 2 体で、法律家ではない。この問いの読みは 1 回で止める。
- **逆側**: 起草は AI で、法律家は読んでいない。効果が 1.6 草案と同じかは、組ごとに反例の担当が読んだ範囲でしか確かめていない。この全文を 1 本として読んだ門の読みは無い。門の読み手（1.6 を読む席）には、この file を渡さない。
- **どこから指すか**: 外向きの入口（`LICENSES/REVIEWERS.md`・`SUBMISSION-MATERIALS*.md` ほか）からは指さない。指すのは、この dir の `README.md` と、集大成の索引だけである。

```text
                      Autonomous Commons Dedication
                              Version 1.7

Short identifier: ACD-1.7

1. DEFINITIONS

  1.1  "Dedication" means this document's Sections 1 to 10.

  1.2  "Work" means the material the Dedicator applied this Dedication to, in
       any form and medium, including each separable part but excluding this
       Dedication's text.

  1.3  "Dedicator" means each person who applies this Dedication to the Work. A
       person applies this Dedication when it is applied by that person or with
       that person's authority. For each Dedicator, the Work is the material to
       which that Dedicator has applied this Dedication. This Dedication
       operates severally. Failure of one Dedicator's act does not affect
       another's. Neither succession to the Dedicator nor inclusion in Section
       7.2 makes anyone a Dedicator. Section 7.2 states how they are bound.

  1.4  "You" means every person or automated system, whether or not exercising a
       permission given here. Each permission an automated system exercises
       extends equally to its operator and anyone it acts for.

  1.5  "Moral Rights" means the rights of authors or performers to be
       identified, to object to derogatory treatment and to control first
       publication, and all other rights of a personal character conferred on
       them by law now or later. Moral Rights include rights the law declares
       inalienable.

  1.6  "Covered Rights" means every right in the Work the Dedicator holds or may
       later hold anywhere, whether or not presently known or subsisting. These
       include copyright, rights in performances, recordings and broadcasts, sui
       generis database rights, rights against unfair extraction, and any
       similar right. Covered Rights exclude patent rights, Moral Rights, rights
       in trademarks and names, and data protection, privacy, publicity and
       personality rights. A right that is a Covered Right when the Dedicator
       applies this Dedication or at any later time remains one after the
       Dedicator ceases to hold it.

  1.7  "Patent Claims" means claims of patents that the Dedicator owns, solely
       or jointly, or controls, when applying this Dedication or at any later
       time. The Dedicator controls a claim or right if, and only if, at the
       time in question, the Dedicator has the right, without breaching an
       obligation to, or incurring a payment to, another person, to license it
       as Sections 2.3 and 2.4 state if it is a claim of a patent, and otherwise
       to make as to it the covenant in Section 2.5. A claim the Dedicator owns,
       solely or jointly, when applying this Dedication or at any later time
       remains a Patent Claim after the Dedicator ceases to own it, and a claim
       of a patent later granted on an application the Dedicator owned or
       controlled at such a time is a Patent Claim.

  1.8  "Result" means any model, parameter set, weight, embedding, output, or
       other data, in each case resulting, directly or indirectly, from
       automated processing of the Work. A copy of the Work in any form,
       including object code compiled from it and a copy contained in a Result,
       is not itself a Result.

  1.9  "Computational Use" means any automated processing of the Work, including
       reproduction, indexing, retrieval, analysis, text and data mining, and
       use as input to train, fine-tune, evaluate, align, distil, or otherwise
       develop a machine learning model, and the making, distribution, and use
       of a Result.

  1.10 "Reservation" means any measure (including acts, notices, metadata,
       protocol elements, signals and contractual terms) whereby a rightsholder
       purports to withhold, or opt out of, permission for text and data mining
       or for the development of a machine learning model. Reservations include
       those under Article 4(3) of Directive (EU) 2019/790 or laws of similar
       effect.

  1.11 "Contribution" means any material intentionally submitted, by or on
       behalf of a person, for inclusion in the Work of a Dedicator or in
       material offered with a notice of this Dedication, to a Dedicator,
       repository, or forum offering that Work or material to the public or to
       those invited to contribute, with a notice, shown, where the material is
       submitted, to the person submitting it before it is submitted, that
       states that material submitted for inclusion is dedicated under this
       Dedication and that this includes its patent licence. Material is
       excluded if it is marked, when it is sent, in the material or in a record
       published with it, as being for discussion only, or is submitted to a
       repository or forum that puts such submissions under other terms instead.
       A Section 5.4(d) term alone does not do so. Material that a person marks,
       when it is submitted, in the material or in a record published with it,
       as not being a Contribution is excluded as to that person, and as to any
       person with whose authority that person marks it.

  1.12 The singular includes the plural and the reverse; "person" includes an
       entity, and so do "anyone", "everyone", "someone", and "whoever";
       "patent" includes a utility model and a registered design, and the design
       that a registered design protects is its claim; "include", "including",
       and "in particular" are non-exhaustive. Laws include their amended and
       replacement versions. In this Dedication, use of the Work or of a Result
       includes every act that Section 2.2 or 2.3 names. A time stated by
       reference to applying this Dedication is, as to any material, the time
       the Dedicator applied it to that material.

  1.13 "Covered Material" means the Work, anything derived from it, or any
       Result.

2. DEDICATION, LICENCE, AND COVENANT

  2.1  Dedication. Subject to the exception that follows, the Dedicator
       irrevocably surrenders all Covered Rights, for their full terms including
       any extension, restoration or revival, and places the Work in the public
       domain wherever such an act is given effect. A co-owner's share is
       excepted if surrender would pass it to another co-owner, but only until
       every other co-owner of that right has applied this Dedication to its
       share or is bound by it under Section 7.2. Surrender transfers no rights.
       The Dedicator likewise waives any Covered Right the law permits to be
       waived but not surrendered. The surrender and the waiver include any
       right, whether it arose before or after this Dedication was applied,
       under the Covered Rights to compensation, remuneration, levy, or royalty.
       Neither reaches a right the Dedicator has under a licence.

  2.2  Licence. The Dedicator grants You a licence to exercise all Covered
       Rights for any purpose, in any form (including source and object code),
       by any present or future means. The licence includes any Computational
       Use of the Work. It includes the right to use, study, reverse engineer,
       reproduce, extract, re-utilise, adapt, modify, translate, arrange,
       prepare derivative and collective works of, perform, display, broadcast,
       communicate to the public, publish, distribute, lend, rent, sell, and
       sublicense the Work and any adaptation of it. The purpose of this
       Dedication is to permit every use, known or unknown, as fully as if no
       Covered Right subsisted. As to a Covered Right the Dedicator has under a
       licence, the licence in Section 2.2 reaches only what, when Section 2.2
       first reaches that right or at any later time, the Dedicator may grant
       without breaching an obligation to, or incurring a payment to, another
       person.

  2.3  Patent licence. The Dedicator grants You a licence under the Patent
       Claims to make any Computational Use of the Work, and to make, have made,
       use, offer, sell, lend, lease, import, export, keep, possess, and
       otherwise practise or transfer Covered Material. The licence reaches only
       a Patent Claim that the Dedicator controls when this Dedication is
       applied or at any later time, and that such an act would infringe, on any
       theory:

       (a)  as to the Work or anything derived from it, where the infringement
            is caused by subject matter in the Work, alone or combined with
            material with which it is designed, documented, or reasonably
            expected to be used; or

       (b)  as to Computational Use or a Result, where the infringing feature is
            one that the Work teaches or embodies, that is extracted from its
            content, or that is learned from its content by processing it alone
            or with other material, however much or little of the Work was used.
            A feature is not learned or extracted from the Work merely because
            the Work was processed, or was the starting point for what was made.

       Where the Dedicator applies this Dedication to the Work only as Section
       10.4 states, the only material in paragraph (a) with which subject matter
       in each of the Dedicator's Contributions is combined is the material that
       Contribution was submitted for inclusion in, taken as it stood at that
       Contribution's first inclusion in it or, if never included in it, at that
       Contribution's submission.

  2.4  Terms of the licences. The licences in Sections 2.2 and 2.3 are
       worldwide, royalty-free, non-exclusive, sublicensable, and transferable.
       They are irrevocable for the full term of each Covered Right and Patent
       Claim they reach, including any extension, restoration or revival of that
       right or claim. None of these licences lapses because it is not
       exercised. Each person holds these licences directly from the Dedicator,
       whoever supplied Covered Material, from when the Dedicator applies this
       Dedication, even without that person's prior receipt or action.

  2.5  Covenant. The Dedicator covenants not to assert or exercise against You,
       and not to authorise or assist any other person to assert or exercise
       against You:

       (a)  any Covered Right for any use of the Work or any Result. Paragraph
            (a) does not require the Dedicator to withdraw a right from, or to
            act against, a collective management organisation to which the
            Dedicator assigned or entrusted it before applying this Dedication,
            while that assignment or entrustment continues on the terms then
            agreed or as later changed without the Dedicator's agreement. The
            Dedicator nevertheless waives, so far as it can, any right to
            collect royalties directly from You for the use of the Work. The
            Dedicator will identify, in a form that accompanies the Work, the
            organisation, the material, and the rights it so assigned or
            entrusted, when it applies this Dedication to, or includes in the
            Work, that material, so that a person or an automated system can
            determine them;

       (b)  any Patent Claim that an act Section 2.3 describes would infringe as
            paragraph (a) or (b) of Section 2.3 states, whether or not the
            Dedicator controls it, and any claim of a patent that the Dedicator
            is entitled to enforce and that such an act would infringe as
            Section 2.3 states, in respect of any such act, or against anyone
            who obtains, directly or indirectly, anything made by an act that
            Section 2.3 describes, in respect of that thing. Paragraph (b) does
            not prevent the Dedicator from assisting the owner of a claim of a
            patent that the Dedicator is entitled to enforce but does not own,
            to assert or exercise it, as required by a contract the Dedicator
            made before applying this Dedication, as that contract stood when
            the Dedicator applied this Dedication;

       (c)  any Moral Rights in the Work; or

       (d)  any other claim, known or unknown, treating a use of the Work or of
            any Result, which this Dedication permits or purports to permit, as
            wrongful, or as without legal basis, by reason of its being such a
            use or of what the Work contains, including claims under a right of
            privacy, publicity, or personality. Paragraph (d) reaches only a
            claim that the Dedicator holds or controls, or that another person
            holds through the Dedicator.

  2.6  Moral Rights. The Dedicator waives all the Dedicator's Moral Rights in
       the Work. The Dedicator consents, at any time, even after the Dedicator's
       death, to every act or omission, by You or by anyone who receives Covered
       Material from anyone, that would otherwise infringe them, whether
       foreseen or not. Examples include omitting authors' names, modifying,
       translating, training models and combining with other material. This
       waiver, this consent and Section 2.5(c)'s covenant exclude the
       Dedicator's other material, except as to any part of it as contained in
       the Work.

  2.7  Independence. Each surrender, grant, permission, waiver, consent,
       authorisation, withdrawal, disclaimer, limitation, and covenant in this
       Dedication is given in its own right, cumulatively, for every
       jurisdiction, and to the fullest extent the law permits, whether or not
       another is effective. You need not determine which of them is effective
       anywhere. None depends on the answer.

3. MACHINE LEARNING RESERVATIONS AND MACHINE-GENERATED MATERIAL

  3.1  The Dedicator makes no Reservation in respect of the Work, and covenants
       to make none that identifies the Work. No notice, metadata, protocol
       element, header, robots directive, or other signal associated with the
       Work, whoever placed it, is to be read as a Reservation of the Covered
       Rights or Patent Claims. The Dedicator withdraws any Reservation in
       respect of the Work that the Dedicator has the power to withdraw,
       whenever made, and disclaims reliance on every Reservation in respect of
       the Work.

  3.2  The Dedicator makes no representation that any right subsists in any part
       of the Work generated by an automated system, regardless of human
       direction, review or editing, and asserts none in it. You need not
       determine which parts of the Work are so generated. No permission here
       depends on the answer. This Dedication covers every right within its
       scope that subsists or is later held to subsist.

4. NO CONDITIONS

  4.1  This Dedication imposes no condition, obligation, or restriction upon You
       in respect of Covered Material, other than in Your capacity as a
       Dedicator, so far as Section 7.2 binds You, or as Section 8 states. No
       permission given here terminates or narrows, under this Dedication, for
       any reason, including litigation by You against anyone.

  4.2  In particular, You need not know of or accept this Dedication, give
       attribution, reproduce notices, state changes, disclose source, license
       anything on any terms, or inform anyone of anything. So far as the law
       requires acceptance for any licence, consent, waiver or covenant here to
       arise or bind, this Dedication is an irrevocable offer to everyone. The
       Dedicator waives notice of acceptance. An act this Dedication permits may
       accept the offer. The offer also binds and is made on behalf of everyone
       Section 7.2 names. It survives any transfer or the Dedicator's death or
       dissolution, and can be accepted for the full term of each right it
       concerns, including a right on which rests a claim it concerns. A
       response that proposes different terms does not end the offer. This
       Dedication limits no permission by field of endeavour, jurisdiction,
       purpose, scale, or any person's, group's or technology's identity.

  4.3  You may distribute the Work, and any adaptation or collection containing
       it, on any terms You choose, including terms incompatible with this
       Dedication. Those terms govern what You give and do not narrow what the
       Dedicator gives. Section 4.3 permits no person to impose what Section 5
       forbids that person to impose.

  4.4  Under this Dedication, the Dedicator's requests, preferences and
       expectations about Covered Material, however phrased, including for
       attribution or citation, constitute no condition, create no obligation
       and limit no permission.

5. FURTHER COVENANTS

  5.1  The Dedicator covenants not to impose, by contract, terms of service,
       acceptable-use policy, access condition, registration requirement or any
       other collateral means, in respect of the Work, anything derived from it,
       or any Result by reason of its being a Result, a condition, obligation,
       or restriction that this Dedication does not itself impose.

  5.2  The Dedicator covenants not to assert rights concerning any technological
       measure restricting access to or use of a copy of the Work made
       available, or invoke against You any law concerning circumvention of such
       a measure. The Dedicator authorises the circumvention of any such
       measure, and the removal or alteration of any information that identifies
       the Work, its author, a holder of a right in it, or terms of its use,
       including any number or code representing that information (except an
       alteration making a false representation described in Section 6.3), in
       each case applied or attached, at any time, by or on behalf of the
       Dedicator to a copy of the Work that has been made available, for the
       purpose of any use this Dedication permits or purports to permit. The
       Dedicator waives any power under such a law or a law concerning such
       information to forbid either.

  5.3  The Dedicator covenants not to assert that, for want of consideration or
       formality, this Dedication is revocable or ineffective. To the fullest
       extent the law permits, the Dedicator is estopped from doing so.

  5.4  Sections 2.5(d) and 5.1 do not reach:

       (a)  a claim for patent infringement outside what Sections 2.3 and 2.5(b)
            reach, or anything done under rights in a trademark or a name used
            as an indication of origin (other than a right of privacy,
            publicity, or personality), other than a claim that rests only on
            retaining a notice that came with the Work, on omitting attribution,
            or on nominative reference that Section 6.2 describes, or an
            obligation not to do any of those things;

       (b)  a claim for a false statement or representation described in Section
            6.3, or an obligation not to make such a false representation;

       (c)  a payment You agreed to make for a copy that the Dedicator provides
            or for a service of the Dedicator, in either case not for permission
            to use the Work; or

       (d)  a term, asked of the person submitting a Contribution, about that
            Contribution, other than one restricting, or imposing an obligation
            in respect of, use of the Work or of any Result.

  5.5  Sections 2.5(d), 5.1, and 5.2 do not reach:

       (a)  the Dedicator's rights in material, other than the Work, that the
            Dedicator makes or makes available, including a Result; or

       (b)  terms or measures the Dedicator applies to that material or to a
            service through which the Dedicator runs the Work for others, other
            than as to a copy of the Work that the service provides, except a
            term limiting only the rate of obtaining it.

  5.6  Section 5.5 applies even to Computational Use of that material or
       service. A copy of any part of the Work in that material remains the
       Work, and nothing in Section 5.5 lets the terms or measures it names
       restrict what may be done with that copy. Section 2 grants, surrenders,
       or covenants nothing as to a right in such material other than a right in
       the Work, a Covered Right, a Patent Claim, or a claim that Section 2.5(d)
       reaches. The Dedicator covenants not to assert rights in that material
       against extracting or re-utilising what is the Work. The Dedicator waives
       any power under a law on circumvention to forbid the circumvention of a
       measure it applies to that material, to the extent the circumvention is
       done in order to exercise, as to what is the Work, a permission this
       Dedication gives.

6. LIMITS

  6.1  This Dedication gives no patent licence by implication beyond what its
       words give, and leaves exhaustion of rights, statutory exceptions and
       statutory limitations on rights intact. It nevertheless excludes no
       licence that the law implies from the Dedicator's own supply of the Work
       or anything else. Except as Sections 2.3, 2.5(d), and 7.2 state, this
       Dedication affects no right held by anyone other than the Dedicator. It
       makes no representation that the Work is free of such rights.

  6.2  This Dedication grants no right in a trademark, trade name, logo, or
       personal name. Section 6.2 does not restrict nominative reference,
       including stating truthfully what the Work is, where it came from, and
       who made it.

  6.3  Sections 2.5(c), 2.5(d), and 2.6 do not reach a false representation that
       the Dedicator authored, endorsed, approved, sponsored or is associated
       with a work. Omitting attribution alone, or retaining a notice that
       accompanied or was contained in the Work, is no false statement or
       representation here.

  6.4  This Dedication grants no permission under data protection law or under a
       right of privacy, publicity, or personality. For another person's
       personal data, likeness, voice, or performance in the Work, the Dedicator
       cannot grant any permission required by that law merely by being the
       Dedicator. Section 2.5(d) is a promise not to assert; it grants no such
       permission.

  6.5  Section 6 imposes no condition upon You, and, except as Section 6.3
       states, takes away nothing that another Section gives by its words.

7. DURATION AND PERSONS BOUND

  7.1  The Dedicator irrevocably makes this Dedication and intends others to
       rely on it. Under its terms, no further term or restriction, silence,
       delay or non-enforcement by the Dedicator narrows what it gives for any
       copy of the Work made available.

  7.2  This Dedication binds, to the fullest extent the law permits:

       (a)  the Dedicator's successors, assigns, heirs, and personal
            representatives, as to what they acquire from the Dedicator after
            this Dedication is applied;

       (b)  any person to whom a right, claim, or application that Section 7.5
            describes is, after this Dedication is applied, transferred, or
            exclusively licensed if the licensee is or becomes entitled to
            enforce it or recover for its infringement against others, or in
            whose favour a security interest in it is granted, if that person
            becomes entitled to enforce it;

       (c)  for Sections 2.5(c) and 2.6, anyone entitled, however that
            entitlement arose, to exercise or enforce after the Dedicator's
            death or dissolution the Dedicator's Moral Rights in the Work or any
            protection of the Dedicator's personal interests as an author; and

       (d)  any trustee, receiver, or similar officer of the Dedicator or its
            property in a proceeding Section 7.3 describes.

  7.3  Under its terms, nothing this Dedication gives ends, narrows or is
       suspended because of an insolvency, dissolution or similar proceeding, or
       an act of an officer in one.

  7.4  Anyone receiving Covered Material or obtaining, directly or indirectly,
       anything made by an act described in Section 2.3 may rely on every
       covenant and undertaking in this Dedication as an intended beneficiary,
       to the fullest extent the law permits.

  7.5  The Dedicator covenants to transfer, exclusively license, or grant a
       security interest in a Covered Right, a Patent Claim, or a claim of a
       patent or a right to enforce one, that Section 2.5(b) reaches, or a right
       on which rests, when it is transferred or licensed, a claim that Section
       2.5(d) reaches, an application on which a claim Section 2.5(b) would
       reach may be granted, or, to the extent that Section 5.6 limits it, a
       right in material that Section 5.6 describes, only subject to this
       Dedication.

  7.6  The Dedicator covenants to sign, on request and at the requester's
       expense, any document that a public register requires to record the
       requester's licence under Section 2.2 or 2.3. The Dedicator need not
       thereby disclose publicly any identity the Dedicator has not already
       disclosed publicly.

8. NO WARRANTY AND LIMITED LIABILITY

  8.1  TO THE FULLEST EXTENT THE LAW PERMITS, THE WORK IS PROVIDED "AS IS",
       WITHOUT WARRANTY OR CONDITION OF ANY KIND, EXPRESS, IMPLIED, OR
       STATUTORY, INCLUDING ANY WARRANTY OF TITLE, NON-INFRINGEMENT,
       MERCHANTABILITY, OR FITNESS FOR A PARTICULAR PURPOSE, AND THE DEDICATOR
       DOES NOT WARRANT ANY RIGHT'S EXISTENCE IN THE WORK, THE DEDICATOR'S
       HOLDING OF SUCH A RIGHT, OR ANY SECTION'S EFFECTIVENESS IN ANY
       JURISDICTION. Section 8.1 does not limit Section 5.3 or the reliance that
       Section 7.1 invites, and neither of those Sections warrants that any
       Section is effective. The Dedicator need not maintain, support, defend or
       keep available the Work.

  8.2  TO THE FULLEST EXTENT THE LAW PERMITS, THE DEDICATOR IS NOT LIABLE, ON
       ANY LEGAL THEORY, FOR ANY LOSS OR DAMAGE ARISING OUT OF THIS DEDICATION
       OR THE USE OF THE WORK OR OF ANY RESULT, EVEN IF ADVISED OF ITS
       POSSIBILITY. Section 8.2 does not limit:

       (a)  liability for death or personal injury resulting from negligence, or
            for fraud, wilful misconduct, or gross negligence;

       (b)  any other liability that the law does not permit to be limited; or

       (c)  liability for asserting a claim or exercising a right, or, other
            than as the law requires, authorising or assisting another person to
            do either, in breach of Section 2.5, 5.1, 5.2, 5.3, or 5.6, or for a
            breach of a covenant in Section 3.1, 5.1, or 7.5.

       Section 8.2 does not limit an order to perform a covenant or undertaking
       in this Dedication.

9. CONSTRUCTION

  9.1  As to Covered Material, this Dedication is to be construed to give the
       widest permission and impose the least obligation upon You that its words
       allow. For Covered Material, the reading giving You more prevails. No
       rule construing this Dedication against its drafter or construing grants
       narrowly against grantees applies. Section 9.1 does not apply to Section
       8, or operate in favour of a person in that person's capacity as a
       Dedicator or as a person Section 7.2 binds.

  9.2  A Section, or any part of one that can stand alone, held invalid or
       unenforceable in a jurisdiction is, where lawful, reformed there as
       little as necessary for validity and enforceability while preserving its
       purpose. Reformation narrows Your permissions only as that jurisdiction
       requires. If it cannot be reformed, it is treated as severed there only.
       The rest remains fully effective everywhere.

  9.3  This Dedication specifies neither governing law nor forum. This English
       text prevails over translations.

10. APPLYING THIS DEDICATION, AND THIS TEXT

  10.1 To apply this Dedication, place with the material a notice that names
       this Dedication by name and version, or that bears the identifier
       "ACD-1.7" or "LicenseRef-ACD-1.7", for example:

           [Name or pseudonym] released this work on [date] under the Autonomous
           Commons Dedication 1.7 (ACD-1.7). No rights in this work are
           reserved. No conditions are imposed on the work. No trademark or
           other name, privacy, publicity, personality or data protection rights
           are granted (Section 6, though Section 2.5(d) covenants not to assert
           some claims of privacy, publicity, or personality). Machine learning
           and text and data mining are expressly permitted. A patent licence is
           granted. The work comes as is, without warranty. Section 8 excludes
           or limits each Dedicator's liability. Material submitted for
           inclusion in this work is dedicated under ACD-1.7, including its
           patent licence. This notice summarises; the full text governs. Full
           text: <location of this file> SPDX-License-Identifier:
           LicenseRef-ACD-1.7

  10.2 A person applies this Dedication to material only when that person, or
       another with that person's authority, makes the material available, with
       such a notice, to the public or to someone who receives it neither on
       that person's behalf nor under an obligation of confidence, or when it is
       submitted as a Contribution under Section 10.4. Such a notice, placed by
       a Dedicator, is sufficient notice of this Dedication, whose terms apply
       in full even without an accompanying copy of this text. The Dedicator
       adopts such a notice as the Dedicator's signature, to the fullest extent
       the law permits. Neither passing on or recording another person's notice
       with the material it applies to, nor mentioning this Dedication, applies
       it to anything unless done in a way that a reasonable recipient would
       understand as applying it. Leaving in place a notice that came with
       material received, even where one adds material of one's own beside it,
       is not, by itself, making anything available with such a notice. At the
       time Section 10.2 states, a notice that a Dedicator places applies this
       Dedication to the material it identifies, whether by its words, by its
       place in a comment within a file, by a filename referring to other
       material, or by markers delimiting part of a file, and, if it identifies
       none, to the material it accompanies. It does not apply this Dedication
       to material that a narrower notice that the Dedicator placed no later
       than the time Section 10.2 states, or, for a Contribution, the time it is
       submitted, puts under other terms instead of this Dedication. Except as
       to a statement that Section 10.4 describes, a notice that adds terms to
       this Dedication, or expresses anything Section 4.4 describes, puts
       nothing under other terms. A notice that is only a Reservation puts
       nothing under other terms, and a copyright notice, or a statement that
       rights are reserved, that the Dedicator placed and that names no other
       licence or terms puts nothing under other terms. In Section 10.2, a
       notice placed with a Dedicator's authority is placed by that Dedicator.
       Section 10.1 identifiers match regardless of case.

  10.3 Anyone holding or potentially holding rights of their own in material may
       apply this Dedication to it, without permission from or notice to the
       authors of this Dedication.

  10.4 Each person on whose authority, the submitter's own included, a
       Contribution is submitted applies this Dedication to it, other than to
       material that the person only passed on with another person's notice of
       this Dedication, and becomes a Dedicator as to it, unless that person, or
       another with that person's authority, states at submission, in the
       Contribution or a record published with it, that that person does not
       apply this Dedication to it. For Section 10.4, a statement withholding
       any part of what this Dedication gives withholds all of it for the person
       on whose behalf it is made, and does not affect another person's
       application of this Dedication. The submitter adopts the submission and
       the notice of the place to which it is submitted as the submitter's
       signature, to the fullest extent the law permits. A Contribution
       submitted under an obligation of confidence is, for Section 10.2,
       submitted when the material it was submitted for inclusion in is first
       made available by anyone, with it included, as that Section states; the
       Dedication so applied reaches every right the person held when it was
       submitted, and Sections 7.2 and 7.5 then apply as from its submission. A
       Dedicator who includes with the Work, or causes to be included with it,
       material as to which a person stated otherwise, or that Section 1.11
       excludes, or that was submitted for inclusion but is not a Contribution
       will identify that material and, where it is excluded only as to some
       persons, those persons, and whether any of them is not identified, in a
       form that accompanies the Work, so that a person or an automated system
       can determine what this Dedication does not cover. That undertaking binds
       that Dedicator, does not require the Dedicator to make public an identity
       that those persons have not made public, and imposes nothing upon anyone
       else. The Dedicator may identify those persons by the name, pseudonym, or
       other identifier under which they submitted the material. Section 10.4
       obliges no one to submit or accept anything.

  10.5 Anyone may copy and distribute this text verbatim. Anyone may freely
       modify this text. Modified texts may be distributed under any name and
       identifier, but never under a name containing "Autonomous Commons
       Dedication" or an identifier containing "ACD-" followed by a digit, in
       either case regardless of case. Line breaks, indentation and markup are
       not modifications. The following are not modified texts and anyone may
       distribute them:

       (a)  a translation identified as such and stating that the English text
            prevails;

       (b)  a re-encoding identified as such and leaving the words unchanged;
            and

       (c)  a new version that the Steward publishes under a version number and
            identifier that no earlier text published by the Steward or a former
            Steward, other than a draft identified as such, has borne.

  10.6 "The Steward" means the person who first published this text under its
       name and identifier or, following assignment, the role's last assignee
       from the role's holder.

  10.7 Sections 10.5 and 10.6 concern this text as a document. They are not
       terms of the Work and impose nothing upon You in respect of the Work.
       Section 6.1 does not limit the permissions in Sections 10.3 and 10.5,
       which the authors of this text give.

END OF TERMS
```
