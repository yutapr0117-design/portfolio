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

## 86. T261 —— 2.5(b) の後半（議題 94 の T232）が、因果の限りの外で献呈者の全特許に約束を及ぼす（3 回目の法域の読み（議題 92・2026-12-08・草案 main 249e77fb の区切り線より下・4,735 語・sha256 の頭 ee0dab8de24ef9eb・統合の束ね A 節） A1・内部 H2・席 1 M1・議題 100・2026-12-08・本文 28）

**文**: 2.5(b) *"…as paragraph (a) or (b) of Section 2.3 states, whether or not the Dedicator controls it, and any claim of a patent that the Dedicator is entitled to enforce and that such an act would infringe, in respect of any such act, …"*

**隙**: 所有者も自分の特許を「行使できる」ので、後半は献呈者が所有する全ての特許に、2.3 の (a)(b) の因果の限りなしに約束を及ぼす（受け手の派生物の自前の機能が、Work と無関係な献呈者の特許を侵害しても訴えられない読み）。狙いは排他的ライセンシーとして行使できる請求項（2 冊目 §57）。2.5(d) の末の *"Paragraph (b) does not prevent … but does not own"* と 5.4(a) の *"outside what Section 2.3 reaches"* は狭い読みを示すが、9.1 は広い読みへ倒す（内部の席）。限りの文が (d) の中に在る置き場も同じ採用の型（席 2 L2）。

**形**: (a) 後半を *"and any claim of a patent that the Dedicator does not own but is entitled to enforce and that such an act would infringe as paragraph (a) or (b) of Section 2.3 states"*（+13 前後）とし、2.5(d) の末の文 *"Paragraph (b) does not prevent …"* を (b) の末へ移す（±0）。(b) 因果の句だけ足す（+9 前後）。

**本文の推し**: **(a)**。理由: (1) 議題 94 の決定の意図（排他的ライセンシーとして行使できる請求項）に語を合わせる —— 所有する請求項は前半（Patent Claim）が受ける。(2) 限りの文を受ける段に置く。逆側: 所有しない請求項にも因果の限りが掛かり、議題 94 の採用より受け手に狭い —— ただしそれが決定の意図。

**反例を受けた見直し（統合・2026-12-08）**: 統合の問い —— 所有するが 1.7 の control を欠く請求項（先に他人へ排他的に許諾した請求項）が両方の肢から漏れないか。漏れない: 1.7 の Patent Claims は *"claims of patents that the Dedicator owns, solely or jointly, or controls"* で、所有すれば control を欠いても Patent Claim —— 第 1 の肢（*whether or not the Dedicator controls it*・因果の限りつき）が受け、2 回目の LH-67 の逃げは戻らない。所有する請求項は第 1 の肢が受けるので、第 2 の肢に「所有しない」と書く要は無い。**推しを (b) へ変えた**: 第 2 の肢に因果の句だけ *"…that such an act would infringe as paragraph (a) or (b) of Section 2.3 states"*（+9）を足し、限りの文を (b) の末へ。ドシエ: 反例なし。

## 87. T262 —— 8.2(a) の *in either case* が、詐欺・故意まで「過失から生じた」に限る（3 回目の法域の読み（議題 92・2026-12-08・草案 main 249e77fb の区切り線より下・4,735 語・sha256 の頭 ee0dab8de24ef9eb・統合の束ね A 節） A2・5 席全部 —— 内部 H1・席 1 L1・席 2 M3・席 3 M8・席 4 L2・議題 100・2026-12-08・本文 28）

**文**: 8.2(a) *"liability for fraud, wilful misconduct, or gross negligence, or for death or personal injury, in either case resulting from negligence;"*

**由来**: 議題 90 の T210 (a‴)（採用 4de89b36・2 冊目 §33）。*in either case* は「*resulting from negligence* が *death* にも掛かるか」の割れを閉じるために機械層が置いた —— その意図は ② の中の death と injury の 2 つだったが、語は 2 つの *or for* の肢（① 詐欺・故意・重過失、② 死亡・身体の傷害）を受けると読め、① まで過失に限る。5 席が独立にこの読みを挙げた。

**形**: (a) 順を入れ替える —— *"liability for death or personal injury resulting from negligence, or for fraud, wilful misconduct, or gross negligence;"*（−3・UCTA 2 条 1 項と同じ句の並び —— 限りの句が直前の名詞句に掛かり、① は後ろで限りの外）。(b) *in either case* を消す（−3・席の案 —— death に掛かるかの割れが戻る）。(c) *"or for death or personal injury that results from negligence"*（−2・関係節）。

**本文の推し**: **(a)**。逆側: (a) も death に掛かるかを語で決めるのでなく、法の句と同じ形に戻すだけ —— 英米では法の句と同じなので、読みは法に従う。台帳の行は「閉じた」。

**反例を受けた見直し（ドシエ・採掘・2026-12-08・1 往復）**: ドシエは並べ替えで *resulting from negligence* が直前の *personal injury* だけに掛かる読み（過失によらない死亡まで例外に入る）が立つとして *"…death or personal injury, in either case resulting from negligence, or for fraud, …"* を出した。採掘の前例 —— 承認済み 6 本（CDDL-1.0・MPL-1.1・MPL-2.0・OSET-PL-2.1・RPL-1.5・SPL-1.0）が *"liability for death or personal injury resulting from such party's negligence"* と同じ並びで、UCTA 2 条 1 項も同じ —— を受け、ドシエが条件を外した。**決めた形は (a) の並べ替え**（−3）。逆側（節と台帳の 8.2(a) の行）: 直前の語だけに掛ける読みは文の上では立つが、承認済み 6 本と UCTA 2 条 1 項の同じ語は両方に掛かるものとして読まれている —— 草案は同じ並びで同じ読みに乗り、語で決めてはいない。

## 88. T263 —— 1.12 の *"Use"*（議題 94 の T241）と 2.5 の小文字の *use*（3 回目の法域の読み（議題 92・2026-12-08・草案 main 249e77fb の区切り線より下・4,735 語・sha256 の頭 ee0dab8de24ef9eb・統合の束ね A 節） A3・席 3 L2・席 4 L1・議題 100・2026-12-08・本文 28）

**文**: 1.12 *""Use" of the Work or of a Result includes every act that Section 2.2 or 2.3 names."* / 2.5(a) *"in respect of any use of the Work"*・2.5(d) *"treats a use of the Work"*。

**隙**: 引用符と文頭の大文字で *Use* が定義語に見え、本文の小文字の *use* に当たらない読み（定義語は大文字で使う型 —— Work・Result）。

**形**: *"In this Dedication, use of the Work or of a Result includes every act that Section 2.2 or 2.3 names."*（+2・引用符を外す）。

**本文の推し**: 採る。逆側なし（効果は議題 94 の意図どおり）。

## 89. T264 —— 6.1 の *other than the Work*（議題 94 の T235）が、Work そのものの供給からの黙示の許諾を除く（3 回目の法域の読み（議題 92・2026-12-08・草案 main 249e77fb の区切り線より下・4,735 語・sha256 の頭 ee0dab8de24ef9eb・統合の束ね A 節） A4・席 1 H5・席 4 M3・議題 100・2026-12-08・本文 28）

**文**: 6.1 *"…but excludes no licence that the law implies from the Dedicator's own supply of anything other than the Work."*

**隙**: 語は Work の供給から法が生じさせる黙示の許諾（Met-Coil・Wang v Mitsubishi —— 席 1 の記憶から）を除く。献呈者がドライバを出し、ドライバと装置の組み合わせの特許で使う者を訴える場面（席 1）—— 2.3(a) が組み合わせを寄与にだけ名指すので、許諾の外に落ちうる。

**形**: (a) *other than the Work* を消す（−4・席 1）。(b) 変えない（政策で残す）。

**本文の推し**: **合議にかける・本文は (b)**。理由: T235 の狙いは errata E101（献呈は語の外で何も与えない —— 黙示の許諾の割れを閉じる）を裏から戻さないこと。(a) は Work の供給からの黙示の許諾を生かし、どこまでかが法ごとに割れる。席 1 の場面は 2.3(a) の組み合わせの問い（B 節・席 1 H5 の前半）で受ける。逆側: (b) は、組み合わせの特許で受け手が語の許諾も黙示の許諾も持たない場面を残す —— 2.3(a) の組み合わせの議題で閉じるまで台帳は開いている。

## 90. T265 —— 4.2 の申込み（議題 97 の T258）が、献呈者の死亡・解散・譲渡で失効し、承継人は申込み手でない（3 回目の法域の読み（議題 92・2026-12-08・草案 main 249e77fb の区切り線より下・4,735 語・sha256 の頭 ee0dab8de24ef9eb・統合の束ね A 節） A5・席 1 H2・席 4 H1・議題 100・2026-12-08・本文 28）

**文**: 4.2 *"So far as the law requires acceptance for a licence in Section 2.2 or 2.3 to arise, this Dedication is an offer to everyone that is not revocable, …"* / 2.4 *"…whether or not that person has yet received any of those things or acted"*。

**隙**: 承諾を要する法で、献呈者の死亡・解散・権利の譲渡の後に初めて行為する者には、承諾する申込みが無い（米 Restatement §48 の申込みの失効 —— 記憶から）。譲受人は申込みをしておらず、7.2 は譲受人を申込み手にしない。*not revocable* は撤回を閉じるが失効を閉じない。知らない者の行為は承諾にならない（席 4・R v Clarke —— 記憶から）は *may accept* の設計どおり（法に預けた）。

**形**: 4.2 の末に席 1 の文 *"The offer is made also on behalf of, and binds, every person Section 7.2 names, and does not lapse on the Dedicator's death, dissolution, or any transfer."*（+27）。

**本文の推し**: 採る。逆側: 席 1 自身が「部分的」と書く —— 同意しない譲受人を縛るかは語で決まらない（L4 の層・台帳 LH-8 と同じ型）。語数が重い（B3）。

**反例を受けた見直し（ドシエ・2026-12-08）**: 採否は変えない。逆側に米 Restatement §48（申込者の死亡で承諾の力が終わる —— 語で外せるかは定まらない・採掘の写し待ち）を台帳 LH-70 の法の層へ。日 民法 526 条・独 BGB 153 条は語と同じ向きの既定（申込者の死亡で失効しないのが原則 —— どちらも記憶からで写しで確かめる）。

## 91. T266 —— 7.6 と 10.4 の約束は 7.4 で受益者が頼れるのに、8.2 に服して救済が無いと読まれる（3 回目の法域の読み（議題 92・2026-12-08・草案 main 249e77fb の区切り線より下・4,735 語・sha256 の頭 ee0dab8de24ef9eb・統合の束ね A 節） A6・内部 M3・席 1 M4・席 3 L3・席 4 H2・議題 100・2026-12-08・本文 28）

**文**: 7.6 *"That covenant is subject to Section 8.2 …"* / 10.4 *"That undertaking binds that Dedicator, is subject to Section 8.2, and imposes nothing upon anyone else."* / 8.2 *"…NOT LIABLE, ON ANY LEGAL THEORY, FOR ANY LOSS OR DAMAGE …"*

**隙**: 議題 95（7.6 を 8.2(c) に入れない）と議題 90（10.4 の約束は 8.2 の制限の内）は政策で決めたが、4 席が「受益者に頼らせて救済が無い」の食い違いと読んだ。8.2 が制限するのは損害の責任で、履行を求める救済（署名させる・特定させる）は 8.2 の外 —— 議題 95 の理由（救済は署名させること）はこの読みだったが、語に無い。

**形**: (a) 7.6 と 10.4 の *subject to Section 8.2* の後に *", which does not limit an order to perform it"*（各 +8）—— 政策を変えず、救済が在ることを語で言う。(b) 7.6・10.4 を 8.2(c) の列へ（政策の見直し —— 損害の責任も制限しない）。(c) 7.4 の受益者から外す。

**本文の推し**: **(a)**。理由: 議題 95・90 の政策（損害の責任は制限する）を保ち、席が読んだ「救済が無い」だけを閉じる。逆側: 履行の命令（特定履行）を出すかは法と裁判所の裁量（コモンローでは損害が十分なら出さない）—— 語は「8.2 が制限しない」と言うだけで、命令を約束しない。

**反例を受けた見直し（統合・ドシエ・2026-12-08）**: 統合 —— *which does not limit an order to perform it* は 7.6（署名）には効くが、10.4（除外の物を特定する約束）には事後に効かない: 受け手が既に寄与者に訴えられた後に「特定せよ」の命令を得ても損害は戻らない。**逆側として受ける** —— 4 席の「救済が無い」の指摘は 10.4 については残る（政策の逆側・台帳へ）。ドシエ: 反例なし（履行の命令は 8.2 の *LOSS OR DAMAGE* に当たらない・7.6 は求めた者に直接向く）。

## 92. T267 —— 1.11 の *available to*（議題 97 の T254）が、同意より弱い（3 回目の法域の読み（議題 92・2026-12-08・草案 main 249e77fb の区切り線より下・4,735 語・sha256 の頭 ee0dab8de24ef9eb・統合の束ね A 節） A7・席 1 H4・席 2 H3・席 4 M5・議題 100・2026-12-08・本文 28）

**文**: 1.11 *"with a notice, available to the person submitting the material before it is submitted, that states …"*

**隙**: 「見られた」は約款の組み入れの基準（米 browsewrap・独 BGB 305 条 2 項・中 民法典 496 条・韓 約款規制法 3 条 —— 記憶から）より弱く、寄与者が献呈に同意したと言えない法がある。

**形**: (a) *"displayed conspicuously to, and acknowledged by,"*（席 1）。(b) *"expressly drawn to the attention of, and affirmed in the submission by,"*（席 2）。(c) *"shown, where the material is submitted, to the person submitting it before it is submitted"*（本文 —— 提出の場で示す・肯定の行為は求めない）。(d) 変えない。

**本文の推し**: **(c)**。理由: (a)(b) は寄与者の肯定の行為を要し、PR の流れの多くで 10.4 の適用が細る（受け手に狭い）。(c) は「どこかに在る」から「提出の場で示された」へ強め、組み入れの多くの基準の「示す」側を満たす。逆側: 肯定の行為を要する法（同意の要件）では (c) でも足りない —— 台帳の行は「残る（語で閉じない）」の部分を持つ（L4）。

**反例を受けた見直し（ドシエ・2026-12-08）**: 自動の提出（bot・AI の agent —— 1.4 は automated system を You に入れる）で「示された」相手が人か system かを決めない。**決めた形**: *"shown, where the material is submitted, to the person submitting it, or to the system through which it is submitted, before it is submitted"*（(c) に +8）—— 逐条の 1 行でなく語で。system に示されれば足り、それを動かす者が見たかは問わない。

## 93. T268 —— 10.2 の「条件を足す通知は何も外さない」（議題 94 の T227・議題 97 の T252）と錯誤（3 回目の法域の読み（議題 92・2026-12-08・草案 main 249e77fb の区切り線より下・4,735 語・sha256 の頭 ee0dab8de24ef9eb・統合の束ね A 節） A8・席 3 M2・議題 100・2026-12-08・本文 28）

**隙**: 足した条件を見た受け手は善意の第三者でないので、献呈者が錯誤で全体を取り消す（日 民法 95 条 —— 記憶から・写しは要確認）。T252 の政策 (B)（献呈して条件を外す）の逆側の新しい型。

**本文の推し**: **変えない（政策で残す・T252 の (B) のまま）**。理由: 錯誤の取消しは本文の語で閉じない（L4）—— 語で閉じる道は T252 の (A)（論理積を尊重して外す）で、議題 97 が選ばなかった。ADOPTING の 1 行（*AND* の通知は全部を献呈する —— 外すなら *instead*）が錯誤の足場を細くする（知らされた献呈者の錯誤は重過失に当たりうる —— 95 条 3 項）。台帳は「残る（政策）」へ。

## 94. T269 —— 7.2(a) の *as to what they acquire*（議題 97 の T239）に *from the Dedicator* が無い（3 回目の法域の読み（議題 92・2026-12-08・草案 main 249e77fb の区切り線より下・4,735 語・sha256 の頭 ee0dab8de24ef9eb・統合の束ね A 節） A9・席 3 L1・議題 100・2026-12-08・本文 28）

**文**: 7.2(a) *"the Dedicator's successors, assigns, heirs, and personal representatives, as to what they acquire after this Dedication is applied;"*

**隙**: 承継人が適用の後に誰から得たものでも縛る読み（相続人の自前の権利まで）。

**形**: *"as to what they acquire from the Dedicator after this Dedication is applied"*（+3）。

**本文の推し**: 採る。逆側なし（議題 94 の意図どおり）。

## 95. T270 —— 10.1 の例の通知の要約が広すぎ、*see Section 2.5(d)* が誤導する（3 回目の法域の読み（議題 92・2026-12-08・草案 main 249e77fb の区切り線より下・4,735 語・sha256 の頭 ee0dab8de24ef9eb・統合の束ね A 節） A10・内部 L8・席 2 L4・席 1 M8・議題 100・2026-12-08・本文 28）

**文**: 10.1 *"No rights in this work are reserved and no conditions are imposed in respect of it; trademarks, other rights in names, and rights of privacy, publicity, personality, and data protection are not granted (Section 6; see Section 2.5(d))."*

**隙**: (i) *No rights … are reserved* は 6 の除外と並ぶと「全部出した」と読ませる。(ii) *see Section 2.5(d)* は「2.5(d) が許す」と読ませうる —— 2.5(d) は約束（主張しない）で許しではない（6.4 の第 2 文）。

**形**: (a) 括弧を *"(Section 6, though Section 2.5(d) covenants not to assert some of them)"*（+7）。(b) *"(Section 6)"* だけにする（−3）。

**本文の推し**: **(a)**。理由: 約束が在ることを消すと、通知の読み手が 2.5(d) を知らない —— 約束と許しを分けて言う。(i) は例の通知の末の *"This notice summarises; the full text governs."*（議題 94 の T240）が受ける —— 変えない。逆側: 例の通知が長くなる。

## 96. T271 —— 集中管理団体に権利を任せた献呈者は、2.5 の「授権・助力しない」を破り続ける（台帳 LH-92・3 回目の法域の読み（議題 92・2026-12-08・草案 main 249e77fb・4,735 語・ee0dab8d） 席 2 M4・ドシエの突き合わせ・議題 101・2026-12-08・本文 28）

**文**: 2.5 柱書 *"…and not to authorise or assist any other person to assert or exercise against You:"* / 2.1 第 3 文 *"…include any right … to compensation, remuneration, levy, or royalty …"*

**隙**: 法定の報酬の請求は事前に放棄できず（独 UrhG 63a 条ほか・仏 CPI L311-1 —— 席 2 の記憶から）、管理団体の会員は献呈の前に請求と、ときに排他的な権利まで団体へ譲っている。団体が受け手から徴収を続けると、献呈者は 2.5 の「授権・助力しない」を破り続け（団体への委任は授権と読める）、8.2(c) で責任は限られない。特許には献呈の前の契約を除く文（2.5(b) の末・議題 94・100）があるのに、著作権と団体には無い。

