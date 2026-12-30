---
file: LICENSES/ACD-1.0.review-corpus.md
audience: 次のセッションの実装者（一次読者）/ OSI license-review participants / 監査人
last-updated: 2026-12-30
canonical-ref: LICENSES/ACD-1.0.review-precedents.md (個別スレッドの読み・§1.45〜§1.66) / LICENSES/ACD-OSI-BOTTLENECKS.md (canonical なボトルネック一覧) / LICENSES/AS-OF.md (外部事実と検証日)
---

# `license-review` アーカイブ**全体**から測ったこと（§1.67 以降）

**この file は `ACD-1.0.review-precedents.md` から 2026-09-13 に切り出した。** 分けた理由は
行数ではなく**種類**である —— `review-precedents.md` は**個別スレッドを読んで得た指摘**（§1.45〜§1.66）、
本 file は**アーカイブ全体を取得して数えたこと**（基準・規則・結果・所要日数・手続きの実態）である。
**前者は読みで、後者は測定である**（`against.md` #131 ——**測定を読みに優先せよ**）。

**節番号は動かしていない。** §1.67 は §1.67 のまま、この file にある ——
**既存の参照をすべて有効に保つため**（`comparison.md` → `review-precedents.md` の分割と同じ規約）。
**新しい節をどちらに足すかの規則**: **個別スレッドの読み → `review-precedents.md`、
アーカイブ全体の測定 → 本 file。**

**取得物の共通仕様**: `license-review` **2024-01〜2026-09（33 か月）**、`license-discuss`
**2024-01〜2026-09（30 か月・3 か月は投稿ゼロ）**。ブラウザ相当の UA で月次 `.txt` を取得し、
**折り返しヘッダを先に展開してから**解析している（#99 の教訓）。

## 1.67 委員長と委員が述べた「承認しない／受け入れる」規則の全数（2024-01〜2026-09）と、ACD-1.0 の当たり方

> **⚠ 2026-09-21 に見出しを「委員会が実際に述べた」から「委員長が述べた」へ狭めた（#188）。**
> **⚠ 2026-10-17 に「委員長と委員が述べた」へ改めた** —— R5（2026-04-18）の時点で Chestek 氏は委員長ではなく委員だった（委員長の推移は `against.md` #186 の 2026-10-17 訂正注記）。
> **R2〜R5 は Chestek 氏の発言だが、そのメッセージに資格表示が在るかを確認していない。**〔2026-12-26 補い: R2〜R4 の 2 通は写しで確かめた。どちらも署名が *"(in my personal capacity)"* で、個人の立場である。R5 は未確認のまま〕
> リストの自動フッタは、明示の表示が無いかぎり**発言は発言者個人の意見**だと定めている
> （`review-rules.md` §1.103）。**確認していない資格で「委員会が述べた」と書いてはならない。**

**方法**: `license-review` の 2024-01〜2026-09（33 か月・804 通・111 スレッド）を取得し、
**引用行を除いた本文**から `OSI will/does not approve` / `OSI will accept` / `OSI requires` /
`cannot be approved` の形を全数抽出した。**名称検索ではなく形の全数列挙である**（#87 / #99 の
「名前で数えると母集団を数えたことにならない」を避けるため）。**得られたのは 5 件**で、
うち 4 件は Pamela Chestek 氏の発言である（R2〜R4 は委員長在任中の 2025-02、R5 は委員長任期の後に委員として述べた 2026-04 —— 委員長の推移は 2026-10-17 に議事録で訂正・`against.md` #186 の訂正注記）。

