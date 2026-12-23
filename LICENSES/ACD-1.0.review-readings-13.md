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
| [*"Submittor is using the MIT license, so there are currently no active projects using the license."*](rounds/2007-10-license-discuss-committee-report-oshw-lack-of-use-observed.txt#L74-L75)・[*"Recommend: rejection for lack of use."*](rounds/2007-10-license-discuss-committee-report-oshw-lack-of-use-observed.txt#L76-L76)（Open Source Hardware License・提出は取り下げ） | Russ Nelson 氏（委員長）2007-10-10 | 採らなかった: [*"Submitter has decided to use a different license. Vote deferred pending discussion with submitter."*](rounds/2026-12-23-osi-board-minutes-2007-10-10-snapshot.txt#L49-L49) | **B2 の不利な記録**。使われていないことが、委員会の却下の勧告の理由に書かれた |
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
