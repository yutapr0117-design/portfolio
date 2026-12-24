---
file: LICENSES/READ-THREADS-LOG.md
audience: 次のセッションの実装者（一次読者）/ 監査人
last-updated: 2026-12-24
canonical-ref: LICENSES/READ-THREADS.txt (読んだ件名の一覧・census の唯一の「読んだ」の源) / LICENSES/AS-OF.md (「未読スレッドの残り」の件数と直近の 1 件)
---

# 未読スレッドの読了の記録 —— どのスレッドを読み、どの節へ運んだか

**`AS-OF.md` の「未読スレッドの残り」のセルから 2026-11-15 に移した 65 件で、本文は移す前と 1 字も変えていない**
（移した時点でセルは 32,534 バイトあり、`AS-OF.md` を byte 予算の advisory 130,000 より上に置いていた・
`docs/architecture/file-size-budget.md` の BYTE-BUDGET-DATA）。**移したのは区切りだけ** —— セルの中では
「。」の後に次の日付が続いていたのを、1 件 1 項目にした。並びも移す前のまま（新しい読了が上）。

**なぜ消さずに移したか**: 節の側に読んだスレッドの件名を持たないものがある（移した日に照合して、件名と節の
組 49 のうち 26 が節の本文に件名を持たなかった）。このセルが件名から節を引く唯一の対応表だった。

**新しく読んだら**: この一覧の先頭に 1 件を足し、`AS-OF.md` のセルの「直近の 1 件」と件数を入れ替える。
件名は同じ commit で `READ-THREADS.txt` にも足す（census が「読んだ」と数えるのはそちらだけ）。

## 2026-12-24 の読了（新しいものが上）

- 2026-12-24 に 2 通以下の会話 45 本（議題 152・`SMALL-THREAD-CANDIDATES.txt`）を §1.598 へ: "What may or may not be appropriate for this list"（1999-04-15）・"New to open source - Building a product"（1999-05-26）・"derivation"（1999-07-27）・"Do Corporations Have Ethics?"（1999-08-30）・"How hard would it be to change the NASM license"（2000-09-05）・"The OSD section 7 and the PHP/Zend licenses"（2000-11-02）・"administrivia: dns unavailable"（2001-01-20）・"spam on license-discuss"（2001-05-09）・"an interesting reversal"（2001-09-25）・"OSI announcements list announcement"（2001-11-04）・"University of Illinois/NCSA Open Source License"（2002-03-25）・"Open Standards: Principles and Practice"（2002-04-30）・"Open Software License version 1.0"（2002-07-28）・"scalable click-through"（2002-08-05）・"Differences between LGPL and SISSL ?"（2002-08-22）・"OSL Version"（2002-10-30）・"Express and implied warranties in software licenses"（2002-11-06）・"discuss: No Warranty License (round 2)."（2003-03-09）・"Warranty"（2003-04-08）・"Enforcing the DMCA Internationally"（2003-05-21）・"FOR APPROVAL: ANONYMOUS.1 License"（2003-06-03）・"Open Software License (OSL) version 2.0"（2003-06-28）・"Microsoft Office 2003 XML Schemas"（2003-11-26）・"Will we be sued?"（2003-12-29）・"OSL/AFL version 2.1 submitted for approval"（2004-03-24）・"Adaptive Public License Re: License Committee Report v2"（2004-04-15）・"license-discuss administrivia"（2004-07-11）・"Your Opinion Requested"（2004-09-10）・"new license "Academic Citing License""（2004-09-21）・"AFL termination for patent action mutuality"（2004-09-28）・"License question: Open Software License 2.1 - obligation to provide source"（2004-11-05）・"Dual license review"（2004-12-01）・"FS a subset of OS?"（2004-12-21）・"A Call to Action in OASIS"（2005-02-22）・"y'all are an official committee now."（2005-03-08）・"new OSD rule proposal: no trademarked names"（2005-03-09）・"Drafting law"（2005-03-11）・"MySQL and TrollTech dual-license model and asymetry."（2005-04-12）・"No RAND in OASIS"（2005-04-15）・"Announcing a new email list for discussion of/by/for the license-proliferation committee"（2005-07-20）・"OSI Board Meetings"（2005-08-16）・"I'd love a change of topic"（2005-08-22）・"License Proliferation and OSL 3.0 (part 2)"（2005-09-03）・"OT: Governance and responsibility"（2005-09-26）・"Sun's Covenenant in OASIS"（2005-09-29）

