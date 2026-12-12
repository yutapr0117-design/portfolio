---
file: LICENSES/ACD-1.6-SECOND-CLARITY-TRIAL.md
audience: 次のセッションの実装者（一次読者）/ 監査人
last-updated: 2026-12-04
canonical-ref: LICENSES/ACD-1.6-CLARITY-TRIAL.md (§1〜§27・規則はそちらに従う) / LICENSES/ACD-1.6-DRAFT.txt (試作の対象・この file は草案を上書きしない) / LICENSES/ACD-1.6-CHANGELIST.md (採否の記録先・取り込む項目の全数の表・合議の記録)
---

# ACD-1.6 草案の試作（2 冊目）—— §28 から

`ACD-1.6-CLARITY-TRIAL.md` が束 L（議題 81・2026-12-04 のオーナーの依頼「法的な隙や矛盾を「５人」で無くしてください」）の試作で 800 行を越えるので、節の単位で分けた（1.4 の SECOND / THIRD と同じ型）。節番号は続き番号で、規則（草案を上書きしない・議題 70 の進め方・議題 81 の閉じたの基準）は 1 冊目の冒頭に従う。この冊にも 1,000 行の手前（Check 365）が来たら、3 冊目へ分ける。

## 28. T205 —— 5.5(b) は *terms or measures* を外すのに、5.6 は *terms* だけを戻す（本文の中の食い違い・席 1 M5・2026-12-04・本文 28）

**文**: 5.5(b) *"the terms or measures that the Dedicator applies to that material, or to a service …"*、5.6 *"nothing in Section 5.5 lets the terms it names restrict what may be done with that copy."*。

**隙（法の隙の読み 1 回目（統合・2026-12-04・3 席）・席 1 M5）**: 5.6 が戻すのは *terms* だけで、*measures*（技術的手段）は戻らない —— 献呈者は Work の写しを DRM の製品で包み、回避禁止の法（米 §1201・英 CDPA ss.296・296ZA）を使える読みが立つ。5.2 の回避の授権と食い違う。

**形**: (a) 5.6 を *"the terms or measures it names"* へ（+2 語）。(b) 変えない。

**本文の推し（合議にかける）**: **(a)**。理由: 5.5(b) と同じ語に揃えるだけで、5.2 の授権と 5.6 の戻しが同じ範囲になる。逆側: +2 語。献呈者が自分の別の製品の技術的手段を Work の写しにも掛けた場合、その手段は写しについて主張できなくなる（献呈者に重い —— ただし 5.2 が既に言うことと同じ）。

**反例（ドシエ・2026-12-04）**: (a) を支える —— 5.5(b) が献呈者の当てた手段に限るので、配信の場の手段（第三者の DRM）は入らず、献呈者に重いのは 5.2 が既に言う所だけ。反例なし。
**前例と法源（採掘・2026-12-04）**: 本文の中の関係の問いで、前例の型は readings-8 の「内部の矛盾」（PR 7557）—— Berkus 氏 2020-03-27 *"clauses (3) and (4) directly contradict each other, something that any drafting expert would have pointed out."*（写しは PR 7557 で置く）。個別の前例は 0。 同じ事柄を別々の場所が扱うと微妙な食い違いが出る型（Fontana 氏 2014-04-13）にも当たる。
**測定（機械層・2026-12-04・`measure_clause_overlap.py --compare`・基は 1.6 草案 52 条 3,446 語・guard の欠け 0・そろえ残し 0）**: (a) +2。
**採否（合議・議題 86・2026-12-05）**: **(a) を採った**（+2 語）。

## 29. T206 —— 8.1 の「どの条も効くと保証しない」が、5.3・7.1 の信頼を不合理と言わせる（本文の中の食い違い・席 3 M3・2026-12-04・本文 28）

**文**: 8.1 *"THE DEDICATOR DOES NOT WARRANT … THAT ANY SECTION OF THIS DEDICATION IS EFFECTIVE IN ANY JURISDICTION."*、5.3 *"The Dedicator covenants not to assert that, for want of consideration or formality, this Dedication is revocable or ineffective. So far as the law allows, the Dedicator is estopped from doing so."*、7.1 *"The Dedicator makes it intending that others rely on it, and that reliance is its purpose."*。

**隙（法の隙の読み 1 回目（統合・2026-12-04・3 席）・席 3 M3）**: 禁反言と信義則は合理的な信頼を要する。8.1 の否認は、献呈者に「本文に頼ったのは不合理だった」と言わせる足場になり、5.3・7.1 の信頼の働きを削る。

**形**: (a) 8.1 の第 2 文の後に *"This does not limit Section 5.3 or 7.1."*（+7 語前後）。(b) 変えない —— 保証しないのは法の効果で、信頼の合理性とは別、と逐条で書く。

**本文の推し（合議にかける）**: **(a)**。理由: 否認（法がどう扱うかを保証しない）と約束・信頼（献呈者自身が効かないと主張しない）を本文の語で分ければ、8.1 を足場にする主張が消える。逆側: 語が増える（B3）。保証の否認の文に例外を置くと、否認そのものが弱く読まれる懸念 —— 例外は献呈者自身の主張（5.3）と信頼の目的（7.1）だけで、法の効果の保証は否認されたまま。

**反例（ドシエ・2026-12-05）**: 小さい反例が立つ —— 7.1 の「依拠を意図する」を 8.1 の否認の外に置くと、条が効かなかったときに「依拠させた表示が偽だった」と不実表示（英の型）を言う足場になりうる。否認が残ることを同じ文に。

**反例を受けた本文の見直し（2026-12-05）**: 推しを **(a′)** に: 8.1 の第 2 文の後に *"Section 8.1 does not limit Section 5.3 or the reliance that Section 7.1 invites, and neither of those Sections warrants that any Section is effective."*（+25）。
**測定（機械層・2026-12-05・measure_trial・議題 89 の採用の後の草案 PR 7912 の head に当てた）**: +25・候補の欄は増えない。
**前例と法源（採掘・2026-12-04）**: 法源は既存の写し —— 米 Restatement (Second) of Contracts 90 条（`rounds/2026-11-16-us-restatement-90-promissory-estoppel-snapshot.txt`・合理的に予見される信頼）、英 Harvey v Dunbar [2017] EWCA Civ 60（`rounds/2026-11-17-harvey-v-dunbar-2017-ewca-civ-60-promissory-estoppel-snapshot.txt`）。決める側の前例の候補は Piana 氏 2012-03（MXM・CC0・estoppel・`rounds/2012-03-license-review-mxm-cc0-piana-agnostic-estoppel-observed.txt`）—— まだ写しで当てていない。
**測定（機械層・2026-12-04・`measure_clause_overlap.py --compare`・基は 1.6 草案 52 条 3,446 語・guard の欠け 0・そろえ残し 0）**: (a) +8。
**採否（合議・議題 90・2026-12-05・5 / 0 / 0）**: **(a′) を採った**（+25）。

## 30. T207 —— 8.2(c) が「主張・行使」の違反だけを責任の制限の外に置き、授権・助力と利用規約の違反は制限の内に置く（席 1 M4・T195 と同じ条・2026-12-04・本文 28）

**文**: 8.2(c) *"liability for asserting a claim, or exercising a right, in breach of Section 2.5, 5.1, 5.2, or 5.3"*。

**隙（法の隙の読み 1 回目（統合・2026-12-04・3 席）・席 1 M4）**: 2.5 の「授権・助力しない」の違反（訴訟の器に資金を出す）や、5.1 の利用規約を課す違反は、献呈者自身の主張・行使ではないので、8.2 が損害賠償を外す。

**由来**: 1.5 の起草の比べ読み A3 は、1.5 の候補が責任の制限の外を「約束違反での主張・行使」から「2.5・5.1〜5.3 の違反」全部へ広げたことを差として挙げ、1.5 は 1.4 の範囲（主張・行使）に戻した —— 範囲を絞ったのは意図。

**形**: (a) *"liability for a breach of Section 2.5, 5.1, 5.2, or 5.3"* へ（−6 語前後・測りで）—— 違反の全部。(a′) *"liability for asserting, exercising, authorising, or assisting in breach of Section 2.5, or for imposing a term or measure in breach of Section 5.1 or 5.2, or for a breach of Section 5.3"*（語数は測りで）—— 席 1 の 2 つの場面だけを足す。(b) 変えない。

**本文の推し（合議にかける）**: **(a′)**。理由: (1) 授権・助力の違反は、主張の違反と同じ害（受け手が訴えられる）を受け手に与える —— 責任の線をそこで切る理由が無い。(2) (a) は 1.5 が意図して絞った範囲を全部に戻し、献呈者に重い（B2）。(a′) は害が同じ型の 2 つだけを足す。逆側: (a′) は語が増える（B3）。(a) より複雑で、列挙の外の違反（5.2 の授権の文の違反など）を残す読みを作る。T195 で 7.2 の約束を 8.2(c) に加えるなら同じ文で。

**反例（ドシエ・2026-12-05）**: **反例が立つ** —— *assist* に、法が強いる協力（証言・文書の提出命令に従うこと）が入ると、献呈者は法に従っただけで上限の無い責任を負う。8.2(c) は議題 87・88 で 7.5 の違反も持ったので、列を足すなら同じ文で数を測る。

**反例を受けた本文の見直し（2026-12-05）**: 推しを **(a″)** に: 8.2(c) を *"liability for asserting a claim or exercising a right, or, other than as the law requires, authorising or assisting another person to do either, in breach of Section 2.5, 5.1, 5.2, or 5.3, for imposing a term in breach of Section 5.1, or for a transfer, exclusive licence, or security interest, in each case granted in breach of Section 7.5."* —— 課す違反の肢は 5.1 だけ（5.2 は手段をかけないとは約束しない —— 回避を許し、法を持ち出さない）。
**測定（機械層・2026-12-05・measure_trial・議題 89 の採用の後の草案 PR 7912 の head に当てた）**: +24（36 → 60）・候補の欄は増えない。採る PR で台帳 LH-37 の閉じた根拠の引用を新しい語に（*or exercising a right in* が外れる）。mutation の anchor 1 件（468ab の 8.2 の列）は機械層が切り直す。
**前例と法源（採掘・2026-12-04）**: 本文の中の関係の問いで、前例の型は readings-8 の「内部の矛盾」（PR 7557）—— Berkus 氏 2020-03-27 *"clauses (3) and (4) directly contradict each other, something that any drafting expert would have pointed out."*（写しは PR 7557 で置く）。個別の前例は 0。
**測定（機械層・2026-12-04・`measure_clause_overlap.py --compare`・基は 1.6 草案 52 条 3,446 語・guard の欠け 0・そろえ残し 0）**: (a′) +15。8.2(c) に T195（7.2）・T209（3.1）を組むと、末が *or for a breach of Section 3.1, 5.3, or 7.2* になり、3.1 と 7.2 は「主張」でなく違反の全部が制限の外 —— 合議で形を決める点。
**採否（合議・議題 90・2026-12-05・5 / 0 / 0）**: **(a″) を採った** —— D（T209）の *for making a Reservation in breach of Section 3.1* の肢と同じ 8.2(c) に（計 +33）。採る PR で台帳 LH-37 の閉じた根拠の引用を新しい語に（ドシエ）、mutation の anchor（機械層）。

## 31. T208 —— 10.4 の名指しの約束が「8.2 に服する」ので、除いた素材の作者に訴えられた受け手は献呈者に何も求められない（席 3 M4・2026-12-04・本文 28）

**文**: 10.4 *"That undertaking binds that Dedicator, is subject to Section 8.2, and imposes nothing upon You."*。

**隙（法の隙の読み 1 回目（統合・2026-12-04・3 席）・席 3 M4）**: 「8.2 に服する」は、除いた素材を特定する約束の違反の損害賠償を外す。10.2 は特定しない通知を添えた全部に当てるので、除かれた素材の作者に訴えられた受け手は献呈者に何も求められない。

**形**: (a) *"is not subject to Section 8.2"*（0 語）。(b) 8.2(c) に 10.4 を加える。(c) 変えない —— 特定の約束は献呈者の手間で、怠りの責任を無制限にすると献呈者（とくに個人）に重い（B2）。

**本文の推し（合議にかける）**: **(c)**、(b) を並べる。理由: (1) 1.6 の線は、献呈者が自分で主張する違反（8.2(c)）だけを責任の制限の外に置き、手間の怠りは制限の内に置く —— 第三者の権利が混じる危険は 6.1 が言うとおり受け手の側にもあり、ACD に固有でない（どのライセンスの寄与でも同じ）。(2) 約束は特定の履行（名指しを直す）を求める道として残る —— 損害賠償だけが制限される。逆側: (c) は席 3 の場面（献呈者が名指しを怠り、受け手が訴えられる）で受け手に救済が無い —— 台帳の状態は「残る（政策で残す: 献呈者の手間の怠りに無制限の責任を負わせない・特定の履行の道は残る / 逆側: 名指しを怠った献呈者の寄与で訴えられた受け手に損害賠償の道が無い）」と書く —— 「語で閉じない（法の限り）」とは分ける（統合の勧め・2026-12-04）。(a)(b) は受け手を守るが、献呈者の手間の怠りに無制限の責任を負わせる。

**反例（ドシエ・2026-12-05）**: (c)（変えない・政策で残す）を支える。ただし逆側が議題 88 の B で重くなった: 10.4 の名指しの範囲が「提出されたが Contribution でない物」まで広がったので、怠りの場面が増え、受け手の救済の無さも広がる。台帳の「残る（政策で残す）」の逆側にそれを足し、特定の履行の道（名指しを直させる）を逐条に。

**反例を受けた本文の見直し（2026-12-05）**: 推しは **(c)** のまま。逆側に議題 88 の B の広がりを書き、逐条に特定の履行の道を 1 行。
**前例と法源（採掘・2026-12-04）**: 本文の中の関係の問いで、前例の型は readings-8 の「内部の矛盾」（PR 7557）—— Berkus 氏 2020-03-27 *"clauses (3) and (4) directly contradict each other, something that any drafting expert would have pointed out."*（写しは PR 7557 で置く）。個別の前例は 0。
**測定（機械層・2026-12-04・`measure_clause_overlap.py --compare`・基は 1.6 草案 52 条 3,446 語・guard の欠け 0・そろえ残し 0）**: 推しが変えないので 0。
**採否（合議・議題 90・2026-12-05・5 / 0 / 0）**: **(c′) を採った** —— 8.2 の制限は変えず、7.4 の列に *"the undertaking in Section 10.4"*（2 回目の読みの席 3 L12・内部 M7 —— 受け手が特定の履行を求められないなら (c) の理由が空、のドシエの訂正）。

## 32. T209 —— 3.1 は留保を「していない」と言い過去の留保を撤回するが、将来の留保をしない約束が無い（席 3 M7・2026-12-04・本文 28）

**文**: 3.1 *"The Dedicator makes no Reservation in respect of the Work. … The Dedicator withdraws any Reservation in respect of the Work that the Dedicator has the power to withdraw, whenever made, …"*。

**隙（法の隙の読み 1 回目（統合・2026-12-04・3 席）・席 3 M7）**: 将来の行為（Reservation）を前もって撤回できるかは疑わしい。5.1 は「義務」を禁じるだけで、許しを出さないことは禁じない —— 後の robots.txt や TDMRep の opt-out が、2.1・2.2 が効かない所で DSM 指令 4 条 3 項の留保を生き返らせ、AI Act 53 条 1 項 (c) の著作権の方針に従う GPAI の開発者が負ける。

**形**: (a) 3.1 の第 1 文を *"The Dedicator makes no Reservation in respect of the Work, and will make none."*（+4 語）、7.4 と 8.2(c) の約束の列に 3.1 を加える（語数は測りで）。(b) 第 1 文だけ。(c) 変えない。

**本文の推し（合議にかける）**: **(a)**。理由: (1) 将来の留保を約束で止めれば、前もっての撤回が効くかに頼らない。(2) 約束を受益者が使え（7.4）、破れば責任の制限の外（8.2(c)）—— 2.5・5.x の約束と同じ扱い。逆側: (a) 献呈者に重い —— 自分のサイト全体に robots.txt で AI の学習を拒む献呈者は、Work の頁を除外する手間を負う（ただし 3.1 第 2 文は既に「Work に結びついた信号を留保と読まない」と言う）。約束が DSM 4 条 3 項の法の上の留保の効力そのものを消すかは法の問いで、閉じない部分は (ii) の行。

**反例（ドシエ・2026-12-05）**: **反例が立つ** —— 出版社の献呈者が後にカタログ全体の TDM の留保（TDMRep・機械可読の宣言）に加わると、Work の頁が入れば約束の違反で、8.2(c) の外の上限の無い責任 —— 7.2 で承継人も縛られる。3.1 第 2 文（Work に結びついた信号を留保と読まない）が一部受けるが、Work を名指さない一般の留保を外す 1 句を約束の文に。

**反例を受けた本文の見直し（2026-12-05）**: 推しを **(a′)** に: 3.1 第 1 文を *"The Dedicator makes no Reservation in respect of the Work, and will make none; a Reservation that does not identify the Work is not one in respect of the Work."*（+20）、7.4 と 8.2(c) の約束の列に 3.1（+2）。
**測定（機械層・2026-12-05・measure_trial・議題 89 の採用の後の草案 PR 7912 の head に当てた）**: +22・候補の欄は増えない。採る PR で冒頭の一覧（FROM-1.5 の箇条）に §3.1 を名指す（468n）。逆側（機械層）: 468ab の約束の検出は *covenants / will not / undertakes / agrees not* の形だけを拾い、3.1 の *will make none* を約束と見ない —— 8.2(c) から 3.1 を落としても黙る（採用の後に機械層が塞ぐ）。
**前例と法源（採掘・2026-12-04）**: 法源は既存の写し `rounds/2026-11-16-eu-tdm-and-conflict-of-laws-snapshot.txt` の DSM 指令 4 条 3 項 *"The exception or limitation provided for in paragraph 1 shall apply on condition that the use of works"* … *"has not been expressly reserved by their rightholders"* … *"in an appropriate manner, such as machine-readable means in the case of content made publicly available online."*。AI Act 53 条 1 項 (c) の写しは無い。決める側の前例は 0。
**測定（機械層・2026-12-04・`measure_clause_overlap.py --compare`・基は 1.6 草案 52 条 3,446 語・guard の欠け 0・そろえ残し 0）**: (a) +6（3.1・7.4・8.2(c)）。
**採否（合議・議題 90・2026-12-05・5 / 0 / 0）**: **短い形を採った** —— *"…, and will make none that identifies the Work."*（限りは約束の側だけ —— 3.1 の第 3 文の撤回・信頼の否認には掛からない・ドシエの反例 1）、8.2(c) へは列でなく *for making a Reservation in breach of Section 3.1* の肢（ドシエの反例 2）、7.4 の列に 3.1。

## 33. T210 —— 8.2 の免責の例外が「法が許さない所」の救済の句に頼る —— 独の透明性・日の消費者契約法で条ごと落ちうる（席 2 M3・席 3 M2・席 1 M8・束 4・T189 と同じ条・2026-12-04・本文 28）

**文**: 8.2 *"TO THE FULLEST EXTENT THE LAW PERMITS, THE DEDICATOR IS NOT LIABLE, … Section 8.2 does not limit: (a) liability for wilful misconduct, gross negligence, death, or personal injury, where the law does not permit it to be excluded; (b) any other liability that the law does not permit to be limited; …"*。

**隙（法の隙の読み 1 回目（統合・2026-12-04・3 席））**: 独は「法の許す限り」の救済の句を不透明（BGB 307 条 1 項）と見て縮めずに読まず、309 条 7 号で免責の全部が無効になりうる（席 2 M3）。日の消費者契約法 8 条は、事業者の献呈者が消費者に向く場面で、全部の免責は 1 項で、軽過失に限ると言わない一部の免責は 3 項で無効（席 3 M2）。指令 93/13 は裁判所が不当条項を縮めることを許さない（CJEU C-618/10）。英 UCTA s.2(2)・CRA ss.62/65（席 1 M8）。

**形**: (a) (a) の例外を条件なしに書く: *"(a) liability for wilful misconduct, gross negligence, fraudulently concealed defects, or injury to life, body, or health, or under any law on product liability that cannot be excluded;"*（*where the law does not permit it to be excluded* を消す・語数は測りで）。(b) さらに 8.2 本体を *"… IS NOT LIABLE FOR ANY LOSS OR DAMAGE CAUSED BY ORDINARY NEGLIGENCE …"* へ —— 軽過失に限ると言う（日 8 条 3 項の形）。(c) 変えない。

**本文の推し（合議にかける）**: **(a)**、(b) を並べる。理由: (1) 例外を条件なしに書けば、独の透明性の読み（救済の句が不透明）で条ごと落ちる道が細る —— 例外の範囲は 309 条 7 号・消費者契約法 8 条が免責を許さない範囲に揃う。(2) 米英で故意・重過失の免責が許される場面でも、それを免責しないことは献呈者にとって大きな負担ではない（承認済みの多くのライセンスは免責の語だけを持ち、裁判所が限る）。(3) (b) は全部の免責を軽過失に絞り、米の使い手が期待する広い免責（Apache §8 の型）から離れる —— 法域ごとに重さが逆になる。逆側: (a) 献呈者に重い —— 故意・重過失・生命身体の責任を、免責が許される法域でも負う。語が増える（B3）。独の透明性で 8.2 全体が落ちる読みは (a) でも残りうる（救済の句は本体の頭にも在る）—— 閉じない部分は (ii)。T189（8.1 の否認）と同じ束 4 で。

**反例（ドシエ・2026-12-05）**: L2 の反例 —— *gross negligence* は英国の法で独立の概念として定まらないとされる（記憶・写し無し）—— 英国の読み手には語が空になる。UCTA 2 条 1 項の型（過失による死・身体の傷害）と *fraud or wilful misconduct* で書き、*gross negligence* を使わない形を (a″) として並べる。

