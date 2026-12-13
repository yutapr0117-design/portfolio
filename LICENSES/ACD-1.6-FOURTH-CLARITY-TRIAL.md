---
file: LICENSES/ACD-1.6-FOURTH-CLARITY-TRIAL.md
audience: 次のセッションの実装者（一次読者）/ 監査人
last-updated: 2026-12-11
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

**採否（合議・議題 112）**: 採った（語数は CHANGELIST の主表）。

## 157. T327 —— 1.11 の非寄与の印は置く所を問わず、10.4 の打ち消しは公開の記録に限る —— 迂回できる（台帳 LH-112・HIGH・6 回目の法域の読み（議題 92・98・2026-12-11・草案 main e790d68f・5,417 語・3d924391） 内部 H2・席 3 #13・議題 112 の材料・本文 28）

**文**: 1.11 *"Material that a person marks, when it is submitted, as not being a Contribution is excluded as to that person, and as to any person with whose authority that person marks it."*（議題 111 の T313）/ 10.4 *"states, when it is submitted, in the Contribution or in a record published with it"*

**隙**: 10.4 の表示は寄与の中か公開の記録に限るのに、1.11 の印は私信でも足りる —— 10.4 の限りを 1.11 で迂回でき、下流の受け手から外れた素材が見えない。

**形**: 1.11 の末の文を *"Material that a person marks, when it is submitted, in the material or in a record published with it, as not being a Contribution is excluded …"*（+10 前後・内部 H2・席 3 #13 の案）。10.4 は *in the Contribution* と言うが、1.11 の印の時に素材はまだ Contribution と決まっていないので *in the material* にする。

**本文の推し**: 採る。T313 の人ごとの語（*excluded as to that person, and as to any person with whose authority that person marks it*）とは別の句で、組み合わせても人ごとの線は変わらない —— 置く所だけを 10.4 と揃える。

**逆側**: 私信で「寄与でない」と伝えた人の印が効かなくなる —— 寄与者に重い（作った人は素材か公開の記録に印を付ける）。10.4 と語が 1 語違う（*material* / *Contribution*）—— 指す物が違うので同じ物を違う語で言う型（LH-25）ではない。

**採否（合議・議題 112）**: 採った（語数は CHANGELIST の主表）。

## 158. T328 —— 5.6 の *a claim that Section 2.5(d) describes*（T311）が、5.5(a) で外した献呈者自身の Result の請求を戻す（台帳 LH-113・MEDIUM・6 回目の法域の読み（議題 92・98・2026-12-11・草案 main e790d68f・5,417 語・3d924391） 内部 M4・議題 112 の材料・本文 28）

**文**: 5.6 *"other than a right in the Work, a Covered Right, a Patent Claim, or a claim that Section 2.5(d) describes"* / 5.5 *"Sections 2.5(d), 5.1, and 5.2 do not reach: (a) the Dedicator's rights in material, other than the Work, that the Dedicator makes or makes available, including a Result"* / 7.2(b)・7.5 *"a claim that Section 2.5(d) reaches"*

**隙**: *describes* は 2.5(d) の語の型に当たる請求の全部を言い、5.5(a) の除外（献呈者自身の Result の請求）の後の範囲でない —— 5.6 の第 3 文が 5.5(a) で外した請求を例外として戻す読み。

**形**: *describes* を *reaches* に（±0）—— 7.2(b)・7.5 の *"a claim that Section 2.5(d) reaches"* と同じ語。*reaches* は 5.5 が限った後の 2.5(d) の範囲。

**本文の推し**: 採る。同じ文書の中で 2.5(d) の請求を指す語が *describes* と *reaches* の 2 つになっていた（LH-25 の型）—— 1 つにする。7.2(b)・7.5 の *"a right in material that Section 5.6 describes"* は 5.6 が述べる素材の権を指す別の物で、*describes* のままでよい（5.6 は権を「届く」と言わない）。

**逆側**: LH-104 の埋め込んだ写しの場面を戻さないか（ドシエ）—— 写しは 5.6 の第 2 文で Work のままで、その使用への 2.5(d) の請求は「Work の使用」の側にあり、5.5(a) の除外に入らないので *reaches* に入る。外れるのは 5.5(a) の献呈者自身の Result の請求だけ（意図どおり）。

**採否（合議・議題 112）**: 採った（語数は CHANGELIST の主表）。

## 159. T329 —— 7.5 の限り（*will not assert*）に T312 の回避の力の放棄が入らず、7.2(b) には限りが無い（台帳 LH-114・Hermes の issue 8464・6 回目の法域の読み（議題 92・98・2026-12-11・草案 main e790d68f・5,417 語・3d924391） 内部 L4・議題 112 の材料・本文 28）

**文**: 7.5 *"…, or a right in material that Section 5.6 describes, to the extent that Section 5.6 states the Dedicator will not assert it, only subject to this Dedication."* / 7.2(b) *"…, or a right in material that Section 5.6 describes, is, after this Dedication is applied, transferred, …"* / 5.6 *"The Dedicator waives any power under a law concerning the circumvention of a measure it applies to that material to forbid that circumvention, …"*（議題 111 の T312）

**隙**: (i) 7.5 の限りは「主張しない」だけを言い、T312 の「力を放棄する」は入らない —— 素材の著作権を譲ると、米 17 U.S.C. 1201 条 (a)(3)(A) の「著作権者の権限」は譲受人のものになり、譲受人が回避の力を持ち直す読み（Hermes）。(ii) 7.2(b) には 7.5 の限りが無く、同じ素材の権を 7.5 は限って 7.2(b) は限らない —— 7.2(b) がより多くを縛ると読む反対解釈（内部 L4）。

**形**: (a) 7.5 の限りを *"to the extent that Section 5.6 limits it"* に（7 語・今の 12 語から −5）し、7.2(b) の *"a right in material that Section 5.6 describes"* の後に同じ句を足す（+7）—— 計 +2。*limits* は 5.6 の不主張（第 4 文）と回避の力の放棄（第 5 文）の両方を受ける。(b) Hermes の案 A —— 7.5 を *"… will not assert it or waives a power as to it"*（+6）・7.2(b) は変えない。

**本文の推し**: **(a)** —— 7.2(b) と 7.5 を同じ句で揃え（LH-25 の型を作らない）、5.6 に後で文が足されても句を直さずに済む。*so far as* は Check 468r の状態の語なので使わない。

**逆側**: *limits it* が 5.6 の第 2 文（条件と手段は写しでできることを制限しない）や第 3 文（2 は … 以外について何も与えない）まで「限り」に数えるか —— どれも献呈者の素材の権を Work の写しについて限る文で、効果は同じ向き（受け手に広い）。献呈者に重い（譲るたびに回避の力の放棄も服させる）。

**見直し（議題 112・統合・2026-12-11）**: *limits* は 5.6 の第 3 文（2 は … 以外について何も与えない）・第 4 文（不主張）・第 5 文（回避の力の放棄）の全部を受ける語で、7.5 の今の「主張しない範囲」より広い。逆側: 7.2(b) の縛りに第 3 文の「何も与えない」まで入るか —— 第 3 文は 2 の側を限る文で、譲受人を縛る中身を足さない（譲受人が負うのは第 4・5 文の不主張と放棄）。献呈者に重い向き（譲るたびに回避の力の放棄も服させる）。**機械層の測り（採用の予行・2026-12-11）**: 468r 0（*limits it* は状態の語でない）・例外の輪 0・6 回目の片落ち（7.2(b) と 7.5）は閉じた。


**見直し（議題 112・ドシエの反例・2026-12-12）**: 列の末に置いた限り（*"…, or a right in material that Section 5.6 describes, to the extent that Section 5.6 limits it"*）は、最後の項だけか列の全部に掛かるかが語で決まらない —— 全部に掛かると Covered Right と Patent Claim を服させて譲る約束が縮む（9.1 が受け手に有利な側を採らせるので害は小さいが、7.2(b) に同じ句を足すと割れが 2 か所）。この割れは T325 から在った。**限りを最後の項の中へ**: *"…, or, to the extent that Section 5.6 limits it, a right in material that Section 5.6 describes"*（±0）—— 7.2(b) と 7.5 で同じ置き方。逆側: *it* が先行詞（*a right*）より前に来る —— 機械層の先行詞の照らしで当たれば括弧の形 *"(to the extent that Section 5.6 limits it)"* に替える。
**採否（合議・議題 112）**: 採った（語数は CHANGELIST の主表）。

## 160. T330 —— 2.5(d) の約束が、データ主体（献呈者）の監督機関への苦情を止めると読まれる（外の PR 8521・統合が閉じた・議題 112 の材料・本文 28）

**文**: 6.4 *"Section 2.5(d) is a promise not to assert; it grants no such permission."*

**隙**: 献呈者自身が Work に写った自分の個人データについて、監督機関へ苦情を申し立てること（GDPR 77 条）が、2.5(d) の「主張しない」に当たると読む余地。

**形**: (a) 6.4 の末に *"Nothing in Section 2.5(d) limits a data subject's right to complain to a supervisory authority under data protection law."*（+19・外の PR の語）。(b) 変えない —— 放棄できない権利は 2.7 が受ける。

**本文の推し**: **(b) 変えない**。理由: 苦情の権利は放棄できない権利の型で、2.7 が受ける。1 つの権利だけを名指すと、名指さない他の放棄できない権利（削除の請求など）は 2.5(d) に入ると読ませる反対解釈を作る（LH-25・列挙の型）。外の PR の CHANGES の向き *Wider for data subjects* は誤り —— 献呈者がデータ主体なので、受け手に狭い。

**逆側**: (b) のままだと「苦情も主張に当たる」と論じる余地が語の上に残る —— 2.7 の読みに頼る。


**見直し（議題 112・採掘の照らし・2026-12-12）**: GDPR 77・79 条の写し（PR 8634）は、苦情の権利を放棄できるかを言わない —— 「放棄できない権利の型で 2.7 が受ける」の根拠は写しに無かった。**変えない理由を替える**: 2.5(d) は *"not to assert or exercise against You … any other claim … that treats a use … as wrongful"* と、受け手に対して請求を主張・行使しない約束で、監督機関への苦情は 77 条の別の手続き（機関への申立て）—— 語の上で 2.5(d) の請求の主張に当たらない読みが先に立つ。逆側: 苦情を「受け手に対する権利の行使」と読む余地は残る（その時に 2.7 が受けるかは判例・指針が要る —— 採掘が取る）。1 つの権利だけを名指すと反対解釈の種になる理由は前のまま。
**採否（合議・議題 112）**: 変えない。

## 161. T331 —— 2.5(a) の示す約束に管理団体の名が無い（外の PR 8528・統合が閉じた・台帳 LH-103 の隣・議題 112 の材料・本文 28）

