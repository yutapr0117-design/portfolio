---
file: LICENSES/ACD-1.0.review-readings-14.md
audience: OSI license-review / license-discuss participants, licence reviewers, 監査人
last-updated: 2026-12-28
reachable-via: ACD-1.0.review-readings.md
canonical-ref: LICENSES/ACD-1.0.review-readings.md / LICENSES/ACD-1.0.review-readings-13.md / LICENSES/READ-THREADS.txt / LICENSES/AS-OF.md
---

# 採掘の記録の続き（節 1.599 から）

`ACD-1.0.review-readings-13.md` は §1.597 までで 120,801 B になった（2026-12-23・`wc -c`）。同じ冊には、もう 1 節（節 1.599 の 1 つ前の番号・2 通以下の会話の 1999〜2005 年の帯・ドシエの PR 13539）が入る予定である。§1.599〜§1.602（4 節で 61,007 B）を readings-13 に足すと 150,000 B を越える。そこで、readings-11 の時に機械層と決めた目安（次の節で 150,000 B を越えるなら新しい冊・2026-12-22）に従い、越える前に節 1.599 からの節をここへ置く（統合と 2026-12-23 に決めた）。節の形・反映の欄・引用の規律は readings-13 と同じ。節番号は readings-13 の続きで、文書をまたいで重ならない（Check 500 が重複を止める）。readings-13 の既存の節は動かしていない。readings-13 の末の指し先は、その節が入った後に足す。

## 1.599 OSI の blog の記事のうち、文が冊に 0 件だった 5 本を読んだ（2020〜2025・10-17 の掘削の byte の写しから）—— OSI は 2021 年に、慣れたライセンスが新しい状況に合わないことがあると書き、特別目的のライセンスを承認したと告げた。字がハードウェアの概念を含んでいても、ソフトウェアのライセンスとしての要件を満たせば承認される、とも書いた。事務局長は 2024 年に、公有の素材だけでは AI の学習の open なデータは足りないと書いた

**方法**: 2026-10-17 の掘削（`~/osi-fetch` の branch `claude/osi-oct-fetch-raw`・`fetch/2026-10-17/osi-posts/` の 104 本）のうち、記事の slug も題も冊に 0 件だった記事を、2026-12-23 に要の句で冊へ当て直した。句も 0 件だった 5 本を読み、本文を写しとして置いた（タグを外しただけで、モデルを通していない。取得の時刻・byte 数・sha256 は写しのヘッダと掘削の MANIFEST に在る）。記事の区分（News・Opinions・Press Releases・OSI opinion）と byline は、記事の頭の字のとおりに書く。slug が 0 件の記事はほかにも在る。本文の 8 語連鎖で冊と受領文に当て直した結果を、節の末に書く。