**反例を受けた本文の見直し（2026-12-05）**: (a″) は、独 BGB 309 条 7 号 (b)（約款で重過失の責任を外せない）の上で 8.2 を条ごと落とす道を開き直すので採らない。gross negligence は残し、UCTA 2 条 1 項の型と fraud を並べる **(a‴)**: *"liability for fraud, wilful misconduct, or gross negligence, or for death or personal injury, in either case resulting from negligence;"* —— 英国では例外が 1 つ空になるだけで害は無い。*in either case* は、*resulting from negligence* が *death* にも掛かるかの割れ（1.5 の UNIQUE-READING の旧 (a) の型・米の series-qualifier の割れ）を閉じる（機械層）。逆側: 条件（*where the law does not permit …*）を外すので、外せる法域でも献呈者は重過失の責任を負う（B2）。
**測定（機械層・2026-12-05・measure_trial・議題 89 の採用の後の草案 PR 7912 の head に当てた）**: ±0（*resulting from negligence* だけの形は −3 で候補の欄が 1 つ増えた —— *in either case* で増えない）。
**前例と法源（採掘・2026-12-04）**: 法源: BGB 307 条・309 条（既存の写し `rounds/2026-11-16-bgb-276-307-309-521-524-gesetze-im-internet-snapshot.txt`）、消費者契約法 8 条 3 項 *「当該条項において事業者、その代表者又はその使用する者の重大な過失を除く過失による行為にのみ適用されることを明らかにしていないものは、無効とする。」*（PR 7538）—— **3 項は、一部免除の条項が「重過失を除く過失にのみ適用」と明らかにしないと無効と言うので、(a) だけでは事業者の献呈者が消費者に向く場面で 3 項を満たさず、満たすのは (b)**。決める側: Chestek 氏 2023-02-18（readings-2 §1.258）と、2025-10-06 の「法の許す限りの句は冗長」（写しは PR 7557 で置く）。
**測定（機械層・2026-12-04・`measure_clause_overlap.py --compare`・基は 1.6 草案 52 条 3,446 語・guard の欠け 0・そろえ残し 0）**: (a) +7。guard の 8.2 の目印（*TO THE FULLEST EXTENT THE LAW PERMITS* と (b) の *that the law does not permit to be limited*）は両方残る。消える *where the law does not permit it to be excluded* は目印でない —— 意図した消しで、法の救済の句は (b) が保つ。
**採否（合議・議題 90・2026-12-05・5 / 0 / 0）**: **(a‴) を採った**（*in either case*・±0）—— (a″) はドシエが取り下げた（gross negligence を残す理由を受けて）。

## 34. T211 —— 9.2 の「最小限に改訂する」は、改訂を禁じる法（独 BGB 306 条 2 項・指令 93/13）で使えない（席 2 M4・席 3 M2・2026-12-04・本文 28）

**文**: 9.2 *"A provision held invalid or unenforceable in a jurisdiction is to be reformed there to the minimum extent necessary to make it valid and enforceable while preserving its purpose. If it cannot be reformed, it is to be treated as severed there only, and the remainder as continuing in full force everywhere."*。

**隙（法の隙の読み 1 回目（統合・2026-12-04・3 席））**: 独 BGB 306 条 2 項は無効な約款の条を法律の規定で置き換え、改訂した条ではない（席 2 M4）。指令 93/13 は裁判所の縮減を許さない（席 3 M2）—— 改訂の指示は法が受け付けず、「改訂できない」の枝（分離）に落ちる。

**形**: (a) 第 1 文に *"where the law permits reformation"* を加える（+5 語前後）。(b) 改訂の文を消し、分離と 2.7 の独立に頼る（席 2 の案）。(c) 変えない —— 改訂できなければ分離の枝が働くので、結果は同じ。

**本文の推し（合議にかける）**: **(a)**。理由: (1) (c) の「結果は同じ」は正しいが、改訂を禁じる法域で「改訂せよ」と指示する文は、条全体を不透明と読ませる足場になる（独 307 条）—— 法が許す所に限ると書けば、本文が法と食い違わない。(2) (b) は改訂を許す法域（米の blue pencil 以外の多く）での救済を失う。逆側: +5 語（B3）。改訂を許すかを法域ごとに受け手が調べることになる —— ただしそれは (c) でも同じ。

**反例（ドシエ・2026-12-05）**: (a) を支える —— Tillman の「削れるが書き足さない」の下で、(a) なら英国は改訂でなく切り離しに落ち、9.2 第 2 文の切り離しの肢と揃う。反例なし。

**反例を受けた本文の見直し（2026-12-05）**: 推しは **(a)** のまま: 9.2 第 1 文の *"is to be reformed there"* の後に *"where the law permits,"*。
**測定（機械層・2026-12-05・measure_trial・議題 89 の採用の後の草案 PR 7912 の head に当てた）**: +4・候補の欄は増えない。
**前例と法源（採掘・2026-12-04）**: 法源: BGB 306 条 2 項（既存の写し）。指令 93/13 の 6 条と CJEU C-618/10 の写しは無い。決める側: Piana 氏 2012-03-06（CC0 の審査）*"This is NOT a clause that resolves contradictions. This is standard language in any agreement I know, and it is called \"severability clause\""* —— 写しはまだ確かめていない。
**測定（機械層・2026-12-04・`measure_clause_overlap.py --compare`・基は 1.6 草案 52 条 3,446 語・guard の欠け 0・そろえ残し 0）**: (a) +5。
**採否（合議・議題 90・2026-12-05・5 / 0 / 0）**: **(a) を採った**（+4）。

## 35. T212 —— 「You」が「許しを行使する者」なので、許しが効かない所で受け皿の約束の相手から外れる（席 2 M5・2026-12-04・本文 28）

**文**: 1.4 *""You" means any person or automated system exercising a permission given here."*。2.5 *"The Dedicator covenants not to assert or exercise against You …"*。

**隙（法の隙の読み 1 回目（統合・2026-12-04・3 席）・席 2 M5）**: 許しが法域で効かない所（仏 L131-6 で予見できない利用形態が許諾から外れる・席 2 M1 など）では、その行為をする者は「与えられた許しを行使する者」でなくなり、受け皿の約束（2.5）の相手からも外れる —— 受け皿が要る所で受け皿が外れる。

**形**: (a) 1.4 を *"any person or automated system that does, or purports to do, an act that this Dedication permits or purports to permit"* へ（語数は測りで）—— 2.5(a)・2.5(d) の *"which this Dedication permits or purports to permit"* と同じ線。(b) 変えない。

**本文の推し（合議にかける）**: **(a)**。理由: (1) 受け皿（2.5 の約束・2.7 の独立）は、許しが効かない所で働くためにある —— You の定義がその所で人を外すのは、2.7 の目的と食い違う。(2) *purports to permit* は 2.5 で既に使う語で、新しい語を作らない。逆側: You が広がる —— 許しの外の行為（献呈の範囲の外）をする者まで You と読まれないよう、*an act that this Dedication permits or purports to permit* に限る。T190 の made available の定義が You を使うので、合わせて読む。

**反例（ドシエ・2026-12-05・議題 89 の採用の語で当てた）**: 推しを支える —— 10.2 の *someone who receives it*（適用の引き金）と You（守る相手）は役が違うので、並んでも食い違わない。むしろ (a) は、2.1 の放棄が効いた法域で「許しを行使する」者が居なくなり（許しが要らない）、2.5 の *"against You"* が空になる読みを閉じる。逆側: 献呈者自身も「許す行為をする者」に入るが、自分への約束で害は無い。

**反例を受けた本文の見直し（2026-12-05）**: 推しは **(a)** のまま。
**測定（機械層・2026-12-05・measure_trial・議題 89 の採用の後の草案 PR 7912 の head に当てた）**: +11・重複 +2（*this Dedication permits or purports to permit* の族に 1.4 が入る —— 2.5・5.2 と同じ語・同じ対象のそろえ）・候補の欄は増えない。
**前例と法源（採掘・2026-12-04）**: 本文の中の関係の問いで、前例の型は readings-8 の「内部の矛盾」（PR 7557）—— Berkus 氏 2020-03-27 *"clauses (3) and (4) directly contradict each other, something that any drafting expert would have pointed out."*（写しは PR 7557 で置く）。個別の前例は 0。
**測定（機械層・2026-12-04・`measure_clause_overlap.py --compare`・基は 1.6 草案 52 条 3,446 語・guard の欠け 0・そろえ残し 0）**: (a) +11・重複 +2。
**採否（合議・議題 90・2026-12-05・5 / 0 / 0）**: **機械層の組を採った** —— 1.4 を席 2 の *"every person or automated system, whether or not exercising a permission given here"*、9.1 に内部 H3 の文（N の「9.1 は 8 に当てない」と 1 つの文に畳んだ —— *"Section 9.1 does not apply to Section 8, or operate in favour of a person in that person's capacity as a Dedicator or as a person Section 7.2 binds."*）、10.4 の *"imposes nothing upon anyone else"*。G に伴い 7.4 から *You,* を外した —— You が全員になると、7.4 の先頭の You が受益者を全世界に広げ、議題 87（T195）の「新しい 2.4 の Everyone へ広がるのを切る」限りが黙って崩れるため（統合が決定の趣旨の内と読んだ）。

## 36. T213 —— 10.2 の narrower notice に時の限りが無い —— 後で付けた狭い通知が、既に献呈した素材を外すと読める（席 1 M2・T190 と同じ束・2026-12-04・本文 28）

**文**: 10.2 *"It does not apply this Dedication to material that a narrower notice placed by the Dedicator puts under other terms."*、7.1 *"Nothing in it lets a further term or restriction, silence, delay, or non-enforcement by the Dedicator narrow what it gives as to any copy of the Work that has been made available."*。

**隙（法の隙の読み 1 回目（統合・2026-12-04・3 席）・席 1 M2）**: narrower notice がいつ置かれたかを 10.2 は言わない —— 献呈者が後の版で狭い通知を足し、既に献呈した素材を「他の条件の下」と言い直す足場になる。7.1 は写しについて狭めを禁じるが、10.2 の「適用しない」と 7.1 の「狭めない」のどちらが勝つかを語で決めていない。

**形**: (a) 10.2 の文を *"… that a narrower notice placed by the Dedicator, no later than this Dedication's notice, puts under other terms."*（語数は測りで）。(b) 変えない —— 7.1 が勝つと逐条で書く。

**本文の推し（合議にかける）**: **(a)**。理由: 後の狭い通知が既に献呈した素材に及ばないことを、7.1 との優先の読みに頼らず 10.2 の語で決める。逆側: 同じ版の中で、献呈の通知より後に（別の commit で）置いた狭い通知の扱いが、置いた順の事実に依る —— 受け手は履歴を読むことになる（T175 の反例 (3) と同じ型の判定の負担）。

**反例（ドシエ・2026-12-05・議題 89 の採用の語で当てた）**: 時の句は受け継がれない読みが強い —— *"At the time Section 10.2 states, a notice … applies this Dedication to the material it identifies, …"* の時の句は、次の文の *"It does not apply this Dedication to material that a narrower notice placed by the Dedicator puts under other terms"* の狭い通知が「いつ置かれたか」を限らない —— 適用の後に置いた狭い通知が既に献呈した素材を外すと論じる足場が残る（7.1 と 4.1 が反対に働くが、10.2 の中の語では割れる）。台帳 LH-34。

**反例を受けた本文の見直し（2026-12-05）**: 推しを **(a′)** に: *"It does not apply this Dedication to material that a narrower notice that the Dedicator placed no later than the time Section 10.2 states puts under other terms."* —— 文をまたぐ指示語（*that time*）は受ける先が同じ文に無いと近い別の時を拾う型なので、明示の形（統合の勧め）。
**測定（機械層・2026-12-05・measure_trial・議題 89 の採用の後の草案 PR 7912 の head に当てた）**: +8（*that time* の形は +5 —— 明示の形は +3 重い）・候補の欄は増えない。道具の限界: 先行詞の検査は *that/those/such ＋ Section* だけを見るので、*that time* の形の「増えない」は安全の証拠ではない。採る PR で台帳 LH-34 の閉じた根拠の引用を新しい語に。
**前例と法源（採掘・2026-12-04）**: 本文の中の関係の問いで、前例の型は readings-8 の「内部の矛盾」（PR 7557）—— Berkus 氏 2020-03-27 *"clauses (3) and (4) directly contradict each other, something that any drafting expert would have pointed out."*（写しは PR 7557 で置く）。個別の前例は 0。 同じ事柄を別々の場所が扱う型（Fontana 氏 2014-04-13）にも当たる。
**測定（機械層・2026-12-04・`measure_clause_overlap.py --compare`・基は 1.6 草案 52 条 3,446 語・guard の欠け 0・そろえ残し 0）**: (a) +6。
**採否（合議・議題 90・2026-12-05・5 / 0 / 0）**: **(a′) を採った** —— 明示の時の句と、寄与は *"or, for a Contribution, its submission"*（ドシエの反例 4・L と組む）。採る PR で台帳 LH-34 の閉じた根拠の引用を新しい語に（ドシエ）。

## 37. T214 —— 2.3(a) の組み合わせの語が寄与にだけ在り、Work と装置のシステムの請求項が外れると読める（席 1 M6・2026-12-04・本文 28）

**文**: 2.3(a) *"as to the Work or anything derived from it, where the infringement is caused by subject matter in the Work, including, where the Work is a Contribution, by its combination with the material it was submitted for inclusion in"*。

**隙（法の隙の読み 1 回目（統合・2026-12-04・3 席）・席 1 M6）**: 組み合わせの語が寄与にだけ在るので、他の場面（Work と処理装置を組み合わせたシステムの請求項）では組み合わせが外れる、と反対から読ませる。

**形**: (a) *"where the infringement is caused, in whole or in part, by subject matter in the Work, alone or in combination with other material"*（語数は測りで）—— Apache の *"alone or by combination"* の型。(b) 変えない —— *caused by subject matter in the Work* は、システムの中でも Work の中身が原因の侵害を含む。

**本文の推し（合議にかける）**: **(b)**、(a) を並べる。理由: (1) (a) の *in part … in combination with other material* は、Work が小さな要素にすぎない組み合わせの請求項まで許諾に入れ、献呈者に重い（Apache の *by combination* は寄与者の寄与と Work の組み合わせに限る —— 任意の素材との組み合わせではない）。E6 と T175 の流れ（1.4 で原因の線を引き、1.5・1.6 で狭めた）を戻す。(2) 現の語は「Work の中身が原因」で、システムの中でも原因の線は引ける。逆側: (b) は席 1 の反対の読み（寄与以外は組み合わせが外れる）を残す —— 逐条に「*caused by subject matter in the Work* はシステムの中の侵害も含む」と 1 行書くのが条件。統合の勧め（2026-12-04）: 反対の読み（組み合わせの語は寄与にだけ在り、他では外れる）が本当に立つかを、先にドシエの反例で当てる —— 立たなければ台帳は「閉じた（効果が 1 つに決まる）」、立てば「残る（政策で残す: <理由と逆側>）」。(a) は受け手に広く、システムの請求項の争いを語で閉じる。

**反例（ドシエ・2026-12-05）**: (b)（変えない）を支える。逐条の 1 行は必須 —— 2.3(a) は *"caused by subject matter in the Work"* で、2.3(b) の *"however much or little"* に当たる語を持たない —— システムの請求項で「Work だけが原因」を求める読みが立つ。逐条に「原因の一部であれば足りる」と書くのが条件（T175・E6 の線は崩さない）。

**反例を受けた本文の見直し（2026-12-05）**: 推しは **(b)** のまま。採るなら逐条に「原因の一部であれば足りる」を 1 行（条件）。
**前例と法源（採掘・2026-12-04）**: **承認済みの前例が在る（有利・(a) の側）** —— UPL（2015 承認）の許諾は *"(b) any piece of software and/or hardware listed in the"* LARGER_WORKS の file に挙げたものに及ぶ（`rounds/2014-04-to-2015-02-license-review-upl-cited-observed-1of3.txt`）。ソフトウェアとハードウェアの組み合わせへ許諾を広げる形が承認済みに在る。ただし UPL は挙げた物に限り、(a) の *in combination with other material* は限らない —— 推しの (b) の理由 (1)（任意の素材との組み合わせは献呈者に重い）は残り、(a) を採るなら「挙げた物」の型に寄せる形が中間の案になる。
**測定（機械層・2026-12-04・`measure_clause_overlap.py --compare`・基は 1.6 草案 52 条 3,446 語・guard の欠け 0・そろえ残し 0）**: 推しが変えないので 0。
**採否（合議・議題 90・2026-12-05・5 / 0 / 0）**: **(b) 変えない** —— 逐条に「原因の一部であれば足りる」を 1 行（条件）。台帳 LH-44 は「残る（政策で残す）」。

## 38. T176 —— 6.1 第 1 文の黙示の排除が、法が権利に置く限り（消尽など）まで外すと読める（束 2・門の差 G3・errata E101・法の隙の読み 1 回目 席 1 H2・2026-12-04・本文 28）

**文（1.6 草案）**: 6.1 *"This Dedication gives nothing by implication beyond what its words give."*（1.5 で入った —— 1.5 の門の席は、1.4 §11.4 の言い換えでなく、黙示の特許の許諾を含む黙示の付与の新しい一般の禁止と読んだ・一覧の項 15）。

**隙**: (1) 門の席 A・B（G3・MEDIUM）: 6.1 は黙示の付与の一般の禁止で、6.5 との並びが読み手に割れる —— 6.5 の側は T202 (d)（*takes away nothing that another Section expressly gives*）で閉じる。(2) 法の隙の読み 1 回目 席 1 H2: 6.1 が、法による許諾・禁反言（Wang Laboratories・TransCore）と消尽まで閉じると読む人がいる。消尽は本文が「与える」ものではないので 6.1 の語の外だが、語はそれを言わない。

**前例（採掘・readings-6 §1.466）**: 承認済みのライセンスに同じ型の排除が在る —— BSD+Patent と EPL-2.0（*by implication, estoppel or otherwise* の型）。逆側は Chestek 氏 2022（readings-6 §1.466 の逆側の行）。関連 §1.530（Piana 氏 2023-01-16）—— この形が受け入れられるのは明示の付与に書き漏らしが無いとき。2.2・2.3 の書き漏らしは T180（2.2）と束 1 の 2.3 の試作で先に閉じる順（統合・2026-12-04）。

**形**:
- (a) 6.1 第 1 文を残し、法が権利に置く限りを外さないと言う: *"… beyond what its words give, and does not displace exhaustion, or any other limit that the law places on a right."*（語数は測りで）。
- (b) 6.1 第 1 文を消す（1.4 へ戻す —— 黙示の付与の一般の禁止を持たない）。
- (c) 変えない。

**本文の推し（合議にかける）**: **(a)**。理由: (1) 黙示の排除そのものは承認済みの型（BSD+Patent・EPL-2.0）で、献呈者の特許を 2.3 の線の外へ黙示で広げない働きがある —— 2.3 の線を守るために残す。(2) 消尽・法定の例外は本文が与えるものでも取り去るものでもない —— それを語で言えば、席 1 の「消尽まで閉じる」の読みが消える。(3) (b) は 2.3 の線（E6・T175 で狭めた）を黙示で崩す読みを開く。

**逆側（同じ重さで）**: (a) 語が増える（B3）。法による禁反言（献呈者の行為から法が導く許諾）のうち、この献呈そのものから導かれるものは (a) でも外れる —— 受け手に狭い（承認済みの EPL-2.0 と同じ線）。(b) は受け手に広いが、2.3 の線を語の外で争わせる。(c) は席 1 の読みを残す。Piana 氏の条件（明示に書き漏らしが無いこと）は、T180・T188・T214 の採否で決まる。

**反例（ドシエ・2026-12-04）**: **(a) は反例が立つ** —— *"any other limit that the law places on a right"* は、米国の法的禁反言による黙示の許諾（Wang・TransCore）を裁判所が特許権に置く限りと読めるので、受け手が「6.1 は法が置く限りを外さない」を足場に 2.3 の線の外の特許を言える（法の隙の読み 1 回目 席 1 H2 の案「法によって生じる許諾・禁反言を外さない」と同じ穴が開く）。**代案 (a′)**: *"and does not displace the exhaustion of a right, or an exception or limitation that a statute places on it"* —— 消尽と法令の例外だけを名指し、判例の黙示の許諾を入れない。逆側: 消尽も判例法の国が在る（米国の特許の消尽は判例）—— *exhaustion* を名指しで残すのでその分は覆う。

**反例を受けた本文の見直し（2026-12-04）**: 推しを **(a′)** に替える。**測り直し（機械層）**: (a′) +20・重複 0。*places on it* の it は *a right* に掛かるが、*a right, or an exception* の後ろなので *exception* に掛かるとも読める —— *"that a statute places on that right"* にすれば割れない（+1・推しの形をこれにする: *"and does not displace the exhaustion of a right, or an exception or limitation that a statute places on that right"*・+21）。
**測定（機械層・2026-12-04・`measure_clause_overlap.py --compare`・基は 1.6 草案 52 条 3,446 語・guard の欠け 0・そろえ残し 0）**: (a) +16。
**採否（合議・議題 86・2026-12-05）**: **(a′) を採った**（+21 語）。**採用の後の直し（2026-12-05）**: 採った形 *"the exhaustion of a right, or an exception or limitation that a statute places on that right"* は、後ろの関係節 *that a statute places* が消尽にも掛かる読み（判例で決まる消尽が外れる・受け手に不利）を作り、scan_draft_integrity の「並びの後ろの修飾」が 3 → 4 になった（機械層が名指した）。並びを入れ替え *"an exception or limitation that a statute places on a right, or the exhaustion of a right"*（±0 語）にして、関係節を最初の項に閉じた —— 数は 3 に戻った。

## 39. T171 —— 2.6 の同意に、行為だけでなく不作為（著作者の表示をしない など）を並べるか（束 2・1.5 の試作 §19 から・T197・T191 と同じ文・2026-12-04・本文 28）

**文（1.6 草案）**: 2.6 *"… and consents to every act, by You or by anyone who receives the Work or anything derived from it, from anyone, that would otherwise infringe them."*。

**隙**: 人格権の侵害には不作為の型がある（氏名表示権 —— 表示しないこと）。2.6 の同意は *every act* で、不作為を言わない。6.3 の *"Neither omitting attribution alone …"* は虚偽の表示の除外の文で、同意の範囲を決めない。

**前例**: 0（決める側・人格権の同意を行為と不作為の類型で並べる形）。関連: readings-2 §1.218（PUWL）、法の材料 jurisdictions §9c（豪 s 195AWA(3) —— 同意は行為と不作為を名指して与えうる）。

**形**:
- (a) *"every act or omission"*（+2 語）—— T197 の列挙と T191 の受け手の列と同じ文で 1 つの語にまとめる。
- (b) 変えない —— 不作為も「侵害する行為」に含まれると読む。

**本文の推し（合議にかける）**: **(a)**。理由: (1) 氏名表示権の侵害は表示しないことで起き、*act* だけでは同意の外と読む余地が残る —— +2 語で閉じる。(2) 豪 s 195AWA(3) は同意が行為と不作為を名指すことを予定する —— 法の語に揃う。逆側: +2 語（B3）。T197 の列挙（*modification, abridgement …*）と並べると文が長くなる —— 採るなら T191・T197 と 1 つの語にまとめ、語数は機械層の測りで比べる。

**反例（ドシエ・2026-12-04）**: (a) を支える —— 氏名を表示しないことは不作為で、豪 s 195AWA(3) の語とも揃う。T191・T197 と 1 つの語に。
**測定（機械層）**: —（待ち）
**採否（合議・議題 86・2026-12-05）**: **(a) を採った** —— T197 の 2.6 の 1 文に入れた。

## 40. T215 —— 特許の許諾と約束の枝を分ける: 許諾は「許諾できる」請求項、約束は「所有する」請求項（T200 と errata E91 を 1 つに・台帳 LH-28・LH-51・2026-12-05・本文 28）

**文（議題 86 の後の 1.6 草案）**: 1.7 *"Patent Claims" means claims of patents that the Dedicator owns or controls, now or at any later time.* と第 2 文の control の定義（議題 86 で請求と権利に開いた）。2.3 は Patent Claims の下で許諾し、2.5(b) は *"any Patent Claim that Section 2.3 reaches"* を主張しない約束。7.2(b) は *"a Patent Claim that Section 2.3 reaches"* の後の譲受人・排他的ライセンシーを縛る。

