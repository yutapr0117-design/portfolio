---
file: LICENSES/ACD-1.6-FOURTH-CLARITY-TRIAL.md
audience: 次のセッションの実装者（一次読者）/ 監査人
last-updated: 2026-12-12
canonical-ref: LICENSES/ACD-1.6-CLARITY-TRIAL.md (§1〜§27・規則はそちらに従う) / LICENSES/ACD-1.6-SECOND-CLARITY-TRIAL.md (§28〜§76) / LICENSES/ACD-1.6-THIRD-CLARITY-TRIAL.md (§77〜§155) / LICENSES/ACD-1.6-DRAFT.txt (試作の対象・この file は草案を上書きしない) / LICENSES/ACD-1.6-CHANGELIST.md (採否の記録先・取り込む項目の全数の表・合議の記録)
---

# ACD-1.6 草案の試作（4 冊目）—— §156 から

3 冊目（`ACD-1.6-THIRD-CLARITY-TRIAL.md`）が 908 行になり、§156 の T326 を足すと 959 行で予算（950 行）を越え、6 回目の法域の読みの A（T327 から）を足せば 1,000 行（Check 365）に届くので、節の単位で分けた（2 冊目 → 3 冊目と同じ型）。節番号は続き番号で、規則（草案を上書きしない・議題 70 の進め方・議題 81 の閉じたの基準）は 1 冊目の冒頭に従う。§77〜§155 への追記は 3 冊目へ。

対象の草案は議題 111 の採用の後（main e790d68f・5,417 語・54 条・6 回目の法域の読みの草案）。読みの間と 7 回目が終わるまで、草案の区切り線より下を動かす PR は合議にかける（議題 98）—— この冊の試作は、6 回目の後の議題の材料。

## 156. T326 —— 4.2 の申込みの失効の事由に時の経過が無い（台帳 LH-111・Hermes の issue 8414・6 回目の後の議題の材料・本文 28・2026-12-11）

**文**: 4.2 *"The offer is made also on behalf of, and binds, every person Section 7.2 names, and does not lapse on the Dedicator's death, dissolution, or any transfer."*

**隙**: 承諾の期間も、時の経過で失効しないことも言わない。商法 508 条 1 項 *「商人である隔地者の間において承諾の期間を定めないで契約の申込みを受けた者が相当の期間内に承諾の通知を発しなかったときは、その申込みは、その効力を失う。」*（Hermes・e-Gov 法令 API v1・写しは PR 8425）。挙げた 3 つの事由の反対解釈（時の経過では失効しうる）も立つ。1.4 には申込みの文が無く、問いは 1.6 草案だけ。

**形**: 案 A *"…, or any transfer, or by the passage of time."*（+6）。案 B *"…, or any transfer, and remains open for acceptance for as long as Section 2.4 states."*（+12）。案 C 変えない（台帳に残す）。

**本文の推し（初め）**: **B** —— 508 条の要件は「承諾の期間を**定めないで**」。A は「時で失効しない」と言うだけで期間を定めたと読ませる力が弱い。B は承諾の期間を定めるので要件の外に出る向き。時の軸を別の文で言うので、3 つの事由の反対解釈も閉じる。

