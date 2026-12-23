---
file: LICENSES/ACD-1.0.review-readings-13.md
audience: OSI license-review / license-discuss participants, licence reviewers, 監査人
last-updated: 2026-12-23
reachable-via: ACD-1.0.review-readings.md
canonical-ref: LICENSES/ACD-1.0.review-readings.md / LICENSES/ACD-1.0.review-readings-12.md / LICENSES/READ-THREADS.txt / LICENSES/AS-OF.md
---

# 採掘の記録の続き（節 1.589 から）

`ACD-1.0.review-readings-12.md` は §1.588 を足した時点で 145,631 B になった（2026-12-23・`wc -c`）。§1.589（8,900 B）を足すと 150,000 B を越える。そこで、readings-11 の時に機械層と決めた目安（次の節で 150,000 B を越えるなら新しい冊・2026-12-22）に従い、越える前に節 1.589 からの節をここへ置く。節の形・反映の欄・引用の規律は readings-12 と同じ。節番号は readings-12 の続きで、文書をまたいで重ならない（Check 500 が重複を止める）。readings-12 の既存の節は動かしていない。

## 1.589 OSI の Discourse の層の残りを検索で見た —— 2024-10 の moderation の告知（topic 664）は投稿の頻度と繰り返しを根拠にし、書き手が AI かには触れない。行動規範と AI の語では、2026-08 以降の投稿は取った日に 0 件

**問い**: §1.587・§1.588 で読み残した Discourse の層に、ACD の論点（B14 の AI の投稿・リストへの投稿の量・献呈の形）に当たる決める側の文はあるか。

**方法**: 2026-12-23 に、web-fetch の agent が Discourse の JSON を 1 本ずつ取った（どれも HTTP 200・どれも 1 頁。agent は個々の取得の時刻を返さないので、時刻は agent を回した窓で書く）。
- (a) 決める側の名簿（`census_decision_statements.py` の DECIDER_NAMES）のうち、§1.587 の既定の 12 人と §1.588 の 3 人の外にいる 20 人の姓で、`/u/search/users.json` を引いた（10:43〜10:46 UTC）。
- (b) 献呈の語の 6 つ（CC0・"public domain"・waiver・dedication・Unlicense・"0BSD"）で、`search.json` を引いた（10:46〜10:49 UTC）。
- (c) 行動規範と AI の語の 5 つ（"code of conduct"・"AI generated"・"AI-generated"・LLM moderation・"mailing list" AI）で、`search.json` を引いた（10:49〜10:54 UTC）。
(c) で見つけた topic 664 は書籍に 0 件だったので（題の slug と告知の句を `LICENSES/` と `docs/` で grep して 0）、全 11 投稿を `discourse_posts.py` で取り、受領文にした（[`2024-10-osi-discourse-community-guidelines-moderation-observed.txt`](rounds/2024-10-osi-discourse-community-guidelines-moderation-observed.txt)）。検索は、どの語でも利用者の全部の投稿を返す保証が無い。(b) と (c) の多くは、API の抜き出し（blurb）だけで見た。

**(a) の結果**: 20 人のうち Discourse に居たのは Aniszczyk 氏・Choudhury 氏・Vignoli 氏の 3 人である。投稿は Aniszczyk 氏 4・Choudhury 氏 1・Vignoli 氏 0 だった。全文を読んだ 855/10（Aniszczyk 氏）と 855/11（Choudhury 氏）は、2025-03 の理事選の候補への OSAID の問いへの答えで、ライセンスの審査に触れない。Aniszczyk 氏の残りの 3 件は抜き出しだけで見たので、論点が無いとは書かない。

**(b) の結果**: 35 投稿のうち、決める側の人の投稿は 5 件だった（Phipps 氏 284/1 は標準の文書を public domain に、という EU の規則の話。Piana 氏 846/1 と Vidal 氏 798/23・831/1・782/1 は一般の語の dedication）。抜き出しで見た限り、献呈の形（CC0・Unlicense・権利の放棄）を論じた決める側の文は無い。

**(c) の結果**: 20 投稿のうち、2026-08-01 以降の日付の投稿は 0 件だった（最も新しいのは 1151/1152 の 2025-06-09）。引き金 (a) の議論は、取った日の Discourse に無い。ただし、引き金 (a) は opensource.org の行動規範のページそのものの改定で、それは統合の日次（`fetch_osi_watch.py`）が見ている。Discourse に 0 件であることは、ページが改定されていないことを意味しない。決める側の人の投稿は Vidal 氏 5 件と Randal 氏 1 件で、AI の生成した内容に触れたのは §1.587 の 638/16 と 1151/1152 だけだった。

