---
file: LICENSES/REVISION-PROTOCOL.md
audience: 次のセッションの実装者（一次読者） / OSI license-discuss・license-review の参加者（§0 の英文）
last-updated: 2026-12-28
canonical-ref: LICENSES/FROZEN.md (凍結と venue の単一ソース) / LICENSES/ACD-1.0.discussion-log.md (指摘の記録) / LICENSES/ACD-1.0.errata.md (既知の欠陥)
---

# 改訂サイクルの手順（長期戦の骨格）

**運用方針（2026-09-04 オーナー）**: 届いた議論をそのまま全部取り込む → 本申請 → レビュー →
全部取り込んだ改善版を申請 → レビュー → …… を、承認されるまで繰り返す。**リアルに長期戦**で、
セッションは何度も入れ替わる。この文書は、**返信が届いてから設計を考えなくて済むように**
先に決めておくためのものである。

## 0. English summary — two commitments

**Feedback is recorded verbatim.** Whatever arrives from **the list** is archived unaltered in
`LICENSES/rounds/`, separately from any analysis of it. Our reading may be wrong; the record of
what was actually said must not be. Summaries live elsewhere and are always marked as ours.

**The reviewed text is never mutated.** A revision ships as a *new version alongside* the old
one. ACD-1.0 stays byte-identical for ever, because it is what the list read. This is not a
courtesy — a discussion whose subject changes underneath it is not a review of anything.

## 1. 1 ラウンドの流れ

| 段 | やること | 落とし穴 |
|---|---|---|
| **① 受領** | **公開アーカイブを一次経路として自分で読む**（オーナーの転送を待たない）。`https://lists.opensource.org/pipermail/license-{review,discuss}_lists.opensource.org/` の索引から月次 `.txt` を**ブラウザ相当の UA** で取り、`LICENSES/rounds/<YYYY-MM-DD>-<venue>[-<thread>]-<sent\|<相手>-received>.txt` へ**無改変**で保存する。整形・要約・翻訳・並べ替えをしない | ここで手を入れると、以降のすべての判断が検証不能になる。**アーカイブの方が転送より速い**（オーナー 2026-09-07）。オーナーが貼った全文も同じ規則で保存するが、**出典はアーカイブを優先する** —— 送信控えは手元にしかなく審査者が確かめられないのに対し、アーカイブは**配送された形**であり読み手が実際に読むものだから |
| **② 分解** | 指摘を 1 件 1 行へ分解し `ACD-1.0.discussion-log.md` に追記。**不利なものから先に**書く | 「同じ趣旨」でまとめない。まとめた瞬間に 1 件が消える |
| **③ 分類** | 各件を `認めた` / `反論した` / `次版候補` / `撤回検討` / `未回答` のどれかへ（2026-09-28: 旧値 `1.1 候補`。行き先は**現在の草案**の CHANGELIST ＝ いまは `ACD-1.4-CHANGELIST.md`（2026-11-01 訂正: 旧文は `ACD-1.2-CHANGELIST.md` を名指しし、1.2・1.3 の確定後も古い行き先を指していた。**2026-11-23 追記**: 1.4 も 2026-11-23 に確定したので、いまの行き先は `ACD-1.5-CHANGELIST.md`。**2026-12-04 追記**: 1.5 も確定したので、いまの行き先は `ACD-1.6-CHANGELIST.md`）。テキストの欠陥は `errata.md` へ、不利な事実は `against.md` へ**行を足す**（既存行は消さない） | 反論できるからといって against から消さない。status を動かすだけ |
| **④ 応答** | list へ返す。**答えていない件を答えたことにしない** | 未回答は未回答と書く |
| **⑤ 改訂** | §2 の版管理に従って次版を作る。**1.0 は触らない** | 凍結解除＝1.0 を編集してよい、ではない |
| **⑤b 改訂は我々が書く** | 指摘に同意したなら、**改訂版のテキストをこちらが起草して出す**。「直すべきだと思う」と述べるだけ、あるいは**他者に改訂を募る**のは、審査上は改訂していないのと同じ | **実例がある。** Berkeley Artistic V5 の否決理由は *"agreed that a revision was advisable … only solicited others to revise the license and **did not submit an amended version**"* （`review-corpus.md` §1.69）|
| **⑥ 再提出** | §3 のゲートを全部通してから出す | 通っていない項目があるなら出さない |

### ⚠ 速さについて、この節は何も言っていなかった（2026-09-28 追記）

**通った提出者がどう振る舞ったかを初めて測った**（`gap-measurements.md` §1.130）。
**我々の類型に最も近い承認（CAL = 新規・激しい係争・テキストで立った）の提出者は、
465 通のうち 118 通を書き、他者の発言に中央値 0.9 時間で返している。**

**目標にはしない** —— 資源が違う（弁護士・client 付き）し、**n は 3 件で因果ではない**。
**逆の例も同じ表に在る**（Unlicense の提出者は 1 通だけ。ただしあれは経路 B = 既存の普及で通った）。

**決められるのはここまで**: **返信が届いた日のうちに、少なくとも「受領した」と「①〜③ のどこまで
進んだか」を返す。** **これは AI が文面を作らずとも steward だけで実行できる**
（B14 の下で、リストへ送る文は steward が自分で書く）。
**⚠ 返信を送るのはオーナーで、この節はその日にすることの基準として置く**（**2026-11-02 訂正**: 旧文は「実行はオーナーの判断であり、この節は提案として置く」で、2026-09-28 時点の書き方のまま残っていた。2026-10-24 のオーナー明言「OSI通過の為の何かで私の裁可が必要なものは無い」以降、**何を・いつ送るかは AI が決めて記録し、送る行為と文面の語はオーナー**である —— 同じ文書の §3.6 と `OSI-APPROVAL-PLAN.md` 冒頭が既にそう述べており、この行だけが古い分担を述べていた）。

## 1.5 「② 分解」で使う境界分解の型

指摘が「**この条項は open source ではない**」の形で来たとき、認める / 反論する の前に
**どこで越えたのか**を分解する。2026-09 の OpenMDW レビューで実際に使われた形:

1. **引き金**そのものが駄目なのか（例: copyright litigation を trigger にすること自体）
2. 引き金は許容でも、**効果の範囲**が広すぎるのか（例: all grants の termination）
3. **対象者の範囲**が広すぎるのか（例: "any person or entity" まで及ぶ）
4. **判断の時点**が早すぎるのか（例: merits determination 前の filing / maintaining で発火）

**なぜこの型か**: 指摘を丸ごと受けると条項を捨てることになり、丸ごと反論すると議論が止まる。
4 つのうちどれが越えているかを特定できれば、**直す量が最小になり、直せない場合も「どこが
直せないか」を言える**。一般形は「**引き金 / 効果 / 対象 / 時点**」で、termination 以外の
条件条項にも当たる。

**落とし穴**: 分解は反論の道具ではない。**4 つ全部が越えている**という結論もありえて、その
場合は分解がそのまま撤回の根拠になる。分解して有利な枝だけ答えるのは ④ の「答えていない件を
答えたことにしない」に反する。

## 2. 版管理 —— 1.0 は永久に凍結、次版は横に置く

**決定（2026-09-04）**: 改訂は**上書きではなく併置**にする。

> **根拠は我々の理屈だけではない（2026-09-13 に process ページを再取得して確認）。**
> OSI 自身が *"**a license cannot be changed while it is being considered**. If the license submitter
> would like to change the language of the license, **the current version of the license should be
> withdrawn from review and an updated version submitted**"* と書いている
> （`https://opensource.org/licenses/review-process`・逐語と含意は `ACD-1.0.review-rules.md` §1.82）。
> **この規定は正式審査中の本文の差し替えを禁じるもの。公開版を永久に凍結するこちらの方針は、その期間を超える独自の版管理である**（2026-12-01 訂正）。凍結・固定の指定は `FROZEN.md` と `ACD-1.5-GATE.md` に従う。
>
> **ここから、この文書に書かれていなかった一手が出る** ——**`license-review` に出したあとで
> 版を替えるなら、「送り直す」のではなく「取り下げてから更新版を提出する」。**
> **下の手順は取り下げを含んでいなかった**ので、分岐 B（次版を出す）の実行時に必ず参照すること。
>
> **同じ段落は、採用したい変更を一度にまとめることを推奨する** ——
> *"wait and **collect all the desired changes in a single new submission** rather than withdrawing
> and resubmitting the same license several times"*。
> **対象は採用したい変更（desired changes）であり、届いた提案を全て採用する義務ではない。** 同じ節は変更提案に従う義務は無いとも述べる。全ての意見を検討して答えるこちらの方針と、採用する変更をまとめて提出する推奨を分ける。