**形**: (a) 2.5 の末（(d) の後の段落か (a) の末）に *"Section 2.5 does not require the Dedicator to withdraw a right from, or to act against, a collective management organisation to which the Dedicator assigned or entrusted it before applying this Dedication, while that assignment or entrustment continues on the terms then agreed."*（+40 前後）—— 特許の助力の限りと同じ型（時点を献呈の時の契約に）。(b) 席 2 の案 —— 2.1 と 2.5 に *"other than a claim that the law makes unwaivable or requires a collecting society to administer"*（各 +14）。(c) 変えない（L4 —— 法が強いる徴収は 8.2(c) の *other than as the law requires* が受ける）。

**本文の推し**: **(a)**。理由: (1) 献呈者が団体を辞めないことを違反にしない —— 罠を閉じる。(2) (b) は 2.1 の放棄の範囲を狭め、放棄できる請求まで外しうる。(3) 法が団体の管理を強いる請求（拡大集中許諾・強制管理）は 8.2(c) の *other than as the law requires* に既に入る —— (a) は任意の委任の部分を受ける。逆側: (a) は受け手に狭い —— 団体の徴収は続き、受け手は献呈者を訴えられない。2.2 は献呈者が既に譲った権利を与えない（6.1・献呈者が持つ権利だけ）ことは変わらない。ADOPTING に「団体の会員は、委ねた権利の献呈が効かないことがある」の 1 行（ドシエ）。

**反例を受けた見直し（統合・ドシエ・採掘・2026-12-08）**: ドシエ —— *on the terms then agreed* は団体が総会で規則・委任の範囲を改めたとき（会員は従う）に「その時の条件」でなくなり、献呈者が選んでいない改定で違反に落ちる → **決めた形** *"…while that assignment or entrustment continues on the terms then agreed or as later changed without the Dedicator's agreement."*（+7・献呈者が自分で広げる道は閉じたまま）。統合の逆側 —— 団体が先の委任に基づいて受け手から使用料・補償金（公の演奏・私的複製）を取りうる: 受け手が献呈された Work に払う場面が残る（ADOPTING の集管の段に 1 句・ドシエ）。採掘: 承認済みに前例 0（EU 2014/26 指令 5 条・独 VGG 11 条の写しは既存）。

**採否（合議・議題 101・2026-12-08・5 / 0 / 0）**: **採った**（+51・ドシエの *or as later changed without the Dedicator's agreement*）—— 限りの文は (a) の中に（T261 と同じ置き場）。

## 97. T272 —— fork が受け取った通知を保つことに、商標・不正表示の請求が約束の外で立つ（台帳 LH-33 の開け直し・3 回目の法域の読み（議題 92・2026-12-08・草案 main 249e77fb・4,735 語・ee0dab8d） 席 1 M3・議題 101・2026-12-08・本文 28）

**文**: 5.4(a) *"…anything done under rights in a trademark or a name used as an indication of origin"* / 6.3 *"…retaining a notice that accompanied or was contained in the Work, is [not] a false statement … under this Dedication"*（席 1 の引用）。

**隙**: fork が「[名] released this work」の通知を残す。その名が商標なら、商標や偽の推奨（Lanham 法 43 条 (a)・passing off —— 記憶から）の請求が 5.4(a) で約束の外に残る。6.3 は「この献呈の下では」偽でないと言うだけ。議題 94 の T238 は 5.4(b) の範囲だけを決めた。

**形**: (a) 5.4(a) に *"other than a claim that rests on retaining a notice that came with the Work, or on omitting attribution"*（+18 前後・席 1 の案を本文で直した）。(b) 変えない。

**本文の推し**: **(a)**。理由: 通知を残すことと名を示さないことは 4.2・6.3 が許す行為で、その行為に約束の外の請求が残るのは 4.2 の *need not* と張る。逆側: 献呈者の商標の行使を一部止める（5.4(a) の除外の狭まり —— 献呈者に重い）。Work と無関係な商品の出所の表示としての使用は外のまま。

**反例を受けた見直し（ドシエ・採掘・2026-12-08）**: ドシエ —— *rests on* は、通知を残しつつ「公式の版」と宣伝した fork への請求まで約束の内と読む余地 → **決めた形** *"rests only on"*（+1・6.3 第 2 文と揃う）。採掘の前例: 商標の除外を出所の表示の側で外す型は承認済み 7 本（Apache-2.0・ECL-2.0・EUPL-1.2・MPL-2.0・OSET-PL-2.1・MulanPSL-2.0・CAL-1.0）。

**採否（合議・議題 101・2026-12-08・5 / 0 / 0）**: **採った**（+21・*rests only on*）。

## 98. T273 —— 2.2 の許諾の目的を言う文（独 31 条 5 項の目的譲渡の法理・仏 L131-3 の特定）（3 回目の法域の読み（議題 92・2026-12-08・草案 main 249e77fb・4,735 語・ee0dab8d） 席 2 H2・席 4 M2・議題 101・2026-12-08・本文 28）

**文**: 2.2 *"…for any purpose whatsoever, in source, object, or any other form, and by any means now known or later devised."*

**隙**: 独 UrhG 31 条 5 項は、利用の種類が個別に名指されていなければ契約の目的から範囲を決め（9.1 で外せない）、仏 CPI L131-3 は各権利と範囲・目的・場所・期間の特定を求める（無償の公衆への許諾に当たるかは定まらない —— 席 2・記憶から）。著作者が後に生まれた利用の形は入らないと言い争う場面。

**形**: 2.2 の末に席 2 の文 *"The purpose of this Dedication is that every type of use, known or unknown, be permitted as fully as if no Covered Right subsisted."*（+23）。

**本文の推し**: 採る。理由: 31 条 5 項は契約の目的で範囲を量るので、目的を語で言えば法理が許諾を広げる側に働く。逆側: (i) 仏 L131-6（予見しない形の条項は利益の分配を要する）と独 31a 条 4 項（未知の利用の撤回権）は語で閉じない（L4）。(ii) *as if no Covered Right subsisted* は 6 の除外（商標・プライバシー —— Covered Rights でないもの）に触れない —— 文は Covered Rights の内だけを言う。(iii) 語数（B3）。

**採否（合議・議題 101・2026-12-08・5 / 0 / 0）**: **採った**（+24）。

## 99. T274 —— 2.3(a) の組み合わせが寄与にだけ在り、他の装置・ソフトとの組み合わせの特許が外れる（T264 と組・3 回目の法域の読み（議題 92・2026-12-08・草案 main 249e77fb・4,735 語・ee0dab8d） 席 1 H5・席 4 M3・議題 101・2026-12-08・本文 28）

**文**: 2.3(a) *"…caused by subject matter in the Work, including, where the Work is a Contribution, by its combination …"*

**隙**: 組み合わせを寄与にだけ名指すので、Work を他の装置・ソフトと組み合わせて初めて侵害する請求項（ドライバと装置）は 2.3 の外と読める。議題 100 で 6.1 の *other than the Work*（T264）を変えないと決めたので、黙示の許諾でも受けない。

**形**: (a) 2.3(a) の *"the Work"* の後に席 1 の *"alone or combined with material with which it is designed, documented, or reasonably expected to be used"*（+16）。(b) 変えない（政策で残す —— 組み合わせの特許は承認済みの多くも外す）。

**本文の推し**: **合議 —— 本文は (a)**。理由: ACD の特許の許諾は Work の使用を守るためのもので、Work が想定する使い方（文書に書いた組み合わせ）での侵害を残すと、献呈者がドライバを出して装置との組み合わせで訴える罠が残る。逆側: (a) は献呈者の特許の届きを大きく広げる（*reasonably expected* は事実の争い）—— Apache-2.0 §3 は寄与と Work の組み合わせに限る（採掘に前例の数えを頼む）。新しさの不利（B10）。

**採否（合議・議題 101・2026-12-08・5 / 0 / 0）**: **(a) を採った**（+17）。

## 100. T275 —— 2.3(b) の *teaches or embodies* の肢が因果を要さず、末の文を空にする（3 回目の法域の読み（議題 92・2026-12-08・草案 main 249e77fb・4,735 語・ee0dab8d） 内部 M4・議題 101・2026-12-08・本文 28）

**隙**: 特徴が *"that the Work teaches or embodies"* なら因果なしに入り、末の文（処理されたことだけでは学習・抽出の証にならない）は *learned / extracted* の肢にしか意味を持たない。他のデータから学んだモデルの技法を Work の文書も述べていると、許諾の内か外かが割れる。

**形**: (a) *"one that the Work teaches or embodies and that is extracted from or learned from its content"*（席の案）。(b) 末の文を消す。(c) 変えない（議題 95 の T247 —— 立証の負担を政策で残した —— と同じ線）。

**本文の推し**: **合議 —— 本文は (c)**。理由: *teaches or embodies* は 1.4 の 8.4 から続く広い肢で、因果を要さないのは設計（受け手が因果を立証できない場面を受ける —— T247 の逆側と同じ）。末の文は *learned / extracted* の肢の立証を言い、両立する。逆側: 献呈者に重い（他から学んだモデルにも許諾が及ぶ）—— 節と台帳に「設計」と書く。

**採否（合議・議題 101・2026-12-08・5 / 0 / 0）**: **変えない**（設計）。

## 101. T276 —— 1.3・10.2 の *authority* が実際の授権か表見の授権かを言わない（3 回目の法域の読み（議題 92・2026-12-08・草案 main 249e77fb・4,735 語・ee0dab8d） 席 4 M4・席 1 M6・席 3 H2・議題 101・2026-12-08・本文 28）

**隙**: 従業員が授権なく会社の作品に通知を置くと、表見の授権で会社が献呈者になるかが割れる（席 4）。日本では職務著作の権利は会社に在り、授権の無い従業員の献呈は何も献呈しない（席 3）。

**形**: (a) *"with that person's actual or apparent authority"*（席 4・+3）。(b) 変えない（授権の有無と範囲は法と事実の問い —— 逐条 1.3 の行のまま）。

**本文の推し**: **(b)**。理由: *apparent* を語で足すと、授権の無い者の献呈を会社に負わせる方へ本文が倒す —— 会社の権利を本人の意思なく献呈させる読み（6.1 の *affects no right held by a person other than the Dedicator* と張る）。表見の法理が働く法では語が無くても働く。逆側: 受け手に狭い（表見の授権を語で主張できない）—— 台帳は「残る（政策）」。

**採否（合議・議題 101・2026-12-08・5 / 0 / 0）**: **変えない**（政策）。

## 102. T277 —— 人格権の強行の法で、2.6 に「名を示さないことを選ぶ」・7.2(c) に死後の人格的利益（3 回目の法域の読み（議題 92・2026-12-08・草案 main 249e77fb・4,735 語・ee0dab8d） 席 4 H3・席 3 M3・議題 101・2026-12-08・本文 28）

**隙**: 伯・中・韓の人格権は譲れず放棄できず（席 4）、日本の死後の人格的利益（60 条・116 条 —— 席 3・記憶から）は遺族が自分の資格で行使するので「the Dedicator's Moral Rights」でなく、7.2(c) は縛らない。2.6 の同意は名指した行為への権利の行使として残る（中・韓で強い）。

**形**: (a) 2.6 に席 4 の *"and, where the law lets an author choose, elects to be unnamed"*（+11）。(b) 7.2(c) に席 3 の *"or any protection of the Dedicator's personal interests as an author"*（+11）。

**本文の推し**: **(a)(b) とも採る**。理由: (a) は放棄でなく、法が許す著作者の選択（氏名を表示しない権利の行使）を前もってする —— 強行の法でも効く余地が残る。(b) は遺族の行使に 2.6 の同意を「著作者の意思」の証として届かせる（日 60 条ただし書の型）。逆側: 名誉を害する改変への包括の同意は公序で無効になりうる（日 民法 90 条・著作権法 113 条 11 項 —— 記憶から）—— 語で閉じない（L4・2.7）。伯 24 条 VI の流通からの撤回は 7.1 の取消不能を迂回する（L4）。

**採否の決め方（統合・2026-12-08）**: 便が 3 往復行き違ったので、合議の手順どおり統合が決めた —— **7.2(c) の *"or any protection of the Dedicator's personal interests as an author"* だけを採り、2.6 の部分（*elects to be unnamed* も統合の同意の形も）は採らない**。理由: 既存の 2.6 *every act or omission … including omitting the author's name*（議題 94 の T251）が、選ばれた表示に反して名を示すことも「行為」として同意に入れ、受からない場面を誰も挙げられなかった —— +20 語は列と重なる（LH-23 の surplusage の型）。逆側: 日 19 条の選びの権利を名指す語は無い。既にした表示に従って名を出すことは 19 条 2 項で許される（採掘）。

**採否（合議・議題 101・2026-12-08・5 / 0 / 0）**: **7.2(c) だけを採った**（+11・統合が決めた —— 上の段）。

## 103. T278 —— 6.1 の「献呈者以外の者の権利に影響しない」が、2.5(d) の「献呈者を通して持つ者」の請求と張る（3 回目の法域の読み（議題 92・2026-12-08・草案 main 249e77fb・4,735 語・ee0dab8d） 内部 L1・議題 102・2026-12-08・本文 28）

**隙**: 2.5(d) は *"or that another person holds through the Dedicator"* の請求に届くと言い、6.1 は *"affects no right held by a person other than the Dedicator, except as Section 7.2 states"* と言う。献呈者を通して請求を持つ者（取立ての代理人など —— 席の例）は 7.2(b) の譲受人・排他的ライセンシーでなく、6.1 の読みでは縛られない。

**形**: 6.1 の *"except as Section 7.2 states"* を *"except as Sections 2.5(d) and 7.2 state"*（+2）。

**本文の推し**: 採る。逆側: 献呈者を通して持つ者を縛れるかは、その者の権原の法（代理・信託）による —— 語は 6.1 と 2.5(d) の食い違いだけを閉じる。

**採否（合議・議題 102・2026-12-08・5 / 0 / 0）**: **採った**（+2）。

## 104. T279 —— 4.1 の除外の列の掛かりと *or as Section 8 states*（3 回目の法域の読み（議題 92・2026-12-08・草案 main 249e77fb・4,735 語・ee0dab8d） 内部 L2・議題 102・2026-12-08・本文 28）

**隙**: *"other than in Your capacity as a Dedicator, so far as Section 7.2 binds You, or as Section 8 states"* —— *so far as Section 7.2 binds You* が第 1 の肢を限るのか別の肢かが割れる。8 は You に何も課さない（責任の制限は献呈者の側）。

**形**: (a) *"other than in Your capacity as a Dedicator, or so far as Section 7.2 binds You"*（*or as Section 8 states* を消し *or* を前へ・−3）。(b) 変えない。

**本文の推し**: **(b)**。理由: *or as Section 8 states* は議題 90 の T226 で入れた —— 責任の制限が 4.1 の禁じる「制限」と読まれる割れを閉じるため（逐条 4.1 の行）。消すとその割れが戻る。掛かりは 3 つの肢の並び（, … , or …）で読める。逆側: 内部の席は 8 が You に何も課さないので要らないと読んだ —— 節に理由を書く。

**採否（合議・議題 102・2026-12-08・5 / 0 / 0）**: **変えない**（議題 90 の T226）。

## 105. T280 —— 2.1 が共有の持分を除いて放棄しつつ、Work を公有に置くと言う（3 回目の法域の読み（議題 92・2026-12-08・草案 main 249e77fb・4,735 語・ee0dab8d） 内部 L3・議題 102・2026-12-08・本文 28）

**形**: *"and places the Work in the public domain"* を *"and, subject to that exception, places the Work in the public domain"*（+4）。

**本文の推し**: 採る。逆側なし（議題 94 の T233 の意図どおり）。

**採否（合議・議題 102・2026-12-08・5 / 0 / 0）**: **採った**（+4）。

## 106. T281 —— 9.2 の最小の改訂が許しを狭め、4.1 の「どんな理由でも狭まらない」と張る（3 回目の法域の読み（議題 92・2026-12-08・草案 main 249e77fb・4,735 語・ee0dab8d） 内部 L4・席 3 M8・席 2 M3・議題 102・2026-12-08・本文 28）

**形**: (a) 9.2 に *"but no reformation narrows a permission given to You beyond what that jurisdiction requires"*（+14・内部）。(b) 変えない。

**本文の推し**: **(a)**。理由: 9.2 の改訂は効かない条を効く形にする道で、効く許しまで狭める読みを閉じる。逆側: 法が許しを狭める所では法が勝つ（4.1 の *under this Dedication* と同じ層）—— 語は「法が求める以上に」だけを言う。

**採否（合議・議題 102・2026-12-08・5 / 0 / 0）**: **採った**（+14）。

## 107. T282 —— 1.7・2.5(d)・7.2(a) の「献呈を当てた時」が、版ごとの適用のどれかを言わない（3 回目の法域の読み（議題 92・2026-12-08・草案 main 249e77fb・4,735 語・ee0dab8d） 内部 L5・議題 102・2026-12-08・本文 28）

**隙**: 10.2 の下で献呈者は版を出すたびに当てうる。*"when the Dedicator applies this Dedication"*・*"before applying this Dedication"*・*"after this Dedication is applied"* がどの適用かを言わず、1 回目と 2 回目の間に結んだ契約が 2 回目の版で助力の限りの内に入る読み。

**形**: (a) 各所を *"first applies this Dedication to any part of the Work"* の形へ（各 +6 前後）。(b) 1.12 に定義の 1 文 *"A time stated by reference to applying this Dedication is the first time the Dedicator applied it to any part of the Work."*（+20 前後・1 か所）。

**本文の推し**: **(b)**。理由: 所が 4 つ以上あり（1.7・2.3・2.5(d)・7.2(a)・T271 の 2.5 の末）、1 つの定義で揃える方が漏れない。逆側: 後の版で初めて加えた部分（別の作品に近い大きな追加）の時点も最初の適用に寄る —— 献呈者に重い（後の版の前の契約も限りの外）。

**採否（合議・議題 102・2026-12-08・5 / 0 / 0）**: **採った**（+23・最初の適用のまま —— 統合の反例: 後のリリースで初めて献呈した file について、最初の適用とその献呈の間に結んだ契約が限りから外れる（献呈者に重い・受け手に悪くない）—— 逆側として受けた）。

## 108. T283 —— 7.4 の受益者の頭と 2.4 の「全ての者」（3 回目の法域の読み（議題 92・2026-12-08・草案 main 249e77fb・4,735 語・ee0dab8d） 内部 L6・議題 102・2026-12-08・本文 28）

**本文の推し**: **変えない（政策で残す）**。理由: 7.4 の頭を *You* にしないのは議題 90 の T212（You が全員になったので、受益者を全員に広げない —— 逐条 7.4 の行）。2.4 の許諾は全員が持ち、約束に頼れるのは受け取った者 —— 許諾と約束の差は設計。逆側: 受け取っていない者は約束に頼れない（台帳に「政策」）。

**採否（合議・議題 102・2026-12-08・5 / 0 / 0）**: **変えない**（T212）。