**文**: 2.5(a) *"will identify, in a form that accompanies the Work, the material and the rights it so assigned or entrusted"*

**形**: *"the organisation, the material, and the rights it so assigned or entrusted"*（+2・外の PR の語）。

**本文の推し**: 採る —— 受け手が使用料の請求の相手を知れる。T309 の示す約束の目的（人か機械が判別できる）と同じ向き。

**逆側**: 献呈者に軽く重い（団体の名を書く）。団体の名は公の情報で、私的な情報を出させない。

**採否（合議・議題 112）**: 採った（語数は CHANGELIST の主表）。

## 162. T332 —— 5.2 の権利管理情報に、その情報を表す番号・符号が入るか（外の PR 8531・統合が閉じた・台帳 LH-65 の隣・議題 112 の材料・本文 28）

**文**: 5.2 *"or terms of its use (other than an alteration that makes a false representation that Section 6.3 describes)"*

**形**: *"or terms of its use, including a number or code representing that information (other than …)"*（+8・外の PR の語 —— 米 17 U.S.C. 1202 条 (c) の *identifying numbers or symbols referring to such information* の型）。

**本文の推し**: 弱く採る —— 1202 条 (c) の定義に揃い、メタデータの識別子だけを外す場面で授権の範囲が割れない。

**逆側**: 情報を「表す」番号が情報そのものに入るかは今の語でも読める（効果は同じ見込み）—— 語が増えるだけの面（新しい句 1 つ）。前例の照らしは採掘へ。


**見直し（議題 112・採掘の照らし・2026-12-12）**: 前の注の *identifying numbers or symbols referring to such information*（1202 条 (c)）は、11-19 の 1202 条の写しに (c)(7) が無く、写しに無い文を引いていた —— PR 8634 が (c)(7) の写しを足した（全文 *"… or links to such information."*）。承認済み 56 本に権利管理情報の語も番号・符号の語も 0（前例なし）。**注を「WCT 12 条 (2)・InfoSoc 7 条 (2) の型」に直す**: T332 の *number or code* はその型で、1202 条 (c)(7) はリンクも含む —— T332 はリンクを含めない（リンクの先の情報は献呈者が付けた情報と限らず、5.2 の授権の範囲を広げる）。逆側: 米国でリンクだけを外す場面は 5.2 の語の外に残る。

**後記（議題 112 の決定の行・採掘・2026-12-13）**: T332 の前例の最も近い型は MPL-2.0 の 3.4（*"You may not remove or alter the substance of any license notices"* の型）と Exhibit A（通知の文の雛形）—— 決定の行に書いた。カナダ著作権法 41.22 条 (4) の権利管理情報の定義は「識別を可能にする」情報で、番号・符号の語を持たない（写しは採掘の PR 8800）—— T332 の *number or code* は WCT 12 条 (2)・InfoSoc 7 条 (2) と同じ側で、カナダの定義は語を持たずに同じ範囲を言う型。
**採否（合議・議題 112）**: 採った（語数は CHANGELIST の主表）。

## 163. T333 —— 10.4 の示す約束が、一部の人だけの除外を示すかを言わない（外の PR 8545・統合が閉じた・台帳 LH-105 の隣・議題 112 の材料・本文 28）

**文**: 10.4 *"will identify it in a form that accompanies the Work, so that a person or an automated system can determine what this Dedication does not cover"*

**隙**: T229・T313 で除外は人ごとになったので、共同の寄与の一部の人だけが外した素材は「この献呈が覆わない」のが誰の分かを示さないと、受け手が判別できない。

**形**: 外の PR の *"the material and, where only some interests are excluded, those interests"*（+10）は、*interests* が T229（一部を外す表示はその人の全部を外す）と逆の読み —— 権益の一部だけを外せる —— を許すので採らない。本文の案: *"will identify it, and, where it is excluded only as to some persons, those persons, in a form …"*（+12 前後）。

**本文の推し**: 本文の案で採る。

**逆側**: 「その人」を名で示させると、仮名で寄与した人の身元を晒す場面 —— 7.6 の *does not require the Dedicator to make public an identity that the Dedicator has not made public* と同じ限りが要るか（反例へ）。

**見直し（議題 112・統合の検証・2026-12-11）—— 身元の限りを 7.6 と同じ型で足す**: *those persons* を示す約束は、公にしていない身元を明かさせる読みが立つ —— 7.6 は *"does not require the Dedicator to make public an identity that the Dedicator has not made public"* と言い、10.1 の例の通知は *[Name or pseudonym]* を許すので、10.4 だけが身元を求めると扱いが割れる。10.4 の約束の主語も献呈者なので 7.6 の 10 語をそのまま写し、末だけを身元の主に合わせる: 10.4 の約束の文を *"That undertaking binds that Dedicator, is subject to Section 8.2, which does not limit an order to perform it, does not require the Dedicator to make public an identity that those persons have not made public, and imposes nothing upon anyone else."*（+17・T333 は計 +29）。短い案 *"those persons, by name or pseudonym"*（+4・統合）は 10.1 と同じ概念で短いが、仮名を持たない人に実名を求める読みが残る —— 7.6 型はそれも閉じる。逆側: 公にしていない身元の分は、受け手は「外れた」ことだけを知り、誰の分かは判別できない（判別と身元の保護の交換で、7.6 と同じ側）。

**採否（合議・議題 112）**: 採った（語数は CHANGELIST の主表）。

## 164. T334 —— 許諾の保持者が 7.6 の登録の約束を頼れるか（外の PR 8537・統合が閉じた・議題 112 の材料・本文 28）

**文**: 7.6 *"The Dedicator covenants to sign, on request and at the requester's expense, any document that a public register requires for a licence that Section 2.2 or 2.3 gives the requester to be recorded in it."* / 7.4 *"may rely on the covenants in Sections 2.5, 3.1, 5.1, 5.2, 5.3, 5.6, 7.5, and 7.6"*

**形**: 外の PR —— 7.4 に *"A holder of a licence under Section 2.2 or 2.3 may also rely on Section 7.6 for the recording of that licence."*（+22）。

**本文の推し**: **変えない** —— 7.6 の約束の相手は *the requester*（許諾を持つ者）で、7.4 が既に 7.6 を名指す（議題 95 の T248 の節で検討した形）。足すと 7.4 の列と別の 2 つ目の名指しになる（LH-25）。

**逆側**: 7.4 の受益者の列（Work・派生物・Result を受けた者・2.3 の行為で作られた物を得た者）に「許諾の保持者」の語は無い —— ただ 2.2・2.3 の許諾は全ての者が持つ（2.4）ので、受け手はどの読みでも列に入る。

**採否（合議・議題 112）**: 変えない。

## 165. T335 —— 1.6 草案の 45 語を超える文の割合が、出す版 1.4 より高くなった —— 意味を変えずに 6 文を分ける（against #329・B3・OSI の新しいライセンスの基準 4・issue 8638・Claude Duet の PR 8639・2026-12-12）

**文**: 草案（main 785ffbc・5,417 語）の本文（1. DEFINITIONS から END OF TERMS まで）を `measure_clause_clarity.py` の同じ定義で量った値。against #329（審査者が基準 4 の「文法と構文の明晰さ」で長い文を問う）と B3（長さ）が見る数。

| 版 | 文 | 平均語数 | 45 語を超える文 | 最長 | 従属の語を 2 つ以上持つ文 |
| :-- | --: | --: | --: | --: | --: |
| 1.0 | 175 | 26.0 | 10.3% | 81 | 61.1% |
| 1.4（出す版） | 191 | 28.9 | 14.7%（28） | 93 | 60.7% |
| 1.5 | 151 | 22.8 | 6.0%（9） | 58 | 66.7% |
| 1.6 草案 | 182 | 29.6 | 15.9%（29） | 118 | 86.2% |
| 1.6 草案 + この試作 | 189 | 28.5 | 12.7%（24） | 118 | 91.7% |

比べる側（2026-09-28・2026-11-23 の `--fetch` の記録の値・今日は spdx.org が取れず取り直していない）: 平均 OSL-3.0 24.4・MPL-2.0 24.7・CDDL-1.0 25.4・Apache-2.0 31.3・EPL-2.0 34.2、45 語を超える文 CDDL-1.0 10.2%・OSL-3.0 13.4%・MPL-2.0 13.5%（Apache-2.0・EPL-2.0 は 14.7% より上）。`--diff`（1.5 → 1.6 草案）で本文 +1,938 語・45 語を超える新しい文 24。LICENSES/ で 15.9・29.6 を grep して 0 件 —— 記録の無い後退。

**隙**: 草案の 45 語を超える文の割合（15.9%）は出す版 1.4（14.7%）と比べる側のどれよりも高く、平均も 1.4 を越えた。議題 98 の後に足した語（6 回目までの読み）が、1 文の中の but・and・; の継ぎ足しで入った所が多い。

**形**: 意味を変えずに、`but` / `; ` / `, except` の継ぎ目で 6 文を分ける（議題 112 が触れる 1.11・4.2・5.2・5.6・7.2(b)・7.4〜7.6・10.4 と、台帳の開いた行の 2.3・2.5(b)(d)・2.6・8.2(c)・10.2 には触れない）。

- 1.5（51 → 44 + 9・+2）: *"…confers on an author or performer, now or in future, including a right the law declares inalienable."* → *"…confers on an author or performer, now or in future. Moral Rights include a right the law declares inalienable."*
- 2.1（79 → 45 + 40・+6）: *"The Dedicator irrevocably surrenders all Covered Rights, except a share in a co-owned right whose surrender would pass to another holder, until every other holder of that right has applied this Dedication to its share or is bound by it under Section 7.2, for their full term …, and, subject to that exception, places the Work in the public domain …"* → *"Subject to the exception that follows, the Dedicator irrevocably surrenders all Covered Rights, for their full term and any extension, restoration, or revival of any of them, and places the Work in the public domain in each jurisdiction that gives effect to such an act. That exception is a share in a co-owned right whose surrender would pass to another holder, and lasts until every other holder of that right has applied this Dedication to its share or is bound by it under Section 7.2."*
- 2.5(a)（118 → 51 + 23 + 45・+1）: *"…without the Dedicator's agreement, but the Dedicator waives, so far as it can, any right to collect royalties directly from You for the use of the Work, and will identify, …"* → *"…without the Dedicator's agreement. The Dedicator nevertheless waives, so far as it can, any right to collect royalties directly from You for the use of the Work. The Dedicator will identify, in a form that accompanies the Work, the material and the rights it so assigned or entrusted, …"*（次の *"That undertaking is subject to Section 8.2 …"* はそのまま）
- 6.1（54 → 35 + 20・+1）: *"…or the exhaustion of a right, but excludes no licence that the law implies…"* → *"…or the exhaustion of a right. It nevertheless excludes no licence that the law implies…"*
- 9.2（57 → 43 + 13・−1）: *"…while preserving its purpose, but no reformation narrows a permission…"* → *"…while preserving its purpose. No reformation narrows a permission…"*
- 10.1 の例の通知（49 → 16 + 33・±0）: *"…are imposed in respect of it; trademarks, other rights in names, …"* → *"…are imposed in respect of it. Trademarks, other rights in names, …"*

