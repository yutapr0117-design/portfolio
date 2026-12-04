---
file: LICENSES/ACD-1.6-CLARITY-TRIAL.md
audience: 次のセッションの実装者（一次読者）/ 監査人
last-updated: 2026-12-04
canonical-ref: LICENSES/ACD-1.6-CHANGELIST.md (採否の記録先・取り込む項目の全数の表・合議の記録) / LICENSES/ACD-1.6-DRAFT.txt (試作の対象・この file は草案を上書きしない) / LICENSES/ACD-1.5.txt (直前の確定テキスト) / LICENSES/ACD-1.5-CLARITY-TRIAL.md (1.5 の試作・§14〜§23 の種がここへ続く)
---

# ACD-1.6 草案の試作

1.5 は 2026-12-04 に確定・凍結し、このリポジトリに適用した。1.6 の草案に入れる変更の試作をここに書く。草案を上書きせず、試作ごとに Before / After、欠陥、逆側、測定（`measure_clause_overlap.py --compare`・語数と条数）、反例、外向きの冊への当て、採否を書く。**進め方は議題 70**（`ACD-1.6-CHANGELIST.md` の合議の記録）: 本文が試作を書く → ドシエが反例（採った後の FAQ・ADOPTING・REVIEWERS・QUESTION-INDEX への当てを含む）→ 採掘が決める側の前例 → 機械層が測る → 合議で採否（採らないものも理由）→ 本文が草案と変更の一覧へ。変更の一覧の項は、効果の向き（誰に広い / 誰に狭い / 誰に重い）と、誰が得て誰が与えるかを必ず書く（1.5 の門の帰結）。

試作の番号は 1.5 の T135〜T185 に続けて **T186 から**新しく振る。1.5 の試作の冊と全数の表が既に番号を振った種（T153〜T155・T170〜T185）はその番号のまま使う。節番号はこの file の中で §1 から。どの試作がどの束に入るかは `ACD-1.6-CHANGELIST.md` の「取り込む項目の全数」の表が決める。

## 1. T174 —— 2.1 第 3 文の補償の権利に時点の限りが無い（errata E96・束 3・1.5 の試作 §23 から引き継ぐ・2026-12-04・本文 28）

**文（凍結した 1.5 と 1.6 草案の出発点で同じ）**: 2.1 第 3 文 *"The surrender and the waiver include any right under the Covered Rights to compensation, remuneration, levy, or royalty."*（1.4 §3.2 は *"… and include any right to compensation, remuneration, levy, or royalty arising from any use of the Work"*）。

**欠陥（E96・Low）**: 時点の語が無いので、適用の前に第三者が犯した侵害への損害賠償の請求（既に生じた請求）まで放棄に入ると読める。害は 2 つ —— 採用者が知らずに手放す、読みが割れる。

**形（1.5 の試作 §23 の 3 つ）**:
- (i) 時点を限る: *"… to compensation, remuneration, levy, or royalty in respect of any use after this Dedication is applied."*（+9 語）—— 採用者を守る。適用の前に写しを受け取っていた受け手は守られない向きへ動く。補償金のように使用と発生の時点が離れるものは、どちらの時点かが割れる（1.5 §23 の反例 (2)）。
- (ii) 変えない —— 受け手を守る向き。採用者の驚きは手引き（ADOPTING の「What you cannot get back」・FAQ A13）が受け持つ。読みの割れは残る。
- (iii) 時点を限らず、既に生じた権利も含むと明示する（CC0 1.0 §2 の *"(including existing as well as future claims and causes of action)"* の形）: *"… to compensation, remuneration, levy, or royalty, whether it arose before or after this Dedication was applied."*（+10 語）—— 受け手を守る向きを保ったまま、読みの割れを閉じる。採用者が手放すことを本文で確定させる。

**材料**: CC0 1.0 §2 の括弧（creativecommons.org と SPDX で一致。CC0 は 2012 年に審査へ出て、CC が取り下げた）。決める側がこの括弧か、既に生じた請求の放棄を論じた文は、全アーカイブで 0（採掘・*existing as well as future* ほか・全 511 file・2026-12-03）。

**本文の推し（合議にかける）**: **(iii)**。理由: (1) 献呈の向き（受け手を守る・1.5 の 7.1「渡した写しについて後から狭めない」）と揃う。(2) 公有化の献呈の前例（CC0）が明示した形で、審査者が見たことのある設計。(3) E96 の害の 1 つ目（読みの割れ）を本文で閉じる。(4) 害の 2 つ目（採用者の驚き）は手引きが先に知らせる —— (iii) は手引きの言うことを本文で裏づける。(5) **(i) は 2.1 だけでは効かない**（ドシエの反例 (1)）—— 2.5(a) は *"not to assert or exercise against You … any Covered Right, in respect of any use of the Work"* で時点を限らず、1.5 §1.4 の You は許可を行使する者なので、適用の前に侵害した者も適用の後に Work を使えば You になり、2.5(a) がその者への権利の行使（過去の使用の分を含む）を止めると読める（我々の読み）。(i) で既に生じた請求を残すには 2.5(a)・(d) にも同じ時点の限りが要り、(iii) は 2.5(a) と向きが揃う。

**逆側（同じ重さで）**: (a) 明示は、採用者が既に生じた請求を手放すことを本文で確定させる。手放したくない採用者の道は、適用の前に請求を処理するか、適用しないことだけで、前者が効くかは確かめていない（1.5 §23 の (3) の留保）。(b) CC0 の括弧は *claims and causes of action* に掛かり、2.1 第 3 文は *compensation … royalty* の権利に掛かる —— 語の対象が違う。(iii) の句は「補償の権利」の時点だけを言い、Covered Rights の外の請求（2.5(d) の *known or unknown*）は別のまま。(c) +10 語（B3）。(d) 法の層 —— 既に生じた損害賠償の請求を一方的な放棄で手放せるかは法域が決め、語を足しても残る（jurisdictions・法律家への問いへ）。(e) 1.4 と 1.5 は同じ形なので、変えれば 1.6 の変更の一覧に 1 項が要る（向き: 受け手に広い・採用者はより多くを手放す）。

**反例（ドシエ・2026-12-04）**: (1) 上の推しの理由 (5)（2.5(a) が時点を限らない —— (iii) を支える）。(2) (iii) の句は「補償の権利」だけに掛かる。過去の行為への差止め（例: 侵害品の廃棄）は補償でないので (iii) の外で、2.5(a) が受け持つ —— 逐条にそう書く。
**外向きの冊への当て（ドシエ・2026-12-04）**: ADOPTING の「What you cannot get back」の 3 つ目の箇条と FAQ A13 の同じ段は、(iii) と同じ向き（手放すと読む）を推量の形（*may*・*nothing in it limits that*）で言う。(iii) を採れば 1.6 の項では「gives up」と言い切れ、法の層の留保（手放せるかは法域）は残す。1.4・1.5 の記述は変えない（読みは割れたまま）。ADOPTING のこの段に「ACD-1.5 の 2.1 第 3 文も同じ広がり」を足す PR はドシエの PR 7344。
**測定（機械層）**: —（待ち）
**採否（合議）**: —（待ち）

## 2. T175 —— 2.3(a) の組み合わせの「提出先の素材」がどの時点のものか（errata E99・門の差 G2・束 1・2026-12-04・本文 28）

**文（凍結した 1.5 と 1.6 草案の出発点で同じ）**: 2.3(a) *"as to the Work or anything derived from it, where the infringement is caused by subject matter in the Work, including, where the Work is a Contribution, by its combination with the material it was submitted for inclusion in"*。寄与については、10.4 で寄与を作った人と提出を授権した人（提出者を含む）の全員が Dedicator になり、1.3 第 2 文でその人の Work は寄与そのものになる。

**欠陥（門の 2 席・E99）**: 組み合わせの相手 *"the material it was submitted for inclusion in"* が、提出の時の素材か、その後に育った素材か、を言わない。後者に読めば、寄与者（と授権した雇用主）の特許の許諾は、提出の後に他人が足した部分との組み合わせにも届き、寄与者は提出の時に見積もれない範囲を与える。9.1（語が許す限り You に最も広い読み）で読めば後者になりうる。1.5 の変更の一覧（項 5）は組み合わせに届くことを書くが、時点も、寄与者と授権した者がより多く与えることも書かない —— 門の読み手 2 体がどちらもそれを挙げた（E99）。

**形**:
- (i) 提出の時に限る: *"… by its combination with the material it was submitted for inclusion in, as that material stood when the Contribution was submitted"*（+9 語）—— 寄与者が提出の時に見積もれる範囲に閉じる。1.4 §8.1（組み合わせを持たない）より広く、9.1 で読んだ 1.5 より狭い。
- (ii) 変えない —— 9.1 で読めば後に育った素材までが組み合わせの相手になりうる。受け手に最も広いが、読みは割れたまま。変更の一覧（項 5）に、寄与者と授権した者がより多く与えることと、時点が開いていることを書く（一覧の直し L）。
- (iii) 後に育った素材を含むと明示する: *"…, as that material stood then or stands later"*（+9 語）—— 読みの割れを閉じるが、寄与者と雇用主の費用を本文で確定させる。
- (i′) 取り込みの時、取り込まれなければ提出の時（ドシエの代案・2026-12-04）: *"…, as that material stood when the Contribution was included in it, or, if it never was, when it was submitted"*（+約 15 語）—— BSD+Patent の線（取り込みの時）に寄せる。review の間に main が進んでから取り込まれた寄与（反例 (1)）と、提出が複数回の割れ（反例 (2)）が消える。取り込まれない寄与（fork だけが取り込む場合を含む）にも線が立つ。

**材料（採掘 §1.524）**: Apache-2.0 §3 *"by combination of their Contribution(s) with the Work to which such Contribution(s) was submitted"*（時点の語は無いが、*was submitted* の Work と読まれる）。BSD-2-Clause-Patent の *"at the time the copyrighted material was added"*。（**2026-12-04 訂正・採掘**: この語は 2016-01-27 の草案の語。Smith 氏が 2017-03-14 に括弧を外して出した本文〔`rounds/2017-03-license-review-bsd-patent-smith-brackets-removed-hereafter-acquired-observed.txt`〕は *"if, at the time the Contribution is added"* —— 1.6 の一覧の 1.6-1 は後者の語で引く。SPDX に載った承認後の本文の語は照らしていない）Chestek 氏 2025-02-14（個人の立場）*"temporally limited to only what was granted at the time of the contribution"*。

**本文の推し（合議にかける）**: **(i)**。理由: (1) 門の 2 席が挙げた費用（寄与者と雇用主の驚き）に本文で答え、E95 の直し（組み合わせで初めて侵害する寄与者の請求項に届く）は保つ。(2) 承認済みのライセンスも時点で線を引く —— BSD+Patent は *"at the time the copyrighted material was added"*（取り込みの時）、Apache-2.0 §3 は時点の語を持たず *"was submitted"* の Work と読まれる。（**2026-12-04 訂正**: 初めは「Apache-2.0・BSD+Patent と同じ時点」と書いたが、BSD+Patent は取り込みの時で提出の時ではない —— ドシエの反例 (1)。この訂正で (i′) を並べた。）(3) 雇用主が寄与を授権する判断（10.4）を、提出の時に見える範囲で下せる —— 採用の障害を減らす。