**隙 3 つ**:
1. **E91（LH-51・全版）**: *owns* には *controls* の限り（他人への義務に背かず支払いも生じずに）が無いので、自分が所有し他人に排他的に許諾済みの請求項、共有者の同意の要る請求項（日 特許法 73 条 3 項）も語の上で許諾され、他の合意に背く。Apache-2.0・MPL-2.0 は *licensable* な請求項に限り、GPL-3.0 11 条は ACD と同じ *owned or controlled*。E91 は 2026-11-24 に「変えない」と決めた —— *licensable* の形は、従業員の発明の法定の報酬（独 ArbnErfG・日 特許法 35 条）や関係会社への名目の支払いで、所有者の請求項が落ちる。特許の許諾は ACD が足す核（B10）なので、所有する請求項は条件なしに残す、が理由。（**2026-12-06 訂正・採掘の写し PR 8136**: 日 特許法 35 条 4 項の相当の利益は使用者に権利を取得させた時に生じ、許諾の行為には結ばれない —— 法が許諾に支払いを生じさせるのでなく、会社の規程の中身が生じさせうるだけ。正しくは「法や規程の下で許諾に支払いが生じるとき」。独 ArbnErfG 9 条 1 項（`rounds/2026-12-06-de-arbnerfg-9-employee-invention-compensation-snapshot.txt`・採掘の写し PR 8150）も報酬を使用者が職務発明を請求した時に生じさせ、許諾の行為には結ばれない。逆側: 9 条 2 項は額を経済的な利用可能性で量るので、無償の献呈が額に響かないとは言い切れない。1.7 の control の効き目の読みは変わらない）
2. **時点（LH-28・席 1 H2）**: control は *at the time in question* で決まるので、献呈者の受けた許諾（licence-in）が終われば Patent Claim でなくなり、2.4 の *perpetual*・4.1 の「どんな理由でも狭まらない」と並ぶ。所有をやめた請求項（関係会社へ先に譲渡）も同じ。
3. **共有（席 3 M8）**: 共有の請求項は、他の共有者の同意なしに許諾できないので control しない。*own* するかも割れる。

**ドシエの反例（T200 (a) へ・2026-12-04）**: 「一度 Patent Claim になったら残る」は、control の請求項（licence-in）で言い過ぎ —— 献呈者がもう許諾できないのに、語の上では許諾が続く形になり、特許の持ち主（第三者）は縛られず、受け手に「許諾されている」と誤らせる。残るのは *owns* に限るのがよい。*solely or jointly* は E91 と衝突する（共有の請求項を許諾に入れると、共有者の同意なしの許諾になる）—— 「許諾は licensable、約束は owns」と枝を分ける形がどちらも満たす。

**形**:
- (a) 枝を分ける（ドシエの案を本文が語にした）:
  - 1.7 第 1 文はそのまま（Patent Claims = 所有するか control する請求項）。
  - 2.3 の許諾を *"a Patent Claim that the Dedicator controls"* に限る（所有していても、排他的な許諾や共有で許諾できない請求項は許諾に入らない）。
  - 2.5(b) の約束を *"any Patent Claim, in respect of any act that Section 2.3 describes"* に —— 所有する請求項は、許諾できなくても主張しない（共有者の献呈者が自分で訴えない約束は、他の共有者の同意なしにできる）。
  - 1.7 に *"A claim that the Dedicator owns, solely or jointly, at any time after applying this Dedication remains a Patent Claim after the Dedicator ceases to own it."* —— 時点の逃げ道（関係会社へ先に譲渡）を所有の側で閉じる。control の請求項（licence-in）は残らない。
  - 7.2(b) は T195 の循環の直し（*a claim that was a Patent Claim when it was transferred or licensed*）と組む。
- (b) T200 (a) の形（一度 Patent Claim なら残る + *solely or jointly*）—— ドシエの反例で言い過ぎ。
- (c) 変えない（E91 の 2026-11-24 の判断のまま・LH-28 は残る）。

**本文の推し（合議にかける）**: **(a)**。理由: (1) E91 を「変えない」とした理由（所有する請求項を条件なしに残す —— 法定の報酬で落ちない）は、約束の枝が所有する請求項を条件なしに持つので保たれる。受け手は献呈者から訴えられない。(2) 許諾の枝は、許諾すれば他の合意に背く請求項を外すので、E91 の食い違い（語の上で他の合意に背く許諾）が閉じる —— Apache・MPL の licensable の線。(3) 所有の側だけが時点を越えて残るので、ドシエの反例（licence-in の請求項で許諾が続く誤り）が立たない。(4) 共有の請求項は約束の枝で受け、許諾の枝では共有者の同意の有無で決まる —— 73 条 3 項と食い違わない。

**逆側（同じ重さで）**: (a) 受け手に狭い所が在る —— 所有していても許諾できない請求項（排他的に許諾済み・共有・法定の報酬が生じる）は、許諾でなく約束だけになる。約束は献呈者を縛るが、排他的ライセンシーや他の共有者は縛らない（7.2(b) の外の既存の権利）—— ただしそれは許諾があっても同じ（献呈者は持たない権利を与えられない）。約束は 7.2(a) の承継人を縛るが、所有をやめた後の新しい持ち主は 7.2(b) の範囲でしか縛られない。法定の報酬で落ちる請求項について、受け手は「許諾」でなく「主張しない約束」だけを持つ —— 約束で足りるか（消尽・下流の受け手）は、約束が 7.4 で受益者に及ぶことと、2.4 の *from anyone* で決まる。語が増える（B3・測りで）。2.3 と 2.5(b) の範囲が分かれるので、読み手は 2 つの枝を往復する（逐条に表を 1 つ）。(c) は E91 の食い違いと LH-28 の時点の逃げ道を残す。

**項 B の条件（ドシエ・2026-12-05）**: 議題 87 で 7.4 の受益者を *"You, and anyone who receives the Work, anything derived from it, or a Result"* に戻すので、項 B を採るなら 7.4 の列にも ⑤ と同じ句（*anyone who obtains, directly or indirectly, anything made by an act that Section 2.3 describes*）を足す —— Work を含まない製法の物（2.3(a) の因果で作られただけの物）を得た顧客が受益者の列の外になる食い違いを防ぐ。採らないならそのまま。

**⑦ 議題 88 の後の揃え（ドシエ・本文 28・2026-12-05）**: 議題 88 で入った 7.5 の約束の目的語は *"a Patent Claim that Section 2.3 reaches"*。① で 2.3 の許諾を「許諾できる時に control する請求項」に限ると、所有するが許諾できない請求項（排他的に許諾済み・共有）は 2.3 が届かなくなり、7.5（献呈に服させてのみ譲渡する約束）からも外れる —— ② の約束の枝と食い違う。→ ⑦ 7.5 の目的語を *"a Patent Claim that Section 2.5(b) reaches"* へ（±0）—— ⑥ の 7.2(b) と同じ語で、約束の枝の全部（因果の限りつき）を覆う。項 A に入れる。ドシエが賛成（2026-12-05）—— 逆側: 共有の持分の譲渡に他の共有者の同意を要する法域（特許法 73 条 1 項）で、7.5 の「服させてのみ」は同意を要らなくするものではない（害は無いが逐条に 1 行）。

**合議へのかけ方（統合の勧め・2026-12-05）**: 1 つの議題で、票を 2 つの項に分ける —— **項 A = ①②③④⑥**（許諾は licensable の時点・約束は所有の全部・所有をやめた後も約束の枝で残る・7.2(b) の循環と届き —— 互いに噛み合う 1 組なので一緒に採るか採らないか）、**項 B = ⑤**（約束の相手に下流の顧客 —— 範囲を新しく広げる政策の判断で、受け手に広く献呈者に重い。承認済みの型に在るかの前例が要る）。束ねると、⑤ に反対の人が A の技術の直しまで止め、A に賛成の人が ⑤ の広げを黙って通すことになる。

**前例（採掘・2026-12-05・アーカイブで確かめた。写しは PR 7571 で置いた）**:
- **項 A**: (1) 承認済みのライセンスで、許諾と不主張の約束を**別の範囲**で持つ形は **0** —— GPL-3.0 §11 は逆に 2 つを 1 つに束ねる（*"A \"patent license\" is any express agreement or commitment, however denominated, not to enforce a patent (such as an express permission to practice a patent or covenant not to sue for patent infringement)."*）。Apache §3・MPL-2.0 2.1(b) は許諾だけで、約束の枝を持たない —— 枝を分けるのは承認済みに無い一歩先の形（逆側に書く）。(2) 決める側が *owned or controlled* と *licensable* の違いを論じた文は実質 0 —— 近いのは Rosen 氏 2012-02-20（CC0 の審査）*"A patent is owned or licensable by the distributor of the software."*（`rounds/2012-02-license-review-cc0-submission-patent-statements-observed.txt`）が 2 つを並べて扱う文と、Smith 氏 2016-01-21（BSD+Patent）の時点（*"already acquired or hereafter acquired"*）の文。排他的に許諾済み・共有の請求項を論じた決める側の文は 0。共有者が自分で訴えない約束に同意が要るかの法源は写しの中に無い —— 73 条 3 項は許諾・専用実施権の設定・持分の譲渡・質権を挙げ、不行使の約束を名指さない（その読みは法源でなく我々の読み）。(3) 所有をやめた後も所有していた時の請求項が残る形は、承認済みの文で 0 —— 時点の語は「後に得たもの」の側だけ（GPL-3.0・BSD+Patent・MPL）。譲渡の後に残るかは本文でなく法が決める（UrhG 33 条・特許法 99 条・17 U.S.C. 205 条 (e)・英 s.33・CPI L613-9 —— どれも写しが在る）。
- **項 B**: (1) 承認済みのライセンスが下流の受け手を名指す形は **在る（有利）** —— GPL-3.0 §11（OSI への提出の通 `rounds/2007-06-license-discuss-gplv3-dibona-submission-patent-downstream-recipients-observed.txt`・DiBona 氏 2007-06-29） *"then the patent license you grant is automatically extended to all recipients of the covered work and works based on it."* と *"to extend the patent license to downstream recipients."*。(2) 決める側が下流・消尽を論じた文: Smith 氏 2025-02-10（MGB・`rounds/2025-02-license-review-mgb-smith-cannot-contract-around-patent-exhaustion-observed.txt`）*"if you can't contract around patent exhaustion, I don't see that you could contract around patent exhaustion of equivalents"*、Smith 氏 2025-09-29、GPLv3 の第 3 討議草案の理由書（FSF・2007）の文 *"To the extent that they are grounded in legal doctrines of patent exhaustion or implied patent license, such limits necessarily will vary substantially across jurisdictions."* —— Fontana 氏が 2026-08-15（OpenMDW の審査）に GPLv2 の限りの話として引いた（本人の地の文ではない・通の中の年は "March 2027" と書かれ、2007 の書き誤りと読める・`rounds/2026-08-license-review-openmdw-fontana-exhaustion-implied-license-vary-observed.txt`）。消尽は法域で違うので、下流の保護を消尽に任せず約束で名指す項 B の向きを支える。逆側: Smith 氏は米国では消尽を契約で外せないと書く —— 米国では項 B が無くても下流は消尽で守られうる。(3) 法源: 知財高裁 2023-10-04（`rounds/2026-11-19-jp-ip-high-court-2023-10-04-r3-ne-10061-non-assert-snapshot.txt`・判決要旨の片）*「実施許諾契約においては特許権侵害の排除及び予防は特許権者である一審被告が行うこととされており、不起訴の合意に関する条項もないから、」*・*「一審被告は、実施許諾契約に基づき、一審原告が販売した機械装置により本件の特許権を実施して生産された当該製品に対し、本件の特許権を行使してはならないとの義務を負うと解することはできない。」* —— 不起訴の条項の無い許諾から、許諾を受けた者の装置で作られた下流の製品への行使を妨げる義務を導かなかった。逆側: 判決の全文でなく要旨の片で、事案は米国特許の行使。

**反例（ドシエ・2026-12-05）**: (1) **約束の枝だけの請求項で困る場面が 2 つ在る**。(a) 下流の顧客 —— 受け手 A が 2.3 の行為で装置を作り顧客 B に売る。B は装置を使うだけで、この献呈の許しを行使する者（1.4 の You）に当たらない読みがある。許諾の枝なら消尽が B を守るが、約束の枝だけだと、約束から消尽を生じさせる読み（米 TransCore —— 写しは無い）は日本・ドイツで確かめが無く、知財高裁 2023-10-04（`rounds/2026-11-19-jp-ip-high-court-2023-10-04-r3-ne-10061-non-assert-snapshot.txt`）は、不起訴の条項の無い許諾から下流の第三者への権利行使を妨げる義務を導かなかった —— 本文が明示しない保護を裁判所は補わない向き。(b) 後の譲受人 —— ① で許諾を control の請求項に限ると、所有するが許諾できない請求項は「Section 2.3 が届く Patent Claim」でなくなり、7.2(b) の列から外れる。売られた後の持ち主は 7.2(b) にも縛られない。(2) **① と ③ の時点が割れる（L1）** —— ① の control を受け手の行為の時に測ると、譲渡や licence-in の終わりの後の行為には許諾が無い。T195 の 2.4 は許諾が適用の時に在ると言う —— どちらの時点で測るかで許諾の有無が割れる。(3) 共有者の約束 —— 73 条 3 項の語（専用実施権の設定・通常実施権の許諾）に約束は無いので、本文の読みは語の上で立つ。逆側: 公衆への不行使の約束が実質の許諾として 73 条 3 項に当たると読まれる余地 —— 当たっても、約束は共有者自身を縛る契約の効果として残り、他の共有者は単独で行使できる（受け手の守りは約束した共有者の分だけ）。米 35 U.S.C. 262 は共有者が同意なしに許諾できるので、① の control は米国の共有者に成り立つ —— 許諾の枝が米国で広く日本で狭い（法域で分かれるのは正しい結果）。

**反例を受けた本文の見直し（2026-12-05）**: (a) を 6 つの語の組にする。① は時を名指す: *"a Patent Claim that the Dedicator controls when the licence arises"*（適用の時。後に取得した請求項は取得の時）—— ③ の「所有をやめた後も Patent Claim のまま」は約束の枝と 7.2(b) の届きだけを保ち、新しい行為への許諾を約束しない形になる。⑤ 2.5(b) の約束の相手を *"against You, or against anyone who obtains, directly or indirectly, anything made by an act that Section 2.3 describes"* へ広げる（下流の顧客 —— 知財高裁 2023-10-04 の向きに本文の明示で答える）。⑥ 7.2(b) の列を *"a Patent Claim that Section 2.5(b) reaches"* へ（約束の枝の全部を覆う —— 売られた後の持ち主も縛る）。推しは (a)（6 つの組）のまま。

**反例の 2 巡目（ドシエ・2026-12-05）と直し**: **② は因果の限りを落としていた** —— いまの 2.5(b) の *"any Patent Claim that Section 2.3 reaches, in respect of any act that Section 2.3 describes"* は、*that Section 2.3 reaches* が 2.3 の因果の限り（(a) Work の中身が原因の侵害・(b) Work が教える・学ばれた特徴）を運んでいる。② で所有する請求項の全部を入れるために *that Section 2.3 reaches* を外すと、因果の限りも落ちる —— 下流の顧客 B が自分で足した機能で献呈者の無関係の特許 X を侵害しても、B の使用は「2.3 の行為」（派生した物の使用）なので約束が X に届き、⑤ がそれを下流まで広げる。⑤ そのものは行為で限られているが、行為の側では限りが効かない（改造した物の使用もまだ派生した物の使用）—— 限りは「届く請求項」の側に在る。**② を直す**: *"any Patent Claim that an act Section 2.3 describes would infringe as paragraph (a) or (b) of Section 2.3 states"* —— 因果の限りを control と切り離して約束の枝に残す（所有するが許諾できない請求項も入り、因果の外は入らない）。⑥ の 7.2(b) の *"a Patent Claim that Section 2.5(b) reaches"* も、この ② の形なら因果の限りを持ったまま揃う。測り: ② の新しい語と 2.3 の (a)(b) の往復（L3）が 1 つ増える —— そろえ残しに数えてもらう。逆側を足す: ⑤ は約束の相手を You の外へ広げる —— 7.4 の受益者の範囲（*anyone Section 2.4 names*）と並ぶ 2 つ目の列になる（揃えるなら 2.4 の列に「2.3 の行為で作られた物を得た者」を足す形も測る）。語数は ① の時の句・⑤・⑥ で増える（B3・測りで）。
**測定（機械層・2026-12-05・基は PR 7565 の後の 1.6 草案・`measure_clause_overlap.py --compare`）**: 項 A（①②③④⑥）**+59**（① +9・② +13・③ +27・④⑥ +10）/ 項 B（⑤）**+17** / A+B **+76**。重複: A −1・B ±0。そろえ残し・全称の句・許可の声は 0。guard: ② で 468u の目印 1 つ（§2.5 *any Patent Claim that Section 2.3 reaches*）が消える —— 採るなら機械層が句の一覧を合わせる。scan_draft_integrity: 未定義・宙づり・名詞の無い参照・優先の文・保全・義務の形は増えない。道具の盲点: ② の *as paragraph (a) or (b) of Section 2.3 states* を中身を借りる参照として読まない —— この L3 の往復は人が読む。**割れ 4 つ（機械層）と本文の直し**: (a) ② は 2.3 の (a)(b) を借りるが、(a)(b) は柱書を受ける断片で、① の後の柱書は *controls when the licence arises* を持つ —— ② が柱書の control も運び、許諾できない請求項が約束からも外れる読み（② の狙いが消える）。→ ② の末に *", whether or not the Dedicator controls it"*（+7）。(b) ③ だけが *solely or jointly* を言い、1.7 第 1 文の *owns* が単独の所有に限るという対比の読み。→ 第 1 文を *"owns, solely or jointly, or controls"*（+3）。③ は ① と一緒でなければ噛み合わない（① が無いと 2.3 がもう持たない請求項を許諾する形）—— 項 A を束ねる理由。(c) ① の *when the licence arises* は、いまの 2.4 が許諾の生じる時を言わないので、適用の時か受け手ごとの時かで割れ、後に取得した請求項の時も決まらない（§40 の注は本文に無い）。→ ① を *"controls when this Dedication is applied or, for a claim the Dedicator acquires later, when the Dedicator acquires it"*（① より +11 前後）。T195 の 2.4 の 1 文（適用の時に全ての者について）と組むと揃う。(d) 項 A は直しを入れて +80 前後（測り直し）。
**採否（合議・議題 89・2026-12-05・5 / 0 / 0）**: **項 A（①②③④⑥⑦）と項 B（⑤）を採った**。本文の最終形: ① *"controls when this Dedication is applied or when the Dedicator later acquires or first controls it"* —— 決定の *acquires* だけでは、後に licence-in で初めて支配する請求項を拾わないので *or first controls* を足した。② は因果の限りを残し *whether or not the Dedicator controls it*（ドシエの条件）。⑤ は下流の取得者への約束を *in respect of that thing* に限った —— 限りが無いと、その者の他の製品にまで約束が及ぶ。7.4 の列に同じ句（ドシエの条件）。逐条に: ③ は約束で譲受人を縛らず、7.5 と 7.4 の組の献呈者への請求になるだけ（採掘）・共有の請求項は特許法 73 条 3 項で同意が無ければ 2.3 の外、2.5(b) は届く（有利）・約束は他の共有者を縛らない。errata E91 を閉じた。語数: 項 A +61・項 B +37（草案の本文の split）。

## 41. T216 —— 2.4 の *perpetual* と 2.1 の存続期間の語: 同じことを 2 つの言い方で書き、仏 Code civil 1210 の「永続の約束」と読まれうる（束 L の L4・法の隙の読み 1 回目 席 2 H2・採掘・2026-12-05・本文 28）

**文（1.6 草案）**: 2.1 *"The Dedicator irrevocably surrenders all Covered Rights, for their full term and any extension, restoration, or revival of it, …"*、2.4 *"The licences in Sections 2.2 and 2.3 are worldwide, royalty-free, non-exclusive, irrevocable, perpetual, sublicensable, and transferable."*。

**隙**: (1) 仏 Code civil 1210 *"Les engagements perpétuels sont prohibés."* と 1211（期間の定めの無い契約は各当事者がいつでも終えられる）—— 2.4 の *perpetual* は、期間の定めの無い永続の約束と読まれ、通知で終えられる契約へ落とされうる（席 2 H2・写しは PR 7536）。(2) 本文の中で、放棄（2.1）は存続期間の語で、許諾（2.4）は *perpetual* で書く —— 同じ「権利が続く限り」を 2 つの言い方で言うと、違う長さと読ませる。

**前例（採掘）**: GPL-3.0 §2 *"All rights granted under this License are granted for the term of copyright on the Program, and are irrevocable provided the stated conditions are met."*（PR 7571 の写し）—— 存続期間の語で書く承認済みの形。逆側: Apache-2.0・BSD+Patent は *perpetual* のまま承認されている。決める側の議論は 0。

**形**:
- (a) 2.4 を *"The licences in Sections 2.2 and 2.3 are worldwide, royalty-free, non-exclusive, sublicensable, and transferable, and are irrevocable for the full term of each Covered Right and Patent Claim they reach and any extension, restoration, or revival of it."* へ（語数は測りで）—— 2.1 と同じ存続期間の語に揃え、*perpetual* を消す。*each right they reach* だと 2.3 の届く請求項（Patent Claim）を「権利」と読まない余地がある（ドシエの反例 (1)）ので、2 つを名指す。
- (b) *perpetual* を残し、*"for the full term of each right they reach"* を足す（両方を持つ）。
- (c) 変えない。

**本文の推し（合議にかける）**: **(a)**。理由: (1) 2.1 と 2.4 が同じ長さを同じ語で言い、違う長さの読みが消える。(2) 期間が「各権利の存続期間」と定まるので、期間の定めの無い永続の約束（1210・1211）の読みの足場が細る —— GPL-3.0 §2 の承認済みの形。(3) 特許の許諾は特許の存続期間で終わるのが法の帰結で、*perpetual* はそれ以上を約束していない —— 効果は同じ。

**逆側（同じ重さで）**: (a) 承認済みの多数（Apache-2.0・BSD+Patent・MIT 系）の *perpetual* から離れる —— 「承認済みの語から離れた」と読まれる費用。1210 が知財の許諾に当たるかは法の問いで、写しからは決まらない（台帳の (ii) の行 —— 当たらなければ (a) の利得は本文の中の揃えだけ）。存続期間の後も続く約束（2.5 の約束・7.1）とどう並ぶかを逐条で書く（約束は権利が消えれば対象が無い）。(b) は 2 つの言い方を両方持ち、割れを増やす。

