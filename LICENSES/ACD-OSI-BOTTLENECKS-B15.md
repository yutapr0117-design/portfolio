---
file: LICENSES/ACD-OSI-BOTTLENECKS-B15.md
audience: 次のセッションの実装者（一次読者）/ OSI license-review participants / 監査人
last-updated: 2026-12-30
reachable-via: ACD-OSI-BOTTLENECKS-EXTERNAL.md
canonical-ref: LICENSES/ACD-OSI-BOTTLENECKS.md (索引・分類・集計はあちらが canonical) / LICENSES/ACD-OSI-BOTTLENECKS-EXTERNAL.md (切り出し元・他の外部依存の項目)
---

# OSI Approval Bottleneck Register —— B15（主題適格）

`ACD-OSI-BOTTLENECKS-EXTERNAL.md` が byte の advisory（140,000）の手前（138,720 バイト）になり、B15 がそのうち 98 行を占め、いま最も足している節だったので、
2026-12-23 に B15 を丸ごとこの file へ移した（B10 を 2026-11-15 に、B3 と B8 を 2026-11-30 に移したのと同じ形）。本文は移す前と 1 字も変えていない。B15 の追記はここへ書く。
B15 の行（日本語の索引の表と、審査者向けの英語の索引）は `ACD-OSI-BOTTLENECKS.md` に残る。

## B15 —— 主題適格。**本文では解けない。範囲を縮めれば非コード資産を失う**（2026-09-25 新設）

**なぜ新設したか。** B1〜B14 のどれも、**「この instrument はそもそも OSI が扱う種類のものか」**
を扱っていなかった。**我々の時代でいちばん近い不承認が、まさにその理由で出ている**と
分かったので足した（`against.md` #237・一次資料は
`rounds/2023-02-license-review-mulanowl-open-works-observed-*.txt`）。

**事実。** 2023-09-15、理事会は Mulan Open Works Licenses 4 本を不承認とした。
委員会の勧告文は **OSD 違反を 1 つも挙げていない** ——
*"Resolved that it is the opinion of the OSI that the licenses, **as open culture licenses,
are not appropriate for OSI approval**."* 理由として引かれたのは、そのライセンス自身が
定義した対象の列挙（*"intellectual achievement protected by copyright law"* の例示で、*"including but not limited to"* に続く）*"a written work, a musical work, a fine art work, an architecture work,
a photographic work, **an audiovisual work**, a graphic work, and a model work"* であり、
結論は *"open culture licenses are outside the purview of the Open Source Initiative."*

**ACD-1.0 §1.2 の列挙は "audiovisual material" を含む。**

**境界は、委員会の勧告より前に、委員長がリストで述べている（委員会の決定文ではなく、同じ通で異論の有無を尋ねている）。** Chestek 氏 2023-08-10 —— *"Sometimes an OSI license will
**cross over into data or hardware when tied to software**, but not a license altogether
unrelated to software."*

**なぜ「高」であって「最高」ではないか。** Mulan の定義には**ソフトウェアが 1 語も無い**（ただし列挙は例示で、ソフトウェアを除いてはいない。提出者も *"can be used for software (but not suggested)"* と書いた）のに対し、
§1.2（1.0 の番号・1.4 では §1.3）は source code / object code から始まり、PREAMBLE の第 1 文は *"Software and the works that
surround it"* で、適用先はソフトウェアのリポジトリである。**上の carve-out は ACD の形を
そのまま述べている。**

**なぜ我々には解けないか（2 つ）。**

1. **本文は凍結中**なので、この増分で打てた手は「先に言う」ことだけだった
   （`submission.md` §B.0 に 94 語・`submission-reference.md` §3d に全文）。
2. **語を落としても範囲は変わらず、範囲を縮めれば非コード資産を失う。** *(2026-11-04 訂正: 旧文は *"audiovisual material"* を
   落とすと定義から外れると述べたが、列挙は例示（§15.5）で範囲は変わらない。`CLARITY-TRIAL.md` の A1 が正しい。)*
   範囲が縮むのはソフトウェアに限る案（A2）だけで、§8.4 + §8.2 の組み合わせはソフトウェアの Work について残るが、
   データセット・モデルを Work にできなくなる。**A1 は疑義を見えにくくするだけなので採らない**（`gap-measurements.md` §1.134）。
   **本文で B15 を解く手は無く、判断は OSI に残る。** **⚠ 2026-11-07: ただし基準は委員会が述べていた。** CERN-OHL の理由書（2021）*"they are written such that they can be used for software, so they are appropriate for the OSI's review"*。ソフトウェアが主な用途でなくてよいと明記している。ACD はこの基準に本文で答え、Mulan の不承認とも矛盾しない。事務局長の 2024 年の文はさらに新しい（*"non-software artifacts like datasets, documentation, and model parameters"*・§2g）が、AI 向けの文書の承認を求められそうだという見込みと、この group が審査すべきかの問いで、基準の言明ではない。逆側（§1.2 は CERN より広い・2023 より前の文・Fontana 氏）は `board-decisions.md` §2e に在る。