**1 往復（2026-12-11）で決めた形**: *"…, or any transfer, and can be accepted for the full term of each right it concerns, including a right on which rests a claim it concerns."*（+23・wc -w 5,440）。B の *remains open* は Check 468r（BLOCKING・いまの状態の語）に当たった（機械層 —— *can be accepted* に言い換え）。B の 2.4 への結びは、2.4 が許諾（2.2・2.3）の期間だけを言うので、T315 で広げた同意・約束の申込みが、人格権が著作権より長く続く法（仏 L121-1 の永続）で著作権の満了とともに閉じる（ドシエの反例 —— 権利ごとに *for the full term of each right or claim it concerns*・2.4 と同じ骨組みの語）。統合と機械層が独立に同じ形 *can be accepted for the full term of each right or claim it concerns*（+15）に着き、それにドシエの反例 2 つ —— (1) 2.5(d) の請求（privacy など）は条で定まった期間を持たず、*full term* を「定めの在る期間」と読めば測る物が無い、(2) 2.5(d) が向く請求は使用のたびに生じ、申込みの時に「その請求の期間」が始まっていない —— を受けて、請求でなく**請求が載る権利**で言う（7.2(b)・7.5 の *a right on which rests … a claim* の型・語順も 7.5 に揃えた）。*claim* が 1.7 の特許の請求項と 2.5(d) の請求の 2 つの意味を持つ（5 回目の席 4 M7）のも、どちらに読んでも載る権利の存続で測るので同じ効果（統合）。時制: 7.2(b) の *rested* は譲渡の時を、4.2 の *rests* は承諾の時を見る —— 意図した違い。機械層の測り: 468r 0・guard 0・468u 0・例外の輪 0・468ab 0・468ah gap 0・再開の候補 0・重複 +1。4.2 → 2.4 の辺は生まない。

**逆側**: 508 条が任意規定か（当事者が期間を定めれば外れるか）、定めた期間が「相当の期間」を大きく超えても許されるかは条から決まらない（判例・学説は読んでいない）。4.2 は承諾の通知を放棄しているので、通知を発しないことを要件にする 508 条がそのまま当たるかも条から決まらない（民法 527 条の型 —— Hermes の逆側 (1)）。権利の期間が切れた後は申込みも閉じる（許すものが無いので害は無い）。*each right it concerns* の「関わる権利」は、4.2 の申込みの列（licence, consent, waiver, covenant）が掛かる権利と、その列が掛かる請求の載る権利 —— 語の上で 1 つに決まる。

**採否**: 議題 111 の採用（PR 8422）の merge に間に合わなかった（統合が (b) で 9fb7270f のまま列に入れた —— 本文が 1 往復の形で足した commit は PR の無い branch に残り、main には無い）。**6 回目の読みの後の議題へ**（6 回目の A と並べる）。採用の script は `28-adopt-t326.py`（main から新しい branch で回し直す）。

## 157. T327 —— 1.11 の非寄与の印は置く所を問わず、10.4 の打ち消しは公開の記録に限る —— 迂回できる（台帳 LH-112・HIGH・6 回目の法域の読み（議題 92・98・2026-12-11・草案 main e790d68f・5,417 語・3d924391） 内部 H2・席 3 #13・議題 112 の材料・本文 28）

**文**: 1.11 *"Material that a person marks, when it is submitted, as not being a Contribution is excluded as to that person, and as to any person with whose authority that person marks it."*（議題 111 の T313）/ 10.4 *"states, when it is submitted, in the Contribution or in a record published with it"*

**隙**: 10.4 の表示は寄与の中か公開の記録に限るのに、1.11 の印は私信でも足りる —— 10.4 の限りを 1.11 で迂回でき、下流の受け手から外れた素材が見えない。

**形**: 1.11 の末の文を *"Material that a person marks, when it is submitted, in the material or in a record published with it, as not being a Contribution is excluded …"*（+10 前後・内部 H2・席 3 #13 の案）。10.4 は *in the Contribution* と言うが、1.11 の印の時に素材はまだ Contribution と決まっていないので *in the material* にする。

**本文の推し**: 採る。T313 の人ごとの語（*excluded as to that person, and as to any person with whose authority that person marks it*）とは別の句で、組み合わせても人ごとの線は変わらない —— 置く所だけを 10.4 と揃える。

**逆側**: 私信で「寄与でない」と伝えた人の印が効かなくなる —— 寄与者に重い（作った人は素材か公開の記録に印を付ける）。10.4 と語が 1 語違う（*material* / *Contribution*）—— 指す物が違うので同じ物を違う語で言う型（LH-25）ではない。

