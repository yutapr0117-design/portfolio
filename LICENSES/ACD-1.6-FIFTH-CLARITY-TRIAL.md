---
file: LICENSES/ACD-1.6-FIFTH-CLARITY-TRIAL.md
audience: 次のセッションの実装者（一次読者）/ 監査人
last-updated: 2026-12-15
canonical-ref: LICENSES/ACD-1.6-CLARITY-TRIAL.md (§1〜§27・規則はそちらに従う) / LICENSES/ACD-1.6-SECOND-CLARITY-TRIAL.md (§28〜§76) / LICENSES/ACD-1.6-THIRD-CLARITY-TRIAL.md (§77〜§155) / LICENSES/ACD-1.6-FOURTH-CLARITY-TRIAL.md (§156〜§184) / LICENSES/ACD-1.6-DRAFT.txt
---

# ACD-1.6 草案の試作（5 冊目）—— §185 から

4 冊目は議題 115 で閉じた（門の本文の固定の前）。この冊は議題 116（issue 8860・草案を同じ効果のまま短くする）の材料で、節番号は続き番号。規則は 1 冊目の冒頭に従う（草案を上書きしない・合議で採る）。

**物差し（オーナー 2026-12-14）**: 「同じ内容を指すなら、短い文字数の方がライセンスを選ぶ人は理解しやすいです。ライセンスを審査する人や、承認後に私たちのライセンスを使う人の事を考えてください。」—— 効果が同じなら短い方を採る。「効果が同じ」は 1 か所ずつ当てた結果としてだけ書き、閉じた隙の根拠の引用（Check 504）を失う詰めは、同じ効果のより短い別の形を探す（ドシエ）。

**各節の欄**: 文（いまの草案）・形（前 / 後）・語数（議題 115 の後の main 5,640 語に当てた・`prepare_version_freeze.size()` の数え）・**詰め直し**（足す語を書き直しで済ませられないか・他の語を要らなくしないか・正味 —— Claude Duet の issue 8859 の段）・504（閉じた行の根拠の引用が消えるか —— 機械層が当て直す）・ドシエの当て直し（閉じたままでいられる理由 —— 空欄はドシエの反例の便で埋める）・本文の推し・逆側。

**Claude Duet の PR 8858 の写し方**: PR 8858 は議題 115 の採用より前の main から切られていて、差分をそのまま当てると採用（2.4 の *Each person*・T335 で分けた文・7.1 の句）を戻す。この冊は、PR の base と PR の head と今の main を 3 方向で重ね（`git merge-file`・衝突 0）、Duet が変えた 12 か所だけを今の main の語の上に写した —— 議題 115 の採用は戻らない（重ねた草案と今の main の違いは 12 か所の条の中だけで、2.4・2.5(a)・6.1・7.1・9.2・10.1 の例の通知は同じ）。

**手順の注（議題 115 の教訓）**: 10.1 の例の通知の段は、*Full text:* と *SPDX-License-Identifier:* の行を行頭に保って置き換える（段落を 80 桁に折り直すと確定の予行の Check 445e が赤になる）。

**数の全体**: Claude Duet の 12 か所を重ねると 5,640 → 5,494（−146）。本文の推しの組は §201 の表。

## 185. T355 —— 1.2 の例示の列（software, documentation, data, and media）（Claude Duet の PR 8858・議題 116の材料・本文 28・2026-12-14）

**文**: 1.2 の定義の末

**形**: 前 *"every separable part of it, including software, documentation, data, and media."* → 後 *"every separable part of it."*

**語数**: −6

**詰め直し**: 例示の列は 1.12 の *include* が限らないと定めるので効果を運ばない。*in any medium and form* が列の各物を含む。

**掛かり先**: 動かない —— 列を消すだけで、*every separable part of it* の主語・先行詞は同じ（割れない）。

**504**: 機械層の当て直し待ち（ドシエ: LOW）

**ドシエの当て直し**: 

**本文の推し**: 採る。

**逆側**: 選ぶ人が「データにも当たるか」を定義で一目で見られなくなる —— 逐条の 1.2 の行に例を残す。

**採否（合議・議題 116）**: 採った。

## 186. T356 —— 1.6 の *now or in future*（Claude Duet の PR 8858・議題 116の材料・本文 28・2026-12-14）

**文**: 1.6 の末

**形**: 前 *"anywhere in the world, now or in future, whether or not presently known or subsisting."* → 後 *"anywhere in the world, whether or not presently known or subsisting."*

**語数**: −4

**詰め直し**: *holds or may come to hold* が今と将来を、*whether or not presently … subsisting* が未発生の権利を受ける。

**掛かり先**: *whether or not presently known or subsisting* は前と同じく *every right* に掛かる（割れない）。

**504**: 機械層の当て直し待ち

**ドシエの当て直し**: 

**本文の推し**: 採る。

**逆側**: 時の語が 1 か所減り、将来の権利に及ぶことを 2 つの句から組み立てて読む。

**採否（合議・議題 116）**: 採った。

## 187. T357 —— 1.7 末文の時と共有の句（Claude Duet の PR 8858・議題 116の材料・本文 28・2026-12-14）

**文**: 1.7 末文

**形**: 前 *"A claim that the Dedicator owns, solely or jointly, when the Dedicator applies this Dedication or at any later time remains a Patent"* → 後 *"A claim that the Dedicator so owns remains a Patent"*

**語数**: −13

**詰め直し**: *so* が 1.7 の前の文の「所有する時」を受ける。T322 の 4 語（7.2(b) と同じ型の繰り返し）を含む。

**掛かり先**: *so* の先は前の文の「単独か共有か・適用の時か後か」—— 機械層の先行の照らしの後に決める（割れうる）。

**504**: 機械層の当て直し待ち（ドシエ: 機械層へ —— *so* の先行の照らし）

**ドシエの当て直し**: 

**本文の推し**: *so* が前の文の「単独か共有か・適用の時か後か」の全部を受けると機械層が照らせたら採る。

**逆側**: *so* の先が割れると、共有の請求項・後に得た請求項が外れる読みが立つ（LH-27・LH-28 の型）。

**採否（合議・議題 116）**: 変えない（*so* の先行が 84 語前で狭い読みが立つ）。

## 188. T358 —— 2.3 柱書の取得の時の句（Claude Duet の PR 8858・議題 116の材料・本文 28・2026-12-14）

**文**: 2.3 の柱書

**形**: 前 *"controls when this Dedication is applied or when the Dedicator later acquires it or at any later time controls it, and that such"* → 後 *"controls when this Dedication is applied or at any later time, and that such"*

**語数**: −9

**詰め直し**: 取得の時は「後のいずれかの時」の 1 つなので重なる（T260 の部分集合の時の句）。

**掛かり先**: *or at any later time* は *owns or controls* を受ける（採掘の読み・割れない）。

**504**: 機械層の当て直し待ち

**ドシエの当て直し**: 

**本文の推し**: 採る。

**逆側**: 「後に得た請求項」を名指す語が消え、選ぶ人が 1.7 と組み合わせて読む。

**採否（合議・議題 116）**: 採った。

## 189. T359 —— 2.5(b) の 2 つ目の *as paragraph (a) or (b) of Section 2.3 states*（Claude Duet の PR 8858・ドシエの反例・議題 116の材料・本文 28・2026-12-14）

**文**: 2.5(b) の第 1 文

**形**: 前 *"and that such an act would infringe as paragraph (a) or (b) of Section 2.3 states, in respect of"* → 後 *"(a) Duet: and that such an act would so infringe, in respect of（−8）／(b) ドシエ: and that such an act would infringe as Section 2.3 states, in respect of"*

**語数**: (a) −8／(b) −5

**詰め直し**: (b) は同じ段の 1 つ目の句を残し、2 つ目を「2.3 が述べるとおり」に縮める。

**掛かり先**: (b) *as Section 2.3 states* は 2.3 の (a) と (b) の両方を受ける（割れない）。(a) の *so* は同じ段の直前の *would infringe as paragraph (a) or (b) of Section 2.3 states* を受けるが、限りの語が消える（LH-86）。

**504**: **(a) は LH-86 の根拠が消える**（ドシエ: *so* で 2.3 の限りが落ちる）。(b) は *as Section 2.3 states* が 2.3 の (a)(b) の両方を受ける

**ドシエの当て直し**: 

**本文の推し**: (b)。

**逆側**: (b) は (a) より 3 語長い。*as Section 2.3 states* が柱書の時の句まで受けると読む余地（機械層の照らし）。

**採否（合議・議題 116）**: (b) ドシエの形を採った。

## 190. T360 —— 4.2 の申込みの 3 文を 1 文に（Claude Duet の PR 8858・ドシエの新しい詰め（LH-111・LH-116）・議題 116の材料・本文 28・2026-12-14）

**文**: 4.2 の第 2〜4 文

**形**: 前 *"this Dedication is an offer to everyone that is not revocable, the Dedicator waives notice of acceptance, and an act that this Dedication permits may accept it. The offer is made also on behalf of, and binds, every person Section 7.2 names, and does not lapse on … transfer, and can be accepted for the full term … A response that proposes different terms does not end the offer."* → 後 *"this Dedication is an offer to everyone that is not revocable, made also on behalf of, and binding, every person Section 7.2 names; the Dedicator waives notice of acceptance; it may be accepted, including by an act that this Dedication permits, for the full term …; and neither the Dedicator's death, dissolution, or any transfer, nor a response that proposes different terms, ends the offer."*

**語数**: −9

**詰め直し**: 承諾の仕方・期間・終わらない事由を 1 つの文に集める。

**掛かり先**: 3 文を 1 文にすると、後の節の *it* が *offer* か *this Dedication* かが割れる（採らない推しの理由の 1 つ）。

**504**: LH-111（期間）・LH-116（条件つきの答え）の根拠の語は残る —— 機械層が当て直す

**ドシエの当て直し**: 

**本文の推し**: **採らない推し**（ドシエも同じ —— 文の数を保って重なりだけを詰める）—— 語は −9 だが、45 語を超える文が 1 つ増える（3 文が 1 文になり 100 語前後）。選ぶ人と審査者の読みやすさ（オーナーの物差し）では 3 文の方がよい。

**逆側**: −9 を手放す。短い 3 文のままの別の詰め（*that is not revocable* → *irrevocable*・−2）は本文がさらに探す。

**採否（合議・議題 116）**: 変えない（1 文にすると 45 語超が増える）。

## 191. T361 —— 4.3 の *including terms incompatible …* と第 2 文（Claude Duet の PR 8858・ドシエの反例・議題 116の材料・本文 28・2026-12-14）

**文**: 4.3

**形**: 前 *"on any terms You choose, including terms incompatible with this Dedication. Those terms govern what You give and do not narrow what the Dedicator gives."* → 後 *"on any terms You choose."*

**語数**: −20

**詰め直し**: *any terms* が両立しない条件を含み、4.1・7.1 が献呈者の許しを狭めないことを受ける。

**掛かり先**: 動かない（残す推し）。

**504**: 機械層の当て直し待ち

**ドシエの当て直し**: 

**本文の推し**: **残す推し**（ドシエ）—— 選ぶ人の最もよくある問い（「GPL で配っていいか」「その条件は献呈者の許しを狭めるか」）に、この 2 文が直に答える。

**逆側**: −20 を手放す。

**採否（合議・議題 116）**: 変えない（選ぶ人の最もよくある問いに直に答える 2 文）。

## 192. T362 —— 5.6 の回避の文（Claude Duet の PR 8858・ドシエの新しい詰め（LH-43・LH-127）・議題 116の材料・本文 28・2026-12-14）

**文**: 5.6 の第 4・5 文

**形**: 前 *"of what is the Work. The Dedicator waives any power under a law concerning the circumvention of a measure it applies to that material to forbid that circumvention, to the extent the circumvention is done in order to exercise"* → 後 *"of what is the Work, and waives any power under a law on circumvention to forbid the circumvention of a measure it applies to that material, to the extent the circumvention is done to exercise"*

**語数**: −4

**詰め直し**: 主語の繰り返しと *in order* を落とす。

