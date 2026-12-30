---
file: LICENSES/ACD-1.0.comparison-families.md
audience: ai, human (提出者), 監査人, 採用検討者, 第三者全般
last-updated: 2026-12-31
canonical-ref: LICENSES/ACD-1.0.comparison.md (元の文書・§0 と §6 と §7 はそこに) / LICENSES/ACD-1.0.txt (凍結中の本文・唯一の権威)
---

# ACD-1.0 —— 遠い 4 族との比較（copyleft・AI 用途制限・source-available・データ）

[`ACD-1.0.comparison.md`](ACD-1.0.comparison.md) の §2〜§5 を、2026-12-25 に移した（節番号も同じ）。**2026-12-26（Claude Duet）**: 答えの主語を、出す版 ACD-1.4 とその条に揃え、§3 に OSI の側の記録を足した（それまでは 1.0 の名で答え、1.4 の語を継ぎ足していた）。なぜ族ごとに答えを分けるかはあちらの §0、最も近い無条件系との比較は §1、族をまたぐ判断基準は §6 に在る。

> **この文書の声は誰か**: 英語の引用ブロックは、AI のモデル（Claude）が書いた想定の答えで、オーナー（横井雄太）の言葉ではない。リストへ送る文でもない（B14）。2026-12-26 に一人称を外した。**In English:** an AI model wrote the quoted blocks below as possible lines of answer. It is not the steward speaking, and it is not text to be sent to a list.

## 2. Copyleft 系（GPL / AGPL / LGPL / MPL / EUPL）

**これは価値観の問いである。** 「なぜ共有を要求しないのか」に技術的な答えを返すと噛み合わない。

