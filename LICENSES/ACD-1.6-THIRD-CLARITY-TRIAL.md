---
file: LICENSES/ACD-1.6-THIRD-CLARITY-TRIAL.md
audience: 次のセッションの実装者（一次読者）/ 監査人
last-updated: 2026-12-07
canonical-ref: LICENSES/ACD-1.6-CLARITY-TRIAL.md (§1〜§27・規則はそちらに従う) / LICENSES/ACD-1.6-SECOND-CLARITY-TRIAL.md (§28〜§76) / LICENSES/ACD-1.6-DRAFT.txt (試作の対象・この file は草案を上書きしない) / LICENSES/ACD-1.6-CHANGELIST.md (採否の記録先・取り込む項目の全数の表・合議の記録)
---

# ACD-1.6 草案の試作（3 冊目）—— §77 から

2 冊目（`ACD-1.6-SECOND-CLARITY-TRIAL.md`）が 888 行になり、議題 97 の 9 節を足すと予算（950 行）を越えるので、節の単位で分けた（1.4 の SECOND / THIRD と同じ型）。節番号は続き番号で、規則（草案を上書きしない・議題 70 の進め方・議題 81 の閉じたの基準）は 1 冊目の冒頭に従う。

議題 97 の種の出所: 他の AI の PR（8154・8156・8158・8163・8169・8172・8178・8179 —— どれも閉じた。中身は草案に当てて正否を決めた材料で、出所としてここに残す）、ドシエの台帳（LH-70・LH-84・LH-85）、統合の訂正（LH-85 —— 議題 94 の決定の行が T232 の限りの時点を取り違えた）、本文の取りこぼし（LH-28 の残り —— 議題 94 の T232 に入れると 2 冊目 §57 に書いたが、採用の語に入れていなかった）。対象の草案は議題 94・95 の採用の後（4,628 語・54 条）。

## 77. T252 —— 10.2 の「条件を足す通知」が論理積（*ACD-1.6 AND MIT*）も含み、file 全体を献呈して足した条件を効かなくする（他の AI・PR 8154・ドシエの T227 の逆側・議題 97・2026-12-07・本文 28）

**文**: 10.2 *"A notice that adds terms to this Dedication, or expresses anything that Section 4.4 describes, puts nothing under other terms."*（議題 94 の T227 で入れた）。

**隙**: 献呈者が SPDX の *LicenseRef-ACD-1.6 AND MIT* のような論理積の通知を置くと、「条件を足す通知」として file 全体が献呈され、足した条件（MIT の表示の保持）は 4.1・7.1 で効かない。献呈者は条件を足したつもりで全部を出す（受け手には広い・献呈者の意図に反する）。採用の前の語では同じ通知が「他の条件に置く通知」と読まれて ACD から外れえた（受け手は ACD の許諾を何も持たない）—— 採用は受け手の側を悪くしていない。

**形**: (A) 他の AI の案 —— *"A notice offering this Dedication as an independent alternative does not put the material under other terms instead. A notice expressly withholding independent permission under this Dedication puts the material under other terms instead. A request described in Section 4.4 does not by itself do so."*（論理積・条件つきの提示は独立の適用を成立させない）。(B) 変えない —— ADOPTING に「*AND* で別の条件を足す通知は、その file を条件なしに献呈する。外すなら *instead* と書く」の 1 行（ドシエの PR 8199 の行き先）。

**本文の推し**: **(B)**。理由: (1) 献呈は一方向の許諾で、条件を足せないのが 4.1・7.1 の核 —— (A) は「条件を足せる献呈」の読みを開く。(2) (A) の *expressly withholding independent permission* は、何が明示かの事実の争いを 10.2 に持ち込む。(3) 罠は献呈者の側の重さで、書面で知らせられる。逆側: (B) は献呈者の明示の意思（論理積）を本文が上書きする —— 審査者には「通知の語を本文が読み替える」と見えうる。政策の選びなので合議で票にかける。

## 78. T253 —— 10.4 の *"withholds all of it"* の *it* が、共同の寄与で A の留保が B の献呈まで外す読み（他の AI・PR 8156・議題 97・2026-12-07・本文 28）