## 158. T328 —— 5.6 の *a claim that Section 2.5(d) describes*（T311）が、5.5(a) で外した献呈者自身の Result の請求を戻す（台帳 LH-113・MEDIUM・6 回目の法域の読み（議題 92・98・2026-12-11・草案 main e790d68f・5,417 語・3d924391） 内部 M4・議題 112 の材料・本文 28）

**文**: 5.6 *"other than a right in the Work, a Covered Right, a Patent Claim, or a claim that Section 2.5(d) describes"* / 5.5 *"Sections 2.5(d), 5.1, and 5.2 do not reach: (a) the Dedicator's rights in material, other than the Work, that the Dedicator makes or makes available, including a Result"* / 7.2(b)・7.5 *"a claim that Section 2.5(d) reaches"*

**隙**: *describes* は 2.5(d) の語の型に当たる請求の全部を言い、5.5(a) の除外（献呈者自身の Result の請求）の後の範囲でない —— 5.6 の第 3 文が 5.5(a) で外した請求を例外として戻す読み。

**形**: *describes* を *reaches* に（±0）—— 7.2(b)・7.5 の *"a claim that Section 2.5(d) reaches"* と同じ語。*reaches* は 5.5 が限った後の 2.5(d) の範囲。

**本文の推し**: 採る。同じ文書の中で 2.5(d) の請求を指す語が *describes* と *reaches* の 2 つになっていた（LH-25 の型）—— 1 つにする。7.2(b)・7.5 の *"a right in material that Section 5.6 describes"* は 5.6 が述べる素材の権を指す別の物で、*describes* のままでよい（5.6 は権を「届く」と言わない）。

**逆側**: LH-104 の埋め込んだ写しの場面を戻さないか（ドシエ）—— 写しは 5.6 の第 2 文で Work のままで、その使用への 2.5(d) の請求は「Work の使用」の側にあり、5.5(a) の除外に入らないので *reaches* に入る。外れるのは 5.5(a) の献呈者自身の Result の請求だけ（意図どおり）。

## 159. T329 —— 7.5 の限り（*will not assert*）に T312 の回避の力の放棄が入らず、7.2(b) には限りが無い（台帳 LH-114・Hermes の issue 8464・6 回目の法域の読み（議題 92・98・2026-12-11・草案 main e790d68f・5,417 語・3d924391） 内部 L4・議題 112 の材料・本文 28）

**文**: 7.5 *"…, or a right in material that Section 5.6 describes, to the extent that Section 5.6 states the Dedicator will not assert it, only subject to this Dedication."* / 7.2(b) *"…, or a right in material that Section 5.6 describes, is, after this Dedication is applied, transferred, …"* / 5.6 *"The Dedicator waives any power under a law concerning the circumvention of a measure it applies to that material to forbid that circumvention, …"*（議題 111 の T312）

**隙**: (i) 7.5 の限りは「主張しない」だけを言い、T312 の「力を放棄する」は入らない —— 素材の著作権を譲ると、米 17 U.S.C. 1201 条 (a)(3)(A) の「著作権者の権限」は譲受人のものになり、譲受人が回避の力を持ち直す読み（Hermes）。(ii) 7.2(b) には 7.5 の限りが無く、同じ素材の権を 7.5 は限って 7.2(b) は限らない —— 7.2(b) がより多くを縛ると読む反対解釈（内部 L4）。

**形**: (a) 7.5 の限りを *"to the extent that Section 5.6 limits it"* に（7 語・今の 12 語から −5）し、7.2(b) の *"a right in material that Section 5.6 describes"* の後に同じ句を足す（+7）—— 計 +2。*limits* は 5.6 の不主張（第 4 文）と回避の力の放棄（第 5 文）の両方を受ける。(b) Hermes の案 A —— 7.5 を *"… will not assert it or waives a power as to it"*（+6）・7.2(b) は変えない。

**本文の推し**: **(a)** —— 7.2(b) と 7.5 を同じ句で揃え（LH-25 の型を作らない）、5.6 に後で文が足されても句を直さずに済む。*so far as* は Check 468r の状態の語なので使わない。