計 +9 語（`measure_clause_overlap.py` の数え方で 5,310 → 5,319・草案の冒頭の数え方で 5,417 → 5,426）。`measure_clause_overlap.py --guard`: 468u の印の欠け 0・468r の状態の語 0・468d の隙の印の失い 0・理由の句 0。`--compare` の照応の候補 20 は、どれも分けた後の文の中で同じ物を指す（2.1 の *their / them / its* は Covered Rights と共有者、2.5 の *it / them* は献呈者と素材と権、6.1 の *It* は 6.1 の第 1 文の主語、9.2 の *it / its* は条項、10.1 の *it* は Work）。§10.7 が 6.1 を名指す文（*"Section 6.1 does not limit the permissions in Sections 10.3 and 10.5"*）は、6.1 の効果を変えないので影響しない。

**本文の推し（Claude Duet の推し）**: 6 つとも採る。45 語を超える文が 29 → 24 になり、割合 12.7% は 1.4（14.7%）より下で、比べる側では CDDL-1.0（10.2%）の次になる。語は +9 で B3（長さ）への費用は小さい。

**逆側**:
- 測る道具は明晰さの代わりの数で、明晰さの判定ではない（against #329 の審査者が見るのは読み手の理解）。分けた文の数え方は `sentences()` の正規表現に依る —— *"Moral Rights include …"* のような短い文は割合を下げるが、読む手間を減らすとは限らない。
- 従属の語を 2 つ以上持つ文の割合は 86.2% → 91.7% に上がる（分けた後の短い文に従属の語が残らず、長い方の文に集まるため）—— この数では悪化と読める。
- 2.1 は *except* の語が消え、例外を後ろの文へ送る。「Subject to the exception that follows」で前の文が例外に従うことは言うが、放棄の文が例外を含まない形で先に完結して読まれる余地（意味の変化と読む人）。1.6 の T229・T313 で共有の持分の扱いを動かした文なので、反例の担当が当てる。
- 6.1 の *nevertheless* と 2.5(a) の *nevertheless* は、元の *but* の対比を残すための語で、+1 ずつの費用。
- 2.5(a) の第 3 文は T331（団体の名を示す約束・+2）が触れる句と同じ —— 両方を採るなら第 3 文が 47 語になり 45 を越える。T331 の採否の後に数え直す。
- 10.1 の例の通知の句（*"are imposed in respect of it;"*）は、凍結した版の本文と記述子のほか、AIO 層（`llms.txt`・`.well-known/llms.txt`・`aio-manifest.json` ほか）が適用の版（1.5）の通知として引く。1.6 を適用の版にする日に、aio-guardian を通して揃える（いまは 1.5 の写しなので変えない）。消える句（*"but excludes no licence that"*・*"dedicator waives so far as"*・*"but no reformation narrows a"*・*"except a share in a"*）を引く記録は `ACD-1.6-CHANGELIST-2.md`・`ACD-1.6-LEGAL-HOLES-CLOSED.md`（LH-13・LH-93）・`ACD-1.6-LEGAL-HOLES.md`（LH-68）に在り、どれも記録で外向きは 0。
- 最長の文（10.4・118 語）と、議題 112 が触れる条の長い文は残る。議題 112 の後に同じ型で当てる。
- 比べる側の値は取り直していない。

**採否**: 読みの間と 7 回目が終わるまで区切り線より下を動かさない（議題 98）ので、この節は 7 回目の後の議題の材料。合議で採否を決める。

## 166. T336 —— 1.12 の「*person* は団体を含む」が *anyone / everyone / someone / whoever* に掛からず、2.4 の *that person* には先行詞が無い（OSI の新しいライセンスの基準 4・OSD 7・issue 8640・Claude Duet の PR 8641・2026-12-12）

**文**: 1.12 *"…; "person" includes an entity; …"*。2.4 *"Everyone holds these licences directly from the Dedicator, whoever supplied the Work, anything derived from it, or a Result, from when the Dedicator applies this Dedication, whether or not that person has yet received any of those things or acted."*

**隙**: 1.12 の規則は語 *person* にしか掛からない。草案（main 785ffbc・5,417 語）の本文（1. DEFINITIONS から END OF TERMS まで）は、権利や義務の主体を *anyone*（12）・*everyone*（2）・*whoever*（2）・*someone*（1）の計 17 か所でも名指す（`grep -o -i -w`・2026-12-12）。1.12 が *person* についてだけ団体を含むと書いたので、書かなかった語は団体を含まないという反対解釈が立つ。団体が入るかで効果が変わる文:

- 2.4 *Everyone holds these licences directly from the Dedicator* —— 直接の許諾（OSD 7 を支える文）。団体の受け手は 2.2 の *You*（1.4・1.12 で団体を含む）からも許諾を得るが、「直接に」を言うのはこの文だけ。
- 4.2 *an offer to everyone* —— 承諾を要する法域で、団体が申込みの相手か。
- 7.4 *Anyone who receives the Work … may rely on the covenants … as intended beneficiaries* —— 第三者のための約束を頼れる者。モデルを訓練する受け手の多くは会社。
- 10.3 *Anyone may apply this Dedication* と 10.5 *Anyone may copy and distribute this text verbatim* —— 9.1（広い読みを取る規則）は *As to the Work* に限り、10.7 が 10.3・10.5 を Work の条件の外に置くので、ここには 9.1 が届かない。会社が自分のコードに ACD を当てる場面（B2 の採用）がこの文に依る。
- 2.5(b) *against anyone who obtains*・2.6 *by anyone who receives*・3.1 *whoever placed it there*・10.2 *to someone who receives it* —— どれも団体を含む読みが意図の読み。