## 109. T284 —— 7.2(b) が担保権者を縛らない（7.5 は担保の設定を名指す）（3 回目の法域の読み（議題 92・2026-12-08・草案 main 249e77fb・4,735 語・ee0dab8d） 内部 L7・議題 102・2026-12-08・本文 28）

**形**: 7.2(b) の *"is later transferred, or exclusively licensed …"* の列に *"or in whose favour a security interest in it is granted, if that person becomes entitled to enforce it"*（+16 前後）。

**本文の推し**: 採る。理由: 7.5 の約束は担保の設定を服させるが、担保権者が実行して権利を行使できるようになった時に縛る語が無い —— 実行で移った者は *transferred* で受かるが、実行の前の担保権者の行使（差止め）が外れる。逆側: 担保権者に重い（担保の価値が下がる）—— 7.5 が献呈者に服させているので、担保権者は設定の時に知りうる。

**採否（合議・議題 102・2026-12-08・5 / 0 / 0）**: **採った**（+19・逆側に新しさの不利 —— ドシエ）。

## 110. T285 —— 5.5(b) と 5.1 の接続（クローラの禁止）・5.2 の第三者の保護手段（3 回目の法域の読み（議題 92・2026-12-08・草案 main 249e77fb・4,735 語・ee0dab8d） 席 3 M6・席 1 L3・議題 102・2026-12-08・本文 28）

**本文の推し**: **変えない（政策で残す）**。理由: 5.5(b) はサービスへのアクセスの条件（クローラの禁止を含む）を 5.1 の外に置く設計—— サービスの条件は Work の写しでできることを制限しない（5.6）。5.2 は献呈者が付けた手段だけを言い、第三者が付けた手段は 6.1 の *affects no right held by a person other than the Dedicator* の層。逆側: クローラの禁止で取れない写しは、受け手が別の所から得るしかない —— 台帳に「政策」。

**採否（合議・議題 102・2026-12-08・5 / 0 / 0）**: **変えない**（政策）。

## 111. T286 —— 2.5(d) にデータ保護を名指すか（3 回目の法域の読み（議題 92・2026-12-08・草案 main 249e77fb・4,735 語・ee0dab8d） 席 1 M8・席 2 M5・席 3 M7・議題 102・2026-12-08・本文 28）

**本文の推し**: **変えない（政策で残す）**。理由: データ保護の権利は献呈者が他人の分を放棄できず、本人の分も多くの法で同意の撤回が残る（GDPR 7 条 3 項）—— 2.5(d) に名指すと撤回できない約束を装う。6.4 は許しを与えないと言い、2.5(d) は privacy・publicity・personality の請求を名指す（データ保護は名指さない）。逆側: 献呈者自身の個人データについて受け手は約束を持たない —— 台帳に「政策・法の層（L4）」。

**採否（合議・議題 102・2026-12-08・5 / 0 / 0）**: **変えない**（政策・L4）。

## 112. 見送った締め —— 草案の本文を「同じ効果を短い語で」締める候補（議題 103 は起こさなかった・2026-12-08・本文 28）

**経緯**: 議題 101・102 の採用（PR 8281）で草案は 4,998 語になった。4 回目の法域の読みの前に、本文の重なりを締める議題 103 を統合と本文が考え、採用の後の草案に script を当てて 8 語以上の句の重なりを数え、候補を測った。統合と反例の担当の照らしで 2 つが「同じ効果」を保てないと分かり、残りが −26 語で、そのうち 1 つは新しい割れの種を作るので、議題 103 は起こさず 4 回目へ進んだ（本文の推し・統合の賛成・2026-12-08）。確定の前に再び測れるよう、候補と外した理由をここに残す。

| 候補 | 条 | 語の差 | 形 | 結論 |
| :-- | :-- | :-- | :-- | :-- |
| C1 | 2.5(b) | −16 | *"any Patent Claim, whether or not the Dedicator controls it, or other claim of a patent that the Dedicator is entitled to enforce, that an act Section 2.3 describes would infringe as paragraph (a) or (b) of Section 2.3 states, …"* | 見送り —— 並列の名詞句の後の関係節が両方に掛かるか（series qualifier）の割れを新しく作る |
| C2 | 7.5 | −23 | *"in anything that Section 7.2(b) names"* | 外した —— 7.2(b) は権利と並んで人（譲受人・排他的ライセンシー・担保権者）を名指すので指す先が割れ、過去形の時点（*rested, when it was transferred*）を将来の約束に持ち込む（統合） |
| C3 | 7.4 | −3 | *"or who obtains, directly or indirectly, a thing that Section 2.5(b) names"* | 見送り（−3 のために 1 回の採用を回さない）。*directly or indirectly* を落とす −6 の形は受益者を狭める |
| C4 | 7.6・10.4 | −6 前後 | *which does not limit an order to perform it* の 2 度書きを 8.2 の列へ | 外した —— 8.2 の列は「責任」を受け、命令は責任でない（T266 のドシエ） |
| C5 | 4.2 | −3 | T258 と T265 の 2 文を 1 文に | 見送り |
| C6 | 2.5(a) | −10 | *"on terms that the Dedicator has not since widened"* | 外した —— 献呈者が同意した狭める改定も限りの内に入り、議題 101 のドシエの条件（同意なしの改定だけ）を崩す（統合） |
| C7 | 1.12 | −4 | *"is its first application to any part of the Work"* | 見送り |
| —— | 2.5(a)・(b) | —— | 2 つの限りの文（特許の助力・集管の委任）を 1 文に | 置かない —— 時点の規則が違う（献呈の時の契約で固定 / 団体の同意なしの改定を受ける）（統合） |

**逆側**: 草案は 1.0 の 4,896 語より 102 語長く、語数の重さ（B3）は不利な事実の数として残る。ただし 1.4（5,879 語）と GPL-3.0（5,644 語）より短い（統合の数え）。確定の前に、4 回目以降の採用の後の草案で同じ script を当て直す。

## 113. T287 —— 6.1 の *other than the Work*（議題 94 の T235・議題 100 の T264 で変えないと決めた）が、Work そのものの供給からの黙示の許諾を外す（台帳 LH-75 の当て直し・4 回目の法域の読み（議題 92・98・2026-12-08・草案 main ab6af82a・4,998 語・783023ea） 席 1 H2（HIGH）・席 4 M2・席 3 L5・補い H4 と M6・議題 104・2026-12-08・本文 28）

**文**: 6.1 *"This Dedication gives nothing by implication beyond what its words give, and does not displace an exception or limitation that a statute places on a right, or the exhaustion of a right, but excludes no licence that the law implies from the Dedicator's own supply of anything other than the Work."*

**隙**: 4 席が独立に、語は Work そのものの供給から法が生じさせる黙示の許諾（Wang v Mitsubishi・Met-Coil・Betts v Willmott —— 記憶から）を外すと読んだ。Work が献呈者の特許を、2.3(a) の「想定された組み合わせ」の外の装置と組み合わせて初めて侵害するとき、語の許諾も黙示の許諾も無い。米の消尽は許された販売を要し、無償のダウンロードは販売でないかもしれない（席 1）。6.5 は語の外の許諾を救わない。**補いの席は逆向き**: コスタリカ 16 条（*"resulten necesariamente de la naturaleza de sus términos"*）・エクアドル 167 条（目的に要る利用・*"salvo pacto en contrario"*）は法の補いを残すが、6.1 の第 1 の句「語の外で何も与えない」がその「別段の合意」と読まれ、受け手から法の補いを奪う（写しの逐語つき）。

**形**: (a) *"anything other than the Work"* を *"the Work or anything else"* へ（±0・4 席の案）。(b) 第 1 の句を *"gives no patent licence by implication beyond what its words give"* へ（+2・補いの席の案）—— 著作権の側の法の補い（目的に要る利用）を「別段の合意」で外さない。(c) (a) と (b) の両方。(d) 変えない。

**本文の推し**: **(c)**。理由: (1) T235 の狙い（errata E101 —— 献呈が語の外で許しを足す読みを閉じる）は特許の側の問い（2.3 の届きの外を黙示で広げない）で、著作権の側の法の補いまで外す要は無い —— (b) は第 1 の句を狙いの範囲に戻す。(2) 法が献呈者自身の供給（Work を含む）から生じさせる黙示の許諾は、献呈者の行為から法が導くもので、献呈の語が足すものでない —— (a) で E101 と張らない。逆側: (a) は 2.3 の因果の限り（議題 89・94・100）の外の特許にも、法が黙示の許諾を見るなら届かせる —— 献呈者に重い。どこまでかは法ごとに割れる（L4）。

**前例（採掘・2026-12-08・承認済み 56 本の byte で数えた）**: 黙示の許諾を否定する型は 5 本 —— CPL-1.0・EPL-1.0・EPL-2.0（*"Recipient receives no rights or licenses to the intellectual property of any Contributor under this Agreement, whether expressly, by implication, estoppel or otherwise"*）・BSD-2-Clause-Patent・ECL-2.0。残す型は 3 本 —— GPL-3.0・AGPL-3.0・LGPL-3.0 §11（*"Nothing in this License shall be construed as excluding or limiting any implied license or other defenses to infringement that may otherwise be available to you under applicable patent law."*）で、特許の文脈。(b) は §11 の向き、変えない案は 5 本の向きで、どちらも前例の外でない。逆側: 否定の型の 5 本はどれも条件つきのライセンスで、条件の無い献呈に同じ型を置いた効き目の前例は無い。著作権の側の「目的に要る利用」を残すと書いた承認済みの文も無い —— (b) は新しさの不利。

**突き合わせ（ドシエ・PR 8286）**: 台帳 LH-75 は閉じたまま（4 席の読みは逆側に足した）。補いの席の 6.1 の読みは新しい行 **LH-101**（補いの席の行 —— 「2 回続けて 0」には数えないが、開いている数には入る・議題 99）。この節の番号を LH-101 に当てる（統合の条件 (a)）。

**採否（合議・議題 104・2026-12-09・5 / 0 / 0）**: **(c) を採った**（+2）—— 条件: ドシエが LH-75 の閉じた根拠の引用を移す（採用の便）。

## 114. T288 —— 10.2 の fork の文（議題 95 の T228）が、第 1 文と逆の答えを出す（台帳 LH-72 の当て直し・4 回目の法域の読み（議題 92・98・2026-12-08・草案 main ab6af82a・4,998 語・783023ea） 内部 H1（HIGH）・議題 104・2026-12-08・本文 28）

**文**: 10.2 第 1 文 *"A person applies this Dedication to material only when that person … makes the material available, with such a notice, …"* / 第 5 文 *"Leaving in place a notice that came with material received, even where one adds material of one's own beside it, does not by itself apply this Dedication to anything."* / *"a notice that a Dedicator places applies … if it identifies none, to the material it accompanies"*。

**隙**: A が ACD-1.6 の通知を根に持つ repository を fork し、自分の file を足して公開する。第 1 文は文字どおり満たされる（A は自分の file を「その通知とともに」提供した）。第 5 文は逆（それだけでは何にも適用しない）。第 7 文は献呈者が「置く」通知を要し、A は何も置いていない。

**形**: (a) 第 5 文を *"… is not, by itself, making anything available with such a notice."* へ（第 1 文の要件に直に結ぶ・+2 前後）—— 議題 95 の (A)（通知を残すことは足した物を献呈しない）を保つ。(b) 内部の席の案（足した物に通知を置いたとみなす）—— 議題 95 の決定を裏返すので採らない。

**本文の推し**: **(a)**。逆側: 足した物を献呈したと思った下流の受け手は、A の file に許しを持たない —— 議題 95 の (A) の逆側のまま（ADOPTING の 1 行）。

**突き合わせ（ドシエ・PR 8286）**: 第 1 文の *"only when"* は必要条件を言うので、第 5 文（それだけでは適用しない）と食い違わない —— 台帳 LH-72 は閉じたまま、隙でないと判じた。**この節は隙を閉じる試作でなく、その判じを語で明らかにする試作**（統合の条件 (a)）。(a) の語は、第 1 文の要件に第 5 文を直に結び、内部の席の読み（第 1 文が満たされる）を語の上で立たなくする。

**採否（合議・議題 104・2026-12-09・5 / 0 / 0）**: **(a) を採った**（+2）—— LH-72 の判じを語で明らかにした。

## 115. T289 —— 10.4 の「一部の留保は全部を留保する」（議題 94 の T229）と 10.2 の「条件を足す通知は何も外さない」（議題 94 の T227）が、同じ通知に逆の答え（台帳 LH-79 の当て直し・4 回目の法域の読み（議題 92・98・2026-12-08・草案 main ab6af82a・4,998 語・783023ea） 内部 H2（HIGH）・席 3 M9・議題 104・2026-12-08・本文 28）

**隙**: 寄与の file の頭に「ACD-1.6, non-commercial only」。10.2 では条件を足す通知で、file は全部献呈される。10.4 では「与えるものの一部を留保する文」で、何も献呈されない。どちらが勝つかを言わない。

**形**: 10.4 の *"a statement withholding any part of what this Dedication gives withholds all of it …"* の前に *"a statement that only adds terms, or expresses anything that Section 4.4 describes, withholds nothing;"*（+15・内部の席）。

**本文の推し**: 採る —— 10.2 と同じ線（条件を足すのは留保でない）に 10.4 を揃える。逆側: 「特許の許諾を除く」のような除外は条件の足しでなく留保で、全部を外す（T229 のまま）—— 足しと除外の境は事実の問い。

**反例を受けた見直し（統合・2026-12-08）と番号（ドシエ・PR 8286 → LH-97）**: 統合 —— 「ACD-1.6, non-commercial only」は使用を狭める点で「留保」とも読める（内部の席の例そのもの）—— 使用の条件・制限を述べる文が「足す」側だと語で言う形を測る。**直した形**: *"a statement that only adds terms, such as a condition on or a limit to use of the Work, or expresses anything that Section 4.4 describes, withholds nothing;"*（+28 —— script で測った・前の +15 に *such as a condition on or a limit to use of the Work* の +13）。「非商用に限る」は使用の条件・制限 = 足す側、「特許の許諾を除く」は与えるものの一部の除外 = 留保（T229 のまま）、と語で分ける。逆側: 寄与者の意図（非商用だけ）より広く献呈される —— 10.2 の既存の政策（T227）と同じ向き。境（条件か除外か）は事実の問いとして残る。台帳の行は LH-97（発見元「T227 と T229 の組」）。

**採否（合議・議題 104・2026-12-09・5 / 0 / 0）**: **(B) を採った**（+9・10.2 の文の頭に *"Except as to a statement that Section 10.4 describes,"*・10.4 は変えない）—— (A) の *a limit to use* は 1.12 の use の定義（2.2・2.3 の行為の全部 —— T241・T263）と組むと「特許の許諾を除く」まで足す側に入れ、留保の枝を空にする（ドシエの反例）。(B) は寄与者の狭める文をどれも 10.4 に決めさせ、境の問いを消す。逆側: 雑な通知を付けた寄与をプロジェクトが失う。献呈者が自分で置く通知と寄与者の文で結果が違う（適用の仕方が違う —— 自分で置くか、1.11 のみなしか）。

## 116. T290 —— 1.12 の「最初の適用の時」（議題 102 の T282）が、後の素材の時点を最初の献呈へ遡らせる（4 回目の法域の読み（議題 92・98・2026-12-08・草案 main ab6af82a・4,998 語・783023ea） 席 2 M1・内部 M2・議題 104・2026-12-08・本文 28）

**隙**: Work は献呈者が献呈した素材の全部なので、(i) 2.4 の「適用の時から」が後の素材の許諾を最初の献呈まで遡らせ、10.2（提供した時に限る）と張る。(ii) 10.2 の「時」も最初へ固定され、後のリリースの狭い通知が遅すぎる読み（内部）。(iii) 2.5(a) の「献呈の前の委任」が最初の献呈から測られ、2 つの献呈の間に管理団体に入った献呈者が自動で違反に落ちる（席 2）—— 議題 102 で統合が逆側に書いた向き（献呈者に重い）が、席 2 の場面では罠になる。

**形**: (a) *"is, as to each part of the Work, the time the Dedicator applied it to that part"*（席 2・±0 前後）。(b) 1.12 の文はそのまま、*"This rule does not apply to the time Section 10.2 states."*（内部・+11）。(c) 1.12 の文を外す（−23・T282 の前へ戻す）。

**本文の推し**: **(a)**。理由: 部分ごとの時点は 10.2・2.4 と揃い、席 2 の集管の罠も閉じる。逆側: 議題 102 で統合が懸念した逃げ（後の file の献呈の前に結んだ契約が、その file については「献呈の前の契約」に入る）が開く —— ただしその file はまだ献呈されていなかったので、献呈の前の契約に従うことは逃げでなく、献呈の時の条件どおり（T259 の狙い —— 献呈の後の改定で広げない —— は保たれる）。

**番号（ドシエ・PR 8286）**: 台帳 LH-94（4 回目の新しい行）。

**採否（合議・議題 104・2026-12-09・5 / 0 / 0）**: **採った —— 単位は *material***（+0・*"is, as to any material, the time the Dedicator applied it to that material"*）—— *each part* が file か素材かの割れ（ドシエの反例）を、1.2・10.2 の単位に揃えて閉じた。議題 102 で統合が書いた「物ごとに測る形は採らない」を改めた（決定の行 PR 8295）。前例（採掘）: MPL-2.0・OSET-PL-2.1 §2.2 *"become effective for each Contribution on the date the Contributor first distributes such Contribution"* は時点を寄与ごとに測る —— T282 で挙げた文そのものが単位を物ごとに置くので、この前例から離れない（有利）。逆側: どの前例も物を人（寄与者）と組で測り、単独の献呈者の素材を分けて時点を測る前例は無い。

## 117. T291 —— 1.11 の *"or to the system through which it is submitted"*（議題 100 の T267）（4 回目の法域の読み（議題 92・98・2026-12-08・草案 main ab6af82a・4,998 語・783023ea） 席 2 H3・席 3 M8・席 4 M6・席 1 M5・議題 104・2026-12-08・本文 28）

**隙**: system に示しただけの通知は寄与者の意思表示でなく、組み入れ（独 BGB 305 条 2 項・305c 条 1 項 —— 記憶から）と書面の要件（仏 L131-2・L131-3）を満たさない（席 2）。4 席がそろって語を消すか人へ向ける案。

**形**: (a) *", or to the system through which it is submitted,"* を消す（−9）。(b) 変えない。

**本文の推し**: **(a)**。理由: 議題 100 でドシエが足した句は、自動の提出で「誰に示したか」を決めるためだったが、system に示すだけでは寄与者に向かない —— 4 席の指摘のとおり、語で寄与者の側を弱めていた。自動の提出では、それを動かす人（*the person submitting it*）に示されたかで決まる。逆側: 人が見ない自動の提出は Contribution にならない（受け手に狭い）—— 1.4 の自動の system の You と 1.11 の寄与は別の問い。

