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