**反例（ドシエ・2026-12-05）**: (1) 立つ（小）—— *each right they reach* は、2.3 が届く *Patent Claim*（請求項）を「権利」でないと読む余地がある。読みが割れても特許権の期間で同じに落ちるが、語で閉じるなら *each Covered Right and Patent Claim they reach* —— (a) をこの形に直した。(2) 弱い —— 国ごとに先に切れる権利は、切れた国で公有になり許しが要らなくなるだけで、満了を撤回と取り違えても受け手に害は無い（存続期間を言わない *perpetual* の方が、権利の無い国で何を許すのかという空の問いを残していた）。逐条に 1 行（「期間の満了は撤回でない。満了した所では許しが要らない」）。(3) 支える材料 —— 仏 1210 条の読みでは、権利の存続期間を期間とする約束は期限のある約束で「永続の約束」に当たらない読みが強い（条文の語からは決まらない —— 台帳 LH-7 は開いたまま）。T216 はその読みに語で乗る。(4) 小さい穴 —— EU の補充的保護証明書（SPC）は特許と別の権利として与えられるので、*any extension … of it* に入るかが割れうる。1.12 に *"and a supplementary protection certificate"* を足す形を (d) として並べる（医薬・農薬の特許を持つ採用者は少ないので、採らない判断もありうる —— 推しは逐条に割れを書くだけ）。(5) 並び —— 2.5 の約束と 7.1 の *made irrevocably* は期間を言わないが、権利が尽きた後は約束の対象が無いだけで食い違いではない。2.6 の同意は議題 86 A の *at any time, including after the Dedicator's death* が期間を受け、2.4 の語に掛からない（T216 の影響の外）。
**測定（機械層・2026-12-05）**: (a) **+22**・重複 +1（2.1 と同じ 4 語の連なり —— 揃える向き）。468u の目印は消えない。**割れ（機械層）**: *revival of it* の *it* は、*each Covered Right and Patent Claim*（each の配分で単数）に掛かる読みと、*the full term* に掛かる読みに割れる。**2.1 の同じ句 *for their full term and any extension, restoration, or revival of it* はもう割れている**（*their* が複数なので、単数の *it* の先行詞は *full term* しか無い）—— T216 は 2.1 に揃える向きだが、割れも一緒に写す。→ **(a′)** 両方を直す: 2.4 は *"… and any extension, restoration, or revival of that right or claim"*、2.1 は *"… for their full term and any extension, restoration, or revival of any of them"*（語数は測りで）。推しを (a′) に替える。
**採否（合議・議題 89・2026-12-05・5 / 0 / 0）**: **(a′) を採った** —— 2.4 は *each Covered Right and Patent Claim they reach*（ドシエの条件）と *revival of that right or claim*、2.1 は *revival of any of them*。逐条に「期間の満了は撤回でない・満了した所では許しが要らない」（ドシエ）。(d)（SPC）は採らず、割れを逐条に書くだけ。語数 +27。

## 42. T217 —— 対象の並び（Work・派生物・Result）が 5 つの形で 12 回出る: 1 つの定義の語に寄せるか（束 4 の最初の試作・台帳 LH-57・LH-5・2026-12-05・本文 28）

**文（議題 87 の後の 1.6 草案・機械層の数え）**: *of the Work or of any Result* ×5（2.5(a)(d)・4.1・4.4・5.1・5.4・8.2 —— 6 条の族）、*the Work or any Result* ×2（9.1）、*the Work, anything derived from it, or a Result* ×3（2.4・2.6・7.4）、*… and any Result* ×1（2.3）、*the Work or anything derived from it* ×1（2.3(a)）。

**隙と長さ**: (1) 長さ —— 1 つの定義の語にすると約 −39 語（機械層の見立て・束 4 で一番大きい 1 つ）。(2) 台帳 LH-57（L2・L3）—— 9.1 の有利な読みの規則は *As to the Work or any Result* で派生物を持たず、2.3・2.4 の並びの *anything derived from it* について有利な読みが及ぶかが割れる。LH-5（2.6 の受け手の列 —— T191 で閉じた）と同じ型。(3) 機械層の逆側 —— 5 つの形は範囲が違い、1 つの語に寄せると派生物を持たない形の条（9.1・4.1・5.1 ほか）が派生物まで広がる。

**条ごとの読み（本文 28）**: 派生物を持たない形が意図して狭いかを 1 つずつ —— 2.5(a)(d)・5.1・5.4・8.2 は「Work か Result の**使用**」を言う。派生物の使用は、派生物が Work の一部を含む限り Work の使用で、含まない部分は Dedicator の権利の外（1.3・6.1）—— 派生物を名指しても名指さなくても範囲は同じと読める。4.1・4.4 は「Work か Result について条件を課さない」—— 受け手が派生物に加えた自分の部分に、献呈者はそもそも条件を課せない。9.1 は「Work か Result について最も広く読む」—— 派生物を名指さない理由は見当たらない（LH-57 の割れは意図でなく、Result の語が入った 1.5 で並びを揃えなかった残り）。

**形**:
- (a) 1.2 に定義の 1 文を足す: *"The Work, anything derived from it, and any Result are together the "Covered Material"."*（仮の語・語数は測りで）—— 12 か所を *Covered Material* に替える（反例を受けて (a′) へ —— 下の見直し）。派生物を持たなかった条は派生物まで名指す（上の読みでは範囲は同じか、LH-57 を閉じる向き）。
- (b) 寄せずに、9.1 の 2 か所だけに *anything derived from it* を足す（+8 前後）—— LH-57 を閉じ、長さは減らない。
- (c) 変えない。

**本文の推し（合議にかける）**: **(a)**、(b) を並べる。理由: (1) 長さの一番大きい 1 つ（約 −39 語）で、束 L で足した +181 の 2 割を取り返す。(2) 5 つの形の違いを読む余地（LH-5・LH-57 の型）が、1 つの語で全部消える —— 法的な隙を閉じる向き（議題 81）と長さ（B3）が同じ向きに働く珍しい 1 つ。(3) 条ごとの読みでは、派生物を名指すことで範囲が変わる条は 9.1 だけで、そこは割れを閉じる向き。

**逆側（同じ重さで）**: (a) 新しい定義の語が 1 つ増え、読み手は 1.2 と各条を往復する（承認済みの多くは *the Work* と *Derivative Works* を別に定義する —— Apache-2.0）。*Covered Material* は 1.6 の *Covered Rights* と語が似て、権利と物を取り違えさせうる（語は測りと反例で選ぶ）。4.1・4.4 で派生物を名指すと「受け手が派生物に加えた自分の部分にも、献呈は条件を課さないと言う」—— 献呈者の権利の外の物について語る形になり、6.1（他人の権利に影響しない）と並べて読ませる種。2.5(a) の Covered Right の主張を派生物の使用にまで名指すと、派生物の受け手の権利（受け手が自分で書いた部分）を献呈者が主張しない約束と読む余地 —— 献呈者はその権利を持たないので実害は無いが、文の上では奇妙。468u の効果の根拠の句（2.4・2.6 の並び）を落とさないか `--guard` で見る。

**反例（ドシエ・2026-12-05）**: (1) **2.5(d) は範囲が変わる** —— *"treats a use of the Work or of any Result … as wrongful … by reason of its being such a use or of what the Work contains"* に派生物を足すと、fork を作った者が足した部分（献呈者の私的な情報を足して晒す・献呈者の声を合成して足す）でその fork の頒布を違法とする請求が、*by reason of its being such a use* の肢で約束に入ると論じる足場ができる —— 9.1 で広い読みが勝つ。虚偽の言明は 5.4(b) が外すので名誉毀損は外れるが、真実の私的情報・声のプライバシー・パブリシティは外れない。2.5(d) の請求の根は *what the Work contains* に在るべきで、派生物の足した部分は献呈者の手の外。2.5(a)・5.1・5.4・8.2 は実害なし（Covered Rights は Work の中の権利だけ・8.2 は献呈者の責任の制限が広がる向き）。(2) 4.1・4.4 は無害だが、公有や許しを述べる文（2.1・2.2）に新しい語を入れないこと —— 置き換える箇所を条ごとに先に固定して測る。(3) 語 —— *Covered Material* は *Covered Rights* と 1 語違いで「Covered Rights の対象の物」と読ませる（実際は受け手の足した部分を含む —— 台帳 LH-49・LH-50 の隣の L2 の型）。候補は *Work-Based Material*、または名を作らない言い方。

**反例を受けた本文の見直し（2026-12-05）**: 推しを **(a′)** に替える —— 置き換える箇所を先に固定し、**2.5(d) は今の *the Work or of any Result* のまま**（請求の根を *what the Work contains* に保つ）。2.1・2.2 には入れない。語は *Work-Based Material*（仮・測りと 2 巡目の反例で決める）。置き換える箇所: 2.3・2.4・2.6・7.4 の並び（派生物と Result を含む形・同じ範囲）、2.5(a)・4.1・4.4・5.1・5.4・8.2 の *of the Work or of any Result*（派生物を足しても範囲が変わらないとドシエと本文が読んだ所）、9.1 の 2 か所（LH-57 を閉じる向き）。−39 の見込みは 2.5(d) を外した分だけ減る（測り直し）。逆側に、定義の語が 1 つ増え読み手が抱える語が増える費用を −39 前後の得と並べて書く。
**測定（機械層・2026-12-05・(a) の形 —— 2.5(d) を外す前・名は *Covered Material*）**: **正味 −33 語**（定義の文 +14 を引いた後）・重複 −23・そろえ残し 0。**取りこぼし 2 か所**: 5.1 と 8.2 に読点つきの *of the Work, or of any Result* が残る —— 替えるなら 14 か所。**目印の消え**: 468u 3 句（2.3・2.6・5.4）と 468d 1 句（§4）—— どれも効果は同じ範囲かそれより広いので、採るなら目印を新しい語の形へ合わせる（機械層が採用の PR に足す）。**scan_draft_integrity**: (J) 並びの包含 3 → 1（残るのは 1.6 ↔ 6.4 の privacy の並びで T217 の外）—— LH-5 と LH-57 の型は消える。(B) の新しい大文字の語は定義の形を道具が読まない誤検出。**(a′) の測り（機械層・2026-12-05）**: 置き換え 14 か所（2.3 ×2・2.4・2.5(a)・2.6・4.1・4.4・5.1〔読点つき〕・5.4・7.4・8.2〔大文字の *OF THE WORK OR OF ANY RESULT*〕・9.1 ×2）、2.5(d)・2.1・2.2 は触らない、定義は 1.2 の末尾に *"… are together the "Work-Based Material"."*。**正味 −36 語**・重複 −22・そろえ残し 0。目印の消えは (a) と同じ 4 句（機械層が採用の PR で新しい語へ合わせる）。並びの包含 3 → 1、並びの後ろの修飾は 3 のまま。**2.5(d) の書き分け**: 道具の欄には出ない。同じ 2.5 の中で (a) が新しい語、(d) が *the Work or of any Result* と書き分けるので、(d) が派生物を意図して外すと読む方が強い（書き分けが意図の証拠になる）—— 逐条に「派生物で足された中身を理由とする請求を約束に入れないため」と 1 行。逆側（機械層）: 書き分けが「(d) で守られる受け手は派生物の受け手を含まない」とまで読まれると、派生物の受け手が 2.5(d) の約束の外に落ちる —— 約束の範囲（*a use of the Work*）と守られる人（You）は別なので、逐条の 1 行に「受け手の範囲は変えない」も書く。残る族は 15。T217 の後に残る族は 16（上位は *under a right of privacy, publicity, or personality*・*to the fullest extent the law permits*・*The Dedicator covenants not to assert*・*copy of the Work that has been made available*・*The work is provided as is, without warranty*）—— 束 4 の次の試作の材料。
**採否（合議）**: —（待ち。束 L 第 2 部と T215・T216 の後・束 4 の議題）

## 43. T218 —— 効果を運ばない文と句を消す（束 4 の 2 つ目の試作・ドシエの目利き・2026-12-05・本文 28）

**材料**: ドシエが起こした読み手（opus・本文と 1.5 の CHANGELIST の消した語の型だけを渡した・門とは別）は 76 行を挙げ、うち「失うもの無し」31 行。ドシエが決定・errata・台帳に当て直すと **13 行は失うものが在った**（10.7 全文は 4.1 と 10.5 の自己矛盾を解く唯一の文 —— 台帳 LH-63、8.2(b) は T210 の穴そのもの、6.1 の消尽・2.4 の *or acted*・6.4 の立場の限りは合議で入れたばかり ほか）。審査者が探す語（2.2 *for any purpose whatsoever*・4.2 第 2 文 ほか）は別の欄。安全に残るのは 13 行・108 語（`acd-compact/tools-657c/bundle4-inert-spans-1205.md`）。

**本文 28 の当て直し（由来の `git log -S` と外向きの引用の数え・2026-12-05）**:

| # | 条 | span | 語 | 由来 | 外向きの引用 | 本文の判断 |
| --: | :-- | :-- | --: | :-- | :-- | :-- |
| 1 | 1.2 | *including software, documentation, data, and media* | 6 | 1.5 の述べ直し（T143〜T146） | 1.5 の読みの冊だけ | 消す |
| 2 | 1.3 | *Succeeding the Dedicator, or* | 4 | **1.5 の議題 17・18（e4）で意図して入れた** —— errata E98 の場所 | errata-2・1.5 の冊・門の報告 | **理由を確かめてから**（承継人は 7.2(a) で名指されるが、入れた理由が「承継しても自分の物の Dedicator にならない」を承継そのものについて言うことなら残す） |
| 6 | 1.6 | *now or in future,* | 4 | 1.0 から | 13 冊（1.4・1.0 の記録） | 消す（*holds or may come to hold* と *whether or not presently known or subsisting* が受ける）—— 外向きの引用は 1.0・1.4 の版の文として正しいまま |
| 9 | 1.8 | *parameter set, weight, embedding,* | 4 | 1.0 から | 24 冊 | **残す** —— 効果は無い（どれも data）が、AI のモデルを扱う採用者と審査者が探す語（B10 の新しさの説明の足場） |
| 20 | 2.2 | *and sublicense* | 1 | 1.0 から | 5 冊（SUBMISSION-MATERIALS は 1.4 の文） | 消す（2.4 *sublicensable*）—— 逆側: MIT 型の許諾の列を見慣れた読み手は *sublicense* を許諾の列に探す |
| 33 | 3.2 | *You need not determine which parts of the Work are so generated, and no permission given here depends on the answer.* | 21 | 1.4 §9.3 の残り | 1.5 の試作の冊だけ | 消す（4.1 と 1.2 が受ける）—— 逆側: 機械生成の部分の判定の負担を受け手に負わせないことを明示する唯一の文で、AI 生成のコードを含む Work の受け手が探す |
| 34 | 3.2 | *Where a right this Dedication reaches subsists, or is later held to subsist, this Dedication applies to it.* | 18 | **1.3 の errata E35〜E38 の直し（d624df84）で意図して入れた** | 1.5 の試作・jurisdictions-sources（PR 7693 が 1.5 §3.2 の文として逐語で引く —— 1.5 の版を名乗るので照合は 1.5 に当たる） | **理由を確かめてから**（E35〜E38 のどれの直しか） |
| 38 | 4.3 | *including terms incompatible with this Dedication* | 6 | 1.4 以前 | 0 | 消す（*on any terms You choose* が受ける） |
| 39 | 4.3 | *Those terms govern what You give and do not narrow what the Dedicator gives.* | 14 | 1.5 の述べ直し | errata-2・1.5 の読みの冊 | 消す（2.4 の新しい文 *whoever supplied the Work* が受ける —— 議題 87 の後で重なった・ドシエの (c) 型） |
| 41 | 4.4 | *including for attribution or citation,* | 5 | **1.5 の議題 24（7 回目の読みの M1〜M4・M8）で入れた** | 0 | **理由を確かめてから** |
| 56 | 6.4 | *Section 2.5(d) is a promise not to assert; it grants no such permission.* | 13 | 1.5 の述べ直し（T146 —— 他の条を説明する文） | 1.6 の試作・台帳・against-2 | 消す（第 1 文が 2.5(d) を含む文書全体に掛かる）—— 逆側: against-2 と台帳の引用の行を直す |
| 57 | 6.5 | *Section 6 imposes no condition upon You, and,* | 6 | **1.5 の議題 19・21（h2）で入れた** | 1.6 の試作だけ | **理由を確かめてから**（4.1 が受けるが、6 の中の制限の文が条件と読まれる読みを閉じるために置いたなら残す —— T202 と同じ条） |
| 59 | 7.1 | *and that reliance is its purpose* | 6 | 1.4 以前（1.4 §6.5・§12.3 の目的の文と同型） | 1.6 の試作の 2 冊目だけ | 消す（*intending that others rely on it* が受ける —— Restatement 90 条の型の禁反言は依拠の意図で足りる） |

**形**:
- (a) 「消す」の 8 行を消す（#1・#6・#20・#33・#38・#39・#56・#59 —— 75 語）。理由を確かめる 4 行（#2・#34・#41・#57 —— 33 語）は、由来の commit の理由が立たないと確かめた行だけを足す。#9 は残す。
- (b) 13 行を全部消す（108 語）。
- (c) 消さない。

**本文の推し（合議にかける）**: **(a)**。理由: (1) 目利きの読み手が「失うもの無し」とした行の 4 割は、決定・errata・台帳に当てると失うものが在った —— 残る 13 行にも同じ確かめを掛けると、4 行は意図して入れた語だった。理由を確かめずに消すと、同じ型の取り違えになる。(2) (a) は確かめ済みの 75 語を先に取り返す（束 L の +181 の 4 割）。

**逆側（同じ重さで）**: 効果を運ばない語にも、読み手が探す働き（#9・#20・#33）がある —— 長さ（B3）と読み手の探しやすさの張りで、消すと「明示が無い」と読まれる余地を作る。#33 は AI 生成の部分の判定の負担を受け手に負わせないことの唯一の明示で、消すと 4.1 から導くことになる。外向きの冊が 1.6 の文として引く所（#56 の台帳・against-2）は同じ PR で直す。**台帳 LH-63**: 10.7 は消さない（4.1 と 10.5 の自己矛盾を解く唯一の文 —— 束 4 で 10.7 を削る案が出たら止まる）。

**4 行の由来の当て（ドシエ・2026-12-05）**: **#2 は残す** —— 議題 18 の T160（1.5 の試作の冊）: 末文を否定形にしたのは、肯定形だと管財人・相続人に Dedicator の地位を与え、別の否定形だと権利を 1 つ譲り受けた人の自分の寄与まで消したから。語を消しても 7.2(a) が *successors* を名指すので効果は同じだが、そこは 1.5 の門の HIGH（E98・合併した会社の特許）の場所で、消すと読み手は 1.3 と 7.2(a) を往復して「承継」を拾うことになる（L3）—— 4 語の得より明示を採る。**#34 は消せる（逆側つき）** —— 由来は errata E72（1.4 で閉じた）: 1.0〜1.3 の「Sections 3 to 8 and 12 apply to it in full」が、残りの条は権利の在る所でしか働かないという反対解釈を招いた。E72 が退けたのは他の条を名指す形と列だけを消す形で、文を全部消す形は論じていない。いまの 3 つの定義はどれも将来の語を持つ（1.6 *may come to hold … whether or not presently known or subsisting*・1.7 *now or at any later time*・1.5 *now or in future*）ので、1.5 の試作が「重複と判定しない」とした理由（*a right this Dedication reaches* は Covered Rights より広い）は定義で答えられる。逆側: 3.2 第 1 文の *asserts none in it* だけが残ると、機械生成の部分を「献呈者が権利を主張しない = 献呈の外」と読む余地 —— 定義の将来の語が受けるので効果は同じだが、一覧の項に E72 の由来と並べて書く。**#41 は残す** —— 由来は 1.4 §10.3 の *including a request for attribution or citation*（1.5 で語を縮めた）。法の効果は *however phrased* と 4.1 で同じだが、学術のデータ・科学の成果物で最も多い「引用してほしい」の依頼を名指す、採用者と審査者が探す句（#9 と同じ扱い）。**#57 は今は残す** —— 議題 86 C（T202）で 6.5 を採ったばかりで、採った文の一部を消すのは議題が要る。6 の見出しが *LIMITS* で、6.3 を「You への行為の制限」と読む読み手に節の中で答える文。

**由来を受けた本文の見直し（2026-12-05）**: 推しを **(a′)** に —— 確かめ済みの 8 行（75 語）と #34（18 語）の **9 行・93 語**を消す。#2・#9・#41・#57 は残す。#6 と #34 は「1.6 の定義の将来の語が受ける」で揃う（同じ理由で消す 2 つ）。
**測定（機械層）**: —（待ち。8 行を消した形の `--guard`〔468u・468d の目印〕と正味の語数）
**採否（合議）**: —（待ち。束 L 第 2 部と T215・T216 の後・束 4 の議題で T217 と並べる）

## 44. T219 —— 議題 87 の採用が残した食い違い 3 つ: 10.1 の例の通知・10.4 の特定の約束・7.4 と 7.2（束ごとの比べ読み 席 B・2026-12-05・本文 28）

**材料（束ごとの比べ読み・統合が 01:38 UTC に起動・席 B の先渡し・門には渡さない）**:
- (1) **HIGH**: 10.1 の例の通知に、1.11 が求める「提出物は特許の許諾を含めて献呈される」の文が無い。例のとおりに通知を置いた場では外からの寄与が Contribution に当たらず、寄与者の許諾が生じない。議題 87 の T196 で 1.11 を変えたとき、例を追わなかった。10.4 の特定の約束も「別段の表示か 1.11 の除外」だけで、この場合（場の通知に明示が無く Contribution にならなかった提出物）を拾わない。
- (2) **一覧 1.6-12 の不正確**: *"a person who comes into existence after the Dedication is applied is protected by the Dedicator's promise in Section 7.2"* —— 7.4 は受益者が頼れる約束を 2.5・5.1・5.2・5.3 に限り、7.2 を入れていない。8.2(c) が上限なしにした 7.2 の違反の責任を、明示に主張できる人がいない（議題 87 の条件で 7.4 を 2.4 から切った裏側）。

**形**:
- (A) 10.1 の例の通知に 1 文: *"Material submitted for inclusion in this work is dedicated under ACD-1.6, including its patent licence."*（語数は測りで）—— 例のとおりに置けば 1.11 の場の通知になる。
- (B) 10.4 第 2 文の *"or that Section 1.11 excludes"* を *"or that was submitted for inclusion but is not a Contribution"* へ（語数は測りで）—— 1.11 の除外の文に当たる物に加え、場の通知に明示が無く Contribution にならなかった提出物も特定する。献呈者自身の物は「提出された」物でないので入らない。
- (C) 7.4 の約束の列に 7.2 を足す: *"the covenants in Sections 2.5, 5.1, 5.2, 5.3, and 7.2"*（+2 前後）—— 受益者（受け取った人）が、献呈に服させずに譲渡した献呈者の違反を主張できる。一覧 1.6-12 の文は、7.2 の約束が受益者に及ぶことを書く形へ直す。
- (D) 7.2 の最後の文の約束の目的語を *"a Covered Right, or a Patent Claim that Section 2.3 reaches"* へ（+5 前後）—— いまの *"a Covered Right or a Patent Claim"* は、1.7 の Patent Claims（献呈者が持つ・支配する特許の請求項の全部）に及び、2.3 が届かない作品と無関係な特許まで「献呈に服させてのみ譲渡」の約束に入る（比べ読みの両席が独立に HIGH: 席 A「1 つの寄与を授権して献呈者になった雇用者が、貸し手に特許の全体を担保に入れると、作品と無関係な特許まで上限なしの違反」、席 B *"for any Patent Claim, whether or not C 2.3 reaches it"*）。**D は C の前提** —— C だけ採ると、この広すぎる約束を受益者が訴えられる。7.2(b) の *a claim that was a Patent Claim when it was transferred or licensed* は、縛るのが「この献呈に」なので無関係な特許に何も課さない（害は無い）—— 揃えは T215 の ⑥ で。
- (C′) 7.4 は変えず、一覧 1.6-12 の文を「7.2 の約束は献呈者の義務で、受け手が主張できるかは一般法が決める」へ直すだけ。

