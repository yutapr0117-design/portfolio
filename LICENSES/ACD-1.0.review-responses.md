---
file: LICENSES/ACD-1.0.review-responses.md
audience: ai, human (提出者), 監査人, 第三者全般
last-updated: 2026-12-29
canonical-ref: LICENSES/ACD-1.0.txt (凍結中の本文) / LICENSES/ACD-1.0.submission.md (提出パケット) / LICENSES/READY-TO-SUBMIT.md (提出判断) / LICENSES/FROZEN.md (凍結宣言) / docs/architecture/acd-license-rationale.md (設計根拠)
---

# ACD-1.0 — OSI 想定問答ドシエ

> **この文書の "I" は誰か（2026-11-25）**: 英語の引用ブロックの一人称は、AI のモデル（Claude）が書いた想定の声で、オーナー（横井雄太）の言葉ではない。リストへ送る文でもない —— 投稿と返信は、オーナーが自分の言葉で書く（B14・`REVISION-PROTOCOL.md` ゲート 0）。**In English:** where a quoted block below says "I", an AI model wrote it as a possible line of answer. It is not the steward speaking, and it is not text to be sent to a list.

```
Status        : OSI `license-discuss` (一般的な議論リスト) へ投稿済み・結果待ち
                ※ **承認申請の窓口は `license-review`** で、そこへはまだ出していない。
                   SPDX License List にも出していない = 承認の手続きは未着手
本文の状態    : 凍結中 (LICENSES/FROZEN.md の存在が凍結を意味し Check 453 が sha256 で強制)
本書の位置づけ : 非規範。ライセンス本文の一部ではない。回答の下書きであって、
                ここに書いたことが ACD-1.0 の意味を変えることはない
```

## 0. この文書の使い方

**まず venue を区別する。** `license-discuss` は OSI の**一般的な議論リスト**（今回の投稿先）、`license-review` は**承認申請の窓口**（未投稿）。どちらも公開のメーリングリストで、**読者が本気で読んで穴を突く場**という性質は同じ —— だから本ドシエは両方に使える。ただし `license-discuss` では「承認してくれ」ではなく「**この instrument は要るのか**」を問う姿勢が正しい。したがって必要なのは *弁明* ではなく **「その指摘は正しい / 正しくない、根拠はこれ」を短く返せる準備**である。

本書は次の形で並べてある。

- **想定される指摘**（日本語・一行）
- **答えの材料になる英文**（引用ブロック・**AI が書いたもので、写して送らない** —— B14・ゲート 0）
- **なぜこう答えるか**（日本語・回答の裏にある判断）

英文で書いてあるのは、リストの言語が英語だからである。**返信はオーナーが自分の言葉で書き、ここの英文は写さない**（B14・ゲート 0。**2026-11-24 訂正**: 旧文は「そのまま貼れる形」「読んでから貼ること」で、2026-09-09 の moderator 通知の後も残っていた）。 議論の流れによっては「答えない」「認める」ほうが正しい場面がある（§5 参照）。

### 3 つの原則

1. **認めるべき指摘は即座に認める。** この種のリストで最も心証を損なうのは、弱点を指摘されたときに言い繕うことである。本ドシエには「認める」と書いた項目が実際にある（§4）。
2. **本文は凍結中なので、その場で直さない。** 妥当な指摘を受けたときの正しい返答は「その指摘は正しい。次版でこう直す」であり（**2026-09-28 訂正**: 1.1 は 2026-09-17 に確定・凍結済みなので、いま直す先は次版である。旧文は「1.1」を名指ししたまま残っていた。**2026-10-17 追記**: 1.2 も確定したので、いまの作業場は `ACD-1.3-DRAFT.txt`。**2026-10-29 追記**: 1.3 も 2026-10-25 に確定したので、いまの作業場は `ACD-1.4-DRAFT.txt`。**2026-11-23 追記**: 1.4 も 2026-11-23 に確定したので、いまの作業場は `ACD-1.5-DRAFT.txt`。**2026-12-04 追記**: 1.5 も 2026-12-04 に確定したので、いまの作業場は `ACD-1.6-DRAFT.txt`。**2026-12-25 追記**: 1.6 も 2026-12-25 に確定したので、いまの作業場は `ACD-1.7-DRAFT.txt`。版が動くたびにここが古くなるので、以後は `LICENSES/README.md` の「次版の草案」行と Check 468k が権威）、審査中に差し替えることではない。審査側が見ているテキストと公開されているテキストが食い違うのが最悪である。
3. **保証しない。** 「承認されるはずだ」と述べない。求めているのはレビュー結果であって同意ではない。

---

## 1. 前提の確認 —— この提出が何であって何でないか

| | 実態 |
|---|---|
| 出したもの | OSI **`license-discuss`** への投稿（一般的な議論リスト・意見を聞くこと） |
| 出していないもの | **`license-review`（承認申請の窓口）** / SPDX License List への収録申請。**承認の手続きはまだ何も始めていない** |
| SPDX を見送った理由 | [SPDX の収録指針（2026 年 10 月版）](https://github.com/spdx/license-list-XML/blob/main/DOCS/license-inclusion-principles.md) は、1 件又は少数でも重要なプロジェクトでの利用を評価する一方、起草者だけの利用（*only by the license drafter*）は substantial use に当たらないと明記する（`rounds/2026-11-07-spdx-license-inclusion-guidelines-snapshot.txt` 54〜56 行・meta Q32c-2・`against.md` #296）。現在の実績は、どの版についても起草者である自分の本リポジトリだけで（出す版 1.4 はいま 0 件・A2）、この基準を満たしていない。**満たしていないものを出さない**のが誠実である（議題 52 で原則は変えないと決めた）。件数が 1 であること自体は失格の基準ではない |
| いま欲しいもの | 起草では解消できない論点（dedication 型の是非・§12 の各国法での効き方・§8.4 の射程）について、**第三者の目による判断** |

**この区別は最初の投稿で明示したほうがよい。** 「approval を求めているのか discussion を求めているのか」はリストで頻繁に確認される点であり、先に述べておくと以後のやり取りが噛み合う。

> **English reference material (the owner writes the opening in their own words):**
>
> What was asked for, in the post of 2026-08-26 on license-discuss, is discussion and criticism of
> ACD-1.0, not approval. No version has been submitted to license-review: whether this instrument
> should exist at all is better found out before anyone is asked to approve it. No version has been
> submitted to the SPDX License List either. Its October 2026 guidelines exclude drafter-only use
> from substantial use, and only the steward's own repository has applied any version. That
> repository now applies ACD-1.6, so ACD-1.4, the version to be submitted, has no user today. One
> significant project can otherwise qualify, so the count alone is not the reason. To be told that
> the instrument is unnecessary, or that a particular section does not work, is worth more than a
> listing on the strength of nobody having read it closely.

**2026-12-26 訂正**: 旧文は *"this text currently has only my own project as a user"* と書いていた。2026-08 の 1.0 では真だったが、いまの出す版 1.4 の使用者は 0 件で、同じ冊の A2 と逆だった。AI の書いた一人称も、事実の文へ替えた（議題 30）。

---

## 2. 最重要の 3 問（ここで負けたら他は読まれない）

### Q1. なぜ新しいライセンスが要るのか（license proliferation）

> **English:**
>
> The short answer is one combination that I have not found in any approved licence:
> a patent licence that reaches models and outputs, with no condition on the person
> who receives the Work, and with no way for the licensor to end it.
>
> **What differs.** ACD-1.4 Section 8.4 licenses the Dedicator's patents for
> Computational Use of the Work and for the models, outputs and other data that
> result from it. It reaches a claim only where the feature that infringes results, in
> whole or in part, from the content of the Work. Section 10.1 puts no condition on
> You in respect of the Work, other than in Your capacity as a Dedicator. Under Section 8.2
> the Dedicator cannot end the patent licence, under the Dedication, on any ground.
>
> **How it was checked.** Against 149 texts ([comparison corpus](ACD-1.0.gap-measurements.md)):
> the 141 that SPDX marks as OSI-approved and eight more that are listed only on OSI's
> page. Three impose no condition on the licensee (0BSD, MIT-0 and the Unlicense), and
> none of the three uses the word "patent". Seven extend a patent grant beyond the
> work itself (four) or keep it to the work with looser limits (three), and all seven
> carry a condition. Five of the eight were read through a
> tool, not as files. A different reading of a comparator could change the conclusion.
>
> **What I do not claim.** That existing licences forbid training. "Deal in the Software
> without restriction" may well cover it. Sections 6.1, 7 and 9 (training and data
> mining, database rights, machine-generated material) state expressly what a broad
> permission may already give, so I do not count them as reasons for a new licence.
>
> **What comes nearest.** UPL-1.0, BlueOak-1.0.0 and BSD-2-Clause-Patent grant patents and
> ask for a notice; for training alone, BlueOak's grant can be wider than this one.
> CERN-OHL-P-2.0 licenses patents for Products, which can be read to include a trained
> model, on conditions. And someone could publish a separate patent promise beside 0BSD and
> reach much the same effect. What this adds there is one text that can be reviewed
> once, not a legal effect that could not be had otherwise.
>
> Whether that is enough is for the committee to judge. If one approved licence gives the
> same combination, with the same scope and limits, I will use it and withdraw this.

**⚠ 2026-12-25 に英語の答えを、測定で立つ gap へ書き直した。** 旧文は理由を 3 つ（§6 の学習・TDM の明示、§8 の特許、§9 の機械生成物）挙げ、*"two of them are not available at all"* と答えていた。だが 2026-11-04 の測定（[`gap-measurements.md` §1.134](ACD-1.0.gap-measurements.md)）は §6.1・§7・§9 を**独自性の根拠から除外**していて、提出の材料（`ACD-1.0.submission.md` §B.0 の 4・§E.2）・入口（`REVIEWERS.md`）・撤回の条件（meta Q20）はどれも「根拠にしない」と書く。いちばん先に問われる問いの答えだけが、自分たちの提出文と逆のことを言っていた。§1.134 が旧文を「1.0 の記録として残す」としたのは 1.0 の提出パケットと並べてのことで、この冊のほかの答え（Q2・§6 など）はその後 1.4 の語へ直っている。旧文は git の履歴に在る。**逆側**: (1) 理由が 3 つから 1 つに減り、答えは細く見える。その 1 つも、別の特許の約束を 0BSD に添えれば近い効果に届く（`against-2.md` #276 の (e)・`gap-measurements.md` §1.133 の H1-f と §1.135 の 4）—— Landley 氏は別の提出にそう言って反対した。伏せて指されるより先に言う方を採った。(2) §6.2・§6.3（留保をしない）と §12（人格権）には限定つきの差が残る（§1.134 の表）が、答えには入れていない。前者は受け手が例外に依る場面か許諾が無効とされた場面でしか効かず、後者は不行使の約束の有効性が解釈に依る。聞かれたら表のとおりに答える。(3) `license-discuss` に出した 1.0 について聞かれたら、投稿の理由は旧文と同じ 3 つだったと認める（`rounds/2026-08-26-license-discuss-sent.txt`）。

**なぜこう答えるか**: proliferation の指摘に対する唯一有効な返しは「**既存で埋まらない具体的な穴**を挙げること」であり、「私のプロジェクトに合うから」は答えにならない。そして最後の一文（既存で埋まるなら撤回する）は形式的な謙遜ではなく、**実際にそうすべき**である。撤回できると言える提出者は、そう言えない提出者より真剣に読まれる。

**Q. 公開した時点で、後からの特許は新規性を失う。なら、特許の許諾（1.4 §8）は要らないのではないか。**（2026-12-26 追加）

