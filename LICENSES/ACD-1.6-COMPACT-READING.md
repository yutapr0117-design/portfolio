---
file: LICENSES/ACD-1.6-COMPACT-READING.md
audience: ACD-1.6 の本文を比べる人 / ドシエの読み手 / 検証担当
last-updated: 2026-12-16
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt（作業中の本文）/ LICENSES/ACD-1.6-CHANGELIST.md（決定の記録）
---

# ACD-1.6 の短縮試作 — 55 条を通して読む

**比較用・未採決・未適用。** 議題 116（issue 8860）の続き。審査提出用の本文ではない。英語の部分は試作の全文。題名と識別子も語数に含めるため残した。適用版と凍結版は動かさない。

[基点の草案](https://github.com/yutapr0117-design/portfolio/blob/ffc0ca63de0b2200007a6efdfe0c57bc18e76aa1/LICENSES/ACD-1.6-DRAFT.txt) は議題 121 の T385 を含む。PR 8969 の 32 条を短くした案を A、さらに 21 条を練り直した下の案を B とする。うち 16 条が重なるため、B で基点から変わるのは 37 条。A と B の削減を足さない。

| 読む範囲 | 題名からの語数 | 第 1 条からの語数 | 平均／中央値 | 最長 | 45 語超 |
|---|---:|---:|---:|---:|---:|
| 基点 ffc0ca63 | 5,489 | 5,478 | 28.1／24 | 110 | 27／194 |
| A | 5,172 | 5,161 | 23.8／20 | 90 | 21／216 |
| B | 4,743 | 4,732 | 19.9／17 | 56 | 8／236 |

B は基点から 746 語減、A から 429 語減。題名から末尾まで空白の連なりを半角空白 1 個に揃えると 32,698 → 29,815 文字。語数は `prepare_version_freeze.size`、文長は `measure_clause_clarity` の `body` と `row` による。条番号、小項目の数と順、各条が引く番号の集合を照合。§2.3、§4.3、§5.1、§5.5、§8.2 は基点のまま。

**読む順番**　まず追加分の表で反例を選び、下の英文に同じ事実を当てる。閉鎖台帳の引用が変わる 17 条では、末尾の対応表でも照合する。意味が動くか決まらなければその条は元のままにする。採否は条ごとに分ける。基点より後の変更は採用時に別途重ね直す。

## A からさらに短くした箇所

| 条 | 基点 → A → B（語） | 読み分ける事例 |
|---|---:|---|
| 1.6 | 101 → 96 → 74 | 未発生・未知・後の取得、取得後の喪失、個別列挙の除外を確認。 |
| 1.7 | 144 → 131 → 122 | 所有だけの共有者と支配のみの者。手放した後の存続と、出願を手放してから登録される場合を区別。 |
| 1.11 | 185 → 185 → 142 | 限定招待、提出前の表示、議論用の表示と人別の除外を分離。標識を置く媒体は双方に明示。 |
| 1.12 | 104 → 98 → 84 | 団体を含む5語、登録意匠の請求項、素材ごとの時点、列挙が閉じないこと。 |
| 2.1 | 139 → 126 → 105 | 一人ずつの共有者が適用又は拘束を満たす場合。四種の金銭請求の発生時を問わない。 |
| 2.4 | 88 → 84 → 71 | 権利・請求項ごとの全期間と延長等、直接の許諾、未受領・不行使を確認。 |
| 2.5 | 385 → 365 → 342 | 従前の委託があるときの直接徴収・表示。非支配の請求項と行使資格のみの請求項の両方に侵害の限定があるか。既存契約での助力と自らの行使を区別。 |
| 2.6 | 96 → 90 → 81 | 献呈者自身の権利と (c) の広い約束を分ける。死後・予見外・他の素材中の部分を確認。 |
| 3.1 | 83 → 74 → 65 | 第三者の信号、撤回できない保留への依拠の否認も確認。 |
| 4.2 | 160 → 154 → 145 | 法が要求する場合の申込み、別条件の応答、請求を支える権利の期間と全受け手を確認。 |
| 5.2 | 160 → 139 → 127 | 第三者設置分にも残る不主張と、設置者で限る二つの授権を区別。虚偽の変更には授権なし。 |
| 5.4 | 173 → 173 → 139 | 商標に基づく請求と氏名の表示省略だけに基づく請求。虚偽表示、対価、提出条件の例外をそれぞれ読む。 |
| 5.6 | 149 → 143 → 123 | 別の素材に作品の一部が入った場合。第 2 条の例外四つ、抽出・再利用と、当該部分の許しを行使する目的での回避を区別。 |
| 6.4 | 63 → 63 → 53 | 他人のデータ・肖像・声・実演について献呈者の資格による許諾を区別。 |
| 7.2 | 155 → 155 → 137 | 適用後の取得、賠償だけを請求できる排他的な許諾先、後で行使可能になる担保権者、死後の行使者、管財人。 |
| 7.5 | 89 → 89 → 77 | 無関係な特許は含めない。譲渡・排他的許諾・担保の三行為、請求の基礎となる権利の時点、出願と §5.6 の限りを確認。 |
| 8.1 | 114 → 106 → 88 | 明示・黙示・法定、権利の存在・保有、どの法域でも有効性を保証しないこと、5.3・7.1 を確認。 |
| 9.1 | 94 → 84 → 67 | 解釈の二つの尺度、複数の読みにおける優先、起草者・受領者の準則、第8条と資格の例外を維持。 |
| 10.2 | 364 → 338 → 274 | 代理・秘密受領、通知の転送・残置、対象の明示がない場合、狭い通知が遅れた場合、追加条件、留保、署名を区別。 |
| 10.4 | 343 → 324 → 295 | A と B が共同提出し A だけ一部を留保した場合。単なる転送、秘密保持時の発効と遡及、識別・匿名性、表示を約束する主体を区別。 |
| 10.5 | 142 → 125 → 102 | 変更と頒布の区別、表記と識別子の制限、翻訳の表示・原文優先、再符号化、歴代管理者の番号と明示された草案。 |

## 試作 B 全文

**Reading trial only. Not adopted, in force or submitted.**

```text
                      Autonomous Commons Dedication
                              Version 1.6

Short identifier: ACD-1.6

1. DEFINITIONS

  1.1  "Dedication" means Sections 1 to 10 of this document.

  1.2  "Work" means the material to which the Dedicator applied this Dedication,
       in any medium and form, including each separable part but excluding this
       Dedication's text.

  1.3  "Dedicator" means each person applying this Dedication to the Work. A
       person applies this Dedication when it is applied by that person or with
       that person's authority. This Dedication operates severally. For each
       Dedicator the Work means the material to which that Dedicator applies
       this Dedication. Failure of one Dedicator's act does not affect
       another's. Neither succession nor listing in Section 7.2 makes anyone a
       Dedicator. Section 7.2 specifies whom it binds and how.

  1.4  "You" means every person or automated system, whether or not exercising a
       permission given here. Each permission an automated system exercises
       extends equally to its operator and anyone on whose behalf it acts.

  1.5  "Moral Rights" means the rights of authors or performers to be
       identified, to object to derogatory treatment and to control first
       publication, and all other rights of a personal character the law confers
       on them now or in future. Moral Rights include a right the law declares
       inalienable.

  1.6  "Covered Rights" means all rights worldwide in the Work that the
       Dedicator holds or may later hold, whether or not presently known or
       subsisting. These include copyright, rights in performances, recordings
       and broadcasts, sui generis database rights, rights against unfair
       extraction and similar rights. Patent rights, Moral Rights, trademark,
       name, data protection, privacy, publicity and personality rights are
       excluded. Rights covered upon application or later remain covered after
       the Dedicator ceases to hold them.

  1.7  "Patent Claims" means patent claims the Dedicator owns solely or jointly,
       or controls, when applying this Dedication or later. A claim the
       Dedicator owns solely or jointly at any such time remains a Patent Claim
       after ownership ends. Claims later granted on applications the Dedicator
       owned or controlled at any such time also qualify. The Dedicator controls
       a claim or right if, and only if, at the time in question the Dedicator
       has the following right without breaching an obligation to or incurring a
       payment to another person. For a patent claim it is the right to license
       it under Sections 2.3 and 2.4. For any other claim or right it is the
       right to make the Section 2.5 covenant concerning it.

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

  1.10 "Reservation" means any act, notice, metadata, protocol element, signal,
       contractual term, or other measure by which a rightsholder purports to
       withhold, or opt out of, permission for text and data mining or for the
       development of a machine learning model. This includes a reservation
       under Article 4(3) of Directive (EU) 2019/790 or any law of similar
       effect.

  1.11 "Contribution" means material intentionally submitted by or on behalf of
       a person for inclusion in a Dedicator's Work or material offered with
       notice of this Dedication. It qualifies only if submitted to a Dedicator,
       repository or forum offering that Work or material publicly or to invited
       contributors with a notice shown to the submitter there before
       submission. That notice states that material submitted for inclusion is
       dedicated under this Dedication, including its patent licence. Material
       marked for discussion only when sent is excluded. So are submissions a
       repository or forum puts under other terms instead. A Section 5.4(d) term
       alone does not do so. Marking material as not a Contribution at
       submission excludes it only for the person marking it and those
       authorising that marking. Both kinds of marking take effect only in the
       material or in a record published with it.

  1.12 The singular includes the plural and the reverse. In this Dedication,
       "person" includes an entity, and so do "anyone", "everyone", "someone",
       and "whoever". The term "patent" includes a utility model and a
       registered design. The design protected is the registered design's claim.
       The words "include", "including", and "in particular" are non-exhaustive.
       Laws include amendments and replacements. Use of the Work or a Result
       includes every act in Section 2.2 or 2.3. Application times refer to when
       the Dedicator applied this Dedication to each material.

  1.13 "Covered Material" means the Work, anything derived from it, or any
       Result.

2. DEDICATION, LICENCE, AND COVENANT

  2.1  Dedication. Subject to one exception, the Dedicator irrevocably
       surrenders all Covered Rights for their full terms, including extensions,
       restorations and revivals, and places the Work in the public domain
       wherever that act is effective. A co-owner's share is excepted if
       surrender would pass it to another holder, but only until each other
       holder has applied this Dedication to its share or is bound under Section
       7.2. Surrender transfers no rights. The Dedicator likewise waives any
       Covered Right the law permits it to waive but not surrender. Both acts
       include any right arising before or after application under Covered
       Rights to compensation, remuneration, levies or royalties.

  2.2  Licence. The Dedicator grants You a licence to exercise all Covered
       Rights for any purpose whatsoever, in source, object or any other form,
       by any present or future means. The licence includes any Computational
       Use of the Work. It includes the right to use, study, reverse engineer,
       reproduce, extract, re-utilise, adapt, modify, translate, arrange,
       prepare derivative and collective works of, perform, display, broadcast,
       communicate to the public, publish, distribute, lend, rent, sell, and
       sublicense the Work and any adaptation of it. The purpose of this
       Dedication is to permit every use, known or unknown, as fully as if no
       Covered Right subsisted.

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
       10.4 states, the only material in paragraph (a) is the material it was
       submitted for inclusion in, taken as it stood when the Contribution was
       first included in it or, if the Contribution was never included in it,
       when the Contribution was submitted.

  2.4  Terms of the licences. Both Sections 2.2 and 2.3 grant worldwide,
       royalty-free, non-exclusive, sublicensable, transferable licences
       irrevocable for the full term of each Covered Right and Patent Claim they
       reach, including extensions, restorations and revivals. None of these
       licences lapses because it is not exercised. Each person holds these
       licences directly from the Dedicator, whoever supplied Covered Material,
       from the Dedicator's application even without prior receipt or action by
       that person.

  2.5  Covenant. The Dedicator covenants not to assert or exercise against You,
       and not to authorise or assist any other person to assert or exercise
       against You:

       (a)  any Covered Right for any use of the Work or any Result. For rights
            the Dedicator assigned or entrusted to a collective management
            organisation before application, paragraph (a) requires neither
            withdrawing a right from nor acting against that organisation while
            the arrangement continues on original terms or terms changed without
            the Dedicator's agreement. The Dedicator nevertheless waives, so far
            as it can, any right to collect royalties directly from You for the
            use of the Work. When dedicating material subject to that
            arrangement or including it in the Work, the Dedicator will identify
            the organisation, material and rights so assigned or entrusted in a
            form accompanying the Work and discernible by a person or automated
            system;

       (b)  any Patent Claim that an act Section 2.3 describes would infringe as
            paragraph (a) or (b) of Section 2.3 states, whether or not the
            Dedicator controls it, and any claim of a patent that the Dedicator
            is entitled to enforce and that such an act would infringe as
            Section 2.3 states. Paragraph (b) covers every such act and protects
            anyone obtaining, directly or indirectly, anything made by an act
            Section 2.3 describes, in respect of that thing. For patent claims
            the Dedicator can enforce but does not own, paragraph (b) does not
            prevent the Dedicator from assisting the owner in asserting or
            exercising them as required by a contract the Dedicator made before
            application, on its terms at application;

       (c)  any Moral Rights in the Work; or

       (d)  any other claim, known or unknown, that treats a use of the Work or
            any Result permitted or purportedly permitted here, as wrongful, or
            as without legal basis, by reason of its being such a use or of what
            the Work contains, including claims under privacy, publicity or
            personality rights. Paragraph (d) reaches only a claim that the
            Dedicator holds or controls, or that another person holds through
            the Dedicator.

  2.6  Moral Rights. The Dedicator waives all its Moral Rights in the Work and
       consents to all otherwise infringing acts or omissions by You or anyone
       who receives Covered Material from anyone. Consent covers even unforeseen
       acts and omissions at any time, including after the Dedicator's death.
       Examples include omitting the author's name, modification, translation,
       combination with other material and model training. This waiver, consent
       and the Section 2.5(c) covenant exclude other material of the Dedicator
       except as incorporated in the Work.

  2.7  Independence. Each surrender, grant, permission, waiver, consent,
       authorisation, withdrawal, disclaimer, limitation, and covenant in this
       Dedication is given independently, cumulatively, for every jurisdiction,
       and to the fullest extent the law permits, whether or not another is
       effective. You need not determine which of them is effective anywhere.
       None depends on the answer.

3. MACHINE LEARNING RESERVATIONS AND MACHINE-GENERATED MATERIAL

  3.1  The Dedicator makes no Reservation regarding the Work and covenants to
       make none identifying it. No notice, metadata, protocol element, header,
       robots directive or other signal associated with the Work, whoever placed
       it, is to be read as a Reservation of Covered Rights or Patent Claims.
       Regarding the Work, the Dedicator withdraws any Reservation it can
       withdraw, whenever made, and disclaims reliance on every Reservation.

  3.2  The Dedicator makes no representation that any right subsists in any part
       of the Work generated by an automated system, regardless of human
       direction, review or editing, and asserts none in it. You need not
       determine which parts of the Work are so generated. No permission here
       depends on the answer. This Dedication applies to every right within its
       scope that subsists or is later held to subsist.

4. NO CONDITIONS

  4.1  This Dedication imposes no condition, obligation, or restriction upon You
       in respect of Covered Material, other than in Your capacity as a
       Dedicator, so far as Section 7.2 binds You, or as Section 8 states. No
       permission given here terminates or narrows, under this Dedication, for
       any reason, including litigation by You against anyone.

  4.2  In particular, You need not know of or accept this Dedication, give
       attribution, reproduce notices, state changes, disclose source, license
       anything on any terms or inform anyone of anything. So far as the law
       requires acceptance for any licence, consent, waiver or covenant here to
       arise or bind, this Dedication is an offer to everyone that is not
       revocable. It is made also on behalf of, and binds, everyone Section 7.2
       names. The Dedicator waives notice of acceptance. An act this Dedication
       permits may accept the offer. It survives the Dedicator's death or
       dissolution and any transfer. A response that proposes different terms
       does not end the offer. It can be accepted for the full term of each
       right it concerns, including those underlying claims it concerns.
       Permissions here are unrestricted by field of endeavour, jurisdiction,
       purpose, scale or identity of persons, groups or technologies.

  4.3  You may distribute the Work, and any adaptation or collection containing
       it, on any terms You choose, including terms incompatible with this
       Dedication. Those terms govern what You give and do not narrow what the
       Dedicator gives. Section 4.3 does not permit a person to impose what
       Section 5 forbids that person to impose.

  4.4  Under this Dedication no request, preference or expectation the Dedicator
       expresses about Covered Material, however phrased, including for
       attribution or citation, constitutes a condition, creates an obligation
       or limits permission.

5. FURTHER COVENANTS

  5.1  The Dedicator covenants that it will not, by contract, terms of service,
       acceptable-use policy, access condition, registration requirement, or any
       other collateral means, impose, in respect of the Work, anything derived
       from it, or any Result by reason of its being a Result, a condition,
       obligation, or restriction that this Dedication does not itself impose.

  5.2  The Dedicator covenants not to assert rights concerning technological
       measures limiting access to or use of any copy of the Work made
       available, or to invoke laws on their circumvention against You. For any
       use permitted or purportedly permitted here, the Dedicator authorises
       circumventing those measures and removing or altering information
       identifying the Work, its author, any holder of rights in it or its terms
       of use. This includes numbers and codes representing that information.
       Both authorisations cover only measures or information applied or
       attached at any time by or on behalf of the Dedicator to such copies.
       Alterations making a false representation under Section 6.3 are excepted.
       The Dedicator waives any power under laws on such circumvention or
       information to forbid such circumvention, removal or alteration.

  5.3  The Dedicator covenants not to assert that, for want of consideration or
       formality, this Dedication is revocable or ineffective. To the fullest
       extent the law permits, the Dedicator is estopped from doing so.

  5.4  Sections 2.5(d) and 5.1 do not reach:

       (a)  a claim for patent infringement outside what Sections 2.3 and 2.5(b)
            reach, or acts under trademark or origin-indicating name rights,
            excluding privacy, publicity or personality rights. This exception
            excludes claims resting solely on retaining a notice supplied with
            the Work, omitting attribution or nominative reference under Section
            6.2, and obligations to refrain from those acts;

       (b)  claims for false statements or representations described in Section
            6.3, or obligations not to make such false representations;

       (c)  payments You agreed to make for copies the Dedicator provides or for
            its services, in neither case for permission to use the Work; or

       (d)  a term, asked of the person submitting a Contribution, about that
            Contribution, other than one restricting, or imposing an obligation
            in respect of, use of the Work or of any Result.

  5.5  Sections 2.5(d), 5.1, and 5.2 do not reach:

       (a)  the Dedicator's rights in material, other than the Work, that the
            Dedicator makes or makes available, including a Result; or

       (b)  the terms or measures that the Dedicator applies to that material,
            or to a service through which the Dedicator runs the Work for
            others, other than as to a copy of the Work that the service
            provides, except a term limiting only the rate of obtaining it.

  5.6  Section 5.5 applies even to Computational Use of that material or
       service. Any part of the Work copied in that material remains the Work,
       and nothing in Section 5.5 lets the terms or measures it names restrict
       what may be done with that copy. For rights in that material Section 2
       grants, surrenders or covenants nothing except regarding rights in the
       Work, Covered Rights, Patent Claims and claims reached by Section 2.5(d).
       The Dedicator covenants not to assert rights in that material against
       extraction or re-utilisation of the Work portion. The Dedicator waives
       any power under circumvention law to forbid bypassing measures it applies
       to that material, to the extent done to exercise a permission this
       Dedication gives as to the Work portion.

6. LIMITS

  6.1  This Dedication gives no patent licence by implication beyond what its
       words give, and preserves statutory exceptions, statutory limitations and
       exhaustion of rights. It nevertheless excludes no licence that the law
       implies from the Dedicator's own supply of the Work or anything else.
       Except as Sections 2.3, 2.5(d) and 7.2 state, this Dedication leaves
       other persons' rights unaffected. It makes no representation that the
       Work is free of those rights.

  6.2  This Dedication grants no right in a trademark, trade name, logo, or
       personal name. Section 6.2 does not restrict nominative reference,
       including stating truthfully what the Work is, where it came from, and
       who made it.

  6.3  Sections 2.5(c), 2.5(d), and 2.6 exclude a false representation that the
       Dedicator authored, endorsed, approved, sponsored or is associated with a
       work. Neither omitting attribution alone nor retaining a notice that
       accompanied or was contained in the Work is a false statement or
       representation here.

  6.4  This Dedication grants no permission under data protection law or rights
       of privacy, publicity or personality. Acting solely as Dedicator, a
       person cannot give permissions required by law for another person's
       personal data, likeness, voice or performance in the Work. Section 2.5(d)
       is a promise not to assert; it grants no such permission.

  6.5  Section 6 imposes no condition upon You, and, except as Section 6.3
       states, takes away nothing that another Section gives by its words.

7. DURATION AND PERSONS BOUND

  7.1  This Dedication is made irrevocably. The Dedicator intends others to rely
       on it. Under its terms, no further term or restriction, silence, delay or
       non-enforcement by the Dedicator narrows what it gives for any copy of
       the Work made available.

  7.2  This Dedication binds, to the fullest extent the law permits:

       (a)  the Dedicator's successors, assigns, heirs and personal
            representatives as to acquisitions from the Dedicator after
            application;

       (b)  for any right, claim or application Section 7.5 describes, anyone
            who after application receives a transfer, an exclusive licence or a
            security interest in it. An exclusive licensee qualifies only if
            entitled then or later to enforce it or recover for its infringement
            against others. A secured party qualifies only if it becomes
            entitled to enforce it;

       (c)  for Sections 2.5(c) and 2.6, anyone entitled after the Dedicator's
            death or dissolution to exercise or enforce its Moral Rights in the
            Work or any protection of its personal interests as author, however
            entitled; and

       (d)  trustees, receivers or similar officers of the Dedicator or its
            property in Section 7.3 proceedings.

  7.3  Under its terms, nothing this Dedication gives ends, narrows, or is
       suspended because of an insolvency, dissolution, or similar proceeding,
       or an act of an officer in one.

  7.4  Anyone receiving Covered Material or obtaining, directly or indirectly,
       anything made by an act Section 2.3 describes may rely on every covenant
       and undertaking in this Dedication as an intended beneficiary, to the
       fullest extent the law permits.

  7.5  The Dedicator covenants to transfer, exclusively license, or grant a
       security interest in the following only subject to this Dedication. This
       covers every Covered Right and those Patent Claims, patent claims and
       rights to enforce them that Section 2.5(b) reaches. It also covers rights
       underlying Section 2.5(d) claims when those rights are transferred or
       licensed, applications potentially yielding claims Section 2.5(b) would
       reach, and rights in material Section 5.6 describes to the extent Section
       5.6 limits them.

  7.6  The Dedicator covenants to sign, on request and at the requester's
       expense, any document that a public register requires to record the
       requester's licence under Section 2.2 or 2.3. The Dedicator need not
       thereby make public an identity it has not already made public.

8. NO WARRANTY AND LIMITED LIABILITY

  8.1  TO THE FULLEST EXTENT THE LAW PERMITS, THE WORK COMES "AS IS", WITHOUT
       ANY EXPRESS, IMPLIED OR STATUTORY WARRANTY OR CONDITION, INCLUDING TITLE,
       NON-INFRINGEMENT, MERCHANTABILITY OR FITNESS FOR A PARTICULAR PURPOSE. TO
       THAT EXTENT THE DEDICATOR DOES NOT WARRANT THAT RIGHTS EXIST IN THE WORK,
       THAT IT HOLDS ANY, OR THAT ANY SECTION IS EFFECTIVE ANYWHERE. Section 8.1
       limits neither Section 5.3 nor reliance invited by Section 7.1. Neither
       Section warrants any Section's effectiveness. The Dedicator need not
       maintain, support or defend the Work or keep it available.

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

  9.1  For Covered Material, construe this Dedication to give You the widest
       permission and least obligation its words allow. If readings compete for
       Covered Material, the one giving You more prevails. No rule applies
       construing this Dedication against its drafter or a grant narrowly
       against its grantee. Section 9.1 does not apply to Section 8 or favour
       anyone as Dedicator or as a person bound by Section 7.2.

  9.2  A Section, or any part of one that can stand alone, held invalid or
       unenforceable in a jurisdiction is, where lawful, reformed there as
       little as necessary for validity and enforceability while preserving its
       purpose. Reformation narrows Your permissions only as that jurisdiction
       requires. If it cannot be reformed, it is treated as severed there only.
       The remainder continues in full force everywhere.

  9.3  This Dedication specifies no governing law and no forum. This English
       text prevails over any translation.

10. APPLYING THIS DEDICATION, AND THIS TEXT

  10.1 To apply this Dedication, accompany the material with a notice giving
       this Dedication's name and version or the identifier "ACD-1.6" or
       "LicenseRef-ACD-1.6", for example:

           [Name or pseudonym] released this work on [date] under the Autonomous
           Commons Dedication 1.6 (ACD-1.6). No rights in this work are
           reserved. No conditions are imposed on the work. Trademarks, other
           rights in names, and rights of privacy, publicity, personality, and
           data protection are not granted (Section 6, though Section 2.5(d)
           covenants not to assert some claims of privacy, publicity, or
           personality). Machine learning and text and data mining are expressly
           permitted. A patent licence is granted. The work is provided as is,
           without warranty. Section 8 excludes or limits each Dedicator's
           liability. Material submitted for inclusion in this work is dedicated
           under ACD-1.6, including its patent licence. This notice summarises;
           the full text governs.
           Full text: <location of this file>
           SPDX-License-Identifier: ACD-1.6
           (LicenseRef-ACD-1.6 while not on the SPDX License List)

  10.2 A person applies this Dedication to material only when it is submitted as
       a Contribution under Section 10.4 or when that person, or another with
       that person's authority, makes it available with such a notice publicly
       or to someone receiving it neither on that person's behalf nor under an
       obligation of confidence. In Section 10.2 a notice placed with a
       Dedicator's authority counts as placed by that Dedicator. Such a notice
       by a Dedicator is sufficient notice of this Dedication. All terms apply
       even without accompanying text. The Dedicator adopts that notice as its
       signature to the fullest extent the law permits. Forwarding or recording
       another's notice with material it covers, or mentioning this Dedication,
       applies it to nothing unless done in a way that a reasonable recipient
       would understand as applying it. Retaining a notice received with
       material, even beside one's own additions, does not by itself make
       anything available with notice. At the time Section 10.2 states, a
       Dedicator's notice applies this Dedication to the material it identifies
       or, failing identification, to the material it accompanies.
       Identification may be by words, placement in a comment within a file,
       filename referring to other material or markers delimiting part of a
       file. The Dedicator's notice excludes material put under other terms
       instead by a narrower notice the Dedicator placed no later than that time
       or, for a Contribution, submission. Except for Section 10.4 statements,
       notices adding terms to this Dedication or expressing anything Section
       4.4 describes do not substitute other terms. Neither does a Reservation
       alone or a Dedicator's copyright or rights-reserved notice naming no
       other licence or terms. Section 10.1 identifiers are case-insensitive.

  10.3 Anyone may apply this Dedication to material in which they hold or may
       hold rights of their own, without permission from or notice to the
       authors of this Dedication.

  10.4 Each person on whose authority a Contribution is submitted, including the
       submitter acting on their own authority, applies this Dedication to it
       and becomes its Dedicator, except for material that person merely
       forwarded with another's notice of this Dedication. A person is excluded
       if, at submission, that person or someone acting with that person's
       authority states in the Contribution or a record published with it that
       the person does not apply this Dedication to it. A statement withholding
       any part of what this Dedication gives withholds all of it for the person
       on whose behalf it is made, leaving others' applications unaffected. The
       submitter adopts the submission and the notice at the place of submission
       as signature to the fullest extent the law permits. For Section 10.2, a
       Contribution submitted under an obligation of confidence counts as
       submitted when the material it was submitted for inclusion in is first
       made available by anyone, with it included, as Section 10.2 states. This
       Dedication then reaches all rights the person held at actual submission.
       Sections 7.2 and 7.5 then apply from actual submission. A Dedicator who
       includes or causes inclusion with the Work of material covered by a
       contrary statement, excluded under Section 1.11 or submitted for
       inclusion but not a Contribution will identify it. If excluded only for
       some persons, the identification includes those persons and whether any
       remain unidentified. The identification accompanies the Work so a person
       or automated system can determine exclusions. That undertaking binds that
       Dedicator, does not require the Dedicator to make public an identity that
       those persons have not made public, and imposes nothing upon anyone else.
       The Dedicator may use the names, pseudonyms or other identifiers under
       which they submitted it. Section 10.4 obliges nobody to submit or accept
       anything.

  10.5 Anyone may copy and distribute this text verbatim. Anyone may freely
       modify it. Distribution of modifications is allowed under any name and
       identifier except names containing "Autonomous Commons Dedication" or
       identifiers containing "ACD-" followed by a digit, regardless of case.
       Line breaks, indentation and markup are not modifications. The following
       are not modified texts and anyone may distribute them:

       (a)  translations identified as such stating that the English text
            prevails;

       (b)  identified re-encodings preserving the words; and

       (c)  new versions the Steward publishes with a version number and
            identifier unused in earlier publications of this text by any
            Steward, ignoring identified drafts.

  10.6 "The Steward" means the person who first published this text under its
       name and identifier or, after assignment, the last assignee of that role
       from its holder.

  10.7 Sections 10.5 and 10.6 concern this text as a document. They are not
       terms of the Work and impose nothing upon You in respect of the Work.
       Section 6.1 does not limit the permissions in Sections 10.3 and 10.5,
       which the authors of this text give.

END OF TERMS
```

## 台帳の引用を当て直す箇所

B をそのまま本文に差し替えると、Check 504 が読む閉鎖済みの根拠のうち基点にあった 53 行・61 断片が逐語では一致しなくなる。以下は照合の出発点であり、台帳の変更案や同等性の判定ではない。番号は LH- の後の数字。同じ行が複数の条を引く場合は分けた。短い抜粋の前後も上の全文で読む。

基点ですでに一致しない §2.3 の LH-44 と LH-132 はこの差に含めない。468d の目印と 468u の 45 組に欠落はない。引用を機械的に置換すると反例を見落とし得る。特に §2.5(b) の助力が独立の授権に読めないか、§7.5 の各対象に同じ条件が掛かるか、§10.2 の時の句が対象を示さない通知にも及ぶかを確かめる。

| 条 | LH | B の照合箇所（各片は同じ条からの逐語） |
|---|---|---|
| 1.6 | 107 | `Rights covered upon application or later remain covered after the Dedicator ceases to hold them` |
| 1.7 | 107 | `at any such time remains a Patent Claim after ownership ends` |
| 1.7 | 3 | `if, and only if, at the time in question` / `without breaching an obligation to or incurring a payment to another person` / `under Sections 2.3 and 2.4` / `the Section 2.5 covenant` |
| 1.11 | 20 | `for inclusion in a Dedicator's Work or material offered with notice of this Dedication` |
| 1.11 | 74、96 | `with a notice shown to the submitter there before submission` / `is dedicated under this Dedication, including its patent licence` |
| 1.11 | 105、112、123 | `marked for discussion only when sent` / `at submission excludes it only for the person marking it and those authorising that marking` / `only in the material or in a record published with it` |
| 1.12 | 30、94、124 | `The design protected is the registered design's claim` / `every act in Section 2.2 or 2.3` / `the Dedicator applied this Dedication to each material` |
| 2.1 | 108 | `only until each other holder has applied this Dedication to its share or is bound under Section 7.2` |
| 2.1 | 53 | `Both acts include any right arising before or after application under Covered Rights` |
| 2.5 | 85、89 | `in respect of that thing` / `does not prevent the Dedicator from assisting the owner` / `before application, on its terms at application` |
| 2.5 | 92 | `requires neither withdrawing a right from nor acting against that organisation` / `original terms or terms changed without the Dedicator's agreement` |
| 2.5 | 93、103 | `When dedicating material subject to that arrangement or including it in the Work` / `will identify the organisation, material and rights so assigned or entrusted` / `discernible by a person or automated system` |
| 2.6 | 5、78 | `by You or anyone who receives Covered Material from anyone` / `except as incorporated in the Work` |
| 3.1 | 34 | `makes no Reservation regarding the Work and covenants to make none identifying it` |
| 4.2 | 111 | `for the full term of each right it concerns, including those underlying claims it concerns` |
| 5.4 | 19、33、99、118 | `origin-indicating name rights, excluding privacy, publicity or personality rights` / `claims resting solely on retaining a notice supplied with the Work, omitting attribution or nominative reference under Section 6.2` / `obligations to refrain from those acts` |
| 5.4 | 119 | `payments You agreed to make` / `in neither case for permission to use the Work` |
| 5.6 | 29、104、113 | `except regarding rights in the Work, Covered Rights, Patent Claims and claims reached by Section 2.5(d)` |
| 5.6 | 43、127 | `waives any power under circumvention law to forbid bypassing measures it applies to that material` / `to the extent done to exercise a permission this Dedication gives as to the Work portion` |
| 7.2 | 40 | `acquisitions from the Dedicator after application` |
| 7.2 | 27、100 | `for any right, claim or application Section 7.5 describes, anyone who after application receives a transfer` |
| 7.5 | 82、122 | `those Patent Claims, patent claims and rights to enforce them that Section 2.5(b) reaches` / `rights underlying Section 2.5(d) claims when those rights are transferred or licensed` |
| 7.5 | 110、114 | `only subject to this Dedication` / `rights in material Section 5.6 describes to the extent Section 5.6 limits them` |
| 8.1 | 45 | `Section 8.1 limits neither Section 5.3 nor reliance invited by Section 7.1` / `Neither Section warrants any Section's effectiveness` |
| 9.1 | 38、57、66 | `the widest permission and least obligation its words allow` / `does not apply to Section 8 or favour anyone as Dedicator or as a person bound by Section 7.2` |
| 10.2 | 64 | `only when it is submitted as a Contribution under Section 10.4` / `neither on that person's behalf nor under an obligation of confidence` |
| 10.2 | 72 | `even beside one's own additions, does not by itself make anything available with notice` |
| 10.2 | 73、83 | `counts as placed by that Dedicator` / `under other terms instead by a narrower notice` / `no later than that time or, for a Contribution, submission` |
| 10.2 | 34、97、121 | `counts as placed by that Dedicator` / `Except for Section 10.4 statements` / `do not substitute other terms` / `a Reservation alone or a Dedicator's copyright or rights-reserved notice naming no other licence or terms` |
| 10.4 | 2、35 | `except for material that person merely forwarded with another's notice of this Dedication` |
| 10.4 | 97 | `A statement withholding any part of what this Dedication gives withholds all of it` |
| 10.4 | 106 | `all rights the person held at actual submission` / `Sections 7.2 and 7.5 then apply from actual submission` |
| 10.4 | 130 | `whether any remain unidentified` / `The identification accompanies the Work` |