**逆側（同じ重さで）**: (a) 受け手に狭い —— 提出の後に足した部分と組み合わさって初めて侵害する寄与者の請求項は、許諾に届かない（Apache-2.0 にも同じ隙間がある）。9.1 で読んだ 1.5 からは受け手の側へ狭める変更なので、変更の一覧に「Narrower for recipients than ACD-1.5 read under Section 9.1; wider than ACD-1.4」と向きを書く。(b) 時点の事実（その時に素材がどうだったか）を示す負担が生まれる。repository の履歴があれば示せるが、forum への提出では難しいことがある。これは Dedicator の側の立証だけでなく、受け手の側の判定の負担でもある —— 1.5 は 2.7 と 4.2 で受け手に判定を求めない設計で、(i)・(i′) は受け手が自分の持つ版のどこまでが「その時の素材」かを知らなければ許諾の範囲が分からない（ドシエの反例 (3)）。(c) 時点の軸が 2 つになる —— 組み合わせの相手は提出の時に固定し、請求項は 1.7 の *now or at any later time* のまま（後に取得した請求項も、提出の時の組み合わせには届く）。2 つを取り違えた読みを防ぐ説明が逐条に要る。(d) +9 語（B3）。(e) 2.3(a) 第 1 肢の *anything derived from it* との関係 —— 派生物を後に他の素材と組み合わせた場合は (a) の組み合わせの肢ではなく、派生物の中の *subject matter in the Work* の肢で読む。(i) はこれを変えない。

**反例（ドシエ・2026-12-04）**: (i) へ —— (1) 提出と取り込みの時点がずれる（版 X に出した PR が X+5 で取り込まれると、X〜X+5 に他人が足した部分との組み合わせで初めて侵害する請求項が外れる）、推しの理由 (2) の誤り（上で訂正）。(2) 提出が複数回（PR に push し直す）—— どれが「提出の時」か。10.4 の *submits* と往復して最後の提出と読めるかを逐条に。(3) 受け手の判定の負担（逆側 (b) に入れた）。(4) 推しを支える側: 後に育つ素材まで含む (iii) は、雇用主が 10.4 の授権を拒む理由になる（B2 の採用の障害）。(i′) へ —— (1) 一部だけ取り込まれた寄与（cherry-pick・squash）は「取り込まれた」かが割れる（取り込まれた部分は取り込みの時、残りは提出の時、と読めるかを逐条に）。(2) 取り込んだ後に revert し、後で入れ直した寄与 —— 最初の取り込みか最後か（*first included* なら線は 1 本だが、入れ直しの時の素材との組み合わせが外れる）。(3) fork だけが取り込んだ場合は「取り込まれなかった」側（提出の時の元の素材との組み合わせ）—— 意図どおりなら逐条に 1 行。(4) +約 15 語（(i) より +6）。

**本文の推しの見直し（2026-12-04・反例を受けて）**: 推しを **(i′)** に替える。(i) の反例 (1)(2) は日常の review の流れで起き、(i′) の反例 (1)〜(3) は稀な場面で、逐条の 1〜2 行で答えられる。語の費用（+6 語）は B3 に効くので、合議で (i) と (i′) を並べて決める。
**外向きの冊への当て（ドシエ・2026-12-04）**: 組み合わせの範囲を言うのは 2 か所 —— ADOPTING の 1.5 の 2.3(a) の段（組み合わせに届き寄与者が多く与える・時点は言わない —— 1.5 の記述として正しい）と FAQ の 1.4 の段（E95 の読みが割れる —— 1.4 の記述として正しい）。REVIEWERS の *the combination* は 3 つの性質の組み合わせで別の意味。(i)・(i′) を採れば 1.6 の項に時点を足すだけで、1.4・1.5 の記述は変えない。ただし外向きの冊は 1.5 の 2.3(a) の時点の割れ（E99）を述べていない —— 1.5 を選ぶ採用者（寄与を受ける雇用主）に要るので、ADOPTING に足すのはドシエの次の PR。
**測定（機械層・2026-12-04・`measure_clause_overlap.py --compare` と `--sentences`・Before は main の 1.6 草案）**: 語数（道具の数え方・作用の条）は (i) +9 語（§2.3 の 183 → 192）、(i′) +20 語（183 → 203）。**45 語の線は Before で既に越えている** —— 道具は 2.3 の (a) と (b) を 1 文（「…; and (b) …」）と数え、Before 92 語 → (i) 101 語 → (i′) 112 語（全草案で最長の文・2 位は 7.2(c) の 49 語）。#329 の型は (i′) で悪化する。(i′) は代名詞が増え（*included in it, or, if it never was, when it was submitted* の *it* が material か Contribution かを読む所）、先行詞の読み直しの候補が 7 件 → 10 件。そろえ残し 0・新しい全称 0。**時点の語**: 草案の他の所は 1.11 *"when it is submitted"* と 10.4 *"states otherwise when it is submitted"* の 2 か所で、どちらも提出の時を現在形で言う。(i) の *when the Contribution was submitted* は同じ時点で形だけ違い、(i′) の *when the Contribution was included in it* は草案に他に無い新しい時点（10.5 の *causes to be included with it* は別の意味）。

**測定を受けた本文の見直し（2026-12-04）**: (i′) は 2.3 の 1 文を 112 語にする —— 時点を (a) の中に足さず、2.3 の末に独立の 1 文で置く形 (i″) を並べる: *"The material that a Contribution was submitted for inclusion in is taken as it stood when the Contribution was included in it or, if it never was, when it was submitted."*（約 +30 語・最長の文は伸びない・測定は待ち）。語数は (i″) が最も多いので、合議では (i)・(i′)・(i″) を、時点の正しさ（反例）・文の長さ（#329）・語数（B3）の 3 つで並べる。
**(i″) の測定（機械層・2026-12-04）**: +31 語（§2.3 の 183 → 214）、2.3 の (a)(b) の文は 92 語のまま、新しい文は 31 語。新しく足した *it* は (i′) 3・(i″) 4 で、3 つ目の先行詞が割れうる —— 採った形は最後の 2 つを *the Contribution* と書いて割れを消した（機械層の測り直しで Contribution と割れる *it* は 0）。*included*・*is taken as*・*stood* は草案に他に無い時点の語。

**採否（合議・議題 74・2026-12-04・5 / 0 / 0）**: **(i″) を採った** —— *"The material that a Contribution was submitted for inclusion in is taken as it stood when the Contribution was first included in it or, if the Contribution was never included in it, when the Contribution was submitted."*（+37 語・2.3 の末の独立の段落）。条件: 統合 —— 省略を書き切る（最後の *it* も名詞に）。ドシエ —— *first included*（revert と入れ直しで割れない）、一部だけ取り込まれた寄与は逐条に 1 行（取り込まれた部分は取り込みの時・残りは提出の時）。機械層は 1 巡目に (i)（+9 語・1.11・10.4 の *when it is submitted* と揃う）を推し、2 巡目に、場面の反例（review の間に main が進む・提出が複数回）が語数より重いとして (i″) へ替えた。採掘 —— 前例の 2 つの語（BSD+Patent の取り込み・Apache-2.0 §3 の提出）をそのまま並べた形。逆側: +37 語は 4 つの形のうち最も多い（B3）。

## 3. T185 —— 7.2(b) が後の排他的ライセンシーを縛る範囲（errata E103・門の差 G9・束 1・2026-12-04・本文 28）

**文（凍結した 1.5 と 1.6 草案の出発点で同じ）**: 7.2 *"This Dedication binds, to the fullest extent the law permits: … (b) any person to whom a Covered Right, or a Patent Claim that Section 2.3 reaches, is later transferred or exclusively licensed;"*。1.4 §2.8 は *"any person to whom a Covered Right, or a patent claim that Section 8 reaches, is transferred"* で、排他的ライセンシーを名指さない。

**欠陥（門の席 B・E103）**: 1.5 は排他的ライセンシーを新たに縛る（受け手に広い・後のライセンシーに狭い）が、変更の一覧（項 23）は *"Read as the same in effect"* と書いた。縛る相手には、他者に対して権利を行使できない排他的ライセンシーも入り、その者には何の守りも生まずに 5.1 ほかの約束だけが掛かる —— 席 B の「適用していない者を縛る」の広さ。

**形**:
- (a) 他者に行使できる者に限る: *"… is later transferred, or exclusively licensed if the licensee is entitled to enforce it against others;"*（+10 語）—— 受け手を訴えうる者だけを縛る。*entitled* は契約で与えた権利と、法が与える訴える資格（例: 著作権の排他的権利の持ち主）の両方を拾う（採掘の 1.526 節の続き・OWFa 3.1.3 の *"has been given the right to enforce"* は契約の語に読めるので採らない）。
- (b) 1.4 の形に戻す（*exclusively licensed* を外す・−2 語）—— 排他的ライセンシーを縛らない。
- (a′) (a) に救済と時点の語を足す（ドシエの代案・2026-12-04）: *"… or exclusively licensed if the licensee is or becomes entitled to enforce it, or to recover for its infringement, against others;"*（+18 語）—— 損害賠償だけを求められる排他的ライセンシーと、後から行使の資格を得た者も縛る。
- (c) 変えない —— 一覧の項 23 だけを直す（*Wider for recipients; narrower for a later exclusive licensee, who is now bound, Section 5.1 included*・一覧の直し L）。

**材料（採掘 §1.526）**: OWFa 3.1.3（Rosen 氏 2013-08-18 が引いた）。Rosen 氏 2000-08-31（OpenSales）*"only the legal or beneficial owner of an exclusive right under a c[opyright] …"* の当事者適格の線。Smith 氏 2020-01-01（Mulan PSL・*"doesn't limit what sort of … 'patent licensee'"*・向きは防御的停止の引き金で違う）。

**本文の推し（合議にかける）**: **(a)**。理由: (1) 7.2(b) が排他的ライセンシーを縛る目的は、Dedicator が排他的な許諾を出して受け手を訴えさせる回り道を塞ぐことで、それに要るのは行使できる者だけ。(2) 行使できない排他的ライセンシーには守りを生まない約束（5.1 ほか）だけが掛かる広さを外し、席 B の指摘に本文で答える。(3) 受け手の守りは減らない —— 行使できない者は受け手を訴えられない。(4) 2.5 の *not to authorise or assist* が Dedicator の側の回り道を既に塞ぐので、7.2(b) が唯一の層になるのは排他的ライセンシーが Dedicator の手を借りずに訴える場面で、それは「行使できる者」とちょうど重なる（ドシエの反例 (4)）。

