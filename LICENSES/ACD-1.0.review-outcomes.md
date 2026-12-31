---
file: LICENSES/ACD-1.0.review-outcomes.md
audience: OSI license-discuss / license-review participants, licence reviewers, 監査人
last-updated: 2026-12-27
canonical-ref: LICENSES/ACD-1.0.review-precedents.md (提出そのものの読み) / LICENSES/ACD-1.0.board-decisions.md (理事会議事録の分析) / LICENSES/ACD-1.0.against.md
---

# OSI 側が何をしたか、何を述べたか —— 議決・運用・承認後の扱い・留め置き

**`ACD-1.0.review-precedents.md` から 2026-09-27 に切り出した。引き金は Check 365 の 1,000 行上限だが、
割る線は行数ではなく主題で選んだ。**

**残した側（`review-precedents.md`）は「提出そのものの読み」** ——
その instrument が何を試み、リストが条文に何と言ったか。
**こちら（本 file）は「OSI 側が何をしたか・何を述べたか」** ——
理事会の議決とその理由、委員長の手続き運用、承認後にどう扱われるか、そして決まらない場合。

**`board-decisions.md` との違い**: あちらは**議事録という一次資料**からの分析、
ここは**メーリングリスト上に現れた OSI 側の言動**である。**同じ決定を両方から見ることがある。**

**節番号は変えていない**ので、既存の `§1.88` / `§1.108` / `§1.116` / `§1.118` という参照は
番号としてそのまま解決する。**file 名を添えている参照は向け直した。**

**この分け方の限界**: 提出の読みと OSI 側の言動は排他ではない ——
たとえば §1.108 は「Mulan の提出の読み」でもある。**境界は読み手の用途で引いてあり、
論理的に排他な分類ではない。**

## 1.88 当時は承認済みライセンスを削除する手続きが無かった —— その運用と限界（2026-09-15 に取得）

**逐語は `rounds/2026-09-14-license-review-openmdw-thread-observed.txt`**（OpenMDW スレッドの
観測。**我々宛ではなく ACD-1.0 についてでもない** ——register に効く 2 文があるので記録する）。

**(A) Richard Fontana 氏・2026-09-11**（配送された本体を保存。引用の中だけではない）:

> The OSI does not currently have a process for de-listing licenses, and I wouldn't put
> OFL-1.1 at the top of the list if it did because there are actually worse licenses on
> the OSI-approved list, but it would be on the list.

**(B) Carlo Piana 氏・2026-09-14**（de-listing の是非を持ち出した参加者への返信）:

> It's a hell of an important issue and whichever decision would bring unintended
> consequences. We have discussed internally many times and for the time being we
> defaulted to not take any action, even though revising ALL the approved licenses
> (which we have done recently), some approved licenses, fortunately some seldom if at
> all used, leave licensing experts scratching their heads as to how the heck...

#### 何が確立し、何が確立しないか

**確立する 3 点:**

1. **発言時点では de-listing の手続きが無い。** 内部の議論についても、Piana 氏は
   **「当面は何もしない」**と報告している。将来の制度変更や取消しが永久に不可能だとは述べていない。
2. **承認済みリストには、専門家が首をかしげる起草のライセンスが実在する** ——
   そう述べているのは**承認する側の人間**である。
3. **委員会は最近、承認済みライセンスを全件見直した。**

**確立しないこと**: どのライセンスのことか / それが**新規提出の基準に影響するか**。
**両氏とも ACD-1.0 について何も述べていない。**

#### 🟢 我々に有利な読み

**起草の粗さは、承認の絶対的な障壁ではない**（#6 / B3）。**承認済みリストにその実例が在ると
承認する側が認めている。** これは我々の推論ではなく、**リスト上の発言**である。

#### 🔴 そして同じ 2 文の、より強い不利な読み

**是正の手続きが未整備であることは、入口で慎重になる理由になりうる。**
ただし、承認のコストが永久であることや、この発言によって審査基準が厳しくなったことは
確かめていない。既承認本文への不満と、新規審査への影響は分けて扱う。

**この読みは #84（なぜもう一つ PD 等価を）と B2（採用 1 件）に直接乗る** ——
Landley 氏の問いは「代替可能な類型に 1 件足す費用」を問うており、
**削除の手続きが未整備なら、追加後の是正も費用の論点になる。**
`comparison.md` §1 の追加費用の説明も、その運用上の懸念を含めて検討する。
費用が低いことや取り返しがつかないことを、この 2 通だけで確定しない。

**どちらが勝つかは我々には決められない。両方を register に載せる。**

## 1.108 理事会が実際に不承認にした、我々の時代でいちばん近い審査 —— 理由は OSD ではなく主題だった（2026-09-25）

**Mulan Open Works Licenses（MulanOWL BY / BY-SA / BY-PL / BY-PL-SA）**。
勧告文が記す提出日は 2023-02-20、**理事会の議決は 2023-09-15、結論は不承認**。
一次資料は `rounds/2023-02-license-review-mulanowl-open-works-observed-*.txt`（14 通・11 部）。