> **実体化した（2026-09-10）。** オーナーが「現行は保持、次版を作って改善し続けるのは問題ない」と
> 述べたので **`LICENSES/ACD-1.1-DRAFT.txt`** を置いた（**2026-09-28 訂正**: 当時の file 名は `ACD-1.1-DRAFT.txt`。2026-09-17 の確定で `ACD-1.1.txt` へ改名し 1 行目は FROZEN TEXT になった。確定時の一括置換がこの文の file 名まで書き換え、「`ACD-1.1.txt` を置いた。まだ `ACD-1.1.txt` ではない」という自己矛盾を残していた）。**まだ `ACD-1.1.txt` ではない** ——
> **草案は 1 行目で NOT IN FORCE / NOT SUBMITTED / NOT APPLIED を述べ、`FROZEN.md` にも
> `LICENSE` にも AIO 層にも登録していない。** 下の手順（FREEZE-DATA に行を足す / `LICENSE` と
> AIO を新版へ向ける）は、**版として確定するときに初めて行う。**
> **いま在るのは「次版の作業場」であって「次版」ではない。**
> 守っているのは **Check 468**（身分表明 / 純 ASCII / 参照の解決 / 申告語数の一致）と
> **Check 468d**（**gap を担う §6 / §9 / §8.4 の射程語が失われないこと**）。

- `LICENSES/ACD-1.0.txt` / `.spdx.xml` / `.machine.json` は**恒久的に凍結**する。list が読んだ
  テキストだからで、これが動くと過去の議論が何についてのものだったか分からなくなる。
- 次版は `LICENSES/ACD-1.1.txt` などとして**新規に置く**。本文 §16.4 は改変版が
  `ACD-1.0` の識別子を名乗ることを禁じており、**別版が別識別子を持つのはその要請そのもの**である。
- `FROZEN.md` の FREEZE-DATA 表は**行を足す**（置き換えない）。Check 453 は表を単一ソースに
  するので、1.0 の行を残したまま新版の行が増える形になる（**2026-09-28 訂正**: 旧文は「1.1 の 3 行」と書いていたが、実際に増えたのは `ACD-1.1.txt` と `ACD-1.1.machine.json` の 2 行 —— spdx.xml は SPDX 提出時に作る物で 1.1 には無い）。
- `LICENSE`（適用宣言）と AIO 層の宣言は、**このリポジトリが適用する版を切り替えるときに**新版を指すように更新する（**2026-09-28 訂正**: 旧文は凍結と同時に更新するように読めた。**凍結は本文の byte の約束であって、どの版を適用するかの約束ではない** —— 1.1 は凍結したが適用は 1.0 のままで、切り替えは提出版の確定手順 (5) で行う）。ここは Check 444 が
  cross-surface の一致を強制するので、片側だけ直すと落ちる。