**逆側（同じ重さで）**: (a) 行使できるかは法域の当事者適格の法が決めるので、縛られるかが国で割れ、ライセンシー自身にも受け手にも判定の負担が生まれる（9.1 の広い読みは事実の判定を助けない）。(b) 単独では訴えられず、権利者と共同でなら訴えられる排他的ライセンシー（米国の特許の実務の型）は、*entitled to enforce* に入るかが割れる —— ただし共同の原告になる権利者は Dedicator で、2.5 の *authorise or assist* で加われないので、受け手への害は生じにくい（この読みは確かめていない）。(c) +10 語（B3）。(d) (b) の形（1.4 に戻す）より受け手に広く、(c)（1.5 のまま）より後のライセンシーに軽い —— 一覧の項に両方の向きを書く。(e) 7.2 の頭の *to the fullest extent the law permits* が、そもそも後の排他的ライセンシーを縛れるかを法に委ねている（先の非排他的な許諾が後の譲受や排他的な許諾に優先するかは、法域の法が決める。条文はここで引かず、確かめてもいない）—— (a) はこの限りを変えない。

**反例（ドシエ・2026-12-04）**: (a) へ —— (1) 一部の救済だけを持つ排他的ライセンシー（損害賠償は求められるが差止めは求められない型・法域による・確かめていない）が *entitled to enforce it* に入るか割れ、入らない読みでは回り道が残る —— 代案 *"or to recover for its infringement"*。(2) 時点 —— 許諾の時は行使の権利が無く、後の契約の変更で与えた場合、許諾の時と読めば 2 段の契約で回り道が開く —— 代案 *"is or becomes entitled"*（+2 語）。(3) 分野・地域を限った排他的許諾 —— その範囲で縛られるのか全体でか。害は小さい（受け手を訴えうるのは行使できる範囲だけ）が、一覧の向きの書き方に影響。(4) 推しの理由 (4) に入れた。(a′) へ —— *or to recover for its infringement* は法が与える損害賠償だけの資格（登録の無い独占的な許諾など・法域による・確かめていない）も拾うので守る範囲は (a) より広く、席 B への答え（行使できない者に約束だけが掛かる広さを外す）は保つ。*is or becomes entitled* は「資格を得た時から縛る」と読め、得る前の約束違反は生じない（害なし）。

**本文の推しの見直し（2026-12-04・反例を受けて）**: 推しを **(a′)** に替える。(a) の反例 (1)(2) はどちらも回り道を開き、(a′) はそれを閉じて席 B への答えを保つ。費用は +18 語（(a) より +8）で、合議で (a) と (a′) を並べて決める。
**外向きの冊への当て（ドシエ・2026-12-04）**: 「誰が縛られるか」を言うのは FAQ A9（FAQ・FAQ-2）と QUESTION-INDEX で、どれも 1.4 §2.8 の承継人・譲受人・相続人・人格の代理人・管財人。排他的ライセンシーを縛ることは外向きの冊のどこにも無い —— 1.5 を適用した今、1.5 の 7.2(b) は 1.5 を選ぶ採用者（排他的許諾を出す予定のある者）に要る情報なので、(a)(a′)(b)(c) のどれを採っても QUESTION-INDEX と ADOPTING の 1.5 の項に 1.5 の 7.2(b) を足す（ドシエの次の PR）。
**測定（機械層・2026-12-04）**: (a) +10 語（§7.2 の 90 → 100・(b) の文 32 語）、(a′) +18 語（90 → 108・(b) の文 40 語）—— どちらも 45 語未満。代名詞は (a) +1・(a′) +2（*it* / *its* は Covered Right か Patent Claim）。許可の声の検出は (a) の *is entitled* を ⚠ で出し、(a′) の *is or becomes entitled* は 0 —— **道具の取りこぼし**（語の間に *or becomes* が入ると拾わない・機械層が直す）で、(a′) が許可の声を持たないのではない。そろえ残しの候補: 同じ条の 7.2(c) は *"entitled to exercise or enforce"* で、(a)・(a′) の *entitled to enforce it* と形がずれる —— 排他的ライセンシーで要るのは他者に対する行使（enforce）なので、*exercise* を入れないのは意図した差として逐条に書く。この条を引く条: 1.3・4.1・6.1（6.1 は *"except as Section 7.2 states"* と内容を述べる形）。
**採否（合議・議題 74・2026-12-04・5 / 0 / 0）**: **(a′) を採った** —— 7.2(b) *"… is later transferred, or exclusively licensed if the licensee is or becomes entitled to enforce it, or to recover for its infringement, against others;"*（+18 語）。条件: 統合 —— 一覧の項は 1.4 より受け手に広く、1.5 より狭い（このリポジトリが適用する 1.5 からは狭まる）の両側を書く（1.6-2）。採掘 —— 英国 CDPA s.101 と米国 17 U.S.C. §501(b) は書面の排他的ライセンシーに法から訴える権利を与えるので (a) でも拾える。日本の著作権法 112 条 1 項は差止めを請求できる者に独占的ライセンシーを挙げないので、*or to recover for its infringement* は、**差止めの資格を法が与えず、賠償の資格だけを与えうる法域で、行使の資格の無い排他的ライセンシーが受け手に賠償を求める余地を閉じるための予防**で、日本はその候補 —— 独占的な利用許諾を受けた者が侵害者に賠償を求めることを明確に認めた日本の判決は、採掘の当て（裁判所の判例ポイント）では確かめられなかった（近い 2 件: 紋次郎図柄事件〔知財高裁・独占的被許諾者自身の賠償が認められたかは要旨から読めない〕、ウルトラマンキャラクター事件〔知財高裁 平成 23 年 7 月 27 日・著作権者を相手の債務不履行で、侵害者が相手ではない〕・全文は読んでいない）。判例の全文の照合は `QUESTIONS-FOR-COUNSEL.md` の候補に残す。機械層は 1 巡目に (a)（+10 語）を推し、2 巡目に (a′) へ替えた。7.2(c) の *exercise or enforce* と揃えないのは意図した差（逐条に書いた）。E91 は変えない（議題 74 の C）—— (a′) と矛盾しない。

## 4. T177 —— 2.5(c)・2.6 の人格権の約束が Dedicator 自身の権利だけになった（errata E100・門の差 G5・束 2・2026-12-04・本文 28）

**文（凍結した 1.5 と 1.6 草案の出発点で同じ）**: 2.5 *"The Dedicator covenants not to assert or exercise against You, and not to authorise or assist any other person to assert or exercise against You: … (c) any of the Dedicator's Moral Rights in the Work; …"*。2.6 *"The Dedicator also waives all the Dedicator's Moral Rights in the Work, and consents to every act, by You or by anyone who receives the Work or anything derived from it, from anyone, that would otherwise infringe them. The waiver, the consent, and the covenant in Section 2.5(c) extend to no other work of the Dedicator."*。1.4 §12.2 は *"The Dedicator covenants not to exercise, and not to authorise or assist any other person to exercise, Moral Rights in the Work against You …"* で、他人が持つ人格権の行使を助けることも止めていた。

**欠陥（門の席 A・E100）**: 著作者がその権利を手放せない国で、会社の Dedicator が、従業員の著作者が派生物に対して同一性保持の請求を起こすのを助けられるようになった（1.4 はそれを止めていた）。受け手に狭い。1.5 の一覧の項 8 はこの項を「Wider」とだけ書いた（1.6 の一覧の 1.5-8 で直した）。1.5 の逐条は「(c) は Dedicator の人格権だけ」と書き、狭めた理由を残していない。

**形**:
- (a) 2.5(c) を 1.4 の範囲へ戻す: *"(c) any Moral Rights in the Work;"*（−3 語）—— 最も安い。ただし 2.5 の頭の *assert or exercise* の肢にも掛かるので、Dedicator が他人の代理として行使する場面まで止め、7.2(c) が縛る相続人ほかには、自分が別に持つ人格権（例: 相続人が共著者でもある）まで縛る読みが立つ —— 1.3 末文（承継しても、Dedicator から得たのでないものについて Dedicator にならない）と向きが逆になる。
- (b) 助けない約束の肢だけを 2.6 に戻す: 2.6 の第 1 文の後に *"Nor will the Dedicator authorise or assist anyone to exercise any Moral Rights in the Work against You."*（+18 語前後）—— 放棄と同意は Dedicator 自身の権利のまま、1.4 §12.2 の「他人の行使を助けない」だけを戻す。7.2(c) が縛る相続人ほかも、自分の権利の行使は止められず、他人の行使を助けることだけが止まる（1.4 §12.4 と同じ）。
- (c) 変えない —— 1.6 の一覧の 1.5-8 が向き（人格権については受け手に狭い）を書いたので、それで足りるとする。

**材料（採掘）**: 決める側の文は 0。起草の前例は OWFa 6（Rosen 氏 2013・readings-2 §1.227）と PUWL（readings-2 §1.218）—— どちらも「自分の権利の放棄」と「他人を助けない約束」を分けて持つ。(b) はこの形。

**本文の推し（合議にかける）**: **(b)**。理由: (1) 席 A の場面（会社の Dedicator が従業員の著作者の請求を助ける）を本文で塞ぎ、1.4 の守りを戻す。(2) (a) の安さは魅力だが、相続人ほかの自分の権利まで縛る読みを開き、1.3 末文と食い違う。(b) は Dedicator 自身の行為の約束で、他人の権利には触れない（6.1 の *affects no right held by a person other than the Dedicator* と両立する）。(3) 前例の形（OWFa 6・PUWL）と同じ分け方。

**逆側（同じ重さで）**: (a) 会社の Dedicator に重い —— 従業員の著作者が自分の権利を行使するとき、会社はそれを助けられない。労働法の上で雇用主が従業員の権利の行使を支える義務がある国では、約束と義務がぶつかる読みがありうる（独・仏 —— 確かめていない）。(b) 審査者が「他人の権利に関わる約束」と読み、6.1 と緊張すると見る余地 —— 約束は Dedicator の行為だけを縛り、従業員の権利は残る、と逐条に書く。(c) +18 語前後（B3）。(d) 7.4 の受益者（約束に依拠できる者）に人格権の約束が入るので、この新しい約束にも依拠できる —— 向きは受け手に広い。(e) 6.3 の除外（著作者・推薦を装う虚偽の表示）は 2.6 に掛かるので、この約束にも掛かる —— 偽りの著作者の主張を助けることは止めない。

**反例（ドシエ・2026-12-04）**: (1) **(b) を 2.6 に置くと 7.4 の受益者の列から外れる** —— 7.4 は *"the covenants in Sections 2.5, 5.1, 5.2, and 5.3"* だけで 2.6 を含まない。上の逆側 (d)「7.4 の受益者に入る」は (b) の置き場では成り立たない（本文の誤り）。直すなら 7.4 に 2.6 を足す（+1 語）か、約束を 2.5 に置く。語も *"Nor will the Dedicator"* でなく *"The Dedicator also covenants not to authorise or assist …"* にすると 2.7 の *covenant* と 7.4 の語に揃う。(2) **(a) の読み**: 相続人ほかが自分の人格権まで縛られる読みは立つが、1.4 §12.2（*"Moral Rights in the Work"*・誰のとも言わない）と §12.4（死後に行使できる者を縛る）が同じ範囲で、**1.4 にも在った読み**。(a) は 1.4 より悪くならず、1.4 の割れを戻すだけ。1.5 の 1.3 末文はその読みを弱める側に働くが、7.2 が全体で縛るので割れは残る。(3) *authorise or assist* と法の義務 —— 裁判所の命令での証言・文書の提出を *assist* と読む余地（1.4 と同じ語・確かめていない）。2.5 の頭の語なので (c) だけの話ではない —— 2.5 全体の種として全数の表に置く（*voluntarily* を足すか、逐条に「任意の助けに限る」読みを書くか）。