**本文の推し（合議にかける）**: **(A)・(B)・(C)・(D)**（D は C の前提）。理由: (1) (A)(B) は議題 87 の T196 の決定（場の通知の明示を求める）を本文の中で揃える直しで、決定の向きを変えない —— 例が 1.11 を満たさないのは、本文の中の食い違い（議題 81 の型）。(2) (C) は議題 87 の T195 の目的（献呈者が献呈に服させずに譲渡しない）を実効にする —— 8.2(c) で責任を上限なしにしたのに、それを主張できる人を本文が名指さないのは、約束を半分にする。受益者は 7.4 の列の人（受け取った人）のままなので、議題 87 の条件（7.4 を 2.4 の *Everyone* へ広げない）は保つ。

**逆側（同じ重さで）**: (A) 例の通知が長くなる（B3）。寄与を受け付けない場（個人の公開物）も例の文を写すと、Contribution の規則が働く場だと示すことになる —— 害は無い（寄与が来なければ働かない）が、例の文に「寄与を受け付ける場では」を添えるかは測りと反例で。(B) 献呈者が、自分が受け付けた外の物が Contribution かを判定する手間を負う（1.11 の明示の有無で決まるので判定は易しい）。(C) 献呈者に重い —— 受益者が 7.2 の違反で献呈者を訴えうる（8.2(c) で上限なし）。7.4 の受益者の約束が 1 つ増えるので、第三者のための契約を要する法域（日 民法 537 条）での読みは 2.5 などと同じ限り（台帳 LH-62）。(C′) は 7.2 の約束の実効を一般法に委ねる。

**一覧の直し（単独編集者・同じ採用の PR で・比べ読みの両席）**: 1.5-36（2.6 はいま *a Result* を名指す —— 議題 86 で閉じた差を「名指さない」と書いたまま）、1.5-7（*Everyone who receives* は 2.4 のいまの語を狭く言う）、1.6-13（*Lighter for contributors* だけで、場の通知の外の私信での除外が効かなくなる重い側を書かない）、1.5-17（10.4 の別段の表示の場所の要件を落とす・席 A）、1.6-9（*The same for measures that a third party applies* —— 5.5(b)・5.6 は献呈者が適用する手段だけ・席 B）、1.5-21（8.2 が Result の使用まで責任の除外を広げた件 —— 献呈者自身のモデルのサービスが Result —— を部分しか書かない・席 A）、7.2(b) の *later* が適用の前の譲受人を外すと読める（席 A・LOW —— 1.6-2 が既に書く）。

**反例（ドシエ）**: —（待ち）
**測定（機械層）**: —（待ち）
**採否（合議・議題 88・2026-12-05・5 / 0 / 0）**: **(A)・(B)・(C)・(D) を採った** —— C と D は機械層の測りで 7.5 の形に（7.2 の末の約束を covenants の語で 7.5 に分け、7.4 の列と 8.2(c) は 7.5 を名指す —— 7.4 が 7.2 の (a)〜(d) まで約束と読ませる割れを閉じる）。条件: A は 1.11 の宛先の句を offers の直後へ（dedicated に掛かる読みでは宛先を言わない例の文が 1.11 を満たさない —— 採掘）、B は 1.11 の除外と Contribution にならなかった提出物を並べる（採掘）・vendored の物は拾わない（6.1 が受ける・ドシエ）、一覧に受益者として主張できるかは法域の第三者のための約束の法が決める（LH-62）・包括担保の逆側・承認済みの 7 本に同じ型の約束が無い（新しさの不利・採掘）・約束は献呈者だけを縛る・D は Apache-2.0 §3 の型に揃う、一覧の直し 7 つ（席の名指し）、ADOPTING の段（ドシエ・採用の後）、7.2 を名指す所の 7.5 への追従。

## 45. T220 —— 手元の file に通知を置いただけで「適用」になり、公表の前に全員へ撤回できない許諾が生じると読める（T195 で新しく入った割れ・束ごとの比べ読み 席 B の D2・HIGH・2026-12-05・本文 28）

**文（議題 87 の後の 1.6 草案）**: 10.1 *"To apply this Dedication, place with the material a notice …"*、2.4 *"Everyone holds these licences directly from the Dedicator, … from when the Dedicator applies this Dedication, whether or not that person has yet received any of those things or acted."*、7.1 第 1 文 *"This Dedication is made irrevocably."*（公表を条件にしない —— 第 2 文だけが *"any copy of the Work that has been made available"* に限る）。

**隙（比べ読み 席 B の D2・統合が草案で当てた）**: *"an individual who puts the notice on a diary or health file and changes her mind before release has already licensed everyone, irrevocably"*。10.1 は「通知を置く」ことを適用と言うので、公表していない手元の file に通知を置くだけで適用になる読みが立つ。2.4 は適用の時から全員が許諾を持つと言い、7.1 第 1 文は公表を条件にしない。1.5 の 2.4（*Everyone who receives*）なら受け取る人がいないので許諾を持つ人もいなかった —— **議題 87 の T195 で新しく入った割れ**（本文 28 の採用の追い漏れ）。

**形**:
- (a) 10.1 に *"A person applies this Dedication to material when that person, or another with that person's authority, makes the material available to another person with such a notice."* を足す（反例を受けて (a2′) の *to the public* へ —— 下の見直し）（語数は測りで）—— 「適用」を、通知とともに他人に提供したときと定める。1.3（Dedicator）・2.4（許諾の生じる時）・10.3・10.4 の *applies* が同じ時に揃う。T199（授権による適用）の語と組む。
- (b) 2.4 の時点だけを *"from when the Dedicator first makes material available under this Dedication"* へ（統合の案）。
- (c) 変えない。

**本文の推し（合議にかける）**: **(a)**。理由: (1) 割れの根は「適用」の語が置くだけで足りる点に在り、2.4 の時点だけを直すと、1.3 の Dedicator の地位（約束と 8 の責任の制限）は手元の file に通知を置いた時に生じたまま残る。(2) T195 の目的（譲渡の前に許諾が在ること）は保つ —— 譲渡の前に他人に提供していれば足りる。(3) 10.4 の寄与は提出（他人への提供）で適用するので、同じ定めに乗る。

**逆側（同じ重さで）**: 「他人に提供した」時は事実の争いになりうる（いつ・誰に）—— 1 人に見せただけで適用か、社内の配布は他人への提供か（会社の中の従業員は「他人」か）。手元の file でも、クラウドの共有の設定で他人が読めた時点を提供と読むか。受け手には、適用の時が通知から分からない場面が増える（通知の日付 —— T201 の例の *[date]* —— が足場になる）。(b) は割れを 2.4 でだけ閉じ、1.3 の地位の割れを残す。

**反例の候補（統合・2026-12-05）**: (a) の *"makes the material available to another person"* の *another person* は、会社の Dedicator にとって自社の従業員や業務委託先も「他人」に当たる —— 通知を付けたまま社内のレビューに回した時点で適用、と読める（逆側に書いた社内の配布の場面が、語の上でそのまま適用に入る）。閉じ方の候補: (a1) *"to a person other than one acting on that person's behalf"*、(a2) *"to the public or to those invited to contribute"*（1.11 の場の語と揃う）。どちらにするかは測りとドシエの反例で。本文の見立て: (a2) は 1.11 と同じ語で読み手の往復が少ないが、1 人の相手に私的に渡した物（共同研究者への送付）を適用の外に置く —— 献呈者が 1 人に渡した物に通知を付けていても許諾が生じず、その相手は許しを持たない（受け手に狭い）。(a1) はその相手を入れ、社内の従業員・代理人だけを外す。

**反例（ドシエ・2026-12-05）**: **(a2) を推す**。(a1) の反例 —— 研究者が公表前のデータを通知つきで査読者に送る（雑誌の査読・公表の禁止期間）、会社が ACD の見出しつきのコードを NDA の下の監査人に渡す: (a1) ではその時に全員へ許諾が生じ（2.4）、5.1 の「条件を課さない」と NDA がぶつかる。(a2) の反例 —— 献呈者が友人に私的に送り、友人が通知を信じて広く使う: (a2) では適用が無く、通知が献呈を言うのに許諾が無い。ただ通知は献呈者が置いたもので、受け手が信じた損は 7.1 の信頼でなく一般法の禁反言の問い —— 日記の場面（台帳 LH-64）を閉じる重さの方が大きい。**詰める 1 点**: (a2) の *"or to those invited to contribute"* は 1.11 の場の語の借り物で、招いた外注先が居る非公開のリポジトリに置いた時点で適用になる（閉じたベータで献呈者が意図しない早さ）。*"to the public"* だけに絞ると、1.11 の「招かれた者への場」で受けた寄与が、Work の適用の前に Contribution になるかが割れる。

**反例を受けた本文の見直し（2026-12-05）**: 推しを **(a2′)**: 10.1 は *"… makes the material available to the public with such a notice"*（公衆にだけ）、1.11 は今のまま。閉じたベータの場で受けた寄与は、寄与者が提出の時に 10.4 で自分の寄与を献呈する（場の通知がそう言うのを見て出した）—— Work の適用の時とは別で、寄与者の選んだ早さ。逐条に「Work の適用（公衆への提供）と寄与の献呈（提出）は別の時に起こりうる」と 1 行。逆側: 寄与が先に献呈され Work が後で公衆に提供される間、寄与の受け手（招かれた者たち）は寄与者からの許諾を持つが Work の献呈者からは持たない —— 閉じたベータの中の関係は 1.11 の場の通知と当事者の合意が受ける。

**反例（ドシエ）**: 上の段
**測定（機械層）**: —（待ち）
**採否（合議・議題 89・2026-12-05・5 / 0 / 0）**: **採った（統合の語・本文の最終形）** —— 10.2 の頭に *"A person applies this Dedication to material only when that person, or another with that person's authority, makes the material available, with such a notice, to the public or to someone who receives it neither on that person's behalf nor under an obligation of confidence, or when it is submitted as a Contribution, as Section 10.4 states."*。決定の条件の 4 つ: 置き場所は 10.2 の頭（機械層）、公衆でなく他の人への提供（統合）、他人の通知を渡す場面は E だけが決める（機械層）、10.4 の提出の時（採掘）—— 本文の最終形は、*that that person … places* を足す代わりに **only when**（必要条件）にした。十分条件の形だと、手元の file の場面は 10.2 の *"A notice that a Dedicator places applies this Dedication to the material it identifies"* の読みに残り、T220 の割れが閉じない。必要条件なら、他人の通知を渡す場面で適用を決めるのは第 4 文（E）だけ。*that person's behalf* の *that person* が直前の *another person* に掛かる読みを避けて *someone who receives it neither … nor …* にした。10.4 の提出は同じ文の *or submits it as a Contribution*。**採用の PR の中の直し（ドシエ・統合・2026-12-05）**: 公開のサイトに置いた時点でまだ誰も取得していなければ「受け取る人」が居ず、2.4 の「適用の時から全ての者」が掲載の時か最初の取得の時かで割れる（この形で新しく入った割れ）—— *to the public or* を足して掲載の時に決めた（+4）。取引の契約に守秘の条項が在る顧客への納品は適用にならない（契約が許諾を持つ）を逐条に。守秘の場への寄与（第 2 の肢に守秘の外しが無い —— 議題 87 の T195・T196 から在った割れ）は次の試作の種（台帳 LH-9）。**機械層の読み 2 つ（同じ PR の中で閉じた）**: (1) *or submits it* の主語が直前の *someone who*（受け取る人）とも読める —— 受け身の *or when it is submitted as a Contribution* に（+2）。(2) 10.2 の後ろの *A notice that a Dedicator places applies this Dedication to the material it identifies* は「置けば適用する」とも読め、only when と同じ段で 2 つの時が立つ —— 文の頭に *At the time Section 10.2 states,* を置いて範囲の文にした（+6・*this Section* は 468ab が名指しを求めるので条の番号で・範囲の文の語は 468u の目印のまま残る形）。(3) 範囲の文の次の *If it identifies none, it applies this Dedication to the material it accompanies.* は頭の時の句を受け継がず、識別の無い通知（最も多い形）だけが「置いた時に適用」の読みに残る（機械層）—— 2 文を 1 つにして *…, and, if it identifies none, to the material it accompanies* に（-3・時の句が両方の目的語を支配する）。語数 +60。

## 46. T221 —— 10.2 の「適用のためでなければ」が内心の意図に掛かり、権利者が後から「定型の写しだった」「授権が無かった」と逃げる（束ごとの比べ読み 両席・台帳 LH-41・2026-12-05・本文 28）

**文（1.6 草案）**: 10.2 *"Neither passing on or recording another person's notice with the material it applies to, nor mentioning this Dedication, applies it to anything unless done to apply it."*、1.3 *"A person applies this Dedication when it is applied by that person or with that person's authority."*（議題 87 の T199）。

**隙（束ごとの比べ読み・席 A の 6・席 B の D7・ドシエの突き合わせ `acd-compact/tools-657c/bundle234-matching-1205.md`）**: *unless done to apply it* は、通知を置いた人の内心の意図で決まる形 —— 権利者（共有者・従業員が無権限で通知を置いた後の雇用主・承継人）が、後から「定型の写しを残しただけだった」「適用の意図は無かった」「授権していなかった」と論じて、受け手が頼った通知を外す足場になる。受け手は意図を外から確かめられない。台帳 LH-41（10.2 の内心）と、法の隙の読み 1 回目 席 1 L3 の案「合理的な受け手が適用と理解するなら」が種。

**形**:
- (a) 10.2 の *unless done to apply it* を *"unless done in a way that a reasonable recipient would understand as applying it"* へ（語数は測りで）—— 意図を、受け手から見える外形で決める（契約の解釈の客観の基準と同じ向き）。
- (b) (a) に加えて、1.3 の授権に *"A person who has let a notice stand on material that person makes available is taken to have authorised it."* の型の文（黙認による授権）—— 権利者が自分の提供する物に置かれた通知を放置した場合を拾う。
- (c) 変えない。

**本文の推し（合議にかける）**: **(a)**、(b) を並べる。理由: (1) 受け手が頼るのは通知の外形で、内心で決まる語は受け手に確かめられない判定を負わせる —— T196（場の通知の明示）・T201（通知の名と日付）と同じ「受け手から見える物で決める」向き。(2) 10.2 の目的（他人の通知を渡しただけ・この献呈に言及しただけで適用しない）は、合理的な受け手もそれを適用と理解しないので保たれる。(3) (b) は表見代理・黙認の法を本文で決める形に近く（T199 の逆側で「表見代理は本文が決めない」とした）、強すぎる。

**逆側（同じ重さで）**: (a) 「合理的な受け手」の基準は事実の争い（どの受け手か・何を見たか）を残し、裁判所の判断に委ねる部分が増える。他人の通知を写した物（vendored）を、合理的な受け手が適用と読む外形で渡してしまった人は、意図せず適用したことになりうる —— 10.2 の第 2 文の目的に逆向きに効く場面（T192 の議論と重なる）。(b) は採らない向き。T220（「適用」を「通知とともに他人に提供した時」と定める）と同じ 10.1〜10.2 を触る —— 2 つを採るなら 1 つの段で語を揃える。

**反例（ドシエ・2026-12-05）**: **逆向きに効く場面が在る（fork の root の LICENSE）** —— 会社が ACD のプロジェクトを fork し、root の LICENSE（ACD の通知）をそのまま残して自分のコードを足す。主観の基準では「渡しただけ」と言えたが、合理的な受け手の基準では、root の通知は fork 全体（足したコードを含む）への適用と読まれる —— 会社は気づかずに足した部分の献呈者になり、2.3(a) の特許の許諾まで出す（B10 の採用の怖れの真ん中）。10.2 第 2 文の目的（通知を渡すだけの人を献呈者にしない）に逆向き。vendored の他人の file の通知は、その file を名指すので客観の基準でも足し手の適用と読まれにくい（T192 の場面は重ならない）。

**反例を受けた本文の見直し（2026-12-05）**: 推しを **(a′)**: (a) に 1 文を添える —— *"Leaving in place a notice that came with material received is, by itself, passing it on, even where one adds material of one's own beside it."*（語数は測りで）。客観の基準は新しく置いた通知に効き、受け取った通知を残すことは足した物があっても渡すことにとどまる。逆側: 足した物に通知を自分で置かなかった会社の足し物は、献呈されない（受け手は fork の足し物に許諾を持たない —— 1.0 から同じ）。
**測定（機械層）**: —（待ち）
**採否（合議・議題 89・2026-12-05・5 / 0 / 0）**: **(a′) を採った** —— *passing that notice on*（機械層 —— *it* が *material received* に掛かる読みを閉じる）。T220 と同じ 10.2 の段。guard と 468u の目印の追従は機械層。語数 +36。

## 47. T222 —— 他人に排他的に与えた後の献呈は、その範囲で何も与えない —— 受け手は献呈者が権利を持つかを確かめられない（台帳 LH-16・束 L 第 2 部・2026-12-05・本文 28）

**文（1.6 草案）**: 8.1 *"THE DEDICATOR DOES NOT WARRANT THAT ANY RIGHT SUBSISTS IN THE WORK, THAT THE DEDICATOR HOLDS ANY RIGHT IN IT, OR THAT ANY SECTION OF THIS DEDICATION IS EFFECTIVE IN ANY JURISDICTION."*、6.1 第 2 文 *"This Dedication affects no right held by a person other than the Dedicator, except as Section 7.2 states, and is no representation that the Work is free of such rights."*。

**隙（台帳 LH-16・採掘の写し PR 7784）**: 献呈者が先に他人へ排他的に与えていれば、その範囲の後の献呈は何も与えない —— 独 UrhG 31 条 3 項 *"unter Ausschluss aller anderen Personen"*（排他的な利用権は他の全ての者を除いて利用する権利を与える）。受け手は、献呈者が権利を持つか・先に排他的に与えていないかを確かめられない。読み手の救いの案は「献呈者は、献呈する権利を持ち、排他的に与えていないと表明する」で、前例は承認済みの OSL-3.0 §7（Warranty of Provenance）。ただし 8.1 の「権利を持つとは保証しない」と内部で食い違う。

**形**:
- (a) 8.1 の例外として表明を足す: *"The Dedicator represents that, when it applies this Dedication, it has not exclusively licensed or transferred to another person any right that this Dedication would otherwise reach."*（語数は測りで）—— 8.1 の否認の外に置く。
- (b) 変えない —— 権利の不在と先の排他的な処分の危険は、6.1 第 2 文と 8.1 が受け手の側に置くと明示している（設計の選択）。台帳は「残る（政策で残す: CC0 型の献呈で献呈者は表明しない・承認済みの多数も表明しない）」。

**本文の推し（合議にかける）**: **(b)**、(a) を並べる。理由: (1) ACD は CC0 型の献呈で、8.1 が「権利を持つとは保証しない」と明示し、6.1 第 2 文が他人の権利の危険を受け手に置く —— 表明を足すとこの設計と内部で食い違う。(2) 承認済みの多数（MIT・Apache-2.0・CC0・BSD+Patent）は provenance を表明しない。OSL-3.0 §7 は承認済みの中の例外の側。(3) (a) は個人の献呈者に「排他的に与えていない」の事実の負担を負わせ、表明の違反は 8.2 の責任の制限との関係（表明の違反は保証の違反か）も新しく問う —— 採用（B2）に効く。

**逆側（同じ重さで）**: (b) 受け手は先の排他的な処分を確かめる手段を持たず、献呈を信じて使った後に排他的ライセンシーに訴えられうる —— 6.1 が「表明でない」と言うので、信頼の救いは一般法の禁反言（7.1 の信頼の目的）に頼る。OSL-3.0 §7 の型は承認済みに在るので、(a) は承認の妨げではない。献呈者が会社で、権利の管理が整っている場合は、表明の負担は軽い —— 個人と会社で負担が違う。

**前例（採掘）**: OSL-3.0 §7（承認済み・provenance の表明）/ MIT・Apache-2.0・CC0・BSD+Patent（表明しない）—— 決める側が provenance の表明の有無を論じた文は採掘に頼む。
**反例（ドシエ）**: —（待ち）
**測定（機械層）**: —（待ち。(a) の語数と 8.1・8.2 との関係の割れ）
**採否（合議・議題 90・2026-12-05・5 / 0 / 0）**: **(b) 変えない** —— 台帳 LH-16 は「残る（政策で残す）」。逆側: 受け手は先の排他的な処分を確かめられない・OSL-3.0 §7 の型は承認済みに在る。

## 48. T223 —— 権利管理情報（RMI）の除去・改変を、1.6 は名指して許していない —— 約束（不行使）は「権限」ではない（台帳 LH-65・束 L 第 2 部・2026-12-05・本文 28）

**文（1.6 草案）**: 5.2 *"The Dedicator authorises the circumvention of any such measure applied, at any time, by or on behalf of the Dedicator to a copy of the Work that has been made available, for the purpose of any use that this Dedication permits or purports to permit, and waives any power under such a law to forbid it."*（技術的手段だけ）、4.2 *"You need not know of or accept this Dedication, give attribution, reproduce a notice, …"*、2.5(d) *"any other claim, known or unknown, that treats a use of the Work or of any Result, which this Dedication permits or purports to permit, as wrongful, …"*、2.6（人格権の放棄と、侵害になる行為への同意）。

**隙（台帳 LH-65・Muse の PR 7814・PR 7821（RMI の 4 法域の対照）・ドシエの 7 便目）**: 権利管理情報（著作物・著作者・権利者・利用の条件を特定する情報）の除去・改変は、多くの法域で著作権の侵害とは別の規定が禁じる —— 米 17 U.S.C. 1202 条 (b)（*without the authority of the copyright owner or the law*・法定損害賠償がある）、EU 情報社会指令 7 条 1 項（*without authority*）、英 CDPA 296ZG、日本の著作権法 113 条 8 項（故意の除去・改変を、その情報に係る権利の侵害とみなす）。1.6 は技術的手段の回避は 5.2 で名指して許すが、RMI は名指さない。献呈者自身の請求は 2.5(d)（許された使用を違法とする他の請求をしない）・2.5(a)・2.6 で受けるが、これは**約束（不行使）**であって、米・EU・英の条文が構成要件に置く**権限（authority）**ではない —— 承継人や、献呈者を通さずに請求できる者に対して、除去が「権限なく」行われたと論じる足場が残る。ACD の通知そのもの（利用の条件の情報）が RMI になりうるので、4.2 で「通知を再現しなくてよい」と書いた所と、通知を外した行為が RMI の除去として禁じられる所が噛み合わない。

