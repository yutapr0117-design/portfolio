---
file: LICENSES/ACD-1.0.review-responses-clauses.md
audience: ai, human (提出者), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: LICENSES/ACD-1.0.review-responses.md (総論・索引) / LICENSES/ACD-1.0.txt (凍結中の本文・唯一の権威)
---

# ACD-1.0 — 想定問答（条項別）

> **この文書の "I" は誰か（2026-11-25）**: 英語の引用ブロックの一人称は、AI のモデル（Claude）が書いた想定の声で、オーナー（横井雄太）の言葉ではない。リストへ送る文でもない —— 投稿と返信は、オーナーが自分の言葉で書く（B14・`REVISION-PROTOCOL.md` ゲート 0）。**In English:** where a quoted block below says "I", an AI model wrote it as a possible line of answer. It is not the steward speaking, and it is not text to be sent to a list.

**総論・OSD 逐条・認める弱点・議論の進め方は `ACD-1.0.review-responses.md` にある。本書はその条項別の分冊。**

条項レベルの指摘は「その条文を読めば答えが出る」ように見えて、実際には**なぜその形で書いたか**を答えないと納得されない。本書は条文ごとに「想定される指摘 → 答えの材料になる英文（AI が書いた・写して送らない） → なぜそう答えるか」を並べる。

**本書は非規範。** ここに書いた回答が ACD-1.0 の意味を変えることはない。本文が唯一の権威である。

> **版の注（2026-11-29・72）**: 本書は ACD-1.0 の投稿のために書いた。見出しが版を名乗らない答えの引用と条番号は **1.0 の本文の語**で書いた。ただし 2026-11-29 に表（`paraphrase_sheet.py --version 1.0`）で全文に当て直すと、後から 1.4 の語や番号へ書き換えて版を名乗らなくなった答えと、1.0 の条番号を取り違えた答えが在った（見つけた所は答えの中で版を名乗る形に直した・旧文は「照らすと全部 1.0 に在る」と書いていた）。**提出対象の ACD-1.4 では語が変わった所がある**。審査者に 1.4 について答えるときは、下の対照で 1.4 の本文に当て直す（`ACD-1.4.txt`）。「ACD-1.4」を名乗る段は 1.4 の本文に当てて書いてある。
>
> | 1.0 の語（本書が引く） | ACD-1.4 の本文 |
> | :-- | :-- |
> | ACD-1.0 said §10.4 *"terminates for any reason … because it contains nothing that You could breach"* | §10.4 *"terminates under it, for any reason"*、*"in respect of the Work … because it attaches no condition to any permission in respect of the Work"* |
> | ACD-1.0 said §8.2 *"its absence is deliberate"* | §8.2 *"the absence follows from the structure of this Dedication rather than from a policy preference expressed here"*、終了しないのは *"by the Dedicator under this Dedication"* |
> | ACD-1.0 said §8.4 *"importing that proviso would restore the exposure this Section exists to remove"*、*"that would be infringed by Computational Use of the Work"* | §8.4 *"The proviso in Section 8.1 as to subject matter contained in the Work is deliberately absent from Section 8.4."*、届く請求は *"only where the feature that infringes it results, in whole or in part, from the content of the Work"* |
> | ACD-1.0 said 可分性は §15.4 | 可分性は §15.2（§15.4 は英語が優先すること） |
> | ACD-1.0 said §12.4 *"to the fullest extent the law permits the Dedicator to bind them"*（本書は §2.8 の語として引き、倒産を §2.8 に帰す所があった —— 1.0 でも §2.8 は *"to the fullest extent the law permits"*、倒産は §2.9。直した） | §2.8 と §12.4 *"to the fullest extent the law permits"*、倒産は §2.9（*"under its terms"*） |
> | ACD-1.0 said §11.3 *"This Section states a limit …"* | §11.3 *"Section 11.3 states a limit of the Dedication's reach"* |
> | ACD-1.0 said §9.2 *"adds nothing to Your existing freedom and takes nothing away"* | §9.2 *"adds nothing to Your existing freedom as to that right"*、*"Where a right that this Dedication reaches subsists … this Dedication applies to it"* |
> | ACD-1.0 said §2.2 *"irrevocable"* | §2.2 *"This Dedication is made irrevocably."* |
> | ACD-1.0 said §6.3 *"whether by the Dedicator or by another person"* の留保を *"withdraws it and disclaims reliance on it, to the fullest extent the Dedicator is able"*（本書は他者の留保を「否認できない」と書いていた —— 誤り・直した） | §6.3 撤回はできないが、*"the disclaimer of reliance is given in every case"* |