- 2026-12-24 に 2 通以下の会話 28 本（議題 152・`SMALL-THREAD-CANDIDATES.txt`）を §1.597 へ: "Why use a CLA?"（2011-03-31）・"Naming of the Python vs PSF licenses."（2011-06-06）・"OSI license@ lists upgrade this Friday (addresses not changing)."（2011-08-10）・"Python licensing changes: status inquiry & OSI schedule."（2011-10-31）・"All OSI FAQ items are now directly targetable."（2011-11-02）・"estoppel explained"（2012-02-20）・"Keep it civil, folks (and I'll try to make this mail civil)."（2012-02-27）・"Is it possible to use code or knowledge from Manuals/Wiki/Blog/Resonal pages?"（2012-07-10）・"licenses and software in books"（2012-09-06）・"Request for Approval: Symisc Public License (SPL)"（2012-09-25）・"membership [OT]"（2012-12-04）・"Revisiting: CeCILL license V2.1 for Approval"（2013-03-05）・"PLI Open Source and Free Software 2013 -- SF/web on December 11"（2013-11-15）・"Contact to a german site"（2014-04-05）・"How licenses treat patents"（2014-05-04）・"OS license for seeds (!)"（2014-10-20）・"3rd Party License policy, the board, and the term "FREE""（2015-05-14）・"An aside about CRCA and open source licenses"（2015-09-11）・"PLI Open Source and Free Software 2015 on 12/16"（2015-12-03）・"old list archives imported"（2015-12-23）・"on OSI review/rejection"（2017-01-09）・"list currently on opensource.org/licenses"（2017-01-10）・"More information about NOTICE files"（2017-01-18）・"The Federal Register Process"（2017-02-27）・"ESA-PL: two issues"（2017-04-06）・"Hooyami License Version 1.1 for Approval"（2017-07-29）・"OSI's License-Discuss Mailing List"（2017-12-13）・"license-review Mailing List"（2017-12-13）

- 2026-12-24 に 2 通以下の会話 21 本（議題 152・`SMALL-THREAD-CANDIDATES.txt`）を `ACD-1.0.review-readings-13.md` §1.596 へ: "License for the Service Data Objects JavaDoc and Interface Definition files"（2006-01-26）・"Attribution Notices"（2006-01-27）・"Clarifying the membership initiative"（2006-04-22）・"OSI Board digging out of administrative hole..."（2007-07-13）・"(OT) - what does Ashlee Vance have against knitting in public?"（2007-08-22）・"A totally random post about the role of the OSI"（2007-09-19）・"Scope of copyright on compliations and derivative works"（2007-09-28）・"AFL source code obligation"（2007-10-16）・"A priori IPR choices for IETF specifications"（2007-10-21）・"Editorial Board, Take 2"（2007-11-29）・"CMS: Take 3: Editors and Trackers"（2007-12-05）・"Welcome to the *new* License Discuss"（2007-12-12）・"OT - enough! Re: encforceability of the GPL"（2008-02-11）・"recent submissions merit no action"（2009-01-20）・"IPA Font license"（2009-02-16）・"Summarizing discussion for "BlackBox Component Builder Open Source License""（2009-11-26）・"updating the MPL"（2010-03-10）・"Trademark policies and licenses"（2010-07-20）・"MPL 2 Alpha 2 released- OSI compatibility feedback wanted"（2010-09-07）・"Introducing OWFa and CLA 1.0"（2010-09-27）・"data on license usage"（2010-11-23）

- 2026-12-24 に 2 通以下の会話 9 本（議題 152・`SMALL-THREAD-CANDIDATES.txt`）を review-readings-13.md §1.593 へ: "List of Open Source Licenses"（2000-08-09）・"License Reviews"（2000-11-29）・"Public Access to Science Act (Sabo Bill, H.R. 2613)"（2003-09-02）・"license proliferation committee charter"（2005-04-18）・"Last reminder: volunteers to help with the OSI license-proliferation committee"（2005-06-09）・"Request - University Jaume I License."（2008-06-03）・"The History of Badgeware Licensing & OSI"（2016-06-24）・"Request for License Retirement: CPAL 1.0"（2019-08-22）・"Creation of License List Working Group"（2020-07-04）

- 2026-12-24 に 2 通以下の会話 19 本（議題 152・`SMALL-THREAD-CANDIDATES.txt`）を review-readings-13.md §1.594 へ: "Anti-spam filter on the mailing list"（2001-11-07）・"Use Restrictions and UCITA"（2002-08-08）・"Discussion of OSL/AFL version 2.1 section 10"（2004-03-24）・"Lisp Lesser GNU Public License (LLGPL)"（2004-10-11）・"Reusable Licenses Re: Three new proposed OSD terms"（2005-03-03）・"de-recomendation of Larry Rosen's licenses/clarify web site"（2005-08-15）・"License Proliferation and OSL 3.0"（2005-09-02）・"Certification"（2005-09-06）・"Using AFL/OSL for open source and commercial software contributions/distributions"（2006-10-18）・"OSI board meeting 6/6"（2007-05-30）・"AFL 3.0"（2007-09-19）・"Welcome to new OSI Editors!"（2007-12-03）・"expansion of compatibility clause"（2010-12-06）・"Mozilla Public License 2.0, Release Candidate 2."（2011-11-16）・"Conservancy & FSF announce copyleft.org"（2014-11-07）・"Contemplating the licensing issues of server applications"（2019-02-17）・"OSI License Review Summary:"（2019-12-02）・"October 2019 License Discuss Summary"（2019-12-02）・"Mailing List Conduct Reminder"（2023-11-01）

- 2026-12-24 に 2 通以下の会話 10 本（議題 152・`SMALL-THREAD-CANDIDATES.txt`）を review-readings-13.md §1.592 へ: "License Committee Report v2"（2004-04-14）・"License Committee Report for May 2004"（2005-05-05）・"License Committee Report for December 2005"（2005-12-08）・"License Committee Report for July 2006"（2006-07-11）・"License Committee Report for December 2006"（2006-12-04）・"License Committee Report for October 2007"（2007-10-10）・"License Committee Report for March 2009"（2009-03-04）・"License Committee Report for November 2009"（2009-11-11）・"License Committee Report, March 2017"（2017-03-29）・"License Committee Report - July 2017"（2017-07-09）

