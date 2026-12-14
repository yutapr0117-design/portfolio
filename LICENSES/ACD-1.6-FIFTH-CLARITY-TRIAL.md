---
file: LICENSES/ACD-1.6-FIFTH-CLARITY-TRIAL.md
audience: 次のセッションの実装者（一次読者）/ 監査人
last-updated: 2026-12-14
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