**逆側**: *limits it* が 5.6 の第 2 文（条件と手段は写しでできることを制限しない）や第 3 文（2 は … 以外について何も与えない）まで「限り」に数えるか —— どれも献呈者の素材の権を Work の写しについて限る文で、効果は同じ向き（受け手に広い）。献呈者に重い（譲るたびに回避の力の放棄も服させる）。

**見直し（議題 112・統合・2026-12-11）**: *limits* は 5.6 の第 3 文（2 は … 以外について何も与えない）・第 4 文（不主張）・第 5 文（回避の力の放棄）の全部を受ける語で、7.5 の今の「主張しない範囲」より広い。逆側: 7.2(b) の縛りに第 3 文の「何も与えない」まで入るか —— 第 3 文は 2 の側を限る文で、譲受人を縛る中身を足さない（譲受人が負うのは第 4・5 文の不主張と放棄）。献呈者に重い向き（譲るたびに回避の力の放棄も服させる）。**機械層の測り（採用の予行・2026-12-11）**: 468r 0（*limits it* は状態の語でない）・例外の輪 0・6 回目の片落ち（7.2(b) と 7.5）は閉じた。

## 160. T330 —— 2.5(d) の約束が、データ主体（献呈者）の監督機関への苦情を止めると読まれる（外の PR 8521・統合が閉じた・議題 112 の材料・本文 28）

**文**: 6.4 *"Section 2.5(d) is a promise not to assert; it grants no such permission."*

**隙**: 献呈者自身が Work に写った自分の個人データについて、監督機関へ苦情を申し立てること（GDPR 77 条）が、2.5(d) の「主張しない」に当たると読む余地。

**形**: (a) 6.4 の末に *"Nothing in Section 2.5(d) limits a data subject's right to complain to a supervisory authority under data protection law."*（+19・外の PR の語）。(b) 変えない —— 放棄できない権利は 2.7 が受ける。

**本文の推し**: **(b) 変えない**。理由: 苦情の権利は放棄できない権利の型で、2.7 が受ける。1 つの権利だけを名指すと、名指さない他の放棄できない権利（削除の請求など）は 2.5(d) に入ると読ませる反対解釈を作る（LH-25・列挙の型）。外の PR の CHANGES の向き *Wider for data subjects* は誤り —— 献呈者がデータ主体なので、受け手に狭い。

**逆側**: (b) のままだと「苦情も主張に当たる」と論じる余地が語の上に残る —— 2.7 の読みに頼る。

## 161. T331 —— 2.5(a) の示す約束に管理団体の名が無い（外の PR 8528・統合が閉じた・台帳 LH-103 の隣・議題 112 の材料・本文 28）

**文**: 2.5(a) *"will identify, in a form that accompanies the Work, the material and the rights it so assigned or entrusted"*

**形**: *"the organisation, the material, and the rights it so assigned or entrusted"*（+2・外の PR の語）。

**本文の推し**: 採る —— 受け手が使用料の請求の相手を知れる。T309 の示す約束の目的（人か機械が判別できる）と同じ向き。

**逆側**: 献呈者に軽く重い（団体の名を書く）。団体の名は公の情報で、私的な情報を出させない。

## 162. T332 —— 5.2 の権利管理情報に、その情報を表す番号・符号が入るか（外の PR 8531・統合が閉じた・台帳 LH-65 の隣・議題 112 の材料・本文 28）

**文**: 5.2 *"or terms of its use (other than an alteration that makes a false representation that Section 6.3 describes)"*

**形**: *"or terms of its use, including a number or code representing that information (other than …)"*（+8・外の PR の語 —— 米 17 U.S.C. 1202 条 (c) の *identifying numbers or symbols referring to such information* の型）。

**本文の推し**: 弱く採る —— 1202 条 (c) の定義に揃い、メタデータの識別子だけを外す場面で授権の範囲が割れない。

**逆側**: 情報を「表す」番号が情報そのものに入るかは今の語でも読める（効果は同じ見込み）—— 語が増えるだけの面（新しい句 1 つ）。前例の照らしは採掘へ。