あわせて、2.4 の *that person* は、草案の *that person('s)* 15 か所のうち、同じ文に先行詞になる名詞 *person* を持たない唯一の文である（条ごとに文を分けて数えた・2026-12-12）。先行詞の候補は量化の *Everyone*・*whoever*（供給した者）・*the Dedicator* の 3 つで、供給した者と読むと「供給した者がまだ受け取っていなくても」の意味の薄い文になる。

**形**:
- (a) 1.12 の規則を広げる: *"person" includes an entity* → *"person" includes an entity, and so do "anyone", "everyone", "someone", and "whoever"*（+8）。
- (b) 2.4 の主語: *"Everyone holds these licences"* → *"Each person holds these licences"*（+1）—— *that person* に先行詞を与え、(a) が無くても 2.4 は 1.12 の規則に入る。
- (c) 17 か所の語を *any person* などへ置き換える —— 議題 112 の条（4.2・7.4・10.4）の本文に触れ、+17 前後。採らない。

**本文の推し（Claude Duet の推し）**: (a) と (b) を採る（+9 語）。(a) は 1 か所で 17 か所を覆い、9.1 が届かない 10.3・10.5 を含めて、読み手が 9.1 に頼らずに済む。(b) は基準 4 の文法の点（量化の主語を *that person* で受ける）を閉じる。議題 112 の条の本文には触れない（1.12 の規則が 4.2・7.4 に掛かることは効果の向きとして下に書く）。

**測定**: `measure_clause_overlap.py --compare`（草案 main 785ffbc → (a)+(b)）: 条 +0・語 +9（5,310 → 5,319・草案の冒頭の数え方で 5,417 → 5,426）・重複 +0・先行詞の無い指示語 0 → 0・そろえ残し 0・新しい全称の句 0。`--guard`: 468u の印の欠け 0・468r の状態の語 0・468d の隙の印の失い 0・理由の句 0。照応の候補 4（1.12 の *them*・2.4 の *these / it / those*）は、どれも文の中の同じ物を指す。

**効果の向き（議題 71 の型）**: どの文でも、団体を含めることは許しと約束の相手を広げる側（受け手が得る）。1 つだけ献呈者が与える側に動く —— 10.2 *"to someone who receives it neither on that person's behalf nor under an obligation of confidence"* は、団体に渡したときにも献呈が当たると読ませる。団体を含まない読みでは、会社だけに渡した素材には献呈が当たらない余地が在った。意図の読みと同じだが、変更の一覧に載せるなら向きを書く。

**逆側**:
- 普通の英語の *anyone* は会社を含むと読まれることが多く、9.1 は Work についての多くの文（2.4・2.5(b)・2.6・7.4）を既に受け手に多い読みへ寄せる。反対解釈は弱い論で、+9 語は B3（長さ）への費用。採らない理由として十分か、合議で量る。
- 先例の型: 承認済みのライセンスは受け手を名指すときに団体を明示することが多い —— GPL-3.0 §0 *""Licensees" and "recipients" may be individuals or organizations"*、MPL-2.0 1.12 *""You" (or "Your") means an individual or a legal entity exercising rights under this License"*、Apache-2.0 の *"Legal Entity"* と *"You"* の定義。米国の 1 U.S.C. §1 は *person* と並べて *whoever* も会社を含むと定める —— *whoever* を別に書いたことは、*person* の規則が *whoever* に及ぶと立法者が考えなかった読みを支える。**どれも記憶による引用で、この環境から spdx.org・law.cornell.edu を取れず、写しは取っていない**（採掘が `add_law_snapshot.py` と SPDX の本文で確かめるまで、根拠の列には書かない）。*anyone* の語を 1.12 の型の規則で団体へ広げた承認済みのライセンスの数は数えていない。
- (a) は *automated system* を含めない。1.4 は *You* に自動化されたシステムを含めるが、2.4・7.4 の主体は人と団体で、自動化されたシステムの許しは 1.4 の第 2 文で人に帰る —— 変わらない。
- (b) の *Each person* は外向きの文書が引く *Everyone holds these licences* の言い換えを古くする（`measure_clause_overlap.py` の照合で外向き 5・記録 7 —— 外向きは `ACD-1.0.against.md` 141 の行、`ACD-1.0.review-responses-clauses.md` 42 行、`QUESTIONS-FOR-COUNSEL-LAW.md` 58・97・147 行）。どれも出す版 1.4 か 1.6 の 2.4 の言い換えで、採る commit で直すか、版の名を添える。
- 1.12 は 1.6 の T 番号で動かした行が多い条ではないが、6 回目の法域の読みの草案（e790d68f）にも在る —— 7 回目の読みの草案に入れるなら、議題 98 の順で 7 回目の後の議題に乗せる。

**採否**: 読みの間と 7 回目が終わるまで区切り線より下を動かさない（議題 98）ので、この節は 7 回目の後の議題の材料。合議で採否を決める。§165（T335・PR 8639）と同じ file の末尾に足すので、後に merge する側が節の順を揃える。

## 167. T337 —— 2.2 と 7.1 が「この献呈の目的」を中身の違う 2 つの文で言い切る（T273 の採用の後に生じた衝突・OSI の新しいライセンスの基準 4・issue 8789・Claude Duet の PR 8790・2026-12-12）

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

## 168. T338 —— 10.2 の救う文（T198）が授権を受けた者の置いた著作権表示・留保の文を救わない（台帳 LH-121・HIGH・7 回目の法域の読み（議題 92・98・2026-12-13・草案 main 344d94e2・5,511 語） 内部 H2・議題 113 の材料・本文 28）

**文**: 10.2 *"a copyright notice, or a statement that rights are reserved, that the Dedicator placed and that names no other licence or terms puts nothing under other terms"*（T198）と、同じ条の *"a narrower notice that the Dedicator, or another with the Dedicator's authority, placed"*（T256）・*"Such a notice, placed by a Dedicator, or another with the Dedicator's authority"*（T321）

**隙**: 救う文だけが授権の語を持たない —— 反対解釈で、社員の editor の定型（「Copyright Acme. All rights reserved.」）が救いの外の狭い通知になり、file ごと外れる。議題 97 の T256 と議題 111 の T321 の追い漏れ。

**形**: 救う文の *that the Dedicator placed* を *"that the Dedicator, or another with the Dedicator's authority, placed"*（+6・同じ条の 2 か所と同じ語）。

**本文の推し**: 採る（同じ条の 3 つ目の同じ語・LH-83 の型で 9.1 に頼らず語で閉じる）。

**逆側**: 授権を受けた者が意図して file を外したいときは、他の条件を名指すか *instead of* と書く（10.2 の今の線）—— 外す道は残る。

**採否（合議・議題 113）**: 採った（語数は CHANGELIST の主表）。

## 169. T339 —— 7.2(b)・7.5 が 2.5(b) の第 2 の肢（行使できる請求）と出願の段に届かない（台帳 LH-122・LH-117（HIGH・読みの回の外）・7 回目の法域の読み（議題 92・98・2026-12-13・草案 main 344d94e2・5,511 語） 席 3 M1・席 4 M1・内部 M1・外の PR 8692・8665・議題 113 の材料・本文 28）

**文**: 2.5(b) *"and any claim of a patent that the Dedicator is entitled to enforce"* / 7.2(b)・7.5 *"a Patent Claim that Section 2.5(b) reaches"* / 1.7 *"claims of patents that the Dedicator owns, solely or jointly, or controls"*

**隙**: (i) 献呈者が所有も支配もしないが行使できる請求（排他的実施権者・専用実施権者）は Patent Claim でないので、その実施権を譲ると 7.2(b)・7.5 が届かない（LH-122）。(ii) 出願中に特許を受ける権利を譲ると、献呈者は特許を一度も所有も支配もしないので 1.7・2.3・7.2(b)・7.5 のどれも届かない。公開から登録までの補償金の請求も 2.5(b) の *would infringe* の外に落ちうる（LH-117）。

**形**: (a) 7.2(b)・7.5 の列を *"a Patent Claim, or a claim of a patent or a right to enforce one, that Section 2.5(b) reaches"*（各 +11・席 3 の形・ドシエ）。(b) 1.7 に出願の段を入れる —— *"claims of patents, and claims in applications for patents, that the Dedicator owns …"*（+6）と、2.5(b) の末に *"or that, while an application is pending, would give rise to a right to compensation"* の型（+14 前後）。

**本文の推し**: (a) を採る（3 席が独立に）。(b) は別の試作として測る —— 出願の段の権利は国で性質が違う（日 特許法 33・34 条・EPC 71〜74 条・米 35 U.S.C. 154 条 (d)）。

**逆側**: 献呈者に重い（行使の権を譲るたびに服させる）。出願の語を足すと、出願の権利の譲渡の方式（日 34 条 4 項の届出など）を 7.5 の約束が呼び込む。

**見直し（議題 113・ドシエの反例と機械層の測り・2026-12-13）**: (a) の語は席 3 の形 *"a Patent Claim, or a claim of a patent or a right to enforce one, that Section 2.5(b) reaches"*（各 +12・計 +24）。7.2⇄7.5 の片落ち 0（機械層）。(b) 出願の段は上限（議題 114）の余白に入らないので、この議題では足さない —— LH-117 は errata で開示する側（逆側: 出願中の譲渡 1 つで特許の許諾を外せる読みが残る）。

**採掘の条件（議題 113 の票・c1・2026-12-13）**: (b)（出願の段・LH-117）を errata で開示するときは、法源を書き分ける —— EPC 71〜74 条（出願の移転・実施許諾・準拠法 —— `rounds/2026-12-13-epc-71-74-application-transfer-licence-law-applicable-snapshot.txt`）と 35 U.S.C. 154 条 (d)（公開された出願の仮の権利 —— `rounds/2026-12-13-us-35-usc-154-d-provisional-rights-snapshot.txt`）は写しが在り、日本の特許法（65 条の補償金の請求）は e-Gov の権限で閉じていて写しが無い。

**採否（合議・議題 113）**: (a) を採った（語数は CHANGELIST の主表）。(b)（出願の段・LH-117）は語数の上限（議題 114）に入らないので errata で開示する。

## 170. T340 —— 1.11 の討議だけの除外は印も置く所も要さない（台帳 LH-123・7 回目の法域の読み（議題 92・98・2026-12-13・草案 main 344d94e2・5,511 語） 席 1 #8・内部 M9・議題 113 の材料・本文 28）

**文**: 1.11 *"Material is excluded if it is sent for discussion only"* / 同じ条の *"Material that a person marks, when it is submitted, in the material or in a record published with it, as not being a Contribution"*（T327）

**隙**: merge された patch について寄与者が後から「討議だけだった」と言えば外れる読み —— T327 の印と揃わず、下流は判別できない。

**形**: *"Material is excluded if it is marked, when it is sent, in the material or in a record published with it, as being for discussion only"*（+14 前後・T327 と同じ置き場所）。

**本文の推し**: 採る（T327 と対）。

**逆側**: 討議の場の断片に印を求めると、印の無い断片が寄与の向きへ倒れる（送り手に重い）—— 1.11 の *submitted for inclusion* の要件が討議を外す読みで足りるかと並べて合議。

**見直し（議題 113・ドシエの反例と機械層の測り・2026-12-13）**: 語は *"Material is excluded if it is marked, when it is sent, in the material or in a record published with it, as being for discussion only"*（+16・機械層）。

**採否（合議・議題 113）**: 採った（語数は CHANGELIST の主表）。

## 171. T341 —— 意匠権が 1.6 の列挙にも除外にも無い（台帳 LH-124・7 回目の法域の読み（議題 92・98・2026-12-13・草案 main 344d94e2・5,511 語） 席 3 M9・議題 113 の材料・本文 28）

**文**: 1.6 *"sui generis database rights, rights against unfair extraction, and any similar right"* / 1.12 *"\"patent\" includes a utility model"*

**隙**: open hardware の CAD の file に在る献呈者の意匠が、Work の中の権利でなく製品の上の権利と読まれると、2.1〜2.3 が届かず 2.5(d) の約束だけが残る。

**形**: (a) 1.6 の列に *"registered and unregistered design rights"*（+5・席の案）。(b) 1.12 を *"\"patent\" includes a utility model and a registered design"*（+3・ドシエの反例の推し）—— 登録意匠を特許の側で受け、未登録は 1.6 の *any similar right* で受ける。(c) 変えない。

**本文の推し**: (b) を推す（ドシエの反例を受けて (a) から改めた）—— (a) だと米国の意匠特許は *patent rights* の除外で 2.3 の許諾、EU・日本の登録意匠は 1.6 で放棄と、同じ意匠の扱いが法域で割れる。(b) は登録意匠を全ての法域で特許の側（2.3・2.5(b)）に寄せる。

**逆側**: 列に足すと、列に無い他の権利（半導体の回路配置など）を反対解釈で外す種になる（T153 の理由）—— *and any similar right* が残るので弱い。

**見直し（議題 113・ドシエの反例と機械層の測り・2026-12-13）**: **(b) は請求項の無い登録意匠を 2.3 に入れない**（ドシエの自分の案への反例: 2.3 が届くのは *claims of patents* で、EU・日本の登録意匠は請求項を持たない —— 機械層も Patent Claim の数えに連れないと測った）。**改めた推し (c)**: 1.12 を *"\"patent\" includes a utility model and a registered design, and the design that a registered design protects is its claim"*（+15）—— 1.6 の *exclude patent rights* で登録意匠を放棄の外に出し、請求項を言うので 1.7・2.3・2.5(b)・7.2(b)・7.5 の *claim* が受ける。

**採否（合議・議題 113）**: 採った（語数は CHANGELIST の主表）。

## 172. T342 —— 5.1 が義務だけを禁じ、4.1 の条件・制限と揃わない（台帳 LH-125・7 回目の法域の読み（議題 92・98・2026-12-13・草案 main 344d94e2・5,511 語） 内部 M2・議題 113 の材料・本文 28）

**文**: 5.1 *"impose, in respect of the Work, or of any Result by reason of its being a Result, an obligation that this Dedication does not itself impose"* / 4.1 *"imposes no condition, obligation, or restriction"* / 8.2(c) *"for imposing an obligation in breach of Section 5.1"*

**隙**: 義務でないアクセスの条件（例: model を学習させたことのない account だけが download できる）が 5.1 の外に落ちる。

**形**: 5.1 と 8.2(c) を *"a condition, obligation, or restriction"*（各 +4）。

**本文の推し**: 採る（4.1 と同じ語）。

**逆側**: 5.5 の献呈者自身の役務・素材の条件の除外と境を引き直す要 —— 5.5 は 5.1 を名指して外すので、広がった 5.1 の目的語にもそのまま掛かる。

**見直し（議題 113・ドシエの反例と機械層の測り・2026-12-13）**: 5.1 と 8.2(c) の語は各 +3（機械層）。5.5 は条番号で 5.1 を外すので、広がった目的語にも掛かる。

**採否（合議・議題 113）**: 採った（語数は CHANGELIST の主表）。

## 173. T343 —— 写しを取ること（自動の収集）が 5.6 の「写しでできること」に入るか（台帳 LH-126・7 回目の法域の読み（議題 92・98・2026-12-13・草案 main 344d94e2・5,511 語） 席 2 #13・議題 113 の材料・本文 28）

**文**: 5.5(b) *"other than as to a copy of the Work that the service provides"* / 5.6 *"restrict what may be done with that copy"*

**隙**: 利用規約という契約で写しの取得を禁じ、知的財産の権利が無くても契約で縛る読み。

**形**: 5.6 を *"restrict obtaining that copy, by automated means or otherwise, or what may be done with it"*（+9 前後・席の案）。

**本文の推し**: 合議 —— 取得の手段の条件（負荷・認証）と取得そのものの禁止を分けるか。T342（LH-125）と同じ境目（写しを渡す部分の運用の限り）なので 1 つの議題で決める（ドシエ）。

**逆側**: 献呈者の役務の運用を守る条件まで外す向き。

**見直し（議題 113・ドシエの反例と機械層の測り・2026-12-13）**: ドシエの推し —— 5.6 の席の案でなく **5.5(b) の末に *", other than a term that limits only the rate or technical means of obtaining that copy and imposes no condition, obligation, or restriction on its use"*（+26）**（T342 が入ると、規約の取得の禁止は 5.5(b) の *other than as to a copy* で 5.1 に戻る読みが強くなり、残る問いは速度・認証の限りだけ）。**上限（議題 114・5,644 語）**: これを足すと議題 113 の後の草案は 5,654 語で上限を越える —— **この議題では足さず、errata で開示する**（LH-126 は読みの回で数えない行）。逆側: 規約の取得の禁止が 5.5(b) で 5.1 に戻る読みに頼る（T342 の後に強くなる）。

**採否（合議・議題 113）**: 採らない —— 語数の上限（議題 114）に入らないので errata で開示する。

## 174. T344 —— 5.6 の回避の力の放棄（T312）が「許しの行使で行う回避」に限られ、空になる読み（台帳 LH-127（列 2 の開け直しの候補・弱い）・7 回目の法域の読み（議題 92・98・2026-12-13・草案 main 344d94e2・5,511 語） 内部 M3・議題 113 の材料・本文 28）

**文**: 5.6 *"to the extent the circumvention is effected by exercising, as to what is the Work, a permission this Dedication gives"* / 5.2 *"for the purpose of any use"*

**隙**: 回避そのものは許しの行使でないと読むと、放棄の働く場面が空になる。

**形**: (a) *"is for the purpose of exercising"*（±0・席の案）。(b) 変えない —— GPL-3.0 §3 と同じ語（前例・議題 111 の 5 人の一致）。(c) ドシエの案 —— *"to the extent the circumvention gives access only to what is the Work, in order to exercise a permission this Dedication gives"*（範囲と目的の両方・+3 前後）。

**本文の推し**: 合議 —— 前例の語の利と読みの割れの交換。本文は (c) 寄り（ドシエの反例）: 目的だけの (a) は幅が広がり、(b) は割れが残る。(c) は範囲（Work だけを開く回避）で限り、目的で働かせる —— GPL-3.0 の *effected by exercising* の骨組みは崩れる。

**逆側**: (a) は製品の Work でない部分の回避まで「Work を取り出す目的」と言い張れる幅を広げる（T312 が限りを置いた理由）。

**見直し（議題 113・ドシエの反例と機械層の測り・2026-12-13）**: (c) の *gives access only to what is the Work* は、Work と別の素材を一緒に包む手段（電子書籍の容器など）の回避で *only* に当たらず放棄が働かない（ドシエの自分の案への反例 —— T312 の *as to what is the Work* は効果の範囲で限ってこれを避けていた）。**改めた推し (d)**: *"to the extent the circumvention is done in order to exercise, as to what is the Work, a permission this Dedication gives"*（+2）—— 目的で働かせ、範囲は T312 のまま。GPL-3.0 §3 の骨組みからの離れは *effected by* → *done in order to* の 1 か所。逆側: 前例の語の利を手放す。

**採掘の条件（議題 113 の票・c2・2026-12-13）**: 逆側に足す —— 今の *effected by exercising* は承認済みの GPL-3.0・LGPL-3.0・AGPL-3.0 の 3 本の語（GPL-3.0 §3 *"to the extent such circumvention is effected by exercising rights under this License with respect to the covered work"*）で、(d) の *done in order to exercise* に替えると、その前例から外れる。審査者は前例の語との違いを理由として読むので、外れる理由（目的で働かせる —— Work と別の素材を一緒に包む手段でも放棄が働く）を errata ではなく変更の説明（CHANGES）に書く。

**採否（合議・議題 113）**: 採った（語数は CHANGELIST の主表）。

## 175. T345 —— 5.4(a) が 2.3 に結んだまま —— 主張しないと約束した請求を課金の根拠にできる（台帳 LH-128・LOW・7 回目の法域の読み（議題 92・98・2026-12-13・草案 main 344d94e2・5,511 語） 内部 L5・議題 113 の材料・本文 28）

**文**: 5.4(a) *"a claim for patent infringement outside what Section 2.3 reaches"* / 2.5(b) *"whether or not the Dedicator controls it"*

**隙**: 所有するが支配しない請求を利用規約の課金の根拠にすること（主張でない契約の義務）が 5.1 の外に残る。

**形**: *"outside what Sections 2.3 and 2.5(b) reach"*（+2）。

**本文の推し**: 採る（LH-51・T318 の許諾と約束の枝を 5.4(a) でも同じに）。

**逆側**: 受け手に広い・献呈者に重い。

**採否（合議・議題 113）**: 採った（語数は CHANGELIST の主表）。

## 176. T346 —— 4.1・4.4・5.1 に *anything derived from it* が無い（台帳 LH-129・7 回目の法域の読み（議題 92・98・2026-12-13・草案 main 344d94e2・5,511 語） 席 4 M6（fable）・議題 113 の材料・本文 28）

**文**: 4.1・4.4 *"in respect of the Work or of any Result"*・5.1 *"in respect of the Work, or of any Result"* / 2.3・2.4・9.1 の並び *"the Work, anything derived from it, or a Result"*

**隙**: 手で作った翻案について、条件を課さない（4.1）・望みを条件にしない（4.4）・副次の手段で義務を課さない（5.1）が及ばないと読ませる反対解釈。

**形**: (a) 3 条に *", anything derived from it,"* を足す（各 +4）。(b) 1.12 に *"a reference to the Work includes anything derived from it"*（席の案）。

**本文の推し**: (a) を推す —— (b) の定義の一括は *the Work* を翻案と区別して使う所（5.6 第 2 文 *remains the Work*・2.6 の末）の意味を動かし、2.1 の放棄を献呈者自身の後の翻案の権利まで広げる（ドシエの反例）。

**逆側**: 語が 3 か所で増える（+12）。9.1（T242）が既に受け手の読みを選ぶ —— LH-83 の型（語で閉じる）に揃えるかの選び。**語形の辞書の測り（`phrase_variants.py`・機械層の PR 8812・main 5,511 語）**: Work と Result の言い方は 4 つ（*Work or Result* —— 1.12・2.5・4.1・4.4・5.4／*Work, anything derived from it, or Result* —— 2.4・2.6・7.4・9.1／*…, and Result* —— 2.3／*Work, or Result* —— 5.1）。(a) を当てると **3 つに減る**（5.1 の型が消え、4.1・4.4・5.1 が 2.4 の型へ）。残る *Work or Result*（1.12・2.5・5.4）は 1.12 の *use of the Work or of a Result*・2.5(a) の *any use of the Work or of any Result* で、*use* の定義（T241・T263）が翻案の行為を含むので揃えなくてよい。`--compare` の「試作が持ち込んだ言い方の揺れ」は 0。

**採否（合議・議題 113）**: 採った（語数は CHANGELIST の主表）。

## 177. T347 —— 4.2 の申込みに条件を付けて答えた者は、後に元の申込みを承諾できない（台帳 LH-116・LOW（読みの回の外）・外の PR 8719・議題 113 の材料・本文 28）

**文**: 4.2 *"can be accepted for the full term of each right it concerns, including a right on which rests a claim it concerns"*（T326）

**隙**: 条件や変更を付けた答えが拒絶とみなされ（日 民法 528 条の型）、その人に対して申込みが失効する読み。

**形**: 4.2 の末に *"A response that proposes different terms does not end the offer."*（+10 前後）。

**本文の推し**: 採る（T326 の目的 —— 申込みが開いたままであること —— と同じ線）。

**逆側**: 拒絶の法の効果を語で外せるかは各法（法の層・写しは 525〜527 条まで）。

**見直し（議題 113・ドシエの反例と機械層の測り・2026-12-13）**: 語は *"A response that proposes different terms does not end the offer."*（+11 —— 前の見直しの +10 は数え違い）。

**採否（合議・議題 113）**: 採った（語数は CHANGELIST の主表）。

## 178. T348 —— 5.4(a) の例外の例外が請求だけを挙げ、義務の側の対が無い（台帳 LH-118（読みの回の外・MEDIUM）・外の PR 8781・議題 113 の材料・本文 28）

**文**: 5.4(a) *"other than a claim that rests only on retaining a notice that came with the Work, on omitting attribution, or on nominative reference that Section 6.2 describes"* / 5.4(b) *"or an obligation not to make a false representation"*

**隙**: 商標の別の契約で、出所を偽らない派生版にも原作者の名の表示を強いる義務が、5.4(a) の「商標の権利の下でする行為」として 5.1 の外に残りうる。

**形**: *"other than a claim or obligation that rests only on …"*（+2）。

**本文の推し**: 採る（5.4(b) と対・LH-99・T296 の隣）。

**逆側**: 商標の正当な使用条件（混同を防ぐ表示）まで 5.1 の内に入れる読み —— *rests only on* の限りが受ける。

**見直し（議題 113・ドシエの反例と機械層の測り・2026-12-13）**: ドシエの形 —— *"…, or on nominative reference that Section 6.2 describes, or an obligation not to do any of those things"*（+10）（「義務が指示的な使用に基づく」は語が噛み合わない）。

**採否（合議・議題 113）**: 採った（語数は CHANGELIST の主表）。

## 179. T349 —— 5.4(c) の主語と掛かり（台帳 LH-119（読みの回の外・MEDIUM）・外の PR 8777・議題 113 の材料・本文 28）

**文**: 5.4(c) *"a payment You agreed to make for providing a copy or for a service that is not permission to use the Work"*

**隙**: 写しを渡すのが献呈者か You か、末の *that is not permission to use the Work* が service だけか両方かが語で決まらない —— You の配布の対価と読むとロイヤルティの型を 5.1 の外に置く。

**形**: *"a payment You agreed to make to the Dedicator for a copy that the Dedicator provides, or for a service, that is not permission to use the Work"*（+8 前後）。

**本文の推し**: 採る（主語と対象を言う）。

**逆側**: どの読みでも You が自分で約した支払いに限る —— 約していない第三者には当たらない。

**見直し（議題 113・ドシエの反例と機械層の測り・2026-12-13）**: ドシエの形 —— *"a payment You agreed to make for a copy that the Dedicator provides or for a service of the Dedicator, in either case not for permission to use the Work"*（+8）—— 末の句の掛かりを割らない。

**採否（合議・議題 113）**: 採った（語数は CHANGELIST の主表）。

## 180. T350 —— 未成年者の寄与の献呈（台帳 LH-120（読みの回の外・LOW）・外の PR 8700・議題 113 の材料・本文 28）

**文**: 10.4 *"Each person who made and submits a Contribution … applies this Dedication to it"*

**隙**: 法定代理人の同意の無い未成年者の献呈は効かないか取り消しうる（独 BGB 107・108 条の型）。

**形**: 変えない —— 行為能力は各法（法の層）。

**本文の推し**: 変えない。

**逆側**: 取り消されると、その寄与の分の献呈が外れ、下流は判別できない —— 10.4 の示す約束が受けるかは場の運用。

**採否（合議・議題 113）**: 変えない。

## 181. T351 —— 8.1 末文の保守の文が頭の句の外（台帳 外の PR 8749（統合の表 B・本文へ）・外の PR 8749・議題 113 の材料・本文 28）

**文**: 8.1 *"The Dedicator has no duty to maintain, support, or defend the Work, or to continue to make it available."*（頭の *TO THE FULLEST EXTENT THE LAW PERMITS* の外の文）

**隙**: 保守の義務を否む末文は、法が保守の義務を課す所でも言い切る —— 受けるのは 2.7 だけ。

**形**: 末文の頭に *"To the fullest extent the law permits, "*（+6）。

**本文の推し**: 採る（同じ条の頭の句と揃える）。

**逆側**: 語が増える —— 2.7 が既に受けるので効果は同じ見込み。

**採否（合議・議題 113）**: 採った（語数は CHANGELIST の主表）。

## 182. T352 —— Covered Rights の側に、制限が解けた後に許諾が効く時点の語が無い（台帳 外の PR 8770（統合の表 B・LOW・本文へ）・外の PR 8770・議題 113 の材料・本文 28）

**文**: 1.6 *"every right in the Work that the Dedicator holds or may come to hold"* / 1.7 *"when the Dedicator applies this Dedication or at any later time"*

**隙**: 先の排他的許諾が終わって献呈者の権利が自由になった時に、許諾が効く時点を言う語が無い。

**形**: 変えない —— 1.6 の *may come to hold* が「持つ時」を受け、2.4 *"from when the Dedicator applies this Dedication"* が許諾を立てる。

**本文の推し**: 変えない。

**逆側**: 先の排他的許諾の間は、受け手は 7.2(b) の外の先の実施権者に縛られない献呈者の約束だけを持つ —— 時点の割れは法の層。

**採否（合議・議題 113）**: 変えない。

## 183. T353 —— 2.7 の列は *disclaimer* で、8.2 の責任の制限を名指さない（台帳 外の PR 8696（統合の表 B・本文へ）・外の PR 8696・議題 113 の材料・本文 28）

**文**: 2.7 *"Each surrender, grant, permission, waiver, consent, authorisation, withdrawal, disclaimer, and covenant in this Dedication is given in its own right"*

**隙**: 8.2 の責任の制限は *disclaimer* と別の語で、2.7 の独立の列に入らないと読む余地。

**形**: 2.7 の列に *"limitation"*（+1）を足す。

**本文の推し**: 採る（8.1 の否認と 8.2 の制限を同じ扱いに）。

**逆側**: 2.7 の列が長くなる —— 9.2 の切り離しが 8.2 を受けるので効果は同じ見込み。

**議題 113 の束と上限（本文 28・2026-12-13・確定の道具の size()）**: 採る推しの全部（T338・T339 (a)・T340・T341 (c)・T342・T344 (d)・T345・T346 (a)・T347・T348・T349・T351・T353）で **+117 → 5,628 語**（上限 5,644 まで余白 16）。T343 を足すと 5,654 語で越えるので errata へ。T339 (b)（出願の段・LH-117）も errata へ。T350・T352 は変えない。数えに入る 7 行（LH-121〜125・127・129）は全部語で閉じる。

**採否（合議・議題 113）**: 採った（語数は CHANGELIST の主表）。

## 184. T354 —— 一部の人だけの除外を示す約束が、名の無い者（権限を与えた使用者）の分も外れたことを言わせない（台帳 LH-130・Hermes の issue 8823・jurisdictions の PR 8829・議題 113・本文 28）

**文**: 10.4 *"…, and, where it is excluded only as to some persons, those persons, in a form that accompanies the Work, so that a person or an automated system can determine what this Dedication does not cover"* と T333 の 2 文（*"does not require the Dedicator to make public an identity that those persons have not made public"*・*"…by the name, pseudonym, or other identifier under which they submitted the material"*）

**隙**: 1.11 の非寄与の印は *"as to any person with whose authority that person marks it"* と、権限を与えた者（職務著作の使用者 —— 17 U.S.C. 201 条 (b)・著作権法 15 条 2 項）の分も外す。その者には提出の識別子が無く、公にしていない身元を示す義務も無い —— 下流は「提出した人の分だけが外れた」と読み、使用者の分も外れていることを判別できない（10.4 の目的句と張る）。1.4 は除外を素材ごとに決めるので、この割れは 1.6 の人ごとの除外（T313）で生じた。

**形**: (a) 台帳の案 *"and, where a person so excluded is not identified, that the material is also excluded as to a person not identified"*（+17 前後）。(b) *"…, those persons, or that some of them are not identified, …"*（+8）。(c) **ドシエの反例の形** *"…, those persons, and whether any of them is not identified, in a form that accompanies the Work, …"*（+8・確定の道具の size()）。

**本文の推し**: (c)。(b) の *or* は選びを与え、名指しの約束を飲み込む —— 識別子の分かる人まで名指さず「一部の人は示していない」とだけ書いて約束を果たせる読みが立つ（ドシエの反例・統合も賛成）。(c) は名指しを残し、名の無い者が居るかを必ず言わせ、居ないときも「居ない」と言わせる。動詞は 10.4 の *will identify* を共にし、468ah は 10.4 の *identify* の order のまま 0（機械層）。(a) は (c) の倍の語で、上限（議題 114・余白 8）に入らない。

**逆側**: 誰の分かは分からない（身元の限り —— 7.6 型 —— を保つための代価）。献呈者の書くことが 1 つ増える。*identify whether* は *identify* に節を取らせる言い方で、*state whether* より 1 語短いが硬い。

**採否（合議・議題 113）**: 採った（語数は CHANGELIST の主表）。

## 185. T355 —— 法的な効果を変えずに語を詰める 7 つ（束 4（長さ）の 3 つ目の試作・オーナーの依頼 2026-12-13・Claude Duet の issue と PR・番号は仮で、本文が割り振り直してよい）

**依頼**: オーナー 2026-12-13「ACD-1.5.txtとACD-1.6-DRAFT.txtは両方ともに10.7までなのに、法的な改善の反映の度に文字数が増えたの？ 同じ内容でも言い回しや記載の仕方などの様々な方法で幾らでも数を減らし、内容は同等以上を維持する方法は幾らでもあります。」

**実測（草案 main e566bc8・5,636 語・区切り線より下・`_lib_draft_counts.length_sites` と同じ数え）**: 1.5 の 3,479 語から +2,157 語。条の構成は同じ（1.5 の 52 条に 7.5・7.6 を足した 54 条）。増えた語の 9 割（+2,000）は束 L（法の隙の読み 1〜7 回目と外の材料）で、1 件ずつ足した語が積み上がった。長さを取り返す束 4（T217・T218）は 2026-12-05 に試作と反例まで進んだが、合議にかからないまま束 L が続いた（主表の「束 L の語数と隙の重さ」の節の「束 4 で取り返せるかは、その測りが出るまで言えない」のまま）。条ごとの増分の上位: 2.5 +257・10.4 +238・10.2 +216・4.2 +109・7.2 +113・5.6 +101・1.11 +93・2.3 +76・7.5 +76（新しい条）・7.6 +70（新しい条）。

**形（7 つ・どれも T335〜T337 の文〔1.5・2.1・2.5(a)・6.1・9.2・10.1 の例・1.12・2.4・2.2 末文・7.1〕には触れない）**:

| # | 条 | Before | After | 語 | 効果が同じか強まる理由 |
| --: | :-- | :-- | :-- | --: | :-- |
| 1 | 1.2 | *"…and every separable part of it, including software, documentation, data, and media."* | *"…and every separable part of it."* | −6 | *including* の列は例示で、1.12 が *include* を限らないと定める。*in any medium and form, and every separable part of it* が列の各物を既に含む（T218 #1・ドシエの目利き 2026-12-05 で「消す」） |
| 2 | 1.6 | *"…anywhere in the world, now or in future, whether or not presently known or subsisting."* | *"…anywhere in the world, whether or not presently known or subsisting."* | −4 | *holds or may come to hold* が今と将来の保有を、*whether or not presently known or subsisting* が未知・未発生の権利を受ける（T218 #6）。末文（T320 の時の限り）は変えない |
| 3 | 1.7 末文 | *"A claim that the Dedicator owns, solely or jointly, when the Dedicator applies this Dedication or at any later time remains a Patent Claim after the Dedicator ceases to own it."* | *"A claim that the Dedicator so owns remains a Patent Claim after the Dedicator ceases to own it."* | −13 | *so* は同じ条の第 1 文の *owns, solely or jointly, … when the Dedicator applies this Dedication or at any later time* を受ける。単独か共有か・時の限り（適用の前だけの所有は入らない）・control を含めない、の 3 つが同じ |
| 4 | 2.3 柱書 | *"…controls when this Dedication is applied or when the Dedicator later acquires it or at any later time controls it, and…"* | *"…controls when this Dedication is applied or at any later time, and…"* | −9 | 取得の時は「後のいずれかの時」の 1 つなので、*when the Dedicator later acquires it* は *at any later time* の部分集合（T260 が *first controls* を *at any later time controls* に替えた時の残り）。動詞 *controls* は文の頭の 1 つが両方の時に掛かる —— 1.7 第 1 文 *when the Dedicator applies this Dedication or at any later time* と同じ形。取り戻した支配（LH-28 の内部 12）も *at any later time* が受けるまま |
| 5 | 2.5(b) | 2 つ目の *"…and that such an act would infringe as paragraph (a) or (b) of Section 2.3 states, in respect of any such act,…"* | *"…and that such an act would so infringe, in respect of any such act,…"* | −8 | *so* は同じ段の直前の *would infringe as paragraph (a) or (b) of Section 2.3 states* を受ける。因果の限り（1.6-56 が狭めた範囲）は同じ |
| 6 | 4.3 | *"…on any terms You choose, including terms incompatible with this Dedication. Those terms govern what You give and do not narrow what the Dedicator gives. Section 4.3 does not permit…"* | *"…on any terms You choose. Section 4.3 does not permit…"* | −20 | *any terms* は相容れない条件を含む（1.12 の *include* と同じく例示を足しても広がらない —— T218 #38）。献呈者の許しが狭まらないことは 2.4 *"Everyone holds these licences directly from the Dedicator, whoever supplied the Work…"* と 7.1 *"Nothing in it lets a further term or restriction … narrow what it gives"* が言う（T218 #39・議題 87 の後で重なった） |
| 7 | 7.2(b) | *"any person to whom a Covered Right, a Patent Claim, or a claim of a patent or a right to enforce one, that Section 2.5(b) reaches, or a right on which rested, when it was transferred or licensed, a claim that Section 2.5(d) reaches, or, to the extent that Section 5.6 limits it, a right in material that Section 5.6 describes, is, after this Dedication is applied, transferred, …"* | *"any person to whom a right or claim that Section 7.5 describes is, after this Dedication is applied, transferred, …"* | −49 | 7.5 は同じ列（*a Covered Right, a Patent Claim, or a claim of a patent or a right to enforce one, that Section 2.5(b) reaches, or a right on which rests, when it is transferred or licensed, a claim that Section 2.5(d) reaches, or, to the extent that Section 5.6 limits it, a right in material that Section 5.6 describes*）を持つ。2.5(d) の肢の時点は 7.5 でも「譲渡・許諾の時」で、5.6 の肢の *to the extent* も 7.5 の列の項の一部として 7.2(b) へ入る。**強まる側**: 列が 1 か所になり、7.2(b) と 7.5 がずれる道が無くなる（議題 112 の T329 が「同じ句で」と揃え、議題 113 の T339 が両方に +24 を足した —— 次に E106 の出願の語を足すときも 1 か所で済む） |

計 **−109 語**（5,636 → 5,527・上限 5,644 の余白 8 → 117）。条の数は 54 のまま。

**測り（Claude Duet・2026-12-13）**: `sync_stated_counts.py --apply` で外向きの数を揃えた。入口の文の長さは平均 30.4 → 30.0、45 語を超える文の割合は 17.4% → 17.5%（短い文を 1 つ消したので割合は少し上がる —— 長い文は 1 つも増えていない）。7.2(b) の文は 70 語前後から 41 語へ縮む。

**見送ったもの（理由つき）**:
- 3.2 の *"You need not determine which parts of the Work are so generated, and no permission given here depends on the answer."* を *"You need not determine which parts are so generated."* に（−12）—— Check 468d が §3 の隙の中身（B10 の立証 `gap-measurements.md` が依拠する句）として守る。変えるなら register B10 の主張を同時に書き換える議題が要る。
- 6.4 末文 *"Section 2.5(d) is a promise not to assert; it grants no such permission."*（−13・T218 #56）—— Check 468u が効果の根拠の句として守る（CLARITY-TRIAL 試作 e の効果の保存）。
- T218 #20（2.2 の *and sublicense*・−1）—— 2.4 の *sublicensable* が受けるが、MIT 型の許諾の列に慣れた審査者が探す語。1 語の得より明示を採る。
- T218 #59（7.1 の *and that reliance is its purpose*・−6）—— T337（議題 115）が持つ。
- T217 (a′)（*Work-Based Material* の定義で 3 つ組を寄せる）—— いまの草案で *the Work, anything derived from it, or any Result* の形は 9 か所（2.3・2.4・2.6・4.1・4.4・5.1・7.4・9.1 ×2）。寄せると正味 −30 前後の見込みだが、新しい定義の語が 1 つ増え、2.4 の文は T336 が触れ、468u の目印 3 句が動く。合議で決める大きさの変更なので、材料として残す。
- 10.2 の授権の句（*or another with the Dedicator's authority* が 4 回・*that person's* が 1 回）を 1 つの規則に寄せる（−14 前後）—— T338 が授権の語の欠けを 1 か所ずつ閉じたばかりで、規則の形が 10.2 の他の文（他人の通知を渡すだけの文 ほか）に掛かる範囲を反例で確かめていない。
- *"is subject to Section 8.2, which does not limit an order to perform it"* の 3 回（2.5(a)・7.6・10.4）を 8.2 に 1 回で寄せる（−13 前後）—— 2.5(a) の undertaking は 8.2(c) の *in breach of Section 2.5* に入るのでその文が効果を運ぶ。寄せる形は 8.2(c) の範囲を書き換えることになり、2.5(a) の文は T335 が触れる。
- 10.2 の *"puts nothing under other terms"* の 3 回を 1 文に（−4 前後）—— 寄せると後ろの関係節 *that the Dedicator … placed* が留保だけの通知にも掛かる読みが立つ（いまは誰が置いても何も外さない）。

**逆側**:
- *so owns*・*so infringe*・*a right or claim that Section 7.5 describes* は、読み手に同じ条の前の句か 7.5 を引かせる。語は減るが、1 文で完結しない。7.2(b) は「縛られる人」の文で 7.5 は「献呈者の約束」の文なので、前者が後者の列を借りる形になる（列の置き場所としては、約束の側 7.5 が列を持つ方が 8.2(c) の *in breach of Section 7.5* とも揃う）。
- 4.3 の *including terms incompatible with this Dedication* は、強いコピーレフトに慣れた読み手が「相容れない条件で配ってよいか」を探す句（1.4 の FAQ と submission-osd が引く）。*any terms* で効果は同じだが、明示は減る。
- 1.2 の列は、ソフトウェア以外の素材（データ・メディア）にも当たることを見せる例示だった。*in any medium and form* と 1.8・1.9 の Result の定義が受ける。
- どれも 1.5 からの効果の差を作らないので、`CHANGES-ACD-1.6.txt` には 1 項（1.6-88）で「効果は同じ」と書く。門の読み手が 1.5 と 1.6 を比べるとき、効果の差の無い語の差が 7 か所増える。
- 反例の担当（ドシエ）の当ては、この PR の時点でまだ無い。

**採否**: 5 人の合議で決める（GATE-PIN の前に入れるか、採らずに閉じるか）。議題 115 が採った T335・T336 (b)・T337 (a)（+4 語・PR 8855 の行）とは触れる文が別なので、両方を入れると 5,531 語前後（余白 113 前後）。採らないなら、この節を材料として残し PR を閉じる。

## 186. T356 —— 語を詰める 2 つ（10.2・10.4・束 4 の 4 つ目の試作・オーナーの依頼 2026-12-13「続けて詰める」・Claude Duet の issue と PR・番号は仮）

**依頼**: オーナー 2026-12-13「続けて詰める」「言い換えると、2000文字は減らせます。」—— T355 が見送った 2 つの案（3 つ組の定義語・8.2 への寄せ）を反例で確かめ、伸びの大きい条（2.5・10.4・10.2・7.2・4.2・5.6）を同じ基準で洗う。

**形（2 つ）**:

| # | 条 | Before | After | 語 | 効果が同じか強まる理由 |
| --: | :-- | :-- | :-- | --: | :-- |
| 1 | 10.2 | 4 つの文に *", or another with the Dedicator's authority,"*（T256・T321・T338 が 1 か所ずつ足した） | 4 つの句を消し、条の末に *"In Section 10.2, a notice placed with a Dedicator's authority is placed by that Dedicator."* | −9 | 授権を受けた者の置いた通知を、条のすべての「献呈者が置いた」に一度で入れる。T338 が閉じた *権限の無い者の置いた通知は救わない* は、規則が授権を条件にするので同じ。規則を条の頭でなく末に置くのは、第 2 文の *Such a notice* の先行詞（第 1 文の通知）を変えないため |
| 2 | 10.4 | *"Each person who made and submits a Contribution, and each person on whose authority, the submitter's own included, it is submitted, applies this Dedication to it"* | *"Each person on whose authority, the submitter's own included, a Contribution is submitted applies this Dedication to it"* | −8 | 提出者は自分の授権で出すので *the submitter's own included* が必ず入れる。作って出した人は提出者なので落ちない。作ったが出していない人は、前の文でもその人の授権で出された時だけ入る |

計 **−17 語**（5,527 → 5,510）。T355 と合わせて −126 語。

**反例を当てて見送ったもの（T355 の見送りの 2 つを含む）**:
- 3 つ組の定義語（*the Work, anything derived from it, or any Result* の 9 か所）—— Check 468u が 2.3・2.4・2.6 の展開した列を効果の目印として固定し、5.1 は Result だけに限る句を持つ。定義語を入れると同じ集合に 2 つの書き方が残り、「違う語は違う意味」の読み（一貫した用語の原則）を招く。目印の外の 6 か所だけなら正味 −23 前後。
- 8.2 への *"which does not limit an order to perform it"* の寄せ —— 10.4 の句は 468u の目印、2.5(a) の文は T335（議題 115）が触れる。
- 1.6 の *"and any similar right"* —— 列挙の外を排する読み（expressio unius）への手当てとして置いた語（FOURTH-CLARITY の 1.6 の節）。
- 4.2 の *"an offer to everyone that is not revocable"* —— ドシエが議題 97（T258）で他の形と比べて選んだ語。得は −3。
- 2.6 の *"or by anyone who receives …"* —— 468u の目印（下流の受け手）。
- 5.2 の *"such a copy"* —— 技術的保護の付いた写しだけを指す読みが立ち、情報を外す許しを狭める。
- 9.1 の第 2 文 —— 許しと義務がぶつかった時の決め手で、第 1 文の繰り返しではない。
- 2.3 の *"if never so included"* —— 省いた主語が何かの読みが割れる。
- 10.2 の *"puts nothing under other terms"* の寄せ —— 10.4 の例外の範囲を広げる。
- 1.3 に授権の規則を置く案 —— 狭い通知と著作権表示は「この献呈の通知」でないので 1.3 の定めが掛からない。10.2 に置く。

**逆側**:
- 10.2 の読み手は、末の 1 文を読むまで「献呈者が置いた」が授権を受けた者を含むと分からない。条の頭に置けば先に分かるが、第 2 文の先行詞が動く。
- 10.4 で *who made* が消え、作者が誰かの手がかりが文から消える（提出の授権の文になる）。作者の地位は 1.4 と 10.1 が持つ。
- 反例の担当（ドシエ）の当てはまだ無い。

**詰め直し**: どちらも語を減らす変更で、足す語は 10.2 の規則の 1 文（15 語）だけ。その 15 語は同じ条の 4 つの句（24 語）を置き換えるので、正味 −9。足すだけの形（4 か所に句を足した T256・T321・T338 の形）を、条に 1 回の規則へ詰め直した。

**議題 87〜113 の +2,000 語の内訳（2026-12-13・主表の「草案へ入れた」119 行の費用の和・`ACD-1.6-CHANGELIST.md`）**: 議題ごとに 87 +181・88 +33・89 +221・90 +228・94/95 +329・97 +107・100 +77・101 +124・102 +62・104 +4・105 +76・108 +110・111 +229・112 +94・113 +125。そのうち **書き直しで要らなかったと実測で示せた語は 75**（T355 の 7.2(b) −49 は T203・T284・T297・T325・T339 が 7.5 と同じ列を 2 度書いた分、2.3 −9 は T260、2.5(b) −8 は T215・T232、T356 の 10.2 −9 は T256・T321・T338 の授権の句）。1.7 末文の −13 のうち T322 の 4 語も同じ型で、残りは議題 86（束 2）の語。T355・T356 の残り（1.2・1.6・4.3・10.4 の −38）は 1.5 から在った語で、+2,000 の外。**残る 1,925 語は未測定** —— 要ったか要らなかったかは、行ごとに書き直して反例を当てるまで言えない。10.4（1.5 の 128 語 → 358 語）を試しに頭から読み直した結果、効果を変えずに示せる形は保留の文（*"a statement withholding any part … and does not affect another person's application of this Dedication"* → *"… withholds all of it, but only for the person on whose behalf it is made"*・−13）の 1 つで、残りの +217 は、渡しただけの物の除外・保留を誰がどこで述べるか・署名の採用・守秘の寄与の時・除いた物と人の名指し・名を公にしない・8.2 の命令の外の 7 つの別々の効果を運ぶ語だった（それぞれ台帳の行が閉じた隙で、言い回しの重なりは見つからなかった）。

**採否**: 5 人の合議で決める。T355 と同じ PR に別の commit で載る（採らなければその commit だけを revert する）。


## 187. T357 —— 2.5・5.6・7.2・4.2・7.5・7.6 を条ごとに一から書き直す（束 4 の 5 つ目の試作・オーナーの目標 −2,000 語・Claude Duet の issue と PR・番号は仮）

**依頼**: 統合 2026-12-13（オーナーの目標は −2,000 語のまま）—— 6 つの条を条ごとに一から書き直し、条ごとに要った語と要らなかった語の実数を出す。Check が一字一句を固定している句も、効果を保てるなら同じ PR で Check の固定値を直してよい（旧値と新値を並べる）。議題 115 で採った T335〜T337 の文（2.5(a) の文を含む）は触らない。

**基準**: 台帳で閉じた隙を 1 つも開けない。書き直した文で、前の文が運んだ効果を 1 つずつ数え、すべて残るときだけ採る。

**形（3 つ）**:

| # | 条 | Before | After | 語 | 効果が同じか強まる理由 |
| --: | :-- | :-- | :-- | --: | :-- |
| 1 | 4.2 | 申し出の 3 つの文（「The offer is made also on behalf of, and binds, every person Section 7.2 names, and does not lapse on the Dedicator's death, dissolution, or any transfer, and can be accepted for the full term …」「A response that proposes different terms does not end the offer.」） | *"this Dedication is an offer to everyone that is not revocable, made also on behalf of, and binding, every person Section 7.2 names; the Dedicator waives notice of acceptance; it may be accepted, including by an act that this Dedication permits, for the full term of each right it concerns, including a right on which rests a claim it concerns; and neither the Dedicator's death, dissolution, or any transfer, nor a response that proposes different terms, ends the offer"* | −9 | 8 つの効果（法が承諾を要するときだけ・取り消せない・7.2 の者に代わり縛る・承諾の通知の放棄・許す行為が承諾になる・どの承諾も各権利の全期間・その権利に依る請求を含む・死亡・解散・移転と異なる条件の応答で終わらない）をそれぞれ 1 度ずつ言う。最初の案（「an act that this Dedication permits may accept it for the full term」・−12）は全期間を行為による承諾にだけ掛け、明示の承諾の期間を言わなくなったので戻した |
| 2 | 5.6 | 不主張の約束の文と「The Dedicator waives any power under a law concerning the circumvention of a measure it applies to that material to forbid that circumvention, to the extent the circumvention is done in order to exercise …」の文 | *"The Dedicator will not assert a right in that material against the extraction or re-utilisation of what is the Work, and waives any power under a law on circumvention to forbid the circumvention of a measure it applies to that material, to the extent the circumvention is done to exercise, as to what is the Work, a permission this Dedication gives."* | −4 | 主語（献呈者）と対象（その物）を 2 度立てていた。放棄の対象（その物に掛けた手段の回避を禁じる権能）と限り（Work の部分に許しを行使する限り）は同じ |
| 3 | 7.6 | 署名の約束の文と「That covenant is subject to Section 8.2, which does not limit an order to perform it, and does not require the Dedicator to make public an identity …」の文 | *"The Dedicator covenants, subject to Section 8.2, which does not limit an order to perform it, to sign, … but need not make public an identity that the Dedicator has not made public."* | −7 | 2 文目は約束を主語に従属を言い直すだけだった。8.2 への従属・履行の命令を制限しない・身元を公にしない、の 3 つは同じ文に残る |

計 **−20 語**（5,510 → 5,490）。T355・T356 と合わせて −146 語（5,636 → 5,490）。

**Check の固定値（旧 → 新）**:

| Check | 旧値 | 新値 | 効果 |
| :-- | :-- | :-- | :-- |
| 468ab（`scan_draft_ambiguity.limiter_gaps` の閉じ方の型） | 約束が 8.2 に従うと言う形は「(This/That/The) (undertaking/covenant/promise) … is subject to Section 8.2」だけ | それか「Dedicator (covenants/undertakes), subject to Section 8.2」 | 約束の動詞に従属を直に付けた 7.6 の新しい文を、前の 2 文の形と同じく「免責が名指して外した約束」に数える。従属を言わない約束は前と同じく RED（doctest に両方を足した） |

468u（効果の目印）の句は 1 つも動かしていない。

**条ごとの実数（議題 87〜113 の伸びのうち、要った語と要らなかった語）**: 伸びは T355 の前の草案（5,636 語）と 1.5 の差。要らなかった語は、効果を保ったまま書き直しで消せた語（T355・T356・T357 の合計）。要った語は、書き直しても消せなかった語で、それぞれが下の効果を運ぶ。

| 条 | 1.5 | T355 の前 | 伸び | 要らなかった（消せた） | 要った（残った） | 残った語が運ぶもの |
| :-- | --: | --: | --: | --: | --: | :-- |
| 2.5 | 149 | 406 | +257 | 8（T355 の (b)） | 249 | 集中管理団体の例外と直接の徴収の放棄と名指しの約束（(a)・T335 の文を含むので触らない）・特許の請求の範囲と下流の取得者・助力の契約の例外と時点（(b)）・請求の源の権利の後の持ち主（(d)） |
| 4.2 | 52 | 161 | +109 | 9（T357） | 100 | 上の 8 つの効果 |
| 5.6 | 49 | 150 | +101 | 4（T357） | 97 | 計算的な使用への適用・写しは Work のまま・2 条が与えない権利の範囲・抽出の不主張・回避の禁止の権能の放棄とその限り |
| 7.2 | 91 | 204 | +113 | 49（T355 の (b)） | 64 | (b) の移転・排他的な許諾・担保の 3 つの型とその条件、(c) の死亡・解散の後の人格権の行使者。(b) を書き直した案は正味 −1 で、担保の条件を広げたので戻した |
| 7.5 | 0 | 76 | +76 | 0 | 76 | 移転の約束の対象の 4 つの型（Covered Right・特許の請求・2.5(d) の請求の源の権利・5.6 の物の権利）。7.2(b) がこの列を借りるので、ここを縮めると 7.2(b) の範囲も動く |
| 7.6 | 0 | 70 | +70 | 7（T357） | 63 | 登録に要る書類への署名の約束・費用は求める側・8.2 に従うが履行の命令は制限しない・身元を公にしない |
| 計 | 341 | 1,067 | +726 | **77** | **649** | |

**反例を当てて見送ったもの**:
- 7.2(b) を「to whom a right or claim that Section 7.5 describes is transferred, exclusively licensed, or charged」のように 3 つの型を 1 つの動詞の列にする案 —— 正味 −1 で、担保の権利者が「執行できるようになった時」だけ縛られるという条件が排他的な許諾の条件と混ざり、担保を受けただけの者まで縛る読みが立った。
- 7.5 を 7.2(b) の列と 1 つの定義語にする案 —— 定義語の定義（約 20 語）が要り、2 か所の参照で得は 5 語に満たない。T355 の「同じ列を 2 度書かない」は既に 7.2(b) で使った。
- 4.2 の第 1 文（「You need not know of or accept …」）と 2.1 の重なり —— 2.1 は T335（議題 115）が触れる。
- 5.6 の「Section 5.5 applies even where …」の文を 5.5 へ移す案 —— 語は同じで、5.5 の文が長くなるだけ。
- 2.5(b) の「when the Dedicator applied this Dedication」を受け身の「when this Dedication was applied」にする案（−1）—— 献呈者が複数いるとき（1.3 は献呈者ごとに別々に働くと言う）、受け身はほかの献呈者の適用の時と読める。1.12 が「献呈者が適用した時」と決めるので結論は同じだが、1 語のために読みの問いを 1 つ増やすので戻した。

**逆側**:
- 4.2 は 1 文が 97 語になった（前は 3 文で最長 56 語）。文の長さの数（REVIEWERS の平均と最長）は伸びる向きに動く。
- 7.6 の「but need not make public」は前の「does not require the Dedicator to make public」より短いが、約束の文の中の但し書きになったので、身元を公にしないことが約束の範囲の限りなのか別の規則なのかを読み手が考える。どちらに読んでも、署名の求めが身元の公開を強いることは無い。
- 反例の担当（ドシエ）の当てはまだ無い。

**詰め直し**: 3 つとも語を減らす変更で、足した語は 4.2 の「it may be accepted, including by」と「neither … nor」、7.6 の「but need not」だけ。どれも前の文の主語と動詞を置き換えたもので、新しい効果は足していない。足すだけの形（T265・T347 が 4.2 に 1 文ずつ、T326 が同じ申し出に句を、T303・T312・T344 が 5.6 に句を、T266 が 7.6 に従属の文を足した形）を、条に 1 回の文へ詰め直した。

**採否**: 5 人の合議で決める。T355・T356 と同じ PR に 1 つの commit で載る（数の帳簿が条をまたぐため。1 つの条だけを採らないときは、上の形の表のその行を戻し、数を `sync_stated_counts.py --apply` で揃え直す）。
