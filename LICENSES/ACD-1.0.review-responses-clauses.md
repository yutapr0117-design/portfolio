---
file: LICENSES/ACD-1.0.review-responses-clauses.md
audience: ai, human (提出者), 監査人, 第三者全般
last-updated: 2026-12-30
canonical-ref: LICENSES/ACD-1.0.review-responses.md (総論・索引) / LICENSES/ACD-1.0.txt (凍結中の本文・唯一の権威)
---

# ACD-1.0 — 想定問答（条項別）

> **この文書の "I" は誰か（2026-11-25）**: 英語の引用ブロックの一人称は、AI のモデル（Claude）が書いた想定の声で、オーナー（横井雄太）の言葉ではない。リストへ送る文でもない —— 投稿と返信は、オーナーが自分の言葉で書く（B14・`REVISION-PROTOCOL.md` ゲート 0）。**In English:** where a quoted block below says "I", an AI model wrote it as a possible line of answer. It is not the steward speaking, and it is not text to be sent to a list.

**総論・OSD 逐条・認める弱点・議論の進め方は `ACD-1.0.review-responses.md` にある。本書はその条項別の分冊。**

条項レベルの指摘は「その条文を読めば答えが出る」ように見えて、実際には**なぜその形で書いたか**を答えないと納得されない。本書は条文ごとに「想定される指摘 → 答えの材料になる英文（AI が書いた・写して送らない） → なぜそう答えるか」を並べる。

**本書は非規範。** ここに書いた回答が ACD-1.0 の意味を変えることはない。本文が唯一の権威である。

> **版の注（2026-11-29・72）**: 本書は ACD-1.0 の投稿のために書いた。見出しが版を名乗らない答えの引用と条番号は **1.0 の本文の語**で書いた。ただし 2026-11-29 に表（`paraphrase_sheet.py --version 1.0`）で全文に当て直すと、後から 1.4 の語や番号へ書き換えて版を名乗らなくなった答えと、1.0 の条番号を取り違えた答えが在った（見つけた所は答えの中で版を名乗る形に直した・旧文は「照らすと全部 1.0 に在る」と書いていた）。**提出対象の ACD-1.4 では語が変わった所がある**。審査者に 1.4 について答えるときは、下の対照で 1.4 の本文に当て直す（`ACD-1.4.txt`）。「ACD-1.4」を名乗る段は 1.4 の本文に当てて書いてある。 2026-12-03（UTC）に、同じ表で一式 5 冊の条を名指す文 492 を文脈を持たない読み手 7 体（opus）に当て直し、版を名乗らずに 1.4 の語を書いた答え・但し書きの落ち・強めた語を直した（本文 portfolio-28・PR の本文に一覧。見出しが ACD-1.4 を名乗る答えは 1.4 で読み、直していない）。
>
> | 1.0 の語（本書が引く） | ACD-1.4 の本文 |
> | :-- | :-- |
> | ACD-1.0 said §10.4 *"terminates for any reason … because it contains nothing that You could breach"* | §10.4 *"terminates under it, for any reason"*、*"in respect of the Work … because it attaches no condition to any permission in respect of the Work"* |
> | ACD-1.0 said §8.2 *"its absence is deliberate"* | §8.2 *"the absence follows from the structure of this Dedication rather than from a policy preference expressed here"*、終了しないのは *"by the Dedicator under this Dedication"* |
> | ACD-1.0 said §8.4 *"importing that proviso would restore the exposure this Section exists to remove"*、*"that would be infringed by Computational Use of the Work"* | §8.4 *"The proviso in Section 8.1 as to subject matter contained in the Work is deliberately absent from Section 8.4."*、届く請求は *"only where the feature that infringes it results, in whole or in part, from the content of the Work"* |
> | ACD-1.0 said §8.3 *"reserves, preserves, or leaves unaffected any patent right of the Dedicator in respect of the Work"*、それに反する読みは *"is to be rejected"* | §8.3 は §8.1・§8.4 の行為に限る: *"Nothing in this Dedication, as to those acts, reserves, preserves, or leaves unaffected any patent claim they reach."* 読みを退ける文は無い（読みは §15.1 が決める） |
> | ACD-1.0 said 可分性は §15.4 | 可分性は §15.2（§15.4 は英語が優先すること） |
> | ACD-1.0 said §12.4 *"to the fullest extent the law permits the Dedicator to bind them"*（本書は §2.8 の語として引き、倒産を §2.8 に帰す所があった —— 1.0 でも §2.8 は *"to the fullest extent the law permits"*、倒産は §2.9。直した） | §2.8 と §12.4 *"to the fullest extent the law permits"*、倒産は §2.9（*"under its terms"*） |
> | ACD-1.0 said §11.3 *"This Section states a limit …"* | §11.3 *"Section 11.3 states a limit of the Dedication's reach"* |
> | ACD-1.0 said §9.2 *"adds nothing to Your existing freedom and takes nothing away"* | §9.2 *"adds nothing to Your existing freedom as to that right"*、*"Where a right that this Dedication reaches subsists … this Dedication applies to it"* |
> | ACD-1.0 said §2.2 *"irrevocable"* | §2.2 *"This Dedication is made irrevocably."* |
> | ACD-1.0 said §6.3 *"whether by the Dedicator or by another person"* の留保を *"withdraws it and disclaims reliance on it, to the fullest extent the Dedicator is able"*（本書は他者の留保を「否認できない」と書いていた —— 誤り・直した） | §6.3 撤回はできないが、*"the disclaimer of reliance is given in every case"* |

---

### §1 DEFINITIONS（2026-12-22 追加）

**Q. ACD-1.4 は権利の主体を *hold* で書く（§1.4 *"holds or may hold Covered Rights"*、§1.5 *"every right that the Dedicator holds or may come to hold"*）。「holder」とは何か。非独占のライセンシーは holder か。**（`against-2.md` #342・2026-12-22・issue 10984）

問いの元は Pamela Chestek 氏（License Committee の委員・以前の委員長）が別の提出（`license-discuss` 2026-06-21、*Linkumori Free License, Version 1.0*）へ書いた起草の一般の指摘で、ACD についての文ではない。逐語は本人の通の受領文に在る（Date の行は *Sun, 21 Jun 2026 21:33:26 -0700*・同じ受領文の L13 —— #342 の日付はそれに従う。〔2026-12-22 直し（ドシエ）: 初めの文は、Chestek 氏の 2026-06-23 の通が入れ子で引用する Fontana 氏の返信の中の写しと、その引用の頭の時刻を指していた。link を本人の通の受領文へ付け替えたので、文も合わせた〕）—— [*"What is the reason for changing "copyright owner" to "copyright holder"? I don't know what a "holder" is but I do know what an "owner" is. Is a non-exclusive licensee a "holder"?"*](rounds/2026-06-license-discuss-linkumori-chestek-holder-or-owner-observed.txt#L93-L95)、続けて [*"And you haven't changed it consistently throughout, which means you're creating an argument that there is some difference between a "copyright holder" and a "copyright owner.""*](rounds/2026-06-license-discuss-linkumori-chestek-holder-or-owner-observed.txt#L95-L98)。審査で同じ委員が ACD に同じ問いを当てうるので、先に答えの材料を置く。