**掛かり先**: *and waives* の主語は前の文の *The Dedicator*（割れない）。*a law on circumvention* は前の *a law concerning the circumvention* と同じ法を指す。

**504**: LH-127 の根拠（*done in order to exercise, as to what is the Work*・議題 113 の T344 (d)）が *done to exercise* に変わる —— 機械層が当て直す

**ドシエの当て直し**: 

**本文の推し**: *and waives* と *a law on circumvention* は採る（−3）。*in order* は残す（目的の句は T344 (d) で GPL-3.0 から離れた理由そのもの）。

**逆側**: *done to exercise* の方が短いが、目的の読みが手段の読みにも割れる。

**採否（合議・議題 116）**: 採った —— 2 文のまま *a law on circumvention*（−1・*in order* は残す）。

## 193. T363 —— 7.2(b) の列を 7.5 へ寄せる（Claude Duet の PR 8858・ドシエの反例・議題 116の材料・本文 28・2026-12-14）

**文**: 7.2(b)

**形**: 前 *"any person to whom a Covered Right, a Patent Claim, or a claim of a patent or a right to enforce one, that Section 2.5(b) reaches, or a right on which rested, when it was transferred or licensed, a claim that Section 2.5(d) reaches, or, to the extent that Section 5.6 limits it, a right in material that Section 5.6 describes, is,"* → 後 *"any person to whom a right or claim that Section 7.5 describes is,"*

**語数**: −49

**詰め直し**: 同じ列を 7.5 と 2 度書いた語（T203・T284・T297・T325・T339 が 1 件ずつ足した）。次に E106 の出願の語を足すときも 1 か所で済む。

**掛かり先**: **時制**（採掘・ドシエ）: 7.5 の列は *"a right on which rests, when it is transferred or licensed, a claim that Section 2.5(d) reaches"*。7.2(b) が *"a right or claim that Section 7.5 describes"* と引くと、*when it is transferred* は 7.2(b) の譲渡の時と読め、前の *rested, when it was transferred* と同じ時点を指す —— 割れない（ドシエも反例が立たなかった）。逆側: 現在形の *rests* を「7.2(b) を読む今」と読む余地 —— 逐条の 7.2 の行に 1 文書く。

**504**: 機械層の当て直し待ち（LH-122 ほか）

**ドシエの当て直し**: 

**本文の推し**: 採る（一番大きい詰め）。

**逆側**: **時制**（ドシエ）: 7.5 は *rests, when it is transferred*、7.2(b) は *rested, when it was transferred* —— 7.5 を通して読むと「譲渡の時に請求が載っていた権利」を同じに受けるかを機械層とドシエが照らす。

**採否（合議・議題 116）**: 採った。

## 194. T364 —— 7.6 の 8.2 の文を約束の中へ（Claude Duet の PR 8858・ドシエの新しい詰め（LH-69）・議題 116の材料・本文 28・2026-12-14）

**文**: 7.6

**形**: 前 *"The Dedicator covenants to sign, on request … to be recorded in it. That covenant is subject to Section 8.2, which does not limit an order to perform it, and does not require the Dedicator to make public an identity"* → 後 *"The Dedicator covenants, subject to Section 8.2, which does not limit an order to perform it, to sign, on request … to be recorded in it, but need not make public an identity"*

**語数**: −7

**詰め直し**: 2 文を 1 文にし、主語と *That covenant* を落とす。

**掛かり先**: *subject to Section 8.2, which does not limit an order to perform it* は *covenants* に掛かり、*but need not make public* の主語は *The Dedicator*（割れない）。

**504**: LH-69 の根拠の語が動く —— 機械層が当て直す。468ah は *covenants, subject to Section N,* の形を数える（機械層の scan の直し）

**ドシエの当て直し**: 

**本文の推し**: 採る。

**逆側**: 約束の文の頭に限りが来るので、選ぶ人は「何を約束するか」より先に「どこまでか」を読む。

**採否（合議・議題 116）**: 変えない（1 文にすると 63 語の文が増える）。

## 195. T365 —— 10.2 の授権の句を 1 つの文へ（Claude Duet の PR 8858・議題 116の材料・本文 28・2026-12-14）

**文**: 10.2 の 4 つの文

**形**: 前 *"placed by a Dedicator, or another with the Dedicator's authority, …（4 か所）"* → 後 *"4 か所の句を消し、条の末に *In Section 10.2, a notice placed with a Dedicator's authority is placed by that Dedicator.*"*

**語数**: −9

**詰め直し**: T256・T321・T338 が 1 か所ずつ足した同じ句。

**掛かり先**: 条の末の *In Section 10.2, a notice placed with a Dedicator's authority is placed by that Dedicator* は、条の中の *placed by a Dedicator*・*the Dedicator placed* の全部に掛かる（割れない）。第 1 文の *that person, or another with that person's authority, makes* は通知の置き方でなく公開の行為なので残る。

**504**: LH-121（議題 113 の T338）の根拠の語が条の末の文へ移る —— ドシエが当て直す

**ドシエの当て直し**: 

**本文の推し**: 採る。

**逆側**: 定義の文が条の末に来るので、最初の文（*placed by a Dedicator*）を読んだ人は末まで読まないと授権の者が入ると分からない。

**採否（合議・議題 116）**: 採った。

## 196. T366 —— 10.4 の第 1 文の主語（Claude Duet の PR 8858・議題 116の材料・本文 28・2026-12-14）

**文**: 10.4 の第 1 文

**形**: 前 *"Each person who made and submits a Contribution, and each person on whose authority, the submitter's own included, it is submitted, applies"* → 後 *"Each person on whose authority, the submitter's own included, a Contribution is submitted applies"*

**語数**: −8

**詰め直し**: 作って提出した者は *the submitter's own* に入る。

**掛かり先**: 主語は *Each person on whose authority, the submitter's own included, a Contribution is submitted* の 1 つ（割れない）。

**504**: 機械層の当て直し待ち（LH-38・LH-105 の周り）

**ドシエの当て直し**: 

**本文の推し**: 採る。

**逆側**: 「作った人」を名指す語が消え、作ったが自分で提出しない人（受託者）が外れることは前と同じだが、選ぶ人が「作った人は入るか」を語から直に読めない。

**採否（合議・議題 116）**: 採った。

## 197. T367 —— 5.2 の 115 語の文を分ける（機械層の地図 PR 8863（根拠の印の無い 45 語超の文）・本文の形・議題 116の材料・本文 28・2026-12-14）

**文**: 5.2 の第 2 文

**形**: 前 *"for the purpose of any use that this Dedication permits or purports to permit, and waives any power under such a law"* → 後 *"for the purpose of any use that this Dedication permits or purports to permit. The Dedicator waives any power under such a law"*

**語数**: +1（採掘の照らしで *It* を *The Dedicator* に）

**詰め直し**: 文を分ける。115 語 → 96 + 20。

**掛かり先**: **割れる（採掘）**: 新しい文の *It* の直前の名詞は関係節の *this Dedication* で、6.1 の *It nevertheless excludes* など草案の他の *It* の文も *This Dedication* を受けるので、「この献呈が放棄する」と読める。**形を *"The Dedicator waives any power under such a law, or under a law concerning such information, to forbid either."* に直した（+1）** —— *to forbid either* は前と同じく回避と除去・改変の 2 つを受ける。

**504**: 根拠の印は無い（地図）

**ドシエの当て直し**: 

**本文の推し**: 採る。

**逆側**: 96 語の文はまだ長い。*including a number or code representing that information (other than …)* の括弧を別の文にするのは +6 前後で、余白を食う。

**採否（合議・議題 116）**: 採った（*The Dedicator waives*）。

## 198. T368 —— 8.2(c) の行為の列を条番号の列に（機械層の地図 PR 8863・本文の形・議題 116の材料・本文 28・2026-12-14）

**文**: 8.2(c)

**形**: 前 *"liability for asserting a claim or exercising a right, or, other than as the law requires, authorising or assisting another person to do either, in breach of Section 2.5, 5.1, 5.2, 5.3, or 5.6, for imposing a condition, obligation, or restriction in breach of Section 5.1, for making a Reservation in breach of Section 3.1, or for a transfer, exclusive licence, or security interest, in each case granted in breach of Section 7.5."* → 後 *"liability for a breach of a covenant in Section 2.5, 3.1, 5.1, 5.2, 5.3, 5.6, or 7.5, other than by authorising or assisting another person as the law requires."*（ドシエの反例の形・本文の初めの形は *a covenant in Section 2.5, or of Section 3.1, …* で −41）

**語数**: −44

**詰め直し**: 行為を 1 つずつ名指す代わりに、違反の条を名指す。**2.5 は *a covenant in* で限る** —— 2.5(a) の示す約束（*That undertaking is subject to Section 8.2*）は制限の内に残すため。

**掛かり先**: *a covenant in* が列の全部に掛かる（ドシエの形）。*other than by authorising or assisting another person as the law requires* は *breach* に掛かる（前の *other than as the law requires, authorising or assisting* と同じ効果）。

**504**: 根拠の印は無い（地図）。ただし 8.2(c) を名指す台帳の行（7.4・7.5 の約束の責任）を機械層が当て直す

**ドシエの当て直し**: 

**本文の推し**: 採る —— 選ぶ人には「どの約束を破ると責任が残るか」が条の番号で一目で分かる。

**逆側**: 本文の初めの形（*or of Section 3.1, 5.1, 5.2 …*）は、5.2 の *authorises* と *waives*・5.6 の *waives*・5.3 の禁反言が約束でないので「5.2 の違反」が割れた —— ドシエの形は *a covenant in* を列の全部に掛けて割れを消し、7.4 の受益者の列（*the covenants in Sections 2.5, 3.1, 5.1, 5.2, 5.3, 5.6, 7.5, and 7.6*）と同じ並びになる（7.6 は今の 8.2(c) と同じく外す）。2.5(a)・10.4 は草案が *undertaking* と呼ぶので入らない —— 逐条の 8.2 の行に 1 文。**残る点**: 3.1（*will make none*）と 5.6（*will not assert*）は本文に *covenants* の語を持たず、約束であることは 7.4 の列が名指して決める。台帳 LH-37・LH-103 ほかはドシエの閉じの便で当て直す。

**採否（合議・議題 116）**: **(c) を採った**（−26）—— 統合の反例 (A)（5.1・5.2・5.3・5.6 の約束は他人への授権・助力を含まず、短い形では他人に主張させた責任が制限の内に入る読み）を採掘が照らして立つとしたので、行為の列を保ち、条件・留保・譲渡の列だけを約束の違反へ畳んだ。

## 199. T369 —— 2.3(b) の 3 つの *that is*（機械層の地図 PR 8863・本文の形・議題 116の材料・本文 28・2026-12-14）

**文**: 2.3(b) の第 1 文

**形**: 前 *"where the infringing feature is one that the Work teaches or embodies, that is extracted from its content, or that is learned from its content by processing it alone or together with other material,"* → 後 *"where the infringing feature is one that the Work teaches or embodies, or that is extracted from its content or learned from it by processing it alone or with other material,"*（ドシエの反例の形・本文の初めの形は *extracted or learned from its content by processing* で −5）

**語数**: −3

**詰め直し**: *extracted* と *learned* を 1 つの関係節にまとめる。

**掛かり先**: 本文の初めの形は *by processing* が *extracted* にも掛かる読みが立ち、人が手で取り出した特徴が外れる（受け手に狭い —— ドシエの反例）。ドシエの形は前と同じく *by processing* が *learned* にだけ掛かり、*extracted from its content* は手段を問わない（割れない）。

**504**: 根拠の印は無い（地図）。LH-24・LH-54 は第 2 文を引く —— 第 1 文の詰めでは消えない見込み（機械層が当て直す）

**ドシエの当て直し**: 

**本文の推し**: 採る。

**逆側**: ドシエの形は本文の初めの形より 2 語長い（−3 と −5）。

**採否（合議・議題 116）**: **採掘の形を採った**（−1）—— 並びは今のまま *together* だけを落とす（*"that is extracted from its content, or that is learned from its content by processing it alone or with other material"*）。