**この節が establish しないこと。** *"cross over into data ... when tied to software"* が
ACD を含むというのは**我々の読みであって委員会の判断ではない**。
**危険は構造ではなく読まれ方にある** —— §1.2 を単独で読む審査者にとって、この列挙は
不承認になった定義と見分けがつかない。**その結論を、この節は防がない。**

**逆側 —— そして 2026-09-25 に、もう 1 つ実物が出た。** **OSI はフォントのライセンスを承認している**
（IPA Font License v1.0・2009・`review-precedents.md` §1.110）。主題は source code でも object code
でもなく**書体**である。同じスレッドで John Cowan 氏は、米国の著作権での扱いをこう書いた（*IANAL* と断った返信で、OSI の審査範囲や承認の理由を述べた文ではない）——
*"In the U.S., the appearance of a font is what is not copyrightable ... **A vector font, however,
is considered program code and therefore copyrightable**."*
**ここから、線は「コードか否か」ではなく「プログラムとして扱えるか / ソフトウェアに結びついているか」に
在ると読む余地がある** ——Chestek 氏の *"tied to software"* と並べた我々の読みで、Cowan 氏が審査範囲の線を述べたのではない。
**⚠ ただし線の位置は分からないままで、§1.2 が名指しする "audiovisual material" は、
フォントより Mulan の列挙に近い語である。**

**⚠ 逆側の逆側（2026-09-27 に、同じ次元を新しい一次資料へ当て直して出た）。**
**フォントの先例のうち SIL Open Font License（OFL）は、承認が誤りだったと名指しで言われている。** Richard Fontana 氏は
2026-09-11 の OpenMDW スレッドで、Sado 氏が OFL を「ソフトウェアでない素材の
ために設計されたライセンスを OSI が承認した例」として挙げたのに対し、
*"I would assert that this license (while possibly acceptable in the scheme of things for quasi-open fonts, given the sad history surrounding that topic) was **wrongly approved** by the OSI, because of its "Sun RPC" clause"* と述べ、
**17 年前の承認で *"a small undocumented part"*（Michael Tiemann 氏に推進を勧めたこと）を担ったことを謝罪している**
（`rounds/2026-09-14-license-review-openmdw-thread-observed.txt` / `review-doctrine.md` §1.125 (c)）。
**ただし同氏が挙げた理由は、フォント単体の販売を禁じる条項で、素材の種類ではない。** 上の IPA Font License にも触れていない。
**軽くなるのは OFL を良い承認の先例として引くことで、主題の範囲についての先例が否定されたわけではない。**
**しかも同じ 1 通が、素材の種類で線を引いている** —— OSAID を引いて
*"the OSI contemplates that things other than OSI-approved licenses might be suitable for
**model parameters**, but **that does not apply to code or model architecture materials**"*。
**パラメータ側については「そもそも OSI 承認ライセンスの仕事ではないかもしれない」と読まれる余地がある（これは我々の読みである）。**
**⚠ ただし引いた文は OSAID のチェックリストについてのもので、同氏は同じ通で** *"the OSAID is completely irrelevant here"* **と書き、**
OpenMDW は通常の OSI 承認ライセンスの候補として提出されているので、*"The OSI must consider how a submitted license will operate when applied to ordinary software"* と続けている。

**逆側（3）—— 2026-11-03 の再検証で足した 2 つ。** (a) **汎用の承認済みライセンスが data を対象に含む** —— UPL-1.0 は *"this software, associated documentation and/or data (collectively the "Software")"* と定義する（`gap-census.md`）。**⚠ ただし *associated* はソフトウェアに付随する data で、Chestek 氏の *"tied to software"* と同じ線に乗る** —— データセットや音声映像の単体には届かない。(b) **Fontana 氏は 2026-04-06 に、AI エージェントの skills のライセンスについての問いに答えて、オープンソースのライセンスは *"extensively used for non-software material in open source project repositories"* であり、そうした素材に付けることは *"completely appropriate for association with such material if they are copyrightable"* だと述べ、著作物性が比較的疑わしい場合にも適切だという見方に傾きつつあるとも書いている**（`against.md` #211・gap 3 の文脈で記録済み）。**⚠ 個人の見解で委員会の立場ではなく、同じ人が OFL を *"wrongly approved"* と述べている**（上。ただし理由は素材の種類ではなく、単体での販売を禁じる *"Sun RPC" clause* である）。この 2 つから、同氏が素材の種類で線を引いているとは読み取れない。2026-04-06 の文が使用の実態として挙げているのは、オープンソースのプロジェクトのリポジトリに在る素材である。**どちらも §1.2 の列挙が単独で読まれる危険（上）を消さない。**

**2026-11-03 再検証の結論（B15）**: 対象の広さそのものは、OSD 1〜10 のどの条にも抵触する作用を持たない（25 が条ごとに当てた。§16 の名称の制約は文書についてのもので OSD 4 も名称の変更要求を許す / §11.4 の個人情報・肖像は法の制約でライセンスの条件ではない）。1.4 で §1.3 にパラメータを足したことは `ACD-1.4-CHANGELIST.md` の §1.3 行が逆側つきで記録している。**残余は OSI の主題判断（purview）だけで、新規欠陥なし。** **2026-11-04 追記**: 上の「1.4 で §1.3 にパラメータを足したこと」は、§9.1 の同じ形の例示とあわせて 1.4 草案から戻した（A1′+・`ACD-1.4-CLARITY-TRIAL.md` §7）。OSI の主題の判断は本文が名指す対象を読んでいた（Mulan の理由書は定義文を引用した）ので価値は信号の側にあり、**範囲・B10 は変わらず、B15 の実質（定義が software-specific でない・*audiovisual*）は 1.0 から残る**。