- **2026-12-23 追記（統合・`ACD-1.0.review-readings-13.md` §1.593・§1.594・§1.596 の反映）: 出す版と適用する版を揃える根拠は、決める側と steward の記録にも在る。** 承認は特定の字に付く —— Villa 氏は 2013 年に、数語だけ違う変種について [*"it is not possible for OSI to approve every variation, so we cannot say if a specific variation is approved"*](rounds/2013-07-license-discuss-faq-slight-variations-villa-observed.txt#L44-L46) と書いた（§1.593）。版を重ねる側の扱いは 2 つ記録に在る: Rosen 氏は 2005 年に、自分のライセンスの前の版について [*"Those earlier versions are still OSI approved, and software distributed under those licenses is still open source."*](rounds/2005-08-license-discuss-de-recommendation-rosen-earlier-versions-still-approved-observed.txt#L37-L39) と書き（§1.594）、Villa 氏は 2010 年に Mozilla の法務として、MPL の改定で [*"asking OSI to deprecate the old license once we're done"*](rounds/2010-03-license-discuss-updating-mpl-villa-deprecate-old-observed.txt#L25-L26) を、これから取り組む予定の論点の 1 つに挙げた（§1.596）。**いまの状態（2026-12-23）**: 出す版の指定は 1.4（`ACD-1.0.submission.md` の SUBMISSION-TARGET）、このリポジトリが適用しているのは 1.5 で（`LICENSE` の `Full text:`）、2026-12-25 の後は 1.6 を適用する（`ACD-1.6-CHANGELIST-4.md` の議題 136 の (1)(2)）。オーナーが出す想定は 1.7 か 1.8 で、その版を確定した日にこのリポジトリへ適用して、出す版と適用の版を揃える。それまでの間、このリポジトリが適用している版は承認を求める字ではない —— 入口（`REVIEWERS.md`）が版を分けて書くのはこのためで、提出の日に揃っていなければ、利用者が 1 件という事実（register の B2）も「承認を求める字の利用者は 0 件」になる。**逆側**: Villa 氏 2013 は古い permissive ライセンスの数語の変種についての文で、steward が番号を付けた版の話ではない。Rosen 氏 2005 は承認済みのライセンスの前の版の話で、未承認の版を重ねる ACD とは事情が違う。Villa 氏 2010 は steward の側の求めで、OSI が求めたのではない。3 通とも、通に OSI の役の署名は無い。
- **2026-12-28 追記: 揃える根拠のうち、いちばん重いのは理事会の採決である（`ACD-1.0.review-readings-14.md` §1.607）。** 理事会は 2005-09-12 に、Open-Realty License を [*"on the basis of the inconsistency between the license we have and the one the author is apparently using now"*](rounds/2026-12-24-osi-board-minutes-2005-09-12-snapshot.txt#L80) という動議で却下した。上の 3 通には OSI の役の署名が無いが、これは議事録に在る決定である。**いまの ACD はこの形に当たる**（出す版 1.4・適用 1.6）。版が違うまま送れば、利用者が 0 件になるだけでなく、同じ理由を問われうる。審査者向けの答えは `ACD-1.0.review-responses-boilerplate.md` の Q32 に置いた。**逆側**: 21 年前の 1 件で、同じ行は再利用できないことと返事の無いことも挙げている。ACD は版ごとに番号と SHA-256 が在り、どの字を出したかは曖昧にならない。`submission_gate.py` はこの不一致を NOTE で知らせるだけで止めない。止める項目へ上げるかは 5 人の合議で決める。
- 同じ切り替えの日に、その版の逐条の下書き（`ACD-<版>-CLAUSE-REFERENCE-DRAFT.md`）を `ACD-<版>.clause-reference.md` へ改名する（2026-11-30 追記）。Check 464b は適用中の版（`LICENSE` の SPDX-License-Identifier から導く）の逐条をこの名で読み、無ければ「逐条が見つからない」と鳴る。確定の道具は改名しない（1.4 は 2026-11-23 の合議の小議題 3a で手で行い、現在形の参照を一括で直した）。

**版ごとの成果物と、版を跨いで更新する資料（2026-12-01 訂正）。**

| 版ごとに保存する成果物 | 版を跨いで更新する台帳・資料 |
|---|---|
| `ACD-<v>.txt` / `.machine.json` / 作成した版の `.spdx.xml` | `comparison.md`（他ライセンスとの比較） |
| `ACD-<v>.clause-reference.md`（適用版の逐条） | `jurisdictions.md`（法域の地図） |
| 次版の `ACD-<v>-CHANGELIST.md` と逐条の下書き | `REVIEWERS.md`（入口・現況） / `REVISION-PROTOCOL.md`（この文書） |
| — | `ACD-1.0.submission.md`（現在の提出対象の事実と根拠。送信文そのものではない） |
| — | `ACD-1.0.errata.md`（欠陥が存在する版と、後続版での修復状況を記録） |
| — | `ACD-1.0.discussion-log.md`（全ラウンド通し。ラウンド列を足す） |
| — | `ACD-1.0.against.md`（全ラウンド通し。不利な事実を蓄積） |

**`ACD-1.0` を含むファイル名だけで、内容が 1.0 に限定されると判断しない。**
提出対象は `submission.md` の `SUBMISSION-TARGET`、欠陥の対象版は errata の各行で確認する。
過去に送受信した実物は `rounds/` の日付つき記録に保存し、更新される提出材料を
「その版で出した文面」の代わりにしない。private off-list correspondence は同 README の例外に従う。

台帳を通しにするのは意図的である。**版を変えるたびに不利な事実や欠陥の一覧が短くなるなら、
それは改善ではなく記録の消去**だからで、解決した項目は行を残したまま status と対象版を更新する。

## 3. 再提出の前に通すゲート

全部 ✅ でなければ出さない。ひとつでも欠けたら、**出さない理由を discussion-log に書く**。

**ゲート 0（2026-09-09 新設・他のすべてに先行する）。**
**OSI Moderators は同日、両リストへ「AI が全部または大半を書いたと疑われる投稿は拒否する」と
投稿し、両リストが「AI が自律的に参加しライセンスを起草する proof-of-concept」に使われていると
述べた**（逐語は `rounds/`・分析は `against.md` #119 と `ACD-OSI-BOTTLENECKS.md` B14）。
したがって **送信可否そのものがオーナーの判断事項**になった（**2026-11-01 注**: これは 2026-09-09 時点の記述。2026-10-24 のオーナー明言「OSI通過の為の何かで私の裁可が必要なものは無い」以降、**何を・いつ送るかは AI が決めて記録し、送る行為と文面の語はオーナー**である。2026-11-01 にオーナーが確認）。**AI は送る文面を完成品として
提示しない。** 併せて、更新されると予告された Code of Conduct の公開を確認すること
（*"We'll share more details soon."*）。**開示（`submission.md` §E.1）を薄めて回避しない。**

**ゲート 0b（2026-09-15 新設）—— 分岐 (a) を、聞かれる前に決めておく。**
**2026-09-15 の返信で steward は「素直な読みなら現在のやり方を変える」と*先に*述べた**
（`rounds/2026-09-15-offlist-nick-vidal-round3-sent.txt`）。**したがって (a) の中身は、
答えが来る前に決まっていなければならない。これは「待ち」ではなく、いま手を動かせる作業である。**

**通知は 2 つの条件を述べる。** 著者が慎重にレビューしていない AI 生成投稿を認めず、
*"an AI has been responsible for **all or most of a
message**"* と疑われる投稿は拒否するとしている。**人間が送信・確認したことだけで、
大半が AI 生成の投稿を許容するとは読まない。** このリポジトリでは、リストへ送る文面の*語*を
人間が書く運用を保つ。下の資料の形態によって通知の適用を免れるとは前提にしない。

| 面 | 素直な読みの下で許される | 許されない | 根拠 |
|---|---|---|---|
| **リストへ送る文面の語** | steward が書く | AI が起草して送る | 通知の後半節 |
| **外国語としての推敲・翻訳** | **許される** | — | **通知が *"appropriate"* と明示**（2026-09-09） |
| **legalese の読解・論点の整理** | **許される** | — | 同上（*"organize one's thoughts"*） |
| **測定・数値の算出とその提示の整理** | **許される**（2026-09-15 の返信が実際にこの形で、最終段落で開示している）| 測定を口実に文面ごと起草すること | 通知の区別（*assisting* 対 *independently generating*）|
| **ライセンス本文そのもの** | 公式手順に従い単純テキストを添付し、起草経緯の開示を保つ。**添付だから AI 投稿方針の外にあるとは確認されていない** | 開示を薄めること、添付形式だけで免除と判断すること | process ページのライセンス写しの要件 / AI 通知 / §E.1 |
| **添付する資料（比較・逐条・測定）** | 必要な比較・根拠を提示する。**process ページはこれら全てを添付にするとは指定せず、AI 通知にも添付物一般の免除は無い** | AI が書いた投稿を添付へ移して方針を満たしたと扱うこと | process ページの追加情報・比較要件 / AI 通知 |

**2026-12-01 訂正: 添付形式と起草経緯の開示は、投稿方針への適合や受付を確約しない。**
[通知](https://lists.opensource.org/pipermail/license-review_lists.opensource.org/2026-September/006256.html)は、自律参加とライセンス起草の実証にも言及している。
「自分で書いた」という自己申告だけでも、対象範囲の未確認は解消しない。
**1 通ごとに何を AI にさせたかを本文で述べる**という開示は続ける ——
**2026-09-15 の返信が実際にそうしている**（*"I used AI to organize the measurement data that forms
the basis of this response, I wrote everything else myself"*）。**これを毎回やる。**

**提出パケットへの反映（2026-11-23）。** `submission.md` §B.0 は、5 人の合議の議題 3b により、
ACD-1.0 向けの完成メールから、提出対象 ACD-1.4 の事実と根拠の箇条へ変更済みである。
以前この段落が記した「いま restructure はしない」は現在の手順ではない。旧文面は git 履歴に残す。
**送る語はオーナーが書く。材料を文に組み直して写すだけなら、材料化したことでは投稿方針の問題を解消できない。**
要求項目の存在を機械で照合することと、人間が自分の言葉で説明することを分けて扱う。

1. 受領全文が `rounds/` に無改変で入っている（**⚠ 第三者との private off-list correspondence は例外**
   —— 本文を公開せず metadata と stub だけを残す。`rounds/README.md` の例外節・`against.md` #217/#219）
1b. **レビューされたテキストの byte が pin されている**（**分類より先に**）。
    **2026-09-14 新設** —— 初の外部レビューを 15 点に分解し、各点を**現行草案に当てて**判定したが、
    **「読まれたのが現行草案である」ことは、その時点では仮定だった**（後から byte 一致を確認し、
    結果は合っていた）。**旧版が読まれていれば、分類の全体が別の成果物についての測定になる。**
    **受領時にやること: 提出者から現物を受け取り、`shasum -a 256` で repo の版と照合し、
    一致するなら値を `rounds/` の header に書く。一致しないなら、その版を先に特定する。**
    照合をまとめて行う入口は `python3 .github/scripts/identify_reviewed_text.py --file /path/to/received.txt`。
    `FROZEN.md` の全pinが実物と一致することを確かめ、全凍結版の全文と、区切り線がある版のヘッダを除く本文を raw bytes で比較する。
    一意に一致した版・範囲・SHAを確認する。入力名や現提出版からは選ばず、一致なし／複数一致なら分類を止めて現物を特定する。
    草案・部分引用・改行や文字コードを変換した写しは、この凍結byte照合の候補に含めない。1.5のGATE-PINは空白をつぶした指紋であり、raw pinの代用にしない。
    診断は読まれた事実や法的評価を認定せず、受領文・読了・門の記録を書かない。手動の `shasum` 照合も引き続き使える。
2. 指摘が 1 件残らず discussion-log に分解され、分類が付いている
3. 反論する件は**根拠**が書いてある（「納得しなかった」だけにしない）
4. errata が新版の実態と一致している（直した項目は「直した」と記録し、消さない）
5. against.md に新しい不利な事実が反映されている
6. `FROZEN.md` に新版の digest 行が足され、`shasum -a 256 -c` が全行 OK
7. `npm run verify` = 0（Check 444 / 453 / 458 / 460 を含む）
8. 前版との**差分と理由**が公開されている（何をどの指摘で変えたか）
9. venue の記述が `FROZEN.md` の VENUE-DATA と一致（Check 458）
10. **送信後、公開アーカイブで実物を確認する**（送信控えではなく、**配信された形**で）。
    **2026-09-13 新設** —— 我々が `license-review` へ送った substantive な 2 通は
    moderation に拒否され、リストに現れなかった（`against.md` #128）。
    **リストの側からは「送れていない」と「応答しない」は区別がつかず**、理事会議事録には
    *"lack of communication with their submitters"* だけを理由に取り下げられた提出が 2 件あり、
    2026-05-22 以降、委員会は応答しない提出者を**理事会の議決なしに**却下できる
    （`ACD-1.0.board-decisions.md` §4）。**2026-09-24 の議事録で最初の行使が記録された ——
    4 本を *"Poor drafting"* で却下し、うち 2 本の理由は *"argument without revision"*
    （応答はしたが直さずに反論した）だった（§4a）。指摘には説明だけでなく、直した版で応える。**
    **初回申請が届いていないことと、始まった審査への返信が届かないことを区別する。** 初回申請の未達だけでは審査開始を確認できず、
    送信控えの日から Decision Date を数えない。審査中の返信の未達は、提出者が応答していないように見える別の問題である。
    [公表手続き](https://opensource.org/licenses/review-process) に沿い、初回申請と各返信それぞれの配信を記録する。
    **初回の配信を確認できないうちは「提出済み」と書かない。**

    **⚠ このゲートの逆側（2026-09-13・同日に書いた）。** これは**送信後**の確認であって
    **送信前の条件ではない。** 配信は送ってみるまで確かめられないので、
    **「確認できるまで送らない」と読むと循環し、無期限の先延ばしの口実になる。**
    **正しい読みは 3 つ**: (a) **送るのを止めない**、(b) 送った後は**アーカイブに現れるまで
    「提出済み」と記録しない**、(c) **現れなかったら、追撃するのではなく moderator へ照会する**
    （空へ向けて何度も送るのは §3.5 が禁じている）。
    **ゲートを足すことには常にこの費用がある** —— **「まだ通っていない項目がある」は、
    やらない理由として最も使いやすい形をしている。**

## 3.5 何も返ってこないとき

**沈黙は既定の状態であって、異常ではない。** `license-discuss` の 2024-01〜2026-09 を全数調査
すると、**スレッドの 22%、ライセンスを持ち込んだものに限っても 18% が返信ゼロ**である
（`PEER-REVIEW-WATCH.md`「沈黙の基準率」）。ACD が同じ状態になることは十分ありうる。

> **⚠ 2026-09-09 に、ここに書いてあった例が古くなっていた。** 旧文は
> 「ModelGo は 2026 年に 3 度出したフォローアップに**いずれも返信を得ていない**」と述べていた。
> **書いた時点では真だったが、2026-08-28 に McCoy Smith 氏が Licensing Committee として返信し、
> 以後そのスレッドはリスト上で最も活発になった。** 沈黙の例として引くなら、正しい形は
> **「2026-01 / 05 / 07 の 3 通に返信が付かず、2026-08-28 に初めて付いた」**
> —— **2026-11-30 訂正:** 約 7 か月は最初に挙げた 2026-01-27 からの期間である。最後の
> 2026-07-26 のフォローアップから 2026-08-28 の返信までは UTC の暦日で **33 日**。
> 3 通それぞれの待ち時間を混ぜない（原典の日時へのリンクは `PEER-REVIEW-WATCH.md`「決定の機構」）。

- **沈黙を判定に読み替えない。** 返信が無いことは、却下でも承認でもない。
- **フォローアップは稀に、そして繰り返さない。** 空へ向けて何度も送るのは、審査側の帯域を
  奪うだけで、こちらの信用も減らす。
- **沈黙も記録する。** `discussion-log.md` に「この期間、反応なし」という entry を足す。
  **空のログは「まだ何も起きていない」を意味しない** —— 何も書いていないだけかもしれない。
- **沈黙の間に何をするかは決まっている。** 本文は凍結のまま、ドシエの精度を上げ、
  同時代 instrument を観察し、指摘が来たときに即座に回せる状態を保つ。**待つことと
  止まることは違う。**

## 3.6 `license-discuss` から `license-review` へ、いつ移るか

**この文書で唯一、決まっていなかったのがここだった。** §1 は指摘が届いたあとの回し方を、§3 は
再提出前のゲートを、§3.5 は沈黙の扱いを定めている。だが**そもそも次の venue へ進む判断**の
根拠がどこにも無く、**定義されていない signal を待つ形の保留**になっていた。

**実行はオーナーが行う**（メールを送るのは人間である）。ここで決めるのは**判断材料**であって
送信の可否ではない。

### 分岐 A —— 実質的な議論が届いた場合

**§1 の 1 ラウンドを閉じてから移る。** 閉じるとは (1) 全件に応答した (2) `errata.md` と
`against.md` を更新した (3) 次版の要否を決めた (4) §3 のゲートを全部通した、の 4 つである。

**議論の最中に venue を変えない。** 読まれているテキストと議論の対象がずれると、そこまでの
議論が何についてのものでもなくなる（§2 の版管理と同じ理由）。

### 分岐 B —— 沈黙が続く場合

> **2026-09-17 オーナー: 移動の時期が決まった。** 「**返信来ても来なくても、来月のカンファレンス
> 結果を取り込んで、本申請に出したい**」。**したがって引き金は返信でも日数でもなく、
> 来月のカンファレンスである。** 併せて「**Nick さんには必要事項は返答済み**」——
> moderator の 5 問への回答は 2026-09-07 に送られており、前提条件は満たされている。
>
> **これが作業の優先順位を決める**: **(i) カンファレンスで出たものを取り込む先は
> `ACD-1.2-DRAFT.txt` と `ACD-1.2-CHANGELIST.md` である**（1.1 は凍結済み・Check 453 が pin。**2026-10-17 追記**: 1.2 も確定したので、いまの取り込み先は `ACD-1.3-DRAFT.txt` と `ACD-1.3-CHANGELIST.md`。**2026-11-01 追記**: 1.3 も 2026-10-25 に確定したので、いまの取り込み先は `ACD-1.4-DRAFT.txt` と `ACD-1.4-CHANGELIST.md`。**2026-11-23 追記**: 1.4 も 2026-11-23 に確定したので、いまの取り込み先は `ACD-1.5-DRAFT.txt` と `ACD-1.5-CHANGELIST.md`）。
> **(ii) 出す版は 1.2 になる**（**2026-11-01 訂正**: 1.2・1.3 は確定済み。**出す版は申請の日に確定する最新版**で、手順の現行版は `SUBMISSION-MATERIALS.md` §0）ので、`ACD-1.1-CHANGELIST.md` §0.13 と `submission.md` §B.0 の
> **確定手順 5 手**を 1.2 について実行する（版に紐づく Check の付け替え・§4c の数値の再導出・
> XML の生成・FREEZE-DATA への追加・適用版の判断）。**(iii) `license-review` へ送る本文は
> §B.0 のままでは送れない**（AI 起草である旨のバナーが立っている）——**語はオーナーが書く。**
> **(iv) 下の表は、移動の条件ではなく移動前に真にしておく項目として、そのまま生きている。**

**沈黙は同意でも却下でもない**（§3.5）。だが**無期限の保留の理由にもならない**。

**決める側の見立ても同じ向きを指す（2026-11-12 追記）**: 2017 年の委員長 Fontana 氏は *"I think the current Board is not inclined to give the equivalent of "advisory opinions" on the OSD, for better or worse. It is probably better to get clarity on this issue through actual submission of a license embodying some sort of license asymmetry."* と書いた（`ACD-1.0.review-readings.md` §1.187）。OSD の解釈について理事会の判断は、審査に出してからでないと得られない向きである。同じ報告で同氏は、list の沈黙を読んだ印とは見ていない。**逆側**: 2017 年の一人の見立てで、理事会の決定文ではない。discuss で指摘を受けて直すこと自体は否定していない —— 上の「review を足すのであって discuss をやめるのではない」と両立する。

**根拠は 2026-09-09 に差し替えた。** 旧文は「ModelGo は 3 回のフォローアップにいずれも返信を
得ていない」を根拠にしていたが、**それは後に返信を得た**（§3.5 の訂正）。**結論は変わらないが、
理由はより強いものになる** —— 同じ記録が示すのは「返信は来ないかもしれない」ではなく
**「返信までの間隔は月単位で、こちらの制御下にない」**である。ModelGo の場合は
**最後のフォローアップ（2026-07-26）から返信（2026-08-28）まで 33 日**で、
2026-01-27 のフォローアップからなら 213 日である（UTC の暦日の差）。初回提出（2025-02）からは
約 1 年半だが、途中の指摘・改訂を含む期間であり、無応答の長さではない（§3.5・2026-11-30 訂正）。
**待ち時間が制御外である以上、移動の引き金を「返信」に置けない**という結論は同じである。

したがって移動の条件を「**返信があること**」に置かない。置くのは
「**こちら側で言えることを言い切ったか**」である。以下はすべて我々の側だけで完結し、
かつ検証できる。

| # | 移る前に真であること | どう確かめるか |
|---|---|---|
| 1 | 知っていて開示していない不利な事実が無い | `against.md` —— 「不利は先に」の方式そのもの |
| 2 | 本文の既知欠陥が全件 errata にあり、各々に次版でどうするかが書いてある（2026-09-28 訂正: 旧文は「1.1」と名指ししていたが、1.1 は 2026-09-17 に凍結済みで次版は 1.2）| `errata.md` |
| 3 | 自己申告の件数がすべて実測と一致 | **Check 460**（機械強制。面は増えるので**数も範囲もここに書かない** —— 権威は `checks_license_self_reporting.py` の docstring。2026-09-09 に「面 a〜k」と書いてあったが実体は (l) まで在った）|
| 4 | 外部の事実がすべて移動時点で再確認済み | `AS-OF.md` の各行の日付 |
| 5 | `license-review` 宛の文面が、discuss で起きたことの要約を織り込んでいる | `submission.md` §B ＋ `discussion-log.md` §3（沈黙で終わったなら「反応は無かった」と書く） |
| 6 | 実務要件のうち**満たしていないもの**が本文に隠さず書いてある | `review-responses-meta.md` Q32b（出す版 1.4 の採用 0 件 / SPDX 未登録 / 外部支持なし。2026-12-28 訂正: 旧文は「採用実績 1 件」で、1.4 を適用していた 2026-12-04 までの値だった） |
| 6b | **出す版（または直前に list へ出た版との差）が `license-discuss` に少なくとも 30 日置かれている** | `license-discuss` のアーカイブで、配信された形とその日付を確かめる（送信控えでなく）。根拠は Chestek 氏 2026-01-23 の *"I suggest allowing at least 30 days for feedback on license-discuss before submitting to license-review"* で、早すぎる提出を *"hard "no""* と組にしている（`review-readings.md` §1.206）。**規則ではなく助言**であり、1.0 は 80 日以上置かれて返信が無い。それでも、出す版が list に一度も出ていないまま移れば、この文の形に当たる。**委員長の手続きの文（2026-11-29・`review-readings-8.md` §1.512・両側）**: Smith 氏 2026-01-05 は `license-discuss` を承認の感触を得る場に使うことを *"OK"* とした —— 6b で差を list に出すことは、委員長の文が使い方として認める側。同氏 2026-03-13 は *"does not result in the license being put through the approval process"* —— 6b の投稿は `license-review` への提出の代わりにならない。**限り**: どちらも場の使い方の記述で、30 日という長さの根拠にはならない（長さの根拠は上の Chestek 氏の助言だけ）。**〔2026-12-23 補い・`ACD-1.0.review-readings-12.md` §1.585〕** 決める側が「review の前に discuss へ」と言った 15 通（型で拾った下限）のうち、日数を挙げたのはこの 1 通だけで、6 通は議論の中身（熟した・合意・作り直し）を挙げた。30 日を満たしても、中身の物差しは残る（`ACD-1.0.against-2.md` #356）。逆側: 中身の物差しのうち個別の提出への 5 通は、指摘が出た後の勧めだった。list へ出す文はオーナーが書く（B14・ゲート 0）。**凍結済みの版を出すとき（2026-11-23 に 1.4 を list に出す前に確定した）は、確定の道具の gate_6b が走らない** —— 届いたら公開アーカイブの URL と日付を `FROZEN.md` の POSTED-VERSION marker に書き、`submission_gate.py <版>` が 30 日と 6c を確かめる（2026-11-23・marker の形は Check 453c） |
| 6c | **未読のスレッドが 0 で、読んだ節がすべて反映されている** —— (i) **確定の日に取得したアーカイブ**で `census_decision_statements.py threads` を回し直し、読んでいない数が 0（census の実行日と写しの取得日が確定の日と同じこと。写しは、先月の両リストが月の終わった後の取得で、今月の両リストが 3 日以内の取得で在るか、その取得が 404 と記録していること。古い取得の 0 では満たさない）、(ii) **すべての節**の反映が記録されている（範囲は `comparison.md`・本書・CHANGELIST を除く `LICENSES/*.md` の `## 1.N` の全節で、`review-readings*.md` のほか `review-rules.md`・`review-precedents.md` なども入る。Check 501b の照らす範囲と同じ）—— §1.242 以降は節の末尾の「**反映**:」の行、それより前の節は `REFLECTION-BACKFILL.md` の表の行（1 節 1 行・番号に § を付けない・§1.69 以下は文書の名を番号の前に置く）。行と表は反映先を名指すか「なし（理由）」と書き、**「未定」が 0** | 未読の数は census の出力（`THREAD-CANDIDATES.txt` と、年で分けた `READ-THREADS.txt`・`READ-THREADS-2010.txt`）で、`AS-OF.md` の行は Check 498 (h) がその 2 つから導いた数と照らす写しである。反映は Check 501（§1.242 以降）と Check 501b（表の行が見出しと 1 対 1 で、反映先が節の番号を引くこと。反映の無い古い節は 2026-11-16 に 0 になり、その日から BLOCKING で止める。表の「未定」の行は ADVISORY で数える）。**いまの状態**: 2026-11-16 の main で、確定の日の機械の門（`prepare_version_freeze.py` が呼ぶ gate_6c）は何も止めなかった —— 未読 0（候補 824）、反映の欠け 0、表の「未定」0、写しは 10 月を月の終わった後に取り直し、11 月は両リストとも 404（pipermail は月の最初の投稿まで頁を作らない）。**この日の空は確定の日の代わりにならない**: 確定の日に同じ取り直しをして空であることが条件である。根拠はオーナーの 2026-11-15 の言葉 *「OSI スレッドに未読が有り、未反映で本申請なんて出せないでしょ。全て読んで反映してこそ、出せるクオリティになるはずです。」*。**逆側**: census の候補は「決める側が発言し、ドシエがほとんど引いていない会話」で、未読 0 は候補の外を読み切ったことを意味しない（候補の外は `unquoted-decider` の一覧が別に出す）。また「読んだ」は決める側の通に絞った読みで、会話の全通ではない |
| 7 | `npm run verify` = 0 | CI |
| 7b | **パケット中の URL がすべて解決する** | 実際に取得して確認する。2026-07 の実例では、審査者の最初の返信 2 通のうち 1 通が「**your links are broken**」だった —— 中身を読まれる前に信用を削る種類の欠陥である |
| 8 | **OSI が提出時に求める項目がすべて埋まっている** | 一次資料は OSI の review-process ページ（隣のスレッドの観察で代用しない —— #77 でそれをやって 3 件落とした）。**New License** として: 本文の text 添付 / **OSD 準拠の積極的な言明** / 使用プロジェクトの特定 / steward の連絡先 / 名称と版 / **SPDX・ScanCode の識別子（無いなら「無い」と書く）** / **提案する tag（無いなら「無い」と書く）**、加えて **既存で埋まらない gap** / **最近似の承認済ライセンスとの比較** / **法的レビューの有無** |

**上の表が全部真でも「出すべきだ」とは言えない。**（2026-09-09 まで「**7 つとも**」と書いてあったが、表は 1 / 2 / 3 / 4 / 5 / 6 / 7 / 7b / 8 の **9 行**である。行を足したときに数を直さなかった —— この文書自身が §3 のゲート 3 で禁じている当のことである。**数を書かずに「上の表」と言う。**） ここが言えるのは「**出すなら、こちら側の準備で
欠けているものは無い**」までである。踏み切り（いつ・どの版を出すか）は AI が決めて理由を記録し、送るのはオーナーである（2026-10-24 改訂・旧文「踏み切りの判断はオーナーが行う」・`against.md` #278）。

**2026-09-11・オーナーが経路を 2 本あると述べた。** 原文: *「私の当初の計画は、ディスカッションで
受けた指摘全てを取り込み済みの改善版を OSI 申請に出すことでした。ただ……ディスカッションの
アーカイブの数が少ないから、半月ほど様子見してディスカッション結果を得られないようなら、
私たちで改善進めた次の版を本申請に出すことも考慮に入れてるよ。道は一つでは無いよ。」*

**これは上の表を置き換えない —— 表は「こちら側で言えることを言い切ったか」を測るもので、
オーナーの発言は「いつ判断するか」と「何を持って行くか」を述べている。** 3 つが加わる。

1. **観測の目安がついた。** 半月ほど（発言日から数えるとおよそ **2026-09-26** 前後）。
   **これは引き金ではない。** 日付が来ることは条件ではない。**判断は AI が材料から行い、送信はオーナーが行う**（§3.6 冒頭・2026-10-24 改訂。旧文は「判断はオーナーが行う」）。
   我々の側の仕事は、その日に**準備の不足が理由で選べない経路が無い**ようにしておくことである。
2. **「改善版」の中身が経路によって違う。**
   - **分岐 A（指摘が届いた）**: 改善は**リスト由来**。§1 の 1 ラウンドを閉じてから移る。
   - **分岐 B（沈黙のまま）**: 改善は**すべて自分で見つけたもの**である。1.1 草案が閉じている
     **12 件は全件が自己発見の errata** であって、誰かに言われて直したものは 1 件も無い。
     **⚠ 2026-09-26 注記: これは 2026-09-11 時点の数である。** 2026-09-22 には errata 30 件のうち
     自己発見 23 / 外部レビュー 6 / list 由来 1（E11・自分が出した未回答の問い）になっており
     （`ACD-1.2-CHANGELIST.md` 冒頭）、**「全件が自己発見」とはもう書けない。** 書ける形は下の 3 つの区別を保ったもの
     （`submission.md` の沈黙版を同日に訂正）。
     **したがって提出文はそう書かなければならない** —— 「指摘を反映した」と書けば嘘になる。
     書ける形は「**pre-review を求めた。アーカイブに返信は無い。本文の変更は自分で見つけた
     欠陥に対するもの**」である（**沈黙を支持と読ませない** —— §3.5・`against.md` #109）。
3. **分岐 B の方が、こちら側の準備は多い。** 送るのが 1.0 ではなく次版になるため、
   **送る前に版を確定させて凍結する**必要がある（§2）。確定の手順と、その日に CI が
   止まる場所は先に書いてある（`ACD-1.1-CHANGELIST.md` §0.13 と `submission.md` の確定手順）。

**同日の補足で、オーナーが判断の作られ方を述べた。**（**狭めたのではない** —— 本人明言「狭めたつもりは無いよ。それに、二択では無いよ」。） 原文: *「もちろん、ディスカッション結果を得られるのが
ベスト。ディスカッション結果が来そうにない目安が半月くらい。ただし、私たちが自信を持って出せる
改善版が出来るまでは本申請に出す気は無いよ。本申請に出すのは、二つのアーカイブを色々掘ったり、
我々で色々調査し、OSI 承認を受けられると判断した時。むやみやたらにディスカッションから手を引き、
本申請に出すような無謀はしないよ。」*

**半月は「議論が来そうにない」の目安であって、提出の引き金ではない。** そして
**これは 2 つの条件でも二択でもなく、1 本の順序である**（オーナー明言）:

> **B（両アーカイブを掘り、我々で調査する）を行うことで、A（自信を持って出せる改善版）に至る。**

**A は B の副産物であって、別立ての要件ではない。** 上の表（**欠落の不在**）はその途中の
測定であり、到達点ではない ——「欠けは無い」と「出せる」は同じではないが、
**その差を埋めるのが B である。** **したがって「待つ」時間に何をするかは決まっている** ——
**掘る。掘った結果が版になる。**

**そして分岐 B は「discuss から手を引く」ことではない。** 議論が届くのが最善であることは
変わらず、**review を足すのであって discuss をやめるのではない**（オーナー明言）。

**この条件が、我々の作業の優先順位をそのまま決めている。** 最も価値があるのは「出せる」と
言えるようにする作業 —— **(i) 両アーカイブから、実際に承認された／却下された理由を掘ること**、
**(ii) 本文とドシエの bottleneck を減らすこと**（`ACD-OSI-BOTTLENECKS.md`）—— の 2 つである。
**日付を待つだけの作業は 1 つも無い。**

**2026-09-11 に測った事実を 1 つ**: **`license-discuss` を先に通すのは例外である** ——2024-01〜2026-09 に `license-review` へ出た提出のうち、**名称一致で数えられる範囲で 20 件中 15 件が discuss に一度も現れずに直接出している**（`review-corpus.md` §1.71）。**先に議論したかどうかは結果を予測しない**（先行 5 件は承認 1・撤回 2・審査中 2）。**ゆえに「discuss が沈黙だから本申請へ出せない」はこの記録からは支持されず、「discuss を通したから有利」も支持されない。**

**どちらの経路でも、リストへ実際に送る 1 通は moderator 通知（`ACD-OSI-BOTTLENECKS.md` B14）の
下にある。** 経路の選択と、送信の再開は別の判断である。

**2026-11-15 に足した —— 沈黙のとき、決める側は明示の言葉を求めた先例がある（`review-readings-3.md` §1.307）。** 2003 年の委員長は、1 か月の沈黙の後に *"I'd like to hear it explicitly"* とリストに求めた。その 4 日後に 1 人が「OSD との衝突は見えない」と返し、委員長は承認を勧めた —— ただし短い修正 BSD 型の提出で、1 件の先例である。沈黙を支持と読ませない、という本節の線と同じ向きで、我々の側から言えるのは「返信が無い」までである。決める側が言葉を求めることは起こりうるが、それを待つことも引き金にもしない。

### やらないこと

- **沈黙を理由に催促を繰り返す**（§3.5）。空へ向けて何度も送るのは審査側の帯域を奪うだけ
- **移動と同時に本文を差し替える**。凍結は venue が変わっても解けない（§2）
- **SPDX を先に出す**。SPDX は相当程度の実使用を求め、実績は 1 件で条件を満たさない。
  **満たしていないものを出さない**という判断であり、順序の都合ではない

## 3.7 リストでの振る舞い —— 短く、少なく（2026-08 に一次資料で確認）

`license-review` の code of conduct は、**書かれた当初から「互いの貴重な時間を尊重して、
簡潔かつ低volume であること」を求めている**。2026-08 に、その点が明示的に想起されている
（**Luis Villa 氏・2026-08-28・`license-review`**。我々の投稿の 2 日後。個人の発言であって OSI の裁定ではないが、**code of conduct 自体の引用**である）:

> "a polite reminder that the list's code of conduct has, since it was first written, asked people
> to **respect each other's precious time by being concise and low-volume**. The people we most
> need on this list are those whose time is very precious. This particular license is obviously a
> complex problem and requires complex discussions, so the word count is going to be high, but
> **that's all the more reason to get to the point whenever possible**."

**これは我々にとって特に効く規律である。** ACD-1.0 は 82 条あり（#6）、ドシエは 20 以上の文書と
160 を超える worked entry を持ち、提出パケットは 800 行を超える。**手元に厚みがある側は、
それを投稿へ流し込む誘惑を持つ。**

**ドシエの設計はもともとその逆である。** 深さはリポジトリに置き、**やり取りは短く保つ** ——
`REVIEWERS.md` は地図であって議論ではなく、`QUESTION-INDEX.md` は「探さずに済ませる」ための
索引である。**厚いドシエの目的は、長く書くことではなく、短く答えられるようにすることである。**

### 実務上の規則

1. **1 つの指摘には 1 つの返信。** 複数論点をまとめて長文にせず、論点ごとに短く返す ——
   ただし**投稿数を増やすのも volume である**ので、同じスレッドに連投しない。
2. **結論を先に、根拠はリンクで。** 「答えは X。理由は §N（リンク）」の形。**根拠を全文貼らない。**
3. **自分のリポジトリへのリンクを繰り返さない。** 同じ URL を何度も出すのは、
   volume の別形であり、宣伝と受け取られうる。**1 スレッドに 1 回**を目安にする。
4. **答えていない件は「未回答」と 1 行で書く**（§1 の ④）。長い弁明で埋めない。
6. **返信は、スレッドの中から返す。** 新規メールを list 宛に書くのではなく、**受け取った
   list からのメールに返信する** —— そうすれば `In-Reply-To` と `References` が自動で載り、
   件名も `Re: <元の件名>` のまま残る。**件名を変えると、ヘッダが正しくても多くの reader で
   別スレッドとして表示される。** 理由は測ってある: **`license-review` へ送った 3 通は
   いずれもヘッダを持たず**（`against.md` #90）、**`license-discuss` の 1 通目は逆に、
   list に無いメッセージへの返信として立っていた**（#121）。**2026-09-11 の実測では、
   2026-09-06 04:47 に送った他者の話題への実質的な回答が、件名を変えた単独スレッドとして立ち
   返信ゼロだった一方、同じ週・同じ話題の元スレッドは 4 通の返信（Perens 氏 2 通・Šuklje 氏）を
   得ている。** **これは因果を示さない**（同じくヘッダを持たない moderator 通知には返信が付いた）。
   **示すのは、こちらの側だけで直せて費用がゼロの差が実在することである。**

5. **人格ではなく条文について書く。** 同じスレッドで人身攻撃が問題になっていた。

7. **他者のライセンスについて述べるときは、1 行で利害を開示する。** 例:
   *"Disclosure: I am the steward of ACD-1.0, which is under discussion on license-discuss."*
   **根拠は Code of Conduct の "Disclose potential conflicts"** ——*"conflicted due to … **other
   projects they are involved in**"* / ***"When in doubt, over-disclose."*** **2026-09-13 に実測した
   ところ、他者のライセンスについて述べた 4 通すべてで開示していなかった**（`against.md` #137）。
   **質問しかしていない場合でも開示する** ——CoC の基準は「賛否を述べたか」ではなく「利害があるか」である。

8. **指摘ごとに噛み合う答えを返し、前提にできないものを前提にしない。** 根拠は Pamela Chestek 氏
   2026-03-15（AI-MIT の審査）*"This response is inadequate and not thoughtful. … Your revised draft then
   assumes that these tags have been added to SPDX, something we cannot assume in license approval. …
   make sure they actually are responsive to the points raised and are workable solutions."*
   （`ACD-1.0.review-readings-6.md` §1.469）。他の組織の将来の変更（SPDX の一覧への追加など）を、
   答えの前提にしない。見出しと罫線で整えた形は噛み合いを示さない。**逆側**: その通の却下の理由は
   中身で、返信の形や起草の手段ではない。

9. **同じ論を繰り返さない。投稿の頻度を抑える**（2026-12-23 追加・`ACD-1.0.review-readings-13.md` §1.589）。根拠は、
   Vidal 氏（事務局・moderator）が 2024-10-11 に OSI の Discourse で出した moderation の告知 [*"please refrain from repeating the same points or arguments"*](rounds/2024-10-osi-discourse-community-guidelines-moderation-observed.txt#L27-L27) と
   [*"Repetitive posting, unnecessary topic creation, or failure to follow guidelines may result in actions being taken by the moderation team."*](rounds/2024-10-osi-discourse-community-guidelines-moderation-observed.txt#L33-L33)。`license-review` でも、Phipps 氏が moderator として 2019 年に
   1 日 2〜3 通を超えないことを目安に挙げた（`ACD-OSI-BOTTLENECKS-POSTING.md` の 2026-12-22 の段・§1.571）。同じ論を言い直したく
   なったら、先に答えていない点が無いかを見る —— 同じ topic で Dingemanse 氏は [*"some degree of repetitiveness in the most recent week or two may be the result of issues not clearly being responded to"*](rounds/2024-10-osi-discourse-community-guidelines-moderation-observed.txt#L78-L78) と書いた（Kjernsmo 氏と同じ診断）。
   **逆側**: 664 の根拠は量で、書き手が AI かには触れない（ゲート 0 の基準とは別で、ゲート 0 を支えも緩めもしない）。
   量の物差しは答えの無い論点を黙らせる道具にもなりうる、という読みが同じ場所に在る（Zhou 氏 [*"please do not use the moderation to bypass the training data issue."*](rounds/2024-10-osi-discourse-community-guidelines-moderation-observed.txt#L206-L206)）。

### この規律が守るもの

**時間の希少な参加者を失わないこと。** 引用の最後の一文が理由をすべて述べている ——
複雑な問題ほど word count は増えるが、**だからこそ要点へ早く行く**。

## 3.8 指摘を受けたら —— 説明だけで返さない（`[TRADE]` の撤退線・2026-11-15）

**根拠**: 2026-09-24 の理事会議事録で、委員会は 2026-05 の委任を初めて行使し、4 本を理事会の議決なしに却下した。2 本の理由は *"Poor drafting; argument without revision"* —— 応答はしたが、直さずに反論した（`ACD-1.0.board-decisions.md` §4a）。同じ向きの文は 6 年前から在る: 当時の委員長の Pamela Chestek 氏 2020-02-28 *"There also needs to be some willingness to modify the license based on feedback. … If it's presented to license-review as "take it or leave it," the outcome for a newly written license is likely going to be "leave it.""*（`review-readings-2.md` §1.221）。その 2 年前には、理事会が同じ理由で判断を延ばしていた: Simon Phipps 氏 2018-10-15（Convertible Free Software License の審査・理事会の決定の報告）*"since there are so many comments indicating problems -- including drafting issues and multiple conflicts with the OSD -- that have so far not been addressed in a revised version, the Board has postponed any decision on this license for another month."*（§1.230）。2018・2020・2026 の 3 つの記録が、指摘に**改訂版**で答えることを判断の前提にしている。**逆側**: 凍結した本文は直さず次版で直す、という我々の手順は、審査の途中で「改訂版がまだ無い」と見える時間を作る —— この表の撤退線は、その時間を短くするために先に書いてある。`against.md` の `[TRADE]`（意図した設計上の取引・29 件）は、定義上「直すものは無い・立場を述べ切れているかが合否」で、審査で押されたときの答えが**説明だけ**になる項目である。そこで、本文に関わる `[TRADE]` 13 件について、**押されたら出す直しの形**か、**直さない理由を先に述べる赤線**かを、指摘を受ける前に決めておく。


**全数で見た帰結（2026-12-22・`ACD-1.0.review-readings-11.md` §1.576）**: 決める側の名の人が提出の本文を曖昧・不明瞭と書いた提出は全期間で 42 あり、承認された 8 のうち 5（UPL・OSET PL・Open Logistics・EUPL・CAL）は、承認の前に本文を改訂していた。Open Logistics では、提出者が審査中に新しい版を出すと、委員会はそれを前の版の取り下げと再提出と見なし、決定の日を数え直した（Chestek 氏 [*"We will consider version 1.2 withdrawn and this a resubmission."*](rounds/2022-04-license-review-open-logistics-license-observed-14of15.txt#L260-L260)、続けて [*"Decision Date for it will be 30 days after submission, that is, 30 days"*](rounds/2022-04-license-review-open-logistics-license-observed-14of15.txt#L261-L261)） —— `OSI-APPROVAL-PLAN.md` の「審査中の変更」の行の「取り下げて新版を出す」と帰結は同じで、取り下げは委員会の扱いだった（この 30 日は審査の Decision Date で、段 6b の 30 日とは別のものである）。本文を変えず、議論の中で曖昧さが解けたと書かれたのは W3C の 2015 年版の 1 つで、そこでは Piana 氏が、曖昧さは本文からではなく、オープンソースだという主張から来たと書いた。ただし、特許の許諾を拒むライセンスはオープンソースではないという同氏の異論は残り（承認の保留は求めなかった）、そのまま承認された。承認されなかった 32 のうち理由の記録が在る 16 では、13 が起草・曖昧さ・読めなさ・読みの割れを名指す（ambiguous・unclear・vague・drafting に狭めると 12）。**逆側**: 指摘された語を残したまま承認された前例もある（CeCILL 2.1 と、レガシーの OpenLDAP 2.8）—— 指摘は、いつも直すことを求めたわけではない。13 / 16 は 42 の中の数で、却下全体の比率ではない。議事録で決定まで読める窓では、42 に入らない regular の提出も 1 / 5 しか承認されていない（基底率と分けられない）。改訂が指摘の箇所そのものを直したかは、CAL のほかは照らしていない。この記録は「直せば承認される」とは言わない。
**答えないことも、却下の勧告の理由に書かれた（2006・`ACD-1.0.review-readings-13.md` §1.592）**: Nelson 氏は 2006-07-11 の委員会の報告で、MindTree Public License の却下の勧告に [*"The submittor has not replied to substantive comments."*](rounds/2006-07-license-discuss-committee-report-mindtree-not-reusable-board-accepted-observed.txt#L28-L28) と [*"The license is not reusable."*](rounds/2006-07-license-discuss-committee-report-mindtree-not-reusable-board-accepted-observed.txt#L29-L29) を並べ、理事会は翌日その報告を全会一致で受け入れた（[*"Mr. Nelson motions that we accept the License Committee report for July 11, 2006, Mr. Tiemann seconds. Passed unanimously."*](rounds/2026-12-23-osi-board-minutes-2006-07-12-snapshot.txt#L182-L182)）。出した後に実質的な指摘へ答えられることは、本文の質とは別に数えられる。B14 の下では、答える文はオーナーが自分の言葉で書く（ゲート 0）。**逆側**: 却下の理由は複数で（2005-12 の報告は OSD 7 と OSD 10 も挙げた）、答えないことだけで却下されたとは言えない。いまとは違う手順の下の記録である。

**答えたことが、承認の告知に書かれた例（2007・`ACD-1.0.review-readings-14.md` §1.600）**: Microsoft の 2 つのライセンスの承認の告知は [*"The community raised questions that Microsoft (and others) answered; they raised issues that, when germane to the licenses in question, Microsoft addressed."*](rounds/2026-12-23-osi-page-2007-10-15-osi-approves-microsoft-license-submissions-snapshot.txt#L16-L16) と書いた。上の MindTree の対である（答えなかった提出は却下の勧告、答えた提出は承認）。**逆側**: 提出者は法務を持つ会社で、自分で答えた。初めての個人に同じ忍耐が向くことの記録ではない。告知は広報の文で、頁は 2022 年に最後に変更されている。

**答えない提出の出口（2023・`ACD-1.0.review-readings-14.md` §1.601）**: 理事会は 2023-05-19 に、委員会の直しの案に 4 か月答えていない提出について [*"The committee has provided markup to the license proposer, who has not responded since January. No Board vote is required at this time. The board also notes that the License Review Process should be amended to clarify that an offramp exists for license proposals that are withdrawn by default."*](rounds/2026-12-23-osi-board-minutes-2023-05-19-snapshot.txt#L40-L40) と記し、取り下げと見なす出口を手順に明記すべきだとした。答える人が 1 人（オーナー）である ACD では、問いが来たら日付を記録し、答えが要ることをその日に知らせる。逆側: 4 か月の沈黙についての記録である。 2005-09-12 の議事録には、Open-Realty について [*"not reusable, author was advised but has not replied"*](rounds/2026-12-24-osi-board-minutes-2005-09-12-snapshot.txt#L79-L79) の行が在り、理事会はその回に却下した（`ACD-1.0.review-readings-14.md` §1.607）。逆側: 却下の動議が挙げた理由は、出された字と作者が使っている字の不一致で、答えなかったことそのものではない。

**規則**: (1) 撤退線のある項目は、同じ指摘が 2 人から来たら、説明と一緒に直しの試作（`ACD-1.4-SECOND-CLARITY-TRIAL.md`）を返す。(2) 赤線の項目は、説明の最初の段で「直さない」と言い、その費用を自分から述べる（議事録の 2 本は、直さないこと自体ではなく、直さずに反論したことで却下された）。(3) どちらでも、指摘への返信は「何を変えたか / 変えないなら何を引き受けるか」で始める。

**最初の照会を受けたとき**　2 人という目安は直しの試作を示す判断にだけ使う。たとえば「現行条文のどこが根拠か。その一文を削ってほしい」と 1 人から届いたら、オーナーは最初の問いに対象版と条番号を添えて自分の言葉で答える。未確認の点はその旨と次に調べることを伝える。削除案は同じ記録の別欄に残し、試作を示す場合は審査対象外と明記する。審査中の本文は動かさない。変更を選ぶ場合は[審査手順](https://opensource.org/licenses/review-process)に沿って取り下げと新版の提出を扱う。

| against | 条（1.4 草案） | 押されたら出す直しの形 | 費用 | 区分 |
|---|---|---|---|---|
| #6 | 全体の長さ | 試作で退けた削除の候補を先に出す: §7（85 語・#44）、§6.5 の理由の文（57 語）、§13.2 の *"THAT ANY SECTION OF THIS DEDICATION IS EFFECTIVE IN ANY JURISDICTION,"*（11 語・#26） | 明示による確実性（§7・§6.5）を失う。合わせて約 150 語 | 撤退線 |
| #44 | §7 データベース権 | §7 を外し、§1.5 の *"sui generis database rights"* に任せる | 欧州の読み手が探す術語（抽出・再利用）が本文から消える。B10 の G2 は既に独自 gap の根拠から外してある | 撤退線 |
| #26 | §13.2 | 上の 11 語を外す | 「効くと保証しない」を言わなくなるだけで、§13.2 の残りが同じ免責を持つ | 撤退線（費用最小） |
| #17 | §5.2(b) | 既に T31・T48・T64 で狭めた。さらに押されたら、列挙から入口の 3 語（*access condition, click-through, registration requirement*）を外し、同時に目的語を「配った写しで何をするか」に限る（§2.2 の T65 と同じ語・約 −5 語）。Dedicator はダウンロードの関門を置けるが、配った写しの扱いには何も足せない、という一貫した形になる。目的語だけを限る形は、名指した 3 つ（どれも写しを得る前の関門）が目的語の外に出て列挙が自分で空になるので採らない（portfolio-1c の反例・2026-11-15） | T31（2026-11-08）の「写しを渡す入口を (b) の中に残す」判断を覆す。入口の関門で写しを人質にする形（登録と条件の後ろにだけダウンロードを置く）が戻る | 撤退線（費用大） |
| #15 | §2.6 寄与の既定 | 既定を外し、寄与者が「この Dedication の下で出す」と述べたときだけにする | 採用するプロジェクトが寄与者ごとに言明を集める費用を負う（B2 に逆風） | 撤退線（費用大） |
| #50 | 「software」の語 | 直さない。§1.3 は *"source code, object code"* を名指しており、ソフトウェアに使える形は文面にある | — | 赤線（理由: §1.3） |
| #16 | §8.4 の特許の射程 | 直さない。B10 で立証した唯一の差 G1 で、外せば gap の主張が消える | 特許を持つ組織には高い（#16 の費用はそのまま） | 赤線（理由: B10） |
| #46 | 終了しないこと | 直さない。反訴による終了は §10.1（条件を課さない）と両立しない | 訴えた受領者も許諾を保つ | 赤線（理由: §10.1） |
| #31 | 営業秘密 | 直さない。公開する Work について営業秘密を手放すことに意味が薄く、足すのは射程の拡大 | OpenMDW との差は残る | 赤線（理由: 射程） |
| #11 | or-later が無い | 直さない。単独の Steward に将来版の白紙委任を与えない（Q33） | 欠陥のある版に留まる採用者を救う経路が無い（#11 の逆側） | 赤線（理由: B12） |
| #210 | §16.4 名前の保護 | 押されたら 1.0 の最小の形（名前と、その版の識別子だけ）へ戻す | 1.4 で閉じた E76・E77・E80（T44〜T50・T62）が全部開き直る —— 名前を含む別名、小文字の識別子、新しい版を第三者が配ること | 撤退線（費用大） |
| #135 | 献呈か契約か | 本文の直しは無い。§4.4 の独立の許諾が答えで、直す対象が無い | — | 説明で足りる（構造） |
| #171 | 配布の場の措置 | 本文の直しは無い。Dedicator の権利と行為の外（§2.7・§11.4 と同じ形） | — | 説明で足りる（射程） |

**見込み —— 細部の指摘は 2 波目に来る。** Bruce Perens 氏 2008-05-27（`license-review`・IWL の審査）*"I don't think anyone has bothered to focus on smaller issues of the license after seeing that the bigger ones would keep it from passing."*（`review-readings-2.md` §1.238）。最初の指摘が少ないことは細部に問題が無いことを意味しない。大きな論点に改訂版で答えた後に、細部の指摘が来ると見込む —— この表は 1 波目向けで、2 波目の指摘は errata と次版の手順（§2）で受ける。

**⚠ 逆側**: (1) 撤退線を先に書くと、審査者に「押せば下がる」と読まれる。だが議事録の基準では、下がる用意の無い反論の方が危ない。(2) 語数は 2026-11-15 の草案で `split()` で数えた。試作の採否はそのときの反例で決まり、この表は採否を先取りしない。(3) 13 件は `[TRADE]` のうち本文に関わるものだけで、残り 16 件（審査の時間・SPDX・ドシエの書き方など）は本文の直しでは答えられない。

## 4. やってはいけないこと

- **受領文を編集する。** 誤字も直さない。引用の都合で切るなら、切ったと明示する。
- **1.0 の本文を触る。** 凍結解除の指示があっても、それは「次版を作ってよい」であって
  「読まれたテキストを書き換えてよい」ではない。
- **不利な事実を消す。** 解決したら status を動かす。行は残る。
- **答えていない件を答えたことにする。** 未回答は未回答と書く。
- **1 ラウンドで全部を直そうとして、根拠の無い変更を混ぜる。** 指摘に紐づかない変更は
  別の増分にする（どの指摘がどの変更を生んだか辿れなくなるため）。

## 5. この文書が想定していないこと

承認された場合の手順（SPDX 提出・カテゴリ配置の受け入れ・`osiApproved` の更新）は、
**承認されてから書く**。いま書くと、起きていないことについての手順が記録に残る。
撤回する場合の条件は `ACD-1.0.submission.md` §E.2 と `against.md` にあり、この文書は
それを繰り返さない。
