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