- 2026-12-24 に 2 通以下の会話 10 本（議題 152・`SMALL-THREAD-CANDIDATES.txt`）を review-readings-13.md §1.593（通が既に rounds/ に在った 10 本・決める側の通を読んだ） へ: "Derivative Works of OSL 3.0 and AFL 3.0 [Section 16]"（2005-09-12）・"For Approval: OSL 3.0 and AFL 3.0"（2005-09-13）・"OSI license approval is not the place for copyleft experimentation"（2018-11-13）・"The Scope of the OSD"（2019-05-13）・"December 2019 License-Review Summary"（2020-04-28）・"GDPR compliance through software license terms?"（2020-12-15）・"Request - For Approval - Ritchey Permissive License v11"（2021-06-22）・"Review: Zeppelin Public License"（2024-02-25）・"Blue OakModel License and the license reinvention dilemma"（2024-03-15）・"Request for approval of the updated W3C Software license"（2024-08-12）

- 2026-12-24 に 2 通以下の会話 35 本（議題 152・`SMALL-THREAD-CANDIDATES.txt`）を review-readings-13.md §1.595 へ: "ESA-PL Strong 2.3"（2018-03-02）・"Resubmission of the European Space Agency Public Licenses (ESA-PL) for approval"（2018-03-02）・"AGPL historical approval discussions, license-steward-only submissions & OSI review of license drafts before submission."（2018-10-17）・"Procedural: how to movin threads to license-discuss"（2018-10-19）・"AGPL "loopholes""（2018-11-09）・"upgrade clauses & mandatory relicensing"（2018-11-22）・"Open Sourcing a SW with the GUI based on proprietary libraries"（2019-05-09）・"Discourse email"（2019-06-10）・"How global do licenses have to be?"（2019-07-02）・"Fair Use"（2019-08-23）・"ESA Permissive PL 2.3"（2019-10-29）・"ESA-PL Weak 2.3"（2019-10-29）・"The Meaninglessness of FRAND"（2019-12-05）・"Nov. 2019 License-Discuss & License-Review Summaries"（2019-12-18）・"GDPR/CCPA and CAL"（2020-02-16）・"A wild co-founder appears"（2020-02-24）・"Request from OSI GM"（2020-02-25）・"Member conduct"（2020-02-27）・"Moderator Message"（2020-03-18）・"December 2019 License-Discuss Summary"（2020-04-28）・"The value of open source"（2020-07-09）・"FRAND and licensing patents under OWFa 1.0"（2020-08-31）・"FRAND in telecommunications"（2020-08-31）・"License Review Submission"（2020-09-06）・"Legal use of software"（2021-02-27）・"Reply to Issue 7"（2022-03-23）・"License-review Digest, Vol 108, Issue 8"（2022-03-24）・"Governing law"（2023-01-18）・"***_SPAM_*** Re: A request for checking the review status of Mulan OWLs v1"（2023-08-17）・"License-review Digest, Vol 137, Issue 7"（2025-02-12）・"OSAID requires the training data"（2025-02-14）・"ModelGo Zero License, Version 2.0"（2025-12-05）・"OTPL (OPEN TOM PUBLIC LICENSE) v1.0"（2026-04-30）・"License Submission: Milenium License 1.1"（2026-05-06）・"OSI Governance Survey"（2026-08-21）

## 2026-12-22 の読了（新しいものが上）

- 2026-12-22 に "February 2020 License-Review Summary"（`license-review` 2020-06・7 通）を `review-readings-10.md` §1.567 へ（census の URL の盲点で候補の外だった・CAL の要約と委員会の勧告の「本文に根拠が無い懸念は審査に関わらない」、Fontana 氏の 1 通）

- 2026-12-22 に "Is inherited class a derivative work?"（`license-discuss` 2001-10）を `review-readings-10.md` §1.568 へ（census の URL の盲点で候補の外だった・継承と派生物・条件を課さない ACD には論点なし）

- 2026-12-22 に "copyrightable APIs?"（`license-discuss` 2001-04）を `review-readings-10.md` §1.568 へ（census の URL の盲点で候補の外だった・API の著作権・ACD の論点なし）

- 2026-12-22 に "namespace protection compatible with the OSD?"（`license-discuss` 2001-04）を `review-readings-10.md` §1.568 へ（census の URL の盲点で候補の外だった・Behlendorf 氏と Rosen 氏の通に ACD の論点なし）

- 2026-12-20 に "Request for approval: PMP-SBsSL 1.1"（`license-review` 2026-12-19・1 通・Sado 氏・2026-12-20 03:37 UTC の日次の取得で増えた）を `review-readings-10.md` §1.561 へ（寄せ集めの読み・ACD-1.4 の逐語の借用。読了の 3 列目は 2026-12-21 に採掘が進めた）

## 2026-12-20 の読了（新しいものが上）

- 2026-12-19 に "Request for approval: PMP-SBsSL 1.1"（`license-review` 2026-12-18・2 通・2026-12-19 00:56 UTC の日次の取得で増えた）を `review-readings-10.md` §1.559 へ（Chestek 氏の OSD 2 の物差しへの反対と特許の類比、Sado 氏の人格権の放棄と不行使・particular uses）