**反例を受けた見直し（統合・2026-12-08）と番号（ドシエ・PR 8286 → LH-96）**: 逆側 —— agent だけが出した PR で、人が通知を見ていなければ寄与にならず、議題 100 で T267 が拾いたかった場面が外れる。席 3 の形 *"where an automated system submits it, to the person operating that system"* を採らない理由: 1.4 は自動の system の行使をそれが代わりに動く者に帰し、10.4 は *"by or on behalf of"* の提出を受けるので、system を動かす者は既に *"the person submitting it"* —— 席 3 の形は既存の語と重なる。

**採否（合議・議題 104・2026-12-09・5 / 0 / 0）**: **(a) を採った**（-9）—— 条件: ADOPTING に agent の設定の 1 行（ドシエ・採用の後）。

## 118. T292 —— 2.3 の許諾は *controls* だけを言い、1.7 は *owns … or controls*（4 回目の法域の読み（議題 92・98・2026-12-08・草案 main ab6af82a・4,998 語・783023ea） 席 3 M1・席 4 M1・席 1 M2・議題 104・2026-12-08・本文 28）

**本文の推し**: **変えない（政策で残す・議題 89 の A）**。理由: 許諾は献呈者が許諾できる（control の）請求項に限り、所有するが許諾できない請求項（先に排他的に許諾した請求項）は 2.5(b) の約束が受ける —— 献呈者は持たない権利を与えられず、*owns or* と書くと排他的ライセンシーとの契約に背く許諾を語が装う。約束は 7.2(b) で後の譲受人を縛る（席 3 が「約束は特許と共に移らない」と読んだのは 7.2(b) を見ていない読み —— 節に書く）。逆側: 所有する請求項の受け手は許諾でなく約束だけを持つ（台帳 LH-67 のまま）。

**採否（合議・議題 104・2026-12-09・5 / 0 / 0）**: **変えない**（議題 89 の A）。

## 119. T293 —— 2.5(a) の管理団体への委任（議題 101 の T271）に、委ねた部分を示す約束も徴収の放棄も無い —— 10.1 の例の *No rights … are reserved* が言い過ぎになる（台帳 LH-93・4 回目の法域の読み（議題 92・98・2026-12-08・草案 main ab6af82a・4,998 語・783023ea） 席 3 H3（HIGH）・席 1 M4・席 2 M2・席 4 M5・補い M3・議題 105・2026-12-09・本文 28）

**隙**: 受け手はどの部分に団体の使用料が掛かるかを知れず、例の通知は「何も留保しない」と言う（6 席すべて）。

**形**: (a) 2.5(a) の末の文に CC BY 4.0 の 2(b)(3) の第 1 文の型 —— *"…; but the Dedicator waives, so far as it can, any right to collect royalties from You for the use of the Work, whether directly or through such an organisation"*（+28 前後）。(b) 10.4 と同じ形の示す約束 —— *"The Dedicator will identify, in a form that accompanies the Work, the rights it so assigned or entrusted."*（+18 前後）。(c) 席 3 の *"withdraw … at the earliest time those terms allow"* —— T271 の理由（団体を辞めないことを違反にしない）を裏返すので採らない。

**本文の推し**: **(a)(b)**。前例（採掘・PR 8301 の写し）: CC BY 4.0 の 2(b)(3) *"To the extent possible, the Licensor waives any right to collect royalties from You for the exercise of the Licensed Rights, whether directly or through a collecting society under any voluntary or waivable statutory or compulsory licensing scheme."* —— 承認済みではない（起草の前例・承認の前例でない）。CC0-1.0 には *collect* の語が 0。承認済み 56 本（SPDX の byte）に集管の委任を扱う文は 0（56 本は承認済みの一覧の全部ではない）。逆側: (b) の示す約束に前例は無い（新しさの不利）。(a) は放棄できない強制の徴収を止めない —— 受け手が払う場面は残る（議題 101 の統合の逆側）。示す約束の違反は 10.4 と同じく 8.2 の制限の内。

**採否（合議・議題 105・2026-12-09・5 / 0 / 0）**: **(a1)+(b) を採った**（+51）—— 放棄は直接の徴収だけ（ドシエの反例: 団体を通した徴収の放棄は末文と張り、信託譲渡では空になる）、示す約束は素材と権利・含める時に（10.4 に揃えた）。

## 120. T294 —— 2.3 の *anything derived from it* に定義が無い（台帳 LH-95・4 回目の法域の読み（議題 92・98・2026-12-08・草案 main ab6af82a・4,998 語・783023ea） 席 3 M4・席 1 L7・議題 105・2026-12-09・本文 28）

**本文の推し**: **変えない（政策で残す）**。理由: 定義を置けば範囲が狭まる向きに倒れる（文書が教える方法を新しく書いた実装を「派生」から外す読みを語が作る）—— 9.1 の広い読みと 2.3(b) の *teaches or embodies*（T275 で設計と決めた）が受ける。逆側: 「派生」の範囲は法ごとに割れ、受け手が派生でないと論じられる場面は残る（台帳 LH-54・E6 の隣 —— 統合の言う議題の候補）。

**前例（採掘・2026-12-09・承認済み 56 本の SPDX の byte・cc4fe1ac・道具は再現できる）**: (1) *derived from* の語は 17 本に在り、大半は BSD-3-Clause の *"products derived from this software"* のように定義なしで使う。(2) 派生を定義する文は 10 本で、どれも著作物の側の行為か著作の性質で測る —— Apache-2.0（*"as a whole, an original work of authorship"*）・OSL-3.0・AFL-3.0・NPOSL-3.0 の 1(b)（*"translate, adapt, alter, transform, modify, or arrange the Original Work, thereby creating derivative works"*）・GPL・LGPL・AGPL・Unlicense の 6 本は著作権法に結ぶ。(3) 特許の許諾が作品の外の派生物へ伸びる承認済みの文は OSL-3.0・AFL-3.0・NPOSL-3.0 の 2 条だけ（請求項を *"embodied in the Original Work as furnished by the Licensor"* に絞り、*"the Original Work and Derivative Works"* へ許諾 —— 2.3(a) の *caused by subject matter in the Work* に最も近い型）。(4) 文書が教える方法を新しく書いた実装を派生に入れる文も、独立の実装を名指す文も 0 本。逆側: 56 本は承認済みの全部ではない。

**読み（両側）**: (i) OSL 型の定義を置けば前例は在るが、席 1 の場面（新しく書いた実装）は派生に入らない向きで閉じる —— 受け手に狭い。(ii) 広い定義は前例 0 の新しさ。(iii) 定義なしで 9.1 に任せるのは BSD 型の多数と同じ。**新しく書いた実装は 2.3 が受けるか**: 2.3 は *"practise or transfer the Work, anything derived from it, and any Result"* の許諾で、(a) の因果（Work の中の主題が侵害を引き起こす）を要する。文書が教える方法を新しく書いた実装は、(a) の読みでは Work の主題（方法）が侵害を引き起こすので届くと読める（有利）。逆側: 「Work を実施する」ではなく別の実装を実施しているとして、*practise … the Work* の外と論じられる —— 2.3(b) の *teaches or embodies* は Result の肢で、Work の文書から作った実装には直に掛からない。台帳 LH-95 は「残る（政策・語で閉じない部分）」の候補。

**採否（合議・議題 105・2026-12-09・5 / 0 / 0）**: **変えない**（政策・台帳 LH-95 は「残る」）。

## 121. T295 —— 4.1 の *or as Section 8 states*（台帳 LH-98・4 回目の法域の読み（議題 92・98・2026-12-08・草案 main ab6af82a・4,998 語・783023ea） 内部 L1・議題 105・2026-12-09・本文 28）

**本文の推し**: **変えない**（議題 102 の T279 と同じ —— 議題 90 の T226 の理由）。

**採否（合議・議題 105・2026-12-09・5 / 0 / 0）**: **変えない**（T279）。

## 122. T296 —— 5.4(a) の除外の対象が「行為」で例外が「請求」、2 つ目の *other than* の係り先が割れる（台帳 LH-99・4 回目の法域の読み（議題 92・98・2026-12-08・草案 main ab6af82a・4,998 語・783023ea） 席 4 L2・議題 105・2026-12-09・本文 28）

**形**: プライバシーの肢を括弧で名詞句の直後へ —— *"anything done under rights in a trademark or a name used as an indication of origin (other than a right of privacy, publicity, or personality), other than a claim that rests only on retaining a notice that came with the Work, on omitting attribution, or on nominative reference that Section 6.2 describes;"*（T299 と一緒に）。

**本文の推し**: 採る（効果は同じ・係り先を括弧で決める）。

**採否（合議・議題 105・2026-12-09・5 / 0 / 0）**: **採った**（T299 と合わせて +5）。

## 123. T297 —— 7.2(b) の *is later transferred* が何より後かを言わない（台帳 LH-100・4 回目の法域の読み（議題 92・98・2026-12-08・草案 main ab6af82a・4,998 語・783023ea） 内部 L5・議題 105・2026-12-09・本文 28）

**形**: *"is later transferred"* → *"is, after this Dedication is applied, transferred"*（+4・7.2(a) と揃える）。

**本文の推し**: 採る。逆側: 適用の前の譲受人は縛られない —— 1.6-2 の逆側のまま（語で明らかにしただけ）。*if that person becomes entitled to enforce it* の掛かりは直前の担保の肢 —— 排他的許諾の肢は自前の *if* を持つので割れない。

**採否（合議・議題 105・2026-12-09・5 / 0 / 0）**: **採った**（+4）。

## 124. T298 —— 1.11 の *instead* と 5.4(d)（寄与の契約を求める場が「他の条件に置く」になり、寄与が 1 つも生じない読み）（4 回目の法域の読み（議題 92・98・2026-12-08・草案 main ab6af82a・4,998 語・783023ea） 内部 M6・議題 105・2026-12-09・本文 28）

**形**: 1.11 の末に *"; a term that Section 5.4(d) describes does not by itself put submissions under other terms"*（+15 前後）。

**本文の推し**: 採る。逆側: CLA が寄与を別の許諾（Apache の CLA の型）で受けると明示する場は、*instead* のまま外れる —— 語は 5.4(d) の条件（寄与についての条件）だけを外す。

**採否（合議・議題 105・2026-12-09・5 / 0 / 0）**: **採った**（+12）。

## 125. T299 —— 6.2 の指名的な言及と 5.4(a)（「X の library で作った」と書いた受け手を X が商標で訴える場面を約束が受けない）（4 回目の法域の読み（議題 92・98・2026-12-08・草案 main ab6af82a・4,998 語・783023ea） 内部 M4・議題 105・2026-12-09・本文 28）

**形**: 5.4(a) の例外に *"or on nominative reference that Section 6.2 describes"*（+8 前後・T296 の形に入れた）。

**本文の推し**: 採る。逆側: 献呈者に重い（商標の行使の一部を止める —— T272 と同じ向き）。

**採否（合議・議題 105・2026-12-09・5 / 0 / 0）**: **採った**（T296 と一緒に）—— 逆側: fork の製品名に標章を入れる場合が指名的言及か標章としての使用かは法ごとに割れる（New Kids の型・LH-33 の逆側 —— ドシエ）。

## 126. T300 —— 10.1 の例の通知の *"Section 2.5(d) covenants not to assert some of them"*（議題 100 の T270）が、データ保護まで約束が及ぶと読ませる（4 回目の法域の読み（議題 92・98・2026-12-08・草案 main ab6af82a・4,998 語・783023ea） 席 3 M7・議題 105・2026-12-09・本文 28）

**形**: *"(Section 6, though Section 2.5(d) covenants not to assert some claims of privacy, publicity, or personality)"*（+5 前後）。

**本文の推し**: 採る。逆側: 例の通知が長くなる。

**採否（合議・議題 105・2026-12-09・5 / 0 / 0）**: **採った**（+4）—— ADOPTING と FAQ の例の写しを揃える（ドシエ）。

## 127. T192 の測り直し —— 10.4 ↔ 10.2: 他人の ACD の物を通知ごと渡しただけの人（台帳 LH-2・LH-35・1 冊目 §15・議題 108・2026-12-09・本文 28 —— 議題 105 の採用（PR 8351）の後の草案 main 5,078 語で測った）

**今の文**: 10.4 *"Each person who made and submits a Contribution, and each person on whose authority, the submitter's own included, it is submitted, applies this Dedication to it and becomes a Dedicator as to it, …"* / 10.2 *"Neither passing on or recording another person's notice with the material it applies to, nor mentioning this Dedication, applies it to anything unless done in a way that a reasonable recipient would understand as applying it."*（1 冊目 §15 は 10.2 を議題 94〜95 の前の *"unless done to apply it"* で引いていた —— 今の語はこれ）。

**形**: (a′)（1 冊目 §15 の推し）*"…applies this Dedication to it, other than as Section 10.2 states, …"* —— **採らない**: 議題 104 の T289 で 10.2 に *"Except as to a statement that Section 10.4 describes"* を置いたので、10.4 から 10.2 を指すと 2 本の矢が互いを指す輪になり、寄与の頭に「ACD-1.6, non-commercial only」と書いた場面でどちらが決めるかが語の上で回る（ドシエの先回りの反例・LH-97 で閉じた割れの別の形）。**(a) の語**: *"…applies this Dedication to it, other than to material that the person only passed on with another person's notice of this Dedication, and becomes a Dedicator as to it, …"*（+17）。

**本文の推し**: **(a) の語**（ドシエ・統合と同じ）。逆側: 同じ規則（他人の通知を渡しただけでは適用しない）を 10.2 と 10.4 の 2 か所に別の語で書く費用（Fontana 2014 の型）—— 輪の割れより軽い。手を入れた部分（*passed on* と *made* の境）は事実の問い。

**前例**:
- **渡しただけの人を寄与者にしない型・5 本**: Apache-2.0・ECL-2.0 *"authorized to submit on behalf of the copyright owner"* と、寄与者は *"on behalf of whom a Contribution has been received"*／EPL-1.0・EPL-2.0・CPL-1.0 *"A Contribution 'originates' from a Contributor if it was added to the Program by such Contributor itself or anyone acting on such Contributor's behalf."*。EPL-1.0・CPL-1.0 はさらに *"Contributions do not include additions to the Program which: (i) are separate modules of software distributed in conjunction with the Program under their own license agreement, and (ii) are not derivative works of the Program."* —— T192 の「他人の ACD の物を通知ごと渡した人」に最も近い型。
- **作った・持つ人に結ぶ型・8 本**: MPL-1.1・MPL-2.0（*creates, contributes to the creation of, or owns*）・SPL-1.0・APSL-2.0・Watcom-1.0・RPL-1.5・CDDL-1.0・OSET-PL-2.1（最初の便の 6 本は 2 本が落ちていた —— 採掘の訂正）。
- **写しの TOTAL の行**（PR 8350 `rounds/2026-12-09-approved-licences-contributor-origin-on-behalf-spdx-snapshot.txt`）: B 2（Apache・ECL）・O 3（EPL-1.0・EPL-2.0・CPL）・X 3（寄与から外す文）・C 8（作る・持つ）・D 3（頒布）・A 1（Artistic）。EPL-2.0 の外す文は *"changes or additions to the Program that are not Modified Works"* で、EPL-1.0・CPL-1.0 の「別の module」の形とは違う。
- **渡しただけの人も入りうる型**: Artistic-2.0、CPL・EPL-1.0 の寄与者の定義（ただし Contribution の origin の句で絞られる）。
- 読み（両側）: 推しの (a′) は、EPL・CPL の「別の module は寄与でない」と、Apache の「代わりに出された者が許諾者」の両方に支えられる（有利）。逆側: EPL・CPL の除外は「別の module で、かつ派生物でない」の 2 条件 —— 他人の物に手を入れた部分の扱い（*passed on* と *made* の境）は残る。

**採否（合議・議題 108・2026-12-10・5 / 0 / 0）**: 推しのとおり採った（見直しの後の形・語数は §137）。

## 128. T193 の測り直し —— 2.3(b) の *does not by itself show*（台帳 LH-32・1 冊目 §16・議題 108・2026-12-09・本文 28 —— 議題 105 の採用（PR 8351）の後の草案 main 5,078 語で測った）

**形**: (a) *"A feature is not learned or extracted from the Work merely because the Work was processed, or was the starting point for what was made."*（−3）—— 証拠の評価の形を、範囲の形へ。(b) 献呈者の約束にする（向きが逆になるので採らない）。(c) 変えない。

**本文の推し**: **(a)**（1 冊目 §16 のまま・測りが −3 で変わらない）。

**前例**（写し `rounds/2026-12-09-approved-licences-evidence-scope-and-extent-of-law-spdx-snapshot.txt`・PR 8341 —— §129 と同じ写し）:
- 証拠の評価の型（does not … show / establish / prove / constitute evidence）は 0 本。*evidence* の語は CeCILL-2.1 の 1 本で、評価の文ではない。
- 範囲の文の型（ある事実だけでは許諾の範囲が変わらない）は 8 本: GPL-2.0・LGPL-2.1 *"mere aggregation … does not bring the other work under the scope"*／GPL-3.0・LGPL-3.0・AGPL-3.0 *"Mere interaction … is not conveying"*・*"Inclusion of a covered work in an aggregate does not cause this License to apply …"*／Apache-2.0・ECL-2.0 *"shall not include works that remain separable from, or merely link"*／LPPL-1.3c *"A change in the Current Maintainer does not, of itself, alter the fact that …"*（*of itself* が ACD の *by itself* に最も近い・法的な効果の文）。
- 読み: 推し (a)（範囲・効果の文へ）には承認済みに型が在る。いまの *show* の形は前例 0（有利に動く向き）。逆側: 範囲の文にすると受け手の側の事実（学んだ・抽出した）を本文が定義で決めることになり、強く読まれうる。Piana 氏・Smith 氏の批判が範囲の文の形も退けるかは、この数えでは決まらない。

**採否（合議・議題 108・2026-12-10・5 / 0 / 0）**: 推しのとおり採った（見直しの後の形・語数は §137）。

## 129. T170 の測り直し・T204 の 7.4 —— 法の許す限りの句の形を揃える（台帳 LH-23・LH-50・議題 108・2026-12-09・本文 28 —— 議題 105 の採用（PR 8351）の後の草案 main 5,078 語で測った）

