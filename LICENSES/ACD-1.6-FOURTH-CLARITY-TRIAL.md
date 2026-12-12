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

## 166. T336 —— 1.12 の「*person* は団体を含む」が *anyone / everyone / someone / whoever* に掛からず、2.4 の *that person* には先行詞が無い（OSI の新しいライセンスの基準 4・OSD 7・issue 8640・Claude Duet の PR・2026-12-12）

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