## 2026-12-19 の読了（新しいものが上）

- 2026-12-18 に PMP-SBsSL 1.1 の審査の続き（`license-review` 2026-12-17・7 通）を `review-readings-10.md` §1.557 へ（委員長の OSD 2 の物差しと ACD-1.4 の 4 か所の語）

## 2026-12-18 の読了（新しいものが上）

- 2026-12-16 に "Request for approval: PMP-SBsSL 1.1"（`license-review` 2026-12-15・7 通・2026-12-16 02:13 UTC の日次の取得で候補に入った）を `review-readings-9.md` §1.543 へ（人格権は放棄できない・事業体名・specificity・CC-0 との比べ）

## 2026-12-16 の読了（新しいものが上）

- 2026-12-10 に "License submission: AIDL-1.0 (AI-Assisted Development License), Version 1.0"（`license-review` 2026-12-09）の Carlo Piana 氏の 1 通（スレッドを閉じ提出者を moderation に）を `review-readings-9.md` §1.541 で読み、READ-THREADS の 3 列目を 2026-12-09T06:27Z へ進めた（同じ節で 2026-12-09 の行動規範の改定も読んだ）

## 2026-12-10 の読了（新しいものが上）

- 2026-12-09 に "License submission: AIDL-1.0 (AI-Assisted Development License), Version 1.0"（`license-review` 2026-12-07〜08）の 5 通（提出者の AI の開示と謝罪・Fleming 氏・Duman 氏・決める側の Chestek 氏）を `review-readings-9.md` §1.540 で読み、READ-THREADS の 3 列目を 2026-12-08T17:50Z へ進めた

## 2026-12-09 の読了（新しいものが上）

- 2026-12-07 に "Comments on Apertus LLM Acceptable Use Policy"（`license-discuss` 2026-12-02〜03）の 5 通目（Roland Turner 氏 2026-12-03 04:04 UTC）を `review-readings-9.md` §1.538 で読み、READ-THREADS の 3 列目を 2026-12-03T04:04Z へ進めた（§1.522 は 12-03 01:40 UTC の取得で 4 通・backfill は 00:15Z で埋めていた）

## 2026-12-08 の読了（新しいものが上）

- 2026-12-08 に "License submission: AIDL-1.0 (AI-Assisted Development License), Version 1.0"（`license-review` 2026-12-06〜07・提出と Fleming 氏・McCoy Smith 氏の 3 通）を `review-readings-9.md` §1.539 で読んだ（AI が書いた提出への反応・出自を偽るな・審査の場を法の編集者と思うな・学習に別の許しが要る法の根拠）（候補は 861 → 862・読んだ候補外の会話を母数に入れた）

- 2026-12-07 に "Comments on Apertus LLM Acceptable Use Policy"（`license-discuss` 2026-12-02〜03）の 5 通目（Roland Turner 氏 2026-12-03 04:04 UTC）を `review-readings-9.md` §1.538 で読み、READ-THREADS の 3 列目を 2026-12-03T04:04Z へ進めた（§1.522 は 12-03 01:40 UTC の取得で 4 通・backfill は 00:15Z で埋めていた）

## 2026-12-07 の読了（新しいものが上）

- 2026-12-03 に Submission: Python-2.0.1（`license-review` 2026-03〜05・4 通）を `review-readings-8.md` §1.518 へ（委員長 Smith 氏 2026-05-14「前に承認された版との違いと、なぜ変えたか」・ブロックを入れ替えるだけの diff では足りない = 議題 62）

## 2026-12-04 の読了（新しいものが上）

- 2026-12-04 に 2026-12-04 00:33 UTC の取得で license-discuss 2026-12 に足された 1 通（Roland Turner 氏 2026-12-03・"Comments on Apertus LLM Acceptable Use Policy" の続き・決める側ではない）を読んだ。参照で取り込んだ条項を後から変えられるなら取り込む側は OSD 適合と言えない、という論点は `review-corpus.md` R2（Chestek 氏 2025-02）と `ACD-1.4-UNIQUE-READING.md` の §15.5 の行が既に持つので節は立てない。候補は 861 → 861・今回の census による再集計

## 2026-12-03 の読了（新しいものが上）

- 2026-12-03 に Python-2.0.1 and CNRI-Python-GPL-Compatible（`license-discuss` 2026-03・8 通）を `review-readings-8.md` §1.518 へ（委員長 Smith 氏の「superseded / 自発的な引退」・Chestek 氏の「OSI は提出があって初めて動く」・Berkus 氏の click-wrap の疑問）

- 2026-12-03 に Legacy license suggestion: WordNet（`license-review` 2025-04〜07・9 通）を `review-readings-8.md` §1.520 へ（Smith 氏の「legacy の承認は新しいライセンスより緩い」・「内部の利用への義務は Freedom Zero に反する」）

- 2026-12-03 に CDDL 1.1（`license-review` 2024-07〜09・7 通）を `review-readings-8.md` §1.520 へ（委員長 Chestek 氏の「承認が今要る事情があるか」・「正式に提出を」= B2）

- 2026-12-03 に Question Mulan Permissive Software License（`license-discuss` 2023-12・4 通）を `review-readings-8.md` §1.519 へ（承認した本文と管理者の同じ v2 の本文の食い違い・Maffulli 氏が頁を提出された本文に戻した = §16.4 と凍結が防ぐ型）