**本文の推しの見直し（2026-12-04・反例を受けて）**: 推しを **(a)** に替える。(a) は 2.5 の中なので 7.4 の受益者に入り、1.4 §12.2・§12.4 と同じ範囲を −3 語で戻す。(a) の逆側（相続人ほかの自分の権利）は 1.4 から在った読みで、(a) が新しく開くものではない。(b) を採るなら、2.6 に *"The Dedicator also covenants not to authorise or assist anyone to exercise any Moral Rights in the Work against You."* を置き、7.4 に 2.6 を足す形 (b′)（約 +20 語）—— 相続人の割れを避けるが語が多い。合議で (a) と (b′) を並べる。
**外向きの冊への当て（ドシエ・2026-12-04）**: 外向きの冊は「人格権の約束は誰の権利か」を 1.4 §12 の語で述べ、他人の行使を助けない約束にも 1.5 の狭まりにも触れていない（FAQ の社員の人格権が残る段、FAQ-2 の相続人の段）。(a) か (b′) を採れば 1.6 の項に「他人の行使を助けない」を足す。
**測定（機械層・2026-12-04）**: (a)（2.5(c) の *"any of the Dedicator's Moral Rights"* → *"any Moral Rights"*）: −3 語（§2.5 の 148 → 145）。2.5 は (a)〜(d) が 1 文。2.5 を参照する条は 10 で、7.2(c)「as to Sections 2.5(c) and 2.6, any person entitled to exercise or enforce the Dedicator's Moral Rights … after the Dedicator's death」が 2.5(c) を指す —— (a) にすると 7.2(c) で縛られる人が the Dedicator's の限定の無い 2.5(c) に縛られる読みの候補（相続人が持つ自分の著作の人格権まで —— ドシエの反例 (2) のとおり 1.4 にも在った読み）。6.3 も 2.5(c) を指す。 (b′)（2.6 に約束 + 7.4 に 2.6）: +21 語（§2.6 の 58 → 78・§7.4 の 27 → 28）。新しい句は 2.5 の柱書と同じ語だが、2.5 は *any other person*、(b′) は *anyone* —— 揃わない。**そろえ残し（道具の数えない形）: 8.2 の責任の制限の例外 *"in breach of Section 2.5, 5.1, 5.2, or 5.3"* に 2.6 が無い** —— (b′) の新しい約束の違反は 8.2 の制限に掛かる読みになる（(b′) を採るなら 8.2 にも 2.6 を足す・+1 語）。6.3 と 7.2(c) は既に 2.6 を名指すので、6.3 の除外と 7.2(c) の承継は新しい約束にも及ぶ。 → 推し (a) の支え: (a) は 2.5 の中なので 7.4 の受益者と 8.2 の例外の両方に既に入る。(b′) は 7.4 と 8.2 の 2 か所を直す要があり、語も 2.5 と揃わない。
**採否（合議・議題 79・2026-12-04・5 / 0 / 0）**: **(a) を採った** —— 2.5(c) を *"any Moral Rights in the Work"* へ（−3 語）。条件: 統合 —— 一覧の項は「誰の人格権に届くかは 1.4 §12.2 と同じ・1.5 より広い」の両側（1.6-3）。ドシエ —— 一覧の項に 1.4 にも在った読み（7.2(c) が縛る相続人ほかの自分の人格権）を逆側、逐条に *assert or exercise* の肢が代理の行使も止めることを 1 行（UNIQUE-READING §19.2）。機械層・採掘も (a)。

## 5. T180 —— 1.4 §7.2 の *repeatedly and systematically* と §2.2 の撤回の明文が 1.5 に無い（errata E105・門の差 G14・束 3・T176 より先に決める・2026-12-04・本文 28）

**文（凍結した 1.5 と 1.6 草案の出発点で同じ）**: 1.6 *"Covered Rights include copyright, rights in performances, recordings, and broadcasts, sui generis database rights, rights against unfair extraction, and any similar right."*。2.2 *"The Dedicator grants You a licence to exercise all Covered Rights for any purpose whatsoever, …. It includes the right to use, study, reverse engineer, reproduce, extract, re-utilise, adapt, …"*。7.1 *"This Dedication is made irrevocably."*。1.4 §7.2 は、Work の内容の全部または実質的な部分を、反復かつ系統的に、限り無く条件無く抽出し再利用してよいと明示し、1.4 §2.2 は、この Dedication のどこも Dedicator に撤回を許さないと明示していた。

**欠陥（門の席 B・E105・LOW・一覧に無かった）**: データベース権の承継人が「重要でない部分の反復かつ系統的な抽出は明示に入っていない」と主張しうる（席 B）。効果はおそらく保たれている（2.2 が *all Covered Rights for any purpose whatsoever* と *extract, re-utilise* を持ち、1.6 が sui generis のデータベース権を名指す）が、明示の語は無い。1.6 の一覧の 1.5-32 が向き（明示の語の上で受け手に狭い）を書いた（PR 7352）。

**形**:
- (a) 2.2 に 1 文を足す: *"It includes extracting and re-utilising any part of the Work's contents, repeatedly and systematically."*（+14 語）—— 重要でない部分の反復かつ系統的な抽出（データベース権の典型の禁止の行為）を明示に入れる。1.4 §7.2 の *the whole or any substantial part* より広く *any part* とする。
- (b) 7.1 に撤回の明文を戻す: *"Nothing in it permits the Dedicator to withdraw it."*（+9 語）—— 7.1 の *made irrevocably* と 2.4 の *irrevocable* が同じことを言うので、効果は変わらない。
- (c) 変えない —— 1.6 の一覧の 1.5-32 が向きを書いたので足りるとする。

**材料（採掘 §1.530）**: Piana 氏 2023-01-16（理事）が、MAPOD4D の *"Any right not specifically expressed in this license is not granted"* について *"There is no mention of other controlled rights necessary to use of the software, such as database rights or patents."* と書いた —— 明示の付与が権利を名指さないまま黙示を閉じる形への批判。ACD は 1.6 でデータベース権を名指し、2.2 で全部の Covered Rights を許諾するので、批判の的の形ではない。ただし 6.1 が黙示を閉じる（G3 / T176）以上、明示の語が足りているかの重みは増す。

**前例の列（採掘・2026-12-04）**: データベース権の半分は §1.530（Piana 氏）。撤回の半分は review-precedents の MIT-I（Irrevocable MIT License・撤回できないことだけを論点にした唯一の審査・2025-08）—— 元委員長の Chestek 氏 2025-08-15 *"all that really would need to be done is insert the words \"perpetual\" and \"irrevocable\" in the grant language."*、Smith 氏 2025-08-14 *"Making a license irrevocable is fine, and many OSI licenses do that (for example, Apache 2.0)"*、**その時の委員長**の Berkus 氏 2025-08-15 *"I think it's a bit redundant for the reasons Pam gives"*（readings-2 §1.260・役は Check 505 の在任の表 —— 委員長は Chestek 氏が 2019-02〜2025-03、Berkus 氏が 2025-03〜2026-02。採掘が最初の便の「委員長 Chestek 氏」を直した）。当たり方: 「足りる」と言われたのは *perpetual* と *irrevocable* の語で、1.6 はその語を 2.1 *"irrevocably surrenders"*・2.4 *"irrevocable, perpetual"*・7.1 *"This Dedication is made irrevocably."* に持つ。落ちたのは、撤回する力が無いことを言い直す 1.4 §2.2 の第 2 文で、元委員長が挙げた語の外 —— (c) を支え、委員長の「冗長」も同じ向き。逆側: (1) MIT-I は 2025-12-19 に委員会が取り下げ、理由は確定していない —— 「語だけで足りる」が承認の基準として確かめられたわけではない。(2) MIT-I は許諾の撤回の話で、ACD の 7.1 は対価の無い献呈 —— 対価の無い約束を撤回できるかは法の問い（`QUESTIONS-FOR-COUNSEL.md` の問 (i)）で、1.4 の第 2 文もそれを解いてはいなかった。落としても法の層は変わらないとも、審査者が「撤回できるのか」と訊く足場が増えるとも読める。

**本文の推し（合議にかける）**: **(c)**、ただし (a) を並べる。理由: (1) 2.2 は「全部の Covered Rights を、どの目的にも」行使する許諾で、1.6 がデータベース権を名指すので、データベース権が禁じる行為（重要でない部分の反復かつ系統的な抽出を含む）は明示の許諾の中に在る。*extract, re-utilise* も名指されている。(2) (a) は +14 語で、1.5 が外した「同じことを 2 度言う」の形を 1 つ戻す（B3）。(3) (b) は効果を変えない言い直しで、7.1 と 2.4 が既に言う。
**推しが (a) に替わる条件**: 束 2 で T176（6.1 の黙示の排除）を残すと決め、かつ反例か前例が「データベース権の承継人が明示の列挙の外を主張した」場面を示すとき —— Piana 氏の批判の条件（明示に書き漏らしが無いこと）を満たす側に寄せる。

**逆側（同じ重さで）**: (a) 席 B の場面は、明示の語が無いことだけを足場にする主張で、勝つかは別として争いの種は残る（(c) の費用）。(b) 1.4 から 1.5 で明示の語を外したことを一覧（1.5-32）が書いたので、審査者は「なぜ外したか」を問いうる —— 答えは「同じことを 7.1・2.4・2.2 が言う」で、逐条に書く。(c) (a) の *any part* は 1.4 の *the whole or any substantial part* より広い明示で、1.4 にあった語の戻しではない —— 一覧の項に向き（受け手に広い・明示の語で）を書く。(d) sui generis のデータベース権は EU と英国ほかの法が与える権利で、米国や日本には無いと理解している（条文はここで引かず、確かめていない）—— (a) の語はそれらの法域では何も足さない。

**反例（ドシエ・2026-12-04）**: (c) が崩れうる場面 —— (1) **消した履歴が「狭めた」の証拠に読まれる**: 1.4 §7.2 は *repeatedly and systematically, without limit and without condition* を明示し、1.5 はそれを消した。redline と一覧は公開で、承継人は「明示を消したのは狭める意図」と論じうる（起草の経緯を読む法廷で最も強い）。9.1 は (c) を支えるが消した事実は残る —— (c) を採るなら、1.6 の一覧の 1.5-32 に「消した語は 2.2 の *all Covered Rights* と *extract, re-utilise* に含まれ、狭めない」と書くのが条件（本文の外の証拠に頼る点は逆側）。(2) 2.2 の *extract, re-utilise* は EU データベース指令 7 条 1 項（全部・相当部分）の語で、7 条 5 項（重要でない部分の反復・系統的な抽出）は「許されない」と禁止の形で書かれる。全部の Covered Rights の許諾が 7 条 5 項の行為を覆うのは同じ権利の範囲だからだが（CJEU British Horseracing Board C-203/02 の読み・判決の写しで照らしていない）、法廷が「権利の行使」でなく「法の禁止」と読めば列挙の外の余地。(3) 崩れない側: データベースを不法行為で守る法域では、2.2 の許諾でなく 2.5(d) の約束が受け持つ。撤回の明文は 2.4 *irrevocable*・7.1・3.1 で働きが重なり、法定の撤回権（UrhG 42 条・CPI L121-4）はどの語でも外せない —— (c) で崩れる場面は無い。(a) の逆側: +14 語で 1 つの権利の 1 つの型だけを名指すと、他の権利の同じ型（放送の反復的な再送信など）に列挙が無いことを狭く読ませる種。