**草案の置き場（script で数えた）**: *TO THE FULLEST EXTENT THE LAW PERMITS* 2（8.1・8.2）・*to the fullest extent the law permits* 2（2.7・7.2）・*to the extent the law permits* 2（10.2・10.4）・*so far as the law permits* 1（7.4）・*So far as the law allows* 1（5.3）・*where the law permits* 1（9.2）・別向きの *So far as the law requires* 1（4.2）。
**前例（採掘・承認済み 56 本・写しの数え PR 8341）**: 句は **22 本・33 か所**（最初の便の「17 本・31 か所」は誤りで、写しの数えで直した —— MPL-2.0 の *maximum extent possible* は法の許す限りの句でない）。1 本の中の形は多くて 2 種類（2 種類なら場所で役を分ける —— GPL 系は保証の否認に *to the extent permitted by applicable law*、責任に *unless required by applicable law*）。全体に掛かる 1 条に寄せる型の承認済みの例は、まだ見ていない。
**(i) 2.7 に寄せる**: 2.7 は *"Each surrender, grant, permission, waiver, consent, authorisation, withdrawal, disclaimer, and covenant … to the fullest extent the law permits"* と言うが、7.2 の「縛る」・7.4 の「頼る」・10.2 と 10.4 の「署名として採る」・5.3 の禁反言はこの列の語に入らない —— 寄せるには 2.7 の列を広げる要があり、各所の句を消すと 2.7 まで戻る読みの費用が生じる（採掘の逆側）。
**(ii) 各所に置いたまま形を揃える（推し）**: 5.3 *So far as the law allows* → *To the fullest extent the law permits*（+2）・7.4 *so far as the law permits* → *to the fullest extent the law permits*（+2・T204 の 7.4 をここへ寄せる）・10.2 と 10.4 *to the extent the law permits* → *to the fullest extent the law permits*（各 +1）—— 計 +6。9.2 の *where the law permits* は役が違う（改訂が許される所かの条件）ので残す。8.1・8.2 の大文字は目立たせる要（UCTA・UCC の型）で残す。結果: 同じ機能の句は 1 つの形（*to the fullest extent the law permits*・大文字を含めて 6 か所）と、別の役の 2 つ（9.2・4.2）—— 前例の「1〜2 種類」の型。逆側: *allows* と *permits*、*fullest* の有無の差に意図があった所が均される —— 5.3 の禁反言は「法が許す」でなく「法が認める」と読む余地があったが、効果は同じ向き。
**逆側の 1 行（統合・2026-12-09）**: 10.2 と 10.4 の「署名として採る」に *fullest* を付けると、強行の方式の法（署名・書面の要件）と張る強さが 1 段上がって読まれうる —— 「法が許す最大限まで署名とみなす」と読まれ、方式を回避する意図と見られる向き。効果は同じ（法が許さない所では署名にならない）。
**機械層に見てほしい点（統合）**: (1) 468r の STATE_EXEMPT_468R は句の語で免除している（4.2・105 の 2.5(a)）—— 7.4・5.3・10.2・10.4 の語を変えると免除の行き先が変わるか新しく当たるか。(2) 7.4 の *as intended beneficiaries, so far as the law permits* が guard か anchor の句か。
**揃えない 1 つ（機械層・統合・2026-12-09）**: (ii) を採ると、*so far as the law* の形は 4.2 の *So far as the law requires acceptance* だけが残る。4.2 は「法が受諾を求める限り」という条件（受諾が要るかどうか）で、効果の限度（どこまで効くか）ではないので揃えない。読み手が「なぜ 4.2 だけ違う」と問いうる —— 答えは役の違い（条件か限度か）。
**採る PR で機械層が直すもの**: STATE_EXEMPT_468R の 5.3・7.4 の 2 行を消す（*to the fullest extent the law permits* は 7.2・8.1・8.2 で今も緑）／archive4 の 468l の mutation の find（5.3 の文・草案 325〜326 行）を (ii) の触らない条の折り返しへ切り直す（Check 362）。採る日は「載せる・作業中」を先に。

**測り（105 の採用の後）**: (ii) は計 +4（5.3・7.4・10.2・10.4）。T204 の (a)（7.4）はここに寄せた —— T204 の (b)（10.4 の *submitter's own*）は採らない（1 冊目 §27 の推しのまま）。

**本文の推し**: **(ii)**。

**採否（合議・議題 108・2026-12-10・5 / 0 / 0）**: 推しのとおり採った（見直しの後の形・語数は §137）。

## 130. T307 —— 定義語と同じ綴りの小文字（台帳 LH-49・議題 108・2026-12-09・本文 28 —— 議題 105 の採用（PR 8351）の後の草案 main 5,078 語で測った）

**草案の小文字（script で数えた）**: *work* ×6・*works* ×1・*reservation* ×1 —— 2.6 *"no other work of the Dedicator"*・6.3 *"associated with a work"*・10.1 の例の通知の *this work* ×4・2.2 *"derivative and collective works"*・1.10 *"a reservation under Article 4(3)"*。

**形**: 2.6 だけを *"no other material of the Dedicator"* へ（±0）—— 定義語の Work（1.2 —— 献呈者が当てた素材）と紛れる 1 か所。ほかは残す: 6.3 は一般の意味（どの作品でも）、2.2 は法の語（derivative works）、例の通知は通知の読み手の語、1.10 は指令の語（Article 4(3) の留保）を Reservation の定義の中で名指す。

**本文の推し**: 採る（2.6 だけ）。残す 6 か所は逐条に 1 行ずつ。逆側: 2.6 の *material* は、Work でない献呈者の素材（5.5(a) の語）と同じ語になる —— 2.6 の限りは「Work に含まれた部分を除いて、ほかに及ばない」で、5.5(a) と向きが揃う。

**後記（議題 109・2026-12-10・5 / 0 / 0）**: 5.4(a) の *name*（出所の表示としての名・人格の権利は括弧で約束の内）と 6.2 の *personal name*（与えない）は役が違うので揃えない —— 逐条の 5.4・6.2 に「名の 2 つの型」を 1 行ずつ（採用の PR で）。

**採否（合議・議題 108・2026-12-10・5 / 0 / 0）**: 推しのとおり採った（見直しの後の形・語数は §137）。

## 131. T301 —— 9.2 の切り離しの単位（台帳 LH-13・1 回目の席 2・2 回目の席 1・議題 108・2026-12-09・本文 28 —— 議題 105 の採用（PR 8351）の後の草案 main 5,078 語で測った）
**文**: 9.2 *"A provision held invalid or unenforceable in a jurisdiction is to be reformed there …. If it cannot be reformed, it is to be treated as severed there only …"*
**隙**: *provision* が条か文か句かを言わず、無効の句が条ごと落ちる読み（BGB 306 条 2 項 —— 無効の条を法律の規定で置き換える）。
**形**: *"A provision"* → *"A Section, or any part of one,"*（+4）。
**本文の推し**: 採る。逆側: 単位を細かくすると、残った部分が元の目的と違う働きをする読み —— *"while preserving its purpose"* が受ける。

**反例を受けた見直し（ドシエ・2026-12-10）**: *"A Section, or any part of one"* だと 1 語（*not*）だけを切り離す読みが立ち、切り離しの第 2 文に目的の限りが掛からない —— **直した形** *"A Section, or any part of one that can stand alone,"*（+9）。

**前例（採掘・承認済み 56 本・写しは PR 8362 の後）**: 切り離しの文は 19 本。*provision* を単位にするのが 17 本（うち APSL-2.0・Watcom-1.0 は *"any provision of this License, or portion thereof"*）。GPL-2.0・LGPL-2.1 の *"If any portion of this section is held invalid … the balance of the section is intended to apply"* が最も近い。16 本は *"reformed only to the extent necessary"* の型（EUPL-1.2 の *"Such provision will be construed or reformed so as necessary…"* を含む —— 採掘の最初の便は 15 本で、この文を落としていた）。一部を単位にするのは 4 本 —— 前例は在る（有利）。逆側: 多数は *provision* のまま。

**採否（合議・議題 108・2026-12-10・5 / 0 / 0）**: 推しのとおり採った（見直しの後の形・語数は §137）。

## 132. T302 —— 1.11 の *the Work* が寄与者にとって何か（台帳 LH-20・1 回目・議題 108・2026-12-09・本文 28 —— 議題 105 の採用（PR 8351）の後の草案 main 5,078 語で測った）
**文**: 1.11 *"submitted … for inclusion in the Work, to a Dedicator, repository, or forum, in each case one that offers the Work"*
**隙**: 1.2・1.3 で Work は各献呈者の素材なので、寄与者から見たプロジェクトは寄与者の「the Work」でない。
**形**: *"for inclusion in the Work of a Dedicator, to that Dedicator or to a repository or forum that offers that Work, to the public …"*（+3 前後・形は測る）。
**本文の推し**: 採る。逆側: 献呈者が複数いるプロジェクトで、どの献呈者の Work かを提出者が知らない —— 通知の場が名指す Work で足りる。

**反例を受けた見直し（ドシエ・2026-12-10）**: LICENSE の file だけを置いた新しい repository への最初の寄与は、まだ献呈者の Work が無いので Contribution にならない —— **直した形** *"for inclusion in the Work of a Dedicator or in material offered with a notice of this Dedication, to a Dedicator, repository, or forum that offers that Work or material"*（+11）。

**採否（合議・議題 108・2026-12-10・5 / 0 / 0）**: 推しのとおり採った（見直しの後の形・語数は §137）。

## 133. T303 —— 5.5(a) が献呈者自身の Result の条件を 2.2・2.4・2.5(a) からも守るか（台帳 LH-29・1 回目・他の AI PR 8160・議題 108・2026-12-09・本文 28 —— 議題 105 の採用（PR 8351）の後の草案 main 5,078 語で測った）
**文**: 5.5 *"Sections 2.5(d), 5.1, and 5.2 do not reach: (a) the Dedicator's rights in material, other than the Work, that the Dedicator makes or makes available, including a Result"*
**隙**: 5.5 は 2.5(d)・5.1・5.2 だけを外すので、2.2・2.4・2.5(a) が献呈者のモデルの権利を許諾・約束に入れる読み。
**読み**: 2.2 と 2.5(a) は Covered Rights（1.5 —— Work の中の権利）だけを扱い、Result の中の献呈者の別の権利は Covered Rights でない —— 2 条は Result の権利に届かない。ただし語で言っていない。
**形**: 5.6 の末に *"Section 2 reaches such material only as to a copy of the Work it contains."*（+12）。
**本文の推し**: 採る（効果は同じ・語で言う）。逆側: 2.3 の特許の許諾は Result の実施に届く（*practise … any Result*）—— この文は 2.3 を狭めない形にする要がある（「Section 2」を「Sections 2.1, 2.2, and 2.5(a)」に —— 測る）。

**反例を受けた見直し（ドシエ・2026-12-10）**: 本文の「Sections 2.1, 2.2, and 2.5(a) … only as to a copy of the Work」は、2.2 の *any adaptation* と、写しでない形で Work の表現を具えた Result（翻案・学習で具えたもの）を外す —— **直した形**（ドシエ）*"Section 2 grants, surrenders, or covenants nothing as to a right in such material other than a Covered Right."*（T305 と合わせて +40）—— 権利の種類で言うので、Result に入った Work の表現は Covered Right の側に残り、2.3 の特許の許諾（Covered Right でない）も狭めない。

**採否（合議・議題 108・2026-12-10・5 / 0 / 0）**: 推しのとおり採った（見直しの後の形・語数は §137）。

## 134. T304 —— 6.1 の「献呈者以外の者の権利に影響しない」と、本文の文の上の許し（10.3・10.5）（台帳 LH-39・議題 108・2026-12-09・本文 28 —— 議題 105 の採用（PR 8351）の後の草案 main 5,078 語で測った）
**文**: 6.1 *"This Dedication affects no right held by a person other than the Dedicator, except as Sections 2.5(d) and 7.2 state"* / 10.3 *"without permission from or notice to the authors of this Dedication"* / 10.5 *"Anyone may copy and distribute this text verbatim."*
**隙**: 10.3・10.5 は本文の作者と Steward（献呈者以外の者）の文の上の権利について許しを与えるので、6.1 の語では効かない読み。
**形**: 6.1 の例外を *"except as Sections 2.5(d), 7.2, 10.3, and 10.5 state"*（+3）。
**本文の推し**: 採る。逆側: 本文の作者が献呈者でないとき、その許しは本文の作者の申込み —— 10.5 の許しは本文が自分で言う（10.7 と同じ層）。

**前例**:
- 承認済み 8 本（GPL-2.0・GPL-3.0・LGPL-2.1・LGPL-3.0・AGPL-3.0・Artistic-2.0・OLDAP-2.8・LPPL-1.3c）が文書の写しを許す文を持つ（*"Everyone is permitted to copy and distribute verbatim copies of this license document"* の型 —— ACD の 10.5 と同じ型）。7 本は冒頭（本文の 0〜1% の位置・著作権表示の直後）、OLDAP-2.8 だけ末尾（98% の位置・*"Permission to copy and distribute verbatim copies of this document is granted."*）。LPPL-1.3c は *"Everyone is allowed to distribute verbatim copies of this license document, but modification of it is not allowed"*（copy の語が無い）。どれも条項の中ではない。
- 逆側: 6.1（他人の権利に影響しない）との関係を書く例は無い —— T304 の 6.1 の例外に 10.3・10.5 を足す形は新しさの不利。

**反例を受けた見直し（ドシエ・2026-12-10）**: 6.1 の例外に 10.3・10.5 を並べると、献呈者の献呈が本文の作者・Steward の権利に影響する形になり、層が混ざる —— **直した形**: 6.1 は変えず、10.7 の末に *"Section 6.1 does not limit the permissions in Sections 10.3 and 10.5, which the authors of this text give."*（+19）。

**採否（合議・議題 108・2026-12-10・5 / 0 / 0）**: 推しのとおり採った（見直しの後の形・語数は §137）。

## 135. T305 —— 5.6 の Work を含む素材が、更新を続けるデータベースとして自分の sui generis の権利を持つ（台帳 LH-46・1 回目の席 3・議題 108・2026-12-09・本文 28 —— 議題 105 の採用（PR 8351）の後の草案 main 5,078 語で測った）
**文**: 5.6 *"A copy of any part of the Work contained in that material remains the Work, and nothing in Section 5.5 lets the terms or measures it names restrict what may be done with that copy."*
**隙**: 中身が Work でも、データベースの権利（指令 96/9 の 7 条・10 条 3 項 —— 記憶から）で抽出・再利用を止められる。
**形**: 5.6 の末に席 3 の *"The Dedicator will not assert a right in that material against the extraction or re-utilisation of what is the Work."*（+17）。
**本文の推し**: 採る。逆側: 献呈者のデータベースの構造・選択（Work でない部分）への権利は残る —— 語は Work である中身だけ。

**前例**:
- 承認済み 56 本で前例 0（*sui generis* 0・*96/9* 0・*database* は PostgreSQL の製品名の 1 つだけ）。56 本は全部ではない。
- 起草の前例（承認済みでない）: CC0-1.0 1(vi) *"database rights (such as those arising under Directive 96/9/EC …)"* / CC BY 4.0 1(j) の定義と §4 *"Section 2(a)(1) grants You the right to extract, reuse, reproduce, and Share all or a substantial portion of the contents of the database"*・(b) *"the database in which You have Sui Generis Database Rights (but not its individual contents) is Adapted Material"* —— LH-46 の場面に語でじかに当たるのは CC BY 4.0 §4。逆側: どちらも承認済みでない（新しさの不利）。

**採否（合議・議題 108・2026-12-10・5 / 0 / 0）**: 推しのとおり採った（見直しの後の形・語数は §137）。

## 136. T306 —— 2.1 の放棄が移転（*transmisión*）と読まれる（台帳 LH-102・補いの席・議題 108・2026-12-09・本文 28 —— 議題 105 の採用（PR 8351）の後の草案 main 5,078 語で測った）
**隙**: メキシコ LFDA 30 条（有償・期限つき）・33 条の移転の規律が、放棄を移転と読むと当たる（写しの逐語つき・補いの席）。
**形**: 2.1 の第 1 文の後に補いの席の *"The surrender transfers no right to any person."*（+7）。
**本文の推し**: 採る（一部だけ閉じる）。逆側: 法が放棄を認めない所で 2.2 の許諾に落ちると、許諾は移転の規律（書面・期限）に当たりうる —— 語で閉じない（L4・LH-11 の隣）。

**前例（採掘）**: 放棄が誰にも権利を移さないと言う承認済みの文は 0 本、CC0 にも無い —— 新しさの不利。逆側の読み: 文の無い 56 本でも放棄・許諾が移転と読まれた記録は見ていない（採掘の数えは文の在る無しで、読まれ方は数えていない）。

**採否（合議・議題 108・2026-12-10・5 / 0 / 0）**: 推しのとおり採った（見直しの後の形・語数は §137）。

## 137. 議題 108 の束（議題 108・2026-12-09・本文 28 —— 議題 105 の採用（PR 8351）の後の草案 main 5,078 語で測った）

| T | 条 | 語の差 | 台帳 | 本文の推し |
| :-- | :-- | :-- | :-- | :-- |
| T192 | 10.4 | +17 | LH-2・35 | (a) の語 |
| T193 | 2.3(b) | −3 | LH-32 | (a) |
| T170 (ii)・T204 | 5.3・7.4・10.2・10.4 | +4 | LH-23・50 | (ii) |
| T307 | 2.6 | ±0 | LH-49 | 2.6 だけ |
| T301 | 9.2 | +5 | LH-13 | 採る |
| T302 | 1.11 | +2 | LH-20 | 採る |
| T303・T305 | 5.6 | +39 | LH-29・46 | 採る |
| T304 | 6.1 | +2 | LH-39 | 採る |
| T306 | 2.1 | +8 | LH-102 | 採る（一部だけ閉じる） |

計 **+74 → 5,152 語**（5,078 から・80 桁の外 0）。台帳の本文の種 14 行のうち 12 行をこの束が受け、LH-25（同じ事柄の組）・LH-17（準拠法）は統合の束 4（政策）。**5 回目の前に閉じきる行と「残る」へ移す行**: 語で閉じる見込み —— LH-2・35・32・23・50・49・13・20・29・39・46（11）／一部だけ閉じて残る —— LH-102（移転の規律の層は L4）・LH-46 の法の層（指令の権利そのもの）は「残る（語で閉じない）」の部分を持つ。突き合わせ（ドシエ）が権威。

**見直しの後の束（2026-12-10）**: T301 +9・T302 +11・T303+T305 +40・T304 +19（10.7 へ）に替わり、**計 +105 → 5,183 語**（前の +74 から +31・80 桁の外 0）。4.2 の T265（申込みは失効しない）の逆側に、ケベック民法 1392 条（申込者の死亡・破産で申込みが失効 —— 別の AI の PR 8361 の写し）を米 Restatement §48 と並べる —— 語で外せるかは読んだ条では答えが出ない（採用の後の逐条 4.2 の行に）。

**採否（合議・議題 108・2026-12-10・5 / 0 / 0）**: 推しのとおり採った（見直しの後の形・語数は §137）。

## 138. T308 —— 5.6 の不主張の約束（T305）を 8.2(c) の「責任を制限しない」の列と 7.4 の受益者の列へ（議題 108・2026-12-10・本文 28 —— 採用の予行で Check 468ab が名指した）

**隙**: T305 の *"The Dedicator will not assert a right in that material against the extraction or re-utilisation of what is the Work"* は 2.5・5.1〜5.3 と同じ型の不主張の約束なのに、8.2(c) と 7.4 の列に入らない —— その約束だけ違反の責任が制限され、受益者が頼れない読み。

**形**: 8.2(c) *"in breach of Section 2.5, 5.1, 5.2, 5.3, or 5.6"*（+1）・7.4 *"Sections 2.5, 3.1, 5.1, 5.2, 5.3, 5.6, 7.5, and 7.6"*（+1）。