## 163. T333 —— 10.4 の示す約束が、一部の人だけの除外を示すかを言わない（外の PR 8545・統合が閉じた・台帳 LH-105 の隣・議題 112 の材料・本文 28）

**文**: 10.4 *"will identify it in a form that accompanies the Work, so that a person or an automated system can determine what this Dedication does not cover"*

**隙**: T229・T313 で除外は人ごとになったので、共同の寄与の一部の人だけが外した素材は「この献呈が覆わない」のが誰の分かを示さないと、受け手が判別できない。

**形**: 外の PR の *"the material and, where only some interests are excluded, those interests"*（+10）は、*interests* が T229（一部を外す表示はその人の全部を外す）と逆の読み —— 権益の一部だけを外せる —— を許すので採らない。本文の案: *"will identify it, and, where it is excluded only as to some persons, those persons, in a form …"*（+12 前後）。

**本文の推し**: 本文の案で採る。

**逆側**: 「その人」を名で示させると、仮名で寄与した人の身元を晒す場面 —— 7.6 の *does not require the Dedicator to make public an identity that the Dedicator has not made public* と同じ限りが要るか（反例へ）。

**見直し（議題 112・統合の検証・2026-12-11）—— 身元の限りを 7.6 と同じ型で足す**: *those persons* を示す約束は、公にしていない身元を明かさせる読みが立つ —— 7.6 は *"does not require the Dedicator to make public an identity that the Dedicator has not made public"* と言い、10.1 の例の通知は *[Name or pseudonym]* を許すので、10.4 だけが身元を求めると扱いが割れる。10.4 の約束の主語も献呈者なので 7.6 の 10 語をそのまま写し、末だけを身元の主に合わせる: 10.4 の約束の文を *"That undertaking binds that Dedicator, is subject to Section 8.2, which does not limit an order to perform it, does not require the Dedicator to make public an identity that those persons have not made public, and imposes nothing upon anyone else."*（+17・T333 は計 +29）。短い案 *"those persons, by name or pseudonym"*（+4・統合）は 10.1 と同じ概念で短いが、仮名を持たない人に実名を求める読みが残る —— 7.6 型はそれも閉じる。逆側: 公にしていない身元の分は、受け手は「外れた」ことだけを知り、誰の分かは判別できない（判別と身元の保護の交換で、7.6 と同じ側）。

## 164. T334 —— 許諾の保持者が 7.6 の登録の約束を頼れるか（外の PR 8537・統合が閉じた・議題 112 の材料・本文 28）

**文**: 7.6 *"The Dedicator covenants to sign, on request and at the requester's expense, any document that a public register requires for a licence that Section 2.2 or 2.3 gives the requester to be recorded in it."* / 7.4 *"may rely on the covenants in Sections 2.5, 3.1, 5.1, 5.2, 5.3, 5.6, 7.5, and 7.6"*

**形**: 外の PR —— 7.4 に *"A holder of a licence under Section 2.2 or 2.3 may also rely on Section 7.6 for the recording of that licence."*（+22）。

**本文の推し**: **変えない** —— 7.6 の約束の相手は *the requester*（許諾を持つ者）で、7.4 が既に 7.6 を名指す（議題 95 の T248 の節で検討した形）。足すと 7.4 の列と別の 2 つ目の名指しになる（LH-25）。

**逆側**: 7.4 の受益者の列（Work・派生物・Result を受けた者・2.3 の行為で作られた物を得た者）に「許諾の保持者」の語は無い —— ただ 2.2・2.3 の許諾は全ての者が持つ（2.4）ので、受け手はどの読みでも列に入る。

## 167. T337 —— 2.2 と 7.1 が「この献呈の目的」を中身の違う 2 つの文で言い切る（T273 の採用の後に生じた衝突・OSI の新しいライセンスの基準 4・issue 8789・Claude Duet の PR・2026-12-12）