| 書き手（役・日付・投稿） | 原文 | この節の読み |
| :-- | :-- | :-- |
| Vidal 氏（事務局・moderator・2024-10-11・664/1・取った日の版） | [*"Please be mindful of the frequency of your posts so that everyone has a chance to participate."*](rounds/2024-10-osi-discourse-community-guidelines-moderation-observed.txt#L25-L25) / [*"please refrain from repeating the same points or arguments"*](rounds/2024-10-osi-discourse-community-guidelines-moderation-observed.txt#L27-L27) / [*"Repetitive posting, unnecessary topic creation, or failure to follow guidelines may result in actions being taken by the moderation team."*](rounds/2024-10-osi-discourse-community-guidelines-moderation-observed.txt#L33-L33) | moderation の根拠に、投稿の頻度・同じ論の繰り返し・新しい topic の立てすぎを挙げた |
| Zacchiroli 氏（2024-10-11・664/3） | [*"the very same arguments, no matter how good they are, are reposted tens of times, by the very same 2-3 people."*](rounds/2024-10-osi-discourse-community-guidelines-moderation-observed.txt#L59-L59) / [*"My 0.02€, as a mere volunteer participant in the OSAID process."*](rounds/2024-10-osi-discourse-community-guidelines-moderation-observed.txt#L65-L65) | 同じ論が同じ少数の人に何十回も繰り返された、とする。本人は一参加者として書いた |
| Dingemanse 氏（2024-10-11・664/4・取った日の版） | [*"some degree of repetitiveness in the most recent week or two may be the result of issues not clearly being responded to"*](rounds/2024-10-osi-discourse-community-guidelines-moderation-observed.txt#L78-L78) | 繰り返しは、論点に答えが無いことから生まれた、とする |
| Kjernsmo 氏（2024-10-11・664/5） | [*"I think the way to go once that happens is not to try to limit the conversation, but to restructure the manner of the conversation."*](rounds/2024-10-osi-discourse-community-guidelines-moderation-observed.txt#L98-L98) | 話を制限するのでなく、話し方を組み替えるべきだ、とする |
| Zhou 氏（2024-10-13・664/11） | [*"It is well-motivated to maintain a good discussion environment. But in any sense please do not use the moderation to bypass the training data issue."*](rounds/2024-10-osi-discourse-community-guidelines-moderation-observed.txt#L206-L206) | moderation で論点を避けるな、とする |

**読み。**
- (量の物差し) 2024-10 の事務局の moderation の告知は、投稿の頻度・繰り返し・topic の立てすぎを根拠にした。2026-12-22 に Vidal 氏が `license-review` で同じ提出者の残りのライセンスを *"to avoid flooding the list"* と留めたこと（§1.584）は、同じ向きの量の物差しである（我々の読み）。ACD の側では、オーナーが自分の言葉で送る投稿を少なく保ち、同じ論を繰り返さないことが、この物差しに合う。
- (B14 との違い) 664 の告知は、誰が書いたか（AI か）に触れない。§1.587 の 638/16（AI の生成した内容を場から外すよう頼んだ）の 4 日後だが、告知の字は量の規則だけである。
- (B10) 献呈の形について、Discourse に決める側の文は見つからなかった（抜き出しで見た限り）。B10 の材料は、メールのアーカイブと §1.587・§1.588 の外に、この層からは増えない。

**逆側（同じ重さで）。**
1. 664 の告知の根拠は頻度・繰り返し・topic の立てすぎで、書き手が AI かには触れない。B14 の通知（2026-09-09・AI が大半を書いた投稿を拒む）とは基準が別で、664 は B14 の線を支えも緩めもしない。
2. Zacchiroli 氏の *"by the very same 2-3 people"* は、特定の投稿者の量についての所見で、決定ではない。本人は一参加者として書いた（L65）。誰を指すかは書いていない。
3. 同じ topic の参加者のうち 3 人（Dingemanse 氏・Kjernsmo 氏・Zhou 氏）は、繰り返しは答えの無さから生まれた、moderation で論点を避けるな、と書いた。量の物差しは、答えの無い論点を黙らせる道具にもなりうる、という読みが同じ場所に在る。
4. §1.584 の「溢れさせない」は 2 年後の別の場（`license-review`）の別の人への文で、664 との結びは我々の読みである。
5. (c) の 0 件は、Discourse の検索が返したものだけについての 0 である。引き金 (a) の改定が来ていないとは書かない（上の (c) の結果）。
6. (a) の 20 人の姓の検索は、表示名に姓を持たない人を拾わない。

**この節が establish しないこと**: 行動規範のページが改定されていないこと。664 の告知と §1.584 の文が同じ規則に基づくこと。決める側に献呈の形への文が Discourse に無いこと（抜き出しで見た範囲の外）。

**反映**: B14（664/1 を、B14 の通知とは基準が別の量の物差しとして。逆側 1・3・4 と一緒に —— ドシエへ）/ B13・送る文の規律（オーナーの投稿を少なく保ち、同じ論を繰り返さない —— REVISION-PROTOCOL のゲート 0 の注として、逆側 3 と一緒に —— ドシエへ）/ 引き金 (a) の見張り（Discourse の層には 2026-12-23 の時点で議論が無い。ページの改定は日次が見る —— 統合へ）/ 本文へは なし。

## 1.590 旧い手順の頁（OSI のサイトの archive・2023-03）を読んだ —— 2019-01 に理事会が採った 4 つの決定（Withhold approval を含む）、条件つきの承認、「次の理事会までに」という期限は、いまの頁に無い。作業部会は手順の改定を 2023-06 に終えた（委員長の文）。2007-12 の改定の前後の版は取れない

**方法**: `review-rules.md` §1.141 は「旧い手順のページは手元に無い」と書いている。10-17 の掘削の CDX（`~/osi-fetch/fetch/2026-10-17/wayback/cdx_opensource_org_approval.json`・`/approval` の 384 版）から、2007-12-12 の改定の前後の 2 版（2007-11-11 20:54・2007-12-18 01:46）を web-fetch の agent で読もうとした。2026-12-23 11:0x UTC に取得の道具は web.archive.org を受け付けなかった（*unable to fetch from web.archive.org*・2026-11-27 にも同じ拒否が `census_board_self_identification.py` の docstring に在る）。回り道はしていない。代わりに、OSI 自身の GitHub の repo `OpenSourceOrg/osi_website_archive`（説明は *Archive of OSI's website (March 2023)*・commit は 1 本・2023-03-27・Nick Vidal 氏）の `approval.html` を `gh api` で byte のまま 1 本取り（11:14 UTC）、本文を `rounds/2026-12-23-osi-website-archive-2023-03-approval-page-snapshot.txt` に置いた。HTML 自身が、2023-03-22 10:55 GMT に `archive.opensource.org/approval` から HTTrack で写したと書いている。いまの頁は `rounds/2026-09-14-osi-normative-pages-snapshot.txt` の写しで比べた（12-23 03:40 UTC の週次の取得でも content-sha256 は同じ・Last modified は 2024-03-13 のまま）。改定の時期を探して、2023〜2024 の両リストの決める側の人の通を「process」の語で全部当て、委員長の 1 通を受領文にした（`rounds/2024-02-license-review-chestek-working-group-completed-june-2023-observed.txt`）。

| 旧い頁（2023-03-22 の写し） | いまの頁（2026-09-14 の写し） | 向き |
| :-- | :-- | :-- |
| [*"No later than the next available Board meeting after the Decision Date, the OSI will select one of four possible decisions:"*](rounds/2026-12-23-osi-website-archive-2023-03-approval-page-snapshot.txt#L62-L62) | [*"The License Committee observes the ongoing discussion to determine whether it has reached a conclusion and whether there is consensus on approving or rejecting the license."*](rounds/2026-09-14-osi-normative-pages-snapshot.txt#L28-L28) / [*"This process may require that the Decision Day be further extended."*](rounds/2026-09-14-osi-normative-pages-snapshot.txt#L28-L28) | 決める時期が、次の理事会から合意の判定へ移った。いまの頁に Board meeting の語は無い |
| [*"Withhold approval, if (a) the OSI determines that approval would require reworking the license and (b) the license submitter appears willing and able to revise the license constructively."*](rounds/2026-12-23-osi-website-archive-2023-03-approval-page-snapshot.txt#L66-L66) | [*"If the license submitter would like to change the language of the license, the current version of the license should be withdrawn from review and an updated version submitted."*](rounds/2026-09-14-osi-normative-pages-snapshot.txt#L28-L28) | 直す意思のある提出者のための「保留」の決定は頁から消えた。直すなら取り下げて出し直す（§1.82） |
| [*"A license may be approved on the condition that a change be made, but in general a license requiring changes will have to be resubmitted."*](rounds/2026-12-23-osi-website-archive-2023-03-approval-page-snapshot.txt#L64-L64) | [*"However, a license cannot be changed while it is being considered."*](rounds/2026-09-14-osi-normative-pages-snapshot.txt#L28-L28) | 条件つきの承認は、旧い頁でも例外で、いまの頁には無い |
| [*"Has appropriate standing: License Steward"*](rounds/2026-12-23-osi-website-archive-2023-03-approval-page-snapshot.txt#L43-L43) | [*"Anyone, but the License Steward is preferred."*](rounds/2026-09-14-osi-normative-pages-snapshot.txt#L28-L28) | 新しいライセンスを出せる人が広がり、いまは自然人であることを求める。オーナーは steward で自然人なので、どちらの頁でも満たす |
| [*"Legal review: Describe any legal review the license has been through, and provide results of any legal analysis if available"*](rounds/2026-12-23-osi-website-archive-2023-03-approval-page-snapshot.txt#L47-L47) | [*"Describe any legal review the license has been through, including whether it was drafted by a lawyer."*](rounds/2026-09-14-osi-normative-pages-snapshot.txt#L28-L28) | §1.141 の表の 2014-03-13 の Villa 氏の語が、2023-03 の写しの頁にも在った。いまの語は「法律家が起草したか」を足した |
| [*"Discourage vanity and duplicative Licenses"*](rounds/2026-12-23-osi-website-archive-2023-03-approval-page-snapshot.txt#L28-L28) / [*"Identify appropriate License Proliferation Category"*](rounds/2026-12-23-osi-website-archive-2023-03-approval-page-snapshot.txt#L27-L27) | [*"Discourage duplicative and poorly written licenses and those with unexpected requirements"*](rounds/2026-09-14-osi-normative-pages-snapshot.txt#L28-L28) | 目的に「予期しない要件」が足され、増殖カテゴリの特定が目的から外れた |

**時期**（どれも幅で書く。写しの日付は、その時に頁がその形だったことしか言わない）:
- 2019-01-18: Fontana 氏が 4 つの決定を持つ手順を出した（[*"On the Decision Date, the OSI will announce one of four possible decisions:"*](rounds/2019-01-license-discuss-decision-process-fontana-adopted-refined-observed.txt#L45-L45)）。その案の承認は、議論から合意が現れていることと、OSI が OSD への適合を認めることの両方を要件にしていた（同じ受領文の L50〜L53）。旧い頁では承認の要件が「議論を考慮したうえで OSI が認める」になり、期限が「次の理事会までに」になっている。どこで磨かれたかは、この 2 つの写しからは分からない。
- 2023-03-22: 旧いサイトの写し。写しの元はすでに archive の host だったので、この日に本サイトの頁が何と書いていたかは言えない。
- 2023-06: [*"In June 2023, the License Review Working Group completed its work revising the license review process."*](rounds/2024-02-license-review-chestek-working-group-completed-june-2023-observed.txt#L19-L20)（Chestek 氏・2024-02-25・署名は *Chair, License Review Committee*）。
- 2023-09-13: 委員会の Mulan の理由書は、まだ旧い頁の型の期限で書いている（[*"Decision date: due no later than the first Board meeting after April 20,"*](rounds/2023-02-license-review-mulanowl-open-works-observed-3of11.txt#L117-L117)）。
- 2023-09-26〔2026-12-23 補い（採掘）〕: OSI の告知が [*"The updated license review process is now live and below are the most important changes."*](rounds/2026-12-23-osi-blog-2023-09-26-how-the-osi-checks-new-licenses-snapshot.txt#L25-L25) と書いた（§1.591）。理事会は 2023-06-16 に作業部会の案を修正つきで承認していた。新しい手順が有効になったと OSI が告げたのは、遅くとも 2023-09-26 である。ただし告知が挙げる要件の 1 つ（他の人が使いうる例）はいまの頁に無いので、告知の日の頁がいまの頁と同じ文だったとは言えない。上の Mulan の理由書の日付は、この告知の 13 日前である。
- 遅くとも 2024-03-13: いまの頁の Last modified。いまの文がいつ本サイトに出たかは、この記録からは決まらない。

**読み。**
- (1) 出してから直す道は、いまの頁には 1 つしか無い（取り下げて出し直す）。旧い頁の条件つきの承認と Withhold は、いまの審査に当てはめない。出す版を先に確定する、という計画の順は、いまの頁と合う。
- (2) 待ちの見込みは、いまの頁の語で書く。旧い頁の「次の理事会までに」は、いまの規則ではない。`review-corpus.md` §1.72 がその型の句を「process ページの」語としていたのは誤りなので、同じ PR で〔訂正〕を付けた。
- (3) いまの頁は「法律家が起草したか」を述べさせる。ACD の答えは B1 の開示（法律家の起草ではない）であり、旧い頁の「分析の結果を出す」より答えやすい問いになった。
- (4) 「予期しない要件」は、いまの頁の目的の語である。審査者が、モデルと出力に及ぶ ACD の射程をこの語で量りうる（B10・B15）。

**逆側。**
1. 頁の差は、頁の上で何が変わったかであって、なぜ変えたかではない。理由の文は、旧い頁にも、いまの頁にも、委員長の 2024-02-25 の通にも無い。§1.141 の「外した理由の文は見つかっていない」は 2007 年の改定について、そのまま残る。作業部会の勧告の本文は読んでいない。理由はそこに在るかもしれない。〔2026-12-23 補い（採掘）: 勧告の本文は §1.591 で読んだ。手順全体を変えた理由の文（審査の list の役割がわかりにくい・増殖のカテゴリはもう要らない）は在る。Withhold・条件つきの承認・「次の理事会までに」の期限を外した理由の文は無い。理事会の 2023-06-16 の議事録も、採った理由を書いていない。〕
2. 旧い頁の写しは、移した後の旧いサイトのものである。2023-03 の時点で OSI が適用していた規則とは言えない。
3. 頁の語と実務の語は、同時には移っていない。2023-09 の委員会はまだ旧い型の期限を書いた。いまの審査でも、委員会が旧い型の語を使うことはありうる。
4. Withhold が頁から消えたことは、直す意思のある提出者に猶予が無いことを意味しない。いまの頁でも、委員会は *"ask for further discussion"* ができ、Decision Day は延びうる。
5. 「予期しない要件」の語が ACD に向けられた記録は無い。(4) は審査者が使いうる物差しの指摘で、当たるかの判定ではない。

**この節が establish しないこと**: 2007-12 の改定の前後の頁の文（取れなかった）。いまの文が本サイトに出た日。4 つの決定のうち Withhold が実際に使われたか（Mulan の理由書の見出しは *"Reasons for withholding approval"* だが、2023-09-15 の理事会の動議は reject で、冊の「不承認」は正しい。10-17 の掘削の議事録の写しで確かめた）。

**反映**: 記録の訂正と補いはこの PR に入れた（`review-corpus.md` §1.72 に〔訂正〕、`review-rules.md` §1.141・§1.82・§1.102 に〔補い〕）/ 提出の材料の待ちの見込み・出してから直す道（読み (1)(2)）→ ドシエ / 「予期しない要件」の物差し（読み (4)・逆側 5）→ ドシエ（B10・B15 の注として）/ 作業部会の勧告の本文（2023）を読む → 採掘の次 / 本文: なし。

## 1.591 作業部会の勧告（2023-01-26）・理事会の承認（2023-06-16）・事務局長の告知（2023-09-26）を読んだ —— 手順を変えた理由として書かれているのは「審査の list の役割がわかりにくい」と「増殖のカテゴリはもう要らない」の 2 つ。新しいライセンスに「他の人が使いうる例」を求める項は、勧告と告知に在り、いまの頁に無い

**方法**: §1.590 の続き。冊は 3 本とも読んでいなかった（slug と題で `git grep` すると、外部の報告と list の通が URL を引くだけだった）。10-17 の掘削（Mac の監視セッション portfolio-66・branch `claude/osi-oct-fetch-raw`・`fetch/2026-10-17/MANIFEST.md` に URL・HTTP 200・byte 数・sha256・取得時刻が在る）の byte の写しから、本文をモデルを通さずに取り出して 3 本の写しにした。
- 勧告: `rounds/2026-12-23-osi-blog-2023-01-26-license-review-wg-recommendations-snapshot.txt`（OSI の blog・byline は Pamela Chestek 氏）
- 理事会の承認: `rounds/2026-12-23-osi-board-minutes-2023-06-16-snapshot.txt`
- 告知: `rounds/2026-12-23-osi-blog-2023-09-26-how-the-osi-checks-new-licenses-snapshot.txt`（OSI の blog・byline は Stefano Maffulli 氏）

いまの頁は、12-23 03:40 UTC の週次の取得（content-sha256 は 12-05 と同じ）で語を当てた。

| 文 | 誰が・いつ | 向き |
| :-- | :-- | :-- |
| [*"We have received feedback that it is very difficult to navigate the review process because it is not clear the role of the license-review email list and its relationship to the OSI."*](rounds/2026-12-23-osi-blog-2023-01-26-license-review-wg-recommendations-snapshot.txt#L28-L28) | 勧告・2023-01-26 | 手順を変えた理由の 1 つ目。告知も [*"focusing on the difficulty in navigating the review process"*](rounds/2026-12-23-osi-blog-2023-09-26-how-the-osi-checks-new-licenses-snapshot.txt#L27-L27) と書く |
| [*"was very beneficial when it was adopted but is no longer needed for the purpose"*](rounds/2026-12-23-osi-blog-2023-01-26-license-review-wg-recommendations-snapshot.txt#L55-L55) | 勧告・2023-01-26（増殖を防ぐカテゴリについて） | 理由の 2 つ目。§1.590 の表の 6 行目（増殖カテゴリの特定が目的から外れた）の理由の文に当たる |
| [*"Provide examples of others’ potential use of the license to demonstrate that it is not a license that is uniquely usable only by the license submitter."*](rounds/2026-12-23-osi-blog-2023-01-26-license-review-wg-recommendations-snapshot.txt#L40-L40) | 勧告・2023-01-26（新しいライセンスの提出者に） | 新しいライセンスの提出者に、他の人が使いうる例を求める |
| [*"Minor edits were made to the definition of Legacy. Catharina moved to approve the proposal as amended."*](rounds/2026-12-23-osi-board-minutes-2023-06-16-snapshot.txt#L22-L22) | 理事会・2023-06-16 | 理事会の承認。議事録の文に理由は無い。修正として書かれているのは Legacy の定義だけ |
| [*"The updated license review process is now live and below are the most important changes."*](rounds/2026-12-23-osi-blog-2023-09-26-how-the-osi-checks-new-licenses-snapshot.txt#L25-L25) | 告知・2023-09-26 | いまの手順は遅くとも 2023-09-26 に有効だった、と OSI が告げた |
| [*"provide examples of others’ potential use of the license to demonstrate that it is not a license that is uniquely usable only by the license submitter"*](rounds/2026-12-23-osi-blog-2023-09-26-how-the-osi-checks-new-licenses-snapshot.txt#L29-L29) | 告知・2023-09-26 | 告知は、この要件を有効になった手順の変更として挙げる |
| [*"Recognizing that holding conversations over email is uncomfortable for all actors, we’re designing a better system."*](rounds/2026-12-23-osi-blog-2023-09-26-how-the-osi-checks-new-licenses-snapshot.txt#L36-L36) | 告知・2023-09-26 | 審査の場を email の外へ移す予告。§1.588 の Maffulli 氏の 2024-04 の予告と同じ向き |

**何が変わったか（いまの頁との照合）**（写しは `rounds/2026-09-14-osi-normative-pages-snapshot.txt`。12-23 03:40 UTC の週次の取得も Last modified は同じ 2024-03-13）: 勧告が新しいライセンスの提出者に求めた 4 項のうち、最初の 3 項はいまの頁に逐語で在る（[*"Describe what gap not filled by currently existing licenses that the new license will fill."*](rounds/2026-09-14-osi-normative-pages-snapshot.txt#L28-L28)、[*"Compare it to and contrast it with the most similar OSI-approved license(s)."*](rounds/2026-09-14-osi-normative-pages-snapshot.txt#L28-L28)、[*"Describe any legal review the license has been through, including whether it was drafted by a lawyer."*](rounds/2026-09-14-osi-normative-pages-snapshot.txt#L28-L28)。勧告の同じ 3 項は [*"Describe what gap not filled by currently existing licenses that the new license will fill."*](rounds/2026-12-23-osi-blog-2023-01-26-license-review-wg-recommendations-snapshot.txt#L37-L39) で始まる 3 項）。4 項目の「他の人が使いうる例」だけが無い（*"potential use"*・*"uniquely usable"*・*"examples of others"* は 0 件）。勧告の *"Preferred"* の区分も、手順の頁の行では 0 件だった（写しの別の行に在る 1 件は OSAID の頁の *"Preferred form to make modifications"* で、区分の語ではない）。Legacy の定義も勧告と逐語で同じである（[*"A “legacy” license is one that has been in use for at least five years by more than twenty projects maintained by different unrelated entities."*](rounds/2026-09-14-osi-normative-pages-snapshot.txt#L28-L28)）。告知はこれを *"a number of different unaffiliated entities"* と言い換えている。理事会が加えた Legacy の定義の「軽い修正」がどれかは、勧告といまの頁のこの文を比べても見えない。承認の基準の側には、どの licensor も文を変えずに使えるという *"reusable"* の基準が在る（`review-rules.md` §1.70）。これは本文の形の基準で、提出者に例を示させる要件ではない。

**読み。**
- (1) **なぜ: 手順を変えた理由の文は在る。ただし手順全体についての理由で、個々の削除の理由ではない。理事会の議事録は、採った理由を書いていない。** 勧告と告知が挙げるのは、審査の list の役割がわかりにくいことと、増殖を防ぐカテゴリが要らなくなったことである。§1.590 の Withhold・条件つきの承認・「次の理事会までに」の期限を外した理由は、3 本のどれにも無い。§1.590 の逆側 1 と、§1.141 の「外した理由の文は見つかっていない」は、そのまま残る。
- (2) **§1.590 の時期の幅が狭まる。** 勧告（2023-01-26・議論を 4 か月開くと書いた）→ 理事会の承認（2023-06-16・"as amended"）→ 告知（2023-09-26・"now live"）→ いまの頁の Last modified（2024-03-13）。2023-09-13 の Mulan の理由書が旧い型の期限で書かれているのは、"now live" の告知の 13 日前にあたる。
- (3) **B2（利用者は 1 件）について。** 「他の人が使いうる例」は、いまの頁の要件ではない。ただし、OSI 自身が「いま有効な手順」の変更として告知した文には在る。審査者が求めることはありうるので、`submission-reference.md` §4b がこの問いに答えている（本文の形の証拠と、使いうる人）のは残すのが安全である。§4b の *"OSI's review process asks a submitter to show …"* の出典は、いまの頁ではなく告知と勧告である（ドシエへ）。

**逆側。**
1. 告知と勧告の「他の人が使いうる例」が、いまの頁に無い理由は分からない。頁が後で外したのか（2024-03-13 の改定の中身は見ていない）、頁に初めから入らなかったのかも分からない。いまの頁を権威とすれば要件ではなく、告知を権威とすれば要件である。どちらを取るかは我々には決められない。
2. 勧告の理由は書き手（作業部会）の説明である。理事会の議事録は採った理由を書いていない。告知は *"you can read more at the License Review Working Group wiki"* と書くが、その wiki（討議の記録・link 先は `wiki.opensource.org/bin/Working-Groups-Incubator-Projects/Recommendation-License-Review-Process`）は読んでいない。`PEER-REVIEW-WATCH.md` の 2026-09-20 の段は、`wiki.opensource.org` がもう OSI の内容を返さないと書いている。個々の削除の理由は、そこに在ったかもしれない。
3. 2023-09-26 の告知の書き手 Maffulli 氏は、その後 OSI を離れた。告知は、その時点の OSI の説明である。
4. 勧告の 3 つの区分（Rejected・Approved・Preferred）のうち Preferred は、いまの頁に無い。採られなかったのか、まだなのかは分からない。理事会の 2025-07-18 の第 3 の帰結（`review-rules.md` §1.102 の段）との関係も、この 3 本からは言えない。

**この節が establish しないこと**: いまの頁に「例」の要件が無いことが、それを外す決定があったことを意味すること。審査者が実際に例を求めるか。Withhold などを外した理由。

**反映**: `submission-reference.md` §4b の出典の書き方（いまの頁ではなく 2023-09-26 の告知と 2023-01-26 の勧告・いまの頁には無い）→ ドシエ / B2 の注（例の要件はいまの頁に無いが告知に在る・答えは残す）→ ドシエ / §1.590 の時期の幅（遅くとも 2023-09-26 に有効と OSI が告げた）→ この PR で §1.590 に〔補い〕/ 作業部会の wiki（討議の記録）を読む → 採掘の次 / 本文: なし。

## 1.592 委員会の報告は 1 通の会話で出ていて、census のどの一覧にも入っていなかった（8 本・9 通・2004〜2017）—— 委員会は「使われていない」ことを理由に却下を勧めたことがある（2007-10・OSHW）が、理事会は採らずに延ばした。「指摘に答えない」「再利用できない」は却下の勧告の理由になり（2006・理事会が受け入れた）、「汎用でない」は差し戻し、「提出側の法務が検討しない」は without prejudice の不承認になった（2009・理事会が全会一致で承認した）

**方法**: census（`census_decision_statements.py threads`）の候補は 3 通以上の会話に限る（`CANDIDATE_MIN = (3, 120)`）。未引用の決める側の通の一覧（`unquoted-decider`）も、3 通以上の会話の中だけを見る。そのため、2 通以下の会話にある決める側の通は、どの一覧にも出ない。道具の関数（`conversations`・`is_decider`・`own_text`・`grams`）をそのまま使って数えると、2026-12-23 の `~/osi-archive-cache` で次のとおりだった。
- 2 通以下で、決める側が 120 語以上書いた会話は 179 本。
- そのうち、決める側の通がドシエと 8 語連鎖で 1 つも一致しない会話は 137 本。
- 決定の形（勧告・承認・却下などの語）を持つ会話は 49 本。

この節は、49 本のうち件名が委員会の報告である 10 本（決める側の通 11 通）を読んだ。
- 2005-05 の報告は既に受領文が在り（`rounds/2005-05-license-discuss-committee-report-ozplb-addressed-concerns-ace-submitter-not-replied-observed.txt`）、2009-03 の報告は理事会の議事録で読まれている（`board-decisions.md` §8.1）。
- 残りの 8 本・9 通の受領文を `add_round.py` で置いた。
- 同じ月の理事会の扱いは、10-17 の掘削の byte の写しから議事録 4 本を取り出して置いた（§1.591 と同じ手順・モデルを通していない）。
- 3 通以上の会話に在る報告は、未引用の一覧に入り、§1.551〜§1.555 で読まれている。

| 文 | 誰が・いつ | 理事会の扱い | ACD への当たり方 |
| :-- | :-- | :-- | :-- |
| [*"Submittor is using the MIT license, so there are currently no active projects using the license."*](rounds/2007-10-license-discuss-committee-report-oshw-lack-of-use-observed.txt#L74-L75)・[*"Recommend: rejection for lack of use."*](rounds/2007-10-license-discuss-committee-report-oshw-lack-of-use-observed.txt#L76-L76)（Open Source Hardware License・提出は取り下げ） | Russ Nelson 氏（委員長）2007-10-10〔2026-12-23 補い（採掘・ドシエの問いから）: 「委員長」の根拠は、同じ人の報告の 1 行目の自称である（2004-04・2005-12・2006-07・2006-12・2009-11 の受領文と、既に在る 2007-07・2007-09・2008-01 の受領文）—— [*"I'm the chair of the license approval committee."*](rounds/2006-07-license-discuss-committee-report-mindtree-not-reusable-board-accepted-observed.txt#L17-L17)。2007-10 の報告そのものには、この行が無い。同じ月の議事録は [*"Licensing Committee (Mr. Nelson)"*](rounds/2026-12-23-osi-board-minutes-2007-10-10-snapshot.txt#L45-L45) と書く。前後の月の自称から委員長と読んだもので、その通の字ではない。〕 | 採らなかった: [*"Submitter has decided to use a different license. Vote deferred pending discussion with submitter."*](rounds/2026-12-23-osi-board-minutes-2007-10-10-snapshot.txt#L49-L49) | **B2 の不利な記録**。使われていないことが、委員会の却下の勧告の理由に書かれた |
| [*"The submittor has not replied to substantive comments."*](rounds/2006-07-license-discuss-committee-report-mindtree-not-reusable-board-accepted-observed.txt#L28-L28)・[*"The license is not reusable."*](rounds/2006-07-license-discuss-committee-report-mindtree-not-reusable-board-accepted-observed.txt#L29-L29)（MindTree Public License・却下の勧告） | Nelson 氏 2006-07-11 | 受け入れた: [*"Mr. Nelson motions that we accept the License Committee report for July 11, 2006, Mr. Tiemann seconds. Passed unanimously."*](rounds/2026-12-23-osi-board-minutes-2006-07-12-snapshot.txt#L182-L182)（議事録の要約は [*"not reusable, not responsive to comments"*](rounds/2026-12-23-osi-board-minutes-2006-07-12-snapshot.txt#L178-L178)） | 指摘に答えないことが、却下の勧告の理由の 1 つに書かれた。B14 の下では、答える文はオーナーが自分の言葉で書く |
| [*"Recommend: reject even though the license may comply with the OSD."*](rounds/2006-12-license-discuss-committee-report-tccl-reject-even-if-osd-observed.txt#L35-L35)（TrueCrypt Collective License・理由は [*"License is not reusable."*](rounds/2006-12-license-discuss-committee-report-tccl-reject-even-if-osd-observed.txt#L28-L28)） | Nelson 氏 2006-12-04 | 採決しなかった: [*"TrueCrypt has removed its license. The one action we might have taken is to reject the TrueCrypt license, which is now unnecessary."*](rounds/2026-12-23-osi-board-minutes-2006-12-13-snapshot.txt#L25-L25) | OSD に合いうることと、承認されることは別、という記録。再利用できることは ACD の有利な側（`submission-reference.md` §4b の構造の証拠） |
| [*"Comments: License is not generic and the disclaimer doesn't cover the"*](rounds/2009-11-license-review-committee-report-postgresql-not-generic-tva-legal-staff-observed.txt#L38-L38)・[*"Recommend: send it back for revision"*](rounds/2009-11-license-review-committee-report-postgresql-not-generic-tva-legal-staff-observed.txt#L40-L40)（PostgreSQL の BSD） | Nelson 氏 2009-11-11 | 承認した: [*"The recommendations are approved unanimously."*](rounds/2026-12-23-osi-board-minutes-2009-11-11-snapshot.txt#L132-L132) | 汎用でないことは差し戻しの理由になった。ACD は名前も project も持たない（§4b） |
| [*"Commentators had questions, but legal staff unwillint to review"*](rounds/2009-11-license-review-committee-report-postgresql-not-generic-tva-legal-staff-observed.txt#L52-L52)（*unwillint* の綴りは原文のまま・同じ回の議事録の写しは *unwilling*）・[*"Recommend: no approval without prejudice"*](rounds/2009-11-license-review-committee-report-postgresql-not-generic-tva-legal-staff-observed.txt#L53-L53)（TVA Open Source License・論点は 17 USC 105 の下での著作権の有無） | Nelson 氏 2009-11-11 | 同じ回に承認した | **B1 の不利な向き**。法の問いに提出側の法務が答えないとき、不承認（without prejudice）になった |
| [*"Recommend: Still inadequate discussion"*](rounds/2009-11-license-review-committee-report-postgresql-not-generic-tva-legal-staff-observed.txt#L66-L66)（Falcon）・[*"have STILL not been sufficient comments on the Adaptive Public"*](rounds/2004-04-license-discuss-committee-report-adaptive-insufficient-comments-observed.txt#L21-L21)（2004） | Nelson 氏 2009-11-11・2004-04-14 | — | 意見が足りないと、勧告そのものが出なかった。沈黙は承認にも却下にも数えられない |
| [*"copyright assignment must be done via a separate contract, it"*](rounds/2005-12-license-discuss-committee-report-mindtree-osd7-osd10-observed.txt#L30-L30)（MindTree・だから OSD 7 に反し、クリックの同意は OSD 10 に反する、と続ける） | Nelson 氏 2005-12-08 | — | **有利**。ACD-1.4 §2.3 は受け取る人の同意の行為を要さず、§2.6 は *"requires no separate instrument, assignment, or"* と書く |
| [*"We continue to hold off on acting on this license submission until OSI"*](rounds/2017-07-license-review-committee-report-epl2-wait-zentao-hold-observed.txt#L41-L41)（Zentao・badgeware を一律に不可とするかの方針を待つ） | Richard Fontana 氏（委員長）2017-07-09（2017-03-29 も同じ向き） | — | 方針が決まるまで、審査中の提出を止めた例。OSI の予告したルールの改定を待ってから出す、というオーナーの順と同じ向き |
| [*"wait another month or so before recommending a vote by the OSI to"*](rounds/2017-07-license-review-committee-report-epl2-wait-zentao-hold-observed.txt#L82-L82)（EPL 2.0・懸念は出ていない） | Fontana 氏 2017-07-09 | — | 懸念が無くても、意見のためにもう 1 か月待った。委員長は、提出した組織と自分との関わりを同じ報告で書いた |

**読み。**
- (1) **B2。** 「使われていない」は、委員会が却下を勧める理由に書かれたことがある。ただし理事会は採らず、提出者が別のライセンスを使うことにしたとして延ばした。提出者自身も使っていなかった例である。ACD は、このリポジトリ 1 件で使われている。いまの頁は、新しいライセンスに使われていることを求めていない（使われていることは Legacy の定義の側にあり、5 年以上・関係の無い 20 を超える project で使われているライセンスを Legacy と呼ぶ）。2023 の告知には「他の人が使いうる例」が在った（§1.591）。
- (2) **答えること。** 指摘に答えないことは、却下の勧告の理由の 1 つに書かれ、理事会はその報告を受け入れた（MindTree・2006）。2017 の ESA-PL でも、委員長は提出者が答えていないと書いた。出した後に、実質的な指摘へ期間内に答えられることは、出す準備の条件である。B14 の下では、答えるのはオーナーである。
- (3) **再利用できること・汎用であること。** どちらも 2006 年と 2009 年に、却下や差し戻しの理由になった。ACD の構造の証拠（§4b）は、この型の問いへの答えになる。
- (4) **B1。** 法の問いに提出側が答えないと、不承認（without prejudice）になった（TVA・2009）。ACD には法律家がいない。問いに答える文を誰が書くかは、B14 と同じ線の上にある。
- (5) **待つこと。** 意見が足りないと勧告は出ず（2004・2009）、懸念が無くても 1 か月待つことがあり（2017）、方針が決まるまで止めたこともある（2017・Zentao）。ルールの改定の前に出さない、というオーナーの順は、この記録と同じ向きである。

**逆側。**
1. どれも 2004〜2017 年の、いまとは違う手順の下の記録である（委員長が報告に勧告を書き、理事会が月ごとに採決した）。いまの頁の手順では、委員会が合意を判じ、理事会が勧告を採決する（§1.590）。
2. OSHW の勧告は、理事会が採らなかった勧告である。そのため、「使われていないと却下される」の前例としては弱い。同じ年の 7 月の報告は、OSI がハードウェアを扱うかにも合意が無いと書いていた（`review-readings.md` の Nelson 氏 2007-07-23 の行）。「使われていない」だけが理由だったとは言えない。
3. MindTree の却下には、OSD 7・OSD 10（2005-12）、再利用できないこと、答えないこと、の複数の理由があった。答えないことだけで却下されるとは言えない。
4. TVA の論点は、政府の作品の著作権（17 USC 105）という特定の問いだった。ACD の B1（独立した法的レビューが無い）と同じ型とは限らない。
5. `review-readings-11.md` §1.569 は「Fontana 氏 2017 の 2 通」を新しい論点の無い通に数えた。§1.569 の一覧は道具の作り方から 3 通以上の会話の通なので、ここの 2 本（1 通の会話）とは別の通と読む。ただし §1.569 は Message-ID を書いていないので、照らせない。
6. 179 本のうち、この節が読んだのは委員会の報告の 10 本だけである。増殖委員会の憲章（2005）、作業部会の創設（2020-07-04・Chestek 氏）、理事会の告知などは未読である。

**この節が establish しないこと**: いまの OSI が「使われていない」ことを理由に却下するか。答えないことだけで却下されるか。179 本のうち読んでいない通に、ACD に当たる新しい論点が無いこと。

**反映**: `against` に B2 の不利な記録を 1 行（2007-10 の「lack of use」の勧告・理事会は採らず延期という逆側を同じ行に）→ ドシエ / REVISION-PROTOCOL か B14 に「出した後に実質的な指摘へ答えられること」の前例（MindTree・2006・理事会が受け入れた）→ ドシエ / B1 に TVA（2009・法務が検討しないので without prejudice の不承認）→ ドシエ / census の 3 つ目の出力（2 通以下の会話）→ 機械層（着手の予定）、読了の置き場と 6c に入れるか → 合議（機械層が発議）/ AS-OF の「未読スレッドの残り」の定義の文（3 通以上の会話の数）→ 統合 / 本文: なし。

読んだ通（Message-ID）:
- 2004-04-14 `<16510.230.296864.976319@desk.crynwr.com>`
- 2005-12-08 `<17304.38268.350990.253898@desk.crynwr.com>`
- 2006-07-11 `<17587.53492.348566.619779@desk.crynwr.com>`
- 2006-07-13 `<17590.37768.241834.971527@desk.crynwr.com>`
- 2006-12-04 `<17780.37751.585813.876356@desk.crynwr.com>`
- 2007-10-10 `<18188.29469.602306.488920@desk.crynwr.com>`
- 2009-11-11 `<19194.58342.630818.591795@desk.crynwr.com>`
- 2017-03-29 `<1490846131.299794.928181472.7050A018@webmail.messagingengine.com>`
- 2017-07-09 `<20170709193722.GB13606@clifford.lan>`

## 1.593 2 通以下の会話にある決める側の通のうち、委員会の報告以外の 10 本を読んだ（13 通・2000〜2020）—— 増殖を抑える向きは 2000 年から 2020 年まで続いた。2020 年に委員長は、その向きが適したライセンスの承認を妨げたかもしれないと書いたが、救いは使われているライセンスの側へ行った（2023 の Legacy）。法律家が見ていない文は開発者を害しうる（Perens 氏 2008・OSI を代表しないと明記）、公有への献呈より契約のライセンス（Rosen 氏 2003）も 0 件だった

**方法**: §1.592 の決定の形の 49 本のうち、委員会の報告以外は 39 本。決める側の通の Message-ID を `LICENSES/` 全体（rounds/ の受領文と冊）に当てると、10 本は通が既に在った（The Scope of the OSD・Kuhn 氏 2018-11・Blue Oak・W3C 2024・Zeppelin・GDPR・2019-12 の要約・OSL 3.0 の 2 本・Ritchey の 1 通）。残りの 29 本のうち、ACD に当たる論点を持つ 10 本（13 通）を読み切り、`add_round.py` で受領文を置いた。残りの 19 本は頭を読んだだけなので、読了に数えない（件名は節の末に並べる）。発言者の役は、通の署名に書かれたものだけを書く。census の決める側の一覧は名前で照らし、年を見ない。 13 通のうち 1 通（Perens 氏 2008-06-03 の 2 通目・`<4845A14E.5050504@perens.com>`）は、件名を変えて続いた会話 "Question and review (Was: Re: Request - University Jaume I License.)" の通である。この会話は 3 通以上で、候補の一覧と READ-THREADS に在る。2 通以下の会話の通ではない。`add_round.py` の件名の部分一致が拾ったので、同じ受領文に置いた。引いた文は冊に 0 件だった。

| 日付・誰（通に書かれた役） | 文 | ACD に当たる所 |
|---|---|---|
| 2000-08-09 Rosen 氏（*Executive Director, OSI*） | [*"if your license is basically a copy of an already approved license with minor changes, you can save us work by identifying those changes. Alternatively, just use an existing license!"*](rounds/2000-08-license-discuss-list-of-licenses-rosen-just-use-existing-observed.txt#L34-L36) | いまの頁の「比べる」の項の、記録にある最も古い形 |
| 2000-11-29 Rosen 氏（同） | 提出の多くは [*"offer little new to the open source community"*](rounds/2000-11-license-discuss-license-reviews-rosen-creative-thinking-observed.txt#L29-L29)。それでも [*"encourage creative thinking in licensing, just as it encourages creative thinking in software development"*](rounds/2000-11-license-discuss-license-reviews-rosen-creative-thinking-observed.txt#L34-L35) | 新しいライセンスに有利な、事務局長の文。2005 年の増殖委員会より前 |
| 2003-09-02 Rosen 氏（役の署名なし） | 学術の著作は契約のライセンスで出すほうが [*"more effective than making a dedication to the"*](rounds/2003-09-license-discuss-sabo-bill-rosen-contract-over-public-domain-dedication-observed.txt#L36-L37) 公有。理由は [*"define the exact terms and conditions under which you are publishing"*](rounds/2003-09-license-discuss-sabo-bill-rosen-contract-over-public-domain-dedication-observed.txt#L38-L39) こと（帰属と改変の表示） | 献呈の形への不利な向き |
| 2005-04-18 Majerus 氏（憲章に *Chair: Laura Majerus, OSI Director of Legal Affairs*） | 増殖委員会の憲章。目的は [*"The purpose of the Committee is to identify and lessen or remove issues caused by license proliferation."*](rounds/2005-04-license-discuss-lp-committee-charter-majerus-observed.txt#L33-L34)、方針は [*"The committee will never take action that requires a licensor to relicense his or her project."*](rounds/2005-04-license-discuss-lp-committee-charter-majerus-observed.txt#L36-L37) | 増殖を抑える向きの公式の始まり。承認済みのものは動かさない |
| 2005-06-09 Majerus 氏（*OSI, Director of Legal Affairs*） | [*"convince people use a smaller subset of already approved licenses and to think twice before writing more licenses"*](rounds/2005-06-license-discuss-lp-committee-volunteers-majerus-think-twice-observed.txt#L48-L50)。層に分ける基準の 1 つは [*"we will be looking at the size of projects using the licenses"*](rounds/2005-06-license-discuss-lp-committee-volunteers-majerus-think-twice-observed.txt#L73-L74)。[*"Once we approve a license, it should stay approved."*](rounds/2005-06-license-discuss-lp-committee-volunteers-majerus-think-twice-observed.txt#L82-L83) | B2（使用の規模で層を分ける） |
| 2008-06-03 Perens 氏（本人が [*"I don't speak for OSI"*](rounds/2008-06-license-review-jaume-i-perens-question-not-a-licence-observed.txt#L43-L43)） | [*"I feel your submission is best treated as a question about Open Source licensing rather than a license to be approved. If the OSI were to approve such casually submitted licenses, there would be harm to the community"*](rounds/2008-06-license-review-jaume-i-perens-question-not-a-licence-observed.txt#L35-L38)。同じ日の 2 通目に [*"I suspect that the two licenses you have shown us so far have not had the attention of a lawyer. The wording just doesn't seem clear and unambiguous."*](rounds/2008-06-license-review-jaume-i-perens-question-not-a-licence-observed.txt#L139-L141) | B1（法律家が見ていない文） |
| 2013-07-08 Villa 氏（役の署名なし・OSI の FAQ を作ったと書く） | [*"it is not possible for OSI to approve every variation, so we cannot say if a specific variation is approved"*](rounds/2013-07-license-discuss-faq-slight-variations-villa-observed.txt#L44-L46) | 承認された字と使う字が同じであること |
| 2016-06-24 Smith 氏（Intel のアドレス・OSI の役の署名なし） | Black Duck の一覧は CPAL を [*"doesn't list CPAL at all amongst the top 20, meaning it has less than 1% usage"*](rounds/2016-06-license-review-badgeware-history-smith-black-duck-measure-observed.txt#L20-L20)。ただし [*"many have criticized Black Duck's methodology in creating those sorts of charts"*](rounds/2016-06-license-review-badgeware-history-smith-black-duck-measure-observed.txt#L20-L20) | B2（使用の測り方） |
| 2019-08-22 Perens 氏（署名は *Partner, OSS.Capital*） | steward のいない CPAL 1.0 の退役を、[*"in the name of removing useless and completely unused licenses from the set of approved licenses"*](rounds/2019-08-license-review-cpal-retirement-request-perens-unused-observed.txt#L28-L29) 求めた。同じ日の 2 通目は [*"It was pointed out to me that Mulesoft was using the CPAL license"*](rounds/2019-08-license-review-cpal-retirement-request-perens-unused-observed.txt#L56-L56) | 使われないことは承認を外す理由になるか |
| 2020-07-04 Chestek 氏（*License Committee Chair*・同じ文を `license-review` にも送った） | [*"a combination of factors, including a) how licenses are selected for review, b) the desire to ensure that approved licenses meet a minimum standard of quality, and c) a desire to discourage license proliferation, may have prevented some suitable licenses from obtaining OSI approval"*](rounds/2020-07-license-discuss-license-list-wg-creation-chestek-observed.txt#L19-L23)。作業部会の仕事の 1 つは [*"Reevaluating the criteria for approving licenses, potentially setting different standards for licenses in use versus new licenses"*](rounds/2020-07-license-discuss-license-list-wg-creation-chestek-observed.txt#L31-L32) | B2・増殖。2023 の勧告に同じ句が在る（§1.591） |

**読み。**
- (1) **増殖と B2。** 増殖を抑える向きは、記録の上で 2000 年から 2020 年まで続いた（2000 年の「既存のものを使え」、2005 年の「書く前に二度考える」、2008 年の「軽く出されたものを承認すると害になる」）。2020 年の委員長の文は、その向きが適したライセンスを外したかもしれないと認めた。ただし、作業部会が挙げた見直しは「使われているライセンスと新しいライセンスで基準を分ける」で、2023 年の勧告に [*"Reevaluate the criteria for approving licenses, potentially setting different standards for licenses in use versus new licenses"*](rounds/2026-12-23-osi-blog-2023-01-26-license-review-wg-recommendations-snapshot.txt#L18-L18) と同じ句で残り、結果は Legacy（使われているライセンスの道）になった。使用者が 1 件の新しいライセンスには、この救いは届かない。
- (2) **使用の測り。** 2005 年の委員会は、使っている project の規模で層を分けると書いた。いまの委員長の Smith 氏は、2016 年（Intel のアドレス）に Black Duck の一覧を「人気」の測りの 1 つとして使い、その方法への批判も同じ文に書いた。ACD の使用は、このリポジトリ 1 件である（B2）。
- (3) **承認は残る。** 憲章は、ライセンスを付け直させる行動を取らないと書いた。Majerus 氏も、承認したものは承認のままにすると書いた。2019 年に、使われていないことを理由に steward でない人が退役を求めた CPAL 1.0 は、SPDX の一覧（licenseListVersion 4103e93）でいまも承認済みである（[写しの頭](rounds/2026-12-22-approved-licences-reasonable-standard-spdx-snapshot.txt#L5-L6)・[CPAL-1.0 の行](rounds/2026-12-22-approved-licences-reasonable-standard-spdx-snapshot.txt#L80-L80)）。`ACD-1.0.against.md` の 146 番・209 番（承認の取り消し）と同じ向きである。
- (4) **B1。** 2008 年の Perens 氏は、法律家が見ていない文は、それに頼る開発者を害しうると書いた。2009 年の TVA（§1.592）と同じ向きである。ACD には法律家がいない。
- (5) **献呈の形。** 2003 年の Rosen 氏は、公有への献呈より、条件を決められる契約のライセンスを勧めた。同じ人が 2007 年に「承認されたライセンスで出し、条件を放棄せよ」と書いたこと（`ACD-1.0.against-2.md` の 343 番）の、4 年前の同じ向きである。ACD は条件を持たない献呈である。
- (6) **版。** 2013 年の FAQ（Villa 氏）は、変種が承認されているとは言えないとした。OSI が承認するのは特定の字である。このリポジトリが適用する版と、出す版を同じにする手順（`REVISION-PROTOCOL.md` の確定手順 (5)）は、この線に沿っている。

**逆側。**
1. 通に OSI の役が書かれているのは、Rosen 氏 2000（事務局長）、Majerus 氏 2005（法務の担当・委員長）、Chestek 氏 2020（委員長）だけである。Perens 氏は 2008 年に OSI を代表しないと書き、2019 年の署名にも OSI の役は無い。Rosen 氏 2003 と Villa 氏 2013 の通にも役の署名は無く、Smith 氏 2016 は Intel のアドレスで書いた。census の決める側の一覧は名前で照らすので、発言の時に決める側だったことは、この一覧からは出ない。
2. 2020 年の委員長の文は、作業部会の任務を書いたもので、決定ではない。*may have* と留保もしている。
3. 2000 年の「創意を」は 2005 年の増殖委員会より前の文で、その後の記録は厳しくなる向きである。有利な文としてこれだけを引くのは、選り好みになる。
4. CPAL がいまも承認済みであることは、SPDX の旗から読んだ。OSI が退役の依頼に答えた記録は読んでいない。Perens 氏の 2 通目は、使われていないという前提を自分で揺らしている（Mulesoft が使っていた）。
5. Rosen 氏 2003 は、学術の論文の帰属についての文で、ソフトウェアや OSD についての文ではない。OSI は 2020 年に Unlicense を承認した（`ACD-1.0.board-decisions.md` の冒頭の承認通知の例）。公有に近い形が承認されないとは言えない。
6. Villa 氏の FAQ は、古い permissive ライセンスの数語の変種についての文で、steward が番号を付けた版の話ではない。
7. 29 本のうち 19 本は頭を読んだだけである。
8. 「2 通以下」は、件名で分けた会話の通の数である。件名を変えて続いた会話は、頭の部分だけが 2 通以下の会話に見える（UJIL の会話は、2 通の後に件名が変わり、変わった件名の通が同じ月の写しに 13 通在る）。179 本の中に、同じ形の会話がほかに何本あるかは数えていない。

**この節が establish しないこと**: いまの OSI が新しいライセンスに使われていることを求めること。法律家のレビューが要件であること。ACD が 2020 年の文の言う「適したライセンス」に当たること。19 本の頭だけ読んだ会話に、ACD に当たる論点が無いこと。

**反映**: against に B1 の不利な記録を 1 行（Perens 氏 2008・法律家が見ていない文は開発者を害しうる・逆側に OSI を代表しないと明記）→ ドシエ / `against-2.md` の 343 番に Rosen 氏 2003 を〔補い〕（同じ人の 4 年前の同じ向き・逆側に 2020 の Unlicense の承認）→ ドシエ / B2 に 2020 の作業部会の設置の理由（増殖の懸念が適したライセンスを外したかもしれないと委員長が書き、救いは Legacy へ行った）→ ドシエ / REVISION-PROTOCOL の確定手順 (5) の根拠に Villa 氏 2013 の FAQ → 統合 / 2 通以下の会話の読了の表（読了 10 本・頭だけ 19 本）→ 機械層 / 本文: なし。

読んだ通（Message-ID）:
- 2000-08-09 `<NBBBJCFHGLLKGPOEPHKBOEMIDAAA.lrosen@rosenlaw.com>`
- 2000-11-29 `<NEBBKPHBALKOGJFBOLJNGEGADAAA.lrosen@rosenlaw.com>`
- 2003-09-02 `<02b201c371c8$5a8d8d90$927ba8c0@ROSENGARDEN>`
- 2005-04-18 `<04520710CFD6EC44B7DFD2EA5436A713029A2B07@exchsvc01.firm.fenwick.llp>`・`<04520710CFD6EC44B7DFD2EA5436A713029A2B08@exchsvc01.firm.fenwick.llp>`
- 2005-06-09 `<9C9C7BC90E5D2C4CB82929A838A6987402528F@SVCEXCH01.firm.fenwick.llp>`
- 2008-06-03 `<484500E2.7010301@perens.com>`・`<4845A14E.5050504@perens.com>`
- 2013-07-08 `<CAFPTOkWmC0Qap7hjLwZ0x2u2cMKAwExJgVKu4vbPARFbUjXQLQ@mail.gmail.com>`
- 2016-06-24 `<2D52F7EE739F8542A700CAB96276B519340535E3@FMSMSX108.amr.corp.intel.com>`
- 2019-08-22 `<CAK2MWOtQWG4rFgeg1FPBF0kRCx8eW2gqHk9+cb6oKNadB4Y+Dw@mail.gmail.com>`・`<CAK2MWOv8q-SjRM8OqG3n9Vv1DxRKLkLAaJjc8ZxNd3Ad6WfD9A@mail.gmail.com>`
- 2020-07-04 `<8be50daf-2b0d-748a-b9fb-3b246d35a93c@opensource.org>`

頭だけ読んだ（読了に数えない）: 2002〜2007 の Rosen 氏の 6 本（OSL/AFL 2.1 §10・UCITA・OSL 3.0 と増殖・de-recommendation・AFL/OSL での受け入れ・AFL 3.0）、Prabhakar 氏の 3 本（Reusable Licenses・Certification・OSI Editors）、Nelson 氏の 3 本（spam の filter・LLGPL・2007-06-06 の理事会）、Masson 氏の 2 本（2019-12 の月の要約 2 つ）、Villa 氏 2010（MPL の互換の条）、Fogel 氏と Villa 氏 2011（MPL 2.0 RC2）、Kuhn 氏 2014（copyleft.org）、Rosen 氏 2019-02（server の会話）、Rosen 氏 2023-11（行動の注意への返事）。

## 1.594 §1.593 が頭だけとした 19 本を読み切った —— ACD に当たる文は Rosen 氏の 4 通（2002〜2005）に在った。特許の終了の条は、特許を多く持つ会社が危険を測れないので、その作品への主張だけに狭められた（2004・署名は OSI の general counsel）。特許の許諾は分野を限るものなので、使用の制限を広く禁じる条は許諾を妨げる（2002）。前の版は承認されたままである（2005）。残りの 15 本に ACD に当たる新しい論点は無い

**方法**: §1.593 の末に「頭だけ読んだ」と並べた 19 本を、引用の行を除いて全文で読んだ。ACD に当たる文を持つ 4 本（4 通）は、`add_round.py` で受領文を置いた。4 本とも、決める側の通は 1 通である（2005-09 の会話は、件名に *(part 2)* の付く続きが別の会話として在り、ここでは取っていない）。残りの 15 本は、節の末に 1 行ずつ書く。

| 日付・誰（通に書かれた役） | 文 | ACD に当たる所 |
|---|---|---|
| 2002-08-08 Rosen 氏（役の署名なし） | OSD に使用の制限を広く禁じる条を足す案に対し、[*"Your proposal would prevent most patent grants in open source licenses, because patents are granted for *use*, and all patent grants I've seen so far are field-of-use restricted."*](rounds/2002-08-license-discuss-use-restrictions-ucita-rosen-patent-grants-field-of-use-observed.txt#L28-L30) | 特許の許諾の届きを限ることと OSD 6 |
| 同じ通 | UCITA の 105(d)（知的財産の権利だけに基づき、契約の一部でない通知には当たらない）を [*"This late addition to UCITA is a whitewash and legally meaningless."*](rounds/2002-08-license-discuss-use-restrictions-ucita-rosen-patent-grants-field-of-use-observed.txt#L64-L64) と評し、承認された多くのライセンスは [*"unabashedly and unashamedly contracts"*](rounds/2002-08-license-discuss-use-restrictions-ucita-rosen-patent-grants-field-of-use-observed.txt#L74-L74) だと書く | 契約でない献呈という形 |
| 2004-03-24 Rosen 氏（署名は [*"General counsel, Open Source Initiative"*](rounds/2004-03-license-discuss-osl-afl-21-section-10-rosen-patent-termination-narrowed-observed.txt#L118-L118)） | OSL/AFL 2.0 の §10（ソフトウェアに当たるどの特許で licensor を訴えても終了する）について、特許を持つ licensee にとって [*"That risk cannot easily be measured."*](rounds/2004-03-license-discuss-osl-afl-21-section-10-rosen-patent-termination-narrowed-observed.txt#L30-L30)、そういう会社は [*"given the uncertainty of the risk, not to accept this software under such licenses in the first place"*](rounds/2004-03-license-discuss-osl-afl-21-section-10-rosen-patent-termination-narrowed-observed.txt#L71-L72)。2.1 は、終了を [*"only if the licensee asserts a patent claim against this Original Work"*](rounds/2004-03-license-discuss-osl-afl-21-section-10-rosen-patent-termination-narrowed-observed.txt#L99-L100) に狭めた | B7（特許を持つ者が測れない危険は、受け取らない理由になる） |
| 2005-08-15 Rosen 氏（OSI の役の署名なし） | 自分のライセンスの前の版について [*"Those earlier versions are still OSI approved, and software distributed under those licenses is still open source."*](rounds/2005-08-license-discuss-de-recommendation-rosen-earlier-versions-still-approved-observed.txt#L37-L39)。[*"I intend to deprecate earlier versions every time I release a new version."*](rounds/2005-08-license-discuss-de-recommendation-rosen-earlier-versions-still-approved-observed.txt#L61-L62) | 版を重ねる steward の前の版の扱い |
| 2005-09-02 Rosen 氏（OSI の役の署名なし） | OSL 3.0 に §16 を足す案。人々は [*"merely amending a few words in an already-approved license would better suit"*](rounds/2005-09-license-discuss-osl-30-section-16-rosen-modified-licence-name-observed.txt#L24-L24) ときにも自分のライセンスを作る、と理由を書く。案の (iii) は [*"You may not claim that your original works are open source software"*](rounds/2005-09-license-discuss-osl-30-section-16-rosen-modified-licence-name-observed.txt#L57-L57)（改変した本文が OSI に承認されるまで） | 本文の改変と名前（16.4） |

**読み。**
- (1) **B7 と終了の条。** 2004 年の文は、特許を持つ者が受け取る側にいるときの話である。ACD-1.4 の §10.4 は *"No permission granted by this Dedication terminates under it, for any reason."* と書くので、ACD を受け取る者は、特許で誰かを訴えても許可を失わない。2004 年に狭めて減らした危険は、ACD の受け取る側には初めから無い。同じ理屈は、ACD では渡す側に当たる。特許を持つ Dedicator は、§8.4 の許諾がどの請求項に届くかを、適用する前に測れなければ、適用しない（register の B7）。1.4 の §8.4 は、届きを *"results, in whole or in part, from the content of the Work"* の特徴に限っている。Dedicator が測る対象は、自分の Work の内容である。
- (2) **許諾の届きを限ること。** 2002 年の文は、承認されたライセンスの特許の許諾がどれも分野を限っていること、それを禁じれば特許の許諾そのものが書けなくなることを言う。ACD-1.4 の §8.1 と §8.4 が届きを限ること（§8.3）は、この線の上では OSD 6 の問題にならない。
- (3) **契約でない形。** 2002 年の Rosen 氏は、契約でない通知という類型が法の文（UCITA の案）に書かれたことを、意味が無いと評した。承認された多くのライセンスは契約だ、とも書く。ACD は受け取る側の承諾を要しない献呈である。この文は、その形を OSI の法務の人が好まなかった記録として読める。§1.593 の Rosen 氏 2003（公有への献呈より契約）と同じ向きである。
- (4) **前の版。** Rosen 氏は、前の版が承認されたままであると書いた。ACD では、どの版も承認されていない。出す版が承認されても、凍結した前の版（1.0〜1.5）は承認されない（§1.593 の Villa 氏の FAQ: 承認されるのは特定の字）。前の版を適用したままの利用者が残るかは、このリポジトリが適用する版を出す版へ切り替えるかで決まる。
- (5) **16.4。** 改変した本文に名前を使わせない条は、2005 年の OSL 3.0 の案と同じ型である。ACD-1.4 の §16.4 は、名前と識別子を限るが、「承認されるまで open source と名乗らない」は書かない。

**逆側。**
1. 4 通のうち、OSI の役が署名に在るのは 2004 年の 1 通だけである。その 1 通も、自分のライセンスの改訂の説明で、OSI の決定ではない。
2. 2004 年の文は、受け取る側の特許の危険についての文である。渡す側の届きに当てたのは我々の類推で、Rosen 氏は渡す側の届きを論じていない。B7 の費用が減るとも増えるとも、この文からは出ない。
3. 2002 年の「分野を限る」は、その作品の実施に限る許諾を指す。ACD-1.4 の §8.4 は、Work を超えてモデルと出力に届く向きの許諾で、限り方の向きが違う。OSD 6 に当たらないことの根拠としては、間接である。
4. UCITA は、通自身が「十分な数の州に採られれば」と書く段階の州法の案で、2002 年の評は、いまの法についての文ではない。2000 年の「ライセンスは契約か許可か」の会話（`rounds/` の 2000-03 の受領文）は、同じ問いに別の人が別の答えを書いている。
5. 「前の版は承認されたまま」は、steward 自身の文である。OSI が版ごとに承認を持つことの根拠は、OSI の一覧の側に在り、この通には無い。
6. OSL 3.0 の §16 は 2005-09-02 の時点の案である。承認された OSL 3.0 の字とは照らしていない。同じ月の続きの会話（*"Derivative Works of OSL 3.0 and AFL 3.0 [Section 16]"*）は、受領文が既に在る。

**この節が establish しないこと**: ACD の §8.4 の届きを、特許を持つ Dedicator が実際に測れること。契約でない形が承認の妨げになること。残りの 15 本に、ここに書かなかった論点が無いこと（読んで、ACD に当たる文を見つけなかった、という記録である）。

**反映**: B7 に Rosen 氏 2004 を 1 行（測れない特許の危険は受け取らない理由になる・ACD は終了の条を持たないので受け取る側には無く、渡す側の届きに同じ理屈が当たる・逆側に類推であること）→ ドシエ / `SUBMISSION-MATERIALS-DECIDERS.md` の 16.4 の項に OSL 3.0 の §16 の案（2005-09-02）を足すか → ドシエ / FAQ か ADOPTING に「前の版は承認されない・適用する版を出す版へ切り替える」→ ドシエと統合 / 2 通以下の読了の表（この節で 19 本を読了へ）→ 機械層 / 本文: なし。

読んだ通（Message-ID）:
- 2002-08-08 `<010e01c23ef9$55d2eaa0$927ba8c0@ROSENGARDEN>`
- 2004-03-24 `<028c01c41233$e571f7a0$927ba8c0@ROSENGARDEN>`
- 2005-08-15 `<20050815213417.GA24725@mail26a.sbc-webhosting.com>`
- 2005-09-02 `<20050902165219.GA9406@mail26d.sbc-webhosting.com>`

読んで、ACD に当たる新しい論点を見つけなかった 15 本（受領文は置いていない）:
- Prabhakar 氏 2005-03-03 "Reusable Licenses"（再利用できるライセンスの短い一覧と *Special Purpose Licenses* の案・3 つの基準の会話は `review-readings.md` §1.170）。
- Prabhakar 氏 2005-09-06 "Certification"（3 つの基準が OSD の一部になったのかを Nelson 氏に尋ねる問い）。
- Prabhakar 氏 2007-12-03 "Welcome to new OSI Editors!"（署名は *OSI Board Observer*・wiki の編集者の告知）。
- Nelson 氏 2001-11-07（list の spam の filter の説明）。
- Nelson 氏 2004-10-11 "LLGPL"（承認されていない前文つきの LGPL を open source と呼ぶことへの対処の問い）。
- Nelson 氏 2007-05-30 "OSI board meeting 6/6"（6 月の理事会にかける 6 本の一覧・GAP は延期）。
- Masson 氏 2019-12-02 の 2 本（2019-10 の両 list の月の要約・書いたのは Meshram 氏・二次の記録）。
- Villa 氏 2010-12-06（MPL の互換の条・Mozilla の法務として）。
- Fogel 氏 2011-11-16 と Villa 氏 2011-12-09（MPL 2.0 RC2 を見てほしいという依頼と、RC3 を見よという注）。
- Kuhn 氏 2014-11-07（copyleft.org の開設の告知）。
- Rosen 氏 2006-10-18（AFL で受け入れ OSL で出す会社の方針）。
- Rosen 氏 2007-09-19 "AFL 3.0"（AFL 3.0 と GPLv3 の両立）。
- Rosen 氏 2019-02-17（SSPL の会話を `license-discuss` へ移す呼びかけ）。
- Rosen 氏 2023-11-01（list の行動の注意への返事・OSI の公式の立場の扱い）。

## 1.595 2 通以下の会話のうち、決定の形でない 2018〜2026 の帯（35 本）を読んだ —— 内容のライセンスが承認されないのは「内容のライセンスだから」ではなく、ソフトウェアに当てにくいからだ、と書いた通が在った（Piana 氏 2023・Mulan OWL の会話）。2007 年ごろ OSI は使われていないライセンスを受けたがらず、いまの頁は確立した steward を前提にしている、という記述も在った（Kuhn 氏 2018）。小さな変種は別に承認しない（委員長 2020）

**方法**: 議題 152 の条件 (f) の割りで、決定の形でない 130 本のうち 2018〜2026 の帯の 35 本（決める側の通 41 通）を、引用の行を除いて全文で読んだ。一覧は `census_decision_statements.py threads` の `small-decider.json`（2026-12-23・`~/osi-archive-cache`）から、`decision_form` が false で始まりが 2018 年以後の行である。道具の定義ではこの帯は 37 本で、差の 2 本（"GDPR compliance through software license terms?" 2020-12 と "Mailing List Conduct Reminder" 2023-11）は、§1.593 と §1.594 の側で数えた。ACD に当たる文を持ち、冊に字が無かった 9 本（9 通）は `add_round.py` で受領文を置いた。35 本のうち 13 本は、冊と 8 語の連鎖で一致するか、通が Message-ID で `rounds/` に在った（道具の数）。これらは既に引かれている通で、節の末に 1 行ずつ書く。Piana 氏 2023 の通は、件名の頭に list の spam の印が付いたために 1 通の会話に数えられていた。印の無い同じ件名の通は、同じ月の写しに 11 通在る。発言者の役は、通の署名に書かれたものだけを書く。

| 日付・誰（通に書かれた役） | 文 | ACD に当たる所 |
|---|---|---|
| 2023-08-17 Piana 氏（役の署名なし） | Mulan OWL の審査の状態を尋ねる会話で、[*"It is not that we cannot approve license that are content licenses because they are content licenses, but because being content licenses -- unless they are very broad and general,like the CC-zero if it had no patent carving provisions -- are in general not apt to be applied to software"*](rounds/2023-08-license-review-mulan-owl-status-piana-content-licences-software-scope-observed.txt#L29-L29)。続けて [*"If there is no software, by any broad definition of it, involved in the license, I don't see the reason for approving anything."*](rounds/2023-08-license-review-mulan-owl-status-piana-content-licences-software-scope-observed.txt#L31-L31) | 対象がソフトウェアに限られないこと（`ACD-1.0.against-2.md` の 237 番）・特許の許諾 |
| 2018-10-17 Kuhn 氏（署名は Software Freedom Conservancy） | 2007 年に AGPLv3 を FSF 自身が出さないよう勧めた理由として、[*"OSI did *not* want to accept licenses that weren't already in use"*](rounds/2018-10-license-review-agpl-history-kuhn-steward-submissions-not-in-use-observed.txt#L73-L74)、steward 自身が出すのは [*"rare (and even considered suspect)"*](rounds/2018-10-license-review-agpl-history-kuhn-steward-submissions-not-in-use-observed.txt#L75-L76) だった。いまの頁は逆で、[*"The /approval link subtly seems to assume only established stewards, not neophyte ones, will submit licenses."*](rounds/2018-10-license-review-agpl-history-kuhn-steward-submissions-not-in-use-observed.txt#L87-L88) | B2・steward が個人で初めてであること |
| 同じ通 | SSPL について [*"was any OSI decision-maker given the opportunity to vet and comment on MongoDB's new license when it was still in draft form?"*](rounds/2018-10-license-review-agpl-history-kuhn-steward-submissions-not-in-use-observed.txt#L55-L56) | 出す前に草案を公開で見せること |
| 2018-11-22 Kuhn 氏（同） | [*"the question here is whether MongoDB is really experienced enough to be a trusted license steward -- given that they've only been engaged in that activity for 36 days"*](rounds/2018-11-license-discuss-upgrade-clauses-kuhn-trusted-steward-observed.txt#L53-L55)。[*"One person and one company don't make a community."*](rounds/2018-11-license-discuss-upgrade-clauses-kuhn-trusted-steward-observed.txt#L82-L83) | steward への信頼・B2 |
| 2020-09-06 Chestek 氏（[*"Chair, License Review Committee"*](rounds/2020-09-license-review-mit-variant-chestek-no-separate-approval-of-variations-observed.txt#L41-L41)） | MIT の語を 1 つ替えた提出に、[*"We do not separately approve minor variations of a license, particularly one that hard codes a specific software program into the license."*](rounds/2020-09-license-review-mit-variant-chestek-no-separate-approval-of-variations-observed.txt#L29-L31) | 承認されるのは特定の字・本文に作品の名を書き込まないこと |
| 2018-03-02 Perens 氏（役の署名なし） | ESA-PL Strong の条の弱さを挙げて、[*"It's not reason to disapprove of the license, it's just weaker than license users might realize."*](rounds/2018-03-license-review-esa-pl-strong-perens-not-reason-to-disapprove-observed.txt#L42-L43) | 欠陥と不承認の理由の区別 |
| 2019-10-29 Perens 氏（署名は *Partner, OSS.Capital*） | ESA-PL Weak について、提出者は [*"loath to go back to the lawyers to fix them"*](rounds/2019-10-license-review-esa-pl-weak-perens-submitter-loath-to-fix-observed.txt#L22-L23)、問題の多くは [*"more harmful to ESA than otherwise. I don't have a really good reason to keep ESA from shooting themselves in the foot, and perhaps OSI doesn't have one either."*](rounds/2019-10-license-review-esa-pl-weak-perens-submitter-loath-to-fix-observed.txt#L23-L25) | 出した側だけが損をする欠陥（B7）・指摘を受けて直すこと |
| 2020-08-31 Rosen 氏（役の署名なし） | 特許を持つ人へ、OWFa 1.0 の [*"irrevocably promise not to assert my Granted Claims against you"*](rounds/2020-08-license-discuss-owfa-rosen-irrevocable-promise-granted-claims-observed.txt#L45-L45) を勧める。Granted Claims は [*"only those patent claims that are infringed by the implementation of any portions of the Specification where the Specification describes the functionality causing the infringement in detail"*](rounds/2020-08-license-discuss-owfa-rosen-irrevocable-promise-granted-claims-observed.txt#L61-L64) | 取り消せない特許の約束と、届きを文書の内容に結ぶ限り方（§8.1・§8.4） |
| 2026-08-21 Vidal 氏（opensource.org のアドレス・両 list へ） | [*"The OSI Board has created a Governance Working Group to evaluate how directors are selected and seated. Following an elections pause in early 2026, this study will inform recommendations presented to the full board in September 2026"*](rounds/2026-08-license-discuss-governance-survey-vidal-elections-pause-observed.txt#L32-L35) | 決める側（理事会）の構成が動く時期 |
| 2020-03-18 Phipps 氏（[*"Board Director, The Open Source Initiative"*](rounds/2020-03-license-discuss-moderator-message-phipps-warn-moderate-suspend-observed.txt#L34-L34)） | moderator の告知。参加を萎縮させる行為には [*"will be warned privately and your address will be placed on moderation. If you persist, your access to OSI's resource will be temporarily suspended."*](rounds/2020-03-license-discuss-moderator-message-phipps-warn-moderate-suspend-observed.txt#L25-L26) | moderation の段階（B14 の背景） |

**読み。**
- (1) **対象の広さ（237 番への材料）。** `ACD-1.0.against-2.md` の 237 番は、Mulan OWL が「open culture のライセンス」として不承認になったことを、対象の列挙が近い ACD への不利な記録に数える。Piana 氏の通は、その審査の間の文である。内容のライセンスを承認できない理由を、内容のライセンスであることではなく、ソフトウェアに当てにくいことに置く。但し書きは、広く一般的なもの（特許を除く条が無い場合の CC0）である。ACD-1.4 の §1.3 は、Work の例の先頭に *"source code, object code"* を置く。§8.1 と §8.4 は特許の許諾を与え、特許を除く条を持たない。この通の線の上では、ACD は但し書きの側に近い。
- (2) **B2 と steward。** Kuhn 氏は、2007 年ごろには使われていないライセンスと steward 自身の提出が歓迎されなかったこと、2018 年の頁は steward が出す形へ変わったことを書いた。同じ通は、頁が確立した steward を前提にしているとも書く。ACD の Steward は、初めてライセンスを出す個人である（不利な事実の一覧に在る）。1 か月後の通は、steward が信頼に足るかを、upgrade の条の文脈で問う。ACD-1.4 には or-later の仕組みが無い（`ACD-1.0.against.md` の 11 番）。そのため、後の版で条件を変える力を Steward は持たず、この通が問う種類の信頼は要らない。
- (3) **草案を先に見せること。** Kuhn 氏は、SSPL が草案の段階で OSI の誰にも見せられなかったことを問うた。ACD は、1.0 を 2026-08-26 に `license-discuss` へ出し、以後の草案をリポジトリで公開している。この問いには、記録で答えられる。
- (4) **欠陥と不承認の理由。** Perens 氏は 2 回、字の弱さや出した側だけが損をする問題は不承認の理由ではないと書いた。ACD の B7（§8.4 の届きの費用は Dedicator が負う）は、出した側の損の型である。同じ通は、提出者が法律家へ戻して直すことを渋ったとも書く。ACD は、指摘を errata に記録して次の版で直す手順を持つ。
- (5) **特許の形。** Rosen 氏が勧めた OWFa 1.0 は、取り消せない約束と、文書が詳しく書いた機能だけに届く請求項の定義を組にする。ACD-1.4 の §8.2 は許諾を *"not terminable by the Dedicator"* とし、§8.4 は届きを Work の内容から生じた特徴に限る。同じ型の組である。
- (6) **変種と版。** 委員長は、小さな変種を別に承認しないと書いた（§1.593 の Villa 氏 2013 の FAQ と同じ線）。本文に特定の作品の名を書き込んだものは特に、とも書く。ACD の本文は作品の名を持たず、通知の側で名指す（§16.1）。
- (7) **時期。** 2026 年は、理事の選び方が見直されている年である（選挙の停止、9 月の勧告）。ACD を審査する理事会の顔ぶれと選び方は、提出の日までに変わりうる。観測の対象に入れる。

**逆側。**
1. Piana 氏の通に OSI の役の署名は無い。同じ通は、同じ指摘が W3C の件で [*"falling on deaf ears"*](rounds/2023-08-license-review-mulan-owl-status-piana-content-licences-software-scope-observed.txt#L27-L27) だったと書く。理事会が 1 か月後に採った勧告文の理由は、open culture のライセンスは OSI の扱う範囲の外、であった（237 番）。Piana 氏の線が理事会の理由になったとは言えない。
2. Piana 氏の但し書きは、仮定の形である（CC0 に特許を除く条が無ければ）。ACD がその但し書きに当たるかを、氏は言っていない。「ソフトウェアに当てられるか」を審査者が ACD に問えば、答えは §1.3 の列挙だけでなく、条の全部がソフトウェアで働くかに依る。
3. Kuhn 氏は OSI の決める側として書いていない（署名は Conservancy）。2007 年の OSI の向きは、本人が *"I don't recall exactly why I had that impression"* と留保している伝聞である。
4. 「1 人と 1 社は community ではない」は、SSPL を望む人がいるかについての文である。ACD の利用者は、このリポジトリ 1 件である（B2）。この文は ACD にそのまま当たる。or-later が無いことは、信頼の問いを消すが、使う人の数の問いは消さない。
5. Perens 氏の「不承認の理由ではない」は個人の見方で、ESA-PL の 3 本が承認された記録を、この節は確かめていない。2019 年の通は、進める人が *"fell asleep at the wheel"* と書いていて、審査は止まっていた。出した側だけの損でも、直さなければ審査は進まない、とも読める。
6. OWFa は標準の仕様のための約束で、ライセンスではない。OSI が OWFa を承認したことは無く、Rosen 氏の勧めは個人のものである。
7. 理事の選び方の見直しが、ライセンスの審査に関わるとは、通に書かれていない。
8. 35 本のうち 13 本は、道具が「既に一致あり」とした通で、この節では読み直して論点の重なりを確かめただけである。

**この節が establish しないこと**: ACD が「内容のライセンス」として扱われないこと。理事会が Piana 氏の線で判じること。初めての個人の steward が受け入れられること。出した側だけの損が審査で問われないこと。

**反映**: `against-2.md` の 237 番に Piana 氏 2023-08-17 を〔補い〕（理由は主題そのものではなくソフトウェアへの当てにくさ、但し書きは特許を除かない広い形・逆側に役の署名が無いことと理事会の理由は別だったこと）→ ドシエ / 不利な事実の一覧の「Steward が個人」の行に Kuhn 氏 2018 の 2 通（確立した steward の前提・1 人と 1 社）→ ドシエ / B7 に Perens 氏 2018・2019（出した側だけの損は不承認の理由でないという見方・逆側に審査が止まったこと）→ ドシエ / `PEER-REVIEW-WATCH.md` の観測の対象に理事の選び方の見直し（2026-09 の勧告）→ 統合 / 2 通以下の読了の表（35 本）→ 機械層 / 本文: なし。

読んだ通（Message-ID・受領文を置いた 9 通）:
- 2018-03-02 `<CAK2MWOve9K77Xc8Naitbd-SZrhZ11pPFkcUsGU2E_r3KEGN2=g@mail.gmail.com>`
- 2018-10-17 `<877eigs8pj.fsf_-_@ebb.org>`
- 2018-11-22 `<20181122170111.s4wbonqrhj7kynut@ebb.org>`
- 2019-10-29 `<CAK2MWOsPBDAWaxXw48-DxhfXXWFKyLO6_WaBTknA6M7puM6Hxw@mail.gmail.com>`
- 2020-03-18 `<CANDKxoUo3YjuWeu=uHu3KuJSwj=_XKvjemeCRw_XYmvmXTkqTQ@mail.gmail.com>`
- 2020-08-31 `<017a01d67ff0$72aa99b0$57ffcd10$@rosenlaw.com>`
- 2020-09-06 `<2e5b403f-a00f-661b-5f41-a612b71adcf7@opensource.org>`
- 2023-08-17 `<2000757666.15980605.1692262094386.JavaMail.zimbra@piana.eu>`
- 2026-08-21 `<CAFifBTrupkSR6qgjcsP_zWMC6_DZfaFFH4EufaBkHLGAnc-FZQ@mail.gmail.com>`

読んで、受領文を置かなかった 26 本（件名・年・ひとこと）:
- 既に冊か `rounds/` に通が在る 13 本: ESA-PL の再提出（Perens 氏 2018-03）・"How global do licenses have to be?"（Villa 氏 2019-07）・ESA Permissive PL 2.3（Chestek 氏と Berkus 氏 2019）・GDPR/CCPA and CAL（Rosen 氏 2020-02）・Member conduct（Chestek 氏 2020-02）・"Legal use of software"（Rosen 氏 2021-02）・"Reply to Issue 7"（Chestek 氏 2022-03）・Digest Vol 108 Issue 8（Smith 氏 2022-03）・Governing law（Piana 氏 2023-01）・Digest Vol 137 Issue 7（Smith 氏 2025-02）・ModelGo Zero 2.0（Smith 氏 2025-12）・OTPL（Berkus 氏 2026-06）・Milenium 1.1（Smith 氏 2026-05）。
- ACD に当たる新しい論点を見つけなかった 13 本: AGPL の "loopholes"（Kuhn 氏 2018-11・派生の範囲は裁判所が決める）・list の移し方（Kuhn 氏 2018-10）・GUI と proprietary の library（Perens 氏 2019-05）・Discourse email（Rosen 氏 2019-06）・Fair Use（Rosen 氏 2019-08・裁判所は OSI の意見を引いたことが無い）・ESA-PL Weak 2.3 の Chestek 氏の問い（2019-10・ESA の字についての問い）・FRAND の 2 本（Rosen 氏 2019-12・2020-08 の判決の紹介）・月の要約 2 本（Masson 氏 2019-12・2020-04・二次の記録）・"A wild co-founder appears"（Raymond 氏 2020-02）・"Request from OSI GM"（Masson 氏 2020-02・両 list）・"The value of open source"（Rosen 氏と Perens 氏 2020-07）・"OSAID requires the training data"（Maffulli 氏 2025-02・OSAID の読みの訂正で、list の主題の外と本人が書く）。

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
| 2018-11（秋の対面） | [*"Proposed rejections (do we want to have formal rejections at all):"*](rounds/2026-12-23-osi-board-minutes-2018-11-fall-f2f-snapshot.txt#L187-L187)。Convertible FSL は [*"Decision: “Withhold approval pending redrafting”"*](rounds/2026-12-23-osi-board-minutes-2018-11-fall-f2f-snapshot.txt#L190-L190) | 却下の代わりの保留 |
| 同じ回 | 手順の案の却下の箇条 [*"Reject if Board believes license cannot be remedied to guarantee software freedom and/or discussion rejects license for material reasons and/or the license is technically inadequate (e.g. poorly drafted, duplicative etc) and/or too many revision cycles have been needed"*](rounds/2026-12-23-osi-board-minutes-2018-11-fall-f2f-snapshot.txt#L225-L225) | 改訂の回・起草の質・重複 |
| 同じ回 | 同じ案の保留の箇条 [*"Withhold approval if rework is required and submitter appears willing & able to remedy"*](rounds/2026-12-23-osi-board-minutes-2018-11-fall-f2f-snapshot.txt#L226-L226) | 直す意思と力 |
| 同じ回 | 0BSD の改名について [*"Explain rationale for the decision and use as precedent, rather than make a formal “policy statement”"*](rounds/2026-12-23-osi-board-minutes-2018-11-fall-f2f-snapshot.txt#L207-L207) | 理由を前例として残すやり方 |
| 2019-01-10 | [*"Motion (Richard): Approve license review process as formally adopted policy and published document."*](rounds/2026-12-23-osi-board-minutes-2019-01-10-snapshot.txt#L129-L129)（[*"Vote: 9 Yes; 0 No; 0 Abstain."*](rounds/2026-12-23-osi-board-minutes-2019-01-10-snapshot.txt#L132-L132)） | 手順の採択 |
| 2019 年春（対面） | 審査は [*"understood by many as the OSI Board’s main activity, however the work is actually delegated to the License Review Committee."*](rounds/2026-12-23-osi-board-minutes-2019-spring-f2f-snapshot.txt#L162-L162)。委員会は [*"No delegated Board powers, Committee to prepare recommendations to the Board on license approvals and process"*](rounds/2026-12-23-osi-board-minutes-2019-spring-f2f-snapshot.txt#L189-L189) | 誰が決めるか |
| 2019-11（秋の対面） | [*"RESOLVED: While some licenses may apepar obviously inappropriate, trolling efforts, etc., the board agreed it should evluate each licese submitted for review."*](rounds/2026-12-23-osi-board-minutes-2019-11-fall-f2f-snapshot.txt#L288-L288)（綴りは原文のまま） | 出したものは評価される |
| 同じ回 | CAL は [*"As currently submitted the CAL license would not be approved. The License committee will message to the list to explain what the board belives is appropraite scope, and seek modifications to address the Board’s concenrs."*](rounds/2026-12-23-osi-board-minutes-2019-11-fall-f2f-snapshot.txt#L267-L267)（綴りは原文のまま） | 範囲を説明して直しを求めるやり方 |
| 同じ回 | 方針の文の案 [*"It is the OSI’s postion that a user of a software under an open source license must be able to run software without any obligation to the software author or other users."*](rounds/2026-12-23-osi-board-minutes-2019-11-fall-f2f-snapshot.txt#L270-L270)（綴りは原文のまま） | 条件を持たないこと |
| 同じ回 | 委員会の報告 [*"Receive 0 – 2 license review requests per month"*](rounds/2026-12-23-osi-board-minutes-2019-11-fall-f2f-snapshot.txt#L264-L264)、理事会は [*"The board recognized there are issues around communications and consistancy in previous decisions, rationale for decisions, tracking processes, archiving, etc."*](rounds/2026-12-23-osi-board-minutes-2019-11-fall-f2f-snapshot.txt#L289-L289)（綴りは原文のまま） | 審査の量と、過去の決定の一貫性 |
| 2023-03-17 | OLFL について [*"multiple individuals in the license review committee objected to the v1.2 draft, and that those objections were resolved in the v1.3 draft."*](rounds/2026-12-23-osi-board-minutes-2023-03-17-snapshot.txt#L31-L31)。承認は [*"in the special purpose category of licenses"*](rounds/2026-12-23-osi-board-minutes-2023-03-17-snapshot.txt#L32-L32) | 審査の中の改訂で異議が解けた例・特別目的のカテゴリ |
| 同じ回 | [*"Stef suggests that the License Committee draft guidance regarding choice-of-law clauses for publication on the website."*](rounds/2026-12-23-osi-board-minutes-2023-03-17-snapshot.txt#L33-L33) | 準拠法の条 |
| 2023-05-19 | MAPOD4D は [*"The committee has provided markup to the license proposer, who has not responded since January. No Board vote is required at this time. The board also notes that the License Review Process should be amended to clarify that an offramp exists for license proposals that are withdrawn by default."*](rounds/2026-12-23-osi-board-minutes-2023-05-19-snapshot.txt#L40-L40) | 答えない提出の扱い（B14） |
| 2023-10-20 | [*"Pam introduces a discussion of the ICU License, noting that it is a minor variance of the MIT license and that the License Committee recommends its approval. Pamela moves to approve the ICU License. Josh seconds. All present approve."*](rounds/2026-12-23-osi-board-minutes-2023-10-20-snapshot.txt#L33-L33) | 小さな変種の承認 |

**読み。**
- (1) **改訂の回。** 「改訂の回が多すぎた」は、2018 年 11 月の対面の手順の案の、却下の箇条に在る。その回の議決（9 対 0）は、個別の 3 本についてのもので、手順の案には議決が無い。3 週間後に list へ出た版（2018-12-07）の却下の箇条は、実質でない理由の例として起草の悪さと重複だけを挙げる。全 508 か月の写しに *revision cycle* の語は無い（grep・大小文字を無視）。2019-01-10 に採られた手順（`rounds/2026-12-23-osi-website-archive-2023-03-approval-page-snapshot.txt` の却下の箇条）にも、いまの頁にも無い。採られた手順は、逆に改訂を手順の内に置いた（直す意思と力があれば保留・改訂版は 30 日で決定の日）。2023 年の OLFL は、v1.2 への異議が v1.3 で解けて承認された。ACD が出すのは、確定した 1 つの版である。
- (2) **承認しない理由の列挙。** 2017 年の理事会は、承認しない理由を 3 つ書いた。OSD に合わないこと、起草が悪い（曖昧な）こと、増殖である。2019 年に採られた手順は、後の 2 つを「実質でない理由」（起草の悪さ・重複）にまとめた。ACD が OSD の外で問われるのは、この 2 つである（register の B1 と B10）。
- (3) **CC0 と ACD の gap。** 2017 年春の議事録は、CC0 の項に 2 行を書く。公有の位置づけが多くの法域で定まっていないこと、特許の許諾を明示で除くことが list で論争になったことである。ACD-1.4 は、献呈が働かない法域のための許諾を §4 に持ち（§4.4 は *"granted independently of Section 3, and not as a fallback for it"*）、特許の許諾を §8 に明示する。ACD が gap と呼ぶ 2 つは、理事会が CC0 について自分で書いた 2 つと同じである。
- (4) **OSD の外の論点。** 同じ回は、list で解けなければ承認を控える論点の一覧を作ると書き、特許の文・非対称の条・条の拡張可能性を挙げた。ACD の §8.4 は、ほかの承認済みライセンスに無い形の特許の文である（B7）。この一覧の 1 つ目に当たる。
- (5) **決める仕組み。** 委員会は理事会の権限を持たず、勧告を用意する（2019 年春・2020-05）。理事会は、出されたライセンスを 1 つずつ評価すると決議した（2019 年秋）。答えの無い提出は、取り下げと扱う出口を手順に書くべきだとされた（2023-05）。出した後に答えられることは、手順の前提である（§1.592 の MindTree・§1.600 の 2007 年の告知と同じ線）。
- (6) **条件を持たないこと。** 2019 年秋の方針の文の案は、利用者が作者や他の利用者への義務なしにソフトウェアを走らせられることを、OSI の立場として書く。ACD は条件を持たない。
- (7) **変種。** ICU License は、MIT の小さな変種として承認された（2023）。2020 年の委員長の「小さな変種は別に承認しない」（§1.595）とは、向きが違う。議事録は理由もカテゴリも書かない。変種の扱いは、一様ではない。

**逆側。**
1. 「改訂の回が多すぎた」は採られなかったが、理事会が却下の理由の候補として書いた記録ではある。同じ回は L0-R を個別に扱い、L0-R は多くの改訂の末に決定が出なかった（`ACD-1.0.against-2.md` の 249 番）。ACD は 1.0 を `license-discuss` に出し、出す版は 1.7 か 1.8 になる。審査者が版の数を数えることは、ありうる。
2. 2017 年の「承認しない理由」は、議論の覚え書きの箇条である。採られた基準ではない。3 つ目の増殖は、2023 年の手順の改定でカテゴリごと外された（§1.591）。
3. CC0 の 2 行は、誰の発言かも、何のための項かも書かれていない。公有の位置づけが未定だという指摘は、献呈という形そのものへの懸念でもある。ACD の §3.1 は、同じ形を持つ。許諾を別に持つことで足りるかは、この議事録からは出ない。
4. 論点の一覧（特許の文など）が実際に作られたかは、読んだ議事録に無い。
5. 方針の文の案（User Freedom）は、採られていない。同じ段の別の案には、懸念が並ぶ。
6. 2019 年秋の「1 つずつ評価する」は、評価の約束で、承認の約束ではない。同じ回の報告は、審査の請求を月に 0〜2 件と書く。審査者の時間は限られている。
7. 2023-05 の議事録は、過去の承認のいくつかはいま出されれば承認されない、という合意を書く（冊が既に引く）。古い承認を前例として引くことの重さは、その分だけ軽い。
8. この節が読んだのは 2017 年以後だけである。2005〜2016 年の 148 行には、同じ割合なら 30 行ほどの新しい字が在る見込みだが、読んでいない。

**この節が establish しないこと**: 版を重ねたことが審査で問われないこと。ACD の特許の文が「論争」に数えられること、または数えられないこと。2017 年の箇条が、いまの理事会の見方であること。

**反映**: B10 に、2017 年春の対面の CC0 の 2 行（公有の位置づけは多くの法域で定まっていない・特許の許諾を明示で除くことが論争になった）と ACD-1.4 の §4・§8 の対応を、逆側（同じ回が、list で解けなければ承認を控える論点の 1 つ目に特許の文を挙げた・ACD の §8.4 は新しい形の特許の文・CC0 の 2 行は誰の発言か書かれていない）と同じ行で → ドシエ（入口の主張を変えるなら合議） / 議題 136 の逆側（出す版を 1.7 か 1.8 にする計画）に「改訂の回」の経緯（採られなかった・ただし候補として書かれた）→ 統合 / B14 と REVISION-PROTOCOL に、答えない提出の出口（2023-05）→ ドシエ / 議事録の行の固定の一覧と、物差しの直し（77% が偽の未読）→ 機械層（議題 155）/ 本文: なし。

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
| 同じ回 | [*"the actual number of qualified lawyers chiming in is very small. If we had professional help, would the CC0 outcome have been the same?"*](rounds/2026-12-23-osi-board-minutes-2012-04-04-snapshot.txt#L123-L123) | B1（list に法律家が少ない） |
| 同じ回 | [*"New FAQ entries on public domain and CC0, due to increasing frequency of inquiries."*](rounds/2026-12-23-osi-board-minutes-2012-04-04-snapshot.txt#L72-L72) | 公有への需要 |
| 同じ回 | [*"iSEEEULA 1.0 submitted and rejected pretty quickly (it’s not really a license, and the submitters never answered why an existing license wouldn’t do)"*](rounds/2026-12-23-osi-board-minutes-2012-04-04-snapshot.txt#L74-L74) | B10（既存のライセンスで足りない理由に答えること） |
| 2012-02-01 | Fogel 氏の報告: [*"For the most part, I’m not participating, except to help Clark through the moderation queue, because I don’t want to encourage license proliferation."*](rounds/2026-12-23-osi-board-minutes-2012-02-01-snapshot.txt#L76-L76) | 決める側が新しいライセンスの議論に加わらない理由 |
| 2011-06-08 | Python の一連のライセンスへの答え: [*"we could approve them as-is, but we'd like to suggest some improvements, both to avoid license proliferation and to avoid certain unnecessary complexities in one of the proposed licenses."*](rounds/2026-12-23-osi-board-minutes-2011-06-08-snapshot.txt#L93-L93) | 承認できても直しを勧める（増殖・複雑さ） |
| 2011-11-12（対面） | いまなら承認されないだろう承認済みのライセンスについて [*"Mr. Radcliffe expressed that this is dangerous because OSI’s list of approved licenses is often referred to in contracts."*](rounds/2026-12-23-osi-board-minutes-2011-11-12-f2f-snapshot.txt#L80-L80) | 承認は取り下げにくい |
| 2010-02-27（対面） | [*"Mr. Nelson mentioned that when a license has no constituency and no one to defend it (the license), it should be deprecated. But Mr. Phipps mentions that's hard to do especially when it cannot be established whether it is being used or not."*](rounds/2026-12-23-osi-board-minutes-2010-02-27-f2f-snapshot.txt#L60-L60) | 擁護する人と使用（B2） |
| 同じ回 | [*"Mr. Phipps made a counterpoint that the licensing committee is primarily a US focused committee today."*](rounds/2026-12-23-osi-board-minutes-2010-02-27-f2f-snapshot.txt#L122-L122)。行動の項に [*"Having a license committee of lawyers if needed"*](rounds/2026-12-23-osi-board-minutes-2010-02-27-f2f-snapshot.txt#L129-L129) | 委員会の構成（法域・法律家） |
| 2016 年秋（対面） | code.gov についての文の案 [*"“The OSI cannot recommend the software distributed at code.gov as we cannot assume the open source software development community that the licenses attached guarantee software freedom.”"*](rounds/2026-12-23-osi-board-minutes-2016-fall-f2f-snapshot.txt#L83-L83)（語の誤りは原文のまま） | 承認されていない形で出されたソフトウェアの扱い |

**読み。**
- (1) **B2 —— 使用を審査に入れるかは、理事会が問うて決めなかった問いである。** 2015 年の議事録は、審査でライセンスが使われているかを見るべきか、出すのは実際のソフトウェアに使うつもりのものであるべきではないか、使われていないライセンスを保護観察に置くか、と並べる。同じ段に、そうすると未承認のライセンスの使用を育てる、という懸念が在る。その回の議決は eCos の承認だけで、この問いへの議決は無い。続く 5 回の議事録（2015-10 から 2016-02）に、*probation* も *unused* も出ない。8 年後の勧告は、新しいライセンスに「他の人が使いうる例」を求めた（§1.591）。求めたのは使われていることではなく、使いうることである。いまの頁は、その項も持たない。ACD の利用者はこのリポジトリ 1 件である。使用を要件にしないことには、理事会の中に理由が在った。新しいライセンスは、承認の前には使われにくい。
- (2) **list が静かなとき。** 2011 年の会長は、list の議論が足りなければ提出者がもっと人を招く、と手順を述べた。OSI は代わりに押さない。理由は、増殖を支えたくないことと、強い合意なしにライセンスを足したくないことである。ACD の 1.0 への返信は、アーカイブに無い。この記録に従えば、次の一手は提出者の側に在る。招くのは Steward であるオーナーで、B14 の下では、招く文もオーナーが自分の言葉で書く。
- (3) **CC0 の結果は、決める側の中で揺れていた。** CC0 の審査（`review-precedents.md` §1.138）の直後、委員会の担当は、その結果に自信が無いと理事会へ書き、list に加わる法律家が少ないこと、専門家の助けが在れば結果は同じだったか、と問うた。同じ報告は、問い合わせが増えたので公有と CC0 の FAQ を足した、と書く。5 年後の議事録（§1.601 の 2017 年春）は、CC0 の項に、公有の位置づけと特許の除外の 2 行を書く。CC0 が承認に至らなかったことを、公有に近い形への OSI の定まった答えとして読むのは強すぎる。
- (4) **B10 —— 既存のライセンスで足りない理由。** 2012 年に、提出が早く却下された理由の 1 つは、既存のライセンスで足りない理由に提出者が答えなかったことだった。いまの頁の「gap を説明する」「比べる」の項（§1.591）の、理事会の議事録に在る古い形である。同じ年の担当は、新しい permissive の議論に、増殖を励ましたくないので加わらなかった。ACD への沈黙には、この向きの沈黙が含まれうる。
- (5) **承認できても、直しを勧める。** 2011 年の Python の件は、そのまま承認できる提出に、増殖と不要な複雑さを避ける直しを勧めた。審査は、合否だけでなく、短くする・既存のものへ寄せる、という向きの助言を含む。
- (6) **委員会の構成。** 2010 年の理事は、委員会が主に米国の人だと述べた。行動の項には、要るなら法律家の委員会を、と在る。ACD は、複数の法域の読みを自分で用意している（`ACD-1.0.jurisdictions.md`）。審査の側に米国の外の法の読み手が少ないなら、その材料は読まれにくいが、足りない所を埋める材料でもある。
- (7) **承認の外に在るソフトウェア。** 2016 年の文の案は、ライセンスが software freedom を保証すると請け合えないソフトウェアを、OSI は勧められないと書く。連邦政府の作品には、著作権が無く公有に在るものが多い。承認された字を持たない公有の作品を、OSI は「勧められない」側に置いた。ACD が承認を求める理由（献呈された作品が、承認された字の下に在ると言えること）に当たる。

**逆側。**
1. 2015 年の 3 つの問いは、eCos という使われているライセンスを legacy で承認する段に在る。新しいライセンスの審査についての問いとは限らない。問いを立てたのが誰かも、議事録は書かない。
2. 「使用を求めると未承認のライセンスの使用を育てる」は懸念として書かれただけで、理事会がそれを理由に使用を要件から外した、という記録ではない。§1.592 の 2007 年の委員会の報告は、使われていないことを却下の勧告の理由に書いた。
3. 2011 年の会長の文は、強い合意なしにライセンスを足したくない、とも言う。招いても人が来なければ、合意は無い。この文は、ACD に手順を示すと同時に、越えるべき線（強い合意）も示す。15 年前の手順の説明で、いまの頁は「合意」をこの形では書いていない。
4. Fogel 氏の「自信が無い」は、結果のどこに自信が無いのかを書いていない。同氏は 1 か月前の理事会に、4a 条を理由に不承認を勧めると報告し、[*"We could just take no action, since Creative Commons withdrew the application after seeing the problems with 4a."*](rounds/2012-03-07-osi-board-minutes-cc0-outcome-observed.txt#L6-L6) とも書いた。自分の勧めた帰結への疑いとは読めるが、承認すべきだったという意味とは限らない。CC0 は、提出者の取り下げで終わった。理事会が却下を議決した記録は、この写しには無い。
5. iSEEEULA は、議事録が「実はライセンスではない」と書く提出である。却下の理由を、答えなかったことだけに置くのは選り好みになる。
6. 2010 年の「主に米国の人」は、2010 年の委員会についての 1 人の理事の発言である。いまの委員会の構成は、この議事録からは出ない。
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
