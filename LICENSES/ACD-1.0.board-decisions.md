---
file: LICENSES/ACD-1.0.board-decisions.md
audience: 次のセッションの実装者（一次読者）/ OSI license-review participants / 監査人
last-updated: 2026-12-29
canonical-ref: LICENSES/rounds/2026-09-13-osi-board-meeting-minutes-2025-06-to-2026-06.txt (逐語の一次資料) / LICENSES/ACD-1.0.review-corpus.md (アーカイブ全体の測定) / LICENSES/ACD-OSI-BOTTLENECKS.md (B2 / B10)
---

# OSI 理事会の決定 —— 議事録という一次資料から

**この文書の対象は「理事会が何を決めたか」である。** メーリングリスト上の議論は
`ACD-1.0.review-corpus.md`（アーカイブ全体の測定）と `ACD-1.0.review-precedents.md`
（個別スレッドの読み）が扱う。**リストには議論だけでなく、委員長による決定の通知も載る。** [公式手続の Issuing the final decision](https://opensource.org/licenses/review-process) は、委員長が理事会の決定をリストへ報告すると定める。実例は [Unlicense の承認通知（2020-06-16）](https://lists.opensource.org/pipermail/license-review_lists.opensource.org/2020-June/004890.html) と [Setup Tool License 1.3 の不承認通知（2024-09-08）](https://lists.opensource.org/pipermail/license-review_lists.opensource.org/2024-September/005524.html) で、どちらも引用した過去の勧告と、決定を報告する本文を区別できる。
**節を足すときは、掲載媒体だけでなく、その文が「議論」「勧告」「決定の通知」「議事録」のどれかを確かめる。** 対象版・決議日・通知日・発信者の資格を分け、決定の通知と議事録を突き合わせる。一方だけで帰結を網羅したとは扱わない。

**一次資料は `rounds/2026-09-13-osi-board-meeting-minutes-2025-06-to-2026-06.txt` に無改変で在る。**
ここに書くのは分析であり、逐語の権威はあちらである。

## 1. 何を読んだか、そして公開分が不完全であること

**このドシエの「結果」データは、2026-09-13 まで `license-review` の告知メールだけに依っていた**（§1.68 / §1.69）。
告知は提出型スレッド 21 件のうち **8 件**しか出ておらず、残り 13 件の帰結は不明と記録してあった。
**決定そのものは理事会で動議として記録される。** 2026-09-13 に
`https://opensource.org/minutes` から**公開されている全 12 回**（2025-06-20〜2026-06-29）を取得し、
逐語を `rounds/2026-09-13-osi-board-meeting-minutes-2025-06-to-2026-06.txt` に保存した。

**⚠ 公開分は不完全である。** 索引ページ自身が *"This page is under construction … If you can't find
the minutes here, check the wiki"* と述べ、**索引に並ぶ最古が 2025-06-20**（ページ作成は 2007 年）、
**最新が 2026-06-29**。**「議事録に無い」は「決定が無かった」を意味しない。**
§2〜§8 の件数はすべて**索引に並ぶ 12 回の範囲での**件数である。

**2026-11-06 追記**: 2026-10-17 の取得物に在る 286 回の議事録（2005〜2026）を語で掃引した（*patent / public domain / dedication / proliferation / new license / vanity* と、許容型・免責・AI の語）。ドシエに無かった記録は §6 の (3)(4) の 2 件だった。**読み切ったのではなく語の掃引であり、語を持たない判断は拾えない。**

### 1a. 🔴 訂正（2026-09-20）—— 索引に無いだけで、2005 年以降の議事録は公開されている

**上の「最古が 2025-06-20」は、索引ページについての事実であって、公開されているものについての
事実ではなかった。** OSI 自身のライセンス API（`review-rules.md` §1.102）は各ライセンスに
`board_minutes` のリンクを持っており、**そこを辿ると 2005-09-12 から 2026-06-29 まで
36 回分が実際に開ける**（`https://opensource.org/meeting-minutes/<日付>`）。

**一般形: 索引に載っていないことは、公開されていないことの証拠ではない。**
**我々は索引を読んで「公開分は 12 回」と書き、その 1 週間後に 36 回を開いた。**
**⚠ ただし完全でもない** —— 8 件の `board_minutes` は `wiki.opensource.org` を指しており、
そこは**現在 XWiki 社の宣伝ページに解決する**（**Unlicense と MIT-0 の決定回がこれに当たる** ——
**我々にとって最も近い 2 つの先例の決定記録が、OSI 自身のリンクから辿れない**）。
2010 年代の一部のページは本文が空で、cookie バナーしか返さない。

## 2. 🔴 第 3 の帰結 —— 「reject」ではなく「not approved」。そして我々の輪郭がそこに当たる

**License Committee が理事会に直接こう問うている**（2025-07-18・逐語）:

> *"The license committee requests clarification on whether it's possible to reject licenses entirely
> on **non-proliferation grounds**; particularly, **should the LC reject a license proposal that is
> valid but is not in use anywhere?**"*

**理事会の答えは 3 文である。**

> *"The board agrees on the goal of **limiting license proliferation** and insists that it should be
> communicated clearly on the License process page first. Also, the board agrees that **a license
> should be rejected only if it violates the OSD**. **But a license could stay in a status where it is
> not approved if it is duplicative and not used by a project.**"*

**理事会が留め置きの可能性に言及したのは、既存のものと重複し、かつプロジェクトで使われていない場合である。**
**これは我々のドシエが持っていなかった状態である** ——§1.68 / §1.69 の分布は**承認 / 否決の 2 値**で、
**「否決もされないまま承認されない」は数えられていない。** そして
**duplicative（#84「なぜもう一つ PD 等価を？」）** と **not used by a project（B2 = 採用 1 件）**の
2 つは、ACD について別々に検証する必要がある。§2c のとおり、ACD にはこのリポジトリでの適用が 1 件ある。その実績を委員会がどう評価するか、また ACD の効果が既存の許諾と重複するかは未確定である。どちらも我々に当たりうる —— 採用はこのリポジトリの 1 件だけで（B2）、効果が既存の許諾と重複しないことは #84 と B10 で示そうとしている途中である。

**この 3 文は、同時に 1 つの天井を弱める** ——§1.67 は
*"consensus … even where they cannot identify a specific aspect of the OSD … that is not met"* を
引いて「OSD 違反を指摘できなくても却下しうる」と記録した。**理事会は「OSD に違反する場合にのみ
*reject* する」と述べている。** **矛盾ではない** ——両立する読みは、
**「reject は OSD 違反に限るが、承認しないことは OSD 違反を要しない」**である。
**その読みが正しければ、我々にとって天井は下がっていない。名前が変わっただけである。**

**⚠ 2026-09-28 追記 —— この天井は 2003 年からある。** #243 の census が残していた
Open Source Software Alliance License（2003-09・119 通）を、通数ではなく決める側の発言で絞って
読んだところ、**同じ問題がリスト上で 23 年前に述べられていた**:

> *"Some people think licenses that are ideologically anti-GPL *ought* to be not open source,
> but **nobody can point to a specific OSD that is violated**. This is not necessarily conclusive:
> **if the OSI Board thinks a particular license is not open source but doesn't fit under anything
> in the OSD, it can change the OSD.**"* —— John Cowan 氏・2003-09-29

**確立するのは 1 点だけ** —— **「OSD の条文を指せないが承認したくない」という状況は、
最近の運用上の工夫ではなく、リストが最初期から抱えていた問題である。**
**§1.67 の引用（review-process ページ）と §2 の議事録は、その古い問題の現在の言い方である。**

**⚠ 確立しないこと 2 つ。** **(1) 後半（理事会は OSD を変えられる）は Cowan 氏の見解であって
OSI の声明ではない** ——氏は理事ではなく、リストの参加者である。**我々はこの主張をオフラインで
検証できない**ので、**「そう述べられた」までしか書かない。** **(2) OSSAL 固有の争点（反 GPL 的で
あること）は ACD に当たらない** ——ACD は §10.1 により条件を持たず、互換性の争いを生まない。
**転用できるのは天井の古さだけである。**

### 2a. 逆から読む —— この 3 文には、我々に有利な面が 2 つある（そして片方は、同じ記録に潰される）

**上の段落は、有利な材料を見つけた直後に不利な結論で閉じている。** オーナーからの依頼
（*"常に逆説もセットで考えてね"*・2026-09-13。**オーナーは指示を出さない —— 全面委任を成立させる
ための意図的な姿勢であり、canon の Check 102g がこれを強制している**）を受けて読み直すと、
**書き落としていた面が 2 つある。**
**#131 が記録したとおり、不利な一覧を持つ規律は、自分に不利な誤りを検算しにくくする。**

**有利 (1) —— 「承認されない」と「否決される」は、我々にとって同じ重さではない。**
否決は**公表される判断**であり、記録には理由が残る（*"does not comply with the OSD"* 等）。
**「承認されないまま」には、OSD 不適合の認定が無い。** 本ドシエの姿勢は *"check us, do not
believe us"* であり、**その姿勢は「OSD に違反すると判断された」という一行によって最も傷つく。**
**留め置きはそれを生まない。** そして留め置きは**終端ではない** ——§2b が示すとおり、
**この記録の中で、いったん取り下げられたものが後に承認されている。**

**有利 (2) —— 否決の門は、理事会自身の言葉で狭められている。**
*"a license should be **rejected only if it violates the OSD**"*。
§1.75 は「我々に当たりうる否決理由の束は**起草の粗さ・解釈問題**だけ」と記録した。
**その束が否決になるには、OSD 違反を経由しなければならない**ことになる。

**⚠ そして有利 (2) は、7 か月後の議事録に潰される。**
2026-02-20、理事会は Project Tick GPL をこう否決している:

> *"rejects the Project Tick GPL because **ambiguities in drafting make it impossible to determine
> whether or not it complies with the OSD**."*

**これは「起草の粗さ」から「OSD 違反」への橋が、記録の中で既に架けられている実例である。**
**曖昧さは、OSD 違反の認定ではなく「OSD 適合を判定できないこと」を通って否決に至る。**
**したがって門は狭まっていない** ——狭まったのは*語*であって*経路*ではない。
**B13（理解コスト）と B3（長さ）の重みは、この実例のぶんだけ上がる。**

**残るのは有利 (1) だけである。** だがそれは**結果の質**についての話で、**承認確率には効かない。**
**「最悪の結果が少しましになる」ことと「良い結果が近づく」ことを混ぜない。**

### 2b. 取り下げの記録後にも承認はある —— 同一の審査が継続したかは別に確認する

**本ドシエは提出を「一発勝負」として扱ってきた。** 記録はそう読めない。

| 日付 | NIST Software License について議事録が述べていること |
|---|---|
| 2025-12-19 | *"The committee **has withdrawn** the NIST Software License (Legacy) and the Irrevocable MIT License"* |
| 2026-01-16 | *"NIST Software License and ModelGo Licenses (OSAID) are **still in discussions**"* |
| 2026-02-20 | *"the Board … **approves** the NIST Software License in the Legacy category"* |

**「取り下げ」の語が何を指していたかは、議事録からは決まらない**（版の取り下げか、議題からの
取り下げか、審査そのものの取り下げか）。**そこは確定させない。**
**確認できるのは、同名のライセンスが翌月に「議論継続中」、2 か月後に承認と記録されたことである。**
同一の版・申請が中断せず続いたか、再提出等を挟んだかは、この 3 行からは確定できない。

**これは §1.82 で引いた process ページの規則と整合する** ——
*"the current version of the license should be **withdrawn from review and an updated version
submitted**"*。**取り下げと再提出は手続きにあるが、NIST が具体的にこの経路を取ったと
この議事録だけで認定しない。取り下げは将来の承認を永久に妨げるものではない、という範囲で読む。**

**帰結（分岐 B の判断に直接効く）**: **提出の不可逆性を、実際より高く見積もっていた。**
`REVISION-PROTOCOL.md` §2 は今日、取り下げを**本文を差し替えるときの機構**として書き足したが、
**それは同時に「出してみて、必要なら退いて、出し直せる」という意味でもある。**
**⚠ ただし逆側も書く**: 退いて出し直すたびに **Decision Date の時計は動き**（改訂版は提出から
30 日・初回から 60 日を下回らない / 委員は *"two months from your **final** submission"*）、
**process ページは「何度も取り下げて出し直すな、変更はまとめて 1 回で」と明文で戒めている。**
**安いのは「退けること」であって「何度も退くこと」ではない。**

### 2c. 委員会はこの留め置きを実際に使い、解く条件を 1 文で述べている（2025-09-11・2026-11-07 に読んだ）

理事会の答えの 55 日後に、License Committee は Tiwaz License v1.0 についてこう決めた（Josh Berkus 氏が
*OSI Board Member* として報告・`rounds/2025-09-11-license-review-tiwaz-committee-deferral-observed.txt`）:

> *"The License Committee has voted to \*defer\* any recommendation of the Tiwaz license, because it is
> a close variant of an existing license, and there have been no demonstrated uses or planned uses of
> the license. Should one or more projects begin using this license or express an interest in doing
> so, please share that information here and we will remove the hold and submit our recommendation to
> the Board."*

`license-review` の全期間で、委員会の決定を告げた文を探した範囲では、保留はこの 1 件である。
我々は 2026-09-08 に Tiwaz を「読了」と記録したが、読んだ窓は 7 月までで、この 1 通は窓の外だった（#285）。

**分かること 3 つ。**

1. **理由は *and* で結ばれた 2 項で、理事会の 2 項と同じ形である。** 委員会は理事会の答えを引いていないので、
   その適用だとは書かれていない。
2. **解く条件は *or* で、採用より軽い。** 1 つ以上のプロジェクトが使い始めるか、関心を示せば足りる。
   §2 が「後者は AI には解けない」と書いたのは今も正しいが、必要なものは採用の実績より小さかった。
3. **計画段階の利用も数えられている。** *"demonstrated uses **or planned uses**"* と述べている。

**同じ年の承認が、これと対になる。** どちらも既存ライセンスの近い変種である。

| | Tiwaz v1.0 | OSC License v1 |
|---|---|---|
| 親 | MPL-2.0 | MIT |
| 提出時の利用 | 無く、計画も示されていない | *"there are currently no projects using the license. However, it is planned that the license will be used in mid/late January."*（`rounds/2024-12-23-license-review-osc-planned-use-observed.txt`）|
| 誰の利用か | —— | 提出者の依頼者（ゾーリンゲン市）自身の案件 |
| 結果 | 保留（2025-09-11） | 承認（2025-03-21） |

**ACD に当てると、第 1 項は語の一致検査では除外できない。** 6 本と 8 語の連なりを共有しないという記録は、
その比較範囲での逐語の一致についての観測であり、許諾の範囲・条件・法的効果が既存ライセンスの近い変種でないことを示さない。
[Tiwaz への通知](https://lists.opensource.org/pipermail/license-review_lists.opensource.org/2025-September/005873.html) は、語の一致を *close variant* の判定方法にしていない。
[現行基準 7](https://opensource.org/licenses/review-process) が求める gap は、既存の許しで満たせない利用場面と効果の差で説明する必要がある（B10）。
**第 2 項は、出す版 ACD-1.4 にはいま当たる**〔2026-12-29 訂正（issue 21961）〕。1.4 を適用したのはこのリポジトリだけで、
期間は 2026-11-23 から 2026-12-04 まで、その後は後の版を適用している。旧文は「ACD は 1 つのプロジェクトに適用されている」ので
「使われていないは ACD に当たる」は出典より不利に書いていた、と述べていた。どれかの版についてはそのとおりだが、審査されるのは 1 つの版である。
申請の日に出す版をこのリポジトリへ適用すれば、当たり方は変わりうる。出典の語は *"not used by a project"* と *"no demonstrated uses or planned uses"* で、
第三者の利用に限っていない。OSC の利用も提出者の側のものだった。

**逆側を同じ重さで書く。**

- **提出者自身の利用が足りるとは、誰も述べていない。** Carlo Piana 氏は、個人の著者が「自分の著作物のために書いた」と
  述べた Linkumori について *"not having an active project with an urgency to adopt a license or to have it approved,
  I would suggest deferring license review"* と書いた（2026-06-19・`rounds/2026-06-19-license-review-piana-linkumori-observed.txt`）。
  同じ 1 通は、同じ提出者の *"Plenty of OSI-approved licenses started exactly there"* に対して
  *"\"this happened in the past\" is not a valid argument for the same to happen in the future"* と答えている。
  OSC の側には市と弁護士が居たが、ACD の側に在るのは個人のリポジトリ 1 つである。
- **保留に期限は無い。** 2026-11-07 に取得したアーカイブ（2026-10 まで）に、Tiwaz の後続は無い。
- **解けたあとに約束されているのは勧告であって承認ではない。** *"submit our recommendation"* の向きは書かれていない。
- **第 1 項の答えは、語の新しさとは別に残る。** *close variant* より広く読む場合だけの問題ではなく、
  違う語で書いた本文でも既存の許しと効果が近い可能性がある。#84 への答えは gap の実質で示す（`gap-measurements.md`）。
- **n は 1 ずつで、規則ではない。** 宛先は Tiwaz の 1 件で、process ページには無い（§3）。
  近い変種に向けた文を、新規のテキストへそのまま移せるとも限らない。

**打てる手。** 実在のプロジェクトが関心を示すことは、AI には作れないが、オーナーは尋ねることができる。
リポジトリの側では `ADOPTING.md` に、使う人が公に述べられる場所を案内した。捏造は失格事由である。

### 2d. 使われていないことは、単独では理由にされてこなかった（2026-11-07 に読んだ委員会の理由書）

委員会が理事会へ出す勧告には Rationale Document が付く。使用について述べた 2 通が在り、どちらも承認の勧告である。
MIT-0 は我々と同じ PD 等価の類型で、理事会は 2020-08-14 にこの勧告どおり承認した。

> *"There was some discussion whether the license was actually in use, but this is not a basis for rejection
> that the OSI has applied in the past (and the OSI has historically approved newly drafted licenses not yet
> in use)."* —— License Committee, Rationale Document, MIT-0（Chestek 委員長・2020-08-04・`rounds/2020-08-04-license-review-mit0-committee-rationale-observed.txt`）

> *"There was some discussion about whether a license in such limited use should have the attention of the OSI,
> but it has been submitted for approval and, to date, OSI has not used the number of projects adopting a license
> as a factor in deciding whether a license can be approved."* —— 同・Jam（2021-09-12・`rounds/2021-09-12-license-review-jam-committee-rationale-observed.txt`）

**組み合わせると、記録はこう並ぶ。** 2020 と 2021 の理由書は「使用は拒否の根拠でも要素でもない」と述べ、
2025 の理事会は「拒否は OSD 違反に限る」と述べ、使用を持ち出すのは *duplicative* と結んだときだけである。
**使われていないことが単独で否決の理由になった記録は、我々の読んだ範囲に無い。** Atkinson 氏の 2021-02 の文
（法的レビューも使用も無い）は参加者の見解で、その 7 か月後の委員会の理由書は別のことを述べている。

**使用の短さが効いた先は区分だった。** Mulan PSL の理由書（2020）は *"The license has not been in existence long enough to be
considered for the 'Popular and Widely Used or With Strong Communities' category"* と述べ、承認したうえで International へ置いている。

**逆側を同じ重さで書く。**

- **どちらも過去についての文である。** *"in the past"* と *"to date"* と述べており、今後を約束していない。
- **後の記録は向きが変わっている。** 同じ Chestek 氏が 2026-08-26 に、委員としてこう述べている ——
  *"We want to see licenses early to correct them, but are less inclined to approve a license that doesn't have a
  track record."* 理事会の留め置き（2025）と Tiwaz の保留（§2c）も 2021 より後である。
- **同じ年に、決める側の 2 人の記憶は割れている。** Josh Berkus 氏（`license-discuss` 2020-08-26）: *"I don't know that we've passed a license that didn't have at
  least one substantial project behind it in the last 10 years."* 同じ日の Fontana 氏の返信が逆である: *"several of the licenses approved by OSI in the past 10 years were not, at
  the time of approval, in use by any substantial project ... and I believe several may not have been used by any projects at all."* 氏はそれを *"thought experiment licenses"* の傾向と呼び、
  少なくなったとも述べている。ACD の 1 件が *"substantial"* かは誰も述べていない。
- **実績の無さへの反対は実際に述べられている。** Bradley Kuhn 氏（2020-01-01・CAL の審査）: *"I can't find an example when OSI approved a novel
  copyleft license that hadn't yet been used in practice and therefore had no track record of use for any FOSS project."*
  同じ 1 通は *"OSI also made a decision to cease considering such single-use licenses"* とも述べる（氏の見解で、我々は決定の原文を確かめていない）。
  CAL は 2 か月後に承認され、理由書の批判の一覧にこの点は無い。
- **理由書の 2 通は承認の側で、既存テキストの legacy 承認である。** MIT-0 は MIT から 1 文を除いたもの、Jam は 20 年使われたもので、
  新規の長いテキストについての文ではない。ただし MIT-0 の括弧書き（*"newly drafted licenses not yet in use"*）は新規について述べている。
- **理由書は OSI を拘束しない。** *"prior approval … does not bind"* は我々に有利な先例にも同じように当たる。

### 2e. 委員会は審査対象の基準を述べている（CERN-OHL・2021・2026-11-07 に読んだ）

B15 は「主題で不承認になった例が在る」から始まるが、同じ委員会が審査対象の基準を理由書に書いていた。

> *"There was discussion about whether the licenses, primarily intended for hardware, were appropriate for review by
> the OSI. The intention of the license drafters was to create a single license that could be used for designs that
> includes both hardware and software. Although software is not the primary use case for the license, and the licenses
> include some unusual terminology that make the licenses more difficult to interpret, they are written such that they
> can be used for software, so they are appropriate for the OSI's review."*
> —— License Committee, Rationale Document, CERN-OHL（Chestek 委員長・2021-01-09・`rounds/2021-01-09-license-review-cern-ohl-committee-rationale-observed.txt`）

**基準は「ソフトウェアに使えるように書かれているか」である。** ソフトウェアが主な用途でなくてよい、と述べている。
CERN-OHL の 3 本は承認済みの 141 本に在る。

**ACD の本文と適用例は、この問いへの材料になる。** §1.2 は source code と object code から始まり、PREAMBLE の第 1 文は *"Software and the works
that surround it"* で、適用先はソフトウェアのリポジトリである。ただし、**列挙に software が
あることや自己利用の例だけでは、全ての作用する条をソフトウェアへ適用できることは示せない**。
§16.3 は適用先をソフトウェアに限らず、Mulan で示された *"tied to software"*（2023-08-10）との
境界も、単語の有無だけで解消しない。CERN の判断は比較材料であり、ACD の B15 の判断は残る。

**同じ理由書は、用語が解釈を難しくしていても審査対象性を変えなかった**（*"more difficult to interpret"*）。
これは審査対象性についての文で、承認の基準についての文ではない。

**逆側を同じ重さで書く。**

- **ACD の列挙は CERN より広い。** CERN の意図は *"designs that includes both hardware and software"* で、§1.2 は
  *"audiovisual material"* まで名指す。Fontana 氏は OpenMDW について、1 本ですべてを覆う設計を *"flawed in its basic conception"* と述べた（2026-09-11）。
  同じ氏は OFL を *"wrongly approved"* と述べており、承認の側の先例も軽くなりうる（register B15）。
- **2021 の文で、2023 の不承認より前である。** 基準が今も同じだとは誰も述べていない。
- **審査対象であることと承認されることは別である。** CERN は CERN が提出し、機関の steward が居た。
- **理由書は OSI を拘束しない。**

**B1 についても同じ通読で 1 点測った。** 不承認側の理由書 12 本（Vaccine / YOS / Ritchey / YATeam / Mulan / Zeppelin / Setup Tooling / OSPL / ADVPL /
Berkeley Artistic / PSCL / Accountable Resolver）に、lawyer / attorney / counsel / legal review の語は 1 度も出ない。
Zeppelin の提出者は法律家を付けられなかったと述べたが、理由書が挙げたのは *"poorly drafted"* だった。
**害として名指されるのは起草で、法律家の不在ではない。** 語の検索なので床であり、B1 が起草の質に効くこと自体は変わらない。

### 2f. OSI のサイトの記事は、放棄と許諾の 2 部構成を「解決策」と述べている（2017・2026-11-07 に読んだ）

OSI の公式サイトの記事 *Public Domain Is Not Open Source*（2017-07-28・署名 OSI Policy Team・区分 Press Releases・
`rounds/2026-11-07-osi-blog-public-domain-is-not-open-source-snapshot.txt`）は、公有化の問題を述べたあとで続ける。

> *"A solution would be to create a form of words to be used by the author to dedicate something to the public domain.
> It could simply disclaim ownership for the jurisdictions where that is possible, and then grant a copyright license that
> has the same practical effect as a public domain dedication for jurisdictions where ownership of copyright can never be
> disclaimed. Such a formulation has been published by the Creative Commons. They call it "CC0" and it is widely used and
> well respected. There's an issue though; it has not received OSI approval. Many reviewers believe it should, but its
> authors withdrew it from the approval process during a complex discussion about patent rights and it remains unapproved."*

**ACD はこの 2 部を持つ。** §3 が放棄し、§4 が許諾する。差も書く —— 記事の許諾は放棄できない法域のためのもので、§4 は法域を問わず独立に働く（§4.4 *"not as a fallback"*）。記事が挙げた障害は特許の 1 点で、ACD は §8 で特許を許諾する。
FAQ（2025）の 2 点と同じ結論へ、別の文書から届く。Chestek 氏の *"You can't have it both ways"*（2025-10-16）に対しても、
両方を置く形が OSI のサイトに書かれていたことになる。同じ形を勧めた Piana 氏の *"use both"*（2024-12-18）とも揃う。

**逆側を同じ重さで書く。**

- **決定でも規則でもない。** 本文は一人称で *"That's not a legal opinion (I'm not a lawyer so only entitled to layman's opinions)"* と述べ、
  末尾は初出が Meshed Insights だと述べる。理事会も委員会もこの文を採っていない。9 年前の文である。
- **同じ記事の結びは MIT を勧める。** *"In the mean time, it's probably safer to use a license like MIT instead."*
- **FAQ のほうが新しい。** *"rather than try to waive copyright altogether"*（2025）は §3 に当たる。
- **記事が名指す実物の CC0 は、今も承認されていない。** 「再開された」と記事が述べたあとも承認は無い。
- **ACD は CC0 でも記事の形そのものでもない。** 言えるのは 2 部を持つことまでで、§4.4 は独立の許諾である。記事が ACD を評価したわけではない。

### 2g. OSI の事務局長と委員長は、AI 向けの文書の審査をどう述べたか（2024-09・2026-11-07 に読んだ）

Mulan の不承認（2023-09）の 1 年後、OSI の事務局長が `license-review` へ問いを出した（スレッド *Adapting the license-review process to AI*・23 通）。
ドシエはこのスレッドを持っていなかった。

> *"It is likely that OSI will be receiving requests to approve new licenses, agreements, and terms of use/distribution for open
> source AI works. These documents may apply, not just to copyrighted software, but to non-software artifacts like datasets,
> documentation, and model parameters (aka weights)."* —— Stefano Maffulli 氏（Executive Director・2024-09-01）

委員長の答えは 3 点である。

> *"The reason to use the word "terms" instead of "license" is because the documents may assure the necessary rights through the
> use of legal mechanisms other than a license."* —— Pamela Chestek 氏（Chair・2024-09-10 00:09）

> *"it is going to take some creativity to create a document or documents that ensure the necessary freedoms are granted. I don't
> know anyone who has figured it out yet, although a lot of people are thinking about it. We don't even all agree on what rights
> mechanisms might apply to models in particular, and data to a lesser degree. Copyleft was a brilliant insight; there may be an
> equally brilliant insight that figures out how to manage this much more difficult area. This area needs room to develop, which
> may not happen if the OSI dictates what it believes the correct approach is, including whether that is a single license for all
> components or separate licenses for different components."* —— 同（2024-09-10 08:51）

> *"We consider patent rights specifically, and we have recently discussed moral rights. I believe there is sufficient expertise on
> the committee to evaluate non-copyright provisions."* —— 同（2024-09-09）

**ACD の論点へ当てると 4 つ動く。**

- **B15**: 審査の対象は、データセット・文書・パラメータに及ぶ文書を含むと事務局長が述べた。§2e の CERN-OHL より新しく、Mulan の不承認より後の文である。
- **B4**: 権利を保証する手段はライセンスに限らないと委員長が述べた。§3 と §4 の 2 部構成に当たる。
- **1 本で全部を覆う設計**: Fontana 氏の *"flawed in its basic conception"*（2026）の前に、委員長は 1 本か複数かを OSI が決めないと述べていた。
- **B8 / B9**: 非著作権の条項を委員会は評価できると委員長が述べた。§7 と §12 は審査の外ではない。

**逆側を同じ重さで書く。**

- **文脈は OSAID の *"OSI-approved terms"* である。** ACD は license として出す。委員長は同じ日に *"as I see it, and I may be completely wrong"* とも書いている。〔2026-12-22 補い（ドシエ・`review-readings-11.md` §1.570 項 1・2）: この節はその通（2024-09-10 00:28）の挿入句だけを引き、同じ段落で審査が何を確かめるかを述べた文を引いていなかった。委員長は [*"The review will be to make sure that the user will have all the rights guaranteed by the OSAID for whatever components, or systems, the legal terms might be applied to."*](rounds/2024-09-license-review-ai-process-chestek-review-assures-osaid-rights-observed.txt#L43-L45) と書き、続けて [*"The OSI will not be evaluating systems as a whole to make sure that every component has approved terms"*](rounds/2024-09-license-review-ai-process-chestek-review-assures-osaid-rights-observed.txt#L48-L49) と書いた。挿入句は、この段落の頭の「提出される文書はシステム全体のものも 1 つの構成要素のものもありうる」という見立てにかかる。同じ日に事務局長は [*"Confirmed: At the moment and for the foreseeable future, the OSI has no intention to engage officially in an effort to review AI systems (as defined by the OECD) for conformance to the Open Source AI Definition"*](rounds/2024-09-license-review-ai-process-maffulli-no-official-osaid-system-review-observed.txt#L31-L33) と書いた。公式に審査しないのは**システム**の適合で、**条件**に OSAID の権利を当てることとは別である。どちらも 2024 年の見解で、提出の手順の文ではない〕
- **2024 年の見解で、規則ではない。** process ページは変わっておらず、OpenMDW と ModelGo の決定は取得時点で公表されていない。
- **Fontana 氏の批判は後の文で、委員の 1 人のものとして今も立っている。** 委員長の文は「OSI が決めない」であって「1 本でよい」ではない。
- **同じスレッドの Berkus 氏は、審査はこれまで著作権の枠内だったと述べ**、学ぶ必要があると書いた。Maffulli 氏は *"limp along, mess up and be ready to iterate quickly"* と述べている。審査の費用は高い。
- **佐渡氏は同じスレッドで、データのライセンスには人格権・パブリシティ権・プライバシー権を行使させない確保が要ると述べた。** ACD §11.4 はパブリシティとプライバシーを許諾しない。§12 が答えるのは人格権までである。

### 2h. 2019 年の通知 —— 承認の文は動いている。いまの文は合意の手続きである（2026-11-07 に読んだ）

**理事会は 2019-05-24 に両リストへ通知を出した**（署名は委員長の Chestek 氏。Phipps 氏 *"authored collectively by the Board and is our shared view"*）。スレッド *"Evolving the License Review process for OSI"* は両リスト合わせて 126 通で、ドシエは一度も読んでいなかった。原文は `rounds/2019-05-license-lists-review-process-cited-observed-*`。

**(1) 承認の文は 2 度動いている。**

| 時点 | 文 |
|---|---|
| 2019-05 より前 | *"Approve, if (a) there is sufficient consensus emerging from community discussion that approval is justified, and (b) the OSI determines that the license conforms to the Open Source Definition and guarantees software freedom."* |
| 2019-05-24 | *"Approve if, after taking into consideration community discussion, the OSI determines that the license conforms to the Open Source Definition and guarantees software freedom."* |
| いまの process ページ | *"license approval is a consensus process"*。委員会は *"whether there is consensus on approving or rejecting the license"* を見る |

**2019 年の文を現行として引かないこと。** Fontana 氏の *"OSI has a responsibility to determine whether a license meets the OSD and provides software freedom regardless of what direction the l-r discussion is going in."*（2019-05-22）も当時の個人の見解である。いまの文は合意を求めるので、議論が起きないと決定へ進まない。B14 が手続きの不便で済まない理由はここにある。

**(2) 裁量の文には由来がある。** Phipps 氏 2019-06-01: *"We added the statement you so vigorously oppose when it became apparent that there were submitters who wanted to game the OSD"*、*"to explain the discretion OSI always has, and always will, choose to exercise when novel devices are unveiled."* Chestek 氏は同じ日、OSD は *"can be gamed to do exactly the opposite of what the goals and purposes of open source software are"* と述べた。`against.md` #130 の天井はここから来ている。向けられた先は、OSD の字句を満たしながら自由を狭める提出で、ACD は何も狭めない。**⚠ 逆側: 裁量の範囲は限定されていない。ACD は *"novel devices"* にあたり、自由を狭めないことは裁量の外に出る理由にならない。**

**(3) 同じ人が理由を書くと述べた。** Chestek 氏 2019-06-01: *"I am strongly opposed to any "because we say so" standard of license approval."*、*"I expect to be providing a rationale document about the OSI's decisions on license approval."* 2019 年以降の理由書（§2d・§2e）の出発点である。個人の資格の発言で、規則ではない。

**(4) 決定に至る提出は多くない。** Fontana 氏 2019-05-26: *"Of the licenses formally and informally submitted for approval, most never make it to a board decision."*、*"the licenses that tend to make it to a board decision are relatively uninteresting (from a commercial/community perspective) and non-controversial"*。BSD+Patent が通った理由も *"takes noncontroversial, widely used language"* と述べる。**⚠ ACD の本文は広く使われた文を借りていない。** 借用しないことは他所で有利に数えたが、ここでは逆に働く。

**(5) 通知のうち、いまのページに無い文がある。** 通知は *"discussion of substantive issues off-list is not recommended"* と述べ、提出者が off-list の問いに答えるときは *"encouraged to copy the license-review list also on their response after redacting the identity of the person sending the communication"* と勧めた。公開の場での開発も勧めている（*"We recommend that you carry out your license development process on a publicly viewable venue (preferably one where collaboration is also possible) and regularly seek views on license-discuss."*）。ACD の開発はこの形である。いまのページに残るのは *"we also encourage license submitters to ask for advice on the license-discuss list before formally submitting a license"* までで、どちらの文も現行の規則としては引けない。ただし委員会が見るのはリストなので、off-list で答えた内容は、提出の本文で述べ直さないと委員会の記録に入らない。

## 3. 🔴 14 か月後の process 頁でも、その区別の説明を確認できなかった

同じ議事録の次の文はこう続く:

> *"The License committee will **articulate the difference between "reject" and "not-approved"** and
> submit changes that clarify this and **other non-OSD criteria** on the License process page
> **before the next board meeting**."*

**2026-09-13 15:00 JST に process ページを実測した結果**:

| 語 | 出現 |
|---|---|
| `prolifer`（proliferation 等）| **0** |
| `not-approved`（状態としての）| **0** |
| `non-OSD` | **0** |
| ページの自己申告 last modified | **March 13, 2024** |

**「次の理事会まで」と述べられた帰結の区別は、この日の process 頁では説明を確認できなかった。**

**そしてこれは 1 件ではない。** 2026-01-16 の議事録にも同じ形がある ——
*"BarrerSoftware License **will be withdrawn** as it is a non-commercial license. **We have to update
the list of common problems with licenses to make it clear that non-commercial licenses will be
withdrawn**."*
**拒否理由ページを実測すると、`Non-commercial and ethical clauses` の項は在るが、
それが*否決*ではなく*取り下げ*になると述べる文は無い**（同ページの `withdraw` の唯一の出現は
cookie バナーである）。**ページの自己申告 last modified は March 12, 2024** ——
**この指示より 22 か月前である。**

**⚠ 一般化しすぎない。** この観測で言えるのは、**指定された 2 つの頁では、その時点に、指示された帰結の区別を説明する文を確認できなかった**ことまでである。
**OSI のページ全般が古いとも、指示が無視されたとも述べない**（別の公開経路や内部での進行は、この語の検索では確かめていない）。
公表された手続きと、その後の委員会・理事会の個別記録を合わせて読む必要はあるが、**語の不在から追加基準の不在を導かない。**
（`duplicative` は 1 回出るが *"Purpose of the process: Discourage duplicative and poorly written
licenses"* で、**2024 年から在る文言**である ——**懸念は目的として公表されているが、
この語だけでは帰結の状態がどう定義されているかまでは分からない。**）

**2026-11-30 訂正:** 旧文の「非 OSD 基準は公表されていない」は広すぎた。[review-process の新規ライセンス基準](https://opensource.org/licenses/review-process) は、OSD 適合に加えて再利用性・構造的優遇・曖昧さ・明晰さ・適用の変化・遵守可能性・gap・完全な本文の 8 条を公表している（`ACD-1.0.review-rules.md` §1.70）。上の 2026-09-13 の語数表はその日の検索記録として残すが、`non-OSD` が 0 件であることは、これらの基準が無い証拠ではない。2025-07-18 の議事録が求めた説明の明確化と、既に公表されている追加基準の存在を分ける。

**これが提出戦略に効く。** 我々は**公表された基準**（8 条の standard / OSD / 拒否理由ページ /
提出要件）を原典で読み、1 項目ずつ当ててきた。加えて、**「重複かつ未使用なら保留」という
運用上の帰結は、取得した process 頁で説明を確認できなかった。** 8 基準に対する自己評価だけでは、
この個別記録への答えにはならない。委員会・理事会の記録も照合し、その観察を「追加基準は未公表」へ一般化しない。

**打てる手は 1 つだけある** ——**先に自分から名指しする。** #84 への答え
（「この類型に 1 件足す費用が低い」・`comparison.md` §1）は既に書いてあるが、
**それは「重複」への答えであって「重複 かつ 未使用」への答えではない。**
**後者は B2 と結ばれており、B2 は AI には解けない**（採用の捏造は失格事由・制御できるのは
discoverability だけ）。**ここは「答える」ではなく「知っていると示す」ことしかできない。**

## 4. 🔴 応答しない提出者は、理事会の議決なしに却下できる（2026-05-22）

> *"Motion: Carlo moves that the Open Source Initiative Board of Directors **authorize the License
> Committee to reject a license without Board approval when the submitter does not respond to
> requests for information or explain how they have responded to constructive feedback**."*
> Second: Thierry seconds. Result: All others approve.

process ページは以前から *"If they are not [responsive] … the license will be at **high risk of
rejection**"* と述べていたが、**2026-05-22 にそれが委任された権限になった。**

**我々にとっての意味を、正確に書く。** **いま危険が現実化しているわけではない**
——`license-review` に ACD-1.0 を出していないので、却下されうる係属中の提出が無い。
**だが条件付きの危険は実在する**: 2026-09-13 に確認したとおり、
**我々が `license-review` へ送った substantive なメッセージ 2 通は moderation に拒否されて届いていない**
（#128）。**リストの側から見れば、「送れていない」と「応答しない」は区別がつかない。**
**提出するなら、この経路が通ることを先に確かめる必要がある。**

**そしてこの帰結には、既に実例が 2 件ある。** 2026-01-16 の議事録 ——
*"QmDeve License and CinqXaero Open Source License are **likely to be withdrawn because of the lack
of communication with their submitters**."*
**取り下げの理由が、本文の欠陥ではなく「連絡が取れないこと」だけで記録されている。**
**2026-05-22 の委任は、この運用を権限として明文化したものである。**

**我々に当てはまる形を、正確に書く。** 我々は**沈黙していない** ——投稿し、5 問に当日回答している。
**だが我々の 2 通はリストに現れておらず、リストの記録だけを見る人には沈黙と同じに見える。**
**これは「不当に扱われる」という主張ではない**（誰も我々をそう扱ったという証拠は無い）。
**述べているのは、我々の側の記録と、リスト側から見える像が食い違っているという事実だけである。**

## 4a. 🔴 委任の最初の行使 —— 4 本を「起草の質」で却下し、うち 2 本は「直さずに反論した」ことが理由だった（2026-09-24・2026-11-15 に取り込み）

一次資料は `rounds/2026-11-15-osi-board-minutes-2026-09-24-snapshot.txt`（オーナーがブラウザから写した本文・無改変）。議事録の承認は 2026-10-23、頁の日付は 2026-11-13。

> *"The License Committee informed the board that according to the enabling motion to reject licenses under certain conditions passed in May 2026, the committee rejected the four following licenses:*
> *Project Tick General Public License, Version 3 (Poor drafting; no response)*
> *CompanioNation Public Licence, version 1.0 (Poor drafting; no response)*
> *Milenium License 1.0 (Poor drafting; argument without revision)*
> *Mutualist License (MutuaL) v1.2 (Poor drafting; argument without revision)"*

**§4 の読みを 2 点で直す。**

1. **却下の理由は「応答しない」だけではない。** 2026-05-22 の動議は *"does not respond to requests for information or explain how they have responded to constructive feedback"* だった。§4 は前半（応答しない）だけを我々の危険として書き、**後半（指摘にどう応えたかを説明しない）を読んでいなかった。** 4 本のうち 2 本の理由は *"argument without revision"* —— 応答はしたが、直さずに反論した。**応答しているから安全、ではない。**
2. **4 本すべての第 1 の理由が *"Poor drafting"* である。** 委任は手続きの不履行についての権限だが、行使された記録では、起草の質が先に書かれ、応答の形が後に書かれている。**起草の質の低い提出が、指摘に直した版で応えないとき**に、理事会の議決を待たずに却下される、というのが記録の読みである。

**ACD への当たり方。**

- **我々の凍結の規律と擦れる。** ACD は審査中の本文を直さず、欠陥を errata に記録して次版で直す（`FROZEN.md`）。提出した本文は変えられないという審査の側の規則（Chestek 氏 2026-01-23・`REVISION-PROTOCOL.md` のゲート 6b の根拠）とは合うが、**指摘に対して説明（`review-responses*.md`）だけを返し、直した版を出さなければ、記録の上では *"argument without revision"* と同じ形になる。** 直した版を出す経路（次版の確定と再提出）を、指摘を受けてから組むのでは遅い。
- **B1（法的レビュー）と B3（長さ）は、この経路で効く。** 却下の第 1 の理由が起草の質で、ACD は法律家の関与が無い（B1）。理事会の議決を経ない却下があるので、「理事会で議論されれば」という望みは置けない。
- **有利な面**: 4 本はどれも、応答しないか、直さずに反論した提出である。ACD の側は errata・試作・次版の草案という「直す」記録を公開で持っており、*"explain how they have responded to constructive feedback"* に答える材料は厚い。却下された 4 本と同じ形にならないことは、我々の側で選べる。

**この節が establish しないこと。** 4 本の本文や審査を我々は読んでいない（Project Tick の v2 までは `review-readings.md` §1.205・§1.206）。*"Poor drafting"* が何を指したかは議事録に無い。ModelGo / OpenMDW の決定はこの議事録に無い —— 載らなかったことは、決まらなかったことを意味しない（§0 と同じ規律）。

**§4b と §5 は 2 冊目へ移した（2026-12-15・ドシエ）**: 次の回（2026-10-23）は [`ACD-1.0.board-decisions-2.md`](ACD-1.0.board-decisions-2.md) の §9、公開 12 回で読める決定は §10 —— 本文は 1 字も変えていない。この冊が Check 52 の advisory（753 行）を越えたので、外から節番号で引かれていない節を選んで移した（§4a は 20 か所から引かれるので残した）。

## 6. 有利な事実（同じ規律で書く）

**(1) AI/ML 向けライセンスは審査対象であり、承認されうる。** 2025-07-18 に理事会が確認している ——
*"when reviewing a license for an OS model, the committee can still **review the license against the
OSD and standard license criteria**, independently of the fact that the system can conform to the
OSAID or not"*、そして *"**When licenses aimed at AI/ML projects are approved**, OSI will clearly
communicate the difference between a license approval and OSAID compliance."*
**「承認されるとき」と書いてある。** OSAID 適合は承認の条件ではない（#62 の関心事に対する答え）。〔2026-12-22 補い（ドシエ・§1.569）: 言い過ぎだった。McCoy Smith 氏は 2026-08-28 に、AI 向けのライセンスは OSD と OSAID の両方で評価すると書いた（リストの通）。理事会の議事録 2025-07-18 は OSAID とかかわりなく OSD でも審査できると言うだけで、OSAID を当てないとは言っていない。両側は `SUBMISSION-MATERIALS.md` の「OSAID 1.0 との関係」の行〕

**(2) 固有名詞を持たないことは、委員会が実際に気にしている性質である。** 2025-10-17 に理事会は
**「委員会が任意のライセンスを genericize（固有名を placeholder へ置換）する権限」を、
追加の理事会投票なしに**与えている ——きっかけは *"a license that was identical to the BSD-LBNL,
except for the names of the departments"* だった。**提出パケット §4b（本文の固有名詞 0・置換テキスト 0（§16.1 の推奨 notice の雛形 1 欄 `<location of this file>` を除く —— 採用者が自分の notice に書く欄で、本文は編集しない）・
採用に本文編集が 1 箇所も要らない）は、我々が思いついた論点ではなく、
委員会が現に手を動かしている論点である。**

**(3) CC0 が止まった理由は、議事録が述べている（2026-11-06 に足した）。** 2012-03-07 の License Committee の報告は *"Recommend disapprove, due to clause 4a"* と述べ、Chris DiBona 氏の *"I don't think that any new licenses should be approved unless they include patent clauses"* を載せる（`rounds/2012-03-07-osi-board-minutes-cc0-outcome-observed.txt`）。§8 はこの理由に直接当たる。**⚠ 逆側**: 同じ報告は学術の利用者について *"the patent exception is important to them"* と述べる。特許の除外を望む利用者が居たという記録である。

**(4) 増殖の害は「行き止まり」で測られたことがある（2026-11-06 に足した）。** 2007-11-07 の議事録は、再ライセンスを許す SimPL について *"it does not create a licensing dead-end and thus does not exacerbate the negative aspects of licensing proliferation"* と述べ、それを承認の理由にしている（`rounds/2007-11-07-osi-board-minutes-simpl-dead-end-observed.txt`）。§4.5 は Work をどの条件でも出せるので、#84 の費用の側への答えになる。**⚠ 逆側**: 19 年前の 1 件で、SimPL の再ライセンス先は GPL に限られていた。2013-05-01 の議事録は *"we have no written rules about non-proliferation"* と述べていて、その後 2025 に理事会が重複の扱いを述べた（§2）。

## 8. 2005〜2026 の 36 回から出た決定（2026-09-20 取得）

**動議は理由つきで記録されている。** ACD に当たるものを、有利・不利の両方で並べる。

### 8.1 🔴 **WTFPL の拒否推奨と、Fair License との重複による最終決定（2009-03-04）**

Licensing Committee の拒否推奨が理事会の議事録に逐語で入っている。これは後に続く最終動議とは区別する:

> Title: WTFPL … Comments: **It's no different from dedication to the public domain. Author has
> submitted license approval request — author is free to make public domain dedication.**
> Although they agree with the recommendation, Mr. Michlmayr notes that **public domain doesn't
> exist in Europe.** Recommend: **Reject**

**この後にある最終決定を落としていた（2026-11-30 訂正）。** [公式議事録](https://opensource.org/meeting-minutes/minutes20090304) の続く審議では、Michlmayr 氏が公有に関する理由に同意しなかったと記録され、**Fair License との重複を理由に拒否する動議が全会一致で可決**されている。最終動議の短い抜粋は `rounds/2009-03-04-osi-board-minutes-wtfpl-final-motion-excerpt.txt`。

したがって、先の委員会報告を「献呈だけは承認しない」という理事会の決定理由に置き換えない。この先例が直接示すのは、既存ライセンスとの重複が拒否の理由になったこと（B10）。欧州についての留保は構造を考える材料として残るが、ACD の §4 が最終決定への回答になったとは言えない。

**WTFPL に許諾の文が無いという従来の比較も訂正する。** [公式本文](https://www.wtfpl.net/about/) の条 0 は Work のコピー・頒布・改変に包括的な許しを述べる。ACD は §3 / §4 / §5 を分けて明示するが、相手に許諾が無いことを差としない。この比較は特定法域での有効性を判定するものではない。

**2026-11-16 に足した —— 却下の時の委員長自身の理由（`review-readings-6.md` §1.458・portfolio-9b）。** Russ Nelson 氏 2009-03-14（`license-review`・委員会報告の改訂の会話）[*"The only (ONLY) reason to write a license rather than putting your software into the public domain is because you plan to sue at least one of your users eventually."*](rounds/2009-03-license-review-wtfpl-nelson-no-reason-to-exist-observed.txt#L24-L26)、*"The WTFPL is impossible to violate, since I can do whatever the fuck I want. Thus, it is a license with no reason to exist, and a license which the OSI has no reason to approve."* ACD も §10.1 で条件を課さないので、同じ問いがそのまま向く（違反しようのない文書を、なぜ公有への献呈でなくライセンスとして書くのか）。**ACD の答え**: 公有への献呈が効かない法域が在り（`jurisdictions.md`）、§4 はその場合にも働く独立の許諾である —— 訴えるためではなく、献呈が届かない所で受け手に許しを残すためにライセンスの形を持つ。**逆側（同じ重さ）**: この理由は同じ委員長の個人の言い方で、その後に委員会は違反しようのない文書を通している —— 2015 年の FPL（0BSD）は「WTFPL と本質的に同じ」と言われたまま 8 対 0 で承認され（下の §8.6）、2020 年には MIT-0 と Unlicense が承認された。同じ Nelson 氏も 2008-01 の委員会報告で、バイナリで表示を求めない Boost を承認へ勧めていた。

**2026-11-23 に足した —— 同じ委員長の 5 日後の理由（`review-readings-6.md` §1.459・portfolio-d7）。** Nelson 氏 2009-03-19（`rounds/2009-03-license-review-wtfpl-nelson-three-things-a-license-can-do-observed.txt`）*"Would it be approvable? No.  It serves no purpose.  Yes, a license CAN be used to disclaim warranty, but this one does not.  Yes, a license CAN be used to deny use of a trademark, but this one does not.  Yes, a license can require that you keep its terms constant, but this one does not."* ACD-1.4 は前の 2 つを持つ —— §13 の保証の否認と、§11.1 の「商標の権利を与えない」。**3 つ目が何を指すかは原文から決まらない**（次の文 *"This license does nothing to protect the licensor"* は、3 つを licensor を守る手段として挙げたことだけを示す）。(i) WTFPL 自身の *"changing it is allowed as long as the name is changed"*（ライセンスの文の改変）を指すなら、ACD-1.4 の §16.4 も *"A modified text may be distributed under a different name"* で同じ型である。ただし §16.4 は名と識別子の側を WTFPL より強く固定する —— "Autonomous Commons Dedication" を含む名と "ACD-" に数字が続く識別子の族の全体で改変した文を配れず、Steward の例外もまだ使われていない版番号に限られ、目的を *"so that each name and identifier in this family continues to denote one fixed text"* と書く。「同じ名の条項が変わらないこと」を指すなら、ACD はそれを満たす側に在る（有利な面）。(ii) 受け手が再配布するときに同じ条項を保たせることを指すなら、ACD は §10.2 で表示を外すことを許すので持たず、WTFPL と同じ側に在る。**逆側（同じ重さ）**: 同じ通の *"This license does nothing to protect the licensor, and gives the licensees all permissions."* は、後半（受け手に全ての許可を与える）が ACD に当たる（§10.1 は You に条件を課さない）。前半（licensor を守るものが何も無い）は、上のとおり §13 と §11.1 が在るので、そのままは当たらない。上の 03-14 の理由と同じく、これは委員長個人の言い方で、理事会の最終動議は Fair License との重複による拒否だった。3 つの「できること」を理事会の採用した理由として扱わない（§1.459 の establish しないこと）。

**2026-12-28 に運んだ —— 許諾が付くと「ライセンス」になる、という参加者の読み（`review-readings-6.md` §1.463）。** Rick Moen 氏 2012-01-02（`license-review`・CC0 の提出の直前）は、CC0 を公有の宣言に許諾の備えを付けたものと説明し、[*"It is also a _licence_ because of the second half."*](rounds/2012-01-license-review-four-corners-moen-cc0-fallback-observed.txt#L122-L123) と書いた。**有利の側**: ACD の §4 も、献呈だけの文に足りないとされた許諾を持つ。**逆側**: 同氏は決める側ではない。CC0 は、この形を持っていても、特許の留保をめぐる議論の中で取り下げられ、承認に至っていない。そして ACD-1.4 の §4.4 は許諾を備えではなく §3 から独立に与えるので、同氏の説明とは構造が違う —— 形が同じだから通る、とは言えない。

### 8.2 🔴 **長さ・複雑さ・曖昧さが、承認でも却下でもない決議を生んだ（2017 秋 f2f・NOSA 2.0）**

> Resolved, That, **in view of the length, complexity, and ambiguities in the submitted drafts of
> the NASA Open Source Agreement version 2.0, it is the opinion of the OSI that the conformance of
> NOSA 2.0 to the OSD cannot be assured. OSI thus can neither approve nor reject the license**, and
> NASA is invited to submit a new draft of NOSA for consideration by the OSI.

**B3（長さ 4,896 語）と B13（審査者の理解コスト）が、抽象的な懸念ではないことを示す決議である。**
**「OSD に適合しない」ではなく「適合を確かめられない」で止まっている** ——
`review-rules.md` §1.82 が記録した Project Tick GPL の *"ambiguities in drafting make it
impossible to determine whether or not it complies with the OSD"* と**同じ構造**で、
指摘の後の扱いは異なる。2017 年の NOSA 決議は新しい草案の提出を招いた。2026 年 2 月の Project Tick GPL では、理事会は曖昧さを理由に提出を否決する動議を採択した（[議事録](rounds/2026-09-13-osi-board-meeting-minutes-2025-06-to-2026-06.txt#L51)）。
**⚠ 逆側**: NOSA は**条件と義務を持つ長い契約**で、ACD は §10.1 により条件を持たない。
**長さの由来が違う**（あちらは義務、こちらは説明）。**だが「読んで確かめられるか」は同じ問いである。**

### 8.3 第 3・第 4 の帰結が、20 年にわたって使われている

| 年 | 文言 | 帰結 |
|---|---|---|
| 2005-03 に Nelson 氏が引いた議事録（会議の年は不明）| *"we decided that even though it was open source, the differences were not significant enough to approve it outright. We resolved to send it back and ask him to use the BSD license. If he refuses, we'll re-consider approving it."*（Wonka Public License）| OSD に適合しても承認せず、BSD を勧めて戻した（#302）|
| 2007-06-06 | *"we **decline to approve at this time** and suggest that the committee in future consider compatibility for licenses that advertise simplification"*（Simple Public License）| 承認でも却下でもない |
| 2008-05 | *"return the UOML License to the submitter for justification due to similarity to the SISSL"* | 類似を理由に差し戻した |
| 2009-03-04 | *"Discussion continues, but Bruce says **'Deny approval' because the benefits aren't worth the cost**"*（TGPPL）| **費用対効果**で語られている |
| 2017 秋 | *"can **neither approve nor reject**"*（NOSA 2.0）| 上記 |
| 2025-07-18 | *"could stay in a status where it is **not approved** if it is duplicative and not used by a project"* | §2 |
| 2025-09-11 | *"voted to \*defer\* any recommendation"*（Tiwaz・委員会）| §2c |

**「承認か却下か」で数えてきた我々の分布は、20 年分の記録に対して粗すぎた**（#139 の続き）。

### 8.4 翻訳は、3 か月前に方針として閉じられた（2026-06-29）

> Motion: McCoy moves to adopt a policy that **the board will not approve translations for approved
> licenses.**

同じ回に、**キリル文字表記の露語ライセンス名**の 1 件が
*"as this is a translation of the ISC license which is already approved"* として却下されている。
（**名前はここに書き写さない** ——`rounds/` の逐語保存には在るが、Check 450 は日本語テキストへの
別スクリプト混入を BLOCKING で止める規約で、**その Check 自身の注記が同じ理由で同じ扱いをしている。**）

**ACD-1.0 §16.5 は翻訳を「改変されたテキストではない」として名称の下での頒布を許す。**
**この方針は「翻訳を承認しない」であって「翻訳を禁じる」ではない**ので §16.5 に矛盾はしないが、
**原版が承認済みであれば、その翻訳を別途承認する対象から外す方針である。** [議事録](rounds/2026-09-13-osi-board-meeting-minutes-2025-06-to-2026-06.txt#L71)は、訳の妥当性を理事会が認証・確認する難しさを理由に挙げる。未承認の原版と翻訳を一緒に提示する場合の手順は、この決議では定めていない。
**⚠ 我々は翻訳を提出していないし、する予定も無い。** ここに書くのは、**方針が新しく、
かつ「既に承認済みのものと同じ」を理由に却下した直近の例だから**である（§8.1 と同じ族）。

### 8.5 有利な事実 —— 分類は柔らかく、承認の側で使われている

2023〜2026 の動議は **"in the special purpose category" / "in the International category" /
"in the legacy category" / "as a regular license"** と、**category を付けて承認している。**
`review-rules.md` §1.102 の `keywords` は、この category がそのまま機械可読に出ているものである。
**カテゴリは否決の道具としてではなく、承認の粒度として使われている。**
**⚠ 逆側**: §8.1 が示すとおり、**同じ分類感覚が却下側にも働く**（*redundant* / *duplicative*）。

### 8.6 🔴🟢 **0BSD の決定記録を読んだ —— #84 が引いている当のライセンスである**

**`board_minutes` が指す 2015-10-14 の議事録は、0BSD（提出時の名は Free Public License 1.0.0・
提出 2015-08-30 / 承認 2015-10-14）の審議そのものである。** 逐語:

> **Free Public License** Similar to CC0, getting at quasi-public domain, where there is a license
> with no conditions **Cannot be argued to violate OSD, appears more permissive that MIT**, i.e.
> no copyright notice required nor required to include license text. Review has focused about
> issues from a policy perspective: requireing preservation of copyright licenses and text.
> **Without such, users would not know who copyright holder is.** One benefit is that it
> **re-uses existing lanuage from existing and understood licenses (basically the ISC License)**.
> **This might be a thought experiment–is it really going to be used?**
> **Essentially the same as the WTFPL license.** **Should we consider criteria for use when
> assessing licenses.**

> Motion (Ricard): **Approve Free Public License 1.0.0** Second (Simon). … **Vote: 8 Yes; 0 No; 0
> Abstain.** **NOTE: we will have a review done to assess potencial harm to open source community
> with such a format.**

**（原文ママ。綴りの誤りも含めて直していない。）**〔2026-12-26 補い（採掘）: 本文の写しを `rounds/2026-12-26-osi-board-minutes-2015-10-14-snapshot.txt` に置いた。上の引用はその字と合う〕

**有利な点が 3 つある。**

1. **条件を課さないライセンスについて、理事会自身が
   *"Cannot be argued to violate OSD, appears more permissive that MIT"* と述べている。**
   **notice の保持を要求しないこと**まで名指ししたうえでの評価である ——
   `submission-reference.md` §3b が「実際に争われるのは OSD 7 だ」と書いた当の点に、
   **理事会側の言明が在る。**
2. **同じ席で *"Essentially the same as the WTFPL license"* と言われながら承認されている。**
   [2015 年の議事録](https://opensource.org/meeting-minutes/minutes20151014) は ISC 由来の理解された文言を利点として挙げるが、
   許諾の有無を 2009 年との決定的な差とは述べない（§8.1）。ACD の §3 / §4 の並存だけで、両決定の違いを説明できるとは推定しない。
3. **「本当に使われるのか」は問われ、そして承認を止めていない**（B2）。
   *"This might be a thought experiment–is it really going to be used?"*

**不利な点も同じ席に在る。**

1. *"Without such, users would not know who copyright holder is."* ——**notice を要求しない設計の費用**を
   理事会が明示している。**ACD §10.2 はさらに踏み込んでいる**（`against.md` の OSD 7 の項）。
2. *"Should we consider criteria for use when assessing licenses."* ——**2015 年に蒔かれたこの問いが、
   2025-07-18 の *"should the LC reject a license proposal that is valid but is not in use anywhere?"*
   へ育っている**（§2）。**B2 は 10 年かけて重くなった。**
3. **NOTE が付いている** ——*"we will have a review done to assess potencial harm … with such a format"*。
   **承認は、この形式への留保つきで出ている。**
   **⚠ 2026-11-07: そのレビューは行われている。** Richard Fontana 氏が 2015-11-12 にリストへ報告した ——
   *"In response to several comments from the license-review community concerning the FPL, the OSI obtained outside
   legal counsel concerning the legal and policy issues raised by 'ultra-permissive' licenses like the FPL which do not
   impose conditions on the licensee (particularly notice-preservation conditions)."*
   （`rounds/2015-11-12-license-review-fpl-outside-counsel-observed.txt`）。**OSI は ACD §10.1 と同じ型の問いに、外部の法律家の助言を取っている。**
   助言の中身は公開されておらず、有利だったかどうかも分からない。確かめられるのは、0BSD が承認のまま一覧に在ることだけである。
   FPL は短い許諾で、献呈も特許も持たないので、助言が ACD の条項に及ぶとは言えない。

**2026-11-07 追記 —— 投票の前日の委員会報告を読んだ。理事会は「使用の要素」を採らずに承認している。**
Richard Fontana 氏の報告（2015-10-13・`rounds/2015-10-13-license-review-fontana-committee-report-fpl-observed.txt`）:

> *"The license is clearly OSD-conformant. I do not find the policy objections to the Free Public License persuasive"*
> *"To me, the only reasonable basis of objection is that the license may be too 'immature' for OSI approval."*
> *"OSI has approved thought-experiment licenses before (e.g. the SimPL) as well as licenses that were not used prior to OSI approval (e.g. the UPL)."*
> *"Recommendation: Approval, or else OSI to adopt some formal maturity/real-world-use factor for approval considerations such that approval of this license would be deferred"*

提出者は個人で法律家ではなく、ライセンスはまだ使われていなかった。報告はそれを述べたうえで 2 択を示し、理事会は翌日 8 対 0 で承認した。
**これが ACD に最も近い先例である** —— 個人、非弁護士、未使用、条件なし。重複の問いにも答えがある。Berkus 氏の *"does the FPL offer anything which can not already be accomplished"* に、
Fontana 氏は *"there doesn't seem to be any proliferation concern with FPL. I think there's no other OSI-approved license like it."* と答えた（`rounds/2015-10-13-license-review-fontana-reply-berkus-fpl-observed.txt`）。

**逆側。** (1) FPL は ISC から 1 条件を除いた短い本文で、ACD は新しい長い本文である。(2) 同じ報告は SimPL について *"I am not sure the present-day OSI would be as happy to approve it"* と述べている。
(3) 2015 年に採らなかった使用の要素は、2025 年に留め置きの形で入った（§2・§2c）。(4) 重複の答えは 2015 年の FPL には使えたが、0BSD が在る今の ACD に使えるのは特許の 1 点である。 (5) Berkus 氏が同じ 1 通で挙げた懸念は §16.2 に当たる（#287）。
(6) **前例は委員会を縛らない。** 委員長の Russ Nelson 氏は 2008-05-26 に *"Precedent is a bad word to use."* … *"Translation: if we've made a mistake, don't expect us to repeat it."* と書いた（`rounds/2008-05-license-review-iggy-nelson-precedent-is-a-bad-word-observed.txt`・`review-readings-6.md` §1.460）。0BSD をこの節のように ACD の先例として読む形に当たる。McCoy Smith 氏は 2020-03-26 に *"Is it fair to deny approval of a license when there is precedent in an already-approved license for the same feature or concept in a newly-submitted license?"* を未決の問いとして挙げた（OSSNL の審査）。**同じ重さの逆側**: Nelson 氏の文の条件は *"if we've made a mistake"* で、委員会が誤りと見なした承認に掛かる。0BSD は委員長が *"clearly OSD-conformant"* と報告し、理事会が 8 対 0 で承認し（議事録の NOTE は、この形式の害の review を後に行うとした。OSI が外部の法律家の助言を得たことは 2015-11-12 に報告されたが、得た時期は書かれていない）、その後に MIT-0 も承認された。誤りと見なされていない承認には直接は当たらない。前例を引くときは「同じ型が承認された」ではなく「理事会が同じ論点（条件の無い許諾・notice の不要）を考えたうえで承認した」の形で書く（2026-11-23・portfolio-d7・6d の統合の指摘による）。 **2026-11-23 に足した（`review-readings-6.md` §1.462・portfolio-d7）**: いまの審査者も同じ向きで書いている。Carlo Piana 氏 2025-02-24（MGB 1.0）*"Finally, as it has been stated many times before, prior approval of similar language cannot be used as an argument to have another license approved. At most, it can serve as a discussion point. But there is no stare decisis here."*（`rounds/2025-02-license-review-mgb-piana-no-stare-decisis-observed.txt`）、Bruce Perens 氏 2025-11-05 *"OSI has approved some licenses that they regret, and thus makes it explicit that what they have approved previously is not a justification for approving a present license."*。**逆側**: Piana 氏は前例を *"a discussion point"* としては認めている。0BSD と MIT-0 を「理事会が同じ論点を考えて承認した」の形で、議論の点として引くなら、この読みの範囲に収まる。

### 8.7 我々の 3 大ボトルネックは、2005 年に「3 つの追加テスト」として提案されたものである

**2005-09-12 の議題そのものが *"1. Three New Criteria"* で、中身は
*"a. Uniqueness b. Re-useable c. Readibility"*（原文ママ）。**

> Admit we didn't do a good job of building support for the 3 additional tests. Craft a plan to
> build acceptance now. **Question of whether they should be in the OSD…** … **Mr. Radcliffe says
> we can establish any criteria we want to. Mr. Coar is worried about appearing arbitrary.** …
> Mr. Ghosh wants to let License Proliferation take up the application of the "Three Qualities"
> **as separate from the application of the OSD**. … maybe **shouldn't be an administrative
> criteria but rather a recommendation** to be put into "how to submit to OSI"

**B10（gap = uniqueness）/ `submission-reference.md` §4b（提出者専用でない = re-usable）/
B13（理解コスト = readability）は、偶然 3 つなのではない。** 2005 年に**OSD とは別の追加テスト**
として提案され、**OSD に入れるかどうかが未決のまま**残った 3 つと同じである。同じ議事録には推奨へ落とす案が在るが、同じ日の Eric S. Raymond 氏の報告は *"They are passed policy decisions of the OSI and are to be applied to all licenses submitted after they were passed in March 2005."* と述べている（2026-11-07 訂正。旧文は「「推奨」に落とされた」で、案を結果のように書いていた。読みやすさの水準は `against.md` #304）。

**有利**: **これらは OSD の条項ではない。** 2025-07-18 の理事会も
*"a license should be rejected only if it violates the OSD"* と述べている（§2）。
**不利**: *"we can establish any criteria we want to"* が同じ記録に在り、
**2025 年の「duplicative and not used なら not approved のまま留め置かれうる」がその実装**である。
**20 年かけて、追加テストは「却下の根拠」ではなく「承認しないまま置く根拠」として形を得た。****2026-11-09 精密化**: リストの側の記録（`review-readings.md` §1.168）では、2005-09-12 の理事会は、重複と読みにくさを指摘された 2 本（ACE License・OVPL）を却下せずに保留した。「承認しないまま置く」は 20 年かけて得た形ではなく、基準を最初に当てた日から在った形である。同じ日に Open-Realty License は却下されたが、形式上の理由はどちらの版を承認するかが不明なことだった。

**2026-11-12 追記 —— 3 つの基準は 2005-04-08 に OSI の声明として公表されていた。** `rounds/2005-04-license-discuss-proliferation-statement-observed.txt`（4 通）。list の参加者が OSI のウェブログの告知を写している: [*"From now on, approved licenses must meet three new criteria of being (a) non-duplicative, (b) clear and understandable, and (c) reusable."*](rounds/2005-04-license-discuss-proliferation-statement-observed.txt#L38-L38)（Joel West 氏 2005-04-11 の写し）。Russell Nelson 氏は翌日 *"All the traditional criteria for approving a license remain. Three new criteria have been added: template, new/unique, and humane language."* と説明し、増殖の委員会の長の Laura Majerus 氏は *"The three criteria are only for new licenses submitted going forward."* と書いた。Chuck Swiger 氏は *"At the moment, OSI certification no longer even reflects OSD-compliance."* と受け取った。

**読み。** 3 つの基準は、議事録の上の「案」ではなく、2005 年に新しい提出に当てる規則として公表されていた（上の Raymond 氏の報告と同じ向き）。一方で 8.8 節の 2013 年の委員長は「非増殖の成文の規則は無い」と述べている。2005 年の公表の文が 2013 年までに引っ込められたのか、規則と呼ばれなくなっただけなのかは、この追記では確かめていない。**不利な面**: 新しいライセンスに OSD の外の基準を当てた公表の記録が在る（B10・B13・提出者専用でないこと）。**逆側**: 2013 年の委員長と 2025 年の理事会は、OSD に違反するときだけ却下すると述べている（§2・8.8 節）。

**この追記が establish しないこと。** 声明の本文は list の参加者の写しで読み、OSI のウェブログの原本は開いていない。

**同じ回の採決（2026-12-24 に足した・`ACD-1.0.review-readings-14.md` §1.607）。** 3 つの基準を論じた 2005-09-12 の回は、続けて 9 本を採決した。承認 2・却下 3・延期 4 である。ACE は [*"duplicative, non-reuseable, was submitted before the extra criteria were created"*](rounds/2026-12-24-osi-board-minutes-2005-09-12-snapshot.txt#L63-L63) として延期され、OZPBL は [*"has been in the queue for a long time (10 months)"*](rounds/2026-12-24-osi-board-minutes-2005-09-12-snapshot.txt#L67-L67) として承認された。基準は、その日のうちに個々の提出へ当てられている。**逆側**: 基準ができる前に出された提出は、却下ではなく延期にとどめられた。重複と再利用できないことを挙げられた ACE がその後どうなったかは、この頁からは出ない。

### 8.8 「非増殖の成文規則は無い」は、2013 年に委員長が述べている

> Villa said that part of the reason CeCILL hasn't been approved in the past is that it feels like a
> violation of our proliferation report. However, **we have no written rules about
> non-proliferation** and it's otherwise a compliant license. … In the longer term, **put in
> concrete rules regarding proliferation**

**2013 年に「長期的に具体的な規則を入れる」とされ、2025-07-18 に理事会が
「まず License process ページで明確に伝えること」を求め（§2）、§3 が記録するとおり 14 か月後もそれは公表されていない。** **同じ項目が 13 年空いている。**
**⚠ これは怠慢の指摘ではなく、我々の予測に効く事実である** ——
**公表された基準を読み尽くしても、実際に使われる基準を読み尽くしたことにはならない**（§3 の再確認）。

### 8.9 「成功しそうか」は基準として使われてこなかった（2009-04-01）

> Bruce Perens doesn't think it will be successful, but **we've never used likelihood of achieving
> the author's goals as a criteria for license approval.**（SIL Open Font License 1.1・承認）

**B2 に対する、20 年の歴史側からの反証である。** **⚠ 逆側**: §8.6 が示すとおり
2015 年に *"Should we consider criteria for use when assessing licenses"* が提起され、
**2025 年の回答は、重複とプロジェクトでの不使用がそろう場合に留め置きうると述べている（§2）。**
**「使われてこなかった」は「今も使われない」を意味しない。**

**〔補い 2026-12-24・`ACD-1.0.review-readings-14.md` §1.606・採掘の指摘〕この項は、同じ頁から有利な 1 文だけを引いていた。** 上の文は 2009-04-01 の委員会の報告の評（[*"we’ve never used likelihood of achieving the author’s goals as a criteria for license approval"*](rounds/2026-12-24-osi-board-minutes-2009-04-01-snapshot.txt#L70-L70)）である。同じ頁の会長の報告は [*"I think we should be more confident in telling people “come back when you have a community of support”. Clearly the EUPL was an example of a license that did have a strong community of support–the European Community."*](rounds/2026-12-24-osi-board-minutes-2009-04-01-snapshot.txt#L51-L51) と書く。支持の共同体を持ってから来てほしい、という向きの文が、同じ回の記録に在る。**逆側**: 会長の文は 1 人の考えとして書かれ（*I think*）、採決も手順への取り込みも読んだ頁には無い。同じ回に承認された 2 本について、報告は共同体の支持を理由に挙げていない（§1.606 の逆側 1）。

### 8.10 カテゴリは棚であって門ではない —— 同じ 1 回で 3 つの動議（2024-09-20）

| 動議 | 帰結 |
|---|---|
| Open Source Protection License | *"does not conform to the OSD and assure software freedom and the license is therefore **not approved**"* |
| MIT-CMU | *"be **approved** … in the **Redundant with More Popular** category"* |
| Los Alamos National Labs BSD-3 Variant | *"be **approved** … in the **Non-Reusable** category"* |

**同じ会議で、OSD 不適合は承認されず、重複と非再利用は承認されている。**
**門は OSD で、カテゴリは棚である**（§2 の *"rejected only if it violates the OSD"* と整合）。
**`review-rules.md` §1.102 の `keywords` は、この動議の言葉がそのまま機械可読になったものである。**
**⚠ 逆側**: **棚に置かれること自体は費用**で、`submission-reference.md` §4b が
「提出者専用ではない」を論証しているのは、**その棚を避けるためである。**
**2026-12-25 訂正（issue 21551）—— この節の題「棚であって門ではない」は、記録より強い。** 重複が不承認の理由に書かれた記録が 2 つ在る。
**(1)** 上の会議の 2 か月後、委員会の Adversary Public License の理由書（2024-11-18・委員長 Chestek 氏）は、条件を前文へ移せば残りは MIT なので
[*"it should be considered redundant and rejected as such"*](rounds/2024-11-license-review-advpl-committee-rationale-tenets-too-vague-observed.txt#L70-L71) と書いた。理事会は [*"does not conform to the OSD and assure software freedom"*](rounds/2026-12-25-osi-board-minutes-2024-11-22-snapshot.txt#L23) と決議した（2024-11-22 の議事録）。
出されていない形についての文で、理事会がこの文まで採ったかは議事録に無い。**(2)** §8.1 の WTFPL（2009）は、Fair License との重複で不承認になった。
**5 件を並べた我々の読み（規則ではない）**: 既に使われている本文（MIT-CMU）や、作用に違いが在る本文は棚へ行き、作用する文が承認済みと同じ本文は断られる。0BSD は「WTFPL と本質的に同じ」と言われながら
承認された（§8.6）ので、線はきれいに引けない。**ACD への当たり方**: 数えられる差は作用する条（1.4 の §8.4）だけで、前文や §6.5 の説明は差にならない。使われている先は Steward 自身の 1 件である（B2）。

### 8.11 2004 年の委員会報告 —— 似たライセンスは「改善でない」が「望めば承認する」、使う人への引用の要求は使用の制限（2026-11-12 に読んだ）

`license-discuss` 2004-02-17、2004-11-08、2004-12-27 の委員会報告（`rounds/2004-license-discuss-committee-reports-observed.txt`）。委員長の Russell Nelson 氏が、審査中のライセンスごとに勧告と理由を 1〜3 文で書いた。2 月の報告について同氏は 2004-02-22 に *"The board voted on Thursday afternoon to accept the committee's recommendations."* と書いた。11 月の報告の時点では *"The board has not yet voted on the licenses."* で、12 月の報告で委員長は *"This report is slightly modified from the November report, which I did not submit."* と書いた —— 11 月の版は理事会に出されなかった。12 月の版は list に出された報告で、理事会に出されたか、議決されたかはこのスレッドに無い（2026-11-12 訂正。旧文は「12 月の版が出された」で、"which I did not submit" からの推論を事実のように書いていた。portfolio-aa の指摘）。下の表の 11 月の行は、12 月の版で変わっていないもの（MirOS だけが変わった）である。

| ライセンス | 勧告と理由（逐語） | ACD への当たり方 |
|---|---|---|
| Simple Permissive License（2004-02） | *"This license is intended to have the same legal effect as the MIT license, only be simpler to read.  Thanks, but that doesn't make it an improvement.  We will approve it if the author simply insists, but we officially discourage the proliferation of substantially similar licenses."* → disapproval | 両方の面。既存と同じ効果の新しいライセンスは改善とみなされず、増殖は公式に抑えられた。同じ文で、提出者が望めば承認する、とも書かれた —— 抑制は OSD の外の理由で、門ではなかった（8.10 と同じ）。提出者の Zooko 氏が *"it seems that brevity in a license is not valued"* と書くと、委員長は *"particularly when you're talking about a license which is well understood like the MIT license."* と答えた。ACD は MIT と同じ効果ではない（B10 の gap）が、その差が「改善」と読まれるかは審査者の判断である |
| Wilhelm Svenselius Open Source License（2004-02） | *"This license, while seeming to comply with the OSD, isn't sufficiently different from the GPL or OSL.  It's shorter, but in spite of its length, the GPL is reasonably well understood, so the WSOSL's shortness is not an improvement."* → disapproval | 不利な面（B10）。よく理解された既存のライセンスが、短い新しいライセンスより重く見られた。長さについては両方に読める —— 短さは改善と数えられず、長さそのものは理由にされていない（B3） |
| Linisys Open Source License（2004-02） | *"Not different enough from any existing license.  We should send it back to them suggesting that they use an existing license.  If they simply cannot, and must have this license, then we will approve it upon resubmission."* → remand | Simple Permissive License と同じ二面 |
| EU DataGrid Software License（2004-02） | *"It's a clever and innovative license which we should approve."* → approval | 有利な向き。新しさが承認の理由として書かれた |
| Apache License 2.0（2004-02） | *"They tried introducing a defensive patent license clause, but too many people shot at that flag."* → approval | 承認された 2.0 も、特許訴訟を起こした者への特許の許諾を終わらせる条を持つので、ここで退けられたのは提出の途中の広い防御条項である。ACD は終了を持たない（§10.4）ので、防御の条をめぐる反対には当たらないが、防御の条が無いことを欠けているとみる審査者はいうる |
| Academic Citing License（2004-11） | *"the requirement to cite the software is a restriction on use rather than distribution.  Since we very much want to keep that camel's nose out of the tent, we should reject this license, well-intentioned though it is."* → rejection | 有利な向き。使う人に引用（帰属）を求めることは使用の制限として退けられた。ACD は帰属を求めない。Jan Dockx 氏は反対したが、Ernest Prabhakar 氏は、使う人に表示を求めると、間接に使ったかどうかの判断が限りなく難しくなりうる、と委員長の側に立った |
| Educational Community License（2004-11） | *"I think that it's just not that unique a license, however it's clear that they have thought carefully about the terms although perhaps not so carefully about license proliferation."* → approval | 独自でなくても、条項を注意深く考えたことが承認に足りた |
| MirOS Licence Template & OpenBSD License Template（2004-11） | *"Both these licenses are obviously open source, they are trivial changes from the BSD license, and yet the authors insist on using them rather than the BSD license."* → *"approval, reluctantly."* | 11 月の版は、2 月の「望めば承認する」を勧告として使った形だった。12 月の版では勧告が *"rejection because not submitted in proper form.  If submitted in the full form, then approval."* に変わった。提出者の Thorsten Glaser 氏は 2005-02-06 に、形の何が足りないのか返事が無いと書いた（*"talking to a wall is frustrating."*）。OSI の一覧の MirOS の承認日は 2008-09-10 である（`review-readings.md` §1.167） |

**読み。** 2004 年の委員会は、OSD への適合を門にし、似たライセンスの増殖を公式に抑える理由として書きながら、提出者が望めば承認する、と同じ文に書いた。ACD にとって、門の側は OSD への適合（`submission-osd.md`）で、抑制の側に当たるかは、ACD が既存と「十分に違う」と読まれるかである（B10）。使う人への引用の要求を使用の制限として退けた 11 月の勧告は、ACD が帰属を求めないことと同じ向きである。

**この節が establish しないこと。** どれも 2004 年の委員長の報告で、理事会が受け入れたと書かれているのは 2 月の分だけである。12 月の版が理事会に出されたか、議決されたかは読んでいない。いまの手続き（2019 年以降・2h 節）とは時代が違い、2004 年の「望めば承認する」がいまも使われるとは言えない。

## 7. この文書が establish しないこと

- **公開分が不完全**なので、上の件数は「公開されている範囲で」に限られる。**母数は分からない。**
- **議事録は決定を記録するが、議論を記録しない。** 理由が書かれた否決は 4 件で、
  残りは動議の文だけである。**理由の分布をここから読んではいけない。**
- **§2 の「両立する読み」は我々の読みであって、OSI の説明ではない。**
  *"reject"* と *"not approved"* の区別は**まだ公表されていない**（§3）ので、
  **区別の内容を我々が確定させることはできない。**

§9 からは `ACD-1.0.board-decisions-2.md` に続く（この file が advisory 700 行を越えたため・2026-11-15）。
