---
file: LICENSES/ACD-1.0.review-responses-boilerplate.md
audience: ai, human (提出者), 監査人, 第三者全般
last-updated: 2026-12-29
canonical-ref: LICENSES/ACD-1.0.review-responses-clauses.md (第 1 層・条項別) / LICENSES/ACD-1.0.txt (凍結中の本文・唯一の権威)
---

# ACD-1.0 — 想定問答（定型条項・解釈条項への攻撃）

> **版の注（2026-11-29・72）**: 題は ACD-1.0 だが、英語の答えの条番号と語の多くは後から **ACD-1.4** へ書き換えてある（§15.2 の切り離し・§15.3 の準拠法・§15.4 の正文・§15.6 の解釈の準則・§16.4 の翻訳）。版を名乗らない条番号は 1.4 の番号として読む。2026-11-29 に 1.0 と 1.4 の表で当て直し、1.0 の語や番号が残っていた所は 1.4 に揃えるか、1.0 と名乗る形にした。「ACD-1.0」を名乗る文は 1.0 について述べる。

> **この文書の "I" は誰か（2026-11-25）**: 英語の引用ブロックの一人称は、AI のモデル（Claude）が書いた想定の声で、オーナー（横井雄太）の言葉ではない。リストへ送る文でもない —— 投稿と返信は、オーナーが自分の言葉で書く（B14・`REVISION-PROTOCOL.md` ゲート 0）。**In English:** where a quoted block below says "I", an AI model wrote it as a possible line of answer. It is not the steward speaking, and it is not text to be sent to a list.

**本書は `ACD-1.0.review-responses-clauses.md` の第 2 層である。** 条項別の第 1 層（§2〜§16 を
条ごとに読む）はそちらに、総論・OSD 逐条・認める弱点・議論の進め方は
`ACD-1.0.review-responses.md` にある。

**なぜ分けたか**: 2026-09-20 に条項別の分冊が 952 行になり、advisory 予算（900 行）を超えた。
**BLOCKING（1,000 行）に当たってから動くのでは遅い**ので、既にあった境界——第 1 層と第 2 層——で
切り出した。**Q 番号は動かしていない**（Q22〜Q33 のまま）。他文書からの参照は
`Q26` のように番号で書かれているので、**番号を振り直せば参照だけが静かに壊れる。**

**本書は非規範。** ここに書いた回答が ACD-1.0 の意味を変えることはない。本文が唯一の権威である。

---

## 第 2 層 —— 定型条項と解釈条項への攻撃

ここから先は、**条文を読んだ上で「その書き方は効かない」と言ってくる**種類の指摘を扱う。第 1 層（上）が「何を意味するのか」への答えだとすれば、第 2 層は「**その意味を裁判所が認めるのか**」への答えである。答えの型はほぼ共通で、**「拘束できるとは言っていない。構成の指針として置いてある」**になる。

### §15 / §16（第 1 層から移した・2026-11-27）

第 1 層（`ACD-1.0.review-responses-clauses.md`）に在った §15・§16 の 4 問を、中身を変えずにここへ移した。

**Q. §16.1 は、まだ割り当てられていない SPDX 識別子を書けと指示している。これは誤りではないのか。**

> **English:**
>
> For ACD-1.0, yes. Its notice used the bare identifier; the frozen text and erratum E1 preserve that historical defect. For the submission candidate, the notice ACD-1.4 §16.1 recommends reads `SPDX-License-Identifier: ACD-1.4 (LicenseRef-ACD-1.4 while not on the SPDX License List)`, and a notice in a form §16.2 names also suffices. Section 16.2 separately describes sufficient notice under ACD. That provision establishes neither a future SPDX identifier nor how any particular scanner will classify a file.

**なぜこう答えるか**: **自分の文書が読み手に誤った行動を指示している**のは、精度の問題では
なく実害である。隠して指摘されるより、severity を自分で「最も高い」と述べたうえで、
**なぜ今直さないのか**を説明するほうが強い。凍結の理由（審査対象が動くと審査が無意味になる）
は、こちらの都合ではなく**審査側の利益**である点を明示する。

なお **FAQ には利用者向けの答え（`LicenseRef-ACD-1.0` を使う）が既にあった**が、
**審査者が突く場所での準備が無かった** —— 同じ欠陥について「使う側にどう案内するか」と
「審査でどう答えるか」は別に用意する必要がある。


**Q. §15.3（1.0 の §15.7）で準拠法を定めないのは欠陥では。**

> **English (ACD-1.4):**
>
> It is a choice, and it has a cost. Section 15.3 says that this Dedication "specifies no
> governing law and no forum".
>
> The Board has stated a view on such clauses. Announcing the approval of the Open Logistics
> License 1.3 in March 2023, Pamela Chestek, then chair of the License Committee, wrote that it
> "does not believe that choice of law provisions are necessary or advisable in open source
> licenses". That is a comment on drafting, not a requirement. Licences that do choose have been
> approved: MPL-2.0 points to the defendant's place, EUPL-1.2 and OSL-3.0 to the licensor's. Of
> 56 approved texts we compared, 37 choose neither a governing law nor a court, among them Apache-2.0,
> EPL-2.0, and the GPL family.
>
> Our own reason is that anyone, anywhere, may apply this text (Section 16.3). A fixed country
> would be foreign to most of them, and a clause tied to the Dedicator's place would make the
> recipient find out where that is, which the notice in Section 16.1 does not ask the Dedicator
> to state.
>
> The cost falls on both sides. Neither can tell from the text which law will decide whether
> the Dedication was validly made or can be withdrawn, and a Work with several Dedicators may
> come under several laws. Pamela Chestek had put the Dedicator's side of it on `license-review`
> in December 2022: without such a clause, "doesn't the private individual licensor end up not
> knowing under what country's laws they might be sued?" That can be said of anyone who applies
> this text as an individual. (In February 2025 Chestek wrote, "in my personal capacity", that defining
> jurisdiction "only causes more problems that it solves". Each remark was about another licence.)
>
> The text lowers that cost and does not remove it. You need not determine whether the surrender,
> either patent licence, or the moral-rights waiver works in a given country (Sections 4.4, 8.6,
> and 12.2), and a provision held invalid in one is to be reformed or severed there only (Section
> 15.2). None of that says which law a court will apply. No lawyer has checked this answer.

**なぜこう答えるか（2026-12-26 に書き直した・issue 21644）**: 旧い答えの理由は「受諾を要しない一方的な許しに準拠法を課すと、受け手が同意していない条項を主張することになり、受諾が必要だったという議論を招く」の 1 つだけだった。**この理由は自分の本文に返ってくる** —— §13・§14 の免責、§15.1 の読みの規則、§15.4 の英語の正文も、受け手が同意していない条項である。同じ理由なら、それらも置けない。審査者が最初に返せる所なので、答えの理由から外した。代わりに、手元の記録に在ったのにこの答えが引いていなかったものを置いた。