---

### §2 SCOPE AND EFFECT

**Q. §2.2「irrevocable」と言うが、各国法で本当に撤回不能か。**

> **English:**
>
> Section 2.2 states the Dedicator's position; it does not claim to override a
> jurisdiction that provides an inalienable withdrawal right (Germany's
> Rückrufsrecht wegen gewandelter Überzeugung, for instance). Under ACD-1.4 §15.2 (1.0 §15.4), a provision held unenforceable is first to be reformed as little as necessary. Severance in that jurisdiction follows if reformation is unavailable. Section 2.4 gives the surrender, licence and covenant independent footing; their local effect remains a question for applicable law. A user's protection against a change of heart is therefore the layering, not the word "irrevocable".

**Q. 裁判所が献呈を bare license と見て禁反言を認めなければ、§2.5 は働かない。そのとき、対価が無いことを理由にした撤回から受領者を何が守るのか。（2026-11-11 追加）**

問いの元は Lawrence Rosen 氏（`license-discuss` 2004-01-27）—— [*"I don't think your analysis is correct. Promissory estoppel is a contract doctrine that has nothing to do with a bare license like the GPL."*](rounds/2004-01-license-discuss-promissory-estoppel-observed.txt#L191-L192)（`rounds/2004-to-2026-license-lists-bare-licence-and-extrinsic-statements-observed.txt`）。

> **English (ACD-1.4):**
>
> If a court treats the Dedication as a bare licence and refuses estoppel, the reliance limb of
> Section 2.5 does no work, and its covenant faces the same want-of-consideration argument as the
> other covenants, so recipients depend on other clauses. Section 3.1 is an irrevocable surrender and
> abandonment rather than a licence, so where a jurisdiction gives it effect there is no licence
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

**なぜこう答えるか**: §2.5 は依拠と禁反言に立つので、禁反言が働かない読みでは他の条に頼るしかない。その条もそれぞれ、効くかどうかが法域の問いである。上の §2.2 の答えは以前「契約か禁反言で守られる」と書いていた（2026-11-30 に別の AI の review を受けて外した・確かめていない断定だったため）。この問いはまさにその両方を外す。答えられないことを答えられないと書く（`against.md` #236 が Rosen 氏の異論を未回答として記録している。`QUESTIONS-FOR-COUNSEL.md` は問 1 の (i) で、禁反言が働かないとき何が受領者を守るかを法律家に尋ねる —— 2026-11-12 に portfolio-aa が足した）。portfolio-aa が審査者の問いを当てて残った 1 件である。同じ問いは 2003 年に list で問われ、答えが出ないまま終わっている。Rosen 氏は放棄の代わりに *"Grant an irrevocable license."* と勧め、翌日には *"I don't know why it would any different if one granted an "irrevocable" open source license, and then revoked it. Probably a new licensee with notice of the revocation can't obtain a license."* と書いた（`gap-measurements.md` §1.146 の 2026-11-12 の追記）。§4.1 が撤回できないと書いていても、対価が無いという議論に耐えるという記録は無い、という上の答えは、この記録と同じ向きである。2003 年の文も *"Probably"* と書いた見通しで、答えではない。もう 1 つの道も ACD には無い。2000 年と 2005 年に GPL について論じられたのは、受領者の義務（ソースを配ること、帰属を表示すること、免責を受け入れること）が対価になって契約が成り立ち、撤回を防ぐ、という道だった。ACD は受領者に何も課さないので、受領者が満たした条件を対価として挙げられない（`against.md` #324・`review-readings.md` §1.191）。条件を課さないことは設計の中心で変えないので、これはその費用として答えの中で述べる。

**2026-11-30 追記**（別の AI「Muse」の PR 4890 の案を 72 が判決の写しに当てて直した）: 上の *"We have no record that any of these survives an argument of want of consideration."* の文を、TransCore・De Forest・Moderna の 3 件の記録に置き換えた。写しは De Forest（`rounds/2026-11-30-us-de-forest-1927-implied-licence-snapshot.txt`）と Moderna の ¶1〜¶56（同じ日の写し）と TransCore の *equivalent* の句（2026-11-16 の写し）だけで、ほかは Muse の読み。De Forest の「補償を求める権利を留保した」は判決の語に無いので、判決の語（補償を後の精算に回した）にした。いずれも無償の公の約束の取消不能性を判断したものではないので、末尾の *"Whether any of these clauses holds in that case is open."* はそのまま残る。FAQ の A35（PR 4887）も同じ 3 件を別の問い（不行使の約束は許諾と同じか）に当てている。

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

### §6 MACHINE LEARNING, TDM

**Q. §6.2「no Reservation」は、他人が付けた留保まで無効化する主張ではないのか（OSD 上も越権では）。**

> **English:**
>
> It is not, and an earlier draft over-claimed here; that was corrected before submission. ACD-1.4 §6.2 states the Dedicator’s position for its own Covered Rights and patent claims. Section 6.3 distinguishes the power to withdraw a reservation from the Dedicator’s disclaimer of reliance. The disclaimer applies in every case. Another rightsholder’s reservation made under its own rights remains outside the Dedicator’s withdrawal power, even if both parties’ material appears in one dataset.

**Q. §6.2 が扱っているのは仮想の問題ではないのか（誰が signal を置いたかなど、実際に争われるのか）。**

> **English:**
>
> It has been litigated, and the two things Section 6.2 turns on were the two
> things the court had to decide. On 10 December 2025 the Hanseatisches
> Oberlandesgericht dismissed the appeal in the *Kneschke v. LAION* line of
> cases (Az. 5 U 104/24). According to the court's own press release, the
> reservation had been placed not by the photographer but by the picture agency
> he used, and the court held that such a reservation *"auch ihm als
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

**Q. §6.4「モデルも出力も縛られない」——自分が持っていない権利について何を言っているのか。**

> **English:**
>
> Section 6.4 is a statement about what this instrument does, not a grant over
> rights the Dedicator lacks. Its function is to foreclose a specific bad
> inference: that permitting training implies some residual claim over what the
> training produces. ACD-1.4 §6.4 addresses claims under the Dedication or the Dedicator’s Covered Rights concerning data resulting from Computational Use, to the extent the law permits. It leaves subsistence undecided. A patent claim requires its own §8.4 analysis, including the connection between the infringing feature and the Work’s content.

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

### §8 PATENTS

**Q. 特許報復条項（defensive termination）がない。Apache-2.0 §3 を持たないのは弱点では。**

> **English:**
>
> This is a real design choice and I will defend it rather than concede it.
> [Apache-2.0 §3](https://www.apache.org/licenses/LICENSE-2.0) terminates patent licences for the particular Work when the recipient initiates patent litigation alleging direct or contributory infringement by that Work or an incorporated Contribution, including by counterclaim or cross-claim. ACD-1.4 §8.2 makes its patent licences not terminable by the Dedicator under this Dedication on any ground, including the recipient's commencing or participating in patent litigation. Section 10.4 addresses termination; the Dedicator still makes covenants that can be breached.
> Adding retaliation would give the user something to lose, which is exactly what
> Section 10 removes.
>
> I recognise the cost: ACD-1.0 gives up the defensive benefit that Apache-2.0's
> users get. Someone who wants that benefit should use Apache-2.0, and I would
> say so to them. What I did not want was an instrument that is described as
> unconditional and then turns out to have one condition hidden in the patent
> section.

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
> upon the use of the Work"; the 1.4 draft rewrites it) turns on whether training is an exercise of
> rights under the Covered Source, and I do not claim to know. What I can
> show from the text is the combination: among the approved licences, those
> whose patent grant reaches beyond the work itself all carry a condition,
> and all but one can terminate; Section 8.4, read with Section 8.2, reaches
> beyond the work and carries neither. That — not the idea that a patent
> grant can follow what is made from the work — is what is new. The breadth
> is also the cost. The
> reasoning is in Section 8.4's own text: Section 1.5 excludes patents from
> "Covered Rights", so Section 6.4 by itself leaves computational use permitted
> as a matter of copyright while leaving a patent-shaped hole in the same place.
> Section 8.3 rejects the reading that anything is reserved, so an instrument
> that left that hole would contradict itself.
>
> In ACD-1.4, Section 8.5, which applies Section 2.7, limits the grant to patent claims the Dedicator owns or controls, now or in future, within the acts and scope stated in Sections 8.1 and 8.4. The definition of control requires the right to grant the licences without breaching an obligation to, or incurring a payment to, another person. That definition does not qualify the separate word "owns": a previously exclusive-licensed claim the Dedicator still owns raises the issue recorded as E91. Section 13.2 supplies no warranty of non-infringement or of the Dedicator's rights.

**2026-11-30 訂正**: 旧英文は §8.5 を「Dedicator が許諾できる請求項だけ」と書いていた。1.4 §8.5 は *owns or controls* で、*controlled* の定義は *owns* に掛からない（E91・検討のうえ残した欠陥）。§8.5 自身も、Work の実施が他人の請求項を侵害しないことの表明・保証ではないと述べる。

**Q. §8.4 は §8.1 の「作品に含まれる主題に起因する場合」という但し書きを意図的に外している。つまり作品と無関係なクレームまで及ぶのではないか。**

> **English:**
>
> The observation is correct and the clause says so itself: "The proviso in Section 8.1 as to
> subject matter contained in the Work is deliberately absent from this Section: a model is not
> subject matter contained in the Work, so importing that proviso would restore the exposure this
> Section exists to remove."
>
> **So the reach is genuinely wider, and here is what actually bounds it.** Two limits remain and
> a third does not exist:
>
> - **Ownership.** §8.5 applies §2.7: only claims "the Dedicator owns or controls". A claim held
>   by anyone else is untouched, whatever its subject matter.
> - **Causation.** The claim must be one "that would be infringed by Computational Use of the
>   Work" or by making, using or transferring a model or output "resulting from that use". A
>   patent that has nothing to do with processing this Work, or with anything produced by
>   processing it, is not within the words.
> - **What is gone:** the requirement that the infringement trace to subject matter *contained
>   in the Work*. That is the deliberate widening. A claim reading on a training technique, or on
>   a property of the resulting model, is reachable even though the technique is not in the Work.
>   *(Version note, 2026-11-04: this describes 1.0. In 1.1 to 1.3 the limit reads two ways (#282). In the 1.4 draft such a claim is reached only where the infringing feature results, in whole or in part, from the content of the Work, or the Work teaches or embodies it.)*
>
> **This is the price of the design, and I would rather state it than let it be discovered.** A
> Dedicator with a patent portfolio who applies ACD-1.0 to a dataset may be licensing claims that
> read on downstream model-building, not merely on the dataset. `ACD-1.0.against.md` #16 records
> this as a cost: an organisation that wants to keep its patents cannot use this instrument.
>
> **Why the narrower drafting was rejected.** Keeping the proviso would mean the patent grant
> stops at the Work while §6 permits computational use of it — the exact split §8.3 says must be
> rejected, because a permission that is safe under copyright and exposed under patent is not a
> permission anyone can rely on. Narrowing §8.4 would be coherent drafting for a different
> instrument; for this one it would reintroduce the hole the section exists to close.
>
> **The remaining honest gap.** A reviewer may say the widening is broader than necessary — that
> the section could reach claims infringed by the *use of the Work in training* without also
> reaching claims infringed by *any output*. That is a real drafting question and I do not have a
> conclusive answer to it. It is recorded as a 1.1 candidate in `ACD-1.0.errata.md` rather than
> defended here.

**なぜこの問答を足すか**: 既存の Q は「**なぜ §8.4 が必要か**」を述べていたが、**攻撃面は
そこではない** —— §8.4 が §8.1 の但し書きを**明示的に外している**ことである。条文が自分で
「deliberately absent」と書いているので、審査者は必ずそこを読む。

**必要性の説明は、射程の説明の代わりにならない。** 何が残る制限で（保有・因果）、何が
消えた制限か（作品に含まれる主題への遡及）を分けて述べ、**その広さが誰にとってのコストか**
（特許を持つ採用者）を名指しする。そのうえで**答えを持たない部分**（出力にまで及ぶ必要が
本当にあるか）は 1.1 候補として残し、ここで弁護しない。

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

**Q. §8.2 は「Dedicator によって終了させられない」と限定するのに、§10.4 は「いかなる理由でも終了しない」と限定していない。どちらが本当なのか。**

> **English:**
>
> Both, and the difference is not accidental — but the text does not explain it, so it is worth
> setting out.
>
> §10.4 is the general statement: "No permission granted by this Dedication terminates for any
> reason. This Dedication contains no termination provision and no revival provision, because it
> contains nothing that You could breach." That is unqualified because it is a statement about
> **the document**: there is no clause anywhere that ends a permission, so nothing in the
> instrument can terminate one.
>
> §8.2 addresses a different worry. Patent grants in widely-used licences commonly *are*
> terminable — Apache-2.0 §3 ends the patent licence on the filing of a patent claim — so a
> reader arriving at §8 expects to find a retaliation provision and needs to be told, in that
> place, that there is none. Saying "not terminable **by the Dedicator** on any ground, including
> the commencement of … patent litigation" names the actor the reader is worried about.
>
> **Why the narrower wording is the honest one.** No licence can promise that a permission
> survives every external event: a court can hold a provision ineffective, a statute can change,
> a jurisdiction may not give effect to part of the instrument. §10.4 says the *document*
> terminates nothing; §8.2 says the *Dedicator* cannot terminate. Neither claims that no
> external force could ever disturb a permission, and §13.2 disclaims exactly that warranty —
> it does not warrant "that any Section of this Dedication is effective in any jurisdiction".
>
> If a reviewer reads §10.4 as promising more than that, the answer is that it does not, and the
> narrower §8.2 is the better guide to what is actually being undertaken.

**なぜこの問答を足すか**: 本文の自己言及的な主張 9 件を機械的に検証した副産物である。
9 件はすべて真だった（「無い」と述べた条項は実際にどこにも無い）が、**同じ事柄を 2 箇所で
述べていて限定語だけが違う**箇所が 1 つ見つかった。

**同じことを 2 度述べる文書では、限定語の差が意味を持つ。** 審査者は必ず狭いほうを読んで
「では広いほうは何なのか」と問う。**説明できるなら書いておく、説明できないなら直す** ——
今回は説明できるので書いた（片方は文書についての言明、片方は行為者についての言明）。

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

**逆側**: 理事会が方針として一般に決めた文は無く、2015 年の報告が例に引いた CC0 は承認されていない（#326 の残る逆側）。承認済みの 3 本を挙げることは、Piana 氏 2024-09-06 *"Please never use the "but license x does the same" argument."*（`review-readings.md` §1.212）の形に読まれうるので、答えの芯を「先送り」と「OSD の読み」に置き、3 本は読みの材料として後ろに置いた（portfolio-50 の反例・2026-11-15）。最後の段は、方針の判断を自分から求めることになり、承認の時期を延ばしうる。（2026-11-15 訂正: 最後の段は「目立たないことを理由に先送りされた」を前提にしていたが、#326 の訂正どおり 2015-10-13 の報告は中身で答えていたので、「理事会が一般の方針として決めたことは無い」へ直した。）

#### 帰属ゼロ + 明示特許の組み合わせへの反対（2026-10・`against.md` #276 / #277 から・審査者より先に自分で立てる）

**出どころ**: 2026-10-11〜16 の `license-discuss` で、ACD と同じ組み合わせ（§10.2 の帰属ゼロ + §8 の特許許諾）だけを
取り出した 0BSD-P が「bad idea」と言われ 5 日で取り下げられ、続けて同じ提出者が逆側（AI 供給網での帰属の喪失を
ライセンスで解く MCAL）を出した。**どちらも ACD-1.0 を名指ししていない**し、発言者は Licensing Committee ではない。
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
> the text does about it is limited: Section 16.1 recommends a notice, Section
> 10.3 lets the Dedicator ask for one, and Section 11.2 preserves the right to
> state truthfully where the Work came from.
>
> Mr Landley's description — that a patent grant with no attribution is close to abandoning the patent as against anyone practising the Work — is, as to effect, accurate for the claims and acts that §§8.1 and 8.4 reach, and it is the intended effect. ACD-1.4 §8.3 limits coverage to the acts those sections describe; the same patent can contain a claim, or cover an act, outside those grants, so the comparison to abandonment holds only within that boundary. He offers it as a reason not to want the combination; that is a judgement I do not ask anyone to share.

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
> ACD-1.0 Section 2.6 also makes a contributor a Dedicator as to the Contribution.
> Its text therefore never supported dismissing this question on the ground
> that Section 8.1 grants patents "by the Dedicator, not by contributors".

**2026-12-01 訂正**: `against-2.md` #276 (c) の二分と、この問答の「どの受領者も前の者の許諾を通じて特許許諾を持たない」という断定を改めた。直接の許諾が中間の許諾の鎖を要しないこと、サブライセンス・移転も許されること、寄与者もその寄与の Dedicator になりうることを分ける。いずれの経路も、特定の請求項への許諾や権限の立証を省く理由にはならない。寄与と元のプロジェクトの組合せの請求項が届くかという既存の問い（errata E95）も残る。

**Q. 特許の gap なら、0BSD に別個の特許許諾を足せば済む。新しいライセンスは要らないのではないか。**

> **English:**
>
> For the patent gap taken alone, that route is available, and nothing in this
> Dedication argues against using it. A project could write a rider or reuse one already published and reviewed. Identify its version, who grants which claims, whether computational results fall within scope, and what triggers termination. A bespoke rider adds drafting and review work; the cost of reusing a common rider is an empirical question. It is also an answer to one of the three gaps this Dedication is
> submitted for, not to the others. I do not claim that the patent part alone
> would justify a new licence. For combining works, this Dedication adds no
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
> The design places provenance outside the licence. Section 6.5 asks that the
> permission be determinable by automated systems, and the permission is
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

> *(Corrected 2026-11-24: it also cited EPL-2.0 "Section 5"; the sentence is in Section 7, GENERAL. And this answer first gave §8.4's limit in the words of 1.1 to 1.3, "only claims whose infringement depends upon the use of the Work"; ACD-1.4 states it by the infringing feature.)*

**逆側**: Chestek 氏の問いは別のライセンスの、許諾の条が既に範囲を定めている文についてのもので、ACD の §15.1（広い読みが勝つ）のような解釈の規則と並んだ場面ではない。ACD がこの文を要するのは §15.1 を持つからで、§15.1 を持たないライセンスに同じ理由は立たない —— 問いは「§15.1 が無ければ要らない文ではないか」へ移りうる。

### §12 MORAL RIGHTS

**Q. 日本法では人格権は放棄できない。§12.1 は空文ではないか。**

> **English:**
>
> In Japan, yes: Article 59 makes moral rights personal to the author and not
> transferable, and the prevailing view is that they cannot be waived outright.
> That is why Section 12.1 is expressed "to the fullest extent permitted by the
> law of each jurisdiction" and why Section 12.2 gives a covenant not to exercise
> them where the law makes them incapable of waiver (ACD-1.4 gives the covenant, and a
> consent, for every jurisdiction whether or not the waiver takes effect). A covenant not to exercise is the
> mechanism Japanese practice actually uses (fukōshi tokuyaku), and it is what
> commercial agreements there rely on.
>
> Section 12.3 keeps the covenant limited to this Work, so it is not a general
> renunciation of the author's personality rights — that limitation is
> deliberate, because an unlimited one would be more likely to be struck down,
> not less.
>
> This is the section where I would most welcome correction, and I have flagged
> it as unreviewed by counsel.

**Q. §12.4 が遺族・遺言執行者まで拘束すると言うのは無理では。**

> **English:**
>
> Again "to the fullest extent the law permits the Dedicator to bind them". Many
> systems let relatives or a public authority enforce moral rights after death,
> so a covenant binding only the living author would leave the longest-lived risk
> open — Section 12.4 says exactly that as its reason. Whether it binds is a
> question of each jurisdiction's succession law, and the clause does not pretend
> otherwise. Its reliable effect is notice and construction, not conquest.
> *(ACD-1.4 note.)* ACD-1.4 §12.4 covers both the covenant and the consent in §12.2. It names the persons in §2.8 and anyone entitled to exercise or enforce Moral Rights in the Work after the Dedicator’s death, to the extent permitted by law. For a particular executor or relative, identify the succession role or enforcement entitlement before assessing the effect of §12.4.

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
> - **§9.3** removes the question from the user's path entirely: You "are not required to
>   determine which parts of the Work are Machine-Generated Material", and no permission depends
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
**copyfraud** を定めており、`license-discuss` では 2017 年に、米陸軍研究所の弁護士の分析として
**「著作権が存在しない著作物に著作権ライセンスを当てることが copyfraud にあたりうる」**が
述べられている（`against.md` #258・一次資料は
`rounds/2013-06-license-review-nosa-2-0-limbo-observed-*.txt`）。

**ACD-1.0 がこの危険を負わない理由は、条文の形にある** —— §2.7 により
**Dedicator が保持する権利にしか及ばず**、§3 も §4 も、存在する権利にしか作用しない（引用ではない。権利が存在しない所は §9.2 が扱う・2026-11-29 に鉤括弧を外した）。
**存在しない権利を主張する構造を持っていない。**
**⚠ ただし「構造上そうなっている」ことと「そう読まれる」ことは別で、
本 Q&A がその読みを保証するわけではない。**

**Q. §6.1 が学習を「明示的に」許すこと自体が、学習には許可が要るという規範を育てないか。モデルや出力に権利が在るという前提を広めないか。（2026-11-11 追加）**

問いの元は Bruce Perens 氏（`license-discuss` 2026-03-19、上と同じ AI-MIT のスレッド）—— *"One is CREATION OF NORMS. Capitalized because I want Open Source folks to keep it in mind. Courts look at informal norms and codify them, and this is a tremendous risk to us."*（`rounds/1999-to-2026-license-lists-unread-threads-cited-observed-3of5.txt`）。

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

**なぜこう答えるか**: 本文はどちらの前提も述べないように書いてある。それでも、明示の許可が集まると規範に見える、という同氏の懸念は、条文の外の問題で本文には答えられない。§6 を明示にした理由（自動の読み手、DSM 指令 4 条 3 項の留保の問い）と、その理由の代償をこの警告として同じ場所に置く（`review-responses.md` A4、`against.md` #132・#133）。portfolio-aa が審査者の問いを当てて残った 1 件である。

**Q. §13 / §14 は Dedicator の側にしか利益が無い。公表されている新規ライセンスの基準は「licensor を構造的に優位に置く条項を持たない」と述べているが、これは当たらないのか。（2026-09-27 追加）**

> **English:**
>
> **The asymmetry is real and I state it first.** Sections 13 and 14 protect the Dedicator and
> nobody else. Every other asymmetry in this text runs the other way — Section 3 gives up rights,
> Section 4 grants them unconditionally and independently of Section 3, Section 8 grants patent
> rights, Section 12 gives up the enforcement of moral rights, and Sections 10.1 and 10.4 mean
> the recipient is asked for nothing and can lose nothing. **The disclaimers are the one place
> where the instrument keeps something for the person applying it.** One exception: §14.2
> expressly preserves liability for asserting a claim or exercising a right in breach of the
> covenants it lists, and a reviewer assessing the allocation of risk should read it alongside the disclaimer.
>
> **Why I do not think the requirement reaches them.** The requirement, in the one application of it that we read, was about the **allocation of the rights the licence deals in**; one application cannot establish the full scope of the Committee’s criterion. The
> application I have read (ModelGo Attribution 2.0, 2026-09-22) concerned a termination that
> fired on claims against the Licensor but not on claims against a licensee, so one class of
> participant could be sued without consequence and another could not. **ACD-1.0 has no class
> structure of that kind**: there is no condition (§10.1) and no termination (§10.4), so there
> is no position for anyone to hold that another does not.
>
> **What I will not offer as an argument.** That every approved licence carries the same
> disclaimers is true and I do not rely on it. "Everyone does it" is the form of argument this
> dossier refuses elsewhere, and a reviewer is entitled to ask whether a licence that gives up
> everything else should also give up the warranty disclaimer. **My answer is that a disclaimer
> of warranty is not an allocation of the rights being granted; it is a statement that nothing is
> promised about them, and a recipient who is promised nothing has lost nothing they were given.**
> *Converse (§13.2):* Section 13.2 disclaims warranties about title, third-party infringement and
> effectiveness, and those matters can affect the recipient’s practical risk even where the grant
> is broad; the comparison turns on the particular assurance disclaimed and the protection the
> recipient would otherwise have.
> If the Committee reads the requirement more widely, I would rather be told than guess.

**日本語（要旨）**: **非対称は実在し、それを先に自分で言う。** §13 / §14 は Dedicator の側にしか
利益が無く、**本文の中でここだけが「適用する側が手元に残しているもの」**である。
**基準が当たらないと考える理由は、委員会が実際に当てた形にある** —— 2026-09-22 の適用
（`review-doctrine.md` §1.123）は**許諾する権利の配分**についてのもので、ACD には条件も終了も
無いため**当事者の類型がそもそも立たない**。
**⚠ 依拠しない論法を明記する** —— 「承認済みのすべてが同じ免責を持つ」は真だが**「皆やっている」型**で、
本ドシエが他所で信用しない形である。**答えは「免責は許諾する権利の配分ではない」**
（何も約束されていない受領者は、与えられたものを失っていない）。
**委員会がより広く読むなら、推測するより言われたい。**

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
> states that knowledge or acceptance is not required. A recipient who never sees the text still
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
> against someone who never read them. §16.2 helps only where an identifier travels; where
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
要点になる。ここで「§16.2 があるから大丈夫」と言うのは誤り —— 識別子すら伝わらない場合を
救わない。**そのうえで、弱くなることの損は Dedicator が被る**（免責が効かなければ困るのは
渡した側であって受け取った側ではない）。**利用者に不利にならない形の欠陥**なので OSD 適合
の議論ではなく開示に属する、という切り分けを明示する。

**2026-11-30 訂正（逆側として併記）**: 旧答えの「許諾の側は無傷」「利用者に不利にならない」は、本文の条件と
依拠するための証拠を混同していた。通知を失っても本文上の保持条件は生まれないが、受領者が Work・
Dedicator・許諾の来歴を示せなくなる費用は残る。同じ文書の chain-of-custody 問答は、§8.1 の許諾を
支える事実を写しから示しにくくなることを既に認めている。§16.2 は識別子が伝わらない場合の来歴を
補わない。免責が効かないという特定のリスクは Dedicator にあるが、通知を失う選択の費用全体が
Dedicator だけに掛かるわけではない。両方を開示し、受領者の不利益が無いという OSD 適合の根拠にしない。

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
> ACD-1.0 does not have the asymmetry, because it has no B. §10.4 states that "No permission
> granted by this Dedication terminates for any reason. This Dedication contains no termination
> provision and no revival provision, because it contains nothing that You could breach." §8.2
> says that the patent licences are not terminable by the Dedicator on any ground, and adds that "its absence is deliberate."
>
> The design cost is real and is stated elsewhere: **no defensive termination** means a recipient
> who sues the Dedicator retains the permissions ACD already granted, and many reviewers regard defensive termination as a
> feature (`against.md` #16 and the comparison in §1.5 of `comparison.md`). What the structure
> buys is that the set-A/set-B question cannot arise here — there is no second set to explain.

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
> reaches someone. §16.4 does place provisos on distributing the text, but §10.5 and §16.6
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

**§15 / §16 —— §15・§16 の問い（未登録の識別子・準拠法・本文の改変・ライセンスの外の説明）は 2026-11-27 に [`ACD-1.0.review-responses-boilerplate.md`](ACD-1.0.review-responses-boilerplate.md) の「§15 / §16（第 1 層から移した）」へ移した**（この file が 900 行の目安を越えたので、定型条項と解釈条項を扱う別冊へ・中身は変えていない）。

## 第 2 層 —— 定型条項と解釈条項への攻撃（別冊）

**Q22〜Q33 は [`ACD-1.0.review-responses-boilerplate.md`](ACD-1.0.review-responses-boilerplate.md) にある。**
「条文を読んだ上で、その書き方は効かないと言ってくる」種類の指摘——構成の指針（§15.1）、
contra proferentem の排除（ACD-1.4 の §15.6・1.0 の §15.3）、不行使の扱い（ACD-1.4 の §2.2 の末文・1.0 の §15.5）、倒産（§2.9）、反 DRM（§5.2(a)）、
追加条件（§5.2(b)）、データベース権（§7）、全大文字（§13・§14）、法域固有の論点、
1.0 承認後の 1.1 の扱い、機械を "You" に含める理由——を扱う。**番号は動かしていない。**