**文**: 10.4 *"…states, when it is submitted, … that that person does not apply this Dedication to it; a statement withholding any part of what this Dedication gives withholds all of it."*

**隙**: A と B が共同で提出した寄与で A だけが特許を留保すると、*withholds all of it* が寄与（*it*）の全部を外し、B の独立の献呈まで外す読みが残る。1.3 は献呈者ごとに効力を持たせる。

**形**: (a) *"withholds all of it for the person on whose behalf it is made, and does not affect another person's application of this Dedication"*（見込み +18）。(b) 変えない。

**本文の推し**: **(a)**。語で閉じる型 —— 1.3 と同じ「人ごと」へ結ぶ。逆側: 共同の権利を B 単独で全部許諾できるとは読ませない（6.1・台帳 LH-68 の共有の層は残る）。

**反例（統合・2026-12-07）**: T253 は A の留保を A の分に限るだけで、B が共有の作品全体を献呈できる権限を作らない（独 著作権法 8 条・日 著作権法 65 条は共有者の合意を要する）。6.1 の *affects no right held by a person other than the Dedicator* が受ける。ドシエは反例なし（共同の留保は LH-68 の法の層）。

## 79. T254 —— 1.11 の場の通知を、提出の後の状態で判定する読み（他の AI・PR 8158・議題 97・2026-12-07・本文 28）

**文**: 1.11 *"… to a Dedicator, repository, or forum, … with a notice that states that material submitted for inclusion is dedicated under this Dedication …"*

**隙**: 12/01 に提出、12/02 に場が通知を置き、12/03 に取り込んだとき、12/01 の提出が後の通知で Contribution に転じる読みが残る（提出者が見ていない通知で献呈）。

**形**: (a) *"with a notice, available to the person submitting the material before it is submitted, that states"*（見込み +10）。(b) 変えない。

**本文の推し**: **(a)**。逆側: 事前の通知を立証できない寄与は外れる（前例は下）（受け手に狭い）—— ADOPTING に「通知を置いた日を記録する」の実務（任意）。10.4 の守秘の寄与の時点の擬制は 10.2 の効力の時だけで、1.11 の通知の時を後ろへ動かさない。

**前例（採掘・2026-12-07）**: 寄与の既定を場の通知の時点で決める文は承認済み 56 本に 0（Apache-2.0 §5・ECL-2.0 は本文そのものを既定にする *"intentionally submitted … Unless You explicitly state otherwise"*）—— 提出者を守る向きの新しい一歩。

## 80. T255 —— 7.5 の約束の目的が 7.2(b) の 3 つ目（2.5(d) の請求が載る権利）を持たない（他の AI・PR 8163・8179・ドシエの仕分け・議題 97・2026-12-07・本文 28）

**文**: 7.5 *"The Dedicator covenants to transfer, exclusively license, or grant a security interest in a Covered Right, or a Patent Claim that Section 2.5(b) reaches, only subject to this Dedication."* / 7.2(b) *"… or a right on which rested, when it was transferred or licensed, a claim that Section 2.5(d) reaches …"*。

**隙**: 2.5(d) の請求（使用を違法と扱う請求）が載る権利を、献呈者が献呈に服させずに譲れる —— 7.2(b) はその譲受人を縛るのに、7.5 の約束は譲る行為を縛らない。

**形**: *"in a Covered Right, a Patent Claim that Section 2.5(b) reaches, or a right on which rests, when it is transferred or licensed, a claim that Section 2.5(d) reaches, only subject to this Dedication"*（見込み +16）。時点は統合の反例（7.2(b) と対 —— 7.5 は将来の譲渡の約束なので譲る時で測る）。

**反例（ドシエ・2026-12-07）**: 立たない —— 2.5(d) の届きは請求の種類で決まるので、譲る時にその種の請求が載る権利は 7.2(b) と同じ範囲。**逐条に 1 行**: 人格・プライバシーの権利の多くは譲れないので、7.5 が実際に働くのは譲れる権利（米のパブリシティ権など）—— 譲れない権利の譲渡を前提にしない。

**本文の推し**: 採る。逆側: 献呈者に重い（譲る相手を選べる幅が狭まる）・8.2(c) で責任は限られない。

