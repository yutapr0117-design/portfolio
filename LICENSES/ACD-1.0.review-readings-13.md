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
| Zacchiroli 氏（2024-10-11・664/3） | [*"the very same arguments, no matter how good they are, are reposted tens of times, by the very same 2-3 people."*](rounds/2024-10-osi-discourse-community-guidelines-moderation-observed.txt#L59-L59) / [*"My 0.02€, as a mere volunteer participant in the OSAID process."*](rounds/2024-10-osi-discourse-community-guidelines-moderation-observed.txt#L65-L65) | 同じ論が同じ少数の人に何十回も繰り返された、とする。答えが無いことはそれを正当化せず、論は 1 度出せば足りる、とも書いた（L61・L63）。ただし、OSAID RC1 への批判のいくつかには自分も賛成だと断っている（L63）。本人は一参加者として書いた |
| Dingemanse 氏（2024-10-11・664/4・取った日の版） | [*"some degree of repetitiveness in the most recent week or two may be the result of issues not clearly being responded to"*](rounds/2024-10-osi-discourse-community-guidelines-moderation-observed.txt#L78-L78) | この 1〜2 週のある程度の繰り返しは、論点にはっきり答えが返っていないことの結果かもしれない（*may be*）、とする |
| Kjernsmo 氏（2024-10-11・664/5） | [*"I think the way to go once that happens is not to try to limit the conversation, but to restructure the manner of the conversation."*](rounds/2024-10-osi-discourse-community-guidelines-moderation-observed.txt#L98-L98) | 話を制限するのでなく、話し方を組み替えるべきだ、とする |
| Zhou 氏（2024-10-13・664/11） | [*"It is well-motivated to maintain a good discussion environment. But in any sense please do not use the moderation to bypass the training data issue."*](rounds/2024-10-osi-discourse-community-guidelines-moderation-observed.txt#L206-L206) | moderation で論点を避けるな、とする |

**読み。**
- (量の物差し) 2024-10 の事務局の moderation の告知は、投稿の頻度・繰り返し・topic の立てすぎを根拠にした。2026-12-22 に Vidal 氏が `license-review` で同じ提出者の残りのライセンスを *"to avoid flooding the list"* と留めたこと（§1.584）は、同じ向きの量の物差しである（我々の読み）。ACD の側では、オーナーが自分の言葉で送る投稿を少なく保ち、同じ論を繰り返さないことが、この物差しに合う。
- (B14 との違い) 664 の告知は、誰が書いたか（AI か）に触れない。§1.587 の 638/16（AI の生成した内容を場から外すよう頼んだ）の 4 日後だが、告知が具体に挙げるのは量の規則（頻度・繰り返し・topic の立てすぎ）で、ほかには community guidelines に従わないこと（*"failure to follow guidelines"*）を一般に措置の理由に挙げるだけである。
- (B10) 献呈の形について、Discourse に決める側の文は見つからなかった（抜き出しで見た限り）。B10 の材料は、メールのアーカイブと §1.587・§1.588 の外に、この層からは増えない。

**逆側（同じ重さで）。**
1. 664 の告知の根拠は頻度・繰り返し・topic の立てすぎで、書き手が AI かには触れない。B14 の通知（2026-09-09・AI が大半を書いた投稿を拒む）とは基準が別で、664 は B14 の線を支えも緩めもしない。
2. Zacchiroli 氏の *"by the very same 2-3 people"* は、特定の投稿者の量についての所見で、決定ではない。本人は一参加者として書いた（L65）。誰を指すかは書いていない。
3. 同じ topic の参加者のうち 3 人は、別々のことを書いた。Dingemanse 氏は、この 1〜2 週のある程度の繰り返しは、論点にはっきり答えが返っていないことの結果かもしれない（*may be*）とした。Kjernsmo 氏は、人が聞かれていないと感じる開かれた議論ではこうなるとし、会話を制限するのでなく組み替えることを勧めた。Zhou 氏は、moderation を training data の論点を避けるために使わないよう求めた。量の物差しは、答えの無い論点を黙らせる道具にもなりうる、という読みが同じ場所に在る。
4. §1.584 の「溢れさせない」は 2 年後の別の場（`license-review`）の別の人への文で、664 との結びは我々の読みである。
5. (c) の 0 件は、Discourse の検索が返したものだけについての 0 である。引き金 (a) の改定が来ていないとは書かない（上の (c) の結果）。
6. (a) の 20 人の姓の検索は、表示名に姓を持たない人を拾わない。

**この節が establish しないこと**: 行動規範のページが改定されていないこと。664 の告知と §1.584 の文が同じ規則に基づくこと。決める側に献呈の形への文が Discourse に無いこと（抜き出しで見た範囲の外）。

**反映**: B14（664/1 を、B14 の通知とは基準が別の量の物差しとして。逆側 1・3・4 と一緒に —— ドシエへ）/ B13・送る文の規律（オーナーの投稿を少なく保ち、同じ論を繰り返さない —— REVISION-PROTOCOL のゲート 0 の注として、逆側 3 と一緒に —— ドシエへ）/ 引き金 (a) の見張り（Discourse の層には 2026-12-23 の時点で議論が無い。ページの改定は日次が見る —— 統合へ）/ 本文へは なし。

## 1.590 旧い手順の頁（OSI のサイトの archive・2023-03）を読んだ —— 2019-01 に理事会が採った 4 つの決定（Withhold approval を含む）、条件つきの承認、「次の理事会までに」という期限は、いまの頁に無い。作業部会は手順の改定を 2023-06 に終えた（委員長の文）。2007-12 の改定の前後の版は取れない

**方法**: `review-rules.md` §1.141 は「旧い手順のページは手元に無い」と書いている。10-17 の掘削の CDX（`~/osi-fetch/fetch/2026-10-17/wayback/cdx_opensource_org_approval.json`・`/approval` の 384 版）から、2007-12-12 の改定の前後の 2 版（2007-11-11 20:54・2007-12-18 01:46）を web-fetch の agent で読もうとした。2026-12-23 11:0x UTC に取得の道具は web.archive.org を受け付けなかった（*unable to fetch from web.archive.org*・2026-11-27 にも同じ拒否が `census_board_self_identification.py` の docstring に在る）。回り道はしていない。代わりに、OSI 自身の GitHub の repo `OpenSourceOrg/osi_website_archive`（説明は *Archive of OSI's website (March 2023)*・commit は 1 本・2023-03-27・Nick Vidal 氏）の `approval.html` を `gh api` で byte のまま 1 本取り（11:14 UTC）、本文を `rounds/2026-12-23-osi-website-archive-2023-03-approval-page-snapshot.txt` に置いた。HTML 自身が、2023-03-22 10:55 GMT に `archive.opensource.org/approval` から HTTrack で写したと書いている。いまの頁は `rounds/2026-09-14-osi-normative-pages-snapshot.txt` の写しで比べた（12-23 03:40 UTC の週次の取得でも content-sha256 は同じ・Last modified は 2024-03-13 のまま）。改定の時期を探して、2023〜2024 の両リストの決める側の人の通を「process」の語で全部当て、委員長の 1 通を受領文にした（`rounds/2024-02-license-review-chestek-working-group-completed-june-2023-observed.txt`）。

| 旧い頁（2023-03-22 の写し） | いまの頁（2026-09-14 の写し） | 向き |
| :-- | :-- | :-- |
| [*"No later than the next available Board meeting after the Decision Date, the OSI will select one of four possible decisions:"*](rounds/2026-12-23-osi-website-archive-2023-03-approval-page-snapshot.txt#L62-L62) | [*"The License Committee observes the ongoing discussion to determine whether it has reached a conclusion and whether there is consensus on approving or rejecting the license."*](rounds/2026-09-14-osi-normative-pages-snapshot.txt#L28-L28) / [*"This process may require that the Decision Day be further extended."*](rounds/2026-09-14-osi-normative-pages-snapshot.txt#L28-L28) | 決める時期が、次の理事会から合意の判定へ移った。いまの頁に Board meeting の語は無い。期日が延びうること自体は差ではない: 旧い頁にも [*"circumstances may require us to extend the Decision Date further."*](rounds/2026-12-23-osi-website-archive-2023-03-approval-page-snapshot.txt#L61-L61) と、議論が続くあいだ 30 日延ばす Defer の決定（同じ写しの L63）が在った |
| [*"Withhold approval, if (a) the OSI determines that approval would require reworking the license and (b) the license submitter appears willing and able to revise the license constructively."*](rounds/2026-12-23-osi-website-archive-2023-03-approval-page-snapshot.txt#L66-L66) | [*"If the license submitter would like to change the language of the license, the current version of the license should be withdrawn from review and an updated version submitted."*](rounds/2026-09-14-osi-normative-pages-snapshot.txt#L28-L28) | 直す意思のある提出者のための「保留」の決定は頁から消えた。直すなら取り下げて出し直す（§1.82） |
| [*"A license may be approved on the condition that a change be made, but in general a license requiring changes will have to be resubmitted."*](rounds/2026-12-23-osi-website-archive-2023-03-approval-page-snapshot.txt#L64-L64) | [*"However, a license cannot be changed while it is being considered."*](rounds/2026-09-14-osi-normative-pages-snapshot.txt#L28-L28) | 条件つきの承認は、旧い頁でも例外で、いまの頁には無い |
| [*"Has appropriate standing: License Steward"*](rounds/2026-12-23-osi-website-archive-2023-03-approval-page-snapshot.txt#L43-L43) | [*"Anyone, but the License Steward is preferred."*](rounds/2026-09-14-osi-normative-pages-snapshot.txt#L28-L28) | 新しいライセンスを出せる人が広がり、いまは自然人であることを求める。オーナーは steward で自然人なので、どちらの頁でも満たす |
| [*"Legal review: Describe any legal review the license has been through, and provide results of any legal analysis if available"*](rounds/2026-12-23-osi-website-archive-2023-03-approval-page-snapshot.txt#L47-L47) | [*"Describe any legal review the license has been through, including whether it was drafted by a lawyer."*](rounds/2026-09-14-osi-normative-pages-snapshot.txt#L28-L28) | §1.141 の表の 2014-03-13 の Villa 氏の語が、2023-03 の写しの頁にも在った。いまの語は「法律家が起草したか」を足した |
| [*"Discourage vanity and duplicative Licenses"*](rounds/2026-12-23-osi-website-archive-2023-03-approval-page-snapshot.txt#L28-L28) / [*"Identify appropriate License Proliferation Category"*](rounds/2026-12-23-osi-website-archive-2023-03-approval-page-snapshot.txt#L27-L27) | [*"Discourage duplicative and poorly written licenses and those with unexpected requirements"*](rounds/2026-09-14-osi-normative-pages-snapshot.txt#L28-L28) | 目的に「予期しない要件」が足され、増殖カテゴリの特定が目的から外れた |

**時期**（どれも幅で書く。写しの日付は、その時に頁がその形だったことしか言わない）:
- 2019-01-18: Fontana 氏が、同氏が 2018-12-07 の通で示した 4 つの決定を持つ手順の案を、理事会が最近の会合で承認したと告げ、案を引用で再掲した（[*"On the Decision Date, the OSI will announce one of four possible decisions:"*](rounds/2019-01-license-discuss-decision-process-fontana-adopted-refined-observed.txt#L45-L45)）。この手順でライセンスを承認するには、議論から十分な合意が現れていることと、OSI が OSD への適合とソフトウェアの自由の保証を認めることの両方が要件だった（同じ受領文の L50〜L53）。旧い頁では承認の要件が「議論を考慮したうえで OSI が認める」になり、期限が「次の理事会までに」になっている。どこで磨かれたかは、この 2 つの写しからは分からない。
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
| [*"Recommend: reject even though the license may comply with the OSD."*](rounds/2006-12-license-discuss-committee-report-tccl-reject-even-if-osd-observed.txt#L35-L35)（TrueCrypt Collective License・Comments の 1 つ目は [*"License is not reusable."*](rounds/2006-12-license-discuss-committee-report-tccl-reject-even-if-osd-observed.txt#L28-L28)。続けて、元のコードには承認済みのライセンスを使えるという Andrew Wilson 氏の指摘 [*"that they could use an already-approved license for their original code."*](rounds/2006-12-license-discuss-committee-report-tccl-reject-even-if-osd-observed.txt#L31-L31) と、中のライセンスを別々に出すべきだという評者の意見（同 L32〜L33）を挙げる） | Nelson 氏 2006-12-04 | この却下は採決しなかった（修正した報告を承認する動議は可決された・[26 行目](rounds/2026-12-23-osi-board-minutes-2006-12-13-snapshot.txt#L26-L26)。修正の中身は書かれていない）: [*"TrueCrypt has removed its license. The one action we might have taken is to reject the TrueCrypt license, which is now unnecessary."*](rounds/2026-12-23-osi-board-minutes-2006-12-13-snapshot.txt#L25-L25) | OSD に合いうることと、承認されることは別、という記録。再利用できることは ACD の有利な側（`submission-reference.md` §4b の構造の証拠） |
| [*"Comments: License is not generic and the disclaimer doesn't cover the PostgreSQL project submittors."*](rounds/2009-11-license-review-committee-report-postgresql-not-generic-tva-legal-staff-observed.txt#L38-L39)・[*"Recommend: send it back for revision"*](rounds/2009-11-license-review-committee-report-postgresql-not-generic-tva-legal-staff-observed.txt#L40-L40)（PostgreSQL の BSD） | Nelson 氏 2009-11-11 | 承認した: [*"The recommendations are approved unanimously."*](rounds/2026-12-23-osi-board-minutes-2009-11-11-snapshot.txt#L132-L132) | 汎用でないことは差し戻しの理由の 1 つになった。ACD は名前も project も持たない（§4b） |
| [*"Commentators had questions, but legal staff unwillint to review"*](rounds/2009-11-license-review-committee-report-postgresql-not-generic-tva-legal-staff-observed.txt#L52-L52)（*unwillint* の綴りは原文のまま・同じ回の議事録の写しは *unwilling*）・[*"Recommend: no approval without prejudice"*](rounds/2009-11-license-review-committee-report-postgresql-not-generic-tva-legal-staff-observed.txt#L53-L53)（TVA Open Source License・論点は 17 USC 105 の下での著作権の有無） | Nelson 氏 2009-11-11 | 同じ回に承認した | **B1 の不利な向き**。法の問いに提出側の法務が答えないとき、不承認（without prejudice）になった |
| [*"Recommend: Still inadequate discussion"*](rounds/2009-11-license-review-committee-report-postgresql-not-generic-tva-legal-staff-observed.txt#L66-L66)（Falcon）・[*"have STILL not been sufficient comments on the Adaptive Public"*](rounds/2004-04-license-discuss-committee-report-adaptive-insufficient-comments-observed.txt#L21-L21)（2004） | Nelson 氏 2009-11-11・2004-04-14 | — | 意見が足りないと、承認か却下かの勧告は出なかった（2004 年の Adaptive には勧告の行が無い。Falcon は同じ日の議事録で [*"Recommend: Continue discussion"*](rounds/2026-12-23-osi-board-minutes-2009-11-11-snapshot.txt#L96-L96) と記され、ほかの勧告と一緒に承認された）。沈黙は承認にも却下にも数えられない |
| [*"copyright assignment must be done via a separate contract, it"*](rounds/2005-12-license-discuss-committee-report-mindtree-osd7-osd10-observed.txt#L30-L30)（MindTree・だから OSD 7 に反し、クリックの同意は OSD 10 に反する、と続ける） | Nelson 氏 2005-12-08 の報告（OSD 7 の点は、[Rick Moen 氏の指摘](rounds/2005-12-license-discuss-committee-report-mindtree-osd7-osd10-observed.txt#L29-L31)として伝えたもの） | — | **有利**。ACD-1.4 §2.3 は受け取る人の同意の行為を要さず、§2.6 は *"requires no separate instrument, assignment, or"* と書く |
| [*"We continue to hold off on acting on this license submission until OSI"*](rounds/2017-07-license-review-committee-report-epl2-wait-zentao-hold-observed.txt#L41-L41)（Zentao・badgeware を一律に不可とするかの方針を待つ） | Richard Fontana 氏（委員長）2017-07-09（2017-03-29 も同じ向き） | — | 方針が決まるまで、審査中の提出を止めた例。OSI の予告したルールの改定を待ってから出す、というオーナーの順と同じ向き |
| [*"wait another month or so before recommending a vote by the OSI to"*](rounds/2017-07-license-review-committee-report-epl2-wait-zentao-hold-observed.txt#L82-L82)（EPL 2.0・意見は少なく、大きな懸念（*"significant concerns"*）は出ておらず、Fontana 氏自身にも懸念は無い、と書く） | Fontana 氏 2017-07-09 | — | 懸念が無くても、意見のためにもう 1 か月待った。委員長は、提出した組織と自分との関わりを同じ報告で書いた |

**読み。**
- (1) **B2。** 「使われていない」は、委員会が却下を勧める理由に書かれたことがある。ただし理事会は採らず、提出者が別のライセンスを使うことにしたとして延ばした。提出者自身も使っていなかった例である。ACD は、このリポジトリ 1 件で使われている。いまの頁は、新しいライセンスに使われていることを求めていない（使われていることは Legacy の定義の側にあり、5 年以上・関係の無い 20 を超える project で使われているライセンスを Legacy と呼ぶ）。2023 の告知には「他の人が使いうる例」が在った（§1.591）。
- (2) **答えること。** 指摘に答えないことは、却下の勧告の理由の 1 つに書かれ、理事会はその報告を受け入れた（MindTree・2006）。2017 の ESA-PL でも、委員長は提出者が答えていないと書いた。出した後に、実質的な指摘へ期間内に答えられることは、出す準備の条件である。B14 の下では、答えるのはオーナーである。
- (3) **再利用できること・汎用であること。** どちらも 2006 年と 2009 年に、却下や差し戻しの理由になった。ACD の構造の証拠（§4b）は、この型の問いへの答えになる。
- (4) **B1。** 法の問いに提出側が答えないと、不承認（without prejudice）になった（TVA・2009）。ACD には法律家がいない。問いに答える文を誰が書くかは、B14 と同じ線の上にある。
- (5) **待つこと。** 意見が足りないと承認か却下かの勧告は出ず（2004・2009）、懸念が無くても 1 か月待つことがあり（2017）、方針が決まるまで止めたこともある（2017・Zentao）。ルールの改定の前に出さない、というオーナーの順は、この記録と同じ向きである。

**逆側。**
1. どれも 2004〜2017 年の、いまとは違う手順の下の記録である（委員長が報告に勧告を書き、理事会が月ごとに採決した）。いまの頁の手順では、委員会が合意を判じ、理事会が勧告を採決する（§1.590）。
2. OSHW の勧告は、理事会が採らなかった勧告である。そのため、「使われていないと却下される」の前例としては弱い。同じ年の 7 月の報告は、OSI がハードウェアを扱うかにも合意が無いと書いていた（`review-readings.md` の Nelson 氏 2007-07-23 の行）。ただし理事会は 2007-09-06 に、オープンソースハードウェアは OSI の活動範囲に入ると答えていた（`review-readings.md` §1.173）。10 月の報告が理由に書いたのは「使われていない」ことだけで、7 月の不一致が 10 月の勧告に働いたことを示す字は無い。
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
| 2003-09-02 Rosen 氏（*General counsel, Open Source Initiative*） | 学術の著作は契約のライセンスで出すほうが [*"more effective than making a dedication to the"*](rounds/2003-09-license-discuss-sabo-bill-rosen-contract-over-public-domain-dedication-observed.txt#L36-L37) 公有。理由は [*"define the exact terms and conditions under which you are publishing"*](rounds/2003-09-license-discuss-sabo-bill-rosen-contract-over-public-domain-dedication-observed.txt#L38-L39) こと（帰属と改変の表示） | 献呈の形への不利な向き |
| 2005-04-18 Majerus 氏（憲章に *Chair: Laura Majerus, OSI Director of Legal Affairs*） | 増殖委員会の憲章。目的は [*"The purpose of the Committee is to identify and lessen or remove issues caused by license proliferation."*](rounds/2005-04-license-discuss-lp-committee-charter-majerus-observed.txt#L33-L34)、方針は [*"The committee will never take action that requires a licensor to relicense his or her project."*](rounds/2005-04-license-discuss-lp-committee-charter-majerus-observed.txt#L36-L37) | 増殖を抑える向きの公式の始まり（理事会の諮問委員会で、行動には理事会の承認が要る）。オープンソースと認めなくなる形の承認の取り消しはせず、付け直しも強制しない。ただし、承認済みのライセンスを層に分けること、steward に *"deprecate"* を勧めること、*"deprecated"* のライセンスを使う project に付け直しを提案することは、仕事に挙げている |
| 2005-06-09 Majerus 氏（*OSI, Director of Legal Affairs*。引いた 3 つの文は、通の中で *"[sent 4/18/05]"* と記された 2005-04-18 の文の再掲） | [*"convince people use a smaller subset of already approved licenses and to think twice before writing more licenses"*](rounds/2005-06-license-discuss-lp-committee-volunteers-majerus-think-twice-observed.txt#L48-L50)。層に分ける基準の 1 つは [*"we will be looking at the size of projects using the licenses"*](rounds/2005-06-license-discuss-lp-committee-volunteers-majerus-think-twice-observed.txt#L73-L74)。[*"Once we approve a license, it should stay approved."*](rounds/2005-06-license-discuss-lp-committee-volunteers-majerus-think-twice-observed.txt#L82-L83) | B2（使用の規模で層を分ける） |
| 2008-06-03 Perens 氏（本人が [*"I don't speak for OSI"*](rounds/2008-06-license-review-jaume-i-perens-question-not-a-licence-observed.txt#L43-L43)） | [*"I feel your submission is best treated as a question about Open Source licensing rather than a license to be approved. If the OSI were to approve such casually submitted licenses, there would be harm to the community"*](rounds/2008-06-license-review-jaume-i-perens-question-not-a-licence-observed.txt#L35-L38)。同じ日の 2 通目に [*"I suspect that the two licenses you have shown us so far have not had the attention of a lawyer. The wording just doesn't seem clear and unambiguous."*](rounds/2008-06-license-review-jaume-i-perens-question-not-a-licence-observed.txt#L139-L141) | B1（法律家が見ていない文） |
| 2013-07-08 Villa 氏（役の署名なし・OSI の FAQ を作ったと書く） | [*"it is not possible for OSI to approve every variation, so we cannot say if a specific variation is approved"*](rounds/2013-07-license-discuss-faq-slight-variations-villa-observed.txt#L44-L46) | 承認された字と使う字が同じであること |
| 2016-06-24 Smith 氏（Intel のアドレス・OSI の役の署名なし） | Black Duck の一覧は CPAL を [*"doesn't list CPAL at all amongst the top 20, meaning it has less than 1% usage"*](rounds/2016-06-license-review-badgeware-history-smith-black-duck-measure-observed.txt#L20-L20)。ただし [*"many have criticized Black Duck's methodology in creating those sorts of charts"*](rounds/2016-06-license-review-badgeware-history-smith-black-duck-measure-observed.txt#L20-L20) | B2（使用の測り方） |
| 2019-08-22 Perens 氏（署名は *Partner, OSS.Capital*） | CPAL 1.0 の退役を求めた。steward の会社はもう存在しないように見えるとし、[*"in the name of removing useless and completely unused licenses from the set of approved licenses"*](rounds/2019-08-license-review-cpal-retirement-request-perens-unused-observed.txt#L28-L29)、steward の残っていないライセンスの退役は steward でない人も求められるようにすべきだと書いた。退役の理由には、いま使われている例が見つからないことと、承認が誤りだったという本人の意見を挙げた。同じ日の 2 通目は [*"It was pointed out to me that Mulesoft was using the CPAL license"*](rounds/2019-08-license-review-cpal-retirement-request-perens-unused-observed.txt#L56-L56) | 使われないことは承認を外す理由になるか |
| 2020-07-04 Chestek 氏（*License Committee Chair*・同じ文を `license-review` にも送った） | [*"a combination of factors, including a) how licenses are selected for review, b) the desire to ensure that approved licenses meet a minimum standard of quality, and c) a desire to discourage license proliferation, may have prevented some suitable licenses from obtaining OSI approval"*](rounds/2020-07-license-discuss-license-list-wg-creation-chestek-observed.txt#L19-L23)。作業部会の仕事の 1 つは [*"Reevaluating the criteria for approving licenses, potentially setting different standards for licenses in use versus new licenses"*](rounds/2020-07-license-discuss-license-list-wg-creation-chestek-observed.txt#L31-L32) | B2・増殖。2023 の勧告に同じ句が在る（§1.591） |

**読み。**
- (1) **増殖と B2。** 増殖を抑える向きは、記録の上で 2000 年から 2020 年まで続いた（2000 年の「既存のものを使え」、2005 年の「書く前に二度考える」、2008 年の「軽く出されたものを承認すると害になる」）。2020 年の委員長の文は、その向きが適したライセンスを外したかもしれないと認めた。ただし、作業部会が挙げた見直しは「使われているライセンスと新しいライセンスで基準を分ける」で、2023 年の勧告の記事の前置きに、作業部会の設立時の目的として [*"Reevaluate the criteria for approving licenses, potentially setting different standards for licenses in use versus new licenses"*](rounds/2026-12-23-osi-blog-2023-01-26-license-review-wg-recommendations-snapshot.txt#L18-L18) と同じ句で残り、結果は Legacy（使われているライセンスの道）になった。使用者が 1 件の新しいライセンスには、この救いは届かない。
- (2) **使用の測り。** 2005 年の増殖委員会の委員長 Majerus 氏は、委員を募る通で、使っている project の規模を層に分ける基準の 1 つとして見ることになると書いた（基準は委員会がこれから決め、層は理事会に勧告するとしていた）。いまの委員長の Smith 氏は、2016 年（Intel のアドレス）に Black Duck の一覧を「人気」の測りの 1 つとして使い、その方法への批判も同じ文に書いた。ACD の使用は、このリポジトリ 1 件である（B2）。
- (3) **承認は残る。** 憲章は、ライセンスを付け直させる行動を取らないと書いた。Majerus 氏も、承認したものは承認のままにすると書いた。2019 年に、使われていないことを理由に steward でない人が退役を求めた CPAL 1.0 は、SPDX の一覧（licenseListVersion 4103e93）でいまも承認済みである（[写しの頭](rounds/2026-12-22-approved-licences-reasonable-standard-spdx-snapshot.txt#L5-L6)・[CPAL-1.0 の行](rounds/2026-12-22-approved-licences-reasonable-standard-spdx-snapshot.txt#L80-L80)）。`ACD-1.0.against.md` の 146 番・209 番（承認の取り消し）と同じ向きである。
- (4) **B1。** 2008 年の Perens 氏は、法律家が見ていない文は、それに頼る開発者を害しうると書いた。2009 年の TVA（§1.592）と同じ向きである。ACD には法律家がいない。
- (5) **献呈の形。** 2003 年の Rosen 氏は、公有への献呈より、条件を決められる契約のライセンスを勧めた。同じ人が 2007 年に「承認されたライセンスで出し、条件を放棄せよ」と書いたこと（`ACD-1.0.against-2.md` の 343 番）の、4 年前の同じ向きである。ACD は条件を持たない献呈である。
- (6) **版。** 2013 年の FAQ（Villa 氏）は、変種が承認されているとは言えないとした。OSI が承認するのは特定の字である。このリポジトリが適用する版と、出す版を同じにする手順（`REVISION-PROTOCOL.md` の確定手順 (5)）は、この線に沿っている。

**逆側。**
1. 通に OSI の役が書かれているのは、Rosen 氏 2000（事務局長）、Rosen 氏 2003（*General counsel, Open Source Initiative*）、Majerus 氏 2005（法務の担当・委員長）、Chestek 氏 2020（委員長）だけである。Perens 氏は 2008 年に OSI を代表しないと書き、2019 年の署名にも OSI の役は無い。Villa 氏 2013 の通にも役の署名は無く、Smith 氏 2016 は Intel のアドレスで書いた。census の決める側の一覧は名前で照らすので、発言の時に決める側だったことは、この一覧からは出ない。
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
- (2) **許諾の届きを限ること。** 2002 年の文は、Rosen 氏がそれまでに見た特許の許諾がどれも分野を限っていたこと、使用の制限を広く禁じればオープンソースのライセンスの特許の許諾のほとんどが妨げられることを言う。ACD-1.4 の §8.1 と §8.4 が届きを限ること（§8.3）は、この線の上では OSD 6 の問題にならない。
- (3) **契約でない形。** 2002 年の Rosen 氏は、契約でない通知という類型が法の文（UCITA の案）に書かれたことを、意味が無いと評した。承認された多くのライセンスは契約だ、とも書く。ACD は受け取る側の承諾を要しない献呈である。ただし無意味とした理由は、連邦の著作権法が州の契約法に優先するので、知的財産の権利だけに基づくものは条が無くても UCITA の影響を受けない、というものである。契約でない形そのものの良し悪しは、この通は述べていない。契約でない形より契約を選ぶ向きは、§1.593 の Rosen 氏 2003（公有への献呈より契約）の側に在る。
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
| 2018-10-17 Kuhn 氏（署名は Software Freedom Conservancy） | 2007 年に AGPLv3 を FSF 自身が出さないよう勧めた理由として、[*"there was much talk in the community that OSI did *not* want to accept licenses that weren't already in use"*](rounds/2018-10-license-review-agpl-history-kuhn-steward-submissions-not-in-use-observed.txt#L73-L74) を挙げる。氏の記憶（*"ISTR"*）では、steward 自身が出すのは [*"rare (and even considered suspect)"*](rounds/2018-10-license-review-agpl-history-kuhn-steward-submissions-not-in-use-observed.txt#L75-L76) だった。いまの頁は逆で、[*"The /approval link subtly seems to assume only established stewards, not neophyte ones, will submit licenses."*](rounds/2018-10-license-review-agpl-history-kuhn-steward-submissions-not-in-use-observed.txt#L87-L88) | B2・steward が個人で初めてであること |
| 同じ通 | SSPL について [*"was any OSI decision-maker given the opportunity to vet and comment on MongoDB's new license when it was still in draft form?"*](rounds/2018-10-license-review-agpl-history-kuhn-steward-submissions-not-in-use-observed.txt#L55-L56) | 出す前に草案を公開で見せること |
| 2018-11-22 Kuhn 氏（同） | [*"the question here is whether MongoDB is really experienced enough to be a trusted license steward -- given that they've only been engaged in that activity for 36 days"*](rounds/2018-11-license-discuss-upgrade-clauses-kuhn-trusted-steward-observed.txt#L53-L55)。[*"One person and one company don't make a community."*](rounds/2018-11-license-discuss-upgrade-clauses-kuhn-trusted-steward-observed.txt#L82-L83) | steward への信頼・B2 |
| 2020-09-06 Chestek 氏（[*"Chair, License Review Committee"*](rounds/2020-09-license-review-mit-variant-chestek-no-separate-approval-of-variations-observed.txt#L41-L41)） | MIT の語を 1 つ替えた提出に、[*"We do not separately approve minor variations of a license, particularly one that hard codes a specific software program into the license."*](rounds/2020-09-license-review-mit-variant-chestek-no-separate-approval-of-variations-observed.txt#L29-L31) | 承認されるのは特定の字・本文に作品の名を書き込まないこと |
| 2018-03-02 Perens 氏（役の署名なし） | ESA-PL Strong の条の弱さを挙げて、[*"It's not reason to disapprove of the license, it's just weaker than license users might realize."*](rounds/2018-03-license-review-esa-pl-strong-perens-not-reason-to-disapprove-observed.txt#L42-L43) | 欠陥と不承認の理由の区別 |
| 2019-10-29 Perens 氏（署名は *Partner, OSS.Capital*） | ESA-PL Weak について、提出者は [*"loath to go back to the lawyers to fix them"*](rounds/2019-10-license-review-esa-pl-weak-perens-submitter-loath-to-fix-observed.txt#L22-L23)、問題の多くは [*"more harmful to ESA than otherwise. I don't have a really good reason to keep ESA from shooting themselves in the foot, and perhaps OSI doesn't have one either."*](rounds/2019-10-license-review-esa-pl-weak-perens-submitter-loath-to-fix-observed.txt#L23-L25) | 出した側だけが損をする欠陥（B7）・指摘を受けて直すこと |
| 2020-08-31 Rosen 氏（役の署名なし） | 特許を持つ人へ、OWFa 1.0 の [*"irrevocably promise not to assert my Granted Claims against you for your Permitted Uses, subject to the terms and conditions of Section 3.1."*](rounds/2020-08-license-discuss-owfa-rosen-irrevocable-promise-granted-claims-observed.txt#L45-L46) を勧める。氏は、3.1 条の約束は [*"patent reciprocation similar to copyleft as its tradeoff benefit"*](rounds/2020-08-license-discuss-owfa-rosen-irrevocable-promise-granted-claims-observed.txt#L53-L54) を伴うと書く。Granted Claims は [*"only those patent claims that are infringed by the implementation of any portions of the Specification where the Specification describes the functionality causing the infringement in detail"*](rounds/2020-08-license-discuss-owfa-rosen-irrevocable-promise-granted-claims-observed.txt#L61-L64) | 取り消せない特許の約束と、届きを文書の内容に結ぶ限り方（§8.1・§8.4） |
| 2026-08-21 Vidal 氏（opensource.org のアドレス・両 list へ） | [*"The OSI Board has created a Governance Working Group to evaluate how directors are selected and seated. Following an elections pause in early 2026, this study will inform recommendations presented to the full board in September 2026"*](rounds/2026-08-license-discuss-governance-survey-vidal-elections-pause-observed.txt#L32-L35) | 決める側（理事会）の構成が動く時期 |
| 2020-03-18 Phipps 氏（[*"Board Director, The Open Source Initiative"*](rounds/2020-03-license-discuss-moderator-message-phipps-warn-moderate-suspend-observed.txt#L34-L34)） | moderator の告知。参加を萎縮させる行為には [*"will be warned privately and your address will be placed on moderation. If you persist, your access to OSI's resource will be temporarily suspended."*](rounds/2020-03-license-discuss-moderator-message-phipps-warn-moderate-suspend-observed.txt#L25-L26) | moderation の段階（B14 の背景） |

**読み。**
- (1) **対象の広さ（237 番への材料）。** `ACD-1.0.against-2.md` の 237 番は、Mulan OWL が「open culture のライセンス」として不承認になったことを、対象の列挙が近い ACD への不利な記録に数える。Piana 氏の通は、その審査の間の文である。内容のライセンスを承認できない理由を、内容のライセンスであることではなく、ソフトウェアに当てにくいことに置く。但し書きは、広く一般的なもの（特許を除く条が無い場合の CC0）である。ACD-1.4 の §1.3 は、Work の例の先頭に *"source code, object code"* を置く。§8.1 と §8.4 は特許の許諾を与え、特許を除く条を持たない。この通の線の上では、ACD は但し書きの側に近い。
- (2) **B2 と steward。** Kuhn 氏は、2007 年ごろには使われていないライセンスと steward 自身の提出が歓迎されなかったこと、2018 年の頁は steward が出す形へ変わったことを書いた。同じ通は、頁が確立した steward を前提にしているとも書く。ACD の Steward は、初めてライセンスを出す個人である（不利な事実の一覧に在る）。1 か月後の通は、steward が信頼に足るかを、upgrade の条の文脈で問う。ACD-1.4 には or-later の仕組みが無い（`ACD-1.0.against.md` の 11 番）。そのため、後の版で条件を変える力を Steward は持たず、この通が問う種類の信頼は要らない。
- (3) **草案を先に見せること。** Kuhn 氏は、SSPL が草案の段階で OSI の誰にも見せられなかったことを問うた。ACD は、1.0 を 2026-08-26 に `license-discuss` へ出し、以後の草案をリポジトリで公開している。この問いには、記録で答えられる。
- (4) **欠陥と不承認の理由。** Perens 氏は 2018 年に、条の弱さは不承認の理由ではないと書いた。2019 年には、本文に明らかな問題が在ると批判したうえで、その多くは ESA 自身の害のほうが大きいように見え、それを止める十分な理由は自分には無く、OSI にも無いかもしれない（*"perhaps"*）と書いた。ACD の B7（§8.4 の届きの費用は Dedicator が負う）は、出した側の損の型である。同じ通は、提出者が法律家へ戻して直すことを渋ったとも書く。ACD は、指摘を errata に記録して次の版で直す手順を持つ。
- (5) **特許の形。** Rosen 氏が勧めた OWFa 1.0 は、取り消せない約束と、文書が詳しく書いた機能だけに届く請求項の定義を組にする。ACD-1.4 の §8.2 は許諾を *"not terminable by the Dedicator"* とし、§8.4 は届きを Work の内容から生じた特徴に限る。取り消せないことと、届きを文書や作品の内容に結ぶことの 2 点は似ている。条件は違う。OWFa の約束は 3.1 条の条件に服し、Rosen 氏は copyleft に似た特許の互恵を伴うと書くが、ACD の §8.2 は許諾を無条件とし、特許の報復の条を持たない。届きの限り方も、OWFa は文書が機能を詳しく書いていることを求めるが、§8.4 は特徴が内容から一部でも生じていれば足りる。
- (6) **変種と版。** 委員長は、小さな変種を別に承認しないと書いた（§1.593 の Villa 氏 2013 の FAQ と同じ線）。本文に特定の作品の名を書き込んだものは特に、とも書く。ACD の本文は作品の名を持たず、通知の側で名指す（§16.1）。
- (7) **時期。** 2026 年は、理事の選び方が見直されている年である（選挙の停止、9 月の勧告）。ACD を審査する理事会の顔ぶれと選び方は、提出の日までに変わりうる。観測の対象に入れる。

**逆側。**
1. Piana 氏の通に OSI の役の署名は無い。同じ通が W3C の件で [*"falling on deaf ears"*](rounds/2023-08-license-review-mulan-owl-status-piana-content-licences-software-scope-observed.txt#L27-L27) だったと書くのは、この指摘ではなく、第 1 段で賛成した別の論点（特許の許諾を除くライセンスへの反対）についてである。理事会が 1 か月後に採った勧告文の理由は、open culture のライセンスは OSI の扱う範囲の外、であった（237 番）。Piana 氏の線が理事会の理由になったとは言えない。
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

## 1.596 2 通以下の会話にある決める側の通のうち、決定の形でない 2006〜2010 年の帯を読み切った（22 本・23 通）—— 「当事者の名を書いたライセンスは再利用できず、承認は誤りだったと言いうる」（Nelson 氏 2009）と「OSI が法的な適用可能性を確かめられるかは確信が無い」（DiBona 氏 2007）は有利な向き、「増殖を増やす価値が無い」「法律家が書き直すべき」「何もせず棚上げを」（Perens 氏 2009）は不利な向きで、どれも冊に 0 件だった

**方法**: 議題 152 の条件 (f) の帯の 1 つ。`census_decision_statements.py threads` の 3 つ目の出力（`small-decider.json`・2026-12-23・`~/osi-archive-cache`・その出力を足した PR 13210 の後の main の道具）から、`decision_form` が false で会話の始まりが 2006〜2010 年の行を取ると 22 本になる（決める側の通は 23 通・決める側の語は道具の数えで 5,328）。22 本の決める側の通を全部読んだ。ACD に当たる文を持つ 7 本は `add_round.py` で受領文を置き、通が既に rounds/ に在った 2 本はその行を指す。残りは「論点なし」を 1 行ずつ書く。字が冊に無いことは、引いた句を `LICENSES/` の rounds/ の外に grep して確かめた。発言者の役は、通に書かれたものだけを書く（§1.593 と同じ）。

| 日付・誰（通に書かれた役） | 文 | ACD に当たる所 |
|---|---|---|
| 2006-01-26 Rosen 氏（署名は法律事務所・OSI の役の署名なし） | 仕様の利用条件について、特許を持つ者が [*"they are not explicitly granting you a patent license to make, use, sell, have made, offer for sale, or import software"*](rounds/2006-01-license-discuss-sdo-spec-rosen-explicit-patent-grant-observed.txt#L59-L61)。[*"That's another reason why I think the license terms you quoted are sloppy."*](rounds/2006-01-license-discuss-sdo-spec-rosen-explicit-patent-grant-observed.txt#L62-L62) 標準化団体が、写しと二次的著作物の両方について著作権と特許を許諾し、[*"list in their licenses all the rights associated with copyrights and patents"*](rounds/2006-01-license-discuss-sdo-spec-rosen-explicit-patent-grant-observed.txt#L70-L71) という手を取らないかぎり、正確に適合する実装だけを許す権利者もいると仮定せざるをえないかもしれない、とした | 特許の許諾を明示しない条は雑だという向き。ACD は特許の許諾を本文に明示する |
| 2007-09-19 DiBona 氏（署名は *Open Source Programs Manager, Google Inc.*・OSI の役の署名なし） | OSI が確かめるのは、ライセンスが開発者の意図を [*"the licenses that go through license-discuss adequately describe that meaning."*](rounds/2007-09-license-discuss-role-of-osi-dibona-legal-applicability-observed.txt#L51-L52) まで。[*"I'm not sure that OSI can confirm legal applicability anymore than they can confirm whether they are a contract vs a license at a."*](rounds/2007-09-license-discuss-role-of-osi-dibona-legal-applicability-observed.txt#L52-L53) 採用については [*"if you don't trust the creator of the license, why would developer adopt it?"*](rounds/2007-09-license-discuss-role-of-osi-dibona-legal-applicability-observed.txt#L58-L59) | B1（OSI は法的な有効性を保証する場でない、という向き）と B2（作り手を信頼できないライセンスをなぜ採るのか、という反問） |
| 2007-12-12 Prabhakar 氏（*OSI Board Observer / License Discuss Moderator*） | 再編の告知。[*"the license approval process has been dramatically revised"*](rounds/1999-to-2026-license-lists-unread-threads-cited-observed-1of5.txt#L122-L123)、審査は `license-review` へ移り、`license-discuss` は [*"we have redefined the purpose of license-discuss as driving content for the new (albeit rudimentary) Open Source Licensing FAQ"*](rounds/1999-to-2026-license-lists-unread-threads-cited-observed-1of5.txt#L142-L144) | 2 つの list の役割が分かれた日の一次資料（2007-12 の手順の改定・§1.590 が「前後の版は取れない」とした改定の告知） |
| 2009-01-20 Perens 氏（役の署名なし） | [*"IMO nothing submitted recently merits quick action, or indeed any action."*](rounds/2009-01-license-review-recent-submissions-no-action-perens-observed.txt#L21-L21) 1 つは [*"doesn't have sufficient redeeming value to merit increasing license proliferation and may well be considered frivolous."*](rounds/2009-01-license-review-recent-submissions-no-action-perens-observed.txt#L26-L27) フォントのライセンスは [*"The font license needs to be re-done by an attorney who can apply the concept of creation of an aggregate or derivative work to the problem sentence"*](rounds/2009-01-license-review-recent-submissions-no-action-perens-observed.txt#L28-L30)。結論は [*"it would be least harmful for them to take no action regarding these submissions, and table them."*](rounds/2009-01-license-review-recent-submissions-no-action-perens-observed.txt#L33-L35) | 増殖（新しいライセンスに「増やすだけの価値」を求める）と B1（条の字が解釈できないとき、法律家の書き直しを求める）。「何もせず棚上げ」という帰結の型 |
| 2009-02-16 Tiemann 氏（アドレスは opensource.org・役の署名なし） | IPA フォントの審査で、SIL の審査の時の議論として [*"font files in general don't fit the kind of protective rubric established for things like books or software programs."*](rounds/2009-02-license-review-ipa-font-license-observed-1of3.txt#L463-L465) | B15（ソフトウェアでない対象を OSD に当てるときの問い）。通は既に rounds/ に在り、この文は冊に 0 件だった |
| 2009-11-26 Nelson 氏（役の署名なし） | [*"There are a bunch of licenses which are more-or-less reuseless to the community because they name certain parties in the license."*](rounds/2009-11-license-review-blackbox-nelson-named-parties-not-reusable-observed.txt#L23-L24) [*"Arguably it was a mistake to approve them as such."*](rounds/2009-11-license-review-blackbox-nelson-named-parties-not-reusable-observed.txt#L24-L25) [*"Equally arguably, it would be a mistake to approve any more such."*](rounds/2009-11-license-review-blackbox-nelson-named-parties-not-reusable-observed.txt#L26-L27) [*"Please resubmit it in a form which benefits the rest of the community by allowing reuse."*](rounds/2009-11-license-review-blackbox-nelson-named-parties-not-reusable-observed.txt#L27-L28) | 「汎用であること」。§1.592 の 2009-11 の委員会の報告（PostgreSQL・汎用でないので差し戻し）と同じ月の、同じ人の文。ACD は当事者の名を本文に書かない |
| 2010-03-10 Villa 氏（署名は *Mozilla Legal*・OSI の役の署名なし） | MPL の改定の告知。OSI の理事会とは既に連絡を取っていると書いたうえで、取り組む予定の論点の例に挙げたのは [*"making the license more generic, reducing the need for proliferation, working with MPL variants and asking OSI to deprecate the old license once we're done"*](rounds/2010-03-license-discuss-updating-mpl-villa-deprecate-old-observed.txt#L24-L26) | 版の扱い（新しい版が出たら古い版の deprecate を steward が求める）。§1.594 の Rosen 氏 2005-08 と同じ向き |
| 2010-08-07 Nelson 氏（役の署名なし） | 商標の方針は [*"there's no problem putting your trademark policy into a separate license"*](rounds/2010-08-license-discuss-trademark-policy-nelson-separate-document-observed.txt#L36-L37)。[*"Without entering into a contract with you, they have no license to use your trademark other than the usual ways in which you can use a trademark without permission."*](rounds/2010-08-license-discuss-trademark-policy-nelson-separate-document-observed.txt#L47-L50) | 商標を許諾の外に置く形（ACD も商標を許諾の外に置く）は問題にされていない |
| 2010-11-23 Phipps 氏（役の署名なし・Villa 氏の問いへの答え） | 「広く使われている」の測りについて [*"Within any given community, certain licenses are highly important and yet the same licence may be disregarded in other communities."*](rounds/2010-11-license-review-licence-usage-data-phipps-metric-observed.txt#L38-L38) [*"Sheer volume of files licensed isn't a very useful guide"*](rounds/2010-11-license-review-licence-usage-data-phipps-metric-observed.txt#L38-L38) | B2（使用の測り方は 1 つでない） |

**論点なし（読んだ・ACD に当たる文は無い）**: 2006-01-27 Rosen 氏 "Attribution Notices"（Debian の帰属表示の問いと SugarCRM の Exhibit B への言及だけ）／2006-04-22 Coar 氏 "Clarifying the membership initiative"（会員制の案の募集）／2007-07-13 Tiemann 氏 "OSI Board digging out of administrative hole"（理事会が承認の議題まで進めなかったことの詫び・議事録の整理）／2007-08-22 Cooper 氏（編み物の記事への反論）／2007-09-28 Rosen 氏 "Scope of copyright on compliations and derivative works"（17 U.S.C. 103 条の引用・編集著作物と二次的著作物の著作権は足した部分だけに及ぶ）／2007-10-16 Rosen 氏 "AFL source code obligation"（AFL と OSL の 3 条の読み）／2007-10-21 Rosen 氏（IETF の IPR の作業部会への案内）／2007-11-29・2007-12-05 Prabhakar 氏（編集委員と wiki の運営）／2008-02-11 Prabhakar 氏（GPL の執行可能性の話題を list の外へ）／2010-09-07 Villa 氏（MPL 2 の Alpha 2 の告知）／2010-09-27 Rosen 氏（OWF の CLA と OWFa の告知）。2008-06-03 Perens 氏 "Request - University Jaume I License." は §1.593 が読んだ通で、ここでは数えるだけにする。2010-11-23 の Villa 氏の 1 通は問い（使用のデータはどこに在るか）だけである。

**読み。**
- (1) **汎用であること（有利な向き）。** Nelson 氏は、当事者の名を書いたライセンスを承認したのは誤りだったと言いうる、同じものをこれ以上承認するのも誤りだろう、と書いた。§1.592 の委員会の報告（同じ月・PostgreSQL は汎用でないので差し戻し）と合わせると、2009 年の委員会は「他の人がそのまま使える字であること」を承認の前提に置いていた。ACD の本文は Dedicator と You で書かれ、当事者の名を持たない。
- (2) **B1。** 向きは 2 つある。DiBona 氏は、OSI が確かめるのはライセンスが意図を記述しているかまでで、法的な適用可能性まで確かめられるかは確信が無い（*"I'm not sure"*）と書いた。Perens 氏は、条の字が解釈できない提出に、法律家による書き直しを求めた。前者は「法律家のレビューは OSI の要件でない」の側、後者は「字が読めないなら法律家を」の側である。ACD に法律家はいない。
- (3) **増殖。** Perens 氏の「増殖を増やすだけの価値」は、§1.593 の 2000〜2008 年の向きの続きである。帰結として挙げたのは却下でなく「何もしないで棚上げ」だった。
- (4) **版。** Villa 氏は、MPL の改定が終わったら古い版の deprecate を OSI に求めると書いた。steward が版を重ねるとき、古い版をどう扱うかを OSI に求めるのは steward の側である。
- (5) **B2。** Phipps 氏は、file の数は使用の測りとして役に立たないと書き、共同体ごとの重要さを挙げた。DiBona 氏は、作り手を信頼できないライセンスを開発者がなぜ採るのか、と反問した。ACD の使用はこのリポジトリ 1 件で、作り手は無名である。
- (6) **B15。** Tiemann 氏は、フォントの file が書籍やソフトウェアのための枠に合わないという SIL の審査の時の議論を引いた。ソフトウェアでない対象を OSD に当てるときの問いは、2009 年の審査に既に在った。

**逆側。**
1. 通に OSI の役が書かれているのは Prabhakar 氏（Board Observer・list の moderator）だけである。Tiemann 氏は opensource.org のアドレスで書き、Prabhakar 氏の告知は同氏を *our President* と書く。Nelson 氏・Perens 氏・DiBona 氏・Phipps 氏・Rosen 氏・Villa 氏の通に OSI の役の署名は無い。census の決める側の一覧は名前で照らすので、発言の時に決める側だったことはこの一覧から出ない。
2. Nelson 氏の文は *Arguably* と *Equally arguably* で留保している。Sleepycat は SPDX の一覧（licenseListVersion 4103e93）でいまも承認済みで（[Sleepycat の行](rounds/2026-12-22-approved-licences-reasonable-standard-spdx-snapshot.txt#L122-L122)）、当事者の名を持つライセンスが承認から外された記録は読んでいない。「汎用である」ことは ACD に有利だが、それだけで承認の理由にはならない。
3. DiBona 氏の通は、本人が *hugely random* と書く私見で、OSI の方針の文ではない。同じ通の「作り手を信頼できないライセンスは採られない」は ACD に不利な向きである。有利な 1 文だけを引くと選り好みになる。
4. Perens 氏の通は *IMO* を 4 回書き、宛名は *Matt* である。理事会がこの通のとおりに決めたかは、この会話からは出ない。名指された 3 つの提出のその後の帰結は、この帯では読んでいない。
5. Perens 氏の会話は、同じ月に件名を変えて続いた（*"TGPPL, deterring licence proliferation by withholding the stamp of OSD-conformance (was: recent submissions …)"*・5 通）。続きの会話は READ-THREADS に在り、rounds/ に通が在る。この 1 通は「2 通以下の会話」に見えるが、続きを持つ（§1.593 の逆側 8 と同じ形）。
6. Villa 氏は 2010 年には Mozilla の法務として書いている（steward の側）。OSI が古い版の deprecate を求めたのではない。
7. Rosen 氏 2006 は標準の仕様の利用条件についての文で、ライセンスの審査の文ではない。
8. 「論点なし」は、ACD に当たる文が無いという統合の読みである。運営の通（会員制・編集委員・list の再編）は、OSI の手順の歴史としては材料になりうる。

**この節が establish しないこと**: 当事者の名を持たないことが承認の理由になること。OSI が法的な有効性を見ないこと（審査では条の字の解釈が繰り返し問われる）。2009 年の「棚上げ」が今の手順に在ること。この帯の 22 本に、統合が見落とした論点が無いこと。

**反映**: B1 に 2 つの向き（DiBona 氏 2007・OSI が法的な適用可能性を確かめられるかは確信が無い／Perens 氏 2009・字が解釈できないなら法律家の書き直しを）→ ドシエ / 「汎用であること」に Nelson 氏 2009 を §1.592 の PostgreSQL の差し戻しと並べる（`review-rules.md` か EXTERNAL の該当の行・逆側 2 を同じ場所に）→ ドシエ / B2 に Phipps 氏 2010（file の数は測りにならない）→ ドシエ / B15 に Tiemann 氏 2009（フォントは書籍やソフトウェアの枠に合わないという議論）→ ドシエ / `REVISION-PROTOCOL.md` の確定手順 (5) の根拠に Villa 氏 2010（古い版の deprecate は steward が求める）を §1.593 の Villa 氏 2013 と一緒に → 統合 / 2 通以下の会話の読了の表（読了 22 本）→ 機械層 / 本文: なし。

読んだ通（Message-ID）:
- 2006-01-26 `<20060126230540.GA82079@mail26d.sbc-webhosting.com>`
- 2006-01-27 `<20060127133055.GA85573@mail26a.sbc-webhosting.com>`
- 2006-04-22 `<444A4B3D.70500@Golux.Com>`
- 2007-07-13 `<4697AB40.8050706@opensource.org>`
- 2007-08-22 `<709004D8-71C2-4C2C-8525-85216DFD934F@gmail.com>`
- 2007-09-19 `<7d9492d90709190830m5e3edf2i34b4762bfb24979c@mail.gmail.com>`
- 2007-09-28 `<015b01c80200$af7cb3e0$6401a8c0@LROSENTOSHIBA>`
- 2007-10-16 `<02c301c81051$9bca4920$6401a8c0@LROSENTOSHIBA>`
- 2007-10-21 `<049e01c81409$f2e64ea0$6401a8c0@LROSENTOSHIBA>`
- 2007-11-29 `<5F6EEB09-2CFC-484D-90F1-2B061E5D45F0@gmail.com>`
- 2007-12-05 `<41676F30-7229-4EBB-AF4F-83DD29DEAD1A@gmail.com>`
- 2007-12-12 `<D9A557F7-E8E6-49FC-A8E4-DA7283D458D3@gmail.com>`
- 2008-02-11 `<3F2A72FC-5EA1-4CED-9B08-12A24D5807EC@gmail.com>`
- 2010-03-10 `<4B97DA8C.8080708@mozilla.com>`
- 2010-08-07 `<19550.3931.879744.722472@desk.crynwr.com>`
- 2010-09-07 `<4C864564.3070805@mozilla.com>`
- 2010-09-27 `<037001cb5e65$4aae35f0$e00aa1d0$@com>`
- 2008-06-03 `<484500E2.7010301@perens.com>`
- 2009-01-20 `<4976A8FB.8030502@perens.com>`
- 2009-02-16 `<6cca531e0902161756q46349974h9a41eb08cbdffa4@mail.gmail.com>`
- 2009-11-26 `<19214.57563.837872.135290@desk.crynwr.com>`
- 2010-11-23 `<AANLkTi=533XjjftV14mAMQPJkTd4RQaEQ3JbzxZ0rf4X@mail.gmail.com>`
- 2010-11-23 `<8CDCD521-CE2D-4AED-AA8C-012757AD2510@gmail.com>`

## 1.597 2 通以下の会話の 2011〜2017 の帯（決定の形でない 29 本）を読んだ —— Fontana 氏は 2017 年に、第三者の権利の侵害を理由に許諾を失わせる条に懸念を述べ、それでは許諾が *"sort of meaningless"* になると書き、OSD の条を名指さなかった。Villa 氏の同じ年の通には、ドシエが引いていない「起草は法律家の関与か公開の起草で直せる」の文が在る（2026-12-23）

**方法**: 議題 152 の条件 (f) の割り（2 通以下の会話のうち、決定の形でない 130 本を年の帯で分ける）の、2011〜2017 の帯である。`census_decision_statements.py threads` の 3 つ目の出力（`small-decider.json`・2026-12-23 の `~/osi-archive-cache`）から、`decision_form` が false で、始まりが 2011〜2017 年の行を取ると 29 本だった（決める側の語は計 7,318）。道具の `conversations`・`is_decider`・`own_text` で、29 本の全部の通を取り出して通読した（決める側でない通も読んだ）。
- 読了に数えるのは、下の「読んだ通」の Message-ID である。2 通以下の会話は READ-THREADS の一覧にまだ無いので、`record_read.py` は使っていない。
- 「2 通以下」は、件名で分けた会話の数である。29 本のうち 4 本の通は、続きが別の件名の 3 通以上の会話に在り、既に受領文が在った（Villa 氏 2017-01-09・Smith 氏 2017-07-31・Villa 氏 2013-03-05・Perens 氏 2012-02-20）。その 4 本は、在りかを書くだけにした。
- 受領文は、引用する 2 本を `add_round.py` で置いた。

| 文 | 誰が・いつ（役は通の署名に在るものだけ） | ACD への当たり方 |
| :-- | :-- | :-- |
| [*"7b however is the first instance I can recall seeing of a putative open source license attempting to police third-party infringement."*](rounds/2017-04-license-review-esa-pl-fontana-berkus-losing-licence-over-third-party-infringement-observed.txt#L33-L35)・[*"if you can lose your license on the pretext that by exercising the open source license grants you failed to cease some form of third-party infringement, then the open source license grant (and therefore everything the OSD is supposed to guarantee) is sort of meaningless."*](rounds/2017-04-license-review-esa-pl-fontana-berkus-losing-licence-over-third-party-infringement-observed.txt#L44-L48)（ESA-PL の 7 条 b・第三者の権利の侵害を知った利用者は使用をやめよ、という条） | Richard Fontana 氏 2017-04-06（通に役の記載なし） | **B10 の側の有利な材料**。ACD-1.4 の §10.4 は *"No permission granted by this Dedication terminates under it, for any reason."* と書き、条件を 1 つも付けない。利用者が許諾を失う場面が、本文の上に無い |
| [*"I personally see 7b as a violation of the OSD, although it would take some argument about which specific clause it violates (I'm thinking 1, 6 or 9)."*](rounds/2017-04-license-review-esa-pl-fontana-berkus-losing-licence-over-third-party-infringement-observed.txt#L101-L103) | Josh Berkus 氏 2017-04-06（通に役の記載なし） | 同じ向き。ただし、どの条に反するかは「議論が要る」と書いた。反対は、条の特定より先に立っている |
| [*"I am forced to make my software capable of displaying the notice."*](rounds/2017-04-license-review-esa-pl-fontana-berkus-losing-licence-over-third-party-infringement-observed.txt#L67-L67)（ESA-PL の 4.4 条・NOTICE の表示を改変後も保たせる条。改変物が表示に向かないときは、条に従えないか、この文のとおり強いられるかのどちらかになる、という指摘の後ろ半分である。2007 年ごろの badgeware の論議で挙がった問題と同じだと氏は書き、ESA-PL が badgeware のライセンスだと言うのではない、とも断っている） | Fontana 氏 2017-04-06 | **有利**。ACD-1.4 の §10.3 は、帰属や引用の求めを *"a request and not a condition"* と書く。表示を保たせる条を持たない |
| [*"Each of these have at least some fixes available (e.g., could address drafting by requiring professional legal involvement and/or a public drafting process)."*](rounds/2013-06-license-review-nosa-2-0-limbo-observed-9of23.txt#L589-L591)（通は既に受領文に在る。`review-outcomes.md` §1.118 と `against-2.md` は、同じ通の前の 2 文を引き、この文を引いていない） | Luis Villa 氏 2017-01-09（通に役の記載なし。2013-03-05 の自分の通では、ライセンス委員会の新しい chair と書いている） | **B1。有利と不利が 1 文に在る**。不利: 起草の質を直す道として、氏が最初に挙げたのは法律家の関与である。ACD には法律家がいない。有利: 氏はこれを規則でなく仮の案として書き、もう 1 つの道に公開の起草を並べた。ACD の起草の記録（試作・反例・errata・版ごとの差）は、すべて公開のリポジトリに在る |
| [*"There is a patent license for the FOSS work as distributed and its derivative works."*](rounds/2014-05-license-discuss-rosen-how-licenses-treat-patents-five-alternatives-observed.txt#L33-L33)（特許の扱いの 5 つの型の 3 つ目）・[*"Given this wide assortment of alternatives, do you expect OSI to bless any one in particular?"*](rounds/2014-05-license-discuss-rosen-how-licenses-treat-patents-five-alternatives-observed.txt#L61-L61) | Lawrence Rosen 氏 2014-05-04（署名は Rosenlaw & Einschlag） | ACD-1.4 の §8.1 は 3 つ目の型に当たる（*"the Work or anything derived from it"*・侵害が Work に含まれる主題から生じる場合に限る）。氏の問いは、OSI が特許の扱いの型を 1 つに決めていない、という前提で書かれている |
| [*"The issue appears to be whether there is a difference for OSI purposes between licenses that withhold patent rights and those which are silent"*](rounds/2014-05-license-discuss-rosen-how-licenses-treat-patents-five-alternatives-observed.txt#L123-L124) | John Cowan 氏 2014-05-05（決める側の一覧の外） | 文は *"about them."* で終わり、氏はすぐ後に自分の答えを *"My view is that there is not, but others disagree."* と書いた（差は無いという見方で、異論が在ることも認めている）。ACD は、黙るのでも留保するのでもなく、明示の特許の許諾を持つ（ACD-1.4 の §8.1） |

**読み。**
- (1) **条件で許諾を失わせる条への反対は、OSD の条を名指さずに立った。** Fontana 氏は、「OSD のどの条に反するのか」という返しを自分で先に置き、条を挙げずに「許諾が無意味になる」と答えた。Berkus 氏は条の候補を 3 つ挙げたが、どれかを決めていない。ACD は条件も終了も持たないので、同じ形の指摘は当たらない。これは B10 の「条件も終了条項も無い特許の許諾」の側の材料である。
- (2) **同じ読み方は、ACD の不利にも向く。** 決める側は、OSD の条への当てはめより先に、許諾が実質的に保証されるかを問うことがある。ACD への指摘に「OSD のどの条に反するか」と返しても、答えにならない。想定問答は、条への当てはめと、実質の問いへの答えの両方を持つ必要がある。
- (3) **B1。** Villa 氏の文は、起草の質を上げる道を 2 つ並べる: 法律家の関与と、公開の起草である。氏は続けて、どの道も OSI が「OSD に合うライセンスの中に優劣がある」と言うことを要する、と書き、OSI にその意思が見えなければ論じない、とした。法律家の関与は、ここでも規則ではない（提出の要件から外れたのは 2007 年 12 月・`review-rules.md` §1.141）。
- (4) **特許の型。** Rosen 氏の 5 つの型で言えば、ACD-1.4 の §8.1 は「配られた作品とその派生物」の型で、§8.4 がモデルと出力へ伸ばす。伸びの部分は 5 つの型のどれにも無い（B7・B10 の取引の所）。

**逆側。**
1. ESA-PL の 2 通は、提出への指摘であって帰結ではない。7 条 b がその後どう扱われたかは、この 2 通からは分からない（ESA-PL のその後の記録は `review-readings-2.md` §1.248 と、2026 年の再提出の受領文に在る）。
2. Fontana 氏の指摘は、利用者に義務を課して許諾を失わせる条に向けたものである。「条件が無ければ承認される」とは言っていない。ACD の条件の無さは、OSD 5・6 の側では有利でも、B7（特許を持つ採用者の費用）の側では費用になる。
3. Villa 氏の文は、2017 年の 1 人の整理である。いまの頁の基準（2023 年〜）は、明瞭さと、既存のライセンスが埋めていない gap を書いている（§1.591）。氏の「公開の起草」は、MPL 2.0 や GPLv3 のような、外の人が加わる起草を指すと読むのが自然である。ACD の記録は公開だが、外の人の参加は 0 である。公開の記録が在ることを、氏の言う公開の起草と同じだとは書けない。
4. Rosen 氏の問いは修辞で、OSI の方針の記述ではない。2014 年の通であり、氏はこの通で OSI の役を名乗っていない。
5. 29 本の内訳は、表に引いた会話が 3 本（うち 1 本は既に受領文が在った）、既に読まれていた会話が 3 本、論点を見つけなかった会話が 23 本である。「論点が無い」は本文（27cebe）の判じで、別の読み手が拾う点が残りうる。

**この節が establish しないこと**: ESA-PL の 7 条 b が承認の可否を決めたか。いまの委員会が、条件で許諾を失わせる条をどう扱うか。Villa 氏の言う公開の起草に、単独の steward の公開の記録が当たるか。2 通以下の会話の残りの帯（1999〜2005・2006〜2010・2018〜2026）に ACD に当たる論点が無いこと。

**反映**: B10 の有利な材料に Fontana 氏 2017-04-06（条件で許諾を失えるなら許諾は無意味・逆側 2 を同じ行に）→ ドシエ / `review-outcomes.md` §1.118 の Villa 氏の引用に 3 つ目の文（法律家の関与か公開の起草・逆側 3 を同じ場所に）→ ドシエ / 想定問答に「OSD のどの条に反するかと返さない」（読み (2)）→ ドシエ / 2 通以下の会話の読了の置き場 → 機械層（2 本目の PR）/ 本文: なし。

読んだ通（Message-ID）:
- 2011-03-31 Rosen 氏 `<025901cbefd9$ed0b8d10$c722a730$@com>`
- 2011-06-06 Fogel 氏 `<87tyc2wsq4.fsf@kslab.red-bean.com>`
- 2011-08-10 Fogel 氏 `<8762m5clk8.fsf@red-bean.com>`
- 2011-10-31 Fogel 氏 `<87d3ddvg06.fsf@red-bean.com>`
- 2011-11-02 Fogel 氏 `<87aa8fqb5i.fsf@red-bean.com>`
- 2011-12-09 Villa 氏 `<CAFPTOkUE5R_mLzdXwE9MPUuTTUapGMasauoJBvyt2CPCOkpjCA@mail.gmail.com>`
- 2012-02-20 Perens 氏 `<4F429301.8080806@perens.com>`
- 2012-02-27 Fogel 氏 `<8762es67oo.fsf_-_@floss.red-bean.com>`
- 2012-07-10 Perens 氏 `<4FFC7958.4030401@perens.com>`
- 2012-09-06 Perens 氏 `<50491FB9.2040406@perens.com>`
- 2012-09-25 Perens 氏 `<5061F9BE.6000600@perens.com>`
- 2012-12-04 Villa 氏 `<CAFPTOkUcBRqz45oWTvxO9OYk2Eed3ksMt5W9KsGX-VTOK1kxSw@mail.gmail.com>`
- 2013-03-05 Villa 氏 `<CAFPTOkUDCFOnt7sPY_8SCkaJDo=SguxEazDC53+rzdosVO2mRQ@mail.gmail.com>`
- 2013-03-06 Fogel 氏 `<87y5e0uzwa.fsf@kwarm.red-bean.com>`
- 2013-11-15 Rosen 氏 `<03c401cee22f$7d444710$77ccd530$@rosenlaw.com>`
- 2014-04-05 Masson 氏 `<534013E7.6010809@opensource.org>`
- 2014-04-05 Fontana 氏 `<20140405112426.02c18ea1@riley>`
- 2014-05-04 Rosen 氏 `<001901cf6816$a3be7150$eb3b53f0$@rosenlaw.com>`
- 2014-10-20 Masson 氏 `<54454FC5.9060909@opensource.org>`
- 2014-10-20 Rosen 氏 `<02c201cfec95$b486a940$1d93fbc0$@rosenlaw.com>`
- 2015-05-14 Rosen 氏 `<02cc01d08e6b$7988d5c0$6c9a8140$@rosenlaw.com>`
- 2015-09-11 Rosen 氏 `<01a701d0eceb$e50600f0$af1202d0$@rosenlaw.com>`
- 2015-12-03 Rosen 氏 `<08ae01d12e14$87691710$963b4530$@rosenlaw.com>`
- 2015-12-23 Zacchiroli 氏 `<20151223170729.GA28776@upsilon.cc>`
- 2017-01-09 Villa 氏 `<CAFjZtRe2dmNFAFTuPLHKGoNUcQXhqfGveKdnJ08O_X32HZXhhA@mail.gmail.com>`
- 2017-01-10 Villa 氏 `<CAFjZtReyCJSNShNcCYQjnJVZFBo7wcLJBXE-fjTNeMPQVSwMVg@mail.gmail.com>`
- 2017-01-18 Rosen 氏 `<03a401d271ce$de41edb0$9ac5c910$@rosenlaw.com>`
- 2017-02-27 Rosen 氏 `<053e01d29140$4e257da0$ea7078e0$@rosenlaw.com>`
- 2017-04-06 Fontana 氏 `<1491488219.998429.936303288.5CD654C2@webmail.messagingengine.com>`
- 2017-04-06 Berkus 氏 `<0842ef71-bc38-802d-c48e-71c859daa564@postgresql.org>`
- 2017-07-31 Smith 氏 `<2D52F7EE739F8542A700CAB96276B519344E9C68@FMSMSX108.amr.corp.intel.com>`
- 2017-12-13 Masson 氏 `<1513176948.24304.103.camel@opensource.org>`
- 2017-12-13 Masson 氏 `<1513176083.24304.99.camel@opensource.org>`（同じ件名の 2018-02-04 の再送 `<1517771301.13946.62.camel@opensource.org>` も）

既に受領文が在った通（続きが 3 通以上の会話に在る）:
- Villa 氏 2017-01-09 "on OSI review/rejection": `rounds/2013-06-license-review-nosa-2-0-limbo-observed-9of23.txt`（読みは `review-outcomes.md` §1.118。この節は 3 つ目の文を足した）。
- Smith 氏 2017-07-31（Hooyami 1.1）: `rounds/2017-07-license-review-hooyami-smith-what-problem-this-formulation-solves-observed.txt`（読みは `review-readings-11.md` §1.569）。
- Villa 氏 2013-03-05 と Fogel 氏 2013-03-06（CeCILL 2.1 の再開）: `rounds/2013-03-license-review-cecill-2-1-restart-observed.txt`（読みは `review-readings.md` §1.176）。
- Perens 氏 2012-02-20 "estoppel explained": 読みは `review-readings-6.md` §1.466（献呈だけでは禁反言が立たないかもしれない・明示の語を足せば届く法域が増える）。

論点を見つけなかった会話（何の通か）:
- Rosen 氏 2011-03-31 "Why use a CLA?": 寄与の時の約束は寄与に結び、完成した仕様では全体に及ぶ、という OWF の 2 つの合意の説明。ACD-1.6 草案の 2.3 の末の文は、寄与の特許の許諾を、寄与が入った時の素材との組み合わせに限る。同じ向きで、新しい論点は無い。
- Fogel 氏 2011-06-06（Python と PSF のライセンスの名）・2011-10-31（Python のライセンスの改訂の日程）・2011-11-02（FAQ の項への直リンク）・2011-08-10（list の移行）・2012-02-27（list の礼節）。
- Villa 氏 2011-12-09（使われなくなった MPL 系 4 つを「自主的に退いた」一覧へ移すか）・2012-12-04（会員制）・2017-01-10（opensource.org/licenses の「よく使われる」一覧の書き方）。
- Perens 氏 2012-07-10（Wikipedia などの知識と例のコードを使えるか・弁護士ではないと断って答えた）・2012-09-06（本に載せるソフトウェアと GPL）・2012-09-25（Symisc の提出・Sleepycat の本文そのものに著作権が在るかを先に問うべき、と書いた）。
- Rosen 氏 2013-11-15 と 2015-12-03（PLI の講座の案内）・2014-10-20（種子のライセンス）・2015-05-14（Apache の寄与の著作権と NOTICE）・2015-09-11（州の主権免除と著作権・CRCA）・2017-01-18（NOTICE の file の書き方）・2017-02-27（連邦官報の手続き）。
- Masson 氏 2014-04-05（ドイツ語の資料の案内・Fontana 氏が OSLiC を足した）・2014-10-20（種子の問い合わせの転送）・2017-12-13 の 2 通（list の新しいアドレス）。
- Zacchiroli 氏 2015-12-23（古いアーカイブの取り込み・2011-10〜2015-12 の通の URL が変わった）。

## 1.598 2 通以下の会話のうち、決定の形でない 1999〜2005 の帯の 46 本を読んだ（議題 152 (f)・ドシエ）—— 承認された OSL の提出文は、任意の著作物・licensor からの直接の許諾・具現した請求項だけの特許を特徴に挙げていた。語の曖昧さは licensor の危険に（Rosen 氏 2002）、掲示だけで投稿物の権利は移らない（同 2004）、ライセンスの名に個人・会社の名を入れない規則の案（Behlendorf 氏 2005）は、冊に 0 件だった

**問い**: 議題 152 で母数に足した「2 通以下で、決める側が 120 語以上書いた会話」のうち、決定の形でない 1999〜2005 年の帯に、ACD の論点に当たる決める側の文は在るか。

**方法**: 2026-12-23 に `census_decision_statements.py threads` を固定なし（`--pin` なし）で回し、`small-decider.json` の `decision_form` が false で、会話の始まりが 1999〜2005 年の 46 本を取った（採掘の割りの 45 本との差の 1 本は、採掘が決定の形の側で読んだ de-recommendation の会話・機械層）。本文は `read_thread.py --max-words 2500` で 1 本ずつ出して読んだ（出した本文は約 18,500 語）。46 本のうち 2 本は、決める側の人が他人の文を載せた通なので、頭だけを読んだ（2003-05 "Enforcing the DMCA Internationally" は Rosen 氏が転載した記事、2003-06 "FOR APPROVAL: ANONYMOUS.1 License" は Nelson 氏が載せた匿名の提出者の文）。〔2026-12-24 補い（ドシエ）: 頭だけを読んだ 2 本は、同じ日に全文を読んだ。前者は法学生の記事の転載（DMCA と米星の自由貿易協定）、後者は匿名の提出者の説明とライセンスの全文で、どちらにも決める側自身の文は無く、ACD の論点も無かった。読了は 46 本の全部である〕2 本は通が既に `rounds/` に在った（2000-11 の Perens 氏の OSD 7・2004-09 の Nelson 氏の Academic Citing License）。ACD に当たる文を持つ 9 本は、`add_round.py` で受領文を置いた。発言者の役は、通に書かれたものだけを書く。

| 日付・誰（通に書かれた役） | 文 | ACD に当たる所 |
|---|---|---|
| 1999-05-26 Perens 氏（役の署名なし） | [*""public domain" code has had its copyright abandoned, and anyone can treat that code as if they own it"*](rounds/1999-05-license-discuss-perens-public-domain-copyright-abandoned-observed.txt#L39-L40) | 献呈の形（B10）。ライセンスの無いオープンソースの 1 つの類として public domain を挙げた |
| 2002-07-28 Rosen 氏（役の署名なし・OSL 1.0 の提出文） | [*"This license applies to any original work of authorship"*](rounds/2002-07-license-discuss-osl-1-0-submission-rosen-any-work-patent-embodied-observed.txt#L28-L28)（続けて software・documentation・music・art を挙げる） | 主題（B15）。後に承認された OSL（`review-readings-6.md` §1.456）は、提出の時からソフトウェアに限らない対象を特徴に挙げていた |
| 同 | 特許の許諾は [*"only to claims that are embodied in the Original Work"*](rounds/2002-07-license-discuss-osl-1-0-submission-rosen-any-work-patent-embodied-observed.txt#L45-L45) | B7・B10。ACD-1.4 §8.1（*subject matter contained in the Work*）と同じ型の限り。§8.4 はこれより先へ届く |
| 同 | [*"rights come directly from the licensor"*](rounds/2002-07-license-discuss-osl-1-0-submission-rosen-any-work-patent-embodied-observed.txt#L47-L47)。1 年後の OSL 2.0 は [*"have been made sublicenseable"*](rounds/2003-06-license-discuss-osl-2-0-sublicensable-warranty-of-provenance-observed.txt#L31-L31) に替え、理由を [*"necessary licenses from one source"*](rounds/2003-06-license-discuss-osl-2-0-sublicensable-warranty-of-provenance-observed.txt#L33-L33) と書いた（署名は [*"General counsel, Open Source Initiative"*](rounds/2003-06-license-discuss-osl-2-0-sublicensable-warranty-of-provenance-observed.txt#L69-L69)） | 許諾の経路。ACD-1.4 §4.1 は *sublicensable* を持つ。起草者は 1 年で、直接だけの形から sublicense できる形へ移った |
| 同 | [*"This license is copyright by me to prevent others from"*](rounds/2002-07-license-discuss-osl-1-0-submission-rosen-any-work-patent-embodied-observed.txt#L90-L90)（改変して公衆を混乱させないため、と続く） | ACD-1.4 §16.4（改変した本文は同じ名で配れない）と同じ目的 |
| 2002-10-29 Rosen 氏（役の署名なし） | [*"I think the ambiguity of this term should be at the risk of the Licensor"*](rounds/2002-10-license-discuss-rosen-ambiguity-at-risk-of-licensor-observed.txt#L33-L33) | **有利**。ACD-1.4 §15.1（*the reading that grants more to You prevails*）と同じ向き |
| 同 | 「この版か後の版」と読ませるには自分を信じてもらう要がある、[*"I don't deserve that trust."*](rounds/2002-10-license-discuss-rosen-ambiguity-at-risk-of-licensor-observed.txt#L31-L31) | 版の名指し。ACD-1.4 §16.2 は名と版で名指し、「後の版」の語を持たない。**逆側**: 氏は同じ通で、版を名指す字（*"this version of this License"*）へ替える合意が在るかを尋ねたうえで、*"My preference is to retain the current intentional ambiguity for the time being"* と書いた。責任ある組織が OSL を引き受けた後なら、「後の版」の字を信じてよいかもしれない、とも書いている |
| 2003-06-28 Rosen 氏（OSI の general counsel の署名・OSL 2.0） | [*"3. The Warranty (section 7) now includes a more-clearly stated"*](rounds/2003-06-license-discuss-osl-2-0-sublicensable-warranty-of-provenance-observed.txt#L44-L44)（来歴の保証） | **不利な向き**。起草者は、OSL の来歴の保証をより明確に書き、受け手に *"that they are not receiving stolen intellectual property"* と請け合えることを変更点に挙げた（ライセンス一般が保証すべきだとは書いていない）。ACD は来歴を保証しない |
| 2004-04-15 Prabhakar 氏（役の署名なし・*IANAL*） | [*"I think the reason there's few opinions is that it is so darn"*](rounds/2004-04-license-discuss-prabhakar-adaptive-too-complicated-few-opinions-observed.txt#L34-L34)（complicated）。提出者に [*"- which clauses are relevant to OSI certification"*](rounds/2004-04-license-discuss-prabhakar-adaptive-too-complicated-few-opinions-observed.txt#L39-L39)・[*"- which clauses are different from existing OSI licenses"*](rounds/2004-04-license-discuss-prabhakar-adaptive-too-complicated-few-opinions-observed.txt#L40-L40)・[*"- the patent philosophy"*](rounds/2004-04-license-discuss-prabhakar-adaptive-too-complicated-few-opinions-observed.txt#L41-L41) の要約を求めた | 長さ（B3）と沈黙。Adaptive Public License に意見が少ないのは複雑だからだと思う、と氏は書いた（この 1 件についての推測で、提出一般についての文ではない）。求めた 3 つは、いまの頁の gap・compare の項に近い |
| 2004-09-10 Rosen 氏（役の署名なし・法的助言ではないと書く） | サイトの掲示で投稿物を自分の財産にするという条項について [*"Do I think he'll be able to enforce an implied and unexecuted IP assignment"*](rounds/2004-09-license-discuss-rosen-ownership-not-transferred-by-disclosure-observed.txt#L33-L33)（*like that one? No. Well, perhaps only against someone intentionally stupid enough* と続き、求められる対価を予め知りながら渡した者に対してだけは執行できるかもしれない、と留保する）。投稿で非独占の許諾を与えるという掲示には [*"Such a notice is probably not even needed."*](rounds/2004-09-license-discuss-rosen-ownership-not-transferred-by-disclosure-observed.txt#L53-L53) | ACD-1.4 §2.6（寄与は、提出の時に別のことを述べない限り Dedication の下に入る）。掲示だけの**譲渡**は執行できないと見る一方、掲示による**非独占の許諾**は要らないくらいだとした |
| 2004-09-28 Rosen 氏（役の署名なし） | 広い特許の終了の条を外した理由は [*"Because big companies that own patents refused to accept software under such"*](rounds/2004-09-license-discuss-rosen-patent-holders-define-scope-of-risk-observed.txt#L23-L23)。直した条は [*"they can define the scope of the risk to their patent portfolios"*](rounds/2004-09-license-discuss-rosen-patent-holders-define-scope-of-risk-observed.txt#L32-L32) ので受け入れられる | B7。特許を持つ者は、危険の範囲を定められる条を受ける |
| 2004-09-21 Nelson 氏（既に在る受領文） | [*"A journal article is not a derived work."*](rounds/2004-09-license-discuss-academic-citing-license-observed-1of3.txt#L11-L11)、[*"Restrictions on use won't fly."*](rounds/2004-09-license-discuss-academic-citing-license-observed-1of3.txt#L23-L23) | 論文に引用を求める条件の案について、ソフトウェアをただ使って作った図を載せた論文は、そのソフトウェアの部分を含まないので派生物でなく、使用への制限は通らない、とした。ACD は使用に条件を置かない |
| 2005-03-09 Behlendorf 氏（役の署名なし） | OSD の規則の案 [*""The name of the license may not include a the name of an individual,"*](rounds/2005-03-license-discuss-behlendorf-no-names-in-license-name-observed.txt#L26-L26) [*"corporation, or other trademark.""*](rounds/2005-03-license-discuss-behlendorf-no-names-in-license-name-observed.txt#L27-L27)。会社の多くが慣れているのは、おそらく会社そのものを検証する認証で、[*"not an abstract (and intended to be re-used) device like an OS license."*](rounds/2005-03-license-discuss-behlendorf-no-names-in-license-name-observed.txt#L35-L35)（ライセンスのような、抽象的で再利用のための道具の認証ではない）と見た | `submission-reference.md` §4b（提出者だけが使えるものでないこと）。ACD の名は個人・会社・商標の名を持たない |
| 2005-09-29 Rosen 氏（役の署名なし） | Sun は OpenDocument の実装に対して [*"has covenanted not to enforce its patents against implementations of the"*](rounds/2005-09-license-discuss-rosen-sun-covenant-not-to-enforce-observed.txt#L20-L20)。これは [*"royalties or imposing burdens of license execution and restrictions on"*](rounds/2005-09-license-discuss-rosen-sun-covenant-not-to-enforce-observed.txt#L33-L33)（sublicensing）なしに実装を許す道だとした | 不行使の誓約という形。ACD-1.4 §5.1 は *covenants not to assert* を持つ |

**論点を節に立てなかった 35 本**（読んだ。ACD の新しい論点は無かった）:
- リストの運営（8 本）: What may or may not be appropriate for this list（1999-04・Behlendorf 氏は自分を OSI の理事と書き、流量を低く保つよう求めた —— `REVISION-PROTOCOL.md` §3.7 と同じ向き）・administrivia: dns unavailable・spam on license-discuss・OSI announcements list announcement・license-discuss administrivia・Announcing a new email list（増殖委員会の list）・I'd love a change of topic・OT: Governance and responsibility。
- 標準と特許（6 本）: Open Standards: Principles and Practice・Microsoft Office 2003 XML Schemas・A Call to Action in OASIS・No RAND in OASIS・Enforcing the DMCA Internationally（転載）・OSL/AFL version 2.1 submitted for approval（終了の条を、Original Work の侵害の主張に限った —— 同じ月の説明の通は §1.594 が読んだ）。
- 利用者の問いへの答え（12 本）: derivation・Do Corporations Have Ethics?・How hard would it be to change the NASM license・an interesting reversal・University of Illinois/NCSA Open Source License・scalable click-through・Differences between LGPL and SISSL ?・Express and implied warranties in software licenses・discuss: No Warranty License (round 2).・Warranty・Will we be sued?・License question: Open Software License 2.1。
- 組織と手順（9 本）: FOR APPROVAL: ANONYMOUS.1 License（匿名の提出を委員長が載せた）・Dual license review・FS a subset of OS?・y'all are an official committee now.（2005-03・リストを理事でない人を含む OSI の委員会にした）・Drafting law・OSI Board Meetings（2005-08・理事会は月に 1 度）・MySQL and TrollTech dual-license model and asymetry.・de-recomendation of Larry Rosen's licenses/clarify web site（2005-08・Rosen 氏は、前の版も承認されたままだと書いた）・License Proliferation and OSL 3.0 (part 2)（2005-09・Rosen 氏は、OSL 3.0 の語を別の名のライセンスで使ってよいと書いた —— ACD-1.4 §16.4 と同じ向き）。

**読み。**
- (1) **主題（B15）**。承認された OSL は、提出文で「任意の著作物」に当たることを特徴に挙げた。ソフトウェアに限らない対象を名指すことは、2002 年の提出では妨げにならなかった。
- (2) **読み方の規則**。語の曖昧さを licensor の危険に置く、という Rosen 氏の文は、ACD-1.4 §15.1 が条文にしたものと同じ向きである。冊はこの文を持っていなかった。
- (3) **寄与と掲示**。2004 年の Rosen 氏は、掲示だけの譲渡と、掲示による非独占の許諾を分けた。ACD-1.4 §2.6 は提出で Dedication の下に入るとするが、Dedication は許諾だけでなく放棄と約束を含む。許諾の部分は後者に、放棄の部分は前者に近い（我々の読み）。開示の一覧の「掲示でみなす寄与」の行に当たる材料である。
- (4) **特許（B7）**。特許を持つ者が受け取るかは、危険の範囲を定められるかで決まる、と起草者が書いた。ACD は終了の条を持たないので、範囲を決めるのは許諾の届きの字だけである。
- (5) **名（§4b）**。ライセンスの名に個人・会社の名を入れない、という案は、ライセンスを再利用のための道具と見る。ACD の名と本文は、採用者の名を持たない。
- (6) **形**。不行使の誓約を、締結の負担の無い道として歓迎する文が在った。ACD は放棄・許諾・誓約を並べる。

**逆側。**
1. どれも 1999〜2005 年の文で、いまの手順の前である。Rosen 氏の文の多くは、自分のライセンスの提出文か、自分の見方である。委員会の決定ではない。役の署名が在るのは 2003-06 の 1 通だけである。
2. OSL の「任意の著作物」は、提出者が挙げた特徴である。OSI がそれを量って承認した記録は、この帯には無い。B15 の今の論点はモデルとデータで、音楽や美術ではない。
3. Rosen 氏は 1 年で、licensor からの直接の許諾（1.0）を sublicense できる形（2.0）へ替えた。直接だけの形は、起草者自身が不便と見た。ACD-1.4 は §4.1 で両方を持つが、1.5 以降の形はこの節では当てていない。
4. 来歴の保証を licensor が負うべきだ、という文は ACD に不利である。ただし OSL の保証は起草者の選んだ特徴で、承認済みのライセンスの多くは持たず、要件になった記録も無い。
5. 2004-09-10 の文は、法的助言ではないと本人が書いた一般の答えである。非独占の許諾についての「要らないくらい」は、頼まれずに送られた情報を使うことについての文で、権利の放棄を掲示でみなすことには触れていない。(3) の読みは、ACD に有利な半分だけを取れない。
6. Behlendorf 氏の規則は案で、採られていない。同じ会話の返信は、既存の良い名（BSD・GNU・Apache）も名を含むと反対した。
7. Sun の誓約は、標準の実装についての会社の約束である。誓約の形の文書を OSI が承認するかは、この文からは出ない。
8. Perens 氏 1999 の「著作権を放棄した」は、利用者への短い答えで、放棄が法の上で成り立つ法域を限っていない。献呈の形への決める側の後の発言（CC0 の審査・2020 の Unlicense の承認）は別の節に在る。
9. 46 本は、道具が「決める側が 120 語以上」で拾った会話である。それより短い通と、名簿に無い人の通は、この帯の外に在る。2 本は頭だけを読んだ（方法）。

**この節が establish しないこと**: いまの OSI が上のどの文にも従うこと。OSL の承認が「任意の著作物」を理由にしたこと。ACD-1.5 以降の条が、ここで当てた 1.4 の条と同じ効果を持つこと。35 本に、別の読み手が ACD の論点を見つけないこと。

**反映**: B15 の冊に OSL 1.0 の「任意の著作物」（弱い材料・逆側 2 と一緒に）→ ドシエ / `submission-reference.md` §4b の材料に Behlendorf 氏 2005 の名の規則の案（逆側 6 と一緒に）→ ドシエ / B7 に Rosen 氏 2004-09-28（危険の範囲）→ ドシエ（§1.594 の Rosen 氏 2004-03-24 と同じ段に）/ 開示の一覧の「掲示でみなす寄与」の行への注（Rosen 氏 2004-09-10・両側）→ ドシエ（REMAINING-2 の注の節・議題 154）/ `ACD-1.4.clause-reference-2.md` の 15.1 の行に Rosen 氏 2002-10-29 → ドシエ / 2 通以下の会話の読了の表（この帯は 46 本・全部を読み、2 本は頭だけ）→ 機械層 / 本文: なし。

§1.598 でこの文書は終わり、節 1.599 からは `ACD-1.0.review-readings-14.md` に続く（2026-12-23・§1.598 までで 137,069 B になり、続く 4 節（§1.599〜§1.602・61,007 B）を足すと 150,000 B を越えるため、§1.599 から新しい冊に置いた —— readings-11 の時に機械層と決めた目安。readings-14 は 2026-12-23 に開いた。この文書の既存の節は動かしていない。以後は置き換えの訂正だけ）。
