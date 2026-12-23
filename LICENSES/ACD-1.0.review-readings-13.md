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
- 遅くとも 2024-03-13: いまの頁の Last modified。いまの文がいつ本サイトに出たかは、この記録からは決まらない。

**読み。**
- (1) 出してから直す道は、いまの頁には 1 つしか無い（取り下げて出し直す）。旧い頁の条件つきの承認と Withhold は、いまの審査に当てはめない。出す版を先に確定する、という計画の順は、いまの頁と合う。
- (2) 待ちの見込みは、いまの頁の語で書く。旧い頁の「次の理事会までに」は、いまの規則ではない。`review-corpus.md` §1.72 がその型の句を「process ページの」語としていたのは誤りなので、同じ PR で〔訂正〕を付けた。
- (3) いまの頁は「法律家が起草したか」を述べさせる。ACD の答えは B1 の開示（法律家の起草ではない）であり、旧い頁の「分析の結果を出す」より答えやすい問いになった。
- (4) 「予期しない要件」は、いまの頁の目的の語である。審査者が、モデルと出力に及ぶ ACD の射程をこの語で量りうる（B10・B15）。

**逆側。**
1. 頁の差は、頁の上で何が変わったかであって、なぜ変えたかではない。理由の文は、旧い頁にも、いまの頁にも、委員長の 2024-02-25 の通にも無い。§1.141 の「外した理由の文は見つかっていない」は 2007 年の改定について、そのまま残る。作業部会の勧告の本文は読んでいない。理由はそこに在るかもしれない。
2. 旧い頁の写しは、移した後の旧いサイトのものである。2023-03 の時点で OSI が適用していた規則とは言えない。
3. 頁の語と実務の語は、同時には移っていない。2023-09 の委員会はまだ旧い型の期限を書いた。いまの審査でも、委員会が旧い型の語を使うことはありうる。
4. Withhold が頁から消えたことは、直す意思のある提出者に猶予が無いことを意味しない。いまの頁でも、委員会は *"ask for further discussion"* ができ、Decision Day は延びうる。
5. 「予期しない要件」の語が ACD に向けられた記録は無い。(4) は審査者が使いうる物差しの指摘で、当たるかの判定ではない。

**この節が establish しないこと**: 2007-12 の改定の前後の頁の文（取れなかった）。いまの文が本サイトに出た日。4 つの決定のうち Withhold が実際に使われたか（Mulan の理由書の見出しは *"Reasons for withholding approval"* だが、2023-09-15 の理事会の動議は reject で、冊の「不承認」は正しい。10-17 の掘削の議事録の写しで確かめた）。

**反映**: 記録の訂正と補いはこの PR に入れた（`review-corpus.md` §1.72 に〔訂正〕、`review-rules.md` §1.141・§1.82・§1.102 に〔補い〕）/ 提出の材料の待ちの見込み・出してから直す道（読み (1)(2)）→ ドシエ / 「予期しない要件」の物差し（読み (4)・逆側 5）→ ドシエ（B10・B15 の注として）/ 作業部会の勧告の本文（2023）を読む → 採掘の次 / 本文: なし。