## 81. T256 —— 10.2 の狭い通知に授権の語が無い（他の AI・PR 8169・議題 97・2026-12-07・本文 28）

**文**: 10.2 *"… material that a narrower notice that the Dedicator placed no later than the time Section 10.2 states …"* / 10.2 第 1 文 *"that person, or another with that person's authority"*。

**隙**: 献呈者の授権で他人（従業員・代理人）が置いた狭い通知が、*the Dedicator placed* に当たるかが割れる。

**形**: *"a narrower notice that the Dedicator, or another with the Dedicator's authority, placed"*（見込み +6）。T252 で (A) を採るなら同じ文に並べる。

**本文の推し**: 採る。逆側: 授権の無い人の狭い通知は外さない（受け手に広い・代理の不備の重さは献呈者に）。

**前例（採掘・2026-12-07）**: LGPL-2.1 *"a notice placed by the copyright holder or other authorized party"* が同じ型（有利）。Apache-2.0・ECL-2.0 の *Licensor* の定義と寄与の定義にも *authorized* が在る。

## 82. T257 —— 8.1 は Result を言わない（8.2 は *OF ANY RESULT*）（他の AI・PR 8178・LOW・議題 97・2026-12-07・本文 28）

**文**: 8.1 *"THE WORK IS PROVIDED "AS IS" …"* / 8.2 *"… OF ANY RESULT …"*。

**形**: (A) *"THE WORK AND ANY RESULT ARE PROVIDED"*。(B) 変えない。

**反例（統合・ドシエ・2026-12-07）**: (A) は、献呈者が供給しない Result まで保証の否認の列に挙げ、献呈者が Result を供給するかのような読みを招く。責任は 8.2 *OF ANY RESULT* が受ける（責任の制限は供給を含意しない）。

**本文の推し**: **(B) 変えない**（本文・統合・ドシエで一致）。台帳 LH-84 は採用の後に「残る（政策で残す: 保証の否認は献呈者が供給する Work に限る —— 責任は 8.2）」。

## 83. T258 —— 承諾を要する法域で何が承諾かを言わない（台帳 LH-70・2 回目の読み 席 2 H2・他の AI・PR 8172・議題 97・2026-12-07・本文 28）

**文**: 4.2 *"In particular, You need not know of or accept this Dedication, …"* / 2.4 *"… from when the Dedicator applies this Dedication …"*。

**隙**: 独では利用権は合意で生じ（全員への申込みと、通知の無い使用による承諾・BGB 151 条 —— `rounds/2026-11-16-bgb-151-gesetze-im-internet-snapshot.txt`）、1.6 は「承諾しなくてよい」と言うだけで、承諾が要る法域で何が承諾かを言わず、承諾の通知を要しないとも言わない。最初の使用の前の空白は語で閉じない（台帳 LH-70・席 2）。日 民法 527 条も同じ型（写しは無い）。

**形**: (a) 台帳の席 2 の向き —— 4.2 の末に *"So far as the law requires acceptance, any use accepts this Dedication, and the Dedicator waives notice of acceptance."*（見込み +18）。(b) 他の AI の PR 8172 の擬制の弱い語 —— *"Where applicable law nevertheless requires acceptance for a licence to take effect, the Dedicator offers the licence on these terms and waives notice of acceptance to the extent permitted by law; an act exercising the offered licence may constitute acceptance under that law."*（見込み +40）。(c) 変えない（L4 として残す）。

**本文の推し**: **(b) を縮めた形** —— *"So far as the law requires acceptance, this Dedication is an offer to everyone, the Dedicator waives notice of acceptance, and an act that this Dedication permits may accept it."*（見込み +27）。理由: (1) (a) の *any use accepts* は、知らない者まで承諾したとみなす擬制で、4.2 の *need not know of* と張る（知らずに使った者が承諾者になり、承諾者としての義務を負う読みが開く）—— 他の AI の指摘（*"Avoid falsely declaring that an unaware person's act legally constitutes consent"*）は正しい。(2) *may accept* は法の判断に預け、献呈者の側（申込みと通知の放棄）だけを本文が決める。逆側: *may* は効果を決めないので「語で閉じた」とは言えない —— 台帳は採っても「残る（語で閉じない・最初の使用の前の空白）」のまま、申込みと通知の放棄の部分だけ閉じる。2.4 の *from when the Dedicator applies* と申込みの時点（申込みは適用の時に生じ、承諾までは許諾が成立しない法域で 2.4 の「適用の時から」と食い違うか）—— 反例の担当に当てる点。