- 2026-12-03 に License pages cleanup project underway（`license-discuss` 2023-03〜04・10 通）を全文で読んだ —— 承認済みの一覧の頁と 2007 年より前の承認の記録の探索で新しい論点なし（§1.520 の末尾に記録）

- 2026-12-03 に Google v. Oracle（`license-discuss` 2021-04・6 通）を全文で読んだ —— 判決の紹介と事実の確認で新しい論点なし（§1.520 の末尾に記録）

- 2026-12-03 に OSI definition（`license-discuss` 2021-01・35 通）を全文で読んだ —— 法人を締め出すライセンスは OSD 5 に反するという既存の読みの確認で新しい論点なし（`review-readings-8.md` §1.520 の末尾に記録）

- 2026-12-03 に CERN OHL v2（S / W / P）の承認の会話（`license-review` 2020-07）を全文で読んだ —— 新しい論点なし（PR 5141 で候補に戻った会話）

- 2026-12-03 に The pro se license constructor（`license-discuss` 2019-03・9 通）を `review-readings-8.md` §1.520 へ（委員長 Chestek 氏の「提出者に PEP を持たせては」・Villa 氏の「pro se の要約は pro se のライセンスと同じ扱い」= B1 の不利な面）

- 2026-12-03 に License Ragnarök（`license-discuss` 2018-10）を全文で読んだ —— 新しい論点なし（機械層の census の件名の MIME 復号（PR 5141）で候補に戻った会話）

- 2026-12-03 に "Comments on Apertus LLM Acceptable Use Policy"（`license-discuss` 2026-12-02〜03・Maffulli 氏の起こし・Fontana 氏 2 通・Woolley 氏の 4 通）を `review-readings-8.md` §1.517 へ（広い補償の義務は open source の原則と緊張し衝突しうる・AUP という名で置くのは妙 = Fontana 氏の個人の傾き / ACD §5.2(b) は AUP による付随の義務を Dedicator に禁じ、§10.1 は受け手に義務を課さない・1.4 に indemn は 0 語 / Maffulli 氏は OSD に反する点を見ない）（候補は 849 → 850・読んだので母数に入った）

- 2026-12-03 に "was about Server-Side license but is about copyleft...."（`license-discuss` 2018-11-08・Rosen 氏・Cowan 氏の 4 通・SSPL の議論から copyleft と結合の範囲へ移ったもの）を全文で読んだ —— 新しい論点なし（決める側の文なし・ACD は copyleft の範囲を持たない）。2026-12-01 に機械層が PR 5411 を直して採り、件名の "was …" を旧件名の印と読む規則を絞ったので候補に戻った会話

- 2026-12-01 に "FL-Copyleft License v1.0 - lightweight copyleft proposal"（`license-discuss` 2026-11-28〜30・提案と Piana 氏（理事・個人の資格と明記）・Landley 氏の 3 通）を `review-readings-8.md` §1.515 へ（提出の前に FOSS ライセンスの専門家の法的レビューを・法的に健全に使える状態のライセンスだけを受け入れる = B1 の最も新しい勧め / 名前の制限はライセンスの条件にせず許諾に含まないと言う = §5.1・§11.1 の形 / 派生物が何かは起草者が決められない = ACD には当たらない）

## 2026-12-01 の読了（新しいものが上）

- 2026-11-23 に "Please help me out"（`license-discuss` 1999-04・Perens 氏の「なぜ別のライセンスが要るのか・法律家に相談せよ」）ほか、census の決める側の照合を直して候補に入った 17 本をすべて全文で読み、`review-readings-6.md` §1.464 へ（新しい論点なし・B1・B3・B10 を重くする。照合の漏れで見えていなかった unquoted-decider の 43 通も読み、Berkus 氏 2017 の承認の基準 4 つと「確かな利用者の無いライセンスは承認したくない」を置いた）

## 2026-11-23 の読了（新しいものが上）

- 2026-11-23 に census の決める側の照合を直した —— 表示名が小文字・アドレスだけ・MIME 符号化の決める側の通（全 508 か月で約 224 通・Perens 氏 122・Berkus 氏 72・Rosen 氏・Piana 氏ほか）が照合から落ちていた（d7 の実測）。アドレスでも照らし MIME の表示名を解くと候補が 19 本増え、うち 2 本は読了の記録に在り、17 本は読んでいない。**11-16 の「0 本」は、この漏れのぶん狭い範囲の 0 だった**（11-16 の Jagielski 氏らの追加と同じ型）。一覧の見出しに census の定義の指紋を書き、定義を変えて一覧を作り直さない形を Check 498 (h2) が止める。11-16 の直近の 1 件: 2026-11-16 に "Subscription/Service Fees - OSD Intent"（`license-discuss` 2001-03・41 通・決める側の通と Taylor 氏の通を全文で読んだ・census の外）を `review-readings-6.md` §1.457 へ（OSD に実行の明文を求める・Taylor 氏、理事の「使用を縛る手段は無い」の引用）

- 2026-11-23 に "tomsrtbt license, take 4"（`license-discuss` 2001-04・census の決める側の照合を直して候補に入った 17 本の 1 つ・決める側の通を全文で読んだ）を `review-readings-6.md` §1.464 の範囲で読んだ