**採否（議題 108 の中身として・2026-12-10・統合・ドシエ・採掘・本文が賛成）**: 採った（+2）。同じ型の約束を同じ扱いに（議題 90 の T207・T208 と同じ線）。**前例（採掘）**: ライセンサー自身の不主張・不行使の約束は承認済み 56 本に 2 本 —— CECILL-2.1 *"the Licensor undertakes not to enforce the rights granted by these patents against successive Licensees"*（特許）と EUPL-1.2 *"the Licensor waives his right to exercise his moral right to the extent allowed by law"*（人格権）。頒布する者が回避を禁じる法的な力を放棄する文も 4 本（GPL-3.0・LGPL-3.0・AGPL-3.0・CAL-1.0）。それを責任の制限の外に名指す型は 0。CECILL-2.1 8.2 *"The Licensor's liability is limited to the commitments made under this Agreement"* は読みが 2 つ（(i) 約束の違反の責任は残す / (ii) 責任の範囲を約束に限るだけで違反については言わない）で、文はどちらとも決めない。写し `rounds/2026-12-10-approved-licences-licensor-non-assertion-recount-spdx-snapshot.txt`（PR 8389）。〔2026-12-10 訂正（統合）: 初めは「不主張の約束は 56 本に 0」と書いた —— 語の型 3 つだけの数え〕CC BY 4.0（承認済みでない）は 2(b)(1) の不主張を §5 の制限から外さない逆の向き —— 足すかは内部の一貫性で決まる。逆側: 献呈者に重い・新しい型の面が広がる。逐条: 7.4 に入ると 5.6 の受け手に向いた文も受益の対象になる（ドシエ）。

## 139. T309 —— 2.5(a) の示す約束に救済の置き場が無く、献呈の時に在った素材を拾わない（A1・内部 L15・席 1 #6・席 2 M6・席 3 M7）（台帳 LH-103・MEDIUM・5 回目の法域の読み（議題 92・98・2026-12-10・草案 main 176bc8f2・5,188 語・eeae1d8b）・議題 111 の材料・本文 28）

**文**: 2.5(a) *"…and will identify, in a form that accompanies the Work, the material and the rights it so assigned or entrusted, when it includes that material in the Work"*

**隙**: (i) 時 —— *when it includes* は献呈の時に既に Work に在った素材を拾わない。(ii) 救済 —— 7.6・10.4 と違い「8.2 に服し、8.2 は履行の命令を制限しない」が無い。4 席は 8.2(c) の列に入れよと言う。

**形**: (a) 時を *"when it applies this Dedication to, or includes in the Work, that material"*（+6 前後）＋ 10.4 の型の文 *"That undertaking is subject to Section 8.2, which does not limit an order to perform it."*（+14）。(b) (a) の時の直し＋ 8.2(c) に *"or for failing to identify material as Section 2.5(a) requires"*（+10）。
- **(a) の語（10.4・7.6 と byte で揃える・機械層の 468ah の order の型）**: 2.5(a) の末を *"…, and will identify, in a form that accompanies the Work, the material and the rights it so assigned or entrusted, when it applies this Dedication to, or includes in the Work, that material. That undertaking is subject to Section 8.2, which does not limit an order to perform it;"* —— *is subject to Section 8.2, which does not limit an order to perform it* は 10.4 *"That undertaking binds that Dedicator, is subject to Section 8.2, which does not limit an order to perform it, and imposes nothing upon anyone else."*・7.6 *"That covenant is subject to Section 8.2, which does not limit an order to perform it, and …"* と同じ byte。468ah（いまの main で gap 1 = §2.5 *will identify*）が 0 になる。主語は 10.4 と同じ *That undertaking*（2.5 柱書の *covenants* と分ける —— 示すのは不主張の約束でなく行為の約束）。
- **468ah の試作の当たり（機械層・2026-12-10）: gap 1 → 0**（order 2 → 3 = §2.5・§7.6・§10.4・act 1 = §7.5・subject 0）。468ah は約束の後から、その肢の終わり（「; (b) 」の型）か条の終わりまでで読む —— A1 の文は (a) の約束だけを order に入れ、(b) 以下に肯定の約束が足されれば gap のまま残る（doctest）。468ah の PR は PR 8388 の後。
- **ドシエの突き合わせ（LH-103）が足した 2 点**: (i) 10.4 の *"so that a person or an automated system can determine what this Dedication does not cover"* に当たる語が無い → (a) に *"so that a person or an automated system can determine them"*（+9 前後）を足す。(ii) 7.4 の *the covenants in Sections 2.5* にこの約束が入るか割れる（10.4 は *the undertaking in Section 10.4* と別に名指す）→ 7.4 の *"and the undertaking in Section 10.4"* を *"and the undertakings in Sections 2.5(a) and 10.4"*（+2）。逆側: 7.4 に名指すと受益者が履行を求められる —— 10.4 と同じ扱いで、損害は 8.2 の制限の内のまま。

**本文の推し**: **(a)**。理由: 10.4 の示す約束（同じ型 —— 除外の素材を示す）と 7.6 は議題 95・100 で「8.2 の制限の内・履行の命令は制限しない」に揃えた。2.5(a) だけ 8.2(c) に入れると、同じ型の約束が 2 つの扱いに割れる（T308 の逆 —— T308 は不主張の約束を不主張の約束と揃えた）。

**逆側**: (a) は損害が 8.2 の制限の内 —— 示さなかったために受け手が団体に払った分は取り戻せない読み（4 席の言う隙が半分残る）。(b) は献呈者に重く、10.4 との扱いが割れる。
- 席 1・3 の「献呈の前の排他的許諾・担保権も示す対象に」: 別の型（集管でない先の許諾）—— 7.2(b) の時点の政策（議題 105 の T297）と台帳の「残る」の行に寄る。採るなら別の T。

**採否（合議・議題 111・2026-12-10・5 / 0 / 0）**: 採った（見直しの後の形・語数は CHANGELIST の主表）。

## 140. T310 —— 2.1 が委ねただけの権利を使用料ごと放棄し、2.5(a) は団体が徴収を続ける前提 —— どちらが勝つかを言わない（A2・内部 H1）（台帳 LH-93・LH-92 の当て直し —— 閉じた根拠 2.7 で立つ・新しい行でない・5 回目の法域の読み（議題 92・98・2026-12-10・草案 main 176bc8f2・5,188 語・eeae1d8b）・議題 111 の材料・本文 28）

**文**: 2.1 *"The surrender and the waiver include any right … to compensation, remuneration, levy, or royalty."* / 2.5(a) *"does not require the Dedicator to withdraw a right from … a collective management organisation to which the Dedicator assigned or entrusted it … but the Dedicator waives, so far as it can, any right to collect royalties directly from You"*

**隙**: 譲渡した権利は献呈者が持たないので Covered Rights の外（1.6 の *holds or may come to hold* —— 戻った時に放棄される）。割れるのは **委ねた（entrusted）だけの権利**: 献呈者が持つので 2.1 が放棄し、2.5(a) は団体の管理の続きを前提にする。

**形**: (a) 2.1 の第 4 文の末に *", other than a right entrusted to a collective management organisation while Section 2.5(a) applies to it"*（+14 前後・内部の案）。(b) 2.1 が勝つ —— 2.5(a) の *directly from You* を *from You, directly or through that organisation* に（議題 105 でドシエの反例で外した形 —— 末文と張り、信託譲渡では空）。

**本文の推し**（ドシエの突き合わせの後に改めた）: **試作を出さない** —— 台帳では LH-93・LH-92 の閉じた根拠（2.7）で立つ当て直しで、新しい行でない。(a) は 2.1 の放棄を狭める（受け手に狭い）ので、閉じた根拠で足りるなら足さない方が広い。合議で「語をさらに足す」となれば (a)。（前の推しは (a) —— 議題 101・105 の政策と揃える向き）

**逆側**: (a) は受け手に狭い —— 委ねた権利は委任が続く間、放棄の外で、2.1 の「公有に置く」が部分で外れる（示す約束 T293 (b) が受け手に知らせる）。逆に (a) の *while* は委任が終われば放棄に入る —— 時の割れは無いか（委任の終わりの後に生じた使用料の権利は放棄に入る・前に生じたものは？ —— 第 4 文の *whether it arose before or after* と掛け合わせて読む）。

**採否（合議・議題 111・2026-12-10・5 / 0 / 0）**: 変えない（政策で残す）。

## 141. T311 —— 5.6 の第 3 文が、素材に含まれた Work の写しの人格権まで外す（A3・内部 M7）（台帳 LH-104・MEDIUM・5 回目の法域の読み（議題 92・98・2026-12-10・草案 main 176bc8f2・5,188 語・eeae1d8b）・議題 111 の材料・本文 28）

**文**: 5.6 *"Section 2 grants, surrenders, or covenants nothing as to a right in such material other than a Covered Right or a Patent Claim."*

**隙**: Moral Rights は Covered Rights の外（1.6）なので、製品に埋め込んだ Work の写しの人格権について 2.5(c)・2.6 が届かない読み。

**形**: (a) *"other than a Covered Right, a Moral Right in the Work, or a Patent Claim"*（+6）。(b) 内部の案 *", or a right in a copy of the Work that such material contains"*（+12）—— *a right in a copy* は Covered Rights 以外の権（データ保護・商標）まで拾いうる。

**本文の推し**（ドシエの突き合わせの後に改めた —— **この行の (b′) は後に捨てた。最終の推しは下の見直しの (b)**）: **(b′)** *"other than a Covered Right, a Patent Claim, or a right as to a copy of the Work that such material contains"*（+11 前後）—— LH-104 は人格権（2.5(c)・2.6）に加えて **2.5(d) の請求**（privacy などで Covered Right でも Patent Claim でもない）も写しについて外れると読む。(a) の *a Moral Right in the Work* は 2.5(d) を拾わない。前に (b) を「広すぎ」としたが、A3 の検証と同じ理由（5.6 の第 3 文は除外の例外で、2 が言う所を戻すだけで足さない —— 2.5(d) は自分の語 *treats a use … as wrongful* で限られ、商標・データ保護の権を 2 が与えることにはならない）で、広い語でもどの読みでも同じ効果。
- （前の推しは (a) —— 2.5(c)・2.6 の目的語 *Moral Rights in the Work* と同じ語）
- **統合の懸念（2026-12-10）と、改めた推し (c″)**: (b′) の *as to* は広い —— 献呈者が製品の素材に持つ権利のうち写しに「関わる」もの（回避を禁じる権利・製品のデータベースの権・編集物の著作権の写しに当たる部分）も *a right as to a copy* と読め、2.1・2.5 がそれらに及ぶ —— **A4 の (a)(b)（採らなかった）を裏口から入れる読み**。
  - **(c″) *"other than a right in the Work, a Covered Right, or a Patent Claim"*（+5）を推す**。5.5(a) の *"the Dedicator's rights in material, other than the Work"* の補集合（Work の上の権利）と同じ線で、5.5 と 5.6 が同じ集合を言う。5.6 の第 2 文 *"A copy … contained in that material remains the Work"* があるので、埋め込んだ写しの人格権は *a right in the Work* に入る。回避を禁じる権利は手段に付く権で Work の上の権利でない（5.5(b) が手段を別に扱う）、製品のデータベースの権と編集物の著作権は素材（データベース・選択と配列）の上の権 —— どれも *in the Work* に入らず、A4 と張らない。データベースの中の Work の抽出は T305 の不主張の約束が別に受ける。
  - **2.5(d) の請求（LH-104 がドシエの足した点）**: privacy などの請求は「Work の上の権利」とも「素材の上の権利」とも厳密には言えない —— 5.6 の第 3 文の *a right in such material* に入らないと読めば最初から外れず、入ると読めば同じ理由（写しは Work のまま）で *a right in the Work* にも入る。**どの読みでも同じ効果**。
  - (i) 内部の元の案 *"a right in a copy of the Work that such material contains"*（*in*）も A4 と張らない（回避の権・データベースの権は写しの上の権でない）。前に「広すぎ」とした理由（データ保護・商標の権を拾う）は、除外の例外が 2 の言う所を戻すだけなので当たらなかった。(c″) を推すのは、5.5(a) の語の線と揃い（*the Work* —— 第 2 文で写しは Work）、語数が少ないから。
  - **機械層の測り（2026-12-10）**: +5 語・重複 +0（99 → 99・族 42）・候補の欄 0・許可の声 0・新しい全称 0・guard の消え 0・468u の消え 0・例外の輪 0・468ab の k 0・468ah は 2.5 の 1 件のまま（A3 と無関係）・80 桁は採る PR の折り返しで 0。**再開の候補 1: LH-29** —— 閉じた根拠の引用（T303 の 5.6 第 3 文）が新しい語で消える → 採る PR でドシエが根拠の引用を新しい文へ移す。
  - **定義の外の「権利」まで戻すか（統合の問い・2026-12-10）**: *right in the Work* の形は草案に 1.6 の定義の 1 か所だけで、5.6 の *a right in the Work* は 1.6 の外の権利（献呈者が持たない・他人の権利）を指すと読める。**効果は広がらない —— どの読みでも同じ効果**: 除外の例外なので、他人の権利を戻しても、2 がその権利について言う所だけが戻る —— 2.5(c) は誰の人格権でも献呈者が主張・授権・助力しない約束（他人の権利そのものに触れない）、2.5(d) は末文 *"reaches only a claim that the Dedicator holds or controls, or that another person holds through the Dedicator"* で自分で限る。6.1 は *"affects no right held by a person other than the Dedicator, except as Sections 2.5(d) and 7.2 state"* —— 他人の権利への効果は 6.1 の例外の所だけで、5.6 が戻す語はそれを足さない（統合の見立てに同意）。
  - **ドシエの反例（LH-104・2026-12-10）と、改めた形 (c‴)**: 2.5(d) の請求（privacy・publicity・personality）は権利の目的が人で、*a right in the Work* に入ると言い切れない（人格権とは違う —— 統合の見立て）。「素材の上の権利」と読むと (c″) の除外に入ったまま戻らない。選べる形は (a) 第 3 文の末に *"; this does not limit Section 2 as to a copy of the Work that such material contains"*（+15 前後・ドシエ）と (b) (c″) の列に *"or a claim that Section 2.5(d) describes"*（+7 前後）。**本文の推しは (b)** —— *"other than a right in the Work, a Covered Right, a Patent Claim, or a claim that Section 2.5(d) describes"*。**機械層の測り（2026-12-10）: (b) +10・重複 +2・新しい句の重なり 0・例外の辺 5.6 → 2.5 が 1 本増えるが輪 0**（(c″) +5・重複 +0、(a) ドシエ +22・重複 +3 —— (a) の回避の権の向きは、5.2 が Section 5 で (a) が戻すのは Section 2 だけなので掛からない）。3 形とも再開の候補は LH-29。統合は (b) で進めてよいと見る。理由: (1) 2.5(d) の自分の限り（*treats a use of the Work … as wrongful*・末文の *holds or controls, or … holds through the Dedicator*）がそのまま掛かり、新しい範囲の語を作らない。(2) (a) は *as to a copy* —— A3 で捨てた語を使い、「第 3 文を制限しない」の向きでも、写しに「関わる」素材の権の請求まで 2 の外に出さない読みを足す。(3) 語が少ない。
    - (b) の逆向きの読み: データベースの権に基づく請求が Work の抽出を違法と扱うなら「2.5(d) が述べる請求」と読め、5.6 の除外の外に出る —— ただし 5.5(a) が *"Sections 2.5(d), 5.1, and 5.2 do not reach: (a) the Dedicator's rights in material, other than the Work"* と別に外し、抽出と再利用は T305 の不主張の約束が受けるので効果は同じ。回避の禁止の請求は、Work の使用でなく回避を違法と扱う請求で、仮に 2.5(d) の請求と読んでも 5.5(b) *"the terms or measures that the Dedicator applies to that material"* が手段を別に外す —— A4 と張らない。特別法の 5.6 の例外が一般の 5.5 に勝つと論じる読みには、5.5 の方が手段・素材の権を名指す特別の文だと答えられる（どちらも名指しの文で、5.6 は「除外しない」と言うだけで「届く」と言わない）。
  - 逆向きの読み: *a right in the Work* と *a Covered Right* を並べると、1.6 の *"every right in the Work that the Dedicator holds"* と重なる冗長（surplusage）の読み —— 並べた *a right in the Work* は献呈者のものに限らず人格権も含む広い語と読ませる向きで、効果は (b′) の人格権・2.5(d) の部分と同じ。
- **誰の人格権か（統合の検証・2026-12-10）**: 定義 1.5 の Moral Rights は *"the rights of an author or performer …"* で献呈者に限らない。2.6 は *"all the Dedicator's Moral Rights in the Work"*（献呈者のもの）、2.5(c) は *"any Moral Rights in the Work"*（誰のものでも・T177）。5.6 の第 3 文は「2 は … 以外について何も与えない」という**除外の例外**なので、*a Moral Right in the Work* を献呈者でない著作者の人格権まで含むと読んでも、献呈者のものに限ると読んでも、**5.6 は 2 が言う所を戻すだけで足さない** —— 献呈者でない著作者の人格権には 2.5(c) の約束（主張・助力しない）だけが届き、2.6 の放棄・同意は届かない（2 の今の範囲のまま）。どの読みでも同じ効果。*the Dedicator's* を付けると 2.5(c) の約束が埋め込んだ写しに届かなくなる（狭い向きの割れを作る）ので付けない。

**逆側**: *a Moral Right in the Work* が素材の側の人格権（製品の著作者の人格権）まで含むか —— *in the Work* が限る。2.6 は献呈者自身の人格権、2.5(c) は誰の人格権でも（T177）—— 5.6 の除外の外に置くのは「2 が言う所まで」で、広げない。

**見直し（議題 111・ドシエの反例 1・2026-12-10）**: 推しの行が (b′) のまま残っていた（本文の落ち）。**最終の推しは (b)** *"other than a right in the Work, a Covered Right, a Patent Claim, or a claim that Section 2.5(d) describes"*。3 形を並べる —— (b′) *a right as to a copy*（+11 前後）: *as to* が回避の権・製品のデータベースの権・編集物の著作権の写しに当たる部分まで拾い、A4（§142・変えない）を裏口から入れる（統合の懸念）—— 捨てた。(c″) *a right in the Work*（+5・重複 +0）: 5.5(a) の *other than the Work* の補集合と同じ線だが、2.5(d) の請求（privacy など —— 目的が人）を拾うと言い切れない（ドシエの反例）。(b)（+10・重複 +2・新しい句の重なり 0・例外の辺 5.6 → 2.5 が 1 本増えるが輪 0）: 2.5(d) の自分の限りがそのまま掛かる。3 形とも再開の候補は LH-29（採る PR でドシエが根拠の引用を移す）。

**採否（合議・議題 111・2026-12-10・5 / 0 / 0）**: 採った（見直しの後の形・語数は CHANGELIST の主表）。

## 142. T312 —— 製品の暗号を破って Work を取り出すとき、回避の禁止の法が「素材の権利」か「写しでする行為」か（A4・内部 M8）（台帳 LH-43 の当て直し —— 閉じた根拠 5.6 の第 2 文で立つ・新しい行でない・5 回目の法域の読み（議題 92・98・2026-12-10・草案 main 176bc8f2・5,188 語・eeae1d8b）・議題 111 の材料・本文 28）

