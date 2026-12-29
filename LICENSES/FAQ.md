---
file: LICENSES/FAQ.md
audience: 採用検討者, 法務, ai, human (提出者), 監査人, 第三者全般
last-updated: 2026-12-30
clause-numbers: ACD-1.4
canonical-ref: LICENSES/ACD-1.4.txt (出す版・答えはこの本文に当てる。このリポジトリは 2026-12-25 から ACD-1.6 を適用し、2026-12-04 からその日までは ACD-1.5、2026-11-23〜12-04 は 1.4 を適用した) / LICENSES/ADOPTING.md (採用の手順) / LICENSES/ACD-1.0.comparison.md (族ごとの比較) / LICENSES/ACD-1.0.jurisdictions.md (法域別の問い)
---

# ACD — 実務 FAQ（使う人・法務・観察者向け・ACD-1.4 に当てて）

```
本書の役割 : レビュアではなく **実際に使うかもしれない人**の疑問に答える
本書の性質 : 非規範。齟齬があれば本文が勝つ。法的助言ではない
当てる版   : ACD-1.4（出す版。root の LICENSE は 2026-12-25 から ACD-1.6 を名指す（12-04 から同日までは ACD-1.5）。
            どちらを選ぶかは ADOPTING.md の手順 2 が並べ、どちらも勧めない）
関連       : 逐条は clause-reference / 族比較は comparison / 法域は jurisdictions /
            レビューの想定問答は review-responses{,-clauses,-meta}
```

---

> **版について（2026-11-26・議題 13）**: この FAQ は 2026-11-26 まで `ACD-1.0.faq.md` の名で ACD-1.0 に向けて書かれ、1.4 との差を各問の注で足していた。勧める版と説明する版が違うことは採用者を迷わせる（B2）ので、名を版に依らない `FAQ.md` に替え、答えを ACD-1.4 の本文に当てて書き直した。条番号は特に断らない限り ACD-1.4 のもの（1.0 と 1.4 は 16 節の骨組みが同じで、多くの番号が一致する）。**1.0〜1.3 で答えが違う所は、各問の末の「前の版」に書く。** OSI の `license-discuss` へ投稿した本文は ACD-1.0 で、条番号の対応は `REVIEWERS.md` の "Which text you are looking at" にある。

## A. 使う側の疑問

### A1. 自分の作品に使ってよいか

> **English:** Yes, without asking, if you hold rights in it. Section 16.3 says that the
> Dedication may be applied by anyone, *"to any material in which they hold or may hold rights
> of their own"*, without permission from, notice to, or any relationship with its authors.
> Section 16.1 gives a notice form, and Section 16.2 says that the identifier, an SPDX tag, or a
> reference by name and version is sufficient notice.

[ACD-1.4 の機械可読記述子](ACD-1.4.machine.json)の `reusableByAnyone.value` を読むとき、true は誰でもこの文書を採用できるという意味である。社内のファイルにこの値があっても、従業員が会社の著作権を処分できるという証拠にはならない。§16.3 は適用者が自ら権利を持つ、または持つ可能性のある素材を対象とする（職務著作は **A20**）。

**先に確認すること**: **あなたがその作品のどの権利を持ち、誰のために適用する権限があるか**。職務著作や譲渡で雇用主が持つ権利は、あなた自身の適用だけでは与えられない（§2.7）。雇用主のために適用するなら、その権限を確かめる。一方、法域や契約によりあなたに人格権等が残る場合は、その権利の限りで適用しうる（§1.4・**A20** 参照）。共同で作ったものなら **A26** も見ること。

**適用の仕方**: §16.1 の書式の通知を作品に添える。全文の同梱は不要で、§16.2 のとおり、識別子 `ACD-1.4`、`SPDX-License-Identifier: ACD-1.4` か `LicenseRef-ACD-1.4` の tag、または**名前と版**による言及で通知として足りる。**名前だけでは足りない**。ここは ACD 本文が十分な通知として扱う形の説明で、SPDX の登録を意味しない。**実際に SPDX 欄へ書くときは、未収録の間は `SPDX-License-Identifier: LicenseRef-ACD-1.4` を使う**（A10・`ADOPTING.md`）。

*前の版*: 1.0 の §16.3 は *"to any work"* で、権利を持つかを言わなかった（1.1 から限った・errata E2）。名前だけで通知として足りたのは 1.0〜1.2 で、1.3 から版を要する（errata E38）。

### A2. 通知や帰属表示を残す必要はあるか

> **English:** No. Section 10.2 says in terms that You need not give attribution, reproduce any
> notice, state that the Work was modified, make source available, license anything under this
> Dedication or any other terms, **retain this file**, or inform anyone of anything.

[ACD-1.4 の機械可読記述子](ACD-1.4.machine.json)の `requirements.noticeRetention.value` を読むとき、false は受領者に通知の保存を求めない §10.2 を示す。一方、提出時に別段を述べた寄与や Contribution から除かれた素材（§1.9）を作品に含めた適用者が対象外部分を識別できるようにする約束は §2.6 にある。同じ配布物でも、ミラーとして再配布する人と素材を組み込んだ適用者を区別する。

**README に「引用してください」と書いてあった場合も同じ**である。§10.3 が、本 Dedication の下では、Work について Dedicator が述べた依頼・希望は、どこでどう述べられても依頼であって条件ではなく、義務を作らず、従わなくても違反でなく、どの許諾も限らず終わらせない、と述べている。

**Application (ACD-1.4).** A copy arrives on an offline drive. The recipient never sees the original download site's acceptance screen. Is its ACD permission missing? The permission requires no knowledge, signature, registration or assent. The evidentiary question is whether this copy was dedicated. An acceptance record is not a condition of the permission. [§2.3](ACD-1.4.txt#L149-L152)

**適用例（ACD-1.4）**　媒体で受け取った人が元のサイトの同意画面を見ていなくても、許諾は欠けない。§2.3 により、ここで与えられる許諾を持つのに、ACD を知ることも、署名・登録・同意も要らない。同意の記録は許諾の条件ではない。確かめるべきは、この複製が ACD を適用された素材かである。

### A3. 改変して再配布するとき、何をすればよいか

> **English:** Nothing is required. You may distribute the Work and any adaptation or
> collection containing it under **any terms You choose**, including terms that impose
> conditions on Your own recipients and terms incompatible with this Dedication (Section 4.5).
> Where You are also a Dedicator of that material, Section 4.5 does not let You impose on it what Section 5 forbids.
> You need not mark changes (Section 10.2).

ただし §4.6 が、**あなたが付けた条件は「あなたが与えるもの」を規律し、Dedicator が既に与えたものを狭めない**、受領者と本 Dedication の関係を切らない、と定めている。ここで与えられた許諾を行使する受領者は、自分の権利として §1.6 の "You" になる。**あなた自身がその素材の Dedicator でもある**とき（自分の寄与を含めて配るときなど）は、§4.5 の末文は、§5 が禁じることをその素材に課すことまでは許さない。

