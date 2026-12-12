---
file: LICENSES/ACD-1.6-CLARITY-TRIAL.md
audience: 次のセッションの実装者（一次読者）/ 監査人
last-updated: 2026-12-04
canonical-ref: LICENSES/ACD-1.6-CHANGELIST.md (採否の記録先・取り込む項目の全数の表・合議の記録) / LICENSES/ACD-1.6-DRAFT.txt (試作の対象・この file は草案を上書きしない) / LICENSES/ACD-1.5.txt (直前の確定テキスト) / LICENSES/ACD-1.5-CLARITY-TRIAL.md (1.5 の試作・§14〜§23 の種がここへ続く)
---

# ACD-1.6 草案の試作

1.5 は 2026-12-04 に確定・凍結し、このリポジトリに適用した。1.6 の草案に入れる変更の試作をここに書く。草案を上書きせず、試作ごとに Before / After、欠陥、逆側、測定（`measure_clause_overlap.py --compare`・語数と条数）、反例、外向きの冊への当て、採否を書く。**進め方は議題 70**（`ACD-1.6-CHANGELIST.md` の合議の記録）: 本文が試作を書く → ドシエが反例（採った後の FAQ・ADOPTING・REVIEWERS・QUESTION-INDEX への当てを含む）→ 採掘が決める側の前例 → 機械層が測る → 合議で採否（採らないものも理由）→ 本文が草案と変更の一覧へ。変更の一覧の項は、効果の向き（誰に広い / 誰に狭い / 誰に重い）と、誰が得て誰が与えるかを必ず書く（1.5 の門の帰結）。

**冊を分けた（2026-12-04）**: 束 L（議題 81）の試作で 800 行を越えるので、§28 から先は `ACD-1.6-SECOND-CLARITY-TRIAL.md` に書く（1.4 の SECOND / THIRD と同じ型・節番号は続き番号）。§1〜§27 への追記はこの冊のまま。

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
**測定（機械層・2026-12-04・`measure_clause_overlap.py --compare` と `--guard`・BEFORE は 1.6 草案 52 条 3,446 語・guard は欠け 0・そろえ残し・全称の句・許可の声は 0）**: (iii) 2.1 +10 語。
**採否（合議・議題 85・2026-12-04・5 / 0 / 0）**: **(iii) を採った** —— 2.1 第 3 文の *any right* の直後に *"whether it arose before or after this Dedication was applied"*（+10 語・機械層の条件で末から移した —— 並びの後ろの修飾は *royalty* だけに掛かる読みを作る）。採掘の条件: CC0 §2 の語の形を借りる・掛かる先が違う（一覧の箇条と主表に書いた）。条件（統合）: 一覧の項は両側（受け手に広い・献呈者に重い・1.6-6）、法が放棄を許さない報酬を放棄すると主張する読みにならないことを逐条に 1 行（UNIQUE-READING §19.3・台帳の「残る（語で閉じない）」の行と結ぶ）。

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

**追試（未採番・合議前）　§7.2(b)・7.5・8.2(c)　提訴権を与えた非独占ライセンシーへの約束の承継を揃える**