## 200. T370 —— 束 4 の残り（T217・T218）と開示に回した 3 件（2 冊目 §43 の表・議題 113・115・議題 116の材料・本文 28・2026-12-14）

**文**: —— 

**形**: 前 *"T217・T218 の表の行（#1〜#58・#59 は議題 115 で採った）"* → 後 *"機械層が議題 115 の後の main に当て直し、根拠の印の無い行だけをこの冊の続きに 1 行 1 節で出す"*

**語数**: ——

**詰め直し**: 詰めて空いた余白で、開示に回した T336 (a)（+8・LH-131）・T343（+26・LH-126）・T339 (b)（+11 × 2・LH-117・E106）を語で閉じられるかを同じ議題で測る。

**504**: ——

**ドシエの当て直し**: 

**本文の推し**: 詰めの採否の後に、空いた余白で 3 件を測る（閉じれば開示の一覧と E106 から外す）。

**逆側**: 語で閉じると、詰めで得た短さの一部を使う。オーナーの物差しでは、3 件の効果（団体・写しの取得・出願）が選ぶ人にとって語に在る方が分かりやすいかを、件ごとに量る。

**採否（合議・議題 116）**: 議題 116の採用の後の余白で別に測る。

## 201. 本文の推しの組（議題 116・本文 28・2026-12-14）

| 節 | T | 条 | 語 | 推し |
| :-- | :-- | :-- | --: | :-- |
| 185 | T355 | 1.2 | −6 | 採る |
| 186 | T356 | 1.6 | −4 | 採る |
| 187 | T357 | 1.7 | −13 | 機械層の照らしの後 |
| 188 | T358 | 2.3 | −9 | 採る |
| 189 | T359 | 2.5(b) | −5 | (b) ドシエの形 |
| 190 | T360 | 4.2 | −9 | 採らない（45 語超が増える） |
| 191 | T361 | 4.3 | −20 | 残す（合議で決める —— ドシエは「残す」の推しを取り下げ、本文の理由に従う） |
| 192 | T362 | 5.6 | −3 | 一部（*in order* は残す） |
| 193 | T363 | 7.2(b) | −49 | 採る |
| 194 | T364 | 7.6 | −7 | 採る |
| 195 | T365 | 10.2 | −9 | 採る |
| 196 | T366 | 10.4 | −8 | 採る |
| 197 | T367 | 5.2 | +1 | 採る（文を分ける・*The Dedicator waives*） |
| 198 | T368 | 8.2(c) | −44 | 採る（ドシエの形） |
| 199 | T369 | 2.3(b) | −3 | 採る（ドシエの形） |

推しの「採る」（T368 を含む）で −146（T357 を足すと −159）→ 5,494（5,481）—— 1 か所ずつの数の和で、組の正確な数は機械層が測る。正確な数は機械層が組で測る（文を分けた所と 45 語超の文の割合も）。

**採否の全体（議題 116・2026-12-14）**: 採った 11 で -117 語 → 5,523 語（余白 121）。

## 202. T371 —— 7.4 の *the covenants in Sections … 3.1* の 3.1 に *covenant* の語が無い（機械層の PR 8871（名指した条に名詞が無い）・議題 117の材料・本文 28・2026-12-14）

**文**: 3.1 第 1 文

**形**: 前 *"and will make none that identifies the Work."* → 後 *"and covenants to make none that identifies the Work."*

**語数**: +1

**詰め直し**: 7.4・8.2(c) の名指しを言い換える形（*the covenants in Sections 2.5, … and the promise in Section 3.1*）は語が増え、2 つの列がずれる。3.1 の側で 1 語足すのが短い。

**掛かり先**: *covenants to make none* の主語は *The Dedicator*（割れない）。

**504**: 機械層の当て直し待ち

**ドシエの当て直し**: 

**本文の推し**: 採る —— 選ぶ人が 7.4 の列から 3.1 を開くと、約束の語が在る。

**逆側**: 5.6 の *will not assert*（7.4 の列に在る）も同じ型 —— 5.6 は議題 116 で 2 文のまま詰めたので、同じ形（*covenants not to assert*・+1）を並べて測る。

**採否（合議・議題 117）**: 採った（5.6 の *covenants not to assert* も同じ組で）。

## 203. T372 —— 10.7 の *the permissions in Sections 10.3 and 10.5* の 10.5 に *permission* の語が無い（機械層の PR 8871・議題 117の材料・本文 28・2026-12-14）

**文**: 10.5 第 1 文

**形**: 前 *"Anyone may copy and distribute this text verbatim."* → 後 *"Anyone has permission to copy and distribute this text verbatim."*

**語数**: +2

**詰め直し**: 10.7 の側を *what Sections 10.3 and 10.5 permit* にする形（−1）は、続く *which the authors of this text give* の先行詞が無くなる。10.5 の側が短い。

**掛かり先**: 主語は *Anyone*（割れない）。

**504**: 機械層の当て直し待ち

**ドシエの当て直し**: 

**本文の推し**: **変えない推し** —— *may* は許しの語で、10.7 の *permissions* がそれを受ける読みが先に立つ。呼び方の問いに 2 語を使うほどの得が無い。

**逆側**: 道具は名指しの名詞の在りかで照らすので、名指しを続ける（読む人の判定の行に残る）。

**採否（合議・議題 117）**: 変えない。

## 204. T373 —— T336 (a) を語で閉じる —— *anyone / everyone / someone / whoever* を 1.12 の「person は団体を含む」に入れる（台帳 LH-131・known-limits §1 の 3 行目）（議題 115 で上限に入らず開示に回した分・議題 117の材料・本文 28・2026-12-14）

**文**: 1.12

**形**: 前 *""person" includes an entity;"* → 後 *""person" includes an entity, and so do "anyone", "everyone", "someone", and "whoever";"*

**語数**: +8

**詰め直し**: 17 か所の語を *any person* へ替える形は +17 前後。1.12 の 1 か所が短い。

**掛かり先**: *and so do* は *"person" includes an entity* の規則を 4 つの語に及ぼす（割れない）。

**504**: LH-131（開示）を閉じる —— known-limits から外す（ドシエ）

**ドシエの当て直し**: 

**本文の推し**: 採る —— 選ぶ人の会社が 10.3 で ACD を当てられるか（*Anyone may apply*）を語から直に読める。

**逆側**: 9.1 が届かない 10.3・10.5 の読みは閉じるが、*automated system* は含めない（1.4 の第 2 文で人に帰る —— 前と同じ）。

**採否（合議・議題 117）**: 採った。

## 205. T374 —— T343 を語で閉じる —— 献呈者の役務の規約が写しの取得を速さと手段だけで限ることを 5.1 の外に置く（台帳 LH-126・known-limits §1 の 2 行目）（議題 113 で上限に入らず開示に回した分・議題 117の材料・本文 28・2026-12-14）

**文**: 5.5(b) の末

**形**: 前 *"other than as to a copy of the Work that the service provides."* → 後 *"other than as to a copy of the Work that the service provides, beyond limiting only the rate or means of obtaining it."*

**語数**: +10

**詰め直し**: ドシエの議題 113 の形（*", other than a term that limits only the rate or technical means of obtaining that copy and imposes no condition, obligation, or restriction on its use"*・+26）を、*only* が「使い方に何も課さない」を運ぶ形に詰めた（−16）。

**掛かり先**: *it* は *a copy of the Work*（割れない）。*beyond* は「写しについての規約」の中で、速さと手段の限りだけを 5.1 の外に戻す。

**504**: LH-126（開示）を閉じる —— known-limits から外す（ドシエ）

**ドシエの当て直し**: 

**本文の推し**: 採る —— 役務の運営者（選ぶ人の多く）が「速さの限りは 5.1 に背くか」を語から直に読める。

**逆側**: ドシエの形にあった *imposes no condition … on its use* の明示を *only* に頼る —— 速さの限りを口実に使い方を縛る規約は *only* の外で 5.1 に戻る読みが立つが、明示より 1 段弱い（ドシエの反例を待つ）。

**採否（合議・議題 117）**: **ドシエの形を採った**（*except a term limiting only the rate or technical means of obtaining it*・+13 —— *means* が同意の門まで入る読みを *technical* で閉じた）。

## 206. T375 —— T339 (b) を語で閉じる —— 特許の出願の段（登録の前の譲渡・公開から登録までの仮の権利）を名指す（台帳 LH-117・errata E106）（議題 113 で上限に入らず開示に回した分・議題 117の材料・本文 28・2026-12-14）

**文**: 1.12 または 1.7

**形**: 前 *"(a) "patent" includes a utility model and a registered design,／(b) "Patent Claims" means claims of patents that"* → 後 *"(a) "patent" includes a utility model, a registered design, and an application for any of them,／(b) "Patent Claims" means claims of patents and of applications for patents that"*

**語数**: (a) +6／(b) +5

**詰め直し**: (a) は 1.12 の定義に 1 か所足すので、*claim of a patent* を名指す 2.5(b)・7.2(b)・7.5 の全部に及ぶ。(b) は 1.7 の Patent Claim だけ。

**掛かり先**: (a) *any of them* は列の 3 つ（特許・実用新案・登録意匠）を受ける（割れない）。**審査で変わる請求項**（採掘の照らし）: 1.7 の *claims of patents that the Dedicator owns … or controls, when the Dedicator applies this Dedication or at any later time* が、出願の時の請求項も、補正の後の請求項も、登録の後の請求項も、それぞれ献呈者が持つ時の形で受ける —— T375 は時を言い足さない（1.7 の時の句が運ぶ）。

**504**: LH-117 と E106 —— 閉じれば草案の冒頭の Still open から E106 を外す（errata の行は残す —— 1.0 にも在る欠陥）

**ドシエの当て直し**: 

**本文の推し**: (a) —— 出願中の譲渡を受けた者も 7.2(b) で縛られ、公開から登録までの仮の権利（35 U.S.C. 154 条 (d)・写しは rounds/）も *claim of a patent* として 2.5(b) の約束に入る。

**逆側**: 出願は権利でない法域が多く、「出願の請求項の許諾」が何を運ぶかは法の層 —— 写しは 35 U.S.C. 154 条 (d)（`rounds/2026-12-13-us-35-usc-154-d-provisional-rights-snapshot.txt`・公開から登録までの合理的な実施料）と EPC 71〜74 条（`rounds/2026-12-13-epc-71-74-application-transfer-licence-law-applicable-snapshot.txt`・出願の移転と実施許諾）。日本は特許法 35 条の写しだけ（「特許を受ける権利」と「仮専用実施権」を名指す）で、33・34・34 条の 2・34 条の 3・65 条（出願の権利の移転・仮通常実施権・補償金）は写しが無い。154 条 (d) の仮の権利は発行後に特許の一部として行使されるので、T375 が無くても 2.5(b) で受ける読みは在る —— T375 が足すのは出願そのものの譲渡の段（EPC 71〜74 条の型・採掘）。ドシエと採掘の反例を待つ。

**採否（合議・議題 117）**: **1.7・7.5・7.2(b) の 3 か所で採った**（+40 —— (a) 1.12 も (b) 1.7 の出願の請求項も、出願は侵害されないので 2.3・2.5(b) が届かず閉じない（ドシエの反例）。1.7 末文に登録の後の請求項（採掘の *is a Patent Claim* の形）、7.5 の列に出願（Work に限る）、7.2(b) に *application*（統合）—— 同じ組で採るのが条件（採掘））。

## 207. 議題 117の推しの組（本文 28・2026-12-14）

| 節 | T | 条 | 語 | 推し |
| :-- | :-- | :-- | --: | :-- |
| 202 | T371 | 3.1 | +1 | 採る（5.6 の *covenants not to assert* も並べて測る） |
| 203 | T372 | 10.5 | +2 | 変えない |
| 204 | T373 | 1.12 | +8 | 採る（LH-131 を閉じる） |
| 205 | T374 | 5.5(b) | +10 | 採る（LH-126 を閉じる） |
| 206 | T375 (a) | 1.12 | +6 | 採る（LH-117・E106 を閉じる） |