**反例を受けた本文の見直し（2026-12-04）**: 推しは (c) のまま、(a) を並べる。ただ反例 (1)(2) は (a) へ寄せる重さがあり、(c) を保つなら一覧の 1.5-32 の語を「effect is likely kept」から「消した語は 2.2 の *all Covered Rights* と *extract, re-utilise* に含まれ、狭めない」へ寄せるのが条件 —— 合議で (a) と (c) を、反例 (1)（消した履歴）と (a) の逆側（1 つの型だけの名指し）で並べる。
**外向きの冊への当て（ドシエ・2026-12-04）**: データベース権に触れる外向きの行（FAQ・REVIEWERS・QUESTION-INDEX・EXAMPLES・B10）は全部 1.4 の §7.1・§7.2 として述べていて、1.4 の記述として正しい。1.5 の語でデータベース権を言う所は QUESTION-INDEX に PR 7414 で足した。
**測定（機械層）**: —（待ち）
**採否（合議）**: —（待ち。T176 の採否はこの後）

## 6. T173 —— 6.4 第 2 文の *is not the Dedicator's to give* が、別の立場（親権・代理）での同意まで否定すると読める（束 2・1.5 の試作 §22 から引き継ぐ・2026-12-04・本文 28）

**文（凍結した 1.5 と 1.6 草案で同じ）**: 6.4 *"This Dedication grants no permission under the law of data protection or under a right of privacy, publicity, or personality. Where the Work contains another person's personal data, likeness, voice, or performance, any permission that law requires is not the Dedicator's to give. Section 2.5(d) is a promise not to assert; it grants no such permission."*。句は 1.0 §11.4 から在り、1.4 で errata E43 が *a person other than the Dedicator* に限った（Dedicator 自身の肖像・声については偽だったため）。

**欠陥（別の AI の PR 4517 の指摘・1.5 の試作 §22 で 72 が当てた）**: *the Dedicator's* は、Dedicator である人がその役の外で持つ権限（子の写真に ACD を当てた親が、子のための手続で親として与える同意・代理人の同意）にまで掛かると読める —— 「Dedicator には与えられない」と本文が言い切ると、別の手続で正しく与えた同意の効力を争う材料になりうる。

**形（1.5 の試作 §22 の 3 つ）**:
- (a) PR 4517 の案: 第 2 文を *"Where another person's permission is required for use of personal data, likeness, voice, or performance in the Work, this Dedication does not supply it."* へ（−2 語）—— 主語を *this Dedication* にし、Dedication が何をしないかだけを言う。
- (b) 最小の別案: 第 2 文の末に *under this Dedication* を足す —— *"… any permission that law requires is not the Dedicator's to give under this Dedication."*（+3 語）—— 別の手続での同意は文の外に出て、*not the Dedicator's to give* が 2.5(d) の在る理由（他人の権利は Dedicator のものでない）を伝える働きは残る。
- (c) 変えない。

**材料（採掘）**: 決める側の文は語の形について 0。関連は review-doctrine §1.117（ViraTrace 2020-12・データ保護法にライセンサーは登場しない・Turner 2020-12-11・against-2 #256）—— データ保護の同意をライセンスの外に置く向きの材料で、6.4 第 1 文の支え。第 2 文の主語を論じた文は無い。

**本文の推し（合議にかける）**: **(b)**。理由: (1) E43 は、理由を外して「ここでは許しを与えない」とだけ言う代案を、理由が 2.5(d) の在る理由を読み手に伝えるので採らなかった —— (a) はその代案と同じ形で、E43 の理由に答えない。(b) は理由を残したまま別の立場を開く。(2) +3 語で、6.4 の他の文に触れない。
**逆側（同じ重さで）**: (a) *under this Dedication* は 6.4 第 1 文（*grants no permission under the law of data protection …*）と重なって見える —— 同じことを 2 度言う型（Chestek 氏 2026-01-24 の「説明を本文に置かない」）。(b) Dedicator が別の手続で同意を与えたと、ACD の通知だけを根拠に主張する読みを招かないか —— (b) は「この Dedication の下では与えない」とだけ言うので、通知を同意の根拠にする読みは立たない、と逐条に書く。(c) 1.4 と同じ句を変えるので、1.6 の一覧に 1.4 からの差の項（向き: 受け手には変わらない・Dedicator が別の立場で与える同意を本文が否定しない）が要る。(d) 米国の規則（PR 4517 が引いた 16 CFR 312.5）は rounds/ に写しが無いので、場面の例としてだけ書く。

**反例（ドシエ・2026-12-04）**: (1) (b) は推しの理由そのものを弱める —— 「この Dedication の下では Dedicator が与えるものでない」は、文書が何をしないかの文（= (a) の言うこと・6.4 第 1 文と重なる）に読め、E43 が守った「他人のものだから」の理由が語の上で薄まる。代案は立場で限る形 —— 親・代理人の同意の問題は立場の問題だから。(2) どの形でも、Dedicator 自身が被写体の親で写真にも ACD を当てた場面で、通知を子の同意の根拠にする読みは立たない（4.2・6.4 第 1 文）—— 逐条に 1 行。

**反例を受けた本文の見直し（2026-12-04）**: 形 (b″) を足し、推しを替える —— *"… any permission that law requires is not the Dedicator's to give in its capacity as a Dedicator."*（+6 語）。4.1 の *"other than in Your capacity as a Dedicator"* と同じ語の型で、理由（他人のもの）を残し、第 1 文と重ならず、別の立場（親権・代理）での同意を文の外に出す。ドシエの代案 *"in that capacity"*（+3 語）は *that* の先行詞が文に無いので、立場を名指す形にした。**推し: (b″)**（並べる: (a)・(b)・(c)）—— 下の測りで (b‴) に替えた。逆側: +6 語。*its* は 1.5 が Dedicator を受ける代名詞（5.1 *"covenants that it will not"*）だが、個人の Dedicator には人称が合わない読みを招く —— 機械層の測りで先行詞の候補を見る。

**測定（機械層・2026-12-04・(a)(b) の分・(b″) は待ち）**: (a) +1 語（道具の数え・§6.4 の 56 → 57）—— 新しい文の *does not supply it*（permission）と直後の既存の *it grants no such permission*（2.5(d)）の 2 つの *it* が並び、代名詞の候補 3。*Dedicator* が 6.4 から消える。(b) +3 語（56 → 59）—— *under this Dedication* は草案に既に 2 か所、6.4 第 1 文の *under the law of data protection* と 4 語の連なりの重なりは 0。

**(b″) の測定（機械層・2026-12-04）と形 (b‴)**: (b″) は +6 語（§6.4 の 56 → 62）。*its* の先行詞の候補は *the Dedicator's*（所有格）と、同じ文の前半の *another person's* の 2 つ —— 近い読みは Dedicator だが、所有格の *the Dedicator's* を *its* で受ける形は草案に他に無く（*its* は草案に 17 か所・Dedicator を受けるのは 5.1 の主語の *it* の形だけ）、個人の Dedicator を *it* で受けない読みも残る。そこで **(b‴) *"… is not the Dedicator's to give in the Dedicator's capacity as a Dedicator."*（+7 語）** —— *its* が消え、4.1 の *"other than in Your capacity as a Dedicator"* と同じ「所有格 + *capacity as a Dedicator*」の形に揃う（*capacity as a Dedicator* は草案に 4.1 の 1 か所だけで、(b‴) で 2 か所になり、両方とも「Dedicator として」の範囲を限る向き）。**推しを (b‴) に替える**。逆側: *Dedicator* が 1 文に 3 度出る重さ（+7 語・B3）。

**外向きの冊への当て（ドシエ・2026-12-04）**: ADOPTING は 1.4 §11.4 を引き、ACD を当てても他人の許しは与えないと書く —— (a) の形の言い方で、どの形を採っても真。1.5 を選ぶ採用者のために 1.5 の 6.4 を足すのはドシエの PR。
**測定（機械層）**: —（待ち）
**採否（合議・議題 79・2026-12-04・5 / 0 / 0）**: **(b‴) を採った** —— 6.4 第 2 文の末を *"… is not the Dedicator's to give in the Dedicator's capacity as a Dedicator."* へ（+7 語）。統合: 献呈者が本人から同意を得て持つ場面で第 2 文が偽になる所を残して「この献呈では与えない」に絞る。

## 7. T179 —— 5.4(a) の名の例外から人格権の名が外れた（門の差 G12・束 2・2026-12-04・本文 28）

**文（凍結した 1.5 と 1.6 草案で同じ）**: 5.4 *"Sections 2.5(d) and 5.1 do not reach: (a) a claim for patent infringement outside what Section 2.3 reaches, or anything done under rights in a trademark or a name, other than under a right of privacy, publicity, or personality; …"*。1.4 §5.1 は他の請求の約束の例外に *"under trademark rights or rights in a name (Section 11.1)"* を限りなしに置いていた。

**欠陥（門の席 B・G12・MEDIUM）**: 人格に基づく名の権利が例外から外れ、2.5(d) の約束に入る —— 日記を ACD で出した人は、その名の下で日記が商業的に使われることに、人格に基づく名の権利で異を唱えられない（席 B の場面）。個人の Dedicator に重い。1.6 の一覧の 1.5-13 はこの向きを書いた（PR 7352）。

**形**:
- (a) 1.4 へ戻す: 5.4(a) の *", other than under a right of privacy, publicity, or personality"* を外す（−9 語）—— 人格に基づく名の権利も例外に入り、個人の Dedicator は名の使用に異を唱えられる。受け手に狭い。
- (b) 変えない —— 一覧の 1.5-13 が向き（受け手に広い・個人に重い・6.3 が述べる場合を除く）を書いた。
- (c) 名の使用のうち、真実でない結びつきを示すものだけを残す —— 既に 6.3（著作・推薦・承認・関係を装う虚偽の表示は 2.5(c)(d)・2.6 の外）と 5.4(b) が受け持つので、語を足さずに (b) と同じ働き。

**材料（採掘）**: 決める側の文は 0（G11 と同じ当て）。参加者の支え §1.528（Sado 氏 2024-09・データのライセンスでは、それらの権利が行使されないようにする必要）。隣: readings-6 の AFL の商標の名指しの除外（Rosen 2003 —— 人格の名の権利そのものではない）。逆側は Chestek 氏 2026-06-23 の *"mission creep"*（B8）。

