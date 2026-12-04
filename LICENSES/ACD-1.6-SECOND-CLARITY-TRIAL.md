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

**反例（ドシエ）**: —（待ち）
**前例と法源（採掘・2026-12-04）**: 法源は既存の写し —— 米 Restatement (Second) of Contracts 90 条（`rounds/2026-11-16-us-restatement-90-promissory-estoppel-snapshot.txt`・合理的に予見される信頼）、英 Harvey v Dunbar [2017] EWCA Civ 60（`rounds/2026-11-17-harvey-v-dunbar-2017-ewca-civ-60-promissory-estoppel-snapshot.txt`）。決める側の前例の候補は Piana 氏 2012-03（MXM・CC0・estoppel・`rounds/2012-03-license-review-mxm-cc0-piana-agnostic-estoppel-observed.txt`）—— まだ写しで当てていない。
**測定（機械層・2026-12-04・`measure_clause_overlap.py --compare`・基は 1.6 草案 52 条 3,446 語・guard の欠け 0・そろえ残し 0）**: (a) +8。
**採否（合議）**: —（待ち）

## 30. T207 —— 8.2(c) が「主張・行使」の違反だけを責任の制限の外に置き、授権・助力と利用規約の違反は制限の内に置く（席 1 M4・T195 と同じ条・2026-12-04・本文 28）

**文**: 8.2(c) *"liability for asserting a claim, or exercising a right, in breach of Section 2.5, 5.1, 5.2, or 5.3"*。

**隙（法の隙の読み 1 回目（統合・2026-12-04・3 席）・席 1 M4）**: 2.5 の「授権・助力しない」の違反（訴訟の器に資金を出す）や、5.1 の利用規約を課す違反は、献呈者自身の主張・行使ではないので、8.2 が損害賠償を外す。

**由来**: 1.5 の起草の比べ読み A3 は、1.5 の候補が責任の制限の外を「約束違反での主張・行使」から「2.5・5.1〜5.3 の違反」全部へ広げたことを差として挙げ、1.5 は 1.4 の範囲（主張・行使）に戻した —— 範囲を絞ったのは意図。

**形**: (a) *"liability for a breach of Section 2.5, 5.1, 5.2, or 5.3"* へ（−6 語前後・測りで）—— 違反の全部。(a′) *"liability for asserting, exercising, authorising, or assisting in breach of Section 2.5, or for imposing a term or measure in breach of Section 5.1 or 5.2, or for a breach of Section 5.3"*（語数は測りで）—— 席 1 の 2 つの場面だけを足す。(b) 変えない。

**本文の推し（合議にかける）**: **(a′)**。理由: (1) 授権・助力の違反は、主張の違反と同じ害（受け手が訴えられる）を受け手に与える —— 責任の線をそこで切る理由が無い。(2) (a) は 1.5 が意図して絞った範囲を全部に戻し、献呈者に重い（B2）。(a′) は害が同じ型の 2 つだけを足す。逆側: (a′) は語が増える（B3）。(a) より複雑で、列挙の外の違反（5.2 の授権の文の違反など）を残す読みを作る。T195 で 7.2 の約束を 8.2(c) に加えるなら同じ文で。

**反例（ドシエ）**: —（待ち）
**前例と法源（採掘・2026-12-04）**: 本文の中の関係の問いで、前例の型は readings-8 の「内部の矛盾」（PR 7557）—— Berkus 氏 2020-03-27 *"clauses (3) and (4) directly contradict each other, something that any drafting expert would have pointed out."*（写しは PR 7557 で置く）。個別の前例は 0。
**測定（機械層・2026-12-04・`measure_clause_overlap.py --compare`・基は 1.6 草案 52 条 3,446 語・guard の欠け 0・そろえ残し 0）**: (a′) +15。8.2(c) に T195（7.2）・T209（3.1）を組むと、末が *or for a breach of Section 3.1, 5.3, or 7.2* になり、3.1 と 7.2 は「主張」でなく違反の全部が制限の外 —— 合議で形を決める点。
**採否（合議）**: —（待ち）