**形**:
- (a) 5.2 に第 3 文: *"The Dedicator likewise authorises the removal or alteration, other than to make it false, of any information that identifies the Work, its author, a holder of a right in it, or terms of its use, and waives any power under a law concerning such information to forbid it."*（+48 語・split() で数えた）—— 技術的手段の文と同じ形（許し + 法の力の放棄）。偽にする改変は外す（1202 条 (a) の虚偽の情報・5.4(b) の虚偽の言明の除外と揃う）。他人の権利に係る情報は 6.1 第 2 文（献呈者以外の権利に触れない）で外れる。
- (b) 草案を変えず、逐条に「4.2・2.5(d)・2.6 が献呈者の側の請求を受ける」と書く。
- (c) 変えない。

**本文の推し（合議にかける）**: **(a)**、(b) を並べる。理由: (1) 米・EU・英の条文は「権限なく」を構成要件に置くので、名指した許しがあれば除去は違反にならない —— 約束（誰が請求しないか）ではなく、行為そのものが適法になる（5.2 が技術的手段で採った形と同じ）。(2) ACD は通知の保持を求めない設計（4.2）で、通知を外すことを RMI の法が別に禁じるなら、設計の約束が別の法で裏から崩れる —— 同じ設計の中の食い違いを語で閉じる。(3) 法定損害賠償（1202 条）は承継人にとって請求の動機になる —— 7.2 が承継人を縛る範囲（Covered Rights）に RMI の請求が入るかは読みが割れるので、行為を適法にする方が強い。

**逆側（同じ重さで）**: (a) +48 語（B3・束 L は既に +181 前後）。承認済みのライセンス（CC0・Unlicense・0BSD・MIT）に RMI の除去を名指して許す文は無い —— 新しさの不利（採掘に前例を頼む）。「偽にする改変」の境（著作者名を消して自分の名を置くのは改変か、新しい虚偽の付加か）は事実の争いを残す。**日本は語で閉じない**: 113 条 8 項は権限による除外を条文に持たない（技術的手段の 30 条 1 項 2 号の「権利者の意思に基づく」とは逆の形）—— 「侵害とみなす」は、その情報に係る権利の侵害とみなす形なので、権利者の許し（2.5(a)・2.6 の同意）があれば侵害にならない、と読む足場はあるが、確立していない（本文の読み・判例の写し無し）。刑事（120 条の 2）の側と告訴の要否は写しで確かめていない（採掘に頼む）—— 台帳 LH-65 は日本の側を「残る（語で閉じない）」で持つ。(b) は語を増やさないが、約束は権限でない、という隙をそのまま残す。

**前例（採掘・2026-12-05・readings-9 §1.536）**: 承認済みの 15 本と、承認済みでない CC0-1.0（SPDX の byte・採掘の §1.536 の訂正 —— CC0 は 2012 年に取り下げで承認済みでない）に、通知・RMI の除去を明文で許す文は **0**（新しさの不利）。明文で禁じるのは MPL-2.0 §3.4・EPL-2.0 §3.3、保持の条件を持たないのは 0BSD・MIT-0・Unlicense（承認済み）と CC0-1.0（承認済みでない）。**有利**: 委員会の報告（Fontana 氏・2015-10-13）は 0BSD を *"the implicit permission to remove license notices"* と呼び、反対を退けて承認 —— (a) の明文の許しはこの黙示を言葉にする形。「許し + 自分の法の力の放棄」の型は承認済みの GPL-3.0 §3（*"you waive any legal power to forbid circumvention of technological measures"*・技術的手段）。**不利**: Chestek 氏 2022-09-19（当時の委員長）*"The duty to keep the notice is a contractual duty."*。Chestek 氏 2026-08-31 の「ライセンスが法の帰結を押し付ける」への異議は、他人の請求が無いことを前提にするライセンスに向いたもので、献呈者自身の力の放棄（GPL-3.0 §3 の型）には当たりにくい（採掘の訂正）。日本: 113 条 8 項の罪は営利の目的を要し（120 条の 2 第五号）、親告罪（123 条 1 項）—— 刑事の側は軽い（民事と、献呈者でない者の告訴は残る）。
**反例（ドシエ・2026-12-05）**: (1) 「偽にする改変」の境が割れる（改変版の見出しで献呈者の名を外して自分の名を書く・「Copyright 献呈者・MIT」と書き替える）—— 6.3 と語を揃える。(2) *a holder of a right in it* は Work の中の他人の写真のクレジットや vendored の file の著作権者の行まで語の上で含む —— 1202 条 (b) の権限はその他人にしか無いので許しは効かず、受け手を誤らせる。献呈者（またはその権限で）が付けた情報に限る（10.2 の *placed by the Dedicator* と揃う）。(3) 日本の一歩 —— 著作者名の除去は 2.6 の同意（*act or omission*）が同じ人格権に在るので「同意のある人格権の侵害」とみなすことになるかが核。2.6 の同意がその情報にも及ぶことを逐条で結ぶ（閉じはしない）。(4) 刑事（日本 120 条の 2・米 1204 条）は waiver で止まらない —— 逐条に 1 行。(5) 4.2 の *reproduce a notice* を求めない文と同じ向き —— 噛み合いの穴を閉じる点は (a) の理由として正しい。
**測定（機械層・2026-12-05）**: (a) +48・重複 0・候補の欄は増えない。読みの割れ: 第 3 文の *likewise* が第 2 文の限り（献呈者がかけた手段・許された用途のため）を引き継ぐかで割れる。第 2 文は献呈者がかけた手段に限るのに第 3 文は誰が付けた情報かを限らない。*other than to make it false* の掛かり（一部の除去で残りが偽になる場面）。閉じる案: *for the same purpose* で明示・付けた人を第 2 文と揃える・*an alteration that does not make false*。

**反例と測りを受けた本文の見直し（2026-12-05）**: 推しを **(a′)** に: 5.2 の第 3 文 *"The Dedicator also authorises, for the same purpose, the removal or alteration of any information that was attached to a copy of the Work by or on behalf of the Dedicator and that identifies the Work, its author, a holder of a right in it, or terms of its use, other than an alteration that makes a false representation that Section 6.3 describes, and waives any power under a law concerning such information to forbid it."*（+76 語・split()）—— *for the same purpose*（第 2 文の許された用途）、*by or on behalf of the Dedicator*（第 2 文と同じ付けた人・ドシエの (2)）、境は 6.3 の語（ドシエの (1)）、除外は改変だけに掛かる形（機械層）。逐条に (3)（2.6 の同意がその情報の人格権の側に及ぶ）と (4)（刑事は waiver で止まらない）。逆側: +76 語は (a) より 28 語重い（B3 —— 束 4 の表に）。6.3 の型は偽の言明の全部より狭いので、6.3 の型に当たらない偽の改変（自分の名を著作者として書く）は語の上で許しの内に入る —— 1202 条 (a) の偽の CMI は別の要件（侵害を助ける意図）で、許しはそれを適法にしない（逐条に）。
**採否（合議・議題 90・2026-12-05・5 / 0 / 0）**: **機械層の畳む形 (a″) を採った**（+51）—— 5.2 第 2 文に、手段と情報を *in each case applied or attached* で並べ、献呈者が付けた限りを両方に掛ける。前例の欄は「承認済みの 15 本に明文の許しは 0」（CC0-1.0 は承認済みでない —— 採掘の訂正）。

**追試（未採番・合議前）　§5.2　権利管理情報が欠けた写しの下流配布に対する同意を独立させる**