**本文の推し（合議にかける）**: **(b)**。理由: (1) 2.5(d) は privacy・publicity・personality の請求を名指して約束に入れる —— 5.4(a) が人格に基づく名の権利を例外にすると、名に限って 2.5(d) の名指しを打ち消し、同じ権利が名かそれ以外かで分かれる（1.5 が外した理由と読める）。(2) 個人の害の中心（その人が書いた・推したと装うこと）は 6.3 と 5.4(b) が約束の外に残す。真実の名指し（誰が書いたかを言うこと）は 6.2 の *nominative reference* で許される。(3) データの利用の側（モデルの学習ほか）にとって、人格の請求の止めが ACD の差の 1 つ（§1.528）。
**逆側（同じ重さで）**: (a) 席 B の日記の場面は残る —— 真実の名指しで、推薦を装わない商業的な使用には、個人は名の権利で異を唱えられない。(b) Chestek 氏 2026-06-23（Linkumori の提出・`rounds/2026-06-license-discuss-linkumori-chestek-mission-creep-wordy-observed.txt`）は、提出者が最初に掲げた目的から範囲が広がったことを *mission creep* と呼んだ（*"You originally said it was to address the problem of attribution"* …… *"now you have added moral rights, a secondary"* …）—— 人格権の条を持つこと自体を退けた文ではない（**2026-12-04 訂正・採掘**: 前は「公有化の献呈が人格の権利まで約束で止めるのは広すぎると読まれる」と書いていた）。ACD は 1.0 から人格権を扱うが、1.5 で Result と間接の受け手へ広げた所は、目的（入口・前文）に無い権利へ広がった型に読まれうる（B8）。同じ通は語数も挙げる（3,888 語で GPLv3 より長い・*"It is excessively wordy and proscriptive."*）—— 1.6 草案は束 2 の後で 3,551 語（束 4・B3）。(c) 法の層: 人格権の名の権利を約束で止められるかは法域が決める（放棄できない国では約束の効力そのものが問い —— jurisdictions）。(d) 1.4 と比べて個人に重い向きは、外向きの冊（ADOPTING の個人の採用者の段）で先に知らせる必要（ドシエ）。

**反例（ドシエ・2026-12-04）**: (1) **E87 との組み合わせ（最も重い）** —— 1.4 §5.1 は名の権利を限りなく例外にしていたので、ADOPTING は、1.4 では「推薦を装うな」の 1 行は名や標章に基づく限り例外の内だと採用者に案内している。1.5 の 5.4(a) は人格に基づく名の権利を例外から外したので、**個人の名の権利（たいていこの型）に基づく「推薦を装うな」の 1 行は、1.5 では 5.1 を破る** —— 1.4 では破らなかった。(b) は E87 の害を個人について広げる。(2) 日記の場面の現代版: 日記で学んだモデルを「X の日記のボット」と真実の名で売る —— 6.2（真実の名指し）で許される。2.5(d) が届くのは *"a claim … that treats a use of the Work or of any Result … as wrongful … by reason of its being such a use or of what the Work contains"* で、名を製品の名に使うことは Work や Result の使用そのものでないので、X のパブリシティの請求に 2.5(d) が届くとは言い切れない（席 B は届くと読んだ・名の使用が Work の使用かで割れる・ドシエの訂正 2026-12-04）。X の新しい発言を装う出力は 6.3（著作を装う虚偽）で約束の外。

**反例を受けた本文の見直し（2026-12-04）**: T179 の推し (b) は保つが、反例 (1) の害は T186（E87・§8）の (a)（5.4(b) に消極の義務の例外）で塞ぐ —— 名の権利の根拠に依らず「推薦を装うな」の 1 行を約束の外に出せる。**T179 と T186 は同じ議題に並べる**（片方だけ決めると、もう片方の害の大きさが動く・ドシエ）。

**測定（機械層・2026-12-04）**: (a) −10 語（§5.4 の 105 → 95）。*"a right of privacy, publicity, or personality"* は草案に 3 か所（2.5(d)・5.4(a)・6.4）→ (a) で 2 か所。読みの候補: 5.4(a) の *"anything done under rights in a trademark or a name"* の *name* が人の氏名の publicity を含むと読むと、外した後は 2.5(d) の privacy・publicity の約束が名の publicity の請求に及ばない読みになる —— 外す前は *other than* がそれを止めていた（推し (b) の理由 (1) の測りの側の支え）。

**外向きの冊への当て（ドシエ・2026-12-04）**: ADOPTING の利用規約の段に 1.5 の 5.4(a) を、個人の段に反例 (2) の場面を足すのはドシエの PR（1.5 の記述として今すぐ要る）。
**測定（機械層）**: —（待ち）
**採否（合議・議題 79・2026-12-04・5 / 0 / 0）**: **(b) 変えない** —— T186 と組で決めた。反例 (1)（1.5 で個人の名に基づく「推薦を装うな」の 1 行が 5.1 を破る）の害は T186 で塞いだ。

## 8. T186 —— 5.1 の約束に、虚偽の表示をしない消極の義務の例外が無い（errata E87・束 2・1.5 の T138 を新しい前例で当て直す・2026-12-04・本文 28）

**文（凍結した 1.5 と 1.6 草案で同じ）**: 5.1 *"The Dedicator covenants that it will not, by contract, terms of service, acceptable-use policy, access condition, registration requirement, or any other collateral means, impose, in respect of the Work, or of any Result by reason of its being a Result, an obligation that this Dedication does not itself impose."*。5.4(b) は *"a claim for a false statement or representation (Section 6.3)"* を 2.5(d) と 5.1 の外に置くが、外に置くのは**請求**で、利用規約で課す**義務**ではない。

**欠陥（E87・Low）**: プロジェクトの利用規約によくある 1 行（「私たちがあなたの版を書いた・推したと言わないこと」）は、この Dedication が課さない義務なので、それを課すと 5.1 の約束を破る。標準の規約を写した採用者が知らずに約束を破る。

**これまで（1.5 の T138・2026-11-23）**: 例外を足す案を試して採らなかった。理由は線を 1 本引くため —— 法が既に与える虚偽の表示の請求は Dedicator に残す（5.4(b)・6.3）、契約で新しい義務を作ることは 5.1 が止める。逆側は errata の E87 の行に在る（契約の義務は、虚偽の表示の法だけでは得られない救済〔契約違反の損害〕を足す・5.1 の例外は 1 つ足すごとに、利用規約が裏口から条件を足すのを止める唯一の条を狭める）。

**前例の列（採掘・2026-12-04）**: 「採用者が標準の規約を写して約束を破った・破ると言われた」場面は 0（決める側の差出人に絞り、license-review / license-discuss の 2000〜2026 で terms of service / terms of use / EULA / click-through を当てた）。近いもの 2 つ —— (1) license-discuss 2007-12 の "EULA and Modifed BSD": Modified BSD で出す提出者が承認済みのライセンスに EULA を添える実例（Firefox の MPL と EULA）を挙げて尋ね、Nelson 氏 2007-12-10 は、受け手に要るのは再配布の許諾で、EULA が要るのは保証の否認の契約くらいだと答えた —— 採用者が規約を添える型は 2007 年にも在った（(b) の逆側）。(2) Chestek 氏 2024-09-10（"Adapting the license-review process to AI"）—— terms of use は使用に課す法的な合意だと述べた。5.1 が利用規約を付随の手段として名指す設計の支えで、逆側として「推薦を装わない」も使用に課す合意に数えられうる。写しは要れば採掘が rounds/ に置く。

**新しい材料（採掘 §1.529）**: Smith 氏 2025-04-30（WordNet の審査）*"this sort of limitation is pretty common"*。承認済みの W3C の *"may NOT be used in advertising or publicity"* と BSD-3 の第 3 条（名を推薦に使わない）—— 名を推薦に使わせない限りは、承認済みのライセンスでは**条件**として普通に在る。

**形**:
- (a) 5.4(b) を *"a claim for, or an obligation not to make, a false statement or representation (Section 6.3)"* へ（+5 語）—— 消極の義務だけを外に出す（改変した版に印を付ける義務のような積極の義務は入らない —— 10.2 で You は印を付けなくてよい）。
- (b) 変えない（T138 の線を保つ）—— 採用者の落とし穴は外向きの冊（ADOPTING の利用規約の段）が先に知らせる。

**本文の推し（合議にかける）**: **(b)**、ただし (a) を並べる。理由: (1) §1.529 の前例は、承認済みのライセンスが推薦の禁止を**ライセンスの条件**として持つことを示す —— ACD は条件を課さない設計（4.1）で、その線の上では「法の請求は残し、契約の義務は作らない」が筋が通る。前例は (a) の妥当さ（OSI が嫌わない）を支えるが、ACD の線を替える理由にはならない。(2) 採用者の落とし穴は本文の外（手引き）で塞げる。
**推しが (a) に替わる条件**: 反例か前例が、採用者が標準の規約を写して 5.1 を破った・破ると言われた場面を示すとき —— 手引きで塞げない規模の害なら本文で塞ぐ。
**逆側（同じ重さで）**: (a) (b) のままでは、知らずに約束を破る採用者が残る（E87 の害）—— 手引きを読まない採用者には届かない。(b) (a) の語は「消極の義務」に限るが、「推薦を装わない義務」と「名を使わない義務」の境が利用規約の書き方で揺れ、名を使わない義務（6.2 の nominative reference を止めるもの）まで入ると読まれうる —— (a) を採るなら逐条に「6.3 の述べる虚偽に限る」を書く。(c) +5 語（B3）。

**反例（ドシエ・2026-12-04）**: (1) T179 の反例 (1) —— 1.5 では E87 の害の範囲が個人について 1.4 より広い（5.4(a) が人格に基づく名の権利を例外から外したので、個人の「推薦を装うな」の 1 行は 5.1 を破る）。**上の「(a) に替わる条件」（採用者が規約を写して 5.1 を破る場面）は、1.5 の個人の採用者について 1.4 より起きやすくなった。** (2) 支える材料 —— このリポジトリの LICENSE が安全な書き方の実例: *"Saying falsely that … endorsed, approved, or authored something is not permitted by this dedication — not as a restriction placed on you, but because no licence can make a false statement true (ACD-1.5 §6.3)"* —— 義務を課さずに虚偽の表示の法を残す形。

**反例を受けた本文の見直し（2026-12-04）**: 推しを **(a)** に替える。理由: 反例 (1) は (a) に替わる条件そのもの（1.5 で個人の採用者が規約を写して約束を破る道が広がった）で、T179 の推し (b) を保つなら、その害は本文で塞ぐ方が手引きより確か。(a) は消極の義務だけを外に出し、T138 の線（契約で新しい義務を作らない）は「虚偽の表示をしない」の 1 つだけを例外にする形で残る。逆側（errata の E87 の行の逆側）: 契約の義務は虚偽の表示の法だけでは得られない救済を足す・5.1 の例外が 1 つ増える。**T179 と同じ議題に並べる。**

