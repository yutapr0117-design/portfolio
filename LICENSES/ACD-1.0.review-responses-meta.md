---
file: LICENSES/ACD-1.0.review-responses-meta.md
audience: ai, human (提出者), 監査人, 第三者全般
last-updated: 2026-12-30
canonical-ref: LICENSES/ACD-1.0.review-responses.md (総論・索引) / LICENSES/ACD-1.0.txt (凍結中の本文・唯一の権威)
---

# ACD-1.0 — 想定問答（起草の出自・名称・運用）

> **この文書の "I" は誰か（2026-11-25）**: 英語の引用ブロックの一人称は、AI のモデル（Claude）が書いた想定の声で、オーナー（横井雄太）の言葉ではない。リストへ送る文でもない —— 投稿と返信は、オーナーが自分の言葉で書く（B14・`REVISION-PROTOCOL.md` ゲート 0）。**In English:** where a quoted block below says "I", an AI model wrote it as a possible line of answer. It is not the steward speaking, and it is not text to be sent to a list.

**総論・OSD 逐条・認める弱点・議論の進め方は `ACD-1.0.review-responses.md` にある。本書はテキストの「外側」を扱う分冊。**

すなわち「誰が書いたのか」「誰が維持するのか」「そもそも何のためか」。**条項を読めば答えが出る種類の問いではないので、先に用意していないと即答できない。**

**本書は非規範。** ここに書いた回答が ACD-1.0 の意味を変えることはない。本文が唯一の権威である。

---

第 1 波（§2〜§9）はテキストの中身への指摘を扱った。ここから先は**テキストの外側**、すなわち「誰が書いたのか」「誰が維持するのか」「そもそも何のためか」に向けられる指摘を扱う。この種の問いは条項を読めば答えが出るものではなく、**先に用意していないと即答できない**。

### Q10. これは LLM に書かせたライセンスではないのか

**この指摘はほぼ確実に来る。しかも実態は指摘より踏み込んでいる。** リポジトリが公然と「AI が実装し、人間は制御と監査のみ」と述べているとおり、**本文は AI が主体となって起草した**。**人間は条文を書いておらず、法的構造の具体化も AI が担った。****ただし、ライセンスを持つという判断と、その上位の方向づけは人間のものである** —— steward 本人の言葉（2026-09-14・`rounds/2026-09-15-offlist-nick-vidal-round3.txt`）: *"Another AI told me about custom licenses and the possibility of creating one. **I then told the AI that I wanted my own license to aim for external approval.** I did not begin by writing a detailed legal specification myself. I did not provide a large list of initial legal requirements. **I gave the goal, and the AI generated and developed the license** inside the same delegated operating model used by the repository."*（太字は我々） **したがって順序は 3 段である** —— **人間発の目的・上位設計 → AI による具体的な法的設計と起草 → 委任下の自走による発展・一般化。****`ACD-1.0` という名称・一般化された成果物・提出パケット・レビュー基盤は 3 段目で形になったもので、人間がその具体的な状態を後から認識したのはそちらである**（`against.md` #216）。**人間はリポジトリを見ていない**（自走運用ゆえ、届くのは要約であってファイルではない）。**ただしライセンスは例外で、1.0 は送付前（2026-08-26）に全文を読んで理解している。**（出す版 1.4 については本人が提出のときに述べる・合議 議題 10。2026-12-25 訂正: 旧文は版を言わず、下の英文は AI の書いた一人称で同じことを述べていた。一人称は議題 30 により事実の文へ替えた） 人間がしたのは —— **自分の作品に適用されていることを受け入れ、残すと決め、読み、助言に従って出し、責任を引き受けた**ことである。**読んでいないものを出したのではなく、書いていないものを出した。****隠す選択肢は存在しない**（隠して発覚した時点で、議論はテキストの是非を離れる）。

> **English:**
>
> Yes, and the answer has three stages rather than one. **The owner decided to have a licence of their
> own and said that it should aim at external approval; they gave the goal and the top-level
> direction.** They did not write a legal specification or supply a list of legal requirements. **An AI
> agent generated the concrete legal design and the text and developed it further under a standing
> delegation.** **The name ACD-1.0, the generalised instrument, the submission material and the review
> apparatus took shape during that delegated work, and the owner came to know their concrete state
> afterwards.** So the decision to have a licence, and the direction it should take, are the owner's;
> the concrete legal design and every clause are the agent's.
>
> **What the owner has read.** The project runs autonomously, and what reaches the owner is a summary,
> not the files. The licence was an exception for ACD-1.0: the owner read it in full and understood it
> before posting it on 2026-08-26. **That is not a statement about ACD-1.4, the version to be
> submitted.** Whether the owner has read ACD-1.4 in full is for them to state when they submit it;
> this answer does not state it for them.
>
> The licence is applied to the owner's work. The owner decided to keep it, is the Dedicator and the
> steward, and answers for it, without having written its clauses.
>
> If the provenance makes a reviewer weigh the text more sceptically, that is the correct response. The
> known failure modes of machine-drafted legal text are confidently invented doctrine, misattributed
> authority, and text that reads like law without doing legal work. What was done about them can be
> checked:
>
> - **The text cites exactly one external instrument** — Article 4(3) of
>   Directive (EU) 2019/790, in Section 1.10 — and it cites it for what it says.
> - **CI enforces specified structural checks, with a stated scope.** Check 441
>   tests clause-number continuity, resolves the internal references its parser
>   recognises, checks use of the Section 1 defined terms (ten in ACD-1.0 and in ACD-1.4), and
>   scans for non-ASCII bytes. Its recipient-obligation check searches seven
>   listed constructions; its project-specific-content check also searches a
>   listed set of patterns. A passing result establishes those tests, not the
>   absence of every possible obligation or project-specific statement. It also
>   does not show that a reference supports the proposition citing it. The scope
>   and manual checks are set out in `submission-reference.md` Section 4c and
>   `READY-TO-SUBMIT.md`.
> - **The text was read adversarially, on purpose, from positions that want it to
>   fail**: a hostile successor looking for a way back in, a translator looking
>   for ambiguity, defence counsel looking for a hole, a machine consuming the
>   identifier, and a reader coming to it cold. The readers were AI agents, and so
>   are "the five" whose votes this dossier cites. No person other than the owner is on record as a
>   reviewer of ACD-1.4 (`submission.md` Section E.1).
> - **No lawyer has reviewed it.**
>
> None of this shows that the reasoning is sound. That is the question a review is asked to answer, and
> better tooling cannot settle it.

**なぜこう答えるか**: 3 つの要素で構成してある。**(1) 即座に認める**（言い繕う余地を残すと、そこが攻撃点になる）。**(2) 一般論ではなく検証可能な事実を出す** —— 「気をつけました」は無価値だが「引用は 1 件で、それは正確である」「Check 441 が認識する参照の実在を検査する」は、原文や実装へ戻って確かめられる。**2026-11-30 訂正:** 旧回答の「82 の相互参照すべて」「機械で検査できる全構造」「義務語の不在」は保証の射程を広げすぎていた。82 は改行をまたがない旧パターンの件数で、取りこぼしは `against.md` #151 に記録済みだった。列挙した構文の検査は、あらゆる義務や意味の矛盾の不在を証明しない。**2026-12-25（issue 21554）**: 審査する側は「内部で厳しく見直した」と書いた別の提出者に [*"Who did the review, other than yourself?"*](rounds/2026-12-license-review-aidl-1-0-mccoy-smith-origin-legal-editors-observed.txt#L216-L216) と訊いた（McCoy Smith 氏・2026-12-07）。「5 人」が AI のセッションであることを言わずに票を引けば、人の委員会と読まれるので、答えに足した。**(3) 判断を相手に委ねる** —— 推論が正しいことは示せないと述べ、そこを審査の問いとして渡す（2026-12-25: 「機能しないという結論なら受け入れる」の英文は、本人が言っていない態度の表明だったので外した）。

### Q11. 「AI に学習させてよい」と積極的に述べるのは倫理的にどうなのか

OSI のリストは法的な場だが、AI 学習に対する価値判断は 2023 年以降この種の議論に必ず混ざる。