**文**: 5.5(b) *"the terms or measures that the Dedicator applies to that material"* / 5.6 *"nothing in Section 5.5 lets the terms or measures it names restrict what may be done with that copy"* / *"The Dedicator will not assert a right in that material against the extraction or re-utilisation of what is the Work."*

**形**: (a) 5.6 の末文を *"…will not assert a right in that material, or a law against circumventing a measure applied to it, against the extraction or re-utilisation of what is the Work."*（+11 前後）。(b) 内部の案 *"Section 5.2 applies to any measure so far as it restricts access to or extraction of that copy."*（+17）。(c) 変えない（5.5(b) は 5.2 の外と言い切る —— 製品の保護は献呈者の権）。

**本文の推し**（ドシエの突き合わせの後）: **(c) 変えない** —— 台帳では LH-43 の閉じた根拠（5.6 の第 2 文 *nothing in Section 5.5 lets the terms or measures it names restrict what may be done with that copy*）で立つ当て直し。(a)(b) は製品全体の保護を破る読みを開く逆側が重い。合議の票は政策として。

**逆側**: (a)(b) は「Work を取り出すため」と言えば製品全体の保護を破れる読みを開く —— 製品の他の部分の複製・利用は 5.5(a) の権のまま（取り出しの後の利用は守られない）だが、回避の行為そのものは 1 回で全体を開ける。(c) は 5.6 の第 2 文（写しでできることを制限しない）と張ったまま —— 内部の言う割れが残る。

**見直し（議題 111・採掘の前例・2026-12-10）—— (a″) を並べ、推しを (a″) に改める**: (a) の型には承認済みの前例が 4 本在る —— GPL-3.0・LGPL-3.0・AGPL-3.0 の §3 *"you waive any legal power to forbid circumvention of technological measures to the extent such circumvention is effected by exercising rights under this License with respect to the covered work"* と CAL-1.0 の 4.2.3（採掘・`rounds/2026-12-10-approved-licences-licensor-non-assertion-recount-spdx-snapshot.txt` の 38〜40 行目・PR 8389）。**前例の書き分け（採掘・5.2 の型に揃えた後）**: GPL-3.0 §3 は**概念の型が同じ**で、絞りの骨組み *to the extent* と *circumvention is effected by exercising* が逐語（順に 15 語・写しの 33 行目）—— 5.2 の型に揃えたので中核の *any legal power to forbid circumvention of* は一致しない。CAL-1.0 の 4.2.3 は**概念の型が同じで絞りは無い**（*"You waive any legal power to forbid circumvention of technical protection measures that include use of the Work"*・38〜40 行目）。逆側: GPL-3.0 は頒布する者の放棄、(a″) は献呈者の放棄 —— 主語と場面が違う。GPL-3.0 は「このライセンスの権利の行使でする回避の限り」と絞るので、(a) の逆側（Work を取り出す名目で製品全体の保護を破る）はその絞りを語に入れて受けられる。**(a″)** 5.6 の末文の後に *"The Dedicator waives any legal power to forbid circumvention of a measure it applies to that material, to the extent the circumvention is effected by exercising, as to what is the Work, a permission this Dedication gives."*（GPL-3.0 の型・機械層の測り +37）。**語は 5.2 の型に揃える（機械層の試し・本文の推し・2026-12-10 に 5 人が一致）**: *"The Dedicator waives any power under a law concerning the circumvention of a measure it applies to that material to forbid that circumvention, to the extent the circumvention is effected by exercising, as to what is the Work, a permission this Dedication gives."*（+43・5.2 *"… and waives any power under such a law, or under a law concerning such information, to forbid either."* と共有の 4 語の連なり 4・468r 0・例外の輪 0・468ab 0・468ah は *waives* を数えない・再開の候補 0・*applies to that material* は 5.5 と同じ物を指す揃い）—— 同じ文書の中の 2 つの回避の放棄が違う語（*legal power* と *power under … law*）だと、違う範囲を意図したと読む余地が立つ（LH-25 の型）。*legal power* の広さ（契約の力・人格権の力まで入るか）の割れも、*under a law concerning the circumvention* が力の源を言って閉じる。逆側: GPL-3.0 §3 との逐語の一致（中核 7 語と絞りの骨組みの 18 語）は、中核の 7 語が崩れて絞りの骨組みだけになる —— 審査者に見慣れた語の利は減る。**本文の推しを (c) から (a″) に改める** —— 理由: (1) 前例 4 本の型で、新しさの不利が無い。(2) 絞り（*to the extent … as to what is the Work*）で、回避が Work の権利の行使である範囲だけを外し、製品の他の部分の複製・利用は 5.5(a) の権のまま。(3) (c) の閉じた根拠（5.6 の第 2 文）は「条件と手段が写しでできることを制限しない」で、法の回避の禁止の力を献呈者が持ち出さないとは言わない —— 読みで立つが語では立たない。**絞りの範囲（ドシエ (i)）**: 放棄は Work の中身の抽出・再利用のための回避に限り、Work でない部分への回避の禁止の主張は献呈者に残る（5.5(b)）。逆側（ドシエの条件 1）: 手段は事実として破られる —— 回避の行為は技術の上で 1 回で全体を開け、絞りは法の上の放棄の範囲を限るだけで、開いた後に製品の他の部分を写す行為は守られない（受け手がそこで止まるかは事実）。GPL-3.0 §3 も同じ交換をしている。5.6 の第 2 文とは層が違う（第 2 文は条件と手段 —— 契約と技術の層、(a″) は回避を禁じる法の力 —— 法の層）ので重複でない（統合の見立て・ドシエが同意）。台帳 LH-43 は閉じたまま、根拠の引用を (a″) の語へ移す（採用の後のドシエの閉じの便）。5.2 の回避の授権（献呈者が Work に付けた手段）と並ぶ 2 つ目の回避の文になる —— 5.2 は Section 5 の約束、(a″) は 5.6 の素材の手段で、対象が違う。

**採否（合議・議題 111・2026-12-10・5 / 0 / 0）**: 採った（見直しの後の形・語数は CHANGELIST の主表）。

## 143. T313 —— 1.11 の「非寄与の印」と 10.4 の「適用しない表示」が同じ語で逆の結果（A5・内部 H2・席 3 M6 の隣）（台帳 LH-105・HIGH・5 回目の法域の読み（議題 92・98・2026-12-10・草案 main 176bc8f2・5,188 語・eeae1d8b）・議題 111 の材料・本文 28）

**文**: 1.11 *"is marked, when it is submitted, by its author or a person submitting it, as not being a Contribution"* / 10.4 *"unless that person, or the person submitting it, states … that that person does not apply this Dedication to it; … does not affect another person's application"*

**隙**: 従業員が「ACD では出さない」と書くと、10.4 ならその人だけが外れ、1.11 なら寄与ごと外れて誰も適用しない。共著者の 1 人が全員の許諾を消せる。10.4 の *the person submitting it … that that person* は、出すだけの人が作った人を外せる。

**形**（統合の検証を受けて 10.2 の語に揃えた・2026-12-10）: 1.11 の *"by its author or a person submitting it"* を *"by, or with the authority of, every person who would apply this Dedication to it under Section 10.4"*（+10 前後）。10.4 の *"unless that person, or the person submitting it, states"* を *"unless that person, or another with that person's authority, states"*（+1）—— 10.2 の *"that person, or another with that person's authority"*・*"the Dedicator, or another with the Dedicator's authority"* と同じ型（内部 L14 の 10.2 *placed by a Dedicator* に *or with its authority* を足す案とも語の型が揃う）。前の下書きの *on that person's behalf* は 10.2 に無い語で、「代理」と「権限」で違う範囲を意図したと読む余地を作るので替えた。
- **機械層の注（2026-12-10）**: 1.11 の *under Section 10.4* は例外の語ではないので 468af の辺にならない。10.4 の *unless* の後 200 字に *Section N.M* を入れる形にすると辺になる —— 入れるなら輪（10.4 ⇄ その条）を見る。全部の測りは議題の材料の PR の語で（PR が出たら機械層へ一言）。

**逆側**（10.4 の直し）: 出すだけの人（作っていない・自分の権限で出す）は 10.4 の *the submitter's own included* で自分が適用者なので、自分の分は *that person* として外せる（今と同じ）。権限の無い提出者は作った人を外せない —— 作った人が外したいときは自分で表示する。

**逆側**: 1 人で作って出した人の印は今と同じ（every person = その人）。共同の寄与で、全員の分を出す権限の無い人の印は寄与を外さない —— 外したい共著者は自分の分を 10.4 で外す。印を全員の名で付けたかの立証は事実の問い。

**見直し（議題 111・ドシエの反例 3・2026-12-10）**: 「全員の権限で」の要件は、共著者の 1 人が見つからない場面や、権限の無い提出者（bot・取り込みの係）の印が効かない場面で寄与者に重い。**形を人ごとに替える（ドシエの案）**: 1.11 の除外の列から *"is marked, when it is submitted, by its author or a person submitting it, as not being a Contribution,"* を外し、末に *"Material that a person marks, when it is submitted, as not being a Contribution is excluded as to that person, and as to any person with whose authority that person marks it."*（+15 前後）。10.4 の *"or another with that person's authority"* は前の形のまま。10.4 の人ごとの規則（*does not affect another person's application*）と同じ線になり、LH-105 の逆の結果（印なら寄与ごと外れ、表示ならその人だけ）が消える。逆側: 共著者の 1 人が寄与の全部を外したいときは、他の共著者の権限が要る —— 今の語（著作者の 1 人の印で全部が外れる）より寄与者の側の手間が増える。権限の無い bot の印は誰も外さない（作った人が自分で印を付ける）。**機械層の測り**: +13・重複 +0・輪 0・再開の候補 0。

**採否（合議・議題 111・2026-12-10・5 / 0 / 0）**: 採った（見直しの後の形・語数は CHANGELIST の主表）。

## 144. T314 —— 2.1 の共有の持分の除外で、共有者の全員が献呈すると、どの持分も放棄されない（A6・内部 M11）（台帳 LH-108・MEDIUM・5 回目の法域の読み（議題 92・98・2026-12-10・草案 main 176bc8f2・5,188 語・eeae1d8b）・議題 111 の材料・本文 28）

**文**: 2.1 *"except a share in a co-owned right whose surrender would pass to another holder"*

**形**: (a) 内部の案 *"…would pass to another holder that has not surrendered its share under this Dedication"*（+8）—— 時の割れ: A が先に適用した時は B がまだ放棄していないので A の持分は外れ、後に B が適用しても A の持分は外れたまま、B の持分は A へ移る（A は放棄していない）—— 堂々巡りが残る。(b) *"…would pass to another holder, until every holder of that right has applied this Dedication to it"*（+11）—— 最後の共有者が適用した時に全部の持分が放棄される。

**本文の推し**: **(b)**、ただし (2) を受けて *"…until every other holder of that right has applied this Dedication to its share or is bound by it under Section 7.2"*。**機械層の測り（2026-12-10）: +22 語**・重複 +0・候補の欄は増えない・許可の声 0・新しい全称 0・guard の消え 0・468u の消え 0・再開の候補 0・**例外の輪 0**（7.2 は 2.1 を名指さない）。副産物: 468af の窓（80 字）が 2.1 の *except … Section 7.2*（約 180 字）を辺として数えていなかった —— 468ah の PR で窓を 200 字に（main も A6 も輪 0 のまま）。
- ドシエ（LH-108）の注: *would pass*（法による帰属）と T306 *The surrender transfers no right to any person* の並びも揃えうる —— *would pass* は放棄の効果として法が他の共有者に帰属させること（独 UrhG 8 条 4 項・日 民法 255 条の型）で、献呈者が「移す」のではない。T306 は献呈者の行為が移転でないと言うので食い違わないが、1 句 *"would, by law, accrue to another holder"*（+2）で揃えられる（合議の材料に並べる）。
- **時の 2 つの読み（統合の確かめ・2026-12-10）**: (i) 各献呈の時に判断する読み —— 内部の案は A 先・B 後で両方外れる。(ii) 時を通して判断する読み —— A の放棄は B の放棄に、B の放棄は A の放棄に掛かる輪で、解が 2 つ（両方放棄／両方しない）。どちらでも内部の案は目的を果たさない。(b) は条件を相手の「放棄」でなく「適用」という外の事実に置くので、どちらの読みでも t2 に両方が放棄される（統合が賛成）。
- 逆向きの読み:
  1. **放棄の時を他人が決める**: A の持分の放棄の時は B の適用で決まる。t1〜t2 の間 A の持分は 2.2・2.3 の許諾と 2.5 の約束が受ける（受け手は困らない）。2.4 の *irrevocable* とは張らない —— A が t1 にした適用は撤回できず、条件は放棄の起きる時を遅らせるだけで、A に取り消す道を開かない。ただし、放棄に条件を付けることを許さない法（単独行為の放棄は即時で無条件 —— 法域の記憶から・写しは無い）では、条件付きの放棄が効かない読みが立つ —— 2.7（放棄できない所は許諾と約束）と 9.2 が受ける（法の層）。
  2. **every holder の時点**: t1〜t2 の間に C が A か B から持分を得ると、C は献呈者でなく 7.2(b) で縛られる者なので *has applied* に当たらない読みが立ち、条件が永久に満たされない。A の外れた持分も Covered Right（1.6 —— 放棄の除外であって Covered Rights の除外ではない）なので、C は 7.2(b) の *a Covered Right … transferred* で縛られる → *or is bound by it under Section 7.2* を足す。逆側: C が縛られるのは移った持分についての献呈で、C 自身が放棄したことにはならない —— 2.1 の放棄の主語は献呈者（A）で、A がもう持たない持分に A の放棄が届くかは 7.2 の「縛る」の中身の読み（台帳の 7.2 の行・法の層）。法定の承継（相続）は 7.2(a) の *heirs* が受ける。
  3. **一度満たされた until は戻らない**: 満たされた時に持分は放棄され公有に入るので、その後に「適用しない者」へ移る持分が残らない —— 戻りは起きない。満たされる前に、縛られない者（7.2 の外 —— 例: 放棄の前の差押えの買受人）へ持分が移ると条件は満たされない（今の語と同じ帰結 —— 悪化しない）。

**採否（合議・議題 111・2026-12-10・5 / 0 / 0）**: 採った（見直しの後の形・語数は CHANGELIST の主表）。

## 145. T315 —— 4.2 の申込みが 2.2・2.3 の許諾にしか掛からない（A7・席 1 H2）（台帳 LH-62・LH-70 —— 既存の行に新しい案・5 回目の法域の読み（議題 92・98・2026-12-10・草案 main 176bc8f2・5,188 語・eeae1d8b）・議題 111 の材料・本文 28）

**文**: 4.2 *"So far as the law requires acceptance for a licence in Section 2.2 or 2.3 to arise"*

**形**: 席 1 の案 *"So far as the law requires acceptance for any surrender, grant, waiver, consent, or covenant in this Dedication to arise or bind"*（+9）。

**逆側**: 放棄（2.1）を「承諾が要るなら申込み」と並べると、単独の行為である放棄を契約と読ませる足場になる（独 Verzicht・日 権利の放棄）—— *So far as the law requires* が条件で受けるが、放棄を外して *"for any licence, consent, waiver, or covenant"* とする案も並べる。

**見直し（議題 111・ドシエの反例 4・2026-12-10）**: 席 1 の案の *surrender* は「放棄は承諾まで生じない」と読ませる余地がある。受けるのは 2.1 の一方性（*The Dedicator irrevocably surrenders* —— 相手を要しない文）と 2.7 の *in its own right*（放棄が効かない所でも許諾と約束はそれ自体として立つ）—— *So far as the law requires* が条件なので、承諾を要しない法では放棄に申込みの読みが掛からない。それでも割れを作らない方を推すなら、放棄を外す案 *"for any licence, consent, waiver, or covenant"* を推す。 **決定（議題 111・5 / 0 / 0・統合の条件）**: 放棄を外す案 *"So far as the law requires acceptance for any licence, consent, waiver, or covenant in this Dedication to arise or bind"* —— 放棄は申込みの列に入らないので「放棄は承諾を待たない」の 1 行（ドシエの条件 4）は要らない（放棄の一方性は 2.1 の語が持つ）。

**採否（合議・議題 111・2026-12-10・5 / 0 / 0）**: 採った（見直しの後の形・語数は CHANGELIST の主表）。

## 146. T316 —— 10.4 の守秘の寄与の時の輪と、提出と公開の間の特許の譲渡（A8・内部 M10）（台帳 LH-106・MEDIUM・5 回目の法域の読み（議題 92・98・2026-12-10・草案 main 176bc8f2・5,188 語・eeae1d8b）・議題 111 の材料・本文 28）

**文**: 10.4 *"A Contribution submitted under an obligation of confidence is, for Section 10.2, submitted when the material it was submitted for inclusion in is first made available, with it included, as that Section states."*

**隙**: (a) 輪 —— 10.2 は 10.4 へ送り、10.4 は 10.2 へ返す。10.2 の *"that person, or another with that person's authority"* に場の持ち主の公開が入るか。(b) 提出と公開の間に寄与者が特許を譲ると、みなしの時に何も持たず、7.2・7.5 は適用の後だけ。(c) 打ち消しは *when it is submitted*、狭い通知はみなしの時 —— 時が 2 つ。

**形**: 内部の案 *"…, as to every right the person held when it was submitted, and Sections 7.2 and 7.5 apply from submission"*（+19 前後）＋ (a) の輪は *"first made available, by anyone, with it included"*（+2）。

**逆側**: 寄与者に重い —— 公開されなかった寄与のために提出の後の譲渡が縛られる（公開されなければ適用は生じないので、7.2・7.5 だけが先に効く形にしない —— 「公開されたときに、提出の時から」と書く）。

**採否（合議・議題 111・2026-12-10・5 / 0 / 0）**: 採った（見直しの後の形・語数は CHANGELIST の主表）。

## 147. T317 —— 2.3 の (a) と (b) を繋ぐ and（5 回目の法域の読み（議題 92・98・2026-12-10・草案 main 176bc8f2・5,188 語・eeae1d8b） 内部 M3・議題 111 の材料・本文 28）

**隙**: 内部 M3: 2.3 の *"(a) …; and (b) …"* —— and を「両方を要する」と読むと (a) だけ満たす請求項（Work と専用の機械の組み合わせ）に許諾が無い

**形**: (a) の末の *; and* を *; or*

**本文の見立て**: 語で閉じる候補。ただし 2.5(b) の *as paragraph (a) or (b) of Section 2.3 states* が既に「どちらか」と読む足場 —— 2.3 だけが and なのは割れ

**逆側**: *or* にすると、(a)・(b) の両方に当たる請求項がどちらの肢で測られるかの選びを受け手がする（有利）。献呈者の側が「狭い方の肢で測れ」と言う足場は無くなる

**採否（合議・議題 111・2026-12-10・5 / 0 / 0）**: 採った（見直しの後の形・語数は CHANGELIST の主表）。