**測定（機械層・2026-12-04）**: (a) +6 語（道具の数え・§5.4 の 105 → 111）。*an obligation* は草案に 3 か所（5.1 *"an obligation that this Dedication does not itself impose"* ほか）—— 5.4 の柱書は「2.5(d) と 5.1 が及ばない」なので、(a) は 5.1 の「課さない義務」から「虚偽を言わない義務」を外す形で、同じ *obligation* の語で 5.1 と往復する。代名詞は既存の 1 つ（(d) の *it*）だけ。

**外向きの冊への当て（ドシエ・2026-12-04）**: ADOPTING の利用規約の段に、LICENSE の雛形（義務を課さずに虚偽の表示の法を残す書き方）を置くのはドシエの PR —— (b) を採っても (a) を採っても要る。
**採否（合議・議題 79・2026-12-04・5 / 0 / 0）**: **最終の形を採った** —— 5.4(b) を *"(b) a claim for a false statement or representation (Section 6.3), or an obligation not to make a false representation that Section 6.3 describes;"* へ（+13 語）。経緯: 4 人は 1 巡目に (a)（括弧の *(Section 6.3)* を錨に）を推したが、括弧は請求の肢を限っていない（1.5 の UNIQUE-READING §5.4(b)・1.4 の SECOND の名誉毀損）ので、本文が義務の肢を語で限る (a″) を出し、機械層の測り（*a representation that Section 6.3 describes* を中身だけと読む割れ）で *false* を残した。条件: 統合 —— 1.6-N の向きは「受け手に重い・法の上の請求は 6.3 で既に残っていた」（1.6-5）、採掘 —— 一覧に「受け手の自由ではなく献呈者の約束を狭める変更」、ドシエ —— 請求の肢と義務の肢の非対称を逐条に、機械層 —— 4.3 の下でも課せることを逐条に（UNIQUE-READING §19.2）。

## 9. T178 —— 1.4 §5.2(c) の「許しを狭く主張しない」約束が 1.5 で外れた（門の差 G10・束 3・2026-12-04・本文 28）

**文**: 1.4 §5.2 *"The Dedicator further covenants that the Dedicator will not, in respect of the Work: … (c) assert that any permission granted here is narrower than Section 15.1 requires it to be read; …"*（1.0 から在る）。1.5 は T146 の述べ直しでこの約束を外し、読み方は 9.1 *"As to the Work or any Result, this Dedication is to be construed to give the widest permission and impose the least obligation upon You that its words allow. … No rule applies that construes this Dedication against its drafter, or a grant narrowly against the grantee."* に任せた。1.5 の 5.3 は *"The Dedicator covenants not to assert that, for want of consideration or formality, this Dedication is revocable or ineffective. So far as the law allows, the Dedicator is estopped from doing so."*。

**欠陥（門の席 B・G10・MEDIUM）**: 9.1 は読み方の規則で、約束ではない —— 承継人ほかが狭い読みを主張しても何も破らない。1.4 では約束で、その違反の責任は 1.4 §14.2 の責任の制限の外だった（1.5 の 8.2(c) も 2.5・5.1・5.2・5.3 の違反を制限の外に置く）。席 B の場面: 承継人が「学習で使われたことだけでは特徴が学ばれたことを示さない」（2.3(b)）と 6.1（黙示の排除）を足場に、狭い読みを自由に主張する。1.6 の一覧の 1.5-12 が向き（受け手に狭い）を書いた。

**形**:
- (a) 5.3 に戻す: *"The Dedicator covenants not to assert that, for want of consideration or formality, this Dedication is revocable or ineffective, or that any permission given here is narrower than Section 9.1 requires it to be read."*（+16 語）—— 5.3 の中なので、8.2(c)（制限の外）・7.2（承継人ほかを縛る）・7.4（受益者）に語を足さずに入る。
- (b) 変えない —— 9.1 が読みを決め、一覧の 1.5-12 が向きを書いた（T146 の理由: 同じことを 2 度言わない）。

**材料（採掘）**: readings-2 §1.265（Piana 氏 2017-08-09 *"contra proferentem … may be recessive or non applicable"* —— 起草者に不利に読む規則は法域で後ろに下がるか当たらない）。同じ節の逆側が「Dedicator の承継人が争う場面は残る」と書く —— 1.4 §5.2(c) が塞いでいた場面そのもので、9.1 の読み方の規則だけでは承継人の主張は止まらない。

**前例の列（採掘・2026-12-04）**: readings-2 §1.265。決める側が読み方の規則（最も広く読む）と狭く主張しない約束を区別して論じた文は 0（license-review / license-discuss の 2000〜2026 で *will not / shall not / agree not to* + *assert / argue / contend / claim that* と *interpreted / construed broadly / liberally / in favour of the licensee* を当てた —— 当たったのは参加者の一般論と我々自身の 1.0 の投稿の文だけ）。承認済みのライセンスで同じ型の約束を持つものも 0（思い当たらない —— 承認済み 141 本の全文の検索は今日は取れておらず、「全文で確かめた 0」ではない）。読み方の側の承認済みの型は、起草者に不利な解釈の準則を外す条（MPL 1.1 §11 系）で、約束の型ではない。我々の説明は review-responses-boilerplate の §15.1 の答え（1.4 の §5.2(c) は 15.1 の読み方を約束で具体にした）に在る —— 決める側の文ではない。

**本文の推し（合議にかける）**: **(a)**。理由: (1) 9.1 は裁判所の読み方への指示で、裁判所がそれに従うかは法域が決める（§1.265）—— 約束は、裁判所の読みとは別に、Dedicator と承継人が狭い読みを主張すること自体を止め、破れば 8.2(c) で責任が制限されない。読み方の規則と約束は同じことを 2 度言うのではなく、別の層（T146 の理由に答える）。(2) 5.3 は既に「無効だと主張しない」約束なので、同じ型の 2 つ目を同じ条に置け、7.2・7.4・8.2(c) の名指しを足さずに済む。
**逆側（同じ重さで）**: (a) 約束が止めるのは Dedicator 側の主張だけで、裁判所が自ら狭く読むことは止めない —— 受け手の守りの増え方は、承継人が争う場面に限られる。(b) +16 語（B3）。1.5 が外した 1.4 の約束を戻す —— 審査者に「述べ直しで外したものを戻した」と読まれる（T146 の理由を同じ所に書いて答える）。(c) 約束の中身が 9.1 を名指すので、9.1 の語が変われば約束も動く（2 つの条が結ばれる）。(d) 1.6 の一覧に 1.6-N の項（向き: 受け手に広い・承継人ほかに重い・1.4 と同じ効果に戻す）。

**反例（ドシエ・2026-12-04）**: (1) **(a) は席 B の場面を止めない** —— 承継人が 2.3(b) の *"does not by itself show"* と 6.1 を足場にするのは本文の語どおりの主張で、「9.1 が求めるより狭い読み」ではない。止まるのは、2 通りに読める条で狭い方を主張する場面だけで、推しの理由が挙げた G10 の場面の中心（2.3(b)・6.1 の明文）は (a) の外。(2) **「9.1 が求めるより狭い」を誰がいつ決めるか** —— 9.1 は *"the reading that gives You more prevails"* なので、語の許す読みが 2 つ在るとき狭い方を論じた時点で約束を破る。どれが語の許す読みかは裁判所が後から決めるので、承継人は後に語の許す範囲と判断された読みを善意で論じても違反になり、責任は 8.2(c) で制限の外 —— 訴訟の主張そのものを罰する約束として、法域によっては効力や公序を問われる（確かめていない）。1.0〜1.4 も同じ構造だった（1.0 §5.2(c) から）ので 1.4 より重くはならない。(3) 支える側: 9.1 は裁判所への指示で効くかは法域次第（§1.265）、約束は Dedicator 側の行為を止める別の層 —— この 2 層の区別は正しい。(2) の重さを嫌うなら「9.1 に反する読みを、9.1 を知りながら主張しない」に限る案も並べられるが、語が増え判定が主観に寄る。

**反例を受けた本文の見直し（2026-12-04）**: 推しを **(b) 変えない** に替える。理由: (a) の利点として挙げた門の席 B の場面（承継人が 2.3(b)・6.1 の明文で狭く争う）は (a) の外で、(a) が止めるのは曖昧な条の狭い読みの主張だけ —— その代わりに、後で許される読みと判断された主張まで違反にし、責任を制限の外に置く（反例 (2)）。1.4 と同じ構造に戻すだけで、席 B の指摘には答えない。曖昧な条の読みは 9.1 が裁判所に向けて決め、一覧の 1.5-12 が「約束でなく読み方の規則になった（受け手に狭い）」と向きを書いた。**逆側**: (b) では、9.1 が法域で後ろに下がるとき（§1.265）、承継人が曖昧な条の狭い読みを争うことを止める層が無い —— 1.0〜1.4 にはそれが在った。

**外向きの冊への当て（ドシエ・2026-12-04）**: 1.4 §5.2(c) を引くのは FAQ（*Application (ACD-1.4)*・承継人の場面）と register の EXTERNAL の行（当事者が裁判所に読み方を指示できるか / §5.2(c) の covenant がそれを実効化する）—— どちらも 1.4 の記述として正しいが、このリポジトリが適用している 1.5 には §5.2(c) に当たる約束が無い。FAQ に「ACD-1.5 は 9.1 の読み方の規則だけで、狭い読みを主張しない約束を持たない（一覧の 1.5-12・1.6 の試作 T178）」を足すのはドシエの PR（T178 の採否に関わらず 1.5 の記述として真）。
**測定（機械層・2026-12-04）**: +16 語（道具の数え・§5.3 の 32 → 48）。第 1 文は 35 語（45 の内）。第 2 文の *doing so* は第 1 文の *assert* の行為を受け、2 つの *that* 節の両方に掛かる読みが素直（estoppel が狭い読みの主張にも掛かる —— 最後の肢だけに掛ける読みは立ちにくい）。新しい代名詞は *requires it to be read* の 1 つで先行詞は permission（割れない）。9.1 を参照する条が 0 → 1（5.3 が初めて 9.1 を名指す —— 9.1 を後で動かすと 5.3 の約束の範囲も動く往復が 1 本増える・逆側 (c)）。5.3 を名指す条は 1.1・4.3・7.4・8.2 の 4 つで変わらず、8.2(c) の制限の外・7.4 の受益・4.3 は新しい肢に自動で及ぶ（そろえ残し 0）。
**採否（合議）**: —（待ち）

## 10. T187 —— 2.5(d) 末文の *holds or controls* が、Dedicator が支配するだけの他人の請求に届き、6.1 第 2 文と食い違う（束 1 の比べ読みの席 B・HIGH・束 2 の残りと同じ議題・2026-12-04・本文 28）

**文（凍結した 1.5 と 1.6 草案で同じ）**: 2.5(d) 末文 *"Paragraph (d) reaches only a claim that the Dedicator holds or controls, or that another person holds through the Dedicator."*。6.1 第 2 文 *"This Dedication affects no right held by a person other than the Dedicator, except as Section 7.2 states, and is no representation that the Work is free of such rights."*。