**文**: 2.2 末文 *"The purpose of this Dedication is that every type of use, known or unknown, be permitted as fully as if no Covered Right subsisted."*（T273・議題 101・2026-12-08 に採用）。7.1 第 3 文 *"The Dedicator makes it intending that others rely on it, and that reliance is its purpose."*（1.4 §2.5 *"that reliance is the purpose of this Dedication and not merely a foreseeable consequence of it"* から続く・1.5 で今の形）。9.2 *"…while preserving its purpose…"*。

**隙**: 草案（main 89069a4・5,417 語・sha の頭 e6f9a0ee）の本文に *purpose* は 7 回在り、献呈そのものの目的を定冠詞で言い切る文は 2.2 と 7.1 の 2 つ（ほかは 2.2 *for any purpose whatsoever*・4.2 の列・5.2 *for the purpose of any use*・8.1 *FITNESS FOR A PARTICULAR PURPOSE*・9.2 の条の目的）。2 つは中身が違う —— 2.2 は「既知か未知かを問わずあらゆる利用を許すこと」、7.1 は「他の人が依拠すること」。

- T273 を入れた理由は独 UrhG 31 条 5 項（利用の種類が個別に名指されていなければ、両当事者が基礎に置いた契約の目的 —— *"dem von beiden Partnern zugrunde gelegten Vertragszweck"*・単数 —— で範囲を決める・写し `rounds/2026-11-16-urhg-31-5-gesetze-im-internet-snapshot.txt` 3 行）を、目的の語で許諾を広げる側に働かせることだった（3 冊目 §98）。同じ文書が別の目的も言い切ると、その法理を当てる読み手には目的の候補が 2 つ在る。「依拠が目的」を取ると、範囲は受け手が依拠した利用、つまり献呈の時に知られていた利用へ寄る読みが立ち、T273 の *known or unknown* と逆の向きに働く（献呈者の承継人が未知の利用の形を争う場面 —— T273 が閉じようとした場面そのもの）。
- 9.2 は改訂の際に *"its purpose"*（その条の目的）を保つと言うが、2.2 か 7.1 を改訂するとき、文書の言い切った目的のどちらを借りるかを言わない。
- 元委員長 Pamela Chestek 氏 2026-06-08（Mutualist）*"every word is necessary and meaningful and not "mere surplusage.""*（`ACD-1.0.against-2.md` #337 が引く）—— この原則で読む審査者は、両方の文に意味を与えなければならず、「the purpose」が 2 つ残る。2026-09-24 に委員会の権限で却下された 4 本の第 1 の理由は *"Poor drafting"*（`ACD-OSI-BOTTLENECKS.md` B1）。

7.1 の句は、T218 の表の #59（2 冊目 §43・2026-12-05）が「効果を運ばない —— *intending that others rely on it* が受ける」として消す案に入れ、採否は束 4 の議題で待ちのまま（全数の表の T218 の行）。#59 は T273（12-08）より前に書かれたので、「余分」の理由だけを持ち、2.2 との衝突の理由を持たない。LICENSES/ に 2 つの目的の文の衝突の記録は無かった（*reliance is its purpose*・*purpose of this Dedication*・*its purpose* を `grep` した・2026-12-12）。

**形**:
- (a) 7.1 の *"and that reliance is its purpose"* を消す（−6）。7.1 第 3 文は *"The Dedicator makes it intending that others rely on it."* になる。T218 #59 を束 4 から切り出し、T273 の衝突を理由に先に決める。
- (b) (a) に加えて、依拠を 2.2 の 1 つの目的の文へ寄せる: *"…as if no Covered Right subsisted, and that others rely on this Dedication."*（+6・差し引き +1）—— 目的の文を 1 つにしたまま、1.4 §2.5 から続く「依拠は目的である」を残す。
- (c) 変えない（T218 の束 4 の議題で #59 と一緒に決める）。

