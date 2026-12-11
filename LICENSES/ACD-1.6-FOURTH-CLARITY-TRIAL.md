---
file: LICENSES/ACD-1.6-FOURTH-CLARITY-TRIAL.md
audience: 次のセッションの実装者（一次読者）/ 監査人
last-updated: 2026-12-11
canonical-ref: LICENSES/ACD-1.6-CLARITY-TRIAL.md (§1〜§27・規則はそちらに従う) / LICENSES/ACD-1.6-SECOND-CLARITY-TRIAL.md (§28〜§76) / LICENSES/ACD-1.6-THIRD-CLARITY-TRIAL.md (§77〜§155) / LICENSES/ACD-1.6-DRAFT.txt (試作の対象・この file は草案を上書きしない) / LICENSES/ACD-1.6-CHANGELIST.md (採否の記録先・取り込む項目の全数の表・合議の記録)
---

# ACD-1.6 草案の試作（4 冊目）—— §156 から

3 冊目（`ACD-1.6-THIRD-CLARITY-TRIAL.md`）が 908 行になり、§156 の T326 を足すと 959 行で予算（950 行）を越え、6 回目の法域の読みの A（T327 から）を足せば 1,000 行（Check 365）に届くので、節の単位で分けた（2 冊目 → 3 冊目と同じ型）。節番号は続き番号で、規則（草案を上書きしない・議題 70 の進め方・議題 81 の閉じたの基準）は 1 冊目の冒頭に従う。§77〜§155 への追記は 3 冊目へ。

対象の草案は議題 111 の採用の後（main e790d68f・5,417 語・54 条・6 回目の法域の読みの草案）。読みの間と 7 回目が終わるまで、草案の区切り線より下を動かす PR は合議にかける（議題 98）—— この冊の試作は、6 回目の後の議題の材料。

各国の判決・法令を条文の反例に当てた[外部レビューの材料](rounds/acd-1.6-review/)も参照できる。各ファイルは対象条文、事例、法源とその射程、対照例を示す。英文候補の採否はこの試作と合議で決める。

## 156. T326 —— 4.2 の申込みの失効の事由に時の経過が無い（台帳 LH-111・Hermes の issue 8414・6 回目の後の議題の材料・本文 28・2026-12-11）

**文**: 4.2 *"The offer is made also on behalf of, and binds, every person Section 7.2 names, and does not lapse on the Dedicator's death, dissolution, or any transfer."*

**隙**: 承諾の期間も、時の経過で失効しないことも言わない。商法 508 条 1 項 *「商人である隔地者の間において承諾の期間を定めないで契約の申込みを受けた者が相当の期間内に承諾の通知を発しなかったときは、その申込みは、その効力を失う。」*（Hermes・e-Gov 法令 API v1・写しは PR 8425）。挙げた 3 つの事由の反対解釈（時の経過では失効しうる）も立つ。1.4 には申込みの文が無く、問いは 1.6 草案だけ。

**形**: 案 A *"…, or any transfer, or by the passage of time."*（+6）。案 B *"…, or any transfer, and remains open for acceptance for as long as Section 2.4 states."*（+12）。案 C 変えない（台帳に残す）。

**本文の推し（初め）**: **B** —— 508 条の要件は「承諾の期間を**定めないで**」。A は「時で失効しない」と言うだけで期間を定めたと読ませる力が弱い。B は承諾の期間を定めるので要件の外に出る向き。時の軸を別の文で言うので、3 つの事由の反対解釈も閉じる。

**1 往復（2026-12-11）で決めた形**: *"…, or any transfer, and can be accepted for the full term of each right it concerns, including a right on which rests a claim it concerns."*（+23・wc -w 5,440）。B の *remains open* は Check 468r（BLOCKING・いまの状態の語）に当たった（機械層 —— *can be accepted* に言い換え）。B の 2.4 への結びは、2.4 が許諾（2.2・2.3）の期間だけを言うので、T315 で広げた同意・約束の申込みが、人格権が著作権より長く続く法（仏 L121-1 の永続）で著作権の満了とともに閉じる（ドシエの反例 —— 権利ごとに *for the full term of each right or claim it concerns*・2.4 と同じ骨組みの語）。統合と機械層が独立に同じ形 *can be accepted for the full term of each right or claim it concerns*（+15）に着き、それにドシエの反例 2 つ —— (1) 2.5(d) の請求（privacy など）は条で定まった期間を持たず、*full term* を「定めの在る期間」と読めば測る物が無い、(2) 2.5(d) が向く請求は使用のたびに生じ、申込みの時に「その請求の期間」が始まっていない —— を受けて、請求でなく**請求が載る権利**で言う（7.2(b)・7.5 の *a right on which rests … a claim* の型・語順も 7.5 に揃えた）。*claim* が 1.7 の特許の請求項と 2.5(d) の請求の 2 つの意味を持つ（5 回目の席 4 M7）のも、どちらに読んでも載る権利の存続で測るので同じ効果（統合）。時制: 7.2(b) の *rested* は譲渡の時を、4.2 の *rests* は承諾の時を見る —— 意図した違い。機械層の測り: 468r 0・guard 0・468u 0・例外の輪 0・468ab 0・468ah gap 0・再開の候補 0・重複 +1。4.2 → 2.4 の辺は生まない。

**逆側**: 508 条が任意規定か（当事者が期間を定めれば外れるか）、定めた期間が「相当の期間」を大きく超えても許されるかは条から決まらない（判例・学説は読んでいない）。4.2 は承諾の通知を放棄しているので、通知を発しないことを要件にする 508 条がそのまま当たるかも条から決まらない（民法 527 条の型 —— Hermes の逆側 (1)）。権利の期間が切れた後は申込みも閉じる（許すものが無いので害は無い）。*each right it concerns* の「関わる権利」は、4.2 の申込みの列（licence, consent, waiver, covenant）が掛かる権利と、その列が掛かる請求の載る権利 —— 語の上で 1 つに決まる。

**採否**: 議題 111 の採用（PR 8422）の merge に間に合わなかった（統合が (b) で 9fb7270f のまま列に入れた —— 本文が 1 往復の形で足した commit は PR の無い branch に残り、main には無い）。**6 回目の読みの後の議題へ**（6 回目の A と並べる）。採用の script は `28-adopt-t326.py`（main から新しい branch で回し直す）。