| 日付・区分・byline | 文 | ACD に当たる所 |
|---|---|---|
| 2021-02-25・News・Pamela Chestek 氏（同じ文が 03-01 に OSI Policy Team の byline で再掲） | [*"The OSI has seen that the familiar Open Source licenses are not always well-suited for these new situations. But license stewards have stepped up, submitting several new licenses for more expansive uses."*](rounds/2026-12-23-osi-blog-2021-02-25-four-new-open-source-licenses-snapshot.txt#L18-L18) 結びは [*"ultimately approving some new special purpose licenses"*](rounds/2026-12-23-osi-blog-2021-02-25-four-new-open-source-licenses-snapshot.txt#L18-L18) | B10（新しいライセンスを承認するだけの gap） |
| 同じ記事 | CERN OHL について [*"So while the wording in the CERN licenses encompasses hardware concepts, it also meets all the qualifications to be approved by the OSI as an Open Source software license."*](rounds/2026-12-23-osi-blog-2021-02-25-four-new-open-source-licenses-snapshot.txt#L23-L23) | 対象がソフトウェアに限られないこと（`ACD-1.0.against-2.md` の 237 番） |
| 同じ記事 | [*"The CAL and CERN OHL licenses are special-purpose, and the OSI does not recommend their use outside the fields for which they were designed."*](rounds/2026-12-23-osi-blog-2021-02-25-four-new-open-source-licenses-snapshot.txt#L26-L26) | 承認と推奨は別であること |
| 2024-05-07・Opinions・Stefano Maffulli 氏 | [*"AI needs data and limiting open datasets to only public domain sources will never give them a chance to match the size of the proprietary ones."*](rounds/2026-12-23-osi-blog-2024-05-07-datasets-public-domain-not-enough-for-ai-snapshot.txt#L24-L24) | 学ばれるための作品を増やすという目的 |
| 同じ記事 | 公有の素材だけの道を受け入れることは [*"risks cementing the dominant positions of existing large corporations"*](rounds/2026-12-23-osi-blog-2024-05-07-datasets-public-domain-not-enough-for-ai-snapshot.txt#L21-L21)。この行き方は [*"may lead to bad policies, reinforcing the power of copyright holders; not the small creators but large corporations."*](rounds/2026-12-23-osi-blog-2024-05-07-datasets-public-domain-not-enough-for-ai-snapshot.txt#L17-L17) | 学習に許可が要るという前提を強める恐れ |
| 2020-07-20・Press Releases・OSI Policy Team（署名は The OSI Board of Directors） | [*"we know that an email list is a suboptimal way to perform the license review process. We have published a Request for Proposals for a contractor"*](rounds/2026-12-23-osi-blog-2020-07-20-license-review-process-update-snapshot.txt#L18-L18) | 審査の場（B14・予告されたルールの改定） |
| 2024-11-13・News・Lynette Rayle 氏 | ClearlyDefined は [*"The license in the definition will now be a LicenseRef with prefix LicenseRef-scancode- if ScanCode identifies a non-SPDX license."*](rounds/2026-12-23-osi-blog-2024-11-13-clearlydefined-v2-licenserefs-snapshot.txt#L18-L18)。利用者へは [*"Deny lists need to be exhaustive to prevent a new license from being allowed by default."*](rounds/2026-12-23-osi-blog-2024-11-13-clearlydefined-v2-licenserefs-snapshot.txt#L47-L47) | SPDX の一覧に無い間の識別（16.1）・新しいライセンスの採用の費用（B2） |
| 2025-02-18・OSI opinion・Jordan Maris 氏 | [*"There is no need to bring up the new Open Source AI Definition v.1.0 to evaluate if the Llama 3 model series and its Llama 3.x community licences convey basic freedoms to their users."*](rounds/2026-12-23-osi-blog-2025-02-18-metas-llama-license-still-not-open-source-snapshot.txt#L18-L18) | AI に関わるライセンスも OSD で判じられること |

**読み。**
- (1) **B10。** register の B10 は、新しいライセンスを承認するだけの gap が残っているかを問う。OSI 自身が 2021 年に、慣れたライセンスが新しい状況に合わないことがある、と書いた。そのうえで、新しい考えのライセンスを「特別目的」として承認したと告げた。ACD-1.4 の前文は、機械が作り・読み・改良する状況に、慣れた道具が 3 つの点で合わないと書く。型は同じである。§1.593 の 2020-07 の委員長の文（増殖を抑える望みが適したライセンスを妨げたかもしれない）の、7 か月後の文でもある。
- (2) **対象の広さ。** CERN OHL は、字がハードウェアの概念を含む。告知は、ソフトウェアのライセンスとしての要件を満たすので承認した、と書く。§1.595 の Piana 氏 2023（内容のライセンスが承認されないのは、ソフトウェアに当てにくいから）と同じ線である。ACD-1.4 の §1.3 は、Work の例の先頭に source code と object code を置く。
- (3) **承認と推奨。** OSI は、承認した特別目的のライセンスを、その分野の外で使うことを勧めなかった。ACD が承認されても、学ばれるための作品の外で勧められるとは限らない。ACD の前文は、対象を *"works that are meant to be learned from"* と書くので、この限りと食い違わない。
- (4) **目的。** 当時の事務局長は、公有の素材だけでは open な学習のデータが足りないと書いた。ACD は、著作権の切れていない作品を、作者が自分で公有に置く道具である（§3.1）。足りないと言われた側の量を、作者の意思で増やす。
- (5) **審査の場。** 理事会は 2020 年に、email の list は審査のやり方として最善ではない（*suboptimal*）と書き、別の場を作る委託を募った。2026 年のいまも審査は list で行われ、Discourse の層が別に在る（§1.589）。場と規則は、OSI 自身が 6 年前から変えたいと書いているものである。オーナーが待っているルールの改定は、この線の続きに在る。
- (6) **識別。** OSI の下の道具は、SPDX の一覧に無いライセンスを LicenseRef の形で扱う。ACD-1.4 の §16.1 の通知は、一覧に載るまでの間 *"LicenseRef-ACD-1.4"* を使うと書く。形は合っている。
- (7) **AI と OSD。** OSI は、モデルのライセンスを OSD で判じた。挙げた欠陥は、使用の制限と、特定の地域の人の排除である。ACD は条件を持たないので、この型の欠陥は無い。

**逆側。**
1. 2021 年の告知は、承認の後に書かれた説明である。CAL は版を重ねて承認され（記事自身が、list が多くの問いを出したと書く。理由書は `ACD-1.0.against-2.md` の 268 番の周り）、CERN は組織の steward で、告知の時点で使う project が在った（記事が人工呼吸器の project を挙げる）。ACD には、どちらも無い（B1・B2）。「新しい状況」を言えば承認される、という前例ではない。
2. 2 年後、理事会は Mulan OWL を open culture のライセンスとして不承認にした（237 番）。ハードウェアの概念は 2021 年に通り、文化の作品は 2023 年に通らなかった。ACD の §1.3 は audiovisual material も挙げる。どちらの側に置かれるかは、この記事からは出ない。
3. Maffulli 氏の記事は意見で、勧めるのは政策の提案である。同じ記事は、公有の素材に頼る行き方が著作権者の力を強める政策につながることを恐れる。作者が献呈して初めて学習に使える、という形は、学習に許可が要るという前提に乗っていると読まれうる。ACD-1.4 の前文は、問いが多くの法域で未決だと書くだけで、許可が要るとは書かない。それでも、この恐れは ACD に向く。
4. 2020 年の理事会の文は、取り組みを始めるという告知である。委託の結果も、新しい場も、この記事には無い。6 年後も list が使われていることは、変えるのが難しいことの記録でもある。
5. ClearlyDefined が付けるのは *"LicenseRef-scancode-"* の形で、ScanCode の LicenseDB に載ったライセンスである。ACD がそこに載っているかは確かめていない。ACD の通知が書く LicenseRef は、別の名前空間である。同じ記事は、deny list を網羅的にせよと勧める。足さないと、新しいライセンスが既定で通るからである。allow list を使う組織では逆に、[*"All new LicenseRefs that are acceptable will need to be added to your allow list."*](rounds/2026-12-23-osi-blog-2024-11-13-clearlydefined-v2-licenserefs-snapshot.txt#L45-L45) と同じ記事が書くとおり、新しいライセンスは足されるまで通らない（B2 の費用）。
6. Llama の記事は、OSI に提出されていないライセンスへの意見である。ACD の審査で何が問われるかは、ここからは出ない。

**この節が establish しないこと**: ACD が「特別目的のライセンス」として扱われること。対象の列挙が承認の妨げにならないこと。OSI が献呈による学習のデータを望んでいること。ルールの改定の中身。

**反映**: 承認されるべき理由（B10）に 2021-02-25 の告知の 2 文（慣れたライセンスが新しい状況に合わないことがある・特別目的のライセンスの承認）→ ドシエ / `against-2.md` の 237 番に CERN OHL の文を〔補い〕（ハードウェアの概念を含んでも要件を満たせば承認・逆側は 2023 の Mulan OWL）→ ドシエ / 不利な事実の一覧に Maffulli 氏 2024 の恐れ（献呈に頼る形は許可が要るという前提を強めると読まれうる）を 1 行 → ドシエ / `PEER-REVIEW-WATCH.md` の観測に 2020-07-20 の理事会の文（場を変える意図は 2020 年から）→ 統合 / FAQ の A1 の LicenseRef の注に ClearlyDefined の扱い（名前空間が別であることを逆側に）→ ドシエ / 本文: なし。

読んだ記事（写し）:
- `rounds/2026-12-23-osi-blog-2020-07-20-license-review-process-update-snapshot.txt`
- `rounds/2026-12-23-osi-blog-2021-02-25-four-new-open-source-licenses-snapshot.txt`
- `rounds/2026-12-23-osi-blog-2024-05-07-datasets-public-domain-not-enough-for-ai-snapshot.txt`
- `rounds/2026-12-23-osi-blog-2024-11-13-clearlydefined-v2-licenserefs-snapshot.txt`
- `rounds/2026-12-23-osi-blog-2025-02-18-metas-llama-license-still-not-open-source-snapshot.txt`

まだ読んでいない（掘削に在り、本文の 8 語連鎖が冊と受領文に 0 件・2026-12-23 に測った）: 2007 年の承認の告知 3 本（GPLv3 と LGPLv3・Microsoft の 2 本）、2008-12 の Callaway 氏の文の紹介、2011-03 の理事会の報告、2012-01 の MPL 2.0 の告知、2013-03 の "2012 licensing in review"、2016 年の 2 本（理事を退く人の記事・連邦のソースコードの方針）、2019-05 の理事会の記事、2022-03 の理事会の役割の記事、2023-03 の承認済みライセンスの登録簿の記事、2024 年の年末のまとめ、2025-10 の "A season of change at OSI"、2026-04 の新しい事務局長の挨拶。次の節で読む。slug は 0 件でも文が既に引かれている記事（2008 年の "too simple licenses" と増殖の記事、2017 年の "Why OSI license approval matters"、2019-05 の list の見直し、2023-10 の criteria review）は、ここに数えない。2010 年の Public Domain Manifesto の記事は、本文を取り出せず、測れていない。

## 1.600 OSI の記事の続き 8 本（2007〜2023・10-17 の掘削の byte の写しから）—— 2007 年の Microsoft のライセンスの承認の告知は、承認の理由を「OSD の 10 の基準を満たすという、圧倒的だが全会一致ではない合意」と書き、提出者は問いに答え、特別な扱いを求めも受けもしなかったと書く。同じ承認の記事は、短く整っていることを良いこととして書いた。2013 年の委員会は、特許の許諾を持たないライセンスの位置づけの議論を始めていた

**方法**: §1.599 の末に「まだ読んでいない」と並べた記事（本文の 8 語連鎖が冊と受領文に 0 件）を、掘削の byte の写しから読んだ。ACD に当たる文を持つ 8 本は、本文を写しとして置いた（§1.599 と同じ作り方）。2013 年までの記事の byline は、どれも *OSI Policy Team* か無記名で、サイトの移行の後の表示である。書き手は、本文の中の自称だけを書く。残りは、読んで論点なしとして節の末に 1 行ずつ書く。

| 日付・区分・書き手 | 文 | ACD に当たる所 |
|---|---|---|
| 2007-10（頁の作成は 10-15・本文の日付は 10-12・無記名） | [*"Acting on the advice of the License Approval Chair, the OSI Board today approved the Microsoft Public License (Ms-PL) and the Microsoft Reciprocal License (Ms-RL). The decision to approve was informed by the overwhelming (though not unanimous) consensus from the open source community that these licenses satisfied the 10 criteria of the Open Source definition, and should therefore be approved."*](rounds/2026-12-23-osi-page-2007-10-15-osi-approves-microsoft-license-submissions-snapshot.txt#L15-L15) | 承認の基準と合意の形 |
| 同じ頁 | [*"The community raised questions that Microsoft (and others) answered; they raised issues that, when germane to the licenses in question, Microsoft addressed."*](rounds/2026-12-23-osi-page-2007-10-15-osi-approves-microsoft-license-submissions-snapshot.txt#L16-L16) | 問いに答えること（B14）・germane な指摘 |
| 同じ頁 | [*"Every approval that OSI issues represents our community’s demand for more open-source code"*](rounds/2026-12-23-osi-page-2007-10-15-osi-approves-microsoft-license-submissions-snapshot.txt#L18-L18) | 承認の意味と使う人（B2） |
| 2007-10-16・Press Releases・一人称（名乗らない） | [*"These licenses are refreshingly short and clean, compared to, say, the GPLv3 and the Sun CDDL."*](rounds/2026-12-23-osi-blog-2007-10-16-osi-approves-microsoft-licenses-snapshot.txt#L18-L18) | 本文の長さ |
| 2008-12-22・Archived posts by the Board・Cygnus Support の共同創業者を名乗る一人称 | [*"the Open Source Initiative’s efforts to encourage companies to actively develop licenses that they could love and that their users could love has created the kind of choice that helped make Open Source a mainstream software concept. (Some who favor limits to license proliferation think we did too good a job."*](rounds/2026-12-23-osi-blog-2008-12-22-callaway-rants-about-licensing-snapshot.txt#L30-L30) | 増殖（B10） |
| 2011-03-17・Archived posts by the Board・一人称（名乗らない） | 退く 2 人の理事について [*"Russ leading the license review activity"*](rounds/2026-12-23-osi-blog-2011-03-17-board-meeting-report-snapshot.txt#L17-L17) | §1.592 の報告の書き手の役 |
| 2013-03-30・Archived posts by the Board・[*"my new hat as chair of the License Committee"*](rounds/2026-12-23-osi-blog-2013-03-30-osi-licensing-a-year-in-review-snapshot.txt#L17-L17) を名乗る一人称 | 始めたが終わっていない仕事として [*"Opened discussion of the status of licenses without patent grants in the modern licensing world."*](rounds/2026-12-23-osi-blog-2013-03-30-osi-licensing-a-year-in-review-snapshot.txt#L24-L24) と [*"We’re looking into objective analysis of license popularity"*](rounds/2026-12-23-osi-blog-2013-03-30-osi-licensing-a-year-in-review-snapshot.txt#L26-L26) | 特許の許諾（gap）・使用の測り（B2） |
| 2012-01-09・Press Releases・一人称（名乗らない） | MPL 2.0 について [*"Drafting and reviewing the license has been a very open process"*](rounds/2026-12-23-osi-blog-2012-01-09-mozilla-releases-osi-approved-mplv2-snapshot.txt#L18-L18)、起草の側は [*"approach the Open Source Initiative early, accepting input from the License Review group and obtaining the Board’s approval easily"*](rounds/2026-12-23-osi-blog-2012-01-09-mozilla-releases-osi-approved-mplv2-snapshot.txt#L18-L18) | 公開の起草・出す前に見せること |
| 2022-03-10・News・OSI | 2022 年の目標の 1 つに [*"Modernize how we publish, discuss and review open source licenses"*](rounds/2026-12-23-osi-blog-2022-03-10-modern-function-and-role-of-the-osi-board-snapshot.txt#L27-L27)。理事会は [*"Be disciplined about continuing to be an advisory board and avoid shifting back into a working board"*](rounds/2026-12-23-osi-blog-2022-03-10-modern-function-and-role-of-the-osi-board-snapshot.txt#L21-L21) | 審査の場と規則の見直し・誰が決めるか |
| 2023-03-30・News・Stefano Maffulli 氏 | 登録簿がライセンスごとに持つ項目に [*"License contact – name of person who submitted the license for approval"*](rounds/2026-12-23-osi-blog-2023-03-30-approved-license-registry-project-snapshot.txt#L27-L27)、[*"License steward – name of person or entity that drafted the license"*](rounds/2026-12-23-osi-blog-2023-03-30-approved-license-registry-project-snapshot.txt#L28-L28)、[*"Date an approved license was voluntarily retired or license steward reported it was superseded"*](rounds/2026-12-23-osi-blog-2023-03-30-approved-license-registry-project-snapshot.txt#L29-L29) | 提出の材料が持つべき項目・steward の定義 |

**読み。**
- (1) **承認の基準の書き方。** 2007 年の告知は、承認の理由を OSD の 10 の基準を満たすという合意に置き、その合意は圧倒的だが全会一致ではなかったと書いた（この 2 本についての記述で、要る合意の程度を定めた文ではない）。指摘は *germane*（そのライセンスに関わるもの）に限って提出者が対処した、とも書く。ACD への問いのうち、OSD に関わらないもの（書き手が AI であること、提出者が個人であること）は、この書き方では承認の理由の外に在る。
- (2) **答えること。** 告知は、提出者が問いに答えたことを、承認の経緯として書く。§1.592 の MindTree（答えなかったことが却下の勧告の理由に書かれた）の裏側である。B14 の下で、答える文はオーナーが自分の言葉で書く。
- (3) **同じ扱い。** 告知は、open source の側と摩擦のあった提出者が、公開された手順のとおりに出し、特別な扱いを求めも受けもしなかったと書く（*"didn’t ask for special treatment, and didn’t receive any"*・同じ頁の同じ段）。この 1 件の提出についての OSI 自身の文で、提出者が誰かで手順を変えないという一般の規則を述べた文ではない。
- (4) **長さ。** 同じ承認についての記事は、短く整っていることを GPLv3 や CDDL と比べて良いこととして書いた。ACD の本文は長い。語数に上限を置き、効果を変えずに短くするという議題 114 と議題 116 の決定は、この向きに沿う。
- (5) **特許の許諾。** 2013 年の委員会は、特許の許諾を持たないライセンスの位置づけを論じ始めた。ACD が gap の 1 つに数える「公有への献呈は特許を明示で除くか黙る」は、委員会が 10 年以上前に課題として挙げた種類の問いである。
- (6) **役。** 2011 年の報告は、Nelson 氏が 10 年務めた理事を退くことと、審査の活動を率いたことを書く（率いた期間は書いていない）。2007-10 の告知は、同じ回の理事会に License Approval Chair の助言が在ったと書く。§1.592 の表の補い（2007-10 の報告の通には委員長の自称が無い）に、OSI の側の文が 2 つ加わる。ただし、どちらも Nelson 氏を chair と名指してはいない。
- (7) **早く、公開で。** MPL 2.0 の記事は、公開の場での起草と改訂、早い段階で OSI に近づいたことを、容易な承認の経緯として書く。§1.595 の Kuhn 氏 2018（SSPL の草案を見て意見を言う機会が OSI の決める側の誰かに在ったかを問うた。本人の知る限りでは無かったようだ、という断りつき）の裏側である。ACD は、1.0 を `license-discuss` へ出し、以後の草案を公開で改訂している。
- (8) **場と規則の見直しは続いている。** 審査のやり方の見直しは、2019 年の記事、2020 年の理事会の署名の告知（§1.599）、2022 年の目標、2023 年の作業部会の勧告（§1.591）と続く。オーナーが待っているルールの改定は、少なくとも 7 年続く線の上に在る。2022 年の記事は、理事会が助言の理事会へ移ったとも書く。審査の実務を誰が担うかは、理事の顔ぶれだけでは決まらない。
- (9) **登録簿の項目。** OSI は、steward を「ライセンスを起草した人か組織」、連絡先を「承認のために出した人」と書いた。個人が steward であることは、この定義の内に在る。提出の材料は、名・版・SPDX の識別子・steward・連絡先を、この項目の形で出せるようにしておく。

**逆側。**
1. 2007 年の頁は、2022-09-07 に最後に変更されたと書いている。字が 2007 年のままかは、この写しからは出ない。告知は広報の文で、議決の記録ではない。
2. 「OSD を満たすという合意」が承認の理由だったのは 2007 年の書き方である。いまの頁は、OSD への適合に加えて、新しいライセンスの提出者に、gap の説明・既存のライセンスとの比べ・法的レビューの記述を求める（§1.591）。OSD の外の問いは理由にならない、とは言えない。2022 年の Smith 氏は、提出の問い（法的レビューの有無を含む）に答えるまで応じないよう list に勧めた（§1.595 の末の一覧の通）。
3. Microsoft は、法務を持つ会社で、問いに自分で答えた。「特別な扱いは無かった」は、不利な扱いをしなかったという文で、初めての個人に同じ忍耐が向くことの記録ではない。
4. 「短く整っている」は、名乗らない一人称の感想である。承認の基準ではない。同じ文が比べた GPLv3 と CDDL は、どちらも承認されている。長さが承認を妨げた記録は、この記事には無い。
5. 2013 年の「議論を始めた」は、結論の無い課題の一覧である。特許の許諾を持たないライセンスを OSI がどう位置づけたかは、この記事からは出ない。
6. 2008 年の記事は、会社が自分のライセンスを作ることを良いこととして書く。同じ年の 8 月の記事（"OSI and license proliferation"・冊が既に引く）と、2005 年の増殖委員会（§1.593）は、逆の向きである。理事の間でも見方が分かれていた記録として読む。
7. MPL 2.0 は、広く使われたライセンスの新しい版で、組織の steward が在った。「早く近づけば容易に承認される」ことの前例としては、ACD と条件が違いすぎる。
8. 登録簿の記事は、作業を始めるという告知である。「person or entity」の語は、個人の steward が受け入れられることを約束しない。

**この節が establish しないこと**: いまの OSI が OSD への適合だけで判じること。個人の提出者が同じ扱いを受けること。長さが問われないこと。Nelson 氏が 2007-10 に委員長だったこと（前後の報告の自称と、この 2 つの文からの読みである）。

**反映**: against の長さの行に 2007-10-16 の文（短く整っていることを良いこととして書く・逆側 4 つき）→ ドシエ / 入口の承認されるべき理由に「合意は全会一致でなくてよい」と「提出者が誰かで手順を変えない」（逆側 2・3 つき）→ ドシエ / `REVISION-PROTOCOL.md` の「答えること」の段（MindTree の前例の隣）に、2007 年の告知の「問いに答え、germane な指摘に対処した」を対として 1 行 → ドシエ / §1.592 の Nelson 氏の補いへの指し先 → この節が持つ / 本文: なし。

読んだ記事（写し）:
- `rounds/2026-12-23-osi-page-2007-10-15-osi-approves-microsoft-license-submissions-snapshot.txt`
- `rounds/2026-12-23-osi-blog-2007-10-16-osi-approves-microsoft-licenses-snapshot.txt`
- `rounds/2026-12-23-osi-blog-2008-12-22-callaway-rants-about-licensing-snapshot.txt`
- `rounds/2026-12-23-osi-blog-2011-03-17-board-meeting-report-snapshot.txt`
- `rounds/2026-12-23-osi-blog-2013-03-30-osi-licensing-a-year-in-review-snapshot.txt`
- `rounds/2026-12-23-osi-blog-2012-01-09-mozilla-releases-osi-approved-mplv2-snapshot.txt`
- `rounds/2026-12-23-osi-blog-2022-03-10-modern-function-and-role-of-the-osi-board-snapshot.txt`
- `rounds/2026-12-23-osi-blog-2023-03-30-approved-license-registry-project-snapshot.txt`

読んで、写しを置かなかった記事（ACD に当たる新しい論点を見つけなかった）: 2007-09-07 の GPLv3 と LGPLv3 の承認（謝辞）、2010-02-03 の記事（書き手が Public Domain Manifesto に署名したと書く 1 文だけ・§1.599 の末で「測れていない」とした記事）、2016-04-01 の理事を退く人の回顧（会員と sponsor の制度）、2016-09-21 の連邦のソースコードの方針（OSI の一覧を標準として示した）、2019-05-14 の理事会の記事（会長の交代・審査の手順の改善に取り組んでいると 1 文）、2025-10-08 の newsletter（事務局長の交代・暫定の事務局長）、2026-04-23 の新しい事務局長の挨拶（OSAID の作業を続ける・小さな組織の制約）。まだ読んでいない: 2024 年の年末のまとめ、ClearlyDefined の残り、標準必須特許の記事。

## 1.601 理事会の議事録のうち、ライセンスの決定の行が冊に字で引かれていなかった 2017〜2023 年の 9 本を読んだ —— 「改訂の回が多すぎた」は、2018 年の対面の手順の案に却下の理由として一度書かれ、list に出た版にも採られた版にも無い。理事会は 2017 年に、承認しない理由を「OSD に合わない・起草が悪い（曖昧）・増殖」の 3 つと書き、CC0 について「公有の位置づけは多くの法域で定まっていない」「特許の許諾を明示で除くことが論争になった」と書いた

**方法**: 2026-10-17 の掘削の `minutes/` 286 本から、h2t で本文を取り出し、*licen[cs]* を含む 40 字以上の行（1,856 行）を、`git ls-files LICENSES` の .md と .txt 全部の 6 語連鎖に当てた（2026-12-23・scratch の script・モデルなし）。一致が 0 で、決定の語（approv・reject・motion・resolv・defer・table・vote・unanim・pass）を持つ行は 213 行で、109 本の議事録に在った。この節は、そのうち 2017 年以後の 65 行（33 本の頁・うち 2 組は同じ回の議事録が 2 つの頁で在る）を、行の前後ごと読んだ。新しい字を持つ 9 本は、議事録の頁の全体を写しとして置いた（タグを外しただけで、モデルを通していない）。2005〜2016 年の 148 行は読んでいない（議題 155）。

**物差しの対照（65 行を読んで分けた）。**

| 分け | 行の数 | 中身 |
|---|---|---|
| 字も中身も冊に無かった | 13 | 下の表の行（2017-01 の却下の是非と理由・2018 年秋の案・2019 年の任命と決議・2019-06 の理由書・2021-09 の JAM・2023-10 の ICU など） |
| 採られなかった案 | 2 | 6 か月で採決する案（2017-01）・却下の箇条の「改訂の回が多すぎた」（2018 年秋） |
| 中身は既に冊に在る（字が違うだけ） | 26 | NOSA の決議（`ACD-1.0.against.md` の 183 番）・Mulan OWL と YATeam（`ACD-1.0.against-2.md` の 237 番ほか）・CAL・EUPL 1.2・EPL 2.0・BSD+Patent・UCL・CERN OHL・Ritchey・Setup Tooling・手順の採択（§1.590）など。うち 3 行（OLFL・MAPOD4D・W3C 2024）は、対象は冊に在るが細部が新しい |
| 議事の題・運営・加盟団体の申請の行 | 24 | 「Legal Topics」の題だけの行、加盟団体の申請書の「OSI 承認のライセンスを使っている」の行、同じ行の再掲 |

6 語連鎖の物差しは、65 行のうち 50 行（77%）で「未読」と出したが、読む物は無かった。行の数は、読む量の目安にならない。

この率を、ほかの年に当てはめる根拠は弱い。65 行が在る 33 頁のうち、冊か受領文が URL で引いている頁は 4 つだけである（2018 年秋・2019 年春・2019 年秋の対面と、2020-01 の回）。その 4 頁の行は 12 行で、「既に在る」に分けたのは 2 行だった（新しい 5・採られなかった案 1・題や運営 4）。「既に在る」26 行のうち 24 行は、冊が議事録を開いていない回の行である。中身が冊に在ったのは、同じ決定が list の通（委員会の報告・決定の告知・理由書）から冊に入っていたからで、議事録を読んでいたからではない。`ACD-1.0.board-decisions.md` が全文を開いたと書く 36 回の一覧は、冊に日付の形で残っていない。ここでは URL の引用を代わりの目印にした。2005〜2016 年は、委員会の報告が list に出ていた年（§1.592）と、出ていない年とで率が変わるはずで、読むまで「読んでいない」を既定にする（議題 155 の条件）。

| 日付 | 文 | ACD に当たる所 |
|---|---|---|
| 2017-01-11 | [*"Preliminary: Should OSI board ever formally “reject” a license (vs. inaction from failure to approve)? OSI tradition/policy unclear."*](rounds/2026-12-23-osi-board-minutes-2017-01-11-snapshot.txt#L67-L67) | 却下という帰結が在るか |
| 同じ回 | [*"Current reasons for not accepting (“rejecting”)"*](rounds/2026-12-23-osi-board-minutes-2017-01-11-snapshot.txt#L71-L71) として [*"Not OSD compliant"*](rounds/2026-12-23-osi-board-minutes-2017-01-11-snapshot.txt#L72-L72)・[*"Poorly drafted (ambiguous)"*](rounds/2026-12-23-osi-board-minutes-2017-01-11-snapshot.txt#L73-L73)・[*"License proliferation"*](rounds/2026-12-23-osi-board-minutes-2017-01-11-snapshot.txt#L74-L74) | 承認しない理由の、理事会自身の列挙（B1・B10） |
| 同じ回 | 6 か月で採決する案は [*"Will not enact the above, but it was agreed that the OSI will commit to provide a status update within 6 months."*](rounds/2026-12-23-osi-board-minutes-2017-01-11-snapshot.txt#L70-L70) | 決定の期限 |
| 同じ回 | NOSA 2.0 について、1 人の理事の見方（[*"in no way a ‘consensus view’"*](rounds/2026-12-23-osi-board-minutes-2017-01-11-snapshot.txt#L85-L85)）として [*"NASA lawyer was never amenable to revising."*](rounds/2026-12-23-osi-board-minutes-2017-01-11-snapshot.txt#L85-L85) | 直しに応じること |
| 2017-04（春の対面） | CC0 の項に [*"Status of public domain is undefined in many jurisdictions"*](rounds/2026-12-23-osi-board-minutes-2017-04-03-spring-f2f-snapshot.txt#L185-L185) と [*"Explicit restriction on patent license raised controversy on license-review"*](rounds/2026-12-23-osi-board-minutes-2017-04-03-spring-f2f-snapshot.txt#L186-L186) | 公有への献呈と特許（ACD の gap の 2 つ） |
| 同じ回 | [*"Create list of controversies that would lead the Board to decline to approve if unresolved on the list"*](rounds/2026-12-23-osi-board-minutes-2017-04-03-spring-f2f-snapshot.txt#L190-L190) —— 挙がるのは [*"Patent language"*](rounds/2026-12-23-osi-board-minutes-2017-04-03-spring-f2f-snapshot.txt#L191-L191)・[*"Asymmetric terms"*](rounds/2026-12-23-osi-board-minutes-2017-04-03-spring-f2f-snapshot.txt#L192-L192)・[*"Extensibility of terms"*](rounds/2026-12-23-osi-board-minutes-2017-04-03-spring-f2f-snapshot.txt#L193-L193) | OSD の外で承認を控える論点（B7・§8.4 の特許の文） |
| 2018-11（秋の対面） | [*"Proposed rejections (do we want to have formal rejections at all):"*](rounds/2026-12-23-osi-board-minutes-2018-11-fall-f2f-snapshot.txt#L187-L187)。Convertible FSL は [*"Decision: “Withhold approval pending redrafting”"*](rounds/2026-12-23-osi-board-minutes-2018-11-fall-f2f-snapshot.txt#L190-L190) | 却下の代わりの保留（同じ一覧の YetiForce Public License 3.0 は [*"Decision: “Reject”"*](rounds/2026-12-23-osi-board-minutes-2018-11-fall-f2f-snapshot.txt#L193-L193) で、正式な却下も同じ議決で決まった） |
| 同じ回 | 手順の案の却下の箇条 [*"Reject if Board believes license cannot be remedied to guarantee software freedom and/or discussion rejects license for material reasons and/or the license is technically inadequate (e.g. poorly drafted, duplicative etc) and/or too many revision cycles have been needed"*](rounds/2026-12-23-osi-board-minutes-2018-11-fall-f2f-snapshot.txt#L225-L225) | 改訂の回・起草の質・重複 |
| 同じ回 | 同じ案の保留の箇条 [*"Withhold approval if rework is required and submitter appears willing & able to remedy"*](rounds/2026-12-23-osi-board-minutes-2018-11-fall-f2f-snapshot.txt#L226-L226) | 直す意思と力 |
| 同じ回 | 0BSD の改名について [*"Explain rationale for the decision and use as precedent, rather than make a formal “policy statement”"*](rounds/2026-12-23-osi-board-minutes-2018-11-fall-f2f-snapshot.txt#L207-L207) | 理由を前例として残すやり方 |
| 2019-01-10 | [*"Motion (Richard): Approve license review process as formally adopted policy and published document."*](rounds/2026-12-23-osi-board-minutes-2019-01-10-snapshot.txt#L129-L129)（[*"Vote: 9 Yes; 0 No; 0 Abstain."*](rounds/2026-12-23-osi-board-minutes-2019-01-10-snapshot.txt#L132-L132)） | 手順の採択 |
| 2019 年春（対面） | 審査は [*"understood by many as the OSI Board’s main activity, however the work is actually delegated to the License Review Committee."*](rounds/2026-12-23-osi-board-minutes-2019-spring-f2f-snapshot.txt#L162-L162)。委員会は [*"No delegated Board powers, Committee to prepare recommendations to the Board on license approvals and process"*](rounds/2026-12-23-osi-board-minutes-2019-spring-f2f-snapshot.txt#L189-L189) | 誰が決めるか |
| 2019-11（秋の対面） | [*"RESOLVED: While some licenses may apepar obviously inappropriate, trolling efforts, etc., the board agreed it should evluate each licese submitted for review."*](rounds/2026-12-23-osi-board-minutes-2019-11-fall-f2f-snapshot.txt#L288-L288)（綴りは原文のまま） | 出したものは評価される |
| 同じ回 | CAL は [*"As currently submitted the CAL license would not be approved. The License committee will message to the list to explain what the board belives is appropraite scope, and seek modifications to address the Board’s concenrs."*](rounds/2026-12-23-osi-board-minutes-2019-11-fall-f2f-snapshot.txt#L267-L267)（綴りは原文のまま） | 範囲を説明して直しを求めるやり方 |
| 同じ回 | 方針の文の案 [*"It is the OSI’s postion that a user of a software under an open source license must be able to run software without any obligation to the software author or other users."*](rounds/2026-12-23-osi-board-minutes-2019-11-fall-f2f-snapshot.txt#L270-L270)（綴りは原文のまま） | 条件を持たないこと |
| 同じ回 | 委員会の報告 [*"Receive 0 – 2 license review requests per month"*](rounds/2026-12-23-osi-board-minutes-2019-11-fall-f2f-snapshot.txt#L264-L264)、理事会は [*"The board recognized there are issues around communications and consistancy in previous decisions, rationale for decisions, tracking processes, archiving, etc."*](rounds/2026-12-23-osi-board-minutes-2019-11-fall-f2f-snapshot.txt#L289-L289)（綴りは原文のまま） | 審査の量と、過去の決定の一貫性 |
| 2023-03-17 | OLFL について [*"Pam notes that multiple individuals in the license review committee objected to the v1.2 draft, and that those objections were resolved in the v1.3 draft."*](rounds/2026-12-23-osi-board-minutes-2023-03-17-snapshot.txt#L31-L31)。承認は [*"in the special purpose category of licenses"*](rounds/2026-12-23-osi-board-minutes-2023-03-17-snapshot.txt#L32-L32) | 審査の中の改訂で異議が解けた例・特別目的のカテゴリ |
| 同じ回 | [*"Stef suggests that the License Committee draft guidance regarding choice-of-law clauses for publication on the website."*](rounds/2026-12-23-osi-board-minutes-2023-03-17-snapshot.txt#L33-L33) | 準拠法の条 |
| 2023-05-19 | MAPOD4D は [*"The committee has provided markup to the license proposer, who has not responded since January. No Board vote is required at this time. The board also notes that the License Review Process should be amended to clarify that an offramp exists for license proposals that are withdrawn by default."*](rounds/2026-12-23-osi-board-minutes-2023-05-19-snapshot.txt#L40-L40) | 答えない提出の扱い（B14） |
| 2023-10-20 | [*"Pam introduces a discussion of the ICU License, noting that it is a minor variance of the MIT license and that the License Committee recommends its approval. Pamela moves to approve the ICU License. Josh seconds. All present approve."*](rounds/2026-12-23-osi-board-minutes-2023-10-20-snapshot.txt#L33-L33) | 小さな変種の承認 |

**読み。**
- (1) **改訂の回。** 「改訂の回が多すぎた」は、2018 年 11 月の対面の手順の案の、却下の箇条に在る。その回の議決（9 対 0）は、個別のライセンスの決定（Convertible FSL の保留と YetiForce の却下。L0-R は取り下げのため決定なし）についてのもので、手順の案には議決が無い。3 週間後に list へ出た版（2018-12-07）の却下の箇条は、実質でない理由の例として起草の悪さと重複だけを挙げる。全 508 か月の写しに *revision cycle* の語は無い（grep・大小文字を無視）。2019-01-10 に採られた手順（`rounds/2026-12-23-osi-website-archive-2023-03-approval-page-snapshot.txt` の却下の箇条）にも、いまの頁にも無い。採られた手順は、逆に改訂を手順の内に置いた（直す意思と力があれば保留・改訂版は 30 日で決定の日）。2023 年の OLFL は、v1.2 への異議が v1.3 で解けて承認された。ACD が出すのは、確定した 1 つの版である。
- (2) **承認しない理由の列挙。** 2017 年の理事会は、承認しない理由を 3 つ書いた。OSD に合わないこと、起草が悪い（曖昧な）こと、増殖である。2019 年に採られた手順は、後の 2 つを「実質でない理由」（起草の悪さ・重複）にまとめた。ACD が OSD の外で問われるのは、この 2 つである（register の B1 と B10）。
- (3) **CC0 と ACD の gap。** 2017 年春の議事録は、CC0 の項に 2 行を書く。公有の位置づけが多くの法域で定まっていないこと、特許の許諾を明示で除くことが list で論争になったことである。ACD-1.4 は、献呈が働かない法域のための許諾を §4 に持ち（§4.4 は *"granted independently of Section 3, and not as a fallback for it"*）、特許の許諾を §8 に明示する。ACD が gap と呼ぶ 2 つは、理事会が CC0 について自分で書いた 2 つと同じである。
- (4) **OSD の外の論点。** 同じ回は、list で解けなければ承認を控える論点の一覧を作ると書き、特許の文・非対称の条・条の拡張可能性を挙げた。ACD の §8.4 は、ほかの承認済みライセンスに無い形の特許の文である（B7）。この一覧の 1 つ目に当たる。
- (5) **決める仕組み。** 委員会は理事会の権限を持たず、勧告を用意する（2019 年春・2020-05）。理事会は、出されたライセンスを 1 つずつ評価すると決議した（2019 年秋）。答えの無い提出は、取り下げと扱う出口を手順に書くべきだとされた（2023-05）。出した後に答えられることは、手順の前提である（§1.592 の MindTree・§1.600 の 2007 年の告知と同じ線）。
- (6) **条件を持たないこと。** 2019 年秋の方針の文の案は、利用者が作者や他の利用者への義務なしにソフトウェアを走らせられることを、OSI の立場として書く。ACD は条件を持たない。
- (7) **変種。** ICU License は、MIT の小さな変種として承認された（2023）。2020 年の委員長の「小さな変種は別に承認しない」（§1.595）とは、向きが違う。議事録は理由もカテゴリも書かない。変種の扱いは、一様ではない。

**逆側。**
1. 「改訂の回が多すぎた」は採られなかったが、理事会が却下の理由の候補として書いた記録ではある。同じ回は L0-R を個別に扱い、L0-R は多くの改訂を経て、決定が出なかった。議事録が書く理由は改訂の数ではなく、取り下げである（[*"No decision – submitter has withdrawn"*](rounds/2026-12-23-osi-board-minutes-2018-11-fall-f2f-snapshot.txt#L197-L197)・`ACD-1.0.against-2.md` の 249 番）。ACD は 1.0 を `license-discuss` に出し、出す版は 1.7 か 1.8 になる。審査者が版の数を数えることは、ありうる。
2. 2017 年の「承認しない理由」は、議論の覚え書きの箇条である。採られた基準ではない。3 つ目の増殖は、2023 年の手順の改定でカテゴリごと外された（§1.591）。
3. CC0 の 2 行は、誰の発言かも、何のための項かも書かれていない。公有の位置づけが未定だという指摘は、献呈という形そのものへの懸念でもある。ACD の §3.1 は、同じ形を持つ。許諾を別に持つことで足りるかは、この議事録からは出ない。
4. 論点の一覧（特許の文など）が実際に作られたかは、読んだ議事録に無い。
5. 方針の文の案（User Freedom）は、採られていない。同じ段の別の案には、懸念が並ぶ。
6. 2019 年秋の「1 つずつ評価する」は、評価の約束で、承認の約束ではない。同じ回の報告は、審査の請求を月に 0〜2 件と書く。審査者の時間は限られている。
7. 2023-05 の議事録は、過去の承認のいくつかはいま出されれば承認されない、という合意を書く（冊が既に引く）。古い承認を前例として引くことの重さは、その分だけ軽い。
8. この節が読んだのは 2017 年以後だけである。2005〜2016 年の 148 行には、同じ割合なら 30 行ほどの新しい字が在る見込みだが、読んでいない。

**この節が establish しないこと**: 版を重ねたことが審査で問われないこと。ACD の特許の文が「論争」に数えられること、または数えられないこと。2017 年の箇条が、いまの理事会の見方であること。

**反映**: B10 に、2017 年春の対面の CC0 の 2 行（公有の位置づけは多くの法域で定まっていない・特許の許諾を明示で除くことが論争になった）と ACD-1.4 の §4・§8 の対応を、逆側（同じ回が、list で解けなければ承認を控える論点の 1 つ目に特許の文を挙げた・ACD の §8.4 は新しい形の特許の文・CC0 の 2 行は誰の発言か書かれていない）と同じ行で → ドシエ（入口の主張を変えるなら合議） / 議題 136 の逆側（出す版を 1.7 か 1.8 にする計画）に「改訂の回」の経緯（採られなかった・ただし候補として書かれた）→ 統合 / B14 と REVISION-PROTOCOL に、答えない提出の出口（2023-05）→ ドシエ / 議事録の行の固定の一覧と、物差しの直し（77% が偽の未読）→ 機械層（議題 155）/ 本文: なし。**2026-12-28（issue 21741）**: (4) の 3 つの論点（特許の文・非対称の条・条の拡張可能性）を、想定問答 `ACD-1.0.review-responses.md` §3 の末の英語の答えで ACD-1.4 の条に当てた。

読んだ議事録（写し）:
- `rounds/2026-12-23-osi-board-minutes-2017-01-11-snapshot.txt`
- `rounds/2026-12-23-osi-board-minutes-2017-04-03-spring-f2f-snapshot.txt`
- `rounds/2026-12-23-osi-board-minutes-2018-11-fall-f2f-snapshot.txt`
- `rounds/2026-12-23-osi-board-minutes-2019-01-10-snapshot.txt`
- `rounds/2026-12-23-osi-board-minutes-2019-spring-f2f-snapshot.txt`
- `rounds/2026-12-23-osi-board-minutes-2019-11-fall-f2f-snapshot.txt`
- `rounds/2026-12-23-osi-board-minutes-2023-03-17-snapshot.txt`
- `rounds/2026-12-23-osi-board-minutes-2023-05-19-snapshot.txt`
- `rounds/2026-12-23-osi-board-minutes-2023-10-20-snapshot.txt`

読んで、写しを置かなかった議事録（2017 年以後・決定の行が在った残りの 24 本の頁）: 2017-03-29（非対称の条の問いの持ち越し）、2017-07-13 と 2017-08-10（EUPL 1.2 と EPL 2.0 の承認）、2017 年秋の対面（NOSA の決議・冊が既に引く）、2018-10-11（委員長が時間を取れていない・審査の事務の人を雇う・C-FSL は合意に達していない）、2018-12-13、2019-02-14、2019-04-11、2019-06-14（委員会は承認ごとに理由書を出すと決めた・LBNL BSD を legacy で承認）、2019-08-16（CAL 1.0 の承認を保留）、2020-01 と 2020-03 の回（どちらも、同じ中身の頁が 2 つの名で在る）、2020-05-11（手順を見直す作業部会の提案を委員長に認めた・10 対 0）、2020-06-12、2020-10-16、2021-05-21・2021-06-25・2021-09-17（YATeam・Ritchey の不承認、ZPL 2.1 と JAM の承認）、2022-06-17、2023-09-15（Mulan OWL と YATeam の却下・冊が既に引く）、2024-08-16（W3C は同じライセンス・Setup Tooling の却下）、2025-03-21。新しい字を持つものは、次の節で写しを置く。

## 1.602 理事会の議事録の 2010〜2016 年の帯を読んだ（写し 8 頁）—— 理事会は 2015 年に「審査でライセンスが使われているかを見るべきか」「使われていないライセンスを保護観察に置くか」を問い、決めなかった。2011 年の会長は、list の議論が足りなければ提出者が人を招く、OSI は代わりに押さない、と述べた。2012 年の委員会の担当は、CC0 の結果に自信が無いと書いた

**方法**: §1.601 と同じ測りの、2010〜2016 年の分（決定の語を持ち、冊と受領文の 6 語連鎖に一致が 0 の行 54 行）を、行の前後ごと読んだ。新しい字を持つ 8 頁は、頁の全体を写しとして置いた（§1.601 と同じ作り方）。議事録は発言を要約の形で書く。引用は議事録の字で、発言者の字ではない。役は、議事録が書く形（*Mr.*・*Ms.* と姓、委員会の名）だけを書く。

| 日付 | 文（議事録の字） | ACD に当たる所 |
|---|---|---|
| 2015-09-09 | eCos の legacy の承認の段に [*"Should the OSI include in their evaluations the status of the lciense, i.e. is it in use?"*](rounds/2026-12-23-osi-board-minutes-2015-09-09-snapshot.txt#L52-L52)（綴りは原文のまま）、[*"Ideally licenses submitted should be those actually under consideration for actual software."*](rounds/2026-12-23-osi-board-minutes-2015-09-09-snapshot.txt#L54-L54)、[*"Is there merit to putting unused licenses on probation?"*](rounds/2026-12-23-osi-board-minutes-2015-09-09-snapshot.txt#L55-L55) | B2（使用を審査に入れるか） |
| 同じ段 | [*"Some concern was expressed about how such an approach might cultivate use of non-OSI approved licenses."*](rounds/2026-12-23-osi-board-minutes-2015-09-09-snapshot.txt#L53-L53) | B2 の逆側（使用を求めると、未承認のライセンスの使用を育てる） |
| 2011-05-04 | 承認の手順について会長の Tiemann 氏: [*"If there is not, the submitters of the license should invite more people to comment. We don't push on their behalf since we don't want to support license proliferation and we don't want to add more licenses without a strong community consensus."*](rounds/2026-12-23-osi-board-minutes-2011-05-04-snapshot.txt#L85-L85) | list が静かなとき（B2・B14） |
| 同じ回 | [*"the license committee has been very informally defined as everyone who participates on the mailing lists"*](rounds/2026-12-23-osi-board-minutes-2011-05-04-snapshot.txt#L85-L85) | 誰が「委員会」か |
| 2012-04-04 | 委員会の担当の Fogel 氏の報告: [*"Added agenda item for face-to-face meeting to talk about how we do license review, spurred by CC0 result (in which I do not have confidence)."*](rounds/2026-12-23-osi-board-minutes-2012-04-04-snapshot.txt#L76-L76) | CC0 の審査の結果の重さ |
| 同じ回 | New Business の段で、Fogel 氏が対面の議題に挙げたい項目として: [*"We get a lot of feedback, often very useful, but the actual number of qualified lawyers chiming in is very small. If we had professional help, would the CC0 outcome have been the same?"*](rounds/2026-12-23-osi-board-minutes-2012-04-04-snapshot.txt#L123-L123) | B1（list に法律家が少ない） |
| 同じ回 | [*"New FAQ entries on public domain and CC0, due to increasing frequency of inquiries."*](rounds/2026-12-23-osi-board-minutes-2012-04-04-snapshot.txt#L72-L72) | 公有への需要 |
| 同じ回 | [*"iSEEEULA 1.0 submitted and rejected pretty quickly (it’s not really a license, and the submitters never answered why an existing license wouldn’t do)"*](rounds/2026-12-23-osi-board-minutes-2012-04-04-snapshot.txt#L74-L74) | B10（既存のライセンスで足りない理由に答えること） |
| 2012-02-01 | Fogel 氏の報告: [*"For the most part, I’m not participating, except to help Clark through the moderation queue, because I don’t want to encourage license proliferation."*](rounds/2026-12-23-osi-board-minutes-2012-02-01-snapshot.txt#L76-L76) | 決める側が新しいライセンスの議論に加わらない理由 |
| 2011-06-08 | Python の一連のライセンスへの答え: [*"we could approve them as-is, but we'd like to suggest some improvements, both to avoid license proliferation and to avoid certain unnecessary complexities in one of the proposed licenses."*](rounds/2026-12-23-osi-board-minutes-2011-06-08-snapshot.txt#L93-L93) | 承認できても直しを勧める（増殖・複雑さ） |
| 2011-11-12（対面） | Fogel 氏が、いまなら承認されそうにない承認済みのライセンス（例は CPAL-1.0）を挙げ、承認の一覧から取り下げる仕組みが在るかを問うたのに対して（*this* は取り下げを指す）[*"Mr. Radcliffe expressed that this is dangerous because OSI’s list of approved licenses is often referred to in contracts."*](rounds/2026-12-23-osi-board-minutes-2011-11-12-f2f-snapshot.txt#L80-L80) | 承認は取り下げにくい |
| 2010-02-27（対面） | [*"Mr. Nelson mentioned that when a license has no constituency and no one to defend it (the license), it should be deprecated. But Mr. Phipps mentions that's hard to do especially when it cannot be established whether it is being used or not."*](rounds/2026-12-23-osi-board-minutes-2010-02-27-f2f-snapshot.txt#L60-L60) | 擁護する人と使用（B2） |
| 同じ回 | [*"Mr. Phipps made a counterpoint that the licensing committee is primarily a US focused committee today."*](rounds/2026-12-23-osi-board-minutes-2010-02-27-f2f-snapshot.txt#L122-L122)。行動の項に [*"Having a license committee of lawyers if needed"*](rounds/2026-12-23-osi-board-minutes-2010-02-27-f2f-snapshot.txt#L129-L129) | 委員会の構成（法域・法律家） |
| 2016 年秋（対面） | code.gov についての文の案 [*"“The OSI cannot recommend the software distributed at code.gov as we cannot assume the open source software development community that the licenses attached guarantee software freedom.”"*](rounds/2026-12-23-osi-board-minutes-2016-fall-f2f-snapshot.txt#L83-L83)（語の誤りは原文のまま） | 承認されていない形で出されたソフトウェアの扱い |

**読み。**
- (1) **B2 —— 使用を審査に入れるかは、理事会が問うて決めなかった問いである。** 2015 年の議事録は、審査でライセンスが使われているかを見るべきか、出すのは実際のソフトウェアに使うつもりのものであるべきではないか、使われていないライセンスを保護観察に置くか、と並べる。同じ段に、そうすると未承認のライセンスの使用を育てる、という懸念が在る。その回の議決は、7 月の議事録の承認、eCos の legacy の承認（同じ文の動議が 2 度載る）、Snowdrift.coop の incubation の提案の承認で、この問いへの議決は無い。続く 5 回の議事録（2015-10 から 2016-02）に、*probation* も *unused* も出ない。8 年後の勧告は、新しいライセンスに「他の人が使いうる例」を求めた（§1.591）。求めたのは使われていることではなく、使いうることである。いまの頁は、その項も持たない。ACD の利用者はこのリポジトリ 1 件である。使用を要件にしないことには、理事会の中に理由が在った。新しいライセンスは、承認の前には使われにくい。
- (2) **list が静かなとき。** 2011 年の会長は、list の議論が足りなければ提出者がもっと人を招く、と手順を述べた。OSI は代わりに押さない。理由は、増殖を支えたくないことと、強い合意なしにライセンスを足したくないことである。ACD の 1.0 への返信は、アーカイブに無い。この記録に従えば、次の一手は提出者の側に在る。招くのは Steward であるオーナーで、B14 の下では、招く文もオーナーが自分の言葉で書く。
- (3) **CC0 の結果は、決める側の中で揺れていた。** CC0 の審査（`review-precedents.md` §1.138）の直後、委員会の担当は、その結果に自信が無いと理事会へ書き、list に加わる法律家が少ないこと、専門家の助けが在れば結果は同じだったか、と問うた。同じ報告は、問い合わせが増えたので公有と CC0 の FAQ を足した、と書く。5 年後の議事録（§1.601 の 2017 年春）は、CC0 の項に、公有の位置づけと特許の除外の 2 行を書く。CC0 が承認に至らなかったことを、公有に近い形への OSI の定まった答えとして読むのは強すぎる。
- (4) **B10 —— 既存のライセンスで足りない理由。** 2012 年に、提出が早く却下された理由の 1 つは、既存のライセンスで足りない理由に提出者が答えなかったことだった。いまの頁の「gap を説明する」「比べる」の項（§1.591）の、理事会の議事録に在る古い形である。同じ年の担当は、Clark Evans 氏の新しい permissive の案（帰属の条件を足したもの）の議論に、増殖を励ましたくないので、moderation の手助けのほかはほとんど加わっていないと報告した。ACD への沈黙には、この向きの沈黙が含まれうる。
- (5) **承認できても、直しを勧める。** 2011 年の Python の件は、そのまま承認できる提出に、増殖と不要な複雑さを避ける直しを勧めた。審査は、合否だけでなく、短くする・既存のものへ寄せる、という向きの助言を含む。
- (6) **委員会の構成。** 2010-02-27 の議事録は、理事会のオブザーバー（*Board Observer*）だった Phipps 氏が、委員会はいま主に米国に重心を置く（*US focused*）と述べた、と記す。行動の項には、要るなら法律家の委員会を、と在る。ACD は、複数の法域の読みを自分で用意している（`ACD-1.0.jurisdictions.md`）。審査の側に米国の外の法の読み手が少ないなら、その材料は読まれにくいが、足りない所を埋める材料でもある。
- (7) **承認の外に在るソフトウェア。** 2016 年の文の案は、ライセンスが software freedom を保証すると請け合えないソフトウェアを、OSI は勧められないと書く。連邦政府の作品には、著作権が無く公有に在るものが多い。この案に従えば、承認された字を持たない公有の作品も「勧められない」側に入りうる、と我々は読む（案は公有に触れず、保留とされた。OSI が採った立場ではない —— 逆側 7）。ACD が承認を求める理由（献呈された作品が、承認された字の下に在ると言えること）に当たる。

**逆側。**
1. 2015 年の 3 つの問いは、eCos という使われているライセンスを legacy で承認する段に在る。新しいライセンスの審査についての問いとは限らない。問いを立てたのが誰かも、議事録は書かない。
2. 「使用を求めると未承認のライセンスの使用を育てる」は懸念として書かれただけで、理事会がそれを理由に使用を要件から外した、という記録ではない。§1.592 の 2007 年の委員会の報告は、使われていないことを却下の勧告の理由に書いた。
3. 2011 年の会長の文は、強い合意なしにライセンスを足したくない、とも言う。招いても人が来なければ、合意は無い。この文は、ACD に手順を示すと同時に、越えるべき線（強い合意）も示す。15 年前の手順の説明で、いまの頁は「合意」をこの形では書いていない。
4. Fogel 氏の「自信が無い」は、結果のどこに自信が無いのかを書いていない。同氏は 1 か月前の理事会に、4a 条を理由に不承認を勧めると報告し、[*"We could just take no action, since Creative Commons withdrew the application after seeing the problems with 4a."*](rounds/2012-03-07-osi-board-minutes-cc0-outcome-observed.txt#L6-L6) とも書いた。自分の勧めた帰結への疑いとは読めるが、承認すべきだったという意味とは限らない。CC0 は、提出者の取り下げで終わった。理事会が却下を議決した記録は、この写しには無い。
5. iSEEEULA は、議事録が「実はライセンスではない」と書く提出である。却下の理由を、答えなかったことだけに置くのは選り好みになる。
6. 2010 年の「主に米国に重心を置く」（*US focused*）は、2010 年の委員会についての、理事会のオブザーバー 1 人の発言で、委員の国籍や居所までは書いていない。いまの委員会の構成は、この議事録からは出ない。
7. code.gov の文は案で、選挙のため保留と続く。採られた立場ではない。公有の作品についての文だ、というのは我々の読みで、議事録は「付いているライセンス」としか書かない。
8. 54 行のうち、写しを置いたのは 8 頁の行である。残りの頁（2010-01・2010-02・2011-11-02・2011-12・2012-01・2012-03・2012-11・2013 年の 3 回・2014 年の 2 回・2015-06・2015 年秋・2016 年の 3 回）は、行を読んだだけで、頁の全体は読んでいない。

**この節が establish しないこと**: いまの理事会が使用を審査に入れないこと。人を招けば合意が得られること。CC0 がいま出されれば承認されること。OSI が公有の作品を勧めないという立場を採ったこと。

**反映**: B2 に、2015-09-09 の 3 つの問いと、同じ段の懸念と、議決が無かったこと・後の 5 回に続きが無いこと・2023 年の勧告は「使いうる例」だったことを 1 つの行で → ドシエ / B14 と `PEER-REVIEW-WATCH.md` に 2011-05-04 の会長の文（list が静かなら提出者が人を招く・逆側は「強い合意」）→ ドシエ、オーナーにしかできない行為の一覧（`list_open_items.py`）に「人を招く」→ 統合 / `review-precedents.md` §1.138 と against の CC0 の行に 2012-04-04 の Fogel 氏の 2 文（逆側 4 つき）→ ドシエ / B10 に iSEEEULA の行（逆側 5 つき）→ ドシエ / B1 に「list に法律家が少ない」（2012）と「要るなら法律家の委員会」（2010）→ ドシエ / 本文: なし。

読んだ議事録（写し）:
- `rounds/2026-12-23-osi-board-minutes-2010-02-27-f2f-snapshot.txt`
- `rounds/2026-12-23-osi-board-minutes-2011-05-04-snapshot.txt`
- `rounds/2026-12-23-osi-board-minutes-2011-06-08-snapshot.txt`
- `rounds/2026-12-23-osi-board-minutes-2011-11-12-f2f-snapshot.txt`
- `rounds/2026-12-23-osi-board-minutes-2012-02-01-snapshot.txt`
- `rounds/2026-12-23-osi-board-minutes-2012-04-04-snapshot.txt`
- `rounds/2026-12-23-osi-board-minutes-2015-09-09-snapshot.txt`
- `rounds/2026-12-23-osi-board-minutes-2016-fall-f2f-snapshot.txt`

## 1.603 §1.601 が写しを置かなかった理事会の議事録 6 頁（2018〜2024）—— 委員会は 2019 年に、承認ごとに理由書を出すと決めた。理事会は 2020-05 に、手順を見直す作業部会の提案を委員長に認めた。2018 年の委員長は時間を取れておらず、2021 年の理事会は、手順の支えをもっと見えるようにできないかと問うた

**方法**: §1.601 の末に「新しい字を持つものは、次の節で写しを置く」と書いた頁のうち、ACD に当たる字を持つ 6 頁を、§1.601 と同じ作り方で写しにした。行は §1.601 の測りで拾った行と、その前後である。議事録は発言を要約の形で書く。

| 日付 | 文（議事録の字） | ACD に当たる所 |
|---|---|---|
| 2018-10-11 | [*"Richard is nominally chairing this but has had very little time for it"*](rounds/2026-12-23-osi-board-minutes-2018-10-11-snapshot.txt#L84-L84)。続けて [*"Motion: Retain services of a person for up to $500/month for license review administrator (Patrick)"*](rounds/2026-12-23-osi-board-minutes-2018-10-11-snapshot.txt#L89-L89) | 審査を担う人の時間 |
| 同じ回 | [*"Discussion of “For Approval: Convertible Free Software License, Version 1.1 (C-FSL v1.1)” has not reached a positive consensus at this point"*](rounds/2026-12-23-osi-board-minutes-2018-10-11-snapshot.txt#L103-L103) | 合意に達しない提出の扱い（翌月に「書き直しまで保留」・§1.601） |
| 2019-06-14 | [*"Pam explained that the Licensing Committee had decided to issue a rationale document with each license approval, and since CAL would be the first approval with a substantial rationale document the Committee sought the Board’s consent before proceeding."*](rounds/2026-12-23-osi-board-minutes-2019-06-14-snapshot.txt#L91-L91) | 承認には理由書が付く |
| 2020-05-11 | [*"Authorize Pam to move forward with a proposal for a working group to review of the License Review Process."*](rounds/2026-12-23-osi-board-minutes-2020-05-11-snapshot.txt#L229-L229)（[*"Vote: Yes 10, No 0, Abstain 0"*](rounds/2026-12-23-osi-board-minutes-2020-05-11-snapshot.txt#L232-L232)） | 手順の見直しの始まり（§1.593 の 2020-07 の設置の文の元） |
| 同じ回 | [*"Continue the License committee with Pam (Chair), Elana, Chris, Hong Phuc, Patrick as members and no delegated board powers."*](rounds/2026-12-23-osi-board-minutes-2020-05-11-snapshot.txt#L378-L378) | 委員会は勧告を用意し、決めるのは理事会 |
| 2021-06-25 | Ritchey について [*"Resolved that it is the opinion of the OSI that the Ritchey Permissive License v11 does not conform to the OSD and assure software freedom and the license is therefore not approved as an Open Source Initiative Certified license."*](rounds/2026-12-23-osi-board-minutes-2021-06-25-snapshot.txt#L59-L59) | 不承認の決議の型（OSD と software freedom） |
| 同じ回 | ZPL 2.1 について [*"This is now a reusable license and the old one is deprecated"*](rounds/2026-12-23-osi-board-minutes-2021-06-25-snapshot.txt#L53-L53)。その次の議題（Ritchey の不承認・全会一致）の議決のすぐ後の行に [*"Are there ways for us to better highlight how supportive our process is?"*](rounds/2026-12-23-osi-board-minutes-2021-06-25-snapshot.txt#L62-L62) | 再利用できる版の legacy 承認（区分は *Licenses That Are Redundant With More Popular Licenses*。承認の理由は書かれていない）・手順の見え方 |
| 2021-09-17 | [*"to accept the license review committee’s recommendation to approve JAM license."*](rounds/2026-12-23-osi-board-minutes-2021-09-17-snapshot.txt#L56-L56) | 委員会の勧告を受け入れる形 |
| 2024-08-16 | [*"Vote was taken on W3C license as being the same license, with alternate copyright holders: Pam propose. Carlo seconded. No objections."*](rounds/2026-12-23-osi-board-minutes-2024-08-16-snapshot.txt#L26-L26) | 字が同じで著作権者だけが違うライセンス |

**読み。**
- (1) **理由書。** 2019 年から、委員会は承認ごとに理由書を出す。ACD が承認に進むなら、理由書に書ける形で、OSD への適合と、既存のライセンスとの差（gap）を出しておく必要がある。提出の材料（`SUBMISSION-MATERIALS.md`）は、その下書きになる形で作る。
- (2) **審査を担う人の時間。** 2018 年の委員長は時間を取れておらず、理事会は、審査の事務を担う人に月 500 ドルまでで頼む動議を可決した（賛成 8・反対 0。職務の説明を作り、案を理事会へ持ち帰ることが宿題とされた。実際に頼んだかは、この議事録には無い）。§1.601 の 2019 年秋の報告は、審査の請求を月に 0〜2 件と書く。少ない件数でも、読む人の時間は足りていなかった。長い本文と大きな材料は、この制約に当たる（議題 114・議題 116 の、効果を変えずに短くするという決定と同じ向き）。
- (3) **手順の見直しの鎖。** 2018-11 の案（§1.601）、2019-01 の採択、2020-05 の作業部会の議決、2020-07 の設置（§1.593）、2023 年の勧告と改定（§1.591）と続く。オーナーが待っているルールの改定は、この鎖の次の輪である。
- (4) **再利用できる形。** ZPL 2.1 について、議事録は *"This is now a reusable license"* と書く。ただし議決は legacy の承認で、カテゴリは *"Licenses That Are Redundant With More Popular Licenses"* である。再利用できることが承認の理由だったとは、議事録は書かない。§1.596 の Nelson 氏 2009（当事者の名を書いたライセンスは再利用できない）の、理事会の側の続きである。ACD の本文は、当事者の名を持たない。
- (5) **同じ字。** W3C の 2024 年の件は、字が同じで著作権者だけが違うものを「同じライセンス」として扱った。§1.595 の委員長の文（小さな変種は別に承認しない）と、§1.601 の ICU（MIT の小さな変種を承認）の間に在る例である。

**逆側。**
1. 議事録の字は「承認ごと」だが、理由書は不承認の勧告にも付いた。当の CAL について 2019-06-27 に list へ出た理由書は、不承認の勧告に付いたもので（`rounds/2019-04-license-review-cal-approval-observed-18of61.txt`）、2021 年の Ritchey の不承認にも、議事録には決議の 1 文しか無いが、2021-06-22 に list へ出た理由書が在る（`rounds/2021-06-license-review-ritchey-committee-rationale-poorly-drafted-observed.txt`）。
2. 「時間を取れていない」は 2018 年の 1 人の委員長についての行で、いまの委員会の状態ではない。
3. 2020-05 の議決の前の議論は、非公開の会で行われ、書かれていない。作業部会が何を直すつもりだったかは、2020-07 の設置の文（§1.593）に在る。
4. 「手順の支えを見えるようにできないか」は、問いの 1 行で、答えは「道具がよくなれば」の 1 行だけである。
5. JAM の行は理由を書かず、W3C の行は「同じライセンスで、著作権者の名だけが替わる」とだけ書く。詳しい理由は、どちらも委員会の勧告に付いた理由書に在る（JAM は Chestek 氏 2021-09-12・`rounds/2021-09-12-license-review-jam-committee-rationale-observed.txt`、W3C は同氏 2024-08-12・`rounds/1999-2024-license-review-w3c-software-license-observed-6of7.txt`。W3C の理由書は、OSI の過去の決定と SPDX との一貫性を挙げる）。ACD に当たる読みは、我々が並べたものである。

**この節が establish しないこと**: ACD の審査に理由書が付くこと。審査者の時間が足りないことが、長い提出の不利になること（そう読めるだけである）。

**反映**: B14 と REVISION-PROTOCOL に、手順の見直しの鎖（2018-11 → 2019-01 → 2020-05 → 2020-07 → 2023）を 1 行で → 統合（PEER-REVIEW-WATCH の観測の対象と一緒に）/ 入口の提出の材料の作り方に「理由書に書ける形」（2019-06-14）→ ドシエ / against の長さの行に、審査を担う人の時間（2018-10-11・逆側 2 つき）→ ドシエ / 本文: なし。

読んだ議事録（写し）:
- `rounds/2026-12-23-osi-board-minutes-2018-10-11-snapshot.txt`
- `rounds/2026-12-23-osi-board-minutes-2019-06-14-snapshot.txt`
- `rounds/2026-12-23-osi-board-minutes-2020-05-11-snapshot.txt`
- `rounds/2026-12-23-osi-board-minutes-2021-06-25-snapshot.txt`
- `rounds/2026-12-23-osi-board-minutes-2021-09-17-snapshot.txt`
- `rounds/2026-12-23-osi-board-minutes-2024-08-16-snapshot.txt`

## 1.604 CC0 の審査の後の理事会（2012〜2013 年の議事録 6 頁）—— 理事会は 2012-05 に「OSD は CC0 の過程で出た懸念に答えていない」と書き、方針を変えるなら正式に記録して公表する形で、とした。2013 年には、増殖を禁じる書かれた規則が無いまま承認が遅れた例（CeCILL）と、ライセンスの無いコードの問題を論じた

**方法**: §1.602 の逆側 8 で「行を読んだだけで、頁の全体は読んでいない」と書いた 2012〜2016 年の議事録を、語（*public domain*・*CC0*・*proliferation*・*categor*・*deprecat*・*retire*）で当て直した。当たった行のうち、冊に字が無かった 6 頁を、頁の全体の写しとして置いた（§1.601 と同じ作り方）。2012-03-07 の頁（CC0 の帰結）と 2015-10-14 の頁（Free Public License）は、冊が既に引いているので置いていない。

| 日付 | 文（議事録の字） | ACD に当たる所 |
|---|---|---|
| 2012-05-20（対面） | [*"General discussion of how OSD doesn’t address the concerns that came up in the CC0 process."*](rounds/2026-12-23-osi-board-minutes-2012-05-20-f2f-snapshot.txt#L64-L64) | CC0 が残した問い（公有への献呈と特許を、OSD がどう扱うか） |
| 同じ回 | [*"If License Review policies are going to be reiterated or changed, this should happen in a more formal and clearly recorded and publicized way."*](rounds/2026-12-23-osi-board-minutes-2012-05-20-f2f-snapshot.txt#L65-L65) | 方針の変更は、記録して公表する形で |
| 2012-11-10 | [*"Mr. Milinkovich pointed out that corporate members care most about OSD and license certification process. The more secure, transparent, responsive, and better governed that process is, the more willing they’ll be to support us."*](rounds/2026-12-23-osi-board-minutes-2012-11-10-snapshot.txt#L40-L40) | 承認の手順の確かさ |
| 同じ回 | 理事会の委員会と作業部会を分ける例として [*"final approval of a license"*](rounds/2026-12-23-osi-board-minutes-2012-11-10-snapshot.txt#L63-L63) | 最終の承認は理事会の側 |
| 2012-12-05 | [*"Mr. Phipps had a conversation with GitHub after Mr. Milinkovich approached them about the problem of unlicensed code on their platform."*](rounds/2026-12-23-osi-board-minutes-2012-12-05-snapshot.txt#L72-L72)。同じ発言で [*"the license proliferation report is out of date since it doesn’t cover a number of modern licenses that should be included, such as MPL 2."*](rounds/2026-12-23-osi-board-minutes-2012-12-05-snapshot.txt#L72-L72) | ライセンスの無いコード・増殖の報告の古さ |
| 2013-01-02 | [*"Mr. Phipps believes that it’s partly generational. There is a new generation of open source developers that doesn’t care about licensing agreements."*](rounds/2026-12-23-osi-board-minutes-2013-01-02-snapshot.txt#L98-L98)。[*"Our FAQ currently assumes that you want to use a license but it never says why you should license your code."*](rounds/2026-12-23-osi-board-minutes-2013-01-02-snapshot.txt#L98-L98) | ライセンスの取り決めを気にしない、と Phipps 氏が見た新しい世代の開発者（条件を付けずに出したい、という意図は議事録に無い） |
| 2013-03-06 | [*"process for discussion of revision of license-review process, including formalizing proliferation criteria, updating OSD, and simplification of license categories."*](rounds/2026-12-23-osi-board-minutes-2013-03-06-snapshot.txt#L72-L72) | 手順の改定（増殖の基準・OSD・カテゴリ）が 2013 年の議題だった |
| 同じ回 | [*"Mr. Michlmayr said that he’d first like to see the publication of a license committee report, as had been done in the past. This would give the community (i.e. license-review) a chance to comment formally before the board makes a vote."*](rounds/2026-12-23-osi-board-minutes-2013-03-06-snapshot.txt#L76-L76) | 委員会の報告を先に公開して、list が意見を言える形 |
| 同じ回 | Open Data Definition の支持について [*"Ms. Bryant asked whether endorsing the Open Data Definition would set a precedent and lead to requests for endorsement from other organizations and efforts, such as Open Science and Open Hardware."*](rounds/2026-12-23-osi-board-minutes-2013-03-06-snapshot.txt#L75-L75) | ソフトウェアの外へ出ることについての Bryant 氏の問い（同じ段は、複数の理事が支持に賛成したこと、Phipps 氏にも懸念が在ったこと、時間が足りず後日に回す提案で終わったことを記す） |
| 2013-05-01 | CeCILL 2.1 について [*"Villa said that part of the reason CeCILL hasn't been approved in the past is that it feels like a violation of our proliferation report."*](rounds/2026-12-23-osi-board-minutes-2013-05-01-snapshot.txt#L73-L73) | Villa 氏の説明では、増殖の報告に反するように感じられることが、それまで承認されなかった理由の一部だった。議事録は続けて、増殖についての書かれた規則は無い、と記す |
| 同じ回 | [*"Phipps expressed his opinion that CeCILL was not duplicative when it was first introduced. It was the only license that was enforceable in French courts."*](rounds/2026-12-23-osi-board-minutes-2013-05-01-snapshot.txt#L76-L76) | 重複でないことの理由が、法域で働くことだった（Phipps 氏の意見で、最初に出た時についての話である。議事録は続けて [*"Since then, EUPL has come along but CeCILL was unique and pioneering."*](rounds/2026-12-23-osi-board-minutes-2013-05-01-snapshot.txt#L76-L76) と記す） |
| 同じ回 | [*"Villa mentions his long-term plan to make the categories obsolete and move to an evidence-based system."*](rounds/2026-12-23-osi-board-minutes-2013-05-01-snapshot.txt#L77-L77) | カテゴリをやめるという、Villa 氏の長期の計画（2023 年の告知は、当時の分類はもう要らないとしてタグの仕組みを採る予定と書き、あわせて Rejected・Approved・Preferred の 3 区分の案を挙げる・§1.591） |

**読み。**
- (1) **CC0 が残した問い。** CC0 の審査の 3 か月後、理事会は、OSD が CC0 の過程で出た懸念に答えていないと書いた。§1.602 の 2012-04 の文（委員会の担当は CC0 の結果に自信が無い）、§1.601 の 2017 年春の 2 行（公有の位置づけ・特許の除外）と合わせると、理事会は 5 年のあいだ、公有への献呈と特許をどう扱うかを、解けていない問いとして持っていた。ACD-1.4 は、献呈に許諾を並べ（§4）、特許の許諾を明示する（§8）。その問いに、本文の側から答えを出す形である。
- (2) **方針は記録して公表する。** 理事会は、審査の方針を言い直すか変えるなら、正式に記録して公表する形で、とした。ACD の審査で、頁に無い基準（たとえば使われていること）が持ち出されたら、頁の字に当てて尋ねる根拠になる。逆に、予告されたルールの改定が頁に出れば、それが基準である。
- (3) **増殖は、書かれた規則ではなかった。** CeCILL 2.1 は、OSD に合うのに、増殖の報告に反するように感じられて承認が遅れた。2013 年の委員会の担当は、書かれた規則が無いと認めて承認を提案し、通った。同じ人は、増殖の基準を正式にすることを議題に挙げた（2013-03）。10 年後の改定は、増殖のカテゴリを外した（§1.591）。register の B10（新しいライセンスを承認するだけの gap）は、書かれた規則としては「gap を説明する」「比べる」の 2 項だけになっている。
- (4) **法域で働くこと。** CeCILL が重複でないとされた理由は、フランスの裁判所で執行できる唯一のライセンスだったことである。ACD の、献呈が働かない法域のための許諾（§4）と、法域ごとの読み（`ACD-1.0.jurisdictions.md`）は、同じ型の理由になる。〔2026-12-24 訂正（採掘・ドシエの PR 17712 と Codex の記録 CQ17R0054 の指摘と同じ型）: この (4) の「重複でないとされた理由」は読み過ぎだった。議事録が記すのは、Phipps 氏 1 人の意見（*"Phipps expressed his opinion that …"*）で、理事会がそれを承認の理由にしたとは書いていない。動議の根拠として記されているのは、list で審査されて OSD に合うとされたことである。言えるのは「承認の席で、理事の 1 人が法域で働くことを重複でない理由として述べた」まで。表の右の欄の「重複でないことの理由が、法域で働くことだった」も同じ限りで読む。〕
- (5) **ライセンスの無いコード。** 2012〜2013 年の理事会は、ライセンスを付けずに公開する開発者の増加を問題と見た。条件を何も付けたくない作者に、OSI が勧められる承認済みの字は少ない。ACD は、条件を付けたくない作者に向く。ただし議事録が言うのはライセンスの取り決めを気にしない開発者のことで、その人たちが条件を付けたくないと思っている、とは書いていない。
- (6) **ソフトウェアの外。** Open Data Definition の支持を Villa 氏が提案し、複数の理事が賛成した（[*"Several board members agreed with endorsing the Open Data Definition."*](rounds/2026-12-23-osi-board-minutes-2013-03-06-snapshot.txt#L75-L75)）。Bryant 氏は前例になるかを問い、Phipps 氏も懸念を持ち（中身は書かれていない）、時間が無いので後日に回された。言えるのは、ソフトウェアの外の定義を支持することに、問いや懸念を述べた理事が 2013 年に居た、までである（§1.595 の Mulan OWL の線）。

**逆側。**
1. 2012-05 の 1 行は、「懸念」の中身を書かない。OSD が答えていないのは、特許の除外かもしれず、公有という形かもしれず、審査のやり方かもしれない。ACD が答えになる、というのは我々の読みである。
2. 「記録して公表する形で」は、理事会の中の合意の箇条で、審査者を縛る規則ではない。頁に無い懸念を審査者が述べることは、止められない（2017 年春の理事会は、OSD の外で承認を控える論点の一覧を作ると書いた・§1.601）。
3. CeCILL 2.1 は、list で審査されて OSD に合うとされ（同じ段）、法域の理由（フランスの裁判所）が在った。「書かれた規則が無い」ことが効いたのは、その 2 つが揃っていたからである。ACD は、まだ審査を受けていない。〔2026-12-24 訂正（採掘・ドシエの PR 17712 と Codex の記録 CQ17R0054 の指摘と同じ型）: 「その 2 つが揃っていたから」は、議事録に無い因果を足していた。議事録から言えるのは、2 つ（list の審査で OSD に合うとされたこと・1 人の理事が述べた法域の理由）が同じ回の記録に在る、までである。〕
4. 増殖のカテゴリは外れたが、「比べる」「gap」の項は残る。増殖の懸念が、審査者の判断から消えたとは言えない（§1.602 の 2012-02 の担当は、増殖を励ましたくないので、Clark Evans 氏の新しい permissive のライセンスの議論には、投稿の承認待ちの手伝いのほかは、ほとんど加わっていないと報告した）。
5. ライセンスの無いコードへの理事会の答えは、「ライセンスを付ける理由を FAQ に書く」だった。条件の無い新しい字を用意する、ではない。
6. 6 頁は、語で当てた行から選んだ。語を持たない判断は拾えていない。

**この節が establish しないこと**: OSD が CC0 の懸念にいまも答えていないこと（2012 年の 1 行である）。ACD がその答えとして受け取られること。増殖が審査で問われないこと。

**反映**: B10 に、2012-05-20 の 1 行（OSD は CC0 の過程で出た懸念に答えていない）を、§1.601 の 2017 年春の 2 行・§1.602 の 2012-04 の文と同じ行に（逆側 1 つき）→ ドシエ / B10 に CeCILL 2.1 の経緯（増殖の報告に反するように感じられたが書かれた規則は無い・逆側 3 つき）→ ドシエ / 入口の承認されるべき理由の「法域」の項に、CeCILL が重複でないとされた理由（フランスの裁判所で執行できる）→ ドシエ / REVISION-PROTOCOL に「方針の変更は記録して公表する形で」（2012-05-20・逆側 2 つき）→ 統合 / 本文: なし。

読んだ議事録（写し）:
- `rounds/2026-12-23-osi-board-minutes-2012-05-20-f2f-snapshot.txt`
- `rounds/2026-12-23-osi-board-minutes-2012-11-10-snapshot.txt`
- `rounds/2026-12-23-osi-board-minutes-2012-12-05-snapshot.txt`
- `rounds/2026-12-23-osi-board-minutes-2013-01-02-snapshot.txt`
- `rounds/2026-12-23-osi-board-minutes-2013-03-06-snapshot.txt`
- `rounds/2026-12-23-osi-board-minutes-2013-05-01-snapshot.txt`

## 1.605 CC0 の審査の前の理事会（2010-12・2011-09・2012-01 の議事録 3 頁）—— 委員会の担当は 2011-09 に、公有についての OSI の立場をもっとよく表す必要があり、list の議論は公有が込み入っていることを示す、と報告した。OSD を改める案は 2010-12 に合意が無かった

**方法**: 2010〜2011 年と 2014〜2016 年の議事録を、§1.604 とは別の語（*public domain*・*lawyer*・*consensus*・*criteria*・*complex*）で当て直した。冊に字が無かった 3 頁を、頁の全体の写しとして置いた（§1.601 と同じ作り方・取り出しは 2026-12-24）。§1.602 が写しを置いた 2010-02-27 の頁からも 1 行を引く。

| 日付 | 文（議事録の字） | ACD に当たる所 |
|---|---|---|
| 2011-09-14 | 委員会の担当の報告: [*"Express our position on Public Domain better (http://projects.opensource.org/redmine/issues/22). The discussion on the mailing list shows that public domain is complicated. We should at least improve our FAQ item on public domain."*](rounds/2026-12-24-osi-board-minutes-2011-09-14-snapshot.txt#L81-L81) | 公有への献呈という形（B10・B15） |
| 同じ報告 | EPICS のライセンスについて [*"They require a new license because the Department of Energy requires a special clause to be in the license and no other open source license contains this clause."*](rounds/2026-12-24-osi-board-minutes-2011-09-14-snapshot.txt#L82-L82) | 新しいライセンスが要る理由の型（既存のものに無い条） |
| 同じ報告 | [*"Recommend Mozilla Public License draft for conditional approval"*](rounds/2026-12-24-osi-board-minutes-2011-09-14-snapshot.txt#L80-L80) | 条件つきの承認という帰結 |
| 2012-01-09 | [*"He revived discussions around CC0 / Public Domain, in response to Luis Villa."*](rounds/2026-12-24-osi-board-minutes-2012-01-09-snapshot.txt#L77-L77) | CC0 の提出（2012-02-17）の前に、議論が再び起こされたこと |
| 2010-12-01 | [*"Mr. Tiemann highlighted the proposal to amend the OSD. This proposal is still under discussion. There is no consensus in the discussion yet."*](rounds/2026-12-24-osi-board-minutes-2010-12-01-snapshot.txt#L72-L72) | OSD は動かしにくい |
| 2010-02-27（対面） | [*"Ms. Cooper reported that it is very tough to get pro-bono lawyers even for the OSI."*](rounds/2026-12-23-osi-board-minutes-2010-02-27-f2f-snapshot.txt#L126-L126) | B1（法律家の助けを得る難しさ） |

**読み。**
- (1) **公有についての理事会の字は、6 つの時点でつながる。** 2011-09（立場をもっとよく表す・公有は込み入っている）、2012-01（CC0 と公有の議論を再び起こした）、2012-03（CC0 の帰結・`rounds/2012-03-07-osi-board-minutes-cc0-outcome-observed.txt`）、2012-04（公有と CC0 の FAQ を足した・担当は結果に自信が無い・§1.602）、2012-05（OSD は CC0 の過程で出た懸念に答えていない・§1.604）、2017 年春（公有の位置づけは多くの法域で未定・特許の除外が論争・§1.601）。この 6 つの字は、公有への献呈を「open source ではない」とは書かない。書くのは、込み入っている、答えが出ていない、である（2009 年の WTFPL の件で委員会の報告が書いた理由は、`ACD-1.0.board-decisions.md` の §8.1 に在る）。
- (2) **新しいライセンスが要る理由。** EPICS の件は、既存のどのライセンスにも無い条が要る、という理由を、新しいライセンスが要る理由として報告に書いた。ACD が挙げる理由（学習への明示の許諾・条件と終了の無い特許の許諾・献呈が働かない法域のための許諾）は、同じ型である。〔2026-12-24 補い（採掘）: この括弧の 3 つは採掘の言い換えで、入口が gap として挙げる 3 つとは並びが違う。入口（`REVIEWERS.md` の「The gap is real」の行）が挙げるのは、モデルと出力を名指す特許の許諾（ACD-1.4 の §8.4）・受け手に条件を課さないこと（ACD-1.4 の §10.1）・固有の動詞でデータベース権に届くこと（ACD-1.4 の §7.2）である。献呈が働かない法域のための許諾（ACD-1.4 の §4）は、入口では gap の 3 つに数えていない。この節の読みの向きは変わらない。〕
- (3) **B1。** 2010 年の理事は、OSI でさえ無償の法律家を得るのは難しいと述べた。ACD に法律家がいないことは、OSI の側も知っている種類の制約である。
- (4) **OSD は動かない。** OSD を改める案は 2010 年に合意が無く、2013 年の議題（§1.604）にも「OSD の更新」が在る。その後に改正が行われた記録は、読んだ頁には無い。ACD は、OSD のいまの字に合う形で出すしかない。

**逆側。**
1. 「込み入っている」は、公有への献呈に不利な字でもある。理事会が 6 年のあいだ答えを出さなかったことは、慎重さの記録であって、受け入れる用意の記録ではない。CC0 は承認に至っていない。条件の無い形についてのその後の前進は、2015 年の Free Public License と 2020 年の Unlicense の承認である（`ACD-1.0.board-decisions.md`）。
2. EPICS の理由は、政府の機関が条を求めている、という外からの要請だった。ACD の理由は、Steward が自分で挙げた gap である。同じ型でも、重さは違う。EPICS が承認されたかは、この頁からは出ない。
3. 無償の法律家が得にくいことは、法的レビューを求めないことの理由にはならない。いまの頁は、法的レビューの有無を書くよう求める（§1.591）。
4. 3 頁は、語で当てた行から選んだ。

**この節が establish しないこと**: 理事会が公有への献呈を受け入れる向きに在ること。EPICS の型の理由が ACD に通ること。

**反映**: B10 に、公有についての理事会の 6 つの時点を 1 行で（2011-09・2012-01・2012-03・2012-04・2012-05・2017 年春・逆側 1 つき —— §1.604 の反映の 1 つ目と同じ行に）→ ドシエ / B1 に、OSI でさえ無償の法律家を得にくい（2010-02-27・逆側 3 つき）→ ドシエ / 入口の承認されるべき理由の gap の項に、EPICS の「既存のどのライセンスにも無い条」の型（逆側 2 つき）→ ドシエ / 本文: なし。

読んだ議事録（写し）:
- `rounds/2026-12-24-osi-board-minutes-2010-12-01-snapshot.txt`
- `rounds/2026-12-24-osi-board-minutes-2011-09-14-snapshot.txt`
- `rounds/2026-12-24-osi-board-minutes-2012-01-09-snapshot.txt`

## 1.606 理事会の議事録の 2007〜2009 年の帯（写し 8 頁）—— 会長は 2009-04 に「支持する共同体を持ってから来てほしいと、もっと自信を持って言うべきだ」と書き、同じ回の報告は、議論の無いライセンスを延期とした。OSD への適合だけで審査するという立場の再確認の動議は、2007-07 に否決された

**方法**: 議題 155 の分担（採掘 = 2007〜2009 年・ドシエ = 2005〜2006 年）。10-17 の掘削の議事録のうち 2007〜2009 年の頁を、決定の語（*approv*・*reject*・*motion*・*moved*・*defer*・*recommend*・*return*）で当て、冊に字が無かった行を持つ 8 頁を、頁の全体の写しとして置いた（§1.601 と同じ作り方・取り出しは 2026-12-24）。語に当たらなかった 2007〜2009 年の頁は読んでいない。

| 日付 | 何の行か | 文（議事録の字） | ACD に当たる所 |
|---|---|---|---|
| 2009-04-01 | 会長の報告 | [*"I think we should be more confident in telling people “come back when you have a community of support”. Clearly the EUPL was an example of a license that did have a strong community of support–the European Community."*](rounds/2026-12-24-osi-board-minutes-2009-04-01-snapshot.txt#L51-L51) | B2（支持と使用） |
| 同じ回 | 委員会の報告・caGrid Open Source License | [*"Comments: Still no discussion"*](rounds/2026-12-24-osi-board-minutes-2009-04-01-snapshot.txt#L79-L79) と [*"Recommend: Deferral"*](rounds/2026-12-24-osi-board-minutes-2009-04-01-snapshot.txt#L80-L80)。報告は書かれたとおりに全会一致で採られた | list が静かなままの提出の帰結（B14） |
| 同じ回 | 委員会の報告・TGPPL | [*"Discussion has died down, but it’s still not clear that the license will not have negative pernicious effects."*](rounds/2026-12-24-osi-board-minutes-2009-04-01-snapshot.txt#L75-L75) | 新しい仕組みを持つライセンスの延期 |
| 2007-07-11 | 動議と採決 | [*"Mr. Coar moved that we reaffirm OSI stance on considering licenses based on their OSD compliance rather than any other criteria, Mr. Mathur seconded."*](rounds/2026-12-24-osi-board-minutes-2007-07-11-snapshot.txt#L56-L56)、反対 4 で [*"Motion did not carry."*](rounds/2026-12-24-osi-board-minutes-2007-07-11-snapshot.txt#L58-L58) 続けて [*"Mr. Nelson will put forward a proposal to help the board understand the boundaries of its discretionary powers."*](rounds/2026-12-24-osi-board-minutes-2007-07-11-snapshot.txt#L59-L59) | OSD への適合だけで承認が決まるか（B10・B15） |
| 2007-08-08 | 議題の名は Serving Two Masters | [*"Discussion about the inherent tension between approval of all licenses that match the OSD and desire to reduce overall number of licenses."*](rounds/2026-12-24-osi-board-minutes-2007-08-08-snapshot.txt#L47-L47) | 同じ |
| 2008-05-14 | 手順へ足す方針の文の議論 | [*"if a problem is adequately solved by an existing license, they should adopt that license, or put forth a substantial argument for a new license"*](rounds/2026-12-24-osi-board-minutes-2008-05-14-snapshot.txt#L53-L53) | 新しいライセンスが要る理由（B10） |
| 同じ回 | 3 つの動議 | [*"rejects the CRIScript Software License per the License Committee Report recommendation due to similarity to previous licenses"*](rounds/2026-12-24-osi-board-minutes-2008-05-14-snapshot.txt#L54-L54)、[*"returns the UOML License to the submitter for justification due to similarity to the SISSL"*](rounds/2026-12-24-osi-board-minutes-2008-05-14-snapshot.txt#L55-L55)、[*"a new reciprocal license is not needed"*](rounds/2026-12-24-osi-board-minutes-2008-05-14-snapshot.txt#L56-L56) | 重複を理由とする却下と差し戻し |
| 2008-07-27（対面） | Nelson 氏の報告 | [*"Some companies are publicly complaining about the OSI approving too many licenses and industry costs to keep up with evaluation of so many licenses."*](rounds/2026-12-24-osi-board-minutes-2008-07-27-snapshot.txt#L50-L50)。2 層に分ける委員会を作る動議は全会一致（[*"the motion is passed unanimously"*](rounds/2026-12-24-osi-board-minutes-2008-07-27-snapshot.txt#L54-L54)） | 承認の数を減らす圧力 |
| 同じ回 | Tiemann 氏 | [*"we should look at license jurisdictions and preference could be given to licenses that address “future wonderfulness”"*](rounds/2026-12-24-osi-board-minutes-2008-07-27-snapshot.txt#L51-L51) | 法域と、先の必要に答えるライセンス |
| 2008-01-09 | 委員会の報告 | [*"Return to submitter for revision per discussion of legal validity."*](rounds/2026-12-24-osi-board-minutes-2008-01-09-snapshot.txt#L57-L57) | B1（字が法的に立つか） |
| 2008-03-12 | 動議 | [*"return the NTP License to the submitter for edits to promote generic use (removal of University of Delaware language)"*](rounds/2026-12-24-osi-board-minutes-2008-03-12-snapshot.txt#L55-L57) | 汎用であること |
| 2007-06-06 | GPLv3 について | [*"Mr. Tiemann asked, “Who has standing to submit the license to OSI?”"*](rounds/2026-12-24-osi-board-minutes-2007-06-06-snapshot.txt#L54-L54) | 誰が出せるか |

**読み。**
- (1) **冊は、2009-04-01 の議事録から有利な 1 文だけを引いていた。** `ACD-1.0.board-decisions.md` の 8.9 の項は、この回の委員会の報告の「作者の目的が達せられそうかを承認の基準に使ったことは無い」を、B2 への反証として引く。同じ頁の上の段で、会長の報告は、支持する共同体を持ってから来てほしいと人々にもっと自信を持って言うべきだと書き、承認された EUPL を、強い支持の共同体を持っていたライセンスの例に挙げている。2 つの文は同じ回の同じ頁に在る。前者は委員会の担当の字で、理事会が採った報告の中に在る。後者は会長の報告の字で、採決の対象ではない。
- (2) **議論の無い提出は、延期になった。** caGrid のライセンスについて、報告の評は「まだ議論が無い」の 1 行で、勧告は延期だった。理事会は報告を書かれたとおりに採った。ACD への返信は、list のアーカイブに無い。
- (3) **OSD への適合だけで審査する、という立場は、2007 年の理事会の採決で再確認されなかった（出席の欄に在る理事 9 人のうち、票が記されているのは 6 人で、Nelson・Ghosh・Nwakanma の 3 氏の票は議事録に無い）。** Coar 氏の動議は、賛成 2・反対 4 で通らなかった。翌月の議題は、OSD に合う全部を承認することと、数を減らしたいこととの間の緊張を、名指しで論じた。2008-05 には、既存のライセンスで足りるならそれを使うか、新しいライセンスが要る実質的な理由を出す、という文を手順に足す議論が在り、同じ回に、既存のものとの似かたを理由に 1 本を却下し（CRIScript）、1 本を差し戻した（UOML）。もう 1 本（OSCL）は、新しい相互的なライセンスは要らないという委員会の意見を理由に差し戻した。
- (4) **却下と差し戻しの理由の型が 4 つ出た。** 既存のものに似ている（CRIScript・UOML）、その種類の新しいライセンスは要らない（OSCL）、法的に立つかの議論（THINGIEsthetic）、特定の組織の名を持ち汎用でない（NTP）。ACD に当たりうるのは 1 つ目と 3 つ目である。
- (5) **法域と先の必要。** 2008-07 に Tiemann 氏は、増殖を避けるために、ライセンスの法域を見て、先の必要に答えるライセンスを優先しうる、と述べた。ACD が挙げる理由（献呈が働かない法域のための許諾・学習への明示の許諾）は、この 2 つの語に当たる。

**逆側。**
1. 会長の報告の文は、1 人の理事の考えとして書かれている（*I think*）。採決も、後の手順の文への取り込みも、読んだ頁には無い。同じ回に承認された IPA Font License と SIL Open Font License について、報告は共同体の支持を理由に挙げていない。2023 年の勧告が新しいライセンスに求めたのは「他の人が使いうる例」だった（§1.591）。
2. caGrid の延期は、却下ではない。延期の後にどうなったかは、この頁からは出ない。議論が無いことが延期の理由だったとも、報告は書いていない（評と勧告が並ぶだけである）。
3. 2007-07 の動議が通らなかったことは、理事会が OSD のほかの基準を採ったことを意味しない。採決の後に決まったのは、裁量の境界についての案を Nelson 氏が出す、までである。2019 年より後の手順は、理由書を出す形に変わっている（§1.603）。
4. 2008 年の 2 層の案（推奨と適合）は、委員会を作る動議が通っただけで、2 層の一覧が採られたかは、読んだ頁には無い。〔2026-12-24 補い（採掘）: 続きの頁を読んだ。2008-11-12 の議事録は、少数のライセンスの使用をどう促すかに合意がまだ無いと書く（この冊の §1.608）。〕「先の必要に答えるライセンスを優先しうる」は提案の字で、決定ではない。
5. 8 頁は、語で当てた行から選んだ。2007〜2009 年の残りの頁に、反対の向きの字が在りうる。

**この節が establish しないこと**: 理事会が支持の共同体を承認の条件にしていること。議論の無い提出が必ず延期になること。ACD が「先の必要に答えるライセンス」として優先されること。

**反映**: B2 に、2009-04-01 の会長の文を、`ACD-1.0.board-decisions.md` の 8.9 の項の有利な 1 文と同じ場所に（同じ回の同じ頁・逆側 1 つき）→ ドシエ（8.9 の項への〔補い〕も）/ B14 と `PEER-REVIEW-WATCH.md` に、議論の無い提出の延期（caGrid・2009-04-01・逆側 2 つき）→ ドシエと統合 / B10 と B15 に、2007-07-11 の否決と 2008-05-14 の「実質的な理由」（逆側 3 つき）→ ドシエ / B1 に、法的に立つかを理由とする差し戻し（2008-01-09）→ ドシエ / against-2 の 358 番の Nelson 氏の役（2007-06 と 2007-07 の出席の欄は Director、2007-07 の委員会の報告の見出しは *License Committee (Mr. Nelson owner)*。2007-02〜03 の頁の出席の欄は委員長と書くが、その頁の写しは置いていない）→ ドシエ / 本文: なし。

読んだ議事録（写し）:
- `rounds/2026-12-24-osi-board-minutes-2007-06-06-snapshot.txt`
- `rounds/2026-12-24-osi-board-minutes-2007-07-11-snapshot.txt`
- `rounds/2026-12-24-osi-board-minutes-2007-08-08-snapshot.txt`
- `rounds/2026-12-24-osi-board-minutes-2008-01-09-snapshot.txt`
- `rounds/2026-12-24-osi-board-minutes-2008-03-12-snapshot.txt`
- `rounds/2026-12-24-osi-board-minutes-2008-05-14-snapshot.txt`
- `rounds/2026-12-24-osi-board-minutes-2008-07-27-snapshot.txt`
- `rounds/2026-12-24-osi-board-minutes-2009-04-01-snapshot.txt`

## 1.607 理事会の議事録の 2005〜2006 年の帯を読んだ（議題 155・ドシエ・写し 5 頁）—— 理事会は 2005 年に、不明確な語の説明が得られなかった提出を却下し、助言に答えていないと書かれた提出を、出した字と使っている字の不一致を理由に却下した。却下された CeCILL は、8 年後に 2.1 が承認された。2006 年に委員会の状況を報告した Nelson 氏は、新しいライセンスは望まれていないと公衆が知ったので提出が無い、と報告した

**問い**: 議題 155 の固定の一覧のうち、2005〜2006 年の理事会の議事録の決定の行に、ACD の論点（明確さ・答えること・増殖・steward）に当たる字は在るか。

**方法**: 採掘が置いた未一致の行の一覧（`minutes-2005-2006-unmatched.txt`・12 頁・42 行。10-17 の掘削の議事録を字にし、*licen[cs]* と決定の語を持ち、冊に 6 語連鎖の無い行）を出発点にした。2026-12-24 に、12 頁のうちライセンスの決定か審査の手順を扱う 8 頁（2005-07-15・2005-08-03・2005-09-12・2005-11-09・2006-01-06・2006-02-08・2006-04-12・2006-08-09）を、掘削の byte の写しから字にして、ライセンスと採決の行を全部読んだ。ACD に当たる字を持つ 5 頁を、頁の全体の写しとして置いた（取り出しは `h2t.py`・モデルを通さない）。残りの 4 頁（2005-07-12・2005-07-13・2006-06-06・2006-10-11）は、一覧の行だけを読んだ（商標の図案・委員会を作る決議の定型・続きの確認）。要の句は、冊と `rounds/` の全部に空白を均して当て、0 件を確かめた。2005-09-12 の頁の「3 つの追加の基準」の段だけは、`ACD-1.0.board-decisions.md` §8.7 が既に引いている。

| 日付 | 文（議事録の字） | ACD に当たる所 |
|---|---|---|
| 2005-09-12 | CeCILL について [*"Mr. Nelson moves to reject because explanation of unclear terms were not clarified"*](rounds/2026-12-24-osi-board-minutes-2005-09-12-snapshot.txt#L78-L78)（その前の行は、Intel の人が説明を求めて得られなかった、と書く） | 明確さ（B3・B13）と、問いに答えること |
| 同じ回 | Open-Realty について [*"not reusable, author was advised but has not replied"*](rounds/2026-12-24-osi-board-minutes-2005-09-12-snapshot.txt#L79-L79)。却下の動議の理由は [*"the inconsistency between the license we have and the one the author is apparently using now"*](rounds/2026-12-24-osi-board-minutes-2005-09-12-snapshot.txt#L80-L80) | 答えない提出・出した字と使っている字の一致 |
| 同じ回 | ACE について [*"duplicative, non-reuseable, was submitted before the extra criteria were created"*](rounds/2026-12-24-osi-board-minutes-2005-09-12-snapshot.txt#L63-L63)（延期）。OZPBL は [*"has been in the queue for a long time (10 months)"*](rounds/2026-12-24-osi-board-minutes-2005-09-12-snapshot.txt#L67-L67)（承認） | 新しい基準を、前に出された提出へ当てるか・待ちの長さ |
| 2005-07-15 | 増殖委員会について [*"Plan to tell all members of committee that they can’t vote in favor of their own license"*](rounds/2026-12-24-osi-board-minutes-2005-07-15-snapshot.txt#L36-L36) | 利害の開示（`REVISION-PROTOCOL.md` §3.7 の規則 7） |
| 同じ回 | [*"Mr. Radcliffe feels OSI has been too passive on this issue."*](rounds/2026-12-24-osi-board-minutes-2005-07-15-snapshot.txt#L41-L41)（型のライセンスを書いて押し、「所有」は中立の steward に置く、と続く） | steward が誰か（against の 10 番） |
| 2005-11-09 | OVPL について [*"The OSI will tell them that their license violates the anti-discrimination term."*](rounds/2026-12-24-osi-board-minutes-2005-11-09-snapshot.txt#L51-L51) | OSD の条による却下の例 |
| 同じ回 | [*"Ms. Cooper suggests that a lawyer on the board will disrupt"*](rounds/2026-12-24-osi-board-minutes-2005-11-09-snapshot.txt#L45-L45)（「我々は法律家ではないので法的助言をしない」という作りを乱す、と続く） | B1（OSI は法的助言をしない） |
| 2006-01-06 | 保留の OSL 3.0 について [*"explicit copyright and inability to add warranty"*](rounds/2026-12-24-osi-board-minutes-2006-01-06-snapshot.txt#L66-L66)。論点は [*"What statement does the OSI need to make to users of existing license"*](rounds/2026-12-24-osi-board-minutes-2006-01-06-snapshot.txt#L68-L68) | 本文の著作権と改変（16.4）・前の版の扱い |
| 2006-04-12 | [*"the Public seems now to know that new licenses are not desired"*](rounds/2026-12-24-osi-board-minutes-2006-04-12-snapshot.txt#L68-L68)（だから理事会が扱う新しい提出が無い、と続く） | 増殖（B10）・提出そのものへの向き |

**読み。**
- (1) **明確さと答えること**。2005 年の理事会は、語が不明確で説明が得られなかった提出を却下した。助言に答えていないと書かれた提出（Open-Realty）も却下したが、動議が挙げた理由は、出した字と作者が使っている字の不一致である（逆側 3）。答えないことを理由に挙げた記録として立つのは、MindTree の 2006-07 の委員会の報告（§1.592）の側で、CeCILL の却下はそれより前の、説明が得られないことを理由にした記録である。その 2 本の報告の間の 2006-01-06 の議事録は、MindTree を保留の 3 本の 1 つに挙げ、[*"This license has received general objections on the license-discuss mailing list."*](rounds/2026-12-24-osi-board-minutes-2006-01-06-snapshot.txt#L65-L65) と書く。ACD では、語への問いに答えるのはオーナーである。
- (2) **却下は終わりではなかった**。2005 年に却下された CeCILL は、2013 年に 2.1 が承認された（§1.604）。「不明確」で退けられた提出が、版を改めて通った例である。
- (3) **新しい基準と前の提出**。ACE は、重複し再利用できず、追加の基準ができる前に出された提出、と記されたうえで延期された。延期の目的は、同じ日の Nelson 氏の報告では、再許諾できるかを問うことである（[*"deferred by the OSI board 9/12 to ask "Can they relicense?""*](rounds/2005-09-license-discuss-committee-report-three-criteria-observed.txt#L502-L502)）。前に出された提出であることが延期の理由だったとは、どちらの記録も書いていない。ただし Nelson 氏は、それを判断の難しい事情の 1 つに挙げ（[*"On the other hand, they submitted the license before we adopted the three new criteria."*](rounds/2005-09-license-discuss-committee-report-three-criteria-observed.txt#L492-L493)）、議事録では Ghosh 氏が手順を等しく当てたいと述べた。規則が動くときに、前に出された提出をどう扱うかという問いが、この 2 人の字に出ている。OSI の予告したルールの改定を待ってから出す、というオーナーの順は、この問いを起こさない。
- (4) **増殖の空気**。2006-04-12 に委員会の状況を報告した Nelson 氏（出席の欄は Director・報告の見出しは *License committee status presented by Mr. Nelson*）は、新しいライセンスは望まれていないと公衆が知った、と報告した。次の文で Cooper 氏は、提出しないまま Open Source の承認を得たと名乗る作者がいるかもしれない、という懸念を述べた。
- (5) **steward**。2005 年の法務の担当は、型のライセンスの「所有」を中立の steward（Creative Commons か OSI）に置く案を出した。ACD の Steward は個人である。
- (6) **本文の著作権**。OSL 3.0 は、作者が本文に明示の著作権を持つことが保留の理由に挙がった。ACD-1.4 の §16.4 は、本文の写しを誰にも許し、改変した本文には別の名を求める。

**逆側。**
1. どれも 20 年前の、いまとは違う手順の下の記録である（理事会が会議で採決した。2005-09-12 は 1 回の会議で 9 本を扱い、1 本ごとに動議を立てた）。いまの手順は、委員会が合意を判じて勧告する（§1.590）。
2. CeCILL の却下の理由は、議事録では 1 行で、どの語が不明確だったかは書かれていない。同じ日に委員長の Nelson 氏が list へ出した結果の報告は、委員会の勧告を [*"rejection because of unclear source distribution language."*](rounds/2005-09-license-discuss-committee-report-three-criteria-observed.txt#L582-L582) と書き、理事会は勧告のとおりに採決したと記す（§1.168）。2013 年の承認は 2.1 という別の字についてで、2005 年の却下が誤りだったという記録ではない。8 年かかった、とも読める。
3. Open-Realty の却下の動議は、「答えない」ではなく「出した字と作者が使っている字の不一致」を理由にした。見出しの行（*has not replied*）と動議の理由は別である。
4. OZPBL の 10 か月は、待たされた提出が承認された例であって、待てば通るという記録ではない。同じ回に 3 本が却下されている（oxGLODE・CeCILL・Open-Realty）。
5. 2006 年の「望まれていない」は、委員会の状況を報告した Nelson 氏の 1 文の報告である。その後も新しいライセンスは承認されている（2007 年の Microsoft の 2 本・§1.600）。
6. Radcliffe 氏の案は 1 人の発言で、同じ行は、前の法務の担当が OSL / AFL で同じことを試みた、と続く。この議事録に採否の記録は無く、増殖の議題は次の回へ持ち越された（[*"Deferred to Tuesday, 7/19@ 6:00am-8:00am PDT"*](rounds/2026-12-24-osi-board-minutes-2005-07-15-snapshot.txt#L46-L46)）。その回の議事録は、この節で当たった 12 頁に入っていない。
7. OSL 3.0 の保留の理由は 2 つ並んでいて（明示の著作権・保証を足せないこと）、どちらが重かったかは書かれていない。ただし同じ回に、委員会の報告の勧告を受け入れ、[*"prior to announcement of approval of the v3 versions"*](rounds/2026-12-24-osi-board-minutes-2006-01-06-snapshot.txt#L70-L70) に、前の版の廃止についての連絡を OSI と詰めるよう Rosen 氏に求める動議が通った。動議は v3 の承認の告知を前提にしていて、2 つの問題を理由に退けた記録ではない。OSL 3.0 と AFL 3.0 は、いまの承認済みの一覧に在る（`rounds/2026-12-05-approved-licences-no-lapse-for-non-exercise-cecill-4-2-spdx-snapshot.txt` の表の `OSL-3.0`・`AFL-3.0` の行）。承認の日はこの節では確かめていない。
8. 12 頁のうち 4 頁は、一覧の行だけを読んだ。一覧は語で当てた行なので、語を持たない判断は拾えていない（議題 155 の逆側と同じ）。

**この節が establish しないこと**: いまの理事会が、不明確な語を理由に却下すること。答えの遅れが却下の理由になること。個人の steward が退けられること。読んでいない行に、ACD に当たる字が無いこと。

**反映**: B3・B13 に、2005 年の CeCILL の却下（不明確な語・説明が得られない）と 2013 年の承認を 1 行で（逆側 2 つき）→ ドシエ / `REVISION-PROTOCOL.md` §3.8 の「答えること」の段に Open-Realty（動議の理由は字の不一致、という限定つき・逆側 3）→ ドシエ / against の 10 番（steward は個人）に Radcliffe 氏 2005 の案（逆側 6 つき）→ ドシエ / `ACD-1.0.board-decisions.md` §8.7 に、同じ回の 9 本の採決（3 つの基準が実際に当てられた形）への指し先 → ドシエ / 議事録の行の読了の記録 → 機械層（議題 155 の固定の一覧）/ 本文: なし。 / 2026-12-28 追記（issue 21764）: Open-Realty の動議の理由を、いまの ACD（出す版 1.4・適用 1.6）に当てた → `ACD-1.0.review-responses-boilerplate.md` Q32・`REVISION-PROTOCOL.md` §2・`QUESTION-INDEX.md`

読んだ議事録（写し）:
- `rounds/2026-12-24-osi-board-minutes-2005-07-15-snapshot.txt`
- `rounds/2026-12-24-osi-board-minutes-2005-09-12-snapshot.txt`
- `rounds/2026-12-24-osi-board-minutes-2005-11-09-snapshot.txt`
- `rounds/2026-12-24-osi-board-minutes-2006-01-06-snapshot.txt`
- `rounds/2026-12-24-osi-board-minutes-2006-04-12-snapshot.txt`

## 1.608 理事会の議事録の 2008-09〜2009-12 の 4 頁（§1.606 の続き）—— 2 層に分ける案は、4 か月後に「合意が無い・選ぶことをためらう人がいる」と報告された。同じ年に、独自のことをしていないライセンスが「承認するが勧めない」とされた

**方法**: §1.606 の逆側 4（2 層の一覧が採られたかは読んだ頁に無い）を確かめるため、2008-09 より後の議事録を *proliferation*・*tier*・*recommend* で当て直した。冊に字が無かった行を持つ 4 頁を、頁の全体の写しとして置いた（§1.601 と同じ作り方・取り出しは 2026-12-24）。2009 年のほかの頁（03-04・05-06・06-10・09-02・10-14）は、同じ語で行を見ただけで、頁の全体は読んでいない。

| 日付 | 何の行か | 文（議事録の字） | ACD に当たる所 |
|---|---|---|---|
| 2008-11-12 | 増殖の計画の報告 | [*"Update on License Proliferation project: No consensus yet on how to encourage the use of a small set of licenses. Some are reluctant to pick and choose."*](rounds/2026-12-24-osi-board-minutes-2008-11-12-snapshot.txt#L75-L75) | 2 層の案の行方（§1.606 の逆側 4） |
| 2008-09-10 | 委員会の報告・MirOS | [*"MirOS License is clearly OSD compliant and should be approved, although it won’t be a recommended license due to not doing anything unique."*](rounds/2026-12-24-osi-board-minutes-2008-09-10-snapshot.txt#L59-L59) | 独自でないライセンスの扱い（B10） |
| 同じ回 | 増殖の委員会 | [*"the newly formed License Proliferation Committee headed by Mr. Nelson to review and make recommendations back to the Board"*](rounds/2026-12-24-osi-board-minutes-2008-09-10-snapshot.txt#L64-L64) | 同じ |
| 2008-11-12 | UOML License 1.2 | [*"Mr. Nelson recommends that we make a clear statement that limiting field of use is not OSD-compliant."*](rounds/2026-12-24-osi-board-minutes-2008-11-12-snapshot.txt#L70-L70) と [*"Rejection: Conditional open source distribution is possible under OSD, although all paths must lead to open source distribution."*](rounds/2026-12-24-osi-board-minutes-2008-11-12-snapshot.txt#L71-L71) | 用途の限定と条件つきの配布 |
| 2009-12-02 | 委員会の報告・Nelson 氏の案 | [*"Proposition #1: that we turn all approved licenses into generic templates even if submitted as party-specific licenses."*](rounds/2026-12-24-osi-board-minutes-2009-12-02-snapshot.txt#L78-L78)。[*"Note that Proposition #1 is of Mr. Nelson’s own invention and has not been discussed on the mailing list."*](rounds/2026-12-24-osi-board-minutes-2009-12-02-snapshot.txt#L79-L79) | 汎用であること |
| 同じ回 | 動議 | [*"The first change is re: the PostgreSQL license which is currently under discussion. The board would like to know if it can use the MIT license instead."*](rounds/2026-12-24-osi-board-minutes-2009-12-02-snapshot.txt#L98-L98) | 既存のライセンスで足りるか、という問い（B10） |
| 2009-07-16（対面） | Tiemann 氏の報告 | [*"Jordan Hatcher of Netherlands, a lawyer consultant is very interested in open data and creating a license to protect collections of data."*](rounds/2026-12-24-osi-board-minutes-2009-07-16-f2f-snapshot.txt#L75-L75) 論点として [*"the four freedoms (FSF nomenclature) vs. the OSD; royalty-free vs. open data vs. data liberty with responsibility"*](rounds/2026-12-24-osi-board-minutes-2009-07-16-f2f-snapshot.txt#L75-L75) | データのライセンス（B15） |

**読み。**
- (1) **2 層の案は、読んだ範囲では採られていない。** 2008-07-27 に委員会を作る動議が全会一致で通り（§1.606）、期限は 2008-10 だった。2008-10-01 の議事録は改めた案を次の回に出すと書き、2008-11-12 は、少数のライセンスの使用をどう促すかに合意がまだ無く、選ぶことをためらう人がいる、と書く。2008-12-10 は状況の報告が在ったとだけ書く。OSI が承認済みのライセンスを「勧める／勧めない」に分けて公に示す仕組みは、ここでは決まらなかった。
- (2) **独自でないことは、承認しない理由にも、承認して勧めない理由にもなった。** 2008-05 は似かたを理由に 1 本を却下し 1 本を差し戻した。もう 1 本（OSCL）の差し戻しの理由は、新しい相互的なライセンスは要らないという委員会の意見だった（§1.606）。2008-09 の MirOS は、OSD に合うので承認すべきだが、独自のことをしていないので勧めるライセンスにはならない、とされた。2009-12 の理事会は、PostgreSQL について、代わりに MIT を使えないかを知りたいと記した（委員会の勧めは *"Recommend: Approval"* で、動議はその勧めにこの問いを足して受けた。却下の記録ではなく、PostgreSQL License はいまの OSI の一覧に載っている）。3 つとも、問いは同じである: 既存のものと何が違うか。ACD は、この問いに答えを持つ（学習への明示の許諾・条件と終了の無い特許の許諾・献呈が働かない法域のための許諾）。〔2026-12-24 補い（採掘）: この括弧の 3 つは採掘の言い換えで、入口が gap として挙げる 3 つとは並びが違う。入口（`REVIEWERS.md` の「The gap is real」の行）が挙げるのは、モデルと出力を名指す特許の許諾（ACD-1.4 の §8.4）・受け手に条件を課さないこと（ACD-1.4 の §10.1）・固有の動詞でデータベース権に届くこと（ACD-1.4 の §7.2）である。献呈が働かない法域のための許諾（ACD-1.4 の §4）は、入口では gap の 3 つに数えていない。この節の読みの向きは変わらない。〕
- (3) **データのライセンスは、2009 年に理事会の議題に在った。** 対面の会合で、データの集まりを守るライセンスを作る話と、OSD と四つの自由・open data の関係が、論点として記録された。決定は無い。

**逆側。**
1. 「合意が無い」は 2008-11 の時点の報告である。承認済みのライセンスの分類は、2024 年の理事会でも動議になっている（`ACD-1.0.board-decisions.md` の 8.10 の項）。2008 年の案がその後どうなったかを、この節は追っていない。読んだのは 2008-09〜12 の 4 回だけである。
2. MirOS は、既存の許諾の小さな変形で、短い。ACD は長く、新しい仕組みを持つ。「OSD に合えば承認し、勧めないだけ」が、新しい仕組みを持つライセンスにも当たるとは、この行からは言えない。同じ回の報告は、OSD に合わない 2 本を却下としている。
3. 「何が違うか」に答えを持つことは、その答えが受け入れられることを意味しない。2009-12 の報告は、OSD に合うと認めた Falcon のライセンスを、LGPL と十分に違わないとして承認しないと勧めた（`ACD-1.0.against-2.md` の 302 番と `ACD-1.0.review-readings.md` の Falcon の追記が引く）。
4. 2009-07 のデータのライセンスの行は、1 人の法律家の関心の報告で、OSI がデータのライセンスを審査の対象にすると決めた記録ではない。
5. 4 頁は、語で当てた行から選んだ。

**この節が establish しないこと**: OSI が「勧めるライセンス」の仕組みを持たないこと（いまの頁の分類は読んでいない）。ACD の挙げる違いが十分と認められること。

**反映**: §1.606 の逆側 4 に〔補い〕（2008-11-12 の行）→ 採掘（この節と同じ PR）/ B10 に、2008 年の 3 つの扱い（似かたで却下・承認するが勧めない・MIT で足りないかの問い）を 1 行で（逆側 2・3 つき）→ ドシエ / B15 に、2009-07-16 のデータのライセンスの行（逆側 4 つき）→ ドシエ / 本文: なし。

読んだ議事録（写し）:
- `rounds/2026-12-24-osi-board-minutes-2008-09-10-snapshot.txt`
- `rounds/2026-12-24-osi-board-minutes-2008-11-12-snapshot.txt`
- `rounds/2026-12-24-osi-board-minutes-2009-07-16-f2f-snapshot.txt`
- `rounds/2026-12-24-osi-board-minutes-2009-12-02-snapshot.txt`

## 1.609 理事会の議事録の 2014 年と 2016 年を当てた（掘削の 26 頁・写し 3 頁）—— ライセンスの決定の字は少ない。2016-01 に、提出の主な理由を「フランス語の原文のライセンスを持つため」と記されたケベックの 3 本が、8 対 0 で承認された

**方法**: §1.602 の逆側は、2014 年の 2 回と 2016 年の 3 回を「行を読んだだけで、頁の全体は読んでいない」と書いた。その 2 年を全部の頁に広げた。10-17 の掘削の議事録のうち file 名が 2014 と 2016 の 26 頁（同じ回の重複の頁 3 組を含む）を字にし、*licen[cs]*・*OSD*・*public domain*・*approv*・*reject*・*legacy*・*prolif*・*steward*・*patent*・*CC0*・*copyleft* のどれかを持つ 50 字以上の行のうち、冊に 6 語連鎖が無い行を全部読んだ（2026-12-24）。大半は、議事録の承認・加盟団体の承認・作業部会・予算の行だった。ライセンスの審査に関わる行を持つ 3 頁を、頁の全体の写しとして置いた（§1.601 と同じ作り方）。2016 年秋の対面の頁は §1.602 が既に置いている。語を持たない行は読んでいない。

| 日付 | 何の行か | 文（議事録の字） | ACD に当たる所 |
|---|---|---|---|
| 2016-01-13 | 法務の題目・ケベックの 3 本 | [*"Three licenses submitted by Gov of Quebec."*](rounds/2026-12-24-osi-board-minutes-2016-01-13-snapshot.txt#L76-L76)、[*"Similar, permissive, weak copyleft, strong copyleft"*](rounds/2026-12-24-osi-board-minutes-2016-01-13-snapshot.txt#L77-L77)、[*"Primary reason for submission was to provide native French language licenses"*](rounds/2026-12-24-osi-board-minutes-2016-01-13-snapshot.txt#L78-L78) | 既存の型と似たライセンスが要る理由（B10・法域と言語） |
| 同じ回 | 同じ段 | [*"Should include in any communications we should point out that this is an “International” license"*](rounds/2026-12-24-osi-board-minutes-2016-01-13-snapshot.txt#L79-L79) | 承認の後の置き場（分類） |
| 同じ回 | 動議と採決 | [*"Motion (Richard): Approve the three Quebec Licenses as submitted."*](rounds/2026-12-24-osi-board-minutes-2016-01-13-snapshot.txt#L93-L93)、[*"Vote: 8 Yes; 0 No; 0 Abstain."*](rounds/2026-12-24-osi-board-minutes-2016-01-13-snapshot.txt#L96-L96) | 帰結 |
| 2016-04-21・22（対面） | Popular License の頁 | [*"What is our process for reviewing license categories?"*](rounds/2026-12-24-osi-board-minutes-2016-04-21-22-f2f-snapshot.txt#L251-L251) と [*"ACTION: add list of projects that use each license"*](rounds/2026-12-24-osi-board-minutes-2016-04-21-22-f2f-snapshot.txt#L254-L254) | 分類の見直しと、使っているプロジェクトの一覧（B2） |
| 同じ回 | 価値の提案の段 | [*"This is an expansion from the OSI’s original mission as the canonical license steward."*](rounds/2026-12-24-osi-board-minutes-2016-04-21-22-f2f-snapshot.txt#L72-L72) | OSI が自分の役をどう書いたか |
| 2016-06-08 | 新しい企画への方針 | [*"The board has been consistent in our neutrality (e.g. licenses)"*](rounds/2026-12-24-osi-board-minutes-2016-06-08-snapshot.txt#L52-L52) | ライセンスの間での中立 |

**読み。**
- (1) **この 2 年の理事会の議事録に、ライセンスの承認の基準を論じた行はほとんど無い。** 2014 年は 14 頁（同じ回の重複の頁 2 組を含む）で、ライセンスの審査に触れるのは、MIT に近く見える新しい提出が 1 本届いた（2014-03）、NASA のライセンスの状態を 1 人が尋ねた（2014-08）、の 2 行ほどである。審査の中身は list と委員会の側に在り、理事会の記録には結果だけが出る。
- (2) **ケベックの 3 本は、「Similar」と書かれたうえで承認された。** 何と似ているか（3 本どうしか、既存のライセンスか）は書かれていない。この項の「既存の型と似た」は我々の読みである。説明は、3 本が permissive・弱い copyleft・強い copyleft であること、提出の主な理由がフランス語の原文のライセンスを持つことだったこと、を並べる。採決は 8 対 0 だった。§1.604 の CeCILL（フランスの裁判所で執行できることが、重複でない理由として述べられた）と同じ線で、言語と法域は、既存の型と似たライセンスを新しく承認する理由として通ったことがある。〔2026-12-24 訂正（採掘・ドシエの PR 17712 と Codex の記録 CQ17R0054 の指摘と同じ型）: 「承認する理由として通った」は読み過ぎだった。議事録が記すのは、**提出の**主な理由（*"Primary reason for submission was to provide native French language licenses"*）と、3 本の一括の採決（8 対 0）で、理事会がその理由を承認の理由にしたとは書いていない。引いた行に在るのは言語で、「法域」の語は無い。この節の題の「…という理由で 8 対 0 で承認された」と、反映の行の「フランス語の原文を理由に 8 対 0 で承認」も、「提出の理由としてフランス語の原文が記され、8 対 0 で承認された」と読む。言えるのは「似ていても、別の理由を記された提出が承認された例が在る」までで、ACD の正文は英語なので、この理由そのものは ACD には当たらない。〕ACD が挙げる理由のうち、献呈が働かない法域のための許諾は、この線に在る（入口が gap として挙げる 3 つには入っていない —— §1.605 の補い）。
- (3) **使っているプロジェクトの一覧。** 2016 年春の対面は、Popular の頁の見直しの中で、各ライセンスを使うプロジェクトの一覧を足すという行動の項を書いた。承認済みのライセンスについての項で、審査の要件ではない。ACD を使うのはこのリポジトリ 1 件である。

**逆側。**
1. ケベックの 3 本の提出者は州政府で、公の機関が自分の言語で出すライセンスだった。個人の steward が法域を理由に出す提出に、同じ扱いが向くとは、この行からは言えない。
2. 議事録は、知らせの中で「International」のライセンスだと示すべきだと書く（分類に置くと決めた字ではない。提出者は、提案中の新しい分類「International Licenses」での承認を求めていた）。承認はされても、広く勧める置き場ではない。同じ分類に置かれる見込みは、ACD にとって有利とも不利とも読める。
3. 説明の「似ている」は、既存の型に対応する 3 本という意味で、重複を問題にした行ではないかもしれない。審査の議論（list の側）でどう扱われたかは、`ACD-1.0.review-readings-10.md` が Phipps 氏 2015-09-24 の通を引いている所までしか読んでいない。
4. 「中立」（2016-06）は、別の企画（統治の型を勧めない）についての文の中の例で、ライセンスの審査の方針を述べた行ではない。「canonical license steward」も、会員の企画の段の 1 行である。
5. 26 頁は語で当てた行から読んだ。語を持たない行に、ACD に当たる字が在りうる。

**この節が establish しないこと**: 法域や言語を理由にすれば、既存の型と似たライセンスが承認されること。理事会が使用の一覧を審査に使うこと。2014 年と 2016 年の議事録に、ほかに ACD に当たる字が無いこと。

**反映**: B10 の法域の段（§1.604 の CeCILL の行の隣）に、2016-01-13 のケベックの 3 本（似ていると書かれたうえで、フランス語の原文を理由に 8 対 0 で承認・逆側 1〜3 つき）→ ドシエ / B2 に、2016 年春の「使うプロジェクトの一覧を足す」（承認済みのライセンスについての項で審査の要件ではない、と同じ行に）→ ドシエ / 議事録の読了の記録（2014・2016 年の 26 頁を語で当てた・写しは 3 頁）→ 機械層（議題 155 の固定の一覧）/ 本文: なし。

読んだ議事録（写し）:
- `rounds/2026-12-24-osi-board-minutes-2016-01-13-snapshot.txt`
- `rounds/2026-12-24-osi-board-minutes-2016-04-21-22-f2f-snapshot.txt`
- `rounds/2026-12-24-osi-board-minutes-2016-06-08-snapshot.txt`

## 1.610 理事会の議事録の 2010〜2013 年と 2015 年を全部の頁に広げた（掘削の 73 頁・写し 2 頁）—— 新しい字は少ない。2013 年の担当は分類を支える「客観的で再現できる人気の測り」を作ろうとし、2015 年の理事会はケベックの提出に、認証つきの英訳と「local」という新しい分類を挙げた

**方法**: §1.602 の逆側 8 が「行を読んだだけで、頁の全体は読んでいない」と残した回を含め、10-17 の掘削の議事録のうち file 名が 2010〜2013 年と 2015 年の 73 頁を、§1.609 と同じ語（*licen[cs]*・*OSD*・*public domain*・*approv*・*reject*・*legacy*・*prolif*・*steward*・*patent*・*CC0*・*copyleft*）で当てた。50 字以上で、議事録の承認・加盟・予算の行を除き、冊に 6 語連鎖の無い行を全部読んだ（67 頁に 1 行以上・2026-12-24）。要の行の大半は、言い換えか別の切り方で既に冊に在った —— 2012-03-07 の CC0 の帰結の 4 行、2013-03-06 の CeCILL の「どの分類に置くか」、2013-05-01 の「増殖について具体的な規則を」は、`rounds/` の写しと節が既に持つ。冊に字が無かった行を持つ 2 頁を、頁の全体の写しとして置いた。

| 日付 | 何の行か | 文（議事録の字） | ACD に当たる所 |
|---|---|---|---|
| 2013-07-17 | Villa 氏の報告（Licensing） | [*"Objective license data: I have restarted the conversation with Dr. Daniel German about creating objective, replicable license popularity data to supplement the license categories"*](rounds/2026-12-24-osi-board-minutes-2013-07-17-snapshot.txt#L69-L69) | 分類を支える測り（B2） |
| 同じ報告 | CeCILL | [*"CeCILL approved and publish on the web site"*](rounds/2026-12-24-osi-board-minutes-2013-07-17-snapshot.txt#L66-L66) | CeCILL 2.1 の帰結（§1.604 の続き） |
| 2015-05-13・14（対面・パリ） | 法務の題目・ケベックのライセンス | [*"We need certified English language translations of the license in order to start the license review process."*](rounds/2026-12-24-osi-board-minutes-2015-05-13-14-f2f-snapshot.txt#L172-L172) | 英語でない原文の審査の入口 |
| 同じ回 | 同じ段 | [*"We will likely need to create a new category of “local” licenses."*](rounds/2026-12-24-osi-board-minutes-2015-05-13-14-f2f-snapshot.txt#L173-L173) と [*"Their next step is to proceed to license-review."*](rounds/2026-12-24-osi-board-minutes-2015-05-13-14-f2f-snapshot.txt#L174-L174) | 承認の後の置き場（§1.609 の 2016-01 の「International」の前の段） |

**読み。**
- (1) **この帯で、理事会の記録に残る新しい字はほとんど無い。** 2010〜2013 年と 2015 年の 73 頁のうち、ACD に当たる行で冊に無かったのは上の 4 つである。§1.601〜§1.609 と合わせて、掘削の議事録 286 頁の 2005〜2023 年の帯は、どの年も、語で当てた行を 1 度は読んだことになる（当てた語と行の長さの下限は節ごとに違う —— 各節の方法の段）。
- (2) **使用の測り。** 2013 年の委員会の担当は、分類を補うために、客観的で再現できる人気の測りを作る話を研究者と再開した、と報告した。「広く使われている」という分類を、数で支えようとした記録である。2015 年の「審査で使用を見るべきか」（§1.602）、2016 年の「使うプロジェクトの一覧を足す」（§1.609）と同じ線の上に在る。ACD を使うのはこのリポジトリ 1 件である。
- (3) **英語でない原文と、新しい分類。** 2015 年の理事会は、ケベックの 3 本について、審査を始めるには認証つきの英訳が要ること、「local」という新しい分類を作ることになりそうなこと、を記した。翌年の承認（§1.609）では、分類の名は「International」になっている。ACD の本文は英語で、日本語の説明は参考である（この点で ACD は逆の向きの問題を持たない）。

**逆側。**
1. 人気の測りは、承認済みのライセンスの分類のための話で、審査の要件として書かれた行ではない。その後に測りができたかは、読んだ頁には無い。
2. 「local」の分類は見込みとして書かれ、実際の名は変わった。分類の話は、承認の可否とは別である（`ACD-1.0.board-decisions.md` の 8.10 の項）。
3. 73 頁は語で当てた行から読んだ。語を持たない行と、50 字に満たない行は読んでいない。「読み終えた」は、この測りの範囲でのことである。
4. 2024 年より後の議事録は、§1.601 と §1.603 が読んだ頁のほかは当てていない。

**この節が establish しないこと**: 理事会が人気や使用を審査に使うこと。2010〜2015 年の議事録に、ほかに ACD に当たる字が無いこと。

**反映**: B2 に、2013-07-17 の「客観的で再現できる人気の測り」を、2015 年の 3 つの問い・2016 年の一覧と同じ段に（逆側 1 つき）→ ドシエ / B10 の法域の段のケベックの行（§1.609）に、2015-05 の「認証つきの英訳」と「local」の見込みを前の段として 1 句 → ドシエ / 議事録の読了の記録（2010〜2013 年と 2015 年の 73 頁を語で当てた・写しは 2 頁）→ 機械層（議題 155 の固定の一覧）/ 本文: なし。

読んだ議事録（写し）:
- `rounds/2026-12-24-osi-board-minutes-2013-07-17-snapshot.txt`
- `rounds/2026-12-24-osi-board-minutes-2015-05-13-14-f2f-snapshot.txt`

## 1.611 理事会の議事録の 2024-01〜2025-05 を当てた（掘削の 18 頁・写し 5 頁）—— 決議は承認か却下の 1 文で、理由は書かれていない。2025 年の春に委員会は 5 人になり、理事会は外の専門家を招きたいとした

**方法**: 機械層の固定の一覧が「記録の無い頁」として出した帯である（2026-12-25）。10-17 の掘削の議事録のうち file 名が 2024-01〜2025-05 の 18 頁を、*licen[cs]*・*OSAID*・*conduct*・*moderat* と、*approv* に *OSD* が続く形で当て、出た行を全部読んだ。頁の全体は読んでいない。決議の結果は `ACD-1.0.review-corpus.md` が既に日付つきで持つので、ここでは繰り返さない。要の行を持つ 4 頁と、下の (4) の「無い」を確かめる 1 頁を、写しとして置いた。

| 日付 | 何の行か | 文（議事録の字） | ACD に当たる所 |
|---|---|---|---|
| 2024-11-22 | 却下の決議 | [*"Resolved that it is the opinion of the OSI that the Adversary Public License 1.0 does not conform to the OSD and assure software freedom and the license is therefore not approved."*](rounds/2026-12-25-osi-board-minutes-2024-11-22-snapshot.txt#L23-L23) | 決議の日の食い違い（読み (4)） |
| 2025-03-21 | OSC License v1 の承認の後の行 | [*"Josh insists that the web site must mention that the license is in German and is a specific request from a government to adjust to local regulations."*](rounds/2026-12-25-osi-board-minutes-2025-03-21-snapshot.txt#L44-L44) | 法域に合わせた新しいライセンスの承認（B10） |
| 2025-04-18 | 委員会へ招く決議 | [*"Josh moves to invite McCoy Smith and Pam Chestek to join the license committee"*](rounds/2026-12-25-osi-board-minutes-2025-04-18-snapshot.txt#L47-L47) | 誰が審査するか（B15） |
| 2025-05-16 | 委員会の名簿 | [*"License Committee (Josh, Carlo, Justin, McCoy, Pam)"*](rounds/2026-12-25-osi-board-minutes-2025-05-16-snapshot.txt#L38-L38) | 同じ |
| 同じ回 | 名簿の後の行 | [*"The board wants to call for external experts to join the License Committee and support with license reviews."*](rounds/2026-12-25-osi-board-minutes-2025-05-16-snapshot.txt#L42-L42) | 審査の人手 |

**読み。**
- (1) **この帯の議事録から、承認や却下の理由は読めない。** 却下の決議は、どれも「OSD に合わず、ソフトウェアの自由を保証しない」という同じ型の文である。理由を知るには、委員会の推薦の通と list の議論を読む（`ACD-1.0.review-corpus.md`）。
- (2) **OSC License の行は 1 人の理事の発言である。** 独語であることと、政府が自国の規則に合わせて求めたものであることを、サイトに書くよう求めた。承認の理由として記されてはいない。
- (3) **審査する側の人手。** 2025 年の春、委員会は 5 人で、理事会は外の専門家に加わってほしいとした。1.4 は 5,879 語で、読む人に長い時間を頼む。短い版を次に出す理由の 1 つになる。
- (4) **決議の日が、議事録と告知で食い違う。** Adversary Public License の却下は、議事録では 2024-11-22 の頁に在る。[2024-12-20 の頁](rounds/2026-12-25-osi-board-minutes-2024-12-20-snapshot.txt)には、ライセンスの決議が無い。委員長の告知（`license-review`・2025-01-22）は [*"At its Board meeting on December 20, 2024, the Board voted on the recommendation"*](rounds/2025-01-license-review-advpl-announcement-december-20-meeting-observed.txt#L22-L23) と書く。`ACD-1.0.review-corpus.md` の §1.68 の表は、告知から数えたので告知の日を持つ。どちらが正しいかは決めない。推薦の通（2024-11-18）は [*"The Board is scheduled to vote on the license at its next Board meeting."*](rounds/2024-11-license-review-advpl-committee-rationale-tenets-too-vague-observed.txt#L22-L23) と書き、次の会合は 11-22 なので、議事録の側と合う。

**逆側。**
1. 2025-05 の名簿は、いまの名簿ではない。その後の委員長の交代は `_lib_dossier.py` の在任の表が持つ。
2. 外の専門家を求める行は、長いライセンスを断る理由として書かれていない。人が増えれば、長い本文も読まれやすくなる。
3. 語を持たない行は読んでいない。非公開の会合の中身は議事録に無い。

**この節が establish しないこと**: 委員会が人手の不足を理由に提出を遅らせたり断ったりすること。OSC License が承認された理由。

**反映**: B15 に、2025-05-16 の「外の専門家を委員会へ」を、審査の人手の段に 1 句（逆側 2 つき）→ ドシエ / B10 の法域の段に、OSC License の「政府が自国の規則に合わせて求めた」という発言を、1 人の発言と断って 1 句 → ドシエ / `ACD-1.0.review-corpus.md` の Adversary の行に、議事録の日（2024-11-22）と告知の日（2024-12-20）が食い違う、と補い → 採掘（同じ PR）/ 議事録の読了の記録（2024-01〜2025-05 の 18 頁を語で当てた・写しは 5 頁）→ 機械層 / 本文: なし。

読んだ原文（写しと受領文）:
- `rounds/2026-12-25-osi-board-minutes-2024-11-22-snapshot.txt`
- `rounds/2026-12-25-osi-board-minutes-2024-12-20-snapshot.txt`
- `rounds/2026-12-25-osi-board-minutes-2025-03-21-snapshot.txt`
- `rounds/2026-12-25-osi-board-minutes-2025-04-18-snapshot.txt`
- `rounds/2026-12-25-osi-board-minutes-2025-05-16-snapshot.txt`
- `rounds/2025-01-license-review-advpl-announcement-december-20-meeting-observed.txt`

## 1.612 買い手の会社の特許 —— 承認済みの本文 141 本の全数。その場合を名指して外す本文は 0、寄与の時の特許に限って結果として外す本文が 1、許諾する者を「同じ支配の下の会社の全部」と定める本文が 4

（ドシエ 5c09fc・当て直しは採掘 94cc3c・2026-12-25・不利な事実 #362 と errata E112 の前例を、56 本でなく全数で数えた）

**問い。** 1.5・1.6・1.7 草案は、献呈者を取り込んだ会社の自分の特許を語で外す（1.3・7.2(a)）。承認済みの本文に、同じ会社について何か言う物が在るか。

**数え。** SPDX の一覧が OSI 承認とする 154 の id のうち、本文の在る 141 本を取り、特許の語が在る 82 本に当てた（写しと数え: `rounds/2026-12-25-approved-licences-acquirer-patents-legal-entity-affiliates-spdx-snapshot.txt`）。

| 形 | 本数 | 本文 |
|---|---|---|
| 許諾する者を取り込んだ会社の自分の特許を、その場合を名指して外す | **0** | —— |
| 許諾を、寄与した時に寄与者が持つ特許に限る（結果として買い手の特許は入らない） | 1 | OLFL-1.3 |
| 許諾する者を「動いた会社と、それを支配する・支配される・同じ支配の下に在る会社の全部」と定める | 4 | Apache-2.0・ECL-2.0・MulanPSL-2.0・Nokia |
| 同じ広さで定めた受け手が、自分の変更について特許を名指して許諾する | 6 | APSL の 4 本・RPSL-1.0・Watcom-1.0（ほかに RPL-1.1 と 1.5 は、受け手が *intellectual property rights* の語で許諾し、特許を名指さない） |
| 許諾する者が後から得る特許に、語で届く | 33 | GPL-3.0・MPL-2.0・BSD-2-Clause-Patent・BlueOak-1.0.0 ほか |
| 許諾する者の承継人と譲受人を、語で縛る（1.7 の 7.2(b) の型） | 1 | Frameworx-1.0 |
| 特許を移すとき、譲受人に引き受けさせると許諾する者が約束する（1.7 の 7.5 の型） | 1 | CECILL-2.1 |
| 合併の、受け手の側だけを決める | 6 | GPL-3.0 の系統 |

**読み。**
- (1) **同じ結果になる承認済みの前例は 1 本在る。** OLFL-1.3（2023 年に承認・#254）は、許諾を [*"owned and licensable by"*](rounds/2026-12-25-approved-licences-acquirer-patents-legal-entity-affiliates-spdx-snapshot.txt#L84-L103) その寄与者が [*"at the time of the submission of the Contribution"*](rounds/2026-12-25-approved-licences-acquirer-patents-legal-entity-affiliates-spdx-snapshot.txt#L84-L103) に持つ特許に限る。寄与者が後で買われても、買い手の特許は入らない。寄与者が自分で後から得る特許まで外すので、1.7 より狭い。
- (2) **いちばん広く使われる特許条項の本文は、逆の向きに読める語を持つ。** Apache-2.0 の *Legal Entity* は [*"the union of the acting entity and all other entities that control, are controlled by, or are under common control with that entity"*](rounds/2026-12-25-approved-licences-acquirer-patents-legal-entity-affiliates-spdx-snapshot.txt#L33-L33) で、*Contributor* はその単位で数える（[定義](rounds/2026-12-25-approved-licences-acquirer-patents-legal-entity-affiliates-spdx-snapshot.txt#L37-L37)）。献呈者を買って支配する会社は、この語の上では寄与者の側に入る。MulanPSL-2.0 は [*"the entity making a Contribution and all its Affiliates"*](rounds/2026-12-25-approved-licences-acquirer-patents-legal-entity-affiliates-spdx-snapshot.txt#L49-L49)、Nokia は [*"Nokia Corporation and its Affiliates"*](rounds/2026-12-25-approved-licences-acquirer-patents-legal-entity-affiliates-spdx-snapshot.txt#L117-L117) と定める。
- (3) **ただし、どの定義も「いつの時点の支配か」を書いていない。** 許諾の時に支配していた会社だけか、後から買った会社も入るかは、2 つに読める。だから 1.4 と同じく割れていて、「Apache-2.0 なら買い手の特許も許諾される」とは言えない。
- (4) ECL-2.0 は、定義は同じでも、雇われた個人の寄与について [*"limited to patent claims where the individual that is the author of the Work is also the inventor of the patent claims licensed"*](rounds/2026-12-25-approved-licences-acquirer-patents-legal-entity-affiliates-spdx-snapshot.txt#L45-L45) と絞る。勤め人の寄与では、買い手の特許は普通は入らない。会社の特許を語で絞る承認済みの本文は、OLFL と合わせて 2 本在る。

**逆側。**
1. 数えは語の在否である。ドシエの最初の型は OLFL-1.3 と Nokia を落とし、「前例は無い」と書きかけた。採掘が別の型で当てて見つけた。3 つ目の型なら、まだ出るかもしれない。82 本の特許の条を全部は通読していない。
2. OLFL-1.3 は、会社の取り込みには触れない。審査でこの点が論じられたかは確かめていない。同じ結果の本文が通った、というだけで、1.7 の語が審査されたことにはならない。
3. 1.7 が外すのは買い手の自分の特許だけで、献呈者自身が後から得る特許は 33 本と同じく届く（1.7・2.3）。#310（関連会社の特許に届かない）とは別の話だが、並べて問われうる。

**この節が establish しないこと**: Apache-2.0 が買い手の特許に届くこと。外す条が承認の妨げになること、または妨げにならないこと。

**反映**: #362 に、OLFL-1.3 の前例と、逆の向きに読める 4 本を（逆側つき）→ ドシエ（同じ PR）/ errata E112 の「承認済みの本文」の段に、この数えを指す 1 文 → ドシエ（同じ PR）/ 1.8 の材料: 買い手の特許について「黙る」形に戻す案と、いまの「外す」形の比較 → 本文（1.8 を開いたとき）/ 本文（1.7）: なし（決定済み）。

読んだ原文（写しと受領文）:
- `rounds/2026-12-25-approved-licences-acquirer-patents-legal-entity-affiliates-spdx-snapshot.txt`

## 1.613 ライセンスの名と略称が、既に在る名や商標と衝突した記録 —— 全 508 か月で、改名は提出者の自発の 2 件と承認後の 1 件、決める側の人が名を問題にしたのは 2 件

（採掘 d23fd4・2026-12-28・議題 190 の条件「名の判断は出す版の字を確定する前に済ませる」の材料）

**問い。** 略称「ACD」は他社の登録商標である（`ACD-OSI-BOTTLENECKS.md` の B6・PR 21804・21810・21815）。OSI のリストで、提出された名や略称が既に在る名・商標と衝突したとき、何が起き、誰が改名を求めたか。

**数え。** `~/osi-archive-cache` の両リスト全 508 か月を、引用の行（`>` で始まる行）を除いた本人の文で、名・略称の語の 80 字以内に「already in use / already used / already taken / conflicts with / clash / collide / confusingly similar / is a (registered) trademark of / trademark owned by」が在る通に当て、前後 300 字にライセンスの語が在る物を拾った（32 通）。32 通を全部読んだ。うち 25 通は、ライセンスの本文の「改変版は紛らわしくない名に変えよ」という条（Rosen 氏の OSL・CUA・RPL・Apache 2.0 ほか）を引いた物で、提出された名そのものの衝突ではない。残りに、既に冊に在る記録（OIN・AI-MIT・0BSD）を足した。

| 年 | 名 | 衝突した物 | 誰が言い、どうなったか |
|---|---|---|---|
| 2005-03 | （規則案） | —— | Brian Behlendorf 氏が OSD に [*"The name of the license may not include a the name of an individual,"*](rounds/2005-03-license-discuss-osd-rule-no-trademarked-names-behlendorf-tai-observed.txt#L26-L27) *"corporation, or other trademark."* を足す案を出した。Andy Tai 氏が [*"This may not work."*](rounds/2005-03-license-discuss-osd-rule-no-trademarked-names-behlendorf-tai-observed.txt#L59-L59) と返し、既存の良い名（BSD・GNU GPL・Apache）が商標や団体の名を含むと書いた。OSD に入った記録は無い |
| 2007-09 | Microsoft Open License（Microsoft Permissive License の改名案） | Microsoft 自身の販売プログラムの名 | Martin Olsson 氏が [*"Microsoft Open License could very well be confused with:"*](rounds/2007-09-license-discuss-ms-pl-decision-makers-observed-3of3.txt#L31-L31) と指摘し、提出者の Jon Rosenberg 氏が [*"thank you especially to Martin for pointing out the potential conflict with the Microsoft Open License name."*](rounds/2007-09-license-discuss-ms-pl-decision-makers-observed-2of3.txt#L752-L752) と書いて案を下げた（後に Microsoft Public License として承認）。**提出者の自発** |
| 2018 | Free Public License → 0BSD | 承認の後の名の混乱 | 承認の後に理事会が改名した（`review-precedents.md` §1.63） |
| 2019-08 | Contribution Public License（CPL） | 既に承認された別の CPL の略称 | 提出者の Moritz Maxeiner 氏が [*"Due to the acronym clash I've now renamed from"*](rounds/2019-08-license-discuss-libre-source-acronym-clash-rename-observed.txt#L19-L19) と書き、Libre Source License へ改名した。**提出者の自発**（審査に出る前の `license-discuss` での公開の議論） |
| 2020-12 | OIN の略称のライセンス | 団体（Open Invention Network）の略称 | Josh Berkus 氏が [*"otherwise acceptable I'd request a change of license acronym before"*](rounds/2020-12-license-review-oin-berkus-acronym-observed.txt#L27-L27) *"voting to approve it."*（`review-readings-2.md` §1.254）。**決める側の 1 人が求めた** |
| 2026-03 | AI-MIT License | 大学の名（MIT） | Simon Phipps 氏（*"(in a personal capacity)"*）が [*"license name implies an association with Massachusetts Institute of"*](rounds/2026-03-license-discuss-ai-mit-phipps-name-implies-association-observed.txt#L25-L25) と書いた（`review-readings-10.md`）。**決める側の人が懸念を述べた** |

**読み。**
1. **名の衝突は、審査で実際に出る型である。** 規則案を除く 5 件のどれでも、名か略称が、他の名・団体・商標と紛らわしいとリストで言われ、3 件で名が変わった（MS・CPL・0BSD）。OIN と AI-MIT では、決める側の人が名を問題にした。
2. **提出者が自分で先に直した 2 件は、どちらも審査を止めていない。** MS-PL は承認された。名を先に直すことは、審査の途中で求められるより安い（議題 190 の条件と同じ向き）。
3. **衝突した相手は、どれも提出者自身の名か、オープンソースの世界で知られた名（自社の販売プログラム・別のライセンス・団体・MIT ライセンスの名の元の大学）で、リストの参加者がすぐ気づく物だった。** 別の業種の会社がソフトウェアの区分で持つ登録商標と略称が同じ、という型（ACD の型）は、この 5 件に無い。

**逆側。**
1. **型の取りこぼしが在る。** 上の型の語は OIN の通（*"has always gone by the acronym"*）を拾わなかった。OIN と AI-MIT は冊に既に在ったから表に入った。だから「5 件」は下限で、全数ではない。
2. **「ACD の型の前例が無い」は不在の証明ではない。** 審査者が他業種の登録商標をどう扱うかは、記録からは決まらない。Berkus 氏の文は団体の略称についての 1 人の文で、規則ではない（OSI のどの文書にも、名の衝突を承認の条件にする規則は見つけていない）。
3. **有利にも盛らない。** 2005 年の規則案が採られなかったことは、名に商標を含む名を OSI が認めるという意味ではない。Tai 氏が言ったのは既存の名を守る理由で、他社の登録商標と同じ略称を新しく名乗ることの是非ではない。
4. 法律家は見ていない。登録が在ることは侵害を示さない（B6）。

**この節が establish しないこと**: 略称を変えれば承認の確率が上がること、変えなければ下がること。どの略称が衝突しないか。

**反映**: B6（`ACD-OSI-BOTTLENECKS.md`）に、名の衝突が審査で実際に出る型であることと、先に直した 2 件は審査を止めていないことを（逆側つき）→ ドシエ / 議題 190 の条件（名は出す版の字を確定する前に決める）の材料 → 1.8 の名の議題（統合が番号を取る）/ 本文（1.7）: なし（固定中）。

読んだ原文（写しと受領文）:
- `rounds/2005-03-license-discuss-osd-rule-no-trademarked-names-behlendorf-tai-observed.txt`
- `rounds/2007-09-license-discuss-ms-pl-decision-makers-observed-2of3.txt`・`-3of3.txt`
- `rounds/2019-08-license-discuss-libre-source-acronym-clash-rename-observed.txt`
- `rounds/2020-12-license-review-oin-berkus-acronym-observed.txt`
- `rounds/2026-03-license-discuss-ai-mit-phipps-name-implies-association-observed.txt`