> **English (reference material; the owner answers in their own words):**
>
> For a licence on this list, the choice is less whether to allow machine learning than whether to say
> so. OSD 6 says that a licence ["must not restrict anyone from making use of the program in a specific
> field of endeavor"](rounds/2026-09-14-osi-normative-pages-snapshot.txt#L44). On 2026-12-21 a
> submission that offered one of its two sets of terms to everyone except a named AI company and
> certain uses of its model was answered in one line by Pamela Chestek: ["Cannot be approved because it
> violates OSD 5, no discrimination against any person or groups of
> persons."](rounds/2026-12-license-review-mitncr-1-0-osd5-withdrawn-observed.txt#L136-L137) The
> submitter had already withdrawn it that day, before that message, giving as the primary reason that
> the need for a separate OSI-approved license was not established. An author who wants to refuse training altogether is, on our reading,
> outside what OSI approves. Conditions such as a notice may still apply to training or to outputs;
> that is disputed, and ACD-1.4 has no such condition.
>
> What ACD-1.4 adds is that it says it, for the Dedicator's own rights only. Section 6.2 makes no
> Reservation in respect of the Work, and "does not purport to defeat a Reservation made by another
> rightsholder". Section 2.7 reaches only rights the Dedicator holds. Nobody's work comes under ACD
> because someone else chose it.
>
> **The strongest objection is not about generosity.** In the OpenMDW review Pamela Chestek, replying to
> McCoy Smith's argument about the termination clause, wrote that Smith was ["forcing a legal outcome, implicitly saying that developers don't have a claim so
> their opposition is unreasonable, when many, many strongly disagree with that
> position"](rounds/2026-08-license-review-openmdw-chestek-cmi-removal-appeal-forcing-outcome-observed.txt#L110-L112).
> They were writing about a licence that ends when the recipient sues for copyright infringement. In ACD-1.4 no permission terminates under it, for any reason (Section 10.4), so a person who uses the Work can bring
> whatever claim they have over training on their own work and lose nothing here. The text does not say
> whether training needs permission.
>
> Two things do reach other people, and they should be told. A contributor's material goes in on the
> same terms unless they state otherwise when they submit it (Section 2.6). And what has been given
> cannot be withdrawn if the author's view changes (Section 2.2). Someone who objects to training
> should not apply ACD to their work.
>
> The text was drafted by an AI model whose maker trains models, and Sections 6 and 8.4 favour
> those who do. Please read those Sections with that in mind.

**なぜこう答えるか**: 価値観の議論に価値観で応じると終わらない。答えは 3 つの事実に絞る —— この審査に来るライセンスはもともと利用の分野を締め出せない、ACD が言うのは Dedicator 自身の権利についてだけである、他人に及ぶ所（寄稿と撤回できないこと）は先に言う。

**2026-12-25 訂正（この答えの英文）**: (1) 旧文は *"This instrument makes a choice for one work — mine"* と始まり、射程の狭さを理由にしていた。ACD は誰でも自分の作品に当てられる本文なので、これは適用の話で、審査される本文の話ではない。(2) *"I have no interest in an instrument that weakens other people's ability to say no"* と *"I would want it stated plainly"* は、AI の書いた一人称で steward の動機を述べていた（議題 30）。外した。(3) 決める側がこの主題で実際に書いた文を 1 つも挙げていなかった。Chestek 氏の 2 つの文を足した。(4) 寄稿者に及ぶことと、撤回できないことに触れていなかった。

**逆側**:

- **OSD 5 の 1 行は、名指しの除外への答えである。** 提出は OSD 5 に当たることを片方の条件について自分で認めていて、学習を分野として一律に断る条に OSD 6 を当てた決定は、我々は見つけていない（両リストの全 512 か月・28,957 通を、学習を禁じる・断るという語の近くで引いた・採掘・2026-12-25・引いた語に無い言い方は落ちている）。「断れない」は OSD 6 の文からの我々の読みである。
- **同じスレッドに、その会社への反発を支持する意見が在る（却下への異論ではない）。** ModelGo の提出者の Moming Duan 氏は翌日、Chestek 氏の言うとおり今の OSD では人や集団を差別するライセンスは承認されないと書き、名指しより copyleft に似た仕組みの方がよく、それが道になるかもしれないと述べた。そのうえで、個人の意見と断って、その会社の振る舞いには [*"it deserves pushback from the AI community"*](rounds/2026-12-license-review-mitncr-1-0-duan-piana-formal-withdrawal-observed.txt#L40) と書いた。起草したモデルの会社がその会社なので、ACD の §6 はこの対立の片側に置かれて読まれうる（[`against-2.md`](ACD-1.0.against-2.md) #319）。
- **「どの許諾も終わらない」は Chestek 氏の心配の半分にだけ答える。** 氏は、学習に許諾が要ると決まった未来でもその条が妥当かを問うた。ACD の §6.1 はその未来でも、Dedicator の権利については許しを与えたままで、作者は後から考えを変えられない。§2.2 の代償である。
- **名指して許すことは、許しが要ると言っているように読める**（入口 `REVIEWERS.md` の同じ行）。英文は「要るとも要らないとも書いていない」とだけ述べる。
- 寄稿の規則は、寄稿者が ACD の通知を読んでいることに頼る。§2.6 は、別に述べなければ同じ条件に入ると定めるだけで、学習に使われることを寄稿者に知らせる義務を Dedicator に置いていない。

### Q12. steward が個人 1 名である。維持されるのか

> **English (ACD-1.4):**
>
> The steward is me, and that is a real limitation. Two things reduce what it
> costs a user, and one cost remains.
>
> First, the text a user relies on does not move. Section 16.4 forbids
> distributing a modified text under any name containing "Autonomous Commons
> Dedication" or any identifier containing "ACD-" followed by a digit. The one
> exception is a new version published by the Steward, and only under a version
> number and identifier that no earlier text published by the Steward or a former
> Steward has borne, "so that each name and identifier in this family continues to
> denote one fixed text". A draft identified as such does not use up its number. Separately from the clause, a checksum
> test in this repository's CI fails if the frozen text or either of its two
> machine-readable descriptors changes by a byte. No user depends on anyone
> maintaining the text.
>
> Second, Section 10.1 places no condition on You in respect of the Work, other
> than in Your capacity as a Dedicator, and under Section 10.4 no permission
> terminates under the Dedication. A recipient does not need the Steward to
> approve a use or renew a permission. **That does not mean there is nothing to
> enforce:** the Dedicator makes promises in Sections 5, 8.6 and 12, whose
> performance and enforcement remain subject to law. Steward and Dedicator are
> different capacities even when I occupy both.
>
> The cost that remains is future versions under this name. Section 16.5 lets the
> Steward assign the role. No successor is named, and if the role is never
> assigned the text does not say who may publish the next ACD version. Anyone may
> still write a successor and distribute it, because Section 16.4 restricts
> neither making a modified text nor distributing one under a different name and
> identifier. That successor would need its own review, and works already
> dedicated would stay under the version applied to them.
>
> One limit on the first point. Section 16.4 is a rule about copying the text; no
> trademark is claimed. If the text is not protected by copyright, that rule may
> not be enforceable, and what remains is the published record of what each
> identifier denotes.

**⚠ 2026-12-24 に英語の答えを出す版 ACD-1.4 の語へ当て直した。** 旧文は 1.0 の §16.4 の語 *"continue to denote one fixed text"* を現在形で引き、「識別子は `ACD-1.0` しか名指さず `ACD-1.1` に届かない（E14）」を**いまも残る限り**として述べていた。E14 は 1.1 で閉じ、1.4 の §16.4 は `ACD-` に数字が続く識別子の全部に及ぶ。**同時に、1.4 で増えた費用を言っていなかった** —— 旧文の *"nothing about 1.0 stops anyone else from writing that successor"* は、1.4 では**別の名前と識別子でなら**の話である（この名の新しい版は §16.5 の Steward だけが出せる）。旧文が理由に挙げた §16.3（誰でも適用できる）と 1.0 の §16.5（翻訳）は、どちらも後継の本文を書くことの根拠ではなかった。**逆側**: 差し引きで答えは強くならない。閉じた限り 1 つの代わりに、譲渡が無いまま Steward が居なくなると ACD の名の次の版を出せる人が本文から決まらない、という費用が前に出る（register B12）。`license-discuss` に出した 1.0 について聞かれたら、E14 の限りはそのまま残る。

**⚠ 2026-09-13 に第 1 の柱を書き直した。** 直前まで *"Section 16.4 makes the text of ACD-1.0 immutable: it may be copied and distributed verbatim only, and any change is a different version under a different identifier"* と書いていたが、**§16.4 は 2 点ともそう述べていない** ——第 3 文が*"A modified text may be distributed under a different name"* と**改変を明示的に許し**、識別子は **`ACD-1.0` しか名指ししていない**（後継識別子に届かないことは **E14** として**2026-09-10 に自分で記録済み**だった）。**欠陥を集めた file に書いておきながら、その欠陥に依拠する主張のほうを直していなかった**（`against.md` #138）。**主張自体は生き残る** ——Q12 の論点は「利用者が保守活動に依存しない」ことで、それを支えるのは §10.4 と凍結 pin であり、E14 はどちらにも触れない。**生き残らなかったのは言い方のほうである。**

**⚠ 2026-11-07 追記 —— 答えに足せる記録。** 次の 2 人の発言が問題にしたのは、steward がライセンスの版や改変に持つ支配である（どちらも steward の人数は論じておらず、リスト全体の見解でもない）。Kuhn 氏 2018-11-22 *"OSI really does need to trust the license steward when an upgrade clause is in play"*、Rosen 氏 2012-10-03 の回想 *"Nobody trusted that I personally (or my heirs) would forever have the good of the community at heart"* と、その解き方である AFL / OSL の §16。ACD に upgrade 条項は無く、§16.4 は同じ構造である。逆側（Kuhn 氏 *"who the license steward is"*・Landley 氏 *"walling that option off"*）も含めて register B12 に在る。

**なぜこう答えるか**: 個人 steward は率直に弱点である。条文と凍結 pin が支えるのは、**利用の許諾に steward の継続した承認や更新を要件にしていないこと**（§10.4）と、参照する本文を固定する運用である。§16.4 は改変そのものを禁じない（上の ⚠ のとおり）。**2026-11-30 訂正:** 旧回答の「何も enforce するものがない」「将来版が必要なときだけ困る」は広すぎた。§5・§12 の約束をする Dedicator と、文書を維持する steward の地位を分ける必要があり、本文の固定は約束の履行や法的有効性の証明ではない。

#### Q12 付録 — succession scenario matrix（非規範・2026-12-30）

Q12 の「将来版を発行できる人が本文から決まらない」という弱点を、既存の Work の利用権と文書の Steward 役割を混同せずに再現できるよう、次の表に分ける。これは後継者を作る約束でも、法律上の結論でもなく、ACD-1.4 の §16.4〜§16.6 を読むための監査記録である。

| 事象 | 本文から直接確認できること | 審査者が再現する確認 |
|---|---|---|
| 1. Steward が存命で、新しい版を発行する | §16.4 は改変本文の ACD 名称・識別子の使用を Steward に限り、過去に使われていない版番号・識別子の新しい版だけを例外にする。1.4 には、後の版へ移す条項（"later version" 等）が無い。 | 新しい版を「草案」と呼ぶだけでは番号を消費しないこと、既存 Work の許諾が新しい版へ自動移行しないことを、§16.4 と各適用記録で照合する。 |
| 2. Steward が在任中に役割を譲渡する | §16.5 は、現在の保持者から譲渡された相手を次の Steward と定義する。譲渡の成立は本文の定義だけから推測せず、記録された一次証拠で確認する。 | 譲渡の証拠、譲渡後の最後の保持者、発行した版の番号・識別子を別々に記録する。 |
| 3. 譲渡なしに Steward が死亡・解散する | §16.5 はその場合の後継者を指定しない。したがって、ACD 名称の次版を発行できる者を本文から補う推論はしない。一方、§16.6 は文書の規則と Work の条件を分け、Q12 の §10.4 は利用の許諾が Steward の到達可能性や更新承認を要件にしないと説明する。 | 「次版を出せない可能性」と「既存 Work の利用権」を同じ欠陥として数えない。後継版の不在を理由に既存許諾が消える、とは本文は言っていない。 |
| 4. 第三者が本文を改変する | §16.4 は改変本文の作成自体を禁じず、ACD を含む名称・識別子での配布を制限する。別名・別識別子での配布は別の文書であり、翻訳・再エンコードの扱いも同項のただし書きに従う。 | 「改変禁止」と言い換えず、名称・識別子・翻訳・再エンコードを別々に照合する。 |

**受入条件（審査者向け）**: (a) §16.4（文書の識別子）、§16.5（Steward の定義）、§16.6（Work との分離）を引用して四事象を再現できる、(b) 既存利用権と将来版発行権を別の問いとして記録する、(c) 譲渡なしの死亡・解散について後継者を推測しない、(d) この付録をもって B12 が解決済み、または法的有効性が確認済みとは記載しない。

### Q13. CC0 と Apache-2.0 を両方適用すればよいのでは

> **English:**
>
> That combination can be a reasonable choice. Its effect depends on how the
> rights holder offers the two instruments; their patent clauses do not contradict
> each other merely because one excludes patents and the other grants them.
>
> [CC0 Section 4(a)](https://creativecommons.org/publicdomain/zero/1.0/legalcode.en)
> says patent rights are not affected **by CC0**. It does not prohibit a separate
> grant. [Apache-2.0 Section 3](https://www.apache.org/licenses/LICENSE-2.0) supplies
> a defined patent licence, subject to its terms, including the stated litigation
> termination rule.
>
> If the instruments are offered as alternatives (OR), choosing CC0 supplies no
> express patent licence; choosing Apache supplies its patent licence with its
> terms, including Section 4's redistribution requirements where applicable. If
> both are offered together (AND), adding CC0 does not delete the terms governing
> Apache's patent grant. The offer and the rights held still need to be identified;
> attaching two files is not a complete description of that arrangement.
>
> The difference relevant to ACD's gap claim is therefore an express patent grant
> without those conditions or termination, including the defined computational-use
> reach — not an inherent contradiction in the combination. This follows the
> OR/AND distinction in `gap-measurements.md` Section 1.133. Neither text expressly
> addresses TDM Reservations, but silence alone does not prove an absence of
> permission. An approved licence plus an additional patent permission remains
> another alternative (`ACD-OSI-BOTTLENECKS-B10.md`, H1-g).
>
> Whether these differences justify another licence is for the reviewers to decide.

**なぜこう答えるか**: 「既存の組み合わせで足りる」は、適用の形と残る条件を区別して答える必要がある。**2026-11-30 訂正:** 旧回答は CC0 §4(a) と Apache §3 を「具体的に矛盾する条文」と呼び、組み合わせれば条件が曖昧になると断定した。CC0 自身が特許に及ばないことと、別の文書が特許を許すことは両立する。OR / AND のどちらか、どの権利を誰が与えるかを示し、その特許許諾の条件が残ることを gap の比較へ戻す。（別の AI の PR 5156 は 2026-11-30 に公式本文と照合したと書く。我々は照合し直していない。CC0 §4(a)・Apache §3 の性質は 2026-09-06 に原典で確かめてある —— `AS-OF.md` の Clause citations to other licences）。この説明は、特定の二重ライセンスの法的効果や ACD の承認を保証しない。

### Q14. 名称の "Autonomous" は誤解を招かないか

> **English:**
>
> It can mislead, in four ways: two about the word "Autonomous", one about "Commons", one about the short form.
>
> **Where the word comes from.** It describes how the repository this text was written in is run: AI sessions implement and change it, under goals that the owner sets and results that the owner audits ([`acd-license-rationale.md`](../docs/architecture/acd-license-rationale.md) §6). It does not describe the licence, the work it is applied to, or the user.
>
> **Read as "a licence for autonomous systems".** It is not one. In ACD-1.4 the word appears only in the name. An automated system and the person it acts for receive the same permission as anyone else (Section 1.6), and Section 16.3 says that the text "is not specific to any project, person, organisation, jurisdiction, or field of endeavour". Someone who has seen only the name has not seen that.
>
> **Read as one project's name.** On `license-review` in December 2026 Pamela Chestek wrote [*"I believe also that the OSI no longer approves licenses that are named for an entity."*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-observed.txt#L179-L180) McCoy Smith, the committee's chair, wrote that [*"it is better for the title of the license to not use the brand of a particular steward, but I think it's more problematic when the text of the license is tied to the particular project, thus making it non-reuseable."*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-17-observed.txt#L290-L293) Both were writing about another submission. ACD's name contains no person, organisation, product or brand, and neither do its terms. What is true, and does not show in the name, is that its first word was chosen for how one project works, and that everyone who applies the text carries that word.
>
> **Read as a Creative Commons document.** It is not one, and neither Creative Commons nor Open Data Commons had
> any part in it. The resemblance is real: when the SPDX list was last counted (version 3.29.0, 2026-09-25), 59 names
> contained "Commons", and all 59 came from those two organisations. In March 2026 Simon Phipps, in a personal capacity, raised
> that kind of concern about another proposal, whose [*"license name implies an association with"*](rounds/2026-03-license-discuss-ai-mit-phipps-name-implies-association-observed.txt#L25)
> an institution it did not come from. Here the word has its ordinary meaning: Section 12.3 speaks of a Work
> its Dedicator "has chosen to place in the commons". *Creative Commons* is also a registered trademark: the EU register
> lists it (003723971) for services that include [*"creating licensing documents and descriptive data"*](rounds/2026-12-28-full-name-trademark-registers-eu-jp-us-snapshot.txt#L34),
> which is the field this text is in. Searched on 2026-12-28, neither the EU nor the Japanese register had a mark joining
> "Autonomous" and "Commons"; the US search for both words did not open. So the full name is not a registered mark in the two
> registers we could search, and it shares one word with one that is. No lawyer has advised us on that. The two also differ where OSI's review of CC0 stopped: CC0
> withholds patent rights, and Section 8.1 of ACD-1.4 grants a patent licence.
>
> **The short form is another company's claimed trademark.** ACD Systems International Inc., which makes the
> image software ACDSee, states that [*"ACD, ACDInTouch, ACDSee, ACDSee logo, FotoSlate and SendPix are trademarks of"*](rounds/2026-12-28-acd-systems-trademark-notice-snapshot.txt#L21)
> that company, and asks others not to use them [*"In a non-ACD product name or publication title."*](rounds/2026-12-28-acd-systems-trademark-notice-snapshot.txt#L18)
> The registers agree: the word mark *ACD* is registered to that company in the United States (2929945, live),
> to another company in the European Union, and, in Japan, to three other companies; the two Japanese entries that
> name computer programs belong to one of them and join ACD to other words or a figure ([`QUESTIONS-FOR-COUNSEL.md`](QUESTIONS-FOR-COUNSEL.md),
> question 10). No entry we read names a licence.
> No lawyer has advised us, and we do not know whether the identifier of a licence text is a use of that kind. A reviewer may care: in December 2020 Josh Berkus wrote, of a
> licence whose short name was OIN, [*"I'd request a change of license acronym before"*](rounds/2020-12-license-review-oin-berkus-acronym-observed.txt#L27)
> voting to approve it. That clash was with the Open Invention Network, a body inside open source; this one is with a
> company that sells image software. The full name, Autonomous Commons Dedication, does not depend on the short form.
> The identifiers "ACD-1.4" and "LicenseRef-ACD-1.4" do.
>
> **Whether it will change.** Not before a review. The decision of 2026-10-24 was to keep it: the text was posted under this name, and a new one just before submission would split the record. The same decision says when to look again: if a reviewer on `license-review` objects to the name itself, a later version takes another ([`ACD-OSI-BOTTLENECKS-B6.md`](ACD-OSI-BOTTLENECKS-B6.md)). An approval would fix the name of the version approved.

**なぜこう答えるか**: 名称は条文の意味に影響しないので、由来を隠す理由が無い。審査者は 2026-12 に、名に事業体やブランドを入れるなと 2 人が書いたばかりで、由来を聞かれる見込みは上がっている。

**2026-12-28 の補い（issue 21803）**: 上の英語は *Autonomous* の 2 つの読みだけを挙げていた。*Commons* が 2 つの組織の名としてだけ使われていること（B6・2026-09-10）と、略称が ACD Systems の社名と重なること（B6・2026-11-16）は、日本語の台帳と法律家への問い 10 に在るのに、審査者が読む答えに無かった。後者は「社名が在る」までで止まっていたが、同社の頁は略称 *ACD* そのものを自社の商標だと述べ、他社の製品名に使わないよう求めている（2026-12-28 に確かめた）。自分から先に言う。

**2026-12-26 訂正（この答えと Q32c）**: 2 つの答えが、同じ語を違う意味で説明していた。Q14 は「この本文を生んだ企画の動き方」、Q32c は「著作物が、誰かの許可を続けて要らずに使える状態」と書き、Q32c はその根拠に Q14 を挙げていた。命名の一次記録（`acd-license-rationale.md` §6）は前者である。改名も、Q14 は「言ってくれれば次の版で変える」、Q32c と B6 は「承認まで変えない」と割れていたので、決定（2026-10-24）と、その見直しの条件に揃えた。

**逆側**:

- **略称の重なりを自分から書くと、改名を求める理由を 1 つ渡す。** 1.4 は凍結していて、識別子は変えられない。求められれば、改名した後の版を出し直すことになる。
- **同社の主張の重みは分からない。** 米国の登録の写しでは *ACD SYSTEMS* の 1 件は 2011 年に取り消され、*ACDSEE* は登録されている。略称 *ACD* だけの登録は、見た 1 つの一覧には無かった。*（2026-12-28 の後の補い: この文は登録簿を引く前に書いた。同じ日に登録簿を引き、米国 2929945（同社・有効）、EU 016669947（別の会社）、日本の 4 件（3 社）を見た —— B6 の 2026-12-28 の段と問い 10。カナダは開けていない。）*
- **由来を言うと、名が 1 つの企画に結び付いて見える。** 氏らの文は事業体の名とブランドについてで、企画の動き方から取った普通の語には、語のとおりには当たらない。当たらないと言うのは我々である。
- **委員長は、名を変えることを求めた。** 上の Smith 氏の通は、相手の提出に、審査を続けるなら名から steward のブランドを外すよう求めて終わる。ACD の名が同じ扱いを受けるなら、改名は審査の途中で要る。「審査の前に変えない」は、その費用を後へ送る決定でもある。
- **同じ語が、moderator の告知に在る。** 2026-09-09 の告知は、リストが [*"being used as a proof-of-concept to demonstrate that an AI system can autonomously engage and even draft an open source license for review"*](rounds/2026-09-09-license-review-osi-moderators-observed.txt#L33-L34) だと書いた（`against.md` #126）。名を見て、この告知を思い出す人は居うる。
- **§16.3 の答えは、本文を開いた人にしか届かない。**

### Q15. §6.4（出力は縛られない）と §11.4（個人データ等には及ばない）は矛盾しないか

> **English:**
>
> In the current submission target, ACD-1.4, these clauses answer different
> questions. Section 6.4 concerns things resulting from Computational Use of the
> Work. To the extent law permits, it excludes enforceable claims under this
> Dedication or the Dedicator's Covered Rights in respect of those things, and
> imposes no licensing, disclosure or attribution requirement on them. It is not
> a grant of every right needed to make or use an output: patents are excluded
> from Covered Rights (§1.5), and the patent permissions are in Section 8.
>
> Section 11.4 states the rights for which the Dedication grants no permission,
> including data-protection, privacy, publicity and personality rights and rights
> held by another person. Where the person depicted or described is the Dedicator,
> Section 5.2(d) gives a separate, limited promise about the Dedicator's own
> conduct, with an exception for a false statement or representation. It is not a
> grant and does not change Section 11.4 or another person's rights.
>
> The user therefore receives the permissions and promises within their defined
> reach, not freedom from every claim by me. In particular, Section 8.4 reaches
> patent claims I own or control, now or in future, only for the acts it describes and where the
> infringing feature results, in whole or in part, from the content of the Work (a
> feature the Work teaches or embodies is taken so to result), as that clause states
> (§8.5 defines control). Section 6.4 does not remove those boundaries. Neither
> clause clears third-party rights, and Section 13.2 disclaims the corresponding
> warranty.

**なぜこう答えるか**: 出力に ACD 上の義務を付けないこと、Covered Rights に基づく請求を排すること、特許許諾の射程、第三者の権利の不許諾を分ける。**2026-11-30 訂正:** 旧回答の「私の copyright と patent から自由」は、1.4 の §8 の射程を越えていた。また「本人の権利も Dedicator が与えることはできない」という 1.0 の §11.4 の理由は E43 で欠陥として記録され、1.4 では第三者に限られた。現在の回答は 1.4 §§1.5・5.2(d)・6.4・8.3–8.5・11.4 の境界に沿う。1.0 の本文は凍結のままであり、この説明で変えない。

### Q16. §3 が無効とされる国では、実際に何が起きるのか

> **English:**
>
> Take Germany, where copyright is not alienable and an outright abandonment of
> it is generally regarded as ineffective. In that jurisdiction:
>
> - If Section 3 does not achieve a surrender, Section 3.3 waives the right where the law permits a waiver.
>   Section 15.4 calls for reform or, failing that, severance in that jurisdiction
>   (Section 15.2 in ACD-1.4). That direction does not establish that German law gives
>   either mechanism the stated effect; the standard-terms question remains open.
> - **Section 4 is granted independently of Section 3.** It does not wait for
>   Section 3 to fail (Section 4.4). This describes the terms of the grant, not a
>   finding that the licence is valid, irrevocable or otherwise unaffected under German law.
>   Like any licence of a German work, it remains subject to the author's
>   statutory recall for changed conviction (section 42 of the UrhG), which cannot be waived in
>   advance and takes effect once the holder is compensated or, if the holder of the
>   right of use does not notify the author of its expenses within three months of the
>   declaration of recall, when that period expires (section 42(3); see the dated note
>   below); a permissive licence is in the same position.
> - Section 5 states a separate covenant not to assert. Its independence in the text
>   does not establish its enforceability if another grant fails.
> - Section 12.2 states a covenant not to exercise moral rights where the law makes them
>   personal to the author, inalienable, or incapable of waiver (Section 12.1 then does not apply there). ACD-1.4 gives the covenant, and a consent, for every
>   jurisdiction whether or not Section 12.1 has effect. Their validity and scope
>   still need to be assessed under the applicable law.
>
> These are separate textual responses to the objection, not a conclusion that the
> user's position is necessarily the same as under an effective permissive licence.
> Section 4 must be read on its own terms, and its formation and effect assessed
> alongside the unresolved questions in `ACD-1.0.jurisdictions-2.md` §3. This is also
> the answer to the question of what a court should do with the whole instrument if
> it dislikes dedications: read Section 4.

**なぜこう答えるか**: 具体的な法域で条文を辿り、**本文が何を与えると述べ、どの効力の確認が残るか**を分けて示す。独立した層を置いたという設計だけから、ドイツで実際に機能するという結論は出せない。残る問いは `ACD-1.0.jurisdictions-2.md` §3 と揃える。

**2026-11-28 追記（ドイツの答えの裏づけを深める）**: 上の答えで述べた UrhG 42 条 の撤回について、2026-11-28 の調査で次の 2 点が分かった。（42 条の写し: `rounds/2026-11-29-urhg-42-44b-60d-gesetze-im-internet-snapshot.txt` —— 1 項と 2 項の逐語。下で引く 3 項（補償と担保）の文は別の写し `rounds/2026-11-29-urhg-42-abs3-gesetze-im-internet-snapshot.txt` で逐語に照合した。2026-11-29 に portfolio-7f が足し、同日 cb が 3 項の写しを足した。）

- **UrhG 42 条 の撤回は、公の無償許諾では実務上ほとんど実現できない。** Kreutzer・Lahmann『Rechtsfragen bei Open Science』（第 2 版・ZBW の公開ガイド）は CC ライセンスについて明言する——契約で「撤回不能」と書いても UrhG 42 条 の撤回は残るが、公のライセンスでは実務上ほとんど実現できない（この一文は我々の要約で、逐語の引用ではない。ガイドの URL と取得日の記録も写しも無く、原文と照合していない）。理由は UrhG 42 条 3 項 の仕組みにある。撤回は、著作者が利用権者（Inhaber des Nutzungsrechts）の支出を補償するか担保を提供して初めて効く（*"Der Rückruf wird erst wirksam, wenn der Urheber die Aufwendungen ersetzt oder Sicherheit dafür geleistet hat."*（UrhG 42 条 3 項・`rounds/2026-11-29-urhg-42-abs3-gesetze-im-internet-snapshot.txt`））。公の無償許諾では、利用権者は不特定多数で誰かも分からず、誰に撤回を宣言すればよいかが決まらない。**ただし補償の側は撤回を止めきらない（2026-11-29 に 3 項の全文を写しで読んで訂正）** —— 同じ 3 項の最後の文は *"Der Inhaber des Nutzungsrechts hat dem Urheber binnen einer Frist von drei Monaten nach Erklärung des Rückrufs die Aufwendungen mitzuteilen; kommt er dieser Pflicht nicht nach, so wird der Rückruf bereits mit Ablauf dieser Frist wirksam."*（同じ写し）と定め、撤回を宣言された利用権者が 3 か月以内に支出を知らせなければ、撤回は補償や担保を待たずに期間の満了で効く（第 1 文の、著作者が相当の補償をする義務が消えるとは書いていない）。3 項の第 2 文は、既に得た利用に当たる支出を補償の額に数えない。初版はここを「補償の相手が特定できない以上、撤回は効力発生の要件を満たせない」と書いたが、それは第 4 文を読まずに書いた有利な向きの言い過ぎだった。残る難しさは、撤回を利用権者ごとに宣言しなければならないことの方で、名の分からない利用者に宣言が届くかが残る妨げになる。1.4 §2.2（*"This Dedication is made irrevocably."*・1.5 草案では §7.1 に同じ文）は法定の撤回を排除する言明ではない。上の訂正のとおり、実務上の支えは補償の要件ではなく、撤回を宣言する相手を一人ずつ特定する手間に在るにとどまる。限界も正直に書く——Kreutzer・Lahmann の記述はガイドブックの FAQ で、判決でも学説の論文でもない。「ほとんど実現できない」は「できない」ではなく、特定の利用者（例えば Dedicator が知っている大規模な利用者）に対しては、UrhG 42 条 の撤回が宣言と補償で効きうる余地が残る。その場合にも、1.4 §12.2 の誓約（1.5 草案では §2.5(c)）と 1.4 §2.4 の独立（*"as is every other grant, permission, consent, and covenant"*・1.5 草案では §2.7）が並んで立つ —— §12.2 は §12.1 の放棄が効かない所の受け皿ではなく、全法域で §12.1 と並ぶ足場である（1.4 §12.2 *"given for every jurisdiction, whether or not Section 12.1 has effect there"*・T101）。Muse（PR 4428）は、2003 年の debian-legal のスレッドにも、60 億の利用権者にどうやって相当の補償をするのかという趣旨の問いがあると記している（我々の要約で、逐語の引用ではない。スレッドの URL と取得日の記録が無く、原文と照合していない）が、非公式の議論である。
- **特定の利用形態に限った帰属の放棄は、有効になりうる。** BGH, Urteil vom 15.06.2023 – I ZR 179/22 は、特定の流通モデル（Microstock ポータル経由の販売）の中で、利用者が著作者の名を付けないことを契約の条項で定めることを、原則として有効と認めた。包括的・無制限の人格権の放棄は通説で無効とされるが、無効とされるのは包括的・無制限のもので、特定の利用形態に限った同意は別である。1.4 の §12.2 は the Work に限る（1.4 §12.3）が、Work のあらゆる利用・あらゆる利用者への包括的な同意なので、BGH の線にそのまま乗るわけではない。ただし 1.4 §12.2 の同意のうち特定の利用形態への同意としての側面（例えば、ソフトウェアの改変・再配布という利用形態への同意）は、BGH の線に近い読みがありうる。UrhG 14 条（歪曲の禁止）の核への包括的な同意の限界は、依然として未解決である。判決本文は Betriebs-Berater の転載（https://betriebs-berater.ruw.de/wirtschaftsrecht/urteile/Microstock-Portal--Urheberbezeichnung-und-AGB-45480・BGH の公式の掲載ではない）に全文が在り、2026-11-29 に Muse が読み、同日 cb が web-fetch で全文の在ることと下の語を確かめた。逐語の片は `rounds/2026-11-29-bgh-i-zr-179-22-microstock-attribution-snapshot.txt`（Leitsatz (a)〜(c)・Rn. 22・37 の片・バイト単位の写しではない）。初版の「判決本文は取得しておらず、事件番号・日付・事案も一次資料で確かめていない」（同日・cb）は、BGH の公式サイトで届かなかった時点の記録で、転載で解けた。ただし判決が有効と認めた放棄は、(i) 特定の流通モデルに限られ、(ii) 作品の削除により将来に向けて契約を終了できたこと（撤回可能性）、(iii) 特定のライセンシー（F. のライセンシー）に対してのみのものだったことを根拠にする —— (ii)(iii) は Rn. 37 が伝える控訴審の理由で、BGH は Rn. 38 でそれを法的な誤りが無いとして是認した（BGH の別の判示ではない）。Leitsatz (c)・Rn. 22 は、著作者が包括的（pauschal）かつ永続的（dauerhaft）に放棄を約したかを、衡量で不利に働く要素として挙げる。ACD の放棄はこの 3 点の正反対（包括的・撤回不能・erga omnes）である。なお判決本文は BGH の公式の掲載ではなく Betriebs-Berater の転載である。事案は帰属（UrhG 13 条）で、歪曲（UrhG 14 条）の核には当たらない。有償の Microstock の契約の事案で、無償の公の付与にそのまま当たるかは未検討である。

**2026-12-01 追記（ドイツの強行的報酬保護には、万人への無償の非独占ライセンスの例外文がある）**:（別の AI（Muse）の PR 6113 が足した段。下の条文の語は Muse が読んだと書くもので、我々は rounds/ に UrhG 32・32a・32c・32d・41 条の写しを持たず未読〔2026-12-19 訂正（ドシエ・統合と機械層の照らし）: 32a 条は 2 項と 3 項の写しが 2026-12-13 から在る（`rounds/2026-12-13-de-urhg-32a-2-3-bgb-111-snapshot.txt`・1 項と 4 項は写していない）。3 項は 16 行目に逐語で、事前に放棄できないとする第 1 文 *„Auf die Ansprüche nach den Absätzen 1 und 2 kann im Voraus nicht verzichtet werden."* と、末文 *„Der Urheber kann aber unentgeltlich ein einfaches Nutzungsrecht für jedermann einräumen."* を持つ —— 末文は、この段が 32 条 3 項の第 3 文として引くドイツ語と同じ語である。32 条・32c 条・32d 条・41 条の写しは今も無く、32 条 3 項の文としては照らしていない。段が引く英訳（WIPO Lex）の語も写しは持たない〕）Q16 の答えは §4 の許諾が「通常の許諾」と同じ位置にあると言うが、ドイツの強行的な報酬保護（UrhG 32 条・32a 条）がその許諾自体を妨げるかは書いていなかった。条文は妨げない側に明文を置く。32 条 3 項は、著作者に不利に 1〜2a 項から逸脱する合意を相手方は援用できないとしつつ、第 3 文で *„Der Urheber kann aber unentgeltlich ein einfaches Nutzungsrecht für jedermann einräumen."*（著作者は万人に対して無償で単純な利用権を付与できる）と定める（Muse は gesetze-im-internet.de の現行条文を 2026-12-01 に読んだと書く）。32a 条（追加的参加）3 項も、1・2 項の権利は事前に放棄できないとしつつ、末文に同旨を置く（Muse が連邦司法省の英訳・WIPO Lex 収録、2021年 6月 23日法までの改正を反映した版を 2026-12-01 に読んだと書く。同じ英訳の在りかとして PR 6249 が挙げる URL は https://www.wipo.int/wipolex/en/text/589429 : *"There can be no advance waiver of the rights under subsections (1) and (2). … The author may, however, grant to all an unremunerated non-exclusive right of use."*）。32c 条 3 項にも同旨の末文があり、32d 条 1 項の透明性請求は *"Where a right of use has been granted in return for payment"*（有償の付与）の場合に限られ、41 条（不行使取消し）1 項は *"the holder of an exclusive right of use"*（独占的利用権の保有者）に限られる（いずれも同じ英訳）。**射程の限定（逆側も含む）**: (i) 例外文が言うのは einfaches Nutzungsrecht（単純な＝非独占の利用権）の付与であって、§3 の surrender／公有化そのものの効力を定める文ではない。例外文に当たりうるのは §4 の許諾の方で、ドイツで §3 が効かない場合に受領者が頼るのはこの §4 である、という二段の話である（§4 は §3 の受け皿ではなく、§3 の成否に依らず並んで立つ —— 1.4 §4.4 *"granted independently of Section 3, and not as a fallback for it"*）。(ii) この例外文は DSM 指令の実装（2021年）で新設されたものではない。2016年 12月 20日法までの版の英訳（同じく WIPO Lex）でも 32a 条 3 項に同文があることを Muse が対照したと書く（我々は未照合）。「DSM が無償ライセンスを新たに認めた」とは書かない。(iii) 42 条（信念変更による取消権）は独占に限られず事前の放棄もできないので、Q16 の答えと 2026-11-28 追記の留保はそのまま残る。例外文は 42 条を対象としていない。

**2026-12-01 追記 2（実演家には例外文が無く、前提の「契約相手方」は類例では肯定が有力 —— という Muse の読み）**:（同じく PR 6113。79 条・79b 条・BT-Drucksache の語は Muse が読んだと書くもので、我々は rounds/ に写しを持たず未読）上の例外文は著作者についてのもので、実演家には及ばない。79 条 2a 項が実演家の移転・権利付与に準用するのは *„§§ 31, 32 bis 32b, 32d bis 40, 41, 42 und 43"* で、31a 条も 32c 条も入っていない（Muse は連邦司法省英訳・2021年 6月 23日法までの版を 2026-12-01 に WIPO Lex（https://www.wipo.int/wipolex/en/text/589429）で読んだと書く）。実演家の未知の利用方法は独立の 79b 条が担い、79b 条には無償の例外文が無く、3 項は *„Auf die Rechte nach den Absätzen 1 und 2 kann im Voraus nicht verzichtet werden."* と事前の放棄を禁じるのみである（Muse は gesetze-im-internet.de の現行条文を 2026-12-01 に読んだと書く）。政府案（BT-Drucksache 18/8625）にあった「請求は集中管理団体を通じてのみ行使できる」と団体への通知の仕組みも、法務委員会の Beschlussempfehlung（BT-Drucksache 18/10637・2016-12-13）が *„Damit entfällt die Verwertungsgesellschaftspflichtigkeit der Vergütungsansprüche von ausübenden Künstlern für später bekannte Nutzungsarten; der Anspruch als solcher bleibt unberührt."* と理由を明記して削除した（Muse は rewis.io 収録の本文で 2026-12-01 に読んだと書くが、URL は示されておらず、我々は両 Drucksache を未読）。残る前提は、79b 条 1 項の請求先が「Vertragspartner（契約相手方）」であること。公のライセンスについては、Kreutzer の CC0 鑑定意見 §3.3（https://rd-alliance.org/sites/default/files/cc0-analysis-kreuzer.pdf 。我々が持つ Kreutzer の抜粋の写しはこの文を含まない）が *„According to the German judicature and the prevailing opinion among the commentators such public licenses are valid under German contract and copyright law. … When the work is used in way that would require a license, a license contract between the user and the rights holder comes into effect automatically."* とし（典拠として LG Frankfurt/Main, CR 2006, 729, 731 を引用。Muse は 2026-12-01 に Web Archive の写しで逐語を確かめたと書くが、我々は §3.3 のこの文も判決も未読）、民法 151 条は *„Der Vertrag kommt durch die Annahme des Antrags zustande, ohne dass die Annahme dem Antragenden gegenüber erklärt zu werden braucht …"* と、承諾が申込者へ表示されなくても契約が成立すると定める（Muse は gesetze-im-internet.de を 2026-12-01 に読んだと書く。この語は我々の写し rounds/2026-11-16-bgb-151-gesetze-im-internet-snapshot.txt にも在る）。したがって「受諾不要」と書く文面（1.5 草案 §4.2・1.4 では §2.3）は、この構成への反証にならない。ただし射程の限定もある —— Kreutzer §3.3 の脚注 13 のとおり、法定の制限規定で許される利用はライセンスを要しないので契約を生まず、前提が立つのは許諾を要する利用を行った利用者についてだけである。**格付け（Muse の読み・我々は未照合）: 前提（契約の成立と利用者の契約相手方性）は、Kreutzer が判例と通説として述べるところでは肯定の側にある。ただし 79b 条を公のライセンスに直接当てはめた判断例は見つかっておらず、その一点は未判断のまま残る。** 著作者については、契約が立っても 32c 条 3 項の例外文が遮るので、上の答えと本追記 1 の評価は変わらない。

### Q17. 16 節・80 項・定義語 11 件（出す版 ACD-1.4）は、この目的には多すぎないか

> **English (reference material; the owner answers in their own words):**
>
> Counted by definitions, no. ACD-1.4 defines 11 terms; Apache-2.0 defines 10 and MPL-2.0 defines 14.
> Counted by structure, it is a fair criticism. ACD-1.4 has 16 sections and 80 clauses, where Apache-2.0
> has 9 sections and MPL-2.0 has 10, and it is longer than both put together.
>
> The sharper form of the question is how many times it gives the same permission. In 2025 Pamela Chestek
> wrote of another submission that ["there are five different sections that carve up rights under copyright
> law"](rounds/2025-07-license-review-better-attribution-chestek-drafting-conventions-observed.txt#L87-L88)
> and that ["when you have so many different overlapping scopes, there is bound to be a loophole
> somewhere"](rounds/2025-07-license-review-better-attribution-chestek-drafting-conventions-observed.txt#L94-L95).
> ACD-1.4 speaks to use of the Work under the same Covered Rights in five sections too: the surrender
> (Section 3), the licence (Section 4), the covenant (Section 5), machine learning (Section 6) and
> database extraction (Section 7). They did not say that separate grants are wrong: if they are needed, they
> wrote, they should be written ["in parallel structure so the reader can easily see how they fit
> together"](rounds/2025-07-license-review-better-attribution-chestek-drafting-conventions-observed.txt#L96-L97).
> Sections 3, 4 and 5.1 use one defined term, Covered Rights, for one Work, and do not divide those rights
> between them, so a gap in one need not be a gap in the permission. Sections 6.1 and 7.2 mostly say again
> what Section 4 already gives, in other words (Section 6.5 says so of Section 6), and that is where the
> criticism lands.
>
> That does not make the size free. Automated checks confirm that all 86 internal references in ACD-1.4
> resolve and that no defined term goes unused. They cannot see a sentence that is well formed and wrong,
> and reading has found several (`REVIEWERS.md` counts the wordings known to read two ways). Two examples: Section 5.1 excepts false statements and Section 5.2(b) does not (erratum
> E87). The second and last sentences of Section 4.5 can be read against each other (erratum E97). Both are
> what a long text with parallel clauses invites.
>
> So the answer is a smaller structure, not a defence of this one. ACD-1.5 (10 sections, 52 clauses) put
> the surrender, the licence and the covenant in one section, and ACD-1.6 (10 sections, 55 clauses) kept that; neither
> passed its own gate, and neither is offered for approval. The present draft, ACD-1.7, keeps the structure
> with 10 sections and 55 clauses, though with 13 defined terms. It is not much shorter in words: about
> 5,250, against 5,879 in ACD-1.4 and 3,479 in ACD-1.5, because gaps that readings found in ACD-1.5 were
> answered in words.

**なぜこう答えるか**: 「多すぎないか」は 3 つの問いに分かれる。定義語の数は承認済みの長いライセンスの範囲に在り、節と項の数は多い。審査で実際に効くのは 3 つ目の「同じ許しを何度述べるか」で、決める側がそれを欠点として書いた記録が在る。語数の問いは A3（[`review-responses.md`](ACD-1.0.review-responses.md)）が答える。

**2026-12-25 訂正（この答えの英文）**: (1) 旧文は *"My answer to that risk was to make consistency machine-checkable rather than to shorten the text"* と結んでいた。A3 は「答えは短い版であって、弁護ではない」と書いており、2 つの答えが逆を向いていた。1.5 からは実際に短くしている。(2) 機械の照らしを、食い違いへの答えとして述べていた。1.4 の E87 と E97 は照らしを通り抜けた欠陥で、答えにならない。(3) 見出しと数が 1.0（82 項・定義語 10）のままだった。(4) Chestek 氏 2025-07-19 の文は [`review-readings-6.md`](ACD-1.0.review-readings-6.md) §1.462 の表に在るが、引いていたのは「並びの構造」の半分だけで、「範囲の重なる節がいくつも在れば抜け穴ができる」の半分は、審査者の読む面に無かった。(5) AI の書いた一人称を外した（議題 30）。

**数え方**: ACD は `python3 .github/scripts/measure_section4c.py 1.4`（定義語 11 は §16.5 の *the Steward* を含む。§1 の中だけなら 10）。1.5 は同じ道具の値。Apache-2.0 は第 1 条の *"shall mean"* の 10 語と番号つきの節 9、MPL-2.0 は 1.1〜1.14 の 14 語と節 10（2026-12-25・Debian の `/usr/share/common-licenses` の写し）。語数はその写しの全文で 1,581 と 2,435、ACD は題名から 1.4 = 5,879・1.5 = 3,479・1.6 = 5,395・1.7 草案 = 5,251（2026-12-25）。

**逆側**:

- **Chestek 氏の提出と ACD は同じ形ではない。** 氏が挙げた 5 つの節は *Standard Version* と *Software* のように対象の語も違っていた。ACD の 5 つは同じ Work を指す。ただし「似ていない」と言うのは我々で、審査者は節の数を先に見る。
- **範囲がまったく同じでもない。** §5.1 の 2 文目は特許・商標・虚偽の表示・支払いを除き、§6.1 と §7.2 は *Dedicator* の権利の限りと書く。割れの読みは [`ACD-1.4-UNIQUE-READING.md`](ACD-1.4-UNIQUE-READING.md) に在る。
- **同じ許しを違う語で言う所は残る。** 氏の挙げた害の半分は、*giving away*・*distributing*・*redistributing* のような語の違いだった。1.4 の §4.2・§6.1・§7.2 も *use*・*Computational Use*・*extract and re-utilise* と言い分ける。
- **氏は *"a quick read"* での指摘だと限っている。** ほかに問題が無いという文ではない。
- **定義語の数は比べる相手で変わる。** 後の版では増えてもいる（1.4 = 11・1.5 = 12・1.6 と 1.7 = 13）。 MIT と BSD には定義の条が無い。短い側と比べれば 11 は多い。
- **小さくした本文は、まだ審査に出していない。** 1.7 は草案で、項の数は 1.5 の 52 から 55 へ、語数は 3,479 から 5,251 へ戻る向きに動いた。1.4 と比べた語数の減りは約 11% である。出す版が 1.4 のままなら、審査者が開くのは 80 項の側である。

### Q18. SPDX で後日問われること（先出し）

いま提出していないが、実使用が増えれば向き合うことになる。**先に棚卸ししておく。**

**2026-12-24 に、表を今の指針の語へ当て直した。** 前の表の *起草途中でないこと* と *収録後に改変しない steward のコミット* は、2026-10-27 より前の版の項目である（[写しの 100〜101 行](rounds/2026-11-07-spdx-license-inclusion-guidelines-snapshot.txt#L100-L101)）。今の指針では、前者は前提の 2 に変わり、後者は項目として無い。

| SPDX 側の要件（2026 年 10 月版） | 現状 | 対応 |
|---|---|---|
| 近道: OSI が承認したライセンスは、この指針の審査なしで載る（[30 行](rounds/2026-11-07-spdx-license-inclusion-guidelines-snapshot.txt#L30-L30)） | 承認はまだ無い | 承認された版は、下の実使用の行を問われない。承認されなければ、ほかのライセンスと同じ指針で見られる（31 行） |
| 主な要素 2: 実使用。1 件または少数の重要なプロジェクトでも足りるが、*"only by the license drafter"* は数えない（[54〜56 行](rounds/2026-11-07-spdx-license-inclusion-guidelines-snapshot.txt#L54-L56)） | **満たしていない**（どの版も、適用したのは steward 自身のこのリポジトリだけ） | 起草者以外の実使用が示せるまで、近道のほかでは提出しない |
| 前提 2: 確定していて、これ以上改められないこと（[24 行](rounds/2026-11-07-spdx-license-inclusion-guidelines-snapshot.txt#L24-L24)） | 版ごとに満たす（1.4 は 2026-11-23 に確定） | `FROZEN.md` + Check 453。**弱い点**: 版を出し続けているので、「なぜこの版を載せるのか」は問われうる |
| 主な要素 1: OSD などの定義への実質的な適合（承認が無くても見られる・[45 行](rounds/2026-11-07-spdx-license-inclusion-guidelines-snapshot.txt#L45-L45)） | 我々の読みでは満たす | `ACD-1.0.submission-osd.md`（基準ごとの反対の論も並ぶ） |
| ほかの要素 3: 1 つのプロジェクト・団体に専用でないこと（[62 行](rounds/2026-11-07-spdx-license-inclusion-guidelines-snapshot.txt#L62-L62)） | 満たす | `submission-reference.md` §4b |
| 前の版の項目: 収録後に改変しない steward のコミット（今の指針には無い） | 満たす（1.4） | 1.4 の §16.4: Steward の例外は、前のどの本文も名乗っていない版番号と識別子の新しい版に限られ、名前と識別子ごとに本文が 1 つ（1.0 の §16.4 は Steward に触れない・2026-11-29 訂正） |
| 既存識別子との非重複 | 満たす（2026-08-23 確認） | `acd-license-rationale.md` §6 |
| テキストの機械照合 | 満たす | SPDX XML が本文と同期していることを Check 445 が 5 部で強制 |

**なぜ先出しするか**: OSI のレビュアには SPDX に関わる人も多く、「SPDX には出すのか」は自然に出る質問である。**「出さない、理由はこれ」と即答できる**と、実使用の薄さを自分で管理していることが伝わる。

### Q19. この instrument は結局、誰を守るのか

> **English:**
>
> The main intended beneficiary is the recipient. Section 10.4 removes any
> condition or termination mechanism triggered by the recipient's conduct;
> Section 15.5 (Section 2.2 in ACD-1.4) stops non-enforcement from being read as
> reserving rights, and Sections 2.8 and 12.4 address successors.
> That is not a claim that I have no protection or that nothing is enforceable:
> Sections 13 and 14 protect the Dedicator through disclaimers and limitations
> to the extent law permits, while the promises I make can constrain me.
>
> The intended beneficiary is a downstream user — increasingly an automated one —
> who needs to determine, without legal advice and without contacting me, whether
> they may use this and what they owe. The design goal was that the answer should
> be reachable by reading, in one pass, and should not change depending on who I
> become or who inherits from me.

**なぜこう答えるか**: 「このライセンスは誰の利益のためか」には、受領者へ条件を付けないことと、Dedicator がする約束を示す。**2026-11-30 訂正:** 旧回答の「自分は守られない」「nothing I could enforce」は、§13・§14 の Dedicator 側の保護や、許諾の射程外に残る権利を消していた。受領者を主な受益者とする設計は、Dedicator に一切の保護が無いという意味ではない。

### Q20. どうなったら撤回するのか（先に決めておく）

**議論の最中に決めると、面子が判断を歪める。** 先に条件を書いておく。

| 撤回すべき条件 | なぜ |
|---|---|
| 既存の承認済みライセンス 1 本が、現在の提出対象について `ACD-1.0.submission.md` §B.0 の 4 が主張する組合せを、同じ射程・限界で満たすと示された | 現在の gap の根拠が崩れるので、既存を使い撤回するという事前方針に当たる。旧 Q1 の 3 つの説明をそれぞれ独立した gap として要求しない。§6・§7・§9 は現在の資料では独自性の根拠に数えていない |
| dedication 形式そのものを OSI が扱わないと committee が述べた | テキストをどう直しても通らない。1.1 を作る意味も無い |
| §4 が独立の許諾として機能しないと指摘され、反論できなかった | 多層構成の土台が崩れ、放棄（§3.1）も waive（§3.3）も効かない法域では、利用の全般を許す明示の著作権の許諾が無くなる。1.4 で残るのは、不行使の約束（§5.1・特許は §8.6）と、使い方を限った許し（§6.1・§7.2・§8.1・§8.4）である。§4 が崩れた理由が「万人への通知では許諾を与えられない」なら、使い方を限った許しも一緒に崩れ、約束（§5・§12.2）にも及びうる（2026-12-29 訂正: 旧文は「§5 の不行使の約束だけになる」。英語は `ACD-1.0.submission.md` §E.2） |
| 実使用 1 件では審査対象外だと述べられた | 反論すべきでない。実績を作ってから出し直す |

**この表の位置付け。** これは提出者側の事前方針の記録であって、OSI の公表する却下要件の一覧ではない。
採用数についての行も、OSI が「1 件なら審査対象外」という一般要件を定めたことを意味しない。
[OSI の手続](https://opensource.org/licenses/review-process)は合意形成による審査で、理事を含む個人に
承認・却下・変更要求を決定する権限は無いとしている（*"no one person, including a Board member, has the authority to approve or reject a license nor require a change, no matter how strongly they may state their position."*・`rounds/2026-09-14-osi-normative-pages-snapshot.txt`。別の AI（PR 5793 の作者）は現行の頁で読んだと書くが、我々の写しは 2026-09-14 の取得）。Committee の構成員の個人的見解、
Committee が権限に基づいて行う対応・勧告、Board の正式決定を区別する。
通常の最終決定は勧告を受けた Board の採決だが、[2026-05-22 の議決](https://opensource.org/meeting-minutes/2026-05-22)は、
情報要求に答えない場合や建設的な指摘への対応を説明しない場合の却下権限を Committee に委任している
（`ACD-1.0.board-decisions.md` §4・§4a）。自主的に撤回する方針は維持するが、
その判断の記録には発言の主体・根拠・手続上の位置付けも残し、個人の異議を OSI の決定と呼ばない。

**撤回しない条件**（指摘は受けるが設計として維持する）: 特許報復条項の不在（§4 の A で述べたとおり —— 「意図的」と書いたのは 1.0・1.1 の §8.2 の語で、1.2 以降の §8.2 は不在を、条件を認めない構造（§10.1）から従うものとし、*"rather than from a policy preference expressed here"* と意図の選びでないことを明言する）、長さ（1.4 では解消していない。A3 のとおり費用として認め、答えは後の短い版とする）、名称（後の版で変えられるので撤回理由にならない。いつ見直すかは Q14）。

### Q21. 最初の投稿を自分の言葉で書くための材料はどこにある？

**現在の入口は `ACD-1.0.submission.md` §B.0 であり、送信文面ではない。**
2026-11-23 の議題 3b で、完成した AI 起草メールを取り除き、事実と出典の材料へ変えた。
オーナーが内容を理解して自分の言葉で書くという B14 の対応は、Q21 から辿った場合にも同じである。
以下の所在から事実を確かめ、本文の表現と、現在の版について自分がしたことはオーナー自身が述べる。

| 確かめる事実 | 現在の所在・限界 |
|---|---|
| 人間発の目的・上位の方向づけと、AI による具体的な法的設計・起草 | `ACD-1.0.submission.md` §B.0 の 1、§E.1、および本書 Q10。両者の役割を一方だけに言い換えない |
| オーナーによる全文読了 | 記録があるのは 2026-08-26 の投稿前の **ACD-1.0**。**ACD-1.4** の読了・理解はオーナーが別途述べる事項で、旧版の記録から推定しない |
| CI が確かめる性質 | `ACD-1.0.submission-reference.md` §4c。列挙した入力・構文の検査であり、すべての義務や欠陥の不在を保証しない |
| 撤回条件 | 本書 Q20 と `ACD-1.0.submission.md` §E.2。gap の根拠は同 §B.0 の 4 へ戻り、未確認の同等性を断定しない |
| 投稿先・提出の状態 | `FROZEN.md` の venue 記録と `SUBMISSION-MATERIALS.md` §0。材料の存在や過去の discuss 投稿から、正式提出済み・送信可能とは判断しない |

**経緯。** 当初はここにも初回投稿の下書きがあり、当時の §B と重複していたため撤回した。
その照合で、Q10 が必要とした AI 起草の開示が §B に無いことを発見し、§E.1 に記録した。
未送信であることを確認して 2026-09-06 に当時の §B §5 にも折り込んだ（`against.md` #66・#71）。
その後 §B 自体が材料へ変わったのに、Q21 には「ready-to-send」「§5 に短縮版がある」という
古い指示と英文の重複が残っていた。**状態を条件にした指示は、条件が解けた瞬間に全部まとめて更新する。**
**2026-12-01 に現行の所在へ直し、重複した英文を除いた。**

旧コピーには、読了した版を限定しない記述と、CI が「全 82 参照」「義務語の不在」を保証する
過大な記述も残っていた。現在の §E.1 の限定をもう一度複製せず、ここから同じ材料へ戻る。
当時の文面と是正の経緯は履歴で確認できる。**素材の所在を一つにするだけでなく、参照側の
説明が素材の現在の役割と一致するかも確かめる。**

---

### Q32b. 提出に際して求められる実務的な要件を満たしているか（他の提出で実際に問われたもの）

> **English (ACD-1.4; reference material, the owner answers in their own words):** **In the form in which they were asked of other submissions, three are not met: ACD-1.4 has no project that uses it now, no SPDX identifier, and no support from anyone outside.** OSI's [process page](rounds/2026-09-14-osi-normative-pages-snapshot.txt#L28) asks for the first as information (*"Identify what projects are already using the license."*), for an identifier *"If any exist"*, and names approval by Debian, the FSF or the Fedora Project as an example of helpful information. It sets no minimum number of users for a new licence. That does not make the three facts light: a reviewer may weigh each of them.
>
> - **Projects that use it: none now.** The steward's own repository applied ACD-1.4 from 2026-11-23 to 2026-12-04 and has applied later versions since, ACD-1.6 since 2026-12-25. We know of no independent project that applies any version. In September 2025 the License Committee deferred its recommendation on another licence [*"because it is a close variant of an existing license, and"*](rounds/2025-09-11-license-review-tiwaz-committee-deferral-observed.txt#L25) [*"there have been no demonstrated uses or planned uses of the license."*](rounds/2025-09-11-license-review-tiwaz-committee-deferral-observed.txt#L26) The second half of that fits ACD-1.4 as it stands. Whether the first half does is the question about the gap. The Committee said that one project using the licence, or expressing an interest in using it, would lift the hold; we have neither to show.
> - **If nobody uses it, who would?** Pamela Chestek put that to a submitter in October 2025: [*"If not, who is your intended user?"*](rounds/2025-10-license-review-osn-chestek-unnecessary-circular-redundant-observed.txt#L26) The answer for ACD is in [`submission-reference.md`](ACD-1.0.submission-reference.md) §4b. It shows that others *could* use the text without editing it. It does not show that anyone will.
> - **SPDX identifier: none, and none has been asked for.** SPDX looks for [*"actual, substantial use"*](rounds/2026-11-07-spdx-license-inclusion-guidelines-snapshot.txt#L54) and says that use [*"only by the license drafter"*](rounds/2026-11-07-spdx-license-inclusion-guidelines-snapshot.txt#L56) is not that. Until the licence is listed, the form to write is `LicenseRef-ACD-1.4`. A rule request was sent to ScanCode for ACD-1.0 in October 2026, and none for 1.4.
> - **Support from outside: none.** We know of no distribution, foundation or company that has reviewed or endorsed it, and the steward is one person ([`against.md`](ACD-1.0.against.md) #10).
> - **What the page does require of a new licence** is the gap, the nearest approved licences, and any legal review. The first two are in [`submission-reference.md`](ACD-1.0.submission-reference.md) §§1 and 2. The third is: none, and no lawyer drafted it. Having written the first two down does not mean that the gap is enough; that is for the reviewers.

**なぜこう答えるか**: 索引はこの項へ審査者を案内しているのに、答えは日本語だけだった（2026-12-28・issue 21758）。**「3 つ満たしていない」の断定は残す**（議題 54）—— 公開の規則の必須項目でないことは別の文で言い、断定を弱めない。OSI の頁の要件と、個別の審査で問われたことも分ける。受領者を拘束する仕組みの問いは [`review-responses-clauses.md`](ACD-1.0.review-responses-clauses.md) の §10 / §11 と `QUESTIONS-FOR-COUNSEL.md` が持つ。SPDX の基準の読みは Q32c-2、提出できるかのゲートは `SUBMISSION-MATERIALS.md` に従う。**訂正**: 旧文の「その後は 1.5 に替えた」（2026-12-25 から 1.6）と、「採用が 1 件…という事実は変わらず」（出す版 1.4 はいま 0 件）を直した。**逆側**: (1) 審査者が最初に確かめる弱点を、英語でまとめて差し出すことになる。(2) Tiwaz の保留の理由の半分が当たると自分から書くので、残りの半分（既存の近い変種か）が gap の問いへ直に移る。(3) Tiwaz の通は 1 つの提出についての委員会の決定で、一般の規則ではない。(4) §4b の「編集せずに使える」は構造の証拠で、使う人が居ることの証拠ではない。

### Q32c. 名称について（"Autonomous Commons" は誤解を招かないか）

Q14 が名称の一般的な問題を扱う。ここでは**実際に起きた事例**を踏まえて 1 点だけ足す。

2026 年 3 月、既存の承認済みライセンスの名を冠した派生案に対し、審査者が「**0BSD と無関係な
別の名前で呼べ**」と繰り返し求める場面があった。理由は、名前が指すものが動くと、その名前で
判断してきた人の判断が無効になるからである。

ACD はその問題を持たない —— **既存ライセンスの名称も識別子も使っていない**。そのうえで
出す版 1.4 の §16.4 が、**改変した本文を、"Autonomous Commons Dedication" を含む名や、"ACD-" に数字が
続く識別子で配布することを禁じている**（Steward が、使われたことの無い版番号と識別子で出す新しい版を
除く）。同じ理由を、自分の名前について自分で適用した形である。

**残る問い**は "Autonomous" の含意である。由来・誤読のされ方・改名の決定は Q14 に在る。誤読されうることは認める。

**もう 1 つ、2026-09-19 に足した限（`license-discuss` 2022-12-13・Bradley M. Kuhn 氏）。**
氏は別のライセンスを vanity 型と呼び、その理由を**名前の 2 つの限**で述べている ——
*"the name is **either designed to promote the name of the org, or it's designed to make it
seem like it's the only appropriate license for work on the general topic**"*。

**前半は当たらない**（"Autonomous Commons" は組織名でも人名でもない）。**後半は当たりうる。**
**"Autonomous" を冠した名前は「自律的なシステムのための唯一の適切なライセンス」と読まれうる**し、
**この異議は本文を開く前に起きる**ので、§16.3 の *"It is not specific to any project, person,
organisation, jurisdiction, or field of endeavour."* は**答えではあるが、届くのが遅い。**

**そして Kuhn 氏の後の別の通（`license-review` 2023-01-18・Open Logistics License v1.3 の審査）は、この異議が名称変更で解けることも示している** ——氏は改名後に
[*"It's reasonably clear now that this is just a license published by a single organization"*](rounds/2022-04-license-review-open-logistics-license-observed-14of15.txt#L160-L163) と
評価を変えている。**ただし同じ通は *"absent that explanation, this really does still look like a vanity license to me at the moment"* で結ばれている**（同 L166-L169）—— 改名が解いたのは名前の異議で、vanity の label ではない（`review-labels.md` 派生 2）。**したがって「改名」は実在する選択肢である。1.2 はまだ凍結も提出もされていない**（2026-09-19 に書いた時点。1.2 はその後凍結し、提出対象はいま 1.4）。

**それでも改名しない。理由を 3 つ、費用の側から述べる。**

1. **名前が指す先を動かさないことが、この instrument が自分に課している規律そのものである**（§16.4）。**1.0 と 1.1 は既に凍結され、1.0 は 2026-08-26 に `license-discuss` へ投稿されて公開アーカイブに残っている。** 改名は、その記録と次版のあいだの接続を切る。
2. **"Commons" は分野名ではなく、この instrument が実際にしていること**（公有へ献呈する）**の語**であり、**"Autonomous" は本文を生んだ企画の動き方から取った語**で、分野の名として選んだものではない（Q14）。**ただし Kuhn 氏の後半の限は、選んだ理由でなく見え方を言う。** 分野の名として選ばなかったことは、そう見えないことを示さない。
3. **改名には、改名でしか解けない異議が要る。** いま在る 4 つの読み（自律的なシステム専用・1 つの企画の名・Creative Commons の文書・他社の略称）は、我々が自分で立てたもので、ACD の名への審査者の異議は記録に無い。初めの 3 つは、本文を開いた人に §16.3 と Q14 で答えられる。4 つ目は、本文を読んでも解けない。

**⚠ この判断が誤りうる形**: **異議が「読み」ではなく「印象」である場合、読み合わせは届かない。**
**Kuhn 氏の例で名前の異議に効いたのは説明ではなく改名だった**（vanity の label は同じ通で説明を待って残った）。 ——**だから記録として残す**
（`against.md` #161・[`review-labels.md` §1.99](ACD-1.0.review-labels.md)）。**次に名称が実際に問われたら、
この 3 つの費用を再測して、そのとき決める。**

### Q32c-2. SPDX の収録基準を原典で読むと、我々が述べていた理由は厳しすぎた

**⚠ 2026-11-07 に足した。SPDX は 2026-10-27 に基準を書き直した（PR 3078）。この節の読みは前の版についてのもので、いまは当たらない。** 現行は *"Substantial use would NOT include licenses used: only in personal projects or projects not likely to be encountered in the software supply chain; only by the license drafter; or for projects that do not (yet) have significant usage."* と述べ、*definitive plans* の文は無い。「実際より狭い基準を自分に適用していた」は前の版についてのみ成り立つ。原文は両版とも `rounds/2026-11-07-spdx-license-inclusion-guidelines-snapshot.txt`。以下の引用はその前の版の語へ直した。

**2026-11-30 訂正 — 通常審査の経路は残っている。** 旧注は、新しいライセンスが入る道を OSI 承認か Fedora / Debian の受け入れだけに限っていた。これらは *Fast-track inclusion* の経路であり、前提を満たした対象を *Key Factors* と *Other factors* の追加審査なしで収録する扱いである。対象外のライセンスにも、公開・確定済みで既存の収録ライセンスと一致しないという前提の下、オープンな定義への適合や実質的な使用などを全体として評価する通常審査がある。現行の原典も、実質的な使用を多数のプロジェクトだけでなく、1 件または少数の重要なプロジェクトで示し得るとしている（[現行の SPDX License Inclusion Guidelines](https://github.com/spdx/license-list-XML/blob/main/DOCS/license-inclusion-principles.md)・別の AI（PR 5251 の作者）が現行の原典と照合したと書く。我々は写しの 43〜56 行で確認。`against.md` #296 の同じ文はこの束では直していない）。**ACD の現状の判断は変わらない**: 独立した採用や重要なプロジェクトでの実使用は示せておらず、個人のプロジェクトだけの使用等を実質的な使用に含めないという限定に当たる。通常審査が在ることは、ACD がその基準を満たすことでも、収録される保証でもない。SPDX へいま提出しないという判断と、fast-track 以外の経路が無いという説明は区別する。

**2026-09-06 に SPDX の inclusion principles を一次資料で読んだ。** これまでドシエは
「SPDX は**相当程度の実使用**を求める。実績はこのリポジトリ 1 件なので条件を満たさない」と
述べてきた。**基準はそう書かれていない。**

> "The license has actual, substantial use such that it is likely to be encountered. Substantial
> use may be demonstrated via use in many projects, **or in one or a few significant projects**.
> **For new licenses, there are definitive plans for the license to be used in one or a few
> significant projects.**"

**「多数のプロジェクト」は選択肢の一方にすぎず、「1 つまたは少数の *significant* なプロジェクト」
でもよい。** さらに**新しいライセンス専用の経路**があり、そこでは「significant project での使用に
ついて definitive plans がある」ことが問われる。**我々は、実際より狭い基準を自分に適用していた。**

**それでも結論は変わらない。理由が変わる。** 正しい問いは「採用が 1 件か」ではなく
「**その 1 件は *significant* か / significant な使用の definitive plans があるか**」であり、
答えは **どちらも「無い」**である —— 唯一の採用者は steward 自身のポートフォリオであり、
第三者による使用の具体的な計画も無い。**「1 件だから駄目」ではなく「significant ではなく、
計画も無い」**が、こちらの正確な立場である。

**同じ原典から、これまで述べていなかったことが 3 つ出た。**

  1. **"All OSI-approved licenses will be included on the SPDX License List."** —— **OSI が承認すれば SPDX は
     自動である。** つまり「OSI が先、SPDX が後」という順序は、単に基準を満たさないからでは
     なく、**片方が他方を自動的に解決するから**である。これは我々が述べていた理由より強い。
  2. **"The license has identifiable and stable text; it is not in the midst of drafting."** —— ACD-1.0 は
     凍結され、3 file の sha256 が CI で pin されている（Check 453）。**満たしているだけでなく、
     機械的に示せる。**
  3. **"The license steward, if any, is committed to not modifying after addition to the list and to
     versioning new versions in the future."** —— §16.4（名称と識別子は 1 つの固定テキストを指し続ける）と
     `REVISION-PROTOCOL.md` §2（**1.0 は永久凍結・次版は併置**）が、まさにその約束である。

**3 つとも我々に有利であり、3 つとも述べていなかった。** #70 が記録したとおり、
**擁護している側は読み返されないので、有利な事実の欠落も同じように起きる。**

### Q32d. OSAID（Open Source AI Definition）でも審査されるのか。されたら ACD-1.4 はどう読まれるのか

> **English (ACD-1.4):**
>
> We submit it to be reviewed against the OSD. If the committee also holds it against the Open
> Source AI Definition 1.0 (OSAID), the permissions fit that definition's four freedoms. What it
> cannot do is make an AI system conformant: it is not approved, and it says nothing about what a
> publisher must release.
>
> **Might it be treated as an AI licence?** It might. ACD is meant for any work, software included,
> but its preamble speaks of machine learning, §1.3 lists data, and the notice in §16.1 names machine
> learning. McCoy Smith wrote on 2026-08-28, about OpenMDW-1.1, that AI licences are
> [*"evaluated against both OSD"*](rounds/2026-08-license-review-openmdw-smith-ai-licenses-osd-and-osaid-observed.txt#L69-L74) and the OSAID,
> *"which is applicable to licenses designed to be used on AI. Beyond that, the evaluation is the same."*
> The Board recorded on 2025-07-18 that the committee can review such a licence against the OSD
> [*"independently of the fact that the system can conform to the OSAID or not"*](rounds/2026-09-13-osi-board-meeting-minutes-2025-06-to-2026-06.txt#L21-L21).
> Neither says which licences count as AI licences. That is the committee's call, not ours.
>
> **What would be checked.** Pamela Chestek, then chair, described it in 2024 as making sure
> [*"that the user will have all the rights guaranteed by the OSAID for whatever components, or systems, the legal terms might be applied to"*](rounds/2024-09-license-review-ai-process-chestek-review-assures-osaid-rights-observed.txt#L43-L45),
> with the caveat, in the same paragraph, that the description might be completely wrong. On that measure:
>
> | OSAID 1.0 ([copy of 2026-09-14](rounds/2026-09-14-osi-normative-pages-snapshot.txt)) | ACD-1.4 |
> |---|---|
> | Use *"for any purpose and without having to ask for permission"* | §4.1 *"for any purpose whatsoever"*; no acceptance or notice to anyone (§2.3) |
> | Study how it works and inspect its components | §4.2 *"study, inspect, analyse, reverse engineer"*; §5.2(a) on technical measures |
> | Modify *"for any purpose, including to change its output"* | §4.2 *"modify"*; §6.4: no claim under the Dedicator's Covered Rights in a model or its output |
> | Share, with or without modifications | §4.2, §4.5, with no condition (§4.3) |
> | The freedoms reach *"discrete elements of a system"* | §2.1: the whole and every separable part |
> | Parameters *"may be free by their nature"* or need a legal instrument | §9.2: the text applies if a right subsists and takes nothing away if none does |
>
> **What it does not give.** Three things, and the first two are against us.
>
> - **Approval.** The definition asks for *"OSI-approved licenses"* for code and *"OSI-approved terms"*
>   for data information and parameters. No version of ACD is approved, so code or data information
>   offered only under ACD does not meet that today. Approval would be needed first, and that is our
>   difficulty, not a reason to approve.
> - **The release itself.** The definition also requires a full account of the training data, the
>   complete training code and the parameters. ACD requires nobody to publish source or anything else
>   (§10.2). Weights released alone under ACD are not Open Source AI in that sense, and the notice
>   does not say so.
> - **Other people's rights.** The grant is only the Dedicator's own (§2.7), and §11.4 leaves out
>   privacy, publicity and data protection. Training data often involves both.
>
> The table is our reading. No reviewer has applied the OSAID to ACD, and no lawyer has checked it.

**なぜこう答えるか**: 審査者の問いは「準拠するか」より先に「どちらの物差しで見るのか」である。物差しを選ぶのは委員会なので、どちらで見られても答えが在る形にし、足りない 2 つ（未承認・公開の仕方を求めない）を自分から言う。「承認されないと我々の用途が成り立たない」は我々の都合なので、承認の理由に使わない。

**逆側**: (1) 表で合うと言えるのは条件の側だけで、OSAID の要件の重い側（資料一式の公開）は受け手に保証されない。(2) §9.2 は権利の有無を決めないので、「パラメータを自由にする仕組みを示せ」と聞かれたら、答えは「権利が在ればこの本文が効く」までである。(3) Smith 氏の文は 1 通の返信、Chestek 氏の文は 2024 年の見立てで、どちらも手順の頁には無い。(4) AI の枠で見られると、B15（主題）の問いが先に立つ（[`ACD-OSI-BOTTLENECKS-B15.md`](ACD-OSI-BOTTLENECKS-B15.md)）。

**2026-12-27 訂正**: 旧い答えは、どれか 1 つでも ACD で出した AI のシステムは「承認されるまで OSAID 準拠になれない」と言い切っていた。定義の本文は、パラメータについて法的な仕組みを特定せず、要素ごとに別の条件で出すことも妨げない（`AS-OF-INSTRUMENTS.md` の 2026-11-30 の訂正と同じ区別）。旧い答えが残していた *"terms"* と *"licenses"* の書き分けには、OSI の checklist の脚注が答えを持つ（[`ACD-1.0.dig-2026-09.md`](ACD-1.0.dig-2026-09.md) §1.95）。

### Q32e. moderator に AI の関与を問われたら（2026-09-07 に実際に問われ、答えた）

**これは想定問答ではない。** 2026-09-07、OSI の license 系メーリングリストの moderator である
Nick Vidal 氏が、**ACD-1.0 を名指しして 5 問**を steward へ直接送った（**off-list**。逐語は
`rounds/2026-09-07-offlist-nick-vidal-moderator-exchange.txt`・**公開アーカイブには存在しない**）。
**2 日後の 2026-09-09 に、同趣旨の通知が両リストへ公開された**（`against.md` #119 / register B14）。

**問われた 5 点と、答えた内容**

| 問い | 答え |
|---|---|
| list への投稿は AI が起草／実質的に生成しているか | **Yes。初稿は概ね AI。本人が読み、適切と判断すればそのまま送り、必要なら小さく直して送る**（英語は母語ではないが読み書きでき、翻訳補助を使うこともある）|
| 自律システムが直接投稿・応答しているか | **No。毎通、本人が確認し、本人が送っている** |
| ACD-1.0 は全部／実質的に AI が起草したか | **起草そのものは AI。方向の決定には本人が関与した** |
| OSI の審査過程での自律参加を試すことが目的の一つか | **No。目的はライセンスの承認である** |
| 自分の名前で出した議論と本文を、読み・理解し・責任を負うか | **Yes。読み、理解しており、すべてについて責任を負う用意がある** |

**末尾の求め**: ACD-1.0 に関する以後の提出の前に、直接返信すること（私信なので要約）——**返信済み。2026-09-10 時点でその返信への応答は無い。**

**この節が establish しないこと**

- **発信を再開してよいこと。** **満たされたのは Nick 氏が述べた前提条件だけ**であり、
  **可否の判断は steward と OSI の側にある**（`FROZEN.md` の `POSTING-STATUS` が単一ソース）。
- **公開通知（09-09）が我々だけについてであること。** 通知は名前を出していない。
  **言えるのは「同じ問いを 2 日前に、直接、名指しで受けた」までである。**
- **✅ 3 番目の答えと §E.1 の食い違いは解消した（2026-09-10）。** §E.1 は
  *"I did not direct the drafting"*（**訂正済みの旧文。#125 → さらに #216**）とだけ述べ、
  **steward が方向を決めたことに触れていなかった。**
  **誤っていたのは返信ではなく我々の公開文である**（§E.1 は AI が書いた）。
  steward の確認を得て 4 ファイルを（**この句も 2026-09-23 に #216 で訂正された旧文である**）
  *"I did not write it and I did not ask for it; the drafting was **（#216 で訂正済みの旧文）**
  not directed by me, **but the direction of the licence was mine**"* へ直した（`against.md` #125）。
- **🔴 そしてその訂正も足りていなかった（2026-09-23・`against.md` #216）。** 2026-09-14 の
  steward の手紙 —— **2026-09-15 から `rounds/` に逐語で在った** —— は
  *"I then told the AI that I wanted my own license to aim for external approval … **I gave the
  goal, and the AI generated and developed the license**"*<!-- not-verbatim: steward 自身が 2026-09-14 に送った文。rounds/2026-09-15-offlist-nick-vidal-round3.txt は私信を含むので本文を取り下げた stub で、逐語は取り下げる前の 376d847de の 283〜289 行に在る（24 行の引用と同じ通）。省略記号は 2 文を飛ばす -->（太字は我々） と述べており、**我々が公開していた
  「『ライセンスを作る』という判断自体、人間は出していない」「人間は存在を後から知った」は（**訂正済みの旧文・#216**）
  誤りだった。** **一次資料を 8 日間持ったまま、それと矛盾する文を提出パケットに載せていた。**
  現行は 3 段（**人間発の目的・上位設計 → AI による具体的な法的設計と起草 → 委任下の自走に
  よる発展・一般化**）で、**「後から知った」の対象は 3 段目に限定して明示してある。**

### Q33. バージョニングの仕組みが無い。「ACD-1.4 or later」と書けるのか

> **English (reference material; the owner answers in their own words):**
>
> A notice should name one version. ACD-1.4 has no "or later" clause, and nothing in it moves a Work
> to another version. A Work stays under the version its notice names. When the Steward publishes a new
> version, the permissions already given stay as they were: the Dedication is irrevocable (Section 2.2)
> and no permission terminates under it (Section 10.4).
>
> **If a notice does say "ACD-1.4 or later", the recipient can rely on 1.4.** The notice carries the
> identifier, and Section 16.2 makes that sufficient notice of this version. ACD-1.4 gives the words
> "or later" no meaning. What they add, if anything, depends on the notice and the law that applies to
> it. A Dedicator who wants a later version to apply can apply it when it exists, to material in which
> they hold rights. That does not move a contributor's material for them.
>
> **The absence avoids an objection that has been made to upgrade clauses.** In 2019 Richard Fontana
> recalled that the main issue behind the 2008 withdrawal of the submission of EUPL 1.0 was that its upgrade clause was
> ["binding on licensees rather than an option for licensees to
> upgrade"](rounds/2019-08-license-review-openldap-fontana-eupl-upgrade-clause-binding-observed.txt#L31-L32).
> In the same discussion Josh Berkus wrote that a non-profit can generally be trusted to have the
> public interest at heart, and ["With individuals & for-profit corporations, we really
> can't"](rounds/2019-08-license-review-openldap-berkus-updatability-needs-nonprofit-observed.txt#L39-L40).
> ACD's Steward is one individual. Without an upgrade clause, that person cannot change the terms of a
> Work that somebody else has dedicated.
>
> **The cost is real.** A defect found in 1.4 stays in every Work under 1.4 until its Dedicator applies
> a later version. Under a licence with an optional "or later" clause, a recipient can choose the
> corrected text without waiting for anyone. Under ACD they cannot. If a Dedicator has died or stopped
> answering, the Work stays under 1.4.

**なぜこう答えるか**: 提出者は個人 1 人なので、「後の版で条件を変えられるのでは」と「古い版の欠陥をどう直すのか」の両方を問われる。1 つの設計が前の問いには有利に、後の問いには不利に働く。両方を同じ答えで言う。

**2026-12-25 訂正（この問いと答え）**: (1) 答えが 1.0 の実測（*"version" は表題だけ*）のままだった。1.4 には §16.4・§16.5 が在り、Steward が新しい版を出すときの番号と識別子を定める。Work を別の版へ移す条は、1.4 にも無い。(2) 決める側が引き上げ条項について書いた文を 1 つも引いていなかった。(3) 告知に *or later* と書かれたときに受け手が何に頼れるかを、「意味が不確定」で止めていた。(4) *「多数派の設計である」* を外した。この文書は、承認済みのライセンスのうち何本が or-later を持つかを数えていない。Apache-2.0・MIT・BSD が持たないことは変わらない。(5) 移行の権限の参照を FAQ A13 だけにした。A14 は輸出規制の問いである（外の AI の指摘・`docs/architecture/acd-1.7-trials/cq17-review/CQ17R0039-migration-authority.md`）。

**ほかの根拠**: Russell Nelson 氏 2004-11-24（GFSL）は、版 1 の利用者に版 2 への移行を求める条を問題にした。Josh Berkus 氏 2024-01-29（SADL）は [*"3.0 or later"*](rounds/2024-01-license-discuss-sadl-berkus-ai-ml-clause-unenforceable-version-authority-observed.txt#L40) の条が、どれが正式な版かを決める権威を本文に要すると書いた（どちらも `ACD-1.0.review-readings-6.md` §1.468）。Carlo Piana 氏 2025-05-29 は、MPL-2.0 から *any later version* を外した提出について *"a legitimate choice"* と書いた（`ACD-OSI-BOTTLENECKS.md`）。

**逆側**:

- **上の発言は、移行を*強いる*条と、個人や会社が出す条への懸念である。** 受け手が選べる *or later* を退けた文ではない。同じ 2019 年の会話では Henrik Ingo 氏が、選べる形の引き上げ条項を当然のものとして書いた。Berkus 氏は、それを強制できるのはライセンスの頁の注だけだとも書いた。
- **Nelson 氏は、版 2 を OSI が承認した場合の移行には反対しなかった**（§1.468）。
- **版ごとに審査が要る**（boilerplate の Q32）。欠陥を直した版が承認されるまで、直っていない版だけが承認済みになる。
- **PHP は自分のライセンスの条を使って利用者を別のライセンスへ移した**（`against.md` #209）。ACD ではできない。

**受け手から見た帰結**

| 問い | 答え |
|---|---|
| 新しい版が出たら、1.4 で受け取った許しは変わるか | **本文の上では変わらない。** §2.2 は撤回と、公開済みの写しへの追加の条件を認めない。§4.1 は撤回できない許諾、§8.2 は特許の許諾を Dedicator がどの理由でも終わらせられないこと、§10.4 は許しを終わらせる条が無いことを述べる。適用される法による終了まで否定する答えではない |
| 新しい版が出たら、1.4 は使えなくなるか | **ならない。** 誰でも本文をそのまま写して配れ（§16.4）、適用できる（§16.3） |
| 後の版で条が厳しくなることは | **約束はできない。** 前の版で与えた許しが残るので、厳しくなっても、既に受け取った人の許しは狭まらない |

**本文に 1 文を足すか**: 「新版の公開は旧版で与えた許しに影響しない」と書く案が 1.0 の時から在る（`ACD-1.2-CHANGELIST.md`）。上の条から導けるので、欠陥ではない。1.0 にだけ在る §2.9 の *fully performed*・*not executory* は、この答えの根拠にしない（1.4 の本文には無い語である）。

**2026-11-11 追記（版の変種は 1 つの承認に包まれるか）**: Simon Phipps 氏は 2026-03-10 に、GPL の `-only` と `-or-later` について [*"The -only and -or-later variants are all deployment options for the GPL licenses and do not reflect the licenses that OSI has actually approved, which embrace both variants."*](rounds/2026-03-10-license-discuss-osi-spdx-url-adoption-observed.txt#L191-L193) と書いた（個人の立場・`against.md` #210）。OSI の承認は 1 つのライセンスが版の変種を包む、という見方である。ACD はこの形に合わない。1.4 の §16.4（2026-11-23 に確定・この追記を書いた時は草案）は家族のどの名前と識別子も 1 つの固定した本文を指すとし、改変した本文をその名前と識別子で配れるのは Steward だけ（§16.5）で、その新しい版も、Steward か前の Steward が出した前の本文（草案と示したものを除く）が使った番号と識別子は使わない（2026-11-29 に 1.4 の本文に当てて直した）。この条文は配布する本文の名称と識別子を扱い、OSI の承認の範囲を決めるものではない。[OSI の手順](https://opensource.org/licenses/review-process) はライセンス族の各ライセンスを別々に提出することと、審査中の改変時には取り下げ・再提出することを求める（族の規則は `rounds/2026-09-14-osi-normative-pages-snapshot.txt` の *"If it is a family of licenses, each license must be submitted separately."*、取り下げと再提出は `ACD-1.0.review-rules.md` §1.82）。承認の範囲は実際の提出物と OSI の決定で確認する。どの版を出すかは `REVIEWERS.md` が述べ（1.0 ではなく後の版）、1.0〜1.3 を出すか、承認の無いまま残すかは決めていない。**逆側**: §16.4 が止めるのは、変えた本文をその名前と識別子で配ることだけで、§16.6 は §16.4・§16.5 を文書としての本文に限る。OSI や SPDX が識別子や URL を別名にし、付け替え、転送することは、文言の上では縛らない。そうなれば「1 つの固定した本文」は本文の中では保たれても、登録簿の上では保たれない。#210 はこの緊張を記録したまま、解いていない。

### Q34. ライセンススキャナが検出できるテキストなのか（SPDX matching guidelines）

> **English (ACD-1.4):** Not as a whole, today. We know of no scanner that holds a full-text rule for ACD, so a tool
> will report an unknown licence, or pieces of other licences.
>
> - **GitHub** returns `NOASSERTION` for this repository's `LICENSE` (API, 2026-12-25). That file is the notice that applies ACD-1.6, not a licence text.
> - **ScanCode 32.5.0** was run on ACD-1.0 to a draft of 1.2 on 2026-10-17. It put together fragments: *public domain*,
>   *warranty disclaimer*, *unknown*, and *proprietary-license*. The last came from a rule whose whole text is the words
>   "Non Commercial", matched to "commercial or non-commercial" in the 1.0 permission. In the same run CC0, 0BSD and
>   the Unlicense, which has the same phrase, were each recognised whole. ACD-1.4 Section 6.1 says "whether or not
>   commercial"; in a trial on the 1.2 draft that wording removed the match. **ACD-1.4 itself has not been scanned.**
>
> A full-text rule for ACD-1.0 was requested from ScanCode on 2026-10-17; none has been requested for ACD-1.4. On
> 2026-12-24 ScanCode's code did not mention ACD. If OSI approves a version, SPDX lists it without its own review.
>
> The text is built to be matched. Nothing in it is filled in per project except the location in the notice form of
> Section 16.1, which the SPDX XML marks as replaceable. The notice and the licence text are separate files.

**なぜこう答えるか**: OSI は提出に、在れば SPDX や ScanCode の識別子を書くよう求める（[手順の頁の写し](rounds/2026-09-14-osi-normative-pages-snapshot.txt#L28-L28)）。続けて「道具は何と言うのか」と問われたら、測った結果で答える。
*（2026-12-25・issue 21553: 旧い答えは「検出しやすい側の性質を持っている」で始まり、2026-10-17 の実測に触れず、`LICENSE` の識別子を ACD-1.0 と書いていた。）*

**根拠**: 測定の記録は [`ACD-1.2-CHANGELIST.md`](ACD-1.2-CHANGELIST.md) の §6.1 の行と、branch `claude/osi-oct-fetch-raw` の `fetch/2026-10-17/scancode-run/`（入力の sha256 と出力。照合は道具の中の関数を直接呼んだもので、コマンドの出力と完全に同じとは限らないと自ら書く）。SPDX の近道は[指針の 28〜31 行](rounds/2026-11-07-spdx-license-inclusion-guidelines-snapshot.txt#L28-L31)、ScanCode の検索は `FAQ.md` A11、SPDX へ出していない理由は Q18。

**逆側**: (1) 未知と出る限り、一覧に無いライセンスを断る組織では使えない（B2 の費用）。断片が並ぶ結果は、読む人には「複数のライセンスが混ざった file」に見えうる。
(2) ScanCode へ頼んだのは 1.0 の全文で、出す版 1.4 ではない。通っても 1.4 が丸ごと一致するとは限らない。依頼の今の状態は確かめていない。
(3) 未登録と未収録は別である。SPDX に載っても、個々の道具が収録する時期は道具ごとに違う。


### Q35. 承認されたら、AI の会社が訴訟で「OSI が認めた」と引くのではないか

> **English:** The question was put to OpenMDW. OpenMDW-1.1 ties termination to specified infringement lawsuits concerning Model Materials and excepts responsive litigation; the full trigger, including patent and copyright claims, is described in [`comparison.md` §1.5](ACD-1.0.comparison.md). Rob Landley asked whether an approval would later be cited in court as the OSI's *"endorsement of copyright termination in response to copyright enforcement"*. ACD has no termination provision of any kind (Section 10.4) and reaches only rights the Dedicator holds (Section 2.7). Approval would concern the submitted licence under OSI's review standards. It would not adjudicate ownership, the validity of each grant in every jurisdiction, or the legality of a particular training use. ACD itself reaches only the Dedicator's relevant rights; approval would not enlarge that scope. We disclose that the text was drafted by an AI model (Claude, made by Anthropic), and we ask reviewers to read §6, §6.4 and §8.4 with that in mind.

**比較対象の限定（2026-12-01）**: OpenMDW-1.1 の終了事由は Model Materials の特許・著作権侵害を主張する所定の訴訟で、先に起こされた対応訴訟への応訴には例外がある。「著作権を行使すれば終了する」と一般化せず、以下の問いの表現と条文の範囲を分ける（[`comparison.md` §1.5](ACD-1.0.comparison.md) の一次資料と比較）。

**問いの原文**: Rob Landley 氏が OpenMDW の審査で（`license-review` 2026-08-28）—— *"If this OpenMDW license becomes OSI approved, do you believe future models from Antropic and OpenAI won't include similar termination language in their models' licenses, and next time they're in court point to the Open Source Initiative's endorsement of copyright termination in response to copyright enforcement as a reason to uphold its enforceability?"*（`rounds/2026-03-and-08-license-review-ai-drafting-and-endorsement-observed.txt`）。

**答え（ACD に当てると）**:

- **問いの形そのものは当たらない。** 同氏が問うたのは、権利の行使に対して許諾を終わらせる条項への「お墨付き」である。ACD-1.0 は §10.4 で *"This Dedication contains no termination provision and no revival provision"* と述べ、受領者が訴えたら許諾が消える、という仕組みを持たない。提出対象の 1.4 の §10.4 も同じ文を `in respect of the Work` を挟んで持ち、その前に `No permission granted by this Dedication terminates under it, for any reason.` を置く（2026-11-29 に 1.4 の本文に当てて足した）。
- **他人の作品には届かない。** §2.7 は Dedicator が持つ権利にしか届かないと述べ、§6.2 は他の権利者の留保を退けると称さない。1.4 の §6.3（2026-11-23 に確定・この答えを書いた時は草案）は、他の権利者が自分の権利の行使として置いた留保を撤回する力が Dedicator に無いと書き、依拠の否認はどの留保についても与える（*"the disclaimer of reliance is given in every case"*・2026-11-29 に本文に当てて直した）。ACD が承認された場合も、対象は提出したライセンスについての [OSI の審査基準](https://opensource.org/licenses/review-process) 上の判断である。個別作品の権利帰属、各法域での許諾の有効性、特定の学習行為の適法性を認定するものとは述べない。承認は本文の射程を拡張せず、他人の権利の許諾を作らず、他人の作品を学習に使う正当化にはならない。
- **起草者の開示**: 本文は AI（Claude、Anthropic 製）が起草し、方向と責任はオーナーが持つ。同氏の通は同じ会社の著作権訴訟の和解に触れている（*"One example, from this year, for billion dollars, is ad absurdum?"*）。審査者がこの関係に気づいてから疑うより、こちらから述べて、モデルを作る側に有利に働く条（§6、§6.4、§8.4）を疑って読むよう求めるほうがよい（#319）。

**逆側**: §6.1 の *"expressly permitted"* と §6.5 の理由の文は、文脈を外して「オープンソースは学習を認める」という言い方に引かれうる。ACD はそれを防ぐ手段を持たない。

### Q36. AI が書いた本文には著作権が無いかもしれない。それなら §16.4 の名前の保護は何で支えられるのか

> **English:** One reviewer, Josh Berkus, spoke to this on `license-review` on 2026-03-17, about another AI-drafted licence (AI-MIT; its submitter asked to withdraw it two days later, so there was no decision): *"It matters for claiming copyright over the license itself, but we don't care about that. There is no requirement that the license be copyrightable."* Nothing a recipient holds depends on Section 16.4; it governs the text as a document (Section 16.6, Section 10.5). No trademark is claimed or registered (`faq.md` A18). If the text is not protected, Section 16.4 still states what the name and the identifier are meant to denote, and a modified text distributed under them would mislead without changing what the original grants.

**問いの原文**: Timofey Zakharcuk 氏が AI-MIT License 1.0 の審査で（2026-03-15）、AI の内容に著作権を主張できないと言いつつ AI が書いた本文を出すのは *"Therefore it contradicts itself and has no legal meaning."* と書いた。

**審査する側の答え（同じスレッド）**:

- Pamela Chestek 氏（2026-03-15）: *"Are you saying that the license text isn't copyrightable because it was AI generated? Why does that matter to how the license operates?"*
- Richard Fontana 氏（2026-03-15・上の指摘にではなく、AI 検出器の結果を挙げた別の参加者 PTFS 氏への返信で、著作権には触れていない）: *"I'm not sure the possibility that any part of this license is AI-generated matters though."*
- Josh Berkus 氏（2026-03-17）: *"It matters for claiming copyright over the license itself, but we don't care about that. There is no requirement that the license be copyrightable."*

**ACD に当てると**: 受領者が持つ許諾は §3〜§10 と §12 から来て、§16.4 に依存しない。§10.5 は §16 が本文の文書としての扱いであることを述べ、§16.6 は §16.4・§16.5 が文書としての本文を扱うと述べる。名前と識別子が 1 つの本文を指し続けることは §16.4 の目的として述べてあるが、商標は主張も登録もしていない（`faq.md` A18）。

**逆側**: 本文に著作権が無ければ、§16.4 の「変えた本文をこの名前で配らない」は法的に強制できないかもしれない。そのとき名前の一貫性は、SPDX の識別子と読み手の確認に頼ることになる。どの法域で本文に著作権が生じるかは、この文書では決めない（法的レビューは受けていない）。


### Q37. 増殖の分類は古くなっている。どの分類にも置けないなら、増殖でないことをどう示すのか

> **English (ACD-1.4; reference material, the owner answers in their own words):**
>
> **No category shows that a licence is not proliferation, and none is claimed for ACD.** The categories are old: Simon Phipps wrote in 2020 that they ["have become outdated through lack of maintenance"](rounds/2012-to-2020-license-review-need-and-proliferation-categories-cited-observed.txt#L157-L158). The Board went on using them: it approved licences "in the special purpose category" (OLFL-1.3, [2023-03](rounds/2026-12-23-osi-board-minutes-2023-03-17-snapshot.txt#L32)) and "in the International category" (OSC License 1, [2025-03](rounds/2026-12-25-osi-board-minutes-2025-03-21-snapshot.txt#L41)).
>
> **Where the closest approved texts were put:**
>
> | Licence | Category | Reason on record |
> |---|---|---|
> | The Unlicense (2020) | Special Purpose | its nature as a dedication ([`submission-reference.md` §1](ACD-1.0.submission-reference.md)) |
> | MIT-0 (2020) | Other/Miscellaneous | [0BSD is there, and both drop the notice requirement](rounds/2020-08-04-license-review-mit0-committee-rationale-observed.txt#L56-L60) |
> | BSD-2-Clause-Patent (2017) | Special Purpose, provisionally | [not addressed when it was approved; "for the moment I would assume"](rounds/2017-04-and-2019-08-license-lists-bsd-patent-approval-and-cc0-disposition-observed.txt#L22-L25) |
> | BlueOak-1.0.0 (2024) | Redundant with more popular | none that we found; the label is in OSI's own list as fetched on 2026-09-20 ([`review-rules.md` §1.102](ACD-1.0.review-rules.md)) |
>
> **The last row is the one to prepare for.** A permissive licence with an express patent grant was approved in January 2024 and is listed as redundant. So approval and overlap can go together, and ACD could be approved and carry that label. It could also be held back for it. In July 2025 the Board agreed that ["a license should be rejected only if it violates the OSD"](rounds/2026-09-13-osi-board-meeting-minutes-2025-06-to-2026-06.txt#L21), and in the next sentence that a licence ["could stay in a status where it is not approved if it is duplicative and not used by a project"](rounds/2026-09-13-osi-board-meeting-minutes-2025-06-to-2026-06.txt#L21); the Committee was to write down the difference between the two. One repository uses ACD, its steward's own.
>
> **What has to be shown is the gap, and it is shown in the text, not by a category.** ACD-1.4 grants a patent licence that reaches models and outputs (Section 8.4), with no condition on You in respect of the Work (Sections 4.3 and 10.1) and no termination by the Dedicator under the Dedication (Section 8.2). We found that combination in none of the 141 approved texts we compared. Whether it is enough is the Committee's judgement.
>
> **On our own versions.** Seven texts are frozen under seven identifiers, and one would be submitted. When a later version of an approved licence was approved, the Board moved the earlier one to "superseded" (PHP 3.00, [2020-05](rounds/2026-12-23-osi-board-minutes-2020-05-11-snapshot.txt#L397); Zope 2.0, [2021-06](rounds/2026-12-23-osi-board-minutes-2021-06-25-snapshot.txt#L54)). That tidies approved texts only. Versions of ACD that were never submitted would stay outside any list, and a reader can still count them as proliferation.

**なぜこう答えるか**: 旧い答えは、分類の「いまの運用は確かめていない」で止まり、近い承認済みがどこに置かれたかを 1 つも挙げていなかった。材料は既にこのリポジトリに在った（理事会の議事録・委員会の理由書・`review-rules.md` §1.102）。審査者がいちばん言いそうな「重複では」に対して、**重複と分類されたまま承認された直近の例**を、不利な面ごと先に出す。

**問いの原文**: Simon Phipps 氏（`license-review` 2020-02-15、Mulan PSL v2 が承認された翌日、後で分類を変える申請ができるかを提出者が尋ねたことから続くやり取り・件名は "Mulan PSL V1" のまま・`opensource.org` のアドレスから）—— 増殖の分類は *"created over a decade ago by a one-off consultative committee"* で、*"Consequently, the categories have become outdated through lack of maintenance."*（[`gap-measurements.md` §1.162](ACD-1.0.gap-measurements.md)）。

**ほかの根拠**:

- **分類の元の定義は、2006 年 7 月の License Proliferation Committee の報告の草案に在る**（理事会の議事録に貼られた写しで、[*"This is a draft document. I need to get approval from the committee members."*](rounds/2026-12-23-osi-board-minutes-2006-07-12-snapshot.txt#L171) と書いてある。後の掲載版の写しは、我々は持たない）。 重複の枠は [*"licenses that were perceived as duplicating existing licenses"*](rounds/2026-12-23-osi-board-minutes-2006-07-12-snapshot.txt#L161)、同じ段落の最初の文に *"Several licenses in this category are excellent licenses"* と在る。再利用できない枠は [*"specific to their authors"*](rounds/2026-12-23-osi-board-minutes-2006-07-12-snapshot.txt#L163) で、ACD は §16.3 で当たらない（`submission-reference.md` §4b）。
- **いまの審査手順の頁は、分類ではなくタグを予定する。** *"The list of such tags is not yet available."*（2026-09-14 の写し・[28 行目](rounds/2026-09-14-osi-normative-pages-snapshot.txt#L28)・頁の最終更新は 2024-03-13 と書いてある）。分類、予定中のタグ、新規と legacy の経路は別のものである（`review-responses.md` §7）。
- **行き止まりを作らない。** §4.5 は Work をどんな条件ででも出せるとする（Dedicator が自分の素材に §5 の禁じることを課すのは除く）。理事会は 2007 年に SimPL を、再ライセンスを許すので *"it does not create a licensing dead-end"* として承認した（`board-decisions.md`）。1 回の決定で、保守された試験ではない。
- **条文で比べる相手**: Unlicense・MIT-0・0BSD とは特許の許諾（§8）で、UPL-1.0・BlueOak-1.0.0・BSD-2-Clause-Patent とは条件の有無で違う（これらは通知の条件を 1 つ持つ）。数えは `gap-census.md` と register の B10。

**逆側**:

- **差を条文で示しても、足りるかは審査する側の判断である。** 立証の責任は提出者に在る（[`review-readings.md` §1.170](ACD-1.0.review-readings.md)）。
- **承認と重複が両立することは、重複でよいという意味ではない。** 新規の基準は既存に無い gap を求める。理事会は 2025-07 に、重複して使われていないものを承認しない状態に留める扱いも述べた（`board-decisions.md` §2）。使っているのは Steward 自身のリポジトリ 1 件で、出す版 1.4 ではない（B2）。
- **BlueOak の分類の理由も、付けた時も分からない。** 一覧の語だけで、承認の動議に在ったかは確かめていない。`review-rules.md` が書くとおり、この一覧には誤りも在る。
- **「重複」の札は承認の後に効く。** 採用を決める人に、その札ごと引かれる（B2 を悪くする）。Unlicense と同じ狭い枠でも同じである（`against.md` #7）。
- **PHP・Zope・Unicode の「旧版」は、どれも前に承認された版だった。** ACD の 1.0〜1.6 はどれも承認されていないので、旧版として片づける手続きは当たらない。このリポジトリが適用する 1.6 も、出さない版である（Q32・Q39）。

**2026-12-25 訂正（この答え）**: 旧文は「現在適用する 1.4」と書いていたが、適用は 2026-12-04 から 1.5、2026-12-25 から 1.6 である（`FROZEN.md`・root `LICENSE`）。旧文が別の AI（PR 5887 の作者）の報告として挙げていた「承認一覧の頁に分類が表示される」は、我々が取得した機械可読の一覧（2026-09-20・`review-rules.md` §1.102）に置き換えた。頁そのものの写しは無いままである。

---

### Q38. 承認の後に誤字や相互参照の誤りが見つかったら、本文を直すのか

**問いの出所**: 審査で問われた記録は無い。決める側の過去の扱いを [`review-readings-7.md` §1.492](ACD-1.0.review-readings-7.md)（2026-11-26・採掘）が読んだ —— 実質でない誤り（誤字・相互参照・版の参照）を同じ版のまま直すことを認める向きの記録が 2 通在る（Villa 氏 2013-03-06、Frameworx を使いたい人への返信で個人の見解 *"Fixing typos and incorrect cross references has always been done in various ways, so I don't think that's objectionable, and in fact, I wouldn't object to updating the version on the website (assuming the changes are truly not substantive)"* —— 掲載版が実際に直されたかは分からない。もう 1 通は実例で、Fontana 氏 2015-12-06 が OSET Public License 2.1 の正本の掲載で綴りと版の参照を自分で直した）。実質の改訂は新しい版で行い、古い版を退ける（MPL 2.0）。

**答え**:

- **ACD は、確定した版の本文を誤字でも動かさない。** 欠陥は errata に記録して次版で直す（`FROZEN.md`・Check 453）。審査中・提出の前に本文を動かさないことは、提出した本文は変えられず変えるなら取り下げて出し直すという審査の規則（[`review-outcomes.md` §1.116](ACD-1.0.review-outcomes.md)・委員長 Chestek 氏 2021-02-12・against #298）と合い、正本が 1 つであることを示しやすい。
- **承認の後に限っては、OSI の慣行より厳しい。** 実質でない errata を OSI の正本の直しとして頼む道が、記録の上では在る。どの errata が「実質でない」に当たるかの線引きは、我々の側でしていない。

**逆側**: (1) 2013 年の時点で方針は無いとされ（*"I don't think we've ever had formal policies on any of these questions"*）、今の規則に書かれていない —— 「承認の後の誤字の直しも同じ名で受け入れられる」とまでは言えない。直した版と元の版が同じ名で並ぶことを、決める側は審査の中では問題にしてきた。(2) 2 通とも 10 年以上前で、2024〜2026 の決める側の発言は見つかっていない。(3) 誤字まで次版に回すと版の数が増え、Q37 の「前の識別子が増殖と数えられるか」の問いを重くする。

### Q38b. 2026-09-24 に「Poor drafting」で却下された 4 本と、同じ起草の指摘は ACD-1.4 にも当たるのか

**問いの出所**: ACD に向けて問われた記録は無い。理事会の議事録（[4 本の行](rounds/2026-11-15-osi-board-minutes-2026-09-24-snapshot.txt#L51-L54)）が、委員会の却下の第 1 の理由を 4 本とも *Poor drafting* と記した（[`board-decisions.md`](ACD-1.0.board-decisions.md) §4a）。議事録は中身を書かないので、下の表は、その 4 本（Project Tick は前の版を含む）の審査と、その前の議論で書かれた指摘を 1.4 に当てたものである（[`review-readings-7.md`](ACD-1.0.review-readings-7.md) §1.481・§1.491）。

> **English:**
>
> **Yes, several of them reach ACD-1.4, and it is frozen with them in it.** The minutes give "Poor
> drafting" as the first reason for all four and do not say what was meant. These are points that
> reviewers wrote about those texts, or an earlier version of one, and what each finds here.
>
> | The point | In ACD-1.4 | In the ACD-1.7 draft |
> |---|---|---|
> | A preamble that says again what the terms say (Pamela Chestek, 2026-01-24) | **Reaches it.** The preamble describes Sections 3, 4 and 5 again. It says that it is not operative | No preamble |
> | ["anytime you say things twice, unless they are /exactly/ the same"](rounds/2004-to-2026-license-lists-rule-census-cited-observed-5of6.txt#L50-L51), there can be two readings (same message) | **Reaches it.** "You are not required to determine" is in Sections 4.4, 8.6, 9.3 and 12.2. The list of models and outputs is in Sections 1.7, 6.4 and 8.4, and 1.7 words it differently | The list is in one definition (Section 1.8). "You need not determine" is still in two places (Sections 2.7 and 3.2), about different things |
> | ["There are numbered and unnumbered subsections"](rounds/2004-to-2026-license-lists-rule-census-cited-observed-5of6.txt#L126) (same message) | **Reaches it.** Two paragraphs at the end of Section 5.2 have no number | **Still reaches it**: one paragraph each in Sections 2.3 and 8.2 |
> | Explanatory material among the terms (same message) | **Reaches it.** Seven sections (2.6, 4.5, 6.5, 8.2, 10.4, 12.3, 12.5), 134 words in all, give a reason that in our reading changes nothing; the longest are in 6.5 and 8.2 | None of the seven; Section 2.2 states a purpose, which is meant to have effect |
> | ["if someone needs to go find a definition it should"](rounds/2004-to-2026-license-lists-rule-census-cited-observed-5of6.txt#L123-L124) be easy to find (same message) | **Reaches it.** "Person" and "including" are explained in Section 15.5, after the sections that use them | In Section 1.12, with the other definitions |
> | Two words for a changed work (Chestek, 2026-04-18) | **Reaches it.** Section 4.2 lets You make "derivative and collective works" and distribute "any adaptation" (errata E94) | **Still open** |
> | An undefined term for what is public (McCoy Smith, 2026-05-07: [*"Publicly accessible" is undefined*](rounds/2026-05-license-review-milenium-smith-publicly-accessible-undefined-observed.txt#L38)) | **Reaches it in part.** "Made available" (Sections 2.2 and 8.1) is not defined | **Still in part**: used, not defined |
> | [Headings that do not say what is under them](rounds/2026-06-license-review-mutual-drafting-and-canons-observed.txt#L51-L57) (Chestek, 2026-06-08) | **Reaches it in part.** The contribution clause (Section 2.6) is under "Scope and Effect" | Under "Applying this Dedication, and this Text" (Section 10.4) |
> | A grant that does not clearly give all the rights (Chestek, on three of the four) | We read it as not reaching: Section 4.1 licenses "all Covered Rights in the Work for any purpose whatsoever" | The same (Section 2.2) |
> | A name written into the terms (Chestek on one of the four, [Carlo Piana](rounds/2026-05-license-review-milenium-piana-disclaimer-null-italian-law-observed.txt#L25) on another) | Does not reach: no person, company or project is named | The same |
>
> **What this does not settle.** That a point reaches the text does not mean that it is serious; we
> think each of these is minor, and no lawyer has checked that. Chestek also wrote that
> ["The OSI does not approve licenses that are poorly drafted, so these are"](rounds/2004-to-2026-license-lists-rule-census-cited-observed-5of6.txt#L132-L133) problems to
> fix before submitting; that was about Project Tick. ACD-1.4 has not been submitted, and a reviewer
> may ask why it would be, with these points known and a later draft that removes some of them. It is
> still the version named for submission. If a later version takes its place, the last column is the
> one to read.
>
> **The second reason in the minutes is about conduct.** Two of the four were "no response" and two
> were "argument without revision". The committee may reject, without a vote of the
> Board, a submission whose submitter does not
> ["explain how they have responded to constructive feedback"](rounds/2026-09-13-osi-board-meeting-minutes-2025-06-to-2026-06.txt#L66). A licence cannot be changed while
> it is under review, so for ACD the way to revise is to gather the comments, withdraw, and submit a
> new version. Explaining a point and leaving the words as they are could look
> like what the minutes describe.

**なぜこう答えるか**: 「4 本はどれも明らかに粗い提出だった」と言うと、同じ指摘が 1.4 の字に当たることを審査者が自分で見つける。当たる所を条の番号で先に出し、次の草案で消えたものと残るものを分ける。

**逆側**: (1) 8 行が全部または一部当たる表は、1.4 を出さない理由として読める。どの版を出すかは [`OSI-APPROVAL-PLAN.md`](OSI-APPROVAL-PLAN.md) §4 が決め、この答えは決めない。(2) 有利に働くのは、4 本の却下が 2 つの理由の組で記されていることである。起草の指摘だけで却下された記録ではない。ただし、指摘だけなら通るという記録でもない。(3) 1.4 のほかの指摘（*to the fullest extent* の繰り返しなど、別の提出に書かれたもの）は §1.481 に在り、この表には入れていない。(4) 法律家が書いていないことは、指摘の表とは別に当たる（[`against-2.md`](ACD-1.0.against-2.md) #335・Q10）。

**限り**: 4 本に付いた指摘の全部ではない。Chestek 氏の 2026-04-18 の通は写しを `rounds/` に持たないので、ここでは引用せず §1.489 の記録に拠った。1.7 草案の列は 2026-12-27 の字で、固定の日に当て直す。

**合否**: 当たる行を「軽い」だけで閉じず、どの条に在るかを名指しているか。指摘に説明だけで返さず、直した版で応える道を示しているか。

### Q39. 1.0 から 123 日で 7 つの本文を凍結した。起草は終わっているのか

**問いの出所**: ACD に向けて問われた記録は無い。Bradley M. Kuhn 氏が SSPL の審査で、版が 35 日で置き換わったことを手続き上の却下の理由に挙げた（`license-review` 2018-11-21・[*"after just 35 days of its existence"*](rounds/2018-11-license-review-kuhn-sspl-drafting-time-observed.txt#L29)・`against.md` #320・[`objection-map.md`](ACD-1.0.objection-map.md) O61）。

| 版 | 凍結した日 | 前の版から | list に届いたか |
|---|---|---|---|
| 1.0 | 2026-08-24 | — | `license-discuss` に 2026-08-26 |
| 1.1 | 2026-09-17 | 24 日 | 送ったが moderation で拒否された（#215）|
| 1.2 | 2026-10-17 | 30 日 | 出していない |
| 1.3 | 2026-10-25 | 8 日 | 出していない |
| 1.4 | 2026-11-23 | 29 日 | 出していない |
| 1.5 | 2026-12-04 | 11 日 | 出していない（提出しない適用の版）|
| 1.6 | 2026-12-25 | 21 日 | 出していない（提出しない適用の版）|

> **English:**
> "Seven texts were frozen in 123 days: 1.0 on 2026-08-24, then 1.1, 1.2, 1.3,
> 1.4, 1.5 and, on 2026-12-25, 1.6. Every interval is shorter than the 35 days
> Bradley Kuhn counted against the SSPL. Drafting is not finished, and these
> materials do not claim that it is. None of the seven has been submitted to
> `license-review`, and only the first reached `license-discuss`. What is
> submitted will be one text, frozen before it is sent. A work already
> dedicated under an earlier version stays under that version. That the
> versions have stopped is something only time can show."

**答え**: 日付と間隔を自分から先に言い、「起草は終わった」と言わない。SSPL と違う所は 2 つある。(1) 7 つのどれも `license-review` に出しておらず、審査者に版の差し替えを追わせていない。(2) 使っているのは起草者のリポジトリだけで、置き換えで条件が変わった第三者はいない（知る限り）。前の版の許諾はその版のまま残る（Q33）。

**逆側**: (1) 間隔は 6 つとも 35 日より短く、最短は 8 日である。このリポジトリは 1.4 を 11 日で 1.5 に、1.5 を 21 日で 1.6 に替えた。(2) この先も増える —— 1.6 は 2026-12-25 に提出しない版として凍結し、出すのは 1.7 か 1.8 である（議題 136）。(3) Kuhn 氏が求めたのは年単位の、共同体による検討である（*"should be counted in years, not days"*）。list に届いたのは 1.0 だけで、その後の 6 つを list の参加者が検討した記録は無い。使う人が少ないことは、違いであると同時に B2 の弱みである。(4) 版を重ねて承認された前例（CAL の 4 版・[`review-readings-8.md` §1.521](ACD-1.0.review-readings-8.md)）は、審査の中で審査者の求めに応えた改訂で、提出者は弁護士だった。ACD の改訂の大半は自分で見つけた欠陥に対するものである。

### Q40. 米国の連邦機関は、職員が書いたソフトウェアに ACD を当てられるのか。米国で著作権の無い作品に、何が起きるのか

**問いの出所**: ACD に向けて問われた記録は無い。Cem Karan 氏（米陸軍研究所）が 2017-08-28 に、著作権の無い政府の作品に著作権を前提とするライセンスを当てると、偽の著作権表示（17 U.S.C. 506(c)）に当たりうるかを挙げ、同所の弁護士の答えは *"Don't know."* だった（[該当の行](rounds/2017-08-license-discuss-nosa-copyfraud-fontana-cc0-observed.txt#L43)）。OSI の FAQ は、連邦政府の作品を *"not easy to apply a license"* の例に挙げる（[写し](rounds/2026-11-06-osi-faq-public-domain-cc0-snapshot.txt#L7)）。（2026-12-27 追加・issue 21679）

> **English (ACD-1.4):**
>
> **The text lets an agency apply it, and what it does then differs by country. Its patent grant is
> the part that may not work. We know of no agency that has used it.**
>
> - *In the United States.* Work of the United States Government has no copyright under 17 U.S.C.
>   105(a). You needed no licence before, and Section 9.2 says that nothing changes: "Where a right does
>   not subsist, this Dedication adds nothing to Your existing freedom as to that right and takes nothing
>   away." No term is added either (Section 10.1).
> - *In other countries.* The House Report on section 105 says that the rule "is not intended to have any
>   effect on protection of these works abroad". Where a copyright exists there, the worldwide licence in
>   Section 4.1 covers it, and does so whether or not the surrender in Section 3 works (Section 4.4).
> - *Work by others.* A copyright transferred to the Government is one it can hold (section 105(a)), so
>   the licence covers it. A contractor's own copyright is not covered unless the contractor applies ACD
>   too, or submits the work as a Contribution (Sections 2.7 and 2.6).
>
> **Does the notice claim a copyright that does not exist?** We read it as claiming none. The notice in
> Section 16.1 has no copyright line and says "No rights in this work are reserved". A person can apply
> ACD to material in which they "hold or may hold" rights (Section 16.3), and Section 13.2 gives no
> warranty that any right subsists. Richard Fontana suggested a notice of the same kind to agencies in
> 2017: "To the extent it is subject to copyright, it is released under the following open source
> license". 17 U.S.C. 506(c) also requires "fraudulent intent".
>
> **What stays open is patents.** Section 8.1 grants a licence to everyone, with no request, under every
> patent claim the Dedicator owns that dealing in the Work would infringe. 35 U.S.C. 209(f) says that no
> Federal agency "shall grant any license" on a federally owned invention "unless the person requesting
> the license has supplied the agency with a plan for development or marketing". An agency's grant under
> Section 8 may therefore fail, and we do not know whether its promise not to assert (Section 8.6) would
> stand in its place. The text also does not say whether the Dedicator is one agency or the United States, which matters for whose patents are
> meant. An agency with patents on the work should settle this with its counsel first; a recipient
> should not rely on Section 8 for such a work without asking.
>
> This is not a reason why a new licence is needed. McCoy Smith recalled in 2019 that people who
> questioned NASA's licence had suggested an existing one instead, such as Apache, which would simply
> not apply where there is no copyright. No lawyer has checked this answer.

**なぜこう答えるか**: 「権利が無ければ何も起きない」だけだと、国外の権利と特許の 2 つを落とす。前者は §3 と §4 を並べる形の働く所で、後者はこの本文の弱い所なので、同じ答えに置く。
**根拠**: 法の片は [写し](rounds/2026-12-27-us-government-works-105-506c-209f-snapshot.txt)。Fontana 氏の文は [ここ](rounds/2017-08-license-discuss-nosa-copyfraud-fontana-cc0-observed.txt#L62)、McCoy Smith 氏（いまの委員長・当時は Intel の所属）の文は [ここ](rounds/2019-05-license-discuss-government-works-uncopyrightable-parts-observed.txt#L55)（*IIRC* と断って、NOSA などを疑った人たちの案として書いたもので、自分の結論としては書いていない）。散っていた読みは `against-2.md` #258、`review-readings.md` §1.207、`review-readings-9.md`、`SUBMISSION-MATERIALS-CASE.md`。
**逆側**: (1) Fontana 氏は同じ通で、CC0 は著作権の保有を前提にするので、この心配を消さないと書いた。ACD の §4.1 も *Covered Rights* の許諾であり、違いは「在れば」の形を本文が持つことだけである。その違いを決める側が認めた記録は無い。(2) 機関が新しい、承認されていないライセンスを選ぶ理由は、いま示せない。需要を述べた 2017 年の 1 通は在るが（`REVIEWERS-RECORD.md` の "The need" の行）、同じ通は種類が増えることを嘆いている。(3) §8 の割れは、Dedicator の側だけでなく受け手の側の損でもある —— 特許の許諾が在ると読んで使うからである。(4) 士官学校などの文民の教員の一部の著作には例外が在る（105 条 (b)〜(d)）。州・自治体・ほかの国の政府の作品は、ここでは答えていない。
**合否**: (1) 特許の割れを、許諾が効くと書かずに開いたまま示しているか。(2) 使った機関が在るように読めないか。(3) 出す版を替える日に、条番号（§1.4・§2.6・§2.7・§4.1・§4.4・§8.1・§8.6・§9.2・§10.1・§13.2・§16.1・§16.3）を当て直したか —— 1.7 草案では、「権利が無ければ何も足さず何も取らない」の文が無く、3.2 は機械が生成した部分について権利が在ると述べないとだけ言う。

---

**Lost?** [`QUESTION-INDEX.md`](QUESTION-INDEX.md) indexes every worked entry in this directory by
the question it answers. [`AS-OF.md`](AS-OF.md) lists which claims about the outside world were
verified when. [`ACD-1.0.against.md`](ACD-1.0.against.md) is the case against approving this.