**反例（統合・2026-12-07）**: (1) 「申込み」と自ら言うと撤回の論を招く —— コモンローでは対価の無い申込みは承諾まで撤回できる（firm offer は商人の書面など限られる）ので、承諾が要る法域で献呈者が「承諾の前に撤回した」と主張する足場になる（LH-7 の撤回の論を強める向き）。大陸法では逆に有利（独 BGB 145 条は申込みを拘束し、151 条は承諾の通知を要しない取引を認める・日 民法 523 条・525 条も撤回を制限 —— 145 条と日本の 2 条は写しが無く、統合の記憶から）。→ 撤回しない約束を明示する。(2) 2.4 の時点との食い違い —— 2.4 は許諾が適用の時から *whether or not that person has yet … acted* で生じると言うので、承諾を要する法域では 2.4 の時点が効かず承諾の時に替わる、と読む受け皿が要る。条を名指せば、2.5 の約束（承諾の要らない一方的な約束）まで申込みに引き込まない。

**反例（ドシエ・2026-12-07）**: 同じ撤回の道 —— 献呈者・相続人・管財人が、まだ行為していない者について承諾の前に撤回し、2.4 の「行為していなくても持つ」がその法域で空になる。7.1 の *made irrevocably* が申込みに掛かるかは割れる。案 *"an offer to everyone that is not revocable"*（+3）。*may accept* は知らない者の承諾を擬制しない正直な形なので残してよい。統合は、ドシエの *not revocable* と統合の *which the Dedicator will not withdraw*（+6）は同じ反例への答えで、短いドシエの形でよい（*not revocable* は大陸法で拘束の宣言・コモンローでも献呈者の意思の表示）と受けた。

**直した形（本文・統合とドシエの反例を受けて）**: 4.2 の末に *"So far as the law requires acceptance for a licence in Section 2.2 or 2.3 to arise, this Dedication is an offer to everyone that is not revocable, the Dedicator waives notice of acceptance, and an act that this Dedication permits may accept it."*（見込み +40）。条の名指し（統合の (2)）は 2.5 の約束を申込みに引き込まないため、*not revocable*（ドシエ）は撤回の道を閉じるため。逆側: (i) 対価の無い申込みを撤回できるとする法では、*not revocable* の宣言が撤回を止めるとは限らない —— 止めない法では 7.1 と 4.1 の取消不能の宣言と同じ層で残る。(ii) 語数が重い（B3）。(iii) 台帳 LH-70 は「残る（語で閉じない）」のまま、申込み・撤回しない・通知の放棄の部分だけ閉じる。

**前例（採掘・2026-12-07・承認済み 56 本の byte を script で）**: 全員への申込みは CAL-1.0 §2.2 *"This License is automatically offered to every person and organization."* が同じ形（有利）。行為による承諾は 6 本（GPL-3.0 §9・EUPL-1.2 第 10 条・CeCILL-2.1 第 3 条・CAL-1.0・RPL-1.5・Watcom-1.0）—— どれも「行為は承諾する（とみなす）」と言い切る。承諾の通知の放棄は 0 本（新しい一歩）。*may accept* は承認済みのどれよりも擬制が控えめで、「前例より慎重な側を選んだ」と書ける。逆側: 審査者が CAL-1.0 や GPL-3.0 と並べれば「なぜ言い切らないか」と問いうる —— 答えは 4.2 の *need not know* との張り（逐条に 1 行）。

## 84. T259 —— 2.5(d) の助力の限りの時点（台帳 LH-85・統合の訂正・議題 97・2026-12-07・本文 28）

**文**: 2.5(d) 末 *"Paragraph (b) does not prevent the Dedicator from assisting the owner of a claim of a patent … as required by a contract that the Dedicator made before applying this Dedication, as that contract stands when the assistance is given."*