## 31. T208 —— 10.4 の名指しの約束が「8.2 に服する」ので、除いた素材の作者に訴えられた受け手は献呈者に何も求められない（席 3 M4・2026-12-04・本文 28）

**文**: 10.4 *"That undertaking binds that Dedicator, is subject to Section 8.2, and imposes nothing upon You."*。

**隙（法の隙の読み 1 回目（統合・2026-12-04・3 席）・席 3 M4）**: 「8.2 に服する」は、除いた素材を特定する約束の違反の損害賠償を外す。10.2 は特定しない通知を添えた全部に当てるので、除かれた素材の作者に訴えられた受け手は献呈者に何も求められない。

**形**: (a) *"is not subject to Section 8.2"*（0 語）。(b) 8.2(c) に 10.4 を加える。(c) 変えない —— 特定の約束は献呈者の手間で、怠りの責任を無制限にすると献呈者（とくに個人）に重い（B2）。

**本文の推し（合議にかける）**: **(c)**、(b) を並べる。理由: (1) 1.6 の線は、献呈者が自分で主張する違反（8.2(c)）だけを責任の制限の外に置き、手間の怠りは制限の内に置く —— 第三者の権利が混じる危険は 6.1 が言うとおり受け手の側にもあり、ACD に固有でない（どのライセンスの寄与でも同じ）。(2) 約束は特定の履行（名指しを直す）を求める道として残る —— 損害賠償だけが制限される。逆側: (c) は席 3 の場面（献呈者が名指しを怠り、受け手が訴えられる）で受け手に救済が無い —— 台帳の状態は「残る（政策で残す: 献呈者の手間の怠りに無制限の責任を負わせない・特定の履行の道は残る / 逆側: 名指しを怠った献呈者の寄与で訴えられた受け手に損害賠償の道が無い）」と書く —— 「語で閉じない（法の限り）」とは分ける（統合の勧め・2026-12-04）。(a)(b) は受け手を守るが、献呈者の手間の怠りに無制限の責任を負わせる。

**反例（ドシエ）**: —（待ち）
**前例と法源（採掘・2026-12-04）**: 本文の中の関係の問いで、前例の型は readings-8 の「内部の矛盾」（PR 7557）—— Berkus 氏 2020-03-27 *"clauses (3) and (4) directly contradict each other, something that any drafting expert would have pointed out."*（写しは PR 7557 で置く）。個別の前例は 0。
**測定（機械層・2026-12-04・`measure_clause_overlap.py --compare`・基は 1.6 草案 52 条 3,446 語・guard の欠け 0・そろえ残し 0）**: 推しが変えないので 0。
**採否（合議）**: —（待ち）

## 32. T209 —— 3.1 は留保を「していない」と言い過去の留保を撤回するが、将来の留保をしない約束が無い（席 3 M7・2026-12-04・本文 28）

**文**: 3.1 *"The Dedicator makes no Reservation in respect of the Work. … The Dedicator withdraws any Reservation in respect of the Work that the Dedicator has the power to withdraw, whenever made, …"*。

**隙（法の隙の読み 1 回目（統合・2026-12-04・3 席）・席 3 M7）**: 将来の行為（Reservation）を前もって撤回できるかは疑わしい。5.1 は「義務」を禁じるだけで、許しを出さないことは禁じない —— 後の robots.txt や TDMRep の opt-out が、2.1・2.2 が効かない所で DSM 指令 4 条 3 項の留保を生き返らせ、AI Act 53 条 1 項 (c) の著作権の方針に従う GPAI の開発者が負ける。

**形**: (a) 3.1 の第 1 文を *"The Dedicator makes no Reservation in respect of the Work, and will make none."*（+4 語）、7.4 と 8.2(c) の約束の列に 3.1 を加える（語数は測りで）。(b) 第 1 文だけ。(c) 変えない。