**所要日数の起点（2026-11-30 訂正）**: [議決報告に引用された勧告文](https://lists.opensource.org/pipermail/license-review_lists.opensource.org/2023-October/005425.html) は提出日を 2 月 20 日と記す。一方、そこからリンクされた [初回の公開投稿](https://lists.opensource.org/pipermail/license-review_lists.opensource.org/2023-February/005356.html) は 2 月 10 日付で、保存原文 `rounds/2023-02-license-review-mulanowl-open-works-observed-1of11.txt` の Date ヘッダーも同日である。[2 月 17 日の返信](https://lists.opensource.org/pipermail/license-review_lists.opensource.org/2023-February/005358.html) も確認できる。9 月 15 日までの暦日の差は、勧告文の 2 月 20 日を起点にすると 207 日、公開投稿の 2 月 10 日を起点にすると 217 日である。日付が異なる理由はこの資料から確定できないため、どちらかを唯一の正式な審査期間としない。以下の決定期限は勧告文の記載をそのまま引き、公開投稿日起点で計算し直した期限へ置き換えない。

**このスレッドは、件名に主題語を 1 つも含まないので、我々の census には一度も現れなかった**
（`against.md` #240 —— 件名がライセンスの名前でできているから）。

### 勧告文は OSD 違反を 1 つも挙げていない

> *"Resolved that it is the opinion of the OSI that the licenses, **as open culture licenses, are
> not appropriate for OSI approval**."*
>
> Reasons for withholding approval: The subject matter of licenses is "intellectual achievement
> protected by copyright law that is licensed under This License, including but not limited to a
> written work, a musical work, a fine art work, an architecture work, a photographic work, **an
> audiovisual work**, a graphic work, and a model work." Because of the differences in the purposes
> and goals of these different (albeit related) areas, **open culture licenses are outside the
> purview of the Open Source Initiative.**

**ACD-1.0 §1.2 の列挙は "audiovisual material" を含む**（`against.md` #237・bottleneck B15）。

### 境界は委員会自身が引いている

Pamela Chestek 氏（License Committee 委員長）2023-08-10 ——
*"the OSI is not in the practice of approving licenses that are not software-specific. ...
Sometimes an OSI license will **cross over into data or hardware when tied to software**, but not a
license altogether unrelated to software."*

Carlo Piana 氏 2023-07-05 —— *"In general, all the licenses should be rejected for not being
(Open Source) software licenses."* Josh Berkus 氏 2023-03-01 —— *"OSI has not previously approved
content licenses ... it would be an **organizational policy change** and therefore not a routine
license approval."*

### 同じスレッドが、CC0 について我々が持っていなかった第 2 の出典を与える

Chestek 氏 2023-08-10 —— *"Two of the licenses ... are not likely to be approved because they
**expressly state that they do not grant a patent license**. **This is the reason that the CC-0
license is not an OSI-approved license** ... although **it has not been definitively decided due to
Creative Commons' withdrawal of the license from consideration**."*
Piana 氏 —— *"pure copyright licenses excluding all other rights ... **do not meet the OSD**, since
they **expressly carve out patents** from the scope of the license."*
**`comparison.md` §1.4 へ還元済み。**

### 手続きについて 2 つ

**(1) 複数本の同時提出は審査を難しくする**、と委員長が明言している ——
*"It is also difficult to manage the approval process when **more than one license is submitted at
a time**."* **ACD は 1 本なので当たらないが、1.x 系列を同時に出す誘惑への答えになる。**

**(2) 公表された決定期限は守られていない。** 勧告文自身が *"Decision date: due no later than the
first Board meeting after **April 20, 2023**"* と述べ、**実際の議決は 2023-09-15**（勧告文の提出日から 207 日、公開投稿から 217 日。起点の区別は上記）。
委員長は *"I apologize for not processing these licenses sooner, time slipped away from me."* と書いている。
**`AS-OF.md` の所要日数（実測中央値 101 日）は「決まった場合」の値であり、期限は上限ではない。**

### この節が establish しないこと

**「我々が不適格だ」とは述べていない。** §1.2 は source code / object code から始まり、
PREAMBLE の第 1 文は *"Software and the works that surround it"* で、適用先はソフトウェアの
リポジトリである。**これはソフトウェアとの関係を説明する材料だが、§16.3 はその適用先を
ソフトウェアに限定しない。** 前文や自己利用の 1 例だけでは、ライセンス全体が上の
*"tied to software"* の範囲に入ると確定しない。**B15 の判断は残る。**


## 1.116 理事会は準拠法条項を「必要でも望ましくもない」と述べて承認した —— そして弁護士が起草しても 11 か月・3 版かかった（2026-09-27）

一次資料は `rounds/2022-04-license-review-open-logistics-license-observed-*.txt`（106 通・15 部）。
**Open Logistics License**（Apache-2.0 を欧州法へ適合させたもの）は 2022-04 に提出され、
**2023-03-19 の理事会で承認**された（special purpose category）。

### 理事会が、承認の文言のなかで準拠法について立場を述べている

Pamela Chestek 氏 2023-03-18 ——

> *"The Board of the Open Source Initiative approved the Open Logistics License version 1.3 as an
> Open Source Initiative Certified license in the special purpose category of licenses at its
> March 19, 2023 meeting. **The Board did so with the comment that it does not believe that choice
> of law provisions are necessary or advisable in open source licenses.**"*

**ACD-1.0 §15.7 は準拠法も法廷地も置いていない。**
**ドシエはこれまで、その不在を「費用」としてだけ記録してきた** ——
`submission-reference.md` §4 は *"a plaintiff chooses the venue, and neither party can predict
which law governs"* と書き、2026-09-20 の外部レビューはこれを
*"the instrument's greatest systemic defect"* と呼んだ（`against.md` #170）。
**費用は消えないが、理事会自身の選好はこちら側に在る** ——
**置かないことが、置くことより不利だという証拠は無く、理事会は逆を述べている。**

**⚠ 過大に読まない。** 理事会が述べたのは *"necessary or advisable"* であって、
**「不在が有利に働く」とは言っていない。** §15.7 が抱える固有の問題（#23 が指摘した
「depeçage を宣言で作ろうとしている」読み）は、この発言では何も解決しない。

### 法律事務所が起草に同伴しても、承認まで 11 か月・3 版かかった

提出文自身が述べている —— *"The entire process of discussing and drafting the license was
accompanied by **BHO Legal, a German law firm specialized in IT law** ... The license was
subsequently **reviewed and approved by several in-house lawyers**."*

**それでも v1.1 → v1.2 → v1.3 と 2 度書き直され、106 通を要した。**
**B1（法的レビューが無い）にとっての意味は 2 つで、向きが逆である。**
**不利**: 弁護士が付いた本文でも 3 版を要した。**付いていない我々が初回で通ると見る根拠は、ここに無い。**
**限界**: この 1 件に、法的レビューが無かった場合の比較対象は無い。**レビューが期間を
短くしなかったとは、この所要期間だけからは言えない。**
法的レビューの有無と、提出本文に対するリストの精査を別々に記録する。

### vanity の判定基準が、2 段で述べられている

Bradley M. Kuhn 氏 2022-12-23 ——

> *"If a license submitter cannot make a clear and compelling case as to why their license serves a
> ***widespread* need for many different FOSS communities**, *and* explain how that need is
> **wholly unserved by all existing FOSS licenses** — then the license almost surely just a
> vanity license. ... They come to OSI for its endorsement and **to build their own licensing
> credibility upon a foundation of OSI's credibility**. OSI-approval should always include the
> question ... **whether the license is in service to a broader FOSS community beyond the
> organization submitting it**."* [sic: 原文は "the license almost surely" で is を欠く]

**これは B6（vanity）と B10（gap）を 1 つの連言にしたものである。**
**我々の答えは提出パケット §4b（本文に固有名詞ゼロ・採用に本文編集が不要）と gap census だが、
Kuhn 氏の基準は「提出者専用でないこと」より強い** ——**"widespread need" を求めている。**
**採用実績 1 件（B2）では、その語に届かない。**

### 開発者からの feedback が集まらない、という観察

Josh Berkus 氏 2022-12-23 —— *"developer feedback on this license is limited; **its entire reason
for existance depends on legal interpretation**, and I have nothing to contribute to that.
My one request is: ... somewhere this license needs **a FAQ that explains in developer
(non-lawyer) terms when I would want to use it**, in preference to the standard APL, and why."* [sic: "existance"]

**ACD-1.0 も存在理由の大半が法的解釈である。** FAQ は既にある（`FAQ.md`）が、
**「いつ、なぜ、既存のどれの代わりに使うのか」を開発者の言葉で答える面としては読まれていない。**

### 改訂の手続きが、委員長の運用として記録されている

Pamela Chestek 氏 2023-01-21 —— *"**We will consider version 1.2 withdrawn and this a
resubmission.** The Decision Date for it will be 30 days after submission"*、
根拠として承認ページを引用 —— *"'Decision Date' ... (a) **60 days after a license is initially
submitted** ... and (b) **30 days after submission of a revised version**"*。

**`REVISION-PROTOCOL.md` §2 が記録している「審査中は変更せず、取り下げて新版を出す」は、
委員長が実際にそう運用した記録として裏づけられる** ——**改訂は取り下げと再提出として扱われ、
時計は 30 日で引き直される。**

## 1.118 「留め置き」の最長記録は 3 年半 —— そして公有化に著作権ライセンスを当てる危険と、§3+§4 を並置する理由が、同じ束に在る（2026-09-27）

一次資料は `rounds/2013-06-license-review-nosa-2-0-limbo-observed-*.txt`（225 通・23 部）。
**NASA Open Source Agreement 2.0** は 2013-06 に提出され、**2017 年 1 月の時点でまだ決まっていない。**

### 限定状態は、実在し、長い

当時の委員長 Richard Fontana 氏 2017-01-05 ——

> *"As some know, NOSA 2.0 [1] has been **languishing in a limbo review state for an extremely long
> time**. In my opinion, NOSA 2.0 is, in its current form, **an overly complex and badly drafted
> license**. ... I also believed for a long time that **it was contrary to de facto OSI policy to
> reject a license outright**, as opposed to gently directing the license submitter to go back to the drawing board."*

**#139 が理事会の議事録から見つけた「第 3 の帰結」（承認でも否決でもない）は、
ここでは 3 年半の実時間として現れている。**
**`AS-OF.md` の「提出から決定まで中央値 101 日」は、決まった場合の値である** ——
**この束は、その分布の外に何があるかを示す。**

**Nigel Tzeng 氏はこれを手続きの問題として扱い、**
*"I would ask that the review process be amended that **licenses automatically go to an up or down
vote within 6 months of submission**"* と求めている。**その改正は行われていない。**

### 何が却下を正当化するか —— 元理事の整理

Luis Villa 氏 2017-01-09 ——

> *"I think rejection is perfectly appropriate for licenses that obviously violate the OSD or other
> ***clear, written, (ideally) objective* OSI policies**. However, **the OSD is frequently ambiguous
> or vague (e.g., patent grant?), other rules are completely unwritten (e.g., quality standards),
> and others were never actually adopted as rules (e.g., non-proliferation report)**."*

**そして実務の姿** —— *"my sense was that, except in egregious cases, **being poorly written and/or
duplicative was sufficient to delay and push for improvements, but not (ultimately) to block**"*。

**これは B3（長さ）・B6（vanity）・#84（重複）にとって、有利と不利が 1 文に同居している。**
**歴史的な読み**: Villa 氏は 2017 年に、著しい例を除き、粗さや重複が主に遅延・改善要求に
つながったという実務感覚を述べた。**現在の新規基準には明瞭性と未充足の gap が明記され、
この回想から「阻止の理由ではない」とは言えない。**
**不利**: **遅延の実例が NOSA 2.0 の 3 年半である。** ACD（採用ゼロの単独 steward）にとって、
**3 年半の留め置きは否決より悪くなりうる**（時計は進み、B2 は改善せず、凍結は解けない）。
**そして氏は「特許許諾」を OSD が曖昧な例として名指ししている** ——
**#238 が「沈黙は許されるのは運用であって規則ではない」と書いた当のことである。**

**同じ通の続き（2026-12-23 追記・`review-readings-13.md` §1.597 の反映・B1・両側）**: 上の 2 文はこの通の前半で、
氏は続けて、曖昧な理由のそれぞれに直し方が在ると書いた ——
[*"Each of these have at least some fixes available (e.g., could address drafting by requiring professional legal involvement and/or a public drafting process). But ultimately any fixes must involve OSI saying "some OSD-compliant licenses are better than others", so unless the org indicates there is some stomach for that, I won't waste much time discussing the other fixes."*](rounds/2013-06-license-review-nosa-2-0-limbo-observed-9of23.txt#L589-L594)
（この節と `against-2.md` は前の 2 文だけを引き、この文を引いていなかった）。
**不利**: 起草の質を上げる道として、氏が最初に挙げたのは**法律家の関与**である。ACD には法律家がいない（B1）。
**有利**: 氏はこれを規則でなく仮の案として書き（*"e.g."*）、もう 1 つの道に**公開の起草**を並べた。
ACD の起草の記録（試作・反例・errata・版ごとの差）は、すべて公開のリポジトリに在る。
法律家の関与は、ここでも規則ではない（提出の要件から外れたのは 2007 年 12 月・`review-rules.md` §1.141）。
**逆側**: (1) 2017 年の 1 人の整理であり、いまの頁の基準（2023 年〜）は明瞭さと、既存のライセンスが埋めていない
gap を書いている（`review-readings-13.md` §1.591）。(2) 氏の「公開の起草」は、MPL 2.0 や GPLv3 のような、
外の人が加わる起草を指すと読むのが自然である。ACD の記録は公開だが、**外の人の参加は 0 である**。
公開の記録が在ることを、氏の言う公開の起草と同じだとは書けない（§1.597 の逆側 3）。
(3) 氏は直し方を論じる前提に「OSI が OSD に合うライセンスの中に優劣があると言うこと」を置き、
その意思が見えなければ論じない、とした —— 直し方は手順ではなく、氏の仮定の上の案である。

### 公有化に著作権ライセンスを当てることの法的危険

Cem Karan 氏（米陸軍研究所）2017-08-28、同所の弁護士の分析として ——
**17 U.S.C. §506(c)**（*"Any person who, **with fraudulent intent, places on any article a notice of
copyright** or words of the same purport **that such person knows to be false** ..."*）を引き、
**著作権の存在を前提とするライセンスで出すことが、著作権表示と同等とみなされて copyfraud にあたるか**という問いを挙げている。弁護士の注記の答えは *"Don't know."* で、Karan 氏自身の文は *"they may be problematic for works that don't have copyright attached"* までである。

**ACD-1.0 の答えは §2.7 である** —— **Dedicator が保持する権利にしか及ばない。**
**§3 も §4 も「存在する限りにおいて」しか作用しないので、存在しない権利を主張する構造になっていない。**
**この危険を名指しした一次資料を、ドシエは持っていなかった。**

### そして §3 と §4 を並置する理由が、同じスレッドに在る

Thorsten Glaser 氏 2017-08-28 —— *"How is their position if the works are in the Public Domain
**only in the USA**? Their own copyright FAQ says that **even US government work may be
copyright-protected e.g. in Germany**. So, in the end, **we need a copyright licence period**."*

**これは ACD-1.0 §4.4 の設計理由そのものである** ——
*"granted independently of Section 3 and does not depend on Section 3 being ineffective"*。
**公有化が或る法域で効かない可能性があるから許諾を並べる、という判断を、
2017 年に別の人が別の文脈で同じ結論として述べている。**
**⚠ ただし氏が述べたのは「だから著作権ライセンスが要る」までで、
「献呈と許諾を並置せよ」ではない。** **並置の設計は我々のもので、裏づけは半分である。**

## 1.119 OSI は「data files」を主題に明記したライセンスを 2 度承認している —— そして「一般化」と「空欄つき本文」で通った先例が在る（2026-09-27）

一次資料は `rounds/2017-11-license-review-unicode-data-files-observed-*.txt`（16 通・3 部）。

### 承認は 2 度

**(1) 2018-09-03**、Richard Fontana 氏 —— *"The OSI board approved, for **Legacy Approval**, the
**Unicode Data Files and Software License** ... to be associated with the proliferation category
**'Licenses that are redundant with more popular licenses'**."*

**(2) 2023-11-28**、Pamela Chestek 氏 —— *"The **Unicode License v3** was approved as an OSI
Certified License in the **Special Purpose category** of licenses at its Board meeting on November
17, 2023. **The previous version of the license will be marked as superseded.**"*

**主題は名前に書いてある** ——*Data Files and Software*。
**B15（主題適格）にとって、フォント（`review-precedents.md` §1.110）に続く 2 つ目の counterweight。**
**2023 年の Mulan 不承認（*"open culture licenses are outside the purview"*）と並べると、
線は「コードか否か」ではなく、Chestek 氏の言う *"tied to software"* に引かれていることが
2 例で見える。** **⚠ それでも線の位置は分からない** —— Unicode のデータは
**ソフトウェアが消費する技術的データ**で、§1.2 が名指しする *"audiovisual material"* とは距離がある。

### 「一般化」を目的として明記した提出が、承認されている

McCoy Smith 氏 2023-08-23（Unicode Consortium を代理して）—— 改訂の目的として
*"to address certain suboptimal terms in the license, and **to genercize it so that it may be used

**（*genercize* は原文どおりの綴りである** ——**逐語の中で他人の誤字を直さない。**2026-09-27 に公開アーカイブで確認。**同じ形の誤りを本日 2 件見つけた**ので、`against.md` #271 に class として立てた）
by entities other than the Unicode Consortium**"*。

**提出パケット §4b（本文に固有名詞ゼロ・採用に本文編集が不要）は、
「一般化されていること」を承認に向けた美点として述べている。**
**ここにそれを目的として掲げて通った先例が在る。**

### 空欄のある本文が、そのまま承認対象になっている

同じ提出文 —— *"note that that copy is slightly different than the copy submitted for approval,
in that it contains a Unicode copyright notice with relevant years; **for the text submitted for
approval by OSI, the copyright notice and years have been indicated as 'fill in the blanks.'**"*
Fontana 氏も 2017 年に同じ方向を示している —— *"the appropriate thing to do ... would be to
**templatize the date** (as has been done with certain OSI-approved licenses)"*。

**ACD-1.0 §16.1 の notice 雛形には 1 欄の空欄が在り、
提出パケット §4b はそれを「唯一の例外」として明示している**（2026-09-24 訂正）。
**その例外が異例ではないことの先例である。**

### 名前の条項がどこまで及ぶか —— 2 人の読みが割れている

Bruce Perens 氏 2017-11-29 —— *"the name of a copyright holder shall not be used in advertising ...
If we consider that 'Unicode' alone is also the protected name of the copyright holder, this would
appear to **prohibit anyone from stating in advertising that their product is compatible with
Unicode**. Certainly this is not what you want."* ——ただし *"I would not ask to block it upon that
point"*。
Richard Fontana 氏 —— *"**I did not read it as a blanket prohibition** on mentioning 'Unicode' in
an advertisement. I see it as equivalent to the ... 3-clause BSD"* の endorsement 条項。

**ACD-1.0 §11（§11.1〜§11.3）は名称・商標の許諾除外と、真実の言及等の例外を扱い、虚偽の是認も扱う**（§11.3 は及ぶ範囲の限界で、受け手への条件ではない —— *"not a condition upon You"*）。
この往復では Perens 氏は広い読みを示しつつ、それだけで承認を止めるとは述べず、
Fontana 氏は BSD-3 の条に近い読みを示した。**後の承認を「BSD-3 と同等なら通る」という
一般的な十分条件へ変えず、ACD の各除外・例外が同じ範囲かを別に検討する。**

### 手続きの再確認

[*"Decision date: due no later than the first Board meeting after October 23, 2023"*](rounds/2017-11-license-review-unicode-data-files-observed-2of3.txt#L188-L189)
（2023-08-23 提出の 2 暦月後・61 日後）——**§1.116 で見た運用と同じ。**

## 1.120 英語としての不可解さは、実際に書かれた否決理由である —— そして「弁護士を雇え」の最も鋭い形が記録に在る（2026-09-27）

一次資料は `rounds/2022-03-license-review-yateam-not-approved-observed-*.txt`（9 通・5 部）と
`rounds/2019-05-license-review-master-console-withdrawn-observed-*.txt`（15 通・2 部）。

### 否決の Rationale Document、逐語

YATeam Public License v1（2022-03 提出 → **2023-09-15 の理事会で不承認**）——

> *"Resolved that it is the opinion of the OSI that the YATeam Public License Version 1 **does not
> conform to the OSD and assure software freedom** and the license is therefore not approved."*
>
> Rationale Document: *"This license is an attempt to create a license where the licensor can
> choose what options to invoke. However, in Section 4 the license allows adding restrictions that
> do not comply with the OSD ... **Unless a license meets the OSD in every possible iteration, it
> cannot be approved as an open source license.** **The license is also unintelligible in the
> English language version.**"*

**2 つ在る。**
**(1) *"in every possible iteration"*** —— **選択肢を持つライセンスは、すべての組合せで OSD を
満たさなければならない。** **ACD-1.0 には選択肢が無い**（§10.1 は条件を 1 つも持たない）ので
**構造上あたらない** ——**これは「強い」からではなく「取りうる形が 1 つしかない」からである。**
**(2) *"unintelligible in the English language version"*** ——
**英語としての不可解さが、Rationale Document に書かれた否決理由の一つである。**
**B3（長さ）と B13（理解コスト）の、最も鋭い形。**
**⚠ ACD-1.0 の英語は「不可解」ではないが、それを我々が判定することはできない。**
`review-corpus.md` の代理指標（平均文長 27.3・最長 85 語・従属節 2 つ以上の長文 0 件。**⚠ 2026-09-28 に方法を書いた道具で測り直すと 26.0 / 81 / 61.1% で、3 つの結論のうち 3 つが支持されない ——`review-rules.md` の追記と `against.md` #273**）は
**読みやすさの代理であって、審査者の心証ではない。**

### 二言語の扱い —— 2 人が別々の理由で同じ結論に至っている

Russell Nelson 氏 —— 中国語が正文で英語が訳、という構造は *"untenable"*。
*"The proper way is '**I cut the cake, you pick the piece**.' ... YATeam allows the defendant to
choose whichever language version they want."*
Pamela Chestek 氏 —— *"I believe it's also true that **some countries won't respect the choice of
version stated in the license** and will only enforce the local language no matter what the license
says about it. So perhaps the lesson is only that **translations shouldn't be part of the formal
agreement**."*

**ACD-1.0 §15.8 は英語を正文と定め、翻訳を本文の一部にしていない。**
**ドシエの大半は日本語だが、それは instrument の外に在る**（`REVIEWERS.md` が英語の入口）。
**この構図は、上の「教訓」をそのまま満たしている。**

### 「弁護士を雇え」の最も鋭い形

Bruce Perens 氏 2019-05-28、Master-Console の提出者に向けて ——

> *"It's obviously not the product of a lawyer. I have previously worked on the case **Jacobsen v.
> Katzer**, in which an Open Source developer paid **tens of thousands of dollars in losses and
> five years of hardship in court** because he relied on the Artistic License ... rather than a
> license from an attorney. These licenses are very unlikely to do what you expect when a judge
> goes to parse them — which is the only purpose of a license. Thus, **it is an active disservice
> to the programmers of the world** to present them with a license which is unlikely to work as
> they expect in court, and is likely to cause them damages. **So, please get a lawyer to write a
> license for you.**"*<!-- not-verbatim: アーカイブの写しが斜体の印を語の中に残す（J*acobsen v. Katzer, *）。その句のほかは逐語 -->

**B1 の最も強い表現である** ——**害は「承認されないこと」ではなく、
それを採用した第三者が被る損害として述べられている。**
**ACD-1.0 は §16.3 と README で「誰でも使ってよい」と積極的に招いている。**
**その招きに対して、この一文は正面から当たる。**
**我々の既存の対処**（提出パケット §5 で法的レビューの不在を最初に述べ、
`LICENSE` にも来歴と不在を書いた・#67）**は、開示であって反論ではない。**
**⚠ 事実の訂正**: 氏は *"Artistic License Zero"* と書いているが、
Jacobsen v. Katzer で争われたのは **Artistic License** である。

### 委員長が示した経路は、我々がいま辿っている経路そのものである

Pamela Chestek 氏 2019-05-27 —— *"I suggest that you **withdraw the license for now** ...
I would also suggest **starting a thread on license-discuss** about the concepts that you would
like to employ, to get feedback on whether they would be acceptable for an approved license.
**If after discussion it appears that the OSI might approve a license of the type you propose**,
you can get assistance with conveying the concepts more clearly in a legal document and
**resubmitting the revised version**."*

**`REVIEWERS.md` の Status が述べる我々の計画（discuss → 指摘を取り込む → review へ）は、
委員長が別の提出者に示した経路と同じ形である。** **⚠ ただし向きが違う** ——
あちらは*提出したものを取り下げて* discuss へ行けという指示で、**我々は discuss から始めている。**

### そして、我々にとって最も不愉快な一文

Richard Fontana 氏 2019-05-27 —— *"My first thought was that this license was written in a
non-English language and **run through a machine translator without subsequent human review**."*

**ACD-1.0 の本文は AI が生成した英語である**（§E.1 で開示している）。
**もし英語が機械的に見えれば、これがその反応である。**
**開示していることは、そう読まれないことを意味しない。**

### 手続きの実測（3 例目）

*"Decision date: due no later than the first Board meeting after 21 May 2022"* に対し、
**理事会の議決は 2023-09-15**（**約 16 か月遅い**）。
Mulan の勧告文の提出日から 207 日／公開投稿から 217 日（§1.108）、NOSA 2.0 の 3 年半（§1.118）に続く 3 例目 ——
**公表された決定期限は上限として機能していない。**

## 1.121 OSD 適合だけで承認を確定しないという見解 —— 当時の委員長が挙げた商標保全（2026-09-27）

一次資料は `rounds/2008-12-license-review-tgppl-trademark-rule-observed-*.txt`（134 通・8 部）。
Transitive Grace Period Public Licence（2008-12 提出）は**承認されていない。**

### #248 の原理に、理由が付いた

Russ Nelson 氏（当時 OSI の license approval committee の委員長）2009-02-17、提出者が「60 日のレビューで OSD 非適合という
指摘は誰からも出ていない」と述べたのに対し ——

> *"The license review process is **more what you'd call 'guidelines' than actual rules**.
> The review takes as long as it takes."*
>
> *"**There are reasons beyond OSD conformance why we might not want to approve the license.
> Why? Because we have a trademark to preserve.** If you can figure out some way to **comply with
> the OSD in a way that does not achieve the desired open source effect**, which endangers the
> meaning of OSI-Approved trademark, **then we MUST deny your license OSI approval (trademark law
> gives us no choice).**"*
>
> *"**Somebody has to decide what OSD conformance means. It's us.**"*
>
> *"we've given the plank to smart-asses before who thought that **strict OSD compliance (which
> technically doesn't even require that you SHIP SOURCE CODE) was sufficient**."*

**#248 は「OSD 適合は必要条件であって十分条件ではない」を 3 人の発言で記録した。**
ここで Nelson 氏は、その理由を OSI の商標保全として説明している。**商標法が個別案件で
拒否を必ず要求するという法的命題は、この発言だけでは確認できない。**
現在の公表手順も、software freedom を確保しないという合意により不承認になりうるとするが、
それと氏の法的説明を同一視しない。Villa 氏との表現の違いも、どちらが法的に正確かの判定にはしない。

### ACD-1.0 にとって何を意味するか

**我々の提出パケットは「逐条で OSD を満たす」を中心に据えている**
（`submission-osd.md` の 10 条逐条と、§3b の反対側）。
**この一文は、その中心が十分条件ではないことを、理由つきで述べている。**

**我々が答える必要があるのは、許諾が実際の自由を支えるかという問いである。**
§10.1 の無条件性は受領者に追加の負担を課さない根拠にはなるが、許諾する権利や
Dedicator の権限、ソースの入手、法的効力を代わりに確かめるものではない。

**⚠ だが Nelson 氏が挙げた例は条件の抜け道ではない** ——
[*"a license which permitted distribution of all the source code you didn't get"*](rounds/2008-12-license-review-tgppl-trademark-rule-observed-4of8.txt#L142-L143) は
**許諾の形をした空洞**で、**条件ゼロでも作りうる**。
**§4.2 の改変・派生物の許諾はこの問いへの根拠だが、それだけで全ての実効性は示せない**（これも我々の読みである）。
§2.7 の権限の限界や OSD 2 のソースに関する問いを含めて評価し、無条件性から結論を先取りしない。

### そして、ここでも限定状態が語られている

Nelson 氏 —— *"**It's possible that years of experience with this license may be needed before it
can be approved.**"* **TGPPL は承認されていない**（提出から 17 年）。
**§1.118（NOSA 2.0 の 3 年半）、§1.120（YATeam の 16 か月遅れ）に続く 3 例目で、
こちらは「決まらないまま」である。**

### 併せて記録する —— 条件を緩める側の変更に承認は要らない

Lawrence Rosen 氏 2008-12-14 —— *"So long as the Licensor **waives a condition** of the OSL 3.0
license that otherwise burdens the licensee, **no formal OSI approval should be needed**. ...
**Note that you cannot use a waiver to *add a burden* on a licensee. That would require a new
license and OSI approval.**"*

**ACD-1.0 は条件を 1 つも持たないので、この非対称の「緩める側」の極にある。**
**⚠ ただし氏が述べているのは既存ライセンスへの waiver についてで、
新しい instrument が要らないという話ではない** ——**#84 と #253 の proliferation はそのまま残る。**

## 1.122 委員長は反対意見を繰り返し条文と OSD へ差し戻す —— #263 と対で読むべき、審査の実際の形（2026-09-27）

一次資料は `rounds/2019-04-license-review-cal-approval-observed-*.txt`（585 通・61 部）。
**アーカイブ中で最大の提出スレッド**で、**2020-02-14 の理事会で承認された**
（**賛成 8・反対 0・棄権 1・欠席 2**）。

### ドシエは本文を分析し、審査を読んでいなかった

`gap-measurements.md` は **CAL-1.0 の条文**を我々の gap 主張に当て、
*"CAL-1.0 §3.1(a) は非特許 IP 全般に及び database 権にも届く"* と結論している
（#150 が「最も近い承認済みライセンスを提出パケットが論じていない」と記録した当のもの）。
**しかしその審査 585 通は一度も開いていなかった。**
**「言及 ≠ 読了」** ——**census が名前で数えたとき「未言及」と出なかったので、
読んだつもりになっていた。**

### 委員長の扱い方

Pamela Chestek 氏は、反対意見に対して繰り返し同じ問いを返している（2020-02-12）——

> *"I'm still in the dark. **Can you explain what OSD is not met and where you find that in the
> license?** If it's a meta-OSD problem, like forced disclosure of data that is not yours to have,
> **can you explain it in layperson's terms?** If you believe that the license is not appropriate
> for certain types of uses or certain types of software architecture, **can you explain how that
> violates the OSD?**"*

Josh Berkus 氏も同じ線を引いている —— *"**The fact that a license is useless in certain contexts
does not make it an invalid license.** I challenge you to find any of our approved licenses that is
useful to everyone everywhere under every circumstance."* /
*"it sounds like **you don't have specific objections to the actual text of this license**, but do
have discussion you want to take to license-discuss."*

**#263（委員長 Nelson 氏の「OSD 適合は十分条件ではない・商標のため MUST deny」）と、
この差し戻しは矛盾しない。2 つで審査の形になっている** ——
**通常の運用では、反対は条文と OSD に接続しなければ効かない。
接続できない反対を理由に拒否する権限は在るが、それは予備の力として語られている。**

**ACD-1.0 にとっての意味**: **我々の逐条作業（`submission-osd.md`）は、
委員長が反対者に求めているものと同じ土俵に在る。**
**⚠ ただし #263 の天井は消えない** ——**土俵に乗ることと勝つことは別である。**

### CAL で理事会が後発のメールをどう評価したか

承認の告知 —— *"The Board discussed the additional emails sent **after the License Committee made
its recommendation** to the Board and **found that they did not raise issues not previously
considered**."*
**この案件では理事会が追加メールも検討し、新たな論点は無いと判断した。**
これは勧告後の反対で結論が変わる条件や、再開しない一般規則を定めた文ではない。
**§1.116（Open Logistics）の「改訂は取り下げと再提出として扱う」と合わせて読むと、時計の進め方の一例になる**（一般則ではない）。

### 弁護士 + 長期、の 3 例目

CAL は弁護士（Van Lindberg 氏）が起草し、**beta 1 から beta 4 まで 4 版・約 11 か月**を要した。
**§1.116（Open Logistics・法律事務所同伴・3 版・11 か月）、§1.110（IPA Font・弁護士・2 版）に続く。**
**専門家が関与しても長い審査や改訂が起きた 3 例目である**（`against-2.md` #255 が記録した事例の 3 例目）。法的レビューのない同条件の
比較対象は無く、レビューが所要期間を短くする効果の有無は測っていない（§1.116 と同じ限定）。

## 1.126 委員会が「新規で、激しく争われた instrument」を承認した理由書を、全文で読んだ —— CAL（2019-03〜2020-02）（2026-09-27）

**まず、何が既に在るかを確かめてから書いた。** #264 と §1.122 は既に、585 通を `rounds/` へ保存し、
**委員長が反対意見を繰り返し条文と OSD へ差し戻していること**、理事会の票（8-0-1・欠席 2）、
**勧告後の反対が再開を生まなかったこと**、**4 版 11 か月**を記録している。
**本節が足すのは、理由書そのものである** —— 8 つの批判への答えの**形**、勧告した category、
straw poll の実数、周知の手段、そして**曖昧さへの答え**。いずれもドシエに 1 件も無かった
（`Uncategorized` / `not possible to anticipate` / `compliance burden` / `risk is tolerable` /
`not pertinent to the substance` を全文検索して 0 件を実測）。

**`against.md` #264 が記録した欠落を埋めた。** ドシエは CAL の**本文**を分析しながら、
**その審査 585 通を一度も読んでいなかった**。逐語は `rounds/2019-04-license-review-cal-approval-observed-1of61.txt` から 61 分割で置いてある（**行境界で分割してあり、順に連結すれば取得した形に戻る**）。

**なぜこれが最も重い先例か** —— 我々が使える道は **A（テキストが正しいこと）だけ**である
（B = 既に使われていること、は採用 1 件の我々には無い）。**CAL は新規の道具で、
1 年・585 通・4 版にわたって激しく争われ、それでも承認された。** つまり
**「新規 ∧ 係争 ⇒ 承認されない」ではない**ことの、記録に残る反例である。

### 手続きの実測

| | |
| :-- | :-- |
| 期間 | **2019-03-15 → 2020-02-14（約 11 か月）** |
| 通数 | **585**（理由書自身は *"over 350 emails"* と述べる —— 対象を `license-review` に限った数） |
| 版 | **4**（原案 / Beta 2 / Beta 3 / Beta 4） |
| 周知 | 理事会が **affiliate calls と Twitter** で参加を募った |
| 最後の実質議論 | **2020-01-05**、その後 **02-06 に straw poll** |
| straw poll の回答 | **賛成 3 / 「もっと議論が要る」1** |
| 勧告 | *"approved for the **Uncategorized Licenses** category"* |
| 理事会 | **2020-02-14・賛成 8 / 反対 0 / 棄権 1 / 欠席 2** |

**理事会は、この案件の勧告後に届いたメールについても判断を記録した** —— *"The Board discussed the additional emails sent
after the License Committee made its recommendation to the Board and found that they **did not
raise issues not previously considered**."* —— **この 1 件から、後発の異議が結論を
動かせる条件を一般化しない。**

### 理由書は 8 つの批判に 1 つずつ答えており、答えの**形**が再利用できる

**最も重要なのは、曖昧さへの答えである** ——

> */The terms "fully use an independent copy" and "substantially identical use of the work" are
> ambiguous/.* **"It is not possible to anticipate and then dictate the outcome for every
> potential factual situation. Written legal documents commonly use words that allow for the
> construction of a more exact scope when the context is known."**

**⚠ そしてここが本節の核心である。** `board-decisions.md` は **Project Tick GPL** が
*"**ambiguities in drafting make it impossible to determine whether or not it complies with the
OSD**"* として**否決された**ことを記録している。**同じ委員会が、曖昧さを一方では容れ、
他方では否決の理由にしている。** CAL では、個別の事実が分かった時に範囲を具体化する語が
使われるという説明をしている。議論も十分に行ったとしているが（*"occasionally asking for additional information or clarification
to ensure that the point was discussed fully"*）、**議論の量や説明の有無だけが 2 件の結末を
分けたとは示していない**。曖昧さの内容と、その条の適用への影響が異なる。

**現行の新規基準 3 は、曖昧さが適用に重大な影響を与えないことを求める。**
ACD でもこの影響を検討し、議論で説明すれば必ず許容されるという一般則にはしない。
そして**議論で解くには、議論の場に居る必要がある** —— **B14（moderation による拒否・発信状態は `FROZEN.md` の POSTING-STATUS）が奪っているのは
まさにそれである。** 本文をどれだけ磨いても、**この経路だけは本文では代替できない。**

**残る 7 つの答えの形**:

| 批判 | 答えの形 |
| :-- | :-- |
| copyleft が API にまで及ぶ | **承認済みの先例と比べる** —— *"not conceptually any further than some other approved network copyleft licenses"* |
| ソフトウェアでなくデータにも及ぶ | **条文の定義が狭く書けていることを示し**、承認済みの原則（GPLv3 の anti-Tivoization）に接続する |
| 私的利用者にも義務がある | **事実として誤りだと述べる** —— *"This is incorrect"*（条番号つき） |
| 特許で競合実装を妨げられる | **その批判はこの instrument に固有ではない** —— *"no matter what the open source license is"* |
| 遵守しているか判定できない | **条文の適用範囲を示して「過度ではない」** |
| 義務が重すぎる（特に非熟練者に）| *"All open source licenses have a compliance burden, some significant."* |
| dual-licensing に悪用されうる | **利益と危険を明示的に秤にかける** —— *"the risk is **tolerable given the potential benefit** to software freedom this license offers"* |

**そして審査手続きそのものへの異議は、はっきり切り離されている** ——
*"There were also objections raised about the OSI's review process itself, **which are not
pertinent to the substance of the license**."*

### ⚠ この節が establish しないこと（4 つ）

**(1) CAL には採用があった。** steward には client（Holochain）と実プロジェクトがあり、
**B2 はゼロではなかった。**「新規 ∧ 係争 ⇒ 承認されうる」は言えるが、
**「新規 ∧ 係争 ∧ 採用ゼロ ⇒ 承認されうる」は言えない。**

**(2) "Uncategorized" は「推奨」ではない。** 承認の category そのものが、
**広く使われる候補として推されてはいない**ことを表している。

**(3) 11 か月・4 版は、いまの規則の下では更に遅くなりうる** ——
**改訂のたびに時計が戻る**（`review-rules.md`・`board-decisions.md`）。

**(4) straw poll の母数は 4 である。** 賛成 3 という数は、**合意の広さの証拠としては弱い**。
**有利な読み（「反対が少なくても通る」）にも不利な読み（「少人数の空気で決まりうる」）にも
使えるので、どちらの向きにも確定させない。**

### 2023-08-15 より後の承認 13 件の全数 —— 特許の許諾を語で持つ本は 2 件（§1.126 への追記・2026-12-27・issue 21736）

**問い。** McCoy Smith 氏（いまの委員長）は 2023-08-15 に、特許を否認しないが明示の許諾も持たないライセンスを [*"(at least, going forward)"*](rounds/2023-08-license-review-mulan-owl-smith-content-patent-observed.txt#L24-L24) 承認しうるかは、論じて決めるべき点だと書いた。冊が持つ例は、W3C（2017・`ACD-1.0.review-doctrine.md` §1.112）と Unicode License v3 だけだった。

**数え方。** 承認は、`rounds/` の理事会の議事録と承認の通で名と日を取った。特許の語は `ACD-1.0.gap-census.md`（SPDX の本文）で、そこに無い 3 本は OSI の頁だけに在る本文の写しで見た。同じライセンスと扱われた W3C（2024-08）と、固有名だけを差し替える扱い（2025-10）は、新しい承認に数えない。

| 特許について本文が言うこと | 件 | 承認の日と名 |
|---|--:|---|
| 語で許諾する | 2 | [2024-01](rounds/2023-11-to-2024-01-license-review-blue-oak-approval-observed.txt#L454-L455) Blue Oak（新しく起草された本文）/ [2025-07-18](rounds/2026-09-13-osi-board-meeting-minutes-2025-06-to-2026-06.txt#L21-L21) CDDL-1.1（legacy） |
| 許諾は無い。*patent* の語は、他人の権利を侵さない保証をしないという免責だけに在る | 2 | [2025-07-18](rounds/2026-09-13-osi-board-meeting-minutes-2025-06-to-2026-06.txt#L21-L21) BSD-3-Clause-Open-MPI（regular）・WordNet（legacy） |
| *patent* の語が無い | 9 | [2023-10-20](rounds/2026-12-23-osi-board-minutes-2023-10-20-snapshot.txt#L33-L33) ICU / [2023-11-17](rounds/2017-11-license-review-unicode-data-files-observed-3of3.txt#L184-L186) Unicode License v3 / 2024-09-20 MIT-CMU・Los Alamos BSD-3（`board-decisions.md` §8.10）/ [2025-03-21](rounds/2026-12-25-osi-board-minutes-2025-03-21-snapshot.txt#L41-L43) OSC v1 / [2026-02-20](rounds/2026-09-13-osi-board-meeting-minutes-2025-06-to-2026-06.txt#L51-L51) NIST / [2026-04-17](rounds/2026-09-13-osi-board-meeting-minutes-2025-06-to-2026-06.txt#L61-L61) curl / [2026-06-29](rounds/2026-09-13-osi-board-meeting-minutes-2025-06-to-2026-06.txt#L71-L71) CNRI-Python-GPL-Compatible・Python-2.0.1（この 4 件は legacy） |

**読み。** (1) 特許に黙る本文は、あの問いの後も通り続けた。**だから ACD の §8 は、承認に必要な物でも、それだけで新しいライセンスを出す理由でもない**（B10）。(2) Open MPI の審査で Carlo Piana 氏は、足された文を [*"referring only to third parties patents"*](rounds/2025-07-license-review-open-mpi-chestek-in-current-use-observed.txt#L42-L42) と読み、[*"therefore it is not a patent-carve-out provision"*](rounds/2025-07-license-review-open-mpi-chestek-in-current-use-observed.txt#L42-L42) と書いた。他人の特許を保証しない免責と、自分の特許を渡さないという文は、別の物として扱われた。1.4 の §13.1 の *non-infringement* の否認は前の型で、§8 の許諾を引かない。(3) 13 件のうち、新しく起草されて古い本文の変種でも legacy でもないのは Blue Oak だけで、それは許諾を持つ。

**この節が establish しないこと。** 1 件から「新しい本文には許諾が要る」は出ない。黙る 9 件は、どれも古い本文かその小さな変種で、ACD とは型が違う。議事録が許諾の有無を承認の理由に挙げた例は見ていない。Smith 氏は Open MPI の採決を棄権したが、理由は書かれていない。議事録の写しは 2026-07 と 08 の回を欠く。その後に加わった名が無いことは、[2026-12-24 の OSI の一覧](rounds/2026-12-24-osi-licenses-page-roster-126-and-five-page-only-licences-snapshot.txt)でだけ見た（一覧は遅れて載りうる）。Los Alamos の「語が無い」は道具が頁を読んだ結果で、byte の写しではない。
## 1.615 審査結果の状態を混同しないための状態遷移ゲート（2026-12-30）

本書には勧告、委員会の推薦、委員長の通知、理事会の動議、理事会の決定、撤回、延期が同じ語りの中に現れる。これらを同一の「承認結果」として数えると、審査者が同じ資料を再生しても別の結論になる。ここでの分類は OSI の公式用語を新設するものではなく、保存した資料を再生するためのリポジトリ内の記録規則である。

| 記録状態 | 何を示すか | 承認の確定として扱うか |
|---|---|---|
| `COMMITTEE-RECOMMENDATION` | 委員会が理事会へ送った推薦・反対 | いいえ。理事会の決定を待つ |
| `NOTICE` | 委員長・OSI の公開通知（期限、質問、手続の案内を含む） | いいえ。通知の権限と範囲を記録する |
| `BOARD-MOTION` | 理事会で提案・採決された動議 | いいえ。採決結果と議事録を別に確認する |
| `BOARD-DECISION` | 理事会が採決した最終的な決定 | 原則としてはい。ただし対象版と決定本文が一致する場合だけ |
| `WITHDRAWN` / `DEFERRED` | 提出者による撤回、または審査の延期・保留 | いいえ。再提出や再審査を別イベントとして記録する |
| `UNVERIFIED` / `CONFLICTED` | 出典不足、沈黙、議事録と通知の不一致 | いいえ。欠落・不一致を解消するまで確定値にしない |

各レコードには少なくとも、対象ライセンス名と版、状態、イベント日、通知日（異なる場合）、発信者の役割、`rounds/` の不変保存ファイルまたは公式 URL、該当箇所（行・節）、取得時点を持たせる。推薦だけを「承認」、沈黙や一覧への未掲載だけを「却下」と推論しない。議事録・通知・提出者の発表が食い違う場合は `CONFLICTED` として両方を示し、後から片方を消して単一の結論にしない。

このゲートは §1.126 の事例数や B14 の手続評価を変更しない。目的は、同じ一次資料から「推薦」「通知」「決定」を別々に再現できるようにし、ACD の審査資料が状態を飛び越して承認を主張しないことにある。

作成: OpenAI Codex (ChatGPT) · AI-generated（元 PR 22207 の §1.127 を、review-doctrine の既存 §1.127 との重なりのため §1.615 に付け直した・Claude（採掘））

**反映**: なし（記録の規則で、審査者の読みではない）