## 148. T318 —— 2.3 の owns と controls（議題 89 の政策を語で言い切る）（5 回目の法域の読み（議題 92・98・2026-12-10・草案 main 176bc8f2・5,188 語・eeae1d8b） 内部 M4・席 2 H2・席 4 H4・議題 111 の材料・本文 28）

**隙**: 内部 M4・席 2 H2・席 4 H4: 2.3 の第 1 文 *licence under the Patent Claims*（1.7 で所有 or 支配）と第 2 文 *reaches a Patent Claim that the Dedicator controls*

**形**: *"The licence reaches only a Patent Claim that the Dedicator controls"*（+1）

**本文の見立て**: 議題 89 の政策（所有するが支配しない請求項は約束だけ・LH-51）を語で言い切るだけ —— 政策は変えない

**逆側**: 先の排他的ライセンシーが居る請求項は、受け手は約束（2.5(b)）だけ —— 先の排他的ライセンシーは縛られない（7.2(b) は適用の後だけ・議題 105 の T297 の政策）

**採否（合議・議題 111・2026-12-10・5 / 0 / 0）**: 採った（見直しの後の形・語数は CHANGELIST の主表）。

## 149. T319 —— 6.1 の例外の列に 2.3（5 回目の法域の読み（議題 92・98・2026-12-10・草案 main 176bc8f2・5,188 語・eeae1d8b） 内部 M5・議題 111 の材料・本文 28）

**隙**: 内部 M5: 6.1 の *affects no right held by a person other than the Dedicator, except as Sections 2.5(d) and 7.2 state* と、支配するだけの請求項の許諾（2.3）・所有しない請求項の約束（2.5(b)）

**形**: **(a″)** 例外の列を *"except as Sections 2.3, 2.5(d), and 7.2 state"*（+1・統合の推し）。(a) *Sections 2.3, 2.5, and 7.2* と (b′) *2.5(b)* は採らない

**本文の見立て**: 2.3 を名指せば、支配だけの請求項の持ち主が 6.1 を盾にする場面（内部 M5）を閉じ、T304 の 10.7 の名指しの後の反対解釈の足場も消える。2.3 の届く上限は 1.7 の *controls*（義務に反さず支払いも生じずに許諾できる）が持つので、「支配を与えた契約を超える許諾をした」と本文が言う読みは語の上で立ちにくい（統合の見立て）。**2.5(d) が例外に在る理由と 2.5(b) に無い理由**: 2.5(d) は *"Paragraph (d) reaches only a claim that the Dedicator holds or controls, or that another person holds through the Dedicator"* —— 献呈者を通して請求を持つ者（取立ての代理人など）にまで届くと**本文自身が言う**ので、6.1 の「他人の権利に影響しない」と食い違い、T278（議題 102）で名指した。2.5(b) は献呈者の不主張の約束で、持ち主の権利には何も触れない（*whether or not the Dedicator controls it* は約束の対象の範囲で、持ち主を縛る語ではない）—— 名指すと「2.5 の約束が持ち主の権利にも及ぶ」と読ませる割れを新しく作る（適用していない持ち主を縛る読み・6.1 の目的と逆）

**逆側**: (a″) の逆側: 支配だけの請求項の持ち主は 6.1 が守る他人の権利の外に出る —— 持ち主が 1.7 の *controls* の当てはめ（支払いの有無など）を争う場が 6.1 から 1.7 へ移るだけで、争い自体は残る

**採否（合議・議題 111・2026-12-10・5 / 0 / 0）**: 採った（見直しの後の形・語数は CHANGELIST の主表）。

## 150. T320 —— 1.6 に「手放した後も Covered Right」が無い（台帳 LH-107・5 回目の法域の読み（議題 92・98・2026-12-10・草案 main 176bc8f2・5,188 語・eeae1d8b） 内部 M6・議題 111 の材料・本文 28）

**隙**: 内部 M6: 1.6 に、1.7 の「手放した後も Patent Claim」に当たる文が無い —— 譲受人が「もう Covered Right でない」と 2.5(a) から外れると論じる

**形**: 1.6 の末に *"A right remains a Covered Right after the Dedicator ceases to hold it."*（+10）

**本文の見立て**: 語で閉じる候補（1.7 と対）

**逆側**: 献呈者が手放した権利も Covered Right のまま —— 2.5 の「授権・助力しない」が、手放した後の権利の持ち主への助力（譲渡契約の担保責任の履行など）まで縛る読み（献呈者に重い）。7.5 の約束（献呈に服させてのみ譲る）があれば足りるか

**見直し（議題 111・ドシエの反例 2・2026-12-10）**: *"A right remains a Covered Right after the Dedicator ceases to hold it."* は、適用の前に手放した権利まで拾い、6.1（他人の権利に影響しない）と張る。**形を 1.7 の時の語（T322 で揃える語）に合わせる**: *"A right that is a Covered Right when the Dedicator applies this Dedication or at any later time remains one after the Dedicator ceases to hold it."*（+17 前後）—— 1.7 の末文（T322 の後）*"A claim that the Dedicator owns, solely or jointly, when the Dedicator applies this Dedication or at any later time remains a Patent Claim after the Dedicator ceases to own it."* と同じ時の語で同じ型。逆側: 1.6 の *may come to hold* があるので、適用の後に初めて持った権利も手放した後に残る —— 献呈者が取得してすぐ譲る回り道を閉じる（献呈者に重い）。**機械層の測り**: +27・重複 +2（1.7 と揃えた重なり）・輪 0。**2.1 の放棄が譲受人の手の権利まで広がるか（統合の検証）**: 広がらない —— 2.1 *The Dedicator irrevocably surrenders all Covered Rights* は献呈者の行為で、献呈者が持つ時（適用の時か、*may come to hold* の権利を初めて持った時）に効く。放棄が効いた権利は公有に入り、譲る物が残らない。放棄が効かなかった権利（法が放棄を許さない所）は献呈者の手で 2.2 の許諾の下に残り、譲受人は 7.2(b) で縛られる —— 放棄が譲受人の手で新しく効くことはない（献呈者は持たない権利を放棄できない・6.1 *affects no right held by a person other than the Dedicator, except as Sections 2.5(d) and 7.2 state*）。新しい文が変えるのは、手放した後もその権利が 2.5(a)・7.2(b)・7.5 の *Covered Right* の語に当たり続けることだけ。限りの句（*for Sections 2.5(a), 7.2(b), and 7.5*）を足すと読みは閉じるが、列挙の反対解釈（他の条では Covered Right でない）を作るので足さない。

**採否（合議・議題 111・2026-12-10・5 / 0 / 0）**: 採った（見直しの後の形・語数は CHANGELIST の主表）。

## 151. T321 —— 10.2 の placed by a Dedicator に権限ある者（5 回目の法域の読み（議題 92・98・2026-12-10・草案 main 176bc8f2・5,188 語・eeae1d8b） 内部 L14・議題 111 の材料・本文 28）

**隙**: 内部 L14: 10.2 の *placed by a Dedicator*（2 か所）に *or with its authority* が無い

**形**: 2 か所に *", or another with the Dedicator's authority,"*（10.2 の型・各 +6）

**本文の見立て**: 1.3 の T199（権限ある者の適用はその人の適用）は「適用」で、「通知を置く」ではない —— 語で揃える候補（A5 と同じ語の型）

**逆側**: 権限の範囲の外で置いた通知（代理の越権）は献呈者の通知でない —— 今と同じ

**採否（合議・議題 111・2026-12-10・5 / 0 / 0）**: 採った（見直しの後の形・語数は CHANGELIST の主表）。

## 152. T322 —— 1.7 の末文の時を第 1 文の語へ（5 回目の法域の読み（議題 92・98・2026-12-10・草案 main 176bc8f2・5,188 語・eeae1d8b） 内部 L16・議題 111 の材料・本文 28）

**隙**: 内部 L16: 1.7 の末 *owns … at any time after applying* と柱書 *when the Dedicator applies this Dedication or at any later time*

**形**: 末の *"at any time after applying this Dedication"* を第 1 文と同じ語 *"when the Dedicator applies this Dedication or at any later time"*（+4）—— **統合の検証（2026-12-10）を受けて直した**: 内部の案 *at or after the time it applies* は第 1 文と違う語で同じ時を言い、LH-25（Fontana 氏の型）の小さな食い違いをまた 1 つ作る

**本文の見立て**: 語で閉じる候補（同じ時を同じ語で言う）

**逆側**: 適用の時に譲った請求項も「手放した後も Patent Claim」 —— 献呈者が適用と同時に譲る回り道を閉じる（受け手に有利・献呈者に重い）

**採否（合議・議題 111・2026-12-10・5 / 0 / 0）**: 採った（見直しの後の形・語数は CHANGELIST の主表）。

## 153. T323 —— 1.3 で承継人が献呈者と読める（5 回目の法域の読み（議題 92・98・2026-12-10・草案 main 176bc8f2・5,188 語・eeae1d8b） 内部 L17・席 1 #11（繰り返し出る型）・議題 111 の材料・本文 28）

**隙**: 内部 L17・席 1 #11（繰り返し出る型）: 1.3 *"makes no person a Dedicator as to anything that person holds otherwise than from the Dedicator"* は、承継人が承継した物について献呈者だと含む

**形**: *"makes no person a Dedicator; Section 7.2 states how such a person is bound"*（内部の案）

**本文の見立て**: 台帳 LH-40（閉じた）の読みと照らす —— 承継人を献呈者に入れる読みは 9.1 の「献呈者の立場の側に働かない」・4.1 の除外に効く。語で閉じる候補

**逆側**: 承継人を献呈者から外すと、承継人が「自分は献呈者でないので 2.5 の約束を負わない」と論じる足場 —— 7.2 の *binds* が受ける（7.4 の受益者が頼れる約束は献呈者の約束で、承継人には 7.2 経由）

**採否（合議・議題 111・2026-12-10・5 / 0 / 0）**: 採った（見直しの後の形・語数は CHANGELIST の主表）。

## 154. T324 —— 10.3・10.7 の作者と Steward（政策の候補）（台帳 LH-109・5 回目の法域の読み（議題 92・98・2026-12-10・草案 main 176bc8f2・5,188 語・eeae1d8b） 内部 L18・議題 111 の材料・本文 28）

**隙**: 内部 L18: 10.3 の *authors of this Dedication*・10.7 の *authors of this text*・*the Steward*

**形**: 10.3・10.7 の作者を *the Steward* に揃える

**本文の見立て**: 政策の候補 —— 10.6 は Steward を「最初に公開した者」と定め、作者（起草者）と別の人でありうる（本文の上の権利は作者が持ち、Steward が持つとは限らない）。揃えると、作者が与えていない許しを Steward が与えると読ませる

**逆側**: 揃えない逆側: 作者が誰かを本文が定めないので、受け手が許しの与え手を特定できない（10.5 の許しは誰からでも同じ —— 文書の写しの許し）

**採否（合議・議題 111・2026-12-10・5 / 0 / 0）**: 変えない（政策で残す）。

## 155. T325 —— 5.6 末文（T305）の不主張の約束の対象（献呈者の別の素材の権）が、7.2(b) の縛る列と 7.5 の約束の列に無い（台帳 LH-110・Hermes の issue 8395・5 回目の法域の読み（議題 92・98・2026-12-10・草案 main 176bc8f2・5,188 語・eeae1d8b） の後・議題 111 の材料・本文 28）

**文**: 7.2(b) *"any person to whom a Covered Right, a Patent Claim that Section 2.5(b) reaches, or a right on which rested, when it was transferred or licensed, a claim that Section 2.5(d) reaches, is, after this Dedication is applied, transferred, …"* / 7.5 *"The Dedicator covenants to transfer, exclusively license, or grant a security interest in a Covered Right, a Patent Claim that Section 2.5(b) reaches, or a right on which rests, when it is transferred or licensed, a claim that Section 2.5(d) reaches, only subject to this Dedication."* / 5.6 *"The Dedicator will not assert a right in that material against the extraction or re-utilisation of what is the Work."*

**隙**: 5.6 の素材の権（更新を続けるデータベースの sui generis の権など）は 1.6 の Covered Right でない（*every right in the Work*）。献呈者がデータベースを譲ると（指令 96/9 の 7 条 3 項は譲渡を明文で許す —— `rounds/2026-11-16-eu-database-directive-snapshot.txt`）、7.5 の違反にならず、7.2(b) は譲受人を縛らない —— 約束は 7.2(a) の *assigns* と *to the fullest extent the law permits* の限りでしか届かない（約束の相対効・LH-8 の根）。T308 は 5.6 を 8.2(c)・7.4 に入れたが、承継の列に入れていない —— 議題 108 の採用の漏れ（LH-82 → T255 と同じ型）。

**形**: (a) 7.2(b) と 7.5 の列に *", a right in material that Section 5.6 describes"* を足す（各 +8 前後・Hermes の案 (a)）。(a′) 7.5 の服させる範囲を 5.6 の約束の範囲に限る —— *", a right in material that Section 5.6 describes, to the extent that Section 5.6 states the Dedicator will not assert it"*（7.5 は +17 前後 —— 初めは *so far as* と書いたが、*so far* は 468r の「いまの状態」の語で、T170 (ii) で外したばかりの句を増やすので *to the extent that* に（機械層の測り: T325 (a′) +28・輪 0・追従 0））。(b) 5.6 の末文に承継の文を 5.6 の中で書く（+25 前後）。(c) 変えない（台帳に逆側を書いて残す）。

**本文の推し**: **(a′)** —— 承継の装置を 1 か所（7.2(b)・7.5）に保つ。(b) は 5.6 の中に 2 つ目の承継の装置を作り、7.2・7.5 と語がずれる（LH-25 の型）。(a) のままだと 7.5 の「服させてのみ譲る」が 5.6 の素材の権の全部（編集物の著作権・Result の権）に掛かり、5.6 の約束（Work である中身の抽出・再利用に対して主張しない）より広い重さを献呈者に負わせる —— (a′) が約束の範囲に限る。7.2(b) は「縛る」の列なので (a) の語のままでよい（縛られるのは 5.6 の約束の範囲で、それ以上を足さない）。

**逆側**: 献呈者に重い（データベースを譲るたびにこの献呈に服させる義務 —— 違反の責任は 8.2(c) の 7.5 の肢で制限の外）。新しい型の面が広がる（T308 の逆側と同じ）。英国で T305 が CDPA 90 条 4 項の *licence* と読まれる場面では 7.2(b) は重ねになる（害は無い）。sui generis のデータベースの権は EU・英国など限られた法域の権。1.4（出す版）には同じ約束が無く、問いは 1.6 草案だけ（Hermes）。

**前例**: 採掘に（ライセンサーの不主張・不行使の約束を承継人に及ぼす文 —— CECILL-2.1 *"If these patents are transferred, the Licensor undertakes to have the transferees subscribe to the obligations"* が 7.5 の型・PR 8389 の写し）。

**採否（合議・議題 111・2026-12-10・5 / 0 / 0）**: 採った（見直しの後の形・語数は CHANGELIST の主表）。

## 156. T326 —— 4.2 の申込みの失効の事由に時の経過が無い（台帳 LH-111・Hermes の issue 8414・議題 111 の採用の PR で・本文 28・2026-12-11）

**文**: 4.2 *"The offer is made also on behalf of, and binds, every person Section 7.2 names, and does not lapse on the Dedicator's death, dissolution, or any transfer."*

**隙**: 承諾の期間も、時の経過で失効しないことも言わない。商法 508 条 1 項 *「商人である隔地者の間において承諾の期間を定めないで契約の申込みを受けた者が相当の期間内に承諾の通知を発しなかったときは、その申込みは、その効力を失う。」*（Hermes・e-Gov 法令 API v1・写しは PR 8425）。挙げた 3 つの事由の反対解釈（時の経過では失効しうる）も立つ。1.4 には申込みの文が無く、問いは 1.6 草案だけ。

**形**: 案 A *"…, or any transfer, or by the passage of time."*（+6）。案 B *"…, or any transfer, and remains open for acceptance for as long as Section 2.4 states."*（+12）。案 C 変えない（台帳に残す）。

**本文の推し（初め）**: **B** —— 508 条の要件は「承諾の期間を**定めないで**」。A は「時で失効しない」と言うだけで期間を定めたと読ませる力が弱い。B は承諾の期間を定めるので要件の外に出る向き。時の軸を別の文で言うので、3 つの事由の反対解釈も閉じる。

**1 往復（2026-12-11）で決めた形**: *"…, or any transfer, and can be accepted for the full term of each right it concerns, including a right on which rests a claim it concerns."*（+23・wc -w 5,440）。B の *remains open* は Check 468r（BLOCKING・いまの状態の語）に当たった（機械層 —— *can be accepted* に言い換え）。B の 2.4 への結びは、2.4 が許諾（2.2・2.3）の期間だけを言うので、T315 で広げた同意・約束の申込みが、人格権が著作権より長く続く法（仏 L121-1 の永続）で著作権の満了とともに閉じる（ドシエの反例 —— 権利ごとに *for the full term of each right or claim it concerns*・2.4 と同じ骨組みの語）。統合と機械層が独立に同じ形 *can be accepted for the full term of each right or claim it concerns*（+15）に着き、それにドシエの反例 2 つ —— (1) 2.5(d) の請求（privacy など）は条で定まった期間を持たず、*full term* を「定めの在る期間」と読めば測る物が無い、(2) 2.5(d) が向く請求は使用のたびに生じ、申込みの時に「その請求の期間」が始まっていない —— を受けて、請求でなく**請求が載る権利**で言う（7.2(b)・7.5 の *a right on which rests … a claim* の型・語順も 7.5 に揃えた）。*claim* が 1.7 の特許の請求項と 2.5(d) の請求の 2 つの意味を持つ（5 回目の席 4 M7）のも、どちらに読んでも載る権利の存続で測るので同じ効果（統合）。時制: 7.2(b) の *rested* は譲渡の時を、4.2 の *rests* は承諾の時を見る —— 意図した違い。機械層の測り: 468r 0・guard 0・468u 0・例外の輪 0・468ab 0・468ah gap 0・再開の候補 0・重複 +1。4.2 → 2.4 の辺は生まない。

**逆側**: 508 条が任意規定か（当事者が期間を定めれば外れるか）、定めた期間が「相当の期間」を大きく超えても許されるかは条から決まらない（判例・学説は読んでいない）。4.2 は承諾の通知を放棄しているので、通知を発しないことを要件にする 508 条がそのまま当たるかも条から決まらない（民法 527 条の型 —— Hermes の逆側 (1)）。権利の期間が切れた後は申込みも閉じる（許すものが無いので害は無い）。*each right it concerns* の「関わる権利」は、4.2 の申込みの列（licence, consent, waiver, covenant）が掛かる権利と、その列が掛かる請求の載る権利 —— 語の上で 1 つに決まる。

**採否**: 議題 111 の採用の PR（PR 8422）に足した（統合の問い・2026-12-11 —— 6 回目の草案の前に閉じる）。1 往復の測りと反例はその PR の上で。

