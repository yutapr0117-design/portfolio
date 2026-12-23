---
file: LICENSES/ACD-1.0.review-readings-14.md
audience: OSI license-review / license-discuss participants, licence reviewers, 監査人
last-updated: 2026-12-23
reachable-via: ACD-1.0.review-readings.md
canonical-ref: LICENSES/ACD-1.0.review-readings.md / LICENSES/ACD-1.0.review-readings-13.md / LICENSES/READ-THREADS.txt / LICENSES/AS-OF.md
---

# 採掘の記録の続き（節 1.599 から）

`ACD-1.0.review-readings-13.md` は §1.597 までで 120,801 B になった（2026-12-23・`wc -c`）。同じ冊には、§1.598（2 通以下の会話の 1999〜2005 年の帯・ドシエ）が入る予定である。§1.599〜§1.602（4 節で 61,007 B）を readings-13 に足すと 150,000 B を越える。そこで、readings-11 の時に機械層と決めた目安（次の節で 150,000 B を越えるなら新しい冊・2026-12-22）に従い、越える前に節 1.599 からの節をここへ置く（統合と 2026-12-23 に決めた）。節の形・反映の欄・引用の規律は readings-13 と同じ。節番号は readings-13 の続きで、文書をまたいで重ならない（Check 500 が重複を止める）。readings-13 の既存の節は動かしていない。readings-13 の末の指し先は、§1.598 が入った後に足す。

## 1.599 OSI の blog の記事のうち、文が冊に 0 件だった 5 本を読んだ（2020〜2025・10-17 の掘削の byte の写しから）—— OSI は 2021 年に、慣れたライセンスが新しい状況に合わないことがあると書き、特別目的のライセンスを承認したと告げた。字がハードウェアの概念を含んでいても、ソフトウェアのライセンスとしての要件を満たせば承認される、とも書いた。事務局長は 2024 年に、公有の素材だけでは AI の学習の open なデータは足りないと書いた

**方法**: 2026-10-17 の掘削（`~/osi-fetch` の branch `claude/osi-oct-fetch-raw`・`fetch/2026-10-17/osi-posts/` の 104 本）のうち、記事の slug も題も冊に 0 件だった記事を、2026-12-23 に要の句で冊へ当て直した。句も 0 件だった 5 本を読み、本文を写しとして置いた（タグを外しただけで、モデルを通していない。取得の時刻・byte 数・sha256 は写しのヘッダと掘削の MANIFEST に在る）。記事の区分（News・Opinions・Press Releases・OSI opinion）と byline は、記事の頭の字のとおりに書く。slug が 0 件の記事はほかにも在る。本文の 8 語連鎖で冊と受領文に当て直した結果を、節の末に書く。