**本文の推し（Claude Duet の推し）**: **(a)**。理由: (1) 目的の文が 1 つになり、31 条 5 項の型の法理が当てる候補は 2.2 の広い目的だけになる。(2) 8.1 の *"the reliance that Section 7.1 invites"* と 5.3 の禁反言は、残る *"intending that others rely on it"* が受ける（依拠を促す意図の文は消さない）。(3) T218 #59 が既に同じ語を消す案を持ち、ドシエの目利きと本文 28 の当て直しを通っている —— 新しい語を足さずに、待ちの束から 1 行を前へ出すだけで閉じる。(b) は目的の文の中に依拠を入れるので、31 条 5 項の読みで「依拠された利用」へ寄せる読みを 2.2 の中に持ち込む。

**測定**: `measure_clause_overlap.py --compare`（草案 main 89069a4 → (a)）: 条 +0・語 −6（5,310 → 5,304・草案の冒頭の数え方で 5,417 → 5,411）・重複 +0・先行詞の無い指示語 0 → 0・そろえ残し 0・新しい全称の句 0。変わった 7.1 を参照する文は 2（1.1 と 8.1 —— 8.1 は内容を述べる形 *the reliance that Section 7.1 invites* で、残る第 3 文が受ける）。外した語に依拠する外向きの文書 1（`FAQ.md` 154 行 —— 1.4 §2.5 を名指す言い換えで、版の名を持つので 1.4 の文として正しいまま）、記録 1（`ACD-1.5-UNIQUE-READING.md` 128 行・1.5 の文）。(b): 語 +1（5,311）・ほかは (a) と同じ。`--guard` は (a)・(b) とも 468u の印の欠け 0・468r の状態の語 0・468d の隙の印の失い 0・理由の句 0。

**効果の向き（議題 71 の型）**: (a) は受け手が得る側 —— 目的で範囲を量る法域で、範囲を狭める側の目的の候補を外す。献呈者が与える側の変化は無い（依拠を促す意図の文と 5.3 の禁反言は残る）。

**逆側**:
- 1.4 §2.5 が「依拠は予見できた結果にとどまらず目的である」と書いたのは、約束による禁反言（米 Restatement (Second) of Contracts §90 の型）と英の約束的禁反言で、献呈者が依拠を *意図した* ことを強く言うためだった（B5 の法的な説明の一部）。#59 は「依拠の意図で足りる」と書くが、それを確かめた法源の写しは LICENSES/rounds/ に無い（§90 の語は記憶による）。(a) は「目的」の語を失う分、禁反言の主張の足場を 1 段弱めうる —— 弱める大きさは法律家への問い（`QUESTIONS-FOR-COUNSEL.md` の第 1 問の隣）で、この節は決めない。
- 2 つの目的は両立すると読む方が自然でもある（「あらゆる利用を許し、その許しに人が依拠すること」）。衝突は、目的で範囲を量る法理を当てる読み手と、一語一語に別の意味を与える読み手にだけ生じる —— ただし T273 を入れた理由が前者の読み手であり、審査者の側の原則が後者である。
- 承認済みのライセンスで、献呈や許諾の目的を本文で言い切る型は少ない（CC0 1.0 の *Statement of Purpose* は前文で、OSI の承認は無い。The Unlicense の *"We intend this dedication to be an overt act of relinquishment"* は意図の文）—— どれも記憶による引用で、写しは取っていない（採掘が SPDX の本文で確かめるまで、根拠の列には書かない）。(a) は 2.2 の目的の文を 1 つ残すので、この型の少なさ（新しさの不利・B10）は変えない。
- 外向きの文書で 7.1 のこの句を 1.6 の文として引く所は 0（上の測定）。`FAQ.md` 154 行は 1.4 §2.5 の文の言い換えなので、採っても直さない。

**採否**: 読みの間と 7 回目が終わるまで区切り線より下を動かさない（議題 98）ので、この節は 7 回目の後の議題の材料。T218 の束 4 の議題が先に開くなら、#59 の行にこの節の理由を足して一緒に決めてよい。§165（T335・PR 8639）・§166（T336・PR 8641）と同じ file の末尾に足すので、後に merge する側が節の順を揃える。