**逆側（2）。** 有利な読みも 1 つある —— **不承認の理由が OSD 違反ではなかった**ということは、
**主題が近いと判定されれば OSD 側の審査に進む**ということでもある（別の、後の記録である 2025-07-18 の議事録で、
理事会は否決を *"only if it violates the OSD"* に狭めている・§B2 節。**2026-12-27 追記**: その後の却下には、この狭さどおりでないものがある —— 2026-02-20 は適合を判定できない曖昧さ、2026-09-24 は起草の質と応答の形が理由だった・`ACD-1.0.board-decisions.md` §2・§4a）。
**ただしそれは「否決されにくい」であって「承認される」ではない** ——
**"not approved" のまま留め置かれる第 3 の帰結**がこの instrument にも開いている。

**2026-11-15 に足した —— 範囲の論点の 2001 年の記録（`review-readings-3.md` §1.305）。** これより古く、より不利な文も在る: Russell Nelson 氏 2000-02-23（`license-discuss`・ゲームの規則のライセンスについて）*"We (OSI) have intentionally decided to limit our certification to software."*。 Russell Nelson 氏 2001-10-03 *"OSI certifies software, not documentation, as open source. There are various documentation licenses out there. We're not decided on whether we want to certify documentation."* と、Lawrence Rosen 氏 2001-09-26 *"OSI *certifies* software. OSI *approves* licenses. This is a legally significant distinction."*。ライセンスを承認しソフトウェアを認証する、という区別は、上の CERN-OHL の理由書（2021）の「ソフトウェアに使えるように書かれている」と同じ線の 20 年前の形である。**逆側**: 2001 年は「決めていない」で、受け入れるとは書いていない。同じ会話で Nelson 氏は、ソースから機械的に作られた物には別の定義が要るかもしれないと書いた（モデルに近い問い）。

**2026-11-15 に足した —— Chestek 氏は CERN OHL の審査で、それを「ソフトウェアだけのライセンス」として通読して確かめたと書いた（本人の 1 件についての記述で、委員会の手順だとは述べていない・模擬委員会・portfolio-30）。** Pamela Chestek 氏 2023-08-15（`license-review`・法律事務所の署名）*"IIRC, the CERN OHLs were written specifically with software in mind, so that one license could be applied to the combination product of hardware and software."*、*"On my review, I walked through it as only a software license to make sure it didn't have any unintended consequences when applied that way."* 同氏は 2024-10-05（`license-discuss` の事前の議論・本人が *"in my personal capacity"* と署名）にも *"The licenses include "services," but open source licenses are for software, not for services. There also appear to be other areas covered that are inappropriate for a software-only license, such as personal information."* と書いた。**同じ通読を 1.4 草案に当てた（2026-11-15）。** ソフトウェアだけに当てると、§6（計算的利用）はコードを学習に使う場面で働き、§7（データベース権）は多くの場合に空振りし、どちらも受け手に何も課さない。§8.4 の「Work が教える機能」の非対称（文書だけを読んで人が実装した場合と、モデルに書かせた場合で特許の許諾の及び方が違う）は `gap-measurements.md` の表と `faq.md` A32 が扱い済みである。§1.5 と §11.4 は、データ保護・プライバシー・人格権・個人データに名前で触れるが、どれも「及ばない」と述べる限界の文である。**逆側**: 同氏が 2024 年に「ソフトウェアだけのライセンスにふさわしくない」とした「個人情報」の語は、限界の文としてであれ ACD の本文に在る。限界の文が、範囲の広さの印として読まれる危険は残る。この通読は我々自身のもので、委員会の通読ではない。

**2026-11-15 に足した —— 我々が配っている Agent Skills も、この範囲の問いの中に在る（`reviewer-positions.md` §1.55・古い節の反映を表に揃える作業で見つけた）。** Richard Fontana 氏 2026-04-06（`license-discuss`）は、AI 支援への指示の集まりについて *"Instructions" can be copyrightable works.* と書いた（reviewer-positions §1.55 の引用）。このリポジトリは ACD をソース・文書・データ・メディア・`.well-known/` の Agent Skills の全体に当てている。§2.7 が許諾の範囲を Dedicator が持つ権利に閉じているので、スキルが著作物でなくても許諾は害にならない。**逆側**: ソフトウェアでない物に当てている実例が、提出者自身のリポジトリだということは、B15 の問い（ソフトウェアのライセンスか）を審査者に最初に見せる。