> **English (ACD-1.4):**
>
> Publication does part of this work, and for many Dedicators it does more of it than Section 8.
> Section 8 binds only the Dedicator and those Section 2.8 names. A publication counts against
> anyone who files later, strangers included. For a Dedicator who holds no patent and has none
> pending, Section 8 adds little today.
>
> But the two answer different questions. Publication bears on whether a later claim is valid.
> Section 8 gives permission under a claim that exists. A claim of the Dedicator can exist
> although the Work was published:
>
> - **It was filed first.** The tests look at what was public [*"before the effective filing date"*](rounds/2026-12-26-us-35-usc-102-282-epc-54-publication-novelty-snapshot.txt#L17-L17)
>   (35 U.S.C. 102(a)(1)) or [*"before the date of filing"*](rounds/2026-12-26-us-35-usc-102-282-epc-54-publication-novelty-snapshot.txt#L32-L32) (European Patent
>   Convention, Article 54(2)). Publishing the Work later does not touch an earlier filing.
> - **It was filed soon after, in the United States.** An inventor's own disclosure [*"made 1 year or less before the effective filing date"*](rounds/2026-12-26-us-35-usc-102-282-epc-54-publication-novelty-snapshot.txt#L18-L18)
>   is not prior art (102(b)(1)(A)).
> - **It was bought.** The Dedicator can acquire a patent that someone else filed earlier.
>
> Section 8.1 covers a claim in any of the three cases if the Dedicator owns or controls it *"now or in
> future"*, where the infringement is caused by subject matter contained in the Work. It does not reach a
> patent that issues to someone else because the Dedicator assigned the application before grant (erratum E106). Even where publication should defeat a claim, a United States patent is [*"presumed valid"*](rounds/2026-12-26-us-35-usc-102-282-epc-54-publication-novelty-snapshot.txt#L24-L24)
> and the burden is on the party who says otherwise (35 U.S.C. 282(a)). A licensee does not have
> to win that argument.
>
> A related point came up when BSD+Patent was reviewed: does the grant include patents that come
> later? Nigel Tzeng asked whether wording that covers patents acquired later could be added. Then,
> writing *"As a layperson"*, they thought their case [*"not as likely"*](rounds/2016-01-license-review-bsd-plus-patent-approval-observed-8of10.txt#L36-L36), because most
> countries have no grace period, but still useful [*"when patents are acquired at a later time"*](rounds/2016-01-license-review-bsd-plus-patent-approval-observed-8of10.txt#L38-L39).
> The text its submitter sent in 2017 says [*"already acquired or hereafter acquired"*](rounds/2017-03-license-review-bsd-patent-smith-brackets-removed-hereafter-acquired-observed.txt#L37-L37), and that licence was approved.
>
> **What may fall outside both.** A later claim to something the Work does not contain, and that does not
> result from its content, is outside Section 8, and publishing the Work may not defeat it either. And we know of no case in which ACD's
> patent grant has yet mattered to anyone.

**なぜこう答えるか**: 「公開で足りる」は、特許を持たない献呈者については大筋で正しい。先に認めてから、公開が防ぐのは**後の出願の有効性**で、第 8 条が与えるのは**在る請求項の下での許し**だと分ける。同じ疑いは別の形でも出ている —— David Woolley 氏は 2015-01-07 に、公有に置いて特許も許したいという人へ [*"If you didn't want patent rights, why did you patent it in the first"*](rounds/2015-01-license-discuss-pd-customized-woolley-no-pd-licence-observed.txt#L28-L28) *"place?"* と尋ね、すぐ後で、特許の方が公開より先行技術として確かかもしれない、と自分で理由を 1 つ挙げた。

**逆側**: (1) 3 つの場面のどれにも、ACD での実例は無い（[`against-2.md`](ACD-1.0.against-2.md) #284）。(2) 2 つ目は米国の、公開から 1 年の間だけの話で狭い。(3) Tzeng 氏は参加者で決める側ではなく、語を足したのは提出者である。承認の条件だったとは記録に無い（[`review-readings-8.md`](ACD-1.0.review-readings-8.md) §1.525）。(4) *"now or in future"* の広さは、特許を持つ採用者の費用でもある（`against.md` #16）。(5) 会社の合併で特許を得た場合にどこまで届くかは割れている（[errata E112](ACD-1.0.errata-2.md)）。(6) 条文は取得の道具を通した片で、米国の 2 条は公式の頁ではない。欧州特許条約 55 条（公開しても新規性を失わない例外）と日本の特許法 30 条は読んでいない。我々の読みで、法律家は見ていない。

### Q2. CC0 は撤回された。なぜこれは違うのか

> **English:**
>
> CC0 was withdrawn from this list by Creative Commons in 2012. As I read the
> archive, the objection that mattered was not "dedications are bad" in the
> abstract but a concrete one: CC0 Section 4(a) states that no patent rights are
> waived, abandoned, surrendered, licensed or otherwise affected. [CC0 §4(a)](https://creativecommons.org/publicdomain/zero/1.0/legalcode.en) gives express notice of the exclusion. An instrument
> that hands over copyright while expressly preserving patents can still leave a
> user worse off than a permissive licence that carries a patent grant — not
> because the user lacks notice, but because the instrument gives no patent
> permission. The practical question is whether a recipient has patent permission from some other source for the act it wants to perform.
>
> ACD-1.4 takes the other course. Section 8.1 grants a patent licence to make, use,
> sell and otherwise practise or transfer the Work or anything derived from it.
> Section 8.4 grants one for Computational Use of the Work and for the models,
> outputs and other data that result from it. Section 8.2 attaches no condition to
> either and lets the Dedicator end neither under the Dedication. Section 8.3 then
> says that nothing in the Dedication, "as to those acts, reserves, preserves, or
> leaves unaffected any patent claim they reach".
>
> **It is not a surrender of every patent, and I would rather say so than have it
> found.** The licences reach claims the Dedicator owns or controls (Section 8.5),
> only as to the acts described, and only where the infringement is caused by
> subject matter contained in the Work as made available by the Dedicator
> (Section 8.1) or, for Computational Use and what results from it, where the
> feature that infringes results, in whole or in part, from the content of the Work;
> a feature the Work teaches or embodies is taken to do so (Section 8.4). A claim
> outside those limits stays with the Dedicator. What differs
> from CC0 is that a patent permission for the Work is on the page, not that no
> patent right is left.
>
> Two readings would make Section 8.1 narrower than intended, and the errata record
> both: that the licence follows only copies received from the Dedicator (E89), and
> that it misses a contributor's claim infringed only once the contribution is
> combined with the project (E95). ACD-1.4 is a fixed text, so they can be disclosed
> there and corrected only in a later version.
>
> If the committee's position is that the *form* is the problem regardless of
> the patent point, I would like to hear that stated, because it is decisive for
> whether this text should exist at all.

**2026-11-07 に足した**: 審査本体と意向調査（13 対 8・−1 は全員が特許を理由に含める）の読みは [`review-precedents.md` §1.138](ACD-1.0.review-precedents.md)、この答えへの逆風は #288 と #290 にある。

**⚠ 2026-12-24 に英語の答えの特許の段を、出す版 ACD-1.4 の語へ当て直した。** 旧文は 1.0 の §8.3 *"reserves, preserves, or leaves unaffected any patent right of the Dedicator in respect of the Work"* を引き、特許は何も留保しないと答えていた。1.4 の §8.3 は §8.1・§8.4 の行為と、それらが及ぶ請求項に限る（T71・T99・errata E85）ので、1.4 を開いた審査者には、答えが本文より広く見える。CC0 で争われたのは特許の書き方そのものだったので、ここで言い過ぎると費用が大きい。**逆側**: (1) 答えは弱くなる。1.0 の「何も留保しない」と違い、1.4 は枠の外の請求項が残ると第 1 文で述べる —— 2012 年の「特許の除外は利用者に危険を知らせる」という反論（[`comparison.md` §1.4](ACD-1.0.comparison.md)）に、同じ形で当てられうる。違いは、CC0 §4(a) が作品そのものの特許を許さないのに対し、1.4 は許したうえで枠を述べることである。(2) E89・E95 を自分から挙げると、審査者の目をそこへ向ける。それでも挙げるのは、特許を読む審査者が最初に開く条で、委員が別の提出で退けた形だからである（Chestek 氏 2025-10-23・10-26）。`license-discuss` に出した 1.0 について聞かれたら、§8.3 は旧文の語のとおりである。

**なぜこう答えるか**: CC0 の件は**必ず**出る。ここで「CC0 とは違う」と抽象的に言うと相手にされない。**撤回の実際の争点（§4(a) の特許除外）を正確に述べ、自分の §8 がその一点への回答であること**を示すのが唯一の筋である。そして最後の一文で「形式自体が問題なら、それを言ってほしい」と**負けを引き受ける用意**を見せる。これは §7 の弱点 4「公有化型は歴史的に難しい」に対する正面からの姿勢である。

### Q3. 献呈（dedication）は「ライセンス」なのか。OSI が扱う対象か

> **English (reference material; the owner answers in their own words):**
>
> It is both, and the licence is on the page in its own words. ACD-1.4 Section 4.1: "The Dedicator
> grants You a worldwide, royalty-free, non-exclusive, irrevocable, perpetual, sublicensable, and
> transferable licence to exercise all Covered Rights in the Work for any purpose whatsoever."
> Section 4.4 says that this licence is granted "independently of Section 3, and not as a fallback for
> it: it is granted whether or not Section 3 is effective". Section 8 grants the patent licence
> separately. Nobody has to decide whether the dedication worked before relying on the licence.
>
> That matters because OSI has said a dedication by itself is not enough. The Committee's 2020
> recommendation on the Unlicense says that a dedication, "taken alone, would not be approved as an
> open source license", "but it also has wording commonly used for license grants"
> ([the notice](https://lists.opensource.org/pipermail/license-review_lists.opensource.org/2020-June/004890.html)).
> It recommended approval after the lawyers who commented, US and non-US, agreed that the text would
> most likely be interpreted as a license. No lawyer has reviewed ACD-1.4. What it offers instead is
> that its words do not have to be interpreted into a grant: they say "grants You" and "licence".
>
> **The hardest form of the question is OSI's own.** Its FAQ says: ["To be subject to a license, a work
> must still be in copyright."](rounds/2026-11-06-osi-faq-public-domain-cc0-snapshot.txt#L7) So where
> Section 3 does take effect, what is left for Section 4 to license? For the copyright surrendered,
> nothing: there the recipient is free because no right is held against them. The licence does its work
> where the surrender is not effective, or is later found not to be, and the text does not ask the
> recipient which case they are in. Several parts still have work to do there, because the surrender
> does not touch what they are about: the patent licence (Section 8); the waiver, covenant and consent
> as to Moral Rights, which are not Covered Rights (Section 12); the promise not to bring other claims
> over a permitted use (Section 5.1); the promise and the authorisation as to technological measures
> (Section 5.2); and the disclaimer and limit of liability (Sections 13 and 14). The last is
> the least certain, and the next paragraph takes it alone. The Unlicense also puts a dedication before the words of a licence, and was approved.
> In that review Pamela Chestek posted, with permission, the view of Till Jaeger, a German lawyer, who
> wrote that in German law ["it is the prevailing opinion that even without such license language a
> public domain dedication needs to be interpreted as a license without license conditions (but moral
> rights still
> apply)."](rounds/2004-to-2026-license-lists-rule-census-cited-observed-1of6.txt#L549-L551) That is
> one lawyer, on one country, about another text.
>
> **Does the disclaimer hold against someone who needs no licence?** The same FAQ says that
> ["we don’t know how or whether the author would be protected from liability for software released
> into the public domain in various jurisdictions"](rounds/2026-11-06-osi-faq-public-domain-cc0-snapshot.txt#L7).
> The question was argued on `license-discuss` in August 2016, when a US Army laboratory said its code
> had no US copyright and its lawyers feared that a disclaimer would fall with the copyright. Three
> lawyers doubted that. McCoy Smith wrote of CC0:
> ["I believe that to be an effective waiver of liability, despite the fact that there is not copyright
> rights being conveyed."](rounds/2016-08-to-2017-03-license-discuss-arl-osl-cited-observed-1of2.txt#L23-L23)
> Richard Fontana answered that ["CC0 is evidence that some lawyers have thought
> otherwise"](rounds/2016-08-to-2017-03-license-discuss-arl-osl-cited-observed-1of2.txt#L66-L67)
> than the laboratory. Lawrence Rosen wrote that a disclaimer ["even for the public domain portion of a
> work, within the limitations of the law -- can still be effective in a FOSS
> license."](rounds/2016-08-to-2017-03-license-discuss-arl-osl-cited-observed-1of2.txt#L91-L91)
> None of them cited a judgment, and Smith added that they could not say so with certainty. Against them,
> Russell Nelson, who then handled licence approval, had written in 2002, reporting what "various legal
> scholars" had told them, that a licence that is not a contract cannot make a recipient give up warranty
> rights: ["Only a contract can do that."](rounds/2002-08-license-discuss-legal-soundness-observed.txt#L58-L61)
> They concluded that, as the law stood, ["a warranty disclaimer needs
> agreement."](rounds/2002-08-license-discuss-legal-soundness-observed.txt#L62-L63)
> Rosen's reason was that handing over software is a contractual act; ACD-1.4 asks for no act of
> acceptance (Section 2.3), so that reason helps it less. ACD-1.4 therefore states the disclaimer
> whether or not a right is left, and we do not say that a court would apply it. If it does not hold,
> the Dedicator bears the cost: the licences in Sections 4 and 8 do not depend on Sections 13 and 14.
>
> **"You can't have it both ways."** Pamela Chestek
> [wrote that in 2025](rounds/2025-10-license-discuss-puwl-chestek-chatgpt-statement-observed.txt#L26-L27)
> about a text that released all rights and yet kept terms on false claims of authorship, unlawful use
> and liability, and ended its permission when a recipient brought or threatened a patent suit. They
> read all four as rights retained, [*"contrary to the statement that"*](rounds/2025-10-license-discuss-puwl-chestek-chatgpt-statement-observed.txt#L53)
> the author releases all rights. ACD-1.4 invites the same test, because the notice that Section 16.1
> suggests says "No rights in this work are reserved". Two of the four are here in some form: false
> claims, and a disclaimer of warranty with a limit of liability (Sections 13 and 14). Two are not. The
> text says nothing about unlawful use, and no permission terminates under it (Section 10.4), because
> it places no condition on a recipient in respect of the Work, other than as a Dedicator (Section 10.1).
>
> This is what we find the text keeping back, or not giving. There may be more:
>
> - **Kept by the Dedicator, in respect of the Work.** Patent claims that Section 8 does not reach; the claim against a false statement that the Dedicator wrote, endorsed, approved or sponsored a work, or is associated with it (Sections 5.1 and 11.3, and Section 12.5, which says that this interest "survives"); and a payment You agreed to make for a copy, or for a service that is not permission to use the Work (Section 5.1).
> - **Kept by the Dedicator, in something else.** Trademarks and names (Section 11.1); and, by the last paragraph of Section 5.2, its other material, with the terms and measures on that material and on a service through which it runs the Work for others without providing a copy. A copy of the Work inside that material stays the Work, and Section 5 still protects what may be done with that copy.
> - **Not licensed, but promised against.** The Dedicator's own rights of privacy, publicity and personality (Section 11.4 grants none; Section 5.2(d) promises not to assert them over a permitted use, false statements excepted). Moral Rights are waived where the law permits, with a promise and a consent beside the waiver (Sections 12.1 and 12.2).
> - **Not given.** Permission under data protection law, and anything under the rights of other people (Sections 2.7 and 11.4).
> - **About the document, not the Work.** The name and the identifier of the text itself, for modified versions of it and, on two conditions, for translations and re-encodings (Sections 16.4 and 10.5).
>
> So on the first group the answer to them is yes, something is kept, and "nothing is reserved" would be
> the wrong thing to say about the whole text. The notice itself names trademarks, names, privacy,
> publicity, personality and data protection as not granted; it does not name the limits of the patent
> licence or Section 12.5. As we read it, none of these is a condition on using the Work: a person who makes a false
> claim of authorship can be answered for the claim, and keeps every permission (Sections 10.4 and 11.3).
> Whether that answers them is for them to say.
>
> If the Committee would rather read only the licence, the text allows it. Section 2.4 makes Sections 3
> to 6 independent, so Section 4 can be evaluated by itself, with Section 8 for patents. Creative
> Commons asked for the same treatment of CC0, ["requesting that the OSI evaluate the public license
> fallback section"](rounds/2026-11-06-osi-faq-public-domain-cc0-snapshot.txt#L7); the FAQ
> gives the patent clause, not that request, as the most serious concern. The request did not end in
> approval: the same FAQ says that the Committee "was unable to reach consensus that it should be
> approved, and Creative Commons eventually withdrew the application".

**なぜこう答えるか**: この問いに負けると、ほかの答えは読まれない。答えは「両方であり、許諾は許諾の語で書いてある」の 1 つに絞り、OSI が自分で書いた 2 つの文（2020 年の委員会の推薦と、いまの FAQ）を先に出す。「dedication は各国法で効かないことがある」は**正しい指摘**なので否定しない。独立して書くことと、法域で有効な許諾が成立することは別で、§4 だけを評価するという読みも、その効力を先に保証しない。

**2026-12-25 訂正（この答えの英文）**: 旧文は (1) *"ACD-1.0 states three independent routes"* と始まり、出す版 1.4 の語を 1 か所の括弧にだけ置いていた。(2) OSI 自身がこの問いに書いた文を 1 つも挙げていなかった —— 委員会の推薦の *taken alone* と Chestek 氏の問いは、ほかの冊（[`submission-reference.md`](ACD-1.0.submission-reference.md) §1・反論の地図 O10・O37）に在って、最初に開かれるこの答えに無かった。FAQ の *must still be in copyright* は写しにだけ在り、どの冊も引いていなかった（反論の地図 O36 は同じ FAQ の別の文を引く）。(3) *"I would accept it"* は、AI が書いた steward の約束だった（議題 30）。本文がその読みを許すという事実の文へ替えた。

**2026-12-29 訂正（「両取りはできない」への段・issue 21948）**: 旧文は、本文が止まる所として 11.1・11.3 と 12.5・第 8 条の外の特許の 3 つを挙げ、「どこで止まるかを本文が述べる」と書いていた。1.4 は §11.4（プライバシー・パブリシティ・人格・データ保護と、他人の権利）、§5.1 の支払いの除外、§5.2 の末の段（献呈者のほかの素材と、写しを渡さない役務）でも止まる。手放すと言いながら残している、というのが Chestek 氏の指摘なので、数え落としはいちばん悪い形で効く。見つけた物を 5 つの組に分けて並べ、残す物が在ると先に認めた。OSD 1 と 3 の *"any terms You choose"* にも、§4.5 の最後の文の限りを足した。**逆側**: (1) 並べると、残す物が多く見える。(2) §16.1 の通知の文と第 1 の組の食い違いを自分から言うことになる（通知は特許の枠と §12.5 を名指さない）。(3) 「嘘の著作者表示をしても許しは残る」は §10.4 と §11.3 からの我々の読みで、法律家は見ていない。

**逆側**:

- **効いた所では、許諾の対象が無い。** 上の英文はこれを自分から認める。FAQ の同じ段は、公有は許諾でないので OSI の審査を通りようがないと述べる。§3 が効く法域だけを見る審査者には、1.4 は「許諾の対象が残らない文書」に見える。Unlicense の承認は同じ形が通った記録だが、委員会の推薦がこの点を論じたかは確かめていない。
- **免責は文に残るが、公有になった作品の受け手を縛るかは確立していない。** **2026-12-25 訂正**: 旧文は「我々は確かめていない」とだけ書いていた（議題 180・ドシエ）。同じ問いは `license-discuss` 2016-08 で論じられ、写しも読みもドシエに在った（[`reviewer-positions.md`](ACD-1.0.reviewer-positions.md) の Smith 氏 2016-08-16 の行・[`review-readings-9.md`](ACD-1.0.review-readings-9.md) の Smith 氏 2016-08-17 の項）のに、この答えが引いていなかった。上の英文に置いた。**有利な側**: 3 人とも、著作権の許諾が無ければ免責も落ちるという前提を疑った。Smith 氏は翌日、公有の素材に免責を付けている米国司法省のサイトを [*"a pretty concrete example"*](rounds/2016-08-license-discuss-arl-osl-smith-doj-disclaimer-observed.txt#L30-L30) に挙げた。**限り**: (1) 判決は 1 つも挙がっていない。行政の慣行と弁護士の見方である。(2) 3 人が見ていたのは CC0・Apache-2.0 と米国の話で、ACD ではない。(3) Fontana 氏は 2017-03-01 に、CC0 に [*"limitation of liability provision"*](rounds/2016-08-to-2017-03-license-discuss-arl-osl-cited-observed-1of2.txt#L504-L504) は見当たらないと書いた。Smith 氏の言う *waiver of liability* は、1.4 で言えば §13 の側に近く、§14 まで支えるとは読めない。(4) 契約でなければ保証の権利を手放させられないという側（Nelson 氏 2002・不利な事実 #321）は残る。氏は自分の読みでなく、法律の研究者から聞いた話として書いている。結びの *"a warranty disclaimer needs agreement"* は、受諾を求めない 1.4 にまっすぐ当たる。FAQ が「分からない」と書く点を、1.4 が埋めたとは言えない。
- **初めから権利が無い素材では、もう 1 つ手前の問いが在る。** 上の 2016 年の素材は、放棄した物でなく、米国で初めから権利の無い物だった。1.4 の §1.4 は Dedicator を *"to the extent that person or entity holds or may hold"* 権利と書くので、権利が何も無ければ適用者は Dedicator でなく、§13 と §14 が誰も守らない、と読まれうる（正誤表 E93・1.5 で閉じた）。*may hold* の語が大半に答えるが、上の英文の「免責を述べている」は、この読みが立たないことを前提にしている。
- **Jaeger 氏の見解は 1 国・1 人のもので、Unlicense について書かれている。** 氏は ACD を読んでいない。人格権は残る、とも書いている（採掘）。
- **Unlicense との差は不利な側にもある。** あちらは広く使われた後の legacy の申請で、法律家の意見が付き、推薦は Special Purpose の分類だった（`submission-reference.md` §1 の 4 つの差）。1.4 はどれも借りられない。
- **Chestek 氏の問いは条件だけの話ではない。** 並べて書くこと自体への問いで、条件が無いことは半分の答えである。§12.5 は受け手への条件ではないが、Dedicator の利益を実際に残す（[`comparison.md`](ACD-1.0.comparison.md) §1.7）。
- **CC0 の前例は、許諾の部分だけを見てもらっても合意に至らなかった前例でもある。** FAQ が最も重い懸念と書くのは §4(a) の特許の除外で、ほかの懸念が無かったとは書いていない。
- FAQ は承認済みのライセンスを勧める（*"rather than try to waive copyright altogether"*・O36）。§3 はその勧めに反する側に在る。

**出す版を 1.7 か 1.8 へ替える日**: 条番号と語を当て直す。1.5 と 1.6 では §3 → §2.1、§4 → §2.2、§5 → §2.5、§8 → §2.3 に当たる（`CLAUSE-MAP-1.4-1.5.tsv`）。

**2026-11-28 に足した**: 献呈に法定の手続がない法域が、2026-11-28 の調査（別の AI「Muse」の PR 4324）でさらに 3 つ増えた。英国・中国・韓国である。いずれでも、§3 の成否を条件とせず §4・§5 の道を本文に置くという構造は同じである。それぞれの法域で許諾・約束が有効に成立するかは別の確認を要し、以下で「独立」「置く」と述べるのはその構造の説明であって、各法域での成立や法的効力を確認済みという意味ではない。

- **英国**: CDPA 1988 s.90(1) は著作権の移転を *"by assignment, by testamentary disposition or by operation of law, as personal or moveable property"* と列挙するだけで、「放棄」は無い。英国法は著作権の放棄の手続を定めておらず、米国の Compendium §2311 のような記録の仕組みも無い。§3.1 の surrender が assignment と読まれれば s.90(3)（*"An assignment of copyright is not effective unless it is in writing signed by or on behalf of the assignor."*）が署名のある書面を求めるが、譲受人のいない譲渡が assignment かは未検証である。いずれにせよ §3 の有効性は英国では確立していない。本文は受け手への §4.1 の許諾と §5 の誓約を置くが、それらの成立・効力は個別に確かめる必要がある。s.92(1) は *"exclusive licence"* を *"a licence in writing signed by or on behalf of the copyright owner authorising the licensee to the exclusion of all other persons"* と定義する条で、書面＋署名は独占的許諾の定義の一部である。非独占の許諾には方式を要しない。s.90(4) は許諾を承継人に拘束するが、許諾の現実または擬制の notice なく善意で有償で買い受けた買主と、その買主から権原を得た者を除く。問われるのは買主が許諾を知っていたかで、許諾取得者の notice ではない（17 U.S.C. §205(e)(2) の譲渡についての notice とは向きが逆である）。署名のある適用通知（`ADOPTING.md` が案内する任意の手順）は、§3.1 が譲渡と読まれた場合の s.90(3) と、人格権の放棄の s.87(2) にも届きうる。
- **英国（s.90(4) の擬制通知の範囲・2026-12-01 追記・別の AI「Muse」の PR 5939 の読み）**: 上の s.90(4) の「擬制の notice」は、公開しただけでは生じない、と Muse は書く。根拠として挙げるのは、英国には著作権の登録制度が無いこと（gov.uk の IPO 案内: *“There is not a register of copyright works in the UK.”*）—— 登録簿を調べれば分かったという型の擬制通知の経路は存在せず、擬制通知は衡平法の一般法理（その取引で合理的にすべき調査・検査をしていれば知り得たこと）で判断される —— と、土地の事案 *Hunt v Luck* [1902] 1 Ch 428 のヘッドノート（占有は占有者本人の権利についてのみ擬制通知を与え、貸主の権原・権利には及ばず、照会義務も占有者自身の占有と利益に限る。擬制通知の定義として引かれる Farwell J の文言の出典は控訴院判決ではなく一審 [1901] 1 Ch 45）である。**我々は照合していない**: gov.uk の案内も判例（vLex ほかの転載）も、URL は PR に無く、写しは `rounds/` に無い。*Hunt v Luck* の意見本文は未回収で、Muse が読んだのはヘッドノートまでである。この読みに従えば、ACD の表示が買主に擬制通知を与えるかは、表示が著作物・配布物に伴い、買主の通常の検査で行き当たるかが事実上の分かれ目になる。**確立していないこと**: s.90(4) の下で公開されたライセンス表示と擬制通知の関係を判断した英国の判例は見つかっていない。*Hunt v Luck* は土地の事案で、無体財産への類推の強さには議論の余地がある。「公開した＝擬制通知がある」とは書かない。
- **中国**: 著作権の放棄を認める法定の手続はない（Greenleaf & Li, *China's Copyright Public Domain: A Comparison with Australia* (2017) 27(3) AIPJ 147, §2.6——ただし事実上生じうるとされる。Muse の PR 4324 が引く論文で、我々は読んでいない）。§4・§5 は本文上 §3 から独立だが、この法域で実際に効くかを確認したものではない。
- **韓国（2026-11-30 訂正）**: 49 条は、相続人のない**著作財産権者**の死亡、または著作財産権者である法人・団体の解散により、その権利が民法等の規定に従って国家に帰属する場合の消滅を定める（条文が列挙するのはこの 2 号）。旧説明は主体を「著作者」に狭め、39 条 (1) の保護期間（著作者の生存中と死後 70 年）の満了による消滅を落としていた。48 条 (3) は共同著作物の著作財産権者が自分の持分を放棄できると定めるが、放棄した持分は他の著作財産権者に持分の比率で配分される —— 共有者間の放棄であって公衆への献呈ではなく、献呈の有効性の根拠とまでは読めない（`rounds/2026-11-30-kr-extinction-abandonment-scope-snapshot.txt`・韓国語の片で、バイト単位の写しではない）。一方的な表示による放棄の経路は条文にない。135 条の「寄贈」（財産権等の権利者はその権利を文化体育観光部長官に寄贈できる）は別経路で、相手が長官で指定団体の管理が入るため、公衆への献呈の代替にはならない。さらに 135 条 (3) は、指定団体が寄贈された著作物等を営利目的で、または権利者の意思に反して利用してはならないと定める（Korea Copyright Commission の英訳・公式の本文ではない・`rounds/2026-11-30-kr-copyright-act-135-donation-snapshot.txt`）。寄贈が ACD の無償・無条件の献呈とは別物であることは、(3) の限定からも分かる。§4・§5 の本文上の独立性だけから、この法域での効力を保証することはできない。

取得の範囲も区別する——従来の 49 条の説明は、Muse の PR 4324 が読んだという 2017 年版の英訳（WIPO Lex）に依存していた。また PR 4746 には Act No. 21336 of February 10, 2026（2026-08-11 施行）の WIPO Lex KR348 を現行法として参照した記録があったが、我々はその資料を読んでいなかった。今回は 2026-11-30 に韓国国家法令情報センターで、**2026-10-29 施行の法律第 21595 号（2026-04-28）**の 39 条 (1)・48 条 (3)・49 条を韓国語で確認した（search_service 経由の片で、バイト単位の写しではない）。39 条・48 条は条文頁を直接取得し、49 条は公式頁の検索索引本文を読んだ。上の日本語はその要約で、公式訳ではない。135 条の根拠は引き続き 2026-11-30 に読んだ Korea Copyright Commission の英訳（訳の時点の記載は無い）で、今回の原文確認の対象には含めていない。中国の根拠は上記の 2017 年の論文で（我々は読んでいない）、根拠法は 2010 年改正の著作権法である。韓国で一方的な公衆への放棄の表示を裁判所がどう扱うか、判例は未確認である。1.5 と 1.6 では §3→§2.1、§4→§2.2、§5→§2.5 に当たる。

---

## 3. Open Source Definition 逐条

OSD への適合は提出者が**自分から**述べるべきものである。以下は 10 条それぞれについて、根拠条項を指した形。

> **English reference material for an OSD walkthrough (not text to paste):**
>
> **1. Free redistribution.** The licence in Section 4.1 is worldwide,
> royalty-free, non-exclusive and irrevocable, and Section 4.3 attaches no
> condition to it. Section 4.5 states the consequence for redistribution: You may
> distribute the Work, and any adaptation or collection containing it, **under
> any terms You choose**, including terms incompatible with these, and nothing
> requires those terms to reproduce this text. One limit concerns a
> distributor who is also a Dedicator: the last sentence of Section 4.5 does not let that person impose
> what Section 5 forbids on the material they dedicated. Section 5.3 carries those covenants to the
> persons Section 2.8 names, such as a successor or an assignee, to the fullest extent the law permits. Section 4.2 expressly permits sale. A distributor may sell the Work in a collection without owing a resale royalty under ACD. ACD-1.4 Section 5.2(b) also excepts a payment You agreed to make for providing a copy.
>
> **2. Source code.** The instrument imposes no obligation upon You in respect of the Work
> (Section 10.1) and in particular does not require source to be made available
> (Section 10.2) — but neither does it restrict it. Like the approved permissive licences, the
> text lets a recipient pass the Work on in any form (Section 4.2:
> *"in source form, in object form, or in any other form"*); it conditions nothing on source.
> ACD permission alone does not supply the source.
> Section 4.2 names object form. McCoy Smith, who chairs the License Committee, has read a licence that names
> object form in its own terms as conflicting with OSD 2 (`license-review`, 2026-12-17) — one member's
> reading, which Richard Fontana disputed the same day and Pamela Chestek the next (*"I've never
> understood the OSD to require an assurance of the availability of source code expressly in the
> license."*), with no outcome in the messages we hold (to 2026-12-19). The definition they faulted
> follows, almost word for word, Apache-2.0's definition of "Work" (*"the work of authorship,
> whether in Source or Object form, made available under the License"*), as a participant noted
> on 2026-12-19; an approved licence that carries a wording does not show that a new one with it
> will pass, and Apache-2.0 has no counterpart to Section 10.2 (against #355 (vii)). A more recent case is
> Mulan PSL v2. Its Section 4 permits distribution
> ["whether in source or executable forms"](rounds/2019-12-license-review-mulan-psl-v2-chinese-prevails-observed.txt#L482)
> and does not ask for source. The same member
> [commented on parts of that text (two definitions and Sections 2 and 5, not Section 4)](rounds/2020-01-license-review-mulan-psl-smith-party-bare-license-observed.txt)
> in January 2020 without raising this, and the Board approved it the next month. Silence is not agreement,
> though none of the 27 messages of that review raises the point, and they may class Mulan with the BSD licences, which they
> set aside because they speak of redistribution and not of the licensed work itself; it would then answer
> for Section 4.2 and not for the definition in Section 1.3. Mulan has no counterpart to Section 10.2 either
> (against #355 (viii)). Later in 2020 the same member
> faulted a dedication from the other side, for not discussing source code. Pamela Chestek's own analogy also cuts
> against ACD for a downstream binary: Section 10.2 (*"You need not … make source available"*) is close
> to the express exclusion that, on their analogy, defeats the inference that source is available
> (against #355 (vi)).
>
> **3. Derived works.** Section 4.2 includes the rights to reproduce, adapt,
> modify and distribute; Section 4.3 attaches no condition, so derivatives may
> be distributed under any terms the distributor chooses (§4.5), with the limit on a Dedicator's own material stated under item 1. In particular, a modifier may apply ACD to rights it holds in its changes (§16.3) and distribute the adaptation on the original ACD terms. Section 4.6 preserves the original grant.
>
> **4. Integrity of the author's source code.** No requirement to mark changes
> is imposed (Section 10.2). This criterion permits, but does not require, such
> a term. Section 4.2 permits distribution of the modified source tree and its compiled form. ACD imposes no patch-only distribution scheme. The naming rule for a modified licence document is confined to that document (§§10.5, 16.6).
>
> **5. No discrimination against persons or groups.** "You" is defined in
> Section 1.4 (Section 1.6 in ACD-1.4) as any person or entity exercising permissions; no class is
> excluded anywhere in the text, and Section 4.3 says in terms that the licence
> is not conditioned on the identity, character or purpose of the user or on any
> restriction as to persons or groups.
>
> **6. No discrimination against fields of endeavour.** Section 4.1 is granted
> for any purpose, and Section 4.3 excludes any condition on field of use or
> endeavour; Section 6.1 states expressly that computational use is
> permitted for any purpose. There is no non-commercial, non-military,
> ethical-use or AI-related carve-out. **The AI provisions of Section 6 are
> permissions, not restrictions** — this is the point I most expect to be
> misread, given that most licences mentioning AI in the last three years have
> been restrictive ones. In ACD-1.4 Section 6.1, permission extends to the Dedicator’s Covered Rights and the patent claims reached by §8. These limits identify whose rights and which claims are granted; they impose no field-of-use condition.
>
> **7. Distribution of licence.** Section 2.3: the Dedication takes effect
> without any act of acceptance; §4.6 gives each recipient exercising permission the benefit of the original grant directly. Section 16.2 separately identifies sufficient notice for dedicated material: an SPDX identifier or a reference by name (ACD-1.0; by name **and version** from ACD-1.3, Section 16.2 of ACD-1.4) is sufficient notice. Rights attach to the recipient without any further instrument; a recipient need not execute a further licence.
>
> **8. Licence must not be specific to a product.** The text speaks only of
> "the Work", "the Dedicator" and "You". Section 16.3 states that it may be
> applied by anyone, to any material in which they hold or may hold rights of
> their own. Section 2.1 applies the Dedication to every
> separable part of the Work: someone extracting a dedicated component may
> redistribute it under Section 4.2, and Section 4.6 preserves the original
> grant, so those rights travel with the component when it leaves the original
> product. My own project's application of it is a
> separate file (`LICENSE`), not part of the text. Check 441g scans the licence
> for a listed set of project names, identifiers, URLs, domain names and
> placeholder patterns, and the clauses for words that point to one adopter's own
> material, such as *"this repository"*.
> A pass supports that limited check; it does not prove that no other
> project-specific wording could enter the text. Reusability still needs reading.
>
> **9. Licence must not restrict other software.** Under ACD-1.4, bundling an independent utility with the Work does not require licensing the utility under ACD ([Sections 4.5–4.6](ACD-1.4.txt#L248-L263), [10.1–10.2](ACD-1.4.txt#L471-L478)).
> Suppose the utility’s author sends it to the Dedicator, explicitly marks it as not being a Contribution and separately permits a packager to ship it. The packager is only a recipient of the ACD program.
>
> - **The packager adds the utility independently.** Neither the packager nor the Dedicator takes on an identification duty under [Section 2.6](ACD-1.4.txt#L168-L182) just because the programs travel together.
> - **The Dedicator directs the packager to add it.** The same two programs ship, but the Dedicator now causes the excluded utility to be included and undertakes to identify it in a form accompanying the Work. The duty concerns other software, yet it sets no terms for using that software and does not pass to the packager.
>
> The harder [OSD 9 objection](ACD-1.0.submission-osd.md#acd-osd-9-objection) concerns submission itself. If the author instead intentionally offers the utility for inclusion through a repository offering the Work publicly with an ACD-1.4 notice, without opting out, even a non-derivative utility can qualify under [Section 1.9](ACD-1.4.txt#L121-L128). Section 2.6 then makes the author a Dedicator for that contribution, within the limits of [Section 2.7](ACD-1.4.txt#L184-L188).
>
> **10. Licence must be technology-neutral.** No term depends on a technology,
> interface or medium. Section 2.3 requires no click-through or other act of
> assent. Section 4.2 allows redistribution in any medium and by any means. ACD names technologies such as robots directives in §6.2, but holding the permission requires no particular interface or signalling protocol.

**オーナー向けの注（OSD 2・英語ブロックの外）**: 配布物がバイナリだけのときは、OSD 2 の主張をする前に、改変に適した形への公表された経路を特定する。ACD の許諾だけではソースは供給されない。

**出す版を 1.7 か 1.8 へ替える日（英語ブロックの外・2026-12-22・issue 10574）**: 上の英語の参考は ACD-1.4 の条番号と語で書いてある。替える日は、`SUBMISSION-MATERIALS-DEVICES.md` の末の表と `ACD-1.6-CHANGELIST-3.md` の OSD 逐条の表から当て直す（1.6 の条番号と語はここに写さない・`ACD-1.5-CHANGELIST.md` の議題 64 (5)）。そのまま写すと出す版に無い語を引く所がある。例えば OSD 1 の太字の句は 1.6 草案で前置詞が替わり、OSD 5 の You の定義は「許しを行使する人」でなくなり、OSD 6 の「Section 6.1 states expressly」の文は 1.6 草案に無い。

**なぜこう答えるか**: OSD 6 が最大の誤読ポイントである。近年この種のリストに来る「AI を扱うライセンス」の大半は**制限**（学習禁止・用途制限）であり、レビュアはその前提で読み始める。**「§6 は許諾であって制限ではない」を OSD 6 の項で先に言う**のが最も効く。OSD 8 については、本文とプロジェクトへの適用宣言が別ファイルであることと、Check 441g が列挙したプロジェクト名等のパターンを検査することを示す。**2026-11-30 訂正**: 旧文の「偶然にプロジェクト固有の内容が入ることはできない」は保証が広すぎた。列挙外の名称や固有の条件まで不在と証明する検査ではない。**2026-12-22 追記（issue 10856）**: 英文の 441g の型に、ドメインと、条文の指示語（*this repository*・*our project* など）を足した。指示語は名を残さないので名の型では見つからず、1 つ入れば次の採用者は本文を書き換えないと使えない（承認基準の *without changing the terms*）。441g は 2026-12-22（issue 10586）から条文にこの型を当てており、審査者が自分で確かめるコマンドは `submission-reference.md` §4b の表に足した。英文の *"Section 16.3 states that it may be applied by anyone, to any material in which they hold or may hold rights of their own"* は 1.4 §16.3 の第 1 文に拠る。1.5 と 1.6 では §10.3 が同じ趣旨を述べ、**無いのは 1.4 §16.3 の第 2 文**（*"It is not specific to any project, person, organisation, jurisdiction, or field of endeavour."*）である（1.5-18）。出す版を 1.7 か 1.8 へ替える日には、この文を外し、OSD 8 を構造（固有名・URL・置換テキスト・指示語が条文に無いこと）と §4b の表で答える。逆側: 構造の証拠は列挙した語しか見ず、条文の宣言が無くなる分、審査者が自分で読んで確かめる量は増える。

#### 10 条の先の裁量 —— 10 条に合うとして、それは open source の採用と利用を進めるのか、妨げるのか

**問いの出所**: ACD に向けて問われた記録は無い。Pamela Chestek 氏が 2025-08-15 に MIT-I の審査（`license-review`）で書いた文で、Kevin P. Fleming 氏が翌日 [*"+1000 to that."*](rounds/2004-to-2026-license-lists-rule-census-cited-observed-3of6.txt#L350-L350) を付けて引いた。いまの委員長 McCoy Smith 氏は 2026-10 の講演のスライドで、承認の要件を並べたあと、理事会が決めるという頁に同じ文を置いた（`review-readings-7.md` §1.488 の補い）。条件の一覧に合うことの先にある、裁量の側の問いである。

> **English:**
> "Pamela Chestek wrote on `license-review` in August 2025, about another
> licence, that OSI cannot describe everything that makes a licence
> unacceptable, and that it is rightly
> [*"within the OSI's discretion to make the judgment call based on a"*](rounds/2004-to-2026-license-lists-rule-census-cited-observed-3of6.txt#L346-L346)
> [*"holistic view of whether the license advances or inhibits the adoption"*](rounds/2004-to-2026-license-lists-rule-census-cited-observed-3of6.txt#L347-L347)
> [*"and use of open source software."*](rounds/2004-to-2026-license-lists-rule-census-cited-observed-3of6.txt#L348-L348)
> The present chair of the License Committee put that passage in the slides of
> a talk in October 2026. So here are both sides for ACD-1.4.
>
> **What should advance it.** A recipient has nothing to comply with: Section
> 10.1 imposes no condition in respect of the Work, and Section 10.2 asks for
> no attribution, notice, source or statement of changes. As far as
> the Dedicator's rights go, material under it can be used in a project
> under any licence, on that project's terms (Section 4.5). It licenses in
> words the patent claims the Dedicator owns or controls, for the Work
> (Section 8.1) and for models and outputs made from it (Section 8.4), where
> MIT-0 and 0BSD say nothing about patents.
>
> **What may inhibit it.** It is one more text to read and to list, and at
> 5,879 words it is longer than GPL-3.0. No project uses ACD-1.4 now, and only
> this repository has used any version, so we have no evidence that it has
> advanced anyone's use of open source. The
> patent grant in Section 8.4 is wide enough that a company with patents may
> refuse to apply it. No lawyer has reviewed it. Where the patent and
> model terms do not matter, MIT-0 or 0BSD is the better choice, and our own
> comparison says so. And the passage speaks of software, while much of what
> is new here concerns data and models.
>
> **Where the costs fall.** On the person who applies it, and on whoever has
> to read it. None falls on a recipient as a condition of use. We do not say
> which way the balance comes out; that is the judgment the passage leaves
> to OSI."

**答え**: 「OSD に合う」で止めず、進める側と妨げうる側を自分から並べる。進める側は条の字で言えることだけを言い、「採用が増える」とは言わない（根拠が無い）。

**なぜこう答えるか**: 同じ人は 2025-05-24 に、AI のモデルのライセンスの審査で、受け入れられている少数の条件について *"the benefit gained was worth the impairment"* という価値の判断があったと書いた（`review-readings-7.md` §1.487）。ACD は受け手への条件を持たないので、量る「害」は条件ではなく、長さ・増殖・献呈する側の費用になる。それを先に言わないと、審査者が言う。

**逆側**: (1) この文は、一覧に無い理由で不承認にできる、と説く文である。ACD に有利な文ではない。(2) 量る側の証拠が弱い。1.4 を使っている所はいまは無く、どの版でも、使ったのは起草した側のこのリポジトリだけである（B2・下の A2）。Piana 氏は 3 日後の同じ会話で、使われる見込みは要件ではないが審査を始めるかを決めるときに見ると書いた（反論の地図の O7）。(3) 引用は Fleming 氏の通の中の形で、Chestek 氏の元の通は写していない。(4) 語数・条番号は 1.4 のもので、出す版を替える日に当て直す。

#### 解けなければ承認を控えると理事会が挙げた 3 つの論点（2017 年）—— 特許の文・非対称の条・条の拡張可能性（2026-12-28 追加・issue 21741）

**問いの出所**: ACD に向けて問われた記録は無い。OSI の理事会の 2017 年 4 月の対面の議事録が、list で解けなければ承認を控える論点の一覧を作ると書き、3 つを挙げた（`ACD-1.0.review-readings-14.md` §1.601）。上の「裁量」の中身を、理事会自身が書いた数少ない文である。

> **English (ACD-1.4):**
> "In April 2017 the OSI Board noted a plan to make a list of
> [*"controversies that would lead the Board to decline to approve if unresolved on the list"*](rounds/2026-12-23-osi-board-minutes-2017-04-03-spring-f2f-snapshot.txt#L190).
> It named three: patent language, asymmetric terms and extensibility of terms, and left
> the list open (*"Others?"*). These are
> notes of a meeting, not a rule, and we do not know whether the list was made. They are
> still fair questions to put to ACD-1.4.
>
> **Patent language: we expect an argument here.** The same notes say that the
> [*"Explicit restriction on patent license"*](rounds/2026-12-23-osi-board-minutes-2017-04-03-spring-f2f-snapshot.txt#L186)
> in CC0 had raised controversy. ACD-1.4 goes the other way. Section 8.1 grants a patent
> licence, and Section 8.2 says that suing the Dedicator does not end it. Two points stay
> open. Section 8.4 grants a licence for models and outputs made from the Work, in a form
> we have not found in an approved licence. (UPL-1.0, approved in 2015, also reaches past
> the work, but to works that the licensor lists.) A company with patents may think it too
> wide to give. And Section 8.1 does not say whether it covers a patent claim that is
> infringed only when a contribution is combined with the project (erratum E95).
>
> **Asymmetric terms: the example in the notes is not in this text, but a reviewer may
> raise three others.** The example is the Upstream Compatibility License as first submitted,
> where [*"upstream authors get a special  permissive license that no one else gets"*](rounds/2026-12-23-osi-board-minutes-2017-04-03-spring-f2f-snapshot.txt#L201).
> The notes ask whether that conflicts with OSD 5, or may justify rejection on policy
> grounds. They describe version 1.0 as the form in which everyone gets the same licence,
> and [its approval](rounds/2017-04-and-2019-08-license-lists-bsd-patent-approval-and-cc0-disposition-observed.txt#L16-L17)
> was announced on 5 April 2017. The point is still live. In December 2025 McCoy Smith
> wrote of contributor clauses that impose
> [*"non-reciprocal conditions"*](rounds/2025-12-license-discuss-contributor-clauses-smith-nonreciprocal-observed.txt#L28-L31)
> that this *"makes the license discriminatory"*, and Josh Berkus saw no OSD violation
> [*"unless"*](rounds/2025-12-license-discuss-contributor-clauses-berkus-asymmetry-observed.txt#L38-L39)
> such clauses *"specifically create an asymmetry"*.
>
> In ACD-1.4 a contributor becomes a Dedicator of the contribution, under the same text,
> unless they state otherwise when submitting it (Section 2.6). What the contributor gives goes to every You, not to the first author
> alone, and Sections 13 and 14 protect the contributor for it as they protect the first
> author. So it is not open to the objection Carlo Piana made in December 2025 to another text,
> that its wording [*"creates two different sets of copyright holders"*](rounds/2025-12-license-review-qmdeve-piana-authors-contributors-observed.txt#L22).
> Three differences may still be raised. Sections 13 and 14 do not protect someone
> who only passes the Work on. Only the Steward may publish a new version under the name
> (Section 16.4). And a project may ask its contributors for more in a separate agreement,
> because Section 2.6 leaves that to the project. The first two are examined in
> [`submission-osd.md`](ACD-1.0.submission-osd.md) §3b-i.
>
> **Extensibility of terms: the notes do not say what was meant.** If the worry is that
> somebody can add terms later, the Dedication is Sections 1 to 16 (Section 1.1), and
> nothing in it lets the Dedicator add a term to a copy already made available (Section
> 2.2). It has no "or later version" clause, so a new version changes nothing for a Work
> already dedicated. A recipient may put their own terms on what they pass on (Section
> 4.5), as with MIT, and the people downstream keep the original grant (Section 4.6).
>
> **What this does not show.** The notes are more than nine years old, and we do not say
> that today's Board would name the same three. The nearest published criterion now is
> that no term may structurally favour the licensor, which [`REVIEWERS.md`](REVIEWERS.md)
> answers. No lawyer has checked this."

**なぜこう答えるか**: 3 つのうち、1 つ目（特許の文）は ACD がいちばん問われやすい所（B7）で、「当たらない」とは言えない。だから先に置き、開いている 2 点を自分から挙げた。2 つ目は、議事録の例（上流の作者だけが広い許しを受ける形）が 1.4 に無いことを条で示し、残る 3 つの差を並べた。3 つ目は議事録が意味を書いていないので、意味を決めずに、いちばん当たりそうな読みにだけ答えた。

**逆側**:
1. 議事録の箇条を引くこと自体が、承認を控える理由の候補を審査者に渡す。いまの公表された基準だけに答えれば足りる、という考え方も在る。
2. 寄与した人と最初の作者は、文の上では同じ Dedicator でも、同じ重さを負うとは限らない。特許を多く持つ会社が小さな直しを送るとき、§8.1 と §8.4 はその会社の特許に及ぶ。
3. 対象外の素材を示す §2.6 の約束は、取り込んだ Dedicator だけが負う。最初の作者の側に重い差で、受け手には及ばない。英語の答えは、審査者が挙げそうな 3 つに絞り、これは並べていない。
4. 非対称の問いに理事会が答えを出した記録は、手元に無い。議事録は問いを書いただけで、2017-02-08 に Fontana 氏は、はっきりさせるには実際の提出がよいと書いた（`ACD-1.0.review-readings.md`）。

**出す版を替える日**: 1.6 以後の 5.4(d) は、寄与を受け取った Dedicator が、寄与した人にその寄与についての条件を求める余地を開く。寄与の非対称の段は、1.7 か 1.8 ではこのまま使えない（`ACD-1.6-CHANGELIST-3.md` の OSD 5 の節から当て直す）。

---

## 4. 認める項目（先に自分から述べる）

**この節は防御ではない。** 指摘される前に自分から出すべき弱点である。提出パケットの "Honest disclosures" と整合させること。

### A1. 法的レビューを受けていない

> **English:**
>
> No lawyer has drafted or reviewed ACD-1.4, or any earlier version. The owner decided to have a
> licence of their own and said it should aim at external approval; they gave the goal and the
> top-level direction. An AI agent generated the concrete legal design and the text under a standing
> delegation. The owner did not write a legal specification, supply a list of legal requirements, or
> write the clauses.
>
> The owner read ACD-1.0 in full and understood it before posting it on 2026-08-26. That is not a
> statement about ACD-1.4, the version to be submitted. Whether the owner has read ACD-1.4 in full is
> for them to state when they submit it; this answer does not state it for them. The owner is the
> Dedicator and the steward and answers for the text.
>
> The text was checked mechanically against the published criteria, which is no substitute for
> professional judgement. Section 12 (moral rights) is where that matters most, because it turns on
> Japanese law — Article 59 of the Japanese Copyright Act makes moral rights personal to the author
> and inalienable — and on how a court would treat a covenant not to exercise them.

**なぜここで起草の出自に触れるか**: A1 は「先に自分から述べる」節であり、**同じ節の中で
起草主体を曖昧にしたら意味が無い**。詳細は `ACD-1.0.review-responses-meta.md` Q10。

**2026-12-25 訂正**: 英文は、AI の書いた一人称で「ライセンスは例外で、送る前に全文を読んで理解した」と、版を言わずに述べていた。記録に在る読了は 1.0（2026-08-26 の投稿の前）だけで、出す版 1.4 については本人が提出のときに述べる（合議 議題 10・2026-11-24。入口 `REVIEWERS.md` はその日に直したが、この答えが漏れていた）。一人称は議題 30 により事実の文へ替えた。

**是正の経緯（隠さず残す）**: 初版は「The drafting is my own」と書いており、**Q10 と正面から
食い違っていた**。横断監査で見つけて「under my direction（私の指示で）」へ直したが、
**それも実態を弱めていた** —— 実際には**人間は起草に関与していない**（**⚠ #216 で訂正済みの旧記述**）。二度目の是正で
「**AI が自律的に起草し、人間は書いても逐条で指示してもいない**」という事実へ揃えた。
**弱める方向の言い換えも矛盾である。** 三度目でさらに踏み込んだ —— **「ライセンスを作る」という判断自体、人間は出していない**（AI が必要と判断して設計・起草し、人間は存在を後から知った）。**事実を弱めるほうへ丸めない。** 四度目でさらに判明した —— **「独自ライセンスとして申請せよ」という提案も別の AI から出ており、人間発ではない**。**是正のたびに人間の関与が減った**というこの経過自体が、**私の下書きが実態より人間の主体性を高く見積もる方向へ寄っていた**ことの記録である。五度目では**人間がリポジトリを見ていない**ことが判明し、**六度目でそれはライセンス以外の話**であり **メール送付時には全文を読んで理解している**と訂正された —— **今度は私が逆方向へ行き過ぎた**。**そして 2026-09-23 に 7 度目が来た —— 今度は過小の側で、しかも一次資料を手元に持ったままだった。** steward の 2026-09-14 の手紙は **2026-09-15 から `rounds/` に逐語で在り**（私信を含むので本文は後に取り下げ、いまは告知だけが在る。steward 本人の文のより長い引用は `against.md` #216 に在る）、*"I then told the AI that I wanted my own license to aim for external approval … **I gave the goal, and the AI generated and developed the license**"*（太字は我々） と述べている。**「『ライセンスを作る』という判断自体、人間は出していない」は誤りだった**（`against.md` #216）。**上の 2 度目（「人間は起草に関与していない」）・3 度目・4 度目の記述は、この訂正によって否定されている** ——条文を書いていないのは真だが、**持つ判断と上位の方向づけは人間発である。歴史として残すが、事実として読まないこと。** **5 回は過大に、6 回目と 7 回目は過小に書いた**のだから、教訓は「一方向に偏る」ではなく、より単純に —— **人間が何をしたかを、確かめずに書いていた**。書けるのは **(a) 本人が述べたこと / (b) リポジトリに証跡があること**の 2 つだけで、どちらでもないなら**その文は書かない**（「した」とも「していない」とも書かない）。

### A2. 出す版 ACD-1.4 を使っている所が、いまは無い

> **English:**
>
> No project applies ACD-1.4, the version to be submitted, now. The only one that has is the steward's
> own repository, from 2026-11-23 to 2026-12-04. It then applied ACD-1.5, and since 2026-12-25 its
> [root licence](../LICENSE) has named ACD-1.6. Both are different texts. What it released under
> ACD-1.4 in that period stays dedicated under ACD-1.4 (§2.2). No independent project is known to apply any version. OSI asks a submitter to
> identify the projects already using the licence, and for ACD-1.4 today the answer is none. "One
> project uses it" is true only on a day when the root licence names the version submitted, and it is
> then use by the steward, not independent adoption.
>
> The Committee's rationale for MIT-0 (2020) says of non-use that
> [*"this is not a basis for rejection"*](rounds/2020-08-04-license-review-mit0-committee-rationale-observed.txt#L51)
> that OSI has applied in the past. That describes past practice and is not a promise. SPDX's October
> 2026 guidelines do not count use by the drafter alone, which is the basis for deferring a separate
> SPDX request. If the Committee's view is that a licence nobody uses should not be reviewed until
> that changes, the course decided in advance is to withdraw and return with use to show
> ([`review-responses-meta.md`](ACD-1.0.review-responses-meta.md) Q20).

**2026-12-25 訂正**: 旧文は「1 つのプロジェクトが使っている」と答え、証拠にルートの `LICENSE` を指していた。その `LICENSE` は 2026-12-04 から ACD-1.5 を名乗るので、審査者が link を開くと出す版と違う版が出る。提出の材料（`ACD-1.0.submission.md` §B.0 の 1）は 0 件と書いている。

**2026-12-26 訂正**: 英文は「それ以来ルートの `LICENSE` は ACD-1.5 を名乗る」と書いていたが、2026-12-25 から ACD-1.6 を名乗る。上の訂正が直したのと同じ食い違い（link を開くと、文と違う版が出る）が、適用の版を替えた日に戻っていた。提出の材料と入口は同じ日に直っていて、この答えだけが漏れていた。

### A3. 長い

> **English:**
>
> Yes, and on the count that matters it is longer than GPL-3.0. Counted from the title,
> ACD-1.4 has 5,879 words and GPL-3.0 has 5,644; from the first section to the end of the
> terms it has 5,542, against 4,617. ACD-1.0, the text posted to license-discuss, has
> 4,896 from the title, so the version we intend to submit is also longer than the one
> posted. A Committee member has written of another submission, at 3,888 words, that it was
> [*"excessively wordy and proscriptive"*](rounds/2026-06-license-discuss-linkumori-chestek-mission-creep-wordy-observed.txt#L36-L37)
> and that, since these qualities mean no one but its submitter will ever use it, it
> [*"does not seem to be a good candidate for approval"*](rounds/2026-06-license-discuss-linkumori-chestek-mission-creep-wordy-observed.txt#L39).
>
> Length is a real cost: a long text is read less carefully, and every extra sentence is
> a place for an inconsistency to hide. It is no defence to say that the text
> explains itself. ACD-1.4 took most of the explanations out (those in Sections 8.3 and
> 12.4 of ACD-1.0, for example), and it is still longer. What was added is
> mostly scope: what a notice covers and what a Contribution is (Sections 1.9, 2.6
> and 16.2), and where the promises in Section 5 stop. None of it is a condition on
> a person who uses the Work (Section 10.1). That answers "proscriptive", not "wordy".
>
> Shortening it was not a small edit. ACD-1.5 says each thing once, in 3,479 words, but one of
> two readers at its gate found two changes of effect that its list of changes shows and does not
> say, so it was not made the text to submit. ACD-1.6 answers in words the gaps that readings
> found in ACD-1.5, and has 5,395. It did not pass its gate either: two items in its list of
> changes describe one difference in ways that do not agree. The present draft, ACD-1.7, had 5,251
> words on 2026-12-26. That is 628 fewer than ACD-1.4 and, counted from the title, 393 fewer than
> GPL-3.0; its terms alone are still longer than GPL-3.0's. If the Committee's view is that ACD-1.4
> is too long, the answer is a shorter version, not an argument that this one is short.

**⚠ 2026-12-25 に英語の答えを、出す版 ACD-1.4 の実測へ書き直した。** 旧文は 1.0 と 1.4 を行の数（597 と 701）だけで述べ、長い理由を「操作条項の多くが理由の説明だから」とし、§8.3・§9.4・§11.4・§12.4 が自分の理由を述べると例を挙げていた。これは 1.0 の本文の話で、1.4 には当たらない —— §8.3・§11.4・§12.4 の理由の文は 1.4 には無く、§9.4 は案内だけになった（理由と説明の文は 1.3 からの分だけで −275 語・[`ACD-1.4-CHANGELIST.md` の「語数の内訳」](ACD-1.4-CHANGELIST.md)）。操作条項で *because* を使う条は 1.0 の 9 条から 1.4 の 2 条（§6.5・§10.4）へ減っている（2026-12-25 に第 1 条より後を数えた）。説明を外してもなお GPL-3.0 より長いのだから、旧文の弁護は、1.4 を開いた審査者の前で崩れる。meta の Q17 は同じことを先に認めていて、この答えだけが残っていた。結びの「説明を外すのは 1.1 でできる簡単な変更」も、1.1 は 2026-09-17 に凍結済みで、外しても短くならなかった。**逆側**: (1) 弁護が弱くなる。長さを認めるだけで、減らした本文は出す版に無い。(2) 3,888 語の別の提出への評を自分から引くので、同じ物差しを招く。提出の材料と入口がどちらも先に述べている弱点なので、ここだけ伏せる方が損だと読んだ。(3) 1.5 が門を通らなかったことも出る（`GATE-REPORTS-1.5.txt`・errata E98〜E105）。伏せて「短い版がある」とだけ言えば、なぜそれを出さないのかを聞かれる。(4) 数え方で差は変わる —— GPL-3.0 の題名からの数は前文を含み、ACD-1.4 も含む。条文だけの差は +925 語で、題名からの +235 語より大きい。

**2026-12-26 訂正**: 結びの段は、1.5 の次の草案を *"The next draft, built on it"* と書き、1.6 の確定（2026-12-25）と、1.6 も門を通らなかったことを落としていた。上限（5,644 語）だけを挙げて実測を言っていなかったので、いまの草案の語数を日付つきで置いた（区切り線より後・空白区切り）。**逆側**: 門で落ちた版が 2 つ並び、短くした本文が 3,479 語から 5,251 語へ戻ったことも見える。meta の Q17 は同じ 2 点を先に認めている。

### A3b. 使うだけの人も、5,879 語を読むか、法律家に聞く必要があるのか（2026-12-28 追加・issue 21822）

> **English (reference material; the owner answers in their own words):**
>
> Not in order to keep to the terms, because the terms ask nothing of that person. Whether they need
> advice about things the text does not cover is a separate matter, and the table says which.
>
> Reviewers have asked this apart from length. In 2015 Simon Phipps wrote that a good open source
> licence gives developers [*"the certainty that they have permission granted in advance"*](rounds/2015-09-license-review-liliq-phipps-certainty-permission-granted-in-advance-observed.txt#L37-L37),
> and that if it is reasonably necessary to consult an adviser to know whether a use will be
> acceptable, [*"they don't have certainty"*](rounds/2015-09-license-review-liliq-phipps-certainty-permission-granted-in-advance-observed.txt#L42-L42).
> In 2019, on the Cryptographic Autonomy License, Bruce Perens wrote [*"I am not recommending approval until the actual complexity of the license"*](rounds/2019-04-license-review-cal-approval-observed-3of61.txt#L665-L666)
> *"as faced by a non-developer user is much better bounded"*, and later that a person who
> [*"simply runs Open Source software and does not modify it"*](rounds/2019-04-license-review-cal-approval-observed-28of61.txt#L401-L401)
> should not need to read and understand the licence.
>
> | What the person does | What ACD-1.4 asks of them | What the text cannot tell them |
> | :-- | :-- | :-- |
> | Runs, copies or studies the Work, or trains a model on it | Nothing (§§6.1, 10.1, 10.2). They hold the permission even if they have never heard of it (§2.3) | Whether someone else's material is in it (§2.7), whether it holds another person's personal data or likeness (§11.4), and whether a patent the Dedicator does not control reads on it (§8.5) |
> | Changes it, passes it on or sells it | Nothing. No notice to keep and no change to mark (§10.2), and they may use their own terms (§4.5) | The same, and the ordinary law on trademarks and false statements (§§11.1, 11.3) |
> | Gets round a technical lock that the Dedicator put on a copy, for a permitted use | Nothing. The Dedicator authorises it to the fullest extent the law permits (§5.2) | Whether the law where they are lets a rightsholder authorise it |
> | Submits a change to the project | **This person should read it.** Unless they say otherwise when they submit, they become a Dedicator of the change (§2.6), which includes a patent licence (§8.1) and cannot be withdrawn (§2.2) | Whether the change is theirs to give, for example where an employer owns it |
> | Applies ACD-1.4 to their own work | **This person should read all of it.** It cannot be withdrawn (§2.2) | Whether to take legal advice first. No lawyer has reviewed the text (A1) |
>
> For the first two rows the permission under copyright and similar rights is in four short clauses:
> §§2.3, 4.1, 10.1 and 10.2, 132 words together. The patent licence is separate, in §§8.1 and 8.4.
> §4.4 adds that nobody has to work out whether the surrender in Section 3 is effective in their
> country.
>
> Three limits. First, relying on four clauses means trusting that the other 76 do not take them
> back. We say they do not; a reader who wants to check has to read the rest, and no lawyer has
> checked it for them. Second, the notice in §16.1 says *"No rights in this work are reserved"* and
> lists trademarks, names, privacy and data protection as not granted, but it does not say that the
> Work may contain other people's material. A person who reads only the notice will not see §2.7.
> Third, someone who agreed to pay for a copy or a service still has that agreement to keep
> (§§5.1, 5.2(b)).

**なぜこう答えるか**: A3 は長さを認める答えで、「長いと誰が困るのか」には答えていない。決める側は、使うだけの人にかかる負担を長さと別に問うてきた。Phipps 氏と Perens 氏の通は日本語の記録（`review-readings-10.md` §1.552 項 8・`review-readings-7.md`・`gap-measurements.md`）で読んでいるが、英語の面には引いていなかった。答えの芯は「求めることは無い」で、同じ表に「本文が教えられないこと」を並べた。前だけを書けば、Phipps 氏の言う確かさを満たしたと読めてしまうからである。

**逆側**:

- **Phipps 氏の確かさは「条件が無い」より広い。** 他人の素材・特許・個人情報の列は、使う人が誰かに尋ねる理由として残る。どの承認済みのライセンスにも残るものだが、ACD は §2.7・§8.5・§13.2 でそれを自分から書くので、目に付きやすい。
- **Perens 氏の 2 通は CAL への反対で、ACD への賛成ではない。** 同氏は、使うだけの人に義務を課す条を問うた。ACD にその条は無いが、同氏は法律家の関わらない本文を承認するなとも書いている（不利な事実 347）。
- **この反対は CAL の承認を止めなかった。** CAL は改稿の後、2020-02 に承認された（`review-outcomes.md` §1.126）。ここで満たしていても、承認の理由になるとは言えない。
- **通知の文例の隙は、出す版では直らない。** 1.4 は凍結している。1.8 を開いたら、§16.1 の文例に §2.7 の 1 句を足すかを比べる。

**数え方**: 132 語は 1.4 の 4 つの条の本文を空白で区切って数えた（2.3 = 46・4.1 = 26・10.1 = 24・10.2 = 36。条番号は除く）。残りの 76 は 80 項からこの 4 つを引いた数である。

### A4. §6 は copyright ライセンスとして冗長ではないか

> **English:**
>
> **In large part, yes, and ACD-1.4 says so itself.** Section 6.5 says that Section 6 *"states
> expressly what Sections 3 to 5 and 8 would in any event permit"*. Clause by clause:
>
> - **Section 6.1** (the permission) adds nothing to the scope of Sections 4.1, 8.1 and 8.4. Section
>   4.1 already licenses all Covered Rights *"for any purpose whatsoever"*.
> - **Section 6.4** (models and outputs) mostly repeats the covenant in Section 5.1, the patent
>   licence in Section 8.4 and the absence of conditions in Section 10.
> - **Sections 6.2 and 6.3** (reservations) say something the other sections do not: that no notice,
>   header or robots directive on the Work is to be read as the Dedicator reserving text and data
>   mining rights, and that any earlier reservation is withdrawn as far as the Dedicator can. For a
>   use the licence validly covers, that changes nothing. It matters to a person who relies on a
>   statutory exception, such as Article 4 of EU Directive 2019/790, where what counts is whether the
>   rightsholder has reserved, and to a person who finds a signal beside the Work and has to decide
>   what it means.
>
> **What is left as a reason for the rest.** A permission that names the use needs no inference. In at
> least one country that is more than convenience: section 31(5) of the German Copyright Act reads a
> grant by its purpose where the types of use are not each named. That is our reading of the statute,
> not a lawyer's, and a few words in the licence clause would be enough for it. Section 6 is not
> offered as a reason a new licence is needed ([`submission.md`](ACD-1.0.submission.md) §B.0); a broad
> permission such as 0BSD's may already cover training as to copyright.
>
> **What speaks against keeping it.** Clauses of this kind have been questioned on `license-review`. Pamela
> Chestek, in a message signed *"in my personal capacity"*, asked another submitter in March 2025, about a clause on personal data,
> [*"Aren't you just"*](rounds/2025-03-license-review-mgb-chestek-value-of-saying-what-would-be-true-anyway-observed.txt#L33)
> [*"stating what would be true whether you say it or not?"*](rounds/2025-03-license-review-mgb-chestek-value-of-saying-what-would-be-true-anyway-observed.txt#L34),
> and in a separate message of 15 December 2025, on the ModelGo licences and without that note in the
> signature, wrote of model output that it is
> [*"not worth including Output at all in the license"*](rounds/2026-08-28-license-review-mccoy-review-cycle-observed.txt#L198),
> because mentioning it (there, in a limitation of liability) can suggest that a right was withheld;
> they added that they
> [*"wouldn't reject the"*](rounds/2026-08-28-license-review-mccoy-review-cycle-observed.txt#L203)
> licence for that. In the messages counted for this dossier, the seven licences in which deciders
> called a clause unnecessary in 2025 and 2026 are not on the approved list. That is not shown to be
> the reason, since each had other problems, and Josh Berkus wrote in 2025 of
> [*"an entirely unnecessary clause"*](rounds/2025-02-license-review-modelgo-berkus-unnecessary-not-osd-violation-observed.txt#L30)
> (one requiring compliance with the law) that OSI advises strongly against that kind but had not held
> it to be an OSD violation. On the same day Pamela Chestek, in a message signed *"in my personal
> capacity"*, wrote to the submitter of the licence Berkus was discussing (ModelGo Zero 2.0) about
> that clause that OSI is
> [*"not likely to approve a license that has this particular use"*](rounds/2025-02-license-review-modelgo-zero-chestek-undefined-annexes-observed.txt#L23)
> [*"restriction"*](rounds/2025-02-license-review-modelgo-zero-chestek-undefined-annexes-observed.txt#L24).
>
> **What the later versions did.** Section 6 of ACD-1.4 is about 400 words. ACD-1.5, and ACD-1.6
> after it, put the permission inside the licence itself (Section 2.2: *"any Computational Use of the
> Work"*), kept one clause on reservations (Section 3.1, 75 words in ACD-1.5), left what Section 6.4
> says to the covenant and the clause on conditions (Sections 2.5(a) and 4.1), and dropped Section
> 6.5. If the Committee's view is that Section 6 should go, that shorter form is the answer, not a
> defence of the longer one.

**2026-12-25 に、出す版 ACD-1.4 の字へ書き直した。** 旧文は 1.0 の語と 1.4 の語が 1 段に混ざり、残す理由を AI の書いた一人称（*"I kept it"*・*"the readers I care most about"*）で述べ、冗長だと言われた前例を 1 つも挙げていなかった。冗長の指摘は決める側から 2025〜2026 年に続いており（`ACD-1.0.review-readings-12.md` §1.579・23 通・下限の数）、条ごとにどこが繰り返しでどこがそうでないかを先に分けて言う方が、「§6 は全部要る」と言うより崩れにくい。ドイツの条の写しは `rounds/2026-11-16-urhg-31-5-gesetze-im-internet-snapshot.txt`、1.4 の条ごとの説明は `ACD-1.4.clause-reference.md` の §6 の行。**逆側**: (1) §6 の約半分は新しい働きを持たない、と自分から認めるので、「では 1.4 はなぜ長いのか」（A3）が強くなる。(2) §4 が効かない法域では、§6.1 も同じ理由で効かないことが多いだろうから、§2.4 の独立は §6 を残す強い理由にならない（ここでは理由に挙げなかった）。(3) 1.5 と 1.6 は、門に不合格のまま、提出しない適用の版として確定した。短い形を「答え」として示しても、それを出す版にしたわけではない。(4) 7 つのライセンスの数は型で拾った下限で、理由を決めたものではない。

**なぜこの 4 つを先に出すか**: この種のリストでは、提出者が弱点を隠していると判明した時点で議論が「テキストの是非」から「提出者の信頼性」に移り、そうなると回復しない。A1〜A4 はいずれも**調べれば分かる**（法的レビューの有無は書いてある、使用実績は GitHub を見れば分かる、行数は数えれば分かる）。**自分から言えば誠実さの証拠になり、言われてから認めれば失点になる**、というだけの違いである。

---

## 4.5 逐条リファレンス（全 82 条）→ 分冊

「この条項は何のためにあるのか」に **全 82 条について**答えるのが
**`LICENSES/ACD-1.0.clause-reference.md`** である。想定問答が「**来るであろう指摘**」に
答えるのに対し、こちらは「**この条項は何か**」に答える —— レビューで条番号を引用された
とき、採用を検討する人が疑問を持ったとき、監査で照合するときは、まずそこを引く。

**完全性は構造的に保たれている**: 本文から条項番号を機械抽出して照合しており、82 条と
記述が 1 対 1 でなければ生成そのものが失敗する。「1 条だけ書き忘れる」ことが起きない。

逆引き表（「帰属表示は要るのか」「GPL に取り込めるか」「公有化が認められない国では」など）
も同ファイルの付録 A にある。

## 4.6 ライセンス族ごとの比較 → 分冊

「**X で足りるのでは**」への答えは、**相手がどの族を念頭に置いているかで変わる**。同じ答えを
繰り返すと噛み合わないので、**`LICENSES/ACD-1.0.comparison.md`** に族ごとの答えを置いた
（copyleft 系 / **AI 用途制限系** / source-available 系 / データ系）。無条件系との 6 列比較と
0BSD・Apache-2.0 の逐条差分は `docs/architecture/acd-license-rationale.md` §2 にある。

とくに **AI 用途制限系（RAIL / OpenRAIL / Llama 等）との混同**は放置できない —— あちらは
**制限**、こちらは**許諾**で方向が逆であり、表面の類似が反転を隠す。

同ファイル §6 には**読み手が自分で当てはめられる 3 つの判断基準**があり、条件が合うなら
**0BSD を薦める**と書いてある（これが proliferation 指摘への最も強い姿勢である）。

## 4.7 法域別「どこが問いになるか」→ 分冊

「**あなたの国では効かないのでは**」は公有化型に**必ず**向けられる。**`LICENSES/ACD-1.0.jurisdictions.md`**
に、法域ごとの「問い / 本文の手当て（条番号）/ **確立していないこと**」を置いた
（共通構造 + 日本・ドイツ・フランス・米国・EU・英国）。

**この文書は結論を書いていない。** 有効なのは法理を語ることではなく「その問いは認識していて、
本文のここで手当てしてある」と条番号で示すことであり、**手当てがあることと有効であることは別**
だからである。助言を得ていない領域で断定するのは、meta 分冊 Q10 が警告する
「confidently invented doctrine」の実演にほかならない。

## 4.8 使う側の実務 FAQ → 分冊

想定問答・逐条・族比較・法域はいずれも**審査を受ける側の視点**で書かれている。だが
「疑問が全てリポジトリを見たら潰せる」には**使う側の実務**が要る ——
**`LICENSES/FAQ.md`**（使う側 35 問 / プロセス 5 問 / **リポジトリ逆引き表**）。

とくに **SPDX 未登録ゆえの表記（`LicenseRef-ACD-1.0`）**と**依存スキャナが「未知」と言う場合の
扱い**は、他のどの文書にも答えが無かった実務問題である。

同ファイル §C の逆引き表が「**疑問 → 見る場所**」の入口であり、**そこに無い疑問が出たら
一覧の欠落**として追記する運用にしてある。

## 5. 条項別の想定問答 → 分冊

条項レベルの想定問答は **`LICENSES/ACD-1.0.review-responses-clauses.md`** にある
（§2 SCOPE / §6 ML・TDM / §8 PATENTS / §9 機械生成物 / §10・§11 非条件性 / §12 人格権 /
§15・§16 解釈と本文の地位、および §2.9 非 executory・§5.2 の誤読・§7 DB 権・§13/§14 の
定型条項までの第 2 層）。

## 6. 既存ライセンスとの差分（比較表を求められたとき）

> **English:**
>
> | | Patent grant | ML/TDM stated | Reservation disclaimed | Machine-generated material | Conditions |
> |---|---|---|---|---|---|
> | CC0-1.0 (*not OSI-approved*) | **No** (Sec. 4(a) expressly excludes) | No | No | No | None |
> | Unlicense | Not addressed | No | No | No | None |
> | 0BSD / MIT-0 | Not addressed | No | No | No | None |
> | MIT / BSD-2 | Not addressed | No | No | No | Notice |
> | Apache-2.0 | Yes — §3 covers claims licensable by the Contributor and necessarily infringed by its Contribution alone or combined with the Work to which it was submitted; the listed acts concern the Work | No | No | No | Licence copy, change notices, retained notices and applicable NOTICE attribution (§4); the patent-termination trigger in §3 concerns litigation alleging infringement by the Work or an incorporated Contribution |
> | BSD-2-Clause-Patent | Yes, to Contributions alone or in the combination they were added to | No | No | No | Notice |
> | BlueOak-1.0.0 | Yes, *"everything with this software"* | No | No | No | Agreement to its rules (*Acceptance*); licence text or link; if notified in writing of a failure, 30 days after the notice to comply, or the licence ends (*Excuse*) |
> | UPL-1.0 | Yes, to the Software and listed Larger Works | No (but names *data* as licensed material) | No | No | Notice |
> | CERN-OHL-P-2.0 | Yes, over *Products*, i.e. work *"arising from the … processing of Covered Source"* — readable as reaching a model | No | No | No | Notices (Sec. 3.1) and conditions on conveying a Product (Sec. 4); termination by the Licensor for cause (Sec. 6.1) and on patent litigation (Sec. 6.2) |
> | ACD-1.0 | Yes, extended to models, parameters and outputs (Sec. 8.4) | Yes (Sec. 6.1) | Yes (Sec. 6.2) | Yes (Sec. 9) | **None** (Sec. 10.1) |
>
> The rows that matter are the first and the four after Apache-2.0. No approved
> instrument in the public-domain-dedication family grants patents (CC0 is not
> approved and excludes them). Permissive licences with an express patent grant
> already exist. UPL-1.0 and BSD-2-Clause-Patent ask only for a notice;
> BlueOak-1.0.0 also asks the recipient to agree to its rules; Apache-2.0 and
> CERN-OHL-P-2.0 also end rights on patent litigation of the kinds they state.
> BlueOak's patent grant has no causal limit, so for the act of training it can
> reach claims that Section 8.4 of ACD-1.4 does not. CERN-OHL-P-2.0 can be read
> to reach a trained model without naming it.
> So neither half of the gap is new on its own; the conjunction is.
>
> A patent grant is not something recent approvals have needed. We count
> thirteen approvals between October 2023 and June 2026. Two of those texts
> grant patents in words (Blue Oak and CDDL-1.1), two mention patents only to
> disclaim a warranty about other people's rights (BSD-3-Clause-Open-MPI and
> WordNet), and nine do not use the word. So we do not offer Section 8 of
> ACD-1.4 as a requirement met, or as a reason on its own to approve another
> licence. Nor do the nine show that a new text may stay silent: each is an
> older text or a close variant of one. The one text of the thirteen that was
> newly drafted, Blue Oak, has a grant, and one case is not a rule.

**2026-12-27 に足した（issue 21736）**: 最後の段。13 件の名・日・出典と数え方は `ACD-1.0.review-outcomes.md` §1.126 の追記に在る。 **2026-12-24 に直した（2）**: BlueOak の行の「30-day cure」を、本文の字に合わせて書き直した。30 日は複製を渡した日からではなく、不履行を書面で知らされた日から数える（*"If anyone notifies you in writing that you have not complied with [Notices](#notices), you can keep your license by taking all practical steps to comply within 30 days after the notice."* —— [byte の写し](rounds/2026-12-24-approved-licences-upl-blueoak-bsd-2-clause-patent-full-text-spdx-snapshot.txt#L73)）。終わるのは知らされた本人の許諾で、その人から受け取った人の許諾ではない。短い形のままだと、配布から 30 日で切れると読めた（Codex の記録 CQ17R0040 の指摘）。 **2026-12-24 に直した**: 表の下の文は、特許を明示する 5 本を「それぞれ条件 1 種類だけ違う」と書いていた。BlueOak-1.0.0 は通知のほかに規則への合意を求め、Apache-2.0 と CERN-OHL-P-2.0 は特許訴訟による終了を持つので、5 本のうち 3 本に合わなかった（`ACD-1.0.gap-measurements.md` §1.133・§1.135）。BlueOak の許諾の方が広い場面（学習の実行）も書き足した。

**なぜこの形か**: 比較表は**自分に不利な列を含めないと信用されない**。**2026-09-25 に行を 4 本足した** —— 全数 census（`ACD-1.0.gap-census.md` / `against.md` #241）で見つかった最も近い承認済みライセンスが、この表に 1 本も無かった（比較相手を**知っている相手だけ**から選んでいた）。**CC0 には未承認と明記した**（承認済みの比較表に並べると承認済みに見える）。Apache-2.0 の「条件」列（NOTICE ほか）は Apache の弱点ではなく設計であり、そう扱うこと。ACD-1.0 の列で「None」と書ける代償が Q「特許報復条項がない」であることは §5 で認めてある。

---

## 7. 出そうで出ない質問への備え（短答で足りるもの）

| 想定される指摘 | 短答（英文で述べる要点） |
|---|---|
| GPL 互換か | 我々の読みでは、ACD-1.4 の素材を GPL のプログラムへ取り込む向きを妨げる条件は無い（§10.1・§4.5）。自分の ACD の素材を自分の GPL のプログラムに入れて配る Dedicator だけは、§4.5 の末文と §5.2(b) の約束がその素材に残る。FSF に見てもらったことは無い。英文は表の下の「GPL と両立するか」 |
| 誰が steward か | Steward は本文を名称と識別子つきで最初に公表した者、またはその地位の最後の有効な譲受人（1.4 §16.5）。本リポジトリでは **Dedicator（適用者）本人と同一人**だが、他者が自分のプロジェクトに適用しても、その適用者がライセンス本文の Steward になるわけではない。1.0 の本文に Steward の語は無い。テキストを書いたのは AI だが、適用し・提出し・責任を負うのは人間である。1.0 のテキストは動かない ——**担保しているのは 1 つではない**: 識別子が 1 つの固定テキストを指し続けるのは §16.4 の目的条項、我々が改訂しないのは `FROZEN.md` と **Check 453** の sha256 pin（**条文の効果ではない**）。改訂は 1.1 以降の別バージョンとして行う。1.0 の §16.4 は**後継識別子を名指ししていない**ため、1.0 の文言上は守られていない（**E14**・1.1 で閉じた）。出す版 1.4 の §16.4 は `ACD-` に数字が続く識別子の全部に及び、その名の新しい版を出せるのは Steward だけである。役が譲渡されないまま Steward が居なくなったときに誰が出せるかは、本文が決めていない（B12・分冊 meta の Q12） |
| どのカテゴリでの承認を求めるか | カテゴリの割当は委員会の判断に委ねる。特定のカテゴリを主張しない |
| 機械可読記述子（JSON）の位置づけ | 非規範。本文が唯一の権威。記述子が本文と食い違えば本文が勝つ。CI（Check 451）は参照先の実在・通知や状態値の同期など、実装が列挙した性質を検査する。記述子のすべての意味の食い違いを検出するわけではなく、各記述が引用条項に支えられるかは読解が要る（`submission-reference.md` §4c・2026-11-30 訂正） |
| なぜ ASCII 限定か | 転記・メール・古いツールでの毀損を避けるため。CI（Check 441）が純 ASCII を強制する |
| 名称の由来 | Autonomous（本リポジトリの運用モデル）/ Commons（条件ゼロで共有領域に置く）/ Dedication（§3 の献呈を表す名称。法的構造はそれだけでなく、§4 の独立した許諾と §5 の約束も並ぶ）。2026-08-23 時点で SPDX License List・OSI 承認一覧のいずれにも同名・類似識別子が無いことを確認済み（`acd-license-rationale.md` §6） |
| 実装（コード）は誰が書いたか | 本リポジトリは AI が実装し人間が設計・監査する体制で運用している。ライセンス本文もその過程で起草された。**この事実を隠さない**（§9 の存在理由と直結する） |
| スペインでは「将来の利用態様」まで許諾が及ぶか | 及ぶとは限らない。TRLPI Art. 43(5) は *« La transmisión de los derechos de explotación no alcanza a las modalidades de utilización o medios de difusión inexistentes o desconocidos al tiempo de la cesión. »* と定める（別の AI（Muse・PR 6667 の作者）が書き、採掘（7ffc）が 2026-12-02 に BOE の統合本文（最終改訂 2022-03-30）で逐語一致を確かめた。写しは rounds/ に無い）。ACD §4.2 型の「媒体と手段を問わず・将来の手段まで」という文言も、スペインではこの条の限定を受けうる。学説では Xalabarder（2006）がこの条を Creative Commons の公衆ライセンスに直接当てはめ、許諾時に知られていた利用態様のみが含まれるとする（Raquel Xalabarder Plantada「Las licencias Creative Commons: ¿una alternativa al copyright?」UOC Papers nº 2・2006 年 3 月・https://www.uoc.edu/uocpapers/2/dt/esp/xalabarder.pdf —— 採掘が 2026-12-02 に PDF から該当の文を確かめた。学術論文 1 件で、その後の追随は未確認）。条文の *« transmisión / cesión »* が非独占の公衆ライセンスに当たるか自体は条文だけでは決まらず、未解決として残す |
| 撤回する用意はあるか | ある。Q1 の最後の一文がその表明である |
| 前文の「献呈は特許を明示に留保するか沈黙する」には反例がある（errata E88・2026-11-23） | 認めて errata を指す。英文の要点: *"The preamble's first paragraph is about the legal tools in common use, as its second sentence says. Lifted out of that paragraph, the sentence about dedications is untrue: a modified CC0 that addresses patents was mentioned on license-discuss in 2013, and ACD is itself a dedication that grants a patent licence. Errata E88 records this. The preamble is not operative (Sections 1 to 16 are, and nothing in the preamble qualifies them), so nothing anyone may do turns on it."* 直さない理由（1 文だけを限ると、限っていない隣の文が全称に見える）は errata の E88 の行に在る。同じ段落の「許容型は学習について沈黙する」は、承認済みの 141 本については `ACD-1.0.dig-2026-09.md` §1.95 の表（機械学習・学習の語が 141 本で 0 件・2026-11-30 に [`gap-measurements.md` §1.97](ACD-1.0.gap-measurements.md) から直した —— あちらは義務の語の全数を数えた節）が支える（合議の議題 1・d7 の条件） |

#### GPL と両立するか（2026-12-26 追加・出す版 ACD-1.4）

> **English (ACD-1.4):**
>
> **In our reading, code under ACD-1.4 can go into a program under GPL-2.0 or GPL-3.0. The FSF, which
> decides what its own list says, has not been asked, and no lawyer has checked this.**
>
> Brian Behlendorf described the test on `license-discuss` in 2003 as a personal understanding, under the words
> [*"All IMHO, and IANAL"*](rounds/2003-03-license-discuss-afl-gpl-behlendorf-trademark-reminder-not-restriction-observed.txt#L20): the licences that fit are
> [*"those whose terms and requirements are a"*](rounds/2003-03-license-discuss-afl-gpl-behlendorf-trademark-reminder-not-restriction-observed.txt#L56)
> [*"subset of those of the GPL"*](rounds/2003-03-license-discuss-afl-gpl-behlendorf-trademark-reminder-not-restriction-observed.txt#L57).
> ACD-1.4 asks nothing of a recipient (Sections 10.1 and 10.2), so the set to compare is empty. Two
> clauses that have caused trouble elsewhere do not cause it here. Section 11.1 withholds trademark
> rights but forbids nothing; the same message says that a licence which only reminds people of that
> [*"wouldn't be an additional restriction"*](rounds/2003-03-license-discuss-afl-gpl-behlendorf-trademark-reminder-not-restriction-observed.txt#L36).
> And the patent licence does not end when the recipient sues (Section 8.2). Section 4.5 then lets the
> recipient distribute a combined program on the GPL's terms.
>
> **The one person who has to look twice is a Dedicator who puts their own ACD material into their own
> GPL program.** Section 5.2(b) is a promise not to impose, by contract or other collateral means, an
> obligation in respect of the Work, and the last sentence of Section 4.5 keeps that promise in force when
> the Dedicator distributes the material again. GPL-3.0 asks that the whole program be licensed under it
> (Section 5(c)). Two sentences of GPL-3.0 let both stand. Section 5(c) ends by saying that it
> [*"does not"*](rounds/2007-06-license-discuss-gplv3-dibona-submission-patent-downstream-recipients-observed.txt#L258)
> [*"invalidate such permission if you have separately received it"*](rounds/2007-06-license-discuss-gplv3-dibona-submission-patent-downstream-recipients-observed.txt#L259),
> and Section 7 lets the person who adds material
> [*"place"*](rounds/2007-06-license-discuss-gplv3-dibona-submission-patent-downstream-recipients-observed.txt#L388)
> [*"additional permissions on material, added by you to a covered work"*](rounds/2007-06-license-discuss-gplv3-dibona-submission-patent-downstream-recipients-observed.txt#L389).
> So the program is offered under the GPL, and the ACD part stays available under ACD-1.4 as well. Whether
> a bare GPL notice over the whole program would break the promise is not settled by the text: offering the
> GPL beside a permission that everyone already holds need not impose anything, but a notice that says the
> GPL is the only licence for that part reads as if it did. The safe course is to say in the program that
> the part is also under ACD-1.4. Either way the recipient loses nothing (Sections 2.2 and 4.6).
>
> GPL-2.0 has the same rule against further restrictions (its Section 6) but neither of those two
> sentences. The result for a recipient is the same, because ACD-1.4 adds no restriction; the Dedicator
> has only the plain statement above to rely on.
>
> The other direction does not work. GPL code does not become free of the GPL by being placed in a work
> under ACD-1.4 (Section 2.7).

**2026-12-26 に書いた（issue 21619）**: 旧い短答は ACD-1.0 の §4.5 を引き、「妨げる条件は見当たらない」で止まっていた。1.4 の §4.5 には 1.0 に無い末文（Dedicator である素材に §5 が禁じることを課せない）が在り、自分の素材を自分の GPL のプログラムに入れる人には、旧い答えが足りない。
**根拠**: 両立は審査で実際に問われてきた。BSD-2-Clause-Patent は、特許の許諾を明示しながら GPL-2.0 と両立する寛容型が要ることを提出の理由にして承認された（[提出の文](rounds/2011-to-2017-license-lists-cc0-patents-and-bsd-patent-cited-observed-1of2.txt#L595)・`against-2.md` #235）。ACD が埋めると言う隙もその隣に在るので、両立しなければ隙の主張も弱くなる。GPL-3.0 の本文は、2007-06-29 に `license-discuss` へ提出された写しに当てた（5 条と 7 条は、別に持つ GPL-3.0 の配布物と空白を除いて一致した）。
**逆側**: (1) John Cowan 氏は BSD-2-Clause-Patent の審査で、両立を判断するのは FSF だと見られている（最後に判断するのは本物の裁判官だ、と同じ文の括弧で断っている）ので、両立が目的のライセンスなら OSI が承認の前に FSF に尋ねるのが筋だと書いた（[*"the FSF is considered the judge of that"*](rounds/2011-to-2017-license-lists-cc0-patents-and-bsd-patent-cited-observed-1of2.txt#L675)）。Carlo Piana 氏は翌日に、FSF の判断も意見の 1 つで確立した事実ではないと返している（[*"FSF's is an opinion rather"*](rounds/2011-to-2017-license-lists-cc0-patents-and-bsd-patent-cited-observed-1of2.txt#L681)）。ACD は両立を目的に掲げないが、我々は尋ねていない。FSF の一覧は、通知を外せる 0BSD を GPL と両立すると書く一方で、自分の作品には勧めないとも書いていて、ACD も同じ性質を持つ（`against-2.md` #328）。(2) Behlendorf 氏の試験は 2003 年の 1 人の言い方で、本人が法律家でないと断っている。(3) Dedicator の側の割れを自分から見せる。見せずに「両立する」とだけ言うと、§4.5 の末文を読んだ人に、答えが本文と合わないと指される。(4) ACD-1.5 以後の本文も、同じ約束を 5.1 と 4.3 の末文に持つので、版を替えてもこの割れは残る。

---

## 8. 議論の進め方（回答内容ではなく態度の話）

1. **聞かれたことに答える。** この種のリストで最も嫌われるのは、指摘に答えず別の長所を語ることである。
2. **答える範囲を絞る。** その回に問われた項目について、このドシエを材料にオーナーが自分の言葉で答える。AI が書いた段落や表を、全部でも一部でも転載する指示ではない（B14・ゲート 0）。**2026-11-30 訂正**: 旧見出しの「paste as a block」と、旧手順の「全部ではなく一部を貼る」は、冒頭の「写さない」と食い違っていた。
3. **「その指摘は正しい」を惜しまない。** §4 の 4 項目はいつでも認めてよい。認めても失うものが無いように書いてある。
4. **本文を審査中に直さない。** 妥当な指摘は「次版でこうする」と述べて記録する（1.0〜1.4 は凍結済み。現在の次版草案は `LICENSES/README.md` の「次版の草案」行で確かめる。2026-11-30 訂正: ここには「次版は 1.2」が残っていた）。直したくなったら `FROZEN.md` を消したくなるが、それは**審査側が見ているテキストとの乖離**を作る行為である（Check 453 が機械的に止める）。
5. **数日の沈黙で結論を出さない。** 公開規則の通常の Decision Date は、初回提出から 60 日、改訂版は提出から 30 日かつ初回から 60 日以上で、延長されうる。委員会の合意形成と理事会の決定は別であり、その日付での承認を保証しない（`AS-OF.md`・`READY-TO-SUBMIT.md` 手順 7）。**2026-11-30 訂正:** 旧文の「最終提出から 2 か月」「改訂のたびに時計が戻る」は、同じ文に追記済みの 60/30 日の規則と食い違っていた。McCoy Smith 氏の 2026-08-28 の説明（委員会の実務: 最終提出から 2 か月の審査サイクル＋理事会の会合日程）は、その時の実務の記録として公開規則と併記する（`AS-OF.md`・議題 53）。「延長されうる」は公開規則の *"circumstances may require us to extend the Decision Date further"*（`rounds/2026-09-14-osi-normative-pages-snapshot.txt`）。数日の無応答だけで催促せず、長期の停止をどう確認するかは `SUBMISSION-MATERIALS.md` 手順 7 に従う。
6. **敵対的な読みに感謝する。** 本ドシエの想定問答の多くは、起草時に「敵対的承継人 / 被告側弁護士 / 翻訳者 / 機械」のレンズで自分に対して行った攻撃の再演であり、外部から同じことをしてもらえるのは得である。
7. **「OSD のどの条に反するのか」と返さない（2026-12-23・`review-readings-13.md` §1.597 の読み (2)）。** 決める側は、OSD の条への当てはめより先に、許諾が実質的に保証されるかを問うことがある。Fontana 氏は 2017-04-06、ESA-PL の 7 条 b（第三者の権利の侵害を知った利用者は使用をやめよ、という条）に対して、「どの条に反するのか」という返しを自分で先に置き、条を挙げずに *"the open source license grant (and therefore everything the OSD is supposed to guarantee) is sort of meaningless"* と答えた（[受領文](rounds/2017-04-license-review-esa-pl-fontana-berkus-losing-licence-over-third-party-infringement-observed.txt#L44-L48)）。同じ日に Berkus 氏は *"I personally see 7b as a violation of the OSD"* と個人の見方を述べたうえで、どの条に反するかは議論が要るとし、候補を 3 つ（1・6・9）挙げるにとどめた。ゆえに ACD への指摘に条の特定を求め返しても答えにならない。答えは、§3 の逐条（条への当てはめ）と、指摘が問う実質（その場面で利用者の許しが本当に残るか）の両方で返す。実質の答えは本文の文で示す —— 出す版の ACD-1.4 §10.4（*"No permission granted by this Dedication terminates under it, for any reason."*）、次版の草案では §4.1 の同じ趣旨の文。**逆側**: (i) 本文が答えない実質の問いには、条を挙げて逃げず、答えないことを認める（上の 3）。(ii) Fontana 氏の指摘は、利用者に義務を課して許諾を失わせる条に向けたもので、「条件が無ければ承認される」とは言っていない。ACD の条件の無さは OSD 5・6 の側で有利でも、B7（特許を持つ採用者の費用）の側では費用になる（§1.597 の逆側 2）。(iii) 2 通は ESA-PL の提出への指摘であって帰結ではなく、いまの委員会が同じ形の問いを立てるかは確立しない。

---

## 9. レビューで指摘されたら 1.1 で直す候補（現時点の自己評価）

> **2026-09-28 注**: この表は 1.1 の確定（2026-09-17・凍結済み）より前の棚卸しである。各行が 1.1 で閉じたか・1.2 へ持ち越したかの権威は `ACD-1.0.errata.md` の状態欄であり、ここは更新しない（見出しの「1.1」は当時の予定を表す）。

**これは「直す」という約束ではない。** 指摘を受けたときに即答できるよう、あらかじめ棚卸ししたもの。

| 箇所 | 直す方向 | いま直さない理由 |
|---|---|---|
| 全体の長さ | 説明部分を companion document へ分離し、本文を operative text だけにする | 凍結中。かつ「説明を本文に置く」判断自体がレビュー対象なので、結果を見てから動くべき |
| §6 の冗長性 | §6.5 を残して §6.1〜6.4 を圧縮 | 同上。EU DSM の opt-out 実務が今後どう固まるかで正解が変わる |
| §12 | 日本法の専門家確認を経て、covenant の文言を実務の定型に寄せる | 助言を得ていない段階で定型に寄せると、**根拠なく正しく見えるテキスト**になる |
| §8.4 | 「model, parameter set, weight, embedding, output」の列挙を定義語へ集約 | 列挙のほうが誤読されにくいと判断した。ただし可読性の指摘は妥当 |
| §2.8 / §12.4 | 承継人拘束を「notice + estoppel」の枠組みとして明示的に書き直す | 現行文の "to the fullest extent the law permits" でも同じ意味に読めるため、優先度は低い |

---

## 10. 起草の出自・名称・運用に関する指摘 → 分冊

テキストの**外側**（誰が書いたのか / 誰が維持するのか / そもそも何のためか）への想定問答は
**`LICENSES/ACD-1.0.review-responses-meta.md`** にある
（LLM 起草であることの扱い / AI 学習を許す倫理 / steward が個人 1 名 / CC0+Apache のデュアル /
名称の誤読 / §3 が無効な法域で実際に何が起きるか / SPDX の先出し / 誰を守るのか /
**撤回条件** / 最初の投稿の下書き）。

## 11. この文書自体について

- **非規範。** ここに書いた回答が ACD-1.0 の意味を変えることはない。本文が唯一の権威である。
- **凍結対象ではない。** `FROZEN.md` が凍結するのは `ACD-1.0.txt` / `ACD-1.0.spdx.xml` / `ACD-1.0.machine.json` の 3 件であり、本書は議論の進展に応じて更新してよい。**むしろ更新すべきである** —— 実際に指摘を受けたら、その指摘と回答をここに追記して次の担当が同じ検討を繰り返さないようにする。
- **回答の品質は実際のやり取りで検証される。** 本書の想定問答は**予測**であって、レビュアが実際に何を問うかは分からない。**予測が外れた項目は削らず、外れたと記録する**（当てにいって外したことも、次に読む者にとっては情報である）。

---

**Lost?** [`QUESTION-INDEX.md`](QUESTION-INDEX.md) indexes every worked entry in this directory by
the question it answers. [`AS-OF.md`](AS-OF.md) lists which claims about the outside world were
verified when. [`ACD-1.0.against.md`](ACD-1.0.against.md) is the case against approving this.