- **理事会の付言**: [Open Logistics License 1.3 の承認の告知](rounds/2022-04-license-review-open-logistics-license-observed-15of15.txt#L101-L102)（`against-2.md` #254・`review-outcomes.md` §1.116）。
- **同じ向きの文（どちらも委員会の立場として書かれた文ではない —— Smith 氏の通に委員の肩書は無く、委員会へ招く動議は 2025-04-18、Chestek 氏の 2025-02-14 の署名は *"in my personal capacity"*）**: McCoy Smith 氏 2022-04-15 *"I think current practice is to disfavor licenses with choice of law clauses"*（[原文](rounds/2022-04-license-review-open-logistics-license-observed-1of15.txt#L278-L279)）、Chestek 氏 2025-02-14（[原文](rounds/2025-02-license-review-modelgo-zero-chestek-undefined-annexes-observed.txt#L27-L33)）。
- **承認済みの本文の数え**: 56 本のうち 37 本が準拠法も裁判地も選ばない（[2026-12-09 の写しと数え](rounds/2026-12-09-approved-licences-governing-law-and-forum-spdx-snapshot.txt#L74-L74)）。

**逆側**:
1. 理事会の付言は好みで、選ばないことを承認の理由にした文ではない。選ぶ条は OSD 違反ではないとしてきた、という回顧も在る（Berkus 氏 2025-05-15・`review-readings-7.md` §1.497）。
2. いちばん重い反対は、費用を負うのが献呈者の側だという Chestek 氏の問いである（[2022-12-12 の原文](rounds/2022-12-license-review-oll-chestek-choice-of-law-empowers-individual-observed.txt#L43-L50)）。同氏は同じ通の、この問いより前の段落で、合衆国ではインターネット取引の契約（[*"terms of use, for example"*](rounds/2022-12-license-review-oll-chestek-choice-of-law-empowers-individual-observed.txt#L36-L37)）の準拠法の条は執行できると述べたあとに [*"But then it's not really that big a deal for most purposes."*](rounds/2022-12-license-review-oll-chestek-choice-of-law-empowers-individual-observed.txt#L33-L39) と書いた（この問いについて述べた文ではない）。Piana 氏は 2022-12-14 に、Chestek 氏の別の通（準拠法の条は確かさを与える点で有益だと最近説得された、という通）に答えて、公のライセンスについては自分の意見は正反対だと書き（[10of15](rounds/2022-04-license-review-open-logistics-license-observed-10of15.txt#L467-L467)）、Chestek 氏は *"Yes, it does, thanks very much."*（[11of15](rounds/2022-04-license-review-open-logistics-license-observed-11of15.txt#L25-L25)）と返した。説明が分かったという返事で、上の問いへの答えでも、問いの取り下げでもない。答えは反論せず、費用として認めた。
3. 欧州連合の契約の側では Rome I 4 条 2 項が献呈者の常居所を指す読みが在る（`QUESTIONS-FOR-COUNSEL.md` 7・未回答）。「どの法か全く分からない」とまでは言えないので、答えは *from the text* と限った。
4. 56 本は承認済みの全部ではなく、選ばない理由も数えからは分からない。

**引く版**: 答えは出す版 ACD-1.4 の番号で書いた。適用中の ACD-1.6 と 1.7 草案では §9.3 で、語は *"specifies neither governing law nor forum"*（1.7 草案）。1.0 の §15.7 に在った *"intended to operate under the law of each jurisdiction in which the Work is used"* は 1.4 で外れている（`ACD-1.4-CHANGELIST.md` の T92・批判は `against.md` #23）。

**Q. §16.4 は本文の改変を禁じている。ライセンス文書自体が自由でないのは矛盾では。**

> **English:**
>
> Section 16.6 draws the line: Sections 16.4 and 16.5 govern *this text as a
> document*, and Section 10.5 states that nothing in Section 16 is a condition on
> Your use of the Work. ACD-1.4 §16.4 permits making a modified text and distributing it under a name that does not contain "Autonomous Commons Dedication" and an identifier that does not contain "ACD-" followed by a digit, regardless of case (the Steward's new versions aside). It also addresses translations and identified machine-readable re-encodings. The practical reason for the naming rule is straightforward: if "ACD-1.4" could name a modified text, the identifier would stop
> carrying information, and Section 16.2 makes the identifier alone sufficient
> notice. Section 16.4 lets a translation carry the name if it is identified as a
> translation and states that the English text prevails, and Section 15.4 keeps English
> authoritative so that a translation cannot change the terms.

**続き —— 審査者は、本文の見え消し（redline）を配れるのか。（2026-12-26 追加・#21623）**

> **English (ACD-1.4):** **Reviewers do circulate marked-up comparisons, so this is a practical question.** In September 2026 McCoy Smith, whom OSI's site names as chair of its License Committee, wrote [*"To ease review, I've done a redline of these two licenses"*](rounds/2026-09-07-license-review-modelgo-call-for-comments.txt#L48), and posted it in a public repository under a file name that carries both licences' names and version numbers. **The words of Section 16.4 do not mention such a file, and that is a gap.** The Section names three things that may go out under the name: the Steward's new version, a translation, and a re-encoding with the words unchanged. A comparison shows changed words, so it is none of these, and a reader can argue that what is not on the list is not allowed.
>
> **The better reading is that a comparison is not "a modified text" under the name.** Section 16.4 says what the rule is for: "so that each name and identifier in this family continues to denote one fixed text". A file that marks every added and deleted word, and says which texts it compares, leaves the reader in no doubt about what the fixed text says. Lawrence Rosen drew a similar line in 2002, explaining a claim of copyright in the text of a draft licence: the concern was people circulating [*"non-redlined modifications of my draft license"*](rounds/2002-06-license-discuss-afl-rosen-copyright-in-license-text-version-control-observed.txt#L45). **A reviewer does not have to rely on that reading.** Making a comparison "is not restricted", in the Section's own words, and neither is passing on the full text of ACD-1.4 verbatim beside any other text. The dossier publishes a comparison with the version the list received, [`REDLINE-1.0-TO-1.4.txt`](REDLINE-1.0-TO-1.4.txt), and a comparison with another licence can be given a name of its own, without "Autonomous Commons Dedication" and without "ACD-" followed by a digit. None of this touches the software: Section 16.6 says Sections 16.4 and 16.5 "are not terms of the Work".

**なぜこう答えるか**: 抜粋と注釈は 2026-11-15 に検討し、本文を変えないと決めた（`ACD-1.4-SECOND-CLARITY-TRIAL.md` §14.35）。その理由 (a) は「批評は本文を引く別の著作物で、改変した本文ではない」だったが、見え消しは変えた語そのものを本文の並びに載せるので、同じ理由では答えきれない。だから割れることを先に認め、割れに触れない配り方を示す。

**⚠ 逆側**: (1) 例外を並べた条では、並んでいないものは外れると読まれやすい。上の「良い読み」は、目的の句（*so that …*）に頼っている。(2) Rosen 氏の文は自分の下書きの著作権についてで、見え消しを配ってよいと書いた文ではない。(3) 委員長の見え消しは 2 本とも ModelGo のもので、ACD についての発言ではない。(4) 名を付け替えれば済むという案内は、審査者に手間を求める。GPL-3.0 は、本文を変えることそのものを許していない（*"changing it is not allowed"*・`rounds/2026-11-18-gpl-3-0-header-spdx-snapshot.txt`）が、本文の改変を縛る文が承認を妨げなかったことを示すだけで、この割れには答えない。**1.7 の草案では**: 10.5 も (a) 翻訳・(b) 語を変えない再符号化・(c) Steward の新しい版だけを並べるので、同じ割れが残る。閉じるなら、語の候補は 10.5 に足す 1 項 *"a comparison that marks every change from this text"*（9 語。前後の *and* とセミコロンの組み替えが要る）である。まだ反例を当てていない。固定の前に条の設計は動かさないと決めた（合議の議題 187・2026-12-26）ので、1.7 には入れず、1.8 の材料とする。

---

**Q. ライセンスの外の説明は、裁判で読みを直せない。ドシエが与えている読みは、本文の中に入っているのか。（2026-11-11 追加）**

問いの元は Pamela Chestek 氏 —— 2019-10-29（`license-review`・ESA Permissive PL 2.3 について、*"under US law"* と限って。EU 加盟国の法で FAQ がどう使われるかは、同じ通で問いとして尋ねている）*"it is only the Licensor's intent, not the license /steward's /intent that matters."*、2026-09-01（`license-review`）*"there is no requirement for a court to consider statements outside the four corners of the license itself"*、*"So you can't count on FAQs to prevent an unintended interpretation."*（`rounds/2004-to-2026-license-lists-bare-licence-and-extrinsic-statements-observed.txt`）。

> **English (ACD-1.4):**
>
> We agree with the premise. Where someone other than the Steward applies the Dedication under
> Section 16.3, our dossier is a non-party's statement. In ACD-1.4 the Steward appears only
> in Sections 16.4 and 16.5, which Section 16.6 says "bind no one in respect of the Work", so the dossier alone cannot settle how another Dedicator’s grant will be construed. A reader can check these interpretive provisions in the instrument itself: the
> reason sentences in Sections 6.5 and 8.2 (1.4 removed those of Sections 8.3 and 8.4), and the construction rules in Sections 15.1
> and 15.6. For the split between Sections 8.1 and 8.4, the text itself says the Section 8.1
> proviso is "deliberately absent" from Section 8.4, that "Section 8.1 alone governs a feature
> added to the Work", and that Section 8.4 reaches a claim only where the infringing feature
> "results, in whole or in part, from the content of the Work". Whether a court reads that as two
> tests, or as one limit taken away and put back, is still open. We have not checked every
> reading the dossier supplies against the 1.4 text.

**なぜこう答えるか**: 前提には同意する。ドシエは本文の外の説明で、§16.3 によって誰でも適用できる以上、争いの当事者は steward でないことが多い。だから読みの答えは本文の理由の文と解釈の規則にしか置けない。§8.1 と §8.4 の分け方は本文に明記した（1.4 の §8.4 は *"is deliberately absent from Section 8.4"* と言い、1.0〜1.3 に在った理由の文は外した）が、それが 2 つの試験と読まれるか、外した限定を戻しただけと読まれるかは開いている（`QUESTIONS-FOR-COUNSEL.md` 2(f)）。どの理由の文を本文の外へ出せるか（`against.md` #295）は、1.4 を確定するまで開いている。portfolio-aa が審査者の問いを当てて残った 1 件である。

### Q22. §15.1（語が許す範囲で最も広く読め）——当事者が裁判所に読み方を指示できるのか

> **English:**
>
> No, and Section 15.1 does not try to. It names no court. It says how the Dedication "is to be construed", and whether a court follows that is for the court and the law it applies. It states the grantor's intent, which a court may weigh when a term can bear two readings.
>
> **What the clause cannot do comes first.** It is not a substitute for clear words. A former chair of the License Committee wrote about another submission in June 2026 that [*"Canons of contract interpretation do not save the day."*](rounds/2026-06-license-review-mutual-drafting-and-canons-observed.txt#L178) Having to invoke one already means the result may not be the one intended. That applies here too, and this document has its own example: in 1.0 to 1.3 the reach of Section 8.4 could be read more than one way, and the presence of Section 15.1 did not settle it. ACD-1.4 changed the words. So Section 15.1 is not offered as an answer to OSI's standard on ambiguity; an ambiguous clause has to be judged on its own words.
>
> **What it does do is narrower.** It fixes a direction for the doubt that is left after the words have been read: "the reading that grants more to You prevails". Under Section 5.2(c) the Dedicator agrees not to assert that a permission is narrower than Section 15.1 requires it to be read. Section 5.3 says who may rely on that covenant, and only so far as the jurisdiction gives effect to such reliance. And it speaks only "in respect of the Work".
>
> **An approved licence does the same kind of thing.** GPL-3.0 Section 6 fixes a direction for doubt about one definition: [*"doubtful cases shall be resolved in favor of coverage"*](rounds/2007-06-license-discuss-gplv3-dibona-submission-patent-downstream-recipients-observed.txt#L332). Its Section 17 goes further than Section 15.1 and addresses courts by name: if its disclaimers cannot take effect as written, [*"reviewing courts shall apply local law that most closely approximates an absolute waiver of all civil liability in connection with the Program"*](rounds/2007-06-license-discuss-gplv3-dibona-submission-patent-downstream-recipients-observed.txt#L647-L649). These show that a text which speaks to its own construction is not a new device. They do not show that Section 15.1 is well drafted: each covers one point, and Section 15.1 covers every permission in the document.
>
> **It does not bind the recipient.** Lawrence Rosen asked in 2003 [*"How can a licensee be bound to interpretive language in a \*mere\* copyright license?"*](rounds/2003-01-license-discuss-derivative-work-rosen-interpretive-observed.txt#L32-L33) Rosen was writing about the GPL and derivative works, and had just asked, of a copyright license that is to be interpreted under copyright law, [*"why would a court construct anything more than what the statutory or case law requires?"*](rounds/2003-01-license-discuss-derivative-work-rosen-interpretive-observed.txt#L31-L32) Section 15.1 lays no duty on the recipient. The party it is turned against is the one that made the grant. That answers the question about the recipient. The question about the court stays open, as the first paragraph says.

**なぜこう答えるか（2026-12-26 に書き直した）**: 旧い答えは「意図の表明であって、裁判所への指示ではない」とだけ述べ、終わりに、規則が何も足さないという批判には争わない、費用は 1 文だけだ、と書いていた。`review-readings.md` §1.196 は、この答えが Chestek 氏の文（解釈の規則は救いにならない）に直接は当たらないと記録していた。先に認めるのは、規則が語の代わりにならないことである。§8.4 が 1.4 で語の直しを要した事実（`ACD-1.0.gap-measurements.md` §1.136）は同じ文書の実例なので、こちらから出す。GPL-3.0 の 2 つの文は、この種類の文が承認済みの本に在ることだけを示すために引く。

**⚠ 逆側**: (1) Chestek 氏の文は契約の解釈について書かれ、ACD に向けたものではない。ACD に当てるのは我々である。(2) 同氏は同じ通で、曖昧さの無い本文は [*"an impossibility, but we do the best we can"*](rounds/2026-06-license-review-mutual-drafting-and-canons-observed.txt#L182-L183) とも書いた。語で閉じきれない場面が残ること自体は責められていないが、規則を置けばよいとも言っていない。(3) GPL-3.0 §6 は消費者向け製品の定義 1 つの規則で、覆う側に解くと頒布者の義務が増える。§17 は許諾する側を守る向きである。どちらも「許しを広く読む」一般の規則の先例ではない。審査でこの 2 つの文が論じられたかは確かめていない。(4) 規則が全部の許しに及ぶことは、費用が献呈者に寄ることでもある（Q22b）。(5) 承認済みの全数で同じ型の文を数えていない。

### Q22b. §15.1 は、どちら向きに効くのか ——特許許諾まで広げてしまうのではないか

> **English:**
>
> Section 15.1 directs a choice between meanings the words can bear toward
> the meaning that grants more in respect of the Work. Whether a court gives
> effect to that direction depends on applicable law. Applied to Section 8.4 —
> whose causal boundary was not defined in 1.0 to 1.3 (1.4 states a
> test) — the uncertainty does not sit evenly: it resolves outward. A Dedicator
> with a patent portfolio should assume the wider reading of Section 8.4, not the
> narrower one, subject to whether a court gives effect to the direction. It is the
> same cost Section 8.4 already carries — an organisation that wants to keep its
> patents should not use this instrument — and Section 15.1 sharpens it rather
> than creating it. It does not supply a missing causal fact: ACD-1.4 still
> asks whether the feature results, in whole or in part, from the Work's content.
>
> Section 5.2(c) separately promises not to assert a narrower reading than
> Section 15.1 requires. The scope and enforceability of that promise remain
> questions in their own right. Neither clause guarantees the outcome of a
> dispute or establishes that an ambiguity has no material effect.
>
> **Why the clause stays anyway.** Two reasons, and the second matters more for this review.
> First, an instrument whose whole claim is that it imposes no condition cannot also have its
> ambiguities resolved against the recipient; that would defeat the thing it exists to do.
> Second, **a construction rule that fixes the direction is how ambiguity is kept from having
> substantive effect.** Without Section 15.1 an ambiguous clause could be argued to
> narrow a permission; with it, the text says the wider reading prevails in respect of the
> Work, and Section 5.2(c) bars the Dedicator from asserting the narrower one. Removing the
> rule would make the text look simpler and make its permissions less certain.
>
> Specifying the direction is a reason to retain the rule, not proof of compliance with
> OSI's new-license standard on ambiguity. A reviewer must still assess the possible
> readings and their practical effects; unclear patent scope can matter even when both
> readings favor a recipient relative to having no patent permission. The dossier records
> a counterexample: the competing readings of Section 8.4 affected the grant and called
> for a text change in 1.4 despite Section 15.1 (`ACD-1.0.gap-measurements.md` §1.136,
> standard 3).

**背景**: 2026-09-14 の外部レビューは「利用者保護には有利だが、ライセンサーの特許許諾範囲なども広がり得る」と指摘した（Q22 は §15.1 の執行可能性を扱い、どちら向きに効くかは扱っていなかった）。**これは我々に不利な方向の事実なので、先に述べる。** §8.4 の因果の境界が 1.0〜1.3 で未定義だったことは既に認めており（直前の問答）、§15.1 はその不確かさを「広い方に転ぶ」に変える。特許を持つ採用者にとっての費用は、§8.4 単独で見るより重い。ただし、§15.1 は語が取りうる意味と適用法の限界の内側で働き、誰が紛争に勝つかをあらかじめ決定するものではない。

**そのうえで条項は残す**。理由は 2 つで、**2 つ目が審査では効く** —— 第 1 に、無条件を掲げる文書が曖昧さを受領者不利に解かれてはならない。第 2 に、**解釈規則は、曖昧さが実質的効果を持つのを防ぐ機構である。** 承認基準の 1 つが「曖昧さが重大な効果を持たないこと」なので、**§15.1 を外すと、曖昧な条項が許諾を*狭める*方向に主張されうるようになる。** **外せばテキストは簡単に見え、許諾は不確かになる。** ただし方向の指定は基準 3 の充足の証明ではない（§8.4 の反例・次の段）。

**審査基準との関係**: [OSI の新ライセンス基準3](https://opensource.org/licenses/review-process) は、曖昧さが適用に重大な効果を持たないことを問う。広く読むという方向を指定しても、どこまで広いか、どの権利や行為に及ぶかという実質的な疑問が自動的に解消するわけではない。§8.4 の境界の評価は引き続き必要である。

### Q23. §15.6（1.0 の §15.3・contra proferentem を排除する）——排除できるのか

**⚠ この項目は 2026-09-19 に書き直した。** 旧版の答えは **2 つの canon を 1 つとして扱っており、
その混同は 1.1 が §15.3 を落としたときの理由にもそのまま入っていた**（errata E25・`against.md` #159）。
**旧文はここに引き写さない**（引用すると誤った読みがもう 1 部増える）—— 差分は
`git log -p -- LICENSES/ACD-1.0.review-responses-clauses.md` で読める。

> **English:**
>
> The clause names two canons, and in this instrument they do not run the same
> way.
>
> The second — that a grant is construed narrowly against the grantee — runs
> against the recipient, and Section 15.1 already says the opposite in terms:
> the reading that grants more to You prevails.
>
> The first — contra proferentem, which resolves ambiguity against the drafter —
> runs *in the recipient's favour*, because the drafter here is the party giving
> everything away. For the permissions it points the same way as Section 15.1,
> not against it, so there the clause does no work that Section 15.1 does not
> already do.
>
> For the disclaimers it does work, and in the Dedicator's favour. Sections 13
> and 14 protect the Dedicator. Where a rule against the drafter applies, it
> would resolve a doubt in those Sections for the person who suffered the loss.
> Section 15.6 disapplies the rule for the whole Dedication, those Sections
> included. Section 15.1 may not make up for that: it speaks of the widest
> permission, the least obligation upon You and the reading that "grants more to
> You", and a limit on the Dedicator's liability is none of these in so many
> words. On the disclaimers, then, a reviewer can fairly say that the clause
> keeps the drafter clear of a protective rule.
>
> Three things bound that. The law may apply its own rule whatever the clause
> says: for consumer contracts, EU and UK law make the reading most favourable to
> the consumer prevail. ACD-1.4 Section 14.1 leaves outside the limit certain
> liability that the law does not permit to be excluded, and Section 14.2 leaves
> outside it the liability for breaking the covenants in Sections 2.5, 5, 8.6 and
> 12.2. And an approved licence does the same: MPL-2.0 Section 9 says that such a
> rule "shall not be used to construe this License against a Contributor", with
> no exception for its own disclaimers.
>
> The clause also does work on this document. Section 16 governs the text of this
> Dedication as a document and is no condition on Your use of the Work (Section 10.5);
> Sections 16.4 and 16.5 are not terms of the Work and bind no one in respect of it (Section 16.6). Section 15.1 is limited to the Work, so it
> does not reach Section 16 at all. Without a clause disapplying the canons,
> both of them come back on over Section 16 and pull in opposite directions on
> the same clause — contra proferentem reading Section 16.4's restriction
> narrowly, and the narrow construction of grants reading Section 16.4's
> permissions (verbatim copying, translation, re-encoding) narrowly — with
> nothing in the text to order them. Section 16.4 is what keeps one name and one
> identifier pointing at one fixed text until a registry does that job instead,
> so leaving it to be read by two canons at once is not a small thing.
>
> Whether a court gives effect to any of this I cannot say. Severability means
> that if a provision is held invalid or unenforceable in a jurisdiction, it is reformed, or failing that
> treated as severed as to that jurisdiction only, and the rest continues (Section 15.4 in 1.0; Section 15.2 in
> ACD-1.1 to ACD-1.4; Section 9.2 in ACD-1.5 and in ACD-1.6, which this repository applies since 2026-12-25).
>
> **What I had wrong, since you can see it in the history anyway.** The answer
> given here until 2026-09-19 said that applying contra proferentem "would
> resolve it against the person giving everything away and in favour of nobody".
> That treated the two canons as one: resolving ambiguity against the drafter is
> resolving it *for* the recipient. The 1.1 draft then dropped Section 15.3 (1.0 numbering) on
> the same reasoning — that Section 15.1 was saying it twice — and ACD-1.2
> restored it word for word once the mistake was visible; it is unchanged in
> ACD-1.3 and ACD-1.4, where it is Section 15.6.

**⚠ 2026-12-25 に英語の答えを直した。** 旧文は、起草者に不利に読む準則が受領者の側に働くことを理由に、*"the clause is not a drafter shielding himself from a protective rule"*、著作物については §15.1 の外で何もしない、と言い切っていた。許諾の側ではそのとおりだが、§13・§14 は Dedicator を守る条で、そこでは同じ準則が受領者を助ける。§15.6 はその助けも外す。3 つの版を並べると違いが見える。

| 版 | 起草者に不利に読む準則 | 責任を限る条（1.4 §13・§14、1.5 §8、1.6 §8）への効き方 |
|---|---|---|
| 出す版 ACD-1.4 §15.6 | *"applies to this Dedication"* を否定する。範囲の限りは無い | 外れる。Dedicator に有利 |
| ACD-1.5 §9.1（2026-12-25 まで適用した版） | *"No rule applies that construes this Dedication against its drafter"* | 外れる。1.4 と同じ |
| 適用中の ACD-1.6 §9.1 | 同じ規則を言い直した文（*"No rule construing this Dedication against its drafter or a grant narrowly against the grantee applies"*）を持つが、末文が *"Section 9.1 does not apply to Section 8"* と書く | 文の上では外れない。法の準則が残る（`ACD-1.0.jurisdictions-2.md` の 8.2(c) の段の (2) と同じ読み） |

**根拠**: 審査の基準 3（曖昧さが重大な効果を持たないこと）と B1。法律家が最初に見る所で、直前の答えが「保護規則から逃げていない」と言い切っていれば、1 問で崩れる。法の側は、独 BGB 305c 条 2 項・EU 指令 93/13 第 5 条（`rounds/2026-11-19-bgb-305c-directive-93-13-art5-berne-5-2-snapshot.txt`）と英 CRA 2015 の 69 条 1 項（`rounds/2026-12-13-uk-consumer-rights-act-2015-s69-1-contra-proferentem-snapshot.txt`）。先例は MPL-2.0 §9（[提出の本文](rounds/2011-12-license-review-mpl2-fogel-submission-text-contributor-version-observed.txt#L423-L425)）。
**逆側**: (1) 不利な事実が 1 つ、答えの中で先に見える。(2) 受け手に有利な読みもある —— §15.1 の「You に最も小さい義務」を、損失を負わされないことまで含むと読めば、§14 の疑いも受け手に寄る。答えはこれを採らず *may not* と書いた。(3) §14 の語に、いま結果を分ける割れが在ると示したわけではない。準則が外れることの話で、割れを見つけた話ではない。(4) 1.4 は凍結しているので直せない。ACD-1.6 はこの形で確定したが、門に不合格の適用の版で、出す版ではない。(5) 3 つの版の読みは我々のもので、法律家は見ていない。

**主張しないこと**: **この条項が有効だとは述べていない。** 述べているのは、**無い場合に何が起きるか**
——§16 の上で順序の定まらない 2 つの canon が同じ条文を反対向きに引く —— だけである。
**⚠ 逆側**: 「contra proferentem を排除する条項」は、**それ自体が「起草者が保護規則から逃げている」
と読まれうる**。**§13・§14 については、その読みは当たっている**（上の 2026-12-25 の段）。
許諾と §16 については、上の答えのとおり当たらない。

**起草者に不利な解釈の準則を外す先例（2026-11-12 に全アーカイブを走査・portfolio-aa の依頼）。** 上の逆側（「起草者が保護規則から逃げている」と読まれる）に対し、除外そのものは承認済みのライセンスの定型である。MPL 1.1 系の *"Any law or regulation which provides that the language of a contract shall be construed against the drafter shall not apply to this License."* を、CPAL（提出 2007-06）、CUA Office Public License（2004-03）、CDDL（2004-12）の提出文が持つ。どれも OSI の一覧の API（2026-10-27 取得）に在り、承認後の本文（OSI のライセンスの頁・2026-10-17 取得の `page_cddl-1-0.html`・`page_cpal-1-0.html`・`page_cua-opl-1-0.html`）にも同じ文が残っている（portfolio-aa が HTML を文に戻して当て、portfolio-00 が同じ取得物で確かめた。SPDX の本文ではない）。

- **逆側 1 — 準則の種類と保護する相手を分ける（2026-12-01 訂正）**: [MPL 1.1 §11](https://www.mozilla.org/en-US/MPL/1.1/) が外すのは、契約の語を起草者に不利に読む法・規則である。[MPL 2.0 §9](https://www.mozilla.org/en-US/MPL/2.0/) は同じ種類の規則を、このライセンスを Contributor に不利に読むためには用いないと定める。MPL 2.0 の Contributor は §1.1 の定義で判定し、受領者と常に別の人だとは決めない。**どちらの文も、grant を grantee に不利に狭く読む別の準則を明示して外すものではない。** ACD-1.4 §15.6 は、起草者に不利な解釈と、受領者に不利な許諾の狭い解釈の二つを別々に外す。したがって MPL の二つの文は前半の準則についての比較資料であり、ACD の二つをまとめた構成が MPL 1.1 と同じ、という旧説明の根拠にはならない。これは各文が名指す準則の比較で、裁判所が各条項に与える効力や OSI の判断を確定するものではない（Mozilla の公式本文（上の 2 つの URL）は別の AI（PR 5879 の作者）が 2026-12-01 に照合したと書く。我々の写しは `license-review` 2011 年の RC1 までで、`rounds/` に MPL の本文は無い）。
- **逆側 2**: 除外は読み手の目に留まる。`license-discuss` に投稿した Jason White 氏は 2005-02-07 に、承認済みの CDDL などについての通で、良し悪しを述べずにこの違いを記した（同じ通で、OSI による CDDL の承認は正当だったと書いている）—— *"I note that unlike the OSL and MPL, the CDDL stands alone in excluding the contra proferentem principle of interpretation."*（MPL 1.1 も同じ除外を持つので、事実の部分は正確でない）。
- **有利な側の別の記録**: 受領者に有利に読む規則を審査者が他の提出に求めたことがある（EUPL・`against.md` #19 の 2026-11-12 の追記）。ただし言語の版についての提案で、承認の要件にはならなかった。

この段は根拠の記録で、英文の答えに足す文面ではない。どう言うかは送る人が決める（`REVISION-PROTOCOL.md` ゲート 0）。

### Q24. §2.2 の末文（1.0 の §15.5・沈黙や不行使から与えたものを狭めるな）——やりすぎではないか

> **English (ACD-1.4):**
>
> The last sentence of Section 2.2 addresses what this Dedication gives away.
> Silence, delay or non-enforcement by the Dedicator does not revive, reserve
> or narrow that subject matter. It is not a provision preserving the
> Dedicator's rights against an inference of waiver. The former question
> heading, "do not read non-enforcement as waiver", described the wrong direction.
>
> ACD-1.0 Section 15.5 said this expressly: *"The ordinary rule that non-enforcement does
> not waive a right is not to be applied so as to preserve, for the Dedicator, anything this
> Dedication gives away"* — it is the opposite of the usual no-waiver clause, which preserves
> the drafter's rights. ACD-1.4 folds that into the last sentence of Section 2.2. The
> failure mode it guards against is specific. In a normal licence, the rule that
> non-enforcement does not waive a right protects the licensor. Here that same rule would
> work backwards: a successor could argue that because the Dedicator never enforced, nothing
> was ever intended to be given up. Section 2.2 says that argument is not available.
>
> For example, the Dedicator's later silence is not, under this sentence, a
> basis for narrowing a permission already granted. The sentence does not
> create a grant over rights that the Dedicator did not hold or give away
> (Sections 2.7 and 11). Nor does it by itself establish that a successor is
> bound: Section 2.8 states the intended succession rule and its legal limit.
> The scope of each grant, the binding of a particular successor, and any
> mandatory rule of law still need their own analysis.

**2026-12-01・版と作用方向の訂正:** 旧見出しは「不行使を放棄と読むな」とし、本文が与えたものを
沈黙等で取り戻させない方向と逆に読めた。1.0 の §15.5 は、列挙した放棄・許諾・約束の対象を
Dedicator の行為等で復活・留保・縮小させない文に続けて、通常の不行使と放棄の準則を、与えたものを
Dedicator に残す方向へ使わないと述べていた。1.4 では §2.2 の末文へまとめられている。
旧英文の「通常のライセンスなら」「承継人は意思が無かったと主張できる」という一般化を、
この末文だけで成立する法的推論として使わない。原文は [1.0 §15.5](ACD-1.0.txt) と
[1.4 §§2.2・2.7・2.8・11](ACD-1.4.txt) で照合し、対象と法的効力を分ける。

**続きの問い（2026-12-28）: §2.2 と §4.1 が「撤回できない」と言うのに、なぜ同じことを何度も言うのか**

> **English (ACD-1.4; reference material, the owner answers in their own words):**
>
> In August 2025, on the Irrevocable MIT License (MIT-I), McCoy Smith wrote [*"Making a license irrevocable is fine, and many OSI licenses do that"*](rounds/2025-08-license-review-mit-i-smith-may-not-revoke-surplusage-observed.txt#L21).
> Smith then wrote [*"Since the license already says it is irrevocable, saying the copyright holders "many not revoke" is surplusage."*](rounds/2025-08-license-review-mit-i-smith-may-not-revoke-surplusage-observed.txt#L31-L32) (“many” as written).
> Pamela Chestek suggested [*"insert the words "perpetual" and "irrevocable" in the grant language."*](rounds/2025-08-license-review-mit-i-chestek-surplusage-circular-perpetual-irrevocable-observed.txt#L25-L26)
> Both were discussing MIT-I, not ACD.
>
> **ACD-1.4 has those words in the grants.** The table’s reference to new terms concerns the Dedicator. [§2.2](ACD-1.4.txt#L143-L147) gives the Dedicator no authority to impose them on copies already made available. The separate promise and the distributor’s options are compared below.
>
> | Place in ACD-1.4 | What it adds |
> | :-- | :-- |
> | §4.1 and §8.1, *"irrevocable, perpetual"* | Nothing to answer: this is where she said the words belong, once for copyright and similar rights, once for patents |
> | §3.1, *"irrevocably surrenders"* | It speaks of the surrender, which is a different act from the licence. Given §2.2, the adverb could go |
> | §2.2, *"made irrevocably"* | It covers what is not a grant: the promises in §§5, 8.6 and 12 and the consent in §12.2, whose own words do not say "irrevocable" |
> | §2.2, *"permits the Dedicator to withdraw it"* | **Nothing that we can name.** In our reading, “irrevocably” already does this work, much as Smith argued for MIT-I. The rest of the sentence does other work: no further term may be put on a copy already made available |
> | §2.5, the promise not to call the Dedication revocable *"for want of consideration or formality"* | A promise by the Dedicator, for the case where a court does not take the adjective at its word. It names those two grounds and no other |
> | [§8.2](ACD-1.4.txt#L397-L405), *"not terminable by the Dedicator under this Dedication on any ground"* | The Dedicator cannot terminate these patent licences under ACD even if the recipient sues over patents. |
> | [§10.4](ACD-1.4.txt#L487-L490), no permission *"terminates under it, for any reason"* | This also rules out automatic termination under ACD. It covers all permissions, including the patent licences in §8.2 |
>
> **Test the distinction.** Suppose the recipient files suit alleging that the Work directly infringes a patent.
> [Apache-2.0 §3](https://www.apache.org/licenses/LICENSE-2.0) ends the recipient’s Apache patent licences for that Work on filing, without any act by the licensor.
> A suit solely about an unrelated product, alleging no infringement by the Work or any incorporated Contribution,
> does not trigger that clause. Neither filing ends a permission under ACD-1.4. The difference is the express
> termination rule in Apache-2.0, not how often the grant says “irrevocable”.
>
> So one phrase and one adverb could be cut with no effect that we can see, and §§8.2 and 10.4 overlap on
> termination by the Dedicator. We found no place where the eight disagree. (§2.9 on insolvency and §10.3 on requests answer particular cases and
> are not counted.) That is our reading; no lawyer has checked it. The text is frozen, so ACD-1.4 keeps the repetition.
>
> **Can the same code travel under other terms?** The [MIT-I proposal](rounds/2025-08-license-review-mit-i-smith-may-not-revoke-surplusage-observed.txt#L59-L64) referred to earlier versions released under those terms. [Smith](rounds/2025-08-license-review-mit-i-smith-may-not-revoke-surplusage-observed.txt#L34-L43) read a ban on modifying the software as an OSD 3 problem and asked whether “relicense” meant sublicensing or licensing on different terms.
> [MIT](https://opensource.org/license/mit) already permits modification and sublicensing, subject to its notice condition. [ACD-1.4 §§4.1–4.3](ACD-1.4.txt#L222-L240) permit both without that condition.
>
> * A distributor who has dedicated nothing offers a modified release on terms forbidding further changes. [§§4.5–4.6](ACD-1.4.txt#L248-L263) allow that choice for what the distributor grants. The recipient still has direct permission to modify the original code [without acceptance](ACD-1.4.txt#L149-L152). Omitting the notice, as [§10.2](ACD-1.4.txt#L475-L478) allows, can make that permission harder to prove.
> * The original Dedicator imposes the same ban by click-through on a later release combining the original code with a new module. [§5.2(b)](ACD-1.4.txt#L287-L293) commits the Dedicator to refrain from imposing it on the original code. [The closing paragraph of §5.2](ACD-1.4.txt#L314-L322) leaves terms confined to the new material outside the covenant if the module is outside the [Work](ACD-1.4.txt#L79-L82). A new version number alone changes neither result.
>
> A breach of that promise would still leave the separate question of contract enforceability. The [MIT-I removal clause](rounds/2025-08-license-review-mit-i-chestek-surplusage-circular-perpetual-irrevocable-observed.txt#L39-L45) concerned removal solely to limit access to previously distributed versions.
> [ACD-1.4 §13.3](ACD-1.4.txt#L579-L580) requires no continued hosting. Taking down the repository does not withdraw permissions already granted ([§10.4](ACD-1.4.txt#L487-L490)).
>
> **What stays open.** [Chestek asked](rounds/2025-08-license-review-mit-i-chestek-surplusage-circular-perpetual-irrevocable-observed.txt#L26-L28) whether anyone tries to stop existing MIT recipients from continuing to use the software.
> Josh Berkus called the wording for copies already distributed [*"a bit redundant"*](rounds/2025-08-license-review-mit-i-berkus-irrevocable-redundant-observed.txt#L32-L37).
> Berkus explained that revocation would be hard to carry out unless it followed automatically from stated terms.
> Berkus also [knew of no attempt to claw back old versions](rounds/2025-08-license-review-mit-i-berkus-irrevocable-redundant-observed.txt#L37-L39).
> We know of no such case involving a dedication, so the repeated words are caution, not a response to an event.
> Whether "irrevocable" holds under a given law is a separate question (`ACD-1.0.review-responses-clauses.md`, §2).

**根拠と逆側（2026-12-28・issue #21788）**: 3 通とも MIT-I の審査（`license-review` 2025-08-14・15）の通で、ACD 宛てではない。
理事会の議事録は、委員会が MIT-I を 2025-12-19 に取り下げたと記す（`ACD-1.0.board-decisions.md`）。取り下げの理由がこの冗長さだったとは書いていない。
**逆側**: 「外しても効果が変わらない語が在る」と自分から認めるので、長さ（B3）への不満の材料を 1 つ増やす。
**出す版を 1.7 へ替える日**: 固定した 1.7 草案では、同じ趣旨の文は 2.1・2.4・4.1・4.2・5.3・7.1 の 6 か所で、「取り下げを許さない」の句は無い。表はその版の条で作り直す。

**Q24 の続き —— 献呈者の沈黙ではなく、受け手の側が使わないまま時間がたつと、許しは消えるのか。使われない権利を著作者へ戻す法が在る。（2026-12-29 追加・#22055）**

問いの出所: ACD に向けて問われた記録は無い。国によって結果が変わる本文は OSD 5 に反しうる、という読みが別の提出で出ている（`ACD-1.0.against.md` #100・McCoy Smith 氏 2024-12-18）ので、先に当てる。

> **English (ACD-1.4; reference material, the owner answers in their own words):**
>
> **The text says no, in words that cover not using the Work. Whether one national rule even asks the question is open.**
>
> Section 2.3 ends: *"nothing You do or fail to do can cause You to lose one"*, where *one* is a permission granted here. Not
> using the Work is something You fail to do. The words have stood, nearly unchanged, in every version from ACD-1.0 to ACD-1.4.
>
> We looked at three laws that give unused rights back to the author.
>
> - **India.** Under section 19(4) of the Copyright Act, 1957, if an assignee does not exercise a right within a year, the
>   assignment of it is [*"deemed to have lapsed after the expiry of the said period unless otherwise specified in the assignment"*](rounds/2026-12-05-in-copyright-act-1957-s18-19-21-30-57-snapshot.txt#L22).
>   Section 30A applies section 19 to licences. ACD-1.4 does specify otherwise, in Section 2.3. The Act also presumes five
>   years where no period is stated, and India alone where no territory is stated; Section 4.1 says *"perpetual"* and *"worldwide"*.
> - **The European Union.** Article 22 of Directive (EU) 2019/790 lets an author revoke for lack of exploitation only where the
>   rights were licensed or transferred [*"on an exclusive basis"*](rounds/2026-12-03-eu-dsm-2019-790-art-18-23-recitals-72-82-snapshot.txt#L20). Section 4.1 is non-exclusive. Article 23(2) also keeps
>   Article 22 away from authors of computer programs, and recital 82 says that nothing in the Directive prevents
>   [*"non-exclusive free licences for the benefit of any users"*](rounds/2026-12-03-eu-dsm-2019-790-art-18-23-recitals-72-82-snapshot.txt#L30).
> - **Germany.** The author's right to recall an unused right (UrhG section 41) is, as our notes quote it, against the holder of
>   an exclusive right of use ([`jurisdictions-2.md`](ACD-1.0.jurisdictions-2.md)). Section 4.1 gives nobody such a right.
>
> **What stays open.** India's section 30 speaks of an owner who grants [*"any interest in the right by licence in
> writing"*](rounds/2026-12-05-in-copyright-act-1957-s18-19-21-30-57-snapshot.txt#L33). Whether a permission offered to everybody is such a licence is not something the section says, and we have
> read no decision. If it is not, section 19(4) does not apply. If it is, our answer rests on a general sentence and not on one
> that names non-use. We have not surveyed other countries.
>
> **This is not special to ACD.** In the 56 approved texts we searched, none says that its grant survives not being used
> ([the count](rounds/2026-12-05-approved-licences-no-lapse-for-non-exercise-cecill-4-2-spdx-snapshot.txt)). That is a reason not to treat the point as a defect of this text. It is not evidence that the Indian rule
> leaves the others alone. No lawyer has read this answer.

**なぜこう答えるか**: 記録では、この穴は 1.6 草案の行（台帳 LH-81）としてだけ在り、1.6 の §2.4 に *"None of these licences lapses because it is not exercised."* を足して閉じた、とある。それだけを見た審査者は、出す版 1.4 では開いたままだと読む。実際には 1.4 の §2.3 が、名指しはしないが「しないこと」を全部含む文を持つ。この文は 1.5 で外れた。だから 1.6 の 1 文は、1.4 に無かった物を足したというより、1.5 で外れた文の一部を名指しで戻した形になる。

**逆側**: (1) インドの条は *"unless otherwise specified in the assignment"* と言う。一般の文で足りるのか、使わないことを名指す必要が在るのかは確かめていない。名指す 1.6 の形の方が強い。(2) §2.3 の 1 文目は受諾の要らないことを述べるので、末文も「受諾の手続きをしないこと」に限って読む余地が在る。語は限っていない（*"nothing"*）が、狭い読みを言う人は出うる。§15.1 は広い方を選ぶ。(3) §2.3 は許しについての文で、§3 の surrender には触れない。インドで放棄が効く道は 21 条の通知か公の告知で、別の問いである。(4) インドの 30 条は書面の許諾を言う。書面に当たるかはここでは答えていない（台帳 LH-71）。(5) EU の 22 条は指令で、効くのは各国の法である。各国の条文は当てていない。ドイツの 41 条は `rounds/` に写しが無い。

### Q25. §2.9（1.0 の「fully performed / not executory」）——米国倒産法を意識しているのか

> **English:**
>
> In a US bankruptcy, a trustee may reject an executory contract, and licensees
> have historically needed a specific statutory shelter (11 U.S.C. § 365(n)) to
> keep what they were given.
>
> ACD-1.0 §2.9 once answered that with a classification: a grant fully performed
> at the moment it is applied "is not executory". Errata E5 removed the
> classification ("and so is not executory") because whether a contract is
> executory is for the forum's insolvency law to decide, not the document; E30
> rewrote the first sentence the same way, from a result the forum decides to a
> promise under the instrument's own terms. What ACD-1.4 §2.9 states instead:
> nothing in the Dedication is, under its terms, conditioned on, suspended by,
> or revived by an insolvency, bankruptcy, administration, receivership,
> liquidation, dissolution, or similar proceeding in respect of the Dedicator,
> or by an officer's act, and such an officer is a transferee for the purposes
> of Section 2.8. (ACD-1.0 also gave the reason: insolvency "is the most common way in
> which rights change hands against the wishes of the person who gave them away";
> ACD-1.4 does not.)
>
> The protection is the machinery, not the classification. Where it is
> effective, Section 3 is a completed surrender, and the licence in Section 4 is granted alongside it
> whether or not Section 3 is effective (Section 4.4: not as a fallback),
> and Section 2.9's second
> sentence treats the officer as a transferee for Section 2.8 under the
> instrument. Whether that treatment binds the officer is for applicable
> insolvency law. In the United States the question has also narrowed since
> 1.0: *Mission Product
> Holdings v. Tempnology* (2019) held that rejection of a contract *"operates not
> as a rescission but as a breach"* and *"cannot rescind rights that the contract
> previously granted"*. Even if the Dedication were treated as executory,
> rejection itself would not rescind rights that would survive a breach under
> applicable non-bankruptcy law (`jurisdictions.md` §5; the earlier extract is
> in `rounds/2026-11-16-us-bankruptcy-tempnology-and-365n-snapshot.txt`). The
> opinion separately distinguishes statutory avoidance powers, including
> § 548(a), so this is not immunity from every insolvency power. Whether an
> ACD grant can be avoided, and which rights survive breach, remain separate
> questions (`rounds/2026-11-30-us-tempnology-rejection-avoidance-snapshot.txt`).
> The honest limit is that whether a court treats the Dedication as executory,
> and whether § 365(n) reaches it, is open. The licences are inside the
> definition of "intellectual property" that § 365(n) protects — the copyright
> licence under 11 U.S.C. § 101(35A)(E), the patent licence under (B) and (C) —
> but that is the fallback if rejection applies, not the design's first line.

**⚠ 2026-11-01 注（2026-11-28 に更新）**: 旧版の答えは *"Sections 3, 4, 6 and 8"* と列挙していたが、それは 1.0 の §2.8 の列挙どおりで、1.0 の記述としては
正確である。ただしその列挙は §7.2（データベース権の独立した許可）と §2 自身（§2.5 の禁反言）を
落としていた —— errata **E46** / **E49**。1.4 草案は列挙をやめ *"This Dedication, in respect of the
Work, binds …"* としたので、上の答えも列挙をやめた。本文が倒産管財人を §2.8 の譲受人として扱う機構は変わらない。その扱いの法的な効力を保証する説明ではない。

>
> A reviewer raised *In re Qimonda* against this clause. The judgment shows
> a route that protected those licensees, with a limit relevant here. In *Jaffé v.
> Samsung Electronics Co.* (4th Cir., No. 12-1802, 3 Dec 2013), a German
> insolvency administrator sought discretionary relief under Chapter 15 that
> would have let them cancel licences to the debtor's U.S. patents. The
> bankruptcy court granted relief but, after a four-day evidentiary hearing,
> *"conditioned the § 1521 relief with the requirement that Jaffé afford the
> licensees of Qimonda's U.S. patents the treatment they would have received in
> the United States under 11 U.S.C. § 365(n)"*, and the Fourth Circuit affirmed,
> holding that § 1522(a) requires a *"particularized balancing analysis"* and
> that, on the particular facts of the case, the bankruptcy court reasonably
> exercised its discretion in finding that applying § 365(n) *"was necessary to ensure the licensees under
> Qimonda's U.S. patents were sufficiently protected"*. The licensees kept what
> they had been given — **but only as the outcome of a discretionary balance.**
> This helps explain our choice not to rest on § 365(n) alone, but it does
> not establish that ACD's other mechanisms work. The court did not decide
> whether a public dedication completes a surrender or binds an insolvency
> officer through a successor clause. **The honest limit is the same one
> stated above, now with a case attached**: a
> forum decides these questions on its own facts, and the
> sentence of Section 2.9 beginning "No insolvency", as 1.0 and 1.1 wrote it, stated a result rather than producing it
> (errata E30; rewritten in 1.2). That is recorded against
> us at `against.md` #178.

### Q26. §5.2(a) の反 DRM 条項は、利用者への制限ではないのか

> **English:**
>
> It restricts the Dedicator, not You. Section 5.2 states covenants by the Dedicator. In versions 1.0–1.3 the promise
> also covered applying a technological measure; frozen ACD-1.4 dropped "apply, or".
> Its §5.2(a) addresses asserting rights in a restrictive measure or invoking
> anti-circumvention law against You. A distributor may also dedicate its own material;
> §4.5 preserves the §5 limits for that material. Sections 2.8 and 5.3 separately address
> successors and transferees, to the fullest extent the law permits. Receiving a copy
> and acquiring the Dedicator's rights are different roles.
>
> The comparison with [GPL-3.0 §3](https://www.gnu.org/licenses/gpl-3.0.en.html#section3)
> concerns who gives the anti-circumvention undertaking and its scope. GPL's second
> paragraph applies when a person conveys a covered work: that person waives the legal
> power to forbid circumvention to the extent it exercises rights under GPL, and disclaims
> the specified enforcement intention. It does not generally forbid adding DRM features.
> GPL's separate §6 Installation Information requirements must be assessed on their own
> terms; they are not a general DRM ban in §3.
>
> ACD's covenant is not imposed on an ordinary recipient merely because it redistributes
> the Work. Section 4.5 permits that recipient to choose distribution terms; §5.2 also
> separately authorises specified circumvention of measures applied by or on behalf of
> the Dedicator. Compare these actors and measures before treating either licence as a
> prohibition on applying DRM.

**なぜこう答えるか**: この誤読は**高確率で起きる**。「anti-DRM 条項」という語から copyleft 型の下流制限（GPLv3 §3 のような）を連想されるためである。**「Dedicator を縛る covenant であって You を縛る条件ではない」**を一文目で言い切る。そのうえで、DRM を掛ける行為、回避を禁じる法的な力の放棄、インストールに必要な情報を渡す義務は別の問いである。GPLv3 §3 を一般的な DRM 禁止の例にすると、同条の回避に関する手当てと、ACD の Dedicator による約束との比較を誤る。ACD でも、単なる受領者・自分の素材を献呈する配布者・権利の承継人を分けて読む。

**続きの問い（2026-12-28）: 通知を外してよいと言うが、権利の情報を消すことを禁じる法（17 U.S.C. §1202）は残るのか。学習の前処理でファイルの頭書きが落ちるときはどうか**

> **English (ACD-1.4; reference material, the owner answers in their own words):**
>
> **For the Dedicator's own notices, we read US law as leaving no claim for a use the Dedication permits. ACD-1.4 gets
> there in several steps and has no sentence that authorises the removal in so many words. For anybody
> else's notices inside the Work, it gives you nothing.**
>
> **No duty to keep comes from the licence.** Section 10.2 says You need not *"reproduce any notice"*, and Section 4.3
> does not condition the licence on it. In September 2022 Pamela Chestek, who chaired the License Committee at the
> time, wrote that [*"The duty to keep the notice is a contractual duty"*](rounds/2022-09-license-discuss-linshare-chestek-notice-duty-contractual-1202-observed.txt#L33) and that in the US removal is unlawful only
> [*"if done knowing that"*](rounds/2022-09-license-discuss-linshare-chestek-notice-duty-contractual-1202-observed.txt#L35) it will [*"induce, enable, facilitate, or conceal an infringement"*](rounds/2022-09-license-discuss-linshare-chestek-notice-duty-contractual-1202-observed.txt#L36). The statute adds, for
> civil claims, having [*"reasonable grounds to know"*](rounds/2026-11-30-us-cmi-scope-snapshot.txt#L22).
>
> **What that leaves under ACD-1.4.** A use that Section 4.1 licenses does not infringe the Dedicator's copyright, so
> there is no infringement of that copyright to conceal. Section 5.1 also has the Dedicator promise not to bring any claim that
> *"treats as wrongful"* a use the Dedication permits, other than the claims it lists.
>
> **Training pipelines.** In August 2026 Chestek told `license-review` that a US appeal on [*"removal of content management information"*](rounds/2026-08-license-review-openmdw-chestek-cmi-removal-appeal-forcing-outcome-observed.txt#L108)
> in training was about to be decided. It was, on 16 September 2026 (Doe v. GitHub, Ninth Circuit). The
> claim failed as to output that repeats code without its notices, because removal
> [*"requires taking away or changing attribution information from an existing work"*](rounds/2026-12-27-us-ca9-doe-v-github-1202-output-theory-snapshot.txt#L27). **The court did not decide the training stage**
> ([*"We decline to consider the input theory because plaintiffs forfeited it"*](rounds/2026-12-27-us-ca9-doe-v-github-1202-output-theory-snapshot.txt#L23)), and the claims for breach of
> the licences are still pending. So we do not cite it as saying that stripping headers from training copies is lawful. For
> the Dedicator's own rights, the answer above does not depend on it.
>
> **What stays with you.** (1) A file by someone else inside the Work keeps its own notice, and its own licence's duty to
> keep it (Section 2.7). (2) Putting your name where the Dedicator's was is a false statement, which can be read as outside what the
> Dedication reaches (Sections 9.4 and 11.3), and the statute treats false information separately. (3) Japan's Copyright Act, Article 113(8), has no
> exception for the right holder's consent; there you would rely on the promise in Section 5.1.
>
> **What we changed later.** Section 5.2(a) of ACD-1.4 names technological measures only. ACD-1.6 (Section 5.2) adds an
> express permission to remove or alter such information that the Dedicator attached. ACD-1.4 is frozen without it. No
> lawyer has read this answer.

**なぜこう答えるか**: 通知を保つ義務が無いこと（§10.2）と、消すことを権利者が許したこと（§1202(b) の *authority*）は同じではない。1.4 の英語の答えは前者しか言っておらず、後者は法律家への問い（`QUESTIONS-FOR-COUNSEL.md` 5）と 1.6 の冊にだけ在った。学習のためにコードを集める人には、この法が著作権の侵害より先に問題になりうる。だから、どこまでが条から出て、どこから出ないかを先に分ける。

**逆側**: (1) *need not reproduce* を「消す権限」と読むかは決まっていない。§15.1（広い側の読み）は助けになるが、裁判所を縛らない。(2) §5.1 は請求しない約束で、行為を適法にする許しではない。刑事の手続（日本 120 条の 2・米 1204 条）は止まらない。(3) 判決は連邦の控訴裁判所の 1 件で、最高裁のものではない。再審理の申立ての有無と確定は確かめていない。契約の請求は残っている。(4) Chestek 氏の 2 通はどちらも個人のアドレスからで、ACD 宛てではなく、2026-08 には委員長でもない。(5) 消してよいことは、出所が失われる費用でもある（`against-2.md` #277）。

### Q27. §5.2(b) は、利用者が追加条件を課すのを禁じているのか

> **English (ACD-1.4):**
>
> No. It is a promise by the Dedicator. What You may do is in Section 4.5, which lets You
> distribute the Work *"under any terms You choose, including terms that impose conditions upon Your
> own recipients and including terms that are incompatible with this Dedication"*. There is one
> qualification: if You dedicate material of Your own under ACD, You are a Dedicator of that
> material and Section 5 binds You as to it.
>
> **What the promise stops.** The Dedicator will not add, beside the licence, what the licence does
> not impose: not *"by contract, terms of service, acceptable-use policy, access condition,
> click-through, registration requirement, or any other collateral means"*. A recipient may rely on
> the promise, to the extent a jurisdiction gives effect to such reliance (Section 5.3).
>
> **What it is for: a case the list has discussed.** The clause is older than this case (ACD-1.0 has
> it, from August 2026), but the case shows it at work. On 2 December 2026 Stefano Maffulli, a former
> executive director of OSI, posted to `license-discuss` the acceptable-use policy of the Apertus
> model. The model's licence is, in their words, [*"the standard Apache SL v2"*](rounds/2026-12-license-discuss-apertus-aup-maffulli-question-observed.txt#L76). The policy beside it asks the user to [*"indemnify, defend, and hold harmless"*](rounds/2026-12-license-discuss-apertus-aup-maffulli-question-observed.txt#L35)
> two universities, and to pass the same duties to every later recipient by [*"an express act of assent"*](rounds/2026-12-license-discuss-apertus-aup-maffulli-question-observed.txt#L47).
> So a user who reads only the approved licence does not learn what is asked. Richard Fontana
> wrote that they inclined to think obligations that broad [*"are in tension with and maybe in conflict"*](rounds/2026-12-license-discuss-apertus-aup-fontana-indemnification-observed.txt#L56)
> with open source principles; Maffulli saw nothing in the policy against the OSD. A person who
> applied ACD-1.4 to such a model could not put that policy beside it as to the Work without
> breaking Section 5.2(b).
>
> **Is it in approved licences?** Not in this form. A word search of the 141 approved texts that SPDX
> held on 3 December 2026 found none in which the licensor names collateral means and promises
> not to use them. The nearest is Section 7 of GPL-3.0, which lets a recipient remove a further
> restriction added to the licence notice; it does not reach a separate contract or policy. That
> the promise is new is not a reason to approve it, and a reviewer may count it as length.
>
> **What it does not stop.** Trademark rights and rights in a name; a payment You agreed to make
> for a copy, or for a service that is not permission to use the Work; the Dedicator's terms for its
> own other material; and its terms for a service through which it runs the Work for others without
> providing a copy. The last two end where they restrict what may be done with a copy of the Work.
>
> **What stays open.** Where *"in respect of the Work"* ends and a term about a server begins is not
> drawn sharply: a rate limit written into terms of service can be read as inside the promise
> (`ADOPTING.md`). The promise has no exception for a term that only forbids misrepresenting the
> Work, so an ordinary line in a site's terms can break it (errata E87). How far a court would
> enforce the promise is a question for counsel (`QUESTIONS-FOR-COUNSEL.md` 5). No lawyer has read
> this answer.

**なぜこう答えるか**: 誤読（下流への制限）を 1 文目で外し、次に「では何のために在るのか」に実例で答える。旧答えは 2 つ目の問いに答えていなかった。Apertus は、承認済みのライセンスの脇に義務を置く形が実際に使われ、リストで問題にされた例で、*acceptable-use policy* は §5.2(b) が名指す手段そのものである。条が仮の心配への備えでないことを示せる（読みは `ACD-1.0.review-readings-8.md` §1.517）。承認済み 141 本の数と近い形は `SUBMISSION-MATERIALS-DEVICES.md` の §5.2(b) の行（2026-12-03 の測定）から取った。語の探索なので、別の語で同じ働きをする文が無いことまでは示さない。

**逆側**: (1) Maffulli 氏本人は同じ通で [*"I don't see issues that would make it"*](rounds/2026-12-license-discuss-apertus-aup-maffulli-question-observed.txt#L23-L24) *"incompatible with the OSD"* と書いた。Fontana 氏は、この問題に [*"never been able to get anyone else to"*](rounds/2026-12-license-discuss-apertus-aup-fontana-indemnification-observed.txt#L57) *"pay attention"* と書く。見方は割れていて、委員会の立場ではない。(2) Apertus は提出でなく、ACD も適用していない。この例は条の働きを見せるだけで、承認の理由になるとは言えない。(3) 約束は広く、採用する組織は配布の頁の規約やログインの門まで手放しうる（`ACD-1.0.against.md` #17）。Apertus のように補償を求めたい組織は ACD を選ばない。(4) 義務を課さない合図だけの opt-out は、この約束の外に在る。

**2026-12-25 訂正**: 旧答えは *"this is the mirror image of the previous question, so I state both"* と始まり、条の働きを言い直すだけで、必要性の実例を挙げていなかった。Apertus の通と 141 本の数は、読みの冊と提出の材料（日本語）には在ったが、審査者の問いに答えるこの英文には無かった。

**続きの問い（2026-12-28）: 使う人は、作った側に補償（*indemnity*）をする義務を負うのか**

> **English (ACD-1.4; reference material, the owner answers in their own words):**
>
> **No. ACD-1.4 has no indemnity clause, and nobody owes the Dedicator anything for using the Work.** Section 10.1 imposes
> no obligation upon You in respect of the Work, other than in Your capacity as a Dedicator, and none is an indemnity
> there either: a person who contributes a patch does not indemnify anyone. The Dedicator may not add one beside the licence (Section
> 5.2(b), above). A distributor may ask its own recipients for one under its own terms (Section 4.5), and that binds only those who agree to it.
>
> **Reviewers have raised this clause in other licences for more than twenty years.** In February 2004 the committee's report on
> the NASA Open Source Agreement 1.1 called the recipient's duty to indemnify the government
> [*"The only serious concern"*](rounds/2004-license-discuss-committee-reports-observed.txt#L192). In December 2010 the chair, Russ Nelson, recommended sending the CodeIgniter licence
> back: [*"Indemnity is too broad"*](rounds/2026-12-24-osi-board-minutes-2010-12-01-snapshot.txt#L69). In 2015 Richard Fontana wrote about TOPPERS that they would not
> [*"expect to see something so broad in"*](rounds/2015-09-license-review-toppers-fontana-indemnity-so-broad-observed.txt#L37) an open source licence. In 2025 Carlo Piana, in their own capacity, was
> [*"very dubious"*](rounds/2025-02-license-review-mgb-piana-osd-or-osaid-scrutiny-observed.txt#L26) about an indemnity in MGB 1.0, and McCoy Smith, speaking personally, wrote that one in the Orivex licence
> [*"appears to be discriminatory, since it imposes the"*](rounds/2004-to-2026-license-lists-rule-census-cited-observed-4of6.txt#L72) duty only on the licensee.
>
> **That is not a rule, and its absence here is no ground for approval.** Fontana said in the same message that they
> [*"can't give you a"*](rounds/2015-09-license-review-toppers-fontana-indemnity-so-broad-observed.txt#L38) [*"strict OSD-based argument"*](rounds/2015-09-license-review-toppers-fontana-indemnity-so-broad-observed.txt#L39). In 2002 Bruce Perens, who drafted the OSD, wrote that they would be
> [*"uncomfortable with an"*](rounds/2002-03-license-discuss-osd-modification-perens-not-no-use-observed.txt#L90) OSD change that prohibited one. And licences with an indemnity are approved: [NASA-1.3](https://spdx.org/licenses/NASA-1.3.html)
> has the recipient indemnify the US government (Section 4.B), and Fontana names limited forms in the MPL, Apache-2.0 and the EPL.
>
> **What the Dedicator gives up.** If somebody hurt by a product built on the Work sues the Dedicator, ACD-1.4 gives the
> Dedicator the disclaimers of Sections 13 and 14 and no right to be paid back by the maker of the product. Whether a claim that the law itself
> gives against that maker survives Section 5.1 is not settled by its words. An organisation that needs an indemnity should choose another
> licence. No lawyer has read this answer.

**なぜこう答えるか**: 上の答えは「献呈者は利用方針で補償を足せない」と言うが、「本文は補償を求めるのか」には答えていなかった。決める側がこの条を問題にした記録は 2004 年から 2026 年まで在り、日本語の読みの冊に散らばっていた（`ACD-1.0.review-readings-12.md` の「広すぎる」の全数・`ACD-1.0.review-readings.md` の委員会の報告・`ACD-1.0.review-readings-8.md` §1.517）。使う側に義務が無いことと、献呈者がその分の守りを持たないことを、同じ答えの中で言う。

**逆側**: (1) 挙げた 4 人の文はどれも別のライセンスについてで、補償が在ったために不承認になったと示す記録は読んでいない。TOPPERS が止まった理由として記録に在るのは、独立した翻訳を待っていたことである。(2) Piana 氏と Smith 氏が差別的だと書いたのは、許諾する側とされる側で義務が違う点である。ACD の免責（§13・§14）も献呈者だけを守るので、同じ見方が別の条へ向くことはありうる（`ACD-1.0.review-responses-clauses-2.md` の §13・§14 の問い）。(3) 守りが薄いことは、組織が ACD を当てない理由になる（`ACD-1.0.against.md` #16 の特許の費用と同じ側）。(4) NASA-1.3 の条は SPDX の頁を取得の道具で読んだもので、写しは置いていない。

### Q28. §7（sui generis データベース権）は §3・§4 で足りるのでは

> **English (ACD-1.4; reference material, the owner answers in their own words):**
>
> **Yes, as to effect: Section 7 could be cut without narrowing what a recipient may do.** Section 1.5 already counts sui generis database rights among
> the Covered Rights, so Sections 3 to 5 reach them. Section 7.1 repeats that. The texts after ACD-1.4 have no such Section.
>
> **What Section 7.2 adds is words a European reader looks for.** Article 7(1) of Directive 96/9/EC lets the maker of a database prevent extraction and
> re-utilisation of "the whole or of a substantial part" of its contents. Section 7.2 permits those acts by name. We claim no difference in effect from
> approved licences here. None of the 141 approved texts we compared names the right, but MIT's "without restriction" may well reach it, and CAL-1.0
> reaches "the non-patent intellectual property laws of any jurisdiction", under conditions.
>
> **One act is not in Section 7.2's own words.** Article 7(5) also covers repeated and systematic extraction of *insubstantial* parts, in some cases.
> Section 7.2 has the adverbs but names only "the whole or any substantial part". For that act the permission is Section 4.1, which licenses all Covered
> Rights "for any purpose whatsoever".
>
> **Where the later texts put it.** ACD-1.5, ACD-1.6 and the ACD-1.7 draft name the right in the definition (Section 1.6) and "extract, re-utilise" in
> the licence (Section 2.2), with no limit to a substantial part. ACD-1.4 is frozen and keeps the Section.

**なぜこう答えるか（2026-12-26・Claude Duet）**: 冗長な条は、審査で無害と扱われるとは限らない。Chestek 氏は 2026-08-16 に、OpenMDW-1.1 の「SOLELY RESPONSIBLE」の段について、自分の意見では冗長か不要であり、問題は *"can be construed as a positive duty"*（破れば許諾が終わる義務と読まれうる）ことだと書き（`against.md` #206 (A)・この段についての文で、冗長な条一般についての文ではない）、Atkinson 氏は 2025-12-30 に、BarrerSoftware License の教育利用と政府利用の節について、既に与えた許しの言い直しに見えるが [*"could also be interpreted as limiting permissions in these fields of use"*](rounds/2025-12-license-review-barrersoftware-observed.txt#L175-L177) と書いた。旧い答えは一人称で重複を認めるだけで、(1) 後の 3 つの本文がこの節を持たないこと、(2) 効果の差としては数えていないこと、(3) 指令の 7 条 5 項の行為が §7.2 の語に無いことを、どれも言っていなかった。問われる前に言う。

**根拠**: 指令の 7 条 1 項・5 項は[写し](rounds/2026-11-16-eu-database-directive-snapshot.txt#L17-L24)（取得の道具を通した抜粋で、byte の写しではない）。5 項が覆うのは、データベースの通常の利用と衝突するか、作り手の正当な利益を不当に害する場合である。141 本の数は [`gap-census.md`](ACD-1.0.gap-census.md) の補助の節、効果の差に数えない判断は `gap-measurements.md` §1.134 と `against.md` #283、1.5 で消えた語は errata E105。

**言い直しが許しを狭める読みは、1.4 の字で閉じているか**: §7.1 は *"Sections 3 to 6 apply to it"* と書いて §4 の許しを残し、§15.1 は広い方の読みを採る。だから「§7.2 が実質的な部分だけを挙げたので、それ以外は許していない」という読みは立ちにくい。英国では、重要でない部分の反復の抽出が実質的な部分の抽出に当たりうる（規則 16 条 2 項・`jurisdictions.md` の §7 の段）ので、§7.2 の語のままでも届きうる。

**逆側**: (1) 「削っても変わらない」と認めれば、長さへの批判（B3）に例を 1 つ渡す。1.4 は凍結しているので、答えても本文は短くならない。(2) 「後の本文が削った」は、「それならなぜ 1.4 を出すのか」という問いを呼ぶ。(3) 入口の gap の 1 文は、3 つ目の足として §7 の動詞を挙げている。後の版を出す日には、§1.6 と §2.2 を引く形へ替える（`SUBMISSION-MATERIALS-DEVICES.md` の行 3）。(4) 指令と条文の当ては我々の読みで、法律家は見ていない。

### Q29. §13・§14 の全大文字は必要か

> **English:**
>
> Needed, no. Enough on their own, also no.
>
> **Why ACD-1.4 uses them.** The point reviewers raise is whether a disclaimer is *conspicuous*. McCoy Smith, now chair of OSI's License Committee, [asked it of a submission in 2017](rounds/2017-09-license-review-license-zero-reciprocal-observed-17of22.txt#L314-L314), suggested to another in 2020 ["using a different color, or a box, or ALL CAPS"](rounds/2020-01-license-review-mulan-psl-smith-party-bare-license-observed.txt#L80-L80), and in December 2025 told a third that its disclaimers were not conspicuous. ACD-1.4 is plain ASCII text, where colour is not available. It puts §§13.1, 13.2 and 14.1 in capitals.
>
> **What the rule they cite covers.** UCC §2-316(2) asks that a written exclusion of the implied warranties of merchantability and of fitness be conspicuous. It does not mention capitals. The definition of "conspicuous" is in UCC §1-201. As the submitter quoted it in the 2017 review, it asks whether a reasonable person ought to have noticed the term, leaves that decision to the court, and counts text ["set off from surrounding text of the same size by symbols or other marks"](rounds/2017-09-license-review-license-zero-reciprocal-observed-17of22.txt#L445-L445). Plain text allows that too, and ACD-1.4 does not use it. §2-316(3)(a) gives a second way, words such as "as is", unless the circumstances indicate otherwise. §13.1 uses both ways. That section is about implied warranties, so for §13.2 (whether any right subsists) and §14.1 (liability) the capitals follow custom, and we do not claim that §2-316 asks for them there. Whether the UCC reaches a free public dedication at all is not settled here, and nothing outside the United States is claimed.
>
> **Approved licences go both ways.** GPL-3.0 (§§15 and 16), MPL-1.1 and the 3-clause BSD licence use capitals. Apache-2.0 (§§7 and 8) and MPL-2.0 (§§6 and 7) use ordinary type; the plain-text MPL-2.0 draws a box around them instead. In the December 2025 message McCoy Smith also wrote that most newer open source licences try to meet the requirement, most of them by using capitals; we have not counted. The MirOS Licence was submitted in 2008 with the note that its ["disclaimer is *not* written in ALL CAPS"](rounds/2008-07-to-09-license-review-miros-licence-approval-observed.txt#L36-L36). Russ Nelson, then the committee's chair, answered with the case for capitals, and still [recommended approval](rounds/2008-07-to-09-license-review-miros-licence-approval-observed.txt#L376-L376). So capitals are neither a condition of approval nor an argument for it.
>
> **What counts against our choice.**
>
> 1. *Capitals alone do not make a term conspicuous.* The Ninth Circuit said so in a bankruptcy case, using the UCC definition (*In re Bassett*, 285 F.3d 882 (2002)); Kyle Mitchell quoted it to Smith on `license-review`: ["Lawyers who think their caps lock keys are instant "make conspicuous" buttons are deluded."](rounds/2017-09-license-review-license-zero-reciprocal-observed-17of22.txt#L519-L519)
> 2. *They are harder to read.* Mitchell wanted a shorter disclaimer, ["without actively discouraging close reads with eyestrain"](rounds/2017-09-license-review-license-zero-reciprocal-observed-17of22.txt#L478-L478). §14.1 is a single sentence of 92 words in capitals. GPL-3.0 §16 is longer, at 104, but §14.1 opens with its exceptions, so the reader has to get through 41 words to reach "THE DEDICATOR IS NOT LIABLE".
> 3. *The capitals stop before the part that helps You.* The last sentence of §14.2 says that Section 14 does not limit the Dedicator's liability for asserting a claim, or exercising a right, in breach of a covenant in §2.5, §5, §8.6 or §12.2. It is in ordinary type, below the capitals. A reader who reads only the capitals sees the exclusion and misses that limit on it. §14.1's own exceptions, for wilful misconduct and the rest, are inside the capitals. The first sentence of §14.2 is in ordinary type too, and it limits liability: where a law asks for a limitation to be conspicuous, that sentence does not have the capitals to point to.
>
> If a court found the disclaimer not conspicuous, the cost would fall on the Dedicator. The licences in §4 and §8 do not depend on §13 or §14. §15.2 deals with a provision held invalid or unenforceable (§15.4 in ACD-1.0).

**なぜこう答えるか**: 旧い答えは「大文字は米国の慣行に従う」とだけ述べ、責任の制限（§14）まで同じ慣行の根拠が在るように読めた。いちばん返されやすい 2 点 —— 大文字にすれば足りるわけではないという判決と、大文字を使わない承認済みライセンスが在ること —— を挙げていなかった（2026-12-26・issue 21646）。この問いは想定ではない。いまの委員長が、確かめた範囲で 3 つの審査に自分から出している。

**根拠**:

- Smith 氏 2017-11-06（License Zero）・2020-01-01（Mulan PSL）は上のリンクの通。2025-12-05（ModelGo Attribution License）の文は `ACD-1.0.review-readings-6.md` の表に在り、通の写しは `rounds/` に無い。役の出所は `ACD-1.0.reviewer-positions.md`。
- UCC の 2 つの条は [写し](rounds/2026-11-16-us-ucc-vara-and-eu-trademark-snapshot.txt)（モデル法の文の抜き出し）。
- Nelson 氏 2008 [*"The reason disclaimers are written in all caps is because there is"*](rounds/2008-07-to-09-license-review-miros-licence-approval-observed.txt#L165-L165)（*U.S. case law making the disclaimer stronger because all caps draw attention* と続く）。同じ年の理事会の議事録は MirOS を [*"clearly OSD compliant and should be approved"*](rounds/2026-12-24-osi-board-minutes-2008-09-10-snapshot.txt#L59-L59) という同氏の報告を載せる。
- 判決の原文は [Justia の頁](https://law.justia.com/cases/federal/appellate-courts/F3/285/882/570067/)を 2026-12-26 に取得の道具で読んだ（写しではない）。争われたのは 11 U.S.C. §524(c)(2)(A) の *clear and conspicuous* で、保証の免責ではない。裁判所は、大文字でない文を目立つと認めた。
- MPL-2.0 の改訂を率いた Luis Villa 氏は、2012 年に[自分の記事](https://lu.is/2012/08/a-quick-note-on-conspicuous-text-also-known-as-all-caps/)で、求められるのは目立つことで大文字ではないと書き、HTML 版は黄色、平文の版は囲みにしたと説明した（同じ日に同じ道具で読んだ）。
- 承認済みの書体は、Debian の base-files が配る本文（Apache-2.0・MPL-1.1・MPL-2.0・GPL-3.0・BSD）を 2026-12-26 に見た。語数は条の番号を除いて空白で区切った数。承認済みの全数は数えていない。

**逆側**: Smith 氏は 2017 年に、大文字が広まったのには理由が在ると書き、2020 年には、目立たせることは米国では効力の要件と考えうると書いた。だから大文字をやめる方が安全だとは、この材料からは言えない。Mitchell 氏は License Zero の提出者で、OSI の側の人ではない。同氏の文は自分の本文の擁護である。

**出す版が替わる日**: 1.7 草案の 8.1 と 8.2 は短くなり、8.2 は責任を負わないことを先に述べる（上の 2 は軽くなる）。約束の違反の責任を制限しないと述べる 8.2(c) は、草案でも通常の字のまま、大文字の下に在る。1.4 では §14.1 の大文字の中に在る故意・重過失・死亡・身体の傷害の例外も、草案では 8.2(a) として通常の字に出る（上の 3 は残り、広がる）。

**合否**: (1) 大文字を、必要とも十分とも書いていないか。(2) §2-316 を §13.2 と §14.1 の根拠にしていないか。(3) 大文字でない承認済みライセンスと、*Bassett* の判決を自分から挙げているか。

### Q30. §14.2（免責が認められない法域）は何をしているのか

> **English:**
>
> Section 14.1 leaves liability for wilful misconduct, gross negligence, death or personal injury untouched where the law does not permit it to be excluded. Section 14.2 describes the intended treatment if applicable law prevents an exclusion: subject to §14.1, the limitation goes only as far as the law permits. That is what the text asks for. Whether a court trims the limitation or drops it is for the law that applies. The final sentence of Section 14.2 also preserves liability for asserting a claim or exercising a right in breach of a covenant in §2.5, §5, §8.6 or §12.2. That carve-out removes the §14 limit for the specified conduct; establishing a breach and a remedy remains a separate question. (ACD-1.0 had no carve-out: its §14.2
> limited those categories too, and its severance clause was §15.4.)
>
> Some laws may drop it. If this text is read as standard terms in Germany, the statutory rule takes the place of an invalid term (BGB §306(2)), and courts there are understood not to cut such a term down to what is allowed. In Japan, where the Consumer Contract Act applies, a clause that excludes the whole of a business's liability to a consumer for non-performance is void (Article 8(1)(i)), and one that partly excludes it is void if it does not make clear that it covers only negligence short of gross negligence (Article 8(3)). §14.1 names gross negligence and wilful misconduct, but only [*"IN EACH CASE WHERE APPLICABLE LAW DOES NOT PERMIT IT TO BE EXCLUDED"*](ACD-1.4.txt#L585-L592), so it can be read as not making that clear. On the separate submission of Milenium License 1.0, Carlo Piana, an Italian lawyer, wrote in May 2026, in a personal capacity, that for its disclaimer Piana could name ["two principles under which it could be invalid under Italian Law"](rounds/2026-05-license-review-milenium-piana-disclaimer-null-italian-law-observed.txt#L35); the message does not say which. The Japanese Act does not reach someone who applies the text outside any business. Whether any of these rules reaches a public dedication at all is not settled, and no lawyer has checked these readings.
>
> If §14 fell away, the licences in §4 and §8 would stand, because they do not depend on it: the cost falls on the Dedicator, not on the recipient. ACD-1.6 (§8.2(a)) leaves gross negligence, wilful misconduct and fraud outside the limit without that condition. That answers the wording point; it does not answer Article 8(1)(i), because that version still excludes all liability for ordinary negligence other than for death or personal injury.

**なぜこう答えるか（2026-12-24 訂正）**: 旧文は、§14.1 が責任を残すので *"does not assert an exclusion that is void in a jurisdiction that will not permit it"* と言い切っていた。無効な条項を縮めずに外す法域を落としており、審査の場で最も返されやすい所だった —— Pamela Chestek 氏は 2023-02-18 に、法の許す限度に合わせる型の条項について、自分の理解として [*"the clause isn't effective in the same way in some countries and would instead be ignored"*](rounds/2023-02-license-discuss-unless-required-chestek-unwaivable-observed.txt#L61-L62)（*altogether, leading to liability for everything* と続く）と `license-discuss` に書いている。**有利な側**: 同じ通は、だから句を外せば良くなるのではなく悪くなると続け、こうした国ごとの違いが、残る責任を名指す法域ごとのライセンスの求めが OSI に来る理由だと書く（その書き方を勧めた文ではない）。§14.1 と ACD-1.6 の 8.2(a) は、その名指す形である。**根拠**: BGB 306 条は `ACD-1.0.jurisdictions-2.md` §3 と [写し](rounds/2026-11-18-bgb-306-gesetze-im-internet-snapshot.txt)、消費者契約法 8 条は `ACD-1.0.jurisdictions.md`（§14.1 と消費者契約法の段）と [写し](rounds/2026-11-16-shohisha-keiyaku-ho-2-8-e-gov-api-snapshot.txt)。縮減を認めないのは判例で、判決の写しは持っていない。**ACD-1.6 と 8 条の読み**（我々の読み）: 8.2 は軽過失の責任を全部外す（人身の傷害と死亡を除く）ので、事業者が消費者に向けて適用し契約と読まれれば、一部免除の 3 項より先に、全部免除の 1 項 1 号が当たりうる。逆側: 故意・重過失を外した 8.2 は責任の「一部」の免除だと読む余地もあり、どちらかは確かめていない。

**続き —— 国によっては働かないかもしれないと自分で書く条が在るのに、なぜ承認できるのか。（2026-12-28 追加・issue 21740）**

> **English (ACD-1.4):**
>
> **A doubtful clause does not by itself settle approval either way. Two questions about it do matter, and on the second this text has a weak point.** We say ourselves that the surrender in §3.1, the waiver of moral rights in §12.1 and parts of §14 may have no effect in some countries.
>
> **What people on the deciding side have written.** Each remark is about another licence or a general question. None is a rule of the committee.
>
> - Brian Behlendorf, August 2000: ["unenforceable clauses generally have no bearing on OSD"](rounds/2000-08-license-discuss-openmotif-behlendorf-unenforceable-no-bearing-osd-observed.txt#L31-L33) conformance by themselves, "unless they specifically contravene the OSD".
> - Lawrence Rosen, January 2002: the Board ["renders no opinion about the validity or"](rounds/2002-01-license-discuss-ncsa-rosen-no-opinion-observed.txt#L40-L41) enforceability of specific clauses.
> - Pamela Chestek, September 2022, on approving a licence because its bad term could not be enforced anyway: ["the OSI does not approve licenses that are facially"](rounds/2022-09-license-discuss-linshare-chestek-not-approve-knowing-unenforceable-observed.txt#L36-L37) non-compliant.
> - Josh Berkus, October 2023: a licence that ["complies with the OSD only by means of legal text that is unenforceable"](rounds/2023-10-license-discuss-enforceability-berkus-osd-only-by-unenforceable-text-observed.txt#L33-L35) in a majority of the world does not comply.
>
> **First question: does a doubtful clause break the OSD on its face?** We do not think so. §3.1 and §12.1 only give up rights. §§13 and 14 protect the Dedicator and ask nothing of You. §4.3 puts no condition on the licence, so there is no bad term here that we excuse by calling it unenforceable.
>
> **Second question: does meeting the OSD depend on a doubtful clause?** For copyright and the other Covered Rights, not on the surrender: §4.1 is a licence of its own, granted "whether or not Section 3 is effective" (§4.4). For moral rights, it may. They are outside the Covered Rights (§1.5), so the licence does not reach them. Where a law gives no effect to the waiver in §12.1, nor to the covenant and consent in §12.2, an author could still object to some modifications, and OSD 3 asks that modifications be allowed. Of 141 approved texts we searched, only the two EUPL versions mention moral rights ([the measurement](ACD-1.0.gap-census.md)), so the others are open to the same objection without saying so. That shows silence has not stopped approval; it does not close the gap.
>
> **What we have not done.** We have not counted the countries in which each clause works, so we cannot say which side of "a majority" the surrender falls on; our answer is that the copyright permission does not need it. The licence in §4.1 can also be limited by law, as other licences can: in the United States an individual author may be able to end it after 35 years (17 U.S.C. §203). No lawyer has checked this answer.

**なぜこう答えるか**: 旧来の答えは、条ごとに「働かない国では別の足が残る」と述べるだけで、審査の側がその種の条をどう見てきたかを引いていなかった。4 つの文は `ACD-1.0.review-readings-12.md` §1.581 が両 list の全期間から拾ったもので、審査者が読む英語の面にはどれも無かった。2 つの問い（字面で OSD に反するか・OSD への適合がその条に頼っているか）は、4 つの文から我々が取り出した整理で、委員会の試験ではない。

**逆側**:
1. Rosen 氏の「意見を述べない」と Berkus 氏の「強制できることは OSD の評価から切り離せない」は、向きが違うと読める。新しい方に寄せて答えた。前の 2 つは 20 年以上前の文である。
2. 同じ節の数えでは、強制できない・無効だと言われたか問われた 18 のライセンスか条の案のうち、一覧に在るのは LBNL BSD と Open Logistics の 2 つだけである。残りが強制できないことを理由に落ちたとは確かめていない。答えには「言われても承認された例が在る」とだけ書かず、この数もここに置く。
3. 人格権の段は、OSD 3 に届きうる弱さを自分から渡す。§12.2 の約束と同意が働く国がどれだけ在るかは数えていない。
4. 141 本は 2026-09-28 の時点で測った承認済みの本文で、言葉で探した数である（`ACD-1.0.submission-reference.md` の人格権の行）。黙っている本文が人格権を与えていないと裁判所が読むかは別の問いである。

**引く版**: 1.4 の番号で書いた。1.7 草案では、許諾が献呈から独立することは 2.7、許諾は 2.2、人格権は 2.6 と 2.5(c)、免責は第 8 条に在る。出す版を替える日に当て直す。

### Q31. 最初の適用者は日本に居る。日本法の下でも、許しは働くのか

> **English:**
>
> Japanese law comes up because the first Dedicator is in Japan, not because the text chose it:
> ACD-1.4 names no governing law and no forum (§15.3). No lawyer has read the text under Japanese
> law. What follows separates what the statute says from what stays open.
>
> **Copyright: the answer does not depend on abandonment.** The Copyright Act sets out no
> procedure for giving copyright up, and this dossier has not established that the §3 surrender
> takes effect in Japan. §4.1 is a licence, granted "independently of Section 3, and not as a
> fallback for it" (§4.4), and a licence is a form the Act names: under Article 63(1) the owner may
> permit another person to use the work, and under Article 63-2 the right to use can be asserted
> against someone who acquires the copyright later. Read as that kind of permission, §4.1 has
> a footing against a later buyer of the copyright that does not depend on §2.8.
>
> **Moral rights: the clause has the two forms Japanese law is said to allow.** Article 59 makes
> them personal to the author and not transferable. Shuji Sado, chair of Open Source Group Japan,
> wrote on `license-review` in December 2026 that they can be neither waived nor assigned there, but
> that an author can consent to particular uses or agree not to exercise them. §12.2 gives a consent
> and a covenant not to exercise, for every jurisdiction, whether or not the §12.1 waiver has effect.
>
> **Why §12 is there at all.** OSI does not ask for it: Pamela Chestek, then the committee's chair, wrote in
> March 2024 that, as far as they knew, only the EUPL makes room for moral rights. Sado reads licences
> that do not limit themselves to copyright, such as MIT, as ["interpreted to include moral
> rights"](rounds/2024-09-license-review-ai-process-sado-training-data-publicity-observed.txt#L29-L30),
> and wrote in 2026 that under MIT ["it is reasonable to infer consent to modifications or an implied
> agreement not to exercise moral rights"](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-18-observed.txt#L31-L32)
> as far as the licensed uses need it. The risk they reported in September 2024, from a legal review in their
> organisation, was in an approved licence whose grant they read as ["limited to copyright and may not include
> moral rights"](rounds/2024-09-license-review-ai-process-sado-training-data-publicity-observed.txt#L37-L38):
> use in Japan could be stopped. In our reading ACD-1.4 is on that side of their line, because it leaves Moral Rights out of the
> Covered Rights that §4.1 licenses (§1.5). §12 closes a gap that our own definition opens. On stating such a
> term they saw no ["particular harm in providing for a waiver where legally possible, or for non-assertion to the
> extent permitted by law where waiver is not possible"](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-18-observed.txt#L43-L45),
> which is the form of §§12.1 and 12.2.
>
> **What stays open, and is not in our favour.**
>
> 1. *Recipients who do not know of the licence.* §2.3 asks for no acceptance. If the permission
>    has to be a contract, Civil Code Article 527 lets it form without notice of acceptance only when
>    there is a fact that counts as an intention to accept. Whether a person unaware of the licence
>    meets that is not settled here.
> 2. *A promise to the public.* The three Japanese judgments we hold that read contract terms as an
>    agreement not to exercise moral rights concern contracts between two parties, not a promise
>    to everyone. One of them set aside uses markedly contrary to ordinary use. §12.2 consents to
>    "any act", which is wider than the "particular uses" Sado described.
> 3. *After the author's death.* Article 116 lets surviving family members make claims. Article 60
>    excepts acts found not to be against the author's wishes, and a consent given in life bears on
>    that without deciding it. §12.4 reaches those people only "to the fullest extent the law
>    permits".
> 4. *One co-owner alone.* Under Article 65(2) a jointly owned copyright can be exercised only by
>    agreement of all the owners, and under Civil Code Articles 255 and 264 a share that is given up
>    passes to the other co-owners, not to the public. Unless the others agree, a dedication by one
>    co-owner may therefore give a recipient little in Japan.
> 5. *A Dedicator who is not the author.* Sado adds that a copyright holder cannot make such an
>    agreement for the author. §12.2 covers the Dedicator's own moral rights, not those of an author who
>    is someone else.

**なぜこう答えるか**: 旧い答えは「放棄できるか・人格権・承継」の 3 点を AI の書いた一人称で述べていた。同じ文（§4 は §3 の失敗を待たない）を 2 度書き、日本法の問いの途中で米国著作権局の登録の扱いへ逸れ（根拠の PDF は我々が読んでいない）、いちばん助けになる 63 条・63 条の 2 と、いちばん不利な 527 条・65 条を挙げていなかった（2026-12-25・issue 21538）。米国の放棄の記録は `ACD-1.0.jurisdictions.md` §5d に在る。

**根拠**:

- 条文: 59 条・60 条・63 条・63 条の 2・民法 527 条は [写し](rounds/2026-11-16-minpo-chosakukenho-e-gov-api-snapshot.txt)、116 条は [写し](rounds/2026-12-04-jp-minpo-548-2-chosakukenho-18-116-snapshot.txt)（請求の範囲は要約だけ）、65 条は [写し](rounds/2026-11-29-jp-chosakukenho-65-e-gov-snapshot.txt)、民法 255 条・264 条は [写し](rounds/2026-12-07-jp-minpo-255-264-co-ownership-share-waiver-e-gov-api-v2-snapshot.txt)。63 条 3 項は利用権の譲渡に著作権者の承諾を求め、§4.1 は *"transferable"* と書く。
- Sado 氏 2026-12-17 [*"moral rights can neither be waived nor assigned"*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-17-observed.txt#L26) と 12-18 [*"can consent to particular uses of a work or agree not to exercise their moral rights"*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-18-observed.txt#L26-L27)。どちらも別の提出（PMP-SBsSL 1.1）についての文で、ACD への評価ではない。
- Sado 氏 2024-09（Blue Oak について）[*"posing a risk that usage could be stopped at any time"*](rounds/2024-09-license-review-ai-process-sado-publicity-data-licenses-observed.txt#L48)。同氏の組織の法務の判断の報告で、OSI の判断ではない。
- 委員長だった Chestek 氏 2024-03-13 の、人格権に配慮するのは *"As far as I know"* EUPL だけ、という返事は `ACD-1.0.review-readings-7.md` §1.504。
- 判決 3 件（トーセ事件の一審と控訴審・2023 年、宇宙戦艦ヤマト事件）は [写し](rounds/2026-11-30-jp-tose-2023-yamato-2001-moral-rights-nonexercise-snapshot.txt) と `ACD-1.0.jurisdictions.md` §2b。トーセ事件の約定は「放棄し」と「一切の権利を主張しない」の両方を書いていた。

**逆側**: Chestek 氏の返事は「人格権を扱わないことは、ほかのほぼ全てのライセンスにも当たる」という向きで、§12 が要ると言った文ではない。条を足したこと自体が *mission creep* と読まれうる（B8）。Sado 氏の読みでは、MIT のように著作権だけに限らない許諾なら黙っていても足りるので、§12 が要るのは ACD が Covered Rights から人格権を外したからである。外さない書き方もあった。上の 5 点のうち 1 と 4 は、§4 を 63 条の許諾と読むほど強く当たる —— 助けになる読みと不利な読みが同じ入口に在る。特許の側は 99 条の通常実施権が 63 条の 2 と同じ向きだが、譲渡の承諾の主体が分かれる（`ACD-1.0.jurisdictions.md` §2b の 11-20 の段）。

**出す版が替わる日**: 4 の答えが変わる。1.7 草案の 2.1 は、権利を手放すと持分がほかの共有者へ移る場合を、放棄の対象から除き、許諾だけを残す（1.4 には無い）。

**2026-12-25 訂正（議題 186・採掘）**: 初めの案は、危険が見つかったのを *"an approved licence silent on moral rights"* と書いていた。Sado 氏が言ったのは黙っていることではなく、許諾の語が著作権だけに限っていることである。

**合否**: (1) 答えが §3 の放棄が日本で効くことを前提にしていないか。(2) 有利な条（63 条・63 条の 2・§12.2）と、開いたままの 5 点を同じ答えの中で述べているか。(3) Sado 氏と Chestek 氏の文を、OSI の決定や ACD への評価として書いていないか。

### Q32. ある版が承認されたら、前の版と次の版はどう扱われるのか

> **English (reference material; the owner answers in their own words):**
>
> Approval would cover one text: the version submitted. OSI's process page says that a licence ["cannot
> be changed while it is being considered"](rounds/2026-09-14-osi-normative-pages-snapshot.txt#L28) and
> that in a family of licences ["each license must be submitted
> separately"](rounds/2026-09-14-osi-normative-pages-snapshot.txt#L28). When the author of an approved
> licence asked in 2013 whether shuffling a few words needed a new review, Richard Fontana's personal view
> was that the result ["should not be characterized as an OSI-approved license, even if the revisions here
> are justifiably considered 'merely
> editorial'"](rounds/2013-09-license-review-miros-fontana-editorial-not-approved-observed.txt#L47-L49).
>
> **The other versions stay unapproved.** Seven texts are frozen. If one is approved, a notice that names
> another should not be described as OSI-approved. That includes this repository today: it applies
> ACD-1.6, which is not to be submitted. The permissions already given under an unapproved version do not
> change. In ACD-1.4 the Dedicator cannot withdraw them (Section 2.2).
>
> **This repository applies ACD-1.6. So why ask for ACD-1.4?** The question is fair, and a form of it once
> ended a submission. On 2005-09-12 the Board rejected the Open-Realty License, and the motion gave one
> reason: ["the inconsistency between the license we have and the one the author is apparently using
> now"](rounds/2026-12-24-osi-board-minutes-2005-09-12-snapshot.txt#L80). Russell Nelson's committee report
> of that week put it as ["a lack of clarity of which license"](rounds/2005-09-license-discuss-committee-report-three-criteria-observed.txt#L594)
> should be approved, the one submitted or one ["revised but not
> submitted"](rounds/2005-09-license-discuss-committee-report-three-criteria-observed.txt#L595).
>
> *Where ACD-1.4 differs:* nobody has to guess which text is meant. Each version has its own number and
> identifier, each is frozen under a published SHA-256, and a later text never takes the place of an earlier
> one at the same address. *Where it does not differ:* if ACD-1.4 were submitted today, its steward would be
> using another text, with other words and, in places, another effect. ACD-1.6 is not offered in its place:
> it was decided before its gate was read that a later version would be submitted instead, and it did not
> pass the gate either ([`REVIEWERS.md`](REVIEWERS.md), "Which text you are looking at"). That explains why
> ACD-1.6 is not submitted. It does not explain why ACD-1.4 should be approved while its own steward uses
> something else. The plan is to remove the mismatch, not to defend it: the root [`LICENSE`](../LICENSE) is
> to name the version submitted from the day that version is fixed. No approval request has been sent. If
> one were sent while the two differ, this objection would apply to it.
>
> **A correction after approval is a new text.** Under Section 16.4 of ACD-1.4 the Steward may publish a
> new version only under a number and an identifier that no earlier text has borne. It starts unapproved
> and needs its own review. In November 2021 Pamela Chestek wrote on `license-discuss`, of the GPL's "or
> later" wording: ["The OSI approves licenses one by one, not as a family. So any new version of the GPL
> is not automatically approved, it goes through the approval
> process."](rounds/2021-11-license-discuss-chestek-one-by-one-not-as-a-family-observed.txt#L32-L34) The
> approved text stays where it was: anyone may go on copying it verbatim, and nobody is moved to the new
> one, because ACD has no "or later" clause.
>
> The rule answers something that has happened. In December 2023 Stefano Maffulli of OSI noticed that the
> approved text of Mulan PSL v2 and the steward's text of the same version number were dated a month
> apart. McCoy Smith compared the two:
> ["Most cosmetic, some potentially
> substantive"](rounds/2023-12-license-discuss-mulan-psl-approved-vs-steward-text-observed.txt#L104).
> In February 2025 Minghui Zhou, the licence's maintainer and author, wrote that it ["was not changed at
> all after it was approved by the
> OSI"](rounds/2025-02-license-review-mulan-v2-chestek-no-change-without-withdrawal-observed.txt#L53).
> Pamela Chestek, signing as chair of the Licensing Committee, replied that the OSI website appeared not to
> have the last version, and that the confusion arose because the licence ["changed several times during the
> approval process"](rounds/2025-02-license-review-mulan-v2-chestek-no-change-without-withdrawal-observed.txt#L36-L37).
> Section 16.4 does not allow two texts under one number, apart from a draft identified as such.
>
> **It has a cost, and part of it falls on the Committee.** A defect found after approval stays in the
> approved text. It can be recorded in the public errata, but ACD corrects it only by a new version, though
> OSI has in the past accepted corrections of typographical errors in an approved text. Each new version
> asks for another review. Seven texts in 123 days is a fair reason to ask how often. These
> materials do not promise a number.

**なぜこう答えるか**: 「版がたくさん在るが、承認するとどれが承認されるのか」は、入口の版の説明を読んだ人が次に聞くことである。答えは「出した 1 つだけ」で、そこから出る不利な帰結（このリポジトリ自身の版が承認の外に在ること、直すたびに審査が要ること）を先に言う。承認の後の誤字は meta の Q38、版の数は Q39、*or later* は Q33 が答える。

**2026-12-25 訂正（この問いと英文）**: (1) 問いが「1.0 が承認された場合、1.1 はどう扱うのか」のままだった。1.0 は `license-review` に出さない版で、出す版は 1.4 である（`REVIEWERS.md`・`submission.md` §A の *Text* の行。本申請は 1.7 か 1.8 の想定・議題 136）。(2) 前の版の側（出さなかった版が承認の外に残ること）を答えていなかった。(3) *"I would expect a successor version to go through this list again"* は我々の見込みとして書かれていたが、OSI の手順の頁と決める側の発言が根拠を持つので、それを引いた。(4) AI の書いた一人称を外した（議題 30）。

**2026-12-28 追加（「自分で使っていない版をなぜ出すのか」・issue 21764）**: 出す版 1.4 と適用中の版 1.6 が違うことは入口に書いてあるのに、それを審査する側がどう扱うかは、英語のどこも述べていなかった。議事録の字は [§1.607](ACD-1.0.review-readings-14.md) が 2026-12-24 に読んでいたが、反映先は「問いに答えること」の段（`REVISION-PROTOCOL.md` §3.8）だけで、いまの ACD の形にいちばん近い点 —— 出した字と、作者が使っている字の不一致 —— には当てていなかった。答えは、当たる所（steward が別の字を使っている）と当たらない所（どの字を出したかは番号と SHA-256 で決まる）を分け、当たる所は弁護しない。

**ほかの根拠**: 承認済みの版が後の版で消えるわけではないことは、Rosen 氏 2005-08-15 が自分のライセンスについて [*"Those earlier versions are still OSI approved"*](rounds/2005-08-license-discuss-de-recommendation-rosen-earlier-versions-still-approved-observed.txt#L37-L38) と書いた。

**逆側**:

- **Open-Realty の却下は、不一致だけの前例ではない。** 同じ議事録の見出しの行は [*"not reusable, author was advised but has not replied"*](rounds/2026-12-24-osi-board-minutes-2005-09-12-snapshot.txt#L79) で、再利用できないことと返事の無いことも並ぶ。2005 年の、いまとは違う手順の下の 1 件で、いまの手順の頁に「提出者が使っている字と同じであること」という要件は無い。作者が使っていた字と、議事録の言う 6 月 6 日のメールは手元に無く、字がどれだけ違ったかは確かめていない。
- **この答えは「なぜ 1.4 なのか」を自分から開く。** 提出の日にルートの `LICENSE` が出す版を名指していなければ、答えの最後の文がそのまま不利な事実になる。それでも書くのは、審査者が `LICENSE` を開けば 1 分で分かることだからである。
- **いまの利用者は承認の外に置かれる。** 使っているのはこのリポジトリだけで、ACD-1.6 を適用している。出す版を承認の後に適用し直すまで、承認された版の利用は 0 件になる（B2）。適用し直しても、寄稿者が前の版で出した分は、その人が新しい版を適用しなければ前の版のままである（FAQ A13）。
- **Chestek 氏の 2021-11-11 の通は、GPL の *or later* についての個人のアドレスからの返事で、委員会の決定ではない。**
- **実質でない直しには、OSI が同じ版のまま応じた記録も在る。** Q38 の 2 通（2013・2015）である。上の Fontana 氏の文は個人の見解と断っていて、同じ会話の Villa 氏は *"roughly right"* とし、標準の本文の無い BSD・MIT の系統を例外に挙げた。「一字でも直せば必ず再審査」と言い切る根拠ではない。
- **§16.4 が縛るのは本文の配布だけである。** OSI や SPDX の頁が、違う版の本文を同じ名で載せることは止められない（Q33 の追記・`against.md` #210）。Mulan の食い違いも、見つかったのは OSI の頁の側だった。
- **1.7 の草案では、対応する条は 10.5(c) と 10.6、撤回できないことは 2.1・2.4・7.1 に在る。** 1.7 か 1.8 を出す日に、英文の条番号と版の数を当て直す。

---

---

**Lost?** [`QUESTION-INDEX.md`](QUESTION-INDEX.md) indexes every worked entry in this directory by
the question it answers. [`AS-OF.md`](AS-OF.md) lists which claims about the outside world were
verified when. [`ACD-1.0.against.md`](ACD-1.0.against.md) is the case against approving this.

### Q33. §1.6（1.0 の §1.4）——なぜ機械が「You」なのか。法人格の無いものを licensee にする必要があるのか

**この問いには答えが用意されていなかった。** 2026-09-19 に `automated` / `legal person` で
ドシエ全体を検索すると、**この構造を説明した箇所は 1 つも無かった**（引用としての出現のみ）。
**明らかに来る問いに答えが無い状態**だったので、ここに置く。

> **Who receives permission when an automated system acts?**
>
> Section 1.6 expressly grants the same permission to the person or entity on whose behalf the system acts and to its operator. For a crawler run by a contractor for a publisher, the reader can identify both roles. The clause supplies that answer without requiring a conclusion about the system’s own legal status.
>
> The word "automated" earns its place in one narrow way. This is a licence for works that are
> meant to be read and used by machines, and a great deal of that use happens with no human in
> the loop at the moment of use — a crawler fetches, a pipeline extracts, a training run
> consumes. **The clause exists so that nobody can argue that a permission failed at the moment
> it was exercised because the actor was not a person.** It is belt and braces, not a theory of
> machine personhood.
>
> **What it would cost to remove it.** The sentence that begins "Where an automated system"
> would still place the permission in the operator and the principal, so the practical effect is the same. What would be lost is
> the answer to the argument itself — and that argument is cheap to make and expensive to
> rebut once a dispute has started.

**2026-11-12 訂正**: 英文の "The second sentence" は誤りだった。1.0 の §1.4 でも 1.4 草案の §1.6 でも、許可を運用者と委託者に置く文は 3 文目である（2 文目は *"Your" is construed accordingly.*）。文の数え違いを避けるため、文の書き出しで名指す形に直した（portfolio-00 が T55 の反例を当てる途中で見つけた）。

**⚠ この問答が establish しないこと**: **機械が権利を持ちうるか**という問いには触れていない。
§9.2 が権利の存否を表明しない（*"makes no representation that any right subsists"*）のと同じ姿勢で、ここでも決めない。
**述べているのは、許諾が人に置かれている、ということだけである。**

**⚠ 逆側（外部レビューの指摘を退けたのではない）**: **「削れば意味をほぼ失わず clarity を上げられる」
という読みは成り立つ。** 我々が採らなかったのは、**失うのが効果ではなく*答え*だから**である ——
条文を削ると、この問答が守っている当の議論に対して、条文の側に手がかりが無くなる。
**この判断は、条文を短くする圧力（B3）と正面から衝突している。記録して残す。**
