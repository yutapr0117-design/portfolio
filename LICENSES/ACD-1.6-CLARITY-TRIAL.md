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

**本文の推し（合議にかける）**: **(iii)**。理由: (1) 献呈の向き（受け手を守る・1.5 の 7.1「渡した写しについて後から狭めない」）と揃う。(2) 公有化の献呈の前例（CC0）が明示した形で、審査者が見たことのある設計。(3) E96 の害の 1 つ目（読みの割れ）を本文で閉じる。(4) 害の 2 つ目（採用者の驚き）は手引きが先に知らせる —— (iii) は手引きの言うことを本文で裏づける。

**逆側（同じ重さで）**: (a) 明示は、採用者が既に生じた請求を手放すことを本文で確定させる。手放したくない採用者の道（適用の前に請求を処理する）が効くかは確かめていない（1.5 §23 の (3) の留保）。(b) CC0 の括弧は *claims and causes of action* に掛かり、2.1 第 3 文は *compensation … royalty* の権利に掛かる —— 語の対象が違う。(iii) の句は「補償の権利」の時点だけを言い、Covered Rights の外の請求（2.5(d) の *known or unknown*）は別のまま。(c) +10 語（B3）。(d) 法の層 —— 既に生じた損害賠償の請求を一方的な放棄で手放せるかは法域が決め、語を足しても残る（jurisdictions・法律家への問いへ）。(e) 1.4 と 1.5 は同じ形なので、変えれば 1.6 の変更の一覧に 1 項が要る（向き: 受け手に広い・採用者はより多くを手放す）。

**反例（ドシエ）**: —（待ち）
**外向きの冊への当て（ドシエ）**: —（待ち。ADOPTING の「What you cannot get back」・FAQ A13 が (iii) と同じことを言っているか）
**測定（機械層）**: —（待ち）
**採否（合議）**: —（待ち）

## 2. T175 —— 2.3(a) の組み合わせの「提出先の素材」がどの時点のものか（errata E99・門の差 G2・束 1・2026-12-04・本文 28）

**文（凍結した 1.5 と 1.6 草案の出発点で同じ）**: 2.3(a) *"as to the Work or anything derived from it, where the infringement is caused by subject matter in the Work, including, where the Work is a Contribution, by its combination with the material it was submitted for inclusion in"*。寄与については、10.4 で寄与を作った人と提出を授権した人（提出者を含む）の全員が Dedicator になり、1.3 第 2 文でその人の Work は寄与そのものになる。

**欠陥（門の 2 席・E99）**: 組み合わせの相手 *"the material it was submitted for inclusion in"* が、提出の時の素材か、その後に育った素材か、を言わない。後者に読めば、寄与者（と授権した雇用主）の特許の許諾は、提出の後に他人が足した部分との組み合わせにも届き、寄与者は提出の時に見積もれない範囲を与える。9.1（語が許す限り You に最も広い読み）で読めば後者になりうる。1.5 の変更の一覧（項 5）は組み合わせに届くことを書くが、時点も、寄与者と授権した者がより多く与えることも書かない —— 門の読み手 2 体がどちらもそれを挙げた（E99）。

**形**:
- (i) 提出の時に限る: *"… by its combination with the material it was submitted for inclusion in, as that material stood when the Contribution was submitted"*（+9 語）—— 寄与者が提出の時に見積もれる範囲に閉じる。1.4 §8.1（組み合わせを持たない）より広く、9.1 で読んだ 1.5 より狭い。
- (ii) 変えない —— 9.1 で読めば後に育った素材までが組み合わせの相手になりうる。受け手に最も広いが、読みは割れたまま。変更の一覧（項 5）に、寄与者と授権した者がより多く与えることと、時点が開いていることを書く（一覧の直し L）。
- (iii) 後に育った素材を含むと明示する: *"…, as that material stood then or stands later"*（+9 語）—— 読みの割れを閉じるが、寄与者と雇用主の費用を本文で確定させる。

**材料（採掘 §1.524）**: Apache-2.0 §3 *"by combination of their Contribution(s) with the Work to which such Contribution(s) was submitted"*（時点の語は無いが、*was submitted* の Work と読まれる）。BSD-2-Clause-Patent の *"at the time the copyrighted material was added"*。Chestek 氏 2025-02-14（個人の立場）*"temporally limited to only what was granted at the time of the contribution"*。

**本文の推し（合議にかける）**: **(i)**。理由: (1) 門の 2 席が挙げた費用（寄与者と雇用主の驚き）に本文で答え、E95 の直し（組み合わせで初めて侵害する寄与者の請求項に届く）は保つ。(2) 承認済みの 2 つのライセンス（Apache-2.0・BSD+Patent）と同じ時点で、審査者が見たことのある線。(3) 雇用主が寄与を授権する判断（10.4）を、提出の時に見える範囲で下せる —— 採用の障害を減らす。

