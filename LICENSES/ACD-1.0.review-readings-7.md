---
file: LICENSES/ACD-1.0.review-readings-7.md
audience: OSI license-review / license-discuss participants, licence reviewers, 監査人
last-updated: 2026-12-30
reachable-via: ACD-1.0.review-readings.md
canonical-ref: LICENSES/ACD-1.0.review-readings.md / LICENSES/ACD-1.0.review-readings-6.md / LICENSES/READ-THREADS.txt / LICENSES/AS-OF.md
---

# 採掘の記録の続き（節 1.473 から）

`ACD-1.0.review-readings-6.md` が BYTE-BUDGET の上限（200,000 B）の手前（180,647 B・2026-11-24）に来たので、節 1.476 からの節をここへ置く。**2026-12-03 に、readings-6 の末尾の §1.473〜§1.475 もこの冊の冒頭へ無改変で移した**（readings-6 の byte の advisory を、引用を原資料の行へ結ぶ直しが越えたため）。節の形・反映の欄・引用の規律は readings-6 と同じ。節番号は readings-6 の続きで、文書をまたいで重ならない（Check 500 が重複を止める）。readings-6 のそれより前の節は動かしていない。

## 1.473 「AI の学習への使用で発動する条項は、OSD 10 に実質的な問いを生む」（Sado 氏 2026・決める側ではない参加者）—— AI 向けの提出に OSD 10 を当てた記録は、学習を引き金にした**条件**についての 1 通だった。ACD の §6 は学習を名指して許し、条件を置かない（2026-11-24）

`ACD-1.0.submission-osd.md` の OSD 10 の行は、反論を *"§6 is written around a particular technology"* と立て、*"§6's subject matter is technological; its effect is a grant with no technological predicate"* と答えている。この答えを、AI 向けの提出に OSD 10 を当てた記録で確かめた。census の `DECIDERS` で数えた通のうち（その照合は Sado 氏を決める側に入れているが、Sado 氏は OSI の委員でも理事でもない —— 署名は *"Chairman, Open Source Group Japan"*、`review-readings.md` の §1 の記録も同じ。6d の指摘・2026-11-24）、本人の文に "OSD 10"・"technology-neutral" と、前後 300 字に AI・machine learning・model・training・LLM・neural のどれかが在る通は 4 通。AI 向けの提出に当てたのは次の 1 通で、分析の文書には無かった（`rounds/2004-to-2026-license-lists-rule-census-cited-observed-5of6.txt` に原文だけが在る）。

| 発言 | 誰が | 当たり方 |
| :-- | :-- | :-- |
| *"In my view, AIAL-1.0 at least raises a substantial question under OSD #10, because its Transparency clause is triggered not only by redistribution, but also by use as input for further AI training. Its per-file and project-level attribution requirements also seem to raise questions under OSD #3 and #7. In addition, it is not clear how conditions derived from copyright can be imposed in a stable way on code for which copyright may not exist at all."* | Shuji Sado 氏 2026-03-14（`license-review`・AI-MIT / AIAL の審査・Open Source Group Japan の代表で、決める側ではない） | **支え（OSD 10 の行の答え・弱い）。** OSD 10 の問いを生んだのは、AI の学習への使用を**引き金にした条件**（Transparency clause）である。ACD-1.4 の §6.1 は学習を名指して許し（*"Computational Use of the Work is expressly permitted"*）、§10.1 は条件を課さない —— 技術を名指すことと、技術を条件の引き金にすることは別で、Sado 氏が問うたのは後者である。同じ通の後半（著作権が無いかもしれない code に著作権由来の条件を安定して課せるか）は、ACD-1.4 の §9 が機械生成物に権利があると前提せず、§10.1 が条件を課さないことで、問いの前提が生じない |

ほかの 3 通: Berkus 氏 2023-08-17（Open Constitution License）は、本文の「technology-neutral」の節と、別の条の技術の特定が食い違うことを指摘した —— 本文の自己矛盾の指摘で、ACD-1.4 は自分を technology-neutral と述べる文を持たない。Rosen 氏 2007-01・2018-12 の 2 通は AI 向けの提出ではない。

**読み。** OSD 10 の行の答え（主題は技術的だが、効果は技術を述語にしない許諾）は、この検索で見つかった Sado 氏の指摘と比較できる。氏が問うたのは学習を契機に義務が発生する条項で、技術を名指す許諾についての結論は示していない。ただしその記録は決める側の文ではなく、決める側（委員・理事）が AI 向けの提出に OSD 10 を当てた記録は、この語の当て方では Berkus 氏 2023 の本文の自己矛盾の指摘だけで、ACD の答えを支えも崩しもしない —— OSD 10 の行の支えとしては弱い。

**逆側。** Sado 氏は AIAL の条件について書いたのであって、許しの側が技術を名指すことを OSD 10 に照らして良いとは書いていない。OSD 10 の本文は *"No provision of the license may be predicated on any individual technology or style of interface"* で、条件に限らず「provision」と書く —— §6 が「provision」で、学習という技術を名指すと読む審査者は、条件でなくても OSD 10 を持ち出しうる（`submission-osd.md` の行が立てた反論そのもの）。決める側ではない参加者の 1 通の読みで、委員会の基準ではない。

**この節が establish しないこと。** 許しの側の技術の名指しが OSD 10 に当たらないこと。

**反映**: 入口（`submission-osd.md` の OSD 10 の行に Sado 氏 2026-03-14 を「OSD 10 の問いは学習を引き金にした条件から生じた」の記録として・逆側に OSD 10 の "No provision" の語を・cd へ）。本文は変えない。

## 1.474 OSI の事務局長の講演（ATO 2026・2026-11-23 に OSI の blog へ）—— 審査の手順と AI の投稿の方針には触れず、「オープンソース AI の固有の懸念を扱うと称するライセンスの、近ごろの緩やかな増殖」を語った（2026-11-24）

6d の日次取得が見つけた OSI の blog の記事 "ATO 2026: The State of the Open Source Initiative"（`https://opensource.org/blog/ato-2026-the-state-of-the-open-source-initiative`・*"November 23, 2026"*・byline は Nick Vidal 氏）を読んだ。中身は All Things Open（2026-10）の "State of the Source" の講演の書き起こしで、話し手は OSI の事務局長 Duane O'Brien 氏である。**取得の方法**: オーナーが 2026-11-24 に取得を許し、portfolio-d7 の web-fetch の agent が 1 回で全文を読んだ（HTTP 200）。下の引用は agent が逐語として返した文で、HTML を rounds/ に無改変で置いてはいない —— 逐語の照合（`verify_dossier_quotations.py`）の対象外で、使う前に頁で当て直すこと。

**問いと答え**（6d の依頼: 審査の手順と AI の利用の方針に触れているか）:

- **審査の手順**: 一般的な言及だけ。*"We host the process to review licenses to see if they adhere to the Open Source Definition to protect user freedoms."*、*"We very much see our role as the conveners of community and distillers of community consensus."*、*"So the open source licenses aren't what they are because the OSI said they are."*。委員会・承認と却下の決め方・理事会からの委任・期限・手順の変更には**触れていない**。
- **AI の投稿の方針**（moderators 2026-09-09・行動規範の改定・計画 §3.8 の 5・B14）: **触れていない**。
- **件数**: *"the volume of licenses at least until this year had somewhat trickled off, right? There were fewer licenses coming in."*
- **AI 向けのライセンス**: *"the recent slow proliferation of licenses that purport to address unique specific concerns related to open source AI has really re-energized this conversation."* —— OpenMDW・ModelGo ほか個別の名は出さない。
- **用途の制限**: *"The license cannot implement fields of restriction."*
- **入口の勧め**: *"I highly recommend joining the License Discuss list and just reading through the conversations as they come through"*

**当たり方。**

| 文 | ACD への当たり方 |
| :-- | :-- |
| *"the recent slow proliferation of licenses that purport to address unique specific concerns related to open source AI"* | **不利な面（B13・B10）。** OSI の事務局長が、AI の固有の懸念を扱うと称するライセンスを「増殖」の語で括った。ACD は前文で機械学習を名指す instrument で、審査者がこの括りに入れて読む余地がある。この発言は OSI の審査の基準ではなく、講演の 1 文である。同じ文の *"re-energized"* は論点が活きているという中立の語で、有利には数えない（cd の判断・2026-11-24）。**有利な読み**: ACD は条件を課さず（§10.1）、括られうる instrument（RAIL の用途の制限、OCL の頒布の規則、ModelGo の出力についての条件など）が持つ条件を持たない |
| *"The license cannot implement fields of restriction."* | **有利な面（OSD 6）。** 用途の制限を置けないという事務局長の言明。ACD-1.4 の §4.3 は目的に条件を付けず、§10.1 は条件を課さない |
| *"So the open source licenses aren't what they are because the OSI said they are."* | **両面。** OSI の承認は合意の蒸留だという自己規定。これはライセンスの性格が OSI の宣言だけで決まるものではないという説明である。承認の有無で採用件数がどれだけ変わるか、ACD に第三者の採用意向があるか（B2）は測っていない |
| *"I highly recommend joining the License Discuss list and just reading through the conversations"* | **支え（経路）。** 勧めている行為はリストへの参加と議論の閲覧である。過去の議論を読む ACD の調査には関係するが、どの版をどのリストに先に投稿するか、本人の投稿が受け付けられるかはこの発言からは分からない |

**読み。** 審査の手順と AI の投稿の方針について、この記事は新しいことを何も言わない —— 計画 §3.8 と B14 の扱いは変えなくてよい。新しく記録すべきは、事務局長が AI 向けのライセンスを「増殖」と括ったことで、B13 の不利な側に置く材料である。

**逆側。** 講演の書き起こしで、話し手の文としての正確さは書き起こしに依る。byline の Vidal 氏が書き起こしたか載せただけかを頁は述べない（agent の報告）。

**この節が establish しないこと。** OSI が AI 向けのライセンスを審査で不利に扱うこと。

**反映**: B13（事務局長の「増殖」の 1 文を不利な事実の候補として・cd へ）/ 入口（`OSI-EVENTS` の 2026-11 の行と PEER-REVIEW-WATCH に記事の存在と「審査の手順・AI の方針には触れない」を・6d へ）。本文は変えない。

## 1.475 OSAID の FAQ の「explicit assertion」は 2026-11-24 の時点で変わっていない。OSAID の見直しの議論は 2026-11-10 に始まり、学習データと open weights の「どの条件で共有するか」を未決とした —— 入口が引く支えの見張り（2026-11-24）

6d の依頼（入口 `REVIEWERS.md` の 2 行 —— "It has a use case" と "AI and ML" —— が OSAID の FAQ の *"we require an explicit assertion"* を §6・§8.4・§9 の支えに引くので、OSAID の見直しでその文が動けば支えが動く）で、FAQ の現物と見直しの公開の議論を見た。**取得の方法**: web-fetch の agent が 3 頁を 1 つずつ読んだ（オーナーが 2026-11-24 に取得を許した・HTTP 200）。agent は非公認の出典の引用を 125 字までに区切るので、下の引用は断片で、rounds/ に原文は無い —— 逐語の照合の対象外。

- **FAQ**（`https://opensource.org/ai/faq`・"Are model parameters copyrightable?"・19 問の 15 問目）: 入口が引く 2 つの句は**在り、変わっていない** —— *"They may be free by nature, or a license or other legal instrument may be required to ensure their freedom."*、*"we require an explicit assertion accompanying the distribution of Parameters"*。頁に更新日の表示は無い（agent の報告）。
- **見直しの議論**（`https://discuss.opensource.org/t/what-s-next-for-osaid-1-0-the-first-open-source-ai-salons/1458`・2026-11-10・返信 3）: 学習データについて *"Ideally, more models would share full training datasets under terms that allow for their use, study, sharing"*、open weights について *"the norms around what is shared and under what terms are unclear"*、参加者の声として *"Participants noted the need for information on use restrictions, provenance, and specifics on what is shared"*。返信の 1 つで Shuji Sado 氏（決める側ではない・2026-11-11）は *"I do not believe that major changes to the current definition are necessary"*（同じ文の頭に "Personally,"、続けて二値の基準を保つべきだと書く・4 通目 2026-11-11T09:08Z・discuss.opensource.org の topic 1458 の JSON で 2026-11-29 に逐語を確かめた。写しは rounds/ に無い）。〔2026-12-23 補い（採掘）: 4 句の写しは rounds/ に置いた（readings-12 §1.587 の逆側 8 の補い）〕
- 2026-10-01 以降の他の話題（"Opening New Paths for Open Source"・"New website reflects OSI's evolving mission"・ATO 2026 の告知）は題だけを見て、本文は読んでいない。

**当たり方。** 入口の 2 行が引く FAQ の句は、取得の日に在る。見直しの議論は「何をどの条件で共有するか」が不明確だと言い、使用の制限・来歴・共有するものの明細の情報を求める声を記録した —— 重みやデータ自体に ACD-1.4 が適用され（Work は weights・data を含む・1.4 の §1.3）、献呈者の権利が及ぶ範囲では、1.4 の §10.1 と §6.1 が利用条件と計算利用の可否を明示する —— その範囲では「どの条件で」の問いに明示の答えを持つ側に立つ。モデルに ACD が付いているだけでは、別の学習データの提供有無や第三者の権利（1.4 の §2.7）までは決まらない。**逆側**: 見直しの結論は出ていない。FAQ の句が見直しで変われば、入口の 2 行の支えが動く。OSAID は承認の基準ではない（入口の AI and ML の行が既にそう書く）。

**この節が establish しないこと。** 見直しが FAQ の句を保つこと。

**反映**: 入口（OSI-EVENTS / PEER-REVIEW-WATCH の見張りの行に「FAQ の explicit assertion の句は 2026-11-24 に在る・見直しの話題は discuss 1458」を・6d へ）。本文は変えない。

§1.475 でこの文書は終わり、節 1.476 からは `ACD-1.0.review-readings-7.md` に続く（2026-11-24・BYTE-BUDGET の上限 200,000 B の手前で分けた。この文書の既存の節は動かしていない）。

## 1.476 「法がどう性格づけるかに関わらず、契約として採った法的地位の言明が採用者に確実さを与える」（Chestek 氏 2026）と「法の概念は好きなように書き換えられない」（Smith 氏 2024）—— 法域の法が決める問いを本文で先取りする文の、両側（議題 9・T142 の材料・2026-11-24）

議題 9（1.5 の試作 T142 —— §8.4 の末尾に「Work が無くても生じた特徴も Work の内容から生じる」を足すか）の材料として、決める側が「法の答えを本文で決める文」をどう扱ったかを、全 508 か月の決める側の通（census の `DECIDERS`・PR 4016 の後）で当てた。"leave it to the courts / lawyers"・"a licence cannot define what the law …"・"declare the legal status"・"restate the law" などの語に当たる通は 2 通で、ドシエに在る文と合わせて次の 4 つを並べる。