**本文の推し（合議にかける）**: **(a)**。理由: (1) 将来の留保を約束で止めれば、前もっての撤回が効くかに頼らない。(2) 約束を受益者が使え（7.4）、破れば責任の制限の外（8.2(c)）—— 2.5・5.x の約束と同じ扱い。逆側: (a) 献呈者に重い —— 自分のサイト全体に robots.txt で AI の学習を拒む献呈者は、Work の頁を除外する手間を負う（ただし 3.1 第 2 文は既に「Work に結びついた信号を留保と読まない」と言う）。約束が DSM 4 条 3 項の法の上の留保の効力そのものを消すかは法の問いで、閉じない部分は (ii) の行。

**反例（ドシエ）**: —（待ち）
**前例と法源（採掘・2026-12-04）**: 法源は既存の写し `rounds/2026-11-16-eu-tdm-and-conflict-of-laws-snapshot.txt` の DSM 指令 4 条 3 項 *"The exception or limitation provided for in paragraph 1 shall apply on condition that the use of works"* … *"has not been expressly reserved by their rightholders"* … *"in an appropriate manner, such as machine-readable means in the case of content made publicly available online."*。AI Act 53 条 1 項 (c) の写しは無い。決める側の前例は 0。
**測定（機械層・2026-12-04・`measure_clause_overlap.py --compare`・基は 1.6 草案 52 条 3,446 語・guard の欠け 0・そろえ残し 0）**: (a) +6（3.1・7.4・8.2(c)）。
**採否（合議）**: —（待ち）

## 33. T210 —— 8.2 の免責の例外が「法が許さない所」の救済の句に頼る —— 独の透明性・日の消費者契約法で条ごと落ちうる（席 2 M3・席 3 M2・席 1 M8・束 4・T189 と同じ条・2026-12-04・本文 28）

**文**: 8.2 *"TO THE FULLEST EXTENT THE LAW PERMITS, THE DEDICATOR IS NOT LIABLE, … Section 8.2 does not limit: (a) liability for wilful misconduct, gross negligence, death, or personal injury, where the law does not permit it to be excluded; (b) any other liability that the law does not permit to be limited; …"*。

**隙（法の隙の読み 1 回目（統合・2026-12-04・3 席））**: 独は「法の許す限り」の救済の句を不透明（BGB 307 条 1 項）と見て縮めずに読まず、309 条 7 号で免責の全部が無効になりうる（席 2 M3）。日の消費者契約法 8 条は、事業者の献呈者が消費者に向く場面で、全部の免責は 1 項で、軽過失に限ると言わない一部の免責は 3 項で無効（席 3 M2）。指令 93/13 は裁判所が不当条項を縮めることを許さない（CJEU C-618/10）。英 UCTA s.2(2)・CRA ss.62/65（席 1 M8）。

**形**: (a) (a) の例外を条件なしに書く: *"(a) liability for wilful misconduct, gross negligence, fraudulently concealed defects, or injury to life, body, or health, or under any law on product liability that cannot be excluded;"*（*where the law does not permit it to be excluded* を消す・語数は測りで）。(b) さらに 8.2 本体を *"… IS NOT LIABLE FOR ANY LOSS OR DAMAGE CAUSED BY ORDINARY NEGLIGENCE …"* へ —— 軽過失に限ると言う（日 8 条 3 項の形）。(c) 変えない。

**本文の推し（合議にかける）**: **(a)**、(b) を並べる。理由: (1) 例外を条件なしに書けば、独の透明性の読み（救済の句が不透明）で条ごと落ちる道が細る —— 例外の範囲は 309 条 7 号・消費者契約法 8 条が免責を許さない範囲に揃う。(2) 米英で故意・重過失の免責が許される場面でも、それを免責しないことは献呈者にとって大きな負担ではない（承認済みの多くのライセンスは免責の語だけを持ち、裁判所が限る）。(3) (b) は全部の免責を軽過失に絞り、米の使い手が期待する広い免責（Apache §8 の型）から離れる —— 法域ごとに重さが逆になる。逆側: (a) 献呈者に重い —— 故意・重過失・生命身体の責任を、免責が許される法域でも負う。語が増える（B3）。独の透明性で 8.2 全体が落ちる読みは (a) でも残りうる（救済の句は本体の頭にも在る）—— 閉じない部分は (ii)。T189（8.1 の否認）と同じ束 4 で。