採るで +25 → 5,548 語（余白 96）。議題 116 で 117 語を詰めた後に、開示に回した 3 件のうち語で閉じられるものを閉じる —— オーナーの物差し（同じ効果なら短い方）は、効果が違う所（隙を閉じる語）には当たらない。足す 3 件は、どれも「詰め直し」の欄で書き直しの形（17 か所の置き換え・+26 の形）より短い。

## 208. T376 —— Work・派生物・Result の並びを 1 つの定義に（Claude Duet の構造の書き直し・議題 118の材料・本文 28・2026-12-14）

**文**: 1.13（新）・2.3・2.4・2.6・4.1・4.4・7.4・9.1（2 か所）

**形**: 前 *"the Work, anything derived from it, or any Result"*（8 か所・2.3 は *and*・2.4・2.6・7.4 は *a Result*）→ 後 1.13 *"\"Covered Material\" means the Work, anything derived from it, and any Result."* と、8 か所の *Covered Material*。2.4 の *any of those things* は *any of it*。

**語数**: −44（定義 +12・条番号 +1・8 か所で −57）

**詰め直し**: 同じ 3 つの並びを 8 か所で書いていた（議題 86 の A が 2.4・2.6 の並びを揃え、議題 113 の T346 が 4.1 の gap を広げた —— どれも「同じ並び」を求めた語）。定義 1 つにすれば、並びが条ごとにずれる余地（LH-129 の型）が無くなる。

| 隙 | 前の文 | 後の文 | 効果が保たれる理由 |
| :-- | :-- | :-- | :-- |
| LH-129（4.1・4.4・5.1 ↔ 2.3・2.4・9.1） | 4.1 「in respect of the Work, anything derived from it, or any Result」 | 4.1 「in respect of Covered Material」 | 定義の中身は前の並びと同じ 3 つ。条ごとに並びを書かないので、ずれが生まれない |
| LH-5（2.4 ↔ 2.6） | 2.6 「anyone who receives the Work, anything derived from it, or a Result」 | 2.6 「anyone who receives Covered Material」 | 2.4・2.6・7.4 が同じ語を使う（議題 86 の A の目的を語で保つ） |
| LH-57（9.1 ↔ 2.3・2.4） | 9.1 「As to the Work, anything derived from it, or any Result」 | 9.1 「As to Covered Material」 | 解釈の規則の届く範囲は同じ 3 つ |

**反例（本文の当て）**: (1) *anything derived from it* の *it* が定義の中で Work を指すか —— 定義の文の中で直前の名詞は Work だけで割れない。(2) 1.3 の「献呈者ごとの Work」—— 定義は *the Work* を使うので献呈者ごとに読む。(3) 5.1 の *any Result by reason of its being a Result* は限りが違うので寄せない（そのまま）。(4) 2.3(a) の *as to the Work or anything derived from it*（Result を含まない）は寄せない。 (5) 2.6・7.4 の *receives Covered Material* が三つ全部を受けた者に限る読み —— *material* は数えない名詞で、定義の *and* は名指す物の集まりを作るので、そのどれかを受ければ Covered Material を受けたことになる（CC BY 4.0 の *Licensed Material* と同じ型）。1.12 の *The singular includes the plural* もこの向き。読みの冊の 1.13（新設） の行に書いた。

**逆側**: 読み手は 1.13 を引かないと Covered Material に Result が入ると分からない。定義語が 12 から 13 に増える。Covered Rights と語が似る。

**採否（合議・議題 118の材料）**: 未決。

**本文の照らし（議題 118・2026-12-14）**: 1.13 *Covered Material* が 2.3・2.4・2.6・4.1・4.4・7.4・9.1 の並びを受ける。議題 116 の T346 で揃えた *the Work, anything derived from it, or any Result* の型を 1 語の定義に替える —— 外向きの文書と逐条が引く並びの語（UNIQUE-READING・FAQ）を同じ commit で直す要がある。

**採否（合議・議題 118）**: 採った（採掘の *or* の定義）。

## 209. T377 —— 授権の句を 1.12 の 1 文に（Claude Duet の構造の書き直し・議題 118の材料・本文 28・2026-12-14）

**文**: 1.12（新しい文）・1.3・1.11・10.2（2 か所）・10.4（2 か所）

**形**: 後 1.12 *"An act done with a person's authority is also that person's act."* を足し、次を消す —— 1.3 「A person applies this Dedication when it is applied by that person or with that person's authority.」・1.11 「, and as to any person with whose authority that person marks it」・10.2 「, or another with that person's authority,」と T365 の「In Section 10.2, a notice placed with a Dedicator's authority is placed by that Dedicator.」・10.4 「on whose authority, the submitter's own included, a Contribution is submitted」→「who submits a Contribution」と「, or another with that person's authority,」。

**語数**: −51（+12・−63）

**詰め直し**: T221・T256・T313・T321・T327・T338・T365・T366 が、授権の語の無い条の反対解釈（LH-83・LH-121 の型）を 1 か所ずつ閉じてきた。一般の規則 1 文なら、授権の語を持たない条が残らない —— 反対解釈の型そのものが消える。

| 隙 | 前の文 | 後の文 | 効果が保たれる理由 |
| :-- | :-- | :-- | :-- |
| LH-41（1.3・10.3 ↔ 10.4・職務著作と授権） | 1.3 「A person applies this Dedication when it is applied by that person or with that person's authority.」 | 1.12 「An act done with a person's authority is also that person's act.」 | 従業員が使用者の授権で置いた通知は使用者の適用 —— 1.12 が全ての行為に掛ける |
| LH-83（10.2 ↔ 1.3） | 10.2 「In Section 10.2, a notice placed with a Dedicator's authority is placed by that Dedicator.」 | 1.12 の同じ文 | 狭い通知・救う文の全部に授権の者が入る。10.2 だけの規則でなくなり、他の条との差も無い |
| LH-121（10.2 の救う文） | 同上 | 同上 | 同上 |
| LH-105・LH-130（1.11 ↔ 10.4） | 1.11 「is excluded as to that person, and as to any person with whose authority that person marks it」 | 1.11 「is excluded as to that person」と 1.12 | 授権で付けた印は授権した者の印でもある —— 外れるのは印を付けた者と授権した者で同じ |
| LH-9・LH-71（10.4・寄与の適用） | 10.4 「Each person on whose authority, the submitter's own included, a Contribution is submitted applies」 | 10.4 「Each person who submits a Contribution applies」と 1.12 | 授権した者も提出した者（1.12）。提出した本人も入る |

**反例（本文の当て）**: (1) 授権の無い第三者の漏洩 —— 1.12 は授権のある行為だけを帰すので、10.2 の *only when that person makes* は前と同じく漏洩を適用にしない。(2) 6.1 の *the Dedicator's own supply* —— 代理人の供給も献呈者の供給と読める。前の語でも代理の法で同じに読めるが、語の上で受け手に広がる側の 1 点として記す。(3) 4.1 の *litigation by You* —— 代理人の訴えも You の訴え（許しは縮まないので影響なし）。(4) 1.4 の自動の系の文は別の規則のまま。 (5) 許しを「授権」と読む読み —— 2.2 の許しで受け手が渡す行為を「献呈者の授権による行為」と読み、献呈者がその都度適用したと数える読み。*authority* は代理の語で、許し（licence）とは別の語であること、10.2 の *Neither passing on or recording another person's notice … applies it to anything* が渡す行為を名指して外していることで閉じる。前の 1.3・10.2・10.4 も同じ *authority* の語だったので、この読みの強さは前と同じ。広がったのは掛かる条の数で、2.5・5.x の約束では代理人の主張も献呈者の主張になる（受け手に有利な側）。

**逆側**: 1.12 は全ての条に掛かる一般の規則なので、10.2・10.4 だけを読む人は授権の者が入ると条の中では見えない。

**採否（合議・議題 118の材料）**: 未決。

**本文の照らし（議題 118・2026-12-14）**: **Hermes の反例（PR 8886・jurisdictions §7）**: 著作権の語で *authorise* は「行為をする権利を与える」こと（英 CDPA 16 条 2 項・CBS v Amstrad を引く Newzbin [2010] EWHC 608 (Ch) 89〜90 段落）。1.12 の *"An act done with a person's authority is also that person's act"* をこの語で読むと、2.2 の許しの内で受け手がした行為が献呈者の行為にもなり、献呈者自身の 5.1・3.1 の違反として 8.2(c) で制限の外に出る読みが立つ —— 前の語では授権が掛かるのは適用・印・提出だけだった。**本文の推し**: 一般の文にするなら、掛かる行為を「適用・印・提出・通知を置くこと」に限る語が要り、−51 の多くが戻る —— 変えない向き（合議で）。**議題 117 との重なり**: 1.12 は議題 117 の T373（*and so do "anyone" …*）と同じ段 —— 3 方向で重ねると衝突 1 で、両方の語を残せる。

**採否（合議・議題 118）**: 採らない（Hermes の *authorise* の反例）。

## 210. T378 —— 履行の命令を制限しない、を 8.2 の 1 文に（Claude Duet の構造の書き直し・議題 118の材料・本文 28・2026-12-14）

**文**: 8.2（新しい段）・2.5(a)・7.6・10.4

**形**: 後 8.2 の (c) の後に *"Section 8.2 does not limit an order to perform a covenant or undertaking in this Dedication."* を置き、2.5(a) 「That undertaking is subject to Section 8.2, which does not limit an order to perform it」・7.6 「is subject to Section 8.2, which does not limit an order to perform it, and」・10.4 「is subject to Section 8.2, which does not limit an order to perform it,」を消す。

**語数**: −29（+16・−45）

**詰め直し**: T266・T309・T333 が約束ごとに同じ従属の文を足した。2.5(a) に無かった時に反対解釈（LH-103）が立った —— 8.2 の 1 文なら全ての約束に掛かり、足し忘れの型が消える。

| 隙 | 前の文 | 後の文 | 効果が保たれる理由 |
| :-- | :-- | :-- | :-- |
| LH-103（2.5(a) の示す約束 ↔ 7.6・10.4・8.2(c)） | 2.5(a) 「That undertaking is subject to Section 8.2, which does not limit an order to perform it」 | 8.2 「Section 8.2 does not limit an order to perform a covenant or undertaking in this Dedication.」 | 損害の責任は 8.2 に入り（前と同じ）、履行の命令は 8.2 の外（前と同じ）。約束ごとの書き分けが無くなる |
| LH-38・LH-106・LH-130（10.4 の示す約束） | 10.4 「That undertaking binds that Dedicator, is subject to Section 8.2, which does not limit an order to perform it, does not require」 | 10.4 「That undertaking binds that Dedicator, does not require」と 8.2 の文 | 同上。身元の限りと「他の者に何も課さない」は 10.4 に残る |
| LH-69 の周り（7.6） | 7.6 「That covenant is subject to Section 8.2, which does not limit an order to perform it, and does not require」 | 7.6 「That covenant does not require」と 8.2 の文 | 同上。身元の限りは 7.6 に残る |

**反例（本文の当て）**: (1) 8.2(c) が名指す約束（2.5・3.1・5.1・5.2・5.3・5.6・7.5）—— 違反の責任はもともと 8.2 の外なので、命令の文が増えても効果は変わらない。(2) 身元の限りを 8.2 へ一般に寄せる形は採らない —— 2.5(a) の団体の名にまで限りが及び、受け手の側が狭まる（§215 の表）。(3) 「命令」がどの法域の救済かは前と同じ語（法の層）。

**機械層**: 468ab・468ah の道具（`scan_draft_ambiguity.py` の limiter_gaps・affirmative_promises）は、同じ節の一般の文（*Section 8.2 does not limit an order to perform a covenant or undertaking*）を約束の側の従属の文と同じに読む（doctest を足した）。

**逆側**: 約束の文だけを読む人には、8.2 が損害の責任を限ることが見えない（8.2 は全ての責任に掛かるので前も同じ）。

**採否（合議・議題 118の材料）**: 未決。