> **English:**
>
> This is not an argument that copyleft is wrong. Copyleft does not fit what this
> particular work is for.
>
> - **GPL-2.0 / GPL-3.0** attach copyleft and source obligations when covered works are
>   distributed or conveyed ([GPL-2.0 §§2–3](https://opensource.org/license/gpl-2.0),
>   [GPL-3.0 §§5–6](https://opensource.org/license/gpl-3.0)). **AGPL-3.0** also addresses network
>   use: under its section 13, a modified version that supports remote interaction must offer
>   its remote users the corresponding source ([text](https://opensource.org/license/agpl-3.0)).
>   ACD chooses not to impose those obligations on a recipient in respect of the Work
>   (Section 10.1; ACD-1.4 excepts Your capacity as a Dedicator).
>   That is a difference in terms, not proof that automated use makes compliance impossible.
>   GPL-3.0 §0 addresses individuals and organisations as licensees; §9 requires no acceptance
>   merely to receive or run a copy, while modification or propagation indicates acceptance.
>   ACD-1.4 §1.6 likewise gives permission to the operator and the person or entity on whose
>   behalf a system acts. Whether a particular trained model or output is a covered work,
>   and which act triggers an obligation, must be assessed separately. A model's inability
>   to perform a legal act does not establish that its operator cannot supply source.
> - **LGPL** and **MPL-2.0** are weaker but still conditional: MPL is file-level copyleft with
>   a patent grant and **patent retaliation**: under its section 5.2, a party that brings a
>   patent infringement claim alleging that a Contributor Version infringes — other than a
>   declaratory judgment action, counter-claim or cross-claim — loses the section 2.1 grants
>   of every contributor ([text](https://www.mozilla.org/en-US/MPL/2.0/)). Section 8.2 explains that the absence of retaliation
>   *"follows from the structure of this Dedication rather than from a policy preference expressed here"*. *(2026-11-29: matched to the ACD-1.4 text.)*
> - **EUPL-1.2** is a copyleft licence published in the official EU languages, all equally
>   authentic, with a compatibility list for other copyleft licences. Its multilingual design
>   is a genuinely good idea and Section 16.4 borrows the spirit — translations may circulate
>   under the same name if identified as translations and stating that the English text prevails — but Section 15.4 keeps English authoritative rather than making
>   every language equally binding. That chooses one authoritative text for the scope
>   of the grants, exclusions and disclaimers. Having no recipient conditions does not
>   make a translation dispute harmless or allow a translation to enlarge those grants.
>
> **What ACD-1.4 gives up by not being copyleft:** a downstream user may take the work,
> improve it, and share nothing back. That is a real cost, and the text accepts it openly:
> under Section 4.5, You may distribute the Work, and any adaptation of it, under terms *"that
> are incompatible with this Dedication"*.

**2026-11-30 訂正**: 旧答えは、機械は条件を受諾できずモデルはソースを配れないことを理由にしていた。ACD の §1.6 は運用者と委託者にも許諾を与え、GPL-3.0 も個人・組織を licensee としている。学習を行うことだけで全ての copyleft 条件が発動する、または運用者が遵守できない、とは本文から言えない。対象物・行為・主体を分けたうえで、ACD が受領者に条件を課さないという差を述べる。

**なぜこう答えるか**: copyleft 支持者に対して「条件は悪」と言うと議論が価値観の衝突になる。**「あなたの選択が誤りだとは言っていない。この作品には合わないだけだ」**と述べ、**失うもの（還元されない）を自分から認める**のが唯一噛み合う形である。EUPL の多言語設計を褒めているのは追従ではなく、§16.4 が実際にその方向を採っているからである。

---

## 3. AI 用途制限系（RAIL / OpenRAIL / Llama / Gemma / BigScience）

**ここが最も誤読されやすい。** 近年「AI に言及するライセンス」の大半は**制限**であり、レビュアはその前提で読み始める。

> **English:**
>
> ACD-1.4 points in the opposite direction from the licences in this section. The surface
> similarity ("a licence that talks about machine learning") hides an inversion: they name
> machine learning in order to limit it, and ACD-1.4 names it in order to permit it.
>
> - **RAIL / OpenRAIL** licences impose **use-based restrictions**: enumerated behavioural
>   prohibitions that flow down to derivatives. Whatever their merits, they are not
>   OSD-conformant, because OSD 6 forbids discrimination against fields of endeavour.
> - **Llama 3.3 Community License** incorporates an acceptable-use policy (section 1.b.iv).
>   Its section 2 tests the licensee's and its affiliates' products or services against
>   700 million monthly active users in the calendar month preceding that version's release
>   date, 6 December 2024. Above that threshold, the licensee must request permission from
>   Meta, which may grant it at its sole discretion; the agreement grants no exercisable rights
>   until Meta expressly does so. Section 1.b.ii excepts recipients of an integrated end-user
>   product from section 2 ([versioned text](https://github.com/meta-llama/llama-models/blob/main/models/llama3_3/LICENSE)).
>   This is a version-specific eligibility restriction, not a rolling threshold at which
>   every later user must negotiate. It remains a material contrast with ACD's absence of
>   a recipient-size condition.
> - **BigScience BLOOM RAIL** likewise enumerates prohibited uses.
>
> ACD-1.4 has **no** enumerated prohibitions, no acceptable-use policy, and no scale
> threshold.
>
> - Section 6.1 permits Computational Use *"for any purpose, whether or not commercial"*, so far
>   as the Covered Rights of the Dedicator and the patent claims Section 8 reaches are concerned.
> - Section 4.3 excludes conditions *"on field of use"*,
>   *"on the identity, character, size, revenue, or purpose of the user"*, and
>   *"on the scale of use or the number of users served"*.
> - Under Section 5.2(b) the Dedicator also promises not to add an obligation in respect of the
>   Work by *"acceptable-use policy"* or other collateral means. That is the route the Llama
>   licence above uses. The end of Section 5.2 leaves out the Dedicator's own other material,
>   and a service that provides no copy of the Work.
>
> **What the record shows OSI and its reviewers object to is the restriction, not the
> subject.**
>
> - On Llama 3.x, an article of 2025-02-18 on OSI's blog, in its category *OSI opinion*, says that the licence
>   [*"Fails at the Open Source Definition point 5, discriminates against users"*](rounds/2026-12-23-osi-blog-2025-02-18-metas-llama-license-still-not-open-source-snapshot.txt#L20)
>   and [*"Fails at the Open Source Definition point 6, restricts fields of endeavour"*](rounds/2026-12-23-osi-blog-2025-02-18-metas-llama-license-still-not-open-source-snapshot.txt#L21).
> - The *Restricted Artificial Intelligence License* was submitted on 2023-04-17 and withdrawn
>   four days later. It shares the letters RAIL with the family above and is a different text.
>   Carlo Piana replied that its main intent is to restrict certain uses, users and fields of
>   endeavour, and that in their reading this is against OSD 5 and 6 (their words are in
>   [`PEER-REVIEW-WATCH.md`](PEER-REVIEW-WATCH.md)).
> - The Board minutes of 2025-07-18 speak of what OSI will do
>   [*"When licenses aimed at AI/ML projects are approved"*](rounds/2026-09-13-osi-board-meeting-minutes-2025-06-to-2026-06.txt#L21),
>   so the subject alone is not a bar.
>
> **What this does not show.**
>
> - No licence made for machine learning was on OSI's approved list when it was last checked
>   ([against #33](ACD-1.0.against.md)). The minutes expect such approvals; they do not say on
>   what terms.
> - The Llama article is an opinion about a licence that was never submitted, and the 2023
>   reply is one reviewer's.
> - Having no condition answers OSD 5 and 6. It does not answer whether a new text is needed
>   (B10), or the reading of OSD 2 in [against #355](ACD-1.0.against-2.md).
> - ACD-1.4 is not permission for everything. Section 11.4 says that it grants none under data
>   protection law, under rights of privacy, publicity, or personality, or under rights held by
>   others, so a particular use can still need someone else's permission. That is a limit of
>   what the Dedicator can give, and not a condition on You.

**なぜこう答えるか**: **表面の類似（AI に言及する）が反転を隠している**。この誤読は放置すると OSD 6 の議論全体を汚染するので、§3 の OSD 逐条でも先回りしているが、族比較としても独立に置く。「その直感は正しいが、この文書には当てはまらない」と述べるのが最短。**2026-12-26**: 直感が正しいことは我々の言い分だけで述べていたので、OSI の記事・審査での返信・理事会の議事録を並べた。前の 2 つが退けたのは制限であって、機械学習を名指すことではない。議事録は、AI 向けのライセンスが承認されることを前提に書いている。一人称と 1.0 の語は外した。逆側（承認された例が無いこと・条件が無いことは OSD 5 と 6 にしか答えないこと）は、英語の側に置いた —— 審査者が読むのはそちらである。

### 制限つきのモデルを自分の素材で調整し、できた重みに ACD を当てたら、受け手は自由に使えるのか（2026-12-31 追加）

> **English (ACD-1.4):**
>
> **No, not on the strength of the ACD notice alone.** The notice gives what the person who
> tuned the model holds. The terms on the base model stay. If those terms restrict users or
> fields of use, the whole model is not open source, whatever the label says. Approval of ACD
> would not change that: OSI approves a licence, not each thing it is put on.
>
> Take Llama 3.3 as the base, and a tuned model published as one file of merged weights.
>
> | Question | Answer |
> |---|---|
> | What does the base licence ask? | Whoever distributes the Llama Materials, a derivative work, or another model that contains them must [*"provide a copy of this Agreement with any such Llama Materials"*](rounds/2026-12-30-restricted-base-model-llama-3-3-and-licence-drift-preprints-snapshot.txt#L19-L19). A model made or tuned with them must carry [*"“Llama” at the beginning of any such AI model name."*](rounds/2026-12-30-restricted-base-model-llama-3-3-and-licence-drift-preprints-snapshot.txt#L22-L22) Its acceptable-use policy is [*"incorporated by reference into this Agreement"*](rounds/2026-12-30-restricted-base-model-llama-3-3-and-licence-drift-preprints-snapshot.txt#L24-L24). |
> | What does ACD-1.4 give on top? | The tuner's own rights, if there are any: the Llama licence leaves the tuner [*"the owner of such derivative works and modifications"*](rounds/2026-12-30-restricted-base-model-llama-3-3-and-licence-drift-preprints-snapshot.txt#L26-L26), as between the two of them. Section 2.7 says that ACD-1.4 reaches only rights the Dedicator holds and does not affect another person's. |
> | Can a recipient separate the two? | Not in merged weights. Every number may owe something to both. An adapter file that is published apart, or the tuning data and code, can be separated. |
> | Does the text make the tuner say that the base is restricted? | **No, and this is a weak point.** The promise in Section 2.6 to identify material covers what somebody submitted under other terms, or what Section 1.9 excludes. As we read it, a base model that the Dedicator took in is neither. |
> | Does the notice mislead? | **It can.** The form in Section 16.1 says *"No rights in this work are reserved and no conditions are imposed in respect of it"*. Put on merged weights, a reader may take that for the whole file. Section 13.2 gives no warranty that use infringes nobody's rights, so the loss falls on the reader. |
> | Would the tuner break Section 5.2(b) by passing on the Llama terms? | **Not by enclosing them, as we read it.** The Dedicator promises not to *"impose"* an obligation in respect of the Work, and these come from Meta. A model page on which the tuner requires them of users in the tuner's own name is closer to the line. |
>
> **What a tuner should do.** Put ACD on the part that is theirs, and say what is not. For example:
> *"The adapter weights and training scripts in this repository are released under ACD-1.4. The
> base model is not; it stays under the Llama 3.3 Community License."* A notice applies ACD to the material that
> it identifies (Section 16.2). If the weights are merged, do not present the file as an ACD release.
> The naming rule above follows the tuner even for an adapter, because it binds whoever used the Llama Materials.
> Where the base model is under MIT or Apache-2.0, merged weights can be passed on, with that licence's notices kept.
>
> **This is not special to ACD.** A preprint of 2025 that compared models with the software that uses them
> found [*"35.5% of model-to-application transitions eliminate restrictive license clauses"*](rounds/2026-12-30-restricted-base-model-llama-3-3-and-licence-drift-preprints-snapshot.txt#L29-L29).
> Another, of 2026, warns that [*"Practitioners cannot assume permissive labels confer the rights they claim:"*](rounds/2026-12-30-restricted-base-model-llama-3-3-and-licence-drift-preprints-snapshot.txt#L33-L33)
> MIT put on the same weights has the same gap.
>
> **What counts against us.** ACD-1.4 is written for works that are meant to be learned from, so tuned models are where people
> will want to use it. Its notice is more emphatic than MIT's, which makes a wrong label more
> misleading. Nothing in the text warns the tuner. And whether weights carry any right at all is open (Section 9.2);
> if they carry none, the base licence binds as a contract at most, and a person who never agreed to it may be freer
> than this answer says. We have read one base licence, in extracts, and the two preprints in their
> abstracts only. No lawyer has checked this.

**なぜこう答えるか**: 上の節は「ACD は制限の側ではない」と述べるだけで、制限の側のモデルから作った物に ACD を付けた場合に答えていなかった。モデルに使うと名乗る本文で、いちばん起きやすい誤用である。「承認しても中身は開かれない」と先に言う。
**逆側**: §2.6 と §16.1 の弱い所を自分から見せる。次版で、献呈者が自分で入れた他人の素材も名指す約束へ広げるか、通知の文を「私の権利は」に絞るかは、5 人の判断に残す。

---

## 4. Source-available 系（BUSL / SSPL / Elastic / PolyForm）

> **English:**
>
> These are not comparable. They are listed only because the phrase "not a standard
> licence" sometimes pulls them into the conversation.
>
> **BUSL-1.1** permits non-production use, and production use only as far as the licensor's
> Additional Use Grant allows; each version converts to the Change License on the Change Date or
> four years after its first public distribution under BUSL, whichever comes first
> ([text](https://mariadb.com/bsl11/)). **SSPL** requires, once the program's functionality is
> offered to third parties as a service, the source of every program used to provide that
> service — management, interface, monitoring, backup, storage and hosting software included —
> to be offered to everyone at no charge under the SSPL (section 13;
> [text](https://www.mongodb.com/legal/licensing/server-side-public-license)). **Elastic
> License 2.0** forbids providing the software to third parties as a hosted or managed service
> that gives users access to any substantial set of its features or functionality
> ([text](https://www.elastic.co/licensing/elastic-license)). **PolyForm** is a family of
> deliberately non-open licences.
>
> Every one of them adds restrictions relative to a permissive licence. ACD-1.4 goes the
> other way: it has no condition in respect of the Work (Section 10.1, which excepts Your
> capacity as a Dedicator), no termination (Section 10.4), and no field-of-use limit
> (Section 4.3). What it shares with them is being non-standard.

**なぜこう答えるか**: 「独自ライセンス」という語が source-available 系を連想させることがある。**方向が正反対である**ことを一度言えば済むので、短く置く。

---

## 5. データ系（ODbL / CDLA / PDDL / CC-BY-SA）

> **English:**
>
> The Work here is not only software (Section 1.3 includes data, metadata and audiovisual
> material), so data licences are a fair comparison.
>
> - **ODbL-1.0** is share-alike for databases: a Derivative Database that is Publicly Used — and it
>   is, if a Produced Work made from it is — must be only under ODbL, a later version similar
>   in spirit, or a compatible licence (section 4.4). Internal use within an organisation is
>   not public, and a Produced Work is not itself a Derivative Database (section 4.5).
>   That distinction does not make publicly used outputs condition-free: section 4.3 requires
>   an associated notice identifying the database source and its ODbL availability when a
>   Produced Work is Publicly Used. Section 2.4 also leaves rights in individual contents,
>   other than Database Rights or in contract, outside the grant
>   ([text](https://opendatacommons.org/licenses/odbl/1-0/)). Compare both that scope and those
>   conditions with ACD's own-rights limit (§2.7), result provision (§6.4) and absence of a
>   notice requirement (§10.2); a Produced Work is not automatically free of every obligation.
> - **CDLA-Permissive-2.0** is close in spirit — permissive, data-oriented. Its condition on
>   sharing is that the text of the agreement be made available with the Data, modified or not
>   (section 2.1), and it imposes no restriction or obligation on Results (section 3.1), which it
>   defines to include machine learning models (section 5.4)
>   ([text](https://cdla.dev/permissive-2-0/)). It is silent on patents and on TDM reservation.
>   *(2026-11-30: this passage also said it was silent on machine-generated material; sections
>   3.1 and 5.4 speak to the outcomes of computational analysis, so that was withdrawn.)* **CDLA-Sharing** adds a
>   share-alike condition.
> - **PDDL-1.0** is a dedication for databases, their contents, or both, as identified by the
>   rightsholder. Its scope needs to be compared as well as its patent exclusion: the
>   subsection headed "Rights not covered" expressly excludes computer programs used to make
>   or operate the database, as well as patents and trademarks
>   ([text](https://opendatacommons.org/licenses/pddl/1-0/), section 2). PDDL can therefore be a
>   close alternative for a dataset without supplying the same instrument for its database
>   software. ACD's Work definition includes software (§1.3); its patent grant is separate
>   (§8). PDDL does not expressly address TDM reservation signals.
> - **CC-BY-SA-4.0** conditions sharing on attribution (section 3(a)) and, for Adapted Material
>   You share, on applying a Creative Commons licence with the same License Elements, this
>   version or later, or a BY-SA Compatible License (section 3(b))
>   ([text](https://creativecommons.org/licenses/by-sa/4.0/legalcode.en)).
>
> Section 7 exists precisely because the sui generis database right is a *different* right
> with its own vocabulary (extraction, re-utilisation). A licence that covers copyright and
> is silent on the database right leaves a European user unsure whether systematic extraction
> is permitted.

**なぜこう答えるか**: Work がソフトウェアに限られないので、**データ族を無視すると「そこは考えていない」と見なされる**。§7 の存在理由がそのまま答えになる。