**反例（ドシエ）**: —（待ち）
**前例と法源（採掘・2026-12-04）**: 法源: BGB 307 条・309 条（既存の写し `rounds/2026-11-16-bgb-276-307-309-521-524-gesetze-im-internet-snapshot.txt`）、消費者契約法 8 条 3 項 *「当該条項において事業者、その代表者又はその使用する者の重大な過失を除く過失による行為にのみ適用されることを明らかにしていないものは、無効とする。」*（PR 7538）—— **3 項は、一部免除の条項が「重過失を除く過失にのみ適用」と明らかにしないと無効と言うので、(a) だけでは事業者の献呈者が消費者に向く場面で 3 項を満たさず、満たすのは (b)**。決める側: Chestek 氏 2023-02-18（readings-2 §1.258）と、2025-10-06 の「法の許す限りの句は冗長」（写しは PR 7557 で置く）。
**測定（機械層・2026-12-04・`measure_clause_overlap.py --compare`・基は 1.6 草案 52 条 3,446 語・guard の欠け 0・そろえ残し 0）**: (a) +7。guard の 8.2 の目印（*TO THE FULLEST EXTENT THE LAW PERMITS* と (b) の *that the law does not permit to be limited*）は両方残る。消える *where the law does not permit it to be excluded* は目印でない —— 意図した消しで、法の救済の句は (b) が保つ。
**採否（合議）**: —（待ち）

## 34. T211 —— 9.2 の「最小限に改訂する」は、改訂を禁じる法（独 BGB 306 条 2 項・指令 93/13）で使えない（席 2 M4・席 3 M2・2026-12-04・本文 28）

**文**: 9.2 *"A provision held invalid or unenforceable in a jurisdiction is to be reformed there to the minimum extent necessary to make it valid and enforceable while preserving its purpose. If it cannot be reformed, it is to be treated as severed there only, and the remainder as continuing in full force everywhere."*。

**隙（法の隙の読み 1 回目（統合・2026-12-04・3 席））**: 独 BGB 306 条 2 項は無効な約款の条を法律の規定で置き換え、改訂した条ではない（席 2 M4）。指令 93/13 は裁判所の縮減を許さない（席 3 M2）—— 改訂の指示は法が受け付けず、「改訂できない」の枝（分離）に落ちる。

**形**: (a) 第 1 文に *"where the law permits reformation"* を加える（+5 語前後）。(b) 改訂の文を消し、分離と 2.7 の独立に頼る（席 2 の案）。(c) 変えない —— 改訂できなければ分離の枝が働くので、結果は同じ。

**本文の推し（合議にかける）**: **(a)**。理由: (1) (c) の「結果は同じ」は正しいが、改訂を禁じる法域で「改訂せよ」と指示する文は、条全体を不透明と読ませる足場になる（独 307 条）—— 法が許す所に限ると書けば、本文が法と食い違わない。(2) (b) は改訂を許す法域（米の blue pencil 以外の多く）での救済を失う。逆側: +5 語（B3）。改訂を許すかを法域ごとに受け手が調べることになる —— ただしそれは (c) でも同じ。

**反例（ドシエ）**: —（待ち）
**前例と法源（採掘・2026-12-04）**: 法源: BGB 306 条 2 項（既存の写し）。指令 93/13 の 6 条と CJEU C-618/10 の写しは無い。決める側: Piana 氏 2012-03-06（CC0 の審査）*"This is NOT a clause that resolves contradictions. This is standard language in any agreement I know, and it is called \"severability clause\""* —— 写しはまだ確かめていない。
**測定（機械層・2026-12-04・`measure_clause_overlap.py --compare`・基は 1.6 草案 52 条 3,446 語・guard の欠け 0・そろえ残し 0）**: (a) +5。
**採否（合議）**: —（待ち）