| 日付・区分・byline | 文 | ACD に当たる所 |
|---|---|---|
| 2021-02-25・News・Pamela Chestek 氏（同じ文が 03-01 に OSI Policy Team の byline で再掲） | [*"The OSI has seen that the familiar Open Source licenses are not always well-suited for these new situations. But license stewards have stepped up, submitting several new licenses for more expansive uses."*](rounds/2026-12-23-osi-blog-2021-02-25-four-new-open-source-licenses-snapshot.txt#L18-L18) 結びは [*"ultimately approving some new special purpose licenses"*](rounds/2026-12-23-osi-blog-2021-02-25-four-new-open-source-licenses-snapshot.txt#L18-L18) | B10（新しいライセンスを承認するだけの gap） |
| 同じ記事 | CERN OHL について [*"So while the wording in the CERN licenses encompasses hardware concepts, it also meets all the qualifications to be approved by the OSI as an Open Source software license."*](rounds/2026-12-23-osi-blog-2021-02-25-four-new-open-source-licenses-snapshot.txt#L23-L23) | 対象がソフトウェアに限られないこと（`ACD-1.0.against-2.md` の 237 番） |
| 同じ記事 | [*"The CAL and CERN OHL licenses are special-purpose, and the OSI does not recommend their use outside the fields for which they were designed."*](rounds/2026-12-23-osi-blog-2021-02-25-four-new-open-source-licenses-snapshot.txt#L26-L26) | 承認と推奨は別であること |
| 2024-05-07・Opinions・Stefano Maffulli 氏 | [*"AI needs data and limiting open datasets to only public domain sources will never give them a chance to match the size of the proprietary ones."*](rounds/2026-12-23-osi-blog-2024-05-07-datasets-public-domain-not-enough-for-ai-snapshot.txt#L24-L24) | 学ばれるための作品を増やすという目的 |
| 同じ記事 | 公有の素材だけの道を受け入れることは [*"risks cementing the dominant positions of existing large corporations"*](rounds/2026-12-23-osi-blog-2024-05-07-datasets-public-domain-not-enough-for-ai-snapshot.txt#L21-L21)。この行き方は [*"may lead to bad policies, reinforcing the power of copyright holders"*](rounds/2026-12-23-osi-blog-2024-05-07-datasets-public-domain-not-enough-for-ai-snapshot.txt#L17-L17) | 学習に許可が要るという前提を強める恐れ |
| 2020-07-20・Press Releases・OSI Policy Team（署名は The OSI Board of Directors） | [*"we know that an email list is a suboptimal way to perform the license review process. We have published a Request for Proposals for a contractor"*](rounds/2026-12-23-osi-blog-2020-07-20-license-review-process-update-snapshot.txt#L18-L18) | 審査の場（B14・予告されたルールの改定） |
| 2024-11-13・News・Lynette Rayle 氏 | ClearlyDefined は [*"The license in the definition will now be a LicenseRef with prefix LicenseRef-scancode- if ScanCode identifies a non-SPDX license."*](rounds/2026-12-23-osi-blog-2024-11-13-clearlydefined-v2-licenserefs-snapshot.txt#L18-L18)。利用者へは [*"Deny lists need to be exhaustive to prevent a new license from being allowed by default."*](rounds/2026-12-23-osi-blog-2024-11-13-clearlydefined-v2-licenserefs-snapshot.txt#L47-L47) | SPDX の一覧に無い間の識別（16.1）・新しいライセンスの採用の費用（B2） |
| 2025-02-18・OSI opinion・Jordan Maris 氏 | [*"There is no need to bring up the new Open Source AI Definition v.1.0 to evaluate if the Llama 3 model series and its Llama 3.x community licences convey basic freedoms to their users."*](rounds/2026-12-23-osi-blog-2025-02-18-metas-llama-license-still-not-open-source-snapshot.txt#L18-L18) | AI に関わるライセンスも OSD で判じられること |

**読み。**
- (1) **B10。** register の B10 は、新しいライセンスを承認するだけの gap が残っているかを問う。OSI 自身が 2021 年に、慣れたライセンスが新しい状況に合わないことがある、と書いた。そのうえで、新しい考えのライセンスを「特別目的」として承認したと告げた。ACD-1.4 の前文は、機械が作り・読み・改良する状況に、慣れた道具が 3 つの点で合わないと書く。型は同じである。§1.593 の 2020-07 の委員長の文（増殖を抑える望みが適したライセンスを妨げたかもしれない）の、7 か月後の文でもある。
- (2) **対象の広さ。** CERN OHL は、字がハードウェアの概念を含む。告知は、ソフトウェアのライセンスとしての要件を満たすので承認した、と書く。§1.595 の Piana 氏 2023（内容のライセンスが承認されないのは、ソフトウェアに当てにくいから）と同じ線である。ACD-1.4 の §1.3 は、Work の例の先頭に source code と object code を置く。
- (3) **承認と推奨。** OSI は、承認した特別目的のライセンスを、その分野の外で使うことを勧めなかった。ACD が承認されても、学ばれるための作品の外で勧められるとは限らない。ACD の前文は、対象を *"works that are meant to be learned from"* と書くので、この限りと食い違わない。
- (4) **目的。** 当時の事務局長は、公有の素材だけでは open な学習のデータが足りないと書いた。ACD は、著作権の切れていない作品を、作者が自分で公有に置く道具である（§3.1）。足りないと言われた側の量を、作者の意思で増やす。
- (5) **審査の場。** 理事会は 2020 年に、email の list は審査に向かないと書き、別の場を作る委託を募った。2026 年のいまも審査は list で行われ、Discourse の層が別に在る（§1.589）。場と規則は、OSI 自身が 6 年前から変えたいと書いているものである。オーナーが待っているルールの改定は、この線の続きに在る。
- (6) **識別。** OSI の下の道具は、SPDX の一覧に無いライセンスを LicenseRef の形で扱う。ACD-1.4 の §16.1 の通知は、一覧に載るまでの間 *"LicenseRef-ACD-1.4"* を使うと書く。形は合っている。
- (7) **AI と OSD。** OSI は、モデルのライセンスを OSD で判じた。挙げた欠陥は、使用の制限と、特定の地域の人の排除である。ACD は条件を持たないので、この型の欠陥は無い。

**逆側。**
1. 2021 年の告知は、承認の後に書かれた説明である。CAL は版を重ねて承認され（記事自身が、list が多くの問いを出したと書く。理由書は `ACD-1.0.against-2.md` の 268 番の周り）、CERN は組織の steward で、告知の時点で使う project が在った（記事が人工呼吸器の project を挙げる）。ACD には、どちらも無い（B1・B2）。「新しい状況」を言えば承認される、という前例ではない。
2. 2 年後、理事会は Mulan OWL を open culture のライセンスとして不承認にした（237 番）。ハードウェアの概念は 2021 年に通り、文化の作品は 2023 年に通らなかった。ACD の §1.3 は audiovisual material も挙げる。どちらの側に置かれるかは、この記事からは出ない。
3. Maffulli 氏の記事は意見で、勧めるのは政策の提案である。同じ記事は、公有の素材に頼る行き方が著作権者の力を強める政策につながることを恐れる。作者が献呈して初めて学習に使える、という形は、学習に許可が要るという前提に乗っていると読まれうる。ACD-1.4 の前文は、問いが多くの法域で未決だと書くだけで、許可が要るとは書かない。それでも、この恐れは ACD に向く。
4. 2020 年の理事会の文は、取り組みを始めるという告知である。委託の結果も、新しい場も、この記事には無い。6 年後も list が使われていることは、変えるのが難しいことの記録でもある。
5. ClearlyDefined が付けるのは *"LicenseRef-scancode-"* の形で、ScanCode の LicenseDB に載ったライセンスである。ACD がそこに載っているかは確かめていない。ACD の通知が書く LicenseRef は、別の名前空間である。同じ記事は、deny list を網羅的にせよと勧める。新しいライセンスは、利用する組織の方針で初めは通らない側に置かれやすい（B2 の費用）。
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
- (1) **承認の基準の書き方。** 2007 年の告知は、承認の理由を OSD の 10 の基準を満たすという合意に置き、合意は全会一致でなくてよいと書いた。指摘は *germane*（そのライセンスに関わるもの）に限って提出者が対処した、とも書く。ACD への問いのうち、OSD に関わらないもの（書き手が AI であること、提出者が個人であること）は、この書き方では承認の理由の外に在る。
- (2) **答えること。** 告知は、提出者が問いに答えたことを、承認の経緯として書く。§1.592 の MindTree（答えなかったことが却下の勧告の理由に書かれた）の裏側である。B14 の下で、答える文はオーナーが自分の言葉で書く。
- (3) **同じ扱い。** 告知は、open source の側と摩擦のあった提出者が、公開された手順のとおりに出し、特別な扱いを求めも受けもしなかったと書く（*"didn’t ask for special treatment, and didn’t receive any"*・同じ頁の同じ段）。提出者が誰かで手順を変えない、という OSI 自身の文である。
- (4) **長さ。** 同じ承認についての記事は、短く整っていることを GPLv3 や CDDL と比べて良いこととして書いた。ACD の本文は長い。語数に上限を置き、効果を変えずに短くするという議題 114 と議題 116 の決定は、この向きに沿う。
- (5) **特許の許諾。** 2013 年の委員会は、特許の許諾を持たないライセンスの位置づけを論じ始めた。ACD が gap の 1 つに数える「公有への献呈は特許を明示で除くか黙る」は、委員会が 10 年以上前に課題として挙げた種類の問いである。
- (6) **役。** 2011 年の報告は、Nelson 氏が 10 年のあいだ審査を率いたと書く。2007-10 の告知は、同じ回の理事会に License Approval Chair の助言が在ったと書く。§1.592 の表の補い（2007-10 の報告の通には委員長の自称が無い）に、OSI の側の文が 2 つ加わる。ただし、どちらも Nelson 氏を chair と名指してはいない。
- (7) **早く、公開で。** MPL 2.0 の記事は、公開の場での起草と改訂、早い段階で OSI に近づいたことを、容易な承認の経緯として書く。§1.595 の Kuhn 氏 2018（SSPL は草案の段階で OSI の誰にも見せられなかった）の裏側である。ACD は、1.0 を `license-discuss` へ出し、以後の草案を公開で改訂している。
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