| 発言 | 誰が | 当たり方 |
| :-- | :-- | :-- |
| [*"It doesn't matter whether the law would characterize the code as copyrightable, it is a contractually adopted and legally enforceable statement about the legal status of the content"*](rounds/2026-03-license-review-ai-mit-chestek-contractual-statement-of-status-observed.txt#L43-L45) … [*"It gives adopters security about their use."*](rounds/2026-03-license-review-ai-mit-chestek-contractual-statement-of-status-observed.txt#L47-L47) | Pamela Chestek 氏 2026-03-15（`license-review`・AI-MIT License の審査・`rounds/2026-03-license-review-ai-mit-chestek-contractual-statement-of-status-observed.txt`） | **採る側（T142 の「確実さのために本文で決める」を支える）。** 法の性格づけに関わらず、本文の言明が採用者に確実さを与える、と書いた。**ただし形が違う**: AI-MIT の言明は Originator が自分の権利を主張しないという自己拘束で、T142 は特許の射程を Work の外へ広げる擬制である（cd の反例の「範囲を広げる」と同じ点） |
| *"The problem is that public domain is a concept that exists as part of international copyright law, and in fact predates it. You can't just rewrite in a way you like."* | McCoy Smith 氏 2024-12-18（PBZC の審査・`ACD-1.0.review-precedents.md` に在る） | **採らない側。** Smith 氏が書き換えられないと述べた対象は public domain の概念である。因果関係を本文で擬制する T142 にも同種の懸念はあるが、氏が特許許諾の対象行為や T142 の有効性を判断した発言ではない |
| *"I have no opinion on whether something is legally enforceable; I leave that to the lawyers."* | Josh Berkus 氏 2019-08-22（CAL の審査） | **採らない側（弱い）。** Berkus 氏は自分は執行可能性について意見を述べないと断った。条文で許諾範囲を定めることへの反対や、審査で執行可能性を扱わないという手続を述べた発言ではない |
| *"I'll leave it up to the lawyers to decide whether the sections you intend to be legally non-binding statements actually are non-binding."* | **Eric Schultz 氏** 2020-12-26 11:54 -0600（OIN License の審査・決める側ではない —— census の `DECIDERS` に無く、役は確かめていない）。**2026-11-30 訂正**: 初版はこの文を McCoy Smith 氏の文とした。Smith 氏の同じ日の通（11:16 -0800）は Outlook の形の返信で、Schultz 氏の通を `>` の印なしで下に引いていた（d7 の帰属の照合が「先に別の差出人の通に在る」で拾い、cb が写しで確かめた） | **採らない側（弱い）。** Schultz 氏は、起草者が拘束力を持たせないつもりの文に実際に拘束力がないか、自分では判断せず法律家の評価に委ねた。法律家の意見で法的効力が確定するという主張ではない。委員会の見解でもない |
| *"This license does raise an interesting issue that the past ethical license submissions have not"* … *"it might be worth them opining upon the question, even if it is dicta with regard to a decision on this particular license."* | McCoy Smith 氏 2020-12-26 11:16 -0800（同じ審査・上の Schultz 氏の文を引いた通の本人の文・**理事ではない**: 2020-12-18 の議事録（https://opensource.org/meeting-minutes/2020-12-18）の理事の一覧と欠席の欄に名は無い（委員会の役はこの議事録では分からない。2026-12-03 に採掘が議事録で確かめた）） | **中立。** 拘束しない言明を足したライセンスが OSD に合うかを、法律家に任せるとは言わず、この案件の結論に必要のない傍論になっても、理事会が意見を述べる価値はありうるとした。判断の必須事項にしたり、理事会が実際に回答したりした記録ではない |

**読み。** 決める側の記録は、本文の言明が採用者に確実さを与えることを認める文（Chestek 氏 2026）と、法の概念や効果を本文で決めることに慎重な文（Smith 氏 2024、Berkus 氏 2019 —— 2020 の「法律家に任せる」は決める側でない Schultz 氏の文で、Smith 氏 2020 は同じ問いを理事会への開いた問いとして置いた）の両方を持つ。前者は与える側が自分を縛る言明、後者は法の概念そのものの書き換えや効果の判定についてで、T142 は後者に近い —— 5e の案（採らず、法律家への問い 2 (h2) の答えまで候補で置く）を支える。ACD-1.4 §15.3 は準拠法と法廷地を指定しない。どの法を指定するかと、許諾の対象行為を本文でどう定義するかは別の判断で、§15.3 だけでは T142 の採否は決まらない。

**逆側。** Chestek 氏 2026 の文は、法の答えが不確かなところでこそ本文の言明が価値を持つと言う —— T142 が閉じようとする不確かさ（Work が無くても生じた特徴が「生じた」に入るか）にもそのまま当たる読みがある。Berkus 氏 2019 と Schultz 氏 2020 は個別の論点への短い返答で、一般の基準ではない。

**この節が establish しないこと。** T142 の文が法域の法で効くか効かないか。

**反映**: 1c（議題 9 の材料 —— T142 を採らない側 3 つと採る側 1 つ・5e と 6d へ。2026-11-30 の訂正で、採らない側のうち決める側の文は 2 つ（Smith 氏 2024・Berkus 氏 2019）、1 つは決める側でない Schultz 氏 —— 議題 9 の決定の記録の材料の行も同じ訂正が要る・統合へ）。本文は変えない。

## 1.477 「OSD 3 は、元と同じ条件で配ることを許せと言う」（Nelson 氏 2004）、「OSD は全ての改変を許せとは言わない」（Perens 氏 2022）—— 決める側は OSD 3 の後半を「許す」で読んできた。ACD-1.4 の §4.5 と §16.3 の答え（cd の PR 4050）の支え（2026-11-24）

cd が `submission-osd.md` の早見表の OSD 3 の行に「The second limb … is met by §4.5 and §16.3」を足したので（PR 4050）、その読みが言い過ぎでないかを、決める側の OSD 3 の読みで当てた。全 508 か月の決める側の通（census の `DECIDERS`・PR 4016 の後）のうち、本人の文に "OSD 3" か OSD 3 の本文 *"under the same terms as the license of the original"* が在り、前後に "same terms" と allow・require・permissive などの語が在る通は 3 通。うち 2 通が後半の読みを述べ、どちらもドシエに無かった。

| 発言 | 誰が | 当たり方 |
| :-- | :-- | :-- |
| *"#3 says explicitly that a license has to allow redistribution under the same terms as the license of the original software."* | Russell Nelson 氏 2004-09-21（`license-discuss`・"compatibility and the OSD"） | **支え。** 後半は「同じ条件で配ることを許す」の要件。ACD-1.4 の §4.5 *"You may distribute the Work, and any adaptation or collection containing it, under any terms You choose"* は ACD 自身の条件を含むので、それを許す |
| *"The license is permitted to restrict modifications to only those that allow the work to be distributed under the original license. So, *no,* the OSD does not require that a license permit *all* modifications."* | Bruce Perens 氏 2022-09-19（`license-discuss`・LinShare の帰属の通知） | **支え（向きの確認）。** Perens 氏が許容し得るとしたのは、元のライセンスで頒布できる改変に限定する条件である。他の種類の改変制限まで許すとの説明ではない。ACD は改変にも頒布にも条件を置かない（§4.2・§10.1）ので、この範囲の内に在る |

3 通目の Smith 氏 2018-06-14（YetiForce）は OSD 3 の本文を引いて不適合を指摘した通で、後半の読みは述べていない。

**読み。** 決める側は OSD 3 の後半を「同じ条件で配ることを**許す**」で読んできた。§4.5 はそれを満たし、§16.3（*"to any material in which they hold or may hold rights of their own"*）は、修正者が自分の権利を持つ部分に ACD を当てられることを示す。元の Work について受け手が既に得た許可は §4.6 により狭まらない。§2.7 の第三者素材まで修正者が ACD で再許諾できるとは限らず、派生物全体を同じ条件で配れるかは構成素材の権利にもよる。cd はこの限定を括弧で足す（PR 4050 の後の 1 句・d7 の照合）。

**逆側。** 2 通とも個別の会話の短い文で、委員会の基準の文書ではない。Perens 氏 2022 は帰属の通知の会話で、OSD 3 を「制限を許す」側から述べたもので、許容型の献呈を論じていない。

**この節が establish しないこと。** OSD 3 の後半を「要する」で読む審査者がいないこと。

**反映**: 入口（`submission-osd.md` の OSD 3 の行の支えとして Nelson 氏 2004 と Perens 氏 2022 を出典に足せるか・cd へ）。本文は変えない。

## 1.478 「特許の許諾を明示に留保すれば、追加の特許のライセンスを結ぶ必要が生じる —— OSD 7 に反する」（Chestek 氏 2023）、OSD 7 の起草者の理由「ライセンスは自動で、署名は要らない」（Perens 氏 2000）—— submission-osd の OSD 7 の行と ACD-1.4 の §8 の支え（2026-11-24）

`submission-osd.md` の OSD 7 の行は *"The criterion is about rights applying without an additional licence, not about notice"* と答え、ACD-1.4 の §1.6・§4.1・§2.3 を挙げる。この答えを、決める側が OSD 7 をどう読んできたかで当てた。全 508 か月の決める側の通（census の `DECIDERS`・PR 4016 の後）のうち、本人の文に "OSD 7"・"criterion 7" か OSD 7 の本文の *"without the need for execution of an additional license"* が在る通は 43 通。ドシエに無く、ACD の行に当たる 2 つを置く。

| 発言 | 誰が | 当たり方 |
| :-- | :-- | :-- |
| *"Don't you think that the a disclaimer of a patent grant is a violation of several points of the OSD?"* … *"OSD 7 - Distribution of License: "The rights attached to the program must apply to all to whom the program is redistributed without the need for execution of an additional license by those parties." The withholding of a patent license means that an additional patent license must be executed."* | Pamela Chestek 氏 2023-08-15（`license-review`・Mulan Open Works Licenses の審査・`rounds/2023-08-license-review-mulan-owl-chestek-patent-withholding-osd-6-7-8-observed.txt`） | **有利な面（B10・ACD-1.4 の §8）。** 特許の許諾を明示に留保することは、OSD 7 にも OSD 6（特許のある分野への差別）にも OSD 8（特許の無い分野に限られる）にも反する、と書いた。ACD-1.4 の §8.1・§8.4 は受け手に直接に特許の許諾を与え（*"The Dedicator grants You … licence"*）、その許諾が及ぶ行為と請求項について追加契約を必要としない。§8.1・§8.4 はいずれも献呈者が保有または支配する請求項に限るため、第三者特許の許諾まで不要とする根拠にはならない —— 前文が「献呈は特許を明示に留保するか沈黙する」と書いた欠けを、決める側の口で OSD の問題として述べた記録である |
| *"7. Distribution of License. The rights attached to the program must apply to all to whom the program is redistributed without the need for execution of an additional license by those parties. [Rationale] The license must be automatic, no signature required."* | Bruce Perens 氏 2000-11-02（`license-discuss`・"The OSD section 7 and the PHP/Zend licenses"・OSD の起草者が自分の章の理由を引いた・`rounds/2000-11-license-discuss-osd7-perens-automatic-no-signature-observed.txt`） | **支え（OSD 7 の行の答え）。** OSD 7 の理由は「ライセンスが自動で、署名が要らない」こと。ACD-1.4 の §2.3 *"This Dedication takes effect without any act of acceptance by You"* と ACD-1.4 の §1.6（You は許しを行使する誰でも）は、この理由の形そのものである |

**読み。** 決める側は OSD 7 を「追加のライセンスを結ばずに権利が全員に及ぶ」と読み（Perens 氏 2000 の理由は自動・署名不要）、2023 年には委員の 1 人がその読みで「特許の明示の留保」を OSD 7 の違反とした。ACD の OSD 7 の行の答え（権利の及び方の問いで、通知の問いではない）と、§8 が特許の許諾を持つ設計の両方を支える。

**逆側。** (1) Chestek 氏が論じたのは**明示の留保**（CC0 の 4(a) と同じ型）で、特許に**沈黙**する許容型（MIT・BSD など、承認済み）を違反とはしていない —— 前文の「沈黙する」側への批判の根拠にはならない。(2) Mulan OWL の不承認（2023-09-15）の理由は主題（`register` B15）で、特許の留保ではない。この通は 1 人の委員の読みで、理事会の決定の理由ではない。(3) CC0 は明示の留保を持ったまま承認されず、2012 年の委員会は 4(a) を理由に挙げた（`board-decisions.md`）—— Chestek 氏 2023 の読みはその線上にあり、新しい基準ではない。

**この節が establish しないこと。** 特許の許諾が無い献呈が OSD 7 に反すると OSI が決めたこと。

**反映**: B10（Chestek 氏 2023 の「特許の明示の留保は OSD 6・7・8 に反する」を §8 の有利な側に、逆側に「沈黙は対象外・Mulan の理由は主題」を・cd へ）/ 入口（`submission-osd.md` の OSD 7 の行の支えに Perens 氏 2000 の理由を・cd へ）。本文は変えない。

## 1.479 OSD 1・2・4・5・8・9 を決める側はどう読んできたか —— 「特許を明示に否定する本文は OSD 1 と 7 に反する」（Smith 氏 2025）、「本文が source code に触れないのは OSD 2 の問題に見える」（Smith 氏 2020）、OSD 4 の末文は商標と名の話（Perens 氏 2019）（2026-11-24）

前任（portfolio-d7）が OSD 3・7・10 を当てた残りを、同じ方法で当てた。決める側の差出人（census の `is_decider`）の通 7,657 のうち、本人の文（引用行を除く）に OSD の番号か条文の句が在り、ドシエの分析文書（`LICENSES/*.md`・`*.txt`）に 8 語連鎖が 1 つも無い通を全部読んだ。番号を「OSD」「criterion」「definition」と並べた形に絞った後の通の数は、OSD 1 が 29、OSD 2 が 20、OSD 4 が 14、OSD 5 が 41、OSD 9 が 38（道具は scratch の走査で、2026-11-24 の `~/osi-archive-cache`）。OSD 8 は節の番号との混同を人が除き、残ったのは 3 通。ACD に当たるものだけを置く。

| 発言 | 誰が | 当たり方 |
| :-- | :-- | :-- |
| *"The text of this license *does* explicitly deny patent rights though, including implied patent license rights. So I think for that reason alone this one violates OSD 1 & 7."* | McCoy Smith 氏 2025-11-03（`license-discuss`・TERO-GL-1.0・`rounds/2025-11-license-discuss-tero-gl-smith-denies-patent-rights-osd-1-7-observed.txt`。同氏は 2026-02 頃から License Committee の委員長） | **有利な面（B10・ACD-1.4 の §8）。** §1.478 の Chestek 氏 2023 と合わせ、特許の明示の否定を OSD の違反とした人が 2 人になった。ACD-1.4 の §8.3 *"Nothing in this Dedication, as to those acts, reserves, preserves, or leaves unaffected any patent claim they reach."* はこの否定の反対を述べる |
| *"Another is that it doesn't anywhere discuss source code (which would seem to violate OSD 2)."* … *"I'd say this is one that really needs a lawyer's involvement"* | McCoy Smith 氏 2020-10-16（`license-review`・Anti-IP License・*"something like an attempt to do a copyleft public domain dedication"*・`rounds/2020-10-license-review-anti-ip-smith-source-code-osd-2-observed.txt`） | **許諾の範囲を確かめる材料。** ACD-1.4 §4.2 は source と object の形での頒布を明示する。ただし、[OSD 2](https://opensource.org/osd) が求めるのはその頒布を許すこととソースの入手可能性で、ライセンスに特定の句を書くことではない。[OSI 掲載の MIT 本文](https://opensource.org/license/MIT)も source code / source form の句を用いずに許諾を述べる。したがって、縮約でこの句が消えるだけで違反すると、この個別の懸念からは結論できない。本文全体で同じ許しが保たれるかを当てる。法律家の関与を求めた点は B1 の側 |
| *"If some other company were to apply the Apache License 2.0 to their own software but then not actually provide you with source code to that software, that's not open source as I understand it."* | Lawrence Rosen 氏 2008-09-27（`license-discuss`・"Apache License v2.0"） | **支え（OSD 2 の行の答え）。** ライセンスが source の提供を義務づけないことと、ある頒布物が open source かは別の問い、という読み。`submission-osd.md` の OSD 2 の行の答えと同じ向き |
| *"The last sentence of OSD"* 4 *"is specific to trademark and branding."* | Bruce Perens 氏 2019-08-23（`license-review`・CAL Beta 2） | **不利な面（狭い）。** `submission-osd.md` §3b-i は ACD-1.4 の §16.4 について「OSD 4 expressly contemplates name restrictions of this shape」と書いていた（2026-11-24 の訂正の前の文 —— §3b-i はこの節の指摘で直り、いまは *"corrected 2026-11-24"* の注を持つ。2026-11-30 に、我々の旧文を第三者の逐語の引用の形で書いていたのを「」に改めた）。OSD 4 の末文は**許諾の対象のソフトウェア**の名と版の話で、§16.4 は**ライセンス本文**の名の話である —— 形は似ているが、OSD 4 が §16.4 を定めていると読ませると広い |
| *"If you wish to require that modified versions use a separate name from the trademark used on the version you stand behind, per OSD"* 4*", that restriction belongs in your Open Source license."* | Bruce Perens 氏 2017-11-29（`license-review`・Amazon FreeRTOS） | 同じ点（改変した**ソフトウェア**の名）。ACD はこの制限を持たない（ACD-1.4 の §4.2・§10.2） |
| *"I guess I've tended to read the 'no discrimination against persons or groups' plank more narrowly as having been intended to mean 'can't exclude anyone from enjoyment of baseline open source rights based on status as a person or member of a group'."* | Richard Fontana 氏 2015-09-17（`license-review`・OSET。*"But I can't really justify my interpretation on anything other than my sense of what the corresponding DFSG plank was historically aimed at."* と続く） | **支え（§3b-i の広い OSD 5 の逆側）。** Fontana 氏は OSET について自身の歴史的理解に基づく読みを示した。ACD に当てはめる根拠は §16.6 にある。§16.4・§16.5 は文書の扱いを定め、Work に関して誰も拘束しない。OSET の発言が ACD の例外を OSD 5 に照らして判断したわけではない |
| *"Generally, *requirements* to advertise anything aside from the licensing terms are violations of OSD 8 and 10."* | Josh Berkus 氏 2024-10-04（`license-discuss`） | 当たらない。ACD は表示も広告も求めない（ACD-1.4 の §10.2） |
| *"Placing matters of opinion about ideology in a preamble is one thing. Immortalising potentially actionable statements or implications about individuals and legal entities is quite another."* | Simon Phipps 氏 2020-02-24（`license-discuss`・*"(personally)"*・個人を名指す前文の案。OSD 5 に触れうると書いた） | 当たらない。ACD-1.4 の前文は個人や法人を名指さず、機械学習・特許・機械生成物に関する既存の仕組みへの評価を述べる。Phipps 氏が懸念した特定の人や組織に関する記述とは対象が異なる |
| *"Indeed, I think AGPLv3 section 13 has to be read in conjunction with, and is strictly limited by, the "aggregate" clause in *GPLv3 section 5."* … SSPL の 13 条は *"violates OSD 9 and the important "mere aggregation" principle in the *GPL licenses (which OSD/DFSG 9 is clearly based on)"* | Richard Fontana 氏 2024-06（`license-discuss`・"What's wrong with the AGPL?"） | Fontana 氏は AGPL と SSPL の比較で、単に一緒に配る別のソフトウェアまで条件を及ぼすかを問題にした。ACD-1.4 §4.5 は Work を含む集合物を受け手が選ぶ条件で配ることを認める。§4.6 により、配布者が自ら与えるものに付けた条件は、元の献呈者が Work に与えた許可を狭めない |

**読み。** 6 つの番号について、ACD の行の答えを崩す読みは見つからなかった。訂正が要るのは 1 点で、§3b-i の旧文「OSD 4 expressly contemplates name restrictions of this shape」は、OSD 4 の主題（改変したソフトウェアの名）と §16.4 の主題（ライセンス本文の名）を分けて書く方が原文に合う。

**逆側。** Smith 氏 2025 も Chestek 氏 2023 も、特許に**沈黙**する承認済みの許容型を違反とはしていない（§1.478 の逆側と同じ）。

**この節が establish しないこと。** OSI が特許の否定を OSD 1 の違反と決めたこと。個人の意見の通である。

**反映**: B10（Smith 氏 2025-11-03 を §1.478 の Chestek 氏 2023 の隣に・59 へ）/ 入口（`submission-osd.md` の OSD 4 の句の言い直し、OSD 2 の行に Rosen 氏 2008 と Smith 氏 2020・59 へ）/ 縮約では source と object の形での頒布の許しを本文全体で確認する（0d へ）。特定の句の保存を OSD 2 の独立した要件にしない。

## 1.480 長さと短さ —— 「複雑さそのものは理由にならない。曖昧さを生む複雑さは却下の理由になり、曖昧さを生む単純さもそうである」（Smith 氏 2019・いまの委員長）と、「GPLv3 より長く、あなた以外に使う人はいない」（Chestek 氏 2026）（議題 12 と縮約の試作の材料・2026-11-24）

0d（ACD-1.5 をゼロから短く書き直す試作）と 3f（議題 12）の依頼で、決める側が本文の長さ・短さ・読みやすさに触れた通を当てた。長さの語（too long・wordy・verbose・complexity・shorter・brevity・readable ほか）とライセンスの語が同じ文脈に在る決める側の通は 304、うちドシエに 8 語連鎖の無い 169 の文脈を全部読んだ（2026-11-24・scratch の走査）。既に記録した Chestek 氏 2024-10-05（約 4,500 語）・2026-06-23（3,888 語）・NOSA 2.0 の理事会（2017）・CC0 の審査（Evans 氏 2012）は繰り返さない。

| 発言 | 誰が | 向き |
| :-- | :-- | :-- |
| *"Complexity that results in ambiguity is, in my opinion, a valid reason to decline approval of a license (as does simplicity that results in ambiguity). Complexity qua complexity is, again in my opinion, not."* | McCoy Smith 氏 2019-05-11（`license-review`・CAL） | **両側。** Smith 氏が 2019 年の CAL 審査で個人の意見として挙げた判断軸は、複雑さや単純さが曖昧さを生むかどうかである。後年の委員長就任を、この発言当時の委員会方針の裏づけには使えない。ただし同氏は 2026-06 の時点の委員長（`reviewer-positions.md`）で、今の審査でも同じ軸を使うかは確かめていない —— 使うなら、ACD の長さは曖昧さを生むかで量られる |
| *"I believe that one of the goals of any new, innovative open source license is that it can be expressed in simple terms."* | Michael Tiemann 氏 2009-02-19（`license-review`・TGPPL・当時の理事長） | **平易に説明できるか。** Tiemann 氏は、新しいライセンスの仕組みを簡単な言葉で表せることを設計目標の一つに挙げた。本文の語数だけではこの目標を測れない。続けて *"models of simplicity"* を例に挙げる |
| *"Brevity to the point of incoherency isn't an asset."* … *"People expect brief licenses to be easily understood."* | Josh Berkus 氏 2017-09-25（`license-review`・License Zero） | **短さの逆側** |
| *"I would consider it an active disservice to the community to approve a license that had the effect of a present one and was simply shorter and purportedly easier for some party to understand but perhaps only in the mind of the author."* | Bruce Perens 氏 2017-10-23（同上） | **短さの逆側。** 対象は、既存ライセンスと効果が同じで、短さと起草者が考える読みやすさだけを利点とする提案である。ACD に適用するには、既存ライセンスとの効果の差を先に比較する必要がある |
| *"Being short and easy to read is a bonus but not nearly so important as working well in court."* | Bruce Perens 氏 2010-04-06（`license-review`・KLLSD License・`rounds/2010-04-license-review-kllsd-perens-short-is-a-bonus-observed.txt`） | **短さの逆側** |
| *"But all those words and sentences and paragraphs in the GPL are there for a REASON."* … *"Then go and see if the SSCL actually solves that problem unambiguously. Not in your mind, but in the mind of a hostile reader."* | Russ Nelson 氏 2010-09-08（`license-review`・短い copyleft の案 SSCL・`rounds/2010-09-license-review-sscl-nelson-words-for-a-reason-observed.txt`） | **短さの逆側。** 縮約の各行は「何の誤読を閉じていた文を外したか」を敵対的な読者で当てる必要がある —— ACD では由来の errata がその一覧である |
| *"This demonstrates why it's so hard to write a good license and why they can get very lengthy."* | Pamela Chestek 氏 2019-12-06（`license-review`・Mulan PSL） | **短さの逆側** |
| *"complication of language derives from complications in underlying rules, plus the necessary inefficiency of natural language to lay down legal rules, plus unnecessary inefficiency that I label "signal/noise ratio". My point is that you can only improve this latter factor, or trade off simplicity with conditions."* | Carlo Piana 氏 2015-08-06（`license-review`・NCCL） | **縮約の範囲を決める文。** Piana 氏は、規則自体に由来する長さと表現上の無駄を分けた。ACD が Work の利用に条件を課さなくても、献呈者の約束や特許許諾の範囲は書く必要がある。削減できる割合は、削る文ごとに効果を確かめて見積もる |
| *"I'm not sure what "very simple" means in this context but if you're going to make a license copyleft you tend to have to put more language in then a non-copyleft license"* | McCoy Smith 氏 2026-02（`license-review`・FARCL） | **不利な含意。** copyleft の方が一般に多くの文言を必要としがちだという見解である。GPL-3.0 の語数を許容型ライセンスの上限とした発言ではないが、ACD の各条にその長さが必要かという B3 の問いは残る |
| *"I concur with Bruce and also hope you'll take the comments on textual complexity into account."* | Simon Phipps 氏 2018-03-13（`license-review`・NOSA 2.0 の決議の後） | 決議後にも文章の複雑さに関する意見を考慮してほしいと述べた例。引用に語数や短縮幅の指定はない |
| *"The OSI only approves licenses that have a potential audience larger than just one project, and this complexity is a strike against it."* | Pamela Chestek 氏 2026-01-24（`license-discuss`・Project Tick） | **複雑さが他のプロジェクトでの利用を妨げるという指摘。** ここでの *potential audience* は利用しうる層で、既に採用したプロジェクト数ではない。ACD の B2 でも、想定利用者と確認済みの第三者採用を別々に示す必要がある。ただし委員の文は、承認の条件として「1 つのプロジェクトより大きい潜在の利用者」を挙げ、複雑さをその不利に数えた。ACD は採用 1 件で、長さも B3 で High なので、同じ不利に当たる（同じ委員の 2026-06-23 の *"no one other than you will ever use this license"* と同じ向き・`objection-map.md`） |

**読み。** 決める側の記録は「短ければ良い」ではなく、**同じことを二度言わず、説明を外し、規則が要る分だけ書く**である（§1.481 の点検表）。縮約を採るなら、理由は語数ではなく重複と説明の除去に置くのが Smith 氏 2019・Perens 氏 2017・Nelson 氏 2010 の 3 つに当たらない立て方で、結果としての語数は Chestek 氏の 2 つの例（約 4,500 語・3,888 語）を下回れば B3 の行を変えうる。register の B3 の *"縮められるが答えきれない"* は、条を**まとめ直す**試作をしていない時点の測定で、削る測定だけに基づく —— 0d の縮約の試作（条文 2,699 語・2026-11-24）が反例と `--compare` を通れば、この文は書き直しになる。

**逆側。** (1) 縮約は ACD-1.4 から見て別の構造の本文で、`git log -S` で引ける由来の errata のうち、まとめで閉じ方が変わるものを全部当て直す費用がある。(2) 5 人の合議で 1.4 を提出対象にした（議題 3）理由 —— 確定・凍結済みで、逐条の資料が揃っている —— は縮約で白紙に戻る。(3) 「短い」を前に出すと Perens 氏 2017 に当たる。

**この節が establish しないこと。** どの長さなら審査者が読むか。決める側の誰も数で線を引いていない。

**反映**: B3（*"縮められるが答えきれない"* の行に「まとめ直しの試作は未測定だった」を・59 へ）/ 1c 種（縮約の試作の理由の立て方・0d へ）。議題 12 の材料として 3f へ。

## 1.481 決める側が 2024〜2026 に書いた起草の指摘を、種類として全部読んだ —— 同じことを二度言わない、説明を本文に置かない、番号の無い段落を置かない、定義は探せる所に、「届けられたとおり」で特許を限らない（2026-11-24）

理事会が近年に却下の理由として書いた語は *"Poor drafting"* である（`board-decisions.md`）。その中身を書いた通として、Pamela Chestek 氏（委員・2025-03 まで委員長）の 2024-01〜2026-11 の 150 語以上の通 91（重複を除く）と、McCoy Smith 氏（理事・2026-02 頃から委員長）の同じ期間の 60 語以上の通 86 を全文で読み、指摘の型ごとに ACD-1.5 草案へ当てた。個別の引用は census でドシエに断片が在るものも含む —— **通の全体を型として当てた記録はこれが最初である**。

| 型 | 発言 | ACD-1.5 草案（条番号は 1.4 と同じ）への当たり方 |
| :-- | :-- | :-- |
| 同じことを二度言わない | *"anytime you say things twice, unless they are /exactly/ the same, you created the potential for two different interpretations"*（Chestek 氏 2026-01-24・`license-discuss`・Project Tick）。*"virtually everything in the new paragraph is surplusage, circular or just a bad idea"*（同 2025-08-15・MIT-I）。*"What does Section 4(d) do - how it is different from 4(c), other than to state it in the inverse?"*（同 2024-11・MGB） | **当たる。** *"You are not required to determine …"* が §4.4・§8.6・§9.3・§12.2、*"it is not a condition upon You, and Section 10.1 is unaffected by it"* が §11.3・§11.4（§10.5 も同じ趣旨）、§16 は文書の話だという文が §10.5・§11.1・§16.4・§16.6。前に F1・F2（`ACD-1.4-CLARITY-TRIAL.md` §4）で不採用にしたときの根拠（各所の念押しが誤読を閉じる）は、**この文を見ずに**書かれた |
| 前文 | *"when you say the same thing twice, once in the preamble and then in the terms, you have almost surely created a loophole or ambiguity. The preamble is also not a place to explain what you're trying to do - what you're trying to do should be clear from the terms of the agreement."*（Chestek 氏 2026-01-24） | **当たる。** 前文は §3・§4・§5 の効果と §2.4 の独立をもう一度述べ、目的を説明する。`ACD-1.5-EARLY-CLARITY-TRIAL.md` §6 が前文を外す案を退けたときの根拠（Turner 氏 2020・Nelson 氏 2020）は、この通を引いていない |
| 説明の文 | *"Some of your paragraphs have an explanatory sentence, but these are going to create more problems than they solve."*（Chestek 氏 2026-02-16・`license-review`・FARCL）。*"it is expressly not binding. In my view, it therefore has no business being in the document."*（同 2025-10-23・OSN・`rounds/2025-10-license-review-orivex-chestek-as-delivered-by-and-non-binding-section-observed.txt`） | **当たる。** §6.5 の全体、§8.2 の末 2 文、§8.4 の *"This is a grant in its own right and not a clarification of Section 8.1. The proviso in Section 8.1 … is deliberately absent"*、§9.4、§12.3 の末の節 |
| 番号の無い段落 | *"There are numbered and unnumbered subsections. The unnumbered parts appear to be explanatory material, so I question whether they belong in the agreement at all. If they are needed, they should be numbered"*（Chestek 氏 2026-01-24）。*"(P.S., don't have unnumbered paragraphs)"*（同 2026-06・Linkumori） | **当たる。** §5.2 の (a)〜(d) の後の 2 段落（回避の授権・自分の他の素材）に番号が無い |
| 定義は探せる所に | *"if someone needs to go find a definition it should be easy to find"*（Chestek 氏 2026-01-24） | **当たる。** *person* と *including* の意味が §15.5 に在り、§1 の後の全条で使われる。*controlled* は §8.5 で §8 だけなので当たらない |
| 循環の定義 | *"Defining "compatible" circularly as "compatible" isn't helpful"*（Chestek 氏 2026-01-24） | **弱く当たる。** §1.4 の Dedicator は *"holds or may hold Covered Rights"*、§1.5 の Covered Rights は *"the Dedicator holds"* |
| 特許の語（1） | *"This can be read to say that only those who receive the software directly from the patent holder are granted the patent license. Sublicensees, or someone who receives the code from a mirror site, would not have the patent license."*（Chestek 氏 2025-10-23・OSN の *"as delivered by the Licensor"*） | **当たりうる。** §8.1 の *"subject matter contained in the Work as made available by the Dedicator"* は同じ形の句で終わる。意味は「どの時点の中身か」なので、時点の語（試作の語: in the Work when the Dedicator made it available）にすると読みが 1 つになる。記録に無かった |
| 特許の語（2） | *"License-review is not going to approve a license that allows a patent infringement claim against a user of the licensor's unmodified version of the software under any theory."*（Chestek 氏 2025-03-13・MGB） | **当てる必要がある。** §8.1 の許諾は直接・間接・均等のどの理論の侵害かを言わない（*"those acts would infringe"*）。照合すべきなのは、許諾者の未改変版を使う者に対して、どの請求項・行為について請求が残るかである。1.4 の §8.1 は献呈者が保有・支配する請求項と提供時の Work の内容による侵害に対象を限る。「理論を問わない」と追記しても、その範囲の検討は残る |
| 許諾の動詞 | *"newer licenses ought to be more rigorous in the way they articulate their permissions lest a court (or a licensor) argue that certain rights were reserved or not granted"*（Smith 氏 2025-05・ModelGo）。*"a worse version of MIT because it omits some of the license grants, most notably "sell" and "sublicense""*（同 2026-01・curl）。対して *"a better practice for open source licenses is to grant a license to all copyright rights without enumerating them"*（Chestek 氏 2025-01-19・Mulan の注） | **満たす。** §4.1 は Work の Covered Rights の行使を許し、§4.2 は売却・再許諾を含む行為を “without limitation” として例示する。縮約を比べる際には、個々の動詞に加え、列挙されない行為も §4.1 の範囲で許す構造が残るかを確認する |
| 再許諾 | *"nowadays sublicenses are generally disfavored in open source licenses and the better practice is that everyone is a direct licensee"*（Chestek 氏 2025-10-23）。対して上の Smith 氏 2026-01（*sublicense* が無いのは劣る） | 割れる。§4.6 が全員を直接の You とし、§4.1 が *sublicensable* も持つ —— 両方に応えるので変えない |
| 限定句の繰り返し | *"The phrase "to the fullest extent permitted by applicable law" is surplusage too; it goes without saying that's the extent to which it can be enforced."*（Chestek 氏 2025-10-06・献呈型の PUWL） | **当たる。** *"to the fullest extent"* の型が §2.8・§3.1・§5.2・§5.3・§6.3・§6.4・§12.1・§12.4・§14.1・§14.2 に在る。共通する語だけでは統合の可否は決まらない。例えば §5.3 は法が認める拘束・依拠の範囲、§6.3 は献呈者自身が留保を撤回できる範囲、§14.1 は適用法上排除できる責任の範囲を扱う。統合するなら限定が掛かる主体と行為を各条で保存できるか確認する（逆側: §14 は各法域の強行法の上で働く語なので、まとめるとしても残す） |
| 責任の制限 | OSC License の勧告文（2025-03）*"an attempt to disclaim liability that cannot lawfully be disclaimed might create greater liability than necessary for the copyright owner"* | **満たす。** §14.1 は除外できない責任を先に除く。縮約でこの除外を「法の許す限り」だけにすると当たりうる |
| 目立つ免責 | *"The disclaimers are not made "conspicuous""*（Smith 氏 2025-12・MG0-2.0） | **書体を確認した範囲。** §13.1・§13.2・§14.1 は大文字。法的な顕著性の充足は未確認で、適用法と実際の表示の評価が要る（`submission-reference.md` §4c・2026-11-30 訂正） |
| 献呈と許諾を 1 本に | *"I sort of feel like it is not necessarily fatal to have the two concepts together in a single "license,""*（Smith 氏 2024-12-18・PBZC。既に記録） | 支え。対の Chestek 氏 2025-10-06 *"You can't have it both ways"*（既に記録）は、権利を 1 つずつ留保した案への文 |
| 版の固定 | [*"Please do not ask for review until you have finalized your work."*](rounds/2026-06-license-discuss-linkumori-chestek-mission-creep-wordy-observed.txt#L26-L26)（Chestek 氏 2026-06-23・Linkumori） | 段 6b の投稿の前に版を凍結する理由 |

**読み。** ACD は「許諾の完全さ」「定義の語」では決める側の指摘を満たすと読む。免責については、大文字という外観から法的な顕著性の充足までは結論しない。**「同じことを二度言う」「説明を条に置く」「前文が条を言い直す」「番号の無い段落」の 4 つで当たる**。どれも効果を変えずに直せる型で、0d の縮約の試作はこの 4 つを同時に外す。前の判断（F1・F2 の不採用、前文を残す判断）は、この通を見ていない段階のものなので、議題 12 で当て直す材料になる。

**逆側。** (1) 念押しは、実際に付け忘れが欠陥になった歴史（errata E26・SELF-AUDIT §3r）への対処で、外すときは一般の 1 文が同じ誤読を閉じることを反例で確かめる。(2) Chestek 氏の指摘は copyleft・帰属型の長い案への文が多く、条件の無い道具に同じ重さで当たるとは限らない。(3) Nelson 氏 2020（*"It might go into a preamble"*）と Turner 氏 2020 は前文を許す側。

**訂正（2026-11-26）**: 上の表は Chestek 氏 2026-01-24 の通から起草の型の文を 5 つ引いたが、同じ通の冒頭の *"This license is a good example of why it is highly unlikely that a license not written by a lawyer can be approved."* を引かなかった。この節は起草の型を集める節で、法律家の有無の文を外す方針を書いていなかったので、理由の無い落としである。その文と、同じ年の決める側 3 人の同じ向きの文は §1.491 に在る。

**この節が establish しないこと。** どの指摘が理事会の却下の決定的な理由だったか。議事録は *"Poor drafting"* としか書かない。

**反映**: 1c 種（本文の役 0d へ・議題 12 と縮約の試作 —— 4 つの型、§8.1 の 2 点、§15.5 の定義の位置）/ errata・against（59 へ —— §8.1 の *"as made available by"* の読み、前文と念押しを残した判断の出典の更新）/ 3f（議題 12・段 6b の前の凍結）。

## 1.482 大幅に書き直した版を決める側はどう扱ったか —— 書き直しを求めた例（NOSA 2.0・C-FSL・UCL）と受け入れた例（SimPL・MPL 2.0・OSL 3.0）、書き直しの度に審査が戻った例（Project Tick・Linkumori・OSCL）（議題 15 の材料・2026-11-24）

3f の問い（縮約 1.5 を次の提出対象にする議題 15 —— 長く作った本文を大幅に書き直して出すことは、好まれたか、審査を戻したか）に、決める側の通で *rewrite / redraft / from scratch / substantially revised / simplified / shorter* の型の語がライセンスと並ぶもの 54 を読んで答える（2026-11-24・scratch の走査）。

| 例 | 発言 | 向き |
| :-- | :-- | :-- |
| NOSA 2.0（2013〜2018） | *"NOSA 2.0 is, in its current form, an overly complex and badly drafted license. I cannot gain enough confidence that it meets the letter and spirit of the Open Source Definition, without substantial revision, which the license steward seems disinclined to undertake."*（Richard Fontana 氏 2017-01-05・当時の委員長。*"This is just my view"* と断る）。*"I hope you and the group are open to the possibility of re-drafting. … I believe that an increase in clarity of the actual license document is possible."*（Bruce Perens 氏 2018-04-30・委員） | **書き直しを求めた。** 書き直さなかったことが決まらない理由の 1 つになった |
| C-FSL（2018） | *"the OSI decided to withhold approval of the Convertible Free Software License, pending submission of a redrafted version"*（Fontana 氏 2018-12-07） | **書き直した版の再提出を待った。** 委員会の勧告は却下、理事会は留保 |
| UCL（2016） | *"I don't see an inherent issue to a simplified version of this license. (I wouldn't support the license as-is because the language of it is baffling)"*（Josh Berkus 氏 2016-10-25） | Berkus 氏は簡素化すること自体には問題を見ない一方、その時の本文は理解しにくく支持しないと述べた。具体的な改訂案の内容や支持を確約した発言ではない。後に承認された UCL の本文とは区別する |
| SimPL（2007） | *"Intended to be a simplified GPL. DiBona suggests that the GPL is well understood and this license is not useful. Recommend: approval, placement in Redundant category."*（Russ Nelson 氏 2007-06-05・委員長の報告） | **簡単にした本文が承認された**（代わりに Redundant の区分） |
| MPL 2.0（2010） | *"Note that the license has gotten about 40% shorter, so it should be easier to read and understand than prior versions."*（Luis Villa 氏 2010-11-18・起草側。公開の改訂の途中で早い意見を求めた通） | **大幅な短縮が公開の改訂の中で行われ、承認に至った**（2012）。Villa 氏は起草側として書いた |
| OSL / AFL 3.0（2005） | *"Each time I rewrite a license in response to public and private comment, I think the license improves."*（Lawrence Rosen 氏 2005-08-15・起草者で法律家）。提出では版の間の redline を示した | 書き直しと redline を組にした例 |
| Azure License（2009） | *"even if your license really is more clear than other licenses (which I doubt, since all licenses are inherently hard to read) what you're really doing is forcing people to read and comprehend Yet Another License"*（Villa 氏 2009-07-08） | **逆側**: 明晰さだけでは新しい本文の理由にならない |
| OSCL（2026） | *"Making changes addressing only my two original criticisms doesn't begin to solve all the problems, and in fact the changes have made it much worse."*（Pamela Chestek 氏 2026-02-23） | **逆側**: Chestek 氏は、当初の二つの指摘への対応では他の問題が残り、実際に出た変更が本文を悪化させたと評価した |
| Project Tick（2026）・Linkumori（2026） | *"there are so many versions I'm not sure what's what"*（Chestek 氏 2026-01-24）、[*"Please do not ask for review until you have finalized your work."*](rounds/2026-06-license-discuss-linkumori-chestek-mission-creep-wordy-observed.txt#L26-L26)（同 2026-06-23） | **逆側**: 審査・議論の最中の書き直しは、読み手の時間を失わせる |
| SSPL（2018） | *"My suggestion upthread that MongoDB withdraw and redraft in a community process was heavily +1'd"*（Bradley Kuhn 氏 2018-11-09） | 書き直すなら公開の手続きの中で、の側 |

**読み。** 決める側は、**提出の前**に書き直した本文を不利に扱っていない（MPL 2.0・OSL 3.0・SimPL）。**審査や議論の途中**での書き直しは嫌われ（Project Tick・Linkumori）、OSCL では、指摘二つを直した版にも他の問題が残り、その変更自体も批判された。指摘を絞った修正が常に不適切だという先例ではない。ただし ACD の次版でも、指摘された所だけを直すと、残りの問題と直し自体の質で同じ批判を受けうる。ACD は `license-review` に出しておらず、`license-discuss` の 1.0 に返信は無いので、いまの縮約は「提出の前」に当たる。条件は 2 つ: (1) 段 6b の投稿の前に縮約を確定・凍結し、その後は動かさない。(2) 1.0・1.4 との差を redline で示せるようにする（`make_redline.py`。構造が変わるので条の対応表 —— 0d の `map` —— を人が読める形で付ける。*"a redline"* は Rosen 氏 2005・Sado 氏 2026・Smith 氏 2025 が求めたか、自ら示した形）。

**逆側。** (1) 版を増やし続けたこと自体（1.0〜1.4 の 5 版 + 縮約）が *"so many versions"* に近い見え方をする —— 入口で版の系譜を 1 つの文で言い切る必要がある。(2) SimPL の承認は Redundant の区分で、簡単さは区分を守らなかった。(3) 明晰さは新しい本文の理由にならない（Villa 氏 2009）—— 理由は gap（B10）のままである。

**この節が establish しないこと。** 縮約した ACD が承認されやすいこと。

**反映**: 1c 種（本文の役 0d へ・議題 15 の条件 2 つ）/ B3。議題の記録は合議の節（3f）が持つ。

## 1.483 残りの委員（Piana 氏・Berkus 氏・Fontana 氏）の 2024〜2026 の起草の指摘 —— 前文は作用しなければ害にならない（Piana 氏・Berkus 氏 2024）、貢献の条はライセンスに要らない（Berkus 氏 2025）、意図でなく本文で読む（Piana 氏 2025）（2026-11-24）

§1.481（Chestek 氏・Smith 氏）の続き。Carlo Piana 氏 43 通、Josh Berkus 氏 43 通、Richard Fontana 氏 24 通（2024-01〜2026-11 の本人の文のうち、本文の語 —— clause・wording・ambiguous・definition・redundant ほか —— を含み 60〜80 語以上のもの。道具は scratch の走査）を読み、§1.481 に無い型だけを置く。

| 型 | 発言 | 当たり方 |
| :-- | :-- | :-- |
| 前文 | *"I don't see how a non-operative preamble, which by definition is not prescriptive and doesn't impose any burden nor removes anything from the freedom neither by adding anything to the conditions could be considered against OSD"*（Piana 氏 2024-09・ADVPL）。*"it doesn't matter, because the preamble is not legal text and specifically says that it's not"*（Berkus 氏 2024-09-11・同） | **§1.481 の逆側。** ADVPL について両氏が前提としたのは、前文が実際に義務を加えず、自由を減らさないことである。ACD でも非規範と記した箇所が本文の許諾に条件を加えるように読めないかを先に確認する。重複した説明を縮めるかは、その後に残る起草上の問いである |
| 貢献の条 | *"any terms applying to contributors should be in individual projects' contributor documentation and governance, and have no place in an OSS license"*（Berkus 氏 2025-12-08）。*"But it also has zero effect. It's a no-op."*（同） | **不利な面。** ACD-1.4 の §2.6 と縮約の 10.4 は貢献の条を持つ。対する側は既に記録した Chestek 氏 2025-12（*"I am in favor of an express statement in the license"*）と Smith 氏 2025-12。縮約が統治の文を落としたのは両側に近づく |
| 用語の組 | *"What does it mean for a license to be "non-transferable and sublicensable"?"*（Berkus 氏 2025-02・MG-BY-OS） | 当たらない（ACD は *sublicensable, and transferable*） |
| 慣用の前置き | *"the phrase "for the avoidance of doubt" is awkward and not really necessary"*（Berkus 氏 2025-07・MG-BY） | 当たらない（本文に無い） |
| 読み方 | *"we should be confronted with the actual text and not with the intentions of the drafter, even if they might transpare"*（Piana 氏 2025-02・MGB） | 起草の意図の文（§2.5 の *"intending that others rely on it"* は法の要素なので別）を説明として残す理由にならない —— 縮約の側を支える |
| 精確な語 | *"it is imperative that freedom of expression recedes in front of strict conditions or covenants (?) that can be parsed and described in an algorithm"*（Piana 氏 2025-12・CingXaero） | 受領者に条件を課さないことだけでは、この要求を満たしたとは言えない。同氏は covenants も名指す。ACD-1.4 は §5・§8.6・§12.2 の約束を持ち、誰が何について約束するか、例外と許諾の範囲はなお精確に読める必要がある。無条件という設計と、本文の解析可能性は別に当てる |
| 品質を見る権限 | *"use of appropriate and precise wording is a quality issue that can be taken into account"*（Piana 氏 2025-12） | B3・B13 の起草の質の側 |

**読み。** 縮約の 4 つの型（§1.481）を崩す発言は無い。前文を外す判断は「OSD に反するから」ではなく「同じことを二度言うから」と述べるのが 4 人の発言に合う。貢献の条（10.4）は委員の中で割れており、短く持つ今の形を変える根拠は無い。

**逆側。** Fontana 氏の 24 通は OpenMDW の報復終了と software freedom の論が大半で、本文の書き方の指摘は少なかった —— ACD は終了の条を持たない（ACD-1.4 の §10.4）ので当たらないが、読んだ量が指摘の量を意味しない。

**この節が establish しないこと。** 委員の過半がどの書き方を好むか。

**反映**: 1c 種（0d・前文を外す理由の述べ方）/ B13。

## 1.484 縮約した 1.5 草案の新しい語を、決める側は近い条文でどう読んだか —— 「鎖は無い」（Rosen 氏 2016）と再許諾の語への異議（同 2015）、「寄与者だけの定義は元の許諾者の特許を落とす」（Fontana 氏 2016）、「必然的に侵害する請求項まで、それ以上は無い」（Perens 氏 2025）（2026-11-24）

3f の依頼。縮約（固定 37・議題 16）の本文が 1.4 に無い形で持つ語 —— *on any theory*（2.3）、*holds them directly from the Dedicator*（2.4）、*by reason of its being a use of the Work*（2.5(d)）、*Result*（1.8）、*including by its combination with*（2.3(a)）—— に近い語を、決める側の全 7,657 通で当てた（scratch の走査・2026-11-24）。*any theory* の型は 69 通で、読みを述べたのは既に記録した Chestek 氏 2025-03-13 の 1 通、残りは免責の定型の引用か、許諾の射程でない話（OSD 5・6 の議論、報復終了の条文）。*by reason of* の型は 7 通で、どれも免責か定義の引用（当たる読みは 0）。*directly … from the licensor* の型は 32 通、*necessarily infringed / alone or combined* の型は 49 通で、ドシエに 8 語連鎖の無い通を読み、当たるものを置く。

| 発言 | 誰が | 当たり方 |
| :-- | :-- | :-- |
| *"Each licensee receives his or her license directly from the licensor. There is no chain."* | Lawrence Rosen 氏 2016-08-16（`license-discuss`・U.S. Army Research Laboratory の会話。Apache・GPL・MPL について） | **§2.4 の支え（1.5 の番号）。** *"Everyone who receives the Work, anything derived from it, or a Result, from anyone, holds them directly from the Dedicator."* のうち、中間配布者を経由して受け取っても許諾元が変わらない構造に対応する。Rosen 氏が述べたのは各 licensee の許諾元であり、ACD 独自の Result が許諾対象に入るかは扱っていない |
| *"All persons who obtain a copy of the Software receive a license directly from the Licensor."* | Rosen 氏 2002-06-26（同・AFL） | **2.4 の支え。** 直接の許諾を条文で述べる型の起草者の文 |
| *"That's why I objected to the sublicensing provision in a recently-approved license. Most licenses nowadays fortunately are directly from the licensor to the licensee. Sublicensing not involved."* | Rosen 氏 2015-03-11（同） | **2.4 の *sublicensable* の不利な側。** Chestek 氏 2025-10-23 と同じ向き。対する側は Smith 氏 2026-01-03（*sublicense* が無いのは劣る・§1.481）—— 直接の許諾と *sublicensable* の両方を書く今の形は、直接取得の経路を明示する一方、再許諾条項そのものへの異議は残す。引用から、両経路を併記すれば Rosen 氏の異議が解消するとまではいえない |
| *"The alternative is to propogate a right to sublicense, which is more complicated so it's generally not handled that way."* | Bruce Perens 氏 2002-10-26（同） | 直接許諾に代えて再許諾権を下流へ順次渡す場合の複雑さを指摘した。ACD の比較でも、直接に許諾を受ける経路と、中間者の再許諾権に依存する経路を分けて読む |
| *"This seems to mean that Covered Patents will never include patents held by 'Government Agency'. While 'Contributor' includes 'Government Agency', what if all the Government Agency distributes is 'Original Software'? This might be a major problem (not sure yet)."* | Richard Fontana 氏 2016-02-04（`license-review`・NOSA 2.0 の逐条。当時の委員長） | **2.3(a) の形の支え。** 政府機関が Original Software だけを配った場合に、その機関の特許が対象から漏れる可能性を問うた。Fontana 氏自身も結論を留保しており、ACD では元の Work のみを配る場合を点検する比較例となる。寄与の組合せだけで射程を書くと元の Work の許諾者の特許が漏れうる、という型の指摘として、Work 自体に及ぶ 2.3(a) の形を支える（有利）。縮約の途中の版は *alone or combined* を寄与の側の語で書いて公開した Work を狭め、採決の前に *including by its combination* で直した —— 同じ型を内側で踏んで直した記録 |
| *"Some Open Source licensors have arrived at the compromise of allowing the use of their patent claims *necessarily infringed* in use of the licensed copyrighted property, and no more."* | Perens 氏 2025-11-12（`license-discuss`・TERO-GL） | **不利な面（B7）。** Perens 氏が *Some Open Source licensors* の妥協例として挙げた射程は *necessarily infringed … and no more* である。この通からその採用率や OSI の上限は分からない。比較対象である 2.3(b) の *in whole or in part … however much or little* はそれより広い。1.4 の §8.4 から変えていない（**2026-12-04 注**: この文はこの節を書いた時の 1.5 草案について。凍結した ACD-1.5 の 2.3(b) は *in whole or in part* を持たず、*however much or little of the Work was used* と *does not by itself show that a feature was learned or extracted from it* を持つ。後者は 1.4 の §8.4 の「全部または一部」より狭めた所で、門の読みで両席が MEDIUM を付けた。*necessarily infringed … and no more* より広いことは変わらない） |

**読み。** 新しい語のうち *holds them directly* は決める側の長い読みに支えられ、*on any theory* は 1 人の通（Chestek 氏 2025-03-13）に正面から応える語である。*by reason of its being a use of the Work* と *Result* の型は、決める側が読みを述べた記録が無い —— 支えも反対も無いので、法律家への問いか、`license-discuss` で最初に問われうる語として扱う。

**逆側。** (1) Rosen 氏の通は、*sublicensable* を書くこと自体への異議を含む。(2) *Output* に触れることへの Chestek 氏 2025-12-15 の懸念（against #133）は *Result* という定義語にしても変わらない —— 定義が 1 か所になって短くなっただけである。(3) 語の一致で探したので、別の言い回しの読みは取りこぼしうる。

**この節が establish しないこと。** 新しい語が法域の法でどう働くか。

**反映**: 1c 種（0d・*sublicensable* の両側）/ B7（Perens 氏 2025-11-12 を広さの逆側へ・59 へ）。法律家への問いの候補として *by reason of its being a use of the Work* を 59 へ。**2026-11-30 に先送り**: この句は 1.5 草案 2.5(d) の語で、`QUESTIONS-FOR-COUNSEL.md` は提出する 1.4 についての問いを持ち、入口は 1.5 を出さない（議題 2′・5）ので、門の読み（12-04 以降）まで QFC に入れない（7f の反映先の全数の洗いで決め、統合も賛成）。

## 1.485 特許の許諾の射程を、決める側はどの語で量ってきたか —— 「具現した」（Rosen 氏 2002・2016、Berkus 氏 2016）、「必然的に侵害する、それ以上は無い」（Perens 氏 2025）、「全ポートフォリオへ、際限なく」（Smith 氏 2018）（議題 21 の材料・2026-11-24）

3f の議題 21 (A) は、縮約の 2.3(b)（Computational Use と Result に届く特許）を、因果の語 *results, in whole or in part, from* から、開示・具現の語 *where the Work teaches or embodies the infringing feature* に替える案だった。**合議で否決した**（59 の場面: 心電図の corpus と、それを学習して使う検出方法の請求項 —— データは方法を教えも具えもしないが、学習したモデルの特徴は Work の中身から生じる。(A) はそれを許諾から外し、「モデルと出力に届く特許の許諾」の芯を空にする）。6c は材料を送った時にこの場面を見ていなかった。材料そのものは 2.3(b) の広さへの不利な事実として残る。決める側の全 7,657 通で *embody / practise / claims reading on* の型 27 通、因果（*causes … infring*・*results from* ほか）の型 62 通、射程の広狭（*broad / narrow / scope / reluctant*）の型 20 通を読んだ（scratch の走査・2026-11-24）。

| 発言 | 誰が | 向き |
| :-- | :-- | :-- |
| *"The grant extends only to claims that are embodied in the Original Work."* | Lawrence Rosen 氏 2002-07-28（`license-discuss`・OSL 1.0） | **具現の側。** 起草者の説明。AFL と OSL は承認された |
| *"The only criteria is that those patent claims must be "embodied in the Original Work as furnished by the Licensor.""* | Rosen 氏 2016-01-21（`license-review`・BSD+Patent の審査で AFL / OSL 3.0 を説明） | **許諾者が提供した版が基準。** Rosen 氏の説明では、具現の有無を判定する対象は許諾者が提供した状態の Original Work である。その後の改変で初めて具現する特徴にも及ぶという説明には使えない |
| *"is the patent grant language of the license correct and successful in granting a patent license on any concepts embodied in the code released, and only on those? It's more than a bit opaque to non-lawyers."* | Josh Berkus 氏 2016-01-19（同） | **具現の側と、読めるか。** Berkus 氏は、公開コードに具現した概念に許諾が届き、かつそこに限られるのかを質問した。非法律家には読みにくいという指摘はあるが、その範囲を本文が実現したとの認定はない |
| *"The definition of ?essential patent claims? is a unbounded patent license to the distributor?s entire portfolio with no boundaries as to scope."* | McCoy Smith 氏 2018-09-26（`license-review`・C-FSL。疑問符はアーカイブの文字化け） | **広い射程への不利な側。** C-FSL で指摘されたのは、定義が配布者の全ポートフォリオに及び、射程の境界がないことだった。ACD の因果関係による限定を評価する際には、その限定が実際にどの請求項を外すかを別に示す必要がある。既に記録した Smith 氏 2025-05（*"reluctant to grant an open-ended patent license"*）と同じ向き |
| *"The Apache License 2.0 patent license grant is more precisely scoped"* | Richard Fontana 氏 2014-04-13（`license-review`・UPL。*"this is not a criticism of any of those three licenses"* と断る） | 比較したのは許諾範囲の記述の精確さであり、許諾を広げるべきか狭めるべきかは示していない。UPL の承認も、Apache の範囲と一致することを要件とした記録ではない |
| *"Some Open Source licensors have arrived at the compromise of allowing the use of their patent claims *necessarily infringed* in use of the licensed copyrighted property, and no more."* | Bruce Perens 氏 2025-11-12（§1.484 に在る） | 広い側の外 |

因果の語については、承認済みの BSD+Patent が組合せについて *"if, at the time the copyrighted material was added, such addition causes such combination to be covered by the patent claim"* の形を使う（Smith 氏 2016-01 の提出の本文）。結果・出力について「一部でも、そこから生じた」を使った承認済みの条も、因果の基準そのものを問うた決める側の文も見つからなかった。

**読み。** 決める側が射程を量った語は *embodied*（元の Work が具えた請求）が主で、広い許諾への不利な文（*unbounded*・*open-ended*・*and no more*）が在る。ACD の 2.3(b)（1.4 の §8.4 と同じ）は、Work の中身から生じた特徴に届く点で、その主の語より広い。広くした理由は、学習の許しが特許の側で空にならないこと（B10 の gap）で、その費用は B7（採用者の特許の負担）に記録してある —— **この節は B7 の費用を、決める側の語で裏付ける**。

**逆側（広さを支える側）。** (1) Chestek 氏 2025-03-13 *"under any theory"*（§1.481）は、未改変の版の利用者をどの理論でも訴えさせない、という最低線で、具現に限る許諾がその線を満たすかは、モデルの利用者については問われていない。(2) 因果の語は承認済みの BSD+Patent に組合せについて在り、語の型としては見慣れないものではない。(3) Rosen 氏の AFL / OSL の語は元の Work の具現で、モデルの出力を想定していない。

**この節が establish しないこと。** 因果の語が審査で退けられること、具現の語なら受け入れられること。

**反映**: B7・B10（広さの不利な事実と、広くした理由を両側で・59 へ）/ 1c 種（0d・T167 の材料）。

## 1.486 後から足された特徴に特許の許諾は及ぶか —— 「改変に関わらず白紙の許諾を与える既存のライセンスは無い」（Berkus 氏 2019）と「変更した瞬間に許諾が消えるのは受け入れられない」（Chestek 氏・Piana 氏 2025）の間（議題 22・M5 の材料・2026-11-24）

縮約の 2.3(b) の案 Z″ は、1.4 §8.4 の *"Section 8.1 alone governs a feature added to the Work, by whatever means."* に当たる文を持たない。効果の差の読み（7 回目・2 体）は 2 体ともこれを挙げた。決める側の全 7,657 通から、特許の語を含み、改変・派生・組合せの型に当たる 146 通（重なりを除いて 129）の抜き書き（前後約 120〜130 字）のうち、2001 年以降の 122 通を読んだ。1999 年の 7 通（2000 年は 0 通）の抜き書きも後で読んだ: IBM Public License の組合せの但し書き、AT&T と 3dfx の条文、OpenDesk 案の「改変に在る主題」、Simple Public License への Perens 氏の注文などで、引用した条文が主である。向きには数えていない。下の表の通は全文を開いた（Fontana 氏 2018-11 の行は引いている本文の前後）。

| 発言 | 誰が | 向き |
| :-- | :-- | :-- |
| *"a patent grant cannot include carte blanche grants to any patent affecting the software regardless of modifications, and no existing license does."* | Josh Berkus 氏 2019-12-06（`license-review`・CAL。`ACD-1.0.reviewer-positions.md` に在る） | **広くしない側。** 改変内容を問わずソフトウェアに関係する特許を何でも許諾することに異議を述べた。元の許諾が改変版にも及ぶ場合まで排除する発言ではない |
| *"New infringement is the only kind of patent claims that can be excluded in an open source license."* | Pamela Chestek 氏 2025-09-19（MGB。同） | 除いてよいのは新しい侵害だけ。除かなければならないとは言っていない |
| *"This language withholds the patent license the moment a change is made to the software, whether it has anything to do with the patented function or not."* | Chestek 氏 2025-09-19（同じ通） | **狭くしない側。** 改変で許諾そのものが消える形を拒む |
| *"this is would create space for a potential patent ambush. The grant is insufficient to permit derivative works in case of contributions made by patent holders of the contributed invention"* | Carlo Piana 氏 2025-09-22（同） | **狭くしない側。** 発明の特許権者自身が寄与したのに派生物を作るための許諾が足りず、後から権利行使される危険を指摘した。ACD との比較では第三者の無関係な特許と、寄与者が保有する請求項を分ける |
| *"If it's on the strong side, any modification of the subject software *after *the contribution that necessarily makes use of the patent claim is covered. If weak, only the patent claim *exactly *as exercised in the contribution by the patent holder is covered. Some corporations that own patent portfolios are loath to join into licenses with strong patent clauses, but will accept weak ones."* | Bruce Perens 氏 2018-02-21（NOSA 2.0 の審査） | 同氏のいう強い形は、寄与後の改変がその請求項を必然的に使う場合まで及ぶ。弱い形は寄与時の実施態様に限る。一部企業が後者に限って参加するという指摘は、特許保有者の採用判断に関する比較材料である |
| *"but do not include claims that would be infringed only as a consequence of further modification of the contributor version"* | GPL-3.0 §11 の文（Richard Fontana 氏 2018-11-23 が引いた。GPL-3.0 は承認済み） | 承認済みの条が「さらなる改変の結果だけ」を外す |
| *"it is critical for those downstream modifiers to know if they are covered by the patent grant or not, or there's no point in including the patent grant in the first place."* | Berkus 氏 2014-04-15（UPL の審査） | **改変者から見た明確さ。** 下流で改変する人が、自分の行為に特許許諾が及ぶかを判断できることを求めた。すべての改変を許諾範囲に含めるよう求めた文ではない |
| *"would it just be about abanding patent rights for the code as released by the original licensor, or would it mean abandoning patent rights on derivative works?"* | Karl Fogel 氏 2012-02-18（CC0 の審査） | 原版と派生物のどちらまで特許権を放棄する想定かを尋ねた。対象の境界という問いは ACD にも当たるが、ACD §8 は特許許諾であり、Fogel 氏がその許諾範囲を支持した例ではない |
| *"provided that this does not license additional patent claims beyond those covering the unmodified Software and Larger Works"* | UPL の 2014 年 7〜9 月の草案の但し書き（Berkus 氏 2014-08-30 がこれに 開発者の立場で *"I'm still confused about how this actually works. I'm not objecting, I'm asking for clarification."* と書いた） | 草案が追加の請求項かを判定する基準には、未改変の Software に加えて Larger Works が含まれた。未改変の単体だけを基準に改変版を一律に除く文ではない。**但し書きは承認前に外れた**（下） |
| *"In practice it would often forbid creation of any derivative works, since any non-trivial modification is more than likely to infringe on somebody's patent, or at least that somebody could easily claim that it does."* | Henrik Ingo 氏（`license-review` 2014・UPL。決める側ではない） | 但し書きへの異議。改変による特許侵害を主張されるだけでも派生物の作成が実務上妨げられ得るという懸念であり、草案が著作権上の改変許諾を明文で取り消すと判断した発言ではない |
| *"There is a patent license for the FOSS work as distributed and its derivative works."* / *"There is a patent license for all FOSS works."* | Lawrence Rosen 氏 2014-05-04（`license-discuss`。特許の扱いの型の一覧） | 派生まで・全 FOSS までの型がそれぞれ在ると述べる。出力や Result は挙げていない |

**読み。** 記録の中で拒まれたのは 2 つの端である —— 改変で許諾が消える形（Chestek 氏・Piana 氏 2025）と、改変に関わらず白紙の形（Berkus 氏 2019）。1.4 §8.4 の「足された特徴は §8.1 だけ」は、その間に在る。Z″ は白紙ではない（特徴が Work から学ばれ、抜き出され、または Work が教え具えることを要する）。改変版に足された特徴を §8.1 へ戻す文が無い分は、1.4 より Berkus 氏の文に近づく。**ほかの所では 1.4 より離れる**: 1.4 §8.4 の「一部でも中身から生じた」に当たる語が無く、学習によらずに一部だけ中身から生じた特徴は外れた（59 の指摘）。

**UPL の帰結。** 提出者（Jim Wright 氏）は但し書きを、派生著作物の許しが *"might be construed by some to potentially license additional patent claims"* と読まれないための明確化だと述べた。異議（Ingo 氏。ほかに OSD 3 と 7 に反すると書いた返信が 2014 年 9 月にある）の後、2015-02-18 の本文では但し書きが消え、copyright と特許の動詞が分かれた。`ACD-1.0.gap-census.md` が引く UPL-1.0 の本文は特許の射程を *"covering either (i) the unmodified Software as contributed to or provided by such licensor"* と書く。2015-02-20 に Allison Randal 氏が *"Approval decreed"* と書いた。つまり承認された本文は、改変を名指しで外す文ではなく、許諾の対象を未改変の Software に置く書き方を採った。**足された特徴を外す文は、許しを縛ると読まれる費用を持つ** —— 1.4 §8.4 の *"Section 8.1 alone governs a feature added to the Work, by whatever means."* は許しを条件づけず、別の許諾へ割り当てる文なので、この異議がそのまま当たる形ではない。

**逆側。** (1) Berkus 氏の文は CAL の審査での短い返答で、学習の結果を想定していない。(2) Z″ の要件は Work と特徴の間の結び目で、*"any patent affecting the software regardless of modifications"* に当たる形ではない。(3) Work がモデルの重みのとき、足された特徴を外す文は fine-tune を外し、蒸留との間で答えが割れる（3f の伏せた比較・2026-11-24）。(4) GPL-3.0 と同じ語を ACD が使っていないことは、欠けたことを意味しない。(5) Berkus 氏 2014 は改変する人が知れることを求めた。Z″ の「学ばれ、抜き出された」は、改変する人が自分の足した特徴について判じにくい語である —— 広いか狭いかとは別の費用。

**この節が establish しないこと。** Z″ が審査で広すぎるとされること、足された特徴を外す文が要ること。

**反映**: B7（広さの費用を Berkus 氏 2019 の文で両側に・59 へ）/ 1c 種（0d・M5 の採決の材料）。

## 1.487 出力に条件を付けることを、決める側はどう読んできたか —— 「出力について回る義務は、open source ライセンスで受け入れられたことがない」（Chestek 氏 2025-05）（4.1・5.1 の Result の材料・2026-11-25）

縮約の 4.1 と 5.1 は、条件も義務も Work だけでなく Result（モデル・重み・出力）についても課さないと述べる（Result の語は 1.5 で足した）。決める側の全 7,657 通のうち 2018 年以降で、AI・学習・出力の語を持ち、出力と条件・義務・規約が近くに並ぶ通の抜き書き 44 件（重なりを除いた数・前後あわせて約 400 字まで）を読み、下の 5 通は引用の前後数百字を開いた（全文を通しては読んでいない）。

| 発言 | 誰が | 向き |
| :-- | :-- | :-- |
| *"you are imposing a obligation that runs with the output, which has never been acceptable in an open source license."* | Pamela Chestek 氏 2025-05-17（`license-review`・ModelGo の改訂の審査） | **支える側。** 続けて、新しい領域なので出来ないとは言えないが理由を要するとも述べた |
| *"I think that imposing anything on the output of the model is against the OSD as it is a restriction on the use of the licensed subject matter."* | Carlo Piana 氏 2025-05-14（同） | **支える側。** Piana 氏が OSD に反すると考えた理由は、出力への義務が許諾対象であるモデル自体の使い方を制限する点にある。出力に言及するだけの定義や許可にも同じ評価が及ぶとはいえない |
| *"I do not believe that putting conditions on output of a model is workable and, where the output is not a derivative work under copyright law, it violates OSD9, "License Must Not Restrict Other Software.""* | Chestek 氏 2025-12-05（ModelGo の 2 度目の再提出。`ACD-1.0.review-corpus.md` に在る） | **支える側。** 出力への条件を実行しにくいという一般的な懸念と、出力が著作権上の派生物でない場合に OSD 9 に反するという見解を分けて述べた。後者をすべての出力に広げない |
| *"This is the purview of legislation, an area that we have been careful to avoid overlapping with."* | Chestek 氏 2025-03-02（出力が AI 生成であるとの notice の義務） | **支える側。** AI 生成である旨の表示をライセンスで義務づける案に対し、立法が扱う領域との重なりを問題にした。公衆が利益を受けるという理由だけで条件を退けた発言ではない |
| *"So can you elaborate how this restriction on output discriminates against a field of endeavor or a person or group?"* | Chestek 氏 2025-12-03（`license-discuss`・Total Reciprocity。Perens 氏が出力の制限を *"pretty clearly a use restriction"* とした返信） | **逆側。** 当該の出力制限がどの活動分野（OSD 6）、またはどの個人・集団（OSD 5）をどう差別するのか、具体的な説明を求めた。適合・違反のどちらもこの質問だけでは決まらない |
| *"It is an established principle that the conditions must be strictly on the subject matter and not restrict the output."*／*"As Richard pointed out, the analysis of OSI must go beyond what is strictly and verbatim imposed by the OSD."* | Carlo Piana 氏 2025-05-20（ModelGo の改訂版。repo の理事の根拠は議事録の名簿 2025-06〜2026-06 だけで、この月を覆わないので役を書かない） | 第 1 文は有利（Piana 氏は出力を制限しないことを「確立した原則」と述べた。当月の役職は左欄の資料で確認できず、発言の重みを理事の肩書に依拠させない）。第 2 文は審査の仕方の文で、OSD の逐条の照合だけでは足りないという向きにも読める |
| *"I agree that the limitation on Output is inconsistent with open source principles."*／*"How would one know if the original Output is still there several generations later?"* | Chestek 氏 2025-05-14 | 有利（ACD は出力の追跡を求めない・§10.2） |
| *"We look at it holistically too, particularly where it's a license for new subject matter, an AI model."*／*"For the few conditions that exist, there was indeed a value judgment made that the benefit gained was worth the impairment."* | Chestek 氏 2025-05-24 | 第 2 文は有利（ACD は条件を持たない）。第 1 文は B10 の弱い逆側（下の追記） |
| *"It's not clear that model output has any copyrightability, so even if you wrote a provision which contained attribution and was inheritable, it's not clear that it could be legally enforced. Lawyers?"* | Josh Berkus 氏 2025-03-04（委員長・在任の表では 2025-03 から・始まりは推定） | 出力の著作物性が不明なら、後続の受領者にも及ぶ帰属条件を書いても執行できるのか、という問いである。ACD は帰属を求めないので当該条件の問題は生じないが、出力の著作物性はこの発言から確定しない |
| *"At least some countries are saying AI outputs are copyrightable; the UK for example"*／*"So you could impose license obligations on the output of an AI tool, at least in some places."* | McCoy Smith 氏 2025-03-04（のちの委員長） | Smith 氏は一部の国では出力に義務を課し得ると述べた。個別の出力に著作権が成立するか、誰がその権利を持つかまで確認した発言ではない（ACD-1.4 の §9.2・§9.3 は権利が生じるかを表明せず、判断も求めない —— 割れに中立に立つ形） |

**読み。** ACD が Result にも条件を課さないことは、決める側の文の向きと同じ側に在る。1.4 は *Computational Use of the Work* の中に作成と使用を入れていたので、Result を名指さなくても届いていた。1.5 が名指すのは、Result の語を別に立てたことで「Work だけ」と読める対比ができたからで、名指す理由は記録の側でなく本文の側にある。

**逆側。** (1) どの文も、課す側の条件を論じたもので、課さない文が審査で求められたことを示さない。(2) Dedicator 自身の契約で出力の義務を付けることを止める約束（5.1）は、ライセンス文の外へ踏み込む —— 議題の外の契約を縛るとして広すぎると読まれる向きを、この表は扱っていない。(3) Chestek 氏 2025-05 は、同じ文で新しい領域への余地を残した。

**追記（2026-11-27・6c）。** 2025 年の決める側の通を、AI の出力の語で全数で取り直し、ドシエに逐語の無い 5 通を表に足した（方法は §1.494）。Chestek 氏 2025-05-24 の *"holistically too"* は、全体として見る審査を対象を問わず行うという文で、新しい対象に固有なのは *particularly* の重みだけである。同氏の言う新しい対象は AI のモデルのライセンスで、ACD の作品は機械生成物を含みうるもの —— 当たるかは割れる。B10 は gap を作品の外へ伸ばす項目なので、伸びが大きいほど全体としての審査の目は強まる、という弱い逆側として置く（3f・2026-11-27）。

**この節が establish しないこと。** 5.1 の Result の句が審査で受け入れられること。

**反映**: B10（出力・モデルに条件を課さないことの支えを両側で・59 へ）/ 入口（なし）。

## 1.488 委員長の講演（2026-10・掲載 2026-11-24）—— 「却下の 2 つの理由は、定義を満たさないことと、不明瞭な起草」「AI の利用は、いまのところ弁護士の代わりにならない」（McCoy Smith 氏・B1 と B2 の材料・2026-11-25）

OSI のブログ “ATO 2026: Open Source Licensing 101”（2026-11-24・Nick Vidal 氏の掲載・`opensource.org/blog/ato-2026-open-source-licensing-101`）は、All Things Open 2026 の McCoy Smith 氏の講演の書き起こしを持つ。前書きは同氏を “Chair of OSI’s License Committee” と呼び、本人は “I’m also a member of the OSI board” と言う。

**取り方と限界。** web-fetch の agent が 1 回読み、引用を 1 段落 125 字までの抜粋で返した。書き起こしは自動字幕で、この節の引用は**バイトで照合していない**（`rounds/` の受領文にもしていない）。長い文は要約で、逐語は下の短い句だけである。

| 主題 | 抜粋（未照合） | ACD への向き |
| :-- | :-- | :-- |
| 提出と承認の数 | “We do get about 25 to 30 submissions of new licenses every year.”／“Anyway, we had 26 licenses submitted over the past year.”／“Four were approved.”／“I think all four of them were legacy licenses” | 不利。承認の 4 件はいずれも既に使われていた |
| 却下の理由 | “Most of them get rejected primarily because of two faults.”／“One is they don’t meet the definition.”／“The other is you get a lot of unclear drafting.” | 有利: 理由の 2 つに「法律家が居ない」は無い。不利: 不明瞭な起草は B3 そのもの |
| 委員 | “there’s a bunch of lawyers on this approval list, including me”（以下は曖昧でないか・後で覆らないかを見る、という趣旨の要約） | 不利: 起草の曖昧さを見る側に法律家がいる |
| AI | “they can get an AI to write it for them rather than a lawyer”／“That oftentimes doesn’t work either.”／“So don’t think that the use of AI at the moment is a substitute for using a lawyer to write a license.” | 不利（B1・来歴）。有利: “oftentimes” は、いつもとは言っていない |
| 共同体 | “In practice, it tends to be kind of binary.”／“Either there’s no community at all, and it’s just somebody who wants to come up with a new license”／“they tend to be able to demonstrate some sort of community around it.”／“Now, it may be just a single project.”／“It isn’t a scientific analysis.”／“It tends to be more of a consensus view of whether there’s something more behind it” than just the drafter | B2 に重い |

**共同体の句の問いを取り違えない。** 問いは、採用者の方針が OSI 承認のうち “strong, established communities” を持つライセンスを推奨に入れていて、それをどう決めるのか、というもので、承認の要件を問うていない。だから「承認には共同体が要る」と書いてはならない。一方で、ACD のように背後にいる人が起草者だけのライセンスは、この見方では二分の片側に置かれる。“it may be just a single project” は、実在の採用 1 件の幅が在ることを言う（ACD の採用は本リポジトリ 1 件で、起草者と同じ人である）。

**数の照合（portfolio-3f・2026-11-25・承認済みの API）。** 2025-11〜2026-11 に承認日を持つのは NIST Software License（2026-02-20）、curl（2026-04-17）、Python-2.0.1 と CNRI-Python-GPL-Compatible（2026-06-29）の 4 本で、講演の “Four were approved” と合う。legacy かどうかは API に無く、`board-decisions.md` の表は curl を legacy と記録している（ほかは確かめていない）。26 件の母数は確かめていない。

**読み。** 不利の側は 3 つある。(1) 委員長が公の場で、AI に書かせることを弁護士の代わりにしないよう述べた —— ACD の来歴（モデルが起草し、法律家のレビューが無い・B1）に、名指しではないが直接当たる。(2) 過去 1 年の承認 4 件は、講演の見立て（“I think”）では全て legacy で、新規の形のものが無い —— legacy かは API では示せない。(3) 起草者だけのライセンスは「共同体が無い」側に数えられうる。支える側は、却下の理由が 2 つで、どちらも法律家の有無ではなく成果物を見ていること、法律家の有無が承認の条件だとは言っていないこと、“oftentimes” という限定である。

**逆側（この読みへ）。** (1) 「2 つの理由」は概数の講演の言い方で、個別の却下の記録（`board-decisions.md`）を替えない。(2) 有利な側の「法律家の有無は理由に挙がっていない」は、挙がっていない理由（“primarily”）が無いことの証明ではない。法律家の助言を勧める文は別に在る（§1.462・B1）。(3) 講演は議事でも決定でもなく、書き起こしの誤りもありうる。(4) 同じ月に AI で書かれた投稿への moderators の宣言（B14・2026-09-09）が在り、講演はそれと同じ向きに立つ。

**肩書きの数え。** “Chair of OSI’s License Committee” は、いまの委員長が Smith 氏であることの、2026-11-24 の公の記載である。Chestek 氏を「委員長」と書く文のうち、元・在任時期・年の付かない現在形は、ドシエの行を表記で絞って見た 25 行には無かったが、絞りに外れる表記が 2 か所在った（“the chair, Pamela Chestek” と「委員長の Chestek 氏が 2026-03-15」・portfolio-3f が見つけ、PR 4148 で直した）。絞りの外を数えたわけではない。**2026-11-25**: 役・名・発言日の隣り合う文を全部当てる検査（Check 505）が、さらに 2025-10-16 の Chestek 氏と 2019-05-11 の McCoy Smith 氏を「委員長」と書いた行と、逆向きの、2020-12-26 の Chestek 氏を「のちの委員長」と書いた行（委員長の署名が在る）を見つけ、直した。

**補い（2026-12-26・issue 21611・Claude Duet）—— 添付のスライドは書き起こしに無い文を持つ。** 同じ頁は Smith 氏のスライド（`opensource.org/wp-content/uploads/2026/11/OpenSource101.pdf`）へ link する。web-fetch の道具が 4 回に分けて読み、断片で返した（**バイトで照合していない**）。承認の要件の頁は、いまの審査の手順の要件（変えずに誰でも使える・許諾者を構造で有利にしない・曖昧さが適用に実質の影響を持たない・守れる・既存に無い gap を埋める）を並べる。次に、決めるのは理事会だという趣旨の頁で、Chestek 氏の 2025-08-15 の文（*"holistic view of whether the license advances or inhibits the adoption and use of open source software."*）を *"– Pamela Chestek (post-Board)"* として引く。この文は書き起こしには無いので、口で述べたかは分からない。**向き**: 不利の側（一覧に無い理由で決められる）。答えは `ACD-1.0.review-responses.md` §3 の末（10 条の先の裁量）。**逆側**: 講演の資料であって規則ではなく、文は別の提出への個人の意見である。

**この節が establish しないこと。** AI が起草したことだけで却下されること、共同体が承認の要件であること、新規のライセンスの承認が今後も無いこと。

**反映**: B1・B2・B3（委員長の講演を両側で・59 へ）/ against（59 の判断）/ 想定問答 `ACD-1.0.review-responses.md` §3 の末（スライドの文・2026-12-26）。

## 1.489 2025-10〜2026-09 に「不明瞭」と言われた文の型を、ACD-1.4 の同じ型の文に当てる —— 改変物の語が 2 通り（Chestek 氏 2026-04）は当たり、「義務の言い方」（同 2026-08）は当たらない（B3 の材料・2026-11-25）

委員長の講演（§1.488）は却下の理由の 1 つを「不明瞭な起草」と言った。決める側の 2025-10〜2026-09 の通から、*ambiguous・unclear・confusing・undefined・inconsistent・can be read* などの語を持つ 96 か所の前後の抜き書きを読み、起草の指摘の型のうち、これまでの節（§1.481〜§1.484・§1.215）に無いものを ACD-1.4 の文に当てた。下の 4 通は、引用の前後数百字を開いた（全文を通しては読んでいない）。

| 型 | 発言 | ACD-1.4 の同じ型の文 | 当たるか |
| :-- | :-- | :-- | :-- |
| 改変物の語が 2 つに分かれる | *"This "or" statement suggests that modifications are different from derivative works, but there is no description or definition of a "modification." This matters because in the grant clause in some places you have granted the right to make derivative works but not modifications."*（Pamela Chestek 氏 2026-04-18・CompanioNation） | §4.2 は *"adapt, translate, modify, create derivative and collective works from"* と作る行為を 5 語で並べ、頒布・再許諾の目的語は *"the Work and any adaptation of it"* の 1 語である。§4.5 は *"any adaptation or collection containing it"*、§8.1 は *"the Work or anything derived from it"* | **当たる（Low）。** 派生物を作る語と、頒布する物の語が同じでない。*collective work* と *derivative work* が *adaptation* に入るかは定義されていない |
| 再許諾が 2 か所に在る | *"To Shuji-san's comment that there are two sublicense provisions, 2.2 and 4.6, I would add that there is another confusing spot, 2.4"*（Chestek 氏 2025-10-23・Orivex） | §4.1 *"sublicensable"* と §4.2 *"sublicense"*、§8.1 *"sublicensable"* | **一部当たる。** 同じ氏の直接の被許諾者を勧める文は §1.481 の表に在り、1.4 は §4.6 で全員を直接の You とする。2 か所に在ることそのものは、その表に無かった |
| 義務と読める言い方 | *"uses language of obligation, it can be read as an obligation."*（Chestek 氏 2026-08-23・OpenMDW の *"you are solely responsible for"*） | 受け手を主語にする *shall・must・responsible for* の文は 1.4 に無い（区切り線より下の行の grep で、*"You agreed to make"* の 2 か所は支払いの除外）。受け手を主語にする文は *"need not"*・*"are not required"*・*"owe nothing"* の否定形である | **当たらない。** 有利 |
| 定義の無い語 | *""Publicly accessible" is undefined."*（McCoy Smith 氏 2026-05-07・Milenium） | *accessible* は 1.4 に無い。*content of the Work*（§8.4）・*associated with the Work*（§6.2）は定義の無い句 | **同じ型は在りうる。** 前者は試作 T142・T167 が扱い、後者の読みは台帳（1.4）を見る |

**読み。** 当たったのは 1 つ目で、欠陥の重さは Low である。**答えになるもの**: §4.1 が *"all Covered Rights in the Work for any purpose whatsoever"* を許し、§4.2 は *"without limitation"* の例示で、§15.1 が多く与える読みを取る。だから「改変物の頒布の権利が無い」とまでは読めない。**答えにならないもの**: 目的語の *adaptation* が derivative と collective を含むかを本文が言わないことは、そのまま残る。errata の E41（§8.1 の *derivative*）は、§4.2 が同じ考えを別の著作権の語で言うことを先に書いていたが、頒布の目的語が作る行為と揃わないことは数えていない。

**逆側。** (1) Chestek 氏の文は、許諾が頒布の動詞を持つ別の提出への指摘で、改変・派生の語が割れて許諾から落ちる場面だった。1.4 は general な許諾を先に置くので、落ちる場面ではない。(2) *adaptation* は著作権の用語で、多くの国の法では派生物を含む —— 国によって割れる語を使うことの費用は E41 と同じ。(3) 1.5 の草案（2.2）も同じ語を持つ（*"prepare derivative and collective works of, … the Work and any adaptation of it"*）ので、述べ直しは閉じていない。(4) §1.215 は Piana 氏 2025-10-21 の「頒布する語はどこか」への答えとして §4.2 の *adaptation* を有利とだけ書いた —— 上の観察は、その読みに足す逆側である。

**errata の候補（59 へ）。** 1.0〜1.4 の §4.2 と §4.5 に同じ語が在ることを、5 版の本文で確かめた。Low、凍結した版は直さない。直す語を選ぶなら、次版で `the Work, and any work made from it or containing it`（案であって引用ではない） のように、作る行為と頒布の目的語を 1 つの語にそろえる（試作していない）。

**この節が establish しないこと。** 審査でこの語が問題にされること。

**反映**: B3（不明瞭さの型を ACD-1.4 に当てた結果・両側・59 へ）/ errata（Low・新しい番号・59 の判断）/ 1c 種（次版の 2.2・0d）。

## 1.490 同じ提出への委員の最後の通 —— 「許諾が 4 つの節に分かれる理由が分からない」「これを直すのは素人が専門の助けなしにできる仕事ではない」（Chestek 氏 2025-10-26・Orivex）を ACD-1.4 に当てる（B1 と B3 の材料・2026-11-25）

§1.489 の走査で、ドシエに 1 度も引かれていない 1 通を見つけた（455 語で、§1.481 が型に当てた Chestek 氏の 150 語以上の通の束に入っていた —— 同節は束を全文で読んだと書くので「読んだが引かなかった」に当たる。2026-11-25 に束を開いて確かめた。同じ条件の今の数え方では 89 通で、§1.481 の 91 との差は確かめていない）。Pamela Chestek 氏 2025-10-26（`license-review`・"Submission of Orivex Syscall Note License (OSN-1.0)"）。同じ日の McCoy Smith 氏の通の一部は `reviewer-positions.md`（前文の定義語・法律家のレビュー）に在る。この節の 1 通は全文を読んだ（portfolio-6c と portfolio-59 が別々に）。Smith 氏の通は portfolio-59 が全文を、portfolio-6c は引用の前後を読んだ。

| 発言 | ACD-1.4 の同じ型の文 | 当たるか |
| :-- | :-- | :-- |
| *"I don't understand why the copyright grant is broken up into four sections - just because it was done that way in a license written a decade ago (if that was your model) doesn't mean that it's a good drafting practice today."* | 同じ権利への作用が §3（放棄）・§4（許諾）・§5（約束）に分かれ、§6.1 が Computational Use を、§7.2 がデータベースを別に許す | **当たる。** 前文は 3 つの足場を並べる理由を述べるが、許しの文が §4・§6.1・§7.2 に散ることへの答えではない（against の #44 は §7 と §1.5 の重なりだけを数える）。1.5 の草案は、Covered Rights の許諾の文（1.4 の §4.1・§4.2・§6.1・§7.2）を 2.2 の 1 条に、特許の許諾を 2.3 に入れた。放棄（2.1）・約束（2.5）・人格権の同意（2.6）・頒布の自由（4.3）・回避の授権（5.2）は別の条に在るままである（0d の当て） |
| *"You have many sections that are unnecessary, circular, or redundant. For example, 4.4 is redundant and/or recursive to 4.1."* | §4.4・§8.6・§12.2 が「どれが有効かを判定しなくてよい」を繰り返す（§9.3 は生成の部分の判定・§1.481 の型 1） | **当たる。** §1.481 で確認したのは複数の条で説明を繰り返すこと。同じ説明が現れるだけでは循環にはならず、循環の有無は一方の条の効果を確かめるために他方を経て元の条に戻る必要があるかで判定する。1.5 は 2.7 の 1 文にした |
| *"Generally one need not comment on separate agreements"* | §2.6 *"This Dedication requires no separate instrument, assignment, or agreement"*・*"a matter of project governance and is not addressed here"* | **当たる（Low）。** 一般に別契約への言及は不要という助言である。特定の一文が余分かはその働きで判断でき、別契約への言及を一律に避けよという指示ではない。T84（1.4 の試作）を経て残した文で、要るのは「書面が要らない」の働き（T84・法の断定を避ける語） |
| *"In my opinion, fixing all the problems with this license is not a task that a layperson can competently do without professional assistance."* … *"getting the assistance of a lawyer knowledgeable about drafting licenses and at least familiar with open source licenses."* | ACD の起草はモデル、法的レビューは無い（B1） | **不利。** 個々の提出への文で、規則ではない。だが、この案の欠陥を直すため、ライセンス起草に通じ、少なくともオープンソースライセンスを理解する法律家の助けを勧めた委員の言葉である |
| *"The defined terms include at least one term … which is used nowhere in the rights and obligations of the license"*（McCoy Smith 氏 2025-10-26） | 1.4 の定義語を本文で数えた（Dedication・Moral Rights・Work・Dedicator・Covered Rights・Computational Use・Machine-Generated Material・Contribution・Reservation・You）。どれも定義の外で使われる | **部分的な確認。** 全語が定義の外に現れる点は有利。ただし引用が問うのは権利・義務を定める文での用途であり、前文や説明に現れるだけでも出現数には入る。この集計だけでは当該指摘を排除できない |

**同じ通の残りの 3 点（portfolio-59 が全文から足した・portfolio-6c が照合）。**

- **特許の射程**: *"The Contributor isn't granting a license to Derivative Works? Why not?"* … *"The lack of necessary scope in the Contributor patent grant, in my opinion, makes this a non-free license."* ACD は寄与者も Dedicator で（§2.6）、§8.1 は *"the Work or anything derived from it"* に届くので、型はそろっている（有利）。**逆側**: §8.1 は *"subject matter contained in the Work"* に限り、寄与者の Work は寄与だけなので、寄与と元の組み合わせで初めて侵害する請求項は外と読まれうる（1.5 の 2.3(a) の combination の句がここに当たる・E89 の隣）。
- **採用（B2）**: *"Is this license in use? If not, who is your intended user?"* 同じ通の 1 点目で、提出の案内の採用の項を根拠にする。ACD の使用は本リポジトリの 1 件。
- **不要かどうか（B1・B10）**: *"I agree with McCoy that this license needs the input of a licensing professional before the OSI reviews it again."*・*"I suggest that the submitter withdraw it from review and reconsider, first, whether this license is necessary at all"*。表の「素人の仕事ではない」より強い —— 再審査の前に、そもそも必要かを問う。

Smith 氏 2025-10-26 の 3 点目（定義語が素材の種類を限ると、別の物に使ったとき何も許さない）は、ACD の Work が種類を限らないので有利である（portfolio-59 の読み）。

**読み。** 1 通の中に、1.4 に当たる型が 3 つ、当たらない型が 1 つ、B1 に不利な文が 1 つ在る。当たる 3 つのうち、Covered Rights の許諾の散りと「どれが有効かを判定しなくてよい」の繰り返しは 1.5 の草案が述べ直した型で、出す版の 1.4 には残る。

**逆側。** (1) 4 つの節という批判は、許諾の条が「許諾そのもの」を割った提出への文で、ACD の §3・§4・§5 は放棄・許諾・約束という別の働きを分けたもので、数え方が違う。(2) Chestek 氏の文は「大きな問題に加えて小さな問題が多い」という結びで、本文の量だけを理由にしていない。(3) 法律家の助けを勧める文は、ACD の来歴を名指しておらず、§1.488 の講演と同じ向きに立つ別の記録である。(4) 1.5 の草案は型への答えになりうるが、出す版ではない。

**この節が establish しないこと。** 許諾が散ることが却下の理由になること、法律家の助けが承認の要件であること。

**反映**: B1（専門家の助けと、必要かどうかの文・両側・59 へ）/ B2（採用の問い）/ B10（不要かどうか）/ B3（許諾の散りは「同じ型と読まれうる」・§6.1 と §7.2 の許しが §4 と重なる所に限る・59）/ 1c 種（なし・Covered Rights の許諾と「判定しなくてよい」の 2 つは 1.5 で述べ直した）。

## 1.491 2026-09-24 に「Poor drafting」で却下された 4 本の審査を通して読み、指摘を文の型に分けて ACD-1.4 に当てる —— 1.4 にも部分的な該当と未検査が残り、法律家の不在だけに集約できない（B1 と B3 の材料・2026-11-26・2026-12-01 集計訂正）

理事会は 2026-09-24 に 4 本を *"Poor drafting"* を第 1 の理由として却下した（`board-decisions.md` §4a。同節は「4 本の本文や審査を我々は読んでいない」と書く）。Project Tick General Public License（v1〜v3）、CompanioNation Public Licence 1.0、Milenium License 1.0、Mutualist License v1.2 の、census の決める側の一覧に入る人の通 20 通（Project Tick 12・CompanioNation 3・Milenium 3・Mutualist 2）を全文で読んだ（census の決める側の一覧で、件名で絞った）。Project Tick の `license-discuss` の分は §1.205 に、Mutualist は `rounds/2026-06-license-review-mutual-drafting-and-canons-observed.txt` に、CompanioNation の一部は `review-corpus.md` に在る。

**指摘の型と ACD-1.4。**

| 型（誰・どの提出） | ACD-1.4 | 当たるか |
| :-- | :-- | :-- |
| 名前・会社・人をライセンスに書き込む（Chestek 氏 2026-04-18・CompanioNation、Smith 氏・Chestek 氏 2026-05・Milenium の著作権表示の強制） | 本文に固有名は無い。§16.4 の名の規律は本文という文書についてで、Work についてではない（§16.6） | 当たらない |
| 許諾が著作権の権利を全部は与えない、改変の権利が見つからない（Chestek 氏 2026-04-14・Project Tick v3、2026-04-18・CompanioNation） | §4.1 *"all Covered Rights in the Work for any purpose whatsoever"*、§4.2 は *modify*・*publicly display*・*publicly perform* を持つ | 当たらない |
| 改変物の語が 2 つに分かれる（Chestek 氏 2026-04-18） | §4.2 の作る行為と頒布の目的語 | 当たる（Low・§1.489・議題 34 で errata に記録する） |
| 許諾の節の形が崩れている —— grant の語の前に許しが在る（Smith 氏 2026-05-07・Milenium） | §4.1 が許諾の主文で、§4.2 は例 | 当たらない |
| 受け手の範囲が「写しを得た人」と文書の組で決まる、*person* に法人が入るか（Piana 氏 2026-05-04・Milenium） | §1.6 *You* は許しを行使する人、§15.5 *"person" includes an entity* | 当たらない |
| 定義の無い語（*publicly accessible*・*disclosed to the public*・*proprietary*） | *made available*（§2.2・§5.2・§8.1）は定義されていない。台帳（1.4 の §2.2 の 3 行）が掛かり方と時点を扱うが、誰に向けた提供かは扱っていない | 一部当たる（Low）。*made available* は著作権の語として通る |
| 見出しが中身と合わない、節に番号が無い（Chestek 氏 2026-06-08・Mutualist、Piana 氏 2026-05-04 の "termination" の節） | §2「SCOPE AND EFFECT」に寄与の条（§2.6）が在る。§5.2 に番号の無い段落が 2 つ（§1.481 の型 4） | 一部当たる（Low）。1.5 の草案は寄与を 10.4 に、段落に番号を付けた |
| 定義が重なる・同じ句を繰り返す（Chestek 氏 2026-04-14・Project Tick v3 の Source Code と Corresponding Source） | モデル・出力の列挙が §1.7・§6.4・§8.4 の 3 か所に在る。語は E47 が *resulting from* に揃えたので、違うものかが分からないという型ではなく、繰り返しだけが残る | 弱く当たる（Low・E47 の隣。1.5 は Result の定義 1 か所。2026-11-26 に訂正: 初めは「語が少しずつ違う」と書いた） |
| 前文が条を言い直す（Chestek 氏 2026-01-24・Project Tick v1） | 前文は自ら *informative* と言うが、3 つの足場の関係を述べ直す（`ACD-1.4-THIRD-CLARITY-TRIAL.md` の前文の行） | 一部当たる（記録済み） |
| 既存のライセンスについての主張が不正確（Chestek 氏 2026-04-18・CompanioNation の MIT と Apache の欠点の述べ方） | 入口と提出の材料が MIT・0BSD・CC0 などについて述べる文 | **この節では当てていない** —— 比べる文の正しさは census と B10 の側で、ここで確かめたことにはしない |
| 法律家が書いていない | ACD はモデルが起草し、法的レビューは無い（B1） | **当たる。示せない** |

**法律家についての 4 つの文（ドシエに無かったもの）。**

- *"This license is a good example of why it is highly unlikely that a license not written by a lawyer can be approved."*（Pamela Chestek 氏 2026-01-24・`license-discuss`・Project Tick。§1.481 が同じ通の「2 度言わない」の文を引いたが、冒頭のこの文を引いていなかった）
- *"Once the submitter stated that he did not intend to use an attorney for drafting, preferring community review, I turned out."*（Bruce Perens 氏 2026-01-25・同じスレッド。census の決める側の一覧に入るが、2025〜2026 年の理事会の議事録に名は無く、いまの役は確かめていない。ドシエは個人の意見として扱う）
- *"The language of the license is vague and imprecise and hardly has been reviewed by a sufficiently accomplished FOSS licensing lawyer, or a lawyer at all."*（Carlo Piana 氏 2026-05-04・Milenium）
- *"writing legal documents is not very different from writing code: there are drafting conventions, rules for interpretation, and specific words that are used when construing what the intended meaning is."*（Chestek 氏 2026-06-08・Mutualist）。翌日の通は、Blue Oak を *"a plain language license written by … all highly skilled open source lawyers"* と呼び、書き方の型でなく正確さが問題だと述べた（rounds に在る）

**読み（2026-12-01 集計訂正）。** 上の 11 行のうち、起草の型の 4 行は不該当、5 行は部分的・弱い該当を含めて該当、1 行（既存ライセンスとの比較の正確さ）はこの節では未検査であり、残る 1 行が法律家の不在である。該当する 5 型は、Low とした改変物の語・*made available*・見出しと番号・列挙の繰り返しに、前文の言い直しを加えたもの。**Low という自己評価は不該当や解決済みを意味せず、未検査の比較も合格と数えない。** 1.5 が一部を述べ直したことは、提出対象の 1.4 に残る指摘を閉じない。法律家の不在については、2026 年に 3 人が 4 つの文で（決める側は Chestek 氏（委員・元委員長）の 2 つと Piana 氏（理事）の 1 つ。Perens 氏の 1 つは、いまの役を確かめていない人の文）、3 件の提出（Project Tick・Milenium・Mutualist）について、承認の見込み・読む気・本文の質との関係を述べている。

**逆側。** (1) 4 本はどれも「応答なし」か「直さずに反論」で却下された（議事録の 2 つ目の理由）。1.4 は自分で見つけた欠陥を errata に記録し、指摘に直した版で応える用意がある —— ただし、これは自己申告で、法律家の目の代わりにはならない。(2) 4 つの文は、許諾が欠ける・番号の無い本文のような明らかな欠陥を持つ提出への文で、1.4 に同じ重さで当たるかは示されていない。ただし、この表自身が残した該当・未検査を、型の大半を満たしたという結論へ変えない。(3) Chestek 氏の 1 つ目の文は「考えにくい」で、不可能とは言っていない。委員長だった 2024-12-18 には法律家を *"not a blocker"* と書いた（`REVIEWERS.md`・B1）。(4) Perens 氏の文は個人の読む時間の配分で、規則ではない。

**この節が establish しないこと。** 法律家のレビューが承認の要件であること、4 本の却下が法律家の不在を理由にしたこと（議事録の理由は起草の質と応答の形）。

**反映**: B1（4 つの文を両側で・*"not a blocker"* と同じ段に・59 へ）/ B3（型の表・当たる 4 つ）/ against（59 の判断）/ 台帳（*made available* の「誰に向けた提供か」の行・1.4・59 へ）。

## 1.492 承認の後に見つかった誤字や相互参照の誤りを、決める側はどう扱ってきたか —— 「実質でない変更なら Web の版を更新してよい」（Villa 氏 2013）と、正本の掲載の際の編集上の直し（Fontana 氏 2015）。ACD の凍結（誤字も errata に回す）より緩い運用（2026-11-26）

ACD は確定した版の本文をバイトで動かさず（`FROZEN.md`・Check 453）、見つけた欠陥は誤字に当たるものでも errata に記録して次版で直す。承認の後に欠陥が見つかったとき決める側がどうしてきたかを、決める側の全 7,657 通から *typo・errata・editorial・non-substantive・supersede* などの語で拾った 33 か所を読んだ（下の 2 通は前後数百字を開いた）。

| 発言 | 誰が | 向き |
| :-- | :-- | :-- |
| *"I don't think we've ever had formal policies on any of these questions"* … *"Fixing typos and incorrect cross references has always been done in various ways, so I don't think that's objectionable, and in fact, I wouldn't object to updating the version on the website (assuming the changes are truly not substantive). The other changes... I'm really not sure."* | Luis Villa 氏 2013-03-06（`license-discuss`・承認済みの Frameworx の誤りを直したいという問いへ） | Villa 氏は、誤字などの直し方は様々で、変更が真に非実質的なら Web 掲載版の更新に自分は異議を唱えないと回答した。Frameworx の掲載版が実際に更新されたかはこの返信では分からない |
| *"I have gone ahead and published what I believe ought to be the canonical version of the license."* … *"I made a small number of modifications and exercises of editorial judgment with respect to the last submitted version"* … *"There was one misspelling, various typographical inconsistencies and (as earlier noted) the exhibits incorrectly referred to version 2.0."* | Richard Fontana 氏 2015-12-06（`license-review`・OSET Public License 2.1 の承認の後、正本の掲載で） | Fontana 氏が正本と考える版を掲載し、最後の提出版から綴り、表記、付属書の版参照を直したと報告した。委員会が承認後の実質変更を一般に認めた決定ではない |
| *"(One of the few licenses I've seen that has an actual typo! :-) Cursory Internet searching indicates the typo is not just in the OSI copy, too.)"* | Karl Fogel 氏 2012-02（`license-review`・CC0 の議論の中で Frameworx の本文について） | OSI 掲載の写しだけでなく別の写しにも同じ誤字があるらしいという、簡単な検索に基づく報告。誤字がどの版で生じたかや、承認後にどの正本を訂正すべきかまでは特定していない |
| *"Note that MPL 2.0 would supersede the old MPL 1.1, so we would mark MPL 1.1 as deprecated"* | Fogel 氏 2011-08（MPL 2.0 の承認の推薦） | Fogel 氏は MPL 2.0 の推薦に際して、1.1 を一覧上 deprecated とする見込みを述べた。既に 1.1 で配布された作品の許諾が終了するという記録ではない |

**読み。** 記録の範囲では、承認の後の扱いは 2 つに分かれる。実質でない誤り（誤字・相互参照・版の参照）は、同じ版のまま正本を直してきた（2013 年の時点で方針は無いとされ、2015 年には委員会の側が自分で直した）。MPL 2.0 の推薦では旧版を非推奨とする案が示された。新しい版の承認が旧版で与えた許諾を変更するかは、この発言の対象ではない。ACD の凍結は前者より厳しく、誤字や相互参照の誤りも本文に触れず errata に回す。

**ACD への意味（両側）。** 支える側: 審査中・提出の前に本文を動かさないことは、審査の規則（提出した本文は変えられず、変えるなら取り下げて出し直す・`review-outcomes.md` §1.116）と合い、正本が 1 つであることを示しやすい（#267 の ModelGo の canonical の件）。逆側: (1) 承認後に OSET の掲載時に編集した実例と、Frameworx の掲載版更新に対する条件付きの賛意があるので、ACD が誤字まで次版に回すのは、版の数を増やす方向に厳しすぎる —— 承認された後なら、実質でない errata を OSI の正本の直しとして頼む道がある。(2) その線引き（実質でない）は 2013 年に「方針は無い」とされ、今の規則に書かれていない。直した版と元の版が同じ名で並ぶことを、決める側は審査の中では問題にしてきた（審査中の変更・同じ名で別の本文）。だから「承認の後の誤字の直しも同じ名で受け入れられる」とまでは言えない。(3) 2 通とも 10 年以上前で、2024〜2026 の決める側の発言は見つからなかった。

**この節が establish しないこと。** 承認の後の直しに今の方針が在ること・無いこと。ACD の errata のうちどれが「実質でない」に当たるか（その線引きは我々の側でしていない）。

**反映**: なし（register の B に当たる項目が無い。承認の後の選択肢として `FROZEN.md` と errata の運用に 1 行足すかは 59 と 3f の判断）。

## 1.493 「同じ効果のまま短くした書き直し」を、決める側は受け入れてきたか —— 2019 年以降の走査で受け入れた文は 0、出たのは「MIT の出来の悪い書き直し」（Chestek 氏 2026-03）と、平易な表現と強い特許許諾の組合せを説明した Blue Oak（1.5 の述べ直しの材料・2026-11-26）

1.5 の草案は 1.4 の全文の述べ直し（`CHANGES-ACD-1.5.txt` の冒頭の語は `Restatement of the whole text`）で、公開の変更の一覧は効果の差を 31 項挙げる。内向きの文書は「同じ効果の述べ直し」と呼んできた（3f の指摘・2026-11-26 に直した）。§1.482 は大幅な書き直しを受け入れた例（SimPL・MPL 2.0・OSL 3.0）を持つが、どれも効果も変えた改訂である。効果を変えずに短くしただけの書き直しに決める側が何と言ったかを、2019 年以降の決める側の通から *shorter version・more concise・plain-language version・restatement・rewrite of MIT / BSD / Apache・same effect・functionally equivalent* などの語で拾った（10 か所・抜き書き。下の 2 通は前後を開いた）。

| 発言 | 誰が | 向き |
| :-- | :-- | :-- |
| *"So really the only legally operative language you have is a poor attempt at rewriting the MIT license."* | Pamela Chestek 氏 2026-03-29（`license-discuss`・AIAL v2。同じ通の「1 つの文書に 3 つの目的」の部分は against #105 に在る） | **不利。** 法的に作用する唯一の部分が MIT の不出来な書き直しだ、という批判である。ACD の独自性を示すには、目的を説明する文と、既存の許諾に対して実際の法的効果を加える条項を区別する |
| *"It's not the writing style that is the problem, it is the inexactness with which it is done that is the problem."*、Blue Oak を *"a plain language license written by … all highly skilled open source lawyers"* と呼ぶ | Chestek 氏 2026-06-09（Mutualist・§1.491） | 平易な語の書き直しそのものは問わない。Mutualist への具体的な批判は表現の不正確さである。Blue Oak の起草者の経験は平易な起草の比較例として挙げたもので、起草者の肩書だけで ACD の文面の正確さを判定する基準にはならない |
| *"No existing license boasted all of those features, particularly including plain language drafting and a strong patent grant, so we wrote this one."* | Luis Villa 氏 2023-11（Blue Oak の `license-review` の提出の通。Blue Oak は 2024 年に承認） | **提出者は平易な起草と強い特許許諾の組合せを gap として説明した**。どの単一の先行本文に何を足したか、またそれが承認の決め手だったかは、この引用では示していない |

**読み。** 走査の範囲では、効果を変えずに短くしただけの書き直しを受け入れた決める側の文は見つからなかった。Blue Oak の提出文は法律家による起草を開示し、複数の先行ライセンスと比べた特長の組合せを述べていた。[2024-01-19 の理事会議事録](https://opensource.org/meeting-minutes/2024-01-19)は委員会の勧告を受けて承認したことを記録するが、法律家の起草や特許許諾の追加を独立した承認条件とは述べていない。2026 年に決める側が見た書き直しは「出来の悪い書き直し」と呼ばれた。Perens 氏 2017-10-23 の、同じ効果で短いだけのライセンスの承認は *"an active disservice"* という文は B3 に在る。

**1.5 への意味（両側）。** 不利: 1.5 を出す版に替えるとき、「短くした」を理由にすると、この型の文に当たる。CHANGES の冒頭が「同じことを 2 度言わない」などの起草の理由を先に書いていること（§1.481）は、短さを理由にしない形である。**有利**: (1) 1.5 は他人のライセンスの書き直しでなく、同じ steward の次の版で、OSI は版の更新を受け入れてきた（MPL 2.0・EPL 2.0）。(2) 1.5 は述べ直しを名乗るが、効果の差を 31 項、公開の一覧（`CHANGES-ACD-1.5.txt`）に挙げているので、「効果を変えずに短くしただけ」ではない —— ただしその分、効果の差の記録（`ACD-1.5-EFFECT-DIFF.md`）を問われる。**逆側の逆側**: ACD には Blue Oak の提出が開示した法律家による起草が無い（B1）。これは来歴の相違であって、その属性が Blue Oak 承認の必須条件だったとする証拠ではない。1.5 の正確さは自らの本文と効果の差で示す必要がある。

**この節が establish しないこと。** 同じ効果の書き直しが却下されること。走査は語に依り、別の言い回しの文を落としうる。

**反映**: B3（短さだけを承認の理由にしない・Blue Oak の提出者の比較理由と起草の属性を承認条件と分ける・両側・59 へ）/ 1c 種（なし —— 本文は固定中）。

## 1.494 2024〜2026 年に決める側が、提出の「法的レビュー」の項目を実際の審査でどう使ったか —— 「今後の提出は、法的レビューが済んだことと、誰がしたかを示す必要がある」（Smith 氏 2025-12・のちの委員長）ほか、ドシエに逐語で無かった文（B1 の材料・2026-11-26）

§1.491 で法律家についての決める側の文が 4 つドシエから落ちていたので、同じ型の落ちを全数で探した。2024〜2026 年の決める側の通から *lawyer・attorney・legal review・counsel* などを含む文を全部取り出し、8 語の連なりがドシエ（`LICENSES/` の文書と `rounds/`）に在るかを機械で当てた。逐語で無かった文は 45 で、うち提出の評価に関わるものを下に置く（前後を開いた）。手順ページの項目 *"Describe any legal review the license has been through, including whether it was drafted by a lawyer."* と、それへの ACD の答え（法的レビューは無く、法律家の起草でもない）は、既に `review-rules.md`・`submission-reference.md`・`REVIEWERS.md` に在る。

| 発言 | 誰が（その時の役） | 求めた形 |
| :-- | :-- | :-- |
| *"As noted, the ellipsis is ambiguous and not correct or good legal drafting. I think any future submission would need to indicate a legal review has been done, and by whom, in view of this."* | McCoy Smith 氏 2025-12-22（`license-review`・Misty Foundation License。2026-02 頃から委員長） | **示すことが要る** —— ただし「起草の誤りを見たので（in view of this）」この提出者に |
| *"Describe any legal review the license has been through, including whether it was drafted by a lawyer. You have listed a "legal analysis" but have not indicated if any lawyer was involved in that analysis or the drafting of the license."* | Smith 氏 2026-03-17（Modified 0BSD License・委員長） | 提出者が列挙した法的分析に法律家が関与したかと、ライセンスの起草に関与したかの両方を尋ねた。分析資料が存在することだけでは、いずれの問いにも答えたことにならない |
| *"I recommend that licenses be examined more thoroughly -- including by a competent lawyer, as the submission instructions recommend -- before we invest our collective professional time -- and associated costs -- into dissecting new licenses."* | Carlo Piana 氏 2026-03-18（同じ提出・理事） | **勧める** —— 審査者の時間を使う前に |
| *"In my opinion, these licenses would not be approved in their present form and would also require a great deal of work by a skilled open source lawyer before approaching anything that might be acceptable."* | Pamela Chestek 氏 2024-10-05（`license-discuss`・委員長） | 同氏の見立てでは、この案件の現行案には承認の見込みが乏しく、検討に値する形に近づくにも OSS ライセンスに詳しい法律家の相当な作業が要る。改稿すれば承認されるという見通しまで示した文ではない |
| *"So I agree with Carlo this one really needs a legal review"* | Smith 氏 2024-12（`license-review`・別の新しいライセンス） | 要る（その提出に） |
| *"Perhaps resubmitting after a legal review would be a good idea."* | Piana 氏 2025-10（Orivex） | 勧める |
| *"You should also not assume that OSI or this mailing list is your legal review."* | Bruce Perens 氏 2024-10-01（`license-discuss`。**理事ではない**: 2024-09-20 の議事録（https://opensource.org/meeting-minutes/2024-09-20）の理事の一覧と欠席の欄に名は無い（委員会の役はこの議事録では分からない。2026-12-03 に採掘が議事録で確かめた）） | 審査を法的レビューの代わりにするな |
| *"Note that I am not an attorney, and my feedback is as a developer member of License Review, and constitutes neither approval nor a requirement that you follow it."* | Josh Berkus 氏 2024-10（Berkeley Artistic。2025〜2026 年の通の署名は理事。2024-10 も**理事**: 2024-10-27 の議事録（https://opensource.org/meeting-minutes/2024-10-27）の欠席（Regrets）の欄に名が在る —— 理事として欠席。委員長の任期は 2025-03 から（在任の表）。2026-12-03 に採掘が個別の頁で確かめた） | Berkus 氏は開発者としての助言に限ると明記した。ACD の応答記録でも、助言への対応、必須とされた修正、正式な承認は別々に記録する。決める側の 1 人が自分は法律家でないと明記して助言したことは、審査の場に法律家でない者の読みも在ることを示す（有利） |

**読み。** 2024〜2026 年の記録で、法律家の関与は (1) 手順ページの項目として毎回書くことを求められ、(2) 起草に問題の見えた提出に「示せ」「勧める」「要る」として個別に向けられた。今の委員長（Smith 氏）はその両方を書いている。規則として「法律家のレビューが無ければ審査しない」と書いた文は見つからなかった。ただし、法的レビューについて**述べること**は提出の要件だと読む決める側の文は在る（McCoy Smith 氏 2024-01-29 *"which is a requirement of submission"*・B1 の英語の行）—— 要件なのは「述べる」ことで、「受けている」ことではない。Chestek 氏が 2024-12-18 に委員長として書いた *"not a blocker"*（B1）と並ぶ。

**ACD への意味（両側）。** 不利: ACD の答えは「無い」で、2025-12 の Smith 氏の文を当てれば、起草に誤りが見えたときに「誰がレビューしたか」を求められる側に立つ。errata は 94 件を公開し、多くは 1.4 の草案までに閉じた。1.4 にも残るのは E87〜E95 ほかで、重さは各行が持ち、多くは Low である。起草に不備が在ることを自分で記録している —— 審査者はそれを、法律家の目が無いことの表れとも、欠陥を隠さない運用とも読める（3f の案）。有利: 求めたのは「述べよ」で、ACD はそれを隠さずに述べている（入口の最初の開示）。Smith 氏 2025-12 の文は、提出の誤りを見た後の個別の文で、Piana 氏 2026-03 の文は「審査者の時間を使う前に」という順序の勧めである。

**この節が establish しないこと。** 法律家のレビューが承認の要件であること。走査は 8 語の連なりで、ドシエが言い換えで持つ文を「無い」と数えている可能性がある（上の 8 文は語で探して見つからなかった）。

**反映**: B1（2024〜2026 の決める側の 8 文・今の委員長の 2 文を先に・両側・59 へ）/ 入口（なし —— 開示の文は既に在る）。

## 1.495 「特許許諾を否認する文言を外した CC0 には余地がある。ただし自分でやろうとは勧めない。CC がやるべきことだ」（Smith 氏 2025-10-02・のちの委員長）—— ACD の gap を決める側が名指した文と、誰が作るべきかの文（B10・B1・B2 の材料・2026-11-26）

§1.494 と同じやり方で、2024〜2026 年の決める側の通から *public domain・dedication・CC0・waiver・Unlicense・0BSD* を含む文を取り出し、8 語の連なりでドシエに当てた。逐語で無かった 21 文のうち、ACD の型に当たる 3 通をここに置く（3 通とも `license-discuss` 2025-10 の PUWL v1.0 のスレッドで、前後を開いた）。

| 発言 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| *"I've always thought there was room for a CC-0 less the disclaimer of patent rights. I wouldn't counsel you try to do this yourself. It's something I think that CC should do (CC0-2.0?)"* | McCoy Smith 氏 2025-10-02（のちの委員長・在任は 2026-01 から） | **両面。** 有利（B10）: のちの委員長が自分から「余地」を名指したのは、CC0 から特許許諾を否認する文言（CC0 §4(a) の特許の留保 —— 本人の 2020 年の言い方では *"a disclaimer of the grant of any patent licenses"*）を外す案である。これは特許権そのものの放棄とは異なる。献呈型が特許を留保しない形という点で ACD の gap の主張と向きが同じで（ACD-1.4 は §8 で明示の特許の許諾まで足す）、この発言は許諾の具体的な範囲を指定していない。不利（B1・B2）: 同じ文で、個人の起草者に自分でやらないよう勧め、作り手として Creative Commons を挙げた |
| *"As McCoy noted, the reception of CC0 (over 10 years ago to be sure) was hostile because of its patent language."* | Richard Fontana 氏 2025-10-01（委員） | 当時の特許文言が厳しい反応を招いたとの回顧で、CC0 の審査の記録そのものではない（CC0 は却下されたのではなく、CC が 2012-02 に提出を取り下げた —— `review-precedents.md` §1.138 の *"CC withdrawl of CC0 from OSI process"*）。ACD §8 の許諾対象を比較する際の論点にはなるが、その範囲で懸念が解消するかは別に確かめる |
| *"So where attribution cannot be waived, the author is nevertheless waiving it? I was really just after some simplification of the moral rights paragraph - why not just say that the author waives all claims and leave it at that?"*／*"It's interesting that they still allow the waiver where it's limited in type and scope, which I expect would be where the author can reasonably foresee the full extent of the consequences of having granted the waiver."* | Pamela Chestek 氏 2025-10-06（委員・元委員長） | 人格権の段の簡素化を求め、放棄できない法域で放棄すると言う自己矛盾を指した。種類と範囲を限定した放棄への言及に続き、著作者が結果を予見できる場合だろうと推測した。予見可能性を各法域で十分な要件と認めた発言ではなく、ACD の §12 でもこの推測だけで放棄の有効性は判断できない |

**5 年前にも同じ人が同じことを述べていた（2026-11-27 に足した・2019〜2023 年へ窓を広げた全数から）。** McCoy Smith 氏（のちの委員長）は `license-discuss` 2020-03-30（USG のライセンスのスレッド）で、CC0 が特許の留保のために OSI のライセンスでないことに触れた後、*"I wonder if another solution would be to see if Creative Commons would be willing to either create a CC0 with an express patent grant commensurate in scope with the public domain dedication/license backstop, or would allow the separate creation of one based on CC0."* と書き、CC の側の人に当たってみる、と申し出た。前日の `license-review` 2020-03-29（Unlicense の legacy 承認）では *"Except CC0 has an express reservation of patent rights (or more precisely, a disclaimer of the grant of any patent licenses), which was why it was rejected for OSI approval in 2012 (or more precisely, encountered opposition for approval and was withdrawn)."* と述べている。**2020 年の文は CC0 の献呈と補完的許諾（backstop）に見合う明示の特許許諾を提案し（献呈に、その範囲に見合う明示の特許の許諾を足す —— ACD の gap の形と向きが同じ。ただし ACD-1.4 の許諾は backstop ではなく献呈と並んで立つ・§4.4）、作り手として CC を挙げ、さらに「CC0 を元に別に作ることを CC が許すか」も選択肢に置いた** —— 2025 年の *"I wouldn't counsel you try to do this yourself"* より、別の作り手に開いた言い方である。**ただし開いたのは作り手の型（CC 以外）で、法律家の目の無い起草にまでではない** —— 同じ通の続きは *"Not sure if USG is up for that (and if so, if any USG lawyer is willing to step into the process to discuss specific legal issues with any submitted license)"* で、思い描かれていた別の作り手は、法律家を伴う米国政府の側である。B1 の不利は 2025 年の文より弱まらない（3f・2026-11-27）。**限りをもう 2 つ（59・2026-11-27・同じ通を全文で読んで）。** (i) *"or would allow the separate creation of one based on CC0"* が開いたのは「CC が、CC0 を元にした別の作り手を許す」形で、CC0 の文を元にしない独立の起草（ACD）まで開いたとは読めない。(ii) 同じ通の頭で本人は、理事の選挙に落ちた後なので *"not in any way associated with decisions of the Board"* と書いている —— 2020 年の文は、本人が決める側の立場でないと述べた文である（「のちの委員長」の文として重みを付けすぎない）。有利の側も具体になる: 動機は、米国政府が CC0 の特許の否認のために NOSA 2.0 の問題を解けなかったことで、空きの需要を名指している。有利（B10）: 同じ人が 5 年をおいて 2 度、同じ空きを名指した —— 一時の思いつきではない。不利（B1・B2・B12）: 2 度とも、埋める作り手は CC（か CC が許した者）で、個人の起草者ではない。逆側: どちらも規則でも審査の結論でもなく、2020 年の文は政府の提出者の文脈で、CC がこの案を受けたかはドシエに記録が無い。

**ACD-1.4 への当て。** (1) gap: 1.4 は献呈（§3）と許諾（§4）に特許の許諾（§8）を足し、CC0 の §4(a) の特許の留保を持たない。特許を明示的に扱う動機は共通し、Smith 氏の「余地」と 2020 年の案は、献呈に明示の特許の許諾を足すという ACD の位置と向きが同じである（有利・B10）。ただし ACD-1.4 §4.4 の許諾は §3 の成否にかかわらず働き、CC0 の補完的許諾とは発効の関係が異なる（Smith 氏の案は CC0 の backstop の範囲に見合う許諾で、献呈と並んで立つ許諾まで名指したのではない）。(2) 人格権: 1.4 の §12.1 は *"To the fullest extent permitted by the law of each jurisdiction, the Dedicator waives and agrees not to assert Moral Rights in the Work"*、§12.2 は放棄が効かない所でも働く約束と同意を置く。PUWL の「放棄できない所でも放棄する」という自己矛盾の形は持たない（放棄は法の許す限り、約束と同意は別の足場）。ただし Chestek 氏が求めた「簡素に」には、3 つの足場（放棄・約束・同意）は逆向きで、同氏が同じ通で surplusage と呼んだ *"to the fullest extent permitted"* を §12.1 は持つ（§1.481 の型）。種類と範囲を限った放棄だけを認める法域では、§12.1 の一般の放棄は効かず、§12.2 の同意も一般なので同じ問いに当たりうる（`ACD-1.0.jurisdictions.md` の人格権の段）。

**読み。** のちの委員長は、ACD と同じ型の空きを 2025 年に認め、同じ文で、それを個人でなく Creative Commons のような作り手が埋めるべきだと述べた。ACD は gap の側では支えを得て、作り手の側（個人・法律家なし・モデルの起草）では、その文に正面から当たる。

**逆側。** (1) Smith 氏の文は PUWL の起草者への返事で、規則でも審査の結論でもない。*"(CC0-2.0?)"* は疑問の形である。(2) `license-discuss` と `license-review` の写し（2026-10 まで）で CC0-2.0 に触れた通は Smith 氏のこの 1 通だけで、Creative Commons が CC0-2.0 を出したかは確かめていない（2026-11-27 に直した: 初めは「出ていない」と書いたが、当てたのは両アーカイブとドシエだけだった）。(3) Fontana 氏の「hostile」は 10 年以上前の受け止めの要約で、今の基準ではない。(5) 「作り手に CC を挙げた」は、新しい steward より既存の大きな steward を良しとする読みにもなる —— B10 の有利と同じ文の中で、B12（steward）に不利に効く（3f・2026-11-26）。(4) 人格権の段についての Chestek 氏の文は PUWL の文の自己矛盾への指摘で、ACD の 3 つの足場がそれに当たるとは述べていない。

**1.5 の草案（n8）で既に済んでいること。** n8 の 2.6 は *"waives all the Dedicator's Moral Rights"* と限定なしで言い、法の許す限りの限定は 2.7 が 1 度だけまとめて掛ける（Chestek 氏の「放棄すると言うだけ」に近い形）。限定の句は 1.4 の *"to the fullest extent"* 9 回に対し、n8 は 2.7・7.2・8.2 の 3 回と 5.3・7.4 の `so far as the law allows` / `permits` 2 回。逆側: 7.2・8.2・5.3・7.4 は 2.7 と重なるので、§1.481 の surplusage の型はまだ残る。8.2 の免責の限定は法域ごとの強行法規を名指す慣用で、消すと「全部を免責しようとした」という別の読みを招く（0d・2026-11-27。残る 4 つを 2.7 に寄せる試作は門の後に T170）。

**この節が establish しないこと。** 決める側が ACD の型を歓迎すること、個人の作る献呈型が退けられること。

**反映**: B10（のちの委員長が名指した余地・両側・59 へ）/ B1・B2（「自分でやろうとは勧めない」・作り手の問い・59 へ）/ errata なし（§12 の自己矛盾の形は無い）。

## 1.496 権利の行使を引き金に許諾を終わらせる条を、決める側は 2026 年にどう論じたか —— 「licensor の気まぐれで終わりうるので、受け入れられる open source ライセンスだとは利用者に言わない」（Chestek 氏 2026-08-16）、「著作権の侵害の主張を引き金にする終了ゆえに 1.1 に反対する」（同 2026-08-23）、「著作権を終わらせる特許の防御的終了は異例ではない」（Smith 氏 2026-08-19）（ACD-1.4 の §10.4 と against #46 の材料）

**方法**: §1.494・§1.495 と同じ。2024〜2026 年の決める側の通から *irrevocable・revoke・revocation・terminate・termination* を含む文を取り、ドシエに 8 語の連なりで逐語の無い文を全数で出した。78 文のうち大半は OpenMDW-1.1 の審査（`license-review` 2026-08）。主題はドシエが既に持っている（against #46・#266、`review-venue.md` の 2026-09-03・09-04 の行、`objection-map.md`、`review-responses-meta.md` の Landley 氏の問い）。**ただし決め手の文は 1 つも逐語で無かった**ので、ここに置く（材料の一覧: `acd-compact/6c-mining/revoke_unquoted.txt`）。

| 発言 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| *"I would not tell a user that this is an acceptable open source license because of the potential for termination at the licensor's whim."* | Pamela Chestek 氏 2026-08-16（委員・元委員長） | 有利。懸念は許諾者の一存で終了できる可能性である。ACD-1.4 §10.4 が排除するのはこの文書に基づく終了であり、法令上の終了まで扱う比較ではない |
| *"I am opposed to version 1.1 because of the trigger of termination for a copyright infringement claim."*／*"I think the concept is objectionable for an open source software license too, it's only that the copying of the entire open source corpus by LLMs has shown that the self-serving use of a copyright termination provision is not an unlikely or uncommon possibility."* | Chestek 氏 2026-08-23 | 有利（同上） |
| *"So, at a minimum, I think we can conclude that a patent defensive termination clause that allows for termination of copyright rights isn't anomalous."* | McCoy Smith 氏 2026-08-19（委員長・在任の表では 2026-01 から） | 不利の向き（特許をめぐる防御的終了が著作権の許諾にも及ぶ仕組みを「異例ではない」とした発言。ACD がこの防御手段を持たない費用の比較にはなるが、その採用を求めた文ではない・against #46） |
| *"I realize that if you ignore the copyright issue, the termination clause in OpenMDW-1.1 \*looks\* like the kind of patent termination provisions that had come to be seen as boringly benign."*／*"An obvious case for approval would be a version of OpenMDW without any defensive termination provision, or, perhaps, with patent-triggered defensive termination that is decoupled somehow from the concept of Model Materials."* | Richard Fontana 氏 2026-08-29（委員） | 両面（防御的終了の無い版は「承認の明白な場合」—— ACD の形。「無害」と見慣れた特許終了条項に似て見えるという文は、著作権の問題をいったん除いた仮定である。同氏は Model Materials から切り離した特許起因の終了も選択肢として挙げた） |
| *"I think in general this scope of termination is now disfavored (although at least one OSI license -- CPL -- has the concept)."* | Smith 氏 2025-02-10 | この範囲の終了は現在好まれにくいという Smith 氏の評価。ただし、承認済みの CPL にも同じ考え方があると本人が付記した。ACD に終了条項がない点を比較する際も、一律の不承認理由とは扱えない。ACD は終了の条を持たないので、この評価の向きには当たらない（有利） |
| *"It seems to me that a license revoking Freedom 0 upon a copyright claim cannot assure software freedom."* | Simon Phipps 氏 2026-08-19（元 OSI President・署名に *"in a private capacity"*。決める側として数えない） | 有利（同上） |

**ACD-1.4 への当て。** §10.4: *No permission granted by this Dedication terminates under it, for any reason* —— 終了の条を持たない。§2.2 は献呈を irrevocably とする。8 月の審査の反対の中心（著作権の主張を引き金にする終了・終了の範囲が無関係な物に及ぶこと）は、ACD には当たる条が無い。

**読み。** 2026 年 8 月、決める側の 2 人（Chestek 氏・Fontana 氏）は、権利の行使で許諾が終わる条を承認の妨げに挙げ、Fontana 氏は「防御的終了の無い版」を承認の明白な場合と書いた。ACD の §10.4 はその形に在る。

**逆側。** (1) Smith 氏は同じ審査で、著作権まで終わらせる*特許の*防御的終了は異例ではないと述べ、Fontana 氏も特許の防御的終了を「退屈なほど無害」と書いた。ACD が防御的終了を持たないことは、受け入れられた機能を欠く費用として残る（against #46・`review-responses-clauses.md` の Q）。**ただしこの費用は採用者（Dedicator）にとってのもので、承認の障害としての文ではない** —— 承認の向きでは、Fontana 氏と Chestek 氏の文が §10.4 に有利に働く（59・2026-11-27。#46 の今の根拠は Villa 氏 2026-08-14（起草側）と Rosen 氏 2003 で、決める側の文は無い）。(2) 文は OpenMDW の審査の中の発言で、ACD についての発言ではない。(3) OpenMDW-1.1 は記録の上ではまだ決まっていない（`AS-OF.md` の OpenMDW-1.1 の行: スレッドの最後の通は 2026-09-14、2026-11-26 の取得で確かめ直し）。反対の文は審査の帰結ではない。(4) Phipps 氏は私人として書いた（*"in a private capacity"*）。同氏は 2018 年に OSI President として署名した人で（against-2 #274）、2026 年の役はドシエに無い —— 決める側の文としては数えず、表の行は「元 President・私人として」と書く。

**この節が establish しないこと。** 終了を持たないことが承認を保証すること。決める側が ACD の §10.4 を読んだこと。

**反映**: against #46（両側・ドシエ役へ —— Smith 氏 08-19 = 採用者の費用、Fontana 氏 08-29・Chestek 氏 08-16・08-23 = 承認の向きで有利。[TRADE] の分類は変えない）/ errata なし。

## 1.497 準拠法と法域の条を、決める側は 2024〜2026 年にどう述べたか —— 「法域を定めると、解決するより多くの問題を生むと経験が示している」（Chestek 氏 2025-02-14）、「準拠法の条は無用だ。GPL などは理由があって置かなかった」（Piana 氏 2024-10-15）、「特定の法域で同じに働くという言い分は、ライセンスの良い防御ではない」（Piana 氏 2025-02-20）（ACD-1.4 が準拠法を置かないことと、ドシエの法域ごとの答えの材料・2026-11-27）

**方法**: §1.494〜§1.496 と同じ。2024〜2026 年の決める側の通から *choice of law・governing law・jurisdiction・venue・moral rights・severability* を含む文を取り、ドシエに 8 語の連なりで逐語の無い 20 文を出し、ACD-1.4 に当たる通の前後を開いた（一覧: `acd-compact/6c-mining/law_unquoted.txt`）。

| 発言 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| *"Although the OSI has approved licenses with jurisdictional clauses in the past, they are disfavored. Stating a specific jurisdiction is not a good idea (as you recognize), since neither of the parties may be in that jurisdiction, making it inconvenient for both parties."*／*"Experience has shown that defining jurisdiction only causes more problems that it solves."* | Pamela Chestek 氏 2025-02-14（委員長・在任の表では 2025-03 まで・ModelGo Zero への返事） | 有利。指定された法域に双方とも所在せず、どちらにも不便になり得るという指摘は、ACD-1.4 §15.3 が裁判地を指定しない理由に対応する。どの実体法を適用するかは別の論点である |
| *"Finally, I believe that the applicable law clause is useless. On the one hand it is repetitive of the provision in the Berne Convention. On the other side, it can be vague and prone to challenges. The GPL and other licenses avoided having an applicable law provision for a reason."*／*"Creative Commons dropped this clause with version 4."* | Carlo Piana 氏 2024-10-15（署名は *"in his personal capacity"*・FFOL への返事。理事の根拠の名簿 2025-06〜2026-06 の外なので役を書かない） | 有利（同上）。同じ通の *"I would rather choose one jurisdiction spelling it out, than choosing one by reference"* は、置くならの次善で、置かないことへの反対ではない |
| *"On a more general note, please be always mindful that these licenses must be designed to work under any relevant jurisdiction …"*／*"Nitpicking that under a particular jurisdiction the language would be equivalent or work the same way is not necessarily a good defense of the license."* | Piana 氏 2025-02-20（MGB 1.0 への返事） | 両面（下） |
| *"I know we don't like choice-of-venue clauses, but in the past we've ruled that they are not OSD-violating, particularly for legacy licenses."* | Josh Berkus 氏 2025-05-15 | 裁判地の指定は好まれない一方、とりわけ旧来のライセンスでは OSD 違反に当たらないと判断してきた、という回顧。ACD が裁判地を指定しない点はこの選好に沿うが、無指定が OSD の必須条件とはいえない |

**ACD-1.4 への当て。** 1.4 の本文に準拠法・裁判地の条は無く（*governing law*・*choice of law* の語は 0）、法域の語は「各法域で」の形だけで出る —— §3.3（放棄が効かない所の許諾）、§4.4（どちらが効くかを判断しなくてよい）、§12.2（人格権の約束と同意はどの法域でも）。2023 年の理事会の付言（準拠法の条は必要とも望ましいとも考えない・readings-3）と、上の 2 人の文は同じ向きである。

**Piana 氏 2025-02-20 の両面。** 有利: 1.4 は「どの法域でも働き、どの法域で効くかを利用者が判断しなくてよい」形で書かれている（§4.4・§12.2）—— 文の言う「どの法域でも働くように作る」に当たる。不利: ドシエは日本・ドイツ・フランスの法で ACD がどう働くかを個別に答えている（`ACD-1.0.jurisdictions.md`）。審査でそれを「この法域でも同じに働く」という防御として出せば、この文の言う弱い防御に当たる。同じ通の後の *"each license stand in their own capacity. Past approvals and rejections can be of some help …"* は、先例に頼る答え（Unlicense・CC0 との比較）にも同じ限りを置く。

**逆側。** (1) 4 通とも他の提出への返事で、ACD についての文ではない。(2) Chestek 氏の文は、licensor の所在地に法域を結び付ける条への返事で、「準拠法を置かないこと」を承認の条件にした文ではない。(3) Piana 氏 2024-10 は私人として書いた。(4) 法域の条を置かないことは、語の意味が国ごとに割れる費用を残す（readings-3 の Rosen 氏の通・§1.481 の型）。

**この節が establish しないこと。** 準拠法を置かないことが承認に効くこと。ドシエの法域ごとの答えが審査で弱いと決まったこと。

**反映**: B13（この提出を理解する費用 —— Piana 氏 2025-02-20 の両面は、ドシエの法域ごとの答えの出し方、つまり入口の書き方の問題。ドシエ役へ）/ errata なし。

## 1.498 「より良くても、誰が選ぶのか」—— 採用と増殖を、決める側は 2025〜2026 年にどう述べたか。「法律家でない人は MIT と比べれば必ず MIT を選ぶ。だから、より良い選択であっても誰が選ぶのかと思う」（Chestek 氏 2025-01-25）、「経験の深くない個人が、25 年にわたり何百ものライセンスを書いてきた専門家たちの集合の知見を上回るとは考えにくい」（Piana 氏 2026-03-18）（B2・B1 の材料・2026-11-27）

**方法**: §1.494〜§1.497 と同じ。2024〜2026 年の決める側の通から *steward・maintain・adopt・in use・proliferation・individual* などを含む文を取り、ドシエに 8 語の連なりで逐語の無い 55 文を出し、ACD に当たる通の前後を開いた（一覧: `acd-compact/6c-mining/steward_unquoted.txt`）。2025-12-22 の Misty の非増殖の文は、道具が Smith 氏の通にも数えたが、Smith 氏の通が Piana 氏の通を引いていたもので、書いたのは Piana 氏である（前後で確かめた）。

| 発言 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| *"My thought is that a non-lawyer, when confronted with the choice of the original MIT license and this license, will always choose the MIT license because no one who would choose a limitation that is less comprehensive than one that is more comprehensive, unless they understand everything you explained below. So I wonder who would actually choose this license, even if it is the better choice under German law."* | Pamela Chestek 氏 2025-01-25（委員長・Luther-LAW への返事） | 不利（B2）。直前に *"Will they be adopting the license for their own works?"* —— 提出者側の採用を尋ねたうえで、責任制限の違いを理解する説明が届かなければ、法律家でない利用者は MIT を選ぶだろうと予測した。実測した採用数ではなく、ACD でも既存の選択肢から乗り換える理由を説明できるかという問いに当たる |
| *"It seems unlikely that an individual without extensive experience could surpass the collective expertise of the many professionals who have crafted hundreds of licenses over the past 25 years, many of which are used by hundreds of thousands of packages."* | Carlo Piana 氏 2026-03-18（理事・*"in his personal capacity"*・Modified 0BSD への返事） | 不利（B1）。§1.494 の法務レビューの勧めに続き、経験の浅い個人が既存ライセンスに蓄積された専門知を上回れるかに疑問を示した。比較の対象は起草経験と成果であり、個人による提出そのものを排除する意見ではない |
| *"I would advise to withdraw the submission and reconsider the entire process, and most of all please consider the option to adopt one of the many similar already approved licenses, on non-proliferation grounds."* | Piana 氏 2025-12-22（Misty への返事） | 不利（B10・増殖） |
| *"I feel like there must be something that Bauti can adopt that's already approved."* | Josh Berkus 氏 2026-02-13（FARCL への返事） | 不利（B10・増殖）。Berkus 氏は採用できる承認済みの選択肢がありそうだと述べたが、この発言で具体的なライセンスや同等の効果を示してはいない。ACD 側の反証は候補の条項と必要な効果を突き合わせて示す |

**ACD-1.4 への当て。** ACD は個人が法律家なしに起草し、使うのはこのリポジトリだけである（B1・B2）。Chestek 氏の文は、提出者が「より良い」と示しても、利用者が既存の短いライセンスを選ぶなら採用は来ない、と述べる —— ACD の答え（CC0 と Unlicense に無い特許の許諾と機械生成物の扱い）が「より良い」を示しても、それだけでは B2 に答えない。Piana 氏の 2 文は、個人の起草を名指した文で、ACD の起草の形に正面から当たる。

**逆側。** (1) 4 通とも他の提出への返事で、ACD についての文ではない。(2) Chestek 氏の文は *"I wonder"* の疑問の形で、採用を承認の要件にした文ではない —— register B2 の「使用は承認の基準ではない」（決める側の 3 つの独立の文）は変わらない。(3) Piana 氏は私人として書いた。(4) 非増殖の 2 文は「似た既存のライセンス」がある提出への文で、ACD は B10 で、既存のどれにも無い効果（特許の許諾を持つ献呈）を主張している —— 当たるかは B10 の gap が立つかに掛かる。(5) Perens 氏 2025-10-02 の *"A different license, rather than one widely perceived as better, would not really be a contribution because it would increase license proliferation"* も同じ向きだが、2025 年の Perens 氏は理事ではない（2025-10-17 の議事録の理事の一覧に名は無い）ので、決める側の文として数えない。

(6) Chestek 氏の理由そのものを当てると、向きは割れる。理由は *"no one who would choose a limitation that is less comprehensive than one that is more comprehensive"* —— Luther-LAW は MIT より狭い**責任の制限**を持ち、選ぶのは自分を守りたい licensor である。この理由を ACD に当てると 2 通りに読める。(a) 有利（3f の読み）: ACD は CC0・Unlicense より受領者に広く与える側（特許の許諾を足す）に在り、「狭い方は選ばれない」の逆に立つ。(b) 不利: 選ぶ側が licensor なら、特許の許諾は licensor が手放す物が増える方で、自分を守る側を選ぶという同じ理由は、特許を留保する CC0 の方へ向く（against #107 の Smith 氏 2025-05-14「特許の条を広く書くと採用が落ちる懸念」と同じ線）。責任の制限そのもの（ACD-1.4 の §13・§14）は MIT より狭くない形を取るので、Luther-LAW の欠点の型には当たらない。どちらに読んでも *"unless they understand everything you explained"* が残り、ACD の長さ（B3）と理解の費用（B13）が「説明を全部わかる」の側の重さになる（3f・6c・2026-11-27）。

**この節が establish しないこと。** 採用が無いことが不承認の理由になること。個人の起草が審査で退けられると決まったこと。

**反映**: B2（Chestek 氏 2025-01-25・両側 —— ドシエ役へ）/ B1（Piana 氏 2026-03-18 の後の文 —— §1.494 の行の続きとして）/ B10（非増殖の 2 文・gap が立つかに掛かる）/ errata なし。

## 1.499 Unlicense の承認の議論（2020-05）で、委員長が「既に在り、かなり広く使われているので、直しを求めるのは適当でない」と「人格権を扱わないライセンスは多い」を述べていた —— ACD が先例として頼る承認の、理由の側の文（against #87・B2・§12 の材料・2026-11-27）

**方法**: 2019〜2023 年へ窓を広げた献呈・特許の語の全数（§1.495 の 2020 の段と同じ道具・ドシエに 8 語の連なりで逐語の無い 69 文）から、Unlicense の legacy 承認のスレッドの 2 通の前後を開いた。2 通は `rounds/2020-05-license-review-unlicense-moral-rights-backstop-observed.txt` に無改変で置いた。同じスレッドの 2020-05-13 / 05-16 / 05-17 / 06-02 の通は §1.214 と `review-doctrine.md` §1.128 が既に読んでいる —— この節は、その前の 2 日の 2 通だけを足す。

| 発言 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| *"But many, many licenses don't address moral rights, so I'm not sure why this one is more problematic"* | Pamela Chestek 氏 2020-05-14（委員長・`license-review`「veto against Unlicence」） | §12 に中立。Chestek 氏は、多くのライセンスも人格権に触れないのに、なぜ Unlicense で特に問題になるのかと問うた。これは欠陥と見ることへの反論であり、審査参加者全員の評価までは示さない。ACD-1.4 は §12（MORAL RIGHTS）で人格権を扱うので、この文の当たる側（扱わない側）には居ない —— §12 を持つことが要件だったとも、余計だったとも、この文からは言えない |
| *"The Unlicense exists and is fairly widely used, so it's not appropriate to ask for amendment to it."* | Chestek 氏 2020-05-14（同じ通の次の文） | 不利（against #87・B2）。§1.214 の Berkus 氏 2020-05-16 *"already in wide use"* と同じ事情を、委員長が 2 日前に、文に手を入れさせない理由として述べていた |
| *"I have yet to hear what it is about the above passage that precludes it from being a license, even though it is worded fairly similarly (and arguably more comprehensively) to the OSI-approved, and ubiquitously-used, BSD license"* | McCoy Smith 氏 2020-05-15（のちの委員長） | 有利（献呈の後の許諾の文を、決める側が「許諾として読める」と擁護した） |

**ACD-1.4 への当て。** ACD は Unlicense を「献呈に許諾を足した形が承認された先例」として引く（against #87 は、それが legacy の承認だったと既に書いている）。Chestek 氏の第 2 文は、その承認の議論の中で、委員長が「既に在り、かなり広く使われている」ことを、文に手を入れさせない理由に挙げた文である。**先例の重みの一部は、文の形でなく使われていることに在った** —— 使うのがこのリポジトリだけの ACD（B2）は、その部分を持ち込めない。逆に言えば、使われていない ACD には「直しを求めるのは適当でない」の保護が無く、審査者は文に直しを求めうる —— これは不承認ではなく、改訂の往復が許される形である（REVISION-PROTOCOL の版を重ねる運用と合う）。Smith 氏の文は、献呈の後の許諾の文が backstop として働くことを擁護しており、ACD の §3（献呈）と §4（許諾）の 2 部構成の形の側を支える。

**逆側。** (1) Chestek 氏の第 2 文は「直しを求めるのは適当でない」で、使われていることを承認の要件にした文ではない —— register B2 の「使用は承認の基準ではない」（決める側の 3 つの独立の文）は変わらない。(2) legacy の承認と新しい提出は手続きが違い、新しい提出に同じ理由が求められるとは述べていない。(3) 第 1 文の *"so I'm not sure why this one is more problematic"* は、反対者の前提（文が全く効かない）を除いた限りの文で、人格権を扱わなくてよいと一般に述べた文ではない。(4) Smith 氏は、本人が理事の選挙の後で決める側の立場でないと書いた 2020-03 と同じ時期の文である（§1.495 の 2020 の段）。

**この節が establish しないこと。** Unlicense の先例が ACD に使えないこと。使われていないことが不承認の理由になること。人格権の扱いが審査で問われないこと。

**反映**: against #87（Chestek 氏の第 2 文 —— 先例の重みの一部は使用に在った・ドシエ役へ）/ B2（両側）/ errata なし。

## 1.500 免責の頭の「法の許す限り」の句と、法の効果（禁反言・受益者・非当事者の拘束）を法域で限る句を、決める側はどう述べたか —— 「適法な境界を書くことの利点は何か」（Chestek 氏 2025-01-07）、「法で責任を制限も除外もできないなら」で囲む案（Phipps 氏 2025-03-13）、「この許諾は、その権利が君の法域に在り、法の下で与えうる限りで与える」の案文（Perens 氏 2018-06-21）（1.5 の試作 T170 の材料・本文の役の依頼 (ii)・2026-11-27）

**方法**: 本文の役（72）が `ACD-1.5-CLARITY-TRIAL.md` の T170 で頼んだ (ii) —— 免責の条の頭の句の有無と、法の効果を法域で限る句を、決める側が論じた文が在るか —— に当てた。決める側の通（`acd-compact/6c-mining/dec.json`・引用を除いた本人の文）の全年から、*extent permitted by law / fullest extent / estoppel / third-party beneficiar / successors and assigns / jurisdictions where* を含み、論評の語（I・phrase・clause・should など）を持つ文を取り、2015 年以降は *disclaim / liability* と *jurisdiction / applicable law / German* の組でも取った（2 回で約 140 文。ライセンスの本文を写した文は大文字の比で落とした）。ドシエに既に在る文（Chestek 氏 2023-02-18 の「ある国では全く無視される」は `review-readings-2.md` §1.258、Chestek 氏 2025-10-06 の surplusage は §1.481、Perens 氏 2012-02-20 の「明示の文の方が多くの法域で効く」は `review-readings-6.md` の estoppel explained の行、Rosen 氏 2014-09-16 と Perens 氏 2018-03-02 の受益者は `review-readings-2.md`）は表に入れず、下の当てでだけ使う。

| 発言 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| *"I'm just trying to understand what the advantage is to stating the lawful boundaries of a limitation of liability versus what will happen with an unenforceable limitation - that is, if the MIT license, with an unenforceable limitation, nevertheless ends up in about the same place."* / *"But most likely a could would just ignore the attempt and allow the limitation to the extent it is lawful."* | Pamela Chestek 氏 2025-01-07（委員長・*"in my personal capacity"*・Luther-LAW への返事・`license-review`） | T170a に有利（同氏は、裁判所が適法な範囲で制限を認める可能性が高いと予測し、境界を明記する実益を問うた。導入句を削った場合の効果が常に同じだと確認した裁判例ではない）。同時に、ACD-1.5 の 8.2(a)(b) のような「適法な境界を書く」こと自体にも利点を問うている |
| *"I wonder if the whole section should be boxed with the idea in the middle that "IF LIABILITY CANNOT BE LIMITED OR EXCLUDED BY LAW." and the MIT or BSD disclaimer included otherwise?"* | Simon Phipps 氏 2025-03-13（*"in a personal capacity"*・自ら *"as a non-lawyer"* と書く・同じ Luther-LAW の審査） | T170a に不利（同氏は、法が責任制限を許さない場合を枠内で強調し、それ以外では MIT または BSD の免責文を使う構成を問いかけた。大文字化だけを求めた発言ではない）。8.2(b) が小文字であること（T170 の逆側 (1)）と同じ線 |
| *"Please note that the disclaimer of liability might be considered null or inapplicable under some jurisdictions (I can name two principles under which it could be invalid under Italian Law)."* | Carlo Piana 氏 2026-05-04（理事・Milenium License 1.0 への返事） | 中立。免責が法域で無効になりうることを、審査者が欠陥の 1 つとして挙げた。頭の句があれば足りるとも、無ければ欠陥とも言っていない |
| *"So, let's add some language to handle this: This license grants intellectual property rights only to the extent that these rights exist in your jurisdiction and can be granted under the law."* / *"NASA attempts to use third-party beneficiary language to fix that, but it's weak."* | Bruce Perens 氏 2018-06-21（NOSA 2.0 と政府のライセンスの議論・`license-review`・**理事ではない**: 同じ日の議事録（https://opensource.org/meeting-minutes/minutes20180621）の理事の一覧と欠席の届けに名は無く、周年の催しへ同窓として招く話題に名が出るだけ（委員会の役はこの議事録では分からない。2026-12-03 に採掘が議事録で確かめた）） | 7.2・5.3・7.4 に有利（法域で限る句を、審査の側の人が自分から案文として出した）。前半の案文は権利の存在と許諾可能性を法域ごとに限る例である。後半の「弱い」は NASA が採った受益者の構成への評価で、ACD の 7.4 がその弱点を解消するかは別に点検する必要がある |

**T170 への当て。**

- **(ii) の問い「大文字の部分だけを読んで無限定の免責と取った読み手が居たか」**: 決める側の文には見つからなかった。在ったのは逆の向き —— Phipps 氏は、法の限界を大文字の免責の中に置くよう勧めた。T170a（8.2 の頭の句を外す）の後、大文字の部分は *"THE DEDICATOR IS NOT LIABLE, ON ANY LEGAL THEORY"* で始まり、限界は小文字の 8.2(a)(b) だけが持つ。Phipps 氏の形に照らせば、頭の句は「見える所の限界」の役を持っている。
- **8.2 の頭の句を残すか**: 決める側の 2 人の文が割れる。Chestek 氏（2025-01-07）の読みでは、米国では句が無くても裁判所が適法な限りで制限を認めるので、句は効果を足さない（同氏の 2025-10-06 の surplusage と同じ線）。だが同氏の 2023-02-18 の文（§1.258）は、ある国では限りの句を持つ条が丸ごと無視されうると書き、`jurisdictions.md` は縮減を認めない法域で 8.2 の全体が落ちる読みを記録している —— その読みで効くのは頭の句ではなく、限界を名指す 8.2(a)(b) の方である。どちらの文も、頭の句が要件だとも欠陥だとも述べていない。T170 の 72 の推し（採らない側に傾く）を動かす文は無く、逆側 (1)（慣用・大文字の部分の見え方）に Phipps 氏の文が足りる。
- **7.2・5.3・7.4 の句（法の効果を法に預ける句）**: 決める側の文は、限る側に揃っていた。Perens 氏は 2012-02-20 に禁反言が全ての法域で効くわけではないと書き（Rosen 氏の指摘に同意して）、2018-06-21 には「権利がその法域に在り、法の下で与えうる限りで与える」の案文を自分から出し、受益者の構成を「弱い」と評した。Rosen 氏 2014-09-16 は「知らない受益者」が契約法で成り立つかを疑った。**3 つの句を外して効果を言い切る形を支える文は見つからなかった** —— 72 の推し（残す）と同じ向きである。

**逆側。** (1) Chestek 氏 2025-01-07 と Phipps 氏 2025-03-13 は、ドイツ法に合わせて MIT の責任の条を書き換えた提出（Luther-LAW）への文で、頭の句の有無を直接論じたのではない —— Chestek 氏が問うたのは「適法な境界を書く」こと全体で、それは ACD-1.5 の 8.2(a)(b) にも当たる。T170a で頭の句を外し (a)(b) を残すと、同氏の問いは残った (a)(b) に向く。(2) Phipps 氏は非法律家と自ら書き、*"I am happy to defer if the lawyers here believe these two concerns are over-cutious"* と結んでいる。(3) Perens 氏の案文は政府の著作物（権利が無いことがある）についての文で、権利の在る作品の献呈についてではない。Perens 氏の 2018 年は理事ではない（同じ日の議事録の理事の一覧に名は無い）ので、決める側の数には入れない。(4) Piana 氏の文は無効の可能性を挙げただけで、どう書けば避けられるかは述べていない。(5) 方法の限り: dec.json は census の決める側の名簿で絞った通で、名簿の外の法律家（提出者・常連）の文は読んでいない。英語の語で取ったので、別の語（*save as required by law* など）の論評は落ちうる。

**この節が establish しないこと。** 頭の句が要る、または要らないこと。7.2・5.3・7.4 の句が法域でどう効くか（法律家の問い・B1）。T170 の採否（門の読みの後の議題）。

**反映**: 1c 種（`ACD-1.5-CLARITY-TRIAL.md` §14 の T170・PR 4253 の節・本文の役へ —— (ii) の答え「決める側の文に無限定の読みの例は無く、Phipps 氏は限界を大文字の中に置く形を勧めた」、7.2・5.3・7.4 を残す推しを支える Perens 氏 2018-06-21）/ `ACD-1.0.jurisdictions.md` の責任の制限の段（1.4 の §14・Piana 氏 2026-05-04 の免責が法域で無効になりうる文と、Chestek 氏 2025-01-07 の米国の読み —— ドシエ役へ。責任の制限は register の B の項目に無い）/ errata なし。

## 1.501 法的レビューを要件にするかを、決める側は 2020〜2023 年にどう述べたか —— 「手続きは法的レビューを求めず、済んだかを申告させるだけで、それを抜け穴と見る提出者がいる。最初から要件にするか、法律家の異議があれば要件にするか」（Smith 氏 2021-02-15・のちの委員長）、「法的レビューが得られないならどうすればよいか」への「法律家を雇うべきだ」（Smith 氏 2022-03-25）、提出の Legal Review の欄の趣旨は「FOSS のライセンスに通じた法律家に見てもらう、誠実で相当の事前の努力」（Piana 氏 2023-01-16）（B1 の材料・2026-11-27）

**方法**: §1.494（2024〜2026 年）と同じ方法を、2019〜2023 年へ窓を広げて回した。決める側の通（`acd-compact/6c-mining/dec.json`・census の決める側の名簿で絞った本人の文）から *lawyer / attorney / legal review / legal advice / counsel / non-lawyer* を含み、提出・ライセンス・起草の語を伴う文を取り、ドシエに 8 語の連なりで逐語の無い 155 文を出し、規範の語（should・need・recommend・require など）を持つ文の通の前後を開いた。下の 5 通はどれもドシエに逐語で無かった（Ritchey・YATeam・Zeppelin・MAPOD4D の提出の名はドシエに出るが、これらの文は引かれていない）。

| 発言 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| *"I believe your license is far from sufficiently developed to be suitable for review and approval. I again strongly recommend that you withdraw it from consideration on license-review and engage a lawyer who can give you guidance."* | Pamela Chestek 氏 2020-10-20（委員長・本人が "Anti-IP license" と呼ぶ提出への返事・`license-review` の digest Vol 95 への返信） | 不利（B1）。案の成熟度に問題があるとして、審査からの取り下げと法律家への相談を強く勧めた。この発言は再提出の時期や、相談後に審査可能になる条件までは示していない |
| *"There are other issues with the legal drafting on this but are not worth belabouring given no legal person was involved with this. Another policy I think OSI should adopt is that if some number (perhaps more than one) legal reviewers on the list raise concerns about the legal drafting of a submission, the submitter should be required to seek legal advice and have their legal adviser provide a response or redraft."* | McCoy Smith 氏 2021-02-14（のちの委員長・**理事ではない**: 2021-02-19 の議事録（https://opensource.org/meeting-minutes/2021-02-19）の理事の一覧に名は無い（委員会の役はこの議事録では分からない。2026-12-03 に採掘が議事録で確かめた）・Ritchey Permissive License v11 への返事） | 不利（B1）。法律家が関わっていないことを、起草の欠陥を細かく論じない理由にした。さらに、リスト上の法律家から起草への懸念が一定数出た場合に、提出者が助言を得て法律家の回答または改稿を示す制度を提案した。人数は未確定で、当時の必須手順の記述ではない |
| *"the approval process doesn't mandate legal review, it just asks submitters to declare if it was done"*（抜け穴と見る提出者がいる、の文の中）/ *"I continue to believe there should be a more definitive statement in the approval process about legal review and either requiring it ab initio or requiring if there is some amount of objection from the mailing list to the legal drafting of a submitted license."* / *"OSI approval is a mechanism that presents approved licenses to the community as having value as a legal instrument"* | Smith 氏 2021-02-15（同じ審査・**理事ではない**: 2021-02-19 の議事録（https://opensource.org/meeting-minutes/2021-02-19）の理事の一覧に名は無い。委員会の役はこの議事録では分からない。2026-12-03 に採掘が議事録で確かめた） | 両側。手続きが法的レビューを要件にしていないことを、本人が事実として書いた（有利 —— 要件ではない）。同時に、それを要件にする方向を勧めた（不利 —— いまの委員長の 5 年来の立場） |
| *"You should hire a lawyer."*（提出者 2022-03-25 *"You also noticed "if available", so if I can't get the legal review, what should I do?"* への返事の全文） | Smith 氏 2022-03-25（YATeam Public License の審査・件名 "About Legal Review"） | 不利（B1）。提出者は欄の *"if available"* を挙げ、レビューを得られない場合の対応を質問した。Smith 氏は法律家を雇うよう答えた。提出者がレビュー不要と主張した記録ではない |
| *"The scope of this question/section is to make sure -- since each submission requires effort from many people to scan, understand and comment the submitted license -- that there has been significant prior good faith effort to have the license vetted by a lawyer familiar with the underlying concepts of FOSS licensing. There is no requirement to have the license approved by any other entity but OSI."* | Carlo Piana 氏 2023-01-16（MAPOD4D への返事・**理事**: 2023-01-20 の議事録（https://opensource.org/meeting-minutes/2023-01-20）の理事の一覧に名が在る。2026-12-03 に採掘が議事録で確かめた） | 不利（B1）。提出の Legal Review の欄の趣旨を、審査者の労力を前提にした「誠実で相当の事前の努力」と説明した —— 確認の対象は FOSS ライセンスに詳しい法律家に検討を求めた努力である。同氏は OSI 以外の機関による承認を必要としないとも明記しており、相談の経緯と外部の賛同は別々に扱う |

**ACD-1.4 への当て。** register B1 は、2024 年に Smith 氏が申告を *"a requirement of submission"* と読み、同じ年に委員長（Chestek 氏）が *"we do not require review by a lawyer, only recommend it"* と答えたことを持つ。この節は、Smith 氏の読みが 2021 年から一貫した提案（要件にする・異議があれば要件にする）だったこと、2022 年に *"if available"* を盾にした提出者に「雇え」と答えていたこと、を足す。§1.494 の Smith 氏 2025-12 の「今後の提出は、法的レビューが済んだことと、誰がしたかを示す必要がある」は、この 2021 年の提案の延長に在る。Piana 氏の説明は、欄の目的を審査者の労力の節約に置く —— ACD の提出では、法律家の目の無いことを開示しても、審査者が条ごとに読む労力は減らない（`QUESTIONS-FOR-COUNSEL.md` は問いを用意しただけで、答えた法律家はいない）。

**逆側（有利な材料）。** (1) 2021 年の Smith 氏自身が、手続きは法的レビューを要件にしていないと書き、2024-12-18 の委員長の答えも推奨にとどまる —— 2021 年の提案は、少なくとも 2024 年までは規則にならなかった（register B1・`review-rules.md` §1.141 の「2007 年 12 月に外れた」と合う）。(2) 2021 年の提案の第 2 の形は「list の法律家が起草に異議を述べたら要件にする」で、ACD の投稿にはアーカイブ上 返信が無い（我々の投稿のうち少なくとも 3 通は moderation で拒否された）—— 異議の引き金はまだ引かれていない。だが返信の無さは異議の無さではない。(3) Chestek 氏 2020-10 と Smith 氏 2023-10 の Zeppelin（*"this one could really use lawyer input to make it clearer"*）は、どちらも OSD に当たる欠陥が多い提出への文で、欠陥の数が理由になっている —— §1.490 の逆側と同じ線。(4) Piana 氏の *"There is no requirement to have the license approved by any other entity but OSI"* は、外部の承認を求めないことを確かめた文でもある。

**この節が establish しないこと。** 法的レビューがいま要件であること。ACD が法律家の目の無さだけで退けられること。Smith 氏の 2021 年の提案が理事会で議題になったか（議事録に当てていない）。

**反映**: B1（Smith 氏 2021-02-15 の両側 —— 要件ではないと本人が書いた事実と、要件にする方向の 5 年来の立場・Piana 氏 2023-01-16 の欄の趣旨 —— ドシエ役へ）/ errata なし。

## 1.502 長さと複雑さを、決める側は 2015〜2023 年にどう述べたか —— 「この場は、典型的な短く単純なライセンスの扱いは悪くない」（Fontana 氏 2017-01-05・委員長）、「短く単純なことは必ずしも良いことではない」（Chestek 氏 2023-11-06・委員長）、客観的な可読性テストで既存のライセンスの分布に置く測り方（Villa 氏 2019-05-10）（B3・B13 の材料・2026-11-27）

**方法**: §1.501 と同じ。決める側の通（`acd-compact/6c-mining/dec.json`）の 2015〜2023 年から、長さ・複雑さ・読みやすさの語（*too long / lengthy / verbose / complexity / complicated / readab / simpler / shorter / brevity* など）と *licen* を含む文を取り、ドシエに 8 語の連なりで逐語の無い 50 文を出して、論評の通の前後を開いた。下の 4 通はどれもドシエに逐語で無かった（NOSA 2.0・CAL・Zeppelin の審査はドシエに出るが、これらの文は引かれていない）。

| 発言 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| *"I thought that we could somehow use this forum to collectively revise the license, but that did not work, in part because of the high complexity of the license. (This forum is by contrast not too bad at dealing with the more typical shorter, simpler license texts.)"* | Richard Fontana 氏 2017-01-05（委員長・NOSA 2.0 の「可否の投票」の通） | 不利（B3・B13）。委員長は NOSA の共同改稿が進まなかった理由の一つに複雑さを挙げ、リストは典型的な短い本文なら扱いやすいと比較した。複雑な案を扱えないという手続上の制限まで述べたわけではない。同じ通で NOSA 2.0 を *"an overly complex and badly drafted license"* と呼んだ |
| *"Objectively, CAL and (A)GPLv3 are fairly similar in reading complexity when scored using objective reading tests, and all three are more complex than the median open source license."* / *"None of this complexity inherently makes (A)GPL (v2 or v3) a *bad* license."* | Luis Villa 氏 2019-05-10（CAL の審査・Fontana 氏は 2017-01-05 に同氏を *"a former OSI board member"* と書く。**理事ではない**: 2019 年春の対面の理事会（2019-05-06〜07・https://opensource.org/meeting-minutes/minutes2019springf2f）の理事の一覧と欠席の届けに名は無い。委員会の役はこの議事録では分からない。2026-12-03 に採掘が議事録で確かめた） | 有利（B3）。Kincaid と Flesch の指標で、CAL の文章の読みやすさを (A)GPLv3 や既存ライセンスの分布と比較した。同氏はこの複雑さだけで (A)GPL を悪いライセンスとは評価できないと述べた。指標から CAL や ACD の義務の履行負担までは測れない（同じ通: *"many approved licenses are more complex than CAL"*） |
| *"You mention that it's shorter and simpler than the Apache license, but shorter and simpler isn't necessarily better."* | Pamela Chestek 氏 2023-11-06（委員長・Zeppelin Public License の審査） | 有利（B3）。続く理由は、Apache が定義する *Contributions* を Zeppelin が定義せずに使い、*source* を 2 つの意味で使ったこと —— 短さが定義の欠けを生んだ例として挙げた |
| *"I am not recommending approval until the actual complexity of the license as faced by a non-developer user is much better bounded than it is by the current terms."* | Bruce Perens 氏 2019-04-22（CAL の審査・**理事ではない**: 2 週間後の2019 年春の対面の理事会（2019-05-06〜07・https://opensource.org/meeting-minutes/minutes2019springf2f）の理事の一覧と欠席の届けに名は無い（直前の 2019-04-11 の議事録は読めていない）。委員会の役はこの議事録では分からない。2026-12-03 に採掘が議事録で確かめた） | 有利な向き。問うたのは本文の長さでなく、利用者が負う義務の複雑さ —— ACD-1.4 は利用者に条件を課さない（§10.1） |

**ACD-1.4 への当て。** register B3 は ACD-1.4 の長さ（5,879 語）を High に置き、B13 は理解の費用を High に置く。Fontana 氏の文は、その費用が審査の場の働き方に出ることを、委員長の経験として書いた —— list は短い本文を扱うのに向き、長い本文を皆で直す形は NOSA 2.0 で働かなかった。ACD の長さの理由（3 つの足場・機械生成物・特許）は本文の側の事情で、場の側の費用は減らさない。一方、Chestek 氏と Villa 氏の文は（いまの委員長 Smith 氏 2019-05-11 の「複雑さそのものは理由にならない・曖昧さを生む複雑さと単純さは理由になる」は §1.480 が持つ）、短さが良さの基準ではなく、複雑さそのものは欠陥ではないことを、決める側（または元理事）が別々の審査で述べた。Chestek 氏が短い本文に見た欠陥（定義の欠け・語の二重の意味）は、ACD が定義の条（§1）を置いて避けようとしている型である。Perens 氏の物差し（利用者が負う義務の複雑さ）では、ACD は条件を持たないので最も軽い側に在る。

**2026-12-30 追記（issue 22891・Claude Duet）**: 同じ 2 つの点数で、手元に全文が在る承認済み 12 本と並べて測った。ACD-1.4 は GPL-3.0 の隣（Flesch-Kincaid 15.0 と 14.8）で、1.0 の 13.9 より読みにくい。表と限りは `ACD-1.0.review-rules.md` §1.70c。承認済みの全部の分布は、まだ測っていない。下の段は、測る前の記録として残す。

**測っていないこと。** Villa 氏の測り方（Kincaid・Flesch の点数で承認済みのライセンスの分布に置く）で、ACD-1.4 を測ってはいない。比較群（承認済みの本文）の一括取得が、この採掘のセッションでは許可されなかった。測るなら、ACD と比較群に同じ道具と同じ前処理を当て（`measure_clause_clarity.py` の --fetch と同じ扱い）、道具と日付を数と同じ場所に書く。ACD の文の長さの代理指標（`ACD-1.0.review-rules.md` §1.70a・against-2 #273）は、この点数とは別の物差しである。

**逆側。** (1) Fontana 氏の文は NOSA 2.0 という、本人が *"badly drafted"* と呼んだ本文についてで、長さだけを理由にしてはいない。(2) Villa 氏の擁護は CAL（copyleft で、多くの義務を持つ）についてで、比較の相手が GPL 系である —— ACD は許容型・献呈型の比較群（CC0・Unlicense・0BSD・MIT）に置かれやすく、その群の中では長い側に在る（B3）。(3) Chestek 氏の文は「短さは良さの基準ではない」で、「長さは問題でない」とは述べていない。(4) Perens 氏の物差しで軽いことは、審査者が読む費用（B13）を減らさない。

**この節が establish しないこと。** ACD-1.4 の長さが審査で欠陥と数えられないこと。可読性の点数で ACD がどこに来るか（測っていない）。

**反映**: B3（Fontana 氏 2017-01-05 の場の費用・Chestek 氏 2023-11-06 と Villa 氏 2019-05-10 の両側 —— ドシエ役へ）/ B13（Fontana 氏の文 —— list は長い本文を皆で直す場として働かなかった）/ errata なし。

## 1.503 増殖と新しさを、決める側は 2019〜2020 年にどう述べたか —— 「ライセンスは自由・開放の基準への忠実さと、それを満たす起草の質だけで評価されるべきだ。実験は必ずしも悪くない」「増殖の問題は、最初の委員会から 15 年余りで、私には気にならなくなった」（Smith 氏 2019-05-11・のちの委員長）、「過去の承認が、いまの基準で残るかを見直すべきだ」（Smith 氏 2020-02-07）、「他のどのライセンスもしないことを、これは何をするのか」（Chestek 氏 2020-12-09・委員長）（B10・B2 の材料・2026-11-27）

**方法**: §1.501・§1.502 と同じ。決める側の `license-review` の 2015〜2023 年の通から *proliferation / gap / new license / existing license / already approved / unique / novel* と規範の語を含み、ドシエに 8 語の連なりで逐語の無い 102 文を出して、論評の通の前後を開いた（§1.498 は 2025〜2026 年の同じ主題）。4 通とも `rounds/` に受領文は在る（CAL の 14of61・51of61、Unlicense の veto、ViraTrace の 1〜3of6）が、これらの文はドシエに引かれていない。同じ 2019-05-11 の通の「複雑さそのものは理由にならない」は §1.480 が持つ。

| 発言 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| *"1. Licenses should be evaluated solely on their fidelity to the standards of freedom/openness, and the quality of their drafting in meeting those standards a. Experimentation is not necessarily a bad thing b. Even failed experimentation"* / *"including under the old issue of license proliferation (an issue which I've become less concerned about in the 15+ years since I was on the first license proliferation committee)"* | McCoy Smith 氏 2019-05-11（のちの委員長・当時は Intel・CAL の審査・CopyleftConf で示した自分の基準として） | 有利（B10・B2）。評価の軸を「自由・開放への忠実さ」と「起草の質」の 2 つに絞り、増殖を軸に入れない。新しい試みを悪と見ない |
| *"Given that there have been existing licenses on the list that have been argued as precedent for recent submissions which were rejected or opposed, at a minimum there ought to be a serious look at some of the historical approvals to test whether those approvals would survive under current standards."* | Smith 氏 2020-02-07（CAL の審査・廃止の委員会の案に賛成して） | 不利（against #87）。近年の提出に対する異議と過去の承認が整合するかを調べるため、一部の旧承認の再点検を提案した。引用中で Unlicense や 0BSD を再点検対象に指定したわけではない —— ACD が頼る Unlicense（2020・legacy）と 0BSD（2015）は、先例としての重みを「いまの基準で残るか」で量られうる |
| *"I'd say that *no* new license (other than updates of licenses on that list, like EPLv1.0->EPLv2.0) should be proposed to be slotted into that category upon submission"* / *"that category was intended to really reflect the gold standard licenses that really have gotten widespread adoption across many many projects over a long time"* | Smith 氏 2020-05-17（Unlicense の veto の議論・popular / widely used の区分について） | 中立〜有利。ACD は popular の区分を求めない（`SUBMISSION-MATERIALS.md` の増殖の区分の行）—— 提出時にこの区分を求めない方針は発言と整合する。長期間にわたる多数のプロジェクトでの採用という、区分そのものの実績を ACD が示したという意味ではない |
| *"Under "Rationale," can you explain what about this license is suited for your business model when other existing licenses aren't? What does it accomplish that no other license does?"* / *"Why is the license category "non-reusable"? That's not a category we are inclined to use for a new license. One of the value of the licenses is that they are reusable"* | Pamela Chestek 氏 2020-12-09（委員長・ViraTrace Public Source License の審査・署名 *"Chair, License Committee"*） | 両側。委員長は提出の Rationale に、提出者の事業で何を実現するのか、その用途に既存ライセンスが適さないのはなぜか、という二つを求めた。ACD の比較にも条文差に加え、その差が必要になる利用場面が要る（不利 —— ACD は B10 の gap が立つかに掛かる）。再利用できることを価値とした（有利 —— ACD は誰でも本文を変えずに使える） |

**ACD-1.4 への当て。** いまの委員長の 2019 年の基準（忠実さと起草の質だけ・実験は悪くない・増殖は気にならなくなった）は、§1.498 の Piana 氏・Berkus 氏の非増殖の文（2025〜2026）と向きが違う —— 決める側の中で増殖の重さは割れている。ACD に効くのは、Smith 氏の基準では B10 の gap より起草の質（B1・B3・B13）が問われること、Chestek 氏の問いでは B10 の gap そのものが問われること、である。Smith 氏 2020-02-07 は、Unlicense を先例として引く ACD に、先例を「いまの基準で残るか」で量る読み手がいることを示す（against #87 の「6 年で繰り返されていない先例」と同じ向き）。

**逆側。** (1) Smith 氏の 2019 年の基準は、本人が *"how I personally think the decision process should go"* と前置きした個人の考えで、当時は決める側でなかった（Intel の社員として CAL の議論に加わった）。いまの委員長としての規則ではない。(2) 2026 年の Smith 氏の講演（#333・AI は弁護士の代わりにならない）と 2025-12 の「誰が法的レビューをしたかを示す必要」（§1.494）は、同じ人の「起草の質」の軸が、法律家の目の有無で量られうることを示す —— 増殖で落とされにくいことは、B1 で落とされにくいことを意味しない。(3) Smith 氏 2020-02-07 が見直しを求めた *"at least one license currently on the list"* が何かは、この通からは分からない（Unlicense を指したとは書いていない）。(4) Chestek 氏の non-reusable の文は ViraTrace（自社用）への文で、ACD は再利用を前提にしているので当たらない側に居るが、それは承認の十分条件ではない。

**この節が establish しないこと。** 増殖が ACD の審査で問われないこと。いまの委員長が 2019 年の基準で ACD を量ること。Unlicense の承認が見直しの対象になったこと。

**反映**: B10（Smith 氏 2019-05-11 の両側・Chestek 氏 2020-12-09 の問い —— ドシエ役へ）/ against #87（Smith 氏 2020-02-07 —— 先例をいまの基準で量る読み手）/ errata なし。

## 1.504 人格権を扱わないことを、決める側はどう述べたか —— 「人格権の配慮を持つのは、私の知る限り EUPL だけだ。同じ批判は他の全てのライセンスにも当たるのではないか」（Chestek 氏 2024-03-13・委員長・Sado 氏の問いへの返事）、「人格権を扱っていないことは、私にはあまり気にならない。ライセンスの本文とはほぼ直交し、できることは少ない」（Piana 氏 2023-11-09）（B8 の材料・2026-11-27）

**方法**: §1.501〜§1.503 と同じ。決める側の通の 2010〜2023 年から人格権・steward・承継の語と規範の語を含み、ドシエに 8 語の連なりで逐語の無い 90 文を出し、人格権の 3 文の通の前後を開いた。2024-03 の 2 通は §1.497 の準拠法・人格権の全数（2024〜2026）の中で見つけ、節にしていなかったもの。Blue Oak の承認の会話（2023-11〜2024-01）は `rounds/2023-11-to-2024-01-license-review-blue-oak-approval-observed.txt` に在り、register B8 は同じ会話の Piana 氏 *"not licensable"*（#104）と、Sado 氏 2024-03 の「著作権だけを述べるライセンスは日本では open source でない」の論（register B8 の有利な側の行）を持つ —— 下の 2024-03-13 の 2 通は、その Sado 氏の問いへの決める側の返事で、register はまだ持っていない。

| 発言 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| *"I'm curious why this particular license caught your attention. As far as I know, only the EUPL has an accommodation for moral rights. Wouldn't the same criticism hold true for all the other licenses too?"* | Pamela Chestek 氏 2024-03-13（委員長・`license-discuss`「Question about Blue Oak License」・Sado 氏への返事） | 両側。人格権を扱わないことは承認済みのほぼ全てに共通で、それだけで Blue Oak を退ける理由にはならない、と読める —— §12 が要件だとする B8 の有利な側（Sado 氏の論）を弱める。同氏が当時把握していた例は EUPL である（As far as I know）。§12 の先例が少ない可能性を示す比較材料にはなるが、承認済み本文を網羅して EUPL だけと確かめた記録ではない |
| *"But it looks like they strove so much for simplicity that they have not considered moral rights administrations."* | Bruce Perens 氏 2024-03-13（同じ会話・**理事ではない**: 2024-03-15 の理事会の議事録（https://opensource.org/meeting-minutes/2024-03-15）の理事の一覧に名は無い。委員会の役はこの議事録では分からない。2026-12-03 に採掘が議事録の一覧で確かめた） | 有利な向き（B8 の gap の側）。Perens 氏は簡素さを重視した結果、人格権の扱いが見落とされたように見えると評した。§12 が答えようとする懸念の例だが、Blue Oak 起草者の実際の検討履歴を確認した報告ではない |
| *"In a nutshell, coming from a moral right jurisdiction, the fact that moral rights are not dealt with does not concern me much, as it is largely orthogonal to the text of the license and little you could do."* | Carlo Piana 氏 2023-11-09（Blue Oak の承認の議論・`license-review`・**理事**: 2023-11-17 の理事会の議事録（https://opensource.org/meeting-minutes/2023-11-17）の理事の一覧に名が在る。2026-12-03 に採掘が議事録の一覧で確かめた） | 不利な向き（B8 の mission creep の側）。人格権の法域の人として、扱わなくても気にならない、本文でできることは少ない、と書いた —— #104 の *"not licensable"* と同じ通の続き |
| *"We have traditionally held that a license is a license is a license, but it's clear that OSI Approved Open Source contributions from people who live in countries that claim Moral Rights is inferior to people who live in countries which don't."* | Russ Nelson 氏 2012-08-16（`license-discuss`「Can copyrights be abandoned to the public domain」・**理事ではない**: 2012-03-16 の理事会（選挙・https://opensource.org/meeting-minutes/minutes20120316）の理事の一覧にも、その日に 2012-04-01 からの理事に選ばれた 3 人にも名は無い。委員会の役はこの議事録では分からない。2026-12-03 に採掘が議事録で確かめた） | 有利な向き（B8 の gap の側）。Nelson 氏は、同じ承認済みライセンスでも人格権を認める国からの寄与を同様に扱えるのかと問題を提起した。この発言が比較するのは法域による権利の扱いであり、寄与されたコードの品質や ACD §12 の有効性を測ったものではない |

**ACD-1.4 への当て。** ACD-1.4 は §12 で人格権を放棄し、行使しない約束と同意を置く。Chestek 氏（その時の委員長）の文は、人格権を扱わないことが承認済みのほぼ全てに共通で、それを理由に 1 本だけを退けることはない、という読みに立つ —— §12 が承認の要件ではないことを、委員長の文で支える（§1.499 の同氏 2020-05-14 *"many, many licenses don't address moral rights"* と同じ線で、4 年をまたいで一貫している）。同時に、承認済みで人格権に配慮するのは EUPL だけという文は、§12 が「承認済みの一覧に足す効果」の候補であることを示す（B10 の gap の側）が、決める側がそれを価値と呼んだ文ではない。Piana 氏の文は、§12 の費用（長さ・mission creep）の側に立つ。Perens 氏と Nelson 氏の文は、扱わないことを欠けと見る側に立つ。

**逆側。** (1) Chestek 氏の文は Sado 氏の問い（Blue Oak は日本で open source か）への返事で、人格権を扱う条を置くことの是非には何も述べていない —— 「扱わなくてよい」は「扱ってはいけない」ではない。2026-06-23 の同氏の *"mission creep"*（register B8）は、置くことへの不利な文として残る。(2) Piana 氏の *"little you could do"* は、ACD の §12.2（約束と同意）が「できることは少ない」の範囲で何をしているかを問わせる —— register B8 の 2026-11-16〜17 の追記（4 法域の条文で §12.2 の足場を狭めた）と同じ線。(3) Perens 氏・Nelson 氏・Piana 氏の役は、発言の月について確かめていない（「決める側」と数えない）。(4) EUPL の配慮が何であるか（ACD の §12 と同じ形か）は、この節では当てていない。

**この節が establish しないこと。** §12 が審査で欠陥と数えられないこと、または価値と数えられること。EUPL 以外に人格権を扱う承認済みのライセンスが無いこと（Chestek 氏の *"As far as I know"* の限り）。

**反映**: B8（Chestek 氏 2024-03-13 の両側・Piana 氏 2023-11-09 の続き・Perens 氏と Nelson 氏 —— ドシエ役へ）/ errata なし。

## 1.505 誰が提出するか、承認は版ごとか —— 「通常の承認の請求の提出者は、ライセンスの steward であるべきだ」「幸いにも、OSI の承認の提出は法律家の独占ではない」（Fontana 氏 2020-04-22）、「OSI はライセンスを 1 本ずつ承認し、家族としては承認しない。だから GPL の新しい版も自動では承認されない」（Chestek 氏 2021-11-11・委員長）（B14・B1・B12・提出対象の版の材料・2026-11-27）

**方法**: §1.504 と同じ全数（決める側の通の 2010〜2023 年・人格権・steward・承継の語・ドシエに逐語の無い 90 文）のうち、steward と版の語の文の通の前後を開いた。下の 3 通はどれもドシエに逐語で無い（`appropriate standing` の会話は `READ-THREADS-2010.txt` に読了の行があり `rounds/` に在るが、文は引かれていない）。

| 発言 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| *"Lawyers fortunately do not have a monopoly on the ability to make OSI license approval submissions."* / *"https://opensource.org/approval implies that the submitter of a normal (non-legacy) license approval request should be the license steward, while submissions for legacy approval can be by an "interested licensee"."* | Richard Fontana 氏 2020-04-22（`license-discuss`「Certifying MIT-0」・**理事ではない**: 2020-04-10 の議事録（https://opensource.org/meeting-minutes/2020-04-10）の理事の一覧と欠席の届けに名は無い。委員会の役はこの議事録では分からない —— 同じ議事録の License Review Committee の項に報告者の名は無い。2026-12-03 に採掘が議事録で確かめた） | 第 1 文は有利（B1 —— 提出そのものは法律家でなくてよい）。第 2 文は B14 に当たる —— 2020 年当時の手順について steward を通常の提出者とする個人の読み。現行の公表手順は steward を推奨するが、提出者を steward に限定していない（下記） |
| *"In the normal "For Approval" case, it's the license steward who has appropriate standing."* | Fontana 氏 2020-05-15（`license-discuss`「What does "appropriate standing" in the review process mean?」） | B14 に当たる。Fontana 氏が steward に適切な資格があると述べたのは、通常の承認申請についてである。旧来ライセンスの申請資格や、第三者による事前討議までこの一文で決めることはできない |
| [*"The OSI approves licenses one by one, not as a family. So any new version of the GPL is not automatically approved, it goes through the approval process."*](rounds/2021-11-license-discuss-chestek-one-by-one-not-as-a-family-observed.txt#L32-L34) | Pamela Chestek 氏 2021-11-11（委員長・`license-discuss`「OSI as guarantor for "or later" *GPL clauses」） | 提出対象の版に当たる。承認は版ごとで、新しい版は承認を引き継がない |

**ACD への当て。** (1) **提出者**: [現行の公表手順](https://opensource.org/licenses/review-process)（新規ライセンスの提出資格・別の AI が 2026-12-01 に頁で確認したと書く・我々の写しは `rounds/2026-09-14-osi-normative-pages-snapshot.txt`（2026-11-04 に取り直し））は誰でも提出できるとし、steward を推奨しつつ、提出者が自然人であることを必須とする。steward が組織ならその代理であることが望ましいという形で、steward 本人だけの資格ではない。ACD はプロジェクトのゲート 0 によりオーナーが自分の言葉で書いて送る。この運用を一般の OSI 資格要件と混同しない。AI が自律的に提出することは自然人の要件に合わず、投稿の文面には別に B14 の moderator の通知が適用される。(2) **法律家**: 同じ人が、提出そのものは法律家の独占ではないと書いた。B1 の有利な側（提出の要件ではない）の、決める側に近い人の文である。(3) **版**: 承認が版ごとなら、ACD-1.4 が承認されても 1.5 は承認を引き継がない。`ACD-1.0.submission.md` の SUBMISSION-TARGET が提出対象を「適用している確定版」に置くこと（いまは 1.4）と、FROZEN.md の版ごとの凍結は、この読みに合う。1.5 を後で出すなら、もう 1 度の審査になる。

**逆側。** (1) Fontana 氏の 2 通は手続きの頁の読みを述べた個人の文で、「法律家の独占ではない」は提出の資格の話であって、法律家の目の無い本文が承認されうるという文ではない（§1.501 の Smith 氏 2021-02、§1.494 の 2025-12 の文は残る）。(2) Fontana 氏自身も、steward 以外の提出の例（GPLv3 系）を *"special cases"* として挙げていた。現行手順が誰でも提出できると明示する点は、例外を推測する必要がない。(3) Chestek 氏の文は GPL の *"or later"* の条についてで、ACD は upgrade の条を持たない（§16 は新しい版を出す者を決めるが、受領者を新しい版へ移さない）—— 版ごとの承認は ACD にとって不利な制約ではなく、版を重ねるたびに審査が要るという費用である。(4) 2020 年の Fontana 氏は理事ではない（2020-04-10 の議事録の理事の一覧と欠席の届けに名は無い・委員会の役はこの議事録では分からない）ので、「決める側」と数えない。

**この節が establish しないこと。** 提出が steward 以外から出されたら受け付けられないこと。1.4 の承認が 1.5 の審査を軽くしないこと（審査で前の版をどう扱うかは、この文からは分からない）。

**反映**: B14（Fontana 氏の 2020 年の読みと、現行手順の steward 推奨・自然人必須を区別。ACD のゲート 0 は別の運用）/ B1（Fontana 氏「法律家の独占ではない」・限りつき）/ B12（Chestek 氏 2021-11-11 —— 承認は版ごと）/ errata なし。

## 1.506 「献呈の部分ではなく許諾の部分だけを評価する」と言っても、受け取られ方は「公有は open source」になる —— CC0 を招く前の会話（Fogel 氏 2012-01-03）と、「OSI は個々のライセンスを評価し、外の条件を評価しない」（Villa 氏 2012-01-02）（B4 の材料・2026-11-27）

**方法**: §1.504 と同じ全数（決める側の通の 2010〜2018 年・献呈・放棄・fallback の語・ドシエに 8 語の連なりで逐語の無い 134 文）のうち、献呈と許諾の組の文の通の前後を開いた。会話は `rounds/2012-01-license-review-invite-cc0-observed.txt` と `rounds/2012-01-license-review-four-corners-moen-cc0-fallback-observed.txt` に在り、`review-readings.md` と `review-readings-6.md` が Fogel 氏の招きの問いと Moen 氏の「後半ゆえにライセンス」を読んでいるが、下の 2 文は引かれていない。register B4 は Rosen 氏 2011 の *"OSI could analyze CC0 for its license fallback terms, but not as a public domain dedication"* を持つ。

| 発言 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| *"We can talk all we want about how our position is actually more nuanced, how we're not evaluating the dedication portion only the license portion, etc. But ultimately, the takeaway will be "CC0 is open source", and to some degree "OSI is saying public domain is open source"."* | Karl Fogel 氏 2012-01-03（`license-review`「[PROPOSAL] Invite Creative Commons to submit CC0 Dedication」・**理事**: 2012-03-07 の理事会の議事録（https://opensource.org/meeting-minutes/minutes20120307）の出席者の理事の一覧に Director として名が在り、同じ議事録の License Committee の項の報告者。2012-03-16 の議事録（https://opensource.org/meeting-minutes/minutes20120316）で任期を 2014-03-31 まで再確認された —— 2012-01 にも理事だった。2026-12-03 に採掘が議事録で確かめた） | 両側。審査が許諾の部分だけを見るという B4 の読み（Rosen 氏 2011）を、同じ時期に別の人も前提にしていた（有利 —— §3 の放棄が効くかを審査が決めなくてよい）。同時に、受け取る側は献呈ごと承認されたと読む、と書いた（不利 —— ACD の §3 の放棄も、承認されれば「承認された」と読まれ、その効き方の不確かさ（B5・against #8）を OSI の名で背負わせる、と審査者が考えうる） |
| *"My tl;dr position, laid out in more detail below, is that OSI should be in the business of evaluating specific licenses, and not (to the greatest extent possible) external conditions around those licenses."* | Luis Villa 氏 2012-01-02（同じ月の「OSI, legal conditions outside the "four corners" of the license」・**理事になる前**: 2012-03-16 の議事録（https://opensource.org/meeting-minutes/minutes20120316）で 2012-04-01 からの理事に選ばれ、2012-03-07 の議事録の理事の一覧に名は無い。2026-12-03 に採掘が議事録で確かめた） | 有利（B4・against #8）。Villa 氏の提案は「可能な限り」個別のライセンス本文に評価を集中するというもの。特定の作品が実際に公有かという外部事情を切り分ける論拠にはなるが、放棄条項そのものの法域別の効力まで審査対象外と決めるものではない |

**ACD-1.4 への当て。** ACD は §3 で放棄し、§4 で独立に許諾する（§4.4）。Villa 氏の読みでは、§3 が法域で効くかは本文の外の条件で、審査は §4 を含む本文を評価すればよい —— Rosen 氏 2011 と同じ向きで、B4 の「審査するのは許諾の部分」を支える 2 人目の文になる。Fogel 氏の文は、その読みに立ったうえで、受け取られ方の費用を名指した。ACD の場合、その費用は §3 の放棄が効くかの不確かさに当たり、前文と §4.4 が「§3 が効かなくても §4 が許諾する」と書いていることが、その不確かさを本文の側で引き受ける答えになる。

**逆側。** (1) CC0 は 2012-02 に提出され、意向調査は 13 対 8 で反対、反対は全員が特許を理由に含めた（`review-precedents.md` §1.138）—— 2 部構成そのものは反対の理由にならなかったが、Fogel 氏の「受け取られ方」の懸念が帰結に効いたかは分からない。(2) 2012-01 に Fogel 氏は理事で License Committee の報告者、Villa 氏は理事になる前（2012-03-07・03-16 の議事録）—— Fogel 氏の「受け取られ方」の懸念は決める側の文として数え、Villa 氏の「外の条件を評価しない」は数えない。(3) Villa 氏の「外の条件を評価しない」は理想として述べた文で、のちの審査（2026 年の OpenMDW など）は法域の効き方を論じている（against #37）。

**この節が establish しないこと。** OSI がいま献呈の部分を審査しないこと。受け取られ方の懸念が ACD の審査で持ち出されること。

**反映**: B4（Villa 氏 2012-01-02 —— Rosen 氏 2011 と同じ向きの 2 人目・Fogel 氏 2012-01-03 —— 受け取られ方の費用の両側 —— ドシエ役へ）/ errata なし。

## 1.507 「範囲外」は正当な不承認の理由で、特許が扱ってよい主題なのは特許の行使が著作権の許諾を損なうから —— 何が open source のライセンスの主題に入るかの線（Chestek 氏 2019-07-02・委員長）（B15・B9・B10 の材料・2026-11-27）

**方法**: §1.501〜§1.506 と同じ。決める側の通の 2015〜2023 年から、範囲・使命・ソフトウェア以外の対象（データベース・フォント・文書・ハードウェア）の語と規範の語を含み、ドシエに 8 語の連なりで逐語の無い 114 文を出して、範囲の論評の通の前後を開いた。下の 2 通はどちらもドシエに逐語で無い。

| 発言 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| *"As to "where in the OSD," I disagree with your framing that every license must be approved unless we can point to a specific rule broken. "Out of scope" is a valid reason; that is one reason why the human rights licenses are rejected. Some things are just not appropriate subject matter for trying to fix in an open source license."* / *"Patents are appropriate subject matter because the exercise of patent rights impairs the copyright grant, so it is appropriate for a license to ensure that doesn't happen. But I don't see an analogy for database/data rights; I don't see how data portability affects the use of the software. You're using copyright as a mechanism to achieve a purpose different from ensuring the right to use/modify/distribute software. That's where a line can be drawn."* | Pamela Chestek 氏 2019-07-02（委員長・`license-discuss`「Data portability as an obligation under an open source license」・CAL の利用者データの条について） | 両側。不承認の理由は OSD の条に当たることに限らず、「範囲外」も理由になる、と委員長が述べた（不利 —— B15）。同時に、主題に入る線を「使う・改変する・頒布する権利を確かにすることに役立つか」に引き、特許行使が著作権の許諾を妨げ得る点を §8 に有利な比較材料とした。一方、CAL のデータ可搬義務についてはソフトウェアの利用とのつながりを問うた。この異議を、ACD がデータベース権を許諾することへの一律の反対と読む根拠はない |
| *"I share Bruce's concern that Section 2.3 is outside the scope of open source licenses."* | Chestek 氏 2019-05-01（CAL の審査・`license-review`・委員長の交代の月で、この通の時点の役は確かめていない —— 同氏の委員長の署名は 2019-05 下旬から、Fontana 氏は 2019-01-10 に自分を委員長と書いた） | 不利の型（B15）。同氏が同意したのは CAL §2.3 が範囲外ではないかという懸念である。個別条項の目的を説明する必要を示す比較例だが、当該条項を範囲外と決定した記録ではない |

**ACD-1.4 への当て。** Chestek 氏の線は「ライセンスが著作権（や他の権利）を、使う・改変する・頒布する権利を確かにする以外の目的の手段にしているか」である。ACD-1.4 は受領者に義務を課さない（§10）ので、CAL の利用者データの条のように許諾を別の目的の手段にする形を持たない。§8 の特許は委員長自身が線の内側に置いた主題で、§7 のデータベースの権利と §12 の人格権も、Work を使う・改変する・頒布する権利を、別の権利が損なわないようにする向きの条である —— 線の内側に読める（同氏の *"I don't see an analogy for database/data rights"* は、利用者のデータを渡す**義務**についての文で、Work に在るデータベースの権利を**許す**条についての文ではない）。一方、B15 の §1.3 の列（ソフトウェア以外の物）は、「範囲外」の問いが向く場所で、委員長は範囲外を OSD の条とは別の、正当な不承認の理由と述べた。register B15 の 2021 年の基準（ソフトウェアに使えるように書かれていれば審査に適する・CERN-OHL）と合わせて読む。

**逆側。** (1) 2019 年の文は CAL の利用者データの**義務**についてで、ACD のように義務を持たない献呈に当てた文ではない —— 「線の内側」は我々の当てはめで、委員長の判断ではない。(2) 「範囲外は正当な理由」は人権ライセンス（使い方を制限する条）の例で述べられ、§1.3 のようにソフトウェア以外の物へ**許す**範囲を広げる形に同じ重さで当たるかは、この文からは分からない。(3) §7 と §12 を「線の内側」と読むのは、同氏の 2026-06-23 の *"mission creep"*（register B8）と食い違いうる —— 同じ人が、別の時期に、人格権の条を範囲の外へ伸びる物と呼んでいる。

**この節が establish しないこと。** §1.3 の列が範囲外とされること。§7・§12 が範囲の内側と判断されること。

**反映**: B15（Chestek 氏 2019-07-02 の「範囲外は正当な理由」と線の引き方 —— ドシエ役へ）/ B9（§7 は利用者データの義務の型ではない、の当て・限りつき）/ errata なし。

## 1.508 ACD と同じ提出の形 —— AI の支援で起草したと開示し、法律家のレビューは無く、使用は自分の 1 リポジトリ —— を持った AI-MIT（2026-03）の Legal Review と Existing Users の欄に、決める側は何と答えたか。「新しい法の領域に踏み込むライセンスなので、法律家の意見を待った方がよいかもしれない」（Berkus 氏 2026-03-13）、「提出前の議論か、承認の提出か。後者なら必要な情報を全部出すこと」（Smith 氏 2026-03-17・委員長）（B1・B2・B14 の材料・2026-11-27）

**方法**: 2024〜2026 年の両リストの全員の通から、AI の語と法律家・起草の語を同じ文に持ち、ドシエに 8 語の連なりで逐語の無い文を出した（8 文）。AI-MIT の提出文の欄 4 と欄 5 がそのうちの 1 つで、その会話（`license-review` と `license-discuss` の 2026-03）の決める側と法律家の文を、欄 4・5 に当たる語で取り直した。`review-precedents.md` §1.45 は同じ会話の**条文への**反論（Sado 氏・Gay 氏・Berkus 氏）を読み、register B14 は Chestek 氏と Fontana 氏の「ライセンスの文が AI 生成かは効き方に関係しない」を持つ。この節は、**提出の形（欄 4・5）**への応答だけを足す。

**AI-MIT の欄（提出者の文・2026-03-12〜13）**: 欄 4 *"The license was drafted with AI assistance (Claude, Anthropic) under human direction — a fact we disclose openly as it is consistent with the license's own Transparency condition."* / *"The license has not yet been formally reviewed by a licensed attorney."* 欄 5 は *"the reference repository is the primary user"* —— 使っているのは提出者の 1 リポジトリ。ACD も同じ 3 点を開示する —— 法律家の目が無いことと使用が提出者自身のものだけであることは `ACD-1.0.submission.md` の §A が `stated without softening` と前置きした 2 行、AI が書いたことは against #5 と入口。

| 発言 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| *"You might want to wait for a lawyer opinion on this though, since this license does intend to address new legal ground."* | Josh Berkus 氏 2026-03-13（元委員長 —— 在任の表では 2026-02 まで・`license-review`） | 不利（B1）。この提出が新しい法律問題に踏み込むため、法律家の意見を待つ選択肢を示した。新規性がある案件すべてに待機を義務づける発言ではない —— ACD も機械学習・機械生成物・特許の許諾つきの献呈という新しい領域を扱う（B10 の gap を主張するほど、この理由は重くなる） |
| *"So this is interesting, but will need some iterations I think (completely aside from any requirements the attorneys have)."* | Berkus 氏 2026-03-13（同じ日・`josh.berkus@opensource.org` から） | 中立。法律家の要件とは別に、版を重ねる必要を述べた |
| *"Please clarify if you want to have a discussion on this license prior to submission, or if you are submitting it for approval. If the former, then it the will be withdrawn from the approval process. If the latter, then you'll need to provide all the information required for license approval for this license."* | McCoy Smith 氏 2026-03-17（委員長・`license-discuss`） | 有利な向き（手続き）。提出前の議論と承認の提出を分け、事前討議を選ぶなら承認手続きから外し、正式申請を選ぶなら当該版について必要情報をすべて提出するよう委員長が求めた。討議先を変えるだけで本申請が整うわけではない —— ACD は 1.0 を `license-discuss` へ出し、`license-review` へはまだ出していない。手続きの上ではこの区別の「前者」の側に居る |
| *"I therefore think that we should be extremely wary of setting licensing norms around AI-generated code, when the underlying ip rights themselves lack clarity."* | Andrew Katz 氏 2026-03-18（CERN OHL の起草に加わったと本人が書く・決める側ではない・`license-discuss`） | **当ては保留（2026-12-01（JST）訂正）**。ACD-1.4 §9.2 は権利の存否を表明しない一方、機械生成材料に権利を主張しないと言い、到達する権利が存在するか後に認められる場合の適用を定める。§9.3 も生成物の区別に許しを依存させない。「規範を置かない」ことを理由にこの警戒の外とした旧判定を取り下げる。これらの文の法的効果は別途確かめる必要があり、Katz 氏の AI-MIT への発言から ACD の評価を確定しない（`ACD-1.4-UNIQUE-READING.md` の §9.2 行） |

**ACD-1.4 への当て。** AI-MIT は提出から 7 日で撤回された（§1.45）。撤回の理由は条文への反論で、欄 4・5 の開示を理由にした決める側の文は無い —— Chestek 氏と Fontana 氏は、ライセンスの文が AI 生成かは効き方に関係しないと書いた（B14）。一方、欄 4 の「法律家のレビューは無い」には、元委員長が「新しい法の領域だから法律家の意見を待て」と答え、佐渡氏も「承認を議論する前に法的レビューを」と書いた（§1.45）。**同じ形の提出が受けた応答は、AI の起草には向かず、法律家の目の無さに向いた** —— B1 が B14 より重い、という register の順と同じ向きである。

**逆側。** (1) AI-MIT は提出の翌週に撤回されたので、欄 4・5 が審査でどう量られたかは最後まで出ていない。(2) Berkus 氏の文は *"might want to"* の勧めで、要件ではない。2026-03 は委員長でない（在任の表）。(3) Smith 氏の文は、AI-MIT が両リストへ同時に送ったことへの手続きの整理で、ACD の `license-discuss` の投稿が審査の代わりになるとは言っていない —— 承認の手続きはまだ始まっていない（CLAUDE.md の凍結の段・against #13）。(4) Katz 氏は決める側ではない。(5) 提出の形が同じでも、本文は違う（§1.45 の 3 つの反論は ACD の本文では発火しない）—— 形の比較は、審査の帰結の予測にはならない。

**この節が establish しないこと。** AI の起草の開示が審査で問われないこと。法律家の目が無いことが撤回や不承認の理由になること。

**反映**: B1（Berkus 氏 2026-03-13「新しい法の領域だから法律家の意見を待て」—— 同じ形の提出への応答・ドシエ役へ）/ B14（同じ形の提出で、決める側の応答は AI の起草には向かなかった・限りつき）/ against #13（Smith 氏 2026-03-17 —— 議論と提出の区別）/ errata なし。

## 1.509 採用実績と先例を持つ提出も、72 日のあいだ決める側の返事を得ていない —— PSF-2.0（2026-09-09 提出・2026-11-20 に提出者が「進めるために何かできることは」と催促）（against #117・#29・B2 の材料・2026-11-29）

**方法**: 2026-11 の両リストの写し（`~/osi-archive-cache`・2026-11-29 08:13 JST の取得）の通を全部読んだ（`license-discuss` 3 通・`license-review` 1 通）。`license-review` の 1 通は `rounds/2026-11-license-review-psf-2-0-no-feedback-reminder-observed.txt` に無改変で置いた。その 1 通が、`review-precedents.md` §1.66 が「同じ日に正反対の形の提出」として読んだ PSF-2.0 の続きだった。9〜11 月の写しで件名に PSF-2.0 を持つ通を全部数えた。

**数えたもの（9〜11 月・件名に PSF-2.0 を持つ通・両リスト）**: 5 通。2026-09-09 の提出（Max Mehl 氏・"Submission: PSF-2.0"）、"Python licenses: Python-2.0.1, PSF-2.0, CNRI-Python-GPL-Compatible" の 3 通 —— Nico Rikken 氏 2026-09-27（[*"Regarding PSF-2.0, yes I'd very much like to have that reviewed. Especially given that it is used stand-alone in the popular Matplot lib project."*](rounds/2026-09-28-license-review-python-licenses-followup-observed.txt#L61-L63)）、Mehl 氏 2026-09-28（[*"For PSF-2.0, I have filed a submission for review a few weeks ago, with no replies so far"*](rounds/2026-09-28-license-review-python-licenses-followup-observed.txt#L26-L26)）、OSI の Nick Vidal 氏 2026-09-28（Python-2.0.1 の頁の SPDX 識別子の誤りを直したという返事で、PSF-2.0 の審査には触れない）—— と、2026-11-20 の Mehl 氏の催促。**PSF-2.0 の審査について委員長・委員・理事が書いた通は 0**（この 3 通は `rounds/2026-09-28-license-review-python-licenses-followup-observed.txt` に在る）。

| 発言 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| [*"There has not been any feedback on the license submission of PSF-2.0 so far, see the post below."*](rounds/2026-11-license-review-psf-2-0-no-feedback-reminder-observed.txt#L21-L21) / [*"Is there anything the community can do to facilitate the process?"*](rounds/2026-11-license-review-psf-2-0-no-feedback-reminder-observed.txt#L23-L23) | Max Mehl 氏 2026-11-20（提出者・DB Systel の署名・決める側ではない・`license-review`） | 両側。§1.66 が「道 B（既に使われていること）」と呼んだ型の提出 —— 数十年使われ、既承認の Python-2.0.1 の構成要素で、採用 3 件を挙げる —— でも、72 日のあいだ決める側の返事が無かった |
| [*"PSF currently lacks the resources to go through this process and would be happy if I would do this"*](rounds/2026-11-license-review-psf-2-0-no-feedback-reminder-observed.txt#L59-L59)（2026-09-09 の提出の文） | Mehl 氏 2026-09-09 | §1.505 に当たる。steward（PSF）でない自然人が steward の了解を得て出した提出。現行手順は誰でも提出でき、steward を推奨するとしている |

**ACD への当て。** (1) **沈黙の読み（against #117）**: #117 は「我々の下位類型では沈黙の基準率が慰めにならない」と書いた。PSF-2.0 は我々と正反対の下位類型（採用・先例・経験のある提出者）で、それでも `license-review` で 72 日返事が無い。沈黙は ACD の弱点だけに特有のものではない、と読める側の材料である。(2) **審査の容量（against #29）**: この記録が直接示すのは、採用実績と既承認の組合せ本文への採用歴がある提出でも、公開の返信をすぐ得られるとは限らないことだけである。人手不足、審査の容易さ、承認への近さはこの 1 件からは測れない。ACD の長さ（B3）や新しさ（B10）の負担は別に説明し、この無返信をその原因や容量の証明にしない。(3) **B2**: 採用実績があっても早い返信は保証されなかった。

**逆側。** (1) 返事が無い理由はこの写しには無い（委員会の内部で扱われている、理事会の議題を待っている、などはどれも推測）。(2) Rikken 氏 2026-09-27 は別の通にするべきかを問うたが、Mehl 氏は翌日に、PSF-2.0 は既に別に提出したと [09-09 の投稿](https://lists.opensource.org/pipermail/license-review_lists.opensource.org/2026-September/006255.html) を示している（保存原通 `2026-09-28-license-review-python-licenses-followup-observed.txt`）。複数ライセンスを束ねた件名だけから、PSF-2.0 の手続きが止まった理由とも読めない。(3) 1 件の観測で、審査の待ち時間の傾向は読めない（§1.66 の「1 件の同時代例から傾向を読まない」）。(4) 2026-11 の写しは 11-29 の取得までで、その後の返事は数えていない。(5) against #117 が基準率を測ったのは `license-discuss` で、PSF-2.0 が出されたのは `license-review` —— 別のリストの観測を #117 の下位類型に重ねて読んでいる（7f が反映の段で気づいた限り・2026-11-29 に追記）。

**この節が establish しないこと。** PSF-2.0 が承認されない、または遅れて承認されること。ACD の提出が同じ時間待たされること。

**反映**: against #117（沈黙は下位類型に特有でない側の材料・限りつき —— ドシエ役へ）/ against #29（公開の無返信の観測・容量や理由の証明ではない）/ B2（採用実績は早い返信の保証ではない）/ errata なし。

## 1.510 「ソフトウェアの自由を与えるか」をどう具体的に判定するか —— OpenMDW の審査で、元委員長が OSD に欠けている物として「自由を与えること」を要件に挙げ（Chestek 氏 2026-08-30）、委員長が「書く人はその試験を満たすために何を書けばよいか分からない」と返した（Smith 氏 2026-08-30）。同じ審査で、学習の適法性が定まるまで学習に触れる問いを先送りする案（Chestek 氏 2026-08-29）（B10・B15・提出の主張の材料・2026-11-29）

**方法**: 2026 年の決める側の通（`acd-compact/6c-mining/dec.json`）から、提出・承認・献呈・特許・法律家などの語を含み、ドシエに 8 語の連なりで逐語の無い文を人ごとに数え（223 文）、ACD の主題の語（献呈・放棄・特許の許諾・モデル・学習・出力）を持つ文の通の前後をアーカイブの写しで開いた。下の 3 通は `license-review` 2026-08 の OpenMDW の審査の通で、ドシエは同じ審査を §1.496（終了の条）と against-2 #266 で読んでいるが、これらの文は引いていない（Chestek 氏 08-30 の通は `rounds/` の写しに在るが、ドシエの md に逐語で無い）。Smith 氏 08-30 の通は Chestek 氏の通を `>` で引いた後に本人の文が続く形で、下の表の Smith 氏の文は引用の外の本人の文であることを写しで確かめた。

| 発言 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| *"My premise is that the everyone benefits from a software commons, so, does the license encourage or discourage sharing? "Software freedom" is the ability to do anything you want with the software. A few conditions/impairments are allowed because they indirectly encourage the growth of the software commons"* / *"This, I think, is the piece that's missing from the OSD. We've seen the OSD gamed when it has been formally met but it is nevertheless clear that the license is designed to give one entity superior rights in the software or has mechanisms that will discourage the use of the software. "Providing software freedom" as a requirement is a check on that."* | Pamela Chestek 氏 2026-08-30（委員・元委員長・OpenMDW の審査・`license-review`） | 両側。OSD の条への形式的な適合だけでは拾えない、一者の優位や使用を妨げる仕組みを評価する考え方を述べた。ソフトウェアの自由を確保することと構造的な優遇を認めないことは、公表手順にも既に在る（下の当てはめ）。ACD が利用条件を課さない点（1.4 §10）は利用者の自由の側に有利である。同氏は共有を促す利益があれば一部の条件も認め得るとしており、条件の少なさだけで共有への効果の優劣は決まらない。だが同じ試験は、ACD が持つ一者だけの例外 —— §16.4 の Steward の名の例外（#179）—— を「一者を優位に置く」かで問いうる（不利） |
| *"How does one who is trying to write a license ever know what to say or not say in their license to satisfy this test? At least the OSD (and to a certain extent, the FSD) articulate tests against which one can measure the text and the rights and obligations of a particular license."* / *"I think end the end, OSI has arrived at the position, via the OSD, that neither are correct and both models make the ecosystem better off."* | McCoy Smith 氏 2026-08-30（委員長・同じ審査・Chestek 氏の通への返事） | 有利（提出の主張の形）。委員長は、起草者が本文の権利・義務を測れる試験の必要を問うた。ACD の条ごとの照合（`submission-osd.md`）は説明の材料になるが、この返事は公表されたソフトウェアの自由の基準を撤回する文ではない |
| *"Given the amount of controversy over the copyright trigger, I suggest, as Mike offered, that we instead consider the OpenMDW-1.0 license for approval and defer question (1) to a later time when the lawfulness of using copyrighted works for training is more settled."* | Chestek 氏 2026-08-29（同じ審査） | 両側（B15・§6）。著作権をめぐる終了条件が争われた際、Chestek 氏は OpenMDW-1.0 を承認の検討対象とし、学習の適法性に関係する問いを後に回す案を示した。審査全体の延期や 1.0 の承認を決めた発言ではない。ACD の §6 は学習を許すだけで、学習の適法性を前提にした条件を持たないので、先送りされる型の問いを立てない（有利）。だが §1.3 がモデル・データまで覆うこと自体が、審査者に「定まっていない領域の物」と読まれうる（不利・B15） |

**ACD-1.4 への当て。** 2026-08 の往復は、ソフトウェアの自由をどう具体的に判定できる形にするかについての意見の違いとして読む。[現行の公表手順](https://opensource.org/licenses/review-process) は、ソフトウェアの自由の確保を目的に掲げ、個別の OSD 条や追加基準を特定できない場合でも、自由を確保しないとの合意が不承認の理由になりうると説明する。新規基準 2 は licensor の構造的な優遇も扱う（別の AI が 2026-12-01 に頁で確認したと書く・我々の写しは `rounds/2026-09-14-osi-normative-pages-snapshot.txt`（2026-11-04 に取り直し）・`review-rules.md` §1.70）。したがって条ごとの照合だけで審査が完結するとはしない。ACD の無条件の許諾は材料の一つで、許諾の射程や Steward の名の例外（§16.4・#179）も同じ公表手順の下で評価する。我々の読みでは、ACD の §6 は学習の適法性を決めずに許すので、審査者が先送りしたい問い（学習に著作権の引き金を付けるか）を持ち込まない。

**逆側。** (1) どちらの文も OpenMDW（モデルの重みの許諾と終了の条）についてで、ACD についての文ではない。(2) Chestek 氏の説明や個別条項への当て方は 1 人の委員の見解で、委員会や理事会の結論ではない。一方、ソフトウェアの自由を確保するという公表基準の存在まで個人の提案に縮めない。Smith 氏の返事も、判定できる書き方への問いであり、その公表基準を退けたとは書いていない。(3) Steward の名の例外が「一者を優位に置く」かは、本文の名前の規律（文書としての扱い・1.4 §16.6）に限られることで答えうるが、それは我々の読みで、審査者が同じに読むかは分からない。(4) Chestek 氏 08-29 の先送りは OpenMDW の 1.1 の終了の引き金についての提案で、§1.3 の列を先送りの対象にした文ではない。

**この節が establish しないこと。** 公表基準を ACD の各条へどう当てるかについて、委員会や理事会の合意があること。§16.4 が審査で問題にされること。

**反映**: B10（Chestek 氏 2026-08-30 の「自由を与えるか」の試験 —— 条件を置かない ACD に有利・§16.4 が入口の逆側）/ B15（Chestek 氏 2026-08-29 の学習の問いの先送り・両側）/ 入口（Smith 氏 2026-08-30 —— 判定できる説明を求める問い・公表基準の撤回とは読まない —— ドシエ役へ）/ errata なし。

§1.510 でこの文書は終わり、節 1.511 からは `ACD-1.0.review-readings-8.md` に続く（2026-11-29・この文書は 210,560 B で、readings-6 を分けた BYTE-BUDGET の上限 200,000 B を既に越えていた —— 行数（800 行・Check 454）で気づいた。この文書の既存の節は動かしていない）。