**Application (ACD-1.4).** A vendor has only the object version of a dedicated program and proposes a translated build. Does the text reserve adaptation to recipients of source code? Section 4.2 enumerates reverse engineering, translation and modification, including in object form. Permission to perform those acts is distinct from a duty to supply buildable source or continuing support. [§4.2](ACD-1.4.txt#L226-L232) [§13.3](ACD-1.4.txt#L579-L580)

**適用例（ACD-1.4）**　実行形式しか入手できなくても、§4.1 の許諾は、§4.2 のとおりオブジェクト形式でのリバースエンジニアリング・翻訳・改変を含む。これらを行う許諾と、ビルド可能なソースや継続的なサポートを提供する義務とは別の問いである（§13.3 は Dedicator の保守・サポート・提供継続の義務を否定する）。

### A4. 商用利用・軍事利用・その他の用途制限はあるか

> **English:** None. Section 4.3 excludes conditions on field of use, on *"the identity,
> character, size, revenue, or purpose of the user"*, on the scale of use, and on any
> restriction as to persons, groups, technologies, endeavours, or jurisdictions. Section 6.1
> permits Computational Use for any purpose, so far as the Dedicator's Covered Rights and the patent claims Section 8 reaches are concerned. There is no acceptable-use policy and no scale
> threshold.

**Application (ACD-1.4).** A company crosses a million-user threshold while running its own copy. Does its ACD licence change at that threshold? Section 4.3 excludes scale, number of users and revenue as conditions of the Covered Rights licence. Charges for a distinct hosted service raise a different question under §5.2. [§4.3](ACD-1.4.txt#L234-L240)

**適用例（ACD-1.4）**　自社で動かしている複製の利用者が100万人を超えても、ACD の許諾は変わらない。§4.3 により、§4.1 の Covered Rights の許諾は規模・利用者数・収益を条件としない。別のホスティングサービスの料金は、§5.2 の下の別の問いである。

### A5. GPL / Apache のプロジェクトに取り込めるか

> **English:** Yes. Because the licence imposes no condition, the Work and any adaptation or
> collection containing it may be distributed under any terms, including a copyleft licence
> (§4.5); nothing flows back from this instrument to constrain the combined work (a Dedicator may not use §4.5 to impose what Section 5 forbids on its own dedicated material — §4.5's last sentence). Recipients
> keep the Dedicator's grant (§4.6), and the licence on third-party code still governs that
> code (§2.7). For example, GPLv3 §5 lets independent programs share a distribution medium
> in an aggregate. If instead you convey a modified GPLv3-covered program incorporating ACD
> code as one work, §5(c) requires GPLv3 for the whole work. For object code, see GPLv3 §6.

**逆向き**（ACD の作品に GPL のコードを混ぜる）は**別の話**である。混ぜた相手の条件はその相手のライセンスが決め、本 Dedication は §2.7 のとおり **Dedicator が持つ権利にしか及ばない**。例として、独立して動く ACD のツールと GPLv3 のプログラムを同じ媒体に収録し、GPLv3 §5 の aggregate の要件を満たす場合、ACD ツールには元の条件が続く。一方、GPLv3 のプログラムを ACD コードで改変して一つの作品として配布する場合は、その作品全体に GPLv3 §5(c) が適用される。ACD は第三者のコードを別条件で許諾する権限を与えない。根拠は [GPLv3 §§5–6](https://opensource.org/license/gpl-3.0)。

**Application (ACD-1.4).** A project receives an Apache-2.0 contribution and compares it with an ACD-1.4 Work used to train a model. Do both licences reach every "derivative", and does Apache always require a NOTICE file? Apache-2.0 §3 grants claims licensable by each contributor that are necessarily infringed by its contribution alone or combined with the Work it was submitted to, and its §4(d) requires preserving NOTICE attributions in a distributed derivative only if the original Work includes a NOTICE file. For the model trained on the ACD Work, the patent question is which claims the Dedicator owns or controls and whether the infringing feature results, in whole or in part, from the Work's content (§§8.4–8.5); ACD imposes no notice duty on You (§10.2). The label "derivative" answers neither comparison. (A scene from another AI's (ChatGPT's) PR 4894, checked against the 1.4 text on 2026-11-30, agenda 47.)

### A6. 特許を持っている。適用してよいか

> **English:** Only if you are willing to license them. Section 8.1 grants a licence under every
> patent claim you, as the Dedicator, own or control that acts in respect of the Work or anything derived from it
> would infringe, where the infringement is caused by subject matter contained in the Work as
> you made it available. Section 8.4 grants a licence for Computational Use and for models and
> outputs, reaching a claim only where the infringing feature results, in whole or in part, from
> the content of the Work. Section 8.3 says that, as to those acts, nothing in this Dedication reserves a claim those Sections reach. If you
> are not willing to do that, this is the wrong instrument.

[ACD-1.4 の機械可読記述子](ACD-1.4.machine.json)の `permissions.patentUseForTraining.value` を読むとき、true は §8.4 の許諾が存在することを示す。ある学習システムについては、適用者が所有・支配する請求項か（§8.5）、侵害を生じる特徴が全部または一部でも作品の内容に由来するか（§8.4）を個別に照合する。

**特許を許諾するかは適用者側の判断である。** 利用者から見れば §8.5 のとおり「Dedicator が所有または支配する請求項にしか及ばない」ので、第三者特許の risk は別に残る（§13.2 が非侵害を保証しないと明言）。**支配**は §8.5 が定義する（その時点で、義務に反さず支払いも生まずに許諾できる請求項だけ）。**所有する請求項にはこの条件が掛からない**ので、すでに独占実施許諾がある場面でも、ACD の文面上は所有する請求項が射程に入る。受領者が先行する権利者にどこまで対抗できるかは、先行契約がどの権利を誰に与えたかと適用法による（errata E91・**A32**・[採用ガイド](ADOPTING.md)）。寄与者の請求項のうち、寄与と元のプロジェクトの組み合わせで初めて侵害するものに届くかは読みが割れる（errata E95）。

*前の版*: 1.0 の §8.4 は因果の限定を持たず、モデル・出力に関わる請求項に広く届いた（1.1〜1.3 は 2 通りに読める・`against.md` #282）。「支配」の定義は 1.4 から（errata E39）。

**Application (ACD-1.4).** A distributor joins patent litigation against someone other than the Dedicator. Must its downstream engineers stop exercising the ACD patent licence? Section 8.2 expressly covers commencement of or participation in patent litigation against the Dedicator or anyone else. Such participation supplies no ACD termination trigger. The separate question whether a particular claim or act was ever licensed remains open. [§8.2](ACD-1.4.txt#L397-L405)

**適用例（ACD-1.4）**　配布者が Dedicator 以外の者に対する特許訴訟に加わっても、§8.2 により、Dedicator はこの Dedication の下でそれを理由に §8.1・§8.4 の特許許諾を終わらせることはできない（Dedicator に対する訴訟でも同じ）。下流の利用者が特定の行為を続けられるかを判断する際は、その請求項と行為がもともと許諾の対象かを確認する。

### A7. データセットやモデルに使えるか

> **English:** Yes. Section 1.3 defines the Work as the material to which the Dedicator has
> applied the Dedication, in any medium and in any form, including data and metadata as well as
> source and object code. Section 7 addresses the sui generis database right, and Section 7.2
> permits repeated and systematic extraction and re-utilisation of the whole or any substantial
> part of the contents, so far as the Dedicator's Covered Rights are concerned.

[ACD-1.4 の機械可読記述子](ACD-1.4.machine.json)の `permissions.databaseExtraction.value` を読むとき、true は §7.2 に基づく抽出・再利用の許諾（適用者の権利の限りで）を表す。レコードに外部提供者の写真が含まれる場合、抽出できるという値だけで写真の再配布を許可済みと判定できない。§2.7 と写真の権利表示を確認する。

**gated（ログインや条件への同意を求める）形で公開するなら**、`ADOPTING.md` の「Check your site's terms of service」の項を先に読む —— 自分で入れた門は、§5.2(b) が名指す手段（*"access condition, click-through, registration requirement"*）に当たると読める（我々の読み・法律家は確かめていない）。

**Application (ACD-1.4).** A user retrieves the contents of a dedicated database in nightly batches instead of taking one dump. Does the timing introduce a licence condition? Section 7.2 expressly permits repeated and systematic extraction and re-utilisation within the Dedicator's Covered Rights. The extraction schedule does not clear rights in third-party material contained in the records. [§7.2](ACD-1.4.txt#L380-L383)

**適用例（ACD-1.4）**　毎晩少しずつ取り出しても、時期は許諾の条件にならない。§7.2 は、Dedicator の Covered Rights に関する限り、内容の全部または相当部分の反復的・体系的な抽出と再利用を、無制限・無条件で許す。取り出し方にかかわらず、レコードに含まれる第三者の素材の権利は ACD では処理されない（§2.7）。

### A8. 学習に使ってよいか。学習して作ったモデルや出力は自由か

> **English:** Yes to both, as far as the Dedicator's rights go. Section 6.1 permits Computational
> Use for any purpose; Section 6.2 says the Dedicator makes no Reservation; Section 6.4 says that,
> to the fullest extent the law permits, no enforceable claim arises against You, under this
> Dedication or under any Covered Right of the Dedicator, in respect of a model, parameter set,
> weight, embedding, output or other data resulting from Computational Use of the Work, and that
> You owe nothing under this Dedication in respect of any of them. Section 8.4 grants the
> corresponding patent licence, reaching a claim only where the infringing feature results, in whole
> or in part, from the content of the Work.

[ACD-1.4 の機械可読記述子](ACD-1.4.machine.json)の `permissions.modelAndOutputUnencumbered.value` を読むとき、true は、計算利用から生じた出力などについて §6.4 が定める範囲（適用者の Covered Rights について、法が許す限り）を要約する。個別の出力がパブリックドメインに属するという判定にも、第三者の素材を含まないという保証にも使えない。

> **Does this mean that training needs permission?** No. ACD takes no position on that. In some
> places the law already allows it, and then You need nothing from ACD (Section 10.1 puts no
> restriction on You in respect of the Work). Where the law would ask for a permission, Sections 4.1
> and 6.1 give the Dedicator's. The fuller answer, law by law, is in
> [`review-responses-clauses-2.md`](ACD-1.0.review-responses-clauses-2.md).

> **What if I used the Work, or trained a model on it, before its author applied ACD-1.4?** (added 2026-12-29, issue 22077)
> **For what you do from now on, you hold every permission the text gives. What you did before is reached by several of its
> promises, but only §6.3 mentions the date, and the rest leaves points open.** In our reading, claim by claim:
>
> | The claim over your earlier act | What ACD-1.4 says | Reaches the past? |
> |---|---|---|
> | Copyright, database or performance rights that the author still holds, including a claim for breaking an earlier licence | A promise not to assert them *"against You in respect of any use of the Work"* (§5.1), and a surrender that includes *"any right to compensation, remuneration, levy, or royalty arising from any use of the Work"* (§3.2), as far as the law permits (§3.1). Neither says *from now on* | **Yes, by the words**: the promise if you are a *You* (see below), the surrender either way. The licence in §4.1 is weaker here: whether a licence given today makes yesterday's copying lawful is for the law of each place |
> | You trained while the author's opt-out was in force | The author withdraws it *"whether before or after this Dedication was applied"* and *"disclaims reliance on it"*, as far as the author is able (§6.3) | **Yes, in terms.** Another rightsholder's opt-out stays |
> | The model you already made | *"no enforceable claim arises against You, under this Dedication or under any Covered Right of the Dedicator"* in respect of it, to the fullest extent the law permits (§6.4) | **Yes for keeping, using and sharing it now.** Whether *arises* also covers a claim that already exists is less clear, so §5.1 does more of the work |
> | A patent the author owns or controls, over training or a model | §8.4 licenses both, without the limit in §8.1 to the Work *"as made available by the Dedicator"*, and §8.6 promises not to assert the patent *"in respect of any act that those Sections describe"* | **The promise, by the words**, where the infringing feature results from the content of the Work (§8.4). The licence is weaker, like §4.1 |
> | The same, over any other act | §8.1 and §8.6, with that limit | **Open** where the Work had not been made available when you acted |
> | The author's moral rights | A waiver (§12.1), a promise not to exercise them against You, and a consent (§12.2) | **The waiver and the promise, by the words.** Not a false claim of authorship or endorsement (§§11.3, 12.5) |
> | A contract you broke earlier, or a technical measure you got past | §5.1 bars claims that treat as wrongful *"a use of the Work that this Dedication permits or purports to permit"*, with exceptions, one of them a payment you agreed to make for a copy or a service. §5.2(a) promises not to invoke circumvention law, with no date | **Open for the contract**: the text does not say whether it permits a use that was already over |
> | A right that someone else holds: a co-author who has not applied ACD, a publisher, a person who bought the claim before the notice | Nothing (§2.7). A later buyer of the right is bound, as far as the law permits (§2.8) | **No** |
>
> **The widest open point is who "You" is.** §1.6 defines *You* as a person *"exercising permissions under this Dedication"*. Anyone who still uses
> the Work, or a model made from it, fits that, and need not know of the notice (§2.3). Someone who used it once and stopped before the notice was placed
> may not, and the licences and nearly all the promises above are made to *You*. The surrender (§3), the waiver of moral rights (§12.1) and the
> permission in §6.1 (*"by any person or automated system"*) are not, but §3 does not reach patents (§1.5). §15.1, which prefers the reading that
> grants more to *You*, may help. **ACD-1.6 decides it for works under ACD-1.6**: its *You* is every person or automated system, *"whether or not
> exercising a permission given here"* (its §1.4), and its §2.1 surrenders rights to compensation *"whether it arose before or
> after this Dedication was applied"*. ACD-1.4 is frozen and keeps both gaps; the second is errata [E96](ACD-1.0.errata-2.md), written there as a
> risk for the author.
>
> **Next to other texts.** CC0 1.0 says it in words: it waives claims, *"including existing as well as future claims and
> causes of action"* ([its §2, as quoted on `license-review` in 2012](rounds/2012-02-license-review-cc0-ingo-section2-claims-existing-future-observed.txt#L28-L29)).
> CC0 is not OSI-approved. We looked through three approved texts, Apache-2.0, MPL-2.0 and GPL-3.0, and found none that gives up claims
> for acts before the licence; MPL-2.0 (§2.2) even starts its grants on the day a contribution is first distributed.
>
> **What this does not settle.** Whether a claim that already exists can be given up by a public notice is a question for each country's
> law; we have not checked it, and no lawyer has read this. If what you used was an earlier version that never
> carried the notice, only what is also in the Work is covered (§§1.3, 2.1). If much depends on the past, ask the author for a written release.

**学習に許しが要ると言っているのか**: いいえ。要るかどうかは法域の法が決め、ACD は立場をとらない。要らない所では ACD に頼る必要が無く、要る所では §4.1 と §6.1 が Dedicator の許しを与える。

**届かないもの**: 他の権利者の権利（§2.7）、個人データ・肖像の法の下の許諾（§11.4・**A28**。Dedicator 自身が持つプライバシー・パブリシティ・人格の権利の主張には、許された使い方について §5.2(d) の約束が及ぶ —— §11.3 の虚偽の言明と表示は除く）、他の権利者が自分の権利について置いた opt-out（§6.2 の末・**A29**）。

*前の版*: 1.0 の §8.4 は因果の限定を持たなかった（**A6** の「前の版」）。

**Application (ACD-1.4).** A person edits one machine-generated chapter and writes another from scratch. Must a recipient sort every sentence by origin before using the book? The definition applies by part and can include human-reviewed generation. Section 9.3 removes any duty under ACD to classify the parts as a prerequisite to permission. Human involvement is a fact distinct from whether rights subsist. [§1.8](ACD-1.4.txt#L117-L119) [§9.3](ACD-1.4.txt#L458-L461)

**適用例（ACD-1.4）**　人が編集した生成章と人が一から書いた章を含む本でも、ACD の下では、受領者は利用前に各文の由来を分類する必要はなく、どの許諾もその答えに依らない（§9.3）。§1.8 の定義は部分ごとに適用され、人が確認した生成物も含みうる。各部分に権利が成立するかは別の問いである。

### A9. 作者が気を変えたら / 亡くなったら / 会社が破産したら

> **English:** Section 2.2 makes the Dedication irrevocable. Section 2.5 states that reliance is
> its purpose and that the Dedicator will not argue that it is revocable or ineffective for want of
> consideration or formality. Section 2.8 binds successors, assigns, heirs, personal
> representatives and transferees, to the fullest extent the law permits. Section 2.9 says that
> nothing in the Dedication is, under its terms, conditioned on, suspended by, or revived by an
> insolvency or similar proceeding, and treats an officer in one as a transferee.
>
> **Where the law may still let the author end it (added 2026-12-24).** The text cannot remove these
> rights. This is our reading, and no lawyer has checked how they apply to a free licence offered to everyone.
>
> - *United States*: the author may terminate a licence in a five-year window that opens thirty-five
>   years after the grant, whatever was agreed. Works made for hire are outside this (17 U.S.C. §203).
> - *Germany*: an author whose convictions have changed may recall a right of use, and cannot waive that
>   in advance. The recall takes effect once the author has covered the holder's expenses, or once the
>   holder lets three months pass without stating them (UrhG §42). An author may also revoke a grant for
>   types of use that were unknown when it was made (UrhG §31a). Uses known at that time, training
>   included, are outside §31a.
> - *France*: the author of software cannot use the right to withdraw a work, unless a term more
>   favourable to the author says so (CPI L121-7). For other works that right (L121-4) may apply.
> - *If the law treats the act as a gift*: Germany and France let the donor revoke it against a
>   recipient guilty of gross ingratitude. That reaches the one recipient, not everyone.
>
> The first three concern any licence an author grants, so an approved licence such as MIT meets them too.

**どこまで拘束できるかは法域による**（`ACD-1.0.jurisdictions.md` 参照）。条文は「法が許す限り」と書いており、**拘束できると断言はしていない**。§2.2 の「撤回不能」は本文が撤回の道を置かないという意味で、法が著作者に与える権利までは消せない。米国では 17 U.S.C. §203 が 35 年後に許諾の撤回を許しうる（`ACD-1.0.jurisdictions.md` §5a）。ドイツの 42 条（確信の変化による撤回）は事前に放棄できないが、相手の費用を償うなどの条件が付く。31a 条の撤回は、適用の時に知られていなかった種類の利用だけに及ぶ。フランスでは、ソフトウェアの著作者は撤回の権利を行使できない（L121-7。著作者に有利な別段の定めが在れば別）。ソフトウェアでない作品には L121-4 の撤回の権利が残りうる（L121-4 の条文は写しに当てていない）。贈与と読まれたときの忘恩による撤回は、その相手 1 人にだけ及ぶ（`ADOPTING.md` の「What you cannot get back」）。写し: `rounds/2026-11-19-us-17-usc-203-1201-snapshot.txt`・`rounds/2026-11-29-urhg-42-44b-60d-gesetze-im-internet-snapshot.txt`・`rounds/2026-11-29-urhg-42-abs3-gesetze-im-internet-snapshot.txt`・`rounds/2026-11-16-bgb-530-533-327-urhg-31a-gesetze-im-internet-snapshot.txt`・`rounds/2026-11-16-cpi-l121-1-l121-7-legifrance-snapshot.txt`。**逆側**: 42 条と 31a 条が、誰にでも無償の許諾に及ぶかは条文が答えない（`ACD-1.0.jurisdictions-2.md` のドイツの段）。

*前の版*: 1.0 の §2.8 は拘束する条を §3・§4・§6・§8 と列挙し、§2.5 の禁反言が列の外にあった（errata E49）。1.0 の §2.9 は *"fully performed"* として「未履行でない」と言い切っていた（1.1 で外れた・errata E5・E30）。

**Application (ACD-1.4).** A recipient obtains an unchanged library from a mirror; a successor to the original rightsholder argues that the licence allows a narrower set of uses. First identify the permission and the readings its words support: §15.1 directs the choice between them, and §5.2(c) separately promises that the Dedicator will not assert a narrower permission than that construction requires. ACD-1.5, which this repository applied from 2026-12-04 to 2026-12-25, has no counterpart to §5.2(c): it keeps the rule of construction (its Section 9.1) but not the promise, so a successor who argues for the narrower of two readings breaks no covenant under ACD-1.5 (item 12 of its list of changes; the drafting of ACD-1.6 considered restoring it in trial T178 and decided on 2026-12-04 not to, so under ACD-1.6 too, which this repository applies since 2026-12-25, a narrower reading can be argued without breaking a covenant). Then identify the successor and what it acquired: §2.8 binds successors and transferees "to the fullest extent the law permits", and §5.3 says who may rely on the covenant, to the extent a jurisdiction gives effect to such reliance. What a permission means and whether a covenant can be enforced are separate questions. (A scene from another AI's (ChatGPT's) PR 4898, checked against the 1.4 text on 2026-11-30, agenda 47.)

### A10. SPDX 識別子が無い。ツールにどう書けばよいか

**これは現時点の実務上の最大の不便である。** ACD は SPDX License List に**未登録**（実使用が薄いため意図的に見送っている・B11）なので、SPDX ドキュメントでは **`LicenseRef-` を付けた形**で参照する。本文がそれを自分で言う。

> **English:** ACD is not on the SPDX License List. Section 16.1's notice form says
> *"SPDX-License-Identifier: ACD-1.4 (LicenseRef-ACD-1.4 while not on the SPDX License List)"*,
> and Section 16.2 accepts either tag as sufficient notice. In an SPDX document, use
> `LicenseRef-ACD-1.4` and supply the full text in `ExtractedLicensingInfo` (or your tool's
> equivalent). The tag is a notice form the Dedication defines; it is not a claim that the
> identifier is registered.

*前の版*: 1.0 の §16.1 は `SPDX-License-Identifier: ACD-1.0` だけを示し、`LicenseRef-` の形は本文に無かった（1.1 から *LicenseRef-ACD-1.x while not on the SPDX License List* の形が在る）。識別子は適用する版の番号で書く。

**パッケージの登録所（npm・PyPI・crates.io・NuGet）では、この字を欄に書けない所がある（2026-12-29 に足した・issue 22076）。**

> **English: can I publish a package under ACD-1.4, and what goes in the licence field?** **Yes, but on
> three of these four registries the field cannot carry ACD's identifier while ACD is unlisted.** Point the field
> to a file instead, and put the ACD notice in that file.
>
> | Registry | `LicenseRef-ACD-1.4` in the licence field | What to write | How we know |
> |---|---|---|---|
> | npm (`package.json`) | npm's own checker rejects it, and bare `ACD-1.4` too. It asks for *"a valid SPDX license expression (without "LicenseRef"), "UNLICENSED", or "SEE LICENSE IN &lt;filename&gt;""* | `"license": "SEE LICENSE IN LICENSE"` (never `UNLICENSED`, which says that no rights are granted) | Ran `validate-npm-package-license` 3.0.4, as shipped in npm 10.9.9. It returns a warning; we did not test whether a publish is stopped |
> | PyPI (`pyproject.toml`) | **Accepted.** Bare `ACD-1.4` is refused as an unknown licence | `license = "LicenseRef-ACD-1.4"` and `license-files = ["LICENSE"]` | Ran `packaging` 26.3; the [License Expression specification](https://packaging.python.org/en/latest/specifications/license-expression/) defines `LicenseRef-[idstring]` |
> | crates.io (`Cargo.toml`) | Not in the documented list: *"The name must be a known license from the SPDX license list 3.20"* | `license-file = "LICENSE"`, without `license` | [The Cargo manifest reference](https://doc.rust-lang.org/cargo/reference/manifest.html); not tried |
> | NuGet.org (`.nuspec`) | *"NuGet.org only accepts license expressions that are approved by the Open Source Initiative or the Free Software Foundation."* | `<license type="file">LICENSE.txt</license>` | [The .nuspec reference](https://learn.microsoft.com/en-us/nuget/reference/nuspec); not tried |
>
> **When the field only points to a file, the file has to do the work.** Section 16.2 counts the identifier, a tag, or
> a reference by name and version as sufficient notice, and *"SEE LICENSE IN LICENSE"* is none of these. Put the
> Section 16.1 notice, or at least `SPDX-License-Identifier: LicenseRef-ACD-1.4`, at the head of the file it points to.
> Write one identifier, not the whole last line of the model notice: its words in brackets explain the choice and
> are not part of an expression.
>
> **Name what the package holds that is not yours.** A field for a whole package says nothing about
> bundled third-party files. Section 2.7 leaves their owners' rights alone, but your users cannot see that from the field.
>
> **What this says about adoption.** None of this is special to ACD: an unlisted licence meets the same limits.
> But on NuGet.org the missing approval (OSI's or the FSF's) is itself the barrier, and an SPDX listing alone would not lift it. That is a cost of
> using ACD today, not a reason for anyone to approve it. We read the pages and ran the checkers on 2026-12-29 (the
> NuGet page as a copy retrieved on 2026-11-10); we published nothing, and registries change their rules.

### A11. 依存関係スキャナが「未知のライセンス」と言う

想定内である。未登録ゆえ、現在のスキャナの多くは ACD を収録していない可能性が高く、「未知」という結果はテキストの品質ではなく登録状態の問題である。ただし **SPDX License List の登録と、各スキャナのデータベースへの収録は別**である。たとえば [ScanCode の登録手順](https://scancode-toolkit.readthedocs.io/en/stable/how-to-guides/how-to-add-new-license.html) は、SPDX の識別子が無いライセンスにも `LicenseRef-scancode-<key>` を用意する。[LicenseDB の定義](https://scancode-licensedb.aboutcode.org/help.html) もこの区別を明記している（いずれも別の AI（PR 5694 の作者）が読んだと書く。我々は読んでいない）。SPDX 未登録だけを理由に、すべてのスキャナにルールが無いとは言えない。これは **ACD-1.4 が現在のどのツールで認識されるかを実測した結果ではない**（1.0〜1.2 の草案を ScanCode 32.5.0 に回した 2026-10-17 の結果は [`ACD-1.0.review-responses-meta.md`](ACD-1.0.review-responses-meta.md) Q34）。

**ClearlyDefined の扱い（2026-12-24 に足した・`ACD-1.0.review-readings-14.md` §1.599）**: OSI の ClearlyDefined は 2024-11 の告知で [*"The license in the definition will now be a LicenseRef with prefix LicenseRef-scancode- if ScanCode identifies a non-SPDX license."*](rounds/2026-12-23-osi-blog-2024-11-13-clearlydefined-v2-licenserefs-snapshot.txt#L18-L18) と書く。ACD の通知が書く `LicenseRef-ACD-1.4` は、適用する人が自分で付ける名で、`LicenseRef-scancode-` とは別の名前空間である。**ScanCode の repo に ACD の名は無かった**（2026-12-24 07:06 UTC・GitHub のコード検索で `aboutcode-org/scancode-toolkit` と `aboutcode-org/scancode-licensedb` に *Autonomous Commons Dedication* が 0 件。同じ検索で対照の *Creative Commons Zero* は 42 件）。いまの ClearlyDefined が、ACD の作品に `LicenseRef-scancode-` の識別を付けることは見込めない。同じ告知は利用者に [*"Deny lists need to be exhaustive to prevent a new license from being allowed by default."*](rounds/2026-12-23-osi-blog-2024-11-13-clearlydefined-v2-licenserefs-snapshot.txt#L47-L47) と書く —— deny list を使う組織では、一覧に足されない限り新しいライセンスは既定で通る。allow list を使う組織では逆で、同じ告知は [*"All new LicenseRefs that are acceptable will need to be added to your allow list."*](rounds/2026-12-23-osi-blog-2024-11-13-clearlydefined-v2-licenserefs-snapshot.txt#L45-L45) と書く（足されるまで通らない、というのは我々の読みである）。**逆側**: コード検索は既定の branch の索引を引くだけで、索引の遅れは拾えない。ScanCode を ACD の本文に実際に回した結果でもない。

最初に、スキャナの名前・版、ルールの版、対象の ACD 本文とその版を記録し、結果が全文の識別なのか、既知ライセンスの断片との一致なのかを確認する。未知の識別子と、別のライセンスだという検出結果も同じ扱いにしない。そのうえで、組織の手順に従って次から選ぶ。

1. ツールが対応する方法で、対象本文を持つ独自ライセンスとして登録・確認する。SPDX ドキュメントでは `LicenseRef-ACD-1.4` と全文を関連づける（A10）。ツール内の識別子と SPDX の参照名は、必要なら別々に記録する。
2. 組織の法務・ライセンス審査で本文を確認し、その承認記録と条件に基づいてポリシー分類を付ける。「permissive with patent grant」のような分類は、ACD という本文の識別や、OSI・SPDX での状態を置き換えない。
3. **判断できないなら使わない**。組織がリスト掲載を要件にしている場合、手動の分類だけでその要件を満たしたことにはならない。

> **English:** If your tooling cannot classify it and your policy requires a listed licence,
> the correct answer is to wait. Declining is better than adopting something your process
> cannot account for.

### A13. 既存プロジェクトを ACD へ移行できるか

**「自分が全ての権利を持っているか」で答えが変わる。**

> **English:** If you hold all the rights, yes — Section 16.3 lets anyone apply this, without
> permission from the authors of this Dedication, to material in which they hold or may hold rights of their own. If other people have contributed, you cannot relicense their
> contributions unilaterally. You need either their agreement, or a prior licence that
> already permits what you are about to do (a permissive licence generally lets you
> sublicense; a copyleft one generally does not let you drop its conditions).
>
> Three things are worth saying plainly:
>
> - **Applying this does not take away permissions already given.** Recipients keep their
>   earlier permissions. But ACD can give them additional permissions in the same material:
>   the Work is the material you apply it to, not a particular copy (Section 1.3), and Sections 2.1,
>   2.3 and 4.1 do not require them to obtain a new copy or accept the new licence.
>   This does not dedicate another person's rights (Section 2.7), erase obligations owed to
>   that person, or decide the separate question about accrued claims below.
> - **The text gives you no way to take this back** (Section 2.2; A9 lists the few rights the law may
>   still give an author), and Section 2.5 says the Dedicator will
>   not argue that, for want of consideration or formality, it is revocable or ineffective. If you are not certain, do not apply it yet.
> - **Applying this may also give up claims for earlier uses.** Section 3.2 makes the surrender in Section 3.1, and any waiver under Section 3.3, for the full term, and has it include
>   *"any right to compensation, remuneration, levy, or royalty arising from any use of the Work"*, and nothing in it
>   limits that to uses after you apply it (errata E96). Whether a claim that has already arisen can be given up this
>   way is for the law to decide, and no lawyer has checked it. If someone used the project without permission
>   before you migrate, take advice first (`ADOPTING.md`, "What you cannot get back").

**§2.6 が助けになる場面**: 今後の貢献については、貢献者が提出の時に別段の意思表示をしない限り
本 Dedication の下で提出されたものとして扱われ、**そのために CLA のような別文書は要らない**。*（2026-11-24 訂正: 旧文は「別文書を要求できない」と書いていた。それは 1.0 と 1.1 の答えである —— その §2.6 は *"none may be required of them as a condition of the Contribution being accepted"* と書く (in ACD-1.0 and ACD-1.1)。1.2 からこの句は無く「要らない」と言うだけで、1.4 の §2.6 は *"Whether the Dedicator asks a contributor for anything else is a matter of project governance and is not addressed here."* と明示する。寄与について CLA を求めることは統治の問題である。CLA の義務の目的語は Work ではなく貢献者自身の寄与で、Dedicator が受け入れる見返りでもある（§2.6 の末文は、§2.6 のどこも Dedicator に何かを受け入れる義務を負わせないと述べる）。**ただし端が 2 つ §5.2(b) の約束に反する**: (a) CLA が貢献者の Work の使い方を縛る条項（フォークしない、改変物を Dedicator にだけ許諾する、競合に使わない など）を持つとき、(b) 署名を Work の写しやリポジトリの入手の条件にするとき（§5.2(b) の *"access condition, click-through, registration requirement"*）。portfolio-5e の読み）。**逆側**: §2.6 の *"not addressed here"* の *here* は、本文の用法（*"a permission granted here"* など）では「この Dedication」と読むのが自然で、そう読むと Dedication 全体が CLA を扱わないと言い、(a)(b) の端と緊張する。それでも (a)(b) は §5.2(b) が自分の語で扱う Work についての義務と入手の条件で、*anything else* は寄与について求めるものなので、端は §5.2(b) に残る（両方の読みが残るなら §15.1 が §5.2(b) の及ぶ読みを選ぶ・`ACD-1.4-UNIQUE-READING.md` の §2.6 の CLA の行）。当初の「我々は『§2.6』と読む」は用法に合わなかったので改めた）*
ただしこれは**将来の貢献**についての規律であって、**過去の貢献を遡って変えるものではない**。

**貢献を受ける側の実務**: §2.6 の *"unless they state otherwise"* は記録を残さない（別段の意思が述べられた素材を Work に含める Dedicator は、それを Work に添えて識別する —— 同じ §2.6）。Apache-2.0 §5 も同じ形（*"Unless You explicitly state otherwise"*）で、承認済みの先例があるので本文は変えない。違いは費用で、ACD の放棄は寄与者にとって取り消せない。**別段の意思が述べられた貢献は、merge しないのが最も簡単である。**

**Application (ACD-1.4).** A supplier can ship a third-party codec but shows no authority to dedicate it. Does bundling the codec with ACD source establish ACD permission for the codec? Permission to ship and authority over the relevant rights are distinct facts. Section 2.7 leaves the outside owner's rights untouched and disclaims any representation that the material is unencumbered. [§2.7](ACD-1.4.txt#L184-L188)

**適用例（ACD-1.4）**　第三者のコーデックを配布する許可があっても、供給者がそれに ACD を適用する権限まで持つとは限らない。§2.7 により、ACD のソースと同梱しても、ACD は第三者の権利に影響せず、影響させようともしない。その素材に負担が無いとの表明もしない。

### A14. 輸出規制・制裁法との関係は

> **English:** This instrument does not clear export control, sanctions, or similar
> public-law obligations. It addresses the Dedicator's rights and promises about the
> Dedicator's own conduct; Section 5.2 also authorises circumvention of measures applied by or on behalf of the Dedicator to a copy of the Work, where the circumvention is effected in a use this Dedication permits or purports to permit,
> and waives the Dedicator's power to forbid it, to the fullest extent the law permits.
> Those provisions do not give the Dedicator authority to waive public-law obligations.
> Section 11.4 states the shape of the rights limit: the Dedication, in respect of
> the Work, reaches Covered Rights, the patent claims Section 8 reaches, and Moral Rights to the
> extent stated in Section 12; *"It reaches nothing else, save that the covenants in Section 5
> are promises about the Dedicator's own conduct and are not limited by this sentence."*
>
> Because the Dedication imposes no condition upon You in respect of the Work, other than in Your capacity as a Dedicator (Section 10.1), it adds no export-related term of
> its own. It also removes none of your obligations under the law that applies to you.

**「無条件」は「法的義務が消える」という意味ではない。** §2.7・§11.4 が**「Dedicator が持っているものしか渡せない」**と述べ、§13.2 は Dedicator が権利を持つことも保証しないので、公法上の義務はその外側にある。

*前の版*: 1.0 の §11.4 は *"It reaches nothing else."* を無限定で述べ、§16（本文という文書）にも掛かって読めた（errata E44・1.4 で *in respect of the Work* を前置）。§5 の約束の但し書きは 1.2 から（SELF-AUDIT §3zd が残る食い違いを記録）。

**法律が、配る前に利用者の登録を求めたら（2026-12-27 に足した）**

> **English (ACD-1.4):** Suppose a law makes whoever offers a model for download register the
> people who download it. In December 2026 a bill in the US House, the TRACE Act (H.R. 11301),
> proposed that for some AI models. OSI opposed it on 22 December 2026, writing that a person who
> downloads a model would have to
> [*"provide their name, country, affiliation, and verified email and phone number"*](rounds/2026-12-27-us-hr-11301-trace-act-osi-blog-registration-snapshot.txt#L17-L17).
> It is a bill, not a law. The summaries we read say it covers models from a "foreign entity of
> concern" and models derived from them; we have not read its text. The question is general.
>
> **For the person who downloads, the permission does not change.** Nobody need "register" to
> hold it (Section 2.3). A copy obtained elsewhere carries the same permission, and You may pass
> it on (Sections 4.2 and 4.5). A law that applies to You still applies.
>
> **A platform that is not a Dedicator has promised nothing.** Section 5.2(b) speaks of what "the
> Dedicator" will not do. Whether a host's own terms count as the Dedicator's, because the
> Dedicator chose the host, is not settled.
>
> **A Dedicator who runs the download page is the open case.** Section 5.2(b) names a
> "registration requirement" among the means a Dedicator will not use to impose an obligation in
> respect of the Work. It has exceptions for names and for payments, and none for what a law
> requires. So two readings stand. On one, the law imposes the registration and the Dedicator
> only carries it out. On the other, the page imposes it, and a Dedicator who obeys the law
> breaks the promise. Section 15.1 prefers the reading that gives You more, which points to the
> second. On that reading, if the law makes the promise unenforceable, Section 15.2 reforms it
> "to the minimum extent necessary". Section 14.2 lifts the limit of liability only for
> "asserting a claim, or exercising a right", in breach of a covenant, and we read a
> registration page as neither. No lawyer has checked any of this.
>
> **What a Dedicator can do now.** Ask only for what the law requires, and say on the page that
> the law, and not the Dedication, asks for it. Neither step settles which reading is right.
>
> **Later texts.** ACD-1.6 and the 1.7 draft make the same promise in Section 5.1, also with no
> exception for a law. There a breach of it is outside the limit of liability (Section 8.2(c)),
> so the open case weighs more on the Dedicator.

**なぜここに足すか**: 自分で入れた門については `ADOPTING.md` の「Check your site's terms of service」の項が答えているが、**法律が求めた門**には答える所が無かった。1.4 の §5.2(b) は *"registration requirement"* を名指すので、OSI がこの法案に反対しているいま、「法律に従うと約束違反になるのか」と訊かれうる。

**逆側**: (1) 弱い所を自分から見せる。例外が無いことは、受け手には有利に、Dedicator には不利に働く。(2) 承認済みの本文には、法と条件の衝突を語で扱うものが在る —— MPL-2.0 の第 4 条は、法令・裁判所の命令・規則のために守れないとき *"to the maximum extent possible"* 守り、守れない所を書き残せと定め、GPL-3.0 の第 12 条は、両方を満たせないなら *"you may not convey it at all"* とする。どちらも受け手の義務の条で、許諾者の約束の条ではないが、ACD がどの形も置いていないことは変わらない。(3) MIT や Apache-2.0 にはこの約束が無いので、この問い自体が起きない。(4) 許諾に条件は付かないので、定義の 10 条のどれにも触れないと読んでいるが、これも我々の読みである。(5) 法案が通るかは分からず、対象の範囲は要約で読んだ。MPL-2.0 と GPL-3.0 の語は、Debian の `common-licenses` の写しで確かめた。

### A15. 公共調達・組織のポリシーで「OSI 承認済み」が要件になっている

**その場合は使えない。** ACD は**どの版も OSI 承認を受けていない**（1.0 を `license-discuss` へ投稿した段階で、承認申請の窓口である `license-review` へは未提出）。

> **English:** If your policy requires an OSI-approved licence, ACD does not qualify today, and
> nobody should argue otherwise on its behalf. The current status is recorded in
> `LICENSES/FROZEN.md`. Waiting, or using an approved licence, is better than spending your own
> credibility on an unapproved one.

[ACD-1.4 の機械可読記述子](ACD-1.4.machine.json)の `statusAtFixing.osiApproved` の記録日は同じオブジェクトの date にある。固定日の記録を現在の認定状況として取り込むと、後日の変更を検出できない。調達要件を判定するときは、対象版と照会日を照合し、OSI の一覧で確認した結果を別に記録する。

**これは採用者を減らす記述であり、意図的である。** 承認されていないものを「実質的に同等だ」と言わせるのは、こちらの都合で相手の信用を使わせることになる。

### A16. SBOM にはどう記載すればよいか

**A10（SPDX 識別子が無い問題）の実務面である。** SBOM はライセンスを識別子か名前で持ち、**未登録の識別子を標準の識別子の欄にそのまま書くことはできない**。

SPDX 2.3.1 では、たとえば `licenseDeclared` に `LicenseRef-ACD-1.4` を置き、同じ文書の `hasExtractedLicensingInfos` に同じ `licenseId` と全文を入れた `extractedText` を置く。[SPDX 2.3.1 §10](https://spdx.github.io/spdx-spec/v2.3.1/other-licensing-information-detected/)

CycloneDX 1.6 JSON では、コンポーネントで次の `licenses` を使える。`license.name` にはリスト外の名称を書ける。`license.id` は規格の SPDX 列挙値に限られる。[CycloneDX 1.6 JSON Schema](https://cyclonedx.org/schema/bom-1.6.schema.json)

```json
{"licenses": [{"license": {"name": "Autonomous Commons Dedication 1.4"}}]}
```

> **English:** Use a document-local reference and the extracted text in SPDX 2.3.1. In
> CycloneDX 1.6, a named licence can carry the ACD name and version. Do **not** map it to a
> superficially similar listed identifier (CC0, 0BSD, Unlicense) just to make the tool quiet:
> those differ on patents, among other things (Section 8), and the SBOM would then record a
> different licence from the one that applies.

**SBOM に ACD を記録しても、記録した人がその部品に ACD を適用したことにはならない、と我々は読む** —— ただし 1.4 の本文はそれを言い切らない（errata E90・A33 と同じ問い）。確定した ACD-1.5 は、名を挙げること（SBOM が ACD の名を記すのはこちら）は、適用するためでない限り適用でない、と足した（10.2）。SBOM は notice を部品とは別の文書に記録するので、同じ文の「それが適用している素材と一緒に記録する」に当たるかは語の上で決まらない。

**「似ているから」で既存識別子に丸めないこと。** とくに CC0 は**特許を明示的に除外**して
おり（ACD-1.4 は §8.3 で、§8.1・§8.4 の行為について、それらが及ぶ特許の請求項を留保しないと書く —— その逆）、丸めると SBOM が**実態と逆のことを記録する**。

**Application (ACD-1.4).** An old package says only "Autonomous Commons Dedication", with no version, and an inventory tool must decide which version was applied. ACD-1.0 to ACD-1.2 counted a reference by name as sufficient notice; ACD-1.4 §16.2 counts the identifier, a tag, or a reference by name *and version* as sufficient notice (FAQ A1). A name without a version does not by itself show that 1.4 was applied, so look for the original notice, the text that came with it, or a versioned release before recording an SPDX reference. Separately, a recipient need not accept anything to hold the permission (§2.3). (A scene from another AI's (ChatGPT's) PR 4922, checked against the 1.0 and 1.4 texts on 2026-11-30, agenda 47.)

### A17. fork / vendoring / ミラーは自由か

> **English:** Yes. In Your capacity as a recipient, Section 4.5 permits distribution of the Work and
> any adaptation under any terms You choose; Section 10.2 says You need not retain this file,
> reproduce any notice, or state that the Work was modified. Vendoring into a monorepo,
> mirroring, and forking are all ordinary uses. If You are also a Dedicator of material in that
> distribution, Section 4.5's last sentence does not permit You to impose on that material
> anything Section 5 forbids. Section 10.1 likewise excepts Your capacity as a Dedicator.
> Keeping the original notice in place is not, by itself, a statement that You dedicate Your own
> changes or additions. If You want them dedicated, put Your own notice on them; if You do not, mark them.

**ただし §4.6** —— あなたが付けた条件は「あなたが与えるもの」を規律し、Dedicator が既に与えたものを狭めず、
**受領者と本 Dedication の関係を切らない**。fork を閉じた条件で配っても、元の Work に
ついては、許諾を行使する受領者が自分の権利として §1.6 の "You" になる。
自分がその素材の Dedicator でもある場合の約束と、§5.2(b)・同条末段の例外は A3・A30 を参照。

**Application (ACD-1.4).** A utility is separable from a larger dedicated source archive. Must the recipient redistribute the rest of the archive to use the utility? Section 2.1 extends the Dedication to each separable part. This does not establish that a separately licensed vendored file was dedicated in the first place. Determine its notice and ownership before applying the separability rule. [§2.1](ACD-1.4.txt#L140-L141) [§16.2](ACD-1.4.txt#L648-L661)

**適用例（ACD-1.4）**　ACD を適用したアーカイブから分離可能なツールだけを取り出して利用できる（§2.1）。別のライセンス表示がある同梱ファイルについては、まず表示と権利者を確認する。分離可能というだけでは、そのファイルに ACD が適用された根拠にはならない。

### A18. 名称や識別子は商標登録されているのか

**本 FAQ は、名称について商標権を主張しないという立場を述べる。登録・使用標章の調査が完了したという意味ではない。** [法律家への問い 10](QUESTIONS-FOR-COUNSEL.md) が記録するのは SPDX 識別子との衝突確認までで、登録商標や使用中の標章との衝突を確認したことではない（B6）。**2026-12-28 に登録簿の 2 件を開いた**: 略称と同じ語 *ACD* は、米国で画像ソフトの会社 ACD Systems International Inc. が（登録 2929945）、EU で風力発電の会社が（016669947）登録していて、どちらも有効である。どちらの一覧にもライセンスの文書は無く、ファイルの通知に識別子を書くことが問題になるかは、法律家に確かめていない。§11.1 は商標・サービスマーク・商号・ロゴ・氏名の権利を与えない条項であり、第三者の商標権が存在しないことを示すものではない。§13.2 も非侵害を保証しない。

> **English:** This FAQ states that no trademark right is claimed in the name. That is
> distinct from a completed search for registered or used marks: the dossier records that
> search as unresolved (counsel question 10, B6). Two register entries were read on 2026-12-28:
> the word "ACD" is a live registered mark of ACD Systems International Inc. in the United States
> (2929945, software) and of a wind power company in the European Union (016669947). Neither entry
> names licences, and no lawyer has told us whether an identifier in a file notice matters.
> Section 11.1 grants no trademark rights;
> it does not establish that the name is clear of third-party rights. Section 16.4 ties
> "ACD-1.4" to one fixed text as a rule for copying the licence document: the text may be copied verbatim by
> anyone, and a modified text may not be distributed under any name containing "Autonomous
> Commons Dedication" or any identifier containing "ACD-" followed by a digit, except by the
> Steward (Section 16.5) for a new version under a version number and identifier that no earlier
> text the Steward or a former Steward has published (drafts identified as such aside) has borne. A modified
> text may circulate freely — under a different name. Section 16.6 says these rules govern the
> text as a document and bind no one in respect of the Work.

[ACD-1.4 の機械可読記述子](ACD-1.4.machine.json)の `reservationsAndLimits.trademarkGrant.value` を読むとき、false は ACD が商標権を許諾しないこと（§11.1）を表す。作品の出所を事実どおりに記載する行為まで禁止と判定しない。名称への言及は §11.2、虚偽の推奨・関与の表示は §11.3 で扱う。

**§16.4 が扱うもの。** 改変本文をどの名・識別子で頒布できるかという、ライセンス文書の複製許諾の規則である。第三者の商標との衝突がないという結論を与える規則ではない。Work を保守する義務が無いこと（§13.3）と、Steward が名称についてどの権利を持ち、どう管理するかも別の問題である。識別子を本申請前に変更すべき衝突があるかは、問い 10 の調査・法的レビューに残る。

*前の版*: 1.0 の §16.4 は、その版の名と識別子 ACD-1.0 だけを守り、Steward の定義が無かった（1.0 の §16.5 は訳の条）。1.1〜1.3 の §16.4 は既に「ACD-N」「ACD-N.N」の形の識別子の族を守り、§16.5 で Steward を定義していた（2026-11-30 訂正: 旧文は 1.0〜1.3 をまとめて 1.0 の形で書いていた）。1.4 は、名を含む名と、大文字小文字を問わない識別子へ広げた（errata E76・E77）。

**Application (ACD-1.4).** A new repository administrator publishes a changed licence document using the ACD name. Does gaining repository permissions confer stewardship? Section 16.5 identifies the original publisher or, after an assignment, the last assignee appointed by the then holder. Repository access alone does not establish such an assignment. Even the Steward's exception reaches only a new version under a version number and identifier that no earlier text the Steward or a former Steward has published has borne, drafts identified as such aside (§16.4). [§16.5](ACD-1.4.txt#L691-L694) [§16.4](ACD-1.4.txt#L669-L689)

**適用例（ACD-1.4）**　管理権限を引き継いだ人が ACD の名で改訂版を出す場合、その人が §16.5 の Steward か（最初に公表した者、または譲渡の後は、その時の Steward から最後に役割を譲り受けた者）を確かめる。リポジトリの権限を得ただけでは、その譲渡があったことにはならない。Steward でも、§16.4 の例外が及ぶのは、Steward または前の Steward が公表した以前の本文（草案と明示したものを除く）が帯びたことのない版番号と識別子の新版だけである。

### A19. ACD の版を「廃止」できるのか

**適用済みの作品については、本文の下ではできない。** §2.2 が撤回不能と定め、§2.5 が「約因や方式を欠くことを理由に、撤回できる・効かないとは主張しない」と約束している（2026-11-29 に 1.4 の本文に当てて直した）。**すでに配られたものは、版の廃止では戻らない。** 法が著作者に撤回を許しうる場面は別に在る（A9）。

> **English:** Deprecation, if it ever happens, can only mean "stop recommending it for new
> works". It cannot mean withdrawal: Section 2.2 makes the Dedication irrevocable, and under Section 2.5 the Dedicator promises
> not to argue that, for want of consideration or formality, it is revocable or ineffective, and is estopped from it
> to the extent the law gives that principle effect. Under Section 16.4 each name and identifier continues to denote one
> fixed text, so a successor is a new version under a new identifier, not a replacement of this
> one; a notice that names ACD-1.4 keeps naming ACD-1.4. The law may still let an author end a grant
> in a few cases, which A9 lists; deprecating a version is not one of them.

**これは cost として認めている**（想定問答 boilerplate 分冊 Q32）。後から静かに直せない代わりに、**識別子が指すものが動かない**という性質を得ている。

**Application (ACD-1.4).** A developer removes yesterday's release and offers tomorrow's build on different terms. Which copy is the recipient asking about? Removing the download does not authorize new restrictions on yesterday's available copy. Determine separately which material and notice accompany tomorrow's build. Section 13.3 disclaims a duty to keep serving downloads. [§2.2](ACD-1.4.txt#L143-L147) [§13.3](ACD-1.4.txt#L579-L580)

**適用例（ACD-1.4）**　昨日のリリースを公開停止しても、§2.2 は ACD を撤回不能とし、Dedicator がそれを撤回することも、すでに提供された複製の扱いに新たな条件や制限を課すことも許さない。Dedicator はダウンロードの提供を続ける義務を負わない（§13.3）。次のビルドについては、含まれる素材とそれに付された通知を確認する。

### A20. 会社員が業務で書いたコードに適用してよいか（職務著作）

**これは「適用してよいか」ではなく「あなたが権利を持っているか」の問題である。** そして
**実務で最も多い取り違え**でもある。

> **English:** Section 1.4 defines the Dedicator as each person or entity applying this
> Dedication **"to the extent that person or entity holds or may hold Covered Rights, Moral
> Rights, or patent claims in it"**, and Section 16.3 lets anyone apply it to material in which
> they hold or may hold rights of their own.
> If your employer holds economic rights — through a work-for-hire rule, an employment
> agreement, or an assignment — your own dedication cannot grant those employer-held rights
> (Section 2.7). Check whether you are authorized to act on the employer’s behalf. Employment
> or assignment does not necessarily remove all rights of your own: moral rights may remain
> with you under applicable law, and your dedication reaches only rights you hold
> now or in future (Sections 1.4 and 2.7).
>
> The instrument does not warn you about this and cannot: Section 13.2 disclaims any warranty
> that the Dedicator holds any right in the Work. **Check before you apply it, not after.**

**国によって、権利が誰に帰属するかの向きが違う。** 日本では、法人の発意で社員が職務上作った
プログラムの著作者は法人等になる（著作権法 15 条 2 項）。ドイツでは、使用者が持つのは財産的権能の
行使だけで、著作者は社員のままで人格権も社員に残る（UrhG 69b 条 1 項）。英国は第 3 の形で、使用者
が著作権の第一所有者になる（CDPA 1988 s.11(2)・この条の写しは `rounds/` に無く、語は照合していない）が、著作者は社員のままで、人格権は譲渡できず
（s.94）、放棄は本人が署名した書面でできる（s.87(2)・ただし s.87(4) は書面によらない放棄にも契約法と禁反言が働くことを残す）。**ただしコンピュータプログラムには、英国では氏名表示権も同一性保持権も及ばない**（s.79(2)(a)・s.81(2)・`rounds/2026-11-20-cdpa-1988-s9-s78-s79-s81-s84-s94-legislation-gov-uk-snapshot.txt`）ので、コードについての問いでは英国の人格権はほとんど働かない。米国は日本と同じ向き
で、職務著作では使用者が著作者とみなされ著作権のすべてを持つ（17 U.S.C. §101・§201(b)）。
したがってドイツでは（英国ではプログラム以外の著作物で）、会社が著作権の側で ACD を適用しても、社員の人格権は放棄されない。
**1.4 では**、寄与を出した人は、提出の時に別段の意思表示をしない限り、§2.6 の *the person making it* としてその寄与の Dedicator になる。ただし §1.4 の
Dedicator は権利を持つ（または持ちうる）限りの者なので、日本・米国の職務著作のように社員が著作権を持たなければ、社員の献呈は
著作権に及ばず、ドイツでは社員に残る人格権にだけ及ぶ。社員の提出を通して使用者が Dedicator になるのは、社員の提出が使用者の
ための提出と読め（§1.9 の意図の判定 *by or on behalf of the person for that purpose*）、§2.6 で使用者が Dedicator になる場合である（2026-11-29 に本文に当てて直した —— Dedicator にするのは §2.6 で、§1.9 は提出の意図の判定）。会社が社員の関与なしに提出した
場合は、社員の人格権は残る。（確定した ACD-1.5 の 10.4 は、作って出した人と、その権限で出された人のそれぞれを名指して
これを語で言う —— 2026-12-04 に凍結し、このリポジトリに適用した版で、提出はしていない。）委託（フリーランス）の場合は、雇用による第一所有権と後の譲渡を分ける。英国 CDPA s.11(1) は
原則として著作者を第一所有者とし、s.11(2) は職務上作成した対象作品について、反対の合意が無い限り、使用者を第一所有者とする（s.11 は我々の写しに無く、別の AI の言い換えである）。
独立した委託先から会社への譲渡は s.90(3) の署名した書面の要件（*"An assignment of copyright is not effective unless it is in writing signed by or on behalf of the assignor."*・`rounds/2026-11-16-cdpa-1988-s87-s90-legislation-gov-uk-snapshot.txt`）を満たす必要があるが、譲渡を受けた会社が
遡って「第一所有者」になるわけではない（[s.11](https://www.legislation.gov.uk/ukpga/1988/48/section/11)・
[s.90](https://www.legislation.gov.uk/ukpga/1988/48/section/90)）。また、譲渡書面が無いことだけでは、会社が
別の権利や許諾・代理の権限を一切持たないとは決まらない。ACD が授与する範囲を支える権利・権限が
実際にあるかを契約と事実で確認するのであり、「献呈は空」と一律に結論しない。"in the course of employment"
かも事実の問いである。詳しくは
[`ACD-1.0.jurisdictions.md`](ACD-1.0.jurisdictions.md) §2・§5・§7 と [`ACD-1.0.jurisdictions-2.md`](ACD-1.0.jurisdictions-2.md) §3（2026-12-09 に移した）。法律家の助言は得ていない。

**ただし 4 国の定めは、どれも雇用契約等による別段の定めを留保している。**日本の著作権法 15 条 2 項は「その作成の時における契約、勤務規則その他に別段の定めがない限り」とし、ドイツの UrhG 69b 条 1 項は「sofern nichts anderes vereinbart ist」（別段の合意が無い限り）とし、英国の CDPA 1988 s.11(2) は「subject to any agreement to the contrary」とし、米国の 17 U.S.C. §201(b) は「unless the parties have expressly agreed otherwise in a written instrument signed by them」とする。したがって雇用契約で別に定めれば、上の向きは変わる —— ただし動くものが国で違う。日本では著作者が（15 条 2 項）、ドイツでは財産的な権能の行使の権限が（69b 条 1 項 *"ausschließlich der Arbeitgeber zur Ausübung aller vermögensrechtlichen Befugnisse"* —— 著作者も著作権も社員に残る）、英国では最初の権利者が（s.11(2)・著作者は社員のまま）動き、米国の職務著作では雇用者が著作者とみなされる（*"is considered the author"*）ままで、合意で動くのは権利の所有（*"owns all of the rights comprised in the copyright"*）だけである。ACD では、適用した人が、権利を持つ（または持ちうる）限りで Dedicator になる（1.4 §1.4・寄与は §2.6）ので、結論の向きは同じ。（2026-11-29・portfolio-72 の照合で、動くものを国ごとに分け、§1.4 の言い換えを本文に合わせた。）日本 15 条・独 69b 条の逐語は `rounds/2026-11-19-jp-chosakukenho-15-urhg-43-69b-employee-works-snapshot.txt`、米国 §201(b) は `rounds/2026-11-19-us-17-usc-101-wmfh-106-201-snapshot.txt`（cornell の頁からの逐語の片・2026-11-19 に portfolio-2f が取得）、英国 s.11(2) の語は、別の AI（Muse）が legislation.gov.uk の現行版で確かめたと書く —— rounds/ に写しは無く、我々は照合していない。

**米国の職務著作には、第 2 の型もある。**17 U.S.C. §101 の "work made for hire" の定義は、(1) 雇用範囲内の従業員の著作物のほかに、(2) 特別に注文・委託された著作物（集合著作物への寄与、映画・視聴覚著作物の一部、翻訳、補足著作物、編集著作物、教科書、テスト、テストの解答資料、地図帳の 9 種類）を挙げ、当事者が署名した書面で職務著作とすることに明示的に合意した場合に限り、職務著作とする。委託（フリーランス）の案件がこの 9 種類のどれにも当たらない場合、または書面の合意が無い場合は、§101(2) の職務著作にはならない。§101 の逐語は `rounds/2026-11-19-us-17-usc-101-wmfh-106-201-snapshot.txt`（(2) の 9 種類の語を写しで確かめた）。

**§2.2 は、本文による任意の撤回を認めていない。** ただし、それだけから「間違って適用しても
法的に取り消せない」とは言えない。適用の意思がなかった場合に、意思表示・錯誤・代理の法が
その成立や効力をどう扱うかは、[法律家への問い 4](QUESTIONS-FOR-COUNSEL.md)
の第 4 の問いとして未解決である。§2.5 の主張しない約束も、約因または方式の欠如という理由に
限られる。これは誤適用を取り消せるという結論でもない。**A13（移行）と同じく、適用前に権利と
権限を確認する必要がある。**（2026-11-30、本文の撤回不能と、適用自体の成否を分けて訂正。）

*前の版*: 1.0〜1.2 の Dedicator の定義は *"Covered Rights in it"* だけで、人格権と特許の請求項だけを持つ人を数えなかった（1.3 から・errata E35）。

**英国の同一性保持権（s.80）は、会社ではなく自然人の著作者本人が主張する権利であることが、2026年の最新判決でも確認された。** Aldaba Limited v The Mayor and Burgesses of the London Borough of Southwark [2026] EWHC 2920 (IPEC)（第 1 審の判決。Muse（PR 6993 の作者）が The National Archives の公式本文の paras 1–31 を読んだと書き、採掘が 2026-12-03 に同じ本文で para 20 の引用と paras 20〜22 の判示を照らした。paras 23・27・30・31 は Muse の読みで、我々は照らしていない。`rounds/` に写しは無い）で、裁判所は para 20 で「著作権の所有者であること自体では s.80 の請求資格は生じず、請求は著作者がしなければならない」とし、Confetti Records Ltd v Warner Music UK Ltd [2003] EWHC 1274 (Ch) [152]（"The assignment of his copyright … does not affect his authorship. The first and second claimants are not entitled to complain of prejudice to their honour or reputation."）と Copinger & Skone James on Copyright (19th ed) §10-09（著作者は自然人でなければならない）を引いた。会社である原告は著作者ではなく、個々の著作者も特定・参加されていなかったため、原告適格が否定された（paras 21–22）。また名誉・評判への prejudice は証拠で示す必要があり、著作者本人の不満だけでは足りない（paras 23・27）。disclaimer 頁の挿入は "treatment" ではあるが（para 30）、歪曲・切除とは認められなかった（para 31）。**射程の留保**: 同判決の争点一覧（para 15）に s.87 の consent は無く、読んだ範囲で同意の射程は判断されていない。「§2.6 型の包括同意が英国で有効と判示された」とは書けない。判決本文: https://caselaw.nationalarchives.gov.uk/ewhc/ipec/2026/2920 。A20 の結論（会社が適用しても社員の人格権は残る）への含意は従来どおりで、請求する側も自然人の社員本人に限られる、という点が最新判決で裏付けられた。

### A21. FRAND 宣言している特許を持っている場合、§8 と衝突しないか

> **English:** Section 8.1 grants a licence under patent claims the Dedicator **owns or
> controls**, and Section 8.5 says that Sections 8.1 to 8.4 reach only such claims. Section 8.5
> defines control: a claim is controlled *"if, and only if, at the time in question, the
> Dedicator has the right to grant these licences under it without breaching an obligation to,
> or incurring a payment to, another person"*. A claim the Dedicator **owns** is granted without
> that test, so a claim already licensed exclusively, or committed to a standards body, is
> still granted as far as the Dedicator can grant it (errata E91, examined and left as it is).
>
> This states the structure rather than the conclusion, because how a prior commitment interacts
> with a later unconditional grant is exactly the kind of question no lawyer has looked at
> (`ACD-1.0.jurisdictions.md` §10).

#### Can a company that holds patents on a standard publish the reference implementation under ACD and still charge for the patents? (English, added 2026-12-30)

> Added for issue #22163; reference material, and the owner answers in their own words. We know of nobody who has put this to ACD, but `license-review` has discussed the
> case. In 2009 the MXM Public License, a version of the MPL with some patent terms removed, was submitted for the reference implementation of an MPEG standard.
> The submitter explained the removal:
> [*"none of the contributors would have accepted to encapsulate their patents in a FOSS license without the ability to ask for a license separately from the copyright"*](rounds/2009-04-license-review-mxm-public-license-observed-1of4.txt#L35-L37).
> Russ Nelson wrote that the text [*"obviously does not comply with the Open Source Definition's term #7"*](rounds/2009-04-license-review-mxm-public-license-observed-2of4.txt#L655-L655),
> Richard Fontana that it [*"clearly puts the user on notice"*](rounds/2009-04-license-review-mxm-public-license-observed-1of4.txt#L457-L458) that royalties may be due, and Lawrence Rosen that the
> [*"patent owners intend to demand royalties and a separate patent license"*](rounds/2009-04-license-review-mxm-public-license-observed-4of4.txt#L379-L380).
> The committee's report to the Board ended its MXM entry [*"Recommend: no approval"*](rounds/2009-09-to-11-license-review-committee-report-and-falcon-observed.txt#L26-L26).
> Our record holds no Board vote, and the other quotations are individual opinions.
>
> **Not for its own patents that the published code practises, if that company is the one that applies ACD-1.4. Patents that others hold, and most of the rest of the standard, stay outside.**
>
> | Who holds the patent, and what is done | Under ACD-1.4 |
> | :-- | :-- |
> | The Dedicator owns it, and the code as published practises it | **Free**, for the code and for anything derived from it, as far as the infringement comes from what the published code contains (§8.1). §8.6 adds a promise not to assert the claim, or help anyone else to, for those acts |
> | The Dedicator put it in a patent pool and still owns it | **The same, if the pool holds only a non-exclusive right.** §8.5 asks whether another agreement stands in the way only when the Dedicator *controls* a claim without owning it (errata E91) |
> | The Dedicator gave the pool or anyone else an exclusive licence before applying ACD | Granted on the words, but **the exclusive licensee may still be able to sue**. ACD cannot take back what that person already has |
> | Another member of the standards group, or a separate company in the same group, holds it | **Not granted**, unless the Dedicator has the right to license it without breach or payment (§8.5). The text says in general that others' rights may be infringed (§8.5, §13.2); nobody has to name a patent they know of. A member who sent in code as a Contribution, and did not state otherwise, licenses its own claims as to that Contribution (§2.6), not its other patents |
> | A part of the standard that the published code does not contain, written by someone else | **Not covered by §8.1**, which asks that the infringement be *"caused by subject matter contained in the Work as made available by the Dedicator"* |
> | Only the specification document is under ACD | Code that an automated system produces from it: **on the words, covered.** §8.4 reaches an *"output"* of Computational Use, including *"a feature that the Work teaches"*. Code written by hand from it: **unclear, and we would not rely on it**, because whether such code is *"derived from"* the document (§8.1) is open |
>
> **So does the MXM problem come back?** Half of it does not. The MXM text kept the licensor's own patents back, apart from a limited promise. ACD-1.4 has no such
> words, and whoever applies it licenses its own claims for the acts that §§8.1 and 8.4 describe and cannot end that licence under ACD (§8.2).
> **The other half can.** Bruce Perens pointed out in the same review that
> [*"Other organizations are participating, and they are the patent holders"*](rounds/2009-04-license-review-mxm-public-license-observed-4of4.txt#L275-L275). Under ACD-1.4, too, a group can have a
> member without patents apply the text while the holders stay outside ([`against-2.md`](ACD-1.0.against-2.md) #310). On its words Apache-2.0 reaches further here: it counts companies
> under common control as one licensor. UPL-1.0, BlueOak-1.0.0 and BSD-2-Clause-Patent do not, and none of them reaches a holder outside the company.
> Nelson's own answer to whose patents a licence must cover was
> [*"The licensor.  We have no control over third-party patents"*](rounds/2009-04-license-review-mxm-public-license-observed-4of4.txt#L101-L101); Perens was disagreeing with that.
>
> **What OSI says about the standard itself.** OSI's policy team (2012) and Simon Phipps, on OSI's blog (2023), object to standards whose patents an implementer
> can use only after dealing with the patent holder (paraphrased; read through a tool on 2026-12-30:
> [2012](https://opensource.org/blog/frand-and-open-standards), [2023](https://opensource.org/blog/why-open-source-should-be-exempt-from-standard-essential-patents)).
> Putting ACD on one implementation does not turn such a standard into an open one. That needs a patent promise for the standard, from every holder.
>
> **Before a patent holder applies it.** The licence is irrevocable, it goes to competitors as much as to volunteers, and it also reaches what automated systems produce
> from the Work (§8.4), which can include a new implementation. A company that lives on royalties for a standard should not put ACD-1.4 on code that practises it.
> Whether doing so would break a pool agreement or a promise to a standards body, no lawyer has checked.

**この答えの逆側**: (1) 「ほかの持ち主の特許は何も許されない」と自分から書くので、見本の実装に使えば特許が片付くと期待した採用者には弱く見える。(2) 持ち主を分ける形は §1.4 と §8.5 では防げない。関連会社を定義に入れない判断と、その点で Apache-2.0 より狭いことは `ACD-1.4-CLOSED-CLARITY-TRIAL.md` 14.12 に在り、ここでは変えていない。(3) MXM は理事会の議決に至っておらず、委員会の勧めと個人の意見である。(4) 仕様書だけに付けた場合の 2 つの読み（自動の生成物は §8.4 の語では入る・手書きは割れる）は我々の読みである。§8.4 の側は、特許を持つ採用者には重い費用になる（`against.md` #16）。(5) E91 は 1.4 には残り、1.6 で閉じた。

**構造だけ述べて結論を述べていない**のは、`jurisdictions.md` と同じ姿勢による。**助言を得ていない領域で断定しない。** FRAND の約束を持つ請求項を持つなら、適用する前に約束の相手と自分の法務に確かめること（**A32**）。

*前の版*: 1.0〜1.3 は「支配」を定義しなかった（errata E39）。

### A12. 法務に説明するとき、何を見せればよいか

| 訊かれること | 見せる場所 |
|---|---|
| 条件はあるか | 本文 §10.1 / §10.2 / §4.3 |
| 特許はどうなるか | 本文 §8.1 / §8.4 / §8.5 |
| 何を保証しているか | 本文 §13.1 / §13.2（**4 つとも否定**している） |
| 我々の法域で効くか | `ACD-1.0.jurisdictions.md`（**結論は書いていない**と明記） |
| 既存ライセンスとの違い | `ACD-1.0.comparison.md` / `acd-license-rationale.md` §2 |
| 条項ごとの意図 | `ACD-1.4.clause-reference.md`（1.4 の 80 条・1.0 の版は `ACD-1.0.clause-reference.md`） |
| 弱点 | `READY-TO-SUBMIT.md`「残る弱点」/ 想定問答 §4 |

**弱点の場所を先に示すこと。** 法務が自分で見つけると、その後の説明が全部疑われる。

**Application (ACD-1.4).** A distributor is asked to prove that no third party owns the code and offers the ACD notice as its sole proof. What does the notice establish? The operative grants address rights the Dedicator holds or may hold. Section 13.2 expressly disclaims a warranty of ownership, effectiveness or non-infringement. Proof of a rights chain is a separate evidentiary task. [§13.2](ACD-1.4.txt#L574-L577)

**適用例（ACD-1.4）**　納品時に「第三者がコードの権利を持っていない証拠」を求められた場合、ACD の通知だけでは答えにならない。§13.2 は、適用者が権利を持つことも、利用が第三者の権利を侵害しないことも保証していない。権利の来歴を示すには、作者や譲渡の記録など、通知とは別の資料が要る。

---

**A22〜A35 は [`FAQ-2.md`](FAQ-2.md) に続く**（2026-12-01 に行数の予算 900 を越えたので移した。番号・文言は無改変。移した問い:）

- A22. コード以外（画像・音声・埋め込みメタデータ）も対象か。第三者の資産はどうなるか → [`FAQ-2.md`](FAQ-2.md)
- A23. 派生物に別のライセンスを付けてよいか。逆に、他人の貢献はどう扱われるか → [`FAQ-2.md`](FAQ-2.md)
- A24. 「無保証・免責」は、消費者保護法のある国でも本当に効くのか → [`FAQ-2.md`](FAQ-2.md)
- A25. 研究・教育で使いたい。引用は要るのか、論文やデータセットに含めてよいか → [`FAQ-2.md`](FAQ-2.md)
- A26. 権利者が複数いる作品（共同著作物・多数の貢献者）に適用できるか → [`FAQ-2.md`](FAQ-2.md)
- A27. 適用した人が亡くなったら／会社が売却・破産したら、受け取った許諾はどうなるか → [`FAQ-2.md`](FAQ-2.md)
- A28. 個人データを含む作品に適用したい／そういう作品を学習に使いたい。何を確かめればよいか → [`FAQ-2.md`](FAQ-2.md)
- A29. 作品に第三者が付けた「学習禁止」シグナルは、このライセンスで無効になるのか → [`FAQ-2.md`](FAQ-2.md)
- A30. 適用した本人が、同じ作品を別のライセンス（GPL・商用ライセンス等）でも配ってよいか → [`FAQ-2.md`](FAQ-2.md)
- A31. モデルの重みを営業秘密として守ってきた。ACD を付けて公開すると、営業秘密はどうなるのか → [`FAQ-2.md`](FAQ-2.md)
- A32. 特許を持っている。その方法を説明した文書に ACD を付けてよいか → [`FAQ-2.md`](FAQ-2.md)
- A33. ACD のファイルのタグを残したまま手を入れた。自分の改変分まで ACD になるのか → [`FAQ-2.md`](FAQ-2.md)
- A34. 自分の作品の一部（例: `corpus/`）だけは学習に使わせたくない。opt-out の通知を置けば ACD から外れるか → [`FAQ-2.md`](FAQ-2.md)
- A35. 不行使の約束は許諾と同じか → [`FAQ-2.md`](FAQ-2.md)

**これは法律の助言ではない。** 法的レビューは受けていない。

## B. プロセスの疑問

### B1. いまどの段階か

`LICENSES/FROZEN.md` の `VENUE-DATA` marker が**単一ソース**である（Check 458 が 5 ファイルとの整合を BLOCKING で強制）。**ACD-1.0 を OSI `license-discuss`（一般的な議論リスト）へ投稿した**ところまでで、承認申請の窓口である `license-review` へも、SPDX へも出していない。**承認の手続きはまだ何も始まっていない。**

- **出す版**: 2026-11-23 の合議（議題 3）で、提出対象を確定した **ACD-1.4** に切り替えた（`ACD-1.0.submission.md` の `SUBMISSION-TARGET`）。提出の門は、出す版の新しい語をオーナーが 1.0 との差として `license-discuss` へ自分の言葉で出し、少なくとも 30 日置くまで開かない。本申請は 1.8〔2026-12-28 から・議題 199。その前は「1.7 か 1.8」・議題 136〕 なので（下の行）、1.4 の差は出さない —— 1.6 の段 6b は門が合格して確定・凍結した後（`SUBMISSION-MATERIALS.md` §0e）〔**2026-12-23 注**: 議題 136 の (1)(2)（2026-12-21・5 / 0 / 0）で、門の合否に関わらず出す版は 1.6 へ替えず、1.6 は `--not-for-submission` で確定する。段 6b を回すのは 1.7（か 1.8）を確定・凍結した後（§0e の 2026-12-22 追記）。例外は同じ議題の統合の条件 (c) —— 引き金が 2 つとも 1.7 の確定より前に来たら、その日に別の議題で「1.4 / 合格した 1.6 / 1.7 を待つ」を決める〕。
- **このリポジトリが適用しているのは ACD-1.6**（2026-12-25〜・root の `LICENSE`。2026-12-04 から 2026-12-25 までは ACD-1.5 —— ACD-1.4 を少ない語で書き直した版で、3,479 語・52 条。1.4 は 5,879 語・80 条）。本申請には、これを改善した後の版（1.8〔2026-12-28 から・議題 199。その前は「1.7 か 1.8」・議題 136〕）を、OSI の moderators が 2026-09-09 に予告した行動規範の改定の後に出す（行動規範の 2 頁は 2026-12-09 に改定されたが、語の置き換えだけで AI の文は無い。読みは 2 つ立つ —— (i) 別の手入れで、予告の AI の更新はまだ来る、(ii) 12-09 の改定で手入れは終わり、行動規範に AI の新しい規則は置かれなかった（B14 は 9 月の告知と運用の側に残る）。どちらも頁から決まらず、オーナーの条件（ルール改定の後に、それを取り込んだ版を出す）を満たした証拠ではない —— `ACD-1.0.review-readings-9.md` §1.541）。それまで出す版は ACD-1.4 のまま（2026-11-23〜12-04 は 1.4 を適用）。2026-12-04 の門の読みで見つかった変更の一覧の不正確は、errata-2 の E98〜E105 に記録した。1.1〜1.6 はどれも確定・凍結した版で、どれも承認されていない。
- **1.6 草案の進め方は 2026-12-13 に変わった**（オーナーの委任・5 人の議題 114。決定の行は `ACD-1.6-CHANGELIST-3.md` の合議の記録、規則は `ACD-1.6-CHANGELIST-2.md` の「語数の上限と、上限に入らない隙の開示」節）。(1) 草案の語数の上限は **5,644 語**（GPL-3.0 を題名から数えた長さ・印は同じ節の WORD-CAP・超えると Check 498 (m) が RED）。いまの語数は `REVIEWERS.md` の *Three versions* の段が持つ（`sync_stated_counts.py` が実測へ揃える）。(2) 上限に入らない隙は本文に足さず、確定する版の errata と既知の限界の一覧（`ACD-1.6.known-limits.md`・台帳の残る行と LH の番号で 1 対 1・Check 510（ADVISORY）が照らす）で開示する。(3) 法域の読みは 7 回目で止め、門の本文を固定した後に開示の読みを 1 回だけ回す（その回の指摘は本文を動かさず開示に回す。2026-12-21 時点で台帳の読みの回の表は 7 回目までで、開示の読みはまだ回していない）。(4) 門（`ACD-1.6-GATE.md`）は 2026-12-18 に固定し、7 日置いてから 1 回だけ読む（読める日は `prepare_gate_reading.py --check` が出す）。落ちたら 1.6 は提出しない版のまま残し、門は 2 度読まず、改善は 1.7 草案で続ける。通っても段 6b の 30 日・6c・法的レビューの不在の開示は別に残る（門の 7 項）。〔**結果: 2026-12-25 に 1 回読み、不合格**（席 A の無い HIGH 1 件 —— 変更の一覧の 2 つの項が同じ場面を食い違って書く）。1.6 は提出しない適用の版として確定した。1.5 の門も 2026-12-04 に不合格だった〕(5) **法律家のレビューは本申請の条件ではなくなった** —— 受けていないことを開示する（B1・`against.md` #1）。逆側: 上限が守るのは題名からの数えだけで、条文だけの数えでは 1.6 は GPL-3.0 より長い。文の平均と 45 語を超える文の割合は 1.4 より下だが、最も長い文は 1.4 より長い（B3・2026-12-19 の測り）。読みは 7 回とも新しい行を出しており、止めたのは収束したからではない。委員の側には提出の前のレビューを勧める声が続いている（Piana 氏 2026-11-30・`REVIEWERS.md` の legal review の段）。開示した隙は、審査者に「分かっているなら直してから出せ」と読まれうる。
- **「反応待ち」は「届いている」を意味しない。** 我々の投稿のうち**少なくとも 3 通**が moderation で拒否され、リストに届いていない（`ACD-1.0.against.md` #215・発信状態の単一ソースは `FROZEN.md` の `POSTING-STATUS`）。

### B2. OSI が却下したら / 反応が無かったら

**却下は結果であって失敗ではない。** 想定問答 meta 分冊 Q20 に**撤回すべき条件を事前に**
書いてある（既存の承認済み 1 本が `ACD-1.0.submission.md` §B.0 の 4 の組合せを同じ射程・限界で満たすと示された / dedication 形式を扱わないと述べられた /
§4 が独立の許諾として機能しないと指摘され反論できなかった / 実使用 1 件では対象外と述べられた）。

**反応が無かった場合も事実として記録する** —— `ACD-1.0.discussion-log.md` が空のままなら
「スレッドは反応を得られなかった」と書くのが正しく、起きなかった議論を匂わせるより良い。
**ただし「反応が無かった」と「届かなかった」は別の事実である**（2026-09-27 追記）—— moderation で拒否された
投稿について「反応を得られなかった」と書くと、リストが読んで黙ったかのように読める。拒否が分かっている投稿は
**拒否された**と書き、届いたか分からない投稿は**分からない**と書く（アーカイブを取得できなかった日も同じ）。

### B3. SPDX にはいつ出すのか

**OSI が 1 つの版を承認したとき、または起草者以外の実使用が示せるようになったとき。** 2026-10-27 に改められた SPDX の収録指針は、起草者だけ・個人のプロジェクトだけの利用を実使用に含めない（[写しの 56 行](rounds/2026-11-07-spdx-license-inclusion-guidelines-snapshot.txt#L56-L56)）。ACD のどの版も、適用したのは steward 自身のこのリポジトリだけなので、いまは満たさない。**足りないのは件数ではなく、誰が使っているかである** —— 1 件または少数の重要なプロジェクトでの利用は数えられる。一方、OSI が承認したライセンスは SPDX の審査を経ずに収録される（fast-track・[30 行](rounds/2026-11-07-spdx-license-inclusion-guidelines-snapshot.txt#L30-L30)）。OSI が承認しなければ、ほかのライセンスと同じ指針で見られる（31 行）。

> **English:** When OSI approves a version, or when someone other than its drafter uses ACD in earnest.
> SPDX's guidelines (rewritten in October 2026) do not count a licence used only by its drafter, and
> the only project we know of that has applied any version of ACD is the steward's own. SPDX lists an OSI-approved
> licence without applying those guidelines.

理由と逆側は `READY-TO-SUBMIT.md` の SPDX の段。

### B4. 次の版はいつ作るのか

**直すべき欠陥が記録されたとき、次版の草案で直す。確定した版は直さない。** 版を確定するたびに本文を凍結し（`FROZEN.md`・Check 453 が sha256 で pin する）、見つけた欠陥は `ACD-1.0.errata.md`（1.0 にも在る文）か `ACD-1.1-SELF-AUDIT.md`（後の版が持ち込んだ文）に記録して、次版の草案で直す。いまの作業場は `LICENSES/README.md` の「次版の草案」行が名指す（版が動くたびにここが古くならないように、ここには書かない）。審査中に審査側が見ているテキストを差し替えないためである。

**いま ACD-1.4 を適用してよいか**: **自分が適用できる権利の範囲で、よい**（A1・A13）。§16.2 により、識別子か名前と版で参照していれば本文の写しが付いていなくても terms は完全に適用される。次の版が確定しても**あなたの notice は壊れない** —— §16.4 は各名と識別子を固定テキストに結び、新しい版には新しい識別子を要する。**ACD-1.5（このリポジトリが 2026-12-04 から 2026-12-25 まで適用した版）を適用する場合も答えは同じで、条番号が替わる**: 通知は 10.2（1.5 では、十分な通知は Dedicator が置いたものに限り、他人の通知を素材と一緒に渡す・記録する・この献呈に言及することは、適用のためでなければ何も適用しない）、新しい版が新しい版番号と識別子を要することは 10.5(c)（1.4 §16.4 の *so that each name … continues to denote one fixed text* の句は 1.5 に無いが、要件は残る）、取り消せないことは 7.1。対応は `CLAUSE-MAP-1.4-1.5.tsv`（条の所在を示し、効果が同じことの保証ではない）。1.4 と 1.5 のどちらを選ぶかは `ADOPTING.md` の手順 2 が問いを並べる。

**将来の新しい確定版へ移る場合は、その本文・変更内容・対象素材と、適用する権利・権限を A13 の手順で確認してから通知を変える。** 識別子の書換えだけで、既存の寄与の元権利者が新版の Dedicator になり、追加の権利放棄・特許許諾・約束をするわけではない（§1.4・§2.7・§16.3）。受領者として §4.1・§4.5 の範囲で再許諾や別条件での頒布ができることと、元権利者自身が新版を適用することも分ける。移らない自由はあり、移った場合も既に与えた 1.4 の許諾を通知の変更で取り消すことはできない（§2.2。1.5 の許諾なら 7.1）。

**後から静かにパッチを当てられない**のは意図的な cost である（想定問答 boilerplate 分冊 Q32）。**§16.4 は改変そのものを禁じてもいない**。改変本文の頒布では、名前に「Autonomous Commons Dedication」を含めず、識別子に「ACD-」に数字が続く形を含めない（大小文字を問わない）。Steward による新しい版、翻訳、再符号化は同条の例外と要件に従う（A18）。

*前の版*: 1.0 の §16.4 は `ACD-1.0` しか名指さず、第三者が改変版を `ACD-1.1` の名で頒布することを 1.0 の文言は止めなかった（errata E14・1.1 で閉じた）。1.1 で `ACD-N`・`ACD-N.N` の族と Steward（§16.5）へ、1.4 で「`ACD-` に数字が続く識別子」と名を含む名へ（大文字小文字を問わず）広げた。

### B5. 誰に連絡すればよいか

**何について連絡したいかで、相手が違う。**

| 連絡したいこと | 相手 |
|---|---|
| **ある作品**（その作品の権利・来歴・含まれる第三者素材） | **その作品の Dedicator（適用した人）**。このリポジトリの作品なら横井雄太、他の人が ACD を適用した作品ならその人である |
| **ライセンス本文そのもの**（誤り・次版・識別子） | **ライセンスの steward** —— `ACD-1.0.submission.md` §A の *Licence steward* 行（横井雄太）。ACD-1.4 の §16.5 は、§16.4 で使う *"the Steward"* を、その名前と識別子でこの本文を最初に公開した者、または譲渡の後は、その時点の役の保持者から最後に役を譲られた者と定義している |

**⚠ 2026-11-01 訂正**: この節は「steward は Dedicator（適用者）本人」「§A に連絡先の欄がある」と
述べていたが、**2 つとも不正確だった**。steward と Dedicator は、このリポジトリでは同じ人だが
**一般には別人**であり（他の人が ACD を適用した作品について、本文の steward に尋ねても答えは無い）、
§A にあるのは steward の**名前**であって連絡先の欄ではない（個人の連絡先は公開リポジトリに置かない）。

**本文は、Dedicator に Work の保守・支援を義務づけない。** §13.3 は保守・更新・修正・サポート・防御と、提供を続ける義務を置かない。EU のサイバーレジリエンス法のように、法が公に対して課す義務は別で、§13.3 はそれを外さない（[英語の答え](ACD-1.0.review-responses-clauses-2.md)の、この法の問い）。
§10.4 は、この Dedication の下で許諾が終了したり復活したりする仕組みを置かない。**本文による許諾を維持するために、更新や復活の手続を誰かへ依頼する仕組みは無い**、という範囲の説明である。第三者の許諾が必要な利用（§2.7・§11.4）や、素材の入手・来歴の確認・保守支援のために、他者の行動が必要になるかは別である。

---

## C. リポジトリのどこを見れば何が分かるか

| 知りたいこと | 見る場所 |
|---|---|
| **条文そのもの**（唯一の権威） | 出す版は `LICENSES/ACD-1.4.txt`、このリポジトリが適用する版は `LICENSES/ACD-1.6.txt`（2026-12-25 から。その前に適用した `LICENSES/ACD-1.5.txt` は 1.4 を少ない語で書き直した版・本申請には後の 1.8〔2026-12-28 から・議題 199。その前は「1.7 か 1.8」・議題 136〕 を出す）、`license-discuss` へ投稿した版は `LICENSES/ACD-1.0.txt` |
| 条項ごとの意図 | `LICENSES/ACD-1.4.clause-reference.md`（80 条）/ `LICENSES/ACD-1.0.clause-reference.md`（1.0 の 82 条） |
| 「X で足りるのでは」への答え | `LICENSES/ACD-1.0.comparison.md` / `docs/architecture/acd-license-rationale.md` §2 |
| 法域ごとの問い | `LICENSES/ACD-1.0.jurisdictions.md` |
| レビューで来るであろう指摘 | `LICENSES/ACD-1.0.review-responses.md`（+ `-clauses` / `-meta`） |
| **実際に来た指摘** | `LICENSES/ACD-1.0.discussion-log.md` |
| 使う側の実務 | **本書**（A22〜A35 は [`FAQ-2.md`](FAQ-2.md)） |
| 設計根拠と申請ドシエ | `docs/architecture/acd-license-rationale.md` |
| 提出パケット（英文・**送る版は §B.0 の確定手順を経る**。何を・いつ送るかは AI が決め、送る行為と文面の語はオーナー） | `LICENSES/ACD-1.0.submission.md` |
| 提出判断と**残る弱点** | `LICENSES/READY-TO-SUBMIT.md` |
| 凍結の状態と投稿先の単一ソース | `LICENSES/FROZEN.md` |
| 確定・凍結済みの後継版（未提出・未適用） | `LICENSES/ACD-1.1.txt` |
| 確定・凍結済みの後継版 1.2（2026-10-17・未提出・未適用） | `LICENSES/ACD-1.2.txt` / `LICENSES/ACD-1.2-CHANGELIST.md` |
| 確定・凍結済みの後継版 1.3（2026-10-25・未提出・2026-11-23 まで適用） | `LICENSES/ACD-1.3.txt` / `LICENSES/ACD-1.3-CHANGELIST.md` |
| 確定・凍結済みの後継版 1.4（2026-11-23・未提出・出す版・2026-12-04 まで適用） | `LICENSES/ACD-1.4.txt` / `LICENSES/ACD-1.4-CHANGELIST.md` |
| 確定・凍結済みの後継版 1.5（2026-12-04・1.4 を少ない語で書き直した版・2026-12-04 から 2026-12-25 まで適用・本申請には後の 1.8〔2026-12-28 から・議題 199。その前は「1.7 か 1.8」・議題 136〕 を出す） | `LICENSES/ACD-1.5.txt` / `LICENSES/ACD-1.5-CHANGELIST.md` |
| 確定・凍結済みの後継版 1.6（2026-12-25・1.5 の errata を閉じた版・このリポジトリに適用中・出す版ではない） | `LICENSES/ACD-1.6.txt`（出す版にしない決定は `ACD-1.6-CHANGELIST-4.md` の議題 136） / `LICENSES/ACD-1.6-CHANGELIST.md` |
| 次版の草案（作業場・版が動いたら `LICENSES/README.md` の「次版の草案」行が権威） | `LICENSES/ACD-1.7-DRAFT.txt` / `LICENSES/ACD-1.7-CHANGELIST.md`（合議の記録は議題 179 から。前は `ACD-1.6-CHANGELIST.md` とその分冊）/ 出す版 1.4 からの差と効果の向き `LICENSES/CHANGES-ACD-1.7.txt` |
| 次版の草案で**分かっていて残した隙**（英語・開示する一覧の草案）と、法的な穴の台帳 | `LICENSES/ACD-1.7.known-limits.md`（適用中の 1.6 の分は `ACD-1.6.known-limits.md`）/ `LICENSES/ACD-1.6-LEGAL-HOLES.md`（残る行・閉じた行の冊は冒頭が名指す） |
| 機械可読な記述子 | `LICENSES/ACD-1.4.machine.json` / `LICENSES/ACD-1.4.spdx.xml`（1.0 の版は `ACD-1.0.machine.json` / `ACD-1.0.spdx.xml`） |

**ここに無い疑問が出たら、それはこの一覧の欠落である。** 追記すること。

---

**Lost?** [`QUESTION-INDEX.md`](QUESTION-INDEX.md) indexes every worked entry in this directory by
the question it answers. [`AS-OF.md`](AS-OF.md) lists which claims about the outside world were
verified when. [`ACD-1.0.against.md`](ACD-1.0.against.md) is the case against approving this.