- 2026-11-23 に "Corel: No "internal" exemption in GPL"（`license-discuss` 1999-09・census の決める側の照合を直して候補に入った 17 本の 1 つ・決める側の通を全文で読んだ）を `review-readings-6.md` §1.464 の範囲で読んだ

- 2026-11-23 に "How about license-review@opensource.org?"（`license-discuss` 1999-09・census の決める側の照合を直して候補に入った 17 本の 1 つ・決める側の通を全文で読んだ）を `review-readings-6.md` §1.464 の範囲で読んだ

- 2026-11-23 に "agreement to comply"（`license-discuss` 1999-09・census の決める側の照合を直して候補に入った 17 本の 1 つ・決める側の通を全文で読んだ）を `review-readings-6.md` §1.464 の範囲で読んだ

- 2026-11-23 に "Simple Public License, second draft"（`license-discuss` 1999-09・census の決める側の照合を直して候補に入った 17 本の 1 つ・決める側の通を全文で読んだ）を `review-readings-6.md` §1.464 の範囲で読んだ

- 2026-11-23 に "support requirement"（`license-discuss` 1999-08・census の決める側の照合を直して候補に入った 17 本の 1 つ・決める側の通を全文で読んだ）を `review-readings-6.md` §1.464 の範囲で読んだ

- 2026-11-23 に "Is this license open source?"（`license-discuss` 1999-08・census の決める側の照合を直して候補に入った 17 本の 1 つ・決める側の通を全文で読んだ）を `review-readings-6.md` §1.464 の範囲で読んだ

- 2026-11-23 に "Put it in laymen's terms"（`license-discuss` 1999-07・census の決める側の照合を直して候補に入った 17 本の 1 つ・決める側の通を全文で読んだ）を `review-readings-6.md` §1.464 の範囲で読んだ

- 2026-11-23 に "Zeratec Public License"（`license-discuss` 1999-07・census の決める側の照合を直して候補に入った 17 本の 1 つ・決める側の通を全文で読んだ）を `review-readings-6.md` §1.464 の範囲で読んだ

- 2026-11-23 に "New Licensing Model?"（`license-discuss` 1999-07・census の決める側の照合を直して候補に入った 17 本の 1 つ・決める側の通を全文で読んだ）を `review-readings-6.md` §1.464 の範囲で読んだ

- 2026-11-23 に "License certification request"（`license-discuss` 1999-07・census の決める側の照合を直して候補に入った 17 本の 1 つ・決める側の通を全文で読んだ）を `review-readings-6.md` §1.464 の範囲で読んだ

- 2026-11-23 に "GPL for Ftwalk"（`license-discuss` 1999-06・census の決める側の照合を直して候補に入った 17 本の 1 つ・決める側の通を全文で読んだ）を `review-readings-6.md` §1.464 の範囲で読んだ

- 2026-11-23 に "code and design"（`license-discuss` 1999-05・census の決める側の照合を直して候補に入った 17 本の 1 つ・決める側の通を全文で読んだ）を `review-readings-6.md` §1.464 の範囲で読んだ

- 2026-11-23 に "GNU GPL and Open Source Definition"（`license-discuss` 1999-04・census の決める側の照合を直して候補に入った 17 本の 1 つ・決める側の通を全文で読んだ）を `review-readings-6.md` §1.464 の範囲で読んだ

- 2026-11-23 に "Please remove @medicalmurray from this list"（`license-review` 2016-06・census の決める側の照合を直して候補に入った 17 本の 1 つ・決める側の通を全文で読んだ）を `review-readings-6.md` §1.464 の範囲で読んだ

- 2026-11-23 に "Do Whatever You Want To With It Public License Approval"（`license-review` 2010-11・census の決める側の照合を直して候補に入った 17 本の 1 つ・決める側の通を全文で読んだ）を `review-readings-6.md` §1.464 の範囲で読んだ

## 2026-11-16 の読了（新しいものが上）

- 2026-11-16 に "Extending copyleft and out-of-the-box compliance"（通読・Ingo 氏の候補の外）。ACD に当たる新しい論点は無かった（節は立てない）

- 2026-11-16 に "On dual-licensing"（通読・Ingo 氏の候補の外）。ACD に当たる新しい論点は無かった（節は立てない）

- 2026-11-16 に "For approval: The Cryptographic Autonomy License (Beta 3)"（通読・Ingo 氏の候補の外）。ACD に当たる新しい論点は無かった（節は立てない）

- 2026-11-16 に "I've been asked to license my open source project CC0"（`license-discuss`・通読・Ingo 氏の候補の外）を `review-readings-2.md` §1.256 へ

- 2026-11-16 に "open source licenses addressing malicious derivatives"（通読・Ingo 氏の候補の外）。ACD に当たる新しい論点は無かった（節は立てない）

- 2026-11-16 に "BSD 3-clause and copyright notices"（`license-discuss`・通読・Ingo 氏の候補の外）を `review-readings-2.md` §1.256 へ

- 2026-11-16 に "PHP License v3.01 comments"（通読・Ingo 氏の候補の外）。ACD に当たる新しい論点は無かった（節は立てない）

- 2026-11-16 に "The alphabetical list"（通読・Ingo 氏の候補の外）。ACD に当たる新しい論点は無かった（節は立てない）