**本文の照らし（議題 118・2026-12-14）**: **ドシエの反例**: 2.5(a) の示す約束は草案が *undertaking* と呼び、7.4 が covenant と並べ分ける（議題 116 の T368 で 8.2(c) の (c) を採った理由の 1 つ）。8.2 の 1 文に寄せると、*That undertaking is subject to Section 8.2* の名指しが消え、7.4・8.2(c) の covenant / undertaking の読みを当て直す要がある。

**採否（合議・議題 118）**: 採った。

## 211. T379 —— 7.4 の約束の条番号の列（Claude Duet の構造の書き直し・議題 118の材料・本文 28・2026-12-14）

**文**: 7.4

**形**: 前 「the covenants in Sections 2.5, 3.1, 5.1, 5.2, 5.3, 5.6, 7.5, and 7.6, and the undertakings in Sections 2.5(a) and 10.4, as intended beneficiaries」 → 後 「every covenant and undertaking in this Dedication as an intended beneficiary」

**語数**: −13

**詰め直し**: 約束を足すたびに列を直す必要があった（T209・T309 が足した）。いまの列は草案の約束の全部と一致する（2.5・3.1・5.1・5.2・5.3・5.6・7.5・7.6 と 2.5(a)・10.4 の示す約束）—— 「全ての約束」と言えば効果は同じで、足し忘れ（LH-103 の 7.4 の面）が起きない。

**反例（本文の当て）**: 列の外の約束が草案に無いことを確かめた（*covenant*・*will*・*undertak* の全数）。468ab の道具は 7.4 の列から 3.1 の約束を拾っていた —— 列が無くなっても、3.1 は 8.2(c) が名指し、*will make none* は affirmative_promises が拾う。

**逆側**: どの約束に依拠できるかを、読み手は本文の全部から拾う。

**採否（合議・議題 118の材料）**: 未決。

**本文の照らし（議題 118・2026-12-14）**: 7.4 の列を *every covenant and undertaking* にすると、議題 117 の T371 で 3.1・5.6 に covenant の語を置いた理由（7.4 と 8.2(c) の名指しの名詞）が 7.4 の側では要らなくなる —— 8.2(c) の (c) の列は条番号のまま残るので、T371 は無駄にならない。

**採否（合議・議題 118）**: 採った。

## 212. T380 —— 署名の採用の限りの句を 2.7 の列へ（Claude Duet の構造の書き直し・議題 118の材料・本文 28・2026-12-14）

**文**: 2.7・10.2・10.4

**形**: 2.7 の列に *adoption* を足し、10.2 「The Dedicator adopts such a notice as the Dedicator's signature, to the fullest extent the law permits.」・10.4 「…as that person's signature, to the fullest extent the law permits.」の限りの句を消す。

**語数**: −13（+1・−14）

**詰め直し**: 2.7 は列の各物を *to the fullest extent the law permits* で与える。署名の採用を列に入れれば、同じ句を 2 か所で言わずに済む。

| 隙 | 前の文 | 後の文 | 効果が保たれる理由 |
| :-- | :-- | :-- | :-- |
| LH-71（寄与の書面と署名・残る） | 10.4 「as that person's signature, to the fullest extent the law permits」 | 10.4 「as that person's signature」と 2.7 の *adoption* | 限りは 2.7 が同じ語で与える。法の層の残りは変わらない |
| LH-42（署名の無い通知・残る） | 10.2 「as the Dedicator's signature, to the fullest extent the law permits」 | 10.2 「as the Dedicator's signature」と 2.7 | 同上 |

**反例（本文の当て）**: 2.7 の *given in its own right … whether or not another is effective* が採用にも掛かる —— 採用が他の文と独立に立つのは前の読みと同じ向き（署名の採用が無効でも許しは残る）。5.3 の禁反言・7.2 の拘束・7.4 の依拠は列に入れない（*given* の目的語にならない —— そのまま）。

**逆側**: 10.2・10.4 だけを読む人に限りが見えない。

**採否（合議・議題 118の材料）**: 未決。

**本文の照らし（議題 118・2026-12-14）**: **ドシエの反例（議題 108 の T170）**: 2.7 の列に *adoption* を足すと、議題 108 で *To the fullest extent the law permits* を 2.7 に寄せた時に採らなかった型（*given* が合わない語）と同じ問いが立つ —— 署名の採用は「与える」ものでない。

**採否（合議・議題 118）**: 採らない（議題 108 の T170）。

## 213. T381 —— 8.1 の保守の義務の否認（Claude Duet の構造の書き直し・議題 118の材料・本文 28・2026-12-14）

**文**: 8.1 の末文

**形**: 前 「To the fullest extent the law permits, the Dedicator has no duty to maintain」 → 後 「The Dedicator has no duty to maintain」

**語数**: −7

**詰め直し**: 義務の否認は 2.7 の *disclaimer* で、2.7 が同じ限りで与える。大文字の否認（8.1・8.2 の頭）は目立たせる語なので残す。

**反例（本文の当て）**: LH-45（8.1 ↔ 5.3・7.1）の根拠は 8.1 の第 2 文で、この句ではない。*no duty* を否認と読まない読み（義務の不在の宣言）でも、法が義務を課す所では 9.2 の改め方が同じ限りに縮める。

**逆側**: 末文が限りを持たないので、強行法の義務まで否認すると読まれる余地を 2.7 と 9.2 に頼る。

**採否（合議・議題 118の材料）**: 未決。

**本文の照らし（議題 118・2026-12-14）**: 8.1 の *To the fullest extent the law permits*（議題 113 の T351）を 2.7 に任せる —— T351 を足した理由（外の PR 8749）と逆向きの詰め。

**採否（合議・議題 118）**: 採った。

## 214. T382 —— 1.5 の *now or in future*（候補）（Claude Duet の構造の書き直し・議題 118の材料・本文 28・2026-12-14）

**文**: 1.5

**形**: 前 「confers on an author or performer, now or in future.」 → 後 「confers on an author or performer.」

**語数**: −4

**詰め直し**: 1.12 の *a law includes that law as amended or replaced* が将来の法を受けると読めるので候補にした。

**反例（本文の当て）**: errata E50 —— 1.6 が時の語を持ち 1.5 が持たないと、反対解釈で人格権の定義が今の権利に止まる。T356 で 1.6 の *now or in future* は落ちたが、1.6 には *holds or may come to hold* と *whether or not presently known or subsisting* が残る。1.5 から落とすと E50 の型が戻る。

**本文の推し**: 採らない（閉じた隙を開ける）。

**本文の照らし（議題 118・2026-12-14）**: 変えない（Duet も同じ推し —— errata E50 を開き直す）。

**採否（合議・議題 118）**: 変えない。

## 215. 構造の書き直しの全体と、−2,000 語に届かない分（議題 118の材料・本文 28・2026-12-14）


**同じ議題 117 の §202〜§207（T371〜T375）との関係**: 互いに独立に採れる。T379 で 7.4 の条の列が消えるので、T371（3.1 に *covenant* の語）の理由のうち 7.4 の側は消え、8.2(c) の *a covenant in Section 3.1* の側は残る。T372（10.5）は触らない条。T373 と T375 は 1.12 に語を足し、T377 も 1.12 に 1 文を足すので、両方を採るなら本文の役が 1.12 の並びを 1 つの commit で決める。T374（5.5(b)）は触らない条。§207 の推しの組（+25）と合わせると 5,366 + 25 = 5,391 語の見込み（測っていない・語の置き場が重ならない前提）。
**数**: 5,523 → 5,366（−157・T376〜T381）。45 語を超える文を新しく作っていない（8.2 の新しい文は 16 語、1.12 の文は 12 語）。

**Check の固定値の新旧（道具の値・効果を保つ書き直し）**:

| Check | 前 | 後 |
| :-- | :-- | :-- |
| 468u §2.3 | 「otherwise practise or transfer the Work, anything derived from it, and any Result」 | 「otherwise practise or transfer Covered Material」 |
| 468u §2.6 | 「anyone who receives the Work, anything derived from it, or a Result」 | 「anyone who receives Covered Material」 |
| 468u §10.4 | 「That undertaking binds that Dedicator, is subject to Section 8.2, which does not limit an order to perform it, does not require …」 | 「That undertaking binds that Dedicator, does not require …」 |
| 468u（新） | —— | §8.2 の一般の文・§1.12 の授権の文・1.13（新設） の定義 |
| 468d gap 4 | 「… upon You in respect of the Work, anything derived from it, or any Result」 | 「… upon You in respect of Covered Material」 |
| 468ab・468ah | 約束の側の *That covenant is subject to Section 8.2* か 8.2(c) の名指し | それに加え、同じ節の *Section 8.2 does not limit an order to perform a covenant or undertaking* |

**−2,000 語に届かない理由（実数）**: 1.5 → 1.6 の +2,044 語（議題 116 の後）のうち、CHANGELIST の主表で「草案へ入れた」行の語を、その行の T を名指す台帳の行に割ると（同じ行の T は等分、1 つの T を複数の LH が名指すときも等分）、閉じた隙 82 行に 1,560 語、残る行 28 行に 503 語、どの行にも当たらない T に −15 語が当たる。−2,000 語（3,523 語・1.5 より +44）にするには、閉じた隙の 1,560 語のうち 1,400 語前後を消すことになり、構造の書き直し（−157）の後でも、閉じた隙のほぼ全部を開ける。この冊の書き直しは閉じた隙を 1 つも開けない範囲で −157 で止まった。

**閉じた隙ごとの語（議題 116 の後の main・多い順・概数）**:

| 隙 | 条 | 語 |
| :-- | :-- | --: |
| LH-64 | 2.4 ↔ 7.1・10.1（適用の時点と公表） | 84 |
| LH-41 | 1.3・10.3 ↔ 10.4 | 65 |
| LH-93 | 2.5(a) 末文 ↔ 10.1 の例 | 65 |
| LH-28 | 1.7 *at the time in question* ↔ 2.4・4.1 | 63 |
| LH-69 | 7.2(b)・7.5・2.3 | 62 |
| LH-106 | 10.4 第 3 文 ↔ 1.12・1.7・2.3・7.2(b) | 38 |
| LH-130 | 10.4 ↔ 1.11 | 37 |
| LH-34 | 3.1 ↔ 10.2 | 36 |
| LH-110 | 5.6 末文 ↔ 7.2(b)・7.5 | 36 |
| LH-37 | 8.2(c) ↔ 5.1 | 36 |
| LH-103 | 2.5(a) 末（示す約束） ↔ 7.6・10.4・8.2(c)・7.4 | 35 |
| LH-105 | 1.11 ↔ 10.4 | 34 |
| LH-107 | 1.6 ↔ 1.7 末文・2.5(a) | 33 |
| LH-82 | 7.5 ↔ 7.2(b)・2.5(d) | 33 |
| LH-108 | 2.1 | 33 |
| LH-38 | 10.4 ↔ 4.1 | 31 |
| LH-114 | 5.6 末文 ↔ 7.5・7.2(b)・8.2(c) | 31 |
| LH-33 | 5.4(b) ↔ 6.3 | 30 |
| LH-122 | 7.2(b)・7.5 ↔ 2.5(b) | 28 |
| LH-85 | 2.5 末文（T232 の限り） | 28 |
| LH-51 | 1.7 *owns* ↔ *controls* | 27 |
| LH-13 | 9.1・9.2 | 27 |
| LH-31 | 2.4 ↔ 1.3・1.6・10.3 | 26 |
| LH-92 | 2.5 柱書・2.1・2.7 | 26 |
| LH-45 | 8.1 ↔ 5.3・7.1 | 25 |
| LH-116 | 4.2 | 24 |
| LH-27 | 2.5(d)・6.1 ↔ 7.2(b) | 24 |
| LH-75 | 6.1 ↔ 2.3・2.5(b) | 24 |
| LH-129 | 4.1・4.4・5.1 ↔ 2.3・2.4・9.1 | 23 |
| LH-79 | 10.4 ↔ 1.11 | 21 |
| LH-86 | 2.5(b) 第 2 の肢 | 20 |
| LH-123 | 1.11 | 19 |
| LH-72 | 10.2 | 18 |
| LH-73 | 10.2 ↔ 4.4・1.11 | 18 |
| LH-44 | 2.3(a) | 18 |
| LH-127 | 5.6 末文 | 17 |
| LH-43 | 5.5(b)・5.6 ↔ 5.2 | 16 |
| LH-67 | 1.7・2.3・2.5(b) | 15 |
| LH-124 | 1.6・1.12 | 15 |
| LH-97 | 10.4 ↔ 10.2 | 14 |
| LH-76 | 8.1 ↔ 8.2・5.4(c) | 14 |
| LH-100 | 7.2(b) | 14 |
| LH-121 | 10.2 | 13 |
| LH-74 | 1.11 | 13 |
| LH-83 | 10.2 ↔ 1.3 | 13 |
| LH-94 | 1.12 末文 ↔ 10.2・2.4・2.5・2.1 | 12 |
| LH-111 | 4.2 | 12 |
| LH-99 | 5.4(a) | 11 |
| LH-2 | 10.4 ↔ 10.2 | 11 |
| LH-90 | 10.1 の例 | 11 |
| LH-20 | 1.11 | 11 |
| LH-118 | 5.4(a) ↔ 5.1 | 11 |
| LH-104 | 5.6 第 3 文 ↔ 2.5(c)・2.6・2.5(d) | 11 |
| LH-29 | 5.5(a) ↔ 2.2・2.4・2.5(a)・1.9 | 11 |
| LH-81 | 2.4 | 10 |
| LH-30 | 2.2 ↔ 2.5(a)・2.5(d)・5.4(d) | 10 |
| LH-39 | 6.1 ↔ 10.3・10.5 | 10 |
| LH-40 | 1.3 ↔ 7.2 | 9 |
| LH-57 | 9.1 ↔ 2.3・2.4 | 9 |
| LH-35 | 10.2 ↔ 10.4 | 8 |
| LH-78 | 2.6 末文 ↔ 1.2 | 8 |
| LH-112 | 1.11 ↔ 10.4 | 8 |
| LH-119 | 5.4(c) | 8 |
| LH-3 | 1.7 第 2 文 ↔ 2.5(d)・5.4・8.2(c) | 7 |
| LH-36 | 10.1 の通知の例 ↔ 5.4(a) | 7 |
| LH-66 | 1.4 ↔ 2.2・2.4・2.5 | 6 |
| LH-14 | 1.4・2.5 | 6 |
| LH-125 | 5.1 ↔ 4.1・8.2(c) | 6 |
| LH-53 | 2.1（放棄の時の範囲） | 5 |
| LH-5 | 2.4 ↔ 2.6（7.4 は 2.4 を指す） | 5 |
| LH-89 | 2.5 末文の位置 | 4 |
| LH-113 | 5.6 第 3 文 ↔ 5.5(a) | 4 |
| LH-80 | 5.4(d) | 3 |
| LH-19 | 5.4(a)・6.2 | 3 |
| LH-128 | 5.4(a) ↔ 2.5(b) | 2 |
| LH-50 | 全体（語形の揺れ） | 2 |
| LH-26 | 6.5 ↔ 6.1・6.4 | 1 |
| LH-101 | 6.1 第 1 文 | 1 |
| LH-23 | 2.7・7.2 柱書・8.2 | 1 |
| LH-87 | 8.2(a) | -2 |
| LH-32 | 2.3(a) ↔ 2.3(b) | -2 |
| LH-96 | 1.11 | -2 |

**残る行（語で閉じない / 政策で残す）の語**:

| 行 | 条 | 語 | 状態 |
| :-- | :-- | --: | :-- |
| LH-8 | 4.2・2.4・7.2(b)・8.2(c)・7.5 | 77 | 残る（語で閉じない: 後の権利者を縛るか |
| LH-65 | 5.2（技術的手段と別の権利管理情報） | 59 | 残る（語で閉じない: 日 著作権法 11 |
| LH-9 | 10.4・1.11・10.2 | 55 | 残る（語で閉じない: 約款の組み入れと不 |
| LH-6 | 2.5(c)・2.6・7.2(c)・4.2・10.1 | 36 | 残る（語で閉じない: 人格権の核は法域の |
| LH-88 | 4.2（申込み） | 36 | 残る（語で閉じない: 米のコモン・ローは |
| LH-70 | 4.2・2.4・2.2 | 36 | 残る（語で閉じない: 最初の使用の前と、 |
| LH-7 | 2.4・7.1・2.5・5.3・2.1・2.2・4.1・7.5 | 27 | 残る（語で閉じない: 無償の許しの撤回と |
| LH-42 | 10.1・2.2・2.6・10.2 | 26 | 残る（語で閉じない: 英 CDPA 87 |
| LH-22 | 9.1・2.2 | 24 | 残る（語で閉じない: 目的譲渡の原則は許 |
| LH-117 | 1.7・2.3・2.5(b)・7.2(b)・7.5 | 14 | 残る（政策で残す: 語数の上限・erra |
| LH-71 | 1.11・10.2・10.4 | 13 | 残る（語で閉じない: 特別の方式〔印 3 |
| LH-46 | 5.5(a)・5.6 | 12 | 残る（語で閉じない: 他の権利者のデータ |
| LH-68 | 1.6・2.1・2.2・7.3・1.3・2.3・10.4 | 11 | 残る（語で閉じない: 共有の著作権と特許 |
| LH-98 | 4.1 | 10 | 残る（政策で残す: 4.1 の参照を変え |
| LH-109 | 10.3・10.6・10.7 | 10 | 残る（政策で残す: 本文の作者と Ste |
| LH-1 | 2.5(d) 末文 ↔ 6.1 第 2 文・6.4 | 9 | 残る（政策で残す: 承認済みの lice |
| LH-12 | 8.1・8.2・4.2 | 8 | 残る（語で閉じない: 消費者への全部の免 |
| LH-77 | 2.6 | 8 | 残る（政策で残す: 予見の有無を問わない |
| LH-25 | 人格・プライバシー（1.6・2.5(d)・5.4(a)・6.2・6.3・6.4・ | 8 | 残る（政策で残す: 同じ事柄を扱う条の組 |
| LH-4 | 5.2（2 か所）・7.1 | 7 | 残る（政策で残す: made avail |
| LH-18 | 2.1・2.5(a) | 5 | 残る（語で閉じない: 法が放棄を許さない |
| LH-84 | 8.1 ↔ 8.2 | 4 | 残る（政策で残す: 保証の否認は献呈者が |
| LH-102 | 2.1・2.2・7.6 | 4 | 残る（語で閉じない: 放棄を認めない法で |
| LH-91 | 10.2（条件を足す通知） | 3 | 残る（政策で残す: 条件を足す通知は条件 |
| LH-62 | 7.4 | 2 | 残る（語で閉じない: 第三者のための約束 |
| LH-49 | 全体（定義語の小文字） | 1 | 残る（政策で残す: 小文字の work |
| LH-131 | 1.12 ↔ 4.2・7.4・10.3・10.5 ほか | 0 | 残る（政策で残す: 語数の上限・確定の日 |
| LH-24 | 2.3(b) | -2 | 残る（政策で残す: 立証の負担を本文で決 |

**逆側**: 割り方は CHANGELIST の T と台帳の名指しによる概数で、1 つの語が複数の隙を閉じる所（例: 2.7・8.2(c)）は等分した。隙ごとの最小の語は、行ごとの書き直しを当てないと決まらない —— この表は「いまの語」であって「要る語の下限」ではない。

**本文の照らし（議題 118・2026-12-14）**: 数は議題 117 の採用の後の main（5,586）に 3 方向で重ねた木で測り直す —— §216。

## 216. 議題 118の数（3 方向で重ねた木・本文 28・2026-12-14）

Claude Duet の PR 8884 は議題 116 の採用の後（5,523）から切られた。議題 117 の採用の後の main（5,586）・PR の base・PR の head を `git merge-file` で 3 方向に重ねると、ぶつかりは 1（1.12 —— 議題 117 の T373 の *and so do "anyone", "everyone", "someone", and "whoever"* と、Duet の授権の帰属の文・1.13 の新設）。両方の語を残して解くと **5,586 → 5,429（−157・55 条）** —— Duet の −157 と一致（議題 117 の語は戻らない）。機械層の `measure_pr_tree.py 8884` で照らす。

**オーナーの物差しとの張り**: −157 は「同じ効果なら短い方」の向きだが、T377（−51）は Hermes の反例で効果が動く読みが立ち、T378（−29）は議題 116 の T368 の covenant / undertaking の読みを当て直す要がある —— この 2 つを外すと −77 前後。−2,000 には閉じた隙の 1,560 語を外すことになり両立しない（§215 の表）。

## 217. T383 —— 5.5(b) の T374 の *technical means* が自動の収集の禁止を拾う（台帳 LH-126 を開け直し・Hermes の PR 8906・議題 118の材料・本文 28・2026-12-14）

**文**: 5.5(b) *"other than as to a copy of the Work that the service provides, except a term limiting only the rate or technical means of obtaining it."*（議題 117 の T374）

**隙**: 人の操作か自動の収集かは取得の技術の手段の区別なので、献呈者の役務の規約が自動の収集を禁じても「技術の手段だけを限る規約」として 5.1 の外に出る読みが立つ。献呈者が Work の最初の出所の TDM を契約で閉じられる —— 指令 2019/790 の前文 18 は規約を TDM の留保の手段に名指す（Hermes の段・jurisdictions §6）。1.4 の 5.2(b) は拾っていた。議題 117 でドシエの反例（*means* が同意の門まで入る）を *technical* で閉じたが、自動か手作業かは *technical* の側に残った。

**形**:
- (a) *"…except a term limiting only the rate or technical means of obtaining it, other than by forbidding automated means."*（**+6**・本文）
- (b) *"…except a term limiting only the rate of obtaining it."*（**−3**・ドシエ —— *technical means* を外す）

**詰め直し**: (b) は T374 の語を減らして閉じる（オーナーの物差しの向き）。(a) は足して閉じる。

**掛かり先**: (a) *other than by forbidding automated means* は *limiting* に掛かり、自動の手段を禁じる規約は除外の外（5.1 に戻る）。(b) は速さの限りだけが 5.1 の外。

**504**: LH-126（開け直し —— ドシエの追いの便で本冊へ）。

**ドシエの当て直し**: (a) は「禁じる」だけを外すので、自動の手段に条件を付ける規約（自動の取得は有料の API だけ・事前の登録と同意の後）は *technical means* の限りの内に残る —— TDM の実際の妨げ。(b) を推す。安全のための認証を残すなら *"or the rate or authentication needed for the security of the service"*（+9）だが「安全」を口実にする余地が残る。LH-126 は新しい行にせず開け直す。

**本文の推し**: (b)（ドシエと同じ）。短く、自動の収集の禁止も条件つきの自動の取得も同意の門も 5.1 に戻る —— TDM の自由の芯を守る。

**逆側**: (b) では、認証（account）や API の鍵を求める役務の規約も 5.1 に戻り、献呈者が課せない（献呈者に重い —— 1.4 の 5.2(b) と同じ重さ）。(a) は認証・鍵を残せるが +6 で、自動の手段に条件を付ける規約が残る（ドシエ）。安全のための認証（DSM 指令前文 16）も (b) では 5.1 に戻る。

**採否（合議・議題 118）**: (b) を採った。

## 218. T384 —— 2.3(a) の寄与の時点（T175）が一般の組み合わせの肢（T274）に掛からない（台帳 LH-132・Claude Duet の PR 8923・issue 8916・議題 119の材料・本文 28・2026-12-14）

**文**: 2.3(a) *"…where the infringement is caused by subject matter in the Work, alone or combined with material with which it is designed, documented, or reasonably expected to be used, including, where the Work is a Contribution, by its combination with the material it was submitted for inclusion in;"* と、2.3 の末の時点の文 *"The material that a Contribution was submitted for inclusion in is taken as it stood when the Contribution was first included in it or, if the Contribution was never included in it, when the Contribution was submitted."*

