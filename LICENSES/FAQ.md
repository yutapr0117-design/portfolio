---
file: LICENSES/FAQ.md
audience: 採用検討者, 法務, ai, human (提出者), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: LICENSES/ACD-1.4.txt (このリポジトリが適用する確定版・答えはこの本文に当てる) / LICENSES/ADOPTING.md (採用の手順) / LICENSES/ACD-1.0.comparison.md (族ごとの比較) / LICENSES/ACD-1.0.jurisdictions.md (法域別の問い)
---

# ACD — 実務 FAQ（使う人・法務・観察者向け・ACD-1.4 に当てて）

```
本書の役割 : レビュアではなく **実際に使うかもしれない人**の疑問に答える
本書の性質 : 非規範。齟齬があれば本文が勝つ。法的助言ではない
当てる版   : ACD-1.4（root の LICENSE が名指し、ADOPTING.md が勧める確定版）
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

**先に確認すること**: **あなたがその作品のどの権利を持ち、誰のために適用する権限があるか**。職務著作や譲渡で雇用主が持つ権利は、あなた自身の適用だけでは与えられない（§2.7）。雇用主のために適用するなら、その権限を確かめる。一方、法域や契約によりあなたに人格権等が残る場合は、その権利の限りで適用しうる（§1.4・**A20** 参照）。共同で作ったものなら **A26** も見ること。

**適用の仕方**: §16.1 の書式の通知を作品に添える。全文の同梱は不要で、§16.2 のとおり、識別子 `ACD-1.4`、`SPDX-License-Identifier: ACD-1.4` か `LicenseRef-ACD-1.4` の tag、または**名前と版**による言及で通知として足りる。**名前だけでは足りない**。ここは ACD 本文が十分な通知として扱う形の説明で、SPDX の登録を意味しない。**実際に SPDX 欄へ書くときは、未収録の間は `SPDX-License-Identifier: LicenseRef-ACD-1.4` を使う**（A10・`ADOPTING.md`）。

*前の版*: 1.0 の §16.3 は *"to any work"* で、権利を持つかを言わなかった（1.1 から限った・errata E2）。名前だけで通知として足りたのは 1.0〜1.2 で、1.3 から版を要する（errata E38）。

### A2. 通知や帰属表示を残す必要はあるか

[ACD-1.4 の機械可読記述子](ACD-1.4.machine.json)の `requirements.noticeRetention.value` を読むとき、false は受領者に通知の保存を求めない §10.2 を示す。一方、別条件の素材を作品に含めた適用者が対象外部分を識別できるようにする約束は §2.6 にある。同じ配布物でも、ミラーとして再配布する人と素材を組み込んだ適用者を区別する。

> **English:** No. Section 10.2 says in terms that You need not give attribution, reproduce any
> notice, state that the Work was modified, make source available, license anything under this
> Dedication or any other terms, **retain this file**, or inform anyone of anything.

**README に「引用してください」と書いてあった場合も同じ**である。§10.3 が、本 Dedication の下では、Work について Dedicator が述べた依頼・希望は、どこでどう述べられても依頼であって条件ではなく、義務を作らず、従わなくても違反でなく、どの許諾も限らず終わらせない、と述べている。

**Application (ACD-1.4).** A copy arrives on an offline drive. The recipient never sees the original download site's acceptance screen. Is its ACD permission missing? The permission requires no knowledge, signature, registration or assent. The evidentiary question is whether this copy was dedicated. An acceptance record is not a condition of the permission. [§2.3](ACD-1.4.txt#L149-L152)

**適用例（ACD-1.4）**　媒体で受け取った人が元のサイトの同意画面を見ていなくても、許諾は欠けない。§2.3 により、ここで与えられる許諾を持つのに、ACD を知ることも、署名・登録・同意も要らない。同意の記録は許諾の条件ではない。確かめるべきは、この複製が ACD を適用された素材かである。

### A3. 改変して再配布するとき、何をすればよいか

> **English:** Nothing is required. You may distribute the Work and any adaptation or
> collection containing it under **any terms You choose**, including terms that impose
> conditions on Your own recipients and terms incompatible with this Dedication (Section 4.5).
> You need not mark changes (Section 10.2).

ただし §4.6 が、**あなたが付けた条件は「あなたが与えるもの」を規律するだけ**で、受領者と本 Dedication の関係を切らないと定めている。ここで与えられた許諾を行使する受領者は、自分の権利として §1.6 の "You" になる。**あなた自身がその素材の Dedicator でもある**とき（自分の寄与を含めて配るときなど）は、§4.5 の末文は、§5 が禁じることをその素材に課すことまでは許さない。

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

**Application (ACD-1.4).** A project receives an Apache-2.0 contribution and compares it with an ACD-1.4 Work used to train a model. Do both licences reach every "derivative", and does Apache always require a NOTICE file? Apache-2.0 §3 grants claims licensable by each contributor that are necessarily infringed by its contribution alone or combined with the Work it was submitted to, and its §4(d) requires preserving NOTICE attributions in a distributed derivative only if the original Work includes a NOTICE file. For ACD, the patent question is which claims the Dedicator owns or controls and whether the infringing feature results, in whole or in part, from the Work's content (§§8.4–8.5); ACD imposes no notice duty on You (§10.2). The label "derivative" answers neither comparison. (A scene from another AI's (ChatGPT's) PR 4894, checked against the 1.4 text on 2026-11-30, agenda 47.)

### A6. 特許を持っている。適用してよいか

> **English:** Only if You are willing to license them. Section 8.1 grants a licence under every
> patent claim You own or control that acts in respect of the Work or anything derived from it
> would infringe, where the infringement is caused by subject matter contained in the Work as
> You made it available. Section 8.4 grants a licence for Computational Use and for models and
> outputs, reaching a claim only where the infringing feature results, in whole or in part, from
> the content of the Work. Section 8.3 says that, as to those acts, nothing reserves a claim those Sections reach. If You
> are not willing to do that, this is the wrong instrument.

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
> corresponding patent licence, reaching a claim where the infringing feature results, in whole
> or in part, from the content of the Work.

**届かないもの**: 他の権利者の権利（§2.7）、個人データ・肖像の法の下の許諾（§11.4・**A28**。Dedicator 自身のその種の請求には §5.2(d) の約束が及ぶ）、他の権利者が自分の権利について置いた opt-out（§6.2 の末・**A29**）。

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

**どこまで拘束できるかは法域による**（`ACD-1.0.jurisdictions.md` 参照）。条文は「法が許す限り」と書いており、**拘束できると断言はしていない**。米国では 17 U.S.C. §203 が 35 年後に許諾の撤回を許しうる（`ACD-1.0.jurisdictions.md` §5a）。

*前の版*: 1.0 の §2.8 は拘束する条を §3・§4・§6・§8 と列挙し、§2.5 の禁反言が列の外にあった（errata E49）。1.0 の §2.9 は *"fully performed"* として「未履行でない」と言い切っていた（1.1 で外れた・errata E5・E30）。

**Application (ACD-1.4).** A recipient obtains an unchanged library from a mirror; a successor to the original rightsholder argues that the licence allows a narrower set of uses. First identify the permission and the readings its words support: §15.1 directs the choice between them, and §5.2(c) separately promises that the Dedicator will not assert a narrower permission than that construction requires. Then identify the successor and what it acquired: §2.8 binds successors and transferees "to the fullest extent the law permits", and §5.3 says who may rely on the covenant, to the extent a jurisdiction gives effect to such reliance. What a permission means and whether a covenant can be enforced are separate questions. (A scene from another AI's (ChatGPT's) PR 4898, checked against the 1.4 text on 2026-11-30, agenda 47.)

### A10. SPDX 識別子が無い。ツールにどう書けばよいか

**これは現時点の実務上の最大の不便である。** ACD は SPDX License List に**未登録**（実使用が薄いため意図的に見送っている・B11）なので、SPDX ドキュメントでは **`LicenseRef-` を付けた形**で参照する。本文がそれを自分で言う。

> **English:** ACD is not on the SPDX License List. Section 16.1's notice form says
> *"SPDX-License-Identifier: ACD-1.4 (LicenseRef-ACD-1.4 while not on the SPDX License List)"*,
> and Section 16.2 accepts either tag as sufficient notice. In an SPDX document, use
> `LicenseRef-ACD-1.4` and supply the full text in `ExtractedLicensingInfo` (or your tool's
> equivalent). The tag is a notice form the Dedication defines; it is not a claim that the
> identifier is registered.

*前の版*: 1.0 の §16.1 は `SPDX-License-Identifier: ACD-1.0` だけを示し、`LicenseRef-` の形は本文に無かった（1.1 から *LicenseRef-ACD-1.x while not on the SPDX License List* の形が在る）。識別子は適用する版の番号で書く。

### A11. 依存関係スキャナが「未知のライセンス」と言う

想定内である。未登録の識別子はスキャナのデータベースに無い。実務的には次のいずれかになる。

1. `LicenseRef-ACD-1.4` として手動登録し、全文を添える（A10）
2. 組織のポリシー上「無条件・特許許諾あり」に相当する分類（例: public domain / permissive
   with patent grant）へ手動でマップする
3. **判断できないなら使わない** —— それは正当な選択であり、こちらから止める理由は無い

> **English:** If your tooling cannot classify it and your policy requires a listed licence,
> the correct answer is to wait. Declining is better than adopting something your process
> cannot account for.

### A13. 既存プロジェクトを ACD へ移行できるか

**「自分が全ての権利を持っているか」で答えが変わる。**

> **English:** If you hold all the rights, yes — Section 16.3 lets anyone apply this, without
> permission, to material in which they hold or may hold rights of their own. If other people have contributed, you cannot relicense their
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
> - **Applying this is irrevocable** (Section 2.2), and Section 2.5 says the Dedicator will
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
> Dedicator's own conduct; Section 5.2 also authorises circumvention of specified measures
> and waives the Dedicator's power to forbid it, to the fullest extent the law permits.
> Those provisions do not give the Dedicator authority to waive public-law obligations.
> Section 11.4 states the shape of the rights limit: the Dedication, in respect of
> the Work, reaches Covered Rights, the patent claims Section 8 reaches, and Moral Rights to the
> extent stated in Section 12; *"It reaches nothing else, save that the covenants in Section 5
> are promises about the Dedicator's own conduct and are not limited by this sentence."*
>
> Because the Dedication imposes no condition upon You in respect of the Work (Section 10.1), it adds no export-related term of
> its own. It also removes none of your obligations under the law that applies to you.

**「無条件」は「法的義務が消える」という意味ではない。** §2.7・§11.4 が**「Dedicator が持っているものしか渡せない」**と述べ、§13.2 は Dedicator が権利を持つことも保証しないので、公法上の義務はその外側にある。

*前の版*: 1.0 の §11.4 は *"It reaches nothing else."* を無限定で述べ、§16（本文という文書）にも掛かって読めた（errata E44・1.4 で *in respect of the Work* を前置）。§5 の約束の但し書きは 1.2 から（SELF-AUDIT §3zd が残る食い違いを記録）。

### A15. 公共調達・組織のポリシーで「OSI 承認済み」が要件になっている

**その場合は使えない。** ACD は**どの版も OSI 承認を受けていない**（1.0 を `license-discuss` へ投稿した段階で、承認申請の窓口である `license-review` へは未提出）。

> **English:** If your policy requires an OSI-approved licence, ACD does not qualify today, and
> nobody should argue otherwise on its behalf. The current status is recorded in
> `LICENSES/FROZEN.md`. Waiting, or using an approved licence, is better than spending your own
> credibility on an unapproved one.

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

**SBOM に ACD を記録しても、記録した人がその部品に ACD を適用したことにはならない、と我々は読む** —— ただし 1.4 の本文はそれを言い切らない（errata E90・A33 と同じ問い）。1.5 草案は、名を挙げること（SBOM が ACD の名を記すのはこちら）は、適用するためでない限り適用でない、と足した。SBOM は notice を部品とは別の文書に記録するので、同じ文の「それが適用している素材と一緒に記録する」に当たるかは語の上で決まらない。

**「似ているから」で既存識別子に丸めないこと。** とくに CC0 は**特許を明示的に除外**して
おり（ACD-1.4 は §8.3 で、§8.1・§8.4 の行為について特許の請求項を留保しないと書く —— その逆）、丸めると SBOM が**実態と逆のことを記録する**。

**Application (ACD-1.4).** An old package says only "Autonomous Commons Dedication", with no version, and an inventory tool must decide which version was applied. ACD-1.0 to ACD-1.2 counted a reference by name as sufficient notice; ACD-1.4 §16.2 counts the identifier, a tag, or a reference by name *and version* as sufficient notice (FAQ A1). A name without a version does not by itself show that 1.4 was applied, so look for the original notice, the text that came with it, or a versioned release before recording an SPDX reference. Separately, a recipient need not accept anything to hold the permission (§2.3). (A scene from another AI's (ChatGPT's) PR 4922, checked against the 1.0 and 1.4 texts on 2026-11-30, agenda 47.)

### A17. fork / vendoring / ミラーは自由か

> **English:** Yes. In Your capacity as a recipient, Section 4.5 permits distribution of the Work and
> any adaptation under any terms You choose; Section 10.2 says You need not retain this file,
> reproduce any notice, or state that the Work was modified. Vendoring into a monorepo,
> mirroring, and forking are all ordinary uses. If You are also a Dedicator of material in that
> distribution, Section 4.5's last sentence does not permit You to impose on that material
> anything Section 5 forbids. Section 10.1 likewise excepts Your capacity as a Dedicator.

**ただし §4.6** —— あなたが付けた条件は「あなたが与えるもの」を規律するだけで、
**受領者と本 Dedication の関係を切らない**。fork を閉じた条件で配っても、元の Work に
ついては受領者が自分の権利として §1.6 の "You" になる。
自分がその素材の Dedicator でもある場合の約束と、§5.2(b)・同条末段の例外は A3・A30 を参照。

**Application (ACD-1.4).** A utility is separable from a larger dedicated source archive. Must the recipient redistribute the rest of the archive to use the utility? Section 2.1 extends the Dedication to each separable part. This does not establish that a separately licensed vendored file was dedicated in the first place. Determine its notice and ownership before applying the separability rule. [§2.1](ACD-1.4.txt#L140-L141) [§16.2](ACD-1.4.txt#L648-L661)

**適用例（ACD-1.4）**　ACD を適用したアーカイブから分離可能なツールだけを取り出して利用できる（§2.1）。別のライセンス表示がある同梱ファイルについては、まず表示と権利者を確認する。分離可能というだけでは、そのファイルに ACD が適用された根拠にはならない。

### A18. 名称や識別子は商標登録されているのか

**本 FAQ は、名称について商標権を主張しないという立場を述べる。登録・使用標章の調査が完了したという意味ではない。** [法律家への問い 10](QUESTIONS-FOR-COUNSEL.md) が記録するのは SPDX 識別子との衝突確認までで、登録商標や使用中の標章との衝突を確認したことではない（B6）。§11.1 は商標・サービスマーク・商号・ロゴ・氏名の権利を与えない条項であり、第三者の商標権が存在しないことを示すものではない。§13.2 も非侵害を保証しない。

> **English:** This FAQ states that no trademark right is claimed in the name. That is
> distinct from a completed search for registered or used marks: the dossier records that
> search as unresolved (counsel question 10, B6). Section 11.1 grants no trademark rights;
> it does not establish that the name is clear of third-party rights. Section 16.4 ties
> "ACD-1.4" to one fixed text as a rule for copying the licence document: the text may be copied verbatim by
> anyone, and a modified text may not be distributed under any name containing "Autonomous
> Commons Dedication" or any identifier containing "ACD-" followed by a digit, except by the
> Steward (Section 16.5) for a new version under a version number and identifier that no earlier
> text the Steward or a former Steward has published (drafts identified as such aside) has borne. A modified
> text may circulate freely — under a different name. Section 16.6 says these rules govern the
> text as a document and bind no one in respect of the Work.

**§16.4 が扱うもの。** 改変本文をどの名・識別子で頒布できるかという、ライセンス文書の複製許諾の規則である。第三者の商標との衝突がないという結論を与える規則ではない。§13.3 の Work の保守義務と、Steward が名称についてどの権利を持ち、どう管理するかも別の問題である。識別子を本申請前に変更すべき衝突があるかは、問い 10 の調査・法的レビューに残る。

*前の版*: 1.0 の §16.4 は、その版の名と識別子 ACD-1.0 だけを守り、Steward の定義が無かった（1.0 の §16.5 は訳の条）。1.1〜1.3 の §16.4 は既に「ACD-N」「ACD-N.N」の形の識別子の族を守り、§16.5 で Steward を定義していた（2026-11-30 訂正: 旧文は 1.0〜1.3 をまとめて 1.0 の形で書いていた）。1.4 は、名を含む名と、大文字小文字を問わない識別子へ広げた（errata E76・E77）。

**Application (ACD-1.4).** A new repository administrator publishes a changed licence document using the ACD name. Does gaining repository permissions confer stewardship? Section 16.5 identifies the original publisher or, after an assignment, the last assignee appointed by the then holder. Repository access alone does not establish such an assignment. Even the Steward's exception reaches only a new version under a version number and identifier that no earlier text the Steward or a former Steward has published has borne, drafts identified as such aside (§16.4). [§16.5](ACD-1.4.txt#L691-L694) [§16.4](ACD-1.4.txt#L669-L689)

**適用例（ACD-1.4）**　管理権限を引き継いだ人が ACD の名で改訂版を出す場合、その人が §16.5 の Steward か（最初に公表した者、または譲渡の後は、その時の Steward から最後に役割を譲り受けた者）を確かめる。リポジトリの権限を得ただけでは、その譲渡があったことにはならない。Steward でも、§16.4 の例外が及ぶのは、Steward または前の Steward が公表した以前の本文（草案と明示したものを除く）が帯びたことのない版番号と識別子の新版だけである。

### A19. ACD の版を「廃止」できるのか

**適用済みの作品については、できない。** §2.2 が撤回不能と定め、§2.5 が「約因や方式を欠くことを理由に、撤回できる・効かないとは主張しない」と約束している（2026-11-29 に 1.4 の本文に当てて直した）。**すでに配られたものは戻らない。**

> **English:** Deprecation, if it ever happens, can only mean "stop recommending it for new
> works". It cannot mean withdrawal: Section 2.2 is irrevocable, and under Section 2.5 the Dedicator promises
> not to argue that, for want of consideration or formality, it was not, and is estopped from it
> to the extent the law gives that principle effect. Under Section 16.4 each name and identifier continues to denote one
> fixed text, so a successor is a new version under a new identifier, not a replacement of this
> one; a notice that names ACD-1.4 keeps naming ACD-1.4.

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
> (Sections 1.4 and 2.7).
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
Dedicator は権利を持つ限りの者なので、日本・米国の職務著作のように社員が著作権を持たなければ、社員の献呈は
著作権に及ばず、ドイツでは社員に残る人格権にだけ及ぶ。使用者が Dedicator になるのは、社員の提出が使用者の
ための提出と読め（§1.9 の意図の判定 *by or on behalf of the person for that purpose*）、§2.6 で使用者が Dedicator になる場合である（2026-11-29 に本文に当てて直した —— Dedicator にするのは §2.6 で、§1.9 は提出の意図の判定）。会社が社員の関与なしに提出した
場合は、社員の人格権は残る。（1.5 草案の 10.4 は、作って出した人と、その権限で出された人のそれぞれを名指して
これを語で言う —— 草案で、凍結も提出もしていない。）委託（フリーランス）の場合は、雇用による第一所有権と後の譲渡を分ける。英国 CDPA s.11(1) は
原則として著作者を第一所有者とし、s.11(2) は職務上作成した対象作品について、反対の合意が無い限り、使用者を第一所有者とする（s.11 は我々の写しに無く、別の AI の言い換えである）。
独立した委託先から会社への譲渡は s.90(3) の署名した書面の要件（*"An assignment of copyright is not effective unless it is in writing signed by or on behalf of the assignor."*・`rounds/2026-11-16-cdpa-1988-s87-s90-legislation-gov-uk-snapshot.txt`）を満たす必要があるが、譲渡を受けた会社が
遡って「第一所有者」になるわけではない（[s.11](https://www.legislation.gov.uk/ukpga/1988/48/section/11)・
[s.90](https://www.legislation.gov.uk/ukpga/1988/48/section/90)）。また、譲渡書面が無いことだけでは、会社が
別の権利や許諾・代理の権限を一切持たないとは決まらない。ACD が授与する範囲を支える権利・権限が
実際にあるかを契約と事実で確認するのであり、「献呈は空」と一律に結論しない。"in the course of employment"
かも事実の問いである。詳しくは
[`ACD-1.0.jurisdictions.md`](ACD-1.0.jurisdictions.md) §2・§3・§5・§7。法律家の助言は得ていない。

**ただし 4 国の定めは、どれも雇用契約等による別段の定めを留保している。**日本の著作権法 15 条 2 項は「その作成の時における契約、勤務規則その他に別段の定めがない限り」とし、ドイツの UrhG 69b 条 1 項は「sofern nichts anderes vereinbart ist」（別段の合意が無い限り）とし、英国の CDPA 1988 s.11(2) は「subject to any agreement to the contrary」とし、米国の 17 U.S.C. §201(b) は「unless the parties have expressly agreed otherwise in a written instrument signed by them」とする。したがって雇用契約で別に定めれば、上の向きは変わる —— ただし動くものが国で違う。日本では著作者が（15 条 2 項）、ドイツでは財産的な権能の行使の権限が（69b 条 1 項 *"ausschließlich der Arbeitgeber zur Ausübung aller vermögensrechtlichen Befugnisse"* —— 著作者も著作権も社員に残る）、英国では最初の権利者が（s.11(2)・著作者は社員のまま）動き、米国の職務著作では雇用者が著作者とみなされる（*"is considered the author"*）ままで、合意で動くのは権利の所有（*"owns all of the rights comprised in the copyright"*）だけである。ACD では、適用した人が、権利を持つ限りで Dedicator になる（1.4 §1.4・寄与は §2.6）ので、結論の向きは同じ。（2026-11-29・portfolio-72 の照合で、動くものを国ごとに分け、§1.4 の言い換えを本文に合わせた。）日本 15 条・独 69b 条の逐語は `rounds/2026-11-19-jp-chosakukenho-15-urhg-43-69b-employee-works-snapshot.txt`、米国 §201(b) は `rounds/2026-11-19-us-17-usc-101-wmfh-106-201-snapshot.txt`（cornell の頁からの逐語の片・2026-11-19 に portfolio-72 が取得）、英国 s.11(2) の語は、別の AI（Muse）が legislation.gov.uk の現行版で確かめたと書く —— rounds/ に写しは無く、我々は照合していない。

**米国の職務著作には、第 2 の型もある。**17 U.S.C. §101 の "work made for hire" の定義は、(1) 雇用範囲内の従業員の著作物のほかに、(2) 特別に注文・委託された著作物（集合著作物への寄与、映画・視聴覚著作物の一部、翻訳、補足著作物、編集著作物、教科書、テスト、テストの解答資料、地図帳の 9 種類）を挙げ、当事者が署名した書面で職務著作とすることに明示的に合意した場合に限り、職務著作とする。委託（フリーランス）の案件がこの 9 種類のどれにも当たらない場合、または書面の合意が無い場合は、§101(2) の職務著作にはならない。§101 の逐語は `rounds/2026-11-19-us-17-usc-101-wmfh-106-201-snapshot.txt`（(2) の 9 種類の語を写しで確かめた）。

**§2.2 は、本文による任意の撤回を認めていない。** ただし、それだけから「間違って適用しても
法的に取り消せない」とは言えない。適用の意思がなかった場合に、意思表示・錯誤・代理の法が
その成立や効力をどう扱うかは、[法律家への問い 4](QUESTIONS-FOR-COUNSEL.md)
の第 4 の問いとして未解決である。§2.5 の主張しない約束も、約因または方式の欠如という理由に
限られる。これは誤適用を取り消せるという結論でもない。**A13（移行）と同じく、適用前に権利と
権限を確認する必要がある。**（2026-11-30、本文の撤回不能と、適用自体の成否を分けて訂正。）

*前の版*: 1.0〜1.2 の Dedicator の定義は *"Covered Rights in it"* だけで、人格権と特許の請求項だけを持つ人を数えなかった（1.3 から・errata E35）。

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

### A22. コード以外（画像・音声・埋め込みメタデータ）も対象か。第三者の資産はどうなるか

**媒体だけで ACD-1.4 の対象外になるわけではない。** §1.3 の "Work" は
source / object / documentation に加えて **data / metadata / audiovisual** を明示的に含む。
ただし、対象は適用通知が指す素材で、許諾が届くのは Dedicator が持つ権利までである（§2.7）。
次の画像・音声は root の `LICENSE` が対象に含める。**この表は第三者の資料を含む全ファイルの権利確認ではない。**

| 資産 | 扱い |
|---|---|
| `yuta-yokoi-ai-pm-orchestration-system.webp` | 対象。**XMP に埋め込まれた AIO メタデータも Work の一部**（§1.3 が metadata を含む） |
| `yuta-yokoi-sakura-swing-ai-generated-portfolio-bgm.mp3` | 対象。ID3 の埋め込みフィールドも同様 |
| `icon.svg` | 対象 |
| `e2e/.../homepage-baseline-chromium-linux.png` | 対象（テストの基準画像） |

**自分の声や演奏を録音したものに適用するとき**（このリポジトリの BGM は AI が生成したもので、人の実演は入っていない）: 1.4 の §1.2 は Moral Rights を著作者の権利として定義する。財産的な実演家の権利は §1.5 の Covered Rights（*"rights in performances"*）に入るが、実演家の人格権（WPPT 5 条、日本の著作権法 90 条の 2・90 条の 3 など）が、Covered Rights として手放されるのか、§12 で放棄されるのか、§1.5 が除く *"personality"* の権利としてどちらにも触れられないのかを、本文が決めていない（errata E92）。1.5 草案は Moral Rights に実演家の権利を含めた（CHANGES の 2）。

**埋め込みメタデータを「別扱い」にしない**のは意図的である。AIO 層は「同じ主張がどの面でも
一致していること」で成立しており、本文だけ自由でメタデータだけ許諾が違う、という状態は
その主張自体を壊す。剥がす・書き換える・別の作品へ移すことも自由で、条件は課さない
（§10 / §11 が「条件ではない」と繰り返すとおり）。ただし、Dedicator が書いた・推奨したと偽る表示は §11.3 のとおり献呈の届く外に残る（2026-11-29 に 1.4 の本文に当てて直した）。

**第三者の権利には、同梱されているかどうかにかかわらず及ばない。** このリポジトリには
`LICENSES/rounds/` に他の人の公開メッセージ等の写しがあり、root の `LICENSE` はこれを明示的に除外する。
`REUSE.toml` も同じ範囲を `NOASSERTION` とし、このリポジトリからの許諾を主張していない。
リポジトリを丸ごと複製する場合、この資料も含まれるので、ACD の通知だけで複製や再配布の可否は決まらない。
また、Web フォント（`fonts.googleapis.com` / `fonts.gstatic.com` から実行時に読み込む）は
同梱していない第三者資産であり、その利用は提供元の条件を確認する必要がある。

**確かめ方**: `git ls-files` と `index.html` の外部参照で同梱と参照を区別し、
`LICENSE`・`REUSE.toml` と個々の資料の出典で適用範囲を確認する。ファイルの一覧や媒体の種類だけでは、権利の帰属は確定しない。

**Application (ACD-1.4).** An editor dedicates the index and selection of a catalogue. Does that also dedicate each image supplied by an outside photographer? The compilation and the underlying images are separate objects of rights. Identify the material the notice covers, then identify each right the editor actually holds. A compilation-level notice supplies neither the photographer's ownership nor their consent. [§1.3](ACD-1.4.txt#L79-L82) [§2.7](ACD-1.4.txt#L184-L188)

**適用例（ACD-1.4）**　写真目録の索引と写真の選択に編集者がACDを適用しても、外部の写真家が持つ個々の写真の権利には及ばない。写真について判断するには、まず通知がどの素材を指すか（§1.3）、次にその素材について編集者が実際に持つ権利はどれか（§2.7）を確認する。目録に付けた通知は、写真家の権利の帰属も写真家の同意も与えない。

### A23. 派生物に別のライセンスを付けてよいか。逆に、他人の貢献はどう扱われるか

**受領者として、別の条件で配ってよい。** §4.5 は、Work とそれを含む翻案物・集合物を、
ACD と両立しないものを含む任意の条件で頒布することを許す。copyleft のような「同じ条件で配れ」という
要求は存在しない（§10.2）。

**あなた自身が、その頒布物のある素材の Dedicator でもある場合は、その立場の約束も読む。** §4.5 の末文は、その素材について §5 が禁じることまで課すことを許さない。§10.1 の「条件を課さない」にも Dedicator としての立場の例外がある。寄与を出す人については、§1.9 の Contribution に当たり §2.6 の既定が働くかを確認する（後段）。商標・名や、写し・使用の許しでないサービスの代金として合意した支払い、および自己の Work 以外の素材等に関する §5.2 の例外は A30 を参照。

ただし正確に言うと、**あなたが付けた条件は、あなたが与えるものを規律するが、Work について Dedicator が既に与えたものは狭めない**（§4.6・あなたが与えるものに ACD の部分の写しも入る、と我々は読む）。
あなたから受け取った人も、許しを行使すれば自分の権利で You になる —— あなたが派生物に条件を付けても、
**ACD の部分について Dedicator から受ける自由は減らない**（§4.6）。これは ACD に限らず、
留保しない型の instrument に共通する帰結である。

**逆方向（他人がこのリポジトリへ貢献する場合）。** CLA も DCO も要求していない。**ただし
「何も定まっていない」わけではない** —— §2.6 は、Contribution は**この Dedication の下で提出
されたものとし、提出者はその Contribution について Dedicator になる。ただし提出時に別段の
表示をした場合を除く**、と定める（*"unless they state otherwise at the time of submission"*）。つまり**既定は献呈で、外れたい人は提出時にそう言う**。
別途の証書や合意は要らない。CLA を求めるかはプロジェクトの統治の問題である（A13）。**Contribution に当たらないもの**も §1.9 が決める: 議論のためだけに送ったもの、提出者が Contribution でないと印したものは外れ、Contribution は、Dedicator またはリポジトリ・forum への提出で、どちらもこの Dedication の通知とともに Work を公衆または寄与を招かれた人に提供している場合に限る。

*前の版*: 受入の条件として別文書を要求してはならなかったのは 1.0 と 1.1 だけで、1.2 からはその句が無い。§1.9 の「提出先（Dedicator を含む）が通知とともに Work を提供している」という限定は 1.4 から（印による除外は 1.0 から在る）。

この既定の限界も書いておく。**ライセンスが自分の文言で第三者の行為の法的効果を決めることは
できない** —— 貢献者が拘束されるかは、その人が知らされていたか・提出をどう評価するかに
かかり、§2.6 がそう書いているからではない。しかも「黙っていたら献呈」という opt-out 構造は、
§6.2 が Dedicator の権利については信号を留保と読まないと述べ、§2.2 が Dedicator の沈黙は与えたものを何も留保しないと述べているのと**向きが逆**である（この緊張は
`ACD-1.0.against.md` #15 に不利な事実として記録した）。実務上は「プロジェクトが貢献者に
周知すべき既定」であって、自動的に成立する権利移転ではない。

そして
**ACD が適用されるのは適用者が権利を持つ部分だけ**なので、第三者の寄与を取り込んだ場合、
その部分についてまで「権利を留保しない」と宣言できるわけではない（§2.7 が他の権利者の
権利に触れず、§6.2 が他の権利者の留保を覆さないと述べるとおり）。

**このリポジトリでも、実装コードと資料アーカイブは分けて考える。** 実装コードは
**すべて AI が生成し、人間はコードを 1 行も書いていない**（C5）。しかし、AI による実装という
制作過程は、リポジトリ内に第三者の著作物が無いことの証明ではない。
`LICENSES/rounds/` には第三者の言葉を保存しており、その権利を ACD で許諾していない（A22）。
引用・記録のための収録と、§1.9 の Contribution として献呈された素材の受入れを混同しない。

**Application (ACD-1.4).** A project invites three contributors to a private repository that offers the Work with an ACD notice. Is a patch excluded just because the public cannot see the repository? The definition includes a recipient that offers the Work to those invited to contribute. A patch sent for inclusion can qualify there. A private note offered solely for discussion is expressly excluded even if sent to the same repository. [§1.9](ACD-1.4.txt#L121-L128)

**適用例（ACD-1.4）**　提出先（Dedicator またはリポジトリ）が招待した開発者に ACD の通知付きで作品を提供している場合、その開発者が取り込みを意図して送ったパッチは、リポジトリが非公開でも §1.9 の Contribution に該当しうる。同じ場所に送った資料でも、議論だけを目的とするものや、寄与ではないと印したものは定義から除かれる。

### A24. 「無保証・免責」は、消費者保護法のある国でも本当に効くのか

**全部そのまま効くとは限らない。そう書いてある。** §14.1 は故意・重過失・死亡・人身傷害の責任を、適用法が排除を認めない場合に限って先に除き、残りを "TO THE FULLEST EXTENT PERMITTED BY APPLICABLE LAW" と条件を付けて免責する。§14.2 は「適用法が排除を認めない責任は、その法が認める最大限まで制限され、§14 の残りは効き続ける」と述べ、さらに、§2.5・§5・§8.6・§12.2 の約束に反して請求を主張し、または権利を行使した Dedicator の責任を限らない（§13.1 の無保証はこの句をどの版でも持たない —— 2026-11-24 に本文に当てて訂正。旧文は §13.1 も持つと書いていた）。
**効かない可能性を否認していない**のがこの条項群の設計である。

具体的に何が制限されうるか。

| 法域 | 制限されうる部分 |
|---|---|
| 日本 | 消費者契約法 8 条は、事業者の債務不履行・不法行為による損害賠償責任を**全部免除する**条項を無効とする（一部免除は故意・重過失で無効）。**ただし前提として「消費者契約」＝事業者と消費者の契約である必要がある** |
| EU | 不公正条項指令（93/13/EEC）が消費者契約の不当条項を拘束力なしとする。人身損害の責任排除は多くの国で無効 |
| ドイツ | BGB §309（`rounds/2026-11-16-bgb-276-307-309-521-524-gesetze-im-internet-snapshot.txt`） が約款による責任排除を強く制限し、故意・重過失は免責できない |
| 米国 | UCC は州ごとに制定され、"AS IS" の語があっても黙示保証自体を排除できない取引がある。例えば [Maine の制定法 11 M.R.S. §2-316(5)](https://legislature.maine.gov/statutes/11/title11sec2-316.html) は、消費者向け物品・サービスの売買について、商品性・特定目的適合性の黙示保証とその救済の排除・変更を認めない。州差は consequential damages の制限だけではない |

Maine の例は、主に個人・家族・家庭用に使用・購入される物品・サービスの売買についてのもの（自動車について同項の特則あり）である。ACD による無償の公の付与が、その売買に当たると結論したものではない。適用州法と取引の性質を確かめてから保証排除を評価する。

**消費者契約に当たるかは、ACD の呼び名や無償であることだけでは決まらない。** §2.3 は受け入れの行為を許しの条件にせず、§10.1 は Work について受領者に条件も義務も課さない。しかし、これは適用法上の契約の成立や、別に結んだ提供・サービスの契約の分類まで決める文ではない。日本では、消費者契約法 2 条 3 項の定義は消費者と事業者との間で締結される契約である（[消費者庁の第 2 条解説](https://www.caa.go.jp/policies/policy/consumer_system/consumer_contract_act/annotations/assets/consumer_system_cms203_230915_04.pdf)）。当事者の立場、提供の経緯、契約の有無を適用法に当てる必要があり、「当たらないことが多い」とする実証はない。

**同じ理由が、逆の向きにも働く（2026-11-12 に足した）。** 献呈が契約でないことは、消費者保護法が当たらない理由になりうる一方で、免責そのものが受領者を縛らない理由にもなりうる。受け入れの行為を求めない形（§2.3・1.0 から同じ）について、OSI の委員長は 2002 年に *"From what various legal scholars tell me, a non-contractual license (such as the GPL) cannot cause you to give up your warranty rights. Only a contract can do that."* と書き、同じ年に Rod Dixon 氏（署名に J.D., LL.M.）は同意の表示が無いことを理由に条項を争いやすいと述べ、2015 年に Lawrence Rosen 氏は *"Indeed, some courts will NOT enforce a license that has NOT been seen and approved by the licensee."* と書いた（`review-readings.md` §1.180・§1.190、`against.md` #321）。**免責は受け入れを要らない形で書かれていて、効き方は法域による** —— これがこの問いへの正確な答えである。**逆側**: GPL をはじめ同意を求めない承認済みライセンスも保証を否認しており、ACD だけの問題ではない。受け入れの手順を求めることは OSD 10 が退けている。

**利用者にとっては、無保証の表示とその効力を分けて考える。** §13.1 は無保証で提供する
という表示であって、その文を置けば法が認めない保証排除まで有効になるわけではない。
無保証条項や免責が効かない範囲では、適用法が認める保証・責任・救済が残りうる。重要な
用途では自分でも検証することが有用だが、それは残る法的保護を放棄することではない。

**逆に、Dedicator にとっての帰結。** 一部の法域で免責が制限されても、§14.2 により条項全体が
倒れるのではなく、その責任だけが法の認める範囲に戻る。これは §15 の可分性（severability）と
同じ考え方で、**一部が効かない法域でも instrument 全体は生き残る**ように組んである。

**Application (ACD-1.4).** The Dedicator asserts a covered patent contrary to §8.6 and invokes the general limitation of liability. Does §14 answer every damages question in its favour? Section 14.2 excludes liability for assertion or exercise in breach of specified covenants from the limitation, expressly listing §8.6. The carve-out removes that limitation. It does not determine breach, loss or the remedy available in a jurisdiction. [§14.2](ACD-1.4.txt#L594-L599)

**適用例（ACD-1.4）**　適用者が §8.6 の約束に反して §8.1・§8.4 が届く特許請求項を主張した場合、§14.2 により、その行使に伴う適用者の責任には §14 の責任制限が及ばない。§14.2 は、違反があったか、どんな損害が生じたか、その法域でどの救済が得られるかまでは決めない。

### A25. 研究・教育で使いたい。引用は要るのか、論文やデータセットに含めてよいか

**ACD 自体は帰属表示や学術上の引用を条件にしない。法令上の表示義務と学術の作法は別に確認する。**
次の表は、ACD の許諾が有効に及ぶ範囲で、ACD が要求することを説明している。

| したいこと | ライセンス上 | 補足 |
|---|---|---|
| 論文中で引用・図示する | 追加の許可は不要 | ACD の許諾に基づく利用。法定の引用例外を根拠にする利用は、下のとおり別に確認する |
| 学習用データセットに含める | **明示的に許諾**（§6・Dedicator の権利の範囲で） | TDM の留保をしておらず、機械学習を積極的に許している |
| 授業教材として配る・改変する | 許諾不要 | 教育目的かどうかで扱いが変わることはない（用途制限が無いため） |
| 成果物（モデル・論文・派生コード）に条件が及ぶか | **及ばない**（モデル・出力は §6.4・法の許す限り、派生コードは §4.3・§10.1） | 出力が本作品の許諾に縛られない |
| 出典を書く | **義務ではない**（§10.2） | 歓迎はする。書くなら canonical URL と `SPDX-License-Identifier: LicenseRef-ACD-1.4`（適用された版の番号。SPDX 未収録の間は `LicenseRef-` を付ける・A10） |

**出所の明示は、法令が要求する場合もある。** 例えば日本で、公表された第三者の著作物を
著作権法 32 条の引用として複製する場合、48 条 1 項 1 号は、複製の態様に応じ合理的と認められる
方法・程度で出所を明示することを要求する。48 条 2 項は、出所の明示に伴って著作者名が明らかになる場合や
無名の著作物を除き、表示されている著作者名も示すと定める
（[著作権法 32 条・48 条](https://laws.e-gov.go.jp/law/345AC0000000048)・2026-11-30 に e-Gov 法令 API の全文で照合）。
ACD の有効な許諾に基づく利用と、法定の引用例外に基づく利用を区別する。**A22 の第三者資料のように
ACD が許諾していない素材については、その権利・別の許諾・法定例外を確認する**。§10.2 は、これらの
法的要件を消したり、第三者のライセンスが課す表示条件を免除したりする条ではない。

**学術上の引用・出典表示は、これらに加えて所属機関と学術分野の規範に従う。** 法律や利用する
ライセンスが表示を要求しない場面でも、出典を示さずに他人の成果を自分のものとして提示すれば、
剽窃（plagiarism）になりうる。ACD はこの学術上の判断を変えない。

**逆に、ライセンスが届かないことの一つ**も述べておく。§11.3 は、この献呈の届く外に置くものとして「私が書いた」「私が
推奨している」という**虚偽の表示**を挙げる（禁じる文ではない —— *"is outside what this Dedication reaches"*）。これはライセンスが課した条件ではなく、
虚偽表示がそれ自体として成立するという確認である（§11.3 *"This Dedication does not make a false statement true."*）。ACD が何を許諾しようと独立に成り立つ。

**再現性のために**: この作品を研究対象にするなら、参照すべきは特定のコミットである。
リポジトリは全履歴が公開されており、`LICENSES/FROZEN.md` の存在と Check 453 が
**`FREEZE-DATA` に列挙された凍結ファイルすべての sha256 を pin している**ので、「いつ時点のテキストを見たか」は
機械的に確定できる。主張を信じる必要がなく、確かめられる形にしてあるのは他の面と同じ。

**Application (ACD-1.4).** A publisher knows who directed generation but omits a credit line. Is the historical fact erased, or does §9.4 require publication of the person's name? The direction remains a fact. Section 9.4 sends the separate questions about a duty to say so and a false claim of authorship to §§10 and 11.3 respectively. An omission and an invented authorship statement call for different answers. [§9.4](ACD-1.4.txt#L463-L466)

**適用例（ACD-1.4）**　生成を指揮した人の名前が書籍に載っていなくても、その人が指揮したという事実は変わらない。§9.4 は、利用者に表示義務があるかを §10 に、著作者について虚偽の主張をした場合の扱いを §11.3 に委ねている。

### A26. 権利者が複数いる作品（共同著作物・多数の貢献者）に適用できるか

**適用できるが、届くのは適用した人が持つ権利までである。** §2.7 が明示している ——
「この Dedication は Dedicator が保有する権利にのみ及ぶ。作品が他人の権利のある素材を
取り込んでいる場合、この Dedication はその権利に影響せず、影響させようともせず、その素材が
負担を負っていないという表明でもない」。§13.2 が対応する無保証を述べる。

**適用する側の実務。** §1.4 の Dedicator は「この Dedication を適用する各人または各主体」（その者が権利を持ち、または持ちうる限りで）
なので、**複数人がそれぞれ適用できる**。§1.4 は、Dedicator が複数いるとき各人について別々に働き、1 人の適用が効かなくても他の人の適用に影響しないと述べる。
ただし、**共有の持分と、その共有者が法により行使できる許諾の権限は別である**。全体を自由にしたいなら、
各権利者の適用、必要な合意、代表者の権限が、対象素材と権利を覆うことを確認する。
一部の共有者だけが適用したことから「その人の持分については自由」とも「残る全員の個別の適用が必須」とも
一律には言えない。§3 の放棄・持分の処分と §4 の非独占許諾を分け、法域と共有者間の合意に当てる（下の段）。

**受け取る側が確かめること。** リポジトリが「全貢献者が適用している」と述べているか、
述べていないなら誰が適用したのかを見る。ACD はそれを保証しない —— **保証しないことを
§2.7 と §13.2 で正面から書いている**のであって、書き忘れているのではない。

**法域による差がある（結論は書かない）。** 日本の[著作権法 65 条](https://laws.e-gov.go.jp/law/345AC0000000048) 2 項は、
共有著作権の行使に共有者全員の合意を求める。他方、4 項が準用する 64 条 3 項は代表して行使する者を
定めることを認める。全員の合意と、全員が各自の通知で適用することは同じ要件ではない
（64 条 3 項と 65 条 4 項の準用は、別の AI（PR 5124 の作者）が 2026-11-30 に e-Gov 法令 API の 64・65 条全文で照合したと書くもの。我々の写し `rounds/2026-11-29-jp-chosakukenho-65-e-gov-snapshot.txt` は 65 条だけで 64 条を含まず、64 条は我々は未照合）。
ドイツのように共同著作の持分処分に制約を置く法域もある。
米国著作権局の [PRO Licensing of Jointly Owned Works](https://www.copyright.gov/policy/pro-licensing.pdf) pp. 6–7 は
（別の AI（PR 5124 の作者）が読んだと書くもので、rounds/ に写しは無く我々は未照合）、
共有者間の別段の合意が無い場合、共同所有者が他の共同所有者への利益の精算義務を負いつつ、作品全体の
非独占許諾を行える原則を説明する。これは共有者全員の権利の放棄や、作品全体の独占許諾と同じではない。
ACD の各行為が具体的な共有関係でどこまで効くかは、これらの原則だけでは確定しない。
つまり「1 人が単独で全体を献呈できるか」は法域ごとの問いで、ここでは答えない
（`ACD-1.0.jurisdictions.md` が結論ではなく問いを置いているのと同じ姿勢）。

**人格権には別の規則がある。** 米国では、法律上の *work of visual art* に該当する共同作品につき、共同著作者の一人が作品と対象用途を特定した書面に署名して明示的に放棄すると、その用途について全員の §106A(a) の権利に効く。ただし人格権（§106A）の話で、共同著作者全員の著作財産権を献呈する効果は伴わない（[17 U.S.C. §§101, 106A(e)(1)–(2)](https://www.copyright.gov/title17/92chap1.html#106a)・§106A(e)(1) の冒頭の文は `rounds/2026-11-16-us-ucc-vara-and-eu-trademark-snapshot.txt`）。

**このリポジトリの C5 から、権利者が 1 人だとは結論しない。** AI による実装という
制作過程と、どの権利が存在して誰に帰属するかは別の問いである（§9・§13.2）。
`LICENSES/rounds/` に保存した第三者の言葉は、このリポジトリの献呈から除外している（A22・A23）。
採用者は、実装者の人数や生成方法から推測せず、対象素材ごとの権利と適用通知を確認する。

### A27. 適用した人が亡くなったら／会社が売却・破産したら、受け取った許諾はどうなるか

**本文は、法が許す最大限まで承継人等を拘束すると書く**（どこまで効くかは法域による・A9）。 §2.8 は *"This Dedication, in respect of the Work, binds"* と、Dedication 全体で **Dedicator の承継人・譲受人・相続人・遺言執行者**、および Covered Right や §8 が届く特許請求項の移転先を、法の許す最大限まで拘束すると述べる。移転先は *"takes subject to it to that extent, Section 6 included"* —— Reservation（学習の opt-out）を置いて取り戻すこともできない。§15.5 は *"person"* が法人を含むと定めるので、会社が売却されて権利を受け取る法人も移転先である。

*前の版*: 1.0〜1.3 の §2.8 は拘束する条を §3・§4・§6・§8 と列挙し、§7.2（データベースの抽出の許可）と §2.5（禁反言）を名指していなかった（errata E46・E49）。*person* が法人を含む規定も無かった（errata E58）。1.4 は列挙をやめ、§15.5 に *"person" includes an entity* を足した（§15.5 そのものは 1.2 から）。

**破産・管財人。** §2.9 は、この Dedication のどれも、その条項の上で Dedicator についての倒産手続や管財人の行為を条件にせず、それによって止まりも戻りもしないと述べ、管財人を §2.8 の移転先とする。未履行双務契約に当たるかは法廷地の倒産法が決め、本文は決めない（1.0 の §2.9 は *"fully performed"*・*"and so is not executory"* と分類まで言い切っていたが、欠陥として外した・errata E5・E30）。受領者に義務を課さない構造（§10.1）は、管財人が「履行を拒絶してライセンスを終わらせる」筋道に乗りにくくする
ことを狙っている。米国では 2019 年の最高裁判決（*Mission Product Holdings v. Tempnology*）が、倒産での
拒絶は解除ではなく違反として働き、すでに与えた権利を消さないと判示したので、問いは狭まった
（`ACD-1.0.jurisdictions.md` §5）。米国の外については、**それで足りるかは我々には判断できず、法律家の確認は無い**
（`QUESTIONS-FOR-COUNSEL.md` 問 8・米国倒産法 §365(n) の保護が国をまたぐ事件で衡量に
なった *Jaffé v. Samsung* を含む）。

**それでも残る限界を書く。** 人格権（§12）は法域によって**相続され、放棄も譲渡もできない**
とされる。フランスのように人格権が強い法域では、相続人が氏名表示や同一性保持を主張する
可能性そのものは条文で消せない。§12 は放棄可能な法域では放棄し（§12.1）、それとは別に、放棄が効くかに依らずどの法域でも
**本作品に限定した不行使の約束と同意**（§12.2 *"given for every jurisdiction, whether or not Section 12.1 has effect there"*）を置く二段構えを取るが、**それが相続人に対してどこまで効くか
は法域ごとの問い**である。ここでは答えない（`ACD-1.0.jurisdictions.md` の姿勢と同じ）。

**米国の州法の例（2026-11-28 追記）**: 連邦の VARA（17 U.S.C. §106A）のほかに、州の人格権法が在る。カリフォルニア州の CAPA（Civil Code §987）の対象は、認められた質の原作の絵画・彫刻・素描・ガラス作品で、購入者の commercial use のため契約で制作された作品は除く（(b)(2)）。ここで commercial use は、広告・雑誌・新聞その他の印刷・電子媒体向けに work-for-hire の取決めで制作された美術作品をいう（(b)(7)）—— 商用利用全般の除外ではない。(c)(1) は自作を所有し、かつ占有する作者を除き、故意の物理的な毀損・切断・改変・破壊とその授権を禁じる。(c)(2) は額装・保存・修復をする者について重過失による同じ物理的行為とその授権も禁じる。氏名表示等の権利は (d)、死後 50 年までの存続は (g)(1) が定める。VARA の権利は著作者の生存期間に限られるので、死後の部分は 17 U.S.C. §301(f)(2)(C)（著作者の生存期間を超えて及ぶ権利は先占されない）により連邦法に先占されずに残る。CAPA の権利は「著作者が署名し、明示的にその旨を定めた書面」によらなければ放棄できない（§987(g)(3)）。§12.1 の包括的・無署名の放棄はこの形式を満たさないが、§12.2 の不行使の約束と同意は §12.1 と独立にどの法域でも与えられている（2026-11-29 に 1.4 の本文に当てて直した）。（CAPA の条の写しは `rounds/2026-11-29-us-ca-civil-code-987-capa-findlaw-snapshot.txt` —— 公式の頁 leginfo.legislature.ca.gov と Justia は 2026-11-29 に取得の経路で 403 で、第三者（FindLaw）の頁から取った逐語の片で、公式の写しではない。(g)(3) の放棄の条は建物に組み込まれた作品の例外（(h)(1)）で始まる。VARA と §301 は `rounds/2026-11-16-us-ucc-vara-and-eu-trademark-snapshot.txt` の範囲。）**射程の限定**: CAPA と VARA の対象は、それぞれの法定の美術作品の範囲に限られる。CAPA の対象性は上の定義で個別に確かめる。「ソフトウェア」「データ」という提供形態だけで、含まれる美術作品が保護対象か、ACD の利用への影響が小さいかは決めない。なお署名のある適用通知が、その旨（CAPA の権利を放棄すること）を明示的に定めていれば、CAPA の形式要件も満たしうる —— ACD の通知の文はそれを定めていない。

**CAPA の対象・行為の照合（2026-12-01・AI（ChatGPT））**: 上の (b)(2)・(b)(7)・(c)(1)・(c)(2) は、Petaluma 市が配布する [State of California の法文 PDF](https://storage.googleapis.com/proudcity/petalumaca/uploads/2019/12/CIV_987.pdf) の 1 頁と照合した（末尾の改正表示は Stats. 1994, Ch. 1010, Sec. 30、1995-01-01 施行）。州の現行統合本文への直接取得は今回も 403 で、この PDF を最新の公式統合版とは扱わない。美術作品というだけで全対象・全改変が同じように保護されるとは読まず、対象・行為・放棄の方式を分ける。個別の作品への適用や ACD の約束の効力を、作者本人や法律家が確認したという記録ではない。

**VARA の権利にも、施行前の著作物への例外がある。**17 U.S.C. §106A(d)(2) は、VARA の施行日（Visual Artists Rights Act of 1990 §610(a) の定める日）より前に作られ、その日までに著作者から所有権が移転されていない視覚芸術の著作物については、VARA の権利は §106 の権利と同範囲で、§106 の権利と同時に消滅するとする。すなわち施行前の著作物では、VARA の権利は著作者の生存期間ではなく §106 の権利の存続期間に連動する。§106A の逐語は https://www.law.cornell.edu/uscode/text/17/106A（別の AI（Muse）が 2026-11-29 に確かめたと書く・rounds/ に写しは無い）。

**受け取る側にとっての実務的な帰結。** 権利者の変更だけを理由に、ACD が新たな受け入れや
許可の取り直しを要求することはない（§2.3・§2.8）。ただし、これは特定の承継人に必ず対抗
できるという意味ではない。「Dedicator がその権利を持っていたか」（§2.7・§13.2）に加え、
承継人への効力・優先関係は適用法による。`ADOPTING.md` の署名・記録・後の譲受人の説明も
参照し、権利関係が争われた場合はその法域で確認する。これらは ACD が加える利用条件ではない。

**Application (ACD-1.4).** A reseller receives a copy through two intermediaries and wants to rely on a covenant. Must it show a direct transfer from the Dedicator? Section 5.3 names direct and indirect recipients and identifies the covenants covered. Reliance as an intended beneficiary depends on the effect local law gives it. Sections 3 and 4 operate in the recipient's favour independently of Section 5.3. [§5.3](ACD-1.4.txt#L324-L329)

**適用例（ACD-1.4）**　二つの仲介業者を経て複製を受け取った販売店も、§5.3 が列挙する約束について、適用法が認める範囲で受益者として援用できる。適用者から直接受け取ったことは条件に含まれない。§3 と §4 は、この受益者としての扱いとは独立して受領者にも効く。

### A28. 個人データを含む作品に適用したい／そういう作品を学習に使いたい。何を確かめればよいか

**ACD の適用だけで、個人データの処理が適法だとは判断できない。** §11.4 は、データ保護法に基づく許可を与えないと明記している。この文は Dedicator 本人のデータにも当たり、その次にある「他人の許諾を Dedicator は与えられない」という文だけに限られない。本人の privacy・publicity・personality の権利についての §5.2(d) は、不行使の約束であり、データ保護法上の同意を与える文ではない（虚偽の表示は除く）。

**同意を撤回できることと、同意が法的根拠になることは両立する。** GDPR では、要件を満たす同意は処理の法的根拠の一つであり、撤回前に GDPR に従って行われた処理の適法性は、撤回だけでは失われない。撤回後は同意だけに依拠していた処理を止める必要がある。他の目的について適法な別の根拠に基づく処理まで、撤回だけで止まるとは限らない。ACD の権利許諾が不可撤回であることから、この同意まで不可撤回にはならない（[EDPB Guidelines 05/2020](https://www.edpb.europa.eu/system/files/documents/files/file1/edpb_guidelines_202005_consent_en.pdf) ¶¶2–5, 113, 117–118 —— 2026-12-01 に我々が PDF から字を取り出して段落を照らした: `rounds/2026-12-01-eu-edpb-guidelines-05-2020-consent-withdrawal-snapshot.txt`。指針は法そのものではない）。

*前の版*: 1.0 の §11.4 は本人が写っている場合も「与えられない」と言い、言い過ぎだった（errata E43・1.4 で他人に限った）。本人の人格的な権利を主張しない約束（§5.2(d)）は 1.2 から（errata E31）。

**したがって、確かめるべきことは 2 段に分かれる。**

| 段 | 何を確かめるか | どこで答えが出るか |
|---|---|---|
| **1 段目: ACD が与える権利** | Dedicator のどの権利について、どの利用が許されるか | 本文の範囲を確認する（§4.1・§6.1・§6.4、特許は §8.1〜§8.5）。権利保有・法的効力は別途確認が必要で、§13.2 は保証しない |
| **2 段目: ACD が与えない許可・他の法的根拠** | Dedicator 本人を含む個人データ・肖像・音声・実演について、予定する処理に必要な根拠があるか | GDPR や各国法の要件と、当該処理の目的・主体・範囲に即して確認する。別途の有効な同意が根拠になる場合もあるが、ACD の表示だけでは確認できない |

**なぜ ACD の表示だけでは 2 段目が決まらないのか。** データ保護法上の評価は、**誰が、何の目的で、どの処理を行うか**に対応する。GDPR の同意に依拠するなら、管理者は自由意思による、特定され、十分な情報を得た、明確な同意を取得したと示せなければならない。本人が必要な情報を得て別途その処理に同意する道まで否定するものではないが、ACD の著作権等の許諾はその同意を代替しない（同 EDPB 指針 ¶¶8–9, 107, 121–123）。

**適用する側への実務的な帰結。** 個人データを含む作品に ACD を適用するのは自由だが、
**それによって受領者の処理が適法になるわけではない**。適用者にできる有用なことは、
ライセンスの文言を強めることではなく、**素材の性質を記述すること** —— どのような
データが含まれるか、どこから来たか、どのような同意や法的根拠のもとで集めたか。
それは本ライセンスが要求する義務ではない（§10.1 は Work について受領者に何も求めず、データの来歴の記述は Dedicator にも求めていない）が、
**受領者が 2 段目を評価するための材料の一つ**である。受領者自身の処理目的・主体・範囲と、同意等がその処理を覆うかも併せて確認する。

**使う側への実務的な帰結。** 1 段目では本文の範囲と Dedicator の権利を確かめ、2 段目では予定する処理の法的根拠を確認する。§13.2 が「使用が他者の権利を侵害しないことを保証しない」と
明示するのは、この境界を曖昧にしないためである。

**この節が言っていないこと。** 個人データを含む作品を学習に使ってよいかどうか。それは
法域と目的と根拠によって決まり、**ライセンスの読み方では決まらない**。

**Application (ACD-1.4).** A compiler applies ACD-1.4 to a training dataset and says that OSI approval of ACD would also settle who owns the photographs in it and the privacy of the people shown. It would not: approval concerns the licence text, not a particular dataset. §2.7 limits the Dedication to the Dedicator's own rights, and §11.4 leaves privacy and data-protection law outside the grant. For a given use, record the licence version, the compiler's rights, any rights others hold, and any other legal basis the use needs. (A scene from another AI's (ChatGPT's) PR 4895, checked against the 1.4 text on 2026-11-30, agenda 47.)

### A29. 作品に第三者が付けた「学習禁止」シグナルは、このライセンスで無効になるのか

**ならない。§6.3 が「撤回する」と書いているのは、Dedicator が撤回できる Reservation についてだけである。**

条文は 2 つの作用を持ち、**効く範囲が違う。**

| 作用 | 誰の Reservation に効くか |
|---|---|
| **撤回（withdraw）** | **Dedicator が撤回する権限を持つものだけ。** 例: 配布者として自分で付けた metadata、hosting 側の既定 robots directive のうち自分で外せるもの |
| **依拠しない宣言（disclaim reliance）** | **誰が付けたものについても成り立つ。** Dedicator は「その signal を根拠に権利主張しない」と述べているだけで、他人の権利には触れていない |

**したがって、第三者が自分の権利の行使として付けた Reservation に、ACD は触れない**（それが法の上で有効かは、その権利者と法域の法が決める）。
§6.2 の末文が *"does not purport to defeat a Reservation made by another rightsholder"* と述べ、
§2.7 が instrument 全体を「Dedicator が持つ権利」に縛っている。**届かない撤回は、届かない。**

§6.3 自身も、他の権利者が自分の権利の行使として置いた Reservation については *"the Dedicator has no power to withdraw it and Section 6.3 does not purport to give one"* と述べる。

*前の版*: 1.0 ではこの答えが 3 条（§2.7 → §6.2 → §6.3）に分かれ、1 条だけ読んだ人には「他人の signal まで剥がす」と読めた。§6.3 の「撤回する力が無い」の文は 1.1 から（`ACD-1.1-CHANGELIST.md` §1・2026-09-14）。

**利用者にとっての実務的な帰結**: **ACD の作品を学習に使う前に、第三者の Reservation が
付いていないかは自分で確かめる必要がある。** このライセンスはそれを肩代わりしない ——
§13.2（無保証）と §2.7（保有する権利にのみ及ぶ）が、その限界を条文で述べている。

**Application (ACD-1.4).** A hosting provider adds a default no-training header to every response. Does that alone establish a reservation by the Dedicator of the Dedicator's rights? Section 6.2 addresses the signal whoever placed it, within the Dedicator's rights. The provider could separately hold a right of its own. Whether it exercised that right and whether the Dedicator can withdraw anything are separate questions. [§6.2](ACD-1.4.txt#L338-L346) [§6.3](ACD-1.4.txt#L348-L355)

**適用例（ACD-1.4）**　配信事業者が既定で付ける学習拒否ヘッダーは、§6.2 により、適用者の Covered Rights と特許請求項に関する限り、Reservation とは読まない。配信事業者が自ら持つ権利を行使して留保した場合、適用者にはそれを撤回する力が無く、§6.3 もその力を与えようとしない。依拠しない旨の宣言はこの場合も与えられる（§6.3）。

### A30. 適用した本人が、同じ作品を別のライセンス（GPL・商用ライセンス等）でも配ってよいか

**配ってよい。ただし、その別ライセンスは ACD を狭めない。** 本人（Dedicator）も、作品を
受け取って配る側としては「You」に当たり、§4.5 により好きな条件で頒布できる（ただし §4.5 の末文は、Dedicator である素材に §5 が禁じることを課すことまでは許さない）。一方 §2.2 は、
Dedicator が既に公開した写しについて「さらなる条件・制限を課すこと」を、この Dedication の何も許さない
と述べ（*"Nothing in this Dedication permits the Dedicator … to impose any further term, condition, or
restriction"* —— 禁止の文ではなく、許す根拠が無いという文・2026-11-27 に言い換えを本文に寄せた）、
約束として禁じるのは §5.2(b) である —— 契約・利用規約・クリックスルー等の付随手段で、ACD が課さない
義務を Work に課さないと約束する。§4.5 の末文が、§5 が禁じることを Dedicator である素材に課すことまでは許さないと述べる。

**両者は次のように噛み合う。**

| 配るもの | 本人が付けた別ライセンスの効き方 |
|---|---|
| **ACD を適用した Work そのもの** | **受領者は ACD の下でも使える。** 別ライセンスの条件は、本人の権利によって Work を縛らない —— §2.2 はそれを許す根拠が無いと言い、§5.2(b) は付随の手段で課さないと約束する（商標・名と、写しや使用の許しでないサービスの代金として合意した支払いを除く） |
| **本人が新たに書き足した部分**（ACD を適用していないもの） | **別ライセンスがそのまま効く。** その部分は「Work」ではない（§1.3 は Work を「Dedicator が適用した素材」と定義する） |

**つまり二重頒布（dual distribution）は普通にできるが、商用ライセンスを買わせて ACD 部分の
利用を制限することはできない。** 有償で売れるのは、ACD を適用していない付加部分・保守・
保証・サポートである。§5.1 と §5.2(b) は *"a payment You agreed to make for providing a copy or for a service that is not permission to use the Work"* を除く —— 写しや保守・サポートの代金は取れるが、許しそのものを「サービス」と名づけた代金は取れない。

*前の版*: 1.2 と 1.3 の §5.1 第 2 肢は、この代金の請求まで主張しないと読める語だった。1.4 草案は *"a payment You agreed to make"* を例外に足し、T118 でそれを写しとサービスの代金に限って §5.2(b) にも置いた。

**⚠ この答えの大半は §4.5 の中には書かれていない**（§4.5 の末文が §5 が禁じることを Dedicator である素材に課すことまでは許さないと述べるほかは、§2.2・§5.2(b)・§1.3 に分かれている）。
2026-11-01 に外部の敵対的レビューがこの読みを問い（`ACD-1.0.against.md` #279）、
次版の草案に相互参照を足すことも検討したが、**答えは本文全体で既に出ており、足す語は
長さ（register B3）に対する費用になる**ので、本文は変えずにこの FAQ で答えることにした
（`ACD-1.4-CHANGELIST.md`「外部の AI による敵対的レビューを当てた結果（2026-11-01）」節）。
**審査者が同じ問いを立てうることは変わらない** —— 1 条だけ読む読者のために、ここに書く。

**Application (ACD-1.4).** A distributor wants to authorize its production contractor before the contractor receives any copy. Does ACD require every authorization to pass through the original author? The Covered Rights licence is expressly sublicensable and transferable. A recipient exercising permission can also have rights directly from the Dedicator. Identify which route is being invoked and the rights that the Dedicator held in the first place. [§4.1](ACD-1.4.txt#L222-L224)

**適用例（ACD-1.4）**　配布者が作業を委託するとき、§4.1 の Covered Rights の許諾は再許諾も移転も認めている。委託先が配布者から再許諾を受ける場合と、自ら許しを行使する者（§1.6・§4.6 の You）として適用者の許諾を直接行使する場合のどちらかを確認する。いずれも出発点は適用者が持つ権利である。

### A31. モデルの重みを営業秘密として守ってきた。ACD を付けて公開すると、営業秘密はどうなるのか

**ACD は営業秘密を名指して許諾していない。ただし受け手に営業秘密を主張しない約束は届く。そして公開した時点で、秘密は事実として失われる。**

- **許諾の面**: §1.5 の Covered Rights は著作権・実演・放送・データベース権・不正な抽出に対する権利と
  「同様の効果を持つ権利」を挙げ、**営業秘密を名指していない**。それが「同様の効果を持つ権利」に
  含まれるかは本文が決めておらず、法域による（`ACD-1.0.against.md` #31・OpenMDW は明示的に含める）。
  §11.4 は、ACD が及ぶのは Covered Rights・§8 の特許・§12 の人格権だと述べ、同じ文で *"save that the covenants in
  Section 5 are promises about the Dedicator's own conduct and are not limited by this sentence"* と §5 の約束を外す
  （2026-11-27 訂正: この行は後半を落とし「だけ」と書いていた）。**§1.5 の第 1 文は開いた類である**:
  *"every right that the Dedicator holds or may come to hold in the Work … however arising, including …"* で、
  列は例示なので、営業秘密が第 1 文の内と読む側も立つ（`ACD-1.5-UNIQUE-READING.md` の §1.6 第 1 文の行・
  1.5 草案でも同じ）。
- **約束の面（有利）**: §5.1 第 2 文 *"any claim or cause of action, whether now known or unknown, that treats as
  wrongful, or as without legal basis, a use of the Work that this Dedication permits or purports to permit"* は、
  受け手の使用を営業秘密の不正使用とする Dedicator の請求にも届く（列挙された例外 —— 特許・商標と名・虚偽の言明・
  合意した支払い —— のどれでもない）。この一般の約束は 1.2 から在り、1.0・1.1 には無い。**逆側**: 約束は許諾でない
  （Chestek 氏 2024-10-05 は別の草案に「営業秘密の権利を与えない」ことを OSD の問題と書いた・`against.md` #31）。
  **相手を「第三者」と呼ぶだけでは、Dedicator の請求が残るとは言えない。** §1.6 の You は許しを行使する者で、
  §2.3 は事前の認識や受諾を求めない。§5.1 は、秘密を盗んだ人や元の雇用者という人物の類を例外にしていない。
  許された使用への請求なのか、それとは別の取得行為などへの請求なのかを、行為・時点・権利者から区別する必要があり、
  個別の請求が残るかは未確認である。§2.7 が触れないとするのは**他の権利者が持つ権利**で、Dedicator が他人に対して持つ
  請求すべてではない。営業秘密が Covered Rights の内なら §3 の放棄も問題になるが、約束だけなら相手の呼び方で
  権利が一律に保存される、という対比にはできない。
- **事実の面**: 営業秘密の保護は秘密であることに依存するので、重みを誰でも取得できる形で公開すれば、
  **許諾の有無にかかわらず**秘密としての保護は残らない。ACD を付けても付けなくても同じである。

**したがって「ACD を付けたから営業秘密を手放した」でも「営業秘密は ACD の外だから守られている」でもない。**
守りたい秘密があるなら、公開しないことだけが手段である。逆に、第三者の営業秘密を含むデータで
学習したモデルを公開する場合、その第三者に対する責任（契約・不正競争）は ACD の外に残る（§2.7 / §13.2）。

2026-11-01 の外部監査（`ACD-1.4-ADVERSARIAL-TRIAGE.md` の J-18・B-06）が、「AI 完全フリー」という
見え方がこの境界を隠すと指摘したので、使う側の問いとしてここに置いた。

### A32. 特許を持っている。その方法を説明した文書に ACD を付けてよいか

**付けてよいが、その方法の特許を手放すことに近い。** ACD-1.4 の §8.4 は、Work が教える特徴について、学習から生じたモデルと出力に特許許諾を及ぼす。

- **何が起きるか**: 誰かがあなたの文書でモデルを学習し、そのモデルが方法を実施するコードを出力すれば、その出力についてあなたの請求項は許諾されている。文書そのものは方法を実施しないので §8.1 が届くかは読みが分かれるが、§8.4 は届く。**小さなモデルを経由するだけで足りる。**
- **止められるか**: 止められない。§8.2 は条件を置かず、Dedicator がこの Dedication の下で終わらせることもできない（特許訴訟を起こされても）。範囲を後から狭める根拠は §2.2 が与えず、特許を主張しない約束は §8.6 に在る（2026-11-29 に 1.4 の本文に当てて直した）。
- **どうすればよいか**: その方法の特許を保ちたいなら、説明文書に ACD を付けない。**特許を持つ組織が文書に適用する前に確かめるべき最大の点である**（`against.md` #16 / #282・register B7）。
- **版**: 1.0 の §8.4 は因果の限定を持たず、もっと広い。1.1〜1.3 は読みが割れている（#282）。

**これは法律の助言ではない。** 法的レビューは受けていない。

**Application (ACD-1.4).** A company practices a patent claim in the dedicated tool and in an unrelated device. Does coverage of the first use clear the second? Section 8.3 ties coverage to the acts described by §§8.1 and 8.4. Identify the product, feature and act for each use. A claim number shared by the two examples cannot substitute for that analysis. [§8.3](ACD-1.4.txt#L407-L409)

**適用例（ACD-1.4）**　ACD を適用したツールと無関係な装置の双方で同じ特許請求項を実施しても、ツールについての許諾だけで装置の実施まで許諾されたとは判断できない。§8.3 に従い、それぞれの製品のどの機能について、どの行為が §8.1 または §8.4 に該当するかを確認する。

### A33. ACD のファイルのタグを残したまま手を入れた。自分の改変分まで ACD になるのか

> **English:** Keeping a tag that was already there is not applying the Dedication, on our reading.
> Section 16.1 speaks of placing a notice in order to apply it, and Section 1.4 (1.0: Section 1.3)
> makes a Dedicator of the person applying it. You are free to keep or remove the tag (Section 10.2).
> If your changes are under other terms, say so next to the tag. No court has tested this.

**なぜ問うか**: 有効に適用された場合、§3 の献呈と §8 の許諾には本文上の撤回・終了の仕組みがない。そのため既存のタグを残して改変版を配るときにも、誰がどの素材に適用したのかを確かめる必要がある。**SPDX のタグは REUSE などの道具が既定で残すので、誤った適用は起きやすい**（2026-12-01 に戻した文: 別の AI の訂正がこの不利な事実を落としていた）。ACD-1.4 からタグだけでも適用になるので（§16.1・`ACD-1.1-SELF-AUDIT.md` §3v）、この線がタグにも引かれる。§16.2 は Dedicator が置いたタグを十分な通知とするが、誤って残しただけでも有効な適用が必ず成立し、錯誤などの法上の救済も無いとまでは定めない。成立と法上の救済は **A20** と[法律家への問い 4](QUESTIONS-FOR-COUNSEL.md)に残る。

- **読みの根拠**: §16.1 は *"To apply this Dedication, place a notice"* で、目的の語と「置く」行為の語を持つ。残すことはどちらにも当たらない。寄与の黙示の許諾（inbound=outbound）についても、Pamela Chestek 氏（OSI のライセンス委員会の委員・元委員長。委員会の判断ではない）は *"But implied licenses are narrowly construed and there is also some really weird, underinclusive case law around implied licenses in some circuits in the U.S."* と書いた（`license-discuss` 2025-12-08）—— 上流への寄与の話で、下流で改変して配る人のタグの話ではないが、「残しただけで適用」と扱う読みは黙示の側で、狭く解釈される向きに在る。 **⚠ 同じ通の後段は逆の向き**: 氏は、寄与した人は寄与するときに project の licence の条件を受け入れている（*"When I created my contribution I necessarily accepted the terms of the outbound license"*）と書き、条件を知り、寄与がその条件で許諾されると分かっていたことを、黙示の inbound=outbound と同じ仕組みと述べた。タグを残したまま改変して配る人にこの仕組みを当てれば、改変分を同じ条件で出したと読む側の材料になる（写し: `rounds/2025-12-license-discuss-contributor-clauses-chestek-express-observed.txt`）。
- **どうすればよいか**: 改変分を別の条件で出すなら、タグの隣にそう書く。書かないと次の読み手には区別できない。
- **⚠ 逆側**: これは読みであって判決ではない。残したまま配ったことを適用の表示と見る余地はある。この余地は errata E90（重さ Medium・1.4 では一部）に記録した: 1.4 の §16.2 は「Dedicator が置いた notice」に絞ったが、Dedicator は「適用する者」と定義されるので語が円を描き、この答えは本文ではなく我々の読みに頼っている。1.5 草案は、他人の notice を*それが適用している素材と一緒に*渡す・記録すること、名を挙げることは、適用するためでない限り適用でない、と本文に足した（CHANGES の 16）。errata E90 の逆側は、notice を新しい素材へ写した人はその素材に適用している（そうでないと受け手はタグに頼れない）と読む —— 写すことは 1.5 草案の除外（渡す・記録する）に当たらず、その人がその素材の Dedicator なら適用と読まれうる、までで、本文の語がそう決めるのではない。
- **本文の外の話**: 改変者の表示に依拠した受領者の主張（黙示の許諾や estoppel）は ACD の外の一般法の問題である。§2.5 は Dedicator（と §5.3 により §2.8 が名指す承継人など）の行為にしか掛からない。

**これは法律の助言ではない。** 法的レビューは受けていない。

**Application (ACD-1.4).** A maintainer includes a translation whose submitter expressly chose other terms. A mirror later redistributes the package. Who promised to identify the exception? The undertaking attaches to the Dedicator who included the material or caused its inclusion. It calls for identification accompanying the Work. Its text does not impose the undertaking on the mirror merely for receiving or redistributing the package. [§2.6](ACD-1.4.txt#L168-L182)

**適用例（ACD-1.4）**　投稿者が提出時に別条件を指定した翻訳を作品に含める場合、§2.6 で対象外の素材を識別できる表示を約束しているのは、その翻訳を含めた、または含めさせた適用者である。完成したパッケージを受け取って再配布しただけのミラーには、この約束は課されない。

### A34. 自分の作品の一部（例: `corpus/`）だけは学習に使わせたくない。opt-out の通知を置けば ACD から外れるか

> **English (ACD-1.4):** A Reservation alone does not take material out of an ACD notice's scope. Before applying the Dedication, You can identify only the material You intend to dedicate: Section 16.2 applies the notice to the material it identifies, and material outside that identified scope does not become part of the Work through that notice (Section 1.3). Within the scope of a broader notice, Section 16.2 recognises a narrower notice that assigns material to other terms, such as another licence or a reservation of all rights. A notice that only reserves text and data mining or training (an Article 4(3) DSM opt-out, a robots or "noai" signal) assigns nothing to other terms. So far as the Dedicator's Covered Rights and patent claims are concerned, Section 6.2 does not read it as a Reservation. Neither way of setting the scope withdraws permissions already given under the Dedication (Section 2.2).

**opt-out だけでは、ACD の通知が対象とする素材を外せない。ただし、最初の適用で対象素材を限定することと、広い通知の対象内に別条件の例外を置くことは別である。** この答えは **確定した ACD-1.4 の文**についてのもの（2026-11-23 に凍結した本文で引用を確かめた）（§16.2 の第 2・第 3 文と、2026-11-10 に足した *"a notice that is only a Reservation assigns nothing to other terms (Section 6.2)"*・`ACD-1.4-SECOND-CLARITY-TRIAL.md` §14.24 の T52）。

- **最初から対象に含めない方法**: まだ ACD を適用していないプロジェクトなら、例えば通知で「ACD-1.4 は `src/` 内の素材だけに適用する」と識別する。§16.2 はその通知が識別する素材に適用し、`corpus/` がその範囲外なら、その通知によって Work にはならない（§1.3）。範囲外に置くために、別ライセンスやすべての権利を留保する通知まで必須とはしていない。
- **広い通知の対象内に例外を置く方法**: 適用するとき、その素材の隣に別のライセンスを名指す通知か、すべての権利を留保する表示を置く（§16.2 の「狭い通知」）。学習だけを禁じる別条件を使う場合も、単に Reservation を置くことと、その素材を別の条件へ割り当てることを区別する。
- **外れない通知**: TDM や学習の留保だけを述べる通知、robots の指示、"noai" の meta、ホスティングが既定で付ける信号。どれも「他の条件への割り当て」ではなく、§6.2 は Dedicator の Covered Rights と特許請求項に関する限り、それを Reservation として読まない。§6.3 は Dedicator 自身が後から置いた Reservation も撤回する。
- **なぜこう決めたか**: 留保だけの通知で素材が外れると読めると、サイト全体に置いた robots の AI 拒否まで「狭い通知」になり、§6 の約束が通知 1 つで外れる。自動化システムが判定できない許可は、学ばれるための作品にとっては許可でない、という §6.5 の理由にも反する。
- **1.0 では**: 1.0 には「狭い通知」の文が無い。ACD-1.0 の通知が `corpus/` を含む素材に付いていれば、`corpus/` は Work で、そこに置いた opt-out は §6.2 により Reservation と読まれず、§6.3 により撤回される。通知の範囲を `corpus/` の外に限っても、§1.2 の *"in whole or in part"* により素材全体が Work と読まれうる（errata E61・1.4 草案で外した）。1.0 で `corpus/` を確実に外すには、範囲を限るだけでなく、`corpus/` が別の条件に属することを明示する（他のライセンスを名指すか、すべての権利の留保を置く）。E61 自体は害が確実だとは言っていない（*"to which"* と表示の範囲は逆を指す）ので、ここも「読まれうる」に留める（portfolio-aa の指摘で 2026-11-10 に足した）。
- **⚠ 逆側**: 有効な適用の範囲に含まれる素材については、opt-out だけを置いても本文上の除外にはならず、§2.2 は撤回の仕組みを置かない。ただし、opt-out で除外したつもりの人にも有効な適用が成立したか、錯誤について法上の救済があるかは別の問いである（**A20**・法律家への問い 4）。この項は通知の本文上の扱いを説明するもので、誤認があっても必ず撤回不能の献呈が成立するとの判断ではない。
- **一度出した素材は戻らない**: 後から別の条件の通知を置いても、既に ACD で出した素材は戻らない（§2.2）。受領者からは、どちらの通知が先かが見えにくいことがある。

**これは法律の助言ではない。** 法的レビューは受けていない。

### A35. 不行使の約束は許諾と同じか

> **English (ACD-1.4):** In the acts and circumstances considered by these patent cases, courts treated a covenant not to sue as a licence or a public non-enforcement statement as consent. Those holdings do not make every non-enforcement promise an unlimited licence. But none of the three cases decides whether a gratuitous public promise is irrevocable. Section 8.6 is the patent covenant, tied to the claims and acts Sections 8.1 and 8.4 reach; Section 5.1 expressly excepts patent infringement from its general claim covenant. Section 2.2 states the Dedication is irrevocable, and Section 2.5 states the reliance it is made to induce. Whether a court treats that as enough, where no consideration was given, is unverified.

**これらの特許事件では、対象行為と具体的事情の範囲で許諾又は同意として扱われた。無償の公の約束の取消不能性は、どの判決も決めていない。** TransCore では和解が承認した販売と消尽、Moderna では公の言明による期間中の consent とその撤回が判断された。すべての不行使の約束を、範囲の限られない許諾と同じにする判断ではない。ACD-1.4 の特許不行使の約束は §8.6 で、§8.1・§8.4 が届く請求項と行為に対応する。§5.1 の一般の請求についての約束は特許侵害を除外して §8 を指す。§2.2 は献呈の撤回不能の表示、§2.5 は依拠の意図と禁反言の約束である。この答えは **確定した ACD-1.4 の文**についてのもの（2026-11-23 に凍結した本文で引用を確かめた）。

- **米国・特許——TransCore**: *TransCore, LP v. Electronic Transaction Consultants Corp.*, 563 F.3d 1271, 1275–76 (Fed. Cir. 2009)。[CAFC 公開の判決本文](https://www.cafc.uscourts.gov/opinions-orders/08-1430.pdf)（PDF 7〜9 頁）を、別の AI（ChatGPT）が 2026-11-30 に読んだと書き、我々は 2026-12-01 に同じ PDF から字を取り出して判示 6 文を照らした（`rounds/2026-12-01-us-transcore-v-etc-2009-fed-cir-exhaustion-covenant-snapshot.txt`・上の 3 つの引用もこの写しに在る。Justia と CourtListener は 2026-11-30 に 403 だった）。不行使の約束と非独占の特許許諾は、ともに特許権者による行為の承認として扱われるが、判決が問うのは和解が具体的にどの行為を承認したかである。この事件の広い約束が販売を含むため、販売に伴う消尽が認められた。任意の約束が全分野の許諾と同じになる、または約束の範囲が無制限になるという判示ではない（2026-11-30 に別の AI が二次的な抜粋への依存を公式本文との照合に更新し、2026-12-01 に我々が写しで照らした）。
- **米国・最高裁——De Forest**: *De Forest Radio Tel. & Telegraph Co. v. United States*, 273 U.S. 236, 241–242 (1927)。*"No formal granting of a license is necessary in order to give it effect. Any language used by the owner of the patent or any conduct on his part exhibited to another, from which that other may properly infer that the owner consents to his use of the patent in making or using it, or selling it, upon which the other acts, constitutes a license, and a defense to an action for a tort."* —— 方式は要らず、相手が依拠して行為したことが許諾の成立の要素である。無償か有償かは *"must, of course, depend upon the circumstances"* とされる（引用は `rounds/2026-11-30-us-de-forest-1927-implied-licence-snapshot.txt` の写しに当てた）。
- **英国・特許——Moderna**: *Pfizer Inc v ModernaTX Inc* [2024] EWHC 1648 (Pat)。[司法府公開の判決本文](https://www.judiciary.uk/wp-content/uploads/2024/07/Pfizer-Inc-and-another-v-Modernatx-Inc-02.07.24-1.pdf) ¶183–192・¶197 と Annex 1 を、別の AI（ChatGPT）が 2026-11-30 に読んだと書き、我々は 2026-12-01 に同じ PDF から字を取り出して ¶183・184・186〜189・191・192・197 と Annex 1 の誓約の文を照らした（`rounds/2026-12-01-uk-pfizer-v-moderna-2024-ewhc-1648-paras-183-192-197-annex1-snapshot.txt`。¶57〜182 と ¶193〜196 は読んでいない）。裁判所は、この特許不行使の言明を Patents Act 1977 s.60 の consent と扱い、2020-10-08 から 2022-03-07 までの同意を認めた一方、同意は撤回可能とし、後の言明による撤回を認めた。¶183 自体も、権利行使を控えることが常に同意に等しいわけではないと区別している。したがってこの 2024 年判決は、ACD の無償の約束やすべての不行使を取消不能の許諾と扱う根拠にはならない（2026-11-30 に別の AI が当該段落と付属の言明を公式本文で照合したと書き、2026-12-01 に我々が写しで照らした）。¶186 は *"'consent' is perfectly capable of being given and then withdrawn"*、¶192 は *"non-contractual consent … between 8 October 2020 and 7 March 2022"*。
- **⚠ 逆側——3 つの判決のいずれも、無償の公の約束が取消不能であるとは判断していない**: TransCore の約束は 450 万ドルの和解金と交換のもので、対価があった。De Forest では、許諾者は補償を後の精算に回していた（*"only postponing to subsequent settlement what reasonable compensation, if any, it might claim for its license"*）ので、無償の許諾が取消不能であることは判断されていない。Moderna では、¶186 で *"consent is perfectly capable of being given and then withdrawn"* とされ、2022-03-07 の言明による撤回が認められた。¶197 は、契約があれば consent に「取消不能性という付加的な次元」が生じうるとするが、Moderna の言明にはその次元が無かった。¶14 では、Pfizer/BioNTech は *"they advance no case to the effect that, in manufacturing a COVID-19 vaccine, they acted or relied on or were induced by the Pledge"* と、依拠して行為したとの主張を立てないと認めている（我々の写しに在る）。
- **⚠ 逆側——TransCore の系統そのものの読みにくさ**: のちに委員長になった McCoy Smith 氏（2026-01〜）は、当時 Intel で BSD+Patent を提出した立場で、*"I find the Transcore line of cases, considered together, quite murky on how one determines when, and of what scope, an implied patent license exists"* と書いた（`license-review` 2016-01-21）。論じたのは黙示の特許の許諾の範囲で、約束の撤回ではないが、上の「実質は同じ」を TransCore の 1 句だけで支えるのは強すぎるという向きの材料になる。アーカイブ全体で、Moderna の誓約の撤回や、公の特許の誓約の撤回可能性を論じた通は見つかっていない（cb の採掘・2026-11-30）。
- **英国・著作権では未確認**: 英国の著作権法で covenant not to sue が CDPA 1988 s.90(4) の「licence」に当たり、後継者を拘束するかは未確認である。Moderna は特許法 s.60 の事案で、著作権の事案ではない。
- **1.5 草案では**: 草案の 2.5(b) が特許不行使の約束を置き、2.5(a)・(c)・(d) は別の権利・請求を扱う。2.2 が Covered Rights の許諾、2.3 が特許の許諾、2.4 が許諾を撤回不能（irrevocable）とし、7.1 が献呈そのものを撤回不能とする。TransCore の等価性の整理は、草案が許諾と約束を並べることの支えになる。

**これは法律の助言ではない。** 法的レビューは受けていない。

## B. プロセスの疑問

### B1. いまどの段階か

`LICENSES/FROZEN.md` の `VENUE-DATA` marker が**単一ソース**である（Check 458 が 5 ファイルとの整合を BLOCKING で強制）。**ACD-1.0 を OSI `license-discuss`（一般的な議論リスト）へ投稿した**ところまでで、承認申請の窓口である `license-review` へも、SPDX へも出していない。**承認の手続きはまだ何も始まっていない。**

- **出す版**: 2026-11-23 の合議（議題 3）で、提出対象を確定した **ACD-1.4** に切り替えた（`ACD-1.0.submission.md` の `SUBMISSION-TARGET`）。ただし 1.4 の新しい語をオーナーが `license-discuss` へ自分の言葉で出し、少なくとも 30 日置くまで、提出の門は開かない。
- **このリポジトリが適用しているのも ACD-1.4**（root の `LICENSE`）。1.1〜1.4 はどれも確定・凍結した版で、どれも承認されていない。
- **「反応待ち」は「届いている」を意味しない。** 我々の投稿のうち**少なくとも 3 通**が moderation で拒否され、リストに届いていない（`ACD-1.0.against.md` #215・発信状態の単一ソースは `FROZEN.md` の `POSTING-STATUS`）。

### B2. OSI が却下したら / 反応が無かったら

**却下は結果であって失敗ではない。** 想定問答 meta 分冊 Q20 に**撤回すべき条件を事前に**
書いてある（既存 1 本で 3 つの gap が埋まると示された / dedication 形式を扱わないと述べられた /
§4 が独立の許諾として機能しないと指摘され反論できなかった / 実使用 1 件では対象外と述べられた）。

**反応が無かった場合も事実として記録する** —— `ACD-1.0.discussion-log.md` が空のままなら
「スレッドは反応を得られなかった」と書くのが正しく、起きなかった議論を匂わせるより良い。
**ただし「反応が無かった」と「届かなかった」は別の事実である**（2026-09-27 追記）—— moderation で拒否された
投稿について「反応を得られなかった」と書くと、リストが読んで黙ったかのように読める。拒否が分かっている投稿は
**拒否された**と書き、届いたか分からない投稿は**分からない**と書く（アーカイブを取得できなかった日も同じ）。

### B3. SPDX にはいつ出すのか

**実使用が増えてから。** SPDX は「相当程度の実使用」を求めるが、現在の使用実績は本リポジトリ
1 件である。**満たしていないものを出さない**という判断であって、順序の都合ではない。

### B4. 次の版はいつ作るのか

**直すべき欠陥が記録されたとき、次版の草案で直す。確定した版は直さない。** 版を確定するたびに本文を凍結し（`FROZEN.md`・Check 453 が sha256 で pin する）、見つけた欠陥は `ACD-1.0.errata.md`（1.0 にも在る文）か `ACD-1.1-SELF-AUDIT.md`（後の版が持ち込んだ文）に記録して、次版の草案で直す。いまの作業場は `LICENSES/README.md` の「次版の草案」行が名指す（版が動くたびにここが古くならないように、ここには書かない）。審査中に審査側が見ているテキストを差し替えないためである。

**いま ACD-1.4 を適用してよいか**: **自分が適用できる権利の範囲で、よい**（A1・A13）。§16.2 により、識別子か名前と版で参照していれば本文の写しが付いていなくても terms は完全に適用される。次の版が確定しても**あなたの notice は壊れない** —— §16.4 は各名と識別子を固定テキストに結び、新しい版には新しい識別子を要する。

**将来の新しい確定版へ移る場合は、その本文・変更内容・対象素材と、適用する権利・権限を A13 の手順で確認してから通知を変える。** 識別子の書換えだけで、既存の寄与の元権利者が新版の Dedicator になり、追加の権利放棄・特許許諾・約束をするわけではない（§1.4・§2.7・§16.3）。受領者として §4.1・§4.5 の範囲で再許諾や別条件での頒布ができることと、元権利者自身が新版を適用することも分ける。移らない自由はあり、移った場合も既に与えた 1.4 の許諾を通知の変更で取り消すことはできない（§2.2）。

**後から静かにパッチを当てられない**のは意図的な cost である（想定問答 boilerplate 分冊 Q32）。**§16.4 は改変そのものを禁じてもいない** —— 別の名前でなら頒布してよい。

*前の版*: 1.0 の §16.4 は `ACD-1.0` しか名指さず、第三者が改変版を `ACD-1.1` の名で頒布することを 1.0 の文言は止めなかった（errata E14・1.1 で閉じた）。1.1 で `ACD-N`・`ACD-N.N` の族と Steward（§16.5）へ、1.4 で「`ACD-` に数字が続く識別子」と名を含む名へ（大文字小文字を問わず）広げた。

### B5. 誰に連絡すればよいか

**何について連絡したいかで、相手が違う。**

| 連絡したいこと | 相手 |
|---|---|
| **ある作品**（その作品の権利・来歴・含まれる第三者素材） | **その作品の Dedicator（適用した人）**。このリポジトリの作品なら横井雄太、他の人が ACD を適用した作品ならその人である |
| **ライセンス本文そのもの**（誤り・次版・識別子） | **ライセンスの steward** —— `ACD-1.0.submission.md` §A の *Licence steward* 行（横井雄太）。ACD-1.4 の §16.5 は *"the Steward"* を、その名前と識別子でこの本文を最初に公開した者、または譲渡の後は、その時点の役の保持者から最後に役を譲られた者と定義している |

**⚠ 2026-11-01 訂正**: この節は「steward は Dedicator（適用者）本人」「§A に連絡先の欄がある」と
述べていたが、**2 つとも不正確だった**。steward と Dedicator は、このリポジトリでは同じ人だが
**一般には別人**であり（他の人が ACD を適用した作品について、本文の steward に尋ねても答えは無い）、
§A にあるのは steward の**名前**であって連絡先の欄ではない（個人の連絡先は公開リポジトリに置かない）。

**本文は、Dedicator に Work の保守・支援を義務づけない。** §13.3 は保守・更新・修正・サポート・防御と、提供を続ける義務を置かない。
§10.4 は、この Dedication の下で許諾が終了したり復活したりする仕組みを置かない。**本文による許諾を維持するために、更新や復活の手続を誰かへ依頼する仕組みは無い**、という範囲の説明である。第三者の許諾が必要な利用（§2.7・§11.4）や、素材の入手・来歴の確認・保守支援のために、他者の行動が必要になるかは別である。

---

## C. リポジトリのどこを見れば何が分かるか

| 知りたいこと | 見る場所 |
|---|---|
| **条文そのもの**（唯一の権威・このリポジトリが適用する版） | `LICENSES/ACD-1.4.txt`（`license-discuss` へ投稿した版は `LICENSES/ACD-1.0.txt`） |
| 条項ごとの意図 | `LICENSES/ACD-1.4.clause-reference.md`（80 条）/ `LICENSES/ACD-1.0.clause-reference.md`（1.0 の 82 条） |
| 「X で足りるのでは」への答え | `LICENSES/ACD-1.0.comparison.md` / `docs/architecture/acd-license-rationale.md` §2 |
| 法域ごとの問い | `LICENSES/ACD-1.0.jurisdictions.md` |
| レビューで来るであろう指摘 | `LICENSES/ACD-1.0.review-responses.md`（+ `-clauses` / `-meta`） |
| **実際に来た指摘** | `LICENSES/ACD-1.0.discussion-log.md` |
| 使う側の実務 | **本書** |
| 設計根拠と申請ドシエ | `docs/architecture/acd-license-rationale.md` |
| 提出パケット（英文・**送る版は §B.0 の確定手順を経る**。何を・いつ送るかは AI が決め、送る行為と文面の語はオーナー） | `LICENSES/ACD-1.0.submission.md` |
| 提出判断と**残る弱点** | `LICENSES/READY-TO-SUBMIT.md` |
| 凍結の状態と投稿先の単一ソース | `LICENSES/FROZEN.md` |
| 確定・凍結済みの後継版（未提出・未適用） | `LICENSES/ACD-1.1.txt` |
| 確定・凍結済みの後継版 1.2（2026-10-17・未提出・未適用） | `LICENSES/ACD-1.2.txt` / `LICENSES/ACD-1.2-CHANGELIST.md` |
| 確定・凍結済みの後継版 1.3（2026-10-25・未提出・2026-11-23 まで適用） | `LICENSES/ACD-1.3.txt` / `LICENSES/ACD-1.3-CHANGELIST.md` |
| 確定・凍結済みの後継版 1.4（2026-11-23・未提出・このリポジトリに適用中） | `LICENSES/ACD-1.4.txt` / `LICENSES/ACD-1.4-CHANGELIST.md` |
| 次版の草案（作業場・版が動いたら `LICENSES/README.md` の「次版の草案」行が権威） | `LICENSES/ACD-1.5-DRAFT.txt` / `LICENSES/ACD-1.5-CHANGELIST.md` |
| 機械可読な記述子 | `LICENSES/ACD-1.4.machine.json` / `LICENSES/ACD-1.4.spdx.xml`（1.0 の版は `ACD-1.0.machine.json` / `ACD-1.0.spdx.xml`） |

**ここに無い疑問が出たら、それはこの一覧の欠落である。** 追記すること。

---

**Lost?** [`QUESTION-INDEX.md`](QUESTION-INDEX.md) indexes every worked entry in this directory by
the question it answers. [`AS-OF.md`](AS-OF.md) lists which claims about the outside world were
verified when. [`ACD-1.0.against.md`](ACD-1.0.against.md) is the case against approving this.