**2026-11-15 に足した —— ソフトウェアとデータと文書を 1 つの道具で覆う需要は、CC0 の審査で利用者の側から述べられた（`review-readings.md` §1.169・portfolio-2f）。** Carl Boettiger 氏 2012-02-22 *"There are often not sharp divisions between software, code snippets and scripts, documentation, data files, figures, etc in scientific work"*、Kuno Woudt 氏 2012-02-24 *"Most free software, open source and free culture licenses do not consider database rights."* ACD の §1.3 の列挙と §7 は同じ需要に当たる。**逆側**: どちらも個人の発言で、CC0 は承認されずに取り下げられた —— この需要は承認の帰結を変えなかった。

**2026-11-16 に足した —— 採られなかった読み: ソフトウェアにも同じく使えるなら承認しない理由は無い（`review-readings-2.md` §1.257・portfolio-2f）。** McCoy Smith 氏 2023-08-15（`license-review`・Mulan Open Works License）[*"absent that I see no reason why it shouldn't be approved if it could be used with software equally with content."*](rounds/2004-to-2026-license-lists-rule-census-cited-observed-1of6.txt#L701-L701) ACD の §1.3 はソースとデータと文書を同じ Work として扱い、どれにも同じ条で使えるので、この読みにそのまま当たる。**逆側（重い）**: 1 か月後に理事会はその Mulan のライセンスを *"as open culture licenses"* を理由に不承認とした（against #237）—— この読みは決める側に採られなかった。同じ会話で Josh Berkus 氏 2023-08-11 *"I'm not ready to take on OSI developing a process and criteria for approving content licenses this year"* —— 内容を覆うライセンスの基準は、その時点で無かった。Smith 氏の 2023 年の役はドシエの名簿の一次資料に無いので、名前だけで書く。

**2026-11-16 に足した —— AI の領域には一般化に使える実践が無い（事務局長 2024）と、非ソフトウェアの文書を別に並べる案（`review-readings-2.md` §1.260・portfolio-2f）。** Stefano Maffulli 氏（事務局長）2024-09-12（`license-review`・"Adapting the license-review process to AI"）[*"the OSD looks easy to interpret today only because it's 26 years old. Also, when it came out there were hundreds of software packages already using its principles."*](rounds/2024-09-license-review-ai-process-maffulli-no-practice-observed.txt#L39-L41)（この文が比べたのは OSD の登場時に既に在った広く使われる実践の蓄積で、次の段で AI にはそれが無いと続ける）、同じ通で AI には一般化に使える例が無いと続ける。同じ会話で Josh Berkus 氏 2024-09-09 *"Finally, I think we'll want to list approved documents which are not software licenses separately on the website from the software licenses."* **ACD への当たり方**: §6 と §8.4 のモデルと出力への伸びは、審査者が比べる先例の無い所に在る —— B10 の新しさの根拠にもなり、比べる物差しが無いという不利にもなる。Berkus 氏の案の下では、ソフトウェアとそれ以外を 1 つの本文で覆う ACD がどちらの一覧に入るかが問われうる。**逆側**: Maffulli 氏の通は OSAID の文脈で、ライセンスの審査の基準を述べたものではない。Berkus 氏の案と同じ向きの文は、上の Maffulli 氏の通の終わりのまとめにも在る: [*"Seems quite clear that the list of approved documents which are not software licenses will need to be hosted separately on opensource.org"*](rounds/2024-09-license-review-ai-process-maffulli-no-practice-observed.txt#L109-L111)（誰の案かは書いていない）。ただしこれは会話のまとめの文で、決定や実施の記録は見ていない。

### 2026-12-22 —— B15 に足した材料（§1.569・§1.570・register の行から移した）

**2026-12-22（`review-readings-11.md` §1.569・採掘・両側）**: Smith 氏 2026-08-28（OpenMDW-1.1・リストの通・役の出所は `ACD-1.0.reviewer-positions.md` §1.60 の補い）は、AI のためのライセンスを OSD と OSAID の両方で評価すると書いた（[*"For AI licenses, OSI doesn't have looser or stricter standards; they are evaluated against both OSD"*](rounds/2026-08-license-review-openmdw-smith-ai-licenses-osd-and-osaid-observed.txt#L69-L74) … [*"as with any license, and the OSAID"*](rounds/2026-08-license-review-openmdw-smith-ai-licenses-osd-and-osaid-observed.txt#L69-L74) … [*"which is applicable to licenses designed to be used on AI. Beyond that, the evaluation is the same."*](rounds/2026-08-license-review-openmdw-smith-ai-licenses-osd-and-osaid-observed.txt#L69-L74)）。ACD は Work に data を含み、通知が機械学習を名指すので、主題の問い（B15）に OSAID の物差しも加わりうる。**逆側**: 通は公式の手順の文ではなく、どれを AI 向けと数えるかを定めていない。理事会の議事録 2025-07-18 は OSAID への適合とかかわりなく OSD でも審査できると書く。ACD の条件の側は OSAID の 4 つの自由と食い違わない（`dig-2026-09.md` §1.95）。

**2026-12-22（`review-readings-11.md` §1.570・採掘・両側）**: OSAID に触れる決める側の通を全数で読んだ（22 通と、語を広げた 11 通）。**(1) OSAID を審査に当てると書いた人は 2 人になる**: 2024-09-10 の Chestek 氏（署名 *"Chair, License Committee"*）は [*"The review will be to make sure that the user will have all the rights guaranteed by the OSAID for whatever components, or systems, the legal terms might be applied to."*](rounds/2024-09-license-review-ai-process-chestek-review-assures-osaid-rights-observed.txt#L43-L45) と書き、2026-08-28 の Smith 氏（役の出所は `ACD-1.0.reviewer-positions.md` §1.60 の補い）は OSD と OSAID の両方で評価すると書いた（§1.569）。2 つは別の言明で、OSAID の権利を確かめると書いたのは Chestek 氏だけである。2025-02-24 には Piana 氏が本人の立場で（署名 *"in his own capacity"*）、MGB 1.0 の 1 つの条を（この時の提出の文は *"permissive open-source software license"* と名乗り、AI には触れていない）[*"I don't believe Section 7 could withstand the scrutiny of OSD or OSAID"*](rounds/2025-02-license-review-mgb-piana-osd-or-osaid-scrutiny-observed.txt#L22-L22) と両方に当てた。**逆側**: Chestek 氏は同じ段落の頭に *"as I see it, and I may be completely wrong"* と書いた。事務局長は同じ日に、システムの適合は公式には審査しないと書いた（`ACD-1.0.board-decisions.md` §2g の補い）。Piana 氏の文は、どちらで落ちるかを分けていない。どれも提出の手順の文ではない。**(2) 区分**: 理事の Berkus 氏（署名 *"OSI Board Member"*）は 2025-06-30 の状況報告で [*"Standard Licenses in Discussion:"*](rounds/2025-07-license-review-evaluation-status-berkus-osai-licenses-category-observed.txt#L28-L28) と [*"OSAI Licenses in Discussion:"*](rounds/2025-07-license-review-evaluation-status-berkus-osai-licenses-category-observed.txt#L32-L32) を分け、ModelGo の 3 本を後者に並べた。**不利の側**: ACD は data を Work に含め、通知で機械学習と TDM を名指すので、後者に置かれうる。そこでは (1) の当て方が当たりうる。**逆側**: 1 通の状況報告で、区分の定義も区分ごとの基準も書いていない。ACD がどちらに入るかは、提出の文がどう名乗るかと委員会の読みによる。**(3) 種類として広い**: Fontana 氏は 2026-08-29（OpenMDW-1.1 の審査）に、*Model Materials* の語について [*"it's designed to sweep in a categorically broad set of items, in a way that I don't think is true of conventional open source licenses."*](rounds/2026-08-license-review-openmdw-fontana-model-materials-categorically-broad-observed.txt#L61-L63) と書いた。**不利の側**: 1.4 の 1.3 の *Work* も、媒体と形を問わず、source code・data・audiovisual material と、それらの集まりを並べる。同じ型の広さである。**逆側**: Fontana 氏が困ると書いたのは、終了の条がどこまで届くかである（[*"will make it difficult to understand the reach of the termination"*](rounds/2026-08-license-review-openmdw-fontana-model-materials-categorically-broad-observed.txt#L54-L54)）。1.4 は 10.4 で終了の条を持たないので、その問いは立たない。広さが効くのは、許諾がどこまで届くかの側だけである。

### 2026-12-23 —— B15 に足した材料（§1.587・採掘・両側）

AI の許諾を通常の審査で見るかについて、事務局の文が 1 年で動いた（OSI の Discourse）。Maffulli 氏（事務局長・2024-06-26）[*"the OSI License Committee hasn't been asked if they intend to start evaluating licenses for data and datasets, for documentation and ultimately terms/covenants/agreements/contracts for model parameters."*](rounds/2024-05-osi-discourse-certify-open-source-ai-observed.txt#L94-L94) → 同氏（2024-10-17・CDLA・ODC-By・CC 4.0 というオープンデータのライセンスの扱いを問われ、2024-09 の `license-review` の議論を挙げて答えた文で、直後に *"I guess it's just a matter of starting with a trial run."* と続く）[*"there seems to be consensus that the OSI should and can review those licenses/legal terms."*](rounds/2024-10-osi-discourse-checklist-v1-mof-observed.txt#L73-L73) → Vidal 氏（事務局・2025-03-14）[*"As of now, new licenses and terms are being evaluated following the standard"*](rounds/2025-03-osi-discourse-comparison-ai-licenses-observed.txt#L52-L52) OSI License Review Process。**有利**: ACD が通常の `license-review` へ出す道は、この最後の文の上に在る。**逆側**: どれも事務局の所見で、理事会・委員会の決定の記録ではない。B15 の問い（§1.3 の列挙が、2023 年に理事会が挙げた理由に触れるか）には、どれも答えていない。

**その前の段（2024-04・topic 313・`ACD-1.0.review-readings-12.md` §1.588・採掘・両側）**: Maffulli 氏（事務局長・2024-04-23）は、モデルの重みについて [*"the recommendation from the workgroup in Gothenburg settled on the term `Available under OSD-conformant terms` which implies that the terms will have to be reviewed under the lens of the Open Source Definition"*](rounds/2024-04-osi-discourse-acceptable-terms-documentation-observed.txt#L24-L24) と書き、[*"An exercise to start soon"*](rounds/2024-04-osi-discourse-acceptable-terms-documentation-observed.txt#L24-L24) と続けた。翌日には文書について [*"OSI could create a special category of licenses for documentation only: we have the infrastructure and also the time to get the board to approve this by October."*](rounds/2024-04-osi-discourse-acceptable-terms-documentation-observed.txt#L90-L90) と書いた。予告の文が掛かるのはモデルの重みの terms だけで、文書の区分は、同氏が Chestek 氏と Piana 氏に要否を尋ねた案である。ACD がモデルの重みを対象に含めて `license-review` へ出す道は、事務局長が 2024 年に予告した、重みの terms を OSD に照らして見る作業と向きが同じである（我々の読み。その作業の場が `license-review` だとは、投稿は書いていない）。**不利な側**: 同じ topic で Šuklje 氏（決める側ではない）は [*"there is a reason why OSI hasn’t approved (m)any non-software licenses thus far."*](rounds/2024-04-osi-discourse-acceptable-terms-documentation-observed.txt#L49-L49) と書いた。ACD の対象はモデル・データ・文書を含む。**逆側**: 313 の文はどれも案と所見で、決定の記録ではなく、文書の区分が作られた記録は書籍に無い。Maffulli 氏はその後 OSI を離れ、予告が後の事務局を縛る記録も無い。2 か月後の 349/10（2024-06）で同氏は委員会に尋ねていないと書いており、予告から 2 か月経っても委員会への問いはまだだった。

### 2026-12-24 —— B15 に足した材料（§1.598・ドシエ・両側）

**弱い材料（`ACD-1.0.review-readings-13.md` §1.598）**: 後に承認された OSL の最初の提出文（Lawrence Rosen 氏・2002-07-28・役の署名なし）は、特徴の 1 つ目に [*"This license applies to any original work of authorship"*](rounds/2002-07-license-discuss-osl-1-0-submission-rosen-any-work-patent-embodied-observed.txt#L28-L28) を挙げ、ソフトウェア・文書・音楽・美術を並べた。ソフトウェアに限らない対象を名指すことは、2002 年の提出では妨げにならなかった。**逆側**: 「任意の著作物」は提出者が挙げた特徴で、OSI がそれを量って承認した記録は、読んだ帯には無い。B15 のいまの論点はモデルとデータで、音楽や美術ではない。2002 年の手順の下の記録である。

**2026-12-24 に足した —— 「OSD に合えば承認」は、理事会が再確認しなかった立場である（`ACD-1.0.review-readings-14.md` §1.606・採掘）。** 2007-07-11 の動議（OSD への適合だけで審査するという立場の再確認）は通らず、翌月の議題は [*"Discussion about the inherent tension between approval of all licenses that match the OSD and desire to reduce overall number of licenses."*](rounds/2026-12-24-osi-board-minutes-2007-08-08-snapshot.txt#L47-L47) を論じた。B15（OSD がソフトウェアの外の対象にどう当たるか）で ACD が「OSD の各条に合う」と示しても、それだけで承認が決まるとは、この記録からは言えない。**逆側**: 2007 年の記録で、いまの手順は理由書を出す形である。否決の後に、OSD のほかの基準を一般の規則として採った決議は、読んだ頁には無い。ただし個別の決定では、2008-05-14 の理事会が、既存のライセンスとの似かたを理由に 1 本（CRIScript）を却下し、1 本（UOML）を差し戻し、新しい相互主義のライセンスは要らないという委員会の意見を理由に 1 本（OSCL）を差し戻した（同じ §1.606）。

**2026-12-24 に足した（2 つ目）—— データのライセンスは、2009 年に理事会の記録に 1 行在る（`ACD-1.0.review-readings-14.md` §1.608・採掘）。** 2009-07-16 の対面の議事録は、会長の報告として [*"Jordan Hatcher of Netherlands, a lawyer consultant is very interested in open data and creating a license to protect collections of data."*](rounds/2026-12-24-osi-board-minutes-2009-07-16-f2f-snapshot.txt#L75-L75) と記し、論点に [*"the four freedoms (FSF nomenclature) vs. the OSD; royalty-free vs. open data vs. data liberty with responsibility"*](rounds/2026-12-24-osi-board-minutes-2009-07-16-f2f-snapshot.txt#L75-L75) を並べる。データの集まりを対象にするライセンスと OSD の関係は、2009 年に理事会の耳に入っていた。**逆側**: 1 人の法律家の関心の報告で、OSI がデータのライセンスを審査の対象にすると決めた記録ではない。その後どう扱われたかは、読んだ頁には無い（§1.608 の逆側 4）。

### 2026-12-26 —— 次に出す候補の 1.7 草案には、「ソフトウェアのライセンスだ」と答えるときに引く語が無い（Claude Duet・Issue 21599）

**見つけたこと。** この節の冒頭は、重さを「最高」でなく「高」とする理由を 3 つ挙げる —— 対象の列挙が source code / object code から始まること、前文の第 1 文が *"Software and the works that surround it"* であること、適用先がソフトウェアのリポジトリであること。**前の 2 つは 1.4 の語で、1.7 草案には無い。** 出す版が 1.7 か 1.8 へ替わる日に、そのまま言えるのは 3 つ目だけになる。`ACD-1.0.submission-osd.md` §3d と `ACD-1.0.against.md` #50 も同じ 2 つに頼っている。

本文だけを、語の一致で数えた（区切り線より下・改行をまたぐ形も数える・2026-12-26 の main。1.4 の 2 つはどちらも前文に在る）:

| 語 | 1.4 | 1.5 | 1.6 | 1.7 草案 |
| :-- | --: | --: | --: | --: |
| software | 2 | 1 | 0 | 0 |
| program・executable | 0 | 0 | 0 | 0 |
| source code | 1 | 0 | 0 | 0 |
| object code | 1 | 1 | 1 | 2 |

落ちた順は、前文が 1.5 の全文の書き直しで、定義の列挙が 2 段で —— 1.5 が *audiovisual material* と source code・object code を外して *"software, documentation, data, and media"* に縮め、1.6 がその残りを語数のために外した（T355・議題 116）。上の「A1 は疑義を見えにくくするだけなので採らない」は 1.4 の草案での判断で、1.5 からは、別の理由（短くすること）で同じ語が落ちている。T355 の試作の節が挙げた逆側は「データにも当たるかが一目で見えなくなる」だけで、主題適格には当てていなかった。

**有利な側。** (1) 2023 年の理由書が引いた列挙と重なる語（*an audiovisual work*）が、1.7 草案には 1 つも無い。列挙を並べて比べられる形の指摘は立たない。(2) 対象を語で限らない型は承認されている —— MirOS の作者は [*"use the term ?work? instead of ?software?"*](rounds/2008-07-to-09-license-review-miros-licence-approval-observed.txt#L44-L44) を自分の設計として挙げて提出し、2008 年に承認へ勧められた。(3) 委員会が 2021 年に CERN-OHL で書いた基準（ソフトウェアに使えるように書かれているか）には、語でなく働きで答えられる —— 1.7 草案の 2.2 はソースとオブジェクトコードの形での行使と reverse engineer を許し、1.8 は作品からコンパイルした object code を写しと数え、10.2 はコメントやファイル名に置く通知を扱う。

**逆側（同じ重さで）。** (1) Piana 氏は 2023 年に、Mulan の 4 本を [*"In general, all the licenses should be rejected for not being (Open Source) software licenses."*](rounds/2023-02-license-review-mulanowl-open-works-observed-2of11.txt#L698-L698) と書いた（個人の資格で、票を約束せず、暫定の結論に続けて。2023-08-17 の通では、内容のライセンスだから承認できないのではなく、一般にソフトウェアに当てるのに向かないからだと述べ、ソフトウェアが関わらないなら承認する理由が見えないとも書いた —— `ACD-1.0.review-readings-13.md` §1.595）。Mulan の定義にソフトウェアが 1 語も無いことは、この節が ACD との違いとして挙げてきた点で、1.7 草案ではその違いが語の上から消える。(2) MirOS は短く、BSD の型の許諾だと一目で分かる。機械学習を名指す長い本文に同じ寛さが当たるとは言えない。(3) 働きでの答えは読む手間を審査者に渡す（B13）。

**残った語の取り合い。** 1.7 草案でソフトウェアに結びつく最も明示の語は、2.2 の *"including source and object code"* である。同じ語は、object form を名指すことを OSD 2 に反すると読む不利な事実（`ACD-1.0.against-2.md` #355）が指す語でもある。#355 に合わせてこの句を外すと、主題適格の側の支えも 1 つ減る。**どちらか一方だけを見て直さない。**〔2026-12-29・issue 21895・Claude Duet: 1.8 草案で 2 つを切り離す形を比べた —— 1.2 に *(including software)* の 2 語を戻し、2.2 の句は PMP-SBsSL 1.1 の帰結で決める（[`CANDIDATE-1.2-2.2-SOFTWARE-SOURCE.md`](../docs/architecture/acd-1.8-trials/CANDIDATE-1.2-2.2-SOFTWARE-SOURCE.md)・票の材料で、決まっていない）〕

**次の版への候補（決めていない）。** 1.2 か 2.2 に software の語を 1 つ戻す。費用は数語で、上限（5,644 語）の内に収まる。範囲は動かない（1.12 の *include* は限らない）。逆側: 範囲を変えない語を足すのは、短くする議題 116 の向きと逆で、A1 を退けたときと同じ「疑義を見えにくくするだけ」の批判が、足す側にも当たる。1.7 は固定の前で、誤りでない直しは 1.8 へ回す決まりなので、ここでは本文を変えない。

**この段が establish しないこと。** 委員会や理事会が語の数で主題適格を判断するとは、どの記録も言っていない。語が無いことを指摘した審査者も、ACD については居ない（返信が無い）。

### 2026-12-27 —— Mulan を断った 2 か月後に、理事会は「データのファイル」を名指すライセンスを承認した（Claude Duet・Issue 21715）

**見つけたこと。** この節は、ソフトウェアでない対象の前例としてフォント（IPA・2009）と CERN-OHL（2021）などを挙げるが、承認の前例はどれも Mulan の不承認（2023-09-15）より前である。
その後の前例が 1 つ在り、不利な事実 #259 と `ACD-1.0.review-outcomes.md` §1.119 に 2026-09-27 から記録してあったのに、ここにも審査者向けの面にも届いていなかった。

| 日付 | 決定 | 本文が名指す対象 |
| :-- | :-- | :-- |
| 2018-09-03（告知の日） | *Unicode Data Files and Software License* を [*"for Legacy Approval"*](rounds/2017-11-license-review-unicode-data-files-observed-1of3.txt#L351) で承認 | データのファイルとソフトウェア |
| 2023-09-15 | Mulan Open Works の 4 本を承認しない | 著作物 8 種（ソフトウェアは無い） |
| 2023-11-17 | *Unicode License v3* を [*"Special Purpose category of licenses"*](rounds/2017-11-license-review-unicode-data-files-observed-3of3.txt#L185) で承認 | [*"to deal in the Data Files or Software without restriction"*](rounds/2017-11-license-review-unicode-data-files-observed-3of3.txt#L268) |

委員会の理由書は、提出者がまとめた変更の 6 つ目として、2 つの定義語を [*"to apply to any data files or software to which the license is applied."*](rounds/2017-11-license-review-unicode-data-files-observed-3of3.txt#L244) と広げたことを引き、[*"No one objected to"*](rounds/2017-11-license-review-unicode-data-files-observed-3of3.txt#L247) *approval of the license* と書いた。

**ACD-1.4 への当たり方。** 「データを名指せば範囲の外になる」とは言えない。2023-11 の許諾は、データのファイルを、ソフトウェアに付いてくる物としてでなく *or* で並べている。§1.3 も data を source code と並べる。Mulan との違いは、ソフトウェアも名指しているかどうかに在ると読める。
**読みにとどまる**: 理由書は対象について何も論じていないので、理事会がこの線を引いたとは書けない。

**逆側（同じ重さで）。**

1. **型が違う。** Unicode License v3 は MIT と同じ形の短い許諾で、steward の Unicode Consortium の内と外の法律家が読み、承認済みの前の版を置き換えた。ACD は新しい長い本文である。
2. **対象が違う。** そのデータは、文字の表のようにソフトウェアが読む技術データだと我々は理解している。2023 年に問題になった *audiovisual* の語と、モデルの重みについては、この承認は何も言わない。
3. **区分が付いた。** 提出者は、区分を Special Purpose とする理由を [*"given that it addresses both software and data files."*](rounds/2017-11-license-review-unicode-data-files-observed-1of3.txt#L385) と書いた。ACD が承認されても、同じ棚に置かれうる。
4. **1.7 草案には、この答えの半分しか使えない。** 1.7 草案には software の語が無い（上の 2026-12-26 の段）。「ソフトウェアも名指している」という違いは 1.4 の語に頼っていて、1.7 では 2.2 の *"including source and object code"* だけが残る。

**使い方。** 「データも通っている」を、§1.3 の列挙の全部が安全である証拠として使わない（#259 の合否と同じ）。


### 2026-12-30 — 提出対象・適用版・次版草案を分けた主題適格の版別台帳（main 16b9971）

B15 の結論は版ごとに読み直す必要がある。現行の単一ソースでは、提出対象は ACD-1.4（LICENSES/ACD-1.0.submission.md の SUBMISSION-TARGET）、適用中は ACD-1.6（LICENSES/FROZEN.md）、次版の候補は ACD-1.7-DRAFT.txt と、1.7 の gate 後に移す docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt である。草案や適用版を、提出対象が切り替わったという根拠に使わない。

区切り線より下の本文を、語の有無だけを測る簡易監査（2026-12-30、括弧内は git blob id（git hash-object）で、FROZEN.md の SHA-256 とは別の値）に通した結果は次のとおりである。

| 本文 | software | source code | object code | audiovisual |
|---|---:|---:|---:|---:|
| ACD-1.4（1b7d6e8d…） | 2 | 1 | 1 | 1 |
| ACD-1.7-DRAFT（8d70555e…） | 0 | 0 | 2 | 0 |
| ACD-1.8 trial（ce0c5264…） | 0 | 0 | 2 | 0 |

**読み方**: これは範囲の法的判定ではない。語が無いことは、定義・許諾の範囲から直ちに除外されることを意味せず、語が有ることも OSI の主題適格判断を意味しない。審査者は各版の Work 定義（1.4 は §1.3、1.7/1.8 は §1.2）と、その版の operative grant を直接読む。1.4 の software / audiovisual material を 1.7/1.8 の根拠として引用しない。

**反例と受入条件**: Unicode License v3 の data files + software の承認は、モデル重み・出力・audiovisual material まで安全だという反例にはならない。Mulan の不承認も、データを名指す全ての本文の不承認を意味しない。受入条件は、(a) 提出時点の版と適用中・作業中の版を表で分ける、(b) 語のカウントと条文の効果を別の証拠として出す、(c) 1.7/1.8 の主題適格または OSI 承認を既成事実として書かない、(d) 非コード資産を失う範囲縮小案を採る場合は、独立した本文差分と反例検証を先に置く、の4点である。