- 2026-11-16 に "Redistribution constraint"（`license-discuss`・通読・Taylor 氏の候補の外）。ACD に当たる新しい論点は無かった（節は立てない）

- 2026-11-16 に ""open-source" x "free software""（`license-discuss`・通読・Taylor 氏の候補の外）。ACD に当たる新しい論点は無かった（節は立てない）

- 2026-11-16 に "Submitting a new license or using the current ones"（`license-discuss`・通読・Taylor 氏の候補の外）。ACD に当たる新しい論点は無かった（節は立てない）

- 2026-11-16 に "Question regarding modules/pluggins license?"（`license-discuss`・通読・Taylor 氏の候補の外）。ACD に当たる新しい論点は無かった（節は立てない）

- 2026-11-16 に "Licenses and subterfuge"（`license-discuss`・通読・Taylor 氏の候補の外）。ACD に当たる新しい論点は無かった（節は立てない）

- 2026-11-16 に "Inappropriate postings from non-lawyers"（`license-discuss`・通読・Taylor 氏の候補の外）を `review-readings-2.md` §1.255 へ

- 2026-11-16 に "Copyright Act preempts the wave theory of light"（`license-discuss`・通読・Taylor 氏の候補の外）。ACD に当たる新しい論点は無かった（節は立てない）

- 2026-11-16 に "For Approval: Simple Permissive License"（`license-discuss`・通読・Taylor 氏の候補の外）を `review-readings-2.md` §1.255 へ

- 2026-11-16 に "Corba interfaces and GPL freedom"（`license-discuss`・通読・Taylor 氏の候補の外）。ACD に当たる新しい論点は無かった（節は立てない）

- 2026-11-16 に "Commercial Open Source- state of play"（`license-discuss`・通読・Taylor 氏の候補の外）。ACD に当たる新しい論点は無かった（節は立てない）

- 2026-11-16 に "license idea"（`license-discuss`・通読・Taylor 氏の候補の外）を `review-readings-2.md` §1.255 へ

- 2026-11-16 に "violating a license b4 product release"（`license-discuss`・通読・Taylor 氏の候補の外）。ACD に当たる新しい論点は無かった（節は立てない）

- 2026-11-16 に "Licensing Model: open downstream apps or proprietary license"（`license-discuss`・通読・Taylor 氏の候補の外）。ACD に当たる新しい論点は無かった（節は立てない）

- 2026-11-16 に "Optimal license for Java projects ..."（`license-discuss`・通読・Taylor 氏の候補の外）。ACD に当たる新しい論点は無かった（節は立てない）

- 2026-11-16 に "Limiting the use of an OpenSource application"（`license-discuss`・通読・Taylor 氏の候補の外）。ACD に当たる新しい論点は無かった（節は立てない）

- 2026-11-16 に "OPEN Source"（`license-discuss` 2005-11・11 通・候補の外・Taylor 氏の通）。ACD に当たる新しい論点は無かった（節は立てない・`review-readings-4.md` §1.355 の末尾に記録）

- 2026-11-16 に "Proposal: criteria for license approval"（`license-discuss` 2005-09・5 通・候補の外・Taylor 氏の通）を `review-readings-4.md` §1.355 へ（承認は共同体の益も見るべき、見慣れないライセンスは取り残される、機能で選ばれる新しいライセンスは稀）

- 2026-11-16 に "Public domain"（`license-discuss` 2001-11-08・11通・決める側の通と Taylor 氏の通を全文で読んだ・census の外の 31 本の 1 つ）は新しい論点なし（GPL・LGPL の一般論）

- 2026-11-16 に "copyright discussion"（`license-discuss` 2001-09-10・17通・決める側の通と Taylor 氏の通を全文で読んだ・census の外の 31 本の 1 つ）は新しい論点なし（GPL・LGPL の一般論）

- 2026-11-16 に "License Counseling"（`license-discuss` 2001-08-27・13通・決める側の通と Taylor 氏の通を全文で読んだ・census の外の 31 本の 1 つ）は新しい論点なし（GPL・LGPL の一般論）

- 2026-11-16 に "QPL-ed library linking with a GPL-ed library."（`license-discuss` 2001-07-05・6通・決める側の通と Taylor 氏の通を全文で読んだ・census の外の 31 本の 1 つ）は新しい論点なし（GPL・LGPL の一般論）

- 2026-11-16 に "so waht? Re: WG: MSFT and GNU questions"（`license-discuss` 2001-06-10・5通・決める側の通と Taylor 氏の通を全文で読んだ・census の外の 31 本の 1 つ）は新しい論点なし（GPL・LGPL の一般論）

- 2026-11-16 に "What is Copyleft?"（`license-discuss` 2001-02-22・33通・決める側の通と Taylor 氏の通を全文で読んだ・census の外の 31 本の 1 つ）は新しい論点なし（GPL・LGPL の一般論）

- 2026-11-16 に "Open Source *Game* Programming?"（`license-discuss` 2001-01-16・8通・決める側の通と Taylor 氏の通を全文で読んだ・census の外の 31 本の 1 つ）は新しい論点なし（GPL・LGPL の一般論）

- 2026-11-16 に "Misunderstanding of the basics?"（`license-discuss` 2001-01-15・11通・決める側の通と Taylor 氏の通を全文で読んだ・census の外の 31 本の 1 つ）は新しい論点なし（GPL・LGPL の一般論）