## 35. T212 —— 「You」が「許しを行使する者」なので、許しが効かない所で受け皿の約束の相手から外れる（席 2 M5・2026-12-04・本文 28）

**文**: 1.4 *""You" means any person or automated system exercising a permission given here."*。2.5 *"The Dedicator covenants not to assert or exercise against You …"*。

**隙（法の隙の読み 1 回目（統合・2026-12-04・3 席）・席 2 M5）**: 許しが法域で効かない所（仏 L131-6 で予見できない利用形態が許諾から外れる・席 2 M1 など）では、その行為をする者は「与えられた許しを行使する者」でなくなり、受け皿の約束（2.5）の相手からも外れる —— 受け皿が要る所で受け皿が外れる。

**形**: (a) 1.4 を *"any person or automated system that does, or purports to do, an act that this Dedication permits or purports to permit"* へ（語数は測りで）—— 2.5(a)・2.5(d) の *"which this Dedication permits or purports to permit"* と同じ線。(b) 変えない。

**本文の推し（合議にかける）**: **(a)**。理由: (1) 受け皿（2.5 の約束・2.7 の独立）は、許しが効かない所で働くためにある —— You の定義がその所で人を外すのは、2.7 の目的と食い違う。(2) *purports to permit* は 2.5 で既に使う語で、新しい語を作らない。逆側: You が広がる —— 許しの外の行為（献呈の範囲の外）をする者まで You と読まれないよう、*an act that this Dedication permits or purports to permit* に限る。T190 の made available の定義が You を使うので、合わせて読む。

**反例（ドシエ）**: —（待ち）
**前例と法源（採掘・2026-12-04）**: 本文の中の関係の問いで、前例の型は readings-8 の「内部の矛盾」（PR 7557）—— Berkus 氏 2020-03-27 *"clauses (3) and (4) directly contradict each other, something that any drafting expert would have pointed out."*（写しは PR 7557 で置く）。個別の前例は 0。
**測定（機械層・2026-12-04・`measure_clause_overlap.py --compare`・基は 1.6 草案 52 条 3,446 語・guard の欠け 0・そろえ残し 0）**: (a) +11・重複 +2。
**採否（合議）**: —（待ち）

## 36. T213 —— 10.2 の narrower notice に時の限りが無い —— 後で付けた狭い通知が、既に献呈した素材を外すと読める（席 1 M2・T190 と同じ束・2026-12-04・本文 28）

**文**: 10.2 *"It does not apply this Dedication to material that a narrower notice placed by the Dedicator puts under other terms."*、7.1 *"Nothing in it lets a further term or restriction, silence, delay, or non-enforcement by the Dedicator narrow what it gives as to any copy of the Work that has been made available."*。

**隙（法の隙の読み 1 回目（統合・2026-12-04・3 席）・席 1 M2）**: narrower notice がいつ置かれたかを 10.2 は言わない —— 献呈者が後の版で狭い通知を足し、既に献呈した素材を「他の条件の下」と言い直す足場になる。7.1 は写しについて狭めを禁じるが、10.2 の「適用しない」と 7.1 の「狭めない」のどちらが勝つかを語で決めていない。

**形**: (a) 10.2 の文を *"… that a narrower notice placed by the Dedicator, no later than this Dedication's notice, puts under other terms."*（語数は測りで）。(b) 変えない —— 7.1 が勝つと逐条で書く。

**本文の推し（合議にかける）**: **(a)**。理由: 後の狭い通知が既に献呈した素材に及ばないことを、7.1 との優先の読みに頼らず 10.2 の語で決める。逆側: 同じ版の中で、献呈の通知より後に（別の commit で）置いた狭い通知の扱いが、置いた順の事実に依る —— 受け手は履歴を読むことになる（T175 の反例 (3) と同じ型の判定の負担）。