| # | 述べられた規則（逐語） | 出典 | ACD-1.0 の位置 |
|---|---|---|---|
| R1 | *"OSI **requires prior review by a lawyer** because there are things that a layman very likely cannot consider, not just to enrich lawyers (who mostly do this job **pro bono**, as we are doing now)"* | Carlo Piana 氏・2024-12-18・PBZC スレッド。**"in his own capacity" と自ら明記している。Piana 氏は OSI 理事**（`rounds/2026-09-13-osi-board-meeting-minutes-2025-06-to-2026-06.txt` の名簿 12 回すべてに在り、ライセンス承認動議に second もしている。**ただし確認できたのは 2025-06〜2026-06 の窓で、この発言の 2024-12 は窓の外である**） | **2026-11-06 訂正: 本人が同じ日に撤回している**（*"I stand corrected re: Pam's message on requiring legal review, bad choice of words on my side."*・#127）。以下は当時の読みである。 **⚠ 我々に不利。そして 2026-09-22 まで、我々はこれを誤った理由で軽く扱っていた（#186）。** B1 は委員長の *"recommended … not a blocker"*（同じ 2024-12 の PBZC スレッド）と Berkus 理事の同趣旨（2025-05）に依っている。**旧文はここで「委員長は委員会として述べ、Piana 氏は個人の資格と明記している」を根拠に disposition を据えていた。この読みは反転する** —— process ページは *"Board members and employees of OSI **may participate in license review in their individual capacity**"* と定めており、**"in his own capacity" は立場が低いことの印ではなく、理事が参加するときに付ける印である。** **disposition は変わらないが、支える根拠が変わる**: 同じページが *"**no one person, including a Board member, has the authority to approve or reject a license** nor require a change, no matter how strongly they may state their position"* と定めており、**個人か委員会かという我々の推論ではなく、公表された規則が B1 を precondition でないと言っている**（`AS-OF.md`「個人の発言はどこまで効くか」）。**さらに Piana 氏は同日に撤回している** ——撤回は、発言者が理事であるほど強い。**⚠ 2026-10-17 訂正 —— 旧文はここに「残る不利: 理事は理事会で票を投じ、委員長は投じない。つまり最も好意的な言明は、票を持たない人から来ている」と書いていたが、誤りだった。** 2024-12 の Chestek 氏は**理事（任期 2022-04〜2025-03）かつ委員長**で（理事会ページの月次スナップショット 2023-04〜2025-03 版 "Director, Chair of License Committee"）、交代時の議事録 2025-01-17 は委員長について *"The new chair should be part of the board"* と述べている。**最も好意的な言明も、票を持つ人から来ていた。** **⚠ この訂正は我々に有利な向きである**（だから軽く書かない）。**同時に逆側**: 2025-04 以降の Chestek 氏は理事ではなく **License Committee の委員**であり（議事録 2025-04-18 "invite McCoy Smith and Pam Chestek to join the license committee"）、**本ドシエが 2025-04 以降の発言として引く Chestek 氏の言葉は、いずれも票を持たない委員の発言である** —— 不利な言葉（2025-10 *"Which is it"* / 2026-06 *"excessively wordy"* など）も、有利な言葉（2025-12 *"I wouldn't reject the license for that reason"*）も同じ。一次資料は `claude/osi-oct-fetch-raw` の `fetch/2026-10-17/`（`minutes/`・`wayback/board/`・MANIFEST 観測メモ 59）|
| R2 | *"OSI will not approve licenses that are **not self-contained** because of the high likelihood that the added content will not comply with the OSD or OSAID"* | Chestek 氏・2025-02-14・ModelGo Zero License 2.0（書き足せる annex への指摘。[写し](rounds/2025-02-license-review-modelgo-zero-chestek-undefined-annexes-observed.txt#L39-L41)・署名は *"(in my personal capacity)"*）。**2026-12-26 訂正**: 旧文は提出の名を MGB 1.0 と書いていた。同じ日の R3・R4 が MGB 1.0 で、この通は別の会話である | **1.4 の条での答えは [`review-responses-clauses-2.md`](ACD-1.0.review-responses-clauses-2.md) の「§1.1 / §2.2 / §16.2」の節**（2026-12-26・issue 21660）。**実測では指定した 4 文字列は 0 件**（`http` / `annex` / `available at` / `incorporated by reference`）。ただし、語の不在だけでは意味上の外部依存や追加条件が無いことを証明しない。§2 の適用範囲・権限と §16 の notice を含め、許諾条件を外部文書や後日の変更へ委ねていないかを本文で確かめる |
| R3 | *"The OSI **will not approve a license that attempts to describe which claims are licensed and which are not by what type of rights the user is exercising** - they must be allowed to exercise them all"* | Chestek 氏・2025-02-14・MGB 1.0。MGB は特許許諾を「再現・派生に必要な範囲」に限っており、**ソフトウェアを実行するだけの人に許諾が届かない**ため OSD 6 違反と判断された | **当たらない。** §8.1 の限定は**行使する権利の種類**ではなく **Work との関係**である —— 出す版 1.4 の §8.1 は *"to make, have made, use, offer, sell, lend, lease, import, export, keep, possess, and otherwise practise or transfer the Work or anything derived from it"* を許し、届く請求項は *"that those acts would infringe"* で選ぶ。**"use" が入っているので、実行するだけの受領者にも届く**（MGB が落ちた当の点）。*(2026-12-24: ここは 1.0〜1.3 の語 *"would be infringed by making, having made, using, …"* を版を名乗らずに引いていた。結論は変わらない。同氏が続けて述べた「どの理論でも」には語で答えていない —— `SUBMISSION-MATERIALS-OBJECTIONS.md`)* |
| R4 | *"The OSI **will accept** a patent grant that is limited to only the claims that are **necessarily infringed by the patentee's contribution** (alone or in combination with the preexisting software) and temporally limited to only what was granted at the time of the contribution"* | 同上（R3 の直後・**本表で受け入れ得る限定を具体的に述べた発言**。[写し](rounds/2025-02-license-review-mgb-chestek-combination-temporal-limit-observed.txt#L87-L90)・2026-12-04 に足した。署名は *"(in my personal capacity)"*。組み合わせの時点の当ては `review-readings-8.md` §1.524） | **同一の限定ではない。** §8.1 末尾は *"where the infringement is caused by subject matter contained in the Work as made available by the Dedicator"* と因果を問うが、*necessarily infringed* と同じ範囲だとは示していない。作品外の要素との組合せと §8.4 の広がりも別に検討する（§1.79 の 2026-11-08 訂正）。**時点にも差がある**（*"now or in future"*）。許諾が広い方向の差であっても、発言が名指した形との一致や ACD の承認を確定しない |
| R5 | *"OSI will not approve licenses where the **title refers to a particular person, entity or software** or that have them 'hard coded' into the license (see **'Standard for New Licenses' para. 1**)"* | Chestek 氏・2026-04-18・CNPL-1.0（名称に "CompanioNation" を含むことへの指摘） | **通る。** 名称に人・団体・ソフトウェアの名は無く、**本文の固有名詞は 0 件・置換テキストも 0 件**（`submission-reference.md` §4b の実測）。**B6 が扱っているのは別の懸念**（"Commons" が CC/ODC の house mark と衝突しうること）で、**この規則そのものには当たらない** |

**同じ 2026-04-18 の CNPL への指摘には、規則の形をとっていないがもう 1 つ重要な点がある**:
*"The license does not grant all the rights under copyright, at least under US law. US law also
includes the right to **publicly perform and publicly display** … it is also **better practice not
to define the the grant by enumerating specific rights**, since those may be country-specific."* [sic: "the the"]
**ACD-1.0 はこの指摘の両方に対して逆側に立っている** —— §4.1 は列挙ではなく
*"all Covered Rights in the Work for any purpose whatsoever"* という**範囲による許諾**で、
§4.2 は *"includes, **without limitation**"* と明示したうえで
**"publicly display, publicly perform" を実際に含んでいる**。

**この節が意味すること（過大に読まないための注記）**: **R2 / R3 / R5 に「当たらない」ことは、
承認されることを意味しない。** これらは**失格の形**であって合格の条件ではなく、我々の 2 大弱点
（B1 法的レビュー・B2 実使用）はここでは 1 つも解消していない。**それでも記録する理由は 2 つ**
——**(a)** これまでドシエは「我々は OSD に適合すると考える」という**自分の推論**を積んでおり、
**委員会が実際に口にした規則に対して当てた記録が無かった**。**(b)** R1 は不利であり、
**探して見つかったのが有利な 4 件だけだったのではないことを、同じ表の中で示す必要がある。**

## 1.68 33 か月分の**結果**を数えた —— 承認 2 件・否決 6 件、そして承認された 2 件の輪郭

**方法**: §1.67 と同じ取得物（`license-review` 2024-01〜2026-09・804 通）から、
**理事会の決定を告知した本文**（*"the Board voted"* / *"declined to accept"* /
*"voted not to accept"* / *"the Board approved"*）を全数抽出した。**告知は委員長または理事が出す**。

| 結果 | ライセンス | 決定日 | 輪郭 |
|---|---|---|---|
| **否決** | Zeppelin Public License 1.0 | 2024-01-19 | 個人・新規 |
| **否決** | Adversary Public License 1.0 | 2024-12-20〔2026-12-25 補い（採掘）: 告知の書く会合の日。議事録は同じ決議を 2024-11-22 の頁に置く（`ACD-1.0.review-readings-14.md` §1.611 の (4)）〕 | 個人・新規 |
| **否決** | Berkeley Artistic License V5 | 2025-01-17 | 個人・新規 |
| **否決** | Python Statistics Calculator License | 2025-01-17 | 個人・新規 |
| **否決** | Accountable Resolver License | 2025-01-17 | 個人・新規 |
| **否決** | AFN License | 2025-09-04 | 個人・新規 |
| **承認** | **OSC License version 1** | **2025-03-21** | **弁護士が依頼者（ドイツ・ゾーリンゲン市）の代理で提出。MIT に、ドイツ法で有効な責任制限を足しただけの差分** |
| **承認** | **BSD-3-Clause-Open-MPI** | **2025-07-18** | **機関（Open MPI）。BSD-3-Clause の変種** |

**告知されたのは 21 の提出型スレッドのうち 8 件だけである** —— 残りは撤回・停止・告知なしで、
**「否決 6・承認 2」は決定の全体ではなく、決定として公表された分の全体である。**

**承認された 2 件について確認した特徴と、確認範囲**:

1. **既に承認されているテキストからの小さな差分である。** OSC は MIT ＋ 責任制限 1 段落、
   Open MPI は BSD-3-Clause の変種。**どちらも「新しい種類の道具」ではない。**
2. **背後に機関がある。** 市、あるいは大学連合のプロジェクト。
3. **OSC では起草または提出への弁護士の関与を確認した。** 提出者は *"on behalf of my client"* と
   書いており、委員長との往復はドイツ法の解釈についての専門的な問答になっている。
   Open MPI についてはこの節に同じ確認を支える資料を示していない。
4. **OSC の gap の述べ方は 1 点で、具体的である。** 主張は
   *"the versatile MIT license does not contain a limitation of liability that is effective
   under German law"* ——**特定の法域で、既存の承認済みライセンスの特定の条項が効かない**、
   というそれだけである。**3 か月・約 14 通で決定に至っている。**

**⚠ この節の数（承認 2・否決 6）は、同じ日のうちに §1.69 で訂正された。** 検出器が理事会の告知文だけを見ており、**委員会の Rationale Document を読んでいなかった**。**正しくは承認 4・否決 8・「新規ではない」1 である。**〔2026-12-27 訂正: 承認は 5 で、Blue Oak が落ちていた —— §1.69 の表と末尾〕 承認 4 件はいずれも既存テキストだが、その特徴が承認の原因であることや、ACD の結果を予測することは示していない。

**ACD-1.0 には、新規・単独著者・非弁護士・採用 1 件という弱点がある**（`against.md` #128）。
ただし、上の不完全な標本は各属性の独立した効果や承認確率を測っていないため、
**これを「否決側に一致する」という結果の予測へ置き換えない**。**同時に、gap の論の形は OSC と同型でもある** ——
「既存の承認済みライセンスが、ある領域で効かない」。**違いは幅である**: OSC は 1 法域の 1 条項、
ACD は ML/TDM・特許・機械生成物の 3 つを述べている。**この差は本文ではなく提出文で縮められる**
（B13・入口の設計）—— **本文は凍結中で触れないが、gap を 1 文で言い切る形は提出文の側の仕事である。**

## 1.69 §1.68 の数を訂正する —— 委員会の Rationale Document を読んでいなかった

**§1.68 は同じ日のうちに誤りだと分かった。** 検出器が拾っていたのは**理事会の決定を告知する
文面**（*"the Board voted"* / *"declined to accept"*）だけで、**委員会が list に投稿する
Rationale Document**（*"Resolved that it is the opinion of the OSI that …"*）を見ていなかった。
**同じ corpus に、決議は 11 件あった。** これは #87 / #99 と同じ形である ——
**当て方を変えたら母集団が変わった。**

**訂正後の全体（2024-01〜2026-09・決議と告知を合わせた）**:

| 結果 | ライセンス | 分類・理由（逐語の要点） |
|---|---|---|
| **承認**〔2026-12-27 に足した〕 | **Blue Oak Model License 1.0.0**（2024-01-19・告知は 2024-01-29） | **新しく起草された本文**。提出は [*"a new license"*](rounds/2023-11-to-2024-01-license-review-blue-oak-approval-observed.txt#L15)（公開から 5 年近く）、起草は提出者と [*"other experience open source attorneys"*](rounds/2023-11-to-2024-01-license-review-blue-oak-approval-observed.txt#L50)、広く使われる npm の依存が採用。理由書の写しは `rounds/` に無い |
| **承認** | **MIT-CMU License**（2024-09） | **"Redundant with More Popular" category** ——*"a simple license that grants full rights … without any restrictions"* |
| **承認** | **Los Alamos National Labs BSD-3 Variant**（2024-09） | **"Non-Reusable" category** ——*"a legacy license, already in use for a number of projects"* |
| **承認** | **OSC License version 1**（2025-03） | **"International" category** —— MIT と同等で、**ドイツ法に合わせた免責**。弁護士が市の代理で提出 |
| **承認** | **BSD-3-Clause-Open-MPI**（2025-07） | 機関・BSD 変種（告知のみ・rationale は corpus に無い） |
| 否決 | Zeppelin Public License 1.0 | **起草が粗く解釈問題を生む**。"contribution" が未定義で OSD 9 に触れうる |
| 否決 | Setup Tooling License 1.3 | 決議のみ（理由は corpus の抜粋範囲外） |
| 否決 | Open Source Protection License | *"Adaptations should respect the original Work's integrity"* / *"align with the original Author's vision"* → **OSD 6**。*"No reviewer was in favor"* |
| 否決 | Adversary Public License 1.0 | **MIT ＋ 7 つの追加条件** —— 条件として読むと**適用不能**になり複数の OSD に触れる |
| 否決 | Berkeley Artistic License V5 | **全コメントが否定的**・解釈問題・**題名が誤認を招く**（Berkeley 由来でも Artistic 由来でもない） |
| 否決 | Python Statistics Calculator License | **OSD 5**（経験ある開発者しか改変できない）と **OSD 6**（教育目的を差別） |
| 否決 | Accountable Resolver License 1.0 | §4.6 の**利用制限**（プライバシー）→ **OSD 6**。加えて起草が粗い |
| 新規でない | W3C Software and Document license 2023 | *"is not a new license"* —— サイト表記の修正で処理 |

**2026-12-27 訂正（issue 21713・Claude Duet）—— 承認は 4 でなく 5 で、うち 1 つは新しい本文である。** §1.68 の検出器は *"the Board voted"* や *"the Board approved"* の句だけを拾い、Stefano Maffulli 氏の告知（2024-01-29）[*"was approved and"*](rounds/2023-11-to-2024-01-license-review-blue-oak-approval-observed.txt#L454) [*"it's now published on OSI's website."*](rounds/2023-11-to-2024-01-license-review-blue-oak-approval-observed.txt#L455) を拾わなかった。2026-09-11 から 2026-12-27 まで、ドシエは「新規の道具は 1 件も無い」という読みを、この冊を含む 5 冊に置いていた。承認は [2024-01-19 の理事会の議事録](https://opensource.org/meeting-minutes/2024-01-19)に在り、同じ回が下の表の Zeppelin を断っている（2026-12-27 に取得の道具で読んだ・`rounds/` に写しは無い。`review-readings-7.md` §1.493 も同じ議事録を引く）。つまり**この窓の最初の回は、新しい本文を 1 本通し、1 本断っている**。
**動くもの**: 「新しい本文だから否決側に似る」とは言えない。本文が新しいことは、この窓でも承認を止めていない。**動かないもの**: Blue Oak は法律家が起草し、提出の時に既に広く使われ、ACD よりずっと短い。ACD-1.4 にはどれも無い（B1・B2・B3）。1 件の承認から、承認の見込みは出ない。§1.80 の最初のメールの長さなど、同じ検出器の 2 件や 4 件に依る数は測り直していない。

**否決の理由は 2 つの束に落ちる**: **(a) 条件・利用制限・差別**（OSPL / Adversary / PSCL /
Accountable Resolver）と **(b) 起草の粗さと解釈問題**（Zeppelin / Berkeley Artistic /
Accountable Resolver）。**題名の誤認**（Berkeley Artistic）が 1 件。

**ACD-1.0 の当たり方**: **(a) には構造上あたらない** —— §10.1 が条件を一切持たないので、
「条件として読むと適用不能」も「利用制限」も生じようがない。**(b) が我々の生きたリスクである**
—— 4,896 語・弁護士のレビュー無しで、**否決された「起草が粗い」3 件はいずれも我々より短い**。
**長さは明晰さと同じではないが、解釈問題は我々に最も起こりやすい失敗の形である。**
**題名は誤認を招かない**（由来を主張していない）。

**そして、この掘削でいちばん効く 1 件が出た。** **"Redundant with More Popular" は承認の
category である** —— MIT-CMU は *"redundant"* と名指しされたうえで **2024 年に承認されている**。
**つまり、既存と重複していることは承認の障害ではなく、棚の名前である。**
これは **#84（Rob Landley 氏「PD 等価は代替可能な唯一の類型で 0BSD がある。なぜもう一つ？」）に
対する、我々の推論ではない答え**である —— **リスト自身の運用が、重複を理由に落としていない。**
**2026-12-25 訂正（issue 21551）—— 「落としていない」は誤りである。** 上の表の Adversary Public License の理由書そのものが、条件を前文へ移した形について
[*"it should be considered redundant and rejected as such"*](rounds/2024-11-license-review-advpl-committee-rationale-tenets-too-vague-observed.txt#L70-L71) と書いている。表は「適用不能」の側だけを写していた。2009 年の WTFPL も
Fair License との重複で不承認になった（`board-decisions.md` §8.1）。言えるのは「重複と呼ばれても承認された例が在る」までで、「障害ではない」とは言えない（同 §8.10 の訂正）。
（**過大に読まない**: 重複が障害でないことと、承認されることは別である。MIT-CMU は
**既に広く使われている実テキスト**であり、我々は採用 1 件である。）

**同じ Rationale から、手続きについて 2 つ。** **(1)** Berkeley Artistic の理由には
*"the license submitter **agreed that a revision was advisable** … however, the license submitter
**only solicited others to revise the license and did not submit an amended version**"* とある ——
**「直すべきだと認めること」は、直したテキストを出すことの代わりにならない。** 指摘に同意したなら、
**改訂版はこちらが書いて出す**（`REVISION-PROTOCOL.md` §1 の ⑤⑥ に規則として足した）。
**(2)** 同じ決議の Exhibit A は、そのライセンスが *"Project:(project name here)"* のような
**空欄を持つ様式**だったことを示している —— **ACD-1.0 は固有名詞 0・置換テキスト 0**（§16.1 の推奨 notice の雛形 1 欄 `<location of this file>` を除く —— 採用者が自分の notice に書く欄で、本文は編集しない）
（`submission-reference.md` §4b）で、**採用に本文の編集を 1 箇所も要しない。** これは §4b が
「提出者専用ではない」ために書かれた測定だが、**同時に「様式ではない」ことの測定でもある。**

## 1.71 `license-discuss` を先に通すのは、例外である —— 20 件中 15 件が直接 `license-review` へ出している

**なぜ測ったか。** 我々は `license-discuss` に出しており、そこが沈黙のままなら
**「議論を経ずに本申請へ出すのは異例ではないか」**という懸念が残る。**測れる問いなので測った。**

**方法**（2026-09-11）: `license-review` 2024-01〜2026-09（804 通）と
`license-discuss` 同期間（**443 通・30 か月分**）を取得し、`license-review` に現れた提出ごとに
**その最初の投稿より前に `license-discuss` に同名の件名があるか**を数えた。
**⚠ これは名称一致であり floor である**（#87 / #99）。

| 先に `license-discuss` に出ていたもの（5 件） | 先行通数 | 最初の言及からの間隔 | その後 |
|---|---|---|---|
| MIT-CMU | 2 | 2 日 | **承認** |
| MGB 1.0 | 3 | 約 2.5 か月 | 否決・再提出・撤回 |
| Misty Foundation | 2 | 1 日 | 撤回 |
| OpenMDW | 5 | 約 14 か月 | 審査中 |
| ModelGo | 7 | 2 日 | 審査中 |

**残る 15 件は、`license-discuss` に一度も現れずに `license-review` へ出ている**
（Zeppelin / Setup Tooling / OSPL / Berkeley Artistic / PSCL / Accountable Resolver / AFN /
Los Alamos / ESA-PL / Milenium / BOS / PSF-2.0 / CompanioNation / NIST / UPD）。

**読み（過大にも過小にもしない）**:

- **直接 `license-review` へ出すのが普通の形である。** 我々が discuss を先に通したことは
  **必須の手順を踏んだのでも、異例なことをしたのでもない。**
- **先に議論したかどうかは結果を予測しない** —— 上の 5 件は承認 1・撤回 2・審査中 2 に割れる。
- **したがって「discuss が沈黙だから本申請へ出せない」は、この記録からは支持されない。**
  **同時に「discuss を通したから有利」も支持されない。** 提出文にはそのまま書く（§B.0 の沈黙版）。

**この測定の限界を、結果と同じ場所に書く**: **名称一致は floor であり、実例で外している。**
**2025-03 に承認された OSC License v1 は、この測定に現れない** —— スレッドの件名が
*"Request for a new license review"* で、**ライセンス名が件名に一度も出てこない**からである。
**同じ理由で、名前を件名に出さずに議論された提出は数えられていない。**

**副産物**: `license-discuss` には **2024-12 / 2025-01 / 2025-08 の 3 か月、1 通も投稿が無い**
（アーカイブの索引に月次ファイルそのものが存在しない）。**33 か月のうち 3 か月は完全な沈黙である**
——**沈黙を「我々に対する反応」と読んではならない**という #109 の基準率に、月単位の形を 1 つ足す。

## 1.72 提出から理事会の決定まで、実測でどれくらいか —— 中央値およそ 3 か月

**なぜ測るか。** 経路 B を採るなら「出してから、いつ答えが出るか」が計画の前提になる。
**これまで我々が持っていたのは 2 つの言明だけだった** —— McCoy Smith 氏
（**OSI 理事、そして 2026-02 頃から License Committee 委員長**。当該メールは *"[on behalf of the Licensing Committee]"* と付している。
**2026-09-22 にここを「委員長は Pamela Chestek 氏であり、McCoy 氏ではない」と訂正したが、その訂正のほうが誤りだった** —— 議事録 2026-02-20 が Berkus 氏の委員長職を過去形で労い同じ回で McCoy 氏が委員会の状況を報告し、2026-03-20 に *"McCoy reports for the Licensing Committee"*。2026-10-17 に再訂正・#186 の訂正注記）の
*"We work on a **two-month review cycle**"*（2026-08-28）と、process ページの
*"Decision date: due no later than the first Board meeting after \<提出 + 60 日\>"*。〔2026-12-23 訂正（採掘）: この句は process ページの語ではなく、委員会の理由書の書式の語である（例: Mulan の理由書 2023-09-13・`rounds/2023-02-license-review-mulanowl-open-works-observed-3of11.txt` の 117 行）。旧い process 頁（2023-03 の写し）は [*"No later than the next available Board meeting after the Decision Date"*](rounds/2026-12-23-osi-website-archive-2023-03-approval-page-snapshot.txt#L62-L62) と書き、いまの頁に Board meeting の語は無い —— `review-readings-13.md` §1.590〕
**どちらも規則であって実績ではない。**

**方法**（2026-09-11）: `license-review` 2024-01〜2026-09 の 804 通を**件名で正規化してスレッドに束ね**、
**各スレッドの最初の日付**と、**そのスレッド内で理事会の決定を告知した本文の日付**の差を取った。
**名称一致は使っていない**（§1.71 で floor だと分かったため）。委員会の理由書が
**提出日を明記している場合**は、そちらを提出日として採った。

| 日数 | ライセンス |
|---|---|
| 59 | BSD-3-Clause-Open-MPI |
| 83 | Python Statistics Calculator |
| 92 | Zeppelin Public License（理由書の提出日 2023-10-19 → 2024-01-19）|
| 93 | Accountable Resolver |
| 93 | Setup Tooling 1.3（理由書の提出日 2024-05-15 → 理事会 2024-08-16）|
| 109 | Berkeley Artistic V5 |
| 109 | OSC License version 1 |
| 120 | W3C 2023（理由書の提出日 2024-04-18 → 理事会 2024-08-16）|
| 133 | AFN License |
| 139 | Adversary Public License 1.0 |

**中央値 101 日・範囲 59〜139 日 —— およそ 2 か月から 4 か月半、中央値でほぼ 3 か月。**

**規則と実績の関係**: 60 日は**下限を作る規則**であって所要時間ではない。
**実測の最短が 59 日**であることは、**規則どおり「60 日後の最初の理事会」で決まった場合が
実際に存在する**ことを示す。**中央値がその 1.7 倍であることは、多くの場合そこまでに決まらない
ことを示す。** どちらも同じ記録から読める。

**この測定が establish しないもの**: **決定が告知されなかった提出は入っていない**
（§1.69 のとおり 21 の提出型スレッドのうち告知は 8 件）。**撤回・停止・沈黙で終わったものは
「時間がかかった」ではなく「決まらなかった」であり、この中央値には現れない。**
**したがってこれは「決まった場合の所要時間」であって「出せば 3 か月で決まる」ではない。**

## 1.74 **モデルの出力に条件を課すことは OSD 9 違反である**と Chestek 氏（委員・元委員長）が述べている —— ACD は条件ではなく放棄で扱っている

**ドシエはこの論点を一度も扱っていなかった**（2026-09-13 に `grep` で確認 ——
`OSD 9` と `output` を同時に含む行が LICENSES/ 全体で 0 件だった）。**逐語は 2 件ある。**

> *"I do not believe that **putting conditions on output of a model is workable** and, where the
> output is **not a derivative work** under copyright law, **it violates OSD9, 'License Must Not
> Restrict Other Software.'**"* —— **Pamela Chestek 氏（Licensing Committee 委員・元委員長）**・2025-12-05・
> MG-BY-2.0 / MG-BY-SA 宛。同じメールで、派生物の定義を「モデルと**機能的に似た振る舞いを achieve する**
> ために」と狭めた改訂について *"does not address this problem and, in fact, **exacerbates** it"*
> と述べている ——**狭めても、著作権法上の派生物でない出力に届く限り同じ問題である。**

> *"there is an argument that that obligation **arguably violates OSD 9** — even though
> **OSD 9 talks about 'other software' not 'other output' or 'other content'**"* ——
> **McCoy Smith 氏**・2025-05-14・出力への attribution 義務について。

**ACD-1.0 の位置（有利な側）**: **出力に条件を 1 つも課していない。** §6.4 は
*"No model, parameter set, weight, embedding, or output derived from Computational Use of the Work
is encumbered … and **You owe nothing** in respect of any of them. **Nothing in this Dedication
requires You to license, disclose, or attribute any such thing.**"* ——**Chestek 氏（委員・元委員長）が「workable でない」
と述べた設計（出力に条件）の、ちょうど反対側である。** §9.2 / §9.3 も同じ向きで、
**受領者は「どの部分が機械生成か」を判定する必要がない。**
**⚠ 2026-11-01**: 引用中の *derived from* は、定義 §1.7 と特許 §8.4 の *resulting from* と食い違う
（errata **E47**）。「出力に条件を課さない」という本節の結論は変わらないが、§6.4 が覆うモデル・出力の
集合が特許側より狭いと読める余地があった。1.4 草案は *resulting from* に揃えた。

**これで、リストの生きた争点 3 つすべてについて、ACD が外側にいることが確かめられた** ——
**終了条項**（§1.73・§10.4 が持たない）/ **条件・利用制限**（§1.69 の否決理由 (a)・§10.1 が持たない）/
**出力への条件**（本節・§6.4 が持たない）。**共通の理由は 1 つで、ACD は何も足していないからである。**

**不利な側（同じ精度で書く）**: **McCoy 氏の一文は、OSD が我々の領域を想定して書かれていないことを
committee 側が認めている記録でもある** ——*"OSD 9 talks about 'other software' not 'other output'"*。
**これは gap の主張を支える一方で、我々を承認する OSD 上の足場も無いことを意味する。**
**そして §1.70 の天井が効く** ——*"consensus that a license does not ensure software freedom may …
be the justification for rejecting a license **even where they cannot identify a specific aspect of
the OSD** … that is not met"*。**争点の外にいることは、失格を 3 つ免れることであって、承認の理由ではない。**

**副次的に確かめたこと**: Chestek 氏（委員・元委員長）は 2026-05-04 に、**OSD 9 と「新規ライセンスの基準 1（再利用可能性）」を
同じ段落で併用している**（Milenium License が、そのライセンスを使う**他人のプロジェクト**に
起草者の著作権表示を要求していた件）。**#129 で我々が literal に読んで不安に思った基準 1 が、
実際に適用された唯一の例はこれである** ——**適用対象は「本文に起草者固有のものが埋め込まれている」
ケースであって、法域による効果の差ではなかった。** §1.70 row 1 の読みを、実例が 1 つ支持する。

## 1.75 我々と同じ類型の提出が止まっている理由は、テキストではなく**手続き**だった（3 件を通しで読んだ）

**個人が単独で出した直近 3 件を、スレッドの最初から最後まで読んだ。** 共通しているのは、
**審査者が本文の評価に入る前に、required information の欠落で止めている**ことである。

| 提出 | 経過 | 審査者が実際に言ったこと |
|---|---|---|
| **Misty Foundation License**（2025-12・**5 日で撤回**）| 6.3 → 1.7 を 2 日で差し替え | Chestek 氏: *"You should **read this page** … and submit the license **with the additional information** as outlined on that webpage"* / Piana 氏: *"**a brief of [sic] introduction to oneself and a signature of a real person** … would probably be a modicum of courtesy"* |
| **Milenium License**（2026-05・**5 日**）| 1.0 → 1.1 を 2 日で差し替え | Kevin Fleming 氏: *"There are **a number of details which you will need to provide in addition to the license text itself**"* / McCoy 氏: *"this submission **has not followed the process of answering the questions**"* |
| **BOS Public License**（2026-07-22 〜 2026-09-07・**6 週間以上・3 版**）| 1.0 → 1.2（2 日）→ 1.3（6 週後）| Berkus 氏: *"Please **attach a copy of the text** … Also, **your links are broken**"* / Chestek 氏: *"Please provide **all the information as required** … and **in particular do not skip 'Describe any legal review the license has been through, including whether it was drafted by a lawyer.'**"* / Chestek 氏（v1.2 に対して）: *"Please provide **the rest of the information**"* / Piana 氏（v1.3 に対して・6 週間後）: *"the submission **does not include the required information** and therefore **I will not comment it until the deficiencies are resolved**"* |

**読み取れること（3 点・いずれも我々の側で使える）**:

1. **版を差し替えても進まない。** 3 件とも数日で改訂版を出したが、**審査者の要求は変わらなかった**
   ——欠けていたのは条文ではなく提出物だったからである。**「まず出して、指摘されたら直す」は、
   この類型では機能していない。** オーナーの方針（**自信を持って出せる版ができるまで出さない**）は、
   この記録と整合する。
2. **審査者は required information が揃うまで本文を読まない、と明言する。** Piana 氏の
   *"I will not comment it until the deficiencies are resolved"* が最も明確である。
   **つまり手続きの不備は、悪い評価ではなく評価そのものの不在を招く。**
3. **委員長が名指しした唯一の項目が「法的レビューの有無」だった。** ——**我々の最大の弱点
   （B1）を述べる項目である。** 我々の §B.0 は *"**Legal review: none.** No lawyer has drafted or
   read it."* と書いており、**Check 463 がその文言の存在を BLOCKING で強制している**
   （2026-09-13 に実測: この行を "Legal review status." に変えると RED）。
   **弱点を述べる項目ほど、書き落とす方向の圧力が構造的にある**ので、機械で縛る意味がある。

**この節が establish しないこと（逆は言えない）**: **「required information が揃っていれば
engagement が得られる」とは言えない。** 上の 3 件が示すのは **「欠けていると読まれない」**という
一方向だけである。**我々自身が反例になりうる** —— `license-discuss` への 2 通は必要な材料を
添えて出したが、**返信はゼロである**（2026-09-13 時点）。
**ただし `license-discuss` は提出の窓口ではないので、同じ要求が働く場ではない**（#83 / §1.71）。

**併せて記録する不利な材料**: Piana 氏は BOS v1.3 を *"the **10,354th** submitted MIT derivative"*
と呼び、Misty に対しては *"**Why another MIT-style license [0], the hundredth or so?**"* と書いている。
**proliferation への疲れは、条文とは独立に、提出そのものへの心証として存在する** ——
#84 / B6 と同じ族で、**我々の答え（この類型に 1 件足す費用が低い）は、この心証には届かない。**

## 1.77 ModelGo Zero の審査から —— 我々の §6 に**直撃する**Chestek 氏（委員・元委員長）の見解と、名称規約についての有利な先例

**ModelGo は 2025-02 から 2026-09 まで 19 か月・124 通・3 度の再提出を経て、まだ決定されていない。**
**我々に最も近い候補（Zero ＝ 最も条件の少ない版）**に絞って、steward 以外の 20 通を読んだ。

### (a) 🔴 Chestek 氏（委員・元委員長）は「出力に言及すること自体が曖昧さを作る」と述べている —— これは §6 への直撃である

> *"But does the fact that **you mention it in the first place lead to a negative implication** that
> you haven't granted the necessary rights to create Output? With software it's been a fairly bright
> line that any output isn't subject matter of the license unless it's a derivative work. Here,
> though, **you have created ambiguity about the legal status of the output by mentioning it** and
> also made the license much more complicated. **In my view it's not worth including Output at all in
> the license.** … **although I wouldn't reject the license for that reason.**"*
> —— Pamela Chestek 氏・2025-12-15

**ACD-1.0 は出力に明示的に言及している**（§6.4 —— モデル・パラメータ・重み・埋め込み・出力は
encumbered でなく、受領者は何も負わない）。**つまり Chestek 氏（委員・元委員長）が「やらない方がよい」と述べた設計を、
我々は意図的に採っている。**

**我々の答えは本文の中にある。** §6.5:
*"Section 6 states expressly what Sections 3 to 5 would in any event permit. It is stated expressly
because **silence on this subject has proved ambiguous in practice**, and because **a permission that
an automated system cannot determine is … no permission at all**."*
**前提が正面から逆である** —— Chestek 氏（委員・元委員長）は「言及が曖昧さを作る」と言い、§6.5 は「沈黙が曖昧さを作る」と言う。

**この対立について、正直に言えること 3 つ**:

1. **Chestek 氏（委員・元委員長）自身が「それを理由に却下はしない」と明記している**（*"I wouldn't reject the license for
   that reason"*）。**したがってこれは失格事由ではなく、設計の良し悪しについての見解である。**
2. **対象が違う可能性がある。** Chestek 氏（委員・元委員長）が問題にしたのは **MG-BY の責任制限の中の出力への言及**で、
   *"The only liability you might be avoiding is from the person creating the output"* と続いている
   ——**義務や責任の側の言及**である。**§6.4 は義務を課さず、むしろ取り除く方向の言及である。**
   **ただしこれは我々の読みであって、Chestek 氏（委員・元委員長）がそう区別する保証はない。**
3. **negative implication の議論は我々にも当たりうる。** 出力について「encumbered でない」と
   書けば、**書いていない何かについては encumbered なのかという読みを招く**。
   **ACD にはこれを塞ぐ一般条項がある**（§10.1 が条件を一切持たず、§4.1 が *"all Covered Rights …
   for any purpose whatsoever"* を与える）が、**§6.4 の列挙は依然として列挙である。**

**やらないこと**: **本文は凍結中なので直さない。** そして **1.1 でも直さない方に傾く** ——
§6 を削れば **gap の主張の 3 分の 1 が消える**（基準 7 は gap を要件としている・§1.70）。〔2026-12-25 訂正（issue 20347）: いまは成り立たない。提出の材料 §B.0 の 4 は「§6・§7・§9 は独自性の根拠にしない」と書き、gap は §8.4・§8.2・§10.1 の組み合わせで立てている。1.5 と 1.6 に無いのは、出力に権利が在るかを「ここでは決めない」と言う文と、§6.5 の理由である。出力の語は *Result* の定義（§1.8）に 1 度だけ在り、Result について何も負わないことは §4.1 が言う。問いへの答えは `ACD-1.0.objection-map-reasoning.md` の O17。〕
**これは「どちらかが正しい」ではなく、我々が意図的に取っているトレードオフである**ことを
提出文で先に述べるのが正しい扱いだと考える（`ACD-1.1-CHANGELIST.md` へ候補として記録）。

### (b) 🟢 「Zero」「-0」という名称は、本文と一致しているかを審査される —— そして我々は一致している

> *"**'Zero' or '-0' with open source licensing typically means something akin to public domain or at
> least a license that imposes no (i.e., 'zero') obligations** on the recipient of the license.
> The latest draft of this license **does impose at least one obligation**: in Section 2.2(a)(i) the
> licensee is obligated to pass along a copy of the license with any distribution."*
> —— McCoy Smith 氏・2025-05-14。**Chestek 氏は翌メールで *"I agree with this."* と述べている。**

**これは名称についての審査が実際に行われた記録である。** ACD-1.0 の名称に含まれる
**"Dedication"** は「公有への献呈」を意味する語で、**本文がそれに一致しているかが問われうる。**
**一致している** —— §3 が献呈であり、**§10.1 が条件を 1 つも持たない**（ModelGo Zero が
*"at least one obligation"* で指摘された当の点を、ACD は持たない）。**2026-12-25 追記: この差はいまの ModelGo Zero には無い** —— 義務は後の版で外され、Smith 氏は 2026-09-07 に [*"with no"*](rounds/2026-09-07-license-review-modelgo-call-for-comments.txt#L35) *"obligations on licensee"* と、steward は翌日 [*"MG0 has no obligations"*](rounds/2026-09-08-license-review-modelgo-duan-cites-us.txt#L42) と書いた。「条件が無い」ことを ModelGo Zero との差として使わない（残る差は許諾の出発点・`submission-reference.md` §1a）。
**`submission-reference.md` §4b の「本文の固有名詞 0・置換テキスト 0（§16.1 の推奨 notice の雛形 1 欄 `<location of this file>` を除く —— 採用者が自分の notice に書く欄で、本文は編集しない）・採用に編集不要」は、
この照合に耐えることの一部の証拠になる。**

### (c) 審査が長引いた理由を、委員がその場で述べている

> *"this is **in part as a result of how your initial submission has progressed through the process**
> … those licenses have **undergone quite a bit of commentary and quite a bit of revision by you**
> since then … **We work on a two-month review cycle**, which normally would have put your licenses
> up for Board review in August"* —— McCoy Smith 氏・2026-08-27

**§1.75 の (1)（版を差し替えても進まない）と同じ結論に、committee 側の言葉で到達している** ——
**改訂そのものが時計を戻す。** `REVISION-PROTOCOL.md` §2 の凍結規律は、礼儀であると同時に
**決定までの時間を最短にする手段**でもある（既に §2 に書いてあるが、**根拠がこれで一次資料になった**）。

## 1.78 OpenMDW-1.1 の審査（117 通・1 か月）の中心論点と、ACD が当たるか当たらないか

**2026-08-13 から 2026-09-12 までの 117 通を読み、steward 以外の発言から論点を抽出した。**
**参加者は 12 人**で、内訳は Richard Fontana 氏 22 / Pamela Chestek 氏（委員・元委員長）19 /
McCoy Smith 氏 11 / Shuji Sado 氏 9 / Luis Villa 氏 8 / Rob Landley 氏 7 ほか。
**現時点で最も活発な審査であり、ACD と同じ「AI 時代の新規ライセンス」である。**

**中心論点は 2 つに収束している。**

### (a) **束ねること**（"Model Materials" 構成）—— OSD 9 の疑い

> *"across the whole set of conceptually distinct things, such that **a claim against one item
> triggers termination of rights in another item**, is possibly an **OSD 9 violation**"*
> —— Fontana 氏・2026-08-13。以後 1 か月にわたり *"I may come back to my OSD 9 concern"*
> *"this is what I mean when I say there may be an OSD 9 problem"* と繰り返している。
> **Sado 氏は反対の立場**（*"I am still not convinced that treating the Model Materials as a single
> unit is, by itself, an OSD 9 problem"*）で、**決着していない。**

**ACD の位置**: **当たらない。** OSD 9 が禁じるのは「一緒に頒布される**他の**ソフトウェアへの制限」で、
**ACD は制限を 1 つも置かない**（§10.1）。**束ねの問題が OSD 9 に化けるのは「1 つへの主張が
別のものの権利を終了させる」経路があるからで、ACD には終了そのものが無い**（§10.4）。
**ACD の "Work" も複数の種類の素材を 1 語で束ねている**（§1.2 —— source code / object code /
documentation / data / metadata / audiovisual material）**が、束ねた結果として起こることが
「全部が同じく無条件に使える」ことだけなので、束ねが不利益を伝播させない。**

### (b) **範囲の判定可能性** —— *"How do you know what the "covered work" is?"*（Fontana 氏・2026-08-16。2026-11-08 に原文の二重引用符へ戻した）

**これは我々に当たる論点である。** 審査者が問うているのは「許諾が寛容か」ではなく
**「第三者が、何が対象かを判定できるか」**である。

**凍結 1.0 の答えは適用行為と権限の限界にある**: **§1.2** が Work を「Dedicator が本文を適用した素材」と
定義し、**§2.7** が Dedicator の権利だけに及ぶとする。**1.0 の §2.6 には第三者素材の特定義務は無い。**
同項は、提出時に別段の表示が無いときに、貢献者がその Contribution の Dedicator となる規定である。
**2026-12-01 訂正:** 後の 1.2 §2.6 は、除外された Contribution 等をなお Work に含める場合の特定を定める。
これを全ての第三者素材の識別義務や、1.0 にもある保護として使わない。
**そして §6.5 が、なぜそれが重要かを本文の中で述べている** ——
*"a permission that an automated system cannot determine is … no permission at all"*。

**⚠ 初版は「ACD の答えは practice に乗っている」と書いたが、それは §16 を読む前に書いたもので、
同日に訂正した。** **§16.1 は SPDX タグを含む notice の形を与え、§16.2 は「識別子だけで十分な
notice である —— 本文の写しが付いていなくても」と述べている** ——**本文は範囲を示す機械可読な
標識を供給しており、沈黙してはいない。**

**変わらない部分が、実際の限界である** ——**本文は標識を供給するが、file ごとの付与を要求はしない。**
標識の無い tree は本文だけからは判定できず、**それは MIT をはじめ承認済みの寛容ライセンスが
すべて共有する性質である。**
**ACD は「何が Work か」を本文では決めず、適用行為に委ねている。**
**「この file には適用され、あの file には適用されていない」を第三者が判断するには、
実際の適用宣言と素材の来歴を確認する必要がある。1.0 の §2.6 に識別の保証を求めることはできない。**
**リポジトリ側でそれを機械可読にしているのが我々の実装**（`LICENSE` / SPDX タグ / `machine.json` /
`.well-known` の宣言）だが、**それはこのリポジトリの性質であって、本文が保証するものではない。**
**この非対称は `against.md` #134 に立てた。**

### この節が establish しないこと

**OpenMDW の論点が ACD に当たらないことは、ACD が承認されることを意味しない。**
**また、OpenMDW がどう決まるかもまだ分からない** —— 2026-09-12 時点で審査は継続中で、
**Chestek 氏（委員・元委員長）は条件付きで賛成しうると述べ**（*"if my concerns about the paragraph enumerating the
licensee's obligations to clear rights are addressed"*）、**Fontana 氏の OSD 9 の疑いは
解消していない。** **同時代 instrument の経過観察として、決定が出たら読み直す**
（`PEER-REVIEW-WATCH.md` の 4 分岐）。

### 追記（2026-09-27 に読み直して測った）

**本節は 2026-09-12 までしか読んでいなかった。** 取り直すと 3 通が外側にあり、
**その後 13 日間このスレッドは沈黙している**（最終 2026-09-14・取得 2026-09-27 05:55 UTC。
**1 度の取得は「無いこと」を示さないので、取得時刻を併記する** ——#117 の規律）。

- **Fontana 氏の批判は 09-11 に OSD 9 より広い形へ上がっていた** ——
  *"OpenMDW-1.1 is **flawed in its basic conception**, as a consequence of the termination
  provision. **Its whole raison d'être is to have a single license that applies to everything**"*。
  **(a) は「ACD には当たらない」と書いたが、その理由は終了の不在という 1 点だけである。**
  その 1 点を外して**構想**だけを見る読みは、§1.2 が 6 種の素材を 1 語に束ねる ACD に届く
  （`against.md` #266 に立てた）。
- **steward の反論は ACD にとって有利で、かつ steward 自身の弁明である** ——
  *"The **unit of open source licensing has always been the work as provided**"* /
  *"**Apache-2.0's own patent termination applies to the entire Work**"*。
- **Piana 氏（2026-09-14）が de-listing 論を打ち切った**のと、**Berkus 氏（同日）が
  偶発的な侵害コピーの 8 経路を挙げた**（*"GenAI & Autocomplete"* を含む）のも同じ区間にある。
  後者は **#134（「何が Work か」の判定が運用に乗っている）の重さを裏づける**。
  **⚠ ただし ACD 固有の欠陥ではない** —— MIT を含む承認済みの寛容ライセンスが共有する性質である。

**逐語は `rounds/2026-09-14-license-review-openmdw-bundling-defence-observed.txt`
（Dolan / Berkus）と `rounds/2026-09-14-license-review-openmdw-thread-observed.txt`
（Piana / Fontana）。**

## 1.79 `license-discuss` に「CC0 に特許許諾を足した」提出が既にあった（2024-04）—— 我々の §8.1 と同じ語が「正しい文言」と呼ばれている

**`license-discuss` 2024-01〜2026-09（443 通・76 スレッド）を全数で件名列挙し、我々の設計に
触れる 11 スレッドを特定した**（公有・CC0・献呈・Unlicense・0BSD・waiver・proliferation・AI・訓練）。
**そのうち 1 件は、ドシエが一度も扱っていなかった。**

**"I edited the CC0 license to solve patent issue, need some advice"**（2024-04-05・4 通）。
提出者の動機は我々と同じである ——*"I just want to release my code to public domain and CC0 are
an excellent tool for that … but **the patent problem of CC0** grant me headache … so I just edit
the CC0 legal code to **explictly grant patent and trademark rights**"* [sic: "explictly"]。
**（名称は "True Zero License" ——`CC` が Creative Commons の商標だからだと本人が書いている。
§1.77 (b) の「名称は照合される」および B6 と同じ族の実例である。）**

### 🟢 Bruce Perens 氏が挙げた「正しい文言」は、ACD §8.1 と同じ種類の限定である（同じ語ではない）

> *"I think **the proper language** would be to grant rights to parents that are **"necessarily
> practiced in the work as issued by the grantor"**. Because of course **anyone can modify the work
> to exercise any patent claim you happen to own**."* [sic: "parents" は patents の誤記] —— Bruce Perens 氏・2024-04-06

**ACD §8.1 の末尾**: *"where the infringement is **caused by subject matter contained in the Work
as made available by the Dedicator**."* ——**同じ種類の限定で、同じ語ではない。** Perens 氏の
*"necessarily practiced"* は、請求項の要素がすべて作品の中で実施されることを求めると読める。
作品の外の要素と組んで初めて侵害になる請求項は外れうる。§8.1 の *"caused by"* はその場面も
拾うので広く、§8.4 はこの限定を意図して外している（モデルは作品に含まれないため・#305）。
（2026-11-08 訂正。旧文は「同じ限定である」と書き、「我々は両方を満たしている」と続けていた。
portfolio-aa の指摘で、`submission-reference.md` の同じ主張も同日に直した。）
**独立な 2 つの出典が同じ向きを指している** ——Perens 氏（2024-04・`license-discuss`）と
**Chestek 委員長が「OSI は受け入れる」と述べた形**（2025-02・`license-review`・§1.67 R4）。
**§8.1 はその向きに在り、§8.4 は意図して外へ出る。**
**2026-12-24 追記（逆側・`errata-2.md` E89・E95）**: この 2 つだけを並べると、同じ Chestek 氏の後の文が落ちる。
2025-10-23 に氏は、OSN の *"as delivered by the Licensor"* に限る許諾を、直に受け取った人だけへの許諾と読めるとして
[*"That's not acceptable in an open source license."*](rounds/2025-10-license-review-orivex-chestek-as-delivered-by-and-non-binding-section-observed.txt#L45-L46) と書いた。§8.1 の *"as made available by the
Dedicator"* は同じ形の語で、1.4 の答えは §1.6 と §4.6（受け手は誰でも自分の立場で You）である。R4 の形は
*"alone or in combination with the preexisting software"* を含むが、§8.1 は寄与者の請求項についてその組み合わせを名指さない。

### 🔴 同じ人が、献呈そのものについて我々に不利なことも述べている

> *"**CC0 was never all that strong.** It is probably going to be parsed in court as **a dedication
> to the public domain rather than a contract**. **There is thus some question of how binding the
> terms could be on the grantor.**"* —— 同上

**ACD-1.0 には Dedicator 側の明文の約束と許諾がある** ——**§5.1/§5.2** の不行使等の covenant、
**§8** の特許許諾などである。**§2.6 に第三者素材の特定義務があるという旧説明は誤りだった。**
同項をその義務の拘束力の検討に数えない。**Perens 氏の疑いは、実際にある約束や許諾の拘束力に当てて検討する。**

**ACD の構造上の答えは 2 つある（いずれも本文にある）**:
**(1) §4.4** —— **§4 の許諾は §3 とは独立に付与され、§3 の有効性に依存しない。**
**§8 も許諾（licence）であって献呈ではない。** **(2) §2.9** ——
*"This Dedication is **fully performed when it is applied**. It leaves **no continuing obligation**
on the Dedicator … and so is **not executory**."*
**つまり ACD は「継続的な義務で受領者を守る」構造を意図的に避け、適用の時点で完了する
許諾と放棄で構成している。**

**それでも残る弱点を、正直に書く**: **§5 は文言上 covenant（約束）であり、
「完了する」構造の外にある可能性がある。** §2.9 は *"leaves no continuing obligation"* と述べるが、
**§5.2(b) の「付随契約で義務を課さない」は、性質上、将来にわたる不作為の約束である。**
**この緊張は 1.1 の errata には入っていない**（本文の欠陥ではなく、性格づけの問題だから）。
**`against.md` #135 に立てた。**

### この節が establish しないこと

**Perens 氏の発言は個人の見解であり、Licensing Committee の判断ではない。**
**また 2024-04 の時点のもので、CC0 についてのものである** ——
**ACD の §4.4 / §2.9 のような構造を見たうえでの発言ではない。**

## 1.80 提出メール長と返信・参加人数の標本相関を測った（n=52）—— 当時の B.0 は 94 パーセンタイル

**なぜ測ったか。** 2026-09-13 に §B.0 へ 2 段落を足し、**1,098 → 1,272 語（+16%）**になった。
**長さは名指しされた弱点（B3）である**ので、「足しすぎたか」を**推測で決めず測った。**
**先に払えないかも探した** —— §B.0 の 18 段落を 1 つずつ読んだが、
**どれも特定の記録済み反論に答えており、削ると答えが消える**（「なぜ今か」「なぜもう一つ PD 等価を」
「構造」「法的レビュー」「来歴」）。**削れないなら、長さが実際に害かを確かめるほかない。**

**方法**: `license-review` 2024-01〜2026-09 の提出型スレッド **52 件**について、
**各スレッドの最初のメール**の語数を数え（引用行・署名・添付告知を除去）、
**そのスレッドがその後に得た返信数と参加人数**と突き合わせた。

**2026-12-01 に確認した再現の範囲:** 解析単位は再構成したスレッドであり、独立な
ライセンスや提出者 52 組という意味ではない。この節は 52 件の対象 ID・各行の値・除外や
欠測の内訳・返信の観測終端・相関の算出式を示していないので、以下は当時の記録値として残す。
全提出を代表する母集団や、観測期間の違いを揃えた比較を、この表だけからは確認できない。
短長 26 件ずつの比較も同じ標本を語数の中央値で分けた記述であり、他の要因を揃えた対照を
置いたという記録ではない。予測力や長さの効果を確かめるには、対象・除外・観測終端を
明示した行データと、評価方法を別途用意する必要がある。

| 指標 | 値 |
|---|---|
| 最初のメールの語数 | **中央値 349・平均 454・最大 2,029** |
| **ACD の §B.0（1,272 語・測定時。現在値は §B.0 の見出し）** | **94 パーセンタイル**（2026-09-13 の 1,272 語に対する値。現在の B.0 の順位は、同じ抽出方法と比較群で再計測しなければ分からない。**§B.0 は測定後も伸びている**（現在値は §B.0 の見出しで確認する）|
| corr(語数, 返信数) | **−0.02** |
| corr(語数, 参加人数) | **+0.08** |
| 短い側（≤349）の中央値 | 返信 4・参加 4 |
| 長い側（>349）の中央値 | **返信 5・参加 5** |
| 返信ゼロのスレッド | 短い側 **3/26** / 長い側 **1/26** |

**読み（両方向を同じ精度で）**:

- **この標本では、語数と返信数・参加人数との相関は小さい。** 返信ゼロは短い側に多い。
  ただし、非線形の関係や他の要因を調整した効果、別の提出での予測力は測っていない。
  **返信・参加人数は読了の測定でもなく、「長いと読まれない」の肯定にも否定にも使えない。**
- **承認された 2 件の最初のメールは 599 語（OSC License）と 917 語（BSD-3-Clause-Open-MPI）である。**
  **我々の 1,272 語はそれより長いが、同じ桁である。**
- **🔴 それでも 94 パーセンタイルは事実である。** 中央値の 3.6 倍であり、
  **その時点の提出案は、この比較群の上位 6% に入る長さだった。** 上位 6% に入る長さで出すことは、それ自体が一つの選択である。
- **🔴 2026-09-22 追記 —— 相関が無いことは、規範が無いことではない。** この節は
  *"corr(語数, 返信数) = −0.02"* を根拠に「長いと読まれないはこの記録からは支持されない」と
  述べている。**その測定は変わらない。** だが 2026-08-28 に **Luis Villa 氏が list 上で
  CoC を引き**、*"the list's code of conduct has, since it was first written, asked people to
  respect each other's precious time by **being concise and low-volume**"* と述べている
  （`review-venue.md` §1.99・`against.md` #208）。**短くする理由は「返信が増えるから」
  ではなく「list が明示的にそう求めているから」である。** 相関はその要求を測っていない ——
  **規範に反した参加者が返信を*多く*受け取ることは、規範の不在を意味しない。**

**2026-12-27 補い（issue 21718・Claude Duet）—— 新しく起草された本文を出して承認された 3 通の、最初のメールの長さ。** 上の「承認された 2 件」は既存の文の変種である。Blue Oak の承認（2024-01-19）は上の窓に入るが、提出（2023-11-07）は窓の前なので、**52 件と「承認 2 件」の数は変わらない**。比べるために、写しが `rounds/` に在る 3 通を別に数えた。

| 提出 | 最初のメール | 数えた範囲（`sed -n … \| wc -w`） |
|---|--:|---|
| Open Logistics License（Nettsträter 氏 2022-04-14） | **269 語** | `rounds/2022-04-license-review-open-logistics-license-observed-1of15.txt` の 7〜29 行 |
| Blue Oak Model License 1.0.0（Villa 氏 2023-11-07） | **588 語** | `rounds/2023-11-to-2024-01-license-review-blue-oak-approval-observed.txt` の 14〜106 行 |
| Unicode License v3（McCoy Smith 氏 2023-08-23） | **706 語**（うち旧版の引退の届け 40 語） | `rounds/2017-11-license-review-unicode-data-files-observed-1of3.txt` の 366〜385 行と 409〜413 行 |

どれもライセンスの本文と添付の告知を除き、挨拶・署名・項目の見出しは含む。Unicode License v3 は、承認済みの前の版を一般化した本文である。Open Logistics License は、審査で直した 1.3 が 2023-03 に承認された。269 語は 1.0 を出したときの長さである。**この 3 通が示さないこと**: 承認された例だけを、写しが在るものから選んだので、長さが承認に効いたかは分からない。3 通とも法律家が起草に関わり、出した時に使っている（または使う予定の）団体が在った。上の 52 件とは引用や署名の除き方が違うので、パーセンタイルには混ぜない。

### 1.80a 独立な corpus で測り直した —— **そして「我々に有利な訂正」の方が誤りだった**（2026-09-20）

**§1.80 は我々自身がスレッドを再構成して数えたものである。** OSI 自身が各ライセンスについて
*"これが提出メールである"* と指している URL が在る（`review-rules.md` §1.102 の `submission_url`）ので、
**独立な corpus として数え直した。78 件・2001〜2026・すべて承認済み。**

| 集合 | n | 中央値 |
| :-- | --: | --: |
| **全部** | 78 | **646 語** |
| **本文を貼っている**（*"THE SOFTWARE IS PROVIDED"* 等が本体に在る）| 31 | **1,855 語** |
| **貼っていない** | 47 | **415 語** |

**素朴に全部と比べると、我々の 1,297 語は 74 パーセンタイルになる。**
**⚠ 2026-09-22 に §B.0 は 1,308 語になり、2026-09-24 時点では 1,362 語である**（来歴の開示に欠けていた半分を足した・#189 ほか。現在値の権威は §B.0 の見出し）。
**下の 2 つの順位は 1,297 語で測った値であり、再計算していない** ——corpus の 78 件を
保存していないので、(1297, 1362] に落ちる件が在るかを確かめられない。**動かないと推定するが、
推定は測定ではない。**
**これは §1.80 の「94 パーセンタイル」より我々に都合がよく、そして誤りである。**
**31 件は本体にライセンス本文を貼っており、我々は貼らずに URL を示す形だからである。**
**貼っていない 47 件と比べると、我々は 43/47 = 91 パーセンタイルで、§1.80 の読みは動かない。**

**この節が本当に記録しているのはそこである** ——
**[[reference_instrument_bias_control_group]] は「測定器は対象の書式で偏る」と述べているが、
偏りは我々に不利な側にだけ現れるわけではない。**
**別の corpus で測り直したら数字が下がった、という形の「訂正」は、
対照を取るまでは訂正ではなく偏りである。**

**⚠ この比較が establish しないこと**: 78 件は**承認されたライセンス**の提出だけで、
却下・取り下げは入っていない（§1.102 と同じ母集団の限界）。
**期間も 2001〜2026 と広く、§1.80 の 2024-01〜2026-09 とは別の時代を含む。**

**B3 との関係を混同しないこと（ここが重要）**: **B3 は本文（4,896 語）の長さであって、
提出メールの長さではない。** Chestek 氏が engage しなかった 2 例（3,888 語 / 約 4,500 語）は
**いずれもライセンス本文**の長さである。**本節は提出メールについてだけの測定であり、
B3 を緩めるものではない。** ——**2 つを同じ「長さ」で括ると、片方の測定が他方の弁護に流用される。**

**この測定が establish しないこと**: **n=52 で、engagement の有無は長さ以外の多くの要因
（提出者の既知性・ライセンスの種類・時期・required information の充足）に左右される**
——§1.75 は手続きの不備への応答の事例を示すが、同条件で効果の大小を比較したものではない。
**この標本の相関が小さいことから、長さの無害性や、長さによる説明・予測が不可能であることは確定しない。**

## 1.83 理事会議事録（→ `ACD-1.0.board-decisions.md` へ分離）

**2026-09-13 に理事会議事録という新しい一次資料を開いたところ、本 file が 900 行の advisory を
越えた。** 圧縮せず、**いま触っている塊**を出した ——`LICENSES/ACD-1.0.board-decisions.md`。

**分ける基準は「資料の種類」である。** 本 file はメーリングリストのアーカイブ**全体**を測る場所、
`review-precedents.md` は**個別スレッド**の読み、そして `board-decisions.md` は
**理事会議事録**の記録である。リストにも議論・勧告のほかに委員長の決定通知が載るので、
**掲載媒体だけで発話主体や決定の有無を決めない。** 決定を確認するときは通知と議事録を突き合わせる
（`board-decisions.md` 冒頭）。分けるのは資料の種類であり、一方を帰結の全数とは扱わない。

**そこに在る最も重いもの**: **第 3 の帰結 —— `reject` ではなく `not approved`**
（*"a license could stay in a status where it is not approved if it is **duplicative and not used by
a project**"*・2025-07-18 理事会）。**duplicative と not-used の両方が我々に当たり、
その区別は 14 か月経っても公表されていない。**

## 1.85 moderator に問われた「長さと密度」を実測した（2026-09-15・両リスト 3 か月・192 通）

**問いは moderator から直接来た**（`rounds/2026-09-15-offlist-nick-vidal-round3.txt`）——
**自分のメールの長さと密度を、人間が両リストへ送ったメールと比べるように**、という求めである（私信なので要約）。

**測れる問いに散文で答えるのは、入口ページが掲げる *check us* に反する。**
道具は `.github/scripts/measure_list_verbosity.py`（committed・定義は docstring）。
窓は **2026-07 / 08 / 09 の両リスト全文**、母数 **192 通・37 名**。

### 長さを 2 つに分けて数える —— 片方だけで語ると、有利にも不利にも見せられる

| | **delivered**（届いた本文全体）| **prose**（新しく書いた散文） |
|---|---|---|
| **我々の中央値** | **694** | **683** |
| 他の参加者の中央値 | 492 | **188** |

**2026-08-26 の ACD 投稿は delivered 5,778 語 / prose 867 語**である ——
**条文を本文に貼り付けた**ため。**どちらも真だが、答える問いが違う。**
**注意を消費するのは delivered、「長い文章を書く人か」を見るのは prose。**

### 🔴 我々に不利な数（先に書く）

- **prose の中央値は他の参加者の 3.6 倍**（683 対 188）。
- **6 通すべてが 69〜95 パーセンタイル**（prose）。**短い投稿が 1 通も無い。**
- **2026-08-26 の投稿は、この 3 か月で delivered が最長の 1 通**（100 パーセンタイル）。
  **そして process ページは *"Submit a copy of the license **as an attachment** in simple text
  format"* と書いている** —— 従っていれば同じ投稿は **867 語**だった。
  **これは我々が直せる欠陥で、根拠は向こうの手続きに在る。**

### 🟢 同じ測定が示す、我々に有利な数

**2026-11-30・文あたり語数の計算法の訂正**: 当時の道具は全散文の語数を分子に置き、3 語未満の文だけを分母の文数から除いていた。下の 22.0 / 23.0 は当時の出力として残すが、全ての文についての平均でも、修正後の再測定値でもない。同じ取得窓を修正した計算で測り直すまで、文の長さの大小や「前者だけに当たる」という結論の根拠には使わない。段落あたりの語数の計算はこの訂正では変更していない。

- **密度では濃くない。** 1 文あたり **22.0 語**（他 23.0）/ 1 段落あたり **21.5 語**（他 34.5）——
  **文も段落も、他の参加者より短い。** **「長い」と「密である」は別の性質であり、
  我々は前者だけに当たる。**
- **`license-review` に送った 3 通は、delivered で 37.6 / 47.8 / 53.8 パーセンタイル** ——
  **届いた量では中位かそれ以下**である。長いのは `license-discuss` 側の 3 通。
- **総量では 7 位 / 37 名**（prose 4,102 語）。**全投稿の 3.1%、全 prose 語数の 6.4%。**
  上位 6 名は 9〜26 通を投じており、2 名は delivered で 20,000 語を超える。
- **他の参加者の最長は delivered 4,368 語**（同一スレッドで 3,500 語超が 6 通）。
  **長文そのものはこのリストで例外ではない。**

### この節が establish しないこと

**「他にも長い人がいる」は、我々が短くする理由を消さない。** moderator が挙げているのは
Code of Conduct の *"Respect time and attention"* であり、**比較は弁明にはならない。**
**確立するのは 3 点だけ** —— **(1)** prose で我々は明確に長い側、**(2)** 密度では濃くない、
**(3)** 総量では 7 位で、支配的ではない。**そして (1) には、手続きが示す具体的な直し方がある。**

### 追記 —— 窓を 3 か月から 78 か月へ広げた（2026-09-28・3,104 通・271 名）

**§1.85 は窓を明示していた**（2026-07〜09・192 通・37 名）。**明示は正しかったが、広い窓では
誰も測っていなかった。** 同じ道具で **2020-01〜2026-09 の両リスト（78 か月・3,104 通・271 名。
我々 6 通 / 他 3,098 通）**を測った。

| | 我々（中央値）| 他（中央値・3 か月）| 他（中央値・**78 か月**）|
|---|---|---|---|
| delivered | **694** | 492 | **364** |
| prose | **683** | 188 | **115** |

**🔴 広げると我々の位置は悪くなる。** prose の中央値比は **3.6 倍 → 5.9 倍**、
パーセンタイル帯は **69〜95 → 81〜97**（**6 通すべてが 81 以上**。2026-08-26 の投稿は
delivered 97.9 / prose 95.2）。**短い投稿が 1 通も無いのは変わらない。**

**🟢 そして広げないと見えなかった counterweight が 2 つ出た。**

- **段落は我々のほうが短い** —— 段落あたり **21.5 語 対 26.0 語**。
  **「長い文章」と「読みにくい塊」は別の性質である。**
- **corpus 全体に対する占有は小さい** —— 総 prose 語数で **271 名中 42 位**、
  **全 prose 語数の 0.5%**、**全メッセージの 0.2%**。
  **CoC が守ろうとしているのは *time and attention* であり、その最も近い尺度は総量である。**
  **上位は McCoy 氏 93,712 語 / Chestek 氏 2 アドレス合計 96,210 語**で、**桁が違う。**

**⚠ どちらの側も、相手の問いには答えていない。** moderator が問うたのは
**自分のメールの長さと密度**であって占有率ではない。
**占有が小さいことは 1 通が長いことの反論にならない。**
**そして 1 通が長いことは、全体として多くを消費している証拠にもならない。**
**両方を同じ場所に置くのは、どちらかを打ち消すためではなく、問いが 2 つあるからである。**

**再実行**: `LIST_CACHE=<取得済み> python3 .github/scripts/measure_list_verbosity.py --months <78 か月>`。
**窓は必ず書く**（`against.md` #109 —— 比較対象がどの母集団からどう選ばれたかを同じ場所に書く）。

## 1.87 `license-review` の**全期間**（199 か月・6,272 通）を数えた —— 我々の参照クラスは、19 年で 3 件しかない

**ドシエが持っていた提出の統計は、33 か月（決議）と 44 か月（スレッド）の窓で測ったものだった。**
**アーカイブは 2007-12 から在る。** **#87 の規律**（*名称検索は下限であって全数調査ではない*）を、
**窓の側にも当てた。** 道具は `.github/scripts/census_license_review_archive.py`（committed）。

**span 2007-12 → 2026-09 / 199 か月 / 6,272 通。**

**⚠ 本節の数は 2026-09-15 に一度取り直している。** 初版は件名の encoded-word
（`=?utf-8?q?…?=`）を復号せずにスレッドをまとめており、**同じスレッドが複数に割れていた**
——`license-discuss` で PUWL の返信が別スレッドに落ちたのと同じ形（§1.90）。
**復号して数え直すと提出スレッドは 99 → 105、返信ゼロは 10 → 12 になった。**
**結論は変わらないが、数は変わる。以下は復号後の値である。**

### (a) 提出はどれくらい engagement を得るのか —— 基準率

**件名が承認依頼の形で始まるスレッド 105 件**（メタ議論を落とす厳しい判定。
緩い判定では 206 件・返信ゼロ 16.5% になるが、*"recent submissions merit no action"* のような
議論スレッドが混ざる）:

| | 値 |
|---|---|
| **返信ゼロ（1 通のみ）** | **12 件 / 105 = 11.4%**（うち 3 件は同一提出 MOSL の重複件名なので、実質は 9 件 ≈ 8.6%）|
| 通数の中央値 | **10 通** |
| 最大 | **175 通**（Cryptographic Autonomy License Beta 4・2019-12）|

**⚠ これは `license-review` の数である。** 我々の 2026-08-26 の投稿は **`license-discuss`** に在るので、
**この基準率を我々の沈黙に直接当ててはならない。** 別のリストの別の母集団である
（`license-discuss` 側の基準率は #109 が別に測っている）。

**この表に記録した 105 件では、返信ありは 93 件、返信ゼロは 12 件だった。**
ただし、返信の有無は、投稿せずに読んだ人の有無を示さない。この選び方で数えた過去の集団から、
ACD の提出後の返信率や「誰も読まない」確率を推定したものでもない（2026-11-30、予測の断定を訂正）。

### (b) 我々の類型は、19 年で何回出たのか

**名称一致は下限**（件名に出ない提出は取りこぼす）だが、**19 年分を通して見ると像がはっきりする。**

| 年 | 何が起きたか | 規模 |
|---|---|---|
| **2009-02** | WTFPL の承認依頼 | 8 通。**承認されていない** |
| **2010-04** | 個人が自作の「公有化由来を認める」ライセンスを提出 | **1 通・返信ゼロ** |
| **2011-09** | *"Can OSI specify that public domain is open source?"* | 16 通（方針の議論）|
| **2012** | **CC0** —— 招請 → 提出 → 特許での異議 → **Creative Commons による取り下げ** | **13 スレッド・290 通**（*"CC withdrawl of CC0 from OSI process"* 44 通 / *"CC0 incompliant with OSD on patents"* 40+22+1 通 / straw poll 25 通）|
| **2017-04** | 公有化ソフト向けの Modified MIT の提案 | 10 通 |
| **2020** | **Unlicense** —— **legacy 承認**として依頼 → **veto 反対** → 承認 | **5 スレッド・66 通**（依頼 12 通 / veto 32+17+4+1 通）|
| **2026-03** | Modified 0BSD (Maintenance-Required) | 12 通（撤回）|

### この測定が establish すること（3 点だけ）

1. **我々の類型で「新規」として承認された例は、19 年で 1 件も無い。** Unlicense は
   **legacy 承認**（*"Request for legacy approval"* と件名が述べている）で入っており、
   **我々はその経路を使えない**（採用 1 件では legacy の要件 —— 5 年・20 プロジェクト —— に届かない）。
2. **CC0 は「止まった」のではなく「取り下げられた」。** 件名が *"CC withdrawl of CC0 from OSI
   process"* と述べている。**そして争点は特許だった**（*"CC0 incompliant with OSD on patents"* が
   3 スレッド・63 通）。**§8.1 が存在する理由は、この 63 通である。**
3. **承認された 1 件も、無風ではなかった** —— Unlicense には **veto の反対スレッドが 54 通**付いている。
   **「PD 等価は揉めない」は、この archive では成り立たない。**

### (c) 初回返信の時刻と投稿参加者数（当時 105 件として記録した値・再現未確認）

当時は header の日時と差出人から測ったと記録した（件名は復号済みとの記録）。
**2026-11-30 の確認:** 現行の `census_license_review_archive.py` が取得・集計するのは月と件名で、
下表の返信時間・差出人の集計処理は持たない。以下の数値は再集計せず履歴として保持する。
日時・差出人を含む対象一覧、集計方法と出力を再現するまで、現在の再現済み指標として扱わない。

| | 値 |
|---|---|
| 返信が付いた提出 | **93 / 105** |
| **初回返信までの時間** | **中央値 10.2 時間** |
| **24 時間以内に返信** | **68%** |
| **参加者数** | **中央値 6 人**（最大 24 人）|

**2026-11-30 訂正:** 旧文の「modal な結果は『1 日以内に、6 人ほどから返信が来る』」は撤回する。
初回返信時間の中央値・24 時間以内の割合・スレッド全体の参加者数の中央値は別々の集計であり、
組み合わせた条件の頻度や最頻値を与えない。参加者数から、提出者を除いた 24 時間以内の返信者数も
投稿しない読者数も分からない。68% の分母や参加者の数え方を含め、対象ごとの記録と定義が必要である。

公開の議論へ応答する準備は必要だが、この表は審査負担・法的レビューの効果・承認確率を測っていない。
B3（長さ）と B1（法的レビュー無し）の評価を、この表の人数や通数から強めたり弱めたりしない。

### この測定が establish しないこと

**名称一致は下限である。** 件名に類型名を書かなかった提出は数えていない。
**「19 年で 3 件」は「少なくとも 3 件」であって「ちょうど 3 件」ではない。**
**そして本節は件名しか見ていない** ——**本文を読めば分類が変わるスレッドが在りうる。**

**🔵 承認率は測らなかった（測ろうとして、やめた）。** 提出スレッドの件名から
ライセンス名を取り、いまの SPDX 承認リストと突き合わせる方法を実装して走らせたが、
**誤対応が両方向に出た** ——*"GNU Affero General Public License"* が `GPL-2.0+` に、
*"Free Public License 1.0.0"* が `AFL-1.1` に、*"Eclipse Public License version 2.0"* が
`EPL-1.0` に当たる。**出た数（24%）は、根拠として使えない。**
**改名・legacy 経路・件名に名前を書かない提出が、いずれも一方向でなく両方向に効く。**
**防御できない数は出さない** ——**承認率が要るなら、理事会議事録**
（`ACD-1.0.board-decisions.md`・**決定の記録**）**から数えること。アーカイブは議論の記録である**（#139）。

## 1.90 `license-discuss` の**全期間**（307 か月・22,608 通）—— pre-review は 27 年で 5 件、沈黙しているのは我々だけだった

**§1.68 は n = 3 で「沈黙しているのは我々だけ」と結論していた。** 本日その節に
**「n = 3 は率を支えない」という逆側**を足した。**そこで母数を作り直した。**

**`license-discuss` の全 307 か月（22,608 通）を取得し、最初の投稿の本文で
「`license-review` へ出す前に意見が欲しい」と明示したスレッドを全数拾った。**

| 日付 | 誰 | 種別 | 通数 |
|---|---|---|---|
| 2019-08-03 | Contribution Public License（個人）| reciprocal | **12** |
| 2024-09-30 | chewkeanho（個人・非弁護士・3 本同時）| 各種 | **15** |
| **2025-09-30** | **PUWL v1.0（個人）** | **universal waiver** | **30** |
| 2025-10-27 | TERO-GL-1.0（Teradyne Robotics A/S・企業）| graphics | **29** |
| **2026-08-26** | **我々（ACD-1.0）** | **公有化の献呈** | **1（返信ゼロ）** |

### 🔴 §1.68 の結論は、母数を 3 → 5 にして**強くなった**

**27 年で 5 件しかなく、返信がゼロなのは我々だけである。**

**そして最も近い類型が、最も多く返信を得ている。** **PUWL は「universal waiver license」で、
個人が `[DISCUSS]` として投稿したもの** ——**我々と種別も立場も投稿の形も最も近い 1 件が、
30 通を得ている。** 我々は 1 通である。

### 🔴 もう 1 つ、分岐に直接効く事実

**5 人のうち、その後 `license-review` に投稿したのは我々だけである**（他の 4 人は
`license-review` の全 199 か月に 1 通も現れない）。**しかも我々の `license-review` 投稿は
他人のライセンスへの review であって、ACD-1.0 の提出ではない。**

**つまり 27 年間、`license-discuss` の pre-review が、その人自身の `license-review` 提出へ
繋がった例は 1 件も無い。**

**⚠ 限界**: 別のアドレスで提出していれば数えられない。**確立するのは「同じアドレスでは
繋がっていない」ことだけである。**

### ⚠ この節の初版は、我々に**有利な**方向へ誤っていた

**最初の走査は「候補 10 件・返信ゼロ 50%・我々だけではない」と出した。** 原因は 2 つ:

1. **件名の encoded-word（`=?utf-8?q?=5BEXTERNAL=5D_...`）を復号していなかった**ため、
   **PUWL への返信が別スレッドとして数えられ、PUWL が「返信ゼロ」に落ちた。**
2. **ライセンスの pre-review ではない投稿 4 件**（1999 年の完成報告 / 2005 年の
   「どの既存ライセンスを選ぶか」の相談 2 件 / 2026 年の preprint 紹介）を母数に入れていた。

**本日 15 度目の検出器の誤りであり、そして今日初めて、誤りが我々に有利な向きだった。**
**不利な一覧を持つ規律は「不利に盛るな」を言わないが、同時に「有利に盛るな」も言っている。**
**このドシエは *check us* を掲げているので、有利側の誤りの方が高くつく。**


## §1.91 と §1.93 の移転先 —— `ACD-1.0.dig-2026-09.md`（2026-09-17）

**この file が 985 行で advisory (900) を鳴らしたので分割した。BLOCKING (1,000) には当てていない**
（残り 15 行だった）。

**⚠ 分割線は「アーカイブ全体の測定」という既存の規則の*内側*で引いた。** 予算表の規則は
「個別スレッドの読み → `review-precedents.md` / アーカイブ全体の測定 → 本 file」だが、
**本 file の中が既に 2 種類になっていた** —— **件数の census**（§1.87 / §1.90 —— 全期間を数え、
参照クラスの大きさを出すもの）と、**仮説の検定**（§1.91 / §1.93 —— 2026-09-17 に 93 か月を取得して、
長さ・新参・個人・問いの重さが返信を説明するかを当てたもの）。**読み手も用途も違う。**

**節番号は動かしていない**ので既存の `§1.91` / `§1.93` 参照は新 file の同じ節へ解決する。

## §1.73 と §1.89 の移転先 —— `ACD-1.0.review-venue.md`（2026-09-28）

**この file が 931 行で advisory (900) を鳴らしたので、既存の規則の*外側*にあった 2 節を移した。**
§1.73（Chestek 氏（委員・元委員長）が名指しで謝辞した・**1 通の読み**であってアーカイブ全体の測定ではない）と §1.89（提出者が他人の
ライセンスも審査するか・**誰がそこで書いているか**）は、いずれも `review-venue.md` の基準
「審査の場がどう働き、誰がそこで書いているか」に当たる。**件数の census（§1.87 / §1.90）は前回の分割記録どおり
ここに残した。** **節番号は動かしていない**ので、裸の `§1.73` / `§1.89` 参照は新 file の同じ節へ解決する。


## 1.617 測定の再現境界 —— 数値を「再現済み」と呼べる条件（2026-12-30）

**この file の数値は、入力・器具・再現可否を同じ欄で示さない限り、承認の根拠として過大に使ってはならない。** 2024-01〜2026-09 の `license-review`（804 通・111 スレッド）と `license-discuss`（443 通・30 か月）は、取得窓と解析方法を記録しているが、全月の生 `.txt` をこのリポジトリに固定していない。`rounds/` にある個別の写しは、アーカイブ全体の入力の代替ではない。

| 測定群 | 入力・器具 | このリポジトリだけでの再現性 | 扱い |
|---|---|---|---|
| `license-review` / `license-discuss` の 804 / 443 通の窓の節（§1.87・§1.90 は全期間 6,272 / 22,608 通で別の窓。写しは repo の外の `~/osi-archive-cache`） | 取得窓、折り返しヘッダ展開、本文からの形抽出を記録。取得した全月の入力ファイルは未固定 | **再現未確認**。同じ窓を再取得しても、削除・改訂・取得順で差が出得る | 取得日と入力 SHA が無い版は `historical-only` と呼ぶ |
| §1.87(c) の返信時間・参加者数 | 当時の集計値を保存。現行 census の月・件名とは別 | **再現未確認**（既存の制約どおり） | 他の中央値・割合と合成せず、予測や審査負担の代理にしない |
| SPDX／承認済み本文の件数 | 測定した外部 revision を節ごとに記録する必要がある | revision と入力写しが同時に無ければ **再現未確認** | revision、取得日時、対象集合、誤命中除外を一組で示す |

### 再現ゲート

1. 取得ごとに、URL／窓、取得日時（UTC）、入力ファイルの SHA-256、解析器の commit、実行コマンド、折り返し・引用除外・大小文字の規則を記録する。
2. 入力の全体を保存できない測定は `historical-only` と明記し、再現済み・現在値・母集団の全数という表現を使わない。個別の `rounds/` 写しがあることだけで全体入力があるとはしない。
3. 再取得したときは、旧入力と新入力の件数・スレッド境界・分類を別々に比較する。差があれば旧値を上書きせず、取得差・解析差・原典変更のどれか未確定として残す。
4. 再現未確認の数値を、承認率・審査期間・読者数・審査負担の推定へ結合しない。結合する場合は、各値が同じ入力集合・同じ時点・同じ単位であることを別表で示す。

**未確認・不利な側**: 全月の生アーカイブが固定されていないため、第三者はこのリポジトリだけで 804／443 の全数を決定的に再計算できない。公開分が不完全という既存の限界も残る。再現ゲートを満たしても、抽出語の選び方、未公開・削除された投稿、OSI の判断、OSD 適合、承認を保証しない。

**反映**: なし（測り方と記録の境界だけの節で、register・against・errata・草案に渡す新しい事実は無い。値の再取得は Mac 組の取得の後）

**作成: OpenAI Codex (ChatGPT) · AI-generated**
