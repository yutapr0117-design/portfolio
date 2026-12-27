---
file: LICENSES/ACD-1.0.board-decisions-2.md
audience: 次のセッションの実装者（一次読者）/ OSI license-review participants / 監査人
last-updated: 2026-12-27
reachable-via: ACD-1.0.board-decisions.md
canonical-ref: LICENSES/ACD-1.0.board-decisions.md (§1〜§8・規律と「この文書が establish しないこと」はそちらに従う) / LICENSES/rounds/2026-09-13-osi-board-meeting-minutes-2025-06-to-2026-06.txt (逐語の一次資料)
---

# OSI 理事会の決定 —— 議事録という一次資料から（2 冊目）—— §9 から

`ACD-1.0.board-decisions.md` が 744 行で advisory（700）を越えたので、2026-11-15 に節の単位で分けた（30 の提案・9b が分けた）。
節番号は続き番号で §9 から始める。§1〜§8 と、規律（決定の文を逐語で引く・有利な事実も同じ規律で書く）と
「この文書が establish しないこと」（§7）は 1 冊目に残してある。ドシエはそれらを「board-decisions.md §N」の形で引いているので、移さない。
新しく読んだ決定はこの file に足す。

## 9. （旧 §4b）次の回（2026-10-23）—— 「今月、承認すべきライセンスは無い」（2026-12-15 に取り込み）

一次資料は `rounds/2026-12-15-osi-board-minutes-2026-10-23-snapshot.txt`（WebFetch の短い逐語の片・全文の写しではない）。議事録の承認は 2026-11-20、頁の掲出は 2026-12-14（統合の 12-15 の日次が見つけた）。

> *"McCoy presents updates from the License Committee. There is no license to approve this month."*

**読み。** §4a の 4 本の却下（2026-09-24）の次の回で、License Committee（McCoy Smith 氏）の報告は「承認すべきライセンスは無い」の 1 文だった。承認・却下の決定、名指しのライセンス、行動規範、AI の項は議事録に無い（取得したエージェントの言）。委任による却下の報告もこの回には無い。

**この節が establish しないこと。** 議事録に載らないことは、審査が動いていないことを意味しない —— ModelGo・OpenMDW の扱いはこの議事録に無い（§0・§4a と同じ規律）。「承認すべきライセンスが無い」は、その月に理事会へ上がった承認の案件が無いということで、license-review の審査の数を言わない。

## 10. （旧 §5）公開 12 回で読める決定（告知メールより多い）

| 日付 | 決定 | 対象 | 記録された理由 |
|---|---|---|---|
| 2025-07-18 | 承認 | WordNet（legacy）/ CDDL1.1（legacy）/ **BSD-3-Clause-Open-MPI（regular）** | — |
| 2025-10-17 | 委任 | BSD-LBNL と部門名だけが異なる申請を契機とした一般化 | 委員会がスタッフと協力して固有名をプレースホルダーに置き換える際、案件ごとの追加の理事会採決を不要とした。新規ライセンスの承認件数には含めない。[議事録](rounds/2026-09-13-osi-board-meeting-minutes-2025-06-to-2026-06.txt#L31) |
| 2025-11-21 | 否決 | AFN License | *"does not comply with the OSD"* |
| 2025-12-19 | 不承認を勧告、理事会が採択（集計上は否決） | Orivex Syscall License | [議事録](rounds/2026-09-13-osi-board-meeting-minutes-2025-06-to-2026-06.txt#L41)で委員会が挙げた理由は **3 つ**: *"multiple drafting problems"* / *"Submitter has not responded to legal feedback"* / *"did not supply full information for the review request"* |
| 2025-12-19 | 取り下げ | NIST Software License（Legacy）/ **Irrevocable MIT License** | 委員会による withdraw |
| 2026-02-20 | 否決 | IDCIYMI-1.0 / **Project Tick GPL** | 前者は全てのバリエーションで OSD 適合が成り立つわけではないため。後者: [*"ambiguities in drafting make it impossible to determine whether or not it complies with the OSD"*](rounds/2026-09-13-osi-board-meeting-minutes-2025-06-to-2026-06.txt#L51) |
| 2026-02-20 | 承認 | NIST Software License（Legacy）| 同名のライセンスについて、12 月に委員会による取り下げ、1 月に議論継続、2 月に legacy 承認を記録。同一版の再提出の有無は確定できない（§2b）。 |
| 2026-04-17 | 承認 | Curl License（legacy）| 理事会が legacy 承認を採決。 |
| 2026-04-17 | 委員会勧告 | FARCL-1.0 | 配布上の問題を直して 2 か月のコメント期間を再開するよう勧告。同日の承認動議は Curl が対象。[議事録](rounds/2026-09-13-osi-board-meeting-minutes-2025-06-to-2026-06.txt#L61) 〔2026-12-22 補い（採掘）: 2026-05-22 に否決された *Free Archive License 1.0* はこの FARCL-1.0 である（提出の通 [*"I am submitting the Free Archive License (FARCL-1.0) for official approval."*](rounds/2026-02-license-review-farcl-submission-free-archive-license-observed.txt#L19-L19)）。次の行を見よ〕 |
| 2026-05-22 | 否決 | Free Archive License 1.0 / Open Source Copyleft License 1.0 / Dolby ATMOS/Vision FOSS 1.0 / **Modified 0BSD Standard License (Maintenance Required)** | — 〔2026-12-22 補い（採掘）: 1 つ目の *Free Archive License 1.0* は、前の行の FARCL-1.0 と同じ提出である（`review-readings-11.md` §1.576）〕 |
| 2026-06-29 | 承認 | CNRI-Python-GPL-Compatible / Python-2.0.1 | [議事録](rounds/2026-09-13-osi-board-meeting-minutes-2025-06-to-2026-06.txt#L66)では両件の採決を後日に回した。6 月の[議事録](rounds/2026-09-13-osi-board-meeting-minutes-2025-06-to-2026-06.txt#L71)では個別の動議を採択し、どちらも Legacy として承認して旧版を置き換えた。 |
| 2026-06-29 | 否決 | **キリル文字表記の露語ライセンス**（名称の逐語は `rounds/` の議事録にある ——**分析側にキリル文字を書き写さない**: Check 450 が日本語文への別スクリプト混入を BLOCKING で止めており、**逐語は無改変保存の側に置き、分析側は記述で指す**のが本ドシエの分け方である）| *ISC の翻訳であり、ISC は既に承認済み* |
| 2026-06-29 | **方針** | — | *"the board will not approve **translations** for approved licenses"* |

**承認 7・否決 9・取り下げ 2（公開 12 回の範囲）。** §1.68 の告知ベースの数（承認 4・否決 8・
期間はより長い 33 か月）より**多い** ——**告知メールは決定の部分集合である。**
**承認の内訳は 2025 年 7 月に 3 件、2026 年 2 月に 1 件、4 月に 1 件、6 月に 2 件。うち 6 件が legacy、regular は BSD-3-Clause-Open-MPI 1 件である。**
**この 12 回の中では、承認はいずれも既存テキストである。** **2026-12-27 訂正**: 旧文は「§1.68 の『承認はいずれも既存テキスト』は、より良い資料でも崩れない」と書いていた。
12 回は 2025-07 から始まるので、§1.68 の窓（2024-01 から）の全部は確かめられない。その窓の 2024-01 に、新しく起草された Blue Oak Model License 1.0.0 が承認されている
（`review-corpus.md` §1.69 の訂正）。