**反例（ドシエ）**: —（待ち）
**前例と法源（採掘・2026-12-04）**: 本文の中の関係の問いで、前例の型は readings-8 の「内部の矛盾」（PR 7557）—— Berkus 氏 2020-03-27 *"clauses (3) and (4) directly contradict each other, something that any drafting expert would have pointed out."*（写しは PR 7557 で置く）。個別の前例は 0。 同じ事柄を別々の場所が扱う型（Fontana 氏 2014-04-13）にも当たる。
**測定（機械層・2026-12-04・`measure_clause_overlap.py --compare`・基は 1.6 草案 52 条 3,446 語・guard の欠け 0・そろえ残し 0）**: (a) +6。
**採否（合議）**: —（待ち）

## 37. T214 —— 2.3(a) の組み合わせの語が寄与にだけ在り、Work と装置のシステムの請求項が外れると読める（席 1 M6・2026-12-04・本文 28）

**文**: 2.3(a) *"as to the Work or anything derived from it, where the infringement is caused by subject matter in the Work, including, where the Work is a Contribution, by its combination with the material it was submitted for inclusion in"*。

**隙（法の隙の読み 1 回目（統合・2026-12-04・3 席）・席 1 M6）**: 組み合わせの語が寄与にだけ在るので、他の場面（Work と処理装置を組み合わせたシステムの請求項）では組み合わせが外れる、と反対から読ませる。

**形**: (a) *"where the infringement is caused, in whole or in part, by subject matter in the Work, alone or in combination with other material"*（語数は測りで）—— Apache の *"alone or by combination"* の型。(b) 変えない —— *caused by subject matter in the Work* は、システムの中でも Work の中身が原因の侵害を含む。

**本文の推し（合議にかける）**: **(b)**、(a) を並べる。理由: (1) (a) の *in part … in combination with other material* は、Work が小さな要素にすぎない組み合わせの請求項まで許諾に入れ、献呈者に重い（Apache の *by combination* は寄与者の寄与と Work の組み合わせに限る —— 任意の素材との組み合わせではない）。E6 と T175 の流れ（1.4 で原因の線を引き、1.5・1.6 で狭めた）を戻す。(2) 現の語は「Work の中身が原因」で、システムの中でも原因の線は引ける。逆側: (b) は席 1 の反対の読み（寄与以外は組み合わせが外れる）を残す —— 逐条に「*caused by subject matter in the Work* はシステムの中の侵害も含む」と 1 行書くのが条件。統合の勧め（2026-12-04）: 反対の読み（組み合わせの語は寄与にだけ在り、他では外れる）が本当に立つかを、先にドシエの反例で当てる —— 立たなければ台帳は「閉じた（効果が 1 つに決まる）」、立てば「残る（政策で残す: <理由と逆側>）」。(a) は受け手に広く、システムの請求項の争いを語で閉じる。

**反例（ドシエ）**: —（待ち）
**前例と法源（採掘・2026-12-04）**: **承認済みの前例が在る（有利・(a) の側）** —— UPL（2015 承認）の許諾は *"(b) any piece of software and/or hardware listed in the"* LARGER_WORKS の file に挙げたものに及ぶ（`rounds/2014-04-to-2015-02-license-review-upl-cited-observed-1of3.txt`）。ソフトウェアとハードウェアの組み合わせへ許諾を広げる形が承認済みに在る。ただし UPL は挙げた物に限り、(a) の *in combination with other material* は限らない —— 推しの (b) の理由 (1)（任意の素材との組み合わせは献呈者に重い）は残り、(a) を採るなら「挙げた物」の型に寄せる形が中間の案になる。
**測定（機械層・2026-12-04・`measure_clause_overlap.py --compare`・基は 1.6 草案 52 条 3,446 語・guard の欠け 0・そろえ残し 0）**: 推しが変えないので 0。
**採否（合議）**: —（待ち）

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