- 2026-11-16 に "LGPL clarification"（`license-discuss` 2000-11-01・26通・決める側の通と Taylor 氏の通を全文で読んだ・census の外の 31 本の 1 つ）は新しい論点なし（GPL・LGPL の一般論）

- 2026-11-16 に "Dynamic and Static Linking"（`license-discuss` 2000-04-02・20通・決める側の通と Taylor 氏の通を全文で読んだ・census の外の 31 本の 1 つ）は新しい論点なし（GPL・LGPL の一般論）

- 2026-11-16 に "Again - How To Break The GPL"（`license-discuss` 2000-03-22・4通・決める側の通と Taylor 氏の通を全文で読んだ・census の外の 31 本の 1 つ）は新しい論点なし（GPL・LGPL の一般論）

- 2026-11-16 に "How To Break The GPL"（`license-discuss` 2000-03-03・64通・決める側の通と Taylor 氏の通を全文で読んだ・census の外の 31 本の 1 つ）は新しい論点なし（GPL・LGPL の一般論）

- 2026-11-16 に "keeping patentable algorithm free"（`license-discuss` 1999-07-29・9通・決める側の通と Taylor 氏の通を全文で読んだ・census の外の 31 本の 1 つ）は新しい論点なし（GPL・LGPL の一般論）
- 2026-11-16 に "OPEN Source"（`license-discuss` 2005-11・11 通・候補の外・Taylor 氏の通）。ACD に当たる新しい論点は無かった（節は立てない・`review-readings-4.md` §1.355 の末尾に記録）


- 2026-11-16 に、5 人（portfolio-2f・-30・-50・-1c・-9b）で分担して未読を 0 にした。2026-11-15 の時点の未読は候補の 285 本と、候補の外で話題の語（撤回・放棄）に当たる 19 本で、年で 5 つに分けて読み、各自の `review-readings-*.md` に節を書き、`record_read.py --log-only` で記録した。候補の外の話題の未読も 0 件。読んだ節は末尾の反映の欄（Check 501）か `REFLECTION-BACKFILL.md` の表で反映先を持つ。**限界**: 抜き出しを切り詰めて読んだ分は、全文で当て直して読み落としを拾った（2f の §1.253、30 の 1999〜2001）が、語で当てたので語に当たらない読み落としは残りうる。アーカイブの写しは 2026-10-24 の取得で、それより後の通は数えていない（提出の日に取り直すのがゲート 6c）。**2026-11-16 01:59 UTC に両リストの 10 月を月が終わった後の取得へ置き換えて回し直しても 0 のまま**（portfolio-50・`fetch_osi_watch.py --to-cache`）。11 月の頁は両リストとも 404 で、写しに 11 月の通は無い

- 2026-11-16 に "Approval: OIN License (Open Innovation License) -- Trademark Issue"（`license-review` 2020-12・通読）を `review-readings-2.md` §1.254 へ（承認の投票の前に既存の団体と重なる略称を変えよ・Berkus 氏、SPDX も識別子を変えた・Brasseur 氏）

- 2026-11-16 に "License-review Digest, Vol 95, Issue 14"（`license-review` 2020-10・通読）を `review-readings-2.md` §1.254 へ（リストの参加者は相談すべき法律家の代わりを務めない・Brasseur 氏）

- 2026-11-16 に "GPL-3.0's anti-DRM tivoization clause"（`license-discuss` 2019-08・通読）。GPL の版の選び方の相談で、新しい論点は無かった（節は立てない・DECIDERS の漏れで候補に入っていなかった）

- 2026-11-16 に "Groups/Communities"（`license-discuss` 2017-01・通読）。法律の議論の場の紹介を求めた通で、新しい論点は無かった（節は立てない・DECIDERS の漏れで候補に入っていなかった）

- 2026-11-16 に 9b の帯（2002 年の 31 本）を全文で読み直した（最初の読みは決める側の通を 170〜220 語で切り、5 本は出力の末尾しか見ていなかった・切れていた通 39）。§1.450・§1.451 に当て直しの段を、`review-readings-6.md` §1.456 に新しい論点を置いた（本当の読み手は法律家・契約でない許諾の解釈の文は受け手を縛るか・Rosen 氏、使用の要件を一切禁じるべきではない・Perens 氏、帰属表示の称賛・Rosen 氏）

- 2026-11-16 に、5 人の分担で census の未読を 0 にした（候補 824 本のうち 824 本を読了・候補の外の話題の未読 0 件）。2026-11-15 の起点は候補の未読 285 本と候補の外の 19 本だった。読んだ節の反映先は末尾の欄（Check 501）か `REFLECTION-BACKFILL.md` に在る

- 2026-11-16 に "Dual licensing"（`license-discuss` 2004-06〜・通読）。商用の利益の分配と二重ライセンスの議論で、ACD に当たる新しい論点は無かった（節は立てない）

- 2026-11-16 に "A modest proposal to reduce the number of BSD licenses"（`license-discuss` 2020-08・通読）。BSD の変種を 1 つに寄せる提案で、ACD に当たる新しい論点は無かった（節は立てない）

## 2026-11-15 以前の読了

`READ-THREADS-LOG-2026-11-15.md` に移した（2026-11-16・行の予算 950 の手前で。本文は移す前と 1 字も変えていない）。