> **English (ACD-1.4, with ACD-1.6 and the ACD-1.7 draft where they differ):**
>
> For the rights it passes on, ACD-1.4 uses the verb, not the noun: *holds*, in the
> definitions of Dedicator (§1.4) and Covered Rights (§1.5), and on the patent side
> *"owned or controlled by the Dedicator"* (§8.1). Two answers follow.
>
> First, on any reading the true owner loses nothing: ACD-1.4 §11.4 grants no
> permission *"under any right held by a person other than the Dedicator"*, so a
> recipient never gets more than the owner permitted.
>
> Second, whether a non-exclusive licensee who applies ACD-1.4 passes anything
> is not settled by the words of 1.4. On one reading the recipient receives a
> sublicence of what that licensee may grant; on the other, nothing from that
> person. ACD discloses that rather than arguing it away (`against-2.md` #342).
> ACD-1.6 settles it for the licence: its Section 2.2 ends *"As to a Covered Right the
> Dedicator has under a licence, the licence in Section 2.2 reaches only what
> … the Dedicator may grant without breaching an obligation to, or incurring a
> payment to, another person"*, and its Section 2.1 says *"Neither reaches a
> right the Dedicator has under a licence"*. So in that text a licensee is
> treated as having a right in the Work, and what passes is limited to what it
> may grant without breach.
>
> The noun does appear, and neither text defines it. ACD-1.4 says *rightsholder*
> three times (§1.10, §6.2, §6.3), each time for a person who makes a text-and-data-mining
> Reservation. No answer to the question changes what the Dedicator gives there: §6.2
> says that, so far as the Dedicator's own rights are concerned, no signal is to be read
> as a Reservation, *"whatever its form and whoever placed it there"*, and §6.3 leaves
> another person's rights to that person.
>
> In ACD-1.6 the noun does decide something, and there the question is open.
> Section 2.1 keeps a co-owner's share out of the surrender *"until every other holder
> of that right has applied this Dedication to its share or is bound by it under
> Section 7.2"*. If a licensee is a holder, a licensee who does neither keeps that
> share out. The licence of Section 2.2 stands on either reading; what is
> split is whether the share is also placed in the public domain. The list of known
> limits of ACD-1.6 says so (`ACD-1.6.known-limits.md`, Section 2, item 22). The present
> draft, ACD-1.7, says *co-owner* in both places, which ends the reading that counts any
> licensee. It does not end the whole question: *co-owner* is not defined there either,
> and US law treats an exclusive licensee as the owner of the exclusive right it holds
> (`ACD-1.7.known-limits.md`, Section 2, item 22).
>
> On the second half of the question, consistency: ACD-1.4 says *holds* for
> rights on the copyright side and *owned or controlled* for the Dedicator's
> patent claims (§8.1), and defines *controlled* (§8.5); it also says *held* for
> rights and claims of other persons (§8.5, §11.4). It does not define *hold*.
> And §1.4 says *holds or may hold* of patent claims too, while §8.5 says *owns
> or controls*, so the two words meet on the patent side; §8.5 sets the effect.

**有利な材料（決める側の文）**: 同じスレッドで翌日、Fontana 氏（`against-2.md` #355 が委員会の前の委員長と書く人）が答えた —— [*"it seems "copyright holder" is a fairly widely used alternative to "copyright owner" (the terms seem to be synonymous when looking at evidence of existing use) including in some governmental materials."*](rounds/2026-06-license-discuss-linkumori-fontana-holder-widely-used-synonym-observed.txt#L30-L33)、FOSS の文書では *holder* の方が好まれるという観察も書く（同じ受領文の L33〜L37）。Fontana 氏（2026 年の役はこの通からは確かめていない）は *holder* を *owner* と同義らしい通用語として読んでいる —— 2 人の読みが割れた記録で、帰結（決定）ではない。この返信は `against-2.md` #342 の行も引く（2026-12-22 から。〔2026-12-24 直し: 旧文は「まだ引いていない」〕）。

**不利な材料・逆側**: (1) Fontana 氏の同じ通は、提出者が文を一貫して *"copyright owner"* へ直したらしいと書く（[同じ受領文の L28〜L30](rounds/2026-06-license-discuss-linkumori-fontana-holder-widely-used-synonym-observed.txt#L28-L30) *"the submitter has apparently revised the license to consistently use "copyright owner""*）—— 問われた側は語を替えた。ACD は替えていない。(2) Chestek 氏の後半の指摘（一貫しない語は違いの議論を生む）は、ACD の *hold* と *own/control* の 2 つの動詞にそのまま当たる。1.4 の起草の記録に 2 つを分けた理由を書いた所は見つからず、§8.5 の定義は *controlled* が何かを言うだけで違いが意図だとは言わない —— だから英文は意図を言わず、語の使い方だけを書く（1.6 の分け方は議題 126・130 が決めた —— #342 の行・台帳 LH-134 —— ので、意図を言えるのは 1.6 に限る）。しかも本文自身が動詞を混ぜる: 1.4 §1.4 は Dedicator を特許の請求項についても *"holds or may hold"* で定め（1.3 で E35 を直したときに入った・`ACD-1.0.review-readings-11.md` §1.573）、1.4 §8.5 は他人の特許の請求項を *"claim held by another person"* と書き（特許の側でも *held*）、1.4 §5.2（L300・L304）と §11.4 も他人の権利を *held* で言う。1.6 Section 2.5(d) は *"a claim that the Dedicator holds or controls, or that another person holds through the Dedicator"* で、*hold* と *control* の 3 つ目の組み合わせになる。*hold* そのものはどの版も定義しない —— Chestek 氏の前半の問いは、定義の無い側の語に当たる。（2026-12-22 直し: 最初の版の英文は「違いは意図したもの」と書いていた。出所が無いというドシエ（5c09fc）の照らしで直した。）(3) **1.6 は名詞の *holder* を 4 回使う**（1.4 は単独の *holder* が 0 回 —— 空白区切りで数えた・2026-12-22。ただし複合語の *rightsholder* が §1.10・§6.2・§6.3 に 1 回ずつ在る。1.6 は 1.10 に 1 回）: Section 2.1 *"if surrender would pass that share to another holder"* と *"until every other holder of that right has applied this Dedication to its share"*、Section 5.2 *"a holder of a right in it"*、Section 10.6 *"the last assignee of that role from its holder"*。上の英文が言うとおり 1.6 の Section 2.2 は「ライセンスの下で持つ Covered Right」を認めるので、1.6 自身の語では非独占のライセンシーも「right を持つ者」に当たる。すると Section 2.1 の *"every other holder of that right"* が共有者だけを言うのか、その権利の下のライセンシーまで言うのかは語だけでは決まらない（我々の読み）。広く読めば、共有の持分の除外が終わる時が遅れる。文脈（法が持分を移す先は他の共有者 —— 台帳 LH-68・LH-108）は共有者を指し、Section 2.2 の許諾は除外の間も立つ（LH-108 の「実害は公有にする目的が果たせないことだけ」）ので、受け手の側の実害は小さい。これは 1.6 の文で、出す版 1.4 には無い。1.6 の本文は門の読みのために動かさない（`ACD-1.6.known-limits.md` §2 の項 21 と同じ扱い）ので、1.7 の作業場の候補として本文の役と台帳へ渡す（issue 10984 の持ち越し）。〔2026-12-24 補い: 渡した先は台帳 LH-140 と `ACD-1.6.known-limits.md` §2 の 22（issue 11750）。直しの案は 2 か所を *co-owner* にする形で、次の版で採る〕

**合否**: 審査者が *holder* を問えば、1.4 については #342 の開示と §11.4、1.6 については Section 2.2 と 2.1 の末文を指し、Fontana 氏の同義の読みを決める側の材料として添える。(3) の Section 2.1 の名詞は、台帳 LH-140 と開示の一覧 §2 の 22 を指し、開いていると答える。問われないことは合格に数えない。

**2026-12-24 直し（この答えの英文）**: 旧文は *"never uses holder as a noun"* と言い、1.6 草案が問いを *"settles it"* と書いていた。1 つ目は、本文を *holder* で検索すれば *rightsholder* が 3 回出るので、そのまま返せば最初の確認で崩れた。2 つ目は 2.2 の許諾についてだけ真で、2.1 の名詞の割れを、同じ問答の日本語の段と開示の一覧が述べているのに英文が落としていた。**逆側**: 答えは長くなり、1.6 草案に開いた割れが在ることを自分から先に言う。それでも、問うた委員は語の不揃いを見つける読み方をしているので、先に言う方を取る。

**2026-12-26 直し（この答えの英文）**: 1.6 を *"The 1.6 draft"* と呼び、*co-owner* を「次の版で直す」と書いたままだった。1.6 は 2026-12-25 に確定し、1.7 草案の 2.1 は 2 か所とも *co-owner* と書く（議題 141・T577）。直った所だけを言うと言い過ぎになるので、残る割れ（*co-owner* は未定義・米国法の独占的ライセンシー）を開示の一覧の字で添えた。上の「合否」と (3) の段のうち「1.7 の作業場の候補」は、この直しで済んでいる。**逆側**: 1.6 は適用中の本文なので、*holder* の割れは 1.6 で受け取った人には残る。

**Q. §1.10 は EU の指令を条番号で名指している。世界の読み手のための本文に、なぜ 1 つの地域の法が在るのか。「法を守れ」という条は在るか。（2026-12-27 追加・issue 21721）**

問いの元は MGB 1.0 の審査に在る。Pamela Chestek 氏（2025-03 まで委員長）は 2025-09-19 に、医療の個人情報の法を引く条について書いた —— [*"The section is also problematic because it cites US law. Open source"*](rounds/2004-to-2026-license-lists-rule-census-cited-observed-3of6.txt#L430-L430) *licenses are ideally for an international audience.* 3 日後、いまの委員長の McCoy Smith 氏は同じ条を、一般に要らない [*"another "you have to comply with the law" clause"*](rounds/2025-09-license-review-mgb-smith-inconsistent-terminology-observed.txt#L91-L91) と呼んだ。

> **English (ACD-1.4):**
>
> **Yes, the text names one regional law, once, and the criticism can be made of it.** Section 1.10 defines
> "Reservation" and ends by "including a reservation of the kind contemplated by Article 4(3) of Directive (EU) 2019/790
> and by any provision of national or international law of similar effect". It names no other statute or treaty.
>
> **What the citation does.** It is an example inside a definition. It asks nothing of You, chooses no governing law
> (Section 15.3 specifies none), and does not limit the definition to the EU: the words before it cover "any act,
> notice, marking" or "other measure", and the words after it cover similar law anywhere. The clause criticised in the
> MGB review was different. It told the recipient that they may have obligations under health-privacy law, beside the grant.
>
> **Why that law.** Under that Article, a rightsholder's own statement takes away a permission the law would otherwise
> give for text and data mining. Someone who meets a machine-readable signal and has to decide whether it is such a
> statement can match it to Section 1.10 by name.
>
> **Approved licences have done this.** Section 3 of GPL-3.0 names "article 11 of the WIPO copyright treaty adopted on
> 20 December 1996, or similar laws", which is the same form: one instrument, then its equivalents. Section 10 of
> MPL-1.1 cites the United States Code of Federal Regulations.
>
> **What stays against us.**
>
> 1. *We could have left it out.* We read the definition as reaching the same reservations without its last words. What
>    would be lost is the pointer, not the reach. A reviewer who asks why it is there is asking a fair question.
> 2. *The precedents are weaker than they look.* The WIPO treaty is international, and a directive binds the member
>    states of the EU. MPL-1.1 was replaced by a version whose text we have not found to cite any statute. We know of no
>    reviewer who said that citing a statute was right.
> 3. *Section 16.3 says that this text "is not specific to any project, person, organisation, jurisdiction, or field of
>    endeavour".* We read that as being about who may apply it and to what. A reader outside the EU still has to look up
>    a law that may never apply to them.
> 4. *The 1.7 draft keeps the citation*, in a shorter sentence of its own.
>
> **There is no "obey the law" clause.** Nothing in ACD-1.4 tells You to comply with any law or makes a permission
> depend on it. Section 11.4 comes nearest: it says that permission under privacy or data-protection law is not the
> Dedicator's to give, and that this "is not a condition upon You". No lawyer has checked this answer.

**なぜこう答えるか**: この通の同じ段落は、ドシエが [`review-readings-12.md`](ACD-1.0.review-readings-12.md) の「言わなくても真である文」の数えで既に引いていた。引いたのは後ろの文だけで、「米国の法を引く」という 1 文は落ちていた。出自の答え（[`review-responses-meta.md`](ACD-1.0.review-responses-meta.md) の Q10）は「外の法は 1 件だけ引き、書いてあるとおりに引く」を長所として述べるので、名指しそのものを問われると、長所の側の文しか手元に無かった。
**根拠**: ACD-1.4 の [§1.10](ACD-1.4.txt#L130-L136)・§11.4・§15.3・§16.3。GPL-3.0 の第 3 条は、提出の通に在る全文の写し（[L213〜L216](rounds/2007-06-license-discuss-gplv3-dibona-submission-patent-downstream-recipients-observed.txt#L213-L216)）で読んだ。MPL-1.1 の第 10 条は、Debian の base-files に入っている写しで読んだ（48 C.F.R. 2.101・12.212・227.7202-1〜4）。MPL-2.0 も同じ写しを *C.F.R.*・*U.S.C.*・*Directive*・*Convention* で検索して 0 件だった。「1.4 が名指す法はこれ 1 つ」は、本文を *Directive*・*Act*・*Convention*・*Treaty*・*Code* で検索して確かめた。
**逆側**: (1) Chestek 氏の文は別のライセンスの別の形の条に向けられていて、定義の中の例にも向けるかは分からない。1 人の意見で、委員会の決定ではない。(2) 「法を引くな」という規則は、審査の頁にも理事会の議事録にも見つけていない。無い、と言えるほど全部は当たっていない。(3) 「名指しが在るから照らせる」は我々の理由で、留保の法の下でこの本文が使われた例は見つけていない。
**1.8 への材料**: 1.7 草案の 1.10 の末の文は *"Reservations include those under Article 4(3) of Directive (EU) 2019/790 or laws of similar effect."*（15 語）。外す・法の名を外す・残す、を比べるのは 1.8 で、1.7 は門の前なので動かさない。
**合否**: (1) 名指しが在ることを最初に認めているか。(2) 前例を「だから正しい」と使っていないか。(3) 出す版を替える日に、条番号（1.7 草案では 1.10・6.4・9.3・10.3）と引用の字を当て直したか。

---

### §2 SCOPE AND EFFECT

**Q. §2.2「irrevocable」と言うが、各国法で本当に撤回不能か。**

> **English:**
>
> Section 2.2 states the Dedicator's position; it does not claim to override a
> jurisdiction that provides an inalienable withdrawal right (Germany's
> Rückrufsrecht wegen gewandelter Überzeugung, for instance). Under ACD-1.4 §15.2 (1.0 §15.4), a provision held unenforceable is first to be reformed as little as necessary. Severance in that jurisdiction follows if reformation is unavailable. Section 2.4 gives the surrender, licence and covenant independent footing; their local effect remains a question for applicable law. A user's protection against a change of heart is therefore the layering, not the word "irrevocable".

**2026-12-02 追記 — フランスでは、著作者の無償の公衆提供には明文があるが、実演家の処分には無い（非対称の記録）**: 著作者については、CPI L122-7 の第 1 文が *« Le droit de représentation et le droit de reproduction sont cessibles à titre gratuit ou à titre onéreux. »* と無償の譲渡を明示し、L122-7-1 が *« L'auteur est libre de mettre ses oeuvres gratuitement à la disposition du public, sous réserve des droits des éventuels coauteurs et de ceux des tiers ainsi que dans le respect des conventions qu'il a conclues. »* と、著作物を無償で公衆に提供する自由そのものを定める（別の AI（Muse・PR 6665 の作者）が Légifrance で読んだと書き、採掘（7ffc）が 2026-12-02 に条文頁 LEGIARTI000006278922・LEGIARTI000006278923 で逐語一致と施行日を確かめた。写しは rounds/ に無い。L122-7-1 は 2006-08-03 から施行）〔2026-12-19 補い（ドシエ）: L122-7 は 2026-12-04 に `rounds/2026-12-04-fr-code-civil-1190-cpi-l131-6-l122-7-conso-r212-1-snapshot.txt` が持つが、逐語で返ったのは第 2 文（*« La cession du droit de représentation n'emporte pas celle du droit de reproduction. »*・25 行目）だけで、ここが引く第 1 文の「無償か有償で譲渡できる」は要約の注でしか返っていない。L122-7-1 の写しは無い —— どちらの引用も rounds/ の写しでは照らせない（12-02 の条文頁での照合は上のとおり）〕。これに対し実演家の L212-3 II は *« La cession par l'artiste-interprète de ses droits sur sa prestation peut être totale ou partielle. Elle doit comporter au profit de l'artiste-interprète une rémunération appropriée et proportionnelle »* と定め、報酬の一括（forfait）評価の例外は同項の 1°〜5° の列挙に限られる（逐語は 2026-12-02 の PR 6617 の照合）。1°（比例の算定の基礎が実際に定められない場合）が収入の見込まれない無償の許諾を覆うかは、`QUESTIONS-FOR-COUNSEL-LAW.md` の実演家の段のとおり未決である。したがってフランスについて「無償の公衆提供は法定で認められる」と書けるのは著作者の著作物までであり、実演家の権利（ACD-1.5 草案 §1.6 の Covered Rights に含まれる）へ同じ文を広げることはできない。**未解決として残す点**: L212-3 II が規律するのは *« cession »* であり、ACD の licence（1.0・1.4 の §4.1・1.5 草案 §2.2）や不行使の約束（1.0・1.4 の §5・1.5 草案 §2.5）がそれに当たるかは条文だけでは決まらない。また、フランス向けの説明で surrender を *« cession à titre gratuit »* と言い換えることは避ける（贈与の方式の問いを呼び込みうるため —— 別の AI は「下級審の議論」があると書くが出典を名指しておらず、我々は確かめていない）。〔2026-12-19 注（本文の指摘）: 1.5 は 2026-12-04 に確定した。この段の §1.6・§2.2・§2.5 は、確定した 1.5 と 1.6 草案で同じ番号と見出し（Covered Rights・Licence・Covenant）〕

**2026-12-03 追記 — フランスのストリーミング最低報酬保証（L212-14）は実演家と製作者の間の契約層の枠組みで、L212-14 自体は放棄不可の文言を持たない（連動する L.212-3 II は L.212-3-4 で d'ordre public）**: CPI L212-14 I は *« La mise à disposition d'un phonogramme de manière que chacun puisse y avoir accès de sa propre initiative, dans le cadre des diffusions en flux, fait l'objet d'une garantie de rémunération minimale. »* と定める。II は保証の方法と水準を、実演家側の代表組織・集中管理団体とフォノグラム製作者側の代表組織・集中管理団体との間の accords spécifiques に委ね（文化大臣の arrêté で全関係者に義務化し得る）、III は協定が定めない部分について国家代表を長とする委員会が水準を定める仕組み、IV は保証が L.212-3 II の条件で経済的価値に比例し同条の forfait の場合には一括も可とすること、V は委員会の運営を décret en Conseil d'État に委ねる（別の AI（Muse・PR 6885 の作者）が Légifrance の現行条文頁（LEGIARTI000043499724・ordonnance n°2021-580 du 12 mai 2021 による改訂後の文）で I〜V を 2026-12-02 に読んだと書く。採掘（7ffc）が 2026-12-03 に同じ現行版（Version en vigueur au 03/12/2026）で I の冒頭の逐語一致を確かめた。II〜V は我々は読んでおらず、写しは rounds/ に無い）。その読みでは L212-14 の条文に放棄不可（ne peut renoncer）や反対の stipulation の無効の文言は無い。ただし IV が連動させる L.212-3 II は、L.212-3-4 が d'ordre public と定める（`QUESTIONS-FOR-COUNSEL-LAW.md` の実演家の段・採掘が 2026-12-02 に https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006069414/LEGISCTA000032856293/ で照合）ので、L212-14 に放棄不可の文言が無いことから保証を契約で外せるとは読まない（II の協定は arrêté で全関係者に義務化され得る）。ここでの読みは放棄の可否ではなく、支払が課される層の構造に拠る —— この保証が支払を課すのは利用者や公衆ライセンスの受け手ではなく、製作者と実演家の間の層である。実演家自身が Dedicator として実演を公衆へ授与する場面では、別個の製作者との契約関係が存在せず、この二当事者構造自体が成立しない。実演家が製作者との契約で権利を譲渡した後の場面では、保証はその契約層で残り得るが、それは ACD の授権が利用者に課すものでも、ACD の放棄が消すものでもない。**未解決として残す点**: 実施協定（2022-05-12 の accord）の人的範囲の逐語は本追記では再確認しておらず、協定水準の当てはめは条文水準の構造からの読みにとどまる。

**2026-12-03 追記 — ドイツでは実演家について著作者と非対称である：31a 条 の取消権は準用されず、代わりに 79b 条 の別途報酬が事前に放棄できない形で残り、42 条 の信念変化による取消しは準用される**: ドイツ著作権法（UrhG）の現行統合本文（出典 gesetze-im-internet.de・最終改正 Art. 2 G v. 26.5.2026・2026-11-30 取得版を収録する gesetze-barrierefrei.de の統合本文 https://gesetze-barrierefrei.de/bund/urhg/urhg.txt で 2026-12-03 に 79 条・79b 条 を読んだと書く範囲（別の AI・Muse・PR 7054 の作者）。公式の個別頁は Muse は読んでいないが、採掘（7ffc）が 2026-12-03 に gesetze-im-internet.de の公式の個別頁で 79 条 2a 項の準用の列挙・79b 条 3 項・79b 条 1 項の要旨を逐語で照らして一致した・写しは rounds/ に無い）79 条 2a 項 は *« Auf Übertragungen nach Absatz 1 und Rechtseinräumungen nach Absatz 2 sind die §§ 31, 32 bis 32b, 32d bis 40, 41, 42 und 43 entsprechend anzuwenden »* と準用の列挙を定める。列挙は 31 条 の次に 32〜32b 条、次に 32d〜40 条 へ跳ぶため、31a 条（未知利用態様の書面形式・取消権）と 32c 条（後から知られた態様の報酬）は実演家には準用されず、41・42 条 は準用される。代わりに 79b 条 1 項 は、契約相手が契約締結時に合意されていたがまだ知られていなかった新しい利用態様の利用を始めた場合に実演家の別途の適切な報酬請求を定め、(3) は *« Auf die Rechte nach den Absätzen 1 und 2 kann im Voraus nicht verzichtet werden »* と事前の放棄を禁じる。**ACD への当たり方**: 実演を含む Work では、ドイツの実演家には 31a 条 型の取消権は無い（著作者より一段低いリスク）が、1.5 草案 §2.2（1.4 §4.1）の *by any means now known or later devised* という包括授与が 79b 条 1 項 の「合意されていたが知られていなかった態様」に当たる場合、その別途報酬は §2.1（1.4 §3.2）の報酬の権利の放棄の文言では事前に排除できない。他方 42 条 は 79 条 2a 項 経由で実演家にも準用されるので、信念の変化による取消しの窓は実演家についても残る。**未解決として残す点**: 無償の公衆ライセンスで 79b 条 1 項 の *vereinbart*（合意）の要件がどう読まれるかを正面から論じた学説・判例はMuse も我々も確かめておらず、当てはめは条文からの分析にとどまる。準用列挙を「31〜43 条 が準用される」と一括で書くことはしない（31a 条・32c 条 が抜けることが実質であるため）。〔2026-12-19 注（本文の指摘）: 1.5 は 2026-12-04 に確定し、§2.2 の *by any means now known or later devised* はその本文に在る。1.6 草案の §2.2 は同じ所を *by any present or future means* と書き、*"The purpose of this Dedication is to permit every use, known or unknown, as fully as if no Covered Right subsisted."* を足した —— 包括の授与である点は同じで、79b 条 1 項の問いは 1.6 草案でも残る（我々の読み）。§2.1 の報酬の権利の放棄の語も 1.6 草案に在る〕

**Q. 裁判所が献呈を bare license と見て禁反言を認めなければ、§2.5 は働かない。そのとき、対価が無いことを理由にした撤回から受領者を何が守るのか。（2026-11-11 追加）**

問いの元は Lawrence Rosen 氏（`license-discuss` 2004-01-27）—— [*"I don't think your analysis is correct. Promissory estoppel is a contract doctrine that has nothing to do with a bare license like the GPL."*](rounds/2004-01-license-discuss-promissory-estoppel-observed.txt#L191-L192)（`rounds/2004-to-2026-license-lists-bare-licence-and-extrinsic-statements-observed.txt`）。

> **English (ACD-1.4):**
>
> If a court treats the Dedication as a bare licence and refuses estoppel, the reliance limb of
> Section 2.5 does no work, and its covenant faces the same want-of-consideration argument as the
> other covenants, so recipients depend on other clauses. Section 3.1 is an irrevocable surrender and
> abandonment rather than a licence, so where a jurisdiction gives it effect there is nothing under Section 3
> left to revoke. Section 4.1 calls the licence irrevocable, and Section 4.4 makes it independent
> of Section 3. Sections 2.5, 5.1, 5.2 and 8.6 are covenants not to assert. On whether any of
> these survives an argument of want of consideration, we now have three
> records, and none of them decides the point. In *TransCore, LP v.
> Electronic Transaction Consultants Corp.*, 563 F.3d 1271, 1275–76 (Fed.
> Cir. 2009), a non-exclusive patent licence is equivalent to a covenant not
> to sue, but, as another AI (Muse) reports from the judgment, which we have
> not read, the covenant there was exchanged for $4.5 million and the
> legal-estoppel line the court applies turns on the patentee having
> received consideration. In *De Forest Radio Telephone & Telegraph Co. v. United States*,
> 273 U.S. 236, 241–242 (1927), a licence can arise from conduct on which the
> other acts, and whether it is gratuitous or for reasonable compensation
> "must, of course, depend upon the circumstances", but the licensor was
> "only postponing to subsequent settlement what reasonable compensation, if
> any, it might claim for its license", and the Court did not decide that a
> gratuitous licence is irrevocable. In *Pfizer Inc v
> ModernaTX Inc* [2024] EWHC 1648 (Pat), a public statement of
> non-enforcement is "consent" under Patents Act 1977 s.60 (¶183), but
> consent "is perfectly capable of being given and then withdrawn" (¶186),
> and there was no unilateral contract (¶¶193–194) (those paragraphs as
> Muse reports them; we read ¶¶1–56), and the claimants "advance no case"
> that they "relied on or were induced by the Pledge" (¶14). An earlier version of our answer above said the Section 5
> covenant is enforceable "on ordinary contract or estoppel grounds"; those are the grounds
> this case removes, and the answer no longer says so. "Made irrevocably" in Section 2.2 states the Dedicator's position; it does not
> override the law. Whether any of these clauses holds in that case is open.

**なぜこう答えるか**: §2.5 は依拠と禁反言に立つので、禁反言が働かない読みでは他の条に頼るしかない。その条もそれぞれ、効くかどうかが法域の問いである。上の §2.2 の答えは以前「契約か禁反言で守られる」と書いていた（2026-11-30 に別の AI の review を受けて外した・確かめていない断定だったため）。この問いはまさにその両方を外す。答えられないことを答えられないと書く（`against.md` #236 が Rosen 氏の異論を未回答として記録している。`QUESTIONS-FOR-COUNSEL.md` は問 1 の (i) で、禁反言が働かないとき何が受領者を守るかを法律家に尋ねる —— 2026-11-12 に portfolio-aa が足した）。portfolio-aa が審査者の問いを当てて残った 1 件である。同じ問いは 2003 年に list で問われ、答えが出ないまま終わっている。Rosen 氏は放棄の代わりに *"Grant an irrevocable license."* と勧め、翌日には *"I don't know why it would any different if one granted an "irrevocable" open source license, and then revoked it. Probably a new licensee with notice of the revocation can't obtain a license."* と書いた（[`gap-measurements.md` §1.146](ACD-1.0.gap-measurements.md) の 2026-11-12 の追記）。§4.1 が撤回できないと書いていても、対価が無いという議論に耐えるという記録は無い、という上の答えは、この記録と同じ向きである。2003 年の文も *"Probably"* と書いた見通しで、答えではなく、対価には触れていない。**逆側**: 同じスレッドで Peter Fairbrother 氏（法律家でないと自分で書いた）は 2003-08-13 に Rosen 氏へ返信し、許諾は *"enforceable even without consideration"* で、米国の 35〜40 年の規則を別にすれば撤回できないと推定される、と書いた。根拠は挙げていない。もう 1 つの道も ACD には無い。2000 年と 2005 年に GPL について論じられたのは、受領者の義務（ソースを配ること、帰属を表示すること、免責を受け入れること）が対価になって契約が成り立ち、撤回を防ぐ、という道だった。ACD は受領者に何も課さないので、受領者が満たした条件を対価として挙げられない（`against.md` #324・[`review-readings.md` §1.191](ACD-1.0.review-readings.md)）。条件を課さないことは設計の中心で変えないので、これはその費用として答えの中で述べる。

**2026-11-30 追記**（別の AI「Muse」の PR 4890 の案を 72 が判決の写しに当てて直した）: 上の *"We have no record that any of these survives an argument of want of consideration."* の文を、TransCore・De Forest・Moderna の 3 件の記録に置き換えた。写しは De Forest（`rounds/2026-11-30-us-de-forest-1927-implied-licence-snapshot.txt`）と Moderna の ¶1〜¶56（同じ日の写し）と TransCore の *equivalent* の句（2026-11-16 の写し）だけで、ほかは Muse の読み。De Forest の「補償を求める権利を留保した」は判決の語に無いので、判決の語（補償を後の精算に回した）にした。いずれも無償の公の約束の取消不能性を判断したものではないので、末尾の *"Whether any of these clauses holds in that case is open."* はそのまま残る。FAQ の A35（PR 4887）も同じ 3 件を別の問い（不行使の約束は許諾と同じか）に当てている。

**Q. §2.6 は「対象外の素材を識別する」と約束する。その約束が破られたら、受け手には何が残るのか。（2026-12-26 追加・issue 21635）**

問いの元は Richard Fontana 氏が OpenMDW の審査で書いた [*"How do you know what the "covered work" is?"*](rounds/2026-08-license-review-openmdw-antisuit-and-non-software-observed.txt#L242)（2026-08-16）。同氏は同じ通の終わりで、許諾する側に対象を一覧にする [*"expectation/obligation"*](rounds/2026-08-license-review-openmdw-antisuit-and-non-software-observed.txt#L299) を負わせてはどうかと書いた。§2.6 は対象の側ではなく、対象外の側に近い義務を置く。

> **English (ACD-1.4):**
>
> Less than the promise may suggest. Section 2.6 has a Dedicator who includes excluded material identify it in a form that accompanies the Work. Excluded material here means what a person submitted while stating otherwise, or the two kinds that Section 1.9 expressly excludes: material sent for discussion only, and material marked as not being a Contribution. As we read it, a library that the Dedicator copied in from elsewhere is not covered by the promise at all. The duty is real, but the text gives You little for its breach:
>
> - **Damages: no route in the text.** Section 2.6 makes the undertaking *"subject to Section 14"*. Section 14.1 excludes liability to the fullest extent the law permits, and the covenants that Section 14.2 takes out of that limit are those in Sections 2.5, 5, 8.6 and 12.2. Section 2.6 is not among them. What the law does not let anyone exclude, such as liability for wilful misconduct in some countries, remains.
> - **Standing: not stated.** Section 5.3 lists the covenants a recipient may rely on as an intended beneficiary, and Section 2.6 is not on that list either.
> - **An order to mark the material: not addressed.** Section 14.1 speaks of loss and damage. Whether a court would order the Dedicator to identify the material is left to the law that applies.
> - **The other person's rights: unaffected.** If unmarked material belongs to someone who did not dedicate it, that person can still object to its use (Section 2.7), and Section 13.2 gives no warranty against that.
>
> So the undertaking tells a careful maintainer what to do. It is not insurance for the recipient, and we do not offer it as a guarantee that everything unmarked is covered.
>
> Compared with approved licences this is neither the strongest nor the weakest position. Apache-2.0 lets the copyright owner mark a communication as [*"Not a Contribution."*](rounds/2026-12-09-approved-licences-contributor-origin-on-behalf-spdx-snapshot.txt#L19) and asks no one to pass that mark on. MPL-2.0 Section 2.5 goes further than ACD in another direction: each contributor represents that it believes its [*"Contributions are its original creation(s) or it has sufficient rights"*](rounds/2011-12-license-review-mpl2-fogel-submission-text-contributor-version-observed.txt#L246) to grant the rights that the licence conveys. ACD makes no representation of that kind.
>
> The 1.7 draft, which is not the version to be submitted, addresses two of these points. Its Section 7.4 lets anyone who receives the Work rely on *"every covenant and undertaking"*, to the fullest extent the law permits, and its Section 8.2 says that the limit of liability *"does not limit an order to perform a covenant or undertaking in this Dedication"*. Whether a court would make such an order is still left to the law that applies. Damages for failing to mark the material stay excluded there too, except for what Section 8.2 leaves outside the limit, for example liability for fraud, wilful misconduct or gross negligence. No lawyer has checked this answer.

**なぜこう答えるか**: `against.md` #134 はこの約束を「識別されることをライセンスが保証する」と書いていた。§2.6 が §14 に服すことと、§14.2 と §5.3 の列に §2.6 が無いことを追えば、その語は本文より強い。審査者が先に見つければ、ほかの答えの信用も下がる。
**逆側**: (1) 1.4 の弱い所が 1 つ、答えの中で先に見える。(2) 1.7 草案でも、印の付け忘れへの損害賠償は、故意・重過失・詐欺など §8.2 が制限の外に置く場合のほかは戻らない。戻せば、見落とした 1 つの印で個人の献呈者が責任を負うことになり、採用の費用が上がる。(3) MPL-2.0 §2.5 は、2011-12 に承認へ提出された本文の写し（`rounds/2011-12-license-review-mpl2-fogel-submission-text-contributor-version-observed.txt` の 245〜247 行）に当てた。公表版の §2.5 とは照合していない。(4) 履行の命令と受益者の地位は、どの国の法でも確かめていない。
出す版を替える日は、条番号（§2.6・§2.7・§5.3・§13.2・§14）と最後の段を当て直す。

**Q. §2.8 が承継人を拘束すると書いているが、そんなことができるのか。**

> **English:**
>
> Only "to the fullest extent the law permits" — Section 12.4 uses the same
> formula, adding in ACD-1.0 "the Dedicator to bind them". The clause is doing two things. It states
> the Dedicator's intent, which matters for construction under Section 15.1, and
> it identifies the successors and transfers within §2.8. The text alone cannot show when a transferee learned of the dedication or whether a recipient relied on it. Section 2.9 addresses insolvency; ordinary assignments are separately covered by §2.8.

**2026-11-28 追記 — 米国の譲受人に対する優先は、署名のある書面が要る（`QUESTIONS-FOR-COUNSEL.md` 問 1 (j) の材料）**: [17 U.S.C. §205(e)](https://www.copyright.gov/title17/92chap2.html)（2026-11-30 に著作権局の掲載から逐語の片で取った写し `rounds/2026-11-30-us-17-usc-205-e-snapshot.txt` に当てた。それまでは別の AI Muse が uscode.house.gov で確かめたと書くだけで、我々は照合していなかった）は、非独占の許諾と競合する著作権の譲渡との優先を定める。その法定の要件は、許諾が *“a written instrument signed by the owner of the rights licensed or such owner’s duly authorized agent”* で示され、かつ譲渡の実行前に取得したか、譲渡の記録前に善意で譲渡を知らずに取得したこと。後者は語の上で、許諾を取得した時点で既に実行されていた譲渡にも当たる（前者が実行の前の許諾を扱うので）。条文は *“prevails … if”* と書き、優先の十分な条件を述べる（それ以前のこの段の「限る」は条文より強かった）。条文の照合は ACD への適用を確立するものではない。ACD-1.4 §16.1・§16.2 の通知だけの適用（署名なし）はこの形式を満たさない。したがって §2.8 の *“to the fullest extent the law permits”* は、この点では §205(e) の要件を当該書面・事実で示せない。譲受人に対する他の抗弁、承継人の約束、禁反言の可否は別問題である。

米国著作権局は、放棄をうたう宣誓供述書・宣言・陳述・その他文書を記録する（[Compendium of U.S. Copyright Office Practices, 3rd ed., §2311](https://www.copyright.gov/comp3/chap2300/ch2300-recordation.pdf#page=74) *“Abandonment”*。2026-11-29 に portfolio-7e が chapter 2300 の PDF を取ると本文を抽出できず、Muse は Wikisource の Compendium 全文（第3版・著作権局の掲載ではない）で文言を確かめたと書く。2026-11-30 には別の AI（PR 5029 の作者）が著作権局の公式 PDF の第 74〜75 頁（章の版は 2021-01-28）を読んだと書く —— 写しは `rounds/` に無く、下の要件と引用は我々は照合していない）。要件は、放棄の対象の特定（著者・題名・登録番号が望ましい）、署名者の氏名、現在の権利者である旨の陳述、放棄した旨の陳述、署名・手数料である。未登録の場合、または登録証に名のない者へ移転した場合は、対象となる権利の所有者・共同所有者全員またはその授権代理人の署名を求める。実際の署名または宣誓による認証を伴う複写等という形も章が指定するので、署名欄を足した ACD 通知だけで記録の手続を満たしたとはいえない。提出時は著作権局の現行の手順も確認する。記録された文書は公開記録になり、記録の証明書が返される。ただし著作権局は *“without offering any opinion as to the legal effect of the document”* と述べ、記録が放棄を有効にするとは言わない。

記録が擬制通知になるのは、文書または添付が著作物を具体的に特定し、題名または登録番号による合理的な検索で見つかる場合で、かつその著作物が登録されている場合に限る（17 U.S.C. §205(c)）。ACD の対象の多くは未登録なので、記録しても擬制通知は得られず、Work とともに公開された §16.2 の識別子は公開の証拠となり得るが、特定の譲受人がいつ何を知ったかは別途立証する。なお §205(e)(2) で問われる notice は競合する譲渡についてのもので、notice の有無を問われるのは許諾取得者である。

同じ署名のある書面は、VARA の放棄の形式要件（17 U.S.C. §106A(e)(1)：著者が署名した書面で、著作物とその使用を具体的に特定）にも、カリフォルニア州法 CAPA の放棄の形式要件（Civil Code §987(g)(3)：著者が署名し、明示的にその旨を定めた書面）（ただし §987(h)(1) の、実質的な物理的毀損・切断・改変・破壊なしに建物から取り外せない作品への放棄擬制を除く。Muse は leginfo.legislature.ca.gov の公式の条文で 2026-11-29 に確かめたと書くが、同じ日の我々の取得は 403 で、我々が持つのは第三者（FindLaw）の写し `rounds/2026-11-29-us-ca-civil-code-987-capa-findlaw-snapshot.txt`）にも近づく。1 つの署名が 3 つの形式要件にまとめて働く方向がある。ただし「近づく」の内訳は次のとおりで、署名が済ませるのは形式だけで、残るものがある（2026-11-30 追記・別の AI（Muse）の PR 4639 の段を 72 が写しに当てて載せた）。VARA の側では、署名は「署名した書面」という形式を満たすが、使用の特定は残る —— §106A(e)(1) は放棄が及ぶ「著作物とその使用を具体的に特定」することを求め、放棄は特定された著作物と使用にだけ及ぶ（*"the waiver shall apply only to the work and uses so identified"*・`rounds/2026-11-16-us-ucc-vara-and-eu-trademark-snapshot.txt`）。一般的な放棄は使用を何も名指さないので、署名だけでは特定は済まない。CAPA の側では、署名の例文（`ADOPTING.md` が §16.1 の通知の下に置く `Signed: <name>, <date>`・本文の語ではない）は放棄を自らの語で明示しておらず、放棄の文言は通知が指し示す本文の §12.1 にある。したがって例文が §987(g)(3) の「明示的にその旨を定めた書面」に当たるかは、参照による取込みで足りるかという問題になり、カリフォルニアの判例・学説の確認は取れていない。英国の s.87(2) には *"expressly"* の要件が無く、s.87(3) が包括的な放棄（*"to works generally"*）を認めるので（`rounds/2026-11-16-cdpa-1988-s87-s90-legislation-gov-uk-snapshot.txt`）、同じ例文でも英国の側の問題は小さい。本文は今のところ署名のある適用を勧めていない（`ACD-1.5-DRAFT.txt` §10 にその旨の項は無い）。

**正直な限界**: 記録が放棄を有効にするとは限らない（Dixon 氏 2000 年の見通しはこの記録では覆らない。`jurisdictions.md` §5d）。§203 の終了権は署名では防げない。署名のある git コミットが §205(e) の「署名」に当たるか（E-SIGN 法 15 U.S.C. §7001 の射程）は確かめていない。

**Q. ACD-1.4 §1.9 は「Contribution」を *any work of authorship* と定義する。機械が書き、人の著作者がいない patch は Contribution か。機械の著作を扱うと前文で言うライセンスが、機械の書いた寄与を落としているのではないか。**（2026-12-26 追加・issue 21605）

> **English (ACD-1.4):**
>
> The words leave it open, and ACD-1.4 is the text that would be reviewed, so this comes first.
> Section 1.9 defines a Contribution as *"any work of authorship"* submitted for inclusion in the
> Work, and Section 2.6 makes the person who submits a Contribution a Dedicator as to it. In
> United States law, "work of authorship" is the statute's own term ([17 U.S.C. §102(a)](https://www.law.cornell.edu/uscode/text/17/102)),
> and a court of appeals has held that the Act requires a work to be authored in the first instance
> by a human being ([*Thaler v. Perlmutter*](https://law.justia.com/cases/federal/appellate-courts/cadc/23-5233/23-5233-2025-03-18.html), D.C. Cir., March 18, 2025; the page refused our own check on 2026-12-26, so read the opinion before relying on this).
>
> - **Narrow reading.** A patch with no human author is not a "work of authorship", so submitting it
>   makes nobody a Dedicator. The examples after "including" do not help: they are examples of works
>   of authorship.
> - **Wide reading.** The words name the kind of thing submitted (code, text, data) and do not ask who
>   made it. Section 9.1 says the Work may consist *"wholly or partly of Machine-Generated Material"*,
>   and Section 9.3 says that no permission granted here depends on which parts are. If a submitter's
>   grant turned on whether a human wrote the patch, a permission would depend on exactly that.
>   Section 15.1 prefers the reading that grants more, among those the words allow.
>
> **What is at stake.** Where no copyright subsists in the patch, there is none to license. What the
> narrow reading loses is everything else the submitter could have given: a licence under the
> submitter's own patent claims (Sections 8.1 and 8.4), any database right, and a copyright that
> another country recognises. United Kingdom law, for example, defines a computer-generated work as
> one with [*"no human author"*](rounds/2026-12-13-uk-cdpa-1988-s178-computer-generated-employment-snapshot.txt#L15) and still names an author for it. It is also unclear whether Section
> 2.6 then asks the project to identify the patch as not covered: that duty names material *"excluded
> from being a Contribution by Section 1.9"*, and a patch that fails the definition is not among the
> two kinds Section 1.9 says are excluded.
>
> **How far it reaches.** Only material with no human author at all. The same court said that the rule
> does not bar copyright in work made by or with the assistance of artificial intelligence, so a patch
> that a person shaped with such a tool can still be a work of authorship; how much shaping is enough
> is not settled. Dedications made by placing a notice (Sections 1.3 and 16.2) are not affected:
> they speak of *"material"*.
>
> **What a project can do under 1.4.** Ask the submitter to identify just the patch by notice under Sections 16.1 and 16.2, using markers within a shared file. This bypasses Section 1.9.
> Section 2.6 covers only the Contribution. A [file-wide notice](EXAMPLES.md#a-patch-written-by-an-ai-agent-with-no-human-author) can also license the submitter’s own patent claims on pre-existing code under Section 8.1.
>
> **Later versions.** ACD-1.5 changed the definition to *"any material"* (its Section 1.11), and ACD-1.6
> and the 1.7 draft keep that. No lawyer has read this answer.

**なぜこう答えるか**: 1.5 の変更の記録は、語を *material* に替えた効果を「広げる（機械が生成した寄与）」と書いている（`ACD-1.5-CHANGELIST.md` の表の 20 番・`ACD-1.5.clause-reference.md` の 1.11）。つまり起草の側は 2026-11 に隙を見て閉じた。しかし出す版は 1.4 のままで、1.4 の側の文書（正誤表・一意の読みの表・想定問答）はどれもこの割れを書いていなかった。後の版の変更の一覧だけを見た審査者が先に見つける形なので、1.4 の答えとして先に述べる。

**有利な材料**: 承認済みの Apache-2.0 の定義も同じ語で始まる（[*"any work of authorship, including the original version of the Work"*](rounds/2026-12-09-approved-licences-contributor-origin-on-behalf-spdx-snapshot.txt#L19)）。同じ隙は、広く使われる承認済みの本文にも在る。

**逆側**: (1) Apache-2.0 は機械の著作を扱うとは言わない。ACD-1.4 は前文で *"machine authorship"* を 3 つの場面の 1 つに挙げるので、同じ語でも ACD の方が問われやすい。(2) §15.1 は語が許す読みの中でしか働かず、「work of authorship」を法の用語として読めば、広い読みはそもそも語が許さない。(3) 判決は米国の 1 件で、登録の拒否を争った事件である。patch や寄与の定義を扱っていない。判決と 102 条は取得の道具を通して読み、写しは `rounds/` に置いていない。(4) 開いた割れが 1 つ増えて見える。2026-12-26 に errata E114 として記録し、`ACD-1.6.known-limits.md` と入口の 1.4 の割れの数に入れた（11）。

### §6 MACHINE LEARNING, TDM

**Q. §6.2「no Reservation」は、他人が付けた留保まで無効化する主張ではないのか（OSD 上も越権では）。**

> **English:**
>
> It is not, and an earlier draft over-claimed here; that was corrected before submission. ACD-1.4 §6.2 states the Dedicator’s position for its own Covered Rights and patent claims. ACD-1.4 Section 6.3 distinguishes the power to withdraw a reservation from the Dedicator’s disclaimer of reliance. The disclaimer applies in every case. Another rightsholder’s reservation made under its own rights remains outside the Dedicator’s withdrawal power, even if both parties’ material appears in one dataset.

**Q. §6.2 が扱っているのは仮想の問題ではないのか（誰が signal を置いたかなど、実際に争われるのか）。**

> **English:**
>
> It has been litigated, and the two things Section 6.2 turns on were the two
> things the court had to decide. On 10 December 2025 the Hanseatisches
> Oberlandesgericht dismissed the appeal in the *Kneschke v. LAION* line of
> cases (Az. 5 U 104/24). According to the court's own press release, the
> reservation had been placed not by the photographer but by the picture agency
> they used, and the court held that such a reservation *"auch ihm als
> Rechtsinhaber zugerechnet werden"* must — it is attributed to the rightsholder.
> It then held that the reservation nonetheless failed because it did not have
> *"die gesetzlich vorgesehene Form (Maschinenlesbarkeit)"*, the form the statute
> requires. The AI examination of a third-party reproduction of the judgment on 1 December 2026 adds a material limit: machine readability was not substantiated for the downloads in the second half of 2021. The court treated the requirement as technology-neutral; the later ChatGPT experiment did not establish the earlier capability (PDF pp. 18–21; reproduced paragraphs 112–125). This does not establish that natural-language reservations are invalid now or in future (`jurisdictions-sources.md` §9a(9)). Section 6.2 addresses both: it declines to read a signal attached to
> the Work as a Reservation whoever placed it, so far as the Dedicator's own rights are concerned, and it does so whether or not the
> signal is machine-readable. [UrhG section 44b(3)](https://www.gesetze-im-internet.de/urhg/__44b.html) (`rounds/2026-11-29-urhg-42-44b-60d-gesetze-im-internet-snapshot.txt`, which quotes Absatz 2 Satz 1 and Absatz 3 in full) makes the absence of a rightsholder reservation a prerequisite for the uses in section 44b(2), first sentence, and its second sentence requires a reservation to be machine-readable for works available online. That form requirement is not stated for every work. ACD-1.4 §6.2 states the Dedicator's position irrespective of a signal's form; the comparison must retain the statute's online-work qualification.
>
> **Three qualifications belong in the same answer.** The decision is **not
> final**: the Senat admitted a Revision to the Bundesgerichtshof. The original
> record relied on the **court's press release** — the release says an
> anonymised full text can be requested, and I have not requested it. The subsequent examination by another AI (ChatGPT, the author of PR 5885) used a third-party reproduction of the judgment, not a retrieved official full text, and does not establish that the submitter or counsel has reviewed the judgment. And the
> same court held that the dataset's creation was **independently justified as
> scientific research** under UrhG 60d 条, notwithstanding that commercial
> providers could use the dataset; where that limitation applies, a reservation
> is beside the point, so Section 6's marginal value in Germany is smaller for
> research institutions than this answer might otherwise suggest.
>
> **Who needs the sentence, if the licence already permits the use?** *(Added 2026-12-26, issue #21593.)* Someone with a legal duty to ask the question it answers. Article 53(1)(c) of the EU AI Act (Regulation (EU) 2024/1689) requires a provider of a general-purpose AI model to have a policy to identify, and comply with, a reservation of rights made under Article 4(3) of Directive (EU) 2019/790 ([extract, read through a fetch tool](rounds/2026-11-16-eu-tdm-and-conflict-of-laws-snapshot.txt#L79)). Such a provider may meet a work under a permissive licence and, beside it, a header or a robots.txt line that someone set. The licence says what is permitted; it does not say whether the signal is the rightsholder's reservation. ACD-1.4 says it for the Dedicator's own rights: the Dedicator *"makes no Reservation in respect of the Work and expressly declines to make one"*, and no signal is to be read as one, *"whatever its form and whoever placed it there"* (Section 6.2; Section 1.10 defines the term by the same Article 4(3)). None of the 141 OSI-approved texts we counted mentions text and data mining ([`gap-census.md`](ACD-1.0.gap-census.md)), so none answers that question in words.
>
> **What this does not show, at the same weight.** (1) A provider that relies on the licence does not need the exception, and MIT or 0BSD may give it all it needs; Section 6.2 removes a doubt and adds no permission. (2) It does not bring a crawler to the page: signatories of the EU's code of practice for these models commit ["to employ web-crawlers that read and follow instructions expressed in accordance with the Robot Exclusion Protocol"](https://artificialintelligenceact.eu/en/cop-copyright), so a publisher who wants the work read has to open robots.txt as well. (3) It speaks only for the Dedicator's rights; another rightsholder's reservation stands (Section 6.3). (4) We know of no authority or court that has said that a statement in a licence settles the question for Article 53(1)(c). We read the Article through a fetch tool, on the [Commission's service desk](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-53) and on one other site, not on EUR-Lex, and no lawyer has checked this reading. (5) The duty is the model provider's. The exception for open-source models in Article 53(2) lifts points (a) and (b) only, not this one, and does not apply at all to models with systemic risk. It is no part of the Open Source Definition, and whether it makes the gap large enough for a new licence is the OSI's to judge.

**Q. §6.4「モデルも出力も縛られない」——自分が持っていない権利について何を言っているのか。**

> **English:**
>
> Section 6.4 is a statement about what this instrument does, not a grant over
> rights the Dedicator lacks. Its function is to foreclose a specific bad
> inference: that permitting training implies some residual claim over what the
> training produces. ACD-1.4 §6.4 addresses claims under the Dedication or the Dedicator’s Covered Rights concerning data resulting from Computational Use, to the extent the law permits. It leaves subsistence undecided. A patent claim requires its own §8.4 analysis (under ACD-1.4, including the connection between the infringing feature and the Work’s content; ACD-1.0 §8.4 has no such proviso).

#### §6.4 を、原理ではなく **license-review の記録** から論じる（2026-09-06 に一次資料で確認）

これまで §6.4（「Computational Use から派生した model / parameter set / weight / embedding /
output は、この Dedication によっても Dedicator のいかなる Covered Right によっても encumber
されない」）は**原理から**論じてきた。**同じ結論を、このリストの記録そのものから論じられる。**

2025-03、ModelGo の初期草案が出力へ notice を要求していた件について、`license-review` で
次のやりとりがある（**アーカイブ本文から直接引いた。提出者による後の要約ではない**）:

> **Moming Duan**（提出者・2025-03-03）: "I am also considering whether we could narrow this
> clause so that it only applies when distributing a collection of outputs, requiring disclosure
> of the info of original model and its license."
>
> **Simon Phipps**（*in a personal capacity* と明記・同日）:
> "That sounds like **a restriction or condition on mere use. That would not be open source.**"
>
> **Richard Fontana**（同日）: "This would be akin to **putting an editor under a license that
> required any file created with the editor to have an attribution notice.**" さらに前例に触れて
> いる —— "I am reminded of the Kyle Mitchell license that was submitted several years ago …
> it attempted to extend copyleft to the output of a program … **I recall that the general
> sentiment on this list was against approval.**"
>
> **Moming Duan**（同日）: "Correct. As Pamela pointed out, the current clause **somewhat
> oversteps**, as not all users will use the output to train a new model."

要件はその後**削除された**（提出者が 2026-09-04 の返信でそう述べており、現行テキストにも無い）。

**何が示されたのか。** 「出力に義務を掛けると mere use への条件になる」は我々が構成した理論では
なく、**このリストで議論され、複数の参加者が同じ結論に達し、条文が実際に削除された軸**である。
しかも Fontana 氏の記憶によれば、**出力へ copyleft を及ぼそうとした先行提出も同じ方向で退けられて
いる**（撤回されたため裁定には至っていない）。§6.4 はこの軸に対して**構造的に安全な側**にいる ——
出力に何も掛けないので、掛かるかどうかを検討する必要が生じない。

**この論拠の限界も書いておく。**

  - **どれも OSI の裁定ではない。** Phipps 氏は "in a personal capacity" と明記しており、
    ModelGo の削除は**提出者の判断**、Kyle Mitchell の件は**撤回**であって決定ではない。
    「リストの一般的な傾向」までしか言えない。
  - **問われたのは *notice* 要件である。** ACD-1.0 はいかなる要件も持たないので同じ轍を踏み
    ようがないが、それは設計の巧みさではなく**何も課さないことの帰結**にすぎない。
  - **この記録は §6.4 を支持するだけである。** §9（機械生成物に権利が存在すると前提しない）や
    §4.4（§3 と独立の許諾）といった、**本 instrument に固有の争点には何も述べていない。**

#### AI の語が変わっても、§1.7・§6.4・§8.4 の列は足りるか（Chestek 氏 2025-12-06・2026-12-24 追加）

> **English (ACD-1.4):**
>
> Reviewing another licence, Pamela Chestek warned that [*"the vocabulary for AI is fluid and"*](rounds/2025-05-to-12-license-review-modelgo-outputs-and-vocabulary-observed.txt#L82-L83) *"constantly changing"*, and asked whether what is called an agent today might come to look like a model. ACD-1.4 uses the list *"model, parameter set, weight, embedding, output, or other data"* in three places (§1.7, §6.4, §8.4), so the warning reaches it. Three things limit the harm.
>
> 1. **A word that proves too narrow puts no duty on anyone.** They were reading a definition that decided what a licensor could control ([*"the attempt to"*](rounds/2025-05-to-12-license-review-modelgo-outputs-and-vocabulary-observed.txt#L25-L26) *"control Output at all is not justified"*). In ACD-1.4 the list only says how far a permission or a promise goes, and §10.1 imposes no condition on You in respect of the Work, other than in Your capacity as a Dedicator.
> 2. **The copyright licence does not depend on the list.** §4.1 licenses *"all Covered Rights in the Work for any purpose whatsoever"*. In the same thread they called [*"tying a license scope to the exclusive"*](rounds/2025-05-to-12-license-review-modelgo-outputs-and-vocabulary-observed.txt#L33-L35) *"rights of authors"* the sounder approach, as against defining it by the type or purpose of a change.
> 3. **The list ends in general words.** ACD-1.0 to 1.3 stopped at *output*. ACD-1.4 adds *other data*, so an adapter, a quantised checkpoint or a vector index is covered whatever it comes to be called, if it results from processing the Work. (§8.4 asks one thing more: the infringing feature must result, in whole or in part, from the content of the Work.)
>
> **What stays open.** The patent licence for models and outputs (§8.4) does depend on the list. An agent is usually a model together with code and tools. Generated code can be an *output*; whether it is also *data* is not settled, because §1.3 names *"source code, object code, documentation, data, metadata"* one by one, and a reader may say that code and data are different things in this text. §15.1 prefers the reading that grants more, but only among readings the words allow. The definition of *Result* in ACD-1.5 and ACD-1.6 (Section 1.8) ends in the same words, so it does not settle the point. No lawyer has read this answer.

**逆側**: (1) *other data* は §8.4 の特許の許諾を、名指さないデータの産物へ広げる（B7 の費用）。(2) 出力の設計図から作った物理の物は、意図して外してある（T95）。(3) 氏の文はどれも別のライセンスへの個人の発言で、ACD を読んだものではない。(4) §4.1 は氏が「より確か」と呼んだ形に合うが、§8.4 は侵害する特徴の原因で射程を決めるので、その形ではない。

### §8 PATENTS

**Q. 特許報復条項（defensive termination）がない。Apache-2.0 §3 を持たないのは弱点では。**

> **English (ACD-1.4):**
>
> It is a cost, and it falls on the person who applies ACD, not on the recipient. Licences without
> such a clause have been approved before.
>
> **What the text does.** [Apache-2.0 §3](https://www.apache.org/licenses/LICENSE-2.0) ends the
> patent licences for a work when the recipient files a suit, a counterclaim or cross-claim
> included, saying that the work infringes a patent. ACD-1.4 §8.2 has no such provision and gives
> the reason: such a provision *"operates as a condition on permission already given, and Section
> 10.1 admits no condition, so the absence follows from the structure of this Dedication rather
> than from a policy preference expressed here"*. We do not say that leaving it out is better. We
> say that a text with no condition on the recipient cannot contain it.
>
> **The question has been asked before, of a licence that was then approved.** In January 2016
> Carlo Piana asked McCoy Smith, who had submitted the licence now called BSD-2-Clause-Patent, why
> it left retaliation out. They added: [*"This is not an objection"*](rounds/2016-01-license-review-bsd-plus-patent-approval-observed-1of10.txt#L126),
> and that retaliation [*"is obviously not something that would increase the"*](rounds/2016-01-license-review-bsd-plus-patent-approval-observed-1of10.txt#L127-L128)
> *"compliance with OSD"*. Smith answered that the clause was removed so that the licence would be
> [*"GPLv2 compatible according to FSF"*](rounds/2016-01-license-review-bsd-plus-patent-approval-observed-1of10.txt#L346)'s
> criteria. OSI announced the approval in [April 2017](rounds/2017-04-and-2019-08-license-lists-bsd-patent-approval-and-cc0-disposition-observed.txt#L16-L17).
> UPL-1.0 and BlueOak-1.0.0, also approved, grant patents and say nothing about litigation either
> ([the three texts](rounds/2026-12-24-approved-licences-upl-blueoak-bsd-2-clause-patent-full-text-spdx-snapshot.txt)).
>
> **What is different in ACD, and against us.** Those three stay silent, and each keeps a
> notice condition (BlueOak-1.0.0 also requires agreement to its rules). ACD-1.4 has none on a recipient in respect of the Work, other than as a
> Dedicator, and says expressly that a suit *"against the Dedicator or any other person"* ends
> nothing. Its grant also names models and outputs (§8.4). So the Dedicator gives up more than a
> licensor does under those three. Smith's reason was a practical one, not ours.
>
> **Why other licences carry it.** It makes a user think before suing. Luis Villa, who helped
> draft MPL-2.0, wrote in August 2026 that a major software company, a frequent patent litigator,
> had told them it would [*"never ship MPL 2 software because of that, which we counted as a win"*](rounds/2026-08-license-review-openmdw-villa-mpl2-defensive-clause-observed.txt#L24);
> *that* is MPL-2.0's clause, which ends the copyright grants too. ACD keeps no such company out.
>
> **What the Dedicator still has.** §8.1 and §8.4 reach patent claims only as to the acts they
> describe (§8.3), and §5.1 leaves patent infringement to Section 8. A Dedicator who is sued can
> still assert a claim of its own that those grants do not reach. It cannot take back what it has
> granted. Someone who wants that deterrent should use Apache-2.0 or MPL-2.0. No lawyer has
> checked this reading.

**なぜこう答えるか**: 費用を先に認め、それを負うのが受領者でなく適用者だと言う。次に、同じ問いが承認の前に出て、問うた本人が異議ではないと言った先例を引く。最後に、先例と違う所（ACD の側が多く手放す）を自分から言う。構造の理由は「持てない」であって「無い方が良い」ではない（`ACD-1.0.against.md` #174・`ACD-1.0.submission-reference.md` §4）。

**決める側の文（両側）**: 有利 —— McCoy Smith 氏（当時は委員）は OSI の記事（2025-12-04）で、明示の特許許諾は [*"with or without defensive termination provisions"*](rounds/2026-11-07-osi-blog-patents-and-open-source-snapshot.txt) で危険を減らすと書いた。Fontana 氏は 2026-08-29 に、OpenMDW から防御的終了を外した版を *"An obvious case for approval"* の例に挙げた（`ACD-1.0.review-readings-7.md` §1.496）。不利 —— Smith 氏は 2025-05-14 に、別の提出の特許の条について、OSD の違反とは思わないが、この広さで特許を持つ者に採られるかは論点だと書いた（`ACD-1.0.against.md` #107）。報復の条が無いことは、その費用を重くする側に働く。

**逆側**: (1) Piana 氏の文は 2016 年の個人の発言で、ACD を読んだものではない。(2) BSD-2-Clause-Patent の許諾は作品とその寄与の組合せに限られ、モデルや出力を名指さない。報復の条が無くても承認された、という事実は、§8.4 の広さまで承認された例ではない。(3) 「適用者に残る請求項」は、訴えた相手が Work の外で使う技術の請求項に限られ、抑止としてどれほど働くかは測っていない。

**2026-12-25 訂正**: 旧答えは *"This is a real design choice and I will defend it rather than concede it"* と始まり、費用を *"ACD-1.0 gives up"* と 1.0 で述べていた。1.4 の §8.2 は不在を方針の選びではないと言うので、答えが本文と逆を言っていた。BSD+Patent の審査で同じ問いが出ていたことは `ACD-1.0.gap-measurements.md`（BSD + Patent の節）に在ったが、この答えは引いていなかった。

**Q. §8.4 はモデル・重み・出力にまで特許ライセンスを及ぼすと言うが、前例がない。**

**2026-09-25 訂正**: 旧回答は *"I am not aware of a precedent either"* で始まっていた。同日の全数 census（`ACD-1.0.gap-census.md` / `against.md` #241）で CERN-OHL-P-2.0 の Products への特許許諾が見つかり、**自分たちの記録を知っている相手に対して偽になっていた**ので、部分的な先例を先に名指しする形へ改めた。**2026-11-04 再訂正**: 11-03 に足した「内容の限定を外したこと」は、原典で当てると立証できなかった（CERN-OHL-P の限定は、学習を権利の行使と読めば §8.4 自身の限定とほぼ同じ形）。英文は、条文で示せる組み合わせ（作品を超える対象への特許許諾 ∧ 条件も終了も無い・承認済み 141 本で 0 本）へ改めた（register B10「原典による立証」）。**2026-11-03 訂正**: 「新しいのは名指しと無条件」だけでは足りなかった —— CERN-OHL-P-2.0 の許諾は *"necessarily infringed by exercising rights under the Covered Source"* という内容の限定を持ち、§8.4 は §8.1 末尾の同じ形の限定を意図的に外している（25 の法的作用による再検証・`submission-reference.md` §2 と同じ直し）。その広がりの費用は `against.md` #16。

> **English:**
>
> There is a partial one, and I should name it. CERN-OHL-P-2.0 grants a patent
> licence over "Products", defined to include any work "arising from the use,
> application or processing of Covered Source", which can be read to reach a
> trained model. It does not name models, parameters or outputs, and conveying
> a Product carries a notice obligation (its Section 4). Its grant also
> reaches only claims "necessarily infringed by exercising rights under the
> Covered Source as Conveyed by that Licensor", and it can end: on patent
> litigation (its Section 6.2) or "for cause". Whether its claim limit is
> narrower than Section 8.4's own (in 1.1 to 1.3, "only claims whose infringement depends
> upon the use of the Work"; ACD-1.4 rewrites it) turns on whether training is an exercise of
> rights under the Covered Source, and I do not claim to know. What I can
> show from the text is the combination: among the approved licences, those
> whose patent grant reaches beyond the work itself all carry a condition,
> and all but one can terminate; Section 8.4, read with Section 8.2, reaches
> beyond the work and carries neither. That — not the idea that a patent
> grant can follow what is made from the work — is what is new. The breadth
> is also the cost. The
> reasoning stood in Section 8.4's own text from ACD-1.0 to ACD-1.3; ACD-1.4 keeps the
> grant and leaves the reasoning out. It is this: Section 1.5 excludes patents from
> "Covered Rights", so Section 6.4 by itself leaves computational use permitted
> as a matter of copyright while leaving a patent-shaped hole in the same place.
> ACD-1.0's Section 8.3 rejected any reading that reserves a patent right of the Dedicator in respect of the Work, so an
> instrument that left that hole would have contradicted itself. ACD-1.4's Section 8.3 is narrower: it says that, as to the
> acts Sections 8.1 and 8.4 describe, nothing reserves a claim they reach. In ACD-1.4 the hole is closed by the grant in Section 8.4 itself.
>
> In ACD-1.4, Section 8.5, which applies Section 2.7, limits the grant to patent claims the Dedicator owns or controls, now or in future, within the acts and scope stated in Sections 8.1 and 8.4. The definition of control requires the right to grant the licences without breaching an obligation to, or incurring a payment to, another person. That definition does not qualify the separate word "owns": a previously exclusive-licensed claim the Dedicator still owns raises the issue recorded as E91. Section 13.2 supplies no warranty of non-infringement or of the Dedicator's rights.

**2026-11-30 訂正**: 旧英文は §8.5 を「Dedicator が許諾できる請求項だけ」と書いていた。1.4 §8.5 は *owns or controls* で、*controlled* の定義は *owns* に掛からない（E91・検討のうえ残した欠陥）。§8.5 自身も、Work の実施が他人の請求項を侵害しないことの表明・保証ではないと述べる。

**Q. §8.4 は §8.1 の「作品に含まれる主題に起因する場合」という但し書きを意図的に外している。つまり作品と無関係なクレームまで及ぶのではないか。**

> **English (ACD-1.4):**
>
> No, but it does reach further than Section 8.1, and the clause says so: "The proviso in
> Section 8.1 as to subject matter contained in the Work is deliberately absent from Section 8.4."
> In ACD-1.4 a different limit stands in its place. Four things bound the grant:
>
> - **Whose claims.** Only claims the Dedicator "owns or controls, now or in future" (Section 8.5).
> - **Which acts.** Putting the Work to Computational Use, and dealing in a model, output or other
>   data "resulting from Computational Use of the Work".
> - **Which feature.** Section 8.4 "reaches a claim only where the feature that infringes it
>   results, in whole or in part, from the content of the Work". A feature the Work "teaches or
>   embodies" is taken so to result.
> - **Added features.** "Section 8.1 alone governs a feature added to the Work, by whatever means."
>
> So a patent on a training technique is not licensed merely because the technique was used to
> process the Work. It is licensed, for the acts listed, if the Work teaches that technique.
> What remains wider than Section 8.1 is this: a model may have an infringing feature that is not
> contained in the Work, but came in part from its content. Section 8.4 reaches it.
>
> **What this costs.** A Dedicator who applies ACD-1.4 to a paper explaining its patented method
> licenses that method in whatever a model trained on the paper produces. No quantity of use is
> required. A patent holder unwilling to give that should not apply ACD to that paper
> (`ACD-1.0.against.md` #16).
>
> **Where this sits among what reviewers have said.** Josh Berkus wrote in 2019 that a patent
> grant [*"cannot include carte blanche grants to any patent"*](rounds/2019-04-license-review-cal-approval-observed-37of61.txt#L744-L746) *"affecting the software regardless of modifications, and no existing license does"*.
> That was not a refusal: it agreed with the submitter of the Cryptographic Autonomy License, whose patent
> grant left out infringement caused solely by the recipient's own modification or combination. In 2025 Pamela
> Chestek refused the opposite, wording that [*"withholds the patent license the moment a change is made"*](rounds/2004-to-2026-license-lists-rule-census-cited-observed-3of6.txt#L381-L384) (message of 2025-09-19, on the MGB 1.0 licence).
> Section 8.4 does neither: it follows a feature to its source. That is our reading. Neither was
> writing about models or about ACD, and we have found no one close to a decision who supported
> a patent grant reaching a model or its output (`ACD-1.0.against-2.md` #305).
>
> **What stays open.** The text does not say how to prove that a feature came from the Work's
> content. Whether a court would read Section 8.4 as a separate test, or as Section 8.1's limit
> removed and then put back, is a question for counsel (`QUESTIONS-FOR-COUNSEL.md` 2(f)). No lawyer
> has read this answer.

**なぜこう答えるか**: 条文が自分で *"deliberately absent"* と書くので、審査者は必ずそこを読む。必要性の説明は射程の説明の代わりにならないので、残る限りを 4 つ並べ、広さの費用を負う人（特許を持つ採用者）を名指す。

**逆側**: (1) 「一部でも」（*in part*）と「量を問わない」が並ぶので、4 つの限りの中でも許諾は広い。(2) 特徴が Work の内容から来たことの立証は受領者の側に残りうる。(3) 1.5 と 1.6 は「一部でも」に当たる語を持たず、教える・具える・取り出した・学んだ、の列に替えた（狭くなる所と広くなる所が在る・[errata E6](ACD-1.0.errata.md) の 2026-12-23 の訂正）。出す版がこの語を持つのは 1.4 の間だけである。

**2026-12-25 訂正**: この答えは 1.0 の語で書かれ、出す版 1.4 に無い文を根拠にしていた。直したのは 3 つ。(i) 「学習の技法やモデルの性質の請求項にも届く」は 1.0 の読みで、1.4 では特徴が Work の内容から生じたときに限る（旧答えは版の注 1 行でだけ述べていた）。(ii) 但し書きを残さない理由に §8.3 の「退けるべき読み」を挙げていたが、その文は 1.4 に無い。(iii) 「出力にまで及ぶ必要は 1.1 の候補として残す」と書いていたが、E6 は 2026-09-11 に、検証したうえで狭めないと決めている。1.0 の §8.4 は侵害の原因を問わず、*"resulting from that use"* のモデルと出力に届く。1.1〜1.3 の読みは割れている（`against-2.md` #282）。

**Q. ACD-1.4 §8.4 の因果の限定は、具体的な場面で何を答えるのか。判定基準が定義されていない。**

> **English (ACD-1.4):**
>
> The criticism is right that the text states a test and does not define it, and the honest
> answer is case by case. Six situations, worked against ACD-1.4.
>
> Section 8.4 asks whether the feature that infringes the claim results, in whole or in part,
> from the **content** of the Work; it treats a feature the Work teaches or embodies as so
> resulting. Merely using the Work somewhere in a process does not establish that connection.
> All six cases below also require a claim within Section 8.5 and an act within the relevant
> grant. These are readings of the grant's scope, not findings that a particular patent is
> valid, infringed or effectively licensed under the applicable law.
>
> - **A model trained on the Work, then run for inference.** The listed acts include use of a
>   model resulting from Computational Use. That answers whether inference is an excluded
>   type of act; it does not license every claim that the model might infringe. Identify the
>   infringing feature and its connection to the content of the Work.
> - **Operating a service rather than distributing anything.** Distribution is not required:
>   operating the model can be a use. The same feature-and-content test still applies. A service
>   operator's separate patent exposure is not covered merely because the service uses the Work.
> - **The Work was not necessary to produce the feature.** Necessity is not the wording of 1.4.
>   A feature may result in part from the content even if another source could have supplied it.
>   Conversely, inclusion of the Work in a training corpus does not by itself establish that the
>   feature resulted from its content.
> - **An identical model could have been obtained without the Work.** A hypothetical alternative
>   route does not establish how this model and its infringing feature arose. Check the actual
>   connection to the content. A model actually produced independently of the Work does not
>   become a Section 8.4 result merely because it is identical; Section 8.1 has its own scope.
> - **Using the Work supplies one element of a patent claim.** That fact alone does not answer
>   Section 8.4's different question about the infringing feature and the Work's content. For
>   example, using a dataset as an input does not by itself show that a separately developed
>   processing feature results from the dataset's content. A feature the Work teaches or
>   embodies has the express treatment stated above. If the feature was added to the Work,
>   Section 8.4 expressly says that **Section 8.1 alone governs it**, by whatever means added;
>   the subject-matter limit in that section must then be checked.
> - **An embedding derived from the Work is input to a second model.** There is no stated hop
>   count. Whether that second model results from Computational Use of the Work, and whether
>   the infringing feature results from the Work's content, still need an answer. The word
>   "embedding" does not answer either question for every later model. The text does not
>   supply a test that resolves all such chains, so this remains a question for legal review.
>
> The examples separate the acts the text names from the causal facts its scope requires.
> They do not establish that five cases have unconditional yes-or-no answers. The sentence
> imposing no quantity threshold does not dispense with the connection to the content. None
> of this is the answer to the charge that the test is undefined, and I do not claim it is.

**旧版の記録（1.0〜1.3 の作例・2026-11-04 の版注付き・1.4 の答えは上・下の 2026-12-01 訂正が取り下げた結論を含む）**:

> **English (ACD-1.0 and the 1.1 text):** Where the answer differs between 1.0 and the
> 1.1 draft I say so, because 1.0 does not contain the causation sentence at all.
>
> - **A model trained on the Work, then run for inference.** Covered. The model is one
>   "resulting from that use", and Section 8.4 licenses claims infringed by the "use" of such a
>   model, not only by its transfer.
> - **Operating a service rather than distributing anything.** Covered, and by the same word.
>   The enumerated acts are "making, having made, **use**, offering for sale, sale, importation,
>   or other transfer". A hosted service uses the model. Nothing turns on distribution.
> - **The use of the Work is not a necessary condition of the infringement.** Not covered under
>   1.1, which reaches "only claims whose infringement **depends upon** the use of the Work".
>   **Under 1.0 this is unresolved**: the only limiter there is "resulting from that use", which
>   reads as factual causation and does not ask whether the infringement depended on it.
> - **An identical model obtainable without the Work at all.** **This is where 1.0 and 1.1 give
>   different answers, and it is the sharpest example of what the 1.1 sentence does.** Under 1.1
>   the claim does not depend on the Work, so it is outside. Under 1.0 the model in fact resulted
>   from the use, so on the words it is inside even though the Work was dispensable.
> - **The Work's use supplies one element of a claim.** Covered on the natural reading:
>   infringement is of the claim as a whole, and if the Work's use supplies an element the
>   infringement depends on it. I am not aware of an argument the other way that the text supports.
> - **An embedding derived from the Work, used as input to a second model.** **Unresolved, and I
>   will not pretend otherwise.** The embedding results from the use; whether the second model
>   does is a question about how far down a chain "resulting from" runs, and neither version
>   answers it. This is the weakest point in the section and it is recorded rather than argued.
>
> *(Version note, 2026-11-04: the answers above describe 1.0 and 1.1 to 1.3. In the 1.4 draft, and in ACD-1.4 as fixed on 2026-11-23 (checked again 2026-11-24), the first covers only features that result from the content of the Work; the third asks whether the use contributed, not whether it was necessary; in the fourth, a model that in fact used the Work is inside as to such a feature, and an independently made model is outside. The fifth and sixth stand.)*

4 件目（Work 無しでも同一のモデルに到達できる場合）で 1.0 と 1.1 の答えが割れる —— 1.0 には因果の文が無く、*"resulting from that use"* は事実的因果として読めるので、Work が不可欠でなくても射程に入る。E15 で 1.1 に足した 1 文が実際に何をしているかが、この 1 件で目に見える。6 件目は答えを持っていない（連鎖の深さ）。旧版の「6 件中 5 件は条文の語で答えが出る」という結論は、下の 2026-12-01 訂正で取り下げた。

**なぜこの問答を足すか**: §8.4 の「広さ」は既に 2 問で扱っているが、境界の作例が 1 つも無かった。外部レビュー（2026-09-14・`ACD-1.0.discussion-log.md` ラウンド 0 #3）が 6 つの場面を挙げ、**「因果と量の区別は述べているが、因果の判定基準自体は定義していない」**と指摘した。**指摘は正しい。定義できないなら、せめて当てて見せる。**

**2026-12-01 訂正**: 旧回答は 1.0 と 1.1〜1.3 の作例に、1.4 の注を足し、「第 5・第 6 例はそのまま」としていた。第 5 例の「Work の使用が請求項の一要素を供給するので Covered」という答えは、1.4 が加えた**侵害する特徴と Work の内容の因果**を確かめていない。ここでは提出対象 1.4 の 6 作例を同じ射程の判定に揃え、「6 件中 5 件は語だけで答えが出る」という結論も取り下げた。1.1〜1.3 の *"depends upon the use of the Work"* と、1.4 の内容に結び付いた特徴の文は異なるので、古い版の結論をそのまま転用しない。

**残る問い**: 条文は個別の特徴がどの内容から生じたかの立証方法を定めない。多段の計算のどこまでが Work の Computational Use の結果かも、作例だけでは確定しない。外部レビュー（`ACD-1.0.discussion-log.md` ラウンド 0 #3）が求めた境界の説明は、現行本文の §§8.1・8.4・8.5 と、具体的な事実に当てて行う。許諾の射程を示すことと、特定の実装について法律家が結論を出すことを分ける。

**Q. §8.2 は「Dedicator は終了させられない」、§10.4 は「いかなる理由でも終了しない」と言う。法律が許諾を終わらせる場合まで否定しているのか。**

> **English (ACD-1.4):**
>
> No. Both sentences are about termination **under the document**, and both say so. §8.2: the
> patent licences "are not terminable by the Dedicator under this Dedication on any ground".
> §10.4: "No permission granted by this Dedication terminates under it, for any reason."
>
> **Why there are two.** §10.4 covers every permission. §8.2 repeats the point for the patent
> licences, because that is where a reader expects a retaliation clause: Apache-2.0 §3 ends its
> patent licence when the recipient files a patent claim over the Work. ACD has no such clause,
> and §8.2 says so in that place.
>
> **What the law can still do, as we read it. No lawyer has checked this.**
>
> - **United States, copyright.** Under 17 U.S.C. §203 an author, or the statutory successors,
>   can end a licence during a five-year window that normally opens 35 years after the grant,
>   by written notice in advance and [*"notwithstanding any agreement to the contrary"*](rounds/2026-11-19-us-17-usc-203-1201-snapshot.txt#L18).
>   A work made for hire is outside it. The section can reach the licence in §4. By its words
>   (it speaks of a grant of a transfer or licence) it does not reach the surrender in §3, if that surrender is
>   effective, which is itself unsettled. Whether the covenants in §5 would survive is open. It
>   does not reach the patent licences in §8.
> - **Germany and France, if a court treated the grant as a gift.** The donor may revoke a gift
>   for serious misconduct by the recipient, against that recipient only (`errata-2.md` E86).
> - **Anywhere.** A court may hold a section ineffective, and §13.2 does not warrant "that any
>   Section of this Dedication is effective in any jurisdiction".
>
> **ACD is not alone in this.** Apache-2.0 also calls its copyright licence "perpetual" and
> "irrevocable", and the same statute applies to it. Lawrence Rosen, signing as OSI's general
> counsel, answered the point for their own Open Software License on `license-discuss` in 2003:
> the statutory escape [*"shouldn't prevent parties from saying "perpetual" when they honestly, sincerely, presently intend it to be forever."*](rounds/2003-08-license-discuss-osl-perpetual-and-section-203-observed.txt#L33-L34)
> *Converse, at the same weight:* they were defending their own drafting, not giving an OSI decision;
> the correspondent they answered thought the bare word would mislead lay readers, and that
> objection reaches the "irrevocable, perpetual" of ACD-1.4 §4.1 too.
>
> **Versions.** ACD-1.0 to 1.3 said "terminates for any reason" and "not terminable by the
> Dedicator on any ground", without "under". Read as statements about the law, those were too
> broad. ACD-1.4 corrected both (T81, T85; `errata-2.md` E86). ACD-1.0, the text posted to
> `license-discuss`, still has the old words.

**なぜこの問答を足すか**: 本文の自己言及的な主張 9 件を機械的に検証した副産物で、同じ事柄を
2 箇所で述べていて限定語だけが違う所が 1 つ見つかった（1.0〜1.3 の §8.2 と §10.4）。
**同じことを 2 度述べる文書では、限定語の差が意味を持つ。** 審査者は必ず狭いほうを読んで
「では広いほうは何なのか」と問う。

**2026-12-25 書き直し**: 旧答えは 1.0 の §10.4 と §8.2 の語（§10.4 の *"because it contains nothing that You could breach"* ほか）を引き、
「差は意図したもの」と守っていた。1.4 は両方の条に *under* を足したので、守るべき差はもう無い。残る問いは
「では法律は何ができるのか」で、旧答えはそれを「裁判所・法律の改正」とだけ書き、米国の法定の終了権
（`ACD-1.0.jurisdictions.md` §5a）と贈与の撤回（E86）を名指していなかった。**逆側**: 名指せば、「撤回不能」が
米国の §4 では 35 年後に破れうることが、この問答を読む審査者の目に先に入る。言われてから認めるより先に書く。
§203 の適用の要件と、§3・§5 に届くかは、法律家が確かめていない。

**Q. 大学や公の研究所は使えるのか。適用すると、機関の中の誰の特許まで出すことになるのか。**

> **English (ACD-1.4):**
>
> Only an institution that is willing to license every patent claim it owns, so far as Sections
> 8.1 and 8.4 reach it. One that needs to limit the grant to the author's own inventions should
> use ECL-2.0, which is OSI-approved and was written with that limit.
>
> **What the text does.** The Dedicator is the "person or entity" that applies the text (Section
> 1.4). If that is the university, the grant is under "every patent claim owned or controlled by
> the Dedicator, now or in future" (Sections 8.1 and 8.4), whichever department made the
> invention. It is still limited by what each Section reaches: subject matter in the Work, or a
> feature that results from its content. The test in Section 8.5, whether the Dedicator may
> grant the licence without breaching a duty or making a payment, applies to a claim it
> controls. A claim it owns is granted even where a research contract forbids that (errata E91).
>
> **If the researcher applies it alone.** The text reaches only what that person holds (Section
> 2.7). The university's rights are not given, and a recipient may not learn that from the
> notice (Section 13.2 disclaims any warranty that the Dedicator holds a right).
>
> **What ECL-2.0 does instead.** It is Apache-2.0 with a limit for people employed by an
> institution: the patent licence covers only claims
> [*"where the individual that is the author of the Work is also the inventor of the patent claims licensed, and where the organization or institution has the right to grant such license under applicable grant and research funding agreements"*](rounds/2026-12-25-approved-licences-acquirer-patents-legal-entity-affiliates-spdx-snapshot.txt#L45-L45).
> ACD-1.4 has no such limit, and a notice that applies it applies its terms "in full" (Section
> 16.2). ECL-2.0 keeps Apache-2.0's conditions, so the choice has a cost.
>
> **United States.** Two rules bear on this. We have read them only in extracts, and no lawyer
> has checked how they apply. A federal agency may not grant
> [*"any license under a patent or patent application on a federally owned invention"*](rounds/2026-12-27-us-35-usc-209-f-202-c-7-institution-patents-snapshot.txt#L15-L15)
> [*"unless the person requesting the license has supplied the agency with a plan"*](rounds/2026-12-27-us-35-usc-209-f-202-c-7-institution-patents-snapshot.txt#L16-L16)
> for developing or marketing it. ACD asks no recipient to request anything (Section 2.3), so
> whether an agency can give the licence of Section 8 at all is a question for that agency's
> counsel. A nonprofit that made the invention with federal funds must accept
> [*"a requirement that the contractor share royalties with the inventor"*](rounds/2026-12-27-us-35-usc-209-f-202-c-7-institution-patents-snapshot.txt#L20-L20).
> A royalty-free licence leaves no royalty to share. The standard clause, [37 CFR 401.14](https://www.ecfr.gov/current/title-37/section-401.14), asks the university to share the royalties it collects (paragraph (k)(2)), and we found nothing in it that forbids a free, non-exclusive licence. Its rule on manufacture in the United States covers exclusive licences only (paragraph (i)). It does ask for reasonable efforts to attract small businesses as licensees (paragraph (k)(4)). An agency may use other terms, so the funding agreement and the institution's own rules still decide.
>
> **The larger risk is losing title.** Under the same clause the agency may require the university to hand over title to an invention that it did not report, or did not elect to keep, in time (paragraphs (c) and (d)). Publishing the code can lead the agency to shorten the time to elect. After the handover the university keeps a licence of its own, with only a narrow right to sublicense, and keeps none if it did not report in time (paragraph (e)(1)). A licence it gave earlier stands better: the federal licensing rules say that they do not affect licences existing when the Government acquires title ([37 CFR 404.1(a)(2)](https://www.ecfr.gov/current/title-37/section-404.1)). But ACD-1.4 licenses patent claims, and an invention handed over before anyone files has none yet. The Government, not the university, would own the patent, and Section 8 may not reach it (errata E106 records the same gap). A university should report the invention and elect title before it publishes. The agency need not ask for title (paragraph (d)(2)), and we have not looked for cases.
>
> **This is an old question.** On `license-discuss` in 2016, about a US Army laboratory's
> proposed licence, Nigel Tzeng thought it would want
> [*"a ECL v2 style grant"*](rounds/2016-08-to-2017-03-license-discuss-arl-osl-cited-observed-1of2.txt#L283-L283)
> because another agency could otherwise release code that implements a patent it owns. Scott
> Peterson called it a problem
> [*"with no solution for which all parties are happy in all cases"*](rounds/2016-08-to-2017-03-license-discuss-arl-osl-cited-observed-1of2.txt#L251-L251).
> ACD-1.4 takes the recipient's side of it. ACD-1.6 and the 1.7 draft license only claims the
> Dedicator controls, but still promise not to assert the claims it owns against the same acts
> (their Section 2.5(b)), so an institution that cannot give that promise should not use them either.

**なぜこの問答を足すか**: 特許を持つ組織は使うのか、という問い（反論の地図 O13・ボトルネック B7）への答えは、これまで会社だけを場面にしていた。大学と公の研究所には、その事情のために作られ、OSI が承認した ECL-2.0 が在る。それを挙げずに「誰でも適用できる」（§16.3）とだけ書くと、審査者に先に指される。採用の手引きにも同じ注意を 1 項置いた。

**逆側**:

- **使えない採用者を自分から増やす答えである。** B2（適用は 1 件）と B7 に、大学と公の研究所という名の付いた 2 つの群が加わる。
- **限りを本文に入れることには反対も在った。** Brian Behlendorf 氏は ECL の審査で、誰の特許を集めたかという細部を [*"unnecessarily pushing"*](rounds/2007-04-license-discuss-ecl-1-0-behlendorf-employers-observed.txt#L43-L43) していると書き、個人を寄与者にする運用を勧めた（2007-04-30）。限りが無いこと自体は欠陥とは限らない。ただし ECL-2.0 は承認された。
- **ACD だけの広さではない所も在る。** Apache-2.0 も、許諾する者を動いた機関と同じ支配の下の組織の全部と定めるので、部門をまたぐ点は同じである。違いは、Apache-2.0 が届く請求を自分の寄与が必ず侵害するものに絞ることと、§8.4 がモデルと出力へ伸びることである。
- **特許を別の法人が持つ場合は扱いが変わる。** 大学の特許を技術移転の会社が持つなら、その会社は適用した者ではない。1.4 が届くのは、大学が *controlled* の定義（§8.5）に当たる請求だけである。
- 米国の 2 つの条は、道具が返した短い片で読んだ（2026-12-27 に別の読み手が同じ頁で確かめ、字は合った。209 条の (a) は独占の許諾だけの条件だが、(f) は *any license* なので、独占でない許諾にも掛かる）。規則（37 CFR part 404）は 2026-12-27 には読めなかった。日本の大学と国立研究開発法人の規則は調べていない。
- **（2026-12-31 追加・Hermes 作成）資金の契約の標準条項を全文で読んだ。** 読んだのは 35 U.S.C. 202 条の (a)〜(d)、37 CFR 401.14 の全文、37 CFR part 404 の全文（eCFR の API・2026-12-28 の版・2026-12-31 に取得）。`rounds/` に在るのは 202 条 (c)(7) の片だけで、2 つの規則は置いていない。判例は、発明の権利が法律だけで大学へ移ることは無いとした Stanford 対 Roche（563 U.S. 776・2011）の判決要旨と理由の一部だけを Cornell LII で読んだ。**有利な側**: 標準条項に、無償で独占でない許諾を禁じる語は見当たらない。part 404 は、政府が権利を得た時に在った許諾に影響しないと自ら定める。公開から 1 年の期間を過ぎれば米国の特許は原則として取れないので、機関が権利を求めて出願する余地は時間でも狭い。同じ危険は Apache-2.0 など特許を許諾するほかのライセンスにも在る。**不利な側**: 出願の前に発明ごと政府へ移ると、大学は特許の請求項を一度も持たない。1.6 と 1.7・1.8 の草案の 1.7 は、献呈者が持っていた出願から生まれた特許を拾うが、出願の前の発明は名指さない。譲受人を縛る 7.2(a) がここを救うかは、語だけでは決まらない。先に在った許諾が、まだ無い請求項について「在った」と言えるかも確かめていない。

### §9 MACHINE-GENERATED MATERIAL

**Q. 「権利が存在するか分からない」と書くのは利用者を不安にさせるだけでは。**

> **English:**
>
> The alternative is worse. A licence that presupposes a subsisting copyright,
> applied to material that may have none, tells the user something that might not
> be true, and the user still has to work out what happens if it is not.
> Section 9.3 is the operative part: You are not required to determine which
> parts are machine-generated, and no permission depends on that question, or on
> how any jurisdiction answers it, or on whether the answer changes. The
> uncertainty exists in the world; Section 9 keeps it off the user's path
> instead of pretending it away.
>
> **Mixed files.** On 2026-03-15 Pamela Chestek, a member of the License Committee, put these questions to another submission, the AI-MIT License, whose text asked the author to tick how much of the code was AI-generated. They fit ACD-1.4, so here are its answers.
>
> | The question | ACD-1.4 |
> |---|---|
> | Mixed content in one file: [*"what is your solution to that?"*](rounds/2026-03-license-review-ai-mit-chestek-not-responsive-observed.txt#L36-L36) | One grant for the whole file. The Dedicator claims nothing in the machine-generated parts (§9.2), and where a right does subsist in any part and this Dedication reaches it, the Dedication applies to it (§9.2). There is no box to tick |
> | [*"How will users know which code is which?"*](rounds/2026-03-license-review-ai-mit-chestek-not-responsive-observed.txt#L38-L39) | From ACD-1.4 they will not. Nothing in it asks anyone to mark the parts. It says that You need not determine this, and that no permission depends on it (§9.3) |
> | If only part is AI-generated, [*"does it matter that some of it is?"*](rounds/2026-03-license-review-ai-mit-chestek-not-responsive-observed.txt#L40-L40) | Not for what this Dedication permits (§9.3) |
> | [*"doesn't the user have to assume that someone owns copyright in the code and behave accordingly?"*](rounds/2026-03-license-review-ai-mit-chestek-not-responsive-observed.txt#L41-L42) | The user may assume it. If the owner is the Dedicator, or a contributor who became one (§2.6), nothing changes: the permission is already given, for a right that subsists now or is later held to (§9.2), and it asks for nothing in return (§10.1). If the owner is anyone else, yes |
>
> **Where that last "yes" bites.** This Dedication reaches only rights the Dedicator holds (§2.7). A part that someone added later under other terms, or a passage of another person's code that a tool reproduced, is outside it, and the file may not say so. The one help in the text is that a Dedicator who includes a contribution made on other terms undertakes to identify it (§2.6). Someone who needs to know which parts a machine wrote, for a copyright registration or a supply-chain record, learns nothing from ACD-1.4.
>
> Earlier the same day Chestek wrote of AI-MIT's statement that its author claims no copyright: [*"It doesn't matter whether the law would characterize the code as copyrightable"*](rounds/2026-03-license-review-ai-mit-chestek-contractual-statement-of-status-observed.txt#L43-L44), and [*"It gives adopters security about their use."*](rounds/2026-03-license-review-ai-mit-chestek-contractual-statement-of-status-observed.txt#L47-L47) Section 9.2 has a statement of the same kind. We do not offer those sentences as a view of ACD: they were about another text, which Chestek called [*"contractually adopted"*](rounds/2026-03-license-review-ai-mit-chestek-contractual-statement-of-status-observed.txt#L44-L44), while ACD-1.4 asks nobody to agree to it, and the version of AI-MIT that followed was one Chestek said [*"must be rejected"*](rounds/2026-03-license-review-ai-mit-chestek-not-responsive-observed.txt#L27-L27), because it assumed SPDX tags that had not been added. ACD-1.4 needs no such tag.

**2026-12-27 に足した（issue 21737）**: 「Mixed files」から後ろ。冊はこの通を「噛み合わない返信」の例としてだけ引いていた（`ACD-1.0.review-readings-6.md` §1.469）。**逆側**: 表の 2 行目と最後の行は不利な答えで、先に自分から書いた。Josh Berkus 氏も同じ会話で、混ざった計画から部品を写す人は何が当たるか分からないと書いた（`ACD-1.0.review-readings.md` §1.212 の表）。AI-MIT は 2026-03-19 に取り下げられたので、この問いに委員会が結論を出した記録は無い。

### §10 / §11 —— 「条件ではない」と繰り返すのはなぜか

**Q. §11.3（虚偽の endorsement 表示）は実質的な制限ではないのか。OSD 6 に触れないか。**

> **English:**
>
> Section 11.3 does not restrict anything, and it is drafted to make that
> unmistakable: "This Section states a limit of the Dedication's reach; it is not
> a condition upon You, and Section 10.1 is unaffected by it."
>
> Under ACD-1.4 §11.3, false representations of authorship, endorsement or association fall outside the Dedication’s reach. Merely retaining an accompanying notice does not constitute such a representation. Section 11.2 preserves truthful identification of origin. Whether someone can bring a claim for a misleading statement is a separate question.

**Q. §10.3「attribution の依頼は条件ではない」——では依頼に意味はあるのか。**

> **English:**
>
> Section 10.3 addresses a request expressed by the Dedicator in respect of the Work. A citation request in a README communicates the author’s preference. Under ACD it creates no condition, however emphatic the wording. A reviewer assessing any separate undertaking should identify its parties and terms.

**Q. §10.2 は、下流の写しからライセンスを剥がすことを許す。2015 年にこの性質は「理事会の方針判断を要する」と言われた。なぜもう 1 本承認すべきなのか。**（`against.md` #326 の合否・2026-11-15）

> **English:**
>
> Two reasons, and neither is that other licences got through. First, the
> question was answered on its merits when it was first raised: the chair's
> committee report of October 2015 said "I do not find the policy objections
> to the Free Public License persuasive", and the board approved that licence
> (now 0BSD) the next day. Second, the Open Source
> Definition does not require a licence to travel with the software, and the
> committee has read it that way since: its 2020 rationale for MIT-0 named the
> property ("remove the requirement that the copyright notice and permission
> notice be included in copies of the software") and recorded that "no one
> raised a substantive objection to its approval". I cite that as evidence of
> how the Definition has been read, not as a claim that ACD should pass because
> 0BSD, MIT-0 or the Unlicense did. Section 10.2 says in terms what those
> licences do by omission ("You need not ... reproduce any notice ... retain
> this file"), so that no one has to infer it.
>
> The cost is real and I state it rather than leave it to be found. A recipient
> who receives a copy with the notice removed cannot tell where it came from,
> and the warranty disclaimer is asserted against people who may never have
> seen it (`against.md` #41). Section 2.3 means such a recipient still holds
> every permission, but it does not tell them so. The board has never made the
> general policy decision that was asked for in 2015; if the OSI wants to make
> it, ACD is a fair case to make it on, because it states the property openly.

**逆側**: 理事会が方針として一般に決めた文は無く、2015 年の報告が例に引いた CC0 は承認されていない（#326 の残る逆側）。承認済みの 3 本を挙げることは、Piana 氏 2024-09-06 *"Please never use the "but license x does the same" argument."*（[`review-readings.md` §1.212](ACD-1.0.review-readings.md)）の形に読まれうるので、答えの芯を「先送り」と「OSD の読み」に置き、3 本は読みの材料として後ろに置いた（portfolio-50 の反例・2026-11-15）。最後の段は、方針の判断を自分から求めることになり、承認の時期を延ばしうる。（2026-11-15 訂正: 最後の段は「目立たないことを理由に先送りされた」を前提にしていたが、#326 の訂正どおり 2015-10-13 の報告は中身で答えていたので、「理事会が一般の方針として決めたことは無い」へ直した。）

#### 帰属ゼロ + 明示特許の組み合わせへの反対（2026-10・`against.md` #276 / #277 から・審査者より先に自分で立てる）

**出どころ**: 2026-10-11〜16 の `license-discuss` で、ACD と同じ組み合わせ（§10.2 の帰属ゼロ + §8 の特許許諾）だけを
取り出した 0BSD-P が「bad idea」と言われ 5 日で取り下げられ、続けて同じ提出者が逆側（AI 供給網での帰属の喪失を
ライセンスで解く MCAL）を出した。**どちらも ACD-1.0 を名指ししていない**し、委員会としての発言でもない（ただし Berkus 氏は License Committee の元委員長で、元理事である —— 2026-03-20 の議事録が理事の任期の終わりを記す）。
それでも (d) 来歴の連鎖 /(e) 「0BSD に特許許諾を足せばよい」/ MCAL の前提 の 3 つは**組み合わせそのものに当たる**ので、
問われる前に答えを置く。**条番号は 1.0 による**（"You" の定義だけは 1.0 が §1.4・1.3 が §1.6）。
**⚠ 答えきれないものは答えきれないと書く** —— Berkus 氏の *"Can you describe that use?"* には 1 例を説明できる
（学習されるために公開する著作物で、このリポジトリがそれに当たる）。**2 例目は述べられず、特許の半分を使う採用者もまだ無い。
採用の捏造は失格事由である**（`against.md` #276 (f)・2026-11-06 に「答えない」から改めた）。

**Q. §10.2 は通知の義務を全部外す。下流の受領者は、自分の手にあるものが Dedicator 由来だと示せず、§8 に依拠できないのではないか（"chain of custody"）。**

> **English:**
>
> Section 8.1 gives a direct grant from the Dedicator to "You", defined in Section
> 1.4 (Section 1.6 in ACD-1.4). A recipient relying on that grant need not derive it
> from each intermediary's licence. That does not exclude other routes: Section
> 8.1 expressly makes the licence sublicensable and transferable, and Section
> 8.4 grants on its terms. A recipient relying on a sublicense or transfer must
> identify the grantor's authority and the scope of that instrument. Those facts
> are distinct from the existence and scope of the Dedicator's direct ACD grant.
> Section 4.6 preserves what this Dedication gives a recipient even where an
> intermediary distributes under its own terms; it does not prove that any
> separate sublicense or transfer was authorised.
>
> What a recipient does have to show, if challenged, is a fact: that the
> infringement alleged is "caused by subject matter contained in the Work as
> made available by the Dedicator". That is a provenance question, and I accept
> that Section 10.2 makes it harder to answer from the copy in hand, because
> nothing obliges the notice to travel with it. An attribution condition would
> not prove provenance either, but it would make the evidence more likely to
> survive. That is a real cost of the design and I do not claim otherwise. What
> the text does about it is limited: Section 16.1 sets out the notice by which the Dedication is applied, Section
> 10.3 lets the Dedicator ask for one, and Section 11.2 preserves the right to
> state truthfully where the Work came from.
>
> Landley's description — that a patent grant with no attribution is close to abandoning the patent as against anyone practising the Work — is, as to effect, accurate for the claims and acts that §§8.1 and 8.4 reach, and it is the intended effect. ACD-1.4 §8.3 limits coverage to the acts those sections describe; the same patent can contain a claim, or cover an act, outside those grants, so the comparison to abandonment holds only within that boundary. They offer it as a reason not to want the combination; that is a judgement I do not ask anyone to share.

**Q. 特許を許すには、まずプロジェクトへ差分を提出する必要があるのではないか。寄与者と Dedicator は別なのか。**

> **English (ACD-1.4; the distinction also matters to the 1.0 record):**
>
> "Dedicator" and "contributor" are not mutually exclusive roles. Under Section
> 2.6, the person making a qualifying Contribution becomes a Dedicator as to it,
> unless that person states otherwise at submission. Sections 1.4, 2.7 and 8.5
> still limit what that person can give; accepting a patch is not evidence that
> its submitter owns every patent the combined project might practise.
>
> A contribution is not the only route. A rightsholder can apply the Dedication
> to material of its own under Section 16.3 without first submitting a patch to
> someone else's project. Conversely, merely receiving or using a Work does not
> make the recipient a Dedicator or cause its own patents to be licensed. For
> each asserted grant, identify who applied the text, to what material, in what
> capacity, and which claims and acts Sections 8.1 and 8.4 actually reach.
>
> ACD-1.0 Section 2.6 also makes a contributor a Dedicator as to the Contribution, unless the contributor states otherwise at the time of submission.
> Its text therefore never supported dismissing this question on the ground
> that Section 8.1 grants patents "by the Dedicator, not by contributors".

**2026-12-01 訂正**: `against-2.md` #276 (c) の二分と、この問答の「どの受領者も前の者の許諾を通じて特許許諾を持たない」という断定を改めた。直接の許諾が中間の許諾の鎖を要しないこと、サブライセンス・移転も許されること、寄与者もその寄与の Dedicator になりうることを分ける。いずれの経路も、特定の請求項への許諾や権限の立証を省く理由にはならない。寄与と元のプロジェクトの組合せの請求項が届くかという既存の問い（errata E95）も残る。

**Q. 特許の gap なら、0BSD に別個の特許許諾を足せば済む。新しいライセンスは要らないのではないか。**

> **English:**
>
> For the patent gap taken alone, that route is available, and nothing in this
> Dedication argues against using it. A project could write a rider or reuse one already published and reviewed. Identify its version, who grants which claims, whether computational results fall within scope, and what triggers termination. A bespoke rider adds drafting and review work; the cost of reusing a common rider is an empirical question. It can reach much the same effect as the one
> combination this Dedication is submitted for (Q1). What ACD adds there is one
> text that can be reviewed once, not an effect that could not be had otherwise. For combining works, this Dedication adds no
> attribution or notice-retention condition to pass downstream. That does not
> make the underlying grants interchangeable or remove the need for evidence:
> a recipient relying on Section 8 may still need to identify the Work, the
> Dedicator and the facts connecting the alleged infringement to the grant.
> Records can help establish that even though ACD does not require keeping them,
> as the chain-of-custody answer above explains. A separate patent rider also
> has to be read on its own terms.

**Q. AI 供給網では帰属が失われることが問題だとされている。帰属を条件にしない §10.2 は、その害に加担するのではないか。**

> **English:**
>
> The harm described is that notices do not travel. Under a licence that
> requires them, that loss is a compliance failure; under this Dedication it is
> not a breach, because there is nothing to comply with. I do not claim that
> this solves the problem. A recipient of a work under this Dedication may not
> learn where it came from, and the Dedication does nothing to prevent that.
>
> The design places provenance outside the licence. Section 6.5 explains that a
> permission an automated system cannot determine is no permission at all for a work meant to be learned from, and the permission is
> published in machine-readable form; records of origin are better carried by
> mechanisms built for them, such as SPDX or CycloneDX, which a recipient can
> keep without being obliged to. The only substantive reply in that thread
> located the remedy in the same place.
>
> None of this removes the need of an author who wants attribution preserved.
> Such an author should choose a licence with an attribution condition. This
> Dedication is not offered as the right instrument for every work, only as an
> available one for authors who want to impose nothing.

#### §11.4 が答えている、いま生きている原理的な反対（2026-08・一次資料）

OpenMDW-1.1 の審査で、著作権侵害の主張を終了の引き金にすることへ、次の反対が出ている
（アーカイブ本文より）:

> "The reason for treating patent and copyright infringement differently is that **copyright
> infringement requires copying**. That means that there was a volitional act … on the part of the
> licensor, and the license gives them **blanket immunity** for that act. … So what you are
> proposing is that **a completely non-culpable party has to give up a claim** against what might
> be a deliberate, intentional, unlawful act… This seems to me to be **antithetical to open source
> principles** — open source developers get exploited enough without being exploited by their own
> community. If the model provider believes their deliberate use of someone else's copyrighted
> work is non-infringing they should be **willing to defend the claim, not absolve themselves of
> liability through contract**."

**主張されている原理は 2 つある**: (a) ライセンスは、**落ち度のない第三者に請求権を放棄させて
はならない**。(b) 提供者は、**契約によって自らの責任を免れてはならない**。

**ACD-1.0 はどちらの形も持たない。** 終了の引き金が無いので (a) の構造が作れず、
そして **§11.4 が (a) を明文で否定している** ——「本 Dedication は Covered Rights、§8 が述べる
特許クレーム、§12 の範囲の Moral Rights に及ぶ。**それ以外には及ばない。**…
**Dedicator 以外の者が保持する権利の下では、いかなる許諾も与えない**」。§11.4 は元来
**個人データや第三者の権利**のために書かれた条項だが、**「他人の請求権に触れない」という同じ
性質**が、この反対の中心にある心配をそのまま外している。

**(b) については、正直に線を引く。** ACD-1.0 も §13 / §14 で warranty と liability を否認して
おり、**それは「契約による免責」の一種である**。氏の批判が向いているのは「**第三者の請求権を
消す**」形であって、「自分は保証しないと述べる」形ではない —— 後者はほぼすべての OSI 承認済み
ライセンスが持つ。**両者を混ぜて「我々は該当しない」と言わないために、ここに書き分けておく。**

**この記録は ACD-1.0 が何かを満たすことの証明ではない。** 誰も ACD-1.0 について述べていない。
ここにあるのは、**いま審査の場で主張されている原理**と、**その原理に対して本文のどの条項が
働くか**の対応づけだけである。


**Q. §11.4 の第 2 文（1.4 の *"It reaches nothing else"*、1.5 草案は 6.1 で、本文の語が与えるものを超えては黙示に何も与えないと述べる）は何のために在るのか。付与していないものを付与しないと言う必要は無いのでは。**

問いの元は Pamela Chestek 氏 2022-07-04（`license-review`・Open Logistics License の審査）—— 黙示の許諾を外す文について *"What is this sentence designed to do?"*、[*"It's not necessary to say that there is no grant of what is not granted."*](rounds/2022-04-license-review-open-logistics-license-observed-2of15.txt#L176-L177)（portfolio-d7 の採掘・5e が回した）。

> **English (ACD-1.4 and the 1.5 draft):**
>
> It is there for the patent licence. Section 8.4 reaches a claim only where the
> feature that infringes it results, in whole or in part, from the content of the Work (a feature the Work teaches or embodies is taken so to result), and Section 15.1 tells a reader to prefer the
> reading that grants more. Without a sentence that closes implication, a recipient could argue
> that the copyright licence in Section 4 carries an implied licence under the Dedicator's other
> patents, past the limit Section 8.4 draws. In ACD-1.4 this is the only sentence that does that:
> no other sentence in the text excludes a licence by implication (Section 2.5's estoppel binds the
> Dedicator and grants nothing). Approved licences use the same kind
> of sentence: MPL-2.0 Section 2.3, "No additional rights or licenses will be implied from the
> distribution or licensing of Covered Software under this License", and EPL-2.0 Section 7,
> "whether expressly, by implication, estoppel or otherwise".
>
> Against that: in ACD-1.4 the sentence says more than it needs to. "It reaches nothing else" is
> followed by a "save that" for the covenants in Section 5 only, so it is true of grants and of those covenants but not of everything the text does (the authorisation and the waiver as to technological measures in Section 5.2 are neither), and we have recorded that as a defect
> (self-audit section 3zd, low severity). The 1.5 draft replaces it with the narrower sentence
> quoted above, which closes implication and claims nothing about reach. Neither sentence can
> exclude an implied licence or exhaustion that a law gives regardless of the text.
>
> *(Note 2026-12-19: ACD-1.5 was finalised on 2026-12-04 with that narrower sentence as its Section 6.1. ACD-1.6 narrows it again: its Section 6.1 "gives no patent licence by implication beyond what its words give", and adds "It nevertheless excludes no licence that the law implies from the Dedicator's own supply of the Work or anything else". In ACD-1.6 the sentence closes implication only for a patent licence, which is the purpose this answer gives, and leaves in place a licence the law implies from the Dedicator's own supply. The same first sentence also says that it "does not displace an exception or limitation that a statute places on a right, or the exhaustion of a right": in ACD-1.6 the text itself states part of that limit, for exhaustion and, through the sentence quoted above, for a licence the law implies "from the Dedicator's own supply of the Work or anything else". For any other licence a law implies, the text states nothing, and only the limit in the last sentence of this answer applies. (Addition 2026-12-19, from the draft editor's check; narrowed the same day to "part of that limit" on the draft editor's and the integrator's checks.))*

> *(Corrected 2026-11-24: it also cited EPL-2.0 "Section 5"; the sentence is in Section 7, GENERAL. And this answer first gave §8.4's limit in the words of 1.1 to 1.3, "only claims whose infringement depends upon the use of the Work"; ACD-1.4 states it by the infringing feature.)*

**逆側**: Chestek 氏の問いは別のライセンスの、許諾の条が既に範囲を定めている文についてのもので、ACD の §15.1（広い読みが勝つ）のような解釈の規則と並んだ場面ではない。ACD がこの文を要するのは §15.1 を持つからで、§15.1 を持たないライセンスに同じ理由は立たない —— 問いは「§15.1 が無ければ要らない文ではないか」へ移りうる。

（「声や写真を出した人の死後」の問いは、人格権の死後の問いの次 —— [`review-responses-clauses-2.md`](ACD-1.0.review-responses-clauses-2.md) の §12.4 の問いの下に在る）

**§12 MORAL RIGHTS 以降の問い（§12 の人格権、AI 生成物の地位、§6.1 の明示の許しが規範を育てるか、§13 / §14 の非対称、本文を同梱しない受領者への免責の実効性、許諾と終了の射程、条件を果たせない頒布形態）は 2026-12-02 に [`ACD-1.0.review-responses-clauses-2.md`](ACD-1.0.review-responses-clauses-2.md) へ無改変で移した**（この file が行数の予算 900 を越えたため）。

**§15 / §16 —— §15・§16 の問い（未登録の識別子・準拠法・本文の改変・ライセンスの外の説明）は 2026-11-27 に [`ACD-1.0.review-responses-boilerplate.md`](ACD-1.0.review-responses-boilerplate.md) の「§15 / §16（第 1 層から移した）」へ移した**（この file が 900 行の目安を越えたので、定型条項と解釈条項を扱う別冊へ・中身は変えていない）。

## 第 2 層 —— 定型条項と解釈条項への攻撃（別冊）

**Q22〜Q33 は [`ACD-1.0.review-responses-boilerplate.md`](ACD-1.0.review-responses-boilerplate.md) にある。**
「条文を読んだ上で、その書き方は効かないと言ってくる」種類の指摘——構成の指針（§15.1）、
contra proferentem の排除（ACD-1.4 の §15.6・1.0 の §15.3）、不行使の扱い（ACD-1.4 の §2.2 の末文・1.0 の §15.5）、倒産（§2.9）、反 DRM（§5.2(a)）、
追加条件（§5.2(b)）、データベース権（§7）、全大文字（§13・§14）、法域固有の論点、
1.0 承認後の 1.1 の扱い、機械を "You" に含める理由——を扱う。**番号は動かしていない。**