配布者が受け取った時点で、別人が献呈前に無断で表示を取り除いていた。5.2 が除去そのものを許しても、後から事情を知った配布者による当該コピーの取扱いへの同意まで明示していない。 カナダ法は除去等とその後の販売・通信等を分け、後者でも権利者の同意と認識等を問う。米国法でも配布等には無権限除去の認識と侵害への影響についての要件がある。欠落だけで違反とはならない。　[カナダ著作権法41.22(1)–(3)](https://laws-lois.justice.gc.ca/eng/acts/C-42/section-41.22.html) ／ [米国17 USC 1202(b)(3)](https://www.law.cornell.edu/uscode/text/17/1202) ／ [McGucken v. Shutterstock, No. 23-7652, 2d Cir. 2026](https://law.justia.com/cases/federal/appellate-courts/ca2/23-7652/23-7652-2026-02-10.html)

**英文の置換案**　§5.2 `to forbid either.` → `to forbid either. Under laws concerning such information, the Dedicator also consents to subsequent use, including import and distribution, of a copy You received with that information removed or altered by another without Your direction. This consent does not cover false representations under Section 6.3.`

**判定例と逆側**　指図せずに受領した者の後続行為に限る。先行する除去行為の追認、虚偽表示、第三者の情報への授権、又は独立の法定表示義務の免除には使えない。 下流側の同意の根拠を強める。2.2 による一般許諾で足りる法域では説明が重複する。情報を消すよう指図した者への既存の5.2の授権は狭めない。　[OSD 1・7](https://opensource.org/osd)。FAQ の変更例で、除去者、指図した者、消去済みの写しを後で取得した者を区別する。　単独測定（基点 785ffbc）では条数は不変、語数 +42、条をまたぐ重複 +0。検出項目の増加・台帳の閉じた根拠の引用消失ともに0。

## 49. T224 —— 守秘の下の寄与: 10.2 の提出の肢に守秘の外しが無く、守秘で出した寄与が提出の時に全ての者へ献呈される（台帳 LH-9・束 L 第 2 部・ドシエ・統合・2026-12-05・本文 28）

**文（議題 89 の採用の後の 1.6 草案・PR 7894）**: 10.2 *"A person applies this Dedication to material only when that person, or another with that person's authority, makes the material available, with such a notice, to the public or to someone who receives it neither on that person's behalf nor under an obligation of confidence, or when it is submitted as a Contribution, as Section 10.4 states."*、1.11 *"… to a Dedicator, repository, or forum, in each case one that offers the Work, to the public or to those invited to contribute, with a notice that states that material submitted for inclusion is dedicated under this Dedication, including its patent licence. Material is excluded if it is sent for discussion only, is marked, …, as not being a Contribution, or is submitted to a repository or forum that puts such submissions under other terms instead."*、2.4 *"from when the Dedicator applies this Dedication, whether or not that person has yet received any of those things or acted."*。

**隙（ドシエ・統合・2026-12-05・議題 87 の T195・T196 から在った割れを議題 89 が言い直した）**: 提供の肢は守秘の下の受け手を外すが、提出の肢は外さない。公開のプロジェクトの非公開の fork（顧客の個別の直し）を、NDA の下の受託者だけに開き、CONTRIBUTING に ACD の提出の献呈を書いておくと、受託者が守秘の下で出した patch は Contribution で、提出の時に献呈され、2.4 で受託者の特許の許諾が全ての者に生じる —— 当事者が守秘で持つつもりの物と、その特許が、誰も受け取れないうちに全員へ撤回できない形で開く。提供の肢との非対称で、守秘の場への寄与だけが早く献呈される。Work が非公開の物だけなら、まだ適用されていないので「Work を提供する場」が無く Contribution にならない（1.2・1.11）—— 割れが立つのは、公開の Work の非公開の場（fork・社内の inner source の写し）。

**形**:
- (a) 10.2 の提出の肢を、守秘の下の提出では遅らせる: *"or when it is submitted as a Contribution, as Section 10.4 states, other than under an obligation of confidence, in which case when it is made available as this Section states"*（語数は測りで）—— 寄与は Contribution のまま、適用の時だけが提供の肢へ寄る。
- (b) 1.11 の除外に *"or is submitted under an obligation of confidence"* を足す（+6 前後）—— 守秘の下の提出は Contribution でない。
- (c) 変えない —— 寄与者は場の通知を見て出している（1.11 は明示を求める）。NDA と通知の食い違いは当事者の間の問いで、本文が決めない。

**本文の推し（合議にかける）**: **(a)**、(b)・(c) を並べる。理由: (1) (a) は提供の肢と同じ線（守秘の下では適用しない）を提出の肢に引き、非対称を閉じる。寄与者が場の通知で献呈に同意したことは保ち、時だけを、守秘が解けて提供された時へ寄せる。(2) (b) は守秘の下の提出を Contribution から外すので、後でその場の持ち主が Work を公開するとき、10.4 第 2 文の特定の約束（提出されたが Contribution でない物を特定する）が守秘の寄与の全部に掛かる —— inner source の会社に重い（B2）。(a) なら特定の約束は生じない。

**逆側（同じ重さで）**: (a) 語が増え（B3）、10.2 の頭の文が長くなる。「守秘の下」が黙示の守秘（雇用・業務委託の中）で割れうる —— 提供の肢と同じ割れを提出の肢にも持ち込む。守秘が解けた後、誰が「提供」したか（場の持ち主か寄与者か）で適用の時が割れうる —— *"when it is made available as this Section states"* は提供した人を問わない読みにしたい（測り）。(c) は、受託者の特許が守秘の段で全員に開く場面を残す。承認済みのライセンス（Apache-2.0 §5 の *"intentionally submitted for inclusion"*）は守秘を論じない —— 前例は採掘に。

**前例（採掘）**: —（待ち。Apache-2.0 §5・CLA の型で、守秘の下の提出を外す文の有無）
**反例（ドシエ・2026-12-05）**: **(a) は「誰が提供したか」で時が割れる** —— 守秘の下の提出の後、場の持ち主（会社）が Work を公開する。(a) の *"in which case when it is made available as this Section states"* は 10.2 第 1 文の主語 *"that person, or another with that person's authority"* を受けるので、寄与者自身が提供しない限り、会社の公開が「寄与者の権限の下の提供」かが問いになる —— inner source の取り決めが公開を授権したかで、(i) 公開の時に適用、(ii) 永久に適用されない、に割れる。案: 時の起点を寄与者の行為でなく、寄与が入った素材の公開に結ぶ。

**反例を受けた本文の見直し（2026-12-05）**: 推しを **(a′)** に: *"…, or when it is submitted as a Contribution, as Section 10.4 states, other than under an obligation of confidence, in which case when the material it was submitted for inclusion in, with it included, is first made available as this Section states"*（語数は測りで）。寄与者は場の通知で同意しているので、場の持ち主の公開で時が来るのは同意の範囲。取り込まれなかった守秘の寄与は公開されないので献呈されない（T188 の却下された寄与と揃う）。逆側: 寄与者の手の外の行為で献呈の時が決まる —— 逐条に「守秘の下の寄与者は、場の持ち主の公開の時に献呈者になる」と 1 行。10.2 の頭の文がさらに長くなる（B3）—— 1 文に詰めず、10.4 の側に時の文を置く形（*"A Contribution submitted under an obligation of confidence is submitted, for Section 10.2, when the material it was submitted for inclusion in is first made available with it included."*）も測る。
**測定（機械層）**: —（待ち。(a) の語数と、*in which case* の掛かり）
**採否（合議・議題 90・2026-12-05・5 / 0 / 0）**: **(a′) を 10.4 の側の形で採った**（+33）。

## 50. T225 —— 2.4 は「まだ行為していなくても持つ」と言うが、「行使しないことで失効しない」とは言わない —— インド著作権法 19 条 4 項（30A 条で許諾に準用）の「別段の定め」の席が空く（採掘の PR 7917・束 L 第 2 部・議題 92 の (i)・2026-12-05・本文 28）

**文（議題 89 の採用の後の 1.6 草案・PR 7912）**: 2.4 *"The licences in Sections 2.2 and 2.3 are worldwide, royalty-free, non-exclusive, sublicensable, and transferable, and are irrevocable for the full term of each Covered Right and Patent Claim they reach and any extension, restoration, or revival of that right or claim. Everyone holds these licences directly from the Dedicator, whoever supplied the Work, anything derived from it, or a Result, from when the Dedicator applies this Dedication, whether or not that person has yet received any of those things or acted."*、4.1 *"No permission given here terminates or narrows, under this Dedication, for any reason, including litigation by You against anyone."*。

**隙（採掘の写し・PR 7917）**: インド著作権法 19 条 4 項 *"Where the assignee does not exercise the rights … within period of one year …"*・*"… shall be deemed to have lapsed after the expiry of the said period unless otherwise specified in the assignment."*、30A 条が 19 条を許諾に準用する。2.4 の *"whether or not that person has yet received any of those things or acted"* は「行為していなくても持つ」とは言うが、「行使しないことで失効しない」とは言わない。4.1 の「どんな理由でも終わらない」は *under this Dedication*（この献呈の下で）の限りを持ち、法の既定の失効は外さない。19 条 4 項の「別段の定め」（*unless otherwise specified*）に当たる文が無いと読まれうる —— 許諾を受けて 1 年使わなかった受け手の許諾が、法の既定で失効すると論じる足場。

**形**:
- (a) 2.4 第 1 文の末に *", and do not lapse for any failure to exercise them"*（+10・split()）—— *them* の掛かりが割れる（ドシエ）ので下の (a′) に替えた。
- (b) 変えない —— 30A 条の準用が献呈のような一方的な公衆への許諾に当たるか自体が条文から決まらない。4.1 と 7.1（撤回できない・沈黙や不行使で狭めない）で足りると読む。

**本文の推し（合議にかける）**: **(a)**。理由: (1) 19 条 4 項は「別段の定め」を求める形なので、本文の明示の 1 句が法の既定を外す —— 法が許す範囲で語で閉じられる型（議題 81 の閉じ方の「どの読みでも同じ効果」）。(2) 7.1 の *non-enforcement by the Dedicator* は献呈者の不行使で、受け手の不行使ではない —— 受け手の側の不行使を言う文は 1.6 に無い。(3) 同じ型の既定の失効を持つ法域（受け手の不行使で許諾が消える既定）に一般に効く。

**逆側（同じ重さで）**: (a) 30A 条が当たらないなら不要な語（+10・B3）。19 条 5 項（期間を書かなければ 5 年）・6 項（地域を書かなければ国内）は、ACD が期間（議題 89 の C）と worldwide を書くので当たらない向き（有利・採掘）—— 19 条 4 項だけが残る。インドの他の当たり（21 条の通知・公の告知による放棄の法定の道は §2.1 に有利・57 条の人格権に放棄の語が無い・18 条の新しい媒体の制限は LH-10・19 条 8 項は LH-16・18 条の但し書と 19 条 9・10 項の使用料の放棄の禁止は LH-18 の型）は語で閉じない側。

**前例（採掘・2026-12-05 13:22 UTC・PR 7919）**: SPDX の byte の本文 58 本（うち OSI 承認済み 56）で、「行使しないことで失効しない」を言う文は承認済みに **0**（*laps*・*failure to exercise / use*・*non-use*・*not exercis*・*abandon*・*forfeit* で数えた）—— 新しい一歩（B10 の小さな新しさ・逆側へ）。一番近い型は CeCILL-2.1 §4.2 *"The Agreement shall remain in force for the entire legal term of protection of the economic rights over the Software."*（承認済み・仏法の方式を意識した本文 —— 議題 89 の C の存続期間の前例にもなる）。承認済みは *survive termination*・*remain in full force* を多く持つが、行使しないことによる失効を名指すものは無い。
**反例（ドシエ・2026-12-05）**: **(a) を支える反例（推しを強める）** —— 2.4 は議題 87 の T195 で *"Everyone holds these licences … whether or not that person has yet received any of those things or acted"* になった: 許諾は全ての者に在り、その大半は行使しない。19 条 4 項を 30A 条で許諾に準用すると、行使しない者の許諾が 1 年で失効する読みが立つ（献呈を適用して 1 年後に初めて使う者が「もう失効した」と言われる）。T195 で入れた「全ての者に生じる」がこの穴を広げたので、(a) の 1 句は T195 の対で要る。**語の割れ**: 2.4 第 1 文の末に足すと *them* が *right or claim* に掛かる読みが立つ —— 別の文にする。逆側: (1) 30A 条の準用が相手を名指さない一方的な公衆への許しに当たるかは条文から決まらない（インドの写しで 19 条 4 項と 30A 条の逐語を確かめてから閉じる・採掘）。(2) インドの 30 条は許諾を「書面で」と言う —— T201 の署名として採る文が受ける向きだが、写しで別に当てる（台帳の新しい行の候補・LH-42 の隣）。

**反例を受けた本文の見直し（2026-12-05）**: 推しを **(a′)** に: 2.4 第 1 文の後に別の文 *"None of these licences lapses because it is not exercised."*（+10・split() で数えた値）—— ドシエの *None of them* の *them* を *these licences* と名指し（2.4 第 2 文の *these licences* と同じ語）、行使の主体も問わない。
**測定（機械層）**: —（待ち。(a) の +10 と *them* の先行詞 —— 2.4 第 1 文の *the licences*）
**採否（合議・議題 90・2026-12-05・5 / 0 / 0）**: **(a′) を採った**（+10）。

## 51. T226 —— 8 の免責・責任の制限が、4.1 の「受け手に何の制限も課さない」と 9.1 の「受け手に多く与える読みが勝つ」に食い違う（法域の読み 2 回目 席 2 H3・席 4 H5 が独立に・束 L 第 2 部・2026-12-05・本文 28）

**文（議題 89 の採用の後の 1.6 草案）**: 4.1 *"This Dedication imposes no condition, obligation, or restriction upon You in respect of the Work or of any Result, other than in Your capacity as a Dedicator or so far as Section 7.2 binds You."*、4.2 *"You need not know of or accept this Dedication, …"*、8.2 *"TO THE FULLEST EXTENT THE LAW PERMITS, THE DEDICATOR IS NOT LIABLE, ON ANY LEGAL THEORY, …"*、9.1 *"Where a provision can, as to the Work or any Result, be read in more than one way, the reading that gives You more prevails."*、10.1 の例の通知 *"The work is provided as is, without warranty (Section 8)."*。

**隙（2 回目の読み・2026-12-05・`portfolio-29-tools/legal-r2/`）**: **席 2（独仏）H3** —— 受け手の請求を外すことは受け手への制限で、4.1 は「制限を課さない」と言い、9.1 は割れを受け手に多く与える側で解けと言う —— 8 に不利に解かれ、献呈者は免責を失う。受け手は「知らなくても・受け入れなくてもよい」（4.2）ので、免責に同意していない。仏の不法行為の責任は契約で外せない（記憶・写し無し）。**席 4（中韓印伯加豪）H5** —— 同意しない者を免責は縛らない。中国民法典 496 条（注意を促す義務 —— 怠れば条項は契約の内容にならない）・497 条、韓国の約款規制法 3 条・7 条が、知らせない免責を外す（記憶・写し無し）。例の通知は *without warranty* だけを言う。席 4 の直しの案のうち *"as a condition of relying on any permission"*（8.2 を許しの条件にする）は 4.1 の設計（条件を課さない）と正面から食い違うので採らない。

**形**:
- (a) 4.1 の末を *"…, other than in Your capacity as a Dedicator, so far as Section 7.2 binds You, or as Section 8 states."*（+4 前後）、9.1 の末に *"Section 9.1 does not apply to Section 8."*（+7）—— 席 2 の直しの案。
- (b) 10.1 の例の通知を *"The work is provided as is, without warranty, and its Dedicator's liability is limited (Section 8)."*（+6）—— 席 4 の案の向き（注意を促す）を例に。*limited* はドシエの反例で (b′) *excluded or limited* に替えた。
- (c) 変えない —— 8 は献呈者が与えないもの（保証と責任）を言う文で、受け手の行為を制限しない、と逐条で書く。

**本文の推し（合議にかける）**: **(a) と (b)**。理由: (1) 4.1 と 9.1 は受け手に広く読ませるための文で、8 まで受け手に有利に読ませる働きは設計の外 —— 2 席が独立に挙げた内部の食い違いで、語で閉じる型（議題 81 の閉じ方）。(2) (b) は語数が小さく、例の通知を使う献呈者の通知で免責に注意を促す —— 中国 496 条・韓国の約款規制法の「知らせない免責」の足場を細る（効くかは法の問い）。(3) (c) の「8 は制限でない」は読みとして成り立つが、席 2 の「請求を外すのは制限」の読みと割れたまま残る。

**逆側（同じ重さで）**: (a) 4.1 に 8 を名指すと、「8 は受け手への制限」と本文が認める形になる —— 4.2 の「受け入れなくてよい」と並ぶので、受け入れていない者への免責が法でどこまで効くか（仏の不法行為・中国 496 条・韓国）は法の層に残る（語で閉じない —— 台帳）。9.1 を 8 に当てないと、8 の割れ（例: 8.2(a) の例外の範囲）は通常の解釈で解かれ、受け手に有利な解き方の約束が無くなる。(b) は例の通知を使わない献呈者には効かない。承認済みのライセンス（MIT・Apache-2.0 の *"AS IS"* と責任の制限）は受け手の同意を前提にしない形で同じ免責を置く —— 同じ型の不確かさは承認済みにも在る（前例は採掘に）。

**前例（採掘）**: —（待ち。承認済みで免責と「条件を課さない」の両方を持つ文の並べ方・CC0 の *"Affirmer disclaims responsibility"* の型）
**反例（ドシエ・2026-12-05）**: (1) 9.1 を 8 から丸ごと外すと第 3 文（作成者に不利な解釈を使わない）も外れ、8 は通常の解釈に戻る —— 多くの法域で免責の条は作成者に不利に（狭く）読まれる（独 305c 条 2 項・93/13 の 5 条は消費者について強行 —— 台帳 LH-13）ので、8.2(a) の割れは受け手に不利に解かれにくい（むしろ逆）。反例が立つのは、作成者に不利な解釈を免責の条で狭く使う法域（英国の商事の契約での限定的な扱いなど —— 記憶・写し無し）で、そこでは割れが語の通常の意味で解かれる。割れそのものは T210 で消す（同じ議題に）。(2) 4.1 の *or as Section 8 states* は本文が「8 は受け手への制限」と認める形 —— 受け入れていない受け手への免責の効き目（仏の不法行為・中国民法典 496 条・韓国の約款規制法）は法の層で、台帳は新しい行でなく LH-12（免責）に足す。(3) (b) の *limited* は 8.2 の働き（法の許す限り責任を負わない＝除外）の逆の言い過ぎ —— *excluded or limited*（+2）。逆側: 例の通知を長くすると使う献呈者が削る。(4) (c) を退ける理由は推しのとおり —— 2 席が独立に割れを挙げた以上、逐条だけでは閉じない。

**反例を受けた本文の見直し（2026-12-05）**: 推しは **(a) と (b′)**。(a) はそのまま —— 割れの元（8.2(a) の条件の句の掛かり）は T210 の (a‴)（*in either case*・条件を外す）が消すので、9.1 を 8 に当てなくても割れは残らない（T210 と同じ議題で採る条件）。(b′) 例の通知を *"The work is provided as is, without warranty, and its Dedicator's liability is excluded or limited (Section 8)."*（+8）。
**測定（機械層）**: —（待ち。(a) の 4.1 の並びの読点と、9.1 の追加の文の *Section 9.1* の自己参照）
**採否（合議・議題 90・2026-12-05・5 / 0 / 0）**: **(a) と (b′) を採った** —— 9.1 は G の文と 1 つに畳んだ、例の通知は *each Dedicator's liability is excluded or limited*。T210 と同じ議題で採った（割れの元を T210 が消す条件）。前例（採掘 PR 7949）: 0BSD・MIT-0・Unlicense が条件の無い許しと免責を並べ受諾を求めない —— 9.1 との組み合わせの前例ではない。

## 52. T227 —— 10.2 の狭い通知に *instead* が無く、「MIT でも出す」「引用を求める」の file が Work から外れる（台帳 LH-73・2 回目の読み 内部 1（H）・議題 94・2026-12-05・本文 28）

**文（議題 90 の採用の後の 1.6 草案）**: 10.2 *"It does not apply this Dedication to material that a narrower notice that the Dedicator placed no later than the time Section 10.2 states, or, for a Contribution, its submission, puts under other terms."*、*"… a copyright notice, or a statement that rights are reserved, that the Dedicator placed and that names no other licence or terms puts nothing under other terms."*、4.4 *"a request, preference, or expectation … however phrased, including for attribution or citation, is not a condition"*、1.11 *"puts such submissions under other terms instead"*。

**隙（内部 1・H）**: 根に ACD の通知、1 つの file の頭に献呈者が「引用を求める」か「MIT でも出す」と書くと、10.2 ではその file が Work から外れ（放棄も許諾も 2.3 の特許の許諾も無い）、4.4 は「引用の求めは条件でない」と言う —— 4.4 は *in respect of the Work* でしか働かないので、どちらの条を先に当てるかで結果が変わる（輪）。10.2 は 1.11 の *instead* を持たないので、追加のライセンスを出すだけ（二重ライセンス）でも file が外れる。

**形**:
- (a) *"… puts under other terms instead of this Dedication. A notice that adds terms to this Dedication, or expresses anything that Section 4.4 describes, puts nothing under other terms."*（内部の案・語数は測りで）。
- (b) *instead of this Dedication* だけ（二重ライセンスを閉じ、4.4 との輪は逐条）。
- (c) 変えない。

**本文の推し**: **(a)**。理由: 二重ライセンス（*ACD-1.6 OR MIT*）は採用の普通の形で、それで file が外れるのは採用（B2）に重い。4.4 の求めが 10.2 で外す読みは、同じ本文の中の輪で語で閉じる型。逆側: 「条件を足す通知」（*use requires …* を条件として書く）も外さないので、献呈者が本当に別の条件で出したい file を ACD から外すには「代わりに」と書く要がある —— 逐条に。

**反例（ドシエ・2026-12-05）**: (a) を支える —— *ACD-1.6 OR MIT* は「代わりに」でないので外れない。逆側: 「ACD-1.6・商用は別の許諾を要する」のような条件を足す通知は、(a) では file の全部を献呈し、足した条件は 7.1・5.1 で効かない —— 献呈者が条件を足したつもりで全部を出す罠なので、逐条に「外すには *instead* と書く」。

**測定（機械層・2026-12-06・議題 90 の採用の後の草案 b381bb48・measure_trial）**: (a) +24（2 文目は直後の *"A notice that is only a Reservation puts nothing under other terms"* と同じ型で 1 文に畳める）・(b) +4・(c) +23（議題 90 の H の採用の文の末に当てた）。
**採否（合議・議題 94・2026-12-06・5 / 0 / 0）**: **採った**（+24）。
## 53. T228 —— 10.2 の fork の足し物: 「通知を置いたままにするだけでは何も適用しない」か「通知の範囲に足して印の無い物は献呈される」か（台帳 LH-72・2 回目の読み 内部 2（H）・席 1 M13・席 4 M11・議題 89 の E の採用が持ち込んだ割れ・政策の選び・議題 95）

**文**: 10.2 *"Neither passing on or recording another person's notice with the material it applies to, nor mentioning this Dedication, applies it to anything unless done in a way that a reasonable recipient would understand as applying it. Leaving in place a notice that came with material received is, by itself, passing that notice on, even where one adds material of one's own beside it."*

**隙**: F が D の repository を fork し、根の通知（file を名指さない —— *the material it accompanies*）を残して自分の file を足す。読み A（内部）: *by itself* なので F は何も適用していない（足し物は献呈されない）。読み B（席 1・席 4）: 木の全体に掛かる 1 つの根の通知は、合理的な受け手には足し物への適用と読まれる —— F は足し物を献呈し、その特許も許諾した。受け手はどちらか分からない。

**形（政策の選び）**:
- (A) 足し物は献呈されない: *"Leaving in place a notice that came with material received, even where one adds material of one's own beside it, does not by itself apply this Dedication to anything."*（内部の案）—— 受け手は fork の足し物に許諾を持たない（1.0 から同じ）。足し手の意図しない献呈（とくに特許）を避ける —— 採用（B2・B10 の怖れ）に軽い。
- (B) 通知の範囲に足して印の無い物は献呈される: *"One who adds material within the scope of a notice that came with material received, and does not mark it as under other terms, applies this Dedication to it."*（席 1・席 4 の向き）—— 受け手は fork の全体を 1 つの条件で使える。足し手は気づかずに献呈者になりうる（特許の許諾まで）。

**本文の推し**: **(A)**、(B) を並べる。理由: (1) 議題 89 の E は「受け取った通知を残すことは渡すこと」を言う向きで決めた —— (A) はその向きを語で言い切る（*by itself* の割れを閉じる）。(2) 特許の許諾は ACD の核（B10）で、意図しない献呈は採用の怖れの真ん中 —— (B) は fork する会社に重い。(3) 受け手の不利（足し物に許諾が無い）は、他のライセンス（Apache-2.0・MIT）の fork と同じで、足し物の条件は足し手の通知で決まる。逆側: (A) は受け手が fork の中の物を file ごとに確かめる要がある —— 木の全体を 1 つの通知で使えない。

**反例（ドシエ・2026-12-05）**: (A) の重い側をもう 1 つ —— 新しい file だけでなく、D の通知を頭に持つ file の中に F が足した変更も、(A) では「残すだけ」で献呈されない。fork の受け手は同じ file の中のどの行に許諾が在るかを知れない。Apache-2.0・MIT の fork も同じなので (A) の推しは崩れない —— ただし ADOPTING と FAQ に「通知を残しても自分の変更は献呈されない —— 献呈するなら自分の通知を足す」を 1 行書くのが条件。(B) を選ぶなら、*within the scope of a notice* が file の中の変更を拾い、特許の許諾も伴う（B10 の怖れの真ん中）と逆側に書く。

**測定（機械層・2026-12-06・議題 90 の採用の後の草案 b381bb48・measure_trial）**: (A) +2（10.2 の *"is, by itself, passing that notice on"* の文を置き換える形）・(B) +29。**議題 95**。
**採否（合議・議題 95・2026-12-06・5 / 0 / 0）**: **(A) を採った**（+2）—— ADOPTING と FAQ に「通知を残しても自分の変更は献呈されない」の 1 行（ドシエ）。
## 54. T229 —— 10.4 の一部だけの別段の表示（「特許の許諾を除く」）（台帳 LH-79・2 回目の読み 内部 5（M）・議題 94）

**文**: 10.4 *"…, unless that person, or the person submitting it, states otherwise in the Contribution or in a record published with it when it is submitted."*、1.11 *"is marked, when it is submitted, by its author or a person submitting it, as not being a Contribution"*。

**隙**: 寄与者が「特許の許諾を除く」と書く。これが *states otherwise* なら、寄与者は何も献呈しない（著作権も）のに、その物は Contribution のまま。当たらないなら表示は効果が無い。*when it is submitted* が *states* に掛かるか *published* だけに掛かるかも割れる。

**形**: (a) *"…, unless that person, or the person submitting it, states, when it is submitted, in the Contribution or in a record published with it, that that person does not apply this Dedication to it; a statement withholding only part of what this Dedication gives is of no effect."*（内部の案・語数は測りで）。(b) 変えない。

**本文の推し**: **(a)**。理由: 一部だけの留保は 4.1（条件を課さない）の設計と合わず、効果の無い表示と書けば受け手は何を持つか分かる。時の句を *states* の直後に置き、掛かりの割れを閉じる。逆側: 一部を留保したい寄与者は寄与をやめるか、全部を外すしかない —— 寄与者に重い（10.4 の特定の約束で、外した物は特定される）。

**反例（ドシエ・2026-12-05）**: **(a) の「一部の留保は効果が無い」は逆の罠** —— 「特許の許諾を除く」と明示した寄与者に、その明示に反して特許の許諾まで献呈させる。明示に反する献呈は、不意打ち・不公正の論（BGB 305c 条・93/13 の型）で特許の部分ごと争われる。案: *"a statement withholding any part of what this Dedication gives withholds all of it"* —— 一部を留保すれば全部を外し、その物は 10.4 の「別段の表示をした物」として特定される。寄与者の意図しない献呈も、受け手の不確かさも生じない。

**反例を受けた本文の見直し（2026-12-05）**: 推しを **(a′)** に: *"…, unless that person, or the person submitting it, states, when it is submitted, in the Contribution or in a record published with it, that that person does not apply this Dedication to it; a statement withholding any part of what this Dedication gives withholds all of it."*（語数は測りで）。逆側: 一部を留保したい寄与者は寄与の全部が外れる —— 寄与者にもう一度選ばせる形（10.4 の特定の約束で、外れた物は特定される）。

**測定（機械層・2026-12-06・議題 90 の採用の後の草案 b381bb48・measure_trial）**: (a′) +23。T234 と 10.4 の同じ文の末を触る —— T234 を後ろに。
**採否（合議・議題 94・2026-12-06・5 / 0 / 0）**: **採った**（+23）。
## 55. T230 —— 1.11 の場の通知が特許の許諾を名指す要があるか（台帳 LH-74・2 回目の読み 内部 6（M）・席 1 12（M）・議題 94）

**文**: 1.11 *"… with a notice that states that material submitted for inclusion is dedicated under this Dedication, including its patent licence."*

**隙**: 場の通知が特許の許諾を名指す要があるのか、献呈の対象に特許の許諾が含まれると言っているだけなのかが割れる。要るなら、「寄与は ACD-1.6 で」とだけ書いた場の寄与は Contribution にならず、寄与者は何も献呈しない。

**形**: (a) *"… is dedicated under this Dedication, whether or not the notice mentions its patent licence."*（内部の案）。(b) 要ることを明示: *"… a notice that states that material submitted for inclusion is dedicated under this Dedication and that this includes its patent licence"* —— 議題 87 の T196 の目的（沈黙の同意の組み入れ・不意打ちを閉じる）に合う向き。(c) 変えない。

**本文の推し**: **(b)**、(a) を並べる。理由: T196（議題 87）は、寄与者が提出の前に特許の許諾まで知るように場の通知の明示を求めた —— (a) はその目的を外す。(b) は要件を割れずに言い、10.1 の例の通知（議題 88 で *including its patent licence* を持つ）を使う場は満たす。逆側: (b) は「ACD-1.6 で」とだけ書いた既存の場の寄与を Contribution から外す —— 受け手に狭い（その場の持ち主は通知を直す・このリポジトリは 1.6 の適用の日に直す予定）。

**統合の見立て（2026-12-05）**: (b) を推す —— (1) 議題 87 の T196 の決定の向き（寄与者は提出の前に特許の許諾を見る・Apache §5 の沈黙の型より厚い）を言い切る形で、(a) はその決定を裏返す。(2) 「既存の場が外れる」逆側は 1.6 では小さい —— 1.6 は確定していないので 1.6 の通知を置いた既存の場は無く、このリポジトリは 1.6 を適用する日に寄与の場の通知も直す手順を確定の手順に持つ（議題 87 の条件）。例の通知（議題 88 の A）を写す採用者は満たす。(3) 席 1 M12・内部 M6 が挙げたのは「要るかが割れる」ことで、どちらの向きでも明示すれば閉じる —— 閉じる向きは決定の向きに合わせる。逆側（一覧に）: 「ACD-1.6 で受け付ける」とだけ書いた場では寄与が Contribution にならず、受け手は寄与者の特許の許諾を得ない —— ADOPTING の段（ドシエ）に「場の通知は特許の許諾を名指すこと」を明示する。

**反例（ドシエ・2026-12-05）**: (b) を支える —— T196 の向きを言い切ると、LH-9 の不意打ちの論（BGB 305c 条）にも効く（寄与者は提出の前に特許の許諾を告げられている）。逆側 2 つ: (1) 「寄与は ACD-1.6・特許の許諾は CONTRIBUTING を見よ」のように参照で言う場の通知が *states* を満たすかは割れる —— 逐条に「参照で足りる / 足りない」を 1 行。(2) 1.4・1.5 の通知を持つ場が 1.6 へ移るときは通知の書き直しが要る —— ADOPTING の段（ドシエ）で受ける。

**測定（機械層・2026-12-06・議題 90 の採用の後の草案 b381bb48・measure_trial）**: (a) +5・(b) +3。
**採否（合議・議題 94・2026-12-06・5 / 0 / 0）**: **採った**（+3）。
## 56. T231 —— 5.4(d) の *asked of the person submitting it* の掛かり（台帳 LH-80・2 回目の読み 内部 8（M）・議題 94）

**文**: 5.4(d) *"a term about a Contribution, other than one restricting, or imposing an obligation in respect of, use of the Work or of any Result, asked of the person submitting it."*

**隙**: 末の *asked of the person submitting it* が *other than* の節に掛かる読みでは、公衆に課す寄与の部分の使用の制限が 5.1 の外になる。

**形**: (a) *"(d) a term, asked of the person submitting a Contribution, about that Contribution, other than one restricting, or imposing an obligation in respect of, use of the Work or of any Result."*（内部の案・±0 前後）。(b) 変えない。

**本文の推し**: **(a)**。理由: 語順を変えるだけで掛かりが 1 つに決まる（±0 前後）。逆側: なし（効果は 1.4 の 5.2(d) からの意図どおり）。

**反例（ドシエ・2026-12-05）**: (a) に反例なし。

**測定（機械層・2026-12-06・議題 90 の採用の後の草案 b381bb48・measure_trial）**: T231 +1（guard と 468u の 5.4(d) の句が 1 つずつ消える —— 採る PR で機械層が追従）。

（前例・採否は各節とも待ち。T228 は議題 95、ほかは議題 94。）
**採否（合議・議題 94・2026-12-06・5 / 0 / 0）**: **採った**（+1）。
## 57. T232 —— 1.7 の control の外に残る保有（排他的ライセンシーとして行使できる請求項・再許諾を禁じる受けた許諾・職務発明の報酬・専用実施権）（台帳 LH-67・2 回目の読み 席 1 4（H）・席 3 3（H）・議題 94・2026-12-06・本文 28）

**文**: 1.7 *"The Dedicator controls a claim or right if, and only if, at the time in question, the Dedicator has the right, without breaching an obligation to, or incurring a payment to, another person, to license it …"*、2.5(b) *"any Patent Claim that an act Section 2.3 describes would infringe … whether or not the Dedicator controls it"*。

**隙**: (a) 献呈者が排他的ライセンシーとして行使できる請求項は、所有も支配もしないので Patent Claim でなく、2.3 も 2.5(b) も届かない —— 献呈者が受け手を訴えられる。(b) 受けた許諾が再許諾を禁じる請求項も同じ。(c) 職務発明の報酬の規程が許諾に支払いを生じさせる会社の請求項は所有するので 2.5(b) の約束だけ（議題 89 の A の設計どおり）。(d) 専用実施権を設定した日本の請求項（特許法 68 条但し書）は所有するので約束だけで、約束は専用実施権者を縛らない。

**形**: (a) 2.5(b) の末に *"and any such claim that the Dedicator is entitled to enforce"*（+11）—— 約束の枝だけを、行使できる請求項に広げる（許諾は広げない —— ライセンサーとの契約に背く許諾を作らない）。(b) 1.7 の control を *"or is entitled to enforce"*（+5・席 1）—— 許諾まで広げる。(c) 1.7 の支払いに *"other than its employees or inventors"*（+6・席 3）—— 職務発明の報酬では control を外さない。(d) 変えない。

**本文の推し**: **(a)**、(c) を並べる。理由: (1) 排他的ライセンシーとして訴えない約束は、献呈者自身の行為の約束で、ライセンサーとの契約に背かない（訴えないだけ）—— 席 1 の穴を、許諾を広げずに閉じる。(2) (c) は議題 89 の A で「法定の報酬で落ちる請求項は約束が受ける」と決めた設計を裏返す —— 推さず並べる。(3) (d) の専用実施権者は法の層（献呈者は与えた物を与え直せない —— 許諾でも同じ）で、残る。逆側: (a) +11（B3）・排他的ライセンシーが訴えない約束が、ライセンサーとの契約の「侵害を排除する義務」に背く場面はありうる（契約の中身による —— 逐条に）。

**測定（機械層・2026-12-06・議題 90 の採用の後の草案 b381bb48・measure_trial）**: (b) 1.7 *or is entitled to enforce* +4・(c) *other than the Dedicator's employees* +5（*its* だと *another person* を拾う割れ）。**(a) の 2.5(b) 末の *"and any such claim that the Dedicator is entitled to enforce"* は空振りの読み** —— *such claim* が Patent Claim（1.7 で所有か支配）を受け、排他的ライセンシーとして行使できるだけの請求項は入らない。直した形 **(a′)** *"and any claim of a patent that the Dedicator is entitled to enforce and that such an act would infringe"* +20。ドシエの反例（約束の柱書の「授権・助力しない」が、ライセンス契約の訴えへの協力を 2.5 の違反にする）を受けて、(a′) には T207 と同じ限り *"other than as the law, or a contract made before the Dedicator applies this Dedication, requires"* を添える形も測る。LH-28 の残り（1.7 の *now* —— ドシエ (5)）と統合の下書き 3 もこの T に。
**採否（合議・議題 94・2026-12-06・5 / 0 / 0）**: **(a′) を採った** —— (c) は外した（議題 89 の A の設計を裏返す）。限りは機械層の P3（2.5(d) の段の末に 1 文 —— 限る対象を名指し、時点を契約に結ぶ・統合の「助力だけに掛ける」置き場所）。逆側: 契約がライセンシー自身に訴えを求めるとき、献呈者が自分で訴えるのは約束の違反のまま（ADOPTING に 1 行・ドシエ）。
## 58. T233 —— 共有の持分の放棄が他の共有者を強める（民法 255 条）（台帳 LH-68・席 3 2（H）・席 2 M7・席 4 M8・議題 94）

**文**: 2.1 *"The Dedicator irrevocably surrenders all Covered Rights, …"*。

**隙**: 1 人の共有者の献呈は Work の許諾にならない（著作権法 65 条 2 項・特許法 73 条 3 項）—— これは 6.1 第 2 文（他人の権利に影響しない）が受ける法の層。加えて 2.1 の持分の放棄は、日本では他の共有者に帰属する（民法 255 条・264 条 —— 写しは無い）—— 献呈に同意しなかった共有者を強め、受け手は前より悪くなる。

**形**: (a) 2.1 の放棄から *"except a share in a co-owned right whose surrender would pass to another holder"*（+14・席 3）を外す —— その持分は許諾（2.2）と約束（2.5）で受ける。(b) 変えない。

**本文の推し**: **(a)**。理由: 放棄が他人を強める所だけを語で外し、許諾と約束は残す —— 受け手は少なくとも献呈者の持分について許諾を持つ。逆側: 公有化の宣言（2.1）が共有の権利で欠ける —— 1 人の献呈では Work を公有にできないのは法の帰結で同じ。民法 255 条・264 条の写しを採掘へ。

**測定（機械層・2026-12-06・議題 90 の採用の後の草案 b381bb48・measure_trial）**: +14。
**採否（合議・議題 94・2026-12-06・5 / 0 / 0）**: **採った**（+14）。
## 59. T234 —— 寄与者の書面と署名（台帳 LH-71・席 4 H4（H）・席 2 M4・議題 94）

**文**: 10.2 *"The Dedicator adopts such a notice as the Dedicator's signature, to the extent the law permits."*、10.4（寄与者は提出で献呈者になる）。

**隙**: 寄与者は何にも署名せず、場の通知はリポジトリのもの —— 印 30 条・30A 条（許諾の書面）・伯 49〜50 条・豪 195AWA 条（人格権の同意の書面）の書面の要件を満たさない読み。10.2 の「署名として採る」は献呈者が置いた通知にだけ掛かり、寄与者の提出には掛からない。

**形**: (a) 10.4 に *"A person who submits a Contribution adopts the notice of the place to which it is submitted, and the submission, as that person's signature, to the extent the law permits."*（+30）—— 10.2 の献呈者の署名と同じ型を寄与者に。(b) 1.11 に sign-off の行を要件に（席 4 —— 提出の形を変え、sign-off の無い提出は Contribution でなくなる）。(c) 変えない。

**本文の推し**: **(a)**。理由: 書面の要件に語で近づける形を、提出の形を変えずに（寄与者の手間を増やさずに）持つ —— T201（議題 87）の献呈者の署名と揃う。逆側: 署名として採る宣言が書面の要件を満たすかは各法の問い（10.2 と同じ・LH-42）。+30（B3）。

**測定（機械層・2026-12-06・議題 90 の採用の後の草案 b381bb48・measure_trial）**: +30（T229 の後ろに当てた）。
**採否（合議・議題 94・2026-12-06・5 / 0 / 0）**: **採った**（+30）。
## 60. T235 —— 6.1 の黙示の排除が、献呈者自身の供給から法が生じさせる黙示の許諾まで否定する（台帳 LH-75・席 4 M3・席 1 8・議題 94）

**文**: 6.1 *"This Dedication gives nothing by implication beyond what its words give, and does not displace an exception or limitation that a statute places on a right, or the exhaustion of a right."*

**隙**: 献呈者が Work を組み込んだ装置を売るとき、その販売から法が生じさせる黙示の特許の許諾・法的禁反言（米 Wang・TransCore、加 Eli Lilly v Novopharm）まで 6.1 が否定すると論じる足場になる。

**形**: (a) 6.1 第 1 文の末に *", but excludes no licence that the law implies from the Dedicator's own supply"*（+13・席 4）。(b) 変えない —— 6.1 は「この献呈が」黙示で与えないと言うだけで、献呈の外の販売から生じる許諾は別、と逐条。

**本文の推し**: **(a)**。理由: 「この献呈が与えるもの」と「献呈者の他の行為から法が生じさせるもの」を語で分ける —— 受け手の救済を献呈の外で奪わない。errata E101（6.1 は黙示の付与の一般の禁止で受け手に狭い）の向きは、この献呈について保つ。逆側: +13・*supply* の範囲（無償の配布を含むか）は割れうる —— 逐条に「この献呈の下の配布を除く献呈者の販売・提供」。

**測定（機械層・2026-12-06・議題 90 の採用の後の草案 b381bb48・measure_trial）**: +13。ドシエの反例: *supply* は無償の配布も拾う読みが強い —— *"from the Dedicator's sale or other supply of an article, other than by making the Work available"* に。
**採否（合議・議題 94・2026-12-06・5 / 0 / 0）**: **採った**（+19）。
## 61. T236 —— 8.1 の否認に「法の許す限り」が無い（台帳 LH-76・席 4 M5・席 1 17・議題 94）

**文**: 8.1 *"THE WORK IS PROVIDED "AS IS", WITHOUT WARRANTY OR CONDITION OF ANY KIND, …"*、8.2 *"TO THE FULLEST EXTENT THE LAW PERMITS, …"*。

**隙**: 8.2 は句を持ち 8.1 は持たない —— 事業者が物・サービスと併せて Work を出す所（英 CRA 2015 31 条・47 条、豪 ACL 64 条・29 条 1 項 (m)）で、8.1 を条ごと落とす読み・誤解を招く表示の読みを招く。

**形**: (a) 8.1 の頭に *"TO THE FULLEST EXTENT THE LAW PERMITS,"*（+7）。(b) 変えない（2.7 の「法の許す限り」が受ける）。

**本文の推し**: **(a)**。理由: 8.2 が既に持つ句と揃えるだけで、新しい不透明は作らない（独の救済の句の不透明の読み —— LH-12 —— は 8.2 と同じ）。2.7 は遠い。逆側: +7。CRA・ACL の写しを採掘へ。

**測定（機械層・2026-12-06・議題 90 の採用の後の草案 b381bb48・measure_trial）**: (a) +7・(b) 2 文を 1 文に +8（重複 +3 = 8.2 と同じ句）—— 推しは (b)（句が権原の否認の第 2 文にも掛かる・英 CRA 17 条）。統合の下書き 2 もこの T に。採掘の写し（PR 8124 の CRA 31・47 条）: 法定の責任を外す条項を「限りで」拘束しない —— 条項全体は無効にならず、この句と噛み合う。
**採否（合議・議題 94・2026-12-06・5 / 0 / 0）**: **採った**（+8）。
## 62. T237 —— 2.6 末文が、Work に含まれる献呈していない旧版の表現まで人格権の放棄から外す（台帳 LH-78・席 3 8（M）・議題 94）

**文**: 2.6 末文 *"The waiver, the consent, and the covenant in Section 2.5(c) extend to no other work of the Dedicator."*

**隙**: 第 2 版を献呈し第 1 版はしていないとき、第 2 版の改変は第 1 版の表現の改変でもあり、献呈者が第 1 版の同一性保持権で訴える読み。経済的な権利は「Work の中の権利」で届くが、人格権は末文で他の作品から外れる。

**形**: (a) 末文に *"except so far as that work is contained in the Work"*（+11・席 3）。(b) 変えない。

**本文の推し**: **(a)**。理由: 末文の目的（献呈していない別の作品に放棄を広げない）を保ちつつ、Work に含まれる部分は Work として扱う —— 1.2 の Work（*every separable part of it*）と揃う。逆側: +11。

**測定（機械層・2026-12-06・議題 90 の採用の後の草案 b381bb48・measure_trial）**: 機械層の形 *"except as to any part of it that the Work contains"* +11 を推す —— ドシエの形 *"except as to that work as contained in the Work"* は小文字の *that work* で候補の欄が 1 つ増える。統合の下書き 6 もこの T に。

（採否は各節とも待ち。議題 94。）
**採否（合議・議題 94・2026-12-06・5 / 0 / 0）**: **採った**（+12）。
## 63. T238 —— 5.4(b) の除外を 6.3 の型に限る（LH-33・統合 5・議題 94・2026-12-06・本文 28）

**文**: 5.4(b) *"a claim for a false statement or representation (Section 6.3), or an obligation not to make a false representation that Section 6.3 describes"*

**隙**: 括弧の *(Section 6.3)* が「6.3 が述べる」に限られず、虚偽の言明の請求の全部を 2.5(d) から外すと読める（内部 L11）。

**形**: (a) *"a claim for making, or an obligation not to make, a false representation that Section 6.3 describes"*（ドシエ）/ (b) *"a claim for a false statement or representation that Section 6.3 describes"*（統合・議題 90 の K の 5.2 と同じ語）

**本文の推し**: (b) —— 語の型を 5.2 にそろえ、6.3 第 2 文の *false statement* とも揃う。

**逆側（同じ重さで）**: 6.3 の外の虚偽の言明の請求は 2.5(d) の約束の内に入る —— 受け手に広く、献呈者に重い。

**測定（機械層・2026-12-06・議題 90 の採用の後の草案 b381bb48・measure_trial）**: +2。
**採否（合議・議題 94・2026-12-06・5 / 0 / 0）**: **採った**（+2）。

## 64. T239 —— 1.3 末文 —— 承継人は献呈者から得た物を 7.2 で縛られるが、自分の物の献呈者にならない（LH-40・議題 94・2026-12-06・本文 28）

**文**: 1.3 *"Succeeding the Dedicator, or being named in Section 7.2, makes no person a Dedicator as to anything that person holds otherwise than from the Dedicator."*

**隙**: 「Dedicator から得た物については献呈者」と読ませる。

**形**: 本文の答え（2026-12-06）: 意図は「承継人は献呈者から得た物を 7.2 で縛られるが、自分の物について献呈者にならない」。形: 7.2(a) に *"as to what they acquire after this Dedication is applied"*（機械層が測った形）か、1.3 末文をドシエの *"binds a person only as Section 7.2 states and makes no person a Dedicator"*。

**本文の推し**: 7.2(a) の形 —— 1.3 末文は 1.5-3 の項（1.5 の門の一覧）が引く語なので残し、7.2 の側で時を言う。

**逆側（同じ重さで）**: 承継の後に初めて支配した請求項は 2.3 に入らない（献呈者から得た物でない）—— 1.7 末文（所有をやめても Patent Claim）・7.2(b)・7.5 が受ける範囲で足りる。

**測定（機械層・2026-12-06・議題 90 の採用の後の草案 b381bb48・measure_trial）**: +10（7.2(a) の形）。
**採否（合議・議題 94・2026-12-06・5 / 0 / 0）**: **採った**（+10）。

## 65. T240 —— 10.1 の例の通知の要約が全文と食い違う（LH-36・議題 94・2026-12-06・本文 28）

**文**: 10.1 の例 *"No rights in this work are reserved and no conditions are imposed in respect of it"*

**隙**: 通知の要約と 5.4(a)・6.3 の除外が食い違う（内部 16）。

**形**: 例の末に *"This notice summarises; the full text governs."*

**本文の推し**: (a) —— 例の中で全文が勝つと言う。議題 90 の N の例の通知の語の後ろに当てた。

**逆側（同じ重さで）**: 例が長くなる（使う献呈者が削る）。

**測定（機械層・2026-12-06・議題 90 の採用の後の草案 b381bb48・measure_trial）**: +7。
**採否（合議・議題 94・2026-12-06・5 / 0 / 0）**: **採った**（+7）。

## 66. T241 —— 2.5(a)(d) の *use* が 2.2 の列の狭い意味に読まれる（LH-30・統合 10・議題 94・2026-12-06・本文 28）

**文**: 2.5(a) *"in respect of any use of the Work or of any Result"*、2.5(d) *"treats a use of the Work"*

**隙**: 受け皿の約束が配布・改変・販売に届かない読み（席 1 L16・内部 M9・席 2 L2）。

**形**: (a) 1.12 に *use* の定義 *"\"Use\" of the Work or of a Result includes every act that Section 2.2 or 2.3 names."* / (b) 2.5(a) だけ *any act in relation to*

**本文の推し**: (a) —— 2.5(a)(d) の両方に効く。

**逆側（同じ重さで）**: 定義語にしない小文字の定義（LH-49 の型）。重複 +4。

**測定（機械層・2026-12-06・議題 90 の採用の後の草案 b381bb48・measure_trial）**: (a) +18・(b) +2（2.5(d) に届かない）。
**採否（合議・議題 94・2026-12-06・5 / 0 / 0）**: **採った**（+17）。

## 67. T242 —— 9.1 の対象の並びに派生物が無い（LH-57・議題 94・2026-12-06・本文 28）

**文**: 9.1 *"As to the Work or any Result"*（2 か所）

**隙**: 翻案・改変物に有利な読みが及ばない読み。

**形**: *"As to the Work, anything derived from it, or any Result"*（2 か所）

**本文の推し**: (a) —— 議題 90 の G の後の 9.1 に当てた。T217（対象の並びを 1 つの定義語に・束 4）を採るならそれで閉じる。

**逆側（同じ重さで）**: 重複 +8（同じ並びが 9.1 で 2 回）。

**測定（機械層・2026-12-06・議題 90 の採用の後の草案 b381bb48・measure_trial）**: +8。
**採否（合議・議題 94・2026-12-06・5 / 0 / 0）**: **採った**（+8）。

## 68. T243 —— 5.4(a) の名の権利が個人の氏名権まで外す（LH-19・議題 94・2026-12-06・本文 28）

**文**: 5.4(a) *"anything done under rights in a trademark or a name"*

**隙**: 個人の氏名権（独 BGB 12 条）まで 2.5(d) の外になる読み。

**形**: *"a trademark or a name used as an indication of origin"*

**本文の推し**: (a) —— 出所を示す名に限る。

**逆側（同じ重さで）**: 芸名のブランドは除外の内（意図どおり）。

**測定（機械層・2026-12-06・議題 90 の採用の後の草案 b381bb48・measure_trial）**: +7。
**採否（合議・議題 94・2026-12-06・5 / 0 / 0）**: **採った**（+6）。

## 69. T244 —— 7.2(c) の *death* —— 法人の献呈者は死なず解散する（統合 7・席 3 L10・議題 94・2026-12-06・本文 28）

**文**: 7.2(c) *"after the Dedicator's death"*

**隙**: 法人の著作者の人格権の後の持ち主が 7.2(c) の外。日本では死後は遺族が自分の権利（60 条・116 条）で訴える（語で閉じない後半）。

**形**: *"after the Dedicator's death or dissolution"*

**本文の推し**: (a)。2.6 の *after the Dedicator's death* も揃えるかは読みで（機械層）。

**逆側（同じ重さで）**: 遺族の固有の権利は語で閉じない（2.6 の死後の同意が 60 条の但し書を支える —— 有利）。

**測定（機械層・2026-12-06・議題 90 の採用の後の草案 b381bb48・measure_trial）**: +2。
**採否（合議・議題 94・2026-12-06・5 / 0 / 0）**: **採った**（+2）。

## 70. T249 —— 8.2(c) の *imposing a term* と 5.1 の *obligation* の語の差（統合 4 の残り・LH-23 系・議題 94・2026-12-06・本文 28）

**文**: 8.2(c) *"for imposing a term in breach of Section 5.1"*、5.1 *"impose … an obligation that this Dedication does not itself impose"*

**隙**: 「term でない obligation」を課したときに 8.2(c) の外に落ちる読み（議題 90 の B の語）。

**形**: *"for imposing an obligation in breach of Section 5.1"*

**本文の推し**: (a) —— 5.1 の語にそろえる。

**逆側（同じ重さで）**: なし。

**測定（機械層・2026-12-06・議題 90 の採用の後の草案 b381bb48・measure_trial）**: ±0。
**採否（合議・議題 94・2026-12-06・5 / 0 / 0）**: **採った**（+0）。

## 71. T245 —— 5.2・7.1 の *made available* —— 10.2 の「提供」の定義を借りると NDA の受け手が外れる（統合 9・内部 L13・議題 95・2026-12-06・本文 28）

**文**: 5.2・7.1 *"a copy of the Work that has been made available"*

**隙**: 議題 89 の D で 10.2 が「提供」を守秘の受け手を外す形で定めたので、その意味を借りると守秘の下で写しを受けた受け手が 5.2 と 7.1 を失う。

**形**: (a) *"…made available, by anyone, to anyone"*（3 か所）/ (b) 10.2 の定義が 5.2・7.1 に及ばないと書く / (c) 変えない

**本文の推し**: **議題 95（政策の選び）** —— 漏れた写しまで 7.1 の「狭めない」が及ぶ向きは議題 87 の D2 で避けた向きと張る。

**逆側（同じ重さで）**: (a) は漏れた写しも守る —— 献呈者に重い。

**測定（機械層・2026-12-06・議題 90 の採用の後の草案 b381bb48・measure_trial）**: (a) +12。
**採否（合議・議題 95・2026-12-06・5 / 0 / 0）**: **変えない（政策で残す）** —— 10.2 の時より前は material はまだ献呈されていないので、守秘の下の受け手に 5.2・7.1 が守るものは無い（失うのでなく、まだ始まっていない —— 統合の条件）。

## 72. T246 —— 2.6 の同意の *whether foreseen or not* —— 強行の法と広さの張り（2 回目の読みの 4 席・議題 95・2026-12-06・本文 28）

**文**: 2.6 *"…, whether foreseen or not."*

**隙**: 予見できない改変への事前の包括の同意を強行の法が許さない法域（仏・独・日の一部の読み）で、条ごと落ちる足場。

**形**: (a) 語を外す / (b) 変えない（政策で残す —— 2.7 の「法の許す限り」と 9.2 の切り離しが受ける）

**本文の推し**: **議題 95** —— 本文の推しは (b)（効く所で最大に、効かない所は法の限りで）。

**逆側（同じ重さで）**: (b) は強行の法の法域で同意の全体が争われる足場を残す。

**測定（機械層・2026-12-06・議題 90 の採用の後の草案 b381bb48・measure_trial）**: 語なし。
**採否（合議・議題 95・2026-12-06・5 / 0 / 0）**: **変えない（政策で残す）** —— 台帳 LH-77 は「残る」（列の部分は T251 が語で閉じる）。

## 73. T247 —— 2.3(b) の立証の負担 —— 献呈者に重い推定の要否（2 回目の読みの 3 席・議題 95・2026-12-06・本文 28）

**文**: 2.3(b) *"That the Work was processed, or was the starting point for what was made, does not by itself show that a feature was learned or extracted from it."*

**隙**: 特徴が Work から学ばれたかの立証の負担が誰にあるかを言わない。

**形**: (a) 受け手に有利な推定を置く / (b) 変えない（政策で残す —— E6 の線）

**本文の推し**: **議題 95** —— 本文の推しは (b)（2.3(b) の末文は推定を置かない設計・E6 は意図して狭めない）。

**逆側（同じ重さで）**: (b) は受け手に立証が重い場面を残す。

**測定（機械層・2026-12-06・議題 90 の採用の後の草案 b381bb48・measure_trial）**: 語なし。
**採否（合議・議題 95・2026-12-06・5 / 0 / 0）**: **変えない（政策で残す）** —— E6 の線・逆側に 3 席と LH-24。

## 74. T248 —— 登録に要る書類に署名する約束（LH-69（採掘の下書き）・議題 95・2026-12-06・本文 28）

**文**: （文なし —— 新しい条 7.6）

**隙**: 登録で後の譲受人に対抗する法域（英 CDPA 33 条・特許の登録）で、献呈者の署名が要る。

**形**: (a) *"7.6  The Dedicator covenants to sign, on request and at the requester's expense, any document that a public register requires for a licence that Section 2.2 or 2.3 gives the requester to be recorded in it."*（36 語）と 7.4 の列に 7.6 / (b) 60 語の形（人格権の放棄の書面にも）/ 仮名の献呈者の扱い: (i) 開示を求めない / (ii) 求める

**本文の推し**: **議題 95** —— 本文の推しは (a)・8.2(c) に入れない（救済は特定の履行）。仮名の扱いは票に。

**逆側（同じ重さで）**: 承認済み 56 本に同じ型は 0（新しさ）。韓国著作権法 54 条は非排他の許諾を登録の事項に入れない（採掘 PR 8126）—— 法域と権利の種類によって登録の道が無い所がある（逐条）。英 33 条 (1)(c) は「知らなかった」の要件つき・(4) は申請の時（採掘 PR 8118）。

**測定（機械層・2026-12-06・議題 90 の採用の後の草案 b381bb48・measure_trial）**: 新しい条 —— 条を足した草案で測る。
**採否（合議・議題 95・2026-12-06・5 / 0 / 0）**: **(a) を採った・8.2(c) に入れない・(i) 仮名に開示を求めない** —— 7.6 に *That covenant is subject to Section 8.2*（機械層）。

## 75. T250 —— 3.1 の約束の外に残る、Work を特定しない signal と「他人に置かせる」（統合 8 の残り・席 3 L13・議題 95・2026-12-06・本文 28）

**文**: 3.1 *"…, and will make none that identifies the Work."*

**隙**: サイト全体の robots の指示（Work を特定しない）と、他人に置かせることが約束の外（AI Act 53 条の提供者の方針の義務で、指示が在れば Work が避けられる）。

**形**: (a) 約束を広げる（Work を含むサイト全体の留保と、置かせることも約束の内に）/ (b) 変えない（政策で残す —— 議題 90 の D の向き）

**本文の推し**: **議題 95** —— 本文の推しは (b)（献呈者がサイト全体の TDM の留保を置けなくなる重さ —— 出版社の採用）。

**逆側（同じ重さで）**: (b) はサイト全体の robots で Work が学習から外れる場面を残す。

**測定（機械層・2026-12-06・議題 90 の採用の後の草案 b381bb48・measure_trial）**: (a) は語で測る。
**採否（合議・議題 95・2026-12-06・5 / 0 / 0）**: **変えない（政策で残す）** —— 議題 90 の D の向き。

## 76. T251 —— 2.6 の同意の列に「著作者の名を示さないこと」（台帳 LH-77・ドシエ・議題 94・2026-12-06・本文 28）

**文**: 2.6 *"including modification, translation, combination with other material, and use in training a model"*。

**隙**: 豪 195AWA 条は特定の行為・類型への書面の同意を求め、2.6 の列に名を示さないことが無い（4.2 にだけ在る）。

**形**: 列に *"omitting the author's name"*。*misstating* は別人の作に見せる帰属への同意と読まれ、6.3・5.4(b) の虚偽の表示の除外と張るので入れない。

**前例（採掘・2026-12-06・承認済み 56 本を SPDX の byte で script で数えた）**: 人格権に触れるのは EUPL-1.2 の一般の不行使だけ（*"In the countries where moral rights apply, the Licensor waives his right to exercise his moral right to the extent allowed by law in order to make effective the licence of the economic rights here above listed."*）—— 著作者の名を示さないことのような個々の行為を名指す文は 0 本（新しさの不利。ただし語の目的は豪 195AWA 条 (3)(a) の特定の類型への同意の要件）。委員長 Chestek 氏 2024-03-13 *"only the EUPL has an accommodation for moral rights"*（readings-7 §1.504）と一致 —— 人格権を扱わないことを理由に 1 本だけを退けない読みにも立つ（有利）。
**採否（合議・議題 94・2026-12-06・5 / 0 / 0）**: **採った**（+4）。台帳 LH-77 は「残る（政策で残す・議題 95 の T246）」—— 列の部分は閉じた。