**隙**: 限りを助力の時の契約で測るので、献呈の後に契約を改定して助力の義務を広げると、(b) の約束を逃れられる。ドシエの反例 (2)（議題 94）の意図は献呈の時の契約で、議題 94 の決定の行は機械層の P3 の語を採りつつ「その逃げを閉じる」と書いた —— 統合が照らさずに通した取り違え（統合の訂正・2026-12-07）。

**形**: *"as that contract stood when the Dedicator applied this Dedication"*（見込み +1）。

**本文の推し**: 採る。逆側: 献呈の後に契約を狭めた改定も効かなくなる —— ただし狭めれば助力が減るだけで受け手に悪くない。

## 85. T260 —— 2.3 の「後に取得するか初めて支配する」が、失って取り戻した請求項を拾わない・1.7 の *now*（台帳 LH-28 の残り・内部 12・LOW・議題 97・2026-12-07・本文 28）

**文**: 2.3 *"The licence reaches a Patent Claim that the Dedicator controls when this Dedication is applied or when the Dedicator later acquires or first controls it"* / 1.7 *"claims of patents that the Dedicator owns, solely or jointly, or controls, now or at any later time"*。

**隙**: (a) 適用の前に支配し、失い、後に取得でなく取り戻した請求項は *first controls* に当たらず許諾が届かない。(b) 1.7 の *now* は時点を言わない（読む時か、適用の時か）。

**本文の取りこぼし**: 2 冊目 §57（T232）の測定の段に「LH-28 の残り（1.7 の *now*）と統合の下書き 3 もこの T に」と書いたが、議題 94 の採用の script は T232 の段で 2.5(b)・2.5(d) だけを当て、2.3・1.7 を当てていなかった（ドシエの問い・2026-12-07）。

**形**: (a) 2.3 *"or when the Dedicator later acquires it or at any later time controls it"*（見込み +2）。他の AI の PR 8165 の *including again after an earlier period of control* と並べる。(b) 1.7 *"now or at any later time"* → *"when the Dedicator applies this Dedication or at any later time"*（機械層の測り +4 —— 下書きの *when it applies* の *it* は自然人の献呈者に落ち着かず *claims* を拾う読みがあると機械層が指摘・2026-12-07）。

**本文の推し**: (a)(b) とも採る（語で閉じる型）。逆側: (a) は献呈者が一時的に支配した請求項に、取り戻すたびに許諾を届かせる —— 献呈者に重いが、2.4 の取消不能と並ぶ。

**反例（統合・2026-12-07）**: 献呈者に重い側は立つ（短期の排他的許諾などで一時的に支配した請求項も、2.4 で取り消せない許諾に入る）。ただし *first controls* が既に一度の支配で同じ重さを持つので、取り戻しへ広げる差は小さい —— 逆側に書いて採る。

**反例（ドシエ・2026-12-07）**: 賛成。条件は逐条の 1 行「献呈者の権利を超えて許諾は届かない（6.1）」—— 一時だけ支配する請求項（再許諾つきの 3 年の排他的許諾）では、再許諾は元の許諾と共に終わる。*first controls* にも同じ型で、T260 の新しい害ではない（台帳 LH-28 の逆側）。

**採否（合議・議題 97・2026-12-07・5 / 0 / 0・条件つき）**: §77 T252 = 変えない (B)・§78 T253 = 採った（+19・6.1 の 1 文は統合の条件）・§79 T254 = 採った（+11）・§80 T255 = 採った（+17・逐条の 1 行はドシエ）・§81 T256 = 採った（+6）・§82 T257 = 変えない (B)・§83 T258 = 採った（直した形 —— 機械層の +30 は直す前の縮めた (b) の測りで、条の名指しと *not revocable* を足した形は採用の前に測り直す・前例の 1 行は採掘）・§84 T259 = 採った（+1）・§85 T260 = 採った（(a) +4・(b) +4・(b) は *the Dedicator*・逐条の 1 行はドシエ）。束 +92（機械層）。機械層の条件: 468r の状態の語（*so far*）を STATE_EXEMPT_468R へ、`_PERMIT` の誤検出（*may accept*）の直し。決定の行は統合が書く（議題 94 の決定の行の取り違え（統合）と、議題 94 の採用での LH-28 の残りの落とし（本文）の訂正 2 つを含む）。