**隙**: 時点の文が固めるのは提出先の素材だけで、前の一般の肢（T274・閉じた LH-44 の根拠）に時点が無い。寄与が提出先のプロジェクトと「設計上組み合わさる」と読めば、取り込みの後に育ったプロジェクトまで寄与者の特許の許諾が届く読みが立ち、9.1 は受け手に広い側へ傾く（Duet の PR 8923 が CHANGES 1.6-1 に開示した）。

**形**:
- (A) ドシエ: 寄与のときの相手を提出先の素材だけにする 1 文を足す（+7 前後・Apache-2.0 §3 の形）。
- (A′) **本文 —— 足さずに書き換えて閉じる**: (a) の *", including, where the Work is a Contribution, by its combination with the material it was submitted for inclusion in"* を外し、末の時点の文を *"Where the Work is a Contribution, the only material in paragraph (a) is the material it was submitted for inclusion in, taken as it stood when the Contribution was first included in it or, if the Contribution was never included in it, when the Contribution was submitted."* に替える（**−9**）。
- (A″) (A′) の末を *"…as it stood when the Contribution was first included in it or, if never included, when submitted."* に詰める（**−18**）。
- (B) 時点を一般の肢にも掛ける（ドシエ・逆側: 最初に取り込まれた時が無い素材で読みが増える）。

**語数**: 議題 118 の採用の後の草案（5,490）に当てて、(A′) −9・(A″) −18。

**詰め直し**: (A) は足して閉じる。(A′) は (a) の *including …* の句が時点の文と同じ相手（提出先の素材）を 2 度名指していたのを 1 か所にまとめ、限りの語（*the only material*）を入れて閉じる —— オーナーの物差し（同じ効果なら短い方）に沿い、隙も閉じる。

**掛かり先**: (A′) *the only material in paragraph (a)* は、寄与のときの (a) の組み合わせの相手の全部を提出先の素材に限る —— 一般の肢（*designed, documented, or reasonably expected to be used*）は寄与でない Work にだけ残る。*taken as it stood when …* は前の文と同じ時点。(A″) の *if never included, when submitted* は主語の省略（*the Contribution was*）を読み手が補う —— 割れは小さいが、逐条の読みに頼る。

**504**: LH-44（T274 の根拠 —— 寄与でない Work の一般の肢は残るので閉じたまま）・LH-132（閉じる）—— 機械層が当て直す。

**ドシエの当て直し**: 

**本文の推し**: (A′)（−9）。(A″) は −9 の上乗せだが省略の読みが増える。

**逆側**: 寄与が提出先のほかに「設計上組み合わさる」素材（たとえば寄与が別のライブラリと組み合わせる前提で書かれた場合）が、寄与者の特許の許諾から外れる —— 受け手に狭い（ドシエの (A) と同じ逆側・Apache-2.0 §3 も提出先の Work に限る）。Chestek 氏 2025-02-14（個人の立場）が「寄与の時点に許諾したものに限る」形を OSI が受け入れる形として挙げた（`review-readings-8.md` §1.524 —— Duet の PR 8923 が引く）。

**採否（合議・議題 119）**: (A′) を採った（-9 → 5,481 語）。

## 219. T384 (A′) の引き金 —— *Where the Work is a Contribution* は素材の身分で決まり、通知で献呈された Work が後の提出で寄与になると (a) の一般の肢が外れる（Hermes の反例・Issue 8953・Issue 8860 の決定を助ける・議題 119 の採用の後の草案 5,481 に当てた・2026-12-15）

**文**: 2.3 の末 *"Where the Work is a Contribution, the only material in paragraph (a) is the material it was submitted for inclusion in"*（議題 119 の T384 (A′)）。前の形は (a) の中の足す句 *"including, where the Work is a Contribution, by its combination with the material it was submitted for inclusion in"* だった。

**隙**: 引き金は献呈の経路ではなく、1.11 の身分で決まる。1.11 *"means any material intentionally submitted, by or on behalf of a person, for inclusion in the Work of a Dedicator"* は、提出する人を権利者にも権利者の授権を得た者にも限らない。(1) **第三者の取り込み**: A が通知でライブラリを献呈した（10.1）。A は、そのライブラリと、それが動く前提の装置との組み合わせで初めて侵害される請求項を持つ。そのあと B が、そのライブラリを ACD の通知を示すプロジェクトへ提出した。10.4 *"other than to material that the person only passed on with another person's notice of this Dedication"* により、B は献呈者にならない。それでもライブラリは 1.11 の寄与になる。1.3 *"As to each Dedicator, the Work is the material to which that Dedicator has applied this Dedication."* により、A の Work はそのライブラリなので、引き金が引かれる。すると A の (a) の相手は提出先の素材だけになり、装置との組み合わせの請求項が外れて読める。A も受け手も何もしていないのに、B の行為で全員への許諾が狭まる。(2) **献呈者自身の後の提出**: A が通知で献呈したあと、自分で提出した場合も同じく引き金が引かれる。献呈のときに届いていた請求項が、提出の後に外れて読める。これは 2.4 *"are irrevocable for the full term of each Covered Right and Patent Claim they reach"* と文の上でぶつかる。前の足す句は相手を足すだけだったので、(1)・(2) とも許諾は狭まらなかった —— **効果が動く**。

**前例との違い（一次の本文・Apache License 2.0 を https://www.apache.org/licenses/LICENSE-2.0.txt で 2026-12-15 に読んだ）**: §1 は「"Contribution" shall mean any work of authorship, including the original version of the Work … that is intentionally submitted to Licensor for inclusion in the Work by the copyright owner or by an individual or Legal Entity authorized to submit on behalf of the copyright owner.」と書き、§3 の限りは「by their Contribution(s) alone or by combination of their Contribution(s) with the Work to which such Contribution(s) was submitted.」と書く。Apache の限りは、権利者か授権を得た者の提出にだけ掛かるので、(1) は Apache では起きない。LH-132 の閉じの欄と §218 の逆側の「Apache-2.0 §3 と同じ幅」は、(1) の場面では当たらない。

**形（案・合議が決める）**:
- (a) 引き金を経路に替える。2.3 の末を、案 *"Where the Dedicator applied this Dedication to the Work only as a Contribution, the only material in paragraph (a) is the material it was submitted for inclusion in, taken as it stood when …"*（後ろは今の文のまま）にする。(1) では、A は寄与として献呈していないので引き金が引かれない。(2) では *only* により引き金が引かれない。
- (b) 文は今のままにし、ドシエ（CHANGES 1.6-92 の開示）に「引き金は素材の身分で決まる」と書く（本文 ±0）。
- (c) 足す句の形に戻す（LH-132 が開く）。

**語数**: 5,481 に当てて、(a) +7（*Where the Work is a Contribution,* の 6 語を 13 語に替える・`prepare_version_freeze.size()` の空白区切りで数えた）→ 5,488・余白 156。(b)・(c) は本文 ±0（(c) は LH-132 が開くので数えない）。

**詰め直し**: (a) の +7 は、今の 6 語（*Where the Work is a Contribution,*）を置き換えて足しており、新しい文は立てていない。*to the Work* を落とせば +4（5,485・余白 159）になる。ただし *applied this Dedication* の目的語を読み手が補うことになる —— (A″) と同じ型の省略なので、推しは +7。同じ条の中で要らなくなる語は無い（時点の句と *the only material* は、LH-132 を閉じた根拠なので残す）。

**掛かり先**: (a) の案の「only as a Contribution」は「その献呈者がその Work に献呈を当てた経路が提出だけのとき」に掛かる。通知でも献呈した人の Work には一般の肢が残る。*taken as it stood when …* は今の文と同じ時点。

**504**: LH-132 の根拠の引用（*"Where the Work is a Contribution, the only material in paragraph (a) is the material it was submitted for inclusion in, taken as it stood when the Contribution was first included in it"*）は、(a) では前の 6 語が変わる —— 機械層が当て直す。LH-44 は一般の肢の引用なので動かない。

**逆側**: (1) 9.1 *"Where a provision can, as to Covered Material, be read in more than one way, the reading that gives You more prevails."* により、引き金を「10.4 で寄与として献呈されたとき」と読む別の読みが立てば、受け手に多く与える読みが勝ち、(1)・(2) とも効果は前と同じになりうる。2.4 とのぶつかりも、その別の読みを支える。ドイツで約款と読まれれば、BGB 305c 条 2 項（https://www.gesetze-im-internet.de/bgb/__305c.html・2026-12-15 に読んだ）「Zweifel bei der Auslegung Allgemeiner Geschäftsbedingungen gehen zu Lasten des Verwenders.」も同じ向きに働く。ただしこれは T384 の前は要らなかった 9.1 の救いに頼る形で、(A″) を「逐条の読みに頼る」として採らなかったのと同じ型の弱さ。1.11 は身分を客観の事実で定めているので、経路の読みは語から遠い。(2) (1) の場面で取り込みが 1.11 の通知の要件（提出の前に提出者へ示された通知）を満たすかは、提出先の事実で決まる。満たさなければ寄与にならない。(3) (a) の逆側: (2) の場面の A には、一般の肢を通して取り込みの後に育ったプロジェクトまで許諾が届く（LH-132 の型が、通知でも献呈した人にだけ戻る。その人は通知で広く献呈しているので、狭める理由は弱い）。(4) Apache は元の版も Contribution に含めるので、許諾の幅は一般に ACD より狭い。これは承認の可否より、「同じ効果」「Apache と同じ幅」という記録の正しさの論点である。

**読んでいないもの**: 9.1 のような当事者が定めた解釈の規則を、法廷が定義の客観の語より先に当てるかの判例（米・英・独・日）。

**採否**: （合議・本文の役が決める）

**本文の照らし（議題 121・本文 28・2026-12-15）**: Hermes の読みを受ける —— 本文が議題 119 の (A′) で「同じ効果」と記録したのは、寄与として提出された Work だけを見ていた（通知で献呈された Work が後から 1.11 の寄与になる場面を見ていなかった）。**本文の形 (a′)**: *"Where this Dedication applies to the Work only by Section 10.4, the only material in paragraph (a) is …"*（**+5**・議題 119 の後の草案 5,481 → 5,486）—— 寄与の適用の道は 10.4 なので、条番号で経路を名指す。Hermes の (a)（*"Where the Dedicator applied this Dedication to the Work only as a Contribution,"*・+7）より 2 語短く、*as a Contribution* の身分の語を使わない。**掛かり先**: *only by Section 10.4* は、通知（10.1・10.2）でも当てられた Work を外す —— 通知で献呈された Work は他人が取り込んでも (a) の一般の肢が残る。献呈者が自分で通知と提出の両方をした Work も一般の肢が残る（*only* —— 受け手に広い側）。**逆側**: 10.4 の条番号で引くので、10.4 を動かすと引きが割れる（条番号の名指しは草案に多い型で、確定の道具の地図が照らす）。台帳の LH-133（ドシエ）。

**採否（合議・議題 121・§219）**: (a′) を採った（+8 → 5,489 語）。

## 220. T386 —— T385 で引き金から *Contribution* が消え、2.3 の末の文の後半の *the Contribution* 3 か所の先行詞が文に無い（ドシエの反例・issue 8967・議題 122の材料・本文 28・2026-12-16）

**文**: 2.3 の末の文（議題 121 の採用の後）*"Where the Dedicator applies this Dedication to the Work only as Section 10.4 states, the only material in paragraph (a) is the material it was submitted for inclusion in, taken as it stood when the Contribution was first included in it or, if the Contribution was never included in it, when the Contribution was submitted."*

**隙**: 前は引き金 *"Where the Work is a Contribution"* が *the Contribution* を導いていた。T385 の引き金には *Contribution* の語が無く、定冠詞の *the Contribution* が「どの寄与か」は文に無い。読み手は「10.4 で適用したのだから寄与」と補うが、審査者が引っかかる型（議題 119 の (A″) で退けた省略と同じ向き）。