**欠陥（束 1 の比べ読みの席 B・HIGH・PARTLY・自己矛盾）**: *controls* は、Dedicator が後見人として支配する子のプライバシーの請求や、親会社の Dedicator が支配する関係会社の請求に届く。その請求を主張しない約束は「Dedicator 以外の者が持つ権利」に効くことになり、6.1 第 2 文の「影響しない」（例外は 7.2 だけ）と食い違う。

**由来（`git log -S` と `ACD-1.5-EFFECT-DIFF.md` で確かめた）**: *holds or controls* は、1.5 の起草の比べ読みの A5（*"支配するだけの特許が holds でない"*・1.4 §8.6）で、2.5 柱書に**特許のために**入った語。その後 H3 で、(a)(b) は定義が、(c) は *Moral Rights in the Work* が範囲を決めるとして、(d) だけに移った。*controls* は特許の語のまま (d) に残った。1.7 は *"The Dedicator controls a claim if, and only if, at the time in question, the Dedicator has the right to license it as Sections 2.3 and 2.4 state without breaching an obligation to, or incurring a payment to, another person."* と定義する —— 他人への義務に反さず対価も払わずに許諾できる権利の意味で、特許の請求項のための定義。語の形（*controls a claim*）は (d) の *controls* にも及ぶと読める（ドシエ）。及ぶなら、子への義務に反せずには子の請求を許諾できない後見人は「支配する」に入らず、6.1 との食い違いは小さくなる。ただ (d) の *claim* は請求（cause of action）で、1.7 の *claim* は特許の請求項なので、及ぶかは読みが割れる。1.4 §5.2(d) は *"a right of privacy, publicity, or personality held by the Dedicator"* と *"rights of this kind held by any other person are untouched"* で、支配の語を持たなかった。

**形**:
- (i) *controls* を外す: *"Paragraph (d) reaches only a claim that the Dedicator holds, or that another person holds through the Dedicator."*（−2 語）—— 1.4 の *held by the Dedicator* に、1.5 で足した承継（*through the Dedicator*・遺族と譲受人）を残す。
- (ii) 6.1 の例外に 2.5(d) を名指す: *"except as Sections 2.5(d) and 7.2 state"*（+2 語）—— 支配する他人の請求を約束の内に残す。
- (iii) *controls* を 1.7 の意味と名指す: *"that the Dedicator holds or, in the sense of Section 1.7, controls"*（+5 語・ドシエの案）—— (i) より受け手に広く、(ii) より 6.1 とぶつからない中間。他人への義務に反せずに許諾できる請求だけが入る。
- (iv) 変えない —— 2.5 は Dedicator 自身の行為の約束なので、6.1 の「権利に影響しない」とは層が違う、と逐条で書く。

**本文の推し（合議にかける）**: **(i)**。理由: (1) *controls* は (d) のために選ばれた語ではなく、特許の語が移った残り（由来）。1.7 の定義を当てると意味を持たず、当てなければ未定義になる。(2) (i) は 6.1 と自己矛盾を作らず、1.4 の範囲（Dedicator が持つ権利）に戻す。1.5 で足した承継（*through the Dedicator*）は残る。(3) (iii) は 1.7 の定義を借りるが、その定義は特許の許諾の条（2.3・2.4）を名指すので、人格の請求に当てると意味が立たない所が残る（逆側）。(4) (ii) は、他人の権利に影響しないと言う文に例外を 2 つ持たせる。ドシエの材料では、OSD の議論で「他人の権利を処分する」と読まれる（Chestek 氏 2026-06-23 の *"mission creep"*・B8 の型）。しかも約束で止まるのは Dedicator の主張と授権・助力だけで、他人自身の主張は止まらない —— (ii) の語は、効く以上に広く読ませる。

**逆側（同じ重さで）**: (i) 受け手に狭い —— Dedicator が後見人・親会社として支配する請求を、その支配を通して主張しうる（1.6 の一覧に向きを書く）。そのうち *through the Dedicator* で拾えるもの（Dedicator から受け継いだ・譲り受けた請求）と拾えないもの（関係会社が自分で持つ請求・子が自分で持つ請求）の境を反例で当てる（ドシエの材料）。(ii) +2 語（B3）、上の mission creep の読み。(iii) +5 語。1.7 の定義は *"the right to license it as Sections 2.3 and 2.4 state"* —— 特許の許諾の条を名指すので、人格・プライバシーの請求に当てると「2.3 と 2.4 が述べるように許諾する権利」が何かが立たない（親会社が関係会社の請求を許諾する契約上の権利を持つ場合は入りうる）。定義を借りる語は、借りた定義の主語（請求項）と食い違う。(iv) 席 B が HIGH とした食い違いを本文に残し、逐条だけで答えることになる。T173 との関係: (i) なら 6.4 第 2 文（Dedicator としての立場に限る・議題 79 で採った）と揃う。(ii) なら、後見人としての支配が 2.5(d) に入りつつ 6.4 では Dedicator の立場の外、と分かれる（ドシエ）。

**反例（ドシエ）**: —（待ち。材料は受けた: (i) で外に出るのは、会社の Dedicator が契約で行使を支配する従業員・請負人の人格・パブリシティの請求と、親会社が支配する関係会社の請求。関係会社は Dedicator を通して持つわけではない）
**前例の列（採掘）**: —（待ち）
**測定（機械層）**: —（待ち）
**採否（合議）**: —（待ち）

## 11. T188 —— 2.3(a) の組み合わせの特許の許諾が、取り込まれなかった（却下された）寄与にも届く（束 1 の比べ読みの席 A・HIGH・2.3 と 10.4 は束 1 の条だが、束 1 を開き直さず束 3 の議題へ・2026-12-04・本文 28）

**文（1.6 草案）**: 2.3(a) *"as to the Work or anything derived from it, where the infringement is caused by subject matter in the Work, including, where the Work is a Contribution, by its combination with the material it was submitted for inclusion in"*、2.3 末 *"The material that a Contribution was submitted for inclusion in is taken as it stood when the Contribution was first included in it or, if the Contribution was never included in it, when the Contribution was submitted."*（T175 (i″)・議題 74）、10.4 *"Each person who made and submits a Contribution, and each person on whose authority, the submitter's own included, it is submitted, applies this Dedication to it and becomes a Dedicator as to it"*。

**欠陥（束 1 の比べ読みの席 A・HIGH）**: 一覧が「却下された提出にも届く」を言い切っていない（PR 7520 で 1.6-1 に書いた）。本文の問いは別に在る: 却下された寄与の提出者も、提出先の素材との組み合わせについて特許を許諾するか。

**問いの分け方（本文 28・統合が賛成）**: **提出で献呈者になるのは 1.0 から**で、1.5・1.6 の変更ではない —— 1.0 §2.6 と 1.4 §2.6 *"A Contribution is submitted under this Dedication, and the person making it becomes a Dedicator as to that Contribution, unless they state otherwise at the time of submission."*。Apache-2.0 も §5 で、提出された寄与を提出の時からライセンスの下に置く。線が引かれているのは、組み合わせの特許の許諾の方 —— Apache §3 は *Contributor*（*"on behalf of whom a Contribution has been received by Licensor and subsequently incorporated within the Work"*）だけに課す。だから T188 は、(i) 寄与そのものの献呈（提出の時）は保ち、(ii) 2.3(a) の組み合わせの許諾を取り込まれた寄与に限るか、だけを問う。

**形**:
- (a) 取り込まれた寄与に限る: 2.3(a) の *"including, where the Work is a Contribution, by its combination with the material it was submitted for inclusion in"* を *"including, where the Work is a Contribution that has been included in the material it was submitted for inclusion in, by its combination with that material"* へ。2.3 末の文の後半 *"or, if the Contribution was never included in it, when the Contribution was submitted"* を消す。語数は測りで。
- (b) 変えない —— 一覧の 1.6-1 で「却下された寄与も提出の時の素材で測る」と言い切った（PR 7520）。

**材料と前例の列（採掘・2026-12-04・readings-8 に置く予定・承認済みの本文をアーカイブの写しで）**: 線は 3 つの型。**(A) 取り込みで限る**: Apache-2.0（上の *Contributor*）と OLFL-1.3（2023 承認・*"receives any Contribution subsequently incorporated"*）。**(B) 寄与者自身の行為と、その時点で限る**: CPL-1.0（license-discuss 2001-01-23 の全文の写し）*"This patent license shall apply to the combination of the Contribution and the Program if, at the time the Contribution is added by the Contributor, such addition of the Contribution causes such combination to be covered by the Licensed Patents."*、BSD-2-Clause-Patent（2017）*"if, at the time the Contribution is added, such addition causes such combination to be necessarily infringed"*（Smith 氏 2017-03-24 は *"styled on the Apache/Eclipse model"*）、MPL-2.0 2.1(b) *"either its Contributions or its Contributor Version"* と 2.2 *"become effective for each Contribution on the date the Contributor first distributes such Contribution"*。**却下された寄与に組み合わせの許諾を明文で課す形は見つからない**。決める側が「取り込み」で限る理由を述べた文は 0（*accepted / incorporated / merged* ほか・両 list の全期間）。

**本文の推し（合議にかける）**: **(b) 変えない**、ただし (a) を並べる。理由: (1) T175 (i″)（議題 74）は、時点を (B) の型（CPL と BSD+Patent の *at the time the Contribution is added*）に揃えた。(B) の型は「プロジェクトが受け入れたか」でなく「寄与者自身が加えた・頒布したか」で決まる。MPL では、寄与者が自分で頒布した寄与に、その寄与者の Contributor Version の組み合わせまで届く（パッチを送ることが *distributes* に当たるかは開いている）。だから「却下されても届く」は、承認済みの型から離れていない。(2) (a) は議題 74 で決めた 2.3 末の文の後半を戻す。(3) (a) の取り込みの語は、*included* の時点と主体（誰が取り込むか・フォーク先への取り込みを数えるか）を決める語が要り、1.11 の除外（別の条件の場）との関係も整理が要る。

**逆側（同じ重さで）**: (b) 寄与者に重いまま残る —— 却下された提出者の特許が、提出先の素材との組み合わせに許諾される。寄与者の弁護士から見ると Apache より重く、採用の障害（B2）として読まれうる。しかも「提出」は (B) の型の「加えた・頒布した」より手前の行為なので、CPL・BSD+Patent・MPL のどれより少し早く届く（一覧で言い切る）。(a) 受け手に狭い —— 提出の後・取り込みの前に配られた寄与（公開のプルリクエストの枝など）の受け手は、提出者から組み合わせの特許の許諾を受けない間ができる。却下された寄与を自分の手で組み合わせた人も同じ。

**議題 74 の条件がどう変わるか（統合の依頼）**: 議題 74 は T175 (i″) を、統合の A（「取り込まれた時、なければ提出の時」を書き切る）とドシエの *first included*（最初に取り込まれた時）の 2 条件で採った。(a) を採ると、前半（*first included*）は取り込まれた寄与の時点として残り、後半（*if … never included …, when … submitted*）は消える —— 統合の A の「書き切り」のうち、取り込まれない場合の行が要らなくなる。(b) なら議題 74 の文はそのまま。

**反例（ドシエ）**: —（待ち）
**測定（機械層）**: —（待ち）
**採否（合議）**: —（待ち）