**逆側（同じ重さで）**: (a) 受け手に狭い —— 提出の後に足した部分と組み合わさって初めて侵害する寄与者の請求項は、許諾に届かない（Apache-2.0 にも同じ隙間がある）。9.1 で読んだ 1.5 からは受け手の側へ狭める変更なので、変更の一覧に「Narrower for recipients than ACD-1.5 read under Section 9.1; wider than ACD-1.4」と向きを書く。(b) 時点の事実（提出の時に素材がどうだったか）を示す負担が生まれる。repository の履歴があれば示せるが、forum への提出では難しいことがある。(c) 時点の軸が 2 つになる —— 組み合わせの相手は提出の時に固定し、請求項は 1.7 の *now or at any later time* のまま（後に取得した請求項も、提出の時の組み合わせには届く）。2 つを取り違えた読みを防ぐ説明が逐条に要る。(d) +9 語（B3）。(e) 2.3(a) 第 1 肢の *anything derived from it* との関係 —— 派生物を後に他の素材と組み合わせた場合は (a) の組み合わせの肢ではなく、派生物の中の *subject matter in the Work* の肢で読む。(i) はこれを変えない。

**反例（ドシエ）**: —（待ち）
**外向きの冊への当て（ドシエ）**: —（待ち。ADOPTING・FAQ・REVIEWERS が組み合わせの範囲をどう言うか）
**測定（機械層）**: —（待ち）
**採否（合議）**: —（待ち）

## 3. T185 —— 7.2(b) が後の排他的ライセンシーを縛る範囲（errata E103・門の差 G9・束 1・2026-12-04・本文 28）

**文（凍結した 1.5 と 1.6 草案の出発点で同じ）**: 7.2 *"This Dedication binds, to the fullest extent the law permits: … (b) any person to whom a Covered Right, or a Patent Claim that Section 2.3 reaches, is later transferred or exclusively licensed;"*。1.4 §2.8 は *"any person to whom a Covered Right, or a patent claim that Section 8 reaches, is transferred"* で、排他的ライセンシーを名指さない。

**欠陥（門の席 B・E103）**: 1.5 は排他的ライセンシーを新たに縛る（受け手に広い・後のライセンシーに狭い）が、変更の一覧（項 23）は *"Read as the same in effect"* と書いた。縛る相手には、他者に対して権利を行使できない排他的ライセンシーも入り、その者には何の守りも生まずに 5.1 ほかの約束だけが掛かる —— 席 B の「適用していない者を縛る」の広さ。

**形**:
- (a) 他者に行使できる者に限る: *"… is later transferred, or exclusively licensed if the licensee is entitled to enforce it against others;"*（+10 語）—— 受け手を訴えうる者だけを縛る。*entitled* は契約で与えた権利と、法が与える訴える資格（例: 著作権の排他的権利の持ち主）の両方を拾う（採掘の 1.526 節の続き・OWFa 3.1.3 の *"has been given the right to enforce"* は契約の語に読めるので採らない）。
- (b) 1.4 の形に戻す（*exclusively licensed* を外す・−2 語）—— 排他的ライセンシーを縛らない。
- (c) 変えない —— 一覧の項 23 だけを直す（*Wider for recipients; narrower for a later exclusive licensee, who is now bound, Section 5.1 included*・一覧の直し L）。

**材料（採掘 §1.526）**: OWFa 3.1.3（Rosen 氏 2013-08-18 が引いた）。Rosen 氏 2000-08-31（OpenSales）*"only the legal or beneficial owner of an exclusive right under a c[opyright] …"* の当事者適格の線。Smith 氏 2020-01-01（Mulan PSL・*"doesn't limit what sort of … 'patent licensee'"*・向きは防御的停止の引き金で違う）。

**本文の推し（合議にかける）**: **(a)**。理由: (1) 7.2(b) が排他的ライセンシーを縛る目的は、Dedicator が排他的な許諾を出して受け手を訴えさせる回り道を塞ぐことで、それに要るのは行使できる者だけ。(2) 行使できない排他的ライセンシーには守りを生まない約束（5.1 ほか）だけが掛かる広さを外し、席 B の指摘に本文で答える。(3) 受け手の守りは減らない —— 行使できない者は受け手を訴えられない。

**逆側（同じ重さで）**: (a) 行使できるかは法域の当事者適格の法が決めるので、縛られるかが国で割れ、ライセンシー自身にも受け手にも判定の負担が生まれる（9.1 の広い読みは事実の判定を助けない）。(b) 単独では訴えられず、権利者と共同でなら訴えられる排他的ライセンシー（米国の特許の実務の型）は、*entitled to enforce* に入るかが割れる —— ただし共同の原告になる権利者は Dedicator で、2.5 の *authorise or assist* で加われないので、受け手への害は生じにくい（この読みは確かめていない）。(c) +10 語（B3）。(d) (b) の形（1.4 に戻す）より受け手に広く、(c)（1.5 のまま）より後のライセンシーに軽い —— 一覧の項に両方の向きを書く。(e) 7.2 の頭の *to the fullest extent the law permits* が、そもそも後の排他的ライセンシーを縛れるかを法に委ねている（先の非排他的な許諾が後の譲受や排他的な許諾に優先するかは、法域の法が決める。条文はここで引かず、確かめてもいない）—— (a) はこの限りを変えない。

**反例（ドシエ）**: —（待ち）
**外向きの冊への当て（ドシエ）**: —（待ち。FAQ・ADOPTING が「誰が縛られるか」をどう言うか）
**測定（機械層）**: —（待ち）
**採否（合議）**: —（待ち。E91（既に独占許諾した請求項も *owns* の側に残る）を同じ時に当てる —— 全数の表の E91 の行）