**形**:
- (a) 3 か所の *the Contribution* を *the Work* に（±0）—— **ドシエが取り下げた**: 1.3 で献呈者ごとの Work は適用した素材の全部（*has applied*）なので、同じ献呈者が寄与を 2 つ出すと *when the Work was first included* の時点が割れ、別々の提出先なら *it* も複数を指す。
- **(b) T386′**: *"…the only material in paragraph (a) is, for each Contribution, the material it was submitted for inclusion in, taken as it stood when that Contribution was first included in it or, if that Contribution was never included in it, when that Contribution was submitted."*（**+3**・ドシエ）—— 寄与ごとに先行詞を置く。
- (c) 直さない（±0）—— 先行詞の無い *the Contribution* は寄与ごとに読めるので効果は 1 つ。
- (d) 採掘の *for each of its Contributions*（(b) から +2）—— 持ち主の語が無いと、同じプロジェクトへの他人の寄与まで含む「寄与の全部」と読む余地（寄与者に重い）。
- **(e) 本文 *for each of the Dedicator's Contributions***（(b) から +3・合計 **+6**）—— この文では *its* の直前の名詞が引き金の *the Work* で「その Work の寄与」と読む余地が立つので、*the Dedicator's* で持ち主を名指す。

**語数**: (a) ±0・(b) +3（5,492）・(c) ±0・(d) +5（5,494）・(e) +6（5,495）。

**詰め直し**: (b) は *for each Contribution* の 3 語で先行詞と寄与ごとの読みを 1 度に置き、*the* を *that* に替える（±0）。

**掛かり先**: (b) *for each Contribution* が *the material it was submitted for inclusion in* の *it* と後の *that Contribution* の先行詞になり、寄与ごとに時点と提出先が決まる（同じ献呈者の寄与が 2 つでも割れない）。

**504**: LH-133（閉じの便の根拠の語 —— ドシエが T386 の後に当て直す）。

**ドシエの当て直し**: 

**Hermes の反例（(e) の後・Issue 8986・Issue 8860 の決定を助ける・PR 8985 の草案 5,495 に当てた・2026-12-16）**: (e) は *it* と時点の先行詞を寄与ごとに置くが、(a) の *subject matter in the Work* をその寄与に結ばない。1.3 *"As to each Dedicator, the Work is the material to which that Dedicator has applied this Dedication."* で献呈者ごとの Work は寄与の全部なので、(a) の相手は「寄与ごとの提出先の素材を、それぞれの時点で並べた全部」と読め、どの寄与の中身をどの相手と組むかは文に無い。場面: B が同じプロジェクト X へ 2026 年に寄与 P、2028 年に寄与 Q を 10.4 だけで出し、2027 年に C が X へ機能 F を入れた。B の請求項は P の中身と F の組み合わせでだけ侵害される。対にする読みでは P の相手は 2026 年の X（F が無い）で許諾の外、並べる読みでは Q の時点の 2028 年の X も相手で許諾が届く。9.1 *"Where a provision can, as to Covered Material, be read in more than one way, the reading that gives You more prevails."* は並べる読みを選ぶ（9.1 が外れるのは 8 だけ）。寄与を重ねる献呈者の時点の限り（§218・LH-132 を閉じた根拠）は最後の寄与の時点へ動き、別々のプロジェクトへ出した献呈者では他のプロジェクトも相手に並ぶ。上の掛かり先の欄の「寄与ごとに時点と提出先が決まる」は *it* と時点には当たるが、組み合わせの対には当たらない。前例（Apache License 2.0 §3、https://www.apache.org/licenses/LICENSE-2.0.txt を 2026-12-16 に読んだ）は「by combination of their Contribution(s) with the Work to which such Contribution(s) was submitted」と組む側を寄与に名指す。
- 案（合議が決める）: *"Where the Dedicator applies this Dedication to the Work only as Section 10.4 states, in paragraph (a), subject matter in each of the Dedicator's Contributions is combined only with the material that Contribution was submitted for inclusion in, taken as it stood when that Contribution was first included in it or, if that Contribution was never included in it, when that Contribution was submitted."*（(e) から +3 → 5,498・余白 146。PR 8985 の草案の写しに替えて空白区切りで数えた）。組む側（その寄与の中身）と相手（その寄与の提出先の、その時点の素材）を 1 文で対にする。限りの語 *the only material* の効果（寄与について一般の肢を外す）は、案の「combined only with」が受ける。
- **詰め直し**: 案は (e) の「is, for each of …, the material it」の並びを、組む側を主語にした 1 文に替えるだけで、新しい文は立てない。*it* を「that Contribution」に替える 1 語と「subject matter in」の 2 語が増える分で、ほかに要らなくなる語は無い（時点の句は LH-132 を閉じた根拠なので残す）。
- 逆側: (1) 「for each」を寄与ごとに (a) を当てる配分の句と読めば対にする読みが自然で、9.1 の言う 2 つの読みが立たないと法廷が見る余地がある。(2) Apache §3 も Contribution(s) と Work の数が揃わず時点の限りも無いので、前例として完全には揃わない。(3) 並べる読みは受け手に広く OSD の側では不利にならない。効くのは「寄与の時点に限る」「Apache-2.0 §3 と同じ幅」という記録の正しさと寄与者の側。
- 読んでいないもの: 配分の句（for each・respectively）の掛かりの判例。

**本文の推し**: (e)（+6）。(c) は効果は 1 つだが先行詞の無い定冠詞を審査者が起草の粗さ（B13）と読む逆側が残り、(b) は他人の寄与まで含む読み（採掘）、(d) は *its* の先行詞の割れが残る。効果が割れる所なので短さより割れの無さを先に置く。

**逆側**: (e) は 6 語を足す（余白 155 → 149）。(c) は語を足さないが、先行詞の無い *the Contribution* が残る。

**採否（合議・議題 122・§220）**: (e) を採った（+6 → 5,495 語）。

**採否（合議・議題 124・§220 の Hermes の反例）**: ドシエの形を採った（+7 → 5,502 語）—— Hermes の形は *alone* の肢と張るので採らなかった。

## 221. 10.1 の通知の 2 つの道 —— PR 8969 の詰め *name and version or the identifier* は掛かりが割れ、識別子だけの通知が適用の道から外れる読みが立つ（Hermes の反例・Issue 8995・Issue 8860 の決定を助ける・議題 123 の材料・main の草案 5,495 と PR 8969 の head 799fbd78 に当てた・2026-12-17）

**文**: main の 10.1 *"To apply this Dedication, place with the material a notice that names this Dedication by name and version, or that bears the identifier "ACD-1.6" or "LicenseRef-ACD-1.6", for example:"*。PR 8969 の案は *"To apply this Dedication, accompany the material with a notice giving this Dedication's name and version or the identifier "ACD-1.6" or "LicenseRef-ACD-1.6", for example:"*（−4）。

**隙**: main は、カンマと 2 つ目の *that bears* で 2 つの道を分ける。1 つは名と版を示す通知、もう 1 つは識別子を持つ通知である。PR 8969 の案は A と B か C の並びになり、掛かりが 2 通りに割れる。

- 読み (A): 名と版の組か、識別子。
- 読み (B): 名と、版か識別子のどちらか。識別子 *ACD-1.6* は版を含むので、(B) も意味が通る。

**場面**: 献呈者がファイルの先頭に SPDX の 1 行（識別子 LicenseRef-ACD-1.6 の tag）だけを置いて公開した。

- (A) では、10.2 *"Such a notice, placed by a Dedicator, is sufficient notice of this Dedication"* に当たり、献呈が当たる。
- (B) では名が無いので、10.1 の通知にならず、献呈が当たらない。

9.1 *"As to Covered Material, this Dedication is to be construed …"* は、ここでは決め手にならない。問われているのは、その素材が Work（＝Covered Material）になるかどうかだからである。9.1 で (A) を選ぶのは循環になる。同じ 9.1 の *"No rule applies that construes this Dedication against its drafter"* は、作成者に不利に読む準則も外す。

出す版 1.4 の 16.2 は、識別子か tag だけで足りることを列で明示する: *"is accompanied by the identifier "ACD-1.4", by an "SPDX-License-Identifier: ACD-1.4" or "LicenseRef-ACD-1.4" tag, or by a reference to this Dedication by name and version, that is sufficient notice of this Dedication"*。

UNIQUE-READING の §10.1 の例（T201）の行は、main の *"names this Dedication by name and version, or that bears the identifier"* を一意の根拠に引く。PR 8969 はこの引用を新しい語に替えたが、一意の根拠だったカンマと *that bears* が消えたことには触れていない —— **効果が割れる**。

**一次の資料・法源（2026-12-17 に読んだ）**:
- SPDX の案内 https://spdx.dev/learn/handling-license-info/ は「In each file in your project, just add a single line in the following format」「Adding an SPDX ID only requires adding a single SPDX-License-Identifier: line.」と書く。識別子の 1 行だけで付けるのが、Linux kernel・REUSE・スキャナの標準の使い方である。
- 一般の法の決め手は、(A)（献呈者に不利）を選ぶ。
  - BGB 305c 条 2 項（https://www.gesetze-im-internet.de/bgb/__305c.html）「Zweifel bei der Auslegung Allgemeiner Geschäftsbedingungen gehen zu Lasten des Verwenders.」
  - 英 Consumer Rights Act 2015 s.69(1)（https://www.legislation.gov.uk/ukpga/2015/15/section/69）「If a term in a consumer contract, or a consumer notice, could have different meanings, the meaning that is most favourable to the consumer is to prevail.」
  - ただし、効くのは約款と事業者の消費者向けの通知の場面だけである。事業者でない個人の献呈者や米国では、決め手にならない。
- 未読: 名詞の並びの *and* と *or* の掛かりを決めた判例。

**形（案・合議が決める）**:
- (a) 並びを入れ替える。案 *"To apply this Dedication, accompany the material with a notice giving the identifier "ACD-1.6" or "LicenseRef-ACD-1.6", or this Dedication's name and version, for example:"*。名と版の *and* の組を列の末に置くと、前の *or* の組（識別子）との掛かりが 1 つに決まる。
- (b) 10.1 は main の形のまま採らない（±0）。

**語数**: 空白区切りで数えた。
- (a) は PR 8969 の案と同じ 20 語（±0）で、main の 24 語から −4 → 5,491・余白 153。
- (b) は ±0（5,495）。

**詰め直し**: (a) は PR 8969 の案の語を 1 語も足さず、引かず、並べ替えとカンマ 1 つだけで割れを消す。新しい文は立てていない。同じ条の中で要らなくなる語は無い（*for example* と例の通知は、T201 の一意の根拠なので残す）。

**掛かり先**: (a) の *giving* は、2 つの目的語に掛かる。1 つは「識別子の 2 つのどちらか」、もう 1 つは「名と版の組」で、カンマの後の *or* が 2 つの道を分ける。10.2 の *"The identifiers named in Section 10.1 match without regard to case."* は、(a) でも「識別子の 2 つ」を指す。

**504**: UNIQUE-READING の §10.1 の例（T201）の根拠の引用（main の語）は、(a) を採れば新しい語へ当て直す（ドシエ）。台帳の閉じた根拠の引用で 10.1 の語を持つものは、grep（*name and version*・*bears the identifier*）で見つからなかった。

**逆側**:
1. 文脈から (A) が自然と見る余地がある。例の通知は名と識別子の両方を持ち、10.2 は識別子の大小文字を言う。法廷はこの構造から (A) を採るかもしれない。
2. 献呈者が後から (B) を主張する場面は稀である。同じ素材の README などに名があれば、(B) でも足りる。
3. (b) なら割れは生じない。ただし 4 語の短さを捨てる。(a) の並びでも、識別子の 2 つと名を 1 つの列にして、末の *and version* を 3 つ全部に掛ける読みは文の上で残る。しかし、識別子は版を含むので、その読みでも識別子だけの通知は足りる。場面の結論は (A) と同じになる。
4. PR 8971（全文試作）の 10.1 も PR 8969 の案と同じ形なので、同じ割れを持つ。

**採否**: （合議・本文の役が決める）