適用後、献呈者が別の非独占ライセンシーに独立の提訴権を与えた。7.2(b) の exclusively が行使権限のある者まで除き、7.5 と8.2(c)でも当該授権を捉えられない。 英国CDPA 101A条は先行する許諾行為との直接の関連、署名書面、明示の訴権付与等を要件に非独占者にも訴えを認める。同条4項で所有者に対する抗弁は残る。追加するのは不行使等の約束と授権者側の責任の整合である。　[英国 CDPA 1988 s.101A(1)–(6)](https://www.legislation.gov.uk/ukpga/1988/48/section/101A)

**英文の置換案**　§7.2 `transferred, or exclusively licensed if the licensee` → `transferred, or licensed if the licensee` ／ §7.5 `only subject to this Dedication.` → `only subject to this Dedication. The same restriction applies to granting a non-exclusive licensee the enforcement or recovery authority described in Section 7.2(b).` ／ §8.2 `a transfer, exclusive licence, or security interest, in each case granted in breach of Section 7.5.` → `a transfer, exclusive licence, grant of enforcement or recovery authority, or security interest, in each case granted in breach of Section 7.5.`

**判定例と逆側**　通常のACD利用者には行使権限を与えず、7.2(b) にも取り込まない。別の授権で行使又は回収の権限を得た者を対象にし、7.5 の条件と違反時の8.2(c)も揃える。 献呈者と個別の権利行使者に重い。法定の抗弁のみで十分か、7.2 の約束も承継させるかを比較する。第三者への当然の対抗を保証しない。　[OSD 7](https://opensource.org/osd)。FAQ の承継例と逐条表の7.2・7.5・8.2を同時に更新する。　単独測定（基点 785ffbc）では条数は不変、語数 +23、条をまたぐ重複 +0。検出項目の増加・台帳の閉じた根拠の引用消失ともに0。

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

**前例の列（採掘・2026-12-04）**: データベース権の半分は §1.530（Piana 氏）。撤回の半分は review-precedents の MIT-I（Irrevocable MIT License・撤回できないことだけを論点にした唯一の審査・2025-08）—— 元委員長の Chestek 氏 2025-08-15 *"all that really would need to be done is insert the words \"perpetual\" and \"irrevocable\" in the grant language."*、Smith 氏 2025-08-14 *"Making a license irrevocable is fine, and many OSI licenses do that (for example, Apache 2.0)"*、**その時の委員長**の Berkus 氏 2025-08-15 *"I think it's a bit redundant for the reasons Pam gives"*（readings-2 §1.260・役は Check 505 の在任の表 —— 委員長は Chestek 氏が 2019-02〜2025-03、Berkus 氏が 2025-03〜2026-02。採掘が最初の便の「委員長 Chestek 氏」を直した）。当たり方: 「足りる」と言われたのは *perpetual* と *irrevocable* の語で、1.6 はその語を 2.1 *"irrevocably surrenders"*・2.4 *"irrevocable, perpetual"*・7.1 *"This Dedication is made irrevocably."* に持つ。落ちたのは、撤回する力が無いことを言い直す 1.4 §2.2 の第 2 文で、元委員長が挙げた語の外 —— (c) を支え、委員長の「冗長」も同じ向き。逆側: (1) MIT-I は 2025-12-19 に委員会が取り下げ、理由は確定していない —— 「語だけで足りる」が承認の基準として確かめられたわけではない。(2) MIT-I は許諾の撤回の話で、ACD の 7.1 は対価の無い献呈 —— 対価の無い約束を撤回できるかは法の問い（`QUESTIONS-FOR-COUNSEL.md` の問 (i)）で、1.4 の第 2 文もそれを解いてはいなかった。落としても法の層は変わらないとも、審査者が「撤回できるのか」と訊く足場が増えるとも読める。 **最も直接の前例（採掘・2026-12-04・本文 28 が license-review 2025-08 の写しで発言者と日付を照らした）**: Smith 氏 2025-08-14（MIT-I）*"Since the license already says it is irrevocable, saying the copyright holders \"many not revoke\" is surplusage."*（原文のまま *many*）、翌日 Chestek 氏 *"I agree with McCoy that virtually everything in the new paragraph is surplusage, circular or just a bad idea"*。撤回できないと既に言う本文に「撤回してはならない」を足すのは余計、という線で、1.4 §2.2 の第 2 文を落とした 1.5・1.6 の形はこの線そのもの —— その時の委員長の Berkus 氏の *"a bit redundant"* と合わせて 3 人。

**本文の推し（合議にかける）**: **(c)**、ただし (a) を並べる。理由: (1) 2.2 は「全部の Covered Rights を、どの目的にも」行使する許諾で、1.6 がデータベース権を名指すので、データベース権が禁じる行為（重要でない部分の反復かつ系統的な抽出を含む）は明示の許諾の中に在る。*extract, re-utilise* も名指されている。(2) (a) は +14 語で、1.5 が外した「同じことを 2 度言う」の形を 1 つ戻す（B3）。(3) (b) は効果を変えない言い直しで、7.1 と 2.4 が既に言う。
**推しが (a) に替わる条件**: 束 2 で T176（6.1 の黙示の排除）を残すと決め、かつ反例か前例が「データベース権の承継人が明示の列挙の外を主張した」場面を示すとき —— Piana 氏の批判の条件（明示に書き漏らしが無いこと）を満たす側に寄せる。

**逆側（同じ重さで）**: (a) 席 B の場面は、明示の語が無いことだけを足場にする主張で、勝つかは別として争いの種は残る（(c) の費用）。(b) 1.4 から 1.5 で明示の語を外したことを一覧（1.5-32）が書いたので、審査者は「なぜ外したか」を問いうる —— 答えは「同じことを 7.1・2.4・2.2 が言う」で、逐条に書く。(c) (a) の *any part* は 1.4 の *the whole or any substantial part* より広い明示で、1.4 にあった語の戻しではない —— 一覧の項に向き（受け手に広い・明示の語で）を書く。(d) sui generis のデータベース権は EU と英国ほかの法が与える権利で、米国や日本には無いと理解している（条文はここで引かず、確かめていない）—— (a) の語はそれらの法域では何も足さない。

**反例（ドシエ・2026-12-04）**: (c) が崩れうる場面 —— (1) **消した履歴が「狭めた」の証拠に読まれる**: 1.4 §7.2 は *repeatedly and systematically, without limit and without condition* を明示し、1.5 はそれを消した。redline と一覧は公開で、承継人は「明示を消したのは狭める意図」と論じうる（起草の経緯を読む法廷で最も強い）。9.1 は (c) を支えるが消した事実は残る —— (c) を採るなら、1.6 の一覧の 1.5-32 に「消した語は 2.2 の *all Covered Rights* と *extract, re-utilise* に含まれ、狭めない」と書くのが条件（本文の外の証拠に頼る点は逆側）。(2) 2.2 の *extract, re-utilise* は EU データベース指令 7 条 1 項（全部・相当部分）の語で、7 条 5 項（重要でない部分の反復・系統的な抽出）は「許されない」と禁止の形で書かれる。全部の Covered Rights の許諾が 7 条 5 項の行為を覆うのは同じ権利の範囲だからだが（CJEU British Horseracing Board C-203/02 の読み・判決の写しで照らしていない）、法廷が「権利の行使」でなく「法の禁止」と読めば列挙の外の余地。(3) 崩れない側: データベースを不法行為で守る法域では、2.2 の許諾でなく 2.5(d) の約束が受け持つ。撤回の明文は 2.4 *irrevocable*・7.1・3.1 で働きが重なり、法定の撤回権（UrhG 42 条・CPI L121-4）はどの語でも外せない —— (c) で崩れる場面は無い。(a) の逆側: +14 語で 1 つの権利の 1 つの型だけを名指すと、他の権利の同じ型（放送の反復的な再送信など）に列挙が無いことを狭く読ませる種。

**反例を受けた本文の見直し（2026-12-04）**: 推しは (c) のまま、(a) を並べる。ただ反例 (1)(2) は (a) へ寄せる重さがあり、(c) を保つなら一覧の 1.5-32 の語を「effect is likely kept」から「消した語は 2.2 の *all Covered Rights* と *extract, re-utilise* に含まれ、狭めない」へ寄せるのが条件 —— 合議で (a) と (c) を、反例 (1)（消した履歴）と (a) の逆側（1 つの型だけの名指し）で並べる。
**外向きの冊への当て（ドシエ・2026-12-04）**: データベース権に触れる外向きの行（FAQ・REVIEWERS・QUESTION-INDEX・EXAMPLES・B10）は全部 1.4 の §7.1・§7.2 として述べていて、1.4 の記述として正しい。1.5 の語でデータベース権を言う所は QUESTION-INDEX に PR 7414 で足した。
**測定（機械層・2026-12-04・`measure_clause_overlap.py --compare` と `--guard`・BEFORE は 1.6 草案 52 条 3,446 語・guard は欠け 0・そろえ残し・全称の句・許可の声は 0）**: (a) 2.2 の後に +14 語。
**採否（合議・議題 85・2026-12-04・5 / 0 / 0）**: **(c) 変えない** —— 条件（統合）: 一覧の 1.5-32 の語を「消した語は 2.2・7.1 が与えるものの内で、消しても狭めない」へ寄せた。台帳を「閉じた」とするのは、ドシエの反例 (1)（消した履歴が狭める意図の証拠に読まれる）が立たないと確かめてから。T176 はこの後に決める。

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
**採否（合議・議題 85・2026-12-04・5 / 0 / 0）**: **(b) 変えない** —— 条件（統合）: 台帳に「残る（政策で残す: 狭い読みの主張まで違反にしない）」と書き、独 BGB 305c 条 2 項・仏 Code civil 1190 で 9.1（最も広く読む）が下がる逆側（法の隙の読み 1 回目 席 2 M4）を同じ行に。

## 10. T187 —— 2.5(d) 末文の *holds or controls* が、Dedicator が支配するだけの他人の請求に届き、6.1 第 2 文と食い違う（束 1 の比べ読みの席 B・HIGH・束 2 の残りと同じ議題・2026-12-04・本文 28）

**文（凍結した 1.5 と 1.6 草案で同じ）**: 2.5(d) 末文 *"Paragraph (d) reaches only a claim that the Dedicator holds or controls, or that another person holds through the Dedicator."*。6.1 第 2 文 *"This Dedication affects no right held by a person other than the Dedicator, except as Section 7.2 states, and is no representation that the Work is free of such rights."*。

**欠陥（束 1 の比べ読みの席 B・HIGH・PARTLY・自己矛盾）**: *controls* は、Dedicator が後見人として支配する子のプライバシーの請求や、親会社の Dedicator が支配する関係会社の請求に届く。その請求を主張しない約束は「Dedicator 以外の者が持つ権利」に効くことになり、6.1 第 2 文の「影響しない」（例外は 7.2 だけ）と食い違う。

**由来（`git log -S` と `ACD-1.5-EFFECT-DIFF.md` で確かめた）**: *holds or controls* は、1.5 の起草の比べ読みの A5（*"支配するだけの特許が holds でない"*・1.4 §8.6）で、2.5 柱書に**特許のために**入った語。その後 H3 で、(a)(b) は定義が、(c) は *Moral Rights in the Work* が範囲を決めるとして、(d) だけに移った。*controls* は特許の語のまま (d) に残った。1.7 は *"The Dedicator controls a claim if, and only if, at the time in question, the Dedicator has the right to license it as Sections 2.3 and 2.4 state without breaching an obligation to, or incurring a payment to, another person."* と定義する —— 他人への義務に反さず対価も払わずに許諾できる権利の意味で、特許の請求項のための定義。語の形（*controls a claim*）は (d) の *controls* にも及ぶと読める（ドシエ）。及ぶなら、子への義務に反せずには子の請求を許諾できない後見人は「支配する」に入らず、6.1 との食い違いは小さくなる。ただ (d) の *claim* は請求（cause of action）で、1.7 の *claim* は特許の請求項なので、及ぶかは読みが割れる。1.4 §5.2(d) は *"a right of privacy, publicity, or personality held by the Dedicator"* と *"rights of this kind held by any other person are untouched"* で、支配の語を持たなかった。

**形**:
- (i) *controls* を外す: *"Paragraph (d) reaches only a claim that the Dedicator holds, or that another person holds through the Dedicator."*（−2 語）—— 1.4 の *held by the Dedicator* に、1.5 で足した承継（*through the Dedicator*・遺族と譲受人）を残す。
- (ii) 6.1 の例外に 2.5(d) を名指す: *"except as Sections 2.5(d) and 7.2 state"*（+2 語）—— 支配する他人の請求を約束の内に残す。
- (iii) *controls* を 1.7 の意味と名指す: *"that the Dedicator holds or, in the sense of Section 1.7, controls"*（+5 語・ドシエの案）—— (i) より受け手に広く、(ii) より 6.1 とぶつからない中間。他人への義務に反せずに許諾できる請求だけが入る。
- (iii′) 1.7 の線を特許の語を借りずに書く: *"a claim that the Dedicator holds, or has the right to waive or license without breaching an obligation to, or incurring a payment to, another person, or that another person holds through the Dedicator"*（+約 18 語・ドシエの案・語数は測りで）。
- (v) 1.7 第 2 文を *"The Dedicator controls such a claim if, and only if, …"* へ（0 語・束 L の L2 (1)・ドシエ）—— 1.7 の定義を同じ文の *claims of patents* に閉じる。単独では (d) の *controls* を未定義に戻すので、(i) か (iii′) と組む。
- (vi) 1.7 の control の定義を請求と権利の全部に開く: 1.7 第 2 文を *"The Dedicator controls a claim or right if, and only if, at the time in question, the Dedicator has the right to license or waive it as this Dedication states without breaching an obligation to, or incurring a payment to, another person."* へ（+2 語・本文 28 が測りを受けて足した）—— 2.5(d) は *holds or controls* のまま、同じ定義が特許の請求項と (d) の請求の両方に当たる。(v) とは逆向き（(v) は定義を特許に閉じ、(vi) は全部に開く）。
- (vi′) (vi) の枝を権利の種類で分ける: 1.7 第 2 文を *"The Dedicator controls a claim or right if, and only if, at the time in question, the Dedicator has the right, without breaching an obligation to, or incurring a payment to, another person, to license it as Sections 2.3 and 2.4 state if it is a claim of a patent, and otherwise to make as to it the covenant in Section 2.5."*（*promise* を 2.5 の語 *covenant* に揃えた —— 機械層の 2 回目の測り）（語数は測りで・機械層の指摘を受けて本文 28 が足した）。
- (iv) 変えない —— 2.5 は Dedicator 自身の行為の約束なので、6.1 の「権利に影響しない」とは層が違う、と逐条で書く。

**本文の推し（合議にかける）**: **(i)**。理由: (1) *controls* は (d) のために選ばれた語ではなく、特許の語が移った残り（由来）。1.7 の定義を当てると意味を持たず、当てなければ未定義になる。(2) (i) は 6.1 と自己矛盾を作らず、1.4 の範囲（Dedicator が持つ権利）に戻す。1.5 で足した承継（*through the Dedicator*）は残る。(3) (iii) は 1.7 の定義を借りるが、その定義は特許の許諾の条（2.3・2.4）を名指すので、人格の請求に当てると意味が立たない所が残る（逆側）。(4) (ii) は、他人の権利に影響しないと言う文に例外を 2 つ持たせる。ドシエの材料では、OSD の議論で「他人の権利を処分する」と読まれる（Chestek 氏 2026-06-23 の *"mission creep"*・B8 の型）。しかも約束で止まるのは Dedicator の主張と授権・助力だけで、他人自身の主張は止まらない —— (ii) の語は、効く以上に広く読ませる。

**逆側（同じ重さで）**: (i) 受け手に狭い —— Dedicator が後見人・親会社として支配する請求を、その支配を通して主張しうる（1.6 の一覧に向きを書く）。そのうち *through the Dedicator* で拾えるもの（Dedicator から受け継いだ・譲り受けた請求）と拾えないもの（関係会社が自分で持つ請求・子が自分で持つ請求）の境を反例で当てる（ドシエの材料）。(ii) +2 語（B3）、上の mission creep の読み。(iii) +5 語。1.7 の定義は *"the right to license it as Sections 2.3 and 2.4 state"* —— 特許の許諾の条を名指すので、人格・プライバシーの請求に当てると「2.3 と 2.4 が述べるように許諾する権利」が何かが立たない（親会社が関係会社の請求を許諾する契約上の権利を持つ場合は入りうる）。定義を借りる語は、借りた定義の主語（請求項）と食い違う。(iv) 席 B が HIGH とした食い違いを本文に残し、逐条だけで答えることになる。T173 との関係: (i) なら 6.4 第 2 文（Dedicator としての立場に限る・議題 79 で採った）と揃う。(ii) なら、後見人としての支配が 2.5(d) に入りつつ 6.4 では Dedicator の立場の外、と分かれる（ドシエ）。

**反例（ドシエ・2026-12-04）**: (i) で外に出る請求の境 —— *through the Dedicator* が拾うのは、Dedicator から受け継いだ・譲り受けた・許諾を受けた請求（遺族・譲受人・Dedicator がライセンスした者）。拾えないのは、他人が自分で持ち Dedicator が支配するだけの請求 —— (1) 子が自分で持つプライバシーの請求（後見）、(2) 従業員・請負人が自分で持ち、会社が契約（モデルリリース等）で行使を支配するパブリシティの請求、(3) **関係会社が持つ請求**。**(3) が (i) の最も重い反例**: 2.5(d) は人格の請求だけでなく、Work の中身を理由とする他の請求（営業秘密・不正競争）にも届く。(i) では、親会社の Dedicator がコードを出し、その中身についての営業秘密の請求を子会社に持たせておけば、子会社が受け手を訴えられる。しかも 2.5 柱書の *not to authorise or assist* も (d) の範囲（Dedicator が持つ請求）に縛られるので、親会社が子会社の訴えを授権しても約束を破らない —— **関係会社を使った回り込みが開く**（7.2 は承継人・譲受人・排他的ライセンシーを縛るが、関係会社は縛らない）。*controls* が 1.5 で入ったのは特許の同じ回り込み（A5）を塞ぐためで、(d) に残ったのは「特許の語の残り」だけではない、という読みも立つ。(iii) が意味を持つ場面: 1.7 の定義（他人への義務に反さず対価も払わずに許諾できる）を当てると、**親会社が契約で子会社の請求を許諾できる場合は入り**（回り込みを塞ぐ）、**後見人は子への義務に反せずには子の請求を無償・撤回不能に許諾できないので入らない**（子を守る）—— 2 つの場面をちょうど分ける。ただ 1.7 は 2.3 の特許の行為を名指すので、同じ線を特許の語を借りずに引く (iii′) を並べる。6.1 との関係: 約束が止めるのは Dedicator の主張と授権・助力で、子・関係会社が自分で持つ権利そのものは動かない —— 「権利に影響しない」は (iii) / (iii′) でも成り立つ読みが立つ（(iv) の「層が違う」と同じ筋）。

**(vi′) の測り（機械層・2026-12-04・2 回目）**: +22・重複 ±0。waive の枝が特許に当たる件は閉じた。*promise* を 2.5 の語 *covenant* に揃えた。1.7 の定義が 2.5 の約束を借り、2.5(d) がその control を使う循環は、借りるのが「約束をする権利」（外の義務で決まる事実）なので値は 1 つに決まる —— 逐条に 1 行。ドシエの反例（枝の外）: 実用新案は 1.12 で patent に入り、人格権は 2.5(c) が control を使わず、商標・名は 5.4(a) が外す —— 割れない。残るのは *at the time in question*（T200）。

**(vi) の測り（機械層・2026-12-04）**: +2 語（3,446 → 3,448）・重複と族 ±0・そろえ残し 0・代名詞の *waive it* の先行詞は一意。**広がりうる 1 点**: *license or waive it* は選言なので、許諾はできないが放棄（または主張しない約束）はできる特許の請求項について、waive の枝で control が成り立つと読む余地がある —— 本来、この献呈は特許を放棄しない（2.1 の放棄は 1.6 で特許を除く）が、2.5 の約束を「放棄の一種」と読む人には当たり、許諾できない請求項が Patent Claims に入って定義の *without breaching an obligation* と食い違う。→ (vi′) で枝を権利の種類に分ける（特許は許諾、他は 2.5 の約束）。推しは **(vi′)**（測りの後に確かめる）。

**測りを受けた本文の見直し（2026-12-04）**: 推しを **(vi)** に替える。理由: (iii′) は *or* の掛かりが割れ（測り）、1.7 の定義を 2.5(d) で言い直す（重なりの族 +1）。(vi) は 1 つの定義を 2 か所で使う形で、言い直しも *or* の割れも無く、線は (iii′) と同じ（後見人は子への義務に反せずには放棄も許諾もできないので入らず、契約で許諾できる親会社は入る）。逆側: (vi) は *as this Dedication states* が特許の許諾の条だけでなく放棄の条も指すので、特許の請求項の control の読みが「許諾か放棄のどちらかができれば足りる」へ少し広がる（特許は 2.1 の放棄の外なので、実際には許諾の権利で決まる —— 逐条で書く）。(iii′) を採るなら、*or that another person holds through the Dedicator* を前へ出し、長い句を最後に置く（*"a claim that the Dedicator holds, that another person holds through the Dedicator, or that the Dedicator has the right to waive or license without …"*）—— 測りの読み B が消える。

**反例を受けた本文の見直し（2026-12-04・前の段）**: 推しを **(iii′) と (v) の組**に替え、(i) と (iii) を並べる（(v) は 2026-12-04 のオーナーの依頼を受けた束 L の L2 の結果 —— 1.7 の小文字の *a claim* が特許の請求項と法的な請求の 2 つの意味を持つことが、この割れの源だった）。理由: (1) 反例 (3) の回り込みは (i) の理由 (1)（特許の語の残り）を崩す —— *controls* は、関係会社を通した回り込みを塞ぐ働きを (d) でも持ちうる。(2) 承認済みのライセンスの線は「許諾できる」で引かれている —— Apache-2.0 §3 *"those patent claims licensable by such Contributor that are necessarily infringed by their Contribution"*、MPL-2.0 の *"Licensable"* は *"means having the right to grant, to the maximum extent possible, whether at the time of the initial grant or subsequently, any and all of the rights conveyed by this License."*（どちらも本文 28 がアーカイブの写しで確かめた —— license-discuss 2007-04 と license-review 2011-12）。1.7 の *controls* の定義も同じ線で、(iii′) はその線を (d) の請求に、特許の語を借りずに当てる。(3) (iii′) は後見人を外し（子が自分で持つ請求は約束の外 —— 6.1 と揃う）、許諾の権利を持つ親会社を入れる。逆側: (iii′) +約 18 語（B3）。株式の支配だけで契約上の許諾の権利を持たない親会社の関係会社の請求は (iii′) でも外に出る —— Apache・MPL の *licensable* と同じ穴で、承認済みの線に揃う代わりにその穴も揃う（逐条と一覧に書く）。(i) は語が最も短いが反例 (3) の回り込みを開く。(iii) は 1.7 の語を借りるので短い（+5 語）が、*"as Sections 2.3 and 2.4 state"* が人格の請求に当てると意味が立たない所を残す。(iv) は席 B の HIGH を逐条だけで答えることになり、*controls* が未定義か 1.7 の意味かの割れも残る。
**前例（採掘・2026-12-04）**: Smith 氏 2020-01-01（Mulan PSL・関係で広く届く文は OSD の問いでなく「使う人が減る」問い）と、Mulan PSL v2 の *"Legal Entity means the entity making a Contribution and all its Affiliates."*（2020-02-14 に 9-0 で承認・与える側の定義の形）。後見人の場面は 0。承認済みの線（Apache-2.0 の licensable・MPL-2.0 の Licensable）は本文 28 が写しで確かめた（反例を受けた見直しの段）。
**測定（機械層・2026-12-04・`measure_clause_overlap.py --compare` と `--guard`・BEFORE は 1.6 草案 52 条 3,446 語・guard は欠け 0・そろえ残し・全称の句・許可の声は 0）**: (i) −2 語。(iii′) +18 語で、重なりの族が +1（1.7 と 2.5 が *without breaching an obligation to, or incurring a payment to, another person* を共有 —— 1.7 の定義を 2.5(d) で別の場所にもう一度書く形）。**(iii′) の *or* は一意でない**: 末尾の *or that another person holds through the Dedicator* は、意図どおり *a claim* に掛かる読み（A）のほか、直前の *an obligation* に掛かる関係節とも読める（B —— 承継人の請求が (d) から落ちる）。without の条件が *holds* まで掛かるかも割れる。(v) +1 語。
**採否（合議・議題 86・2026-12-05）**: **(vi′) を採った** —— 1.7 第 2 文（+22 語）。条件（統合）: 株式の支配だけの関係会社が外れる逆側を一覧の 1.6-7 に、*at the time in question* は T200 の行で別に。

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

**反例（ドシエ・2026-12-04）**: (b) の重さが採用の障害（B2）として効く読み手は、特許を持つ会社の OSPO（寄与の承認の窓口）。Apache / MIT のプロジェクトでは「取り込まれたら」許諾が生じるので、社員の PR の事前審査を緩くできる。(b) では**提出の時点で**組み合わせの許諾が生じるので、PR を開く前（issue への patch の貼り付け・forum への投稿を含む・1.11）に審査が要る。1.11 の *"sent for discussion only"* の境が曖昧なほど OSPO は慎重になる —— 影響は「ACD のプロジェクトに社員を寄与させない」形で出る。採用者の数そのものではなく、採用したプロジェクトが寄与を集められるかを通じて B2 に効く。(a) で許諾の無い間ができる場面: (1) 公開の PR の枝を CI・テスター・下流の fork が取って使う間（取り込みの前）、(2) 却下された寄与を自分で組み合わせた人、(3) **受け手は「いつ取り込まれたか」を知らないと範囲が決まらない** —— 取り込みは保守者の行為で、受け手には repository の履歴でしか見えない（T175 の反例 (3) と同じ判定の負担が、(a) では許諾の有無そのものに掛かる）。(b) を支える材料: CPL・BSD+Patent の *at the time the Contribution is added* は寄与者自身の行為で決まるので、(b) は承認済みの型から大きく離れていない —— ただし「提出」は「加えた」より手前の行為、の逆側はそのとおり。

**反例の 2 巡目（ドシエ・2026-12-04）**: (R5・(b) を支える) 特許を持つ C が X へ patch を出し却下された。後に fork が却下された patch を取り込む —— (b) なら X の提出の時の形との組み合わせに許諾が届き、fork の利用者が守られる。(a) なら fork の利用者は 2.3(a) の組み合わせを失う。(R6・(b) の費用) 却下された C は、取り込まれなかった提出で献呈者として縛られ続ける —— 台帳 LH-9（沈黙の同意・日 民法 548 条の 2 第 2 項の不意打ち）が、却下された寄与で強まる。C は 10.4 の別段の表示が提出の時に要ることを知らないかもしれない。(b) を採るなら、T196（寄与を場の通知の明示に結ぶ）と同じ束で決める。

**反例を受けた本文の見直し（2026-12-04）**: 推しは **(b)** のまま、(a) を並べる。ただ OSPO の反例は (b) の費用を具体にした —— 合議では、(b) の費用（提出の前の審査）と (a) の費用（受け手が取り込みの時点を知らないと許諾の有無が決まらない）を並べる。(b) を採るなら、1.11 の *sent for discussion only* の境を外向きの冊（ADOPTING の寄与の段）で例示するのが条件（ドシエの PR）。
**測定（機械層・2026-12-04・`measure_clause_overlap.py --compare` と `--guard`・BEFORE は 1.6 草案 52 条 3,446 語・guard は欠け 0・そろえ残し・全称の句・許可の声は 0）**: (a) −7 語（2.3(a) の置換と 2.3 末の後半を消す分）。外した文に依拠する外向きの行は 2 か所で、どちらも別の版の記述（submission-reference は 1.0、ADOPTING は 1.5）—— 書き換えは要らない。
**採否（合議）**: —（待ち）

## 12. T189 —— 8.1 の否認の列挙から 1.4 §13.1 の *ACCURACY, OR ABSENCE OF ERRORS OR DEFECTS* と §13.3 の *update, correct* が落ちた（1.5 の門の席・LOW・束 1 の比べ読みの席 B・束 4・2026-12-04・本文 28）

**文**: 1.6 草案 8.1 *"INCLUDING ANY WARRANTY OF TITLE, NON-INFRINGEMENT, MERCHANTABILITY, OR FITNESS FOR A PARTICULAR PURPOSE."* と *"The Dedicator has no duty to maintain, support, or defend the Work, or to continue to make it available."*。1.4 §13.1 *"INCLUDING WITHOUT LIMITATION ANY WARRANTY OF TITLE, NON-INFRINGEMENT, MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, ACCURACY, OR ABSENCE OF ERRORS OR DEFECTS."*、§13.3 *"The Dedicator has no duty to maintain, update, correct, support, defend, or continue to make the Work available."*。落ちたのは 1.5 の述べ直し（T143〜T146）で、1.5 の門の報告（`GATE-REPORTS-1.5.txt` の 14・LOW）が名指し、一覧は 1.5-21 の「the longer lists」で書いた。

**欠陥（席 B・束 1 の比べ読み）**: 健康データ・セキュリティの道具・データセットを出す個人や会社には、正確さと誤りの否認が効く。1.6 の列挙は Apache-2.0 §7 と同じ 4 語で、ソフトウェアの線に寄った。

**形**:
- (a) 1.4 の 2 か所を戻す: 8.1 第 1 文を *"… MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, ACCURACY, OR ABSENCE OF ERRORS OR DEFECTS."*（+6 語）、第 3 文を *"maintain, update, correct, support, or defend"*（+2 語）。
- (a′) 第 1 文だけ戻す（+6 語）—— *update, correct* は *maintain* と 8.2 が受け持つとする。
- (b) 変えない —— *"AS IS", WITHOUT WARRANTY OR CONDITION OF ANY KIND* が全部を否認し、*INCLUDING* の列挙は例示。責任は 8.2 の *TO THE FULLEST EXTENT THE LAW PERMITS* が受け持つ（席 A の読み・1.5-21 を「おそらく」に直した理由）。

**材料（採掘・統合が渡した値）**: Apache-2.0 §7 は同じ 4 語（承認済み・最多の採用）。CC0 1.0 4(b) は *"the absence of latent or other defects, accuracy, or the present or absence of errors"* を持つ（license-discuss 2017-11 の CC0 FAQ の写しに本文 —— 本文 28 が冒頭を照らした）。2004 年の OZPLB も accuracy と errors を持つ（採掘）。決める側が否認の列挙の語の多寡を論じた文は 0（近いのは Smith 氏 2020-01-01 の「否認は目立たせよ」で、形の話）。Chestek 氏 2023-02-18（*(speaking personally)*・readings-2 §1.258）—— 免れられない責任を *"unless required by applicable law"* で切り出すのが米国の書き方で、国によってはその句ごと無視される。1.6 §8.2 は *TO THE FULLEST EXTENT THE LAW PERMITS* と (a)(b) で免れられないものを名指し、氏の挙げた 2 つの形を両方持つ。

**本文の推し（合議にかける）**: **(a′)**、(b) を並べる。理由: (1) ACD は Computational Use とデータを主な対象にする（1.4・1.8 の Result）。データの否認の線は CC0 の *accuracy* と *errors* で、1.6 はソフトウェアの線（Apache の 4 語）に寄せた分だけ、ACD が一番使われる場面で否認の名指しが薄い。(2) 黙示の保証の否認は *OF ANY KIND* で足りるとしても、正確さの責任は保証でなく不法行為（不実表示・過失による誤った陳述）の層で問われうる。そこでは「正確さについて責任を負わない」の明示が、注意義務が生じるかの判断に効く読みがある。8.2 は責任を限るが、義務が生じるかの層には触れない。(a′) はこの読みが立つかどうかに頼らず、語で閉じる —— どの法域の読みでも、否認が名指されていれば「名指されていない」という攻め口は無くなる（2026-12-04 のオーナーの依頼「事前に法的なツッコミどころを無くせば済む」）。(3) +6 語で、1.4 の語の戻し（新しい語を作らない）。*update, correct* は *maintain* と重なり、+2 語の利得は小さい。

**逆側（同じ重さで）**: (a′) +6 語（B3）。1.5 が述べ直しで外した列挙を 1 つ戻す —— 「同じことを 2 度言う」形に見えうる（*OF ANY KIND* が既に全部を否認する）。理由 (2) の「義務の層に効く」読みは法域で強さが違う —— ただ (a′) の利得は、その読みが立たない法域でも攻め口を 1 つ消すことに在る。(b) 席 B の場面（健康データ・セキュリティの道具）で、否認の名指しが Apache の線までしか無い。CC0 を見て ACD を選ぶデータの出し手は、CC0 にあった語が無いことに気づく。(a) は (a′) に +2 語で、*correct* は「誤りを直す義務が無い」を言い、*errors* の否認と対になる —— 対を保つ利得をどう見るか。

**反例（ドシエ）**: —（待ち）
**前例の列（採掘）**: 上の材料。
**測定（機械層・2026-12-04・`measure_clause_overlap.py --compare` と `--guard`・BEFORE は 1.6 草案 52 条 3,446 語・guard は欠け 0・そろえ残し・全称の句・許可の声は 0）**: (a′) +6 語。外向きの 2 か所（review-responses-clauses・QUESTION-INDEX）は §8.1 の番号を別の版で引くだけ。
**採否（合議）**: —（待ち。束 4 の議題）

## 13. T190 —— *made available* が誰による提供かを言わない（5.2 の 2 か所・7.1・束 L の L2 (2)・2026-12-04・本文 28）

**文（1.6 草案）**: 5.2 *"a copy of the Work that has been made available"*（2 か所）、7.1 *"as to any copy of the Work that has been made available"*。受け身で主体を言わないのは 1.0 §2.2 から。1.4 §8.1 は *"as made available by the Dedicator"* と主体を言っていた。

**隙（ドシエ・L2）**: Dedicator の私的な暗号化した写しが第三者に漏れて出回ったとき、それは「提供された写し」か。(a) 誰による提供でも入る読みでは、Dedicator は盗まれた写しの技術的手段も主張できず、その回避まで 5.2 で授権したことになる。(b) Dedicator と、Dedicator が許した者が提供した写しだけの読みでは外れる。どちらの読みかで 5.2 の約束と授権の範囲が変わる。

**形**:
- (a) 1.2（Work の定義）の末尾に定義の 1 文を足す: *"A copy is made available when the Dedicator or You make it available."*（測りを受けて You の言い直しを外した・*made available* は Work の写しについての語なので 1.2 に置く・番号は動かない）—— 再頒布した受け手の写しは入り、盗んだ・漏らした写しは入らない。
- (b) 5.2 の 2 か所と 7.1 に *"by or with the authority of the Dedicator"* を足す（+6 語 × 3）。
- (c) 変えない —— 逐条に (a)(b) のどちらの読みかを書く。

**本文の推し（合議にかける）**: **(a)**。理由: (1) 割れが本文の語で 1 つに決まり、3 か所に同じ語を足すより短い。(2) 受け手が許しの下で再頒布した写しを外さない —— 受け手の連鎖の写しは、Dedicator の許しを使った提供である。(3) 盗まれた写しの暗号の回避の授権は、Dedicator にとって意図しない重さで、採用者（B2）が最初に問う所。

**逆側（同じ重さで）**: (a) 受け手に狭い —— 盗まれた・漏れた写しを手にした人は、その写しの技術的手段について 5.2 の約束を受けない（Work そのものの許諾 2.2 は写しを問わないので残る）。新しい定義の文が増える（B3）。*exercising a permission given here* の範囲（許しの外の行為で提供された写しは入らない）を逐条で書く。(c) 割れが残る —— 依頼の趣旨（事前に攻め口を無くす）に合わない。

**反例（ドシエ）**: —（待ち）
**前例（採掘・2026-12-04）**: 決める側の行に *stolen / leaked / without the author's permission / unauthorized copy・distribution* をライセンスの語と同じ行で全期間当てて 1 通 —— Rosen 氏 2019-08-21（license-discuss・Libre Source License）*"In the US, this is only true for the holder of a licensed copy. You can't backup a stolen or "found" copy without a license."*。法は写しの出所で扱いを分ける —— (a) の向きを支える材料。逆側: 写しの出所を論じた文で、ライセンスの語の made available を論じた文ではない。Rosen 氏の 2019 年の役（委員・理事か）は確かめていない。ライセンスの語としての前例は 0。
**測定（機械層・2026-12-04・`measure_clause_overlap.py --compare` と `--guard`・BEFORE は 1.6 草案 52 条 3,446 語・guard は欠け 0・そろえ残し・全称の句・許可の声は 0）**: (a) 1.12 の末尾に置いて +18 語。新しい句 *anyone exercising a permission given here* は、1.4 の You の定義（*any person or automated system exercising a permission given here*）の言い直しになる —— *the Dedicator or You* で足りる。置き場所: 草案が §1 の条を番号で引くのは 1.1 と 1.11 だけで、1.12 の末尾・1.2 の末尾・新しい 1.13 のどれでも番号は動かない（1.13 は条の数が 52 → 53）。
**採否（合議）**: —（待ち）

## 14. T191 —— 2.6 の同意が Result だけの受け手を名指さない（2.4 の列と違う・束 L の L2 (3)・束 1 の比べ読みの席 B・一覧 1.5-36・2026-12-04・本文 28）

**文（1.6 草案）**: 2.4 *"Everyone who receives the Work, anything derived from it, or a Result, from anyone, holds them directly from the Dedicator."*、2.6 *"consents to every act, by You or by anyone who receives the Work or anything derived from it, from anyone, that would otherwise infringe them."*。

**隙**: 同じ「誰が受けるか」の列が 2 つの条で違う。人格権の同意は、Result だけを受けた人（モデルの出力の使い手）の行為に及ぶと言わない。2.5(c) の約束は許しを使う誰にでも届くので（一覧 1.5-36）、約束と同意で届く人が食い違う。

**形**:
- (a) 2.6 を *"by anyone who receives the Work, anything derived from it, or a Result, from anyone"* へ（+2 語）—— 2.4 と同じ列にする。
- (b) 2.6 を *"by anyone Section 2.4 names"* の形で 2.4 を指す（語数は測りで）。
- (c) 変えない —— 一覧 1.5-36 で向きを書いた。

**本文の推し（合議にかける）**: **(a)**。理由: (1) 同じ列を同じ語で書けば、2 つの条の範囲の違いを読む余地が消える。(2) +2 語で、指す形 (b) より読み手が条を往復しない。(3) Result は Work の一部を写しうる（モデルの出力が文を再現するなど）ので、その行為に人格権が掛かる場面は実際に在る。

**逆側（同じ重さで）**: (a) 同意の範囲が広がる —— Result の使い手の行為（出力の改変を含む）にも Dedicator は同意する。2.5(c) の約束で既に主張しないので効果の差は小さいが、「同意」は約束より強い（権利の侵害そのものを無くす）。人格権を放棄できない法域では、同意の範囲が広いほど「包括の同意は無効」と読まれる足場が増えうる（束 L の L4 で一次の法源に当てる）。(c) 割れが残る。

**反例（ドシエ・2026-12-04）**: T191 (a) と T171 (a) は 1 つの語にまとめて採るのを支える（反例なし）。T197 の見直しと同じ文で。
**測定（機械層・2026-12-04・`measure_clause_overlap.py --compare` と `--guard`・BEFORE は 1.6 草案 52 条 3,446 語・guard は欠け 0・そろえ残し・全称の句・許可の声は 0）**: (a) +2 語。重なりの族が +1（2.4 と 2.6 が *who receives the Work, anything derived from it, or a Result, from anyone,* を共有）—— 違う語で言っていた所を同じ語に揃える向きの重なり。外向き 1 か所は 1.5 の記述。
**採否（合議・議題 86・2026-12-05）**: **(a) を採った** —— T197 の 2.6 の 1 文に入れた。

## 15. T192 —— 10.4 と 10.2 の食い違い: 他人の ACD の物を pull request で入れた人（束 L・1.5 の比べ読み N5・採掘・2026-12-04・本文 28）

**文（1.6 草案）**: 10.4 *"Each person who made and submits a Contribution, and each person on whose authority, the submitter's own included, it is submitted, applies this Dedication to it and becomes a Dedicator as to it"*、10.2 *"Neither passing on or recording another person's notice with the material it applies to, nor mentioning this Dedication, applies it to anything unless done to apply it."*。

**隙**: 他人が ACD で献呈した library を pull request で入れた人は、10.2 では適用しない（他人の通知を渡しただけ）が、10.4（*the submitter's own* の権限での提出）では適用し Dedicator になる。1.5 の起草の比べ読みが N5（M）として見つけ、直しの語を出して「残る」とした（`ACD-1.5-EFFECT-DIFF.md`）。

**形**:
- (a) N5 の語を採る: 10.4 を *"… applies this Dedication to it, other than to material passed on with another person's notice of this Dedication, and becomes a Dedicator as to it …"* へ（語数は測りで）。
- (a′) 10.2 を指す: 10.4 を *"… applies this Dedication to it, other than as Section 10.2 states, and becomes a Dedicator as to it …"* へ（本文 28 が測りを受けて足した・語数は (a) より少ない）—— 規則を 1 か所に置き、10.4 はそれを指す。
- (b) 変えない —— 渡した人が Dedicator になっても、持たない権利は与えない（1.3）ので害は小さいとする。

**本文の推し（合議にかける）**: **(a′)**（測りを受けて (a) から替えた —— 同じ規則を 2 か所に別の語で書かない）。理由: (1) 2 つの条が同じ行為に逆の答えを出すのは、依頼の言う「矛盾」そのもの。(2) 渡しただけの人を Dedicator にすると、その人の特許が渡した library との組み合わせに許諾され（2.3(a)）、2.5 の約束と 10.4 第 2 文の名指しの義務も負う —— 渡した人に重く、寄与を集めたいプロジェクトの採用者（B2）に効く。(3) 前例（採掘）: Apache-2.0 は寄与を *"by the copyright owner or by an individual or Legal Entity authorized to submit on behalf of the copyright owner"* と定め、許諾を出すのは代わりに出された者で、他人の物を渡しただけの人は許諾者にならない。(4) 1.5 の起草の目的（模型に書かせた patch や買った code を自分の名で出す人を外さない・I1）は残る —— それらには他人の ACD の通知が付いていない。

**逆側（同じ重さで）**: (a) 渡した人が手を入れた部分は *made* の側に残るので、「passed on」と「made」の境は変更の有無で読むことになる（逐条に書く）。他人の通知が付いた物でも、その通知が偽りだった場合（ACD でない物に ACD の通知が付いていた）、渡した人は Dedicator にならず、受け手は誰からも許しを受けない —— (b) ならその人が自分の持つ限りで Dedicator になる（ただし持たない権利は与えない）。語数が増える（B3）。

**反例（ドシエ）**: —（待ち）
**前例の列（採掘）**: Apache-2.0 の Contribution の定義（上）。
**測定（機械層・2026-12-04・`measure_clause_overlap.py --compare` と `--guard`・BEFORE は 1.6 草案 52 条 3,446 語・guard は欠け 0・そろえ残し・全称の句・許可の声は 0）**: (a) +13 語。新しい句 *notice of this Dedication* は 10.2 にも在り、10.2 が既に言う規則（他人の通知を渡しただけでは適用しない）を 10.4 で別の語でもう一度書く形になる（Fontana 氏 2014-04-13 の型）。
**採否（合議）**: —（待ち）

## 16. T193 —— 2.3(b) の *"does not by itself show"* が、証拠の評価を本文で決める形に近い（束 L・採掘・2026-12-04・本文 28）

**文（1.6 草案）**: 2.3(b) の後の文 *"That the Work was processed, or was the starting point for what was made, does not by itself show that a feature was learned or extracted from it."*（1.5 草案の議題 22・23 の束で入った）。

**隙（採掘）**: 文が「何が何を示すか」—— 証拠の評価 —— を言う形で、決める側が他の提出に向けた批判の型に近い: Piana 氏 2026-11-30 *"You cannot decide what a derivative is"*、Smith 氏 2024-12-18 *"You can't just rewrite in a way you like."*（法が決める概念を本文が決め直す形への批判）。事実の認定は裁判所がするので、「示さない」と書いても裁判所を縛らない。

**本文の読み**: この文が働くのは、2.3 の許諾の**範囲**（何が *learned or extracted* か）を決めることにある。*learned* と *extracted* は ACD 自身の語で、法が決める概念（derivative work）ではない —— ライセンスは自分の許諾の範囲を自分の語で決めてよい。隙は、範囲の文を証拠の文の形で書いたことにある。

**形**:
- (a) 範囲の文に書き直す: *"A feature is not learned or extracted from the Work merely because the Work was processed, or was the starting point for what was made."*（語数は測りで）—— 許諾の語の範囲を決める形にし、証拠の評価を言わない。
- (b) 献呈者の約束にする（採掘の案）: 「献呈者は、処理されたこと・出発点であったことだけを理由に、学ばれたと主張しない」—— ただしいまの文は受け手の許諾を狭める向き（処理しただけでは 2.3(b) の許諾に入らない）で、献呈者の約束にすると向きが逆になる。
- (c) 変えない。

**本文の推し（合議にかける）**: **(a)**。理由: (1) 向き（処理しただけでは 2.3(b) の許諾に入らない）を保ったまま、証拠の評価の形を範囲の定義の形に替える —— 決める側が批判した「法の概念を決め直す」型から外れる。(2) (b) は向きを逆にするので、採るなら向きそのものを決める別の議題になる。(3) 語の数はほぼ同じ。

**逆側（同じ重さで）**: (a) *merely because* も、事実認定の場では証拠の重みとして読まれうる —— 範囲の形にしても、処理と出発点の事実が他の事実と合わせて *learned* を示すかは裁判所が決める（文は「それだけでは足りない」を言うだけで、それは正しい）。(c) の費用は、決める側の批判の型に近い文が残ること。 もう 1 つ（採掘）: *merely because* は「それだけでは入らない」を言うだけで、何があれば入るかは 2.3(b) の本体の語（*learned / extracted*）に残る —— 判断の基準を本文が持つことは変わらない。

**採掘の票の向き（2026-12-04）**: (a) に賛成し、自分の案 (b) を取り下げた（向きが逆になるため）。

**反例（ドシエ）**: —（待ち）
**前例の列（採掘）**: 上の批判の型 2 つ。
**測定（機械層・2026-12-04・`measure_clause_overlap.py --compare` と `--guard`・BEFORE は 1.6 草案 52 条 3,446 語・guard は欠け 0・そろえ残し・全称の句・許可の声は 0）**: (a) −3 語。外向き 2 か所は別の版の記述（1.0・1.4）。
**採否（合議）**: —（待ち）

## 17. T194 —— 2.5(d) の *"treats … as wrongful, or as without legal basis"* は承認済みのライセンスに無い語で、どの請求が入るかを裁判所の読みに委ねる（束 L・QUESTIONS-FOR-COUNSEL の問 5・2026-12-04・本文 28）

**文（1.6 草案）**: 2.5(d) *"any other claim, known or unknown, that treats a use of the Work or of any Result, which this Dedication permits or purports to permit, as wrongful, or as without legal basis, by reason of its being such a use or of what the Work contains, including a claim under a right of privacy, publicity, or personality."*。

**由来（`git log -S`・commit b84f86e07・2026-11-16）**: 1.4 の T90 で *"for a use of the Work"* から替えた。*for* は、使用そのものを違法とする請求（不当利得・不正競争）を入れ、使用に付随するだけの請求（動かした機械による傷害）を外す線を引くかが試されていなかった。反例（portfolio-50）で、不当利得は使用を違法とせず「法律上の原因が無い」と言う請求（BGB 812 条 1 項 1 文 *ohne rechtlichen Grund*・民法 703 条「法律上の原因なく」）なので *treats as wrongful* だけでは外れるとわかり、*or as without legal basis* を足した（英語の不当利得の文献で据わる語・portfolio-30）。*unauthorised* に依る案は、許諾の不在に依らない不正競争（模倣）の請求を外すので採らなかった。

**隙（QFC 問 5）**: 線は語で引いたが、*treats … as wrongful, or as without legal basis* という語はどの承認済みのライセンスにも無く、裁判所がどの請求をこの語に入れるかは試されていない。読みが割れると、受け手は自分が訴えられた請求が約束の内かを語から決められない。

**形**:
- (a) 届く請求の種類を名指して加える: *"including a claim under a right of privacy, publicity, or personality"* を *"including a claim in tort, for unjust enrichment, or of unfair competition, and a claim under a right of privacy, publicity, or personality"* へ（+約 11 語・測りで）—— *treats as wrongful* の読みがどう割れても、名指した 3 つの種類は入る。5.4(a) の商標と名の除外、5.4(b) の虚偽の表示の除外は、名指しの後もそのまま優先する（5.4 は 2.5(d) の外を決める）。
- (b) 承認済みの型の語へ替える: *"any other claim, known or unknown, arising from a use … by reason of …"*（*arising from* は承認済みの免責の文に多い語）—— ただし T90 の反例（使用に付随するだけの請求を入れる）が戻る。
- (c) 変えない —— 逐条に、T90 の線（使用そのものを違法または法律上の原因なしとする請求）と例を書く。

**本文の推し（合議にかける）**: **(a)**。理由: (1) 語の読みが割れても、名指した種類（不法行為・不当利得・不正競争）は語の上で入る —— 割れの多くを本文で閉じる。(2) T90 の線（使用に付随するだけの請求は外す）は *by reason of its being such a use or of what the Work contains* が保つ。(3) (b) は T90 で退けた線に戻る。

**逆側（同じ重さで）**: (a) +約 11 語（B3）。名指しの列は「名指されない種類は外」と読ませる足場になりうる（*including* が例示であることで弱まる）。*unfair competition* は、5.4(a) が外す商標・名の請求と重なる所がある —— 5.4 が優先すると読めるが、重なりの境（名を使わない模倣の不正競争は約束の内、名や商標による混同は外）を逐条で書く。法域によって「不法行為」「不当利得」「不正競争」の区分が違う（例: 日本の不正競争防止法は独立の法律、英国に一般の不正競争の不法行為は無く passing off が近い）—— 名指しは英語の一般の語として読まれる。(c) 割れが残る —— 依頼の趣旨（事前に攻め口を無くす）に合わない。

**反例（ドシエ・2026-12-04）**: (a) の 3 つの名指しは *expressio unius* を招く —— 英国の breach of confidence（衡平法で tort でない）、大陸の契約外の請求の分類が名指しに当たらない。**代案 (a″)**: *"including a claim in tort, in equity, for unjust enrichment, or of unfair competition, however the law classifies it, and a claim under a right of privacy, publicity, or personality"* —— *however the law classifies it* が法域の分類の割れを閉じる（採掘の CAL の型に近い）。もう 1 点（L3・台帳 LH-25 の型）: 1.6 は *rights against unfair extraction* を Covered Rights に入れるので、*unfair competition* を名指すと同じ請求が 2.5(a) と 2.5(d) の両方に入る（データベースを不正競争で守る法域）—— 害は無いが、逐条に「重なりは意図」と 1 行。

**反例を受けた本文の見直し（2026-12-04）**: 推しを **(a″)** に替える。**測り直し（機械層）**: (a″) **+19**・重複 0・guard の消え 0。外した語に依拠するのは記録だけ（SELF-AUDIT・1.5 の CHANGELIST —— 書き換え不要）。長さ（統合の勧め・束 L と束 4 の張り）: (a″) は (a) より長い —— 閉じる隙（QFC 問 5・未検証の語）の重さと並べて合議で決める。
**前例（採掘・2026-12-04）**: 承認済みの形は「法の種類」で名指し、「請求の種類」では名指さない —— CAL-1.0 §3.1(a) *"non-patent intellectual property laws"*（`rounds/2019-04-license-review-cal-approval-observed-59of61.txt`）。請求の種類（不法行為・不当利得・不正競争）を名指す承認済みの形は見つかっていない。決める側の行に *unfair competition / unjust enrichment* は全期間で 0。最も近いのは承認されなかった CC0 の *"associated claims and causes of action with respect to the Work"* と *"whether now known or unknown"*（2.5(d) の *known or unknown* はこの型）。(a) は承認済みの形より一歩先の書き方になる —— 新しさ（B10）と説明の負担の両方。法の種類で名指す形（CAL の型）を (a′) として並べる案も合議の論点。
**測定（機械層・2026-12-04・`measure_clause_overlap.py --compare` と `--guard`・BEFORE は 1.6 草案 52 条 3,446 語・guard は欠け 0・そろえ残し・全称の句・許可の声は 0）**: (a) +12 語。語の重なりは 0（本文に *unfair competition*・*tort*・*enrichment* は今 0 回）。5.4(a) との重なりは語でなく中身に 3 か所: 商標や名に基づく不正競争（passing off など）は 2.5(d) が含み 5.4(a) が除く —— 5.4 の柱書が勝つので矛盾ではないが逐条に書く。*tort* は 5.4(b) の虚偽の言明の請求と重なる（5.4 が勝つ）。*unfair* は 1.6 の *rights against unfair extraction* と語を共有し、不正な抽出は Covered Right として 2.5(a) が受け持つ（5.4(a) の除外は 2.5(a) に掛からない）。
**採否（合議・議題 86・2026-12-05）**: **(c) 変えない** —— *any other claim, known or unknown* が既に種類を問わず、+19 語の列挙は承認済みに無い一歩先で反対解釈の種を足す（統合）。台帳の行はドシエの反例で「閉じた」か「残る（政策で残す: 長さと列挙の反対解釈・議題 86）」。

## 18. T195 —— 承継人と後の権利者: 許諾がいつ誰について生じるか、献呈者が譲渡を献呈に服させるか（束 L・3 席が独立に挙げた・2026-12-04・本文 28）

**文（1.6 草案）**: 2.4 *"Everyone who receives the Work, anything derived from it, or a Result, from anyone, holds them directly from the Dedicator."*、7.2(b) *"any person to whom a Covered Right, or a Patent Claim that Section 2.3 reaches, is later transferred, or exclusively licensed if the licensee is or becomes entitled to enforce it, or to recover for its infringement, against others"*、8.2(c) *"liability for asserting a claim, or exercising a right, in breach of Section 2.5, 5.1, 5.2, or 5.3"*。

**隙（法の隙の読み 1 回目（統合・2026-12-04・席 1 米英 / 席 2 独仏 / 席 3 日 EU・1.6 草案だけを読ませた・結果は門に渡さない））**: 3 席が同じ所を挙げた。後の譲受人を守る法（日 特許法 99 条・著作権法 63 条の 2、独 UrhG 33 条・PatG 15 条 3 項、英 CDPA s.90(4)・特許法 s.33）は、**譲渡の前に生じていた許諾**だけを守る。2.4 は受け取った時に許諾を持つと読めるので、譲渡の後に初めて受け取る・行為する人は、譲渡の時に許諾を持っていない —— 権利が売られた後（献呈者の倒産で権利行使の会社へ移った場面）に訴えられうる（席 3 H3・席 2 H3）。約束は人的で譲受人を縛れない（仏 Code civil 1199・席 1 M3）。7.2(b) の *a Patent Claim that Section 2.3 reaches* は、譲渡の後はもう献呈者が支配しないので Patent Claim でなくなる —— 循環（席 1 H2）。

**形**:
- (a) 3 つを組む: 2.4 に *"These licences arise for everyone when the Dedicator applies this Dedication, whether or not that person has yet received the Work or acted."*、7.2 に *"The Dedicator will transfer, or exclusively license, a Covered Right or a Patent Claim only subject to this Dedication."*、8.2(c) に 7.2 を加える。7.2(b) の *a Patent Claim that Section 2.3 reaches* を *a claim that was a Patent Claim when it was transferred or licensed* へ（循環を外す）。
- (b) 2.4 の文だけ（許諾の生じる時を言う）。
- (c) 変えない。

**本文の推し（合議にかける）**: **(a)**。理由: (1) 3 法域の守りの法は「譲渡の前に在った許諾」を物差しにする —— 許諾が適用の時に全ての者について生じると本文が言えば、譲渡の時に許諾は在る。(2) 約束が譲受人を縛れない法域でも、献呈者自身が「献呈に服させてのみ譲渡する」と約束し、その違反が 8.2(c) で責任の制限の外に置かれれば、献呈者に譲渡の契約で服させる理由ができる。(3) 7.2(b) の循環は語の誤りで、閉じない理由が無い。

**逆側（同じ重さで）**: (a) 「まだ受け取っていない者への許諾」は、許諾に相手方の受領や承諾を要する法域（独 BGB 151 条でも承諾の行為は要る・席 2 H3）では、適用の時には生じない —— その法域では (a) の文は閉じない（(ii) の行として残す）。7.2 の約束は献呈者の行為を縛るだけで、約束を破って献呈に服させずに譲渡された権利の譲受人は、なお縛られないことがある（損害賠償は献呈者に向く）。語が増える（B3）。

**反例（ドシエ）**: —（待ち）
**前例と法源（採掘・2026-12-04・写しは PR 7536・7538 と既存の rounds）**: 著作権法 63 条の 2（`rounds/2026-11-16-minpo-chosakukenho-e-gov-api-snapshot.txt`）、特許法 99 条（*「通常実施権は、その発生後にその特許権若しくは専用実施権又はその特許権についての専用実施権を取得した者に対しても、その効力を有する。」*・本文 28 が `rounds/2026-11-19-jp-chosakukenho-19-20-30-4-tokkyoho-68-78-94-99-snapshot.txt` で確かめた）、UrhG 33 条 *"Ausschließliche und einfache Nutzungsrechte bleiben gegenüber später eingeräumten Nutzungsrechten wirksam."*、PatG 15 条 3 項、BGB 151 条、CDPA s.90(4)、Patents Act 1977 s.33（登録していない先の取引は、知らずに登録した後の取得者に負ける —— 「知らなかった」が要件）、Code civil 1199 *"Le contrat ne crée d'obligations qu'entre les parties."*、CPI L613-9 *"doivent, pour être opposables aux tiers, être inscrits sur un registre"*（登録の前でも、取得の時に知っていた第三者には対抗できる —— 英 s.33 と同じ型で、ACD の通知は公なので「知っていた」側に寄る）。承認済みの前例: UPL（2015）と MIT は *"to any person obtaining a copy"* —— 「写しを得た者」に向けて許し、「適用の時に全ての者について」と書く承認済みの形は見つかっていない。(a) の 2.4 の文は承認済みの形より一歩先の書き方になる —— 新しさ（B10）の材料にも、説明の負担にもなる。
**測定（機械層・2026-12-04・`measure_clause_overlap.py --compare`・基は 1.6 草案 52 条 3,446 語・guard の欠け 0・そろえ残し 0）**: (a) +49・重複 −1。**割れ**: 2.4 の新しい文（適用の時・全ての者）と既存の文（*Everyone who receives …, holds them*）は、時点と範囲（受け取った者か全ての者か）で食い違って読める（読み B）。7.4 の *anyone Section 2.4 names* も「全ての者」へ広がる（参照の往復）。**閉じる案（機械層）**: 2 文を 1 文に —— *"Everyone holds them directly from the Dedicator from when the Dedicator applies this Dedication, whether or not that person has yet received the Work, anything derived from it, or a Result, or acted, and from whomever that person receives it."*
**採否（合議・議題 87・2026-12-05・5 / 0 / 0）**: **採った** —— 2.4 を *"Everyone holds these licences directly from the Dedicator, whoever supplied the Work, anything derived from it, or a Result, from when the Dedicator applies this Dedication, whether or not that person has yet received any of those things or acted."*、7.2 の末に担保までの約束、7.2(b) の循環の直し、7.4 を列で名指す、8.2(c) に 7.2 の違反。条件（機械層・採掘）: *from whomever* の掛かり・*any of them* の 2 義・7.4 の広がり・8.2(c) の L3 を語で閉じた。

## 19. T196 —— 寄与: 提出だけで献呈者になる 10.4 を、場の通知の明示か寄与者の積極の表示に結ぶ（束 L・3 席が独立に挙げた・T188・T192 と同じ条・2026-12-04・本文 28）

**文（1.6 草案）**: 1.11 *"in each case one that offers the Work with a notice of this Dedication to the public or to those invited to contribute"*、10.4 *"Each person who made and submits a Contribution, … applies this Dedication to it and becomes a Dedicator as to it, unless that person, or the person submitting it, states otherwise when it is submitted."*。

**隙（法の隙の読み 1 回目（統合・2026-12-04・席 1 米英 / 席 2 独仏 / 席 3 日 EU・1.6 草案だけを読ませた・結果は門に渡さない））**: 3 席とも、沈黙による献呈（特許の許諾と人格権の同意を含む）は、見て合意した証拠が無いので成立しないか不意打ちの条項として外れうる、と挙げた —— 米 browsewrap（Specht v Netscape・席 1 H3）、独 BGB 305c 条 1 項・308 条 5 号・305 条 2 項、仏 1119・L131-2・L131-3（席 2 H4）、日 民法 548 条の 2 第 2 項（席 3 M9）。外れると、下流の受け手はその寄与を侵害する（席 2 H4）。寄与者の別段の表示は私信で足り、公にならない（席 1 H3）。

**形**:
- (a) 場の通知に明示を求める: 1.11 の *"a notice of this Dedication"* を *"a notice that states that material submitted for inclusion is dedicated under this Dedication, including its patent licence"* へ —— 寄与者が提出の前に見る場所に、献呈されることと特許の許諾を含むことが書かれている場に限る。
- (b) 寄与者の積極の表示を求める: 10.4 を「この献呈を名指す表示を提出に添えた者」に限る。
- (c) 変えない —— Apache-2.0 §5 と同じ inbound=outbound の足場とする。
- 別段の表示の場所（席 1 H3）: 10.4 の *states otherwise* を *"states otherwise in the Contribution or in a record published with it"* へ（(a)(b)(c) のどれとも組む）。

**本文の推し（合議にかける）**: **(a)** と別段の表示の場所の組。理由: (1) 不意打ちと組み入れの失敗は「見られる場所に書かれていたか」で決まる —— 場の通知に明示があれば、寄与者は提出の前にそれを見る（DCO や CONTRIBUTING の慣行と同じ所）。(2) (b) は寄与者に毎回の表示を求め、寄与を集める採用者（B2）に重い。(3) 別段の表示が公の記録に残れば、受け手は寄与が外れたかを知れる。

**逆側（同じ重さで）**: (a) 受け手に狭い —— 場が ACD の通知だけを掲げ、寄与の明示を書いていなければ、寄与は献呈されない。既に ACD を使う場は CONTRIBUTING を足すことになる（このリポジトリを含む）。合意そのものの欠け（席 1 H3「DCO の署名か click-through が要る」）は語では閉じない法域が残る（(ii) の行）。(c) は Apache の承認の前例に立つが、Apache は献呈（放棄と人格権の同意）を含まない —— 放棄に明確な意思を求める法域で足りるかは、Apache の前例では答えられない。

**反例（ドシエ）**: —（待ち）
**前例と法源（採掘・2026-12-04・写しは PR 7536・7538 と既存の rounds）**: BGB 305c 条・305 条 2 項 *"Allgemeine Geschäftsbedingungen werden nur dann Bestandteil eines Vertrags, wenn der Verwender bei Vertragsschluss"*・308 条 5 号、Code civil 1119 *"n'ont effet à l'égard de l'autre que si elles ont été portées à la connaissance de celle-ci et si elle les a acceptées."*、CPI L131-2・L131-3、民法 548 条の 2 第 2 項。Specht v. Netscape は取れなかった（未確かめ）。承認済みの前例: Apache-2.0 §5 *"Unless You explicitly state otherwise, any Contribution intentionally submitted for inclusion in the Work by You to the Licensor shall be under the terms and conditions of this License"* —— 最も広く使われる形も沈黙の型。ただし宛先は *to the Licensor* で、場の通知ではない。(a) は Apache より寄与者に親切な形になる（逆側: 寄与の量が減る・B2）。
**測定（機械層・2026-12-04・`measure_clause_overlap.py --compare`・基は 1.6 草案 52 条 3,446 語・guard の欠け 0・そろえ残し 0）**: (a) と別段の表示の場所で +23。
**採否（合議・議題 87・2026-12-05・5 / 0 / 0）**: **採った (a) と別段の表示の場所**。条件（統合・ドシエ）: このリポジトリの寄与の場の通知を 1.6 の適用の日に直す手順（CHANGELIST）・ADOPTING に 1 段。

## 20. T197 —— 人格権の同意を、行為の列挙と「意に沿う」の宣言で具体にする（束 L・3 席が独立に挙げた・T191 と同じ条・2026-12-04・本文 28）

**文（1.6 草案）**: 2.6 *"The Dedicator also waives all the Dedicator's Moral Rights in the Work, and consents to every act, by You or by anyone who receives the Work or anything derived from it, from anyone, that would otherwise infringe them."*。

**隙（法の隙の読み 1 回目（統合・2026-12-04・席 1 米英 / 席 2 独仏 / 席 3 日 EU・1.6 草案だけを読ませた・結果は門に渡さない））**: 放棄できない人格権の法域で、残るのは同意だが、知らない者の予見できない行為への包括の同意は、予見できる行為へ縮められるか、撤回できるとされうる（独 UrhG 39 条は具体的に予見できる改変だけ・席 2 H1、日 59 条・民法 90 条・席 3 H2）。死後は遺族が自分の資格で差し止めうる（日 60 条・116 条）—— 60 条ただし書（著作者の意を害しない行為）は効きうるが、本文に意の記録が無い（席 3 M5）。

**形**:
- (a) 2.6 に行為を列挙し、意を宣言する: *"…, including modification, abridgement, translation, combination with other material, use in training a model, and reproduction of parts of the Work within a Result, whether or not the act was foreseen. Every act that this Dedication permits accords with the Dedicator's wishes, during the Dedicator's life and after it."*（語数は測りで）。
- (b) 列挙だけ。
- (c) 変えない。

**本文の推し（合議にかける）**: **(a)**。理由: (1) 具体の行為の列挙は、包括の同意を予見できる行為へ縮める読み（UrhG 39 条・日 59 条）に対して、縮めた後に残る範囲を広くする —— 列挙した行為は予見されていた。(2) 「意に沿う」の宣言は、死後の 60 条ただし書の判断に、著作者自身の意の記録を与える。(3) 完全には閉じない（人格権の核は法の限り）が、閉じない部分を小さくする。

**逆側（同じ重さで）**: (a) 語が増える（B3）。列挙は「列挙の外は同意していない」と読ませうる（*including* で弱まる）。「意に沿う」の宣言は、名誉を害する利用（日 113 条 11 項）には及ばない —— 宣言が濫用への同意と読まれれば、民法 90 条の読みを強めるおそれもある。法の限りの部分（核）は (ii) の行として、2.7 の独立と 9.2 の分離が受けることを法源で確かめる。T191（2.6 の受け手の列に Result）と同じ文なので、採るなら 1 つの語にまとめる。

**反例（ドシエ・2026-12-04）**: **列挙 (b) だけを推す。「意に沿う」の宣言は反例が立つ** —— Result が恋歌を性的な映像に使う、政治の宣伝に使うなど、虚偽でない（6.3 の外の）名誉を害する利用で、宣言は「その利用も著作者の意に沿う」と述べることになる。日 113 条 11 項の名誉・声望を害する利用への事前の包括の宣言として、民法 90 条の読みをむしろ強める。90 条で宣言が倒れるとき 9.2 は宣言だけを切るが、裁判所が 2.6 の同意ごと過大と見る読みも開く（今より悪い）。**代案 (d)**: 宣言を足さず、同意に時を書く —— *"consents, during the Dedicator's life and after it, to every act or omission …"*（+6 前後）。60 条ただし書に「著作者が生前に死後の行為にも同意した」記録を与えつつ、意（wishes）という事実の主張をしない。列挙は「予見されていた」を支えるので残す。

**測り直し（機械層・2026-12-04）**: 宣言を外し時の句にした 2.6 は、長い列挙で **+41**、短い列挙（*modification, translation, combination with other material, and use in training a model, whether foreseen or not*）で **+28**（重複 +1 どちらも・そろえ残し 0）。「同じ節の同じ句」5 件は全部**揃える向き** —— 受け手の列が 2.4・2.3 と同じ並びになり、並びの包含（2.3 ↔ 2.6）が消える。代名詞の候補 3（*after it*・*derived from it*・*infringe them*）はどれも一意。長と短の差 13 語は *abridgement*・*reproduction of parts of the Work within a Result*・*whether or not the act was foreseen* の 3 つ —— 推しは**短い列挙**（Result の中の部分の写しは *use in training a model* と 2.2 の許諾が受け、予見の句は *whether foreseen or not* が保つ）。

**反例を受けた本文の見直し（2026-12-04）**: 推しを **(b) 列挙 + (d) 時の句** に替え、「意に沿う」の宣言は採らない。T191・T171 と 1 つの文に束ねる（機械層の測り: 3 つと宣言を束ねた形は +52・同じ節の同じ句 5 —— 宣言を外すと減る。束ねた最終の文面は測りで）。
**前例と法源（採掘・2026-12-04・写しは PR 7536・7538 と既存の rounds）**: UrhG 39 条 1 項 *"nicht ändern, wenn nichts anderes vereinbart ist"*（予見の限定の語は条文に無い —— 縮める読みは判例と学説の側）、著作権法 59 条（一身専属・譲渡できない —— 放棄の無効の語は条文に無い）・60 条・113 条 11 項 *「著作者の名誉又は声望を害する方法によりその著作物を利用する行為は、その著作者人格権を侵害する行為とみなす。」*・116 条（遺族の自分の資格と遺言による指定）。
**測定（機械層・2026-12-04・`measure_clause_overlap.py --compare`・基は 1.6 草案 52 条 3,446 語・guard の欠け 0・そろえ残し 0）**: 2.6 に T197 (a)（宣言を含む）・T191 (a)・T171 (a) を 1 文で当てて +52・重複 +1・同じ節の同じ句 5（受け手の列を 2.4 と共有 —— 揃える向き）。見直しの形（宣言を外し時の句）は測り直す。
**採否（合議・議題 86・2026-12-05）**: **(b) 短い列挙 + (d) 時の句を採った**（T191・T171 と 1 文・+29 語）。時の句はドシエの語 *at any time, including after the Dedicator's death* —— *during the Dedicator's life* は法人の献呈者に立たない。条件（統合）: 列挙は *including* のまま、人格権の核は台帳の「残る（語で閉じない）」へ。

## 21. T198 —— 「All rights reserved」の定型の表示が 10.2 の narrower notice と主張される（束 L・席 3 H1・2026-12-04・本文 28）

**文（1.6 草案）**: 10.2 *"It does not apply this Dedication to material that a narrower notice placed by the Dedicator puts under other terms. A notice that is only a Reservation puts nothing under other terms."*。

**隙（法の隙の読み 1 回目（統合・2026-12-04・席 1 米英 / 席 2 独仏 / 席 3 日 EU・1.6 草案だけを読ませた・結果は門に渡さない）・席 3 H1）**: 「Copyright (C) X Corp. All rights reserved.」の定型の表示（日本の会社のコードで日常）を、その file を他の条件に置く narrower notice と主張できる —— その file は献呈されていないことになる。本文は TDM の Reservation だけを「何も他の条件に置かない」とし、権利の留保の定型の文一般を扱わない。

**形**:
- (a) 10.2 に 1 文: *"A copyright notice, or a statement that rights are reserved, that names no other licence or terms puts nothing under other terms."*（語数は測りで）。
- (b) 変えない —— 逐条に「定型の表示は narrower notice でない」と書く。

**本文の推し（合議にかける）**: **(a)**。理由: (1) 定型の表示はどのコードにもあり、主張の足場を本文の語で消せる。(2) 他の条件に置きたい献呈者は、他のライセンスや条件を名指せばよい —— 意図した除外は残る。(3) Reservation の文と同じ形で並ぶ。

**逆側（同じ重さで）**: (a) 本当に除外したい献呈者が「All rights reserved」だけを書いた場合、その意図は効かない（受け手に広い・献呈者に重い）。語が増える（B3）。

**反例（ドシエ）**: —（待ち）
**前例（採掘・2026-12-04）**: **有利な前例が在る** —— Unicode License v3 の審査で、提出者の Smith 氏 2023-08-23 の理由の 3 *"The "All rights reserved" statement has been removed, as it is no longer required under Berne and is also misleading given the permissive nature of the license."*（`rounds/2017-11-license-review-unicode-data-files-observed-1of3.txt`・写しでは引用符が ? に化けている）。同じ文は 2023-11-12 の委員会の通（その時の委員長 Chestek 氏）にも在る。Perens 氏 2024-01-29（SADL）*"Although "All Rights Reserved" was necessary once, all rights are now reserved automatically the moment pen is set to paper"*。承認された版で、決める側の通った理由が「許容型と並ぶと誤解を招く」。逆側: Unicode は文を消したのであって、残っている表示の効果を本文で決めた例ではない。
**測定（機械層・2026-12-04・`measure_clause_overlap.py --compare`・基は 1.6 草案 52 条 3,446 語・guard の欠け 0・そろえ残し 0）**: (a) +22。
**採否（合議・議題 87・2026-12-05・5 / 0 / 0）**: **採った** —— *that the Dedicator placed* を入れた形（ドシエ）。10.2 の Reservation の文に続けた。

## 22. T199 —— 職務上の作品: 権限ある者による適用を、権利を持つ者の適用とする規則が 1.3 に無い（束 L・席 3 H5・2026-12-04・本文 28）

**文（1.6 草案）**: 1.3 *""Dedicator" means each person who applies this Dedication to the Work."*、10.4 は寄与について *"each person on whose authority, the submitter's own included, it is submitted"* を名指す。

**隙（法の隙の読み 1 回目（統合・2026-12-04・席 1 米英 / 席 2 独仏 / 席 3 日 EU・1.6 草案だけを読ませた・結果は門に渡さない）・席 3 H5）**: 職務上のプログラム（日 著作権法 15 条 2 項）は使用者が著作者で、著作権と人格権の両方を持つ（EU のデータベースの投資した者も同じ）。通知を置いた従業員は何も持たず、1.3 は従業員の適用の失敗を切り離す。寄与には「授権した者」の規則が 10.4 に在るが、**本体の Work の適用を使用者に帰す同じ規則が無い** —— 使用者が訴えれば、受け手は Work の全部を失う。jurisdictions の §1.4・§1.9 の段（職務上の著作物）が同じ点を読んでいた。

**形**:
- (a) 1.3 に *"A person applies this Dedication when it is applied by that person or with that person's authority."*（語数は測りで）。
- (b) 変えない —— 権限の帰属は代理の法に任せる。

**本文の推し（合議にかける）**: **(a)**。理由: (1) 10.4 と本体の適用の規則が揃う（同じ授権の線）。(2) 授権が在ったかは事実の問いのまま残るが、授権が在れば使用者が献呈者になることを本文が言う —— 表見代理（日 民法 109 条）の読みも支える（10.1 の名指し〔T201〕と組むと強い）。

**逆側（同じ重さで）**: (a) 授権の有無は事実で、受け手からは見えない —— 授権の無い従業員の適用は、なお使用者を縛らない。使用者に重い（授権した適用から抜けられない）が、それは寄与の 10.4 と同じ重さ。

**反例（ドシエ）**: —（待ち）
**前例と法源（採掘・2026-12-04・写しは PR 7536・7538 と既存の rounds）**: 著作権法 15 条 2 項（jurisdictions の写し）、民法 109 条（1 項の本文とただし書・PR 7538）。
**測定（機械層・2026-12-04・`measure_clause_overlap.py --compare`・基は 1.6 草案 52 条 3,446 語・guard の欠け 0・そろえ残し 0）**: (a) +17（1.3 の第 1 文の後）。
**採否（合議・議題 87・2026-12-05・5 / 0 / 0）**: **採った** —— 1.3 の第 2 文。逆側（一般の方針と授権・表見代理）は一覧の 1.6-15 と UNIQUE-READING §19.5。

## 23. T200 —— 特許の許諾の逃げ道: 1.7 の *at the time in question*・共有・譲渡の後の請求項（束 L・席 1 H2・席 3 M8・台帳 LH-28・T187 と同じ条・2026-12-04・本文 28）

**文（1.6 草案）**: 1.7 *""Patent Claims" means claims of patents that the Dedicator owns or controls, now or at any later time. The Dedicator controls a claim if, and only if, at the time in question, the Dedicator has the right to license it as Sections 2.3 and 2.4 state without breaching an obligation to, or incurring a payment to, another person."*。

**隙（法の隙の読み 1 回目（統合・2026-12-04・席 1 米英 / 席 2 独仏 / 席 3 日 EU・1.6 草案だけを読ませた・結果は門に渡さない）・台帳 LH-28）**: (1) *at the time in question* を利用者の行為の時と読むと、献呈者が先に関係会社へ譲渡する、親の IP 会社に持たせる、再許諾に料金のかかる licence-in にする、で Patent Claim の外へ逃げられる（席 1 H2）。逆に、献呈者が受けていた許諾が後で終われば請求項が Patent Claim でなくなり、2.4 の *perpetual* と 4.1 にぶつかる（LH-28）。(2) 共有の特許は、他の共有者の同意なしに許諾できない（日 特許法 73 条 3 項）ので「支配しない」、*own* するかも曖昧 —— 共有者の献呈者が単独で訴えうる（席 3 M8）。

**形**:
- (a) 1.7 に *"A claim that is a Patent Claim at any time after the Dedicator applies this Dedication remains one."* と、*owns or controls* を *owns or controls, solely or jointly,* へ（語数は測りで）。
- (b) 関係会社まで広げる: *"including claims owned or controlled by any person that controls, is controlled by, or is under common control with the Dedicator"*。
- (c) 変えない。

**本文の推し（合議にかける）**: **(a)**、(b) は採らない向きで並べる。理由: (1) 「一度 Patent Claim になったら残る」は、時点の割れ（逃げる向きと、終わる向き）の両方を 1 文で閉じる —— 2.4 の *perpetual* と揃う。(2) 共有の明示は、共有者の献呈者が単独で訴える場面を閉じる（自分の持分の範囲で）。(3) (b) の関係会社は Apache-2.0・MPL-2.0 の *licensable* の線を越える（T187 の逆側と同じ —— 承認済みの線に揃える）。

**逆側（同じ重さで）**: (a) 献呈者に重い —— 後で失った支配の請求項も残り、その請求項の新しい持ち主とどう並ぶかは 7.2(b)（T195）と組んで読む。共有の持分だけの許諾は、他の共有者を縛らない（共有の法の限り）。(b) を採らないので、関係会社を通した逃げ道（席 1 H2 の 1 つ目）は残る —— Apache・MPL と同じ穴。6.1 が法による許諾・禁反言・消尽まで閉じる読み（席 1 H2）は T176（6.1・束 2 の残り）で受ける。

**反例（ドシエ）**: —（待ち）
**前例と法源（採掘・2026-12-04・写しは PR 7536・7538 と既存の rounds）**: 特許法 73 条 3 項 *「特許権が共有に係るときは、各共有者は、他の共有者の同意を得なければ、その特許権について専用実施権を設定し、又は他人に通常実施権を許諾することができない。」*（PR 7538）。
**測定（機械層・2026-12-04・`measure_clause_overlap.py --compare`・基は 1.6 草案 52 条 3,446 語・guard の欠け 0・そろえ残し 0）**: (a) +21。
**採否（合議）**: —（T215 へ寄せた（2026-12-05）—— ドシエの反例（「一度 Patent Claim なら残る」は control の請求項で言い過ぎ・*solely or jointly* は E91 と衝突）を受け、errata E91 と 1 つの試作にした。2 冊目の §40）

## 24. T201 —— 通知に献呈者の名と日付を入れ、通知を献呈者の署名として採る（束 L・席 1 H4・席 3 H4・2026-12-04・本文 28）

**文（1.6 草案）**: 10.1 の通知の例 *"This work is released under the Autonomous Commons Dedication 1.6 (ACD-1.6). …"* —— 誰が・いつ献呈したかを言わない。

**隙（法の隙の読み 1 回目（統合・2026-12-04・席 1 米英 / 席 2 独仏 / 席 3 日 EU・1.6 草案だけを読ませた・結果は門に渡さない））**: 署名の無い非排他的許諾は後の矛盾する譲渡に勝たない（米 17 U.S.C. 205 条 (e)）。英 CDPA s.87(2) の人格権の放棄は署名した書面を要する（席 1 H4）。書面によらない贈与は撤回できる（日 民法 550 条・席 3 H4）—— 通知の型が献呈者を名指さないので、誰の贈与の意思も示さない。

**形**:
- (a) 10.1 の例を *"[Name] released this work on [date] under the Autonomous Commons Dedication 1.6 (ACD-1.6). …"* へ、10.1 に *"A Dedicator who places a notice adopts it as the Dedicator's signature, so far as the law permits."*（語数は測りで）。
- (b) 例だけ（名と日付は任意の型）。
- (c) 変えない。

**本文の推し（合議にかける）**: **(a)**。理由: (1) 電子の署名は「署名の意図で採った記号」で足りる法がある（米 E-SIGN）—— 採る文を本文が持てば、通知が署名した書面として読まれる足場になる。(2) 名と日付は 550 条の「書面」の読みを支え、T199（授権）の表見代理の読みも支える。

**逆側（同じ重さで）**: (a) 名を入れたくない献呈者（匿名・仮名）がいる —— 例は型であって要件にしない（要件にすれば匿名の献呈を外す）。署名と読まれるかは法域の方式の法で決まり、550 条は電磁的記録の同視を持たない（席 3 H4）—— 閉じない所は (ii) の行。語が増える（B3）。

**反例（ドシエ）**: —（待ち）
**前例と法源（採掘・2026-12-04・写しは PR 7536・7538 と既存の rounds）**: 17 U.S.C. 205 条 (e)、E-SIGN 15 U.S.C. 7006(5) *"an electronic sound, symbol, or process, attached to or logically associated with a contract or other record"* … *"and executed or adopted by a person with the intent to sign the record."* と 7001(a)(1) *"may not be denied legal effect, validity, or enforceability solely because it is in electronic form"*、CDPA s.87(2)、民法 550 条。承認済みの前例: UPL・MIT・ECL 1.0 は通知の雛形に *"Copyright (c) <year> <copyright holders>"* を置く —— 許諾者の名と年が通知の一部になる形は承認済みに多く、(a) はこの型に揃う。
**測定（機械層・2026-12-04・`measure_clause_overlap.py --compare`・基は 1.6 草案 52 条 3,446 語・guard の欠け 0・そろえ残し 0）**: (a) +20（例の [Name] と [date]・署名の文は 10.1 の末）。未定義の大文字 0 → 1 は例の *[Name]*（雛形の穴）。
**採否（合議・議題 87・2026-12-05・5 / 0 / 0）**: **採った** —— 例は *[Name or pseudonym]*（ドシエ）、署名の文は例の外の 10.2 の第 2 文（機械層）。*so far as* は「いまの状態」の語と読まれる（468r）ので *to the extent the law permits* にした。*adopts* は E-SIGN 7006 条 (5) の *adopted* に揃う（採掘）。

## 25. T202 —— 6.5 の「6 は他の条が与えるものを減らさない」と、他の条を限る 6.1・6.4 のどちらが例外か（束 L・台帳 LH-26・HIGH・L1・2026-12-04・本文 28）

**文（1.6 草案）**: 6.5 *"Section 6 imposes no condition upon You, and, except as Section 6.3 states, nothing in it reduces what any other Section gives."*、6.1 *"This Dedication gives nothing by implication beyond what its words give."*、6.4 *"This Dedication grants no permission under the law of data protection or under a right of privacy, publicity, or personality."*。

**隙（ドシエ・台帳 LH-26）**: 2.2 の *for any purpose whatsoever* から黙示の特許の許諾を言う受け手は、「6.5 で 6.1 は 2.2 を減らせない、9.1 で最も広く読む」と論じうる。6.4 も同じ（データ保護の許しを 2.2 から言う受け手）。6.5 の例外は 6.3 だけを名指し、6.1・6.4 がどちらの例外かを語で決めていない。

**形**:
- (a) 6.5 を *"except as Sections 6.1, 6.3, and 6.4 state"* へ（+4 語前後・測りで）。
- (b) 6.5 を *"Section 6 imposes no condition upon You. Sections 6.1, 6.3, and 6.4 state limits of what the other Sections give; nothing else in Section 6 reduces it."* へ。
- (d) 6.5 の後半を *"and, except as Section 6.3 states, takes away nothing that another Section expressly gives"* へ（0 語・本文 28 が機械層の数を受けて足した）—— 6.1 は語の外（黙示）を与えないと言い、6.2・6.4 は他の条が明示に与えていないもの（商標・データ保護の許し）を言うので、どれも「明示に与えたものを取り去る」に当たらず、6.5 と食い違わない。
- (c) 変えない —— 6.1・6.4 は「減らす」のでなく、与えられていないものを言う、と逐条で書く。

**機械層の数（PR 7535・`scan_draft_integrity.py`・2026-12-04）**: 6.5 の範囲（Section 6）の中に、制限の文が 9 つ在る（6.1 の 2 文・6.2 の 2 文・6.3 の 2 文・6.4 の 3 文）—— (a) で名指す 6.1・6.4 だけでは足りず、6.2 の *grants no right in a trademark* も同じ型。

**本文の推し（合議にかける）**: **(d)**（数を受けて (a) から替えた）。理由: (1) 9 つの制限の文はどれも、他の条が明示に与えていないもの（黙示・商標・データ保護の許し）か、6.3 の除外 —— 「明示に与えたものを取り去らない」と言えば、名指しの列を作らずに全部と揃う。(2) 0 語。(3) 6.3 だけが明示に与えたもの（2.5(c)・2.5(d)・2.6）の届く範囲を狭めるので、例外は 6.3 のまま正しい。(a) の理由として前に書いたもの: (1) 自己矛盾の対を語で決める最小の直し。(2) 6.1・6.4 の働き（語の外を与えない・データ保護の許しを与えない）を 6.5 が覆さないことが本文から 1 つに決まる。

**逆側（同じ重さで）**: (d) *expressly* は、2.2 の *for any purpose whatsoever* から黙示の特許の許諾を言う受け手に「2.2 は特許も明示に与えている」と論じる足場を残す —— 6.1 が「語の外を与えない」と言い、2.3 が特許を別に与えるので、2.2 の語に特許は入らない（Covered Rights の定義 1.6 は特許を含まない）。(a) 6.5 の例外が 3 つになり、「6 は条件を課さない」の宣言が薄く見える —— ただし条件を課さない宣言（第 1 句）は変わらない。(c) は「減らす」と「与えない」の区別に頼り、9.1 の最も広い読みの規則とぶつかる読みを残す。T176（6.1 の黙示の排除そのものを残すか・束 2 の残り）と組む —— T176 で 6.1 を変えれば、この行も合わせて直す。

**反例（ドシエ・2026-12-04）**: (d) は 2.2 から特許の足場にならない（本文の読みどおり）—— 2.2 が明示に与えるのは Covered Rights の許諾で、1.6 が特許を除くので *for any purpose whatsoever* はその行使の目的にしか掛からない。特許を言うには黙示が要り、黙示は「明示に与えたもの」に入らない。**残る点**: *expressly* と 9.1（*the widest permission … that its words allow*）—— 9.1 が広く読ませたものは「明示に与えた」か、の割れが立つ。直すなら *expressly* を *by its words* に（6.1 の *beyond what its words give* と同じ語）。採れば台帳 LH-26（HIGH）を閉じる。

**反例を受けた本文の見直し（2026-12-04）**: (d) の語を *"and, except as Section 6.3 states, takes away nothing that another Section gives by its words"* へ（6.1 と同じ語に揃える・語数は測りで）。推しは (d) のまま。**測り直し（機械層）**: (d′) **+1**・重複 0。scan_draft_integrity の (H) が 9 → 0 になるのは道具の型（*nothing in it reduces*）に当たらなくなったためで、語で閉じた理由は別 —— *gives by its words* が 6.1 の *nothing by implication beyond what its words give* と同じ尺度になり、6.1 は語が与えないものを奪うのではないので 6.5 と食い違わない（道具の (H) は *takes away nothing* の形も拾うよう機械層が直す）。
**前例（採掘・2026-12-04）**: 本文の中の関係の問いで、決める側の前例の型は「内部の矛盾」（Berkus 氏 2020-03-27 *"clauses (3) and (4) directly contradict each other"* ほか・採掘が readings-8 に置く予定）だけ。個別の前例は 0。
**測定（機械層・2026-12-04・`measure_clause_overlap.py --compare`・基は 1.6 草案 52 条 3,446 語・guard の欠け 0・そろえ残し 0）**: (d) **−1**（0 語の見込みと違う: 旧 9 語・新 8 語）。保全の範囲の中の制限の文 9 → 0。
**採否（合議・議題 86・2026-12-05）**: **(d′) を採った**（*gives by its words*・+1 語）。台帳 LH-26 を閉じる。

## 26. T203 —— 7.2(b) が、Covered Right でない人格の権利の後の排他的ライセンシーを縛らない（束 L・台帳 LH-27・HIGH・L1・T187 と同じ束・2026-12-04・本文 28）

**文（1.6 草案）**: 7.2(b) は *"a Covered Right, or a Patent Claim that Section 2.3 reaches"* の後の譲受人・排他的ライセンシーを縛る。2.5(d) は人格・パブリシティの請求も約束の内に入れる。

**隙（ドシエ・台帳 LH-27）**: 声の dataset の献呈者が、後でパブリシティの権利を事務所に排他的に許諾した場面 —— その権利は Covered Right でも Patent Claim でもない（1.6 の外）ので 7.2(b) は事務所を縛らず、事務所は受け手を訴えうる。2.5(d)・7.4 は受け手を、6.1 は事務所を支える読みが両側に立つ。

**形**:
- (a) 7.2(b) の列に *"or a right on which a claim that Section 2.5(d) reaches rests"* を加える（語数は測りで）。
- (b) 7.2 に (e) として「2.5(d) の約束の届く権利を後で譲り受け・排他的に許諾を受けた者」を立てる。
- (c) 変えない —— 6.4 と 6.1 で、人格の権利は献呈の外と書いた線を保つ。

**本文の推し（合議にかける）**: **(a)**、(c) を並べる。理由: (1) 2.5(d) で献呈者が主張しないと約束した請求を、献呈者が後で第三者に排他的に許して主張させる回り込みを閉じる —— T187 の関係会社の回り込みと同じ型。(2) 献呈者自身の約束の届く範囲を超えない（2.5(d) の届く請求の源の権利だけ）。

**逆側（同じ重さで）**: (a) 人格・パブリシティの権利の後の持ち主を縛るのは、6.1 の「他人の権利に影響しない」の例外を 7.2 に増やす —— 人格の権利を譲れない法域では譲受人が生じず、許諾を受けた者だけが当たる。人格の権利を献呈の外に置いた線（6.4）を薄めて読ませうる（mission creep・B8）。(c) は回り込みを残す。T187 の採否（(iii′) か (i)）と合わせて決める。

**反例（ドシエ）**: —（待ち）
**前例（採掘・2026-12-04）**: T202 と同じ —— 「内部の矛盾」の型だけで、個別の前例は 0。
**測定（機械層・2026-12-04・`measure_clause_overlap.py --compare`・基は 1.6 草案 52 条 3,446 語・guard の欠け 0・そろえ残し 0）**: (a) +11。
**採否（合議・議題 87・2026-12-05・5 / 0 / 0）**: **採った** —— 2.5(d) の請求は「譲渡・許諾の時に届いていた」で決める（T195 の 7.2(b) と同じ循環・機械層）。

## 27. T204 —— 語形の揺れ: 同じことを違う語で言う所（束 L の L2・機械層の数 PR 7535 の (F)(G)・2026-12-04・本文 28）

**文と数（機械層・`scan_draft_integrity.py`）**: (F) 語形の揺れ —— 法の許す限り: 2.7・7.2 *"to the fullest extent the law permits"* / 7.4 *"so far as the law permits"*。撤回不能: 2.1・7.1 *irrevocably* / 2.4 *irrevocable*。名前: 5.4 *a name* / 6.2 *personal name* / 10.5 *a name* / 10.6 *the name*。寄与: *submitter*（10.4 だけ）。(G) 定義語の小文字 7 —— *work*（2.2 *derivative and collective works*・2.6 *no other work of the Dedicator*・6.3 *associated with a work*・10.1 の通知の例の 3 か所）、*reservation*（1.10 *a reservation under Article 4(3)*）。未定義の大文字・参照の宙づり・名詞の無い参照は 0。

**本文の読み（1 つずつ）**:
- 7.4 *so far as the law permits* と 2.7・7.2 *to the fullest extent the law permits* —— 同じ限りを違う語で言うと、違う限りと読ませる（7.4 の受益者の権利は「最も広く」でないと論じうる）。**揃える**。
- *irrevocably* と *irrevocable* —— 副詞と形容詞で、同じ語の別の品詞。揃える要は無い。
- 名前の 4 つ —— 5.4 と 6.2 は人や商標の名、10.5 と 10.6 はこの献呈の名（*the name* は 10.5 の *a name* を受ける）。指す物が違うので、揃えると誤りになる。逐条に 2 つの群を書く。
- *submitter* —— 10.4 の中で *the person submitting it* と同じ人を指す。1 か所だけなので、*the person submitting it* に揃える案と、変えない案が並ぶ（語数は測りで）。
- 小文字の *work* —— 2.2 と 6.3 と 2.6 は一般の「著作物」で、定義語の Work（献呈の対象）と違う物を指す（2.6 は「Dedicator の他の作品」で、定義語では言えない）。10.1 の例は通知の文で、本文の定義語の外。揃えない。逐条に「小文字の work は一般の語」と 1 行。
- 小文字の *reservation*（1.10）—— DSM 指令 4 条 3 項の法の上の留保（法の語）で、定義語の Reservation（それを含む広い語）と違う物を指す。揃えない。

**形**:
- (a) 7.4 の *so far as the law permits* を *to the fullest extent the law permits* へ（+3 語）。
- (b) 10.4 の *submitter's own* を *the submitting person's own* へ（語数は測りで）。
- (c) 変えない（逐条に上の読みを書く）。

**本文の推し（合議にかける）**: **(a)**、(b) は (c) と並べる。理由: (1) 7.4 だけが違う語で同じ限りを言い、違う限りと読ませる攻め口を作る —— 揃えれば 1 つに決まる。(2) ほかの揺れは指す物が違うか品詞の違いで、揃えると誤りか冗長になる —— 逐条で読みを 1 つに書く。

**逆側（同じ重さで）**: (a) +3 語（B3）。「最も広く」の語が 3 か所になり、7.4 の受益者の権利を法が狭く認める法域（第三者のための契約を要する法域）で、言い切りが強く見える —— ただし「法の許す限り」の限りは同じ。(c) は 7.4 の割れを残す。

**反例（ドシエ）**: —（待ち）
**測定（機械層・2026-12-04・`measure_clause_overlap.py --compare`・基は 1.6 草案 52 条 3,446 語・guard の欠け 0・そろえ残し 0）**: (a) **+1**（*so far as* 4 語 → *to the fullest extent* 5 語・+3 ではない）・同じ節の同じ句 3（7.2 と揃う向き）。
**採否（合議）**: —（待ち）
