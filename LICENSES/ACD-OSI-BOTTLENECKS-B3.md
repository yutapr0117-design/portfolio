---
file: LICENSES/ACD-OSI-BOTTLENECKS-B3.md
audience: 次のセッションの実装者（一次読者）/ OSI license-review participants / 監査人
last-updated: 2026-12-27
reachable-via: ACD-OSI-BOTTLENECKS.md
canonical-ref: LICENSES/ACD-OSI-BOTTLENECKS.md (索引・分類・集計はあちらが canonical・切り出し元)
---

# OSI Approval Bottleneck Register —— B3（長さ・測定が解消経路を示した）

`ACD-OSI-BOTTLENECKS.md` が byte の advisory（200,000）を越えたので、2026-11-30 に深掘りの節で大きい B3 と B8 をそれぞれ別 file へ移した（B10 を 2026-11-15 に移したのと同じ形）。本文は移す前と 1 字も変えていない。B3 の追記はここへ書く。
B3 の行（日本語の索引の表と、審査者向けの英語の索引）は `ACD-OSI-BOTTLENECKS.md` に残る。

## B3 —— 長さ。測定が解消経路を示した

**版の注（2026-11-29）**: この節の条番号と語数は、2026-09 に ACD-1.0 の本文を測ったもの（1.0 の §2.9・§15・§16・§1.10・§2 の語）。1.4 では条番号と語が変わった（例: 1.0 §2.9 の `not executory` の分類は E5・E30 で外れ、1.4 §2.9 は別の文）。1.4 の長さの権威は register の B3 の行と `ACD-1.0.submission-reference.md` の文長の行。

**なぜ承認上の問題か（事実）**: Chestek 氏は 2024 年（委員長の在任中だが、*"in my personal capacity"* と署名した通で）に長さに触れ、精読していないと明記した。2026 年（委員として）には冗長さと、禁止・制約の多さ（原文は *proscriptive*）から、他者による採用を疑問視し、承認の候補として適さないようだと書いた。
*"**I have not read these licenses in detail** because the are extremely long, approximately 4500 words"*（2024-10-05・*the are* は原文のまま・2026-12-25 訂正: 旧文は 2 つの句を原文と逆の順につないでいた）と
[*"It is now 3888 words, longer than the GPLv3. It is **excessively wordy** and proscriptive. These qualities mean that no one other than you will ever use this license, so it does not seem to be a good candidate for approval."*](rounds/2026-06-license-discuss-linkumori-chestek-mission-creep-wordy-observed.txt#L36-L39)（2026-06-23・2026-11-30 訂正: 旧文は「3888 words … excessively wordy … not a good candidate for approval」と継ぎ合わせ、*"does not seem to be"* を落として断定に強めていた）。
**ACD-1.0 は 4,896 語**（本体 4,574）で、**両方より長い**。

**測定（本体 4,574 語・2026-09-09）**

| 区分 | 語数 | 割合 |
|---|---|---|
| **gap 部**（§6 ML/TDM 282・§8 特許 583・§9 機械生成物 176）| **1,041** | **23%** |
| **machinery 部**（§1 575・§2 558・§13 108・§14 98・§15 328・§16 356）| **2,023** | **44%** |
| その他（§3 §4 §5 §7 §10 §11 §12）| 1,510 | 33% |

**最小の解消方法（分類 2 / 3 / 4・gap 損失ゼロ）**

| 対象 | 語数 | 削れる理由 |
|---|---|---|
| §2.9 | 111 | *"not executory"* は forum が決める分類（**E5 が既に記録**）。事実だけ述べて結論を落とす |
| §15.2 / §15.3 / §15.5 / §15.6 | 168 | 単複・contra proferentem・沈黙・代理否認。**MIT / 0BSD は 1 つも持たない** |
| **§16.4 + §16.5** | **165** | 改変した本文を同じ名と識別子で頒布することの制限と、翻訳の例外。**落とすと E2 / E3 / E12 と #108 隣接も同時に縮む** |
| §1.10 "Reservation" の inline 化 | 当初 ≈40 → 実測 0 | §6.2 / §6.3 に加え §2 にも用例がある。3 箇所への展開はかえって長くなるため撤回（変更履歴 §2.6） |
| §2.5 の圧縮 | 当初 ≈45 → 実測 55 | §2.2 は撤回不能を述べる。依拠に基づく estoppel の根拠を §2.5 に残した短縮案は 90 → 35 語（変更履歴 §2.6） |

**合計 ≈529 語（本体の 12%）。** ← **2026-09-09 に実際に置換文を起草して数え直した結果、正しくは 306 語（6.7%）である**（内訳と起草文は `ACD-1.1-CHANGELIST.md` §2.6）。**見積もりは 42% 外れていた** —— 節の大きさを削減量として数えたためで、§2.9 は事実を残すので 56、§15.5 は統合なので 57、§16.4+§16.5 は書き足すので 45、**§1.10 の inline 化は撤回**（"Reservation" は §2 でも使われており、74 語の列挙を3 箇所へ展開すれば長くなる）。

**そしてこれで足りないことが分かった** —— 改定後は全体で約 4,590 語で、**Chestek 氏が長さを論じた別ライセンスの 2 例（3,888 / 約 4,500）をどちらも下回らない**。**B3 は「無駄を削る」問題ではない。** そして **(b) 構造変更（説明的な節を附属文書へ出す）も成立しない** ——測って否定した（`ACD-1.1-CHANGELIST.md` §2.7）。**附属文書は審査対象ではないので移せるのは「争われても条文で答える必要がないもの」だけ**だが、引用密度が最も低い 4 節（§14 責任制限 / §13 無保証 / §5 不行使の合意 / §15 解釈・可分性）は**どれも移せない**（無保証条項の不在は permissive ライセンスとして成立しない／§5 は §3 が無効な場合の受け皿で§4.4 と対の中核主張（2026-11-29 注: 「受け皿」は 1.4 の構造と合わない —— 1.4 §2.4 は §3〜§6 を互いに独立に並べ、§4.4 は `not as a fallback for it` と書く。移せない理由は、§5 が §3 の成否に依らず働く足場であることの方）／§15.4 は他条が名指しで参照）。

**残る道は (c) 本文内での圧縮のみで、対象は §1 + §2 + §15 + §16 = 1,797 語（本体の 39%）。**
**3,888 語を下回るにはこれを半分以下にする必要があり、gap を損なわずに可能かは未実証。**
**§2.8 の試作では、長い定義 3 件がそれぞれ 23・19・4 語短くなった（計 228 → 182 語、約 20%）。** 意味を保てたという評価は、この置換文を作った起草者による。
**その率を機構部 1,797 語すべてに外挿しても約 360 語**（外挿であって測定ではない）で、
§2.6 の 306 語と合わせて **4,896 → 約 4,230 語。3,888 語には届かない。**

**2026-09-10 夜・実物で確かめた**（**語数はその後の errata 修正で動いた** —— 権威は草案自身の宣言と Check 468。2026-09-11 実測 **4,866 語**）: 1.1 草案は **4,742 語・77 条**（1.0 は 4,896 語・82 条）で、
**正味 −154 語（3.1%）にしかならなかった。** 内訳は **機構部で −302**、
**正確さのために +148**（E12 の notice の限定 +18 / E16 の opt-out 可視化 +55 /
E15 の因果の限定 +75）。**削減の半分が、欠陥を閉じる語で相殺された。**

**そこから出る、B3 についての最も重要な事実**: **長さは正確さと直接競合する。**
**「短くする」を目標にすると、閉じるべき欠陥を閉じない方向へ圧力がかかる。**
我々は**正確さを選んだ**（言い過ぎを削るのに語が要るなら、語を足す）。
**したがって B3 は successor でも解消されない。**

**🔴 2026-09-24 追記（上の 4,742 / 4,866 は凍結前の途中値だった）**: **凍結された 1.1 は 5,051 語・78 条で、1.0（4,896 語）より +155 語（+3.2%）長い。** 1.2 草案は**その時点で** 5,299 語・80 条（+403 語・+8.2%）だった。**草案は伸びるので現在値は草案冒頭の申告を読むこと**（Check 468c が実測と照合する・2026-09-26 時点は 5,335 語）。1.1 は凍結 pin が実測と一致させている。**この節は「1.1 で −154 語」までしか書いておらず、successor が 1.0 より短いと読める状態で止まっていた。** **結論（縮められるが答えきれない）は変わらない。変わったのは向きで、successor は実際には長くなり、長さは正確さと競合するという上の事実を実物が裏づけた。**

**2026-11-04 追記 —— 語数ではなく読みの分岐を対象に、1.4 草案で試した（`ACD-1.4-CLARITY-TRIAL.md`）。** 採用したのは −157 語（§2.8・§12.4 の理由の文 −79 / §13.2 への案内と §11.4 の理由の文ほか −63 / §1.3 と §9.1 のパラメータの名指し −15）で、本文が自分で作っていた反対解釈の分岐が 3 件と、§4.6 の指示語の分岐が 1 件消えた。草案全体は 1.3 の 5,443 語より短くなった（現在値は草案冒頭の申告が権威）。
**⚠ 逆側**: 理由の文 9 件のうち 6 件は残した。§6.5 前半と §8.4 は審査者向けの文書が本文の言葉として引いており、§11.3 は §9.4 が偽の著作者表示の扱いとして名指す先そのもので、§8.3 は操作条項の指示語の先である。**理由の文は反対解釈の種であると同時に、我々の答えの置き場でもある** ——四隅の原則（#124）のもとでは、外すと答えが本文の外へ出る。**−157 語は本文の約 3% で、下の結論は変わらない。**

**🔴 2026-11-24 —— 下の結論は「削る」案だけを測ったもので、「同じことを 1 度ずつ述べ直す」案を測っていなかった（6c の指摘・§1.480）。** 1.5 草案（T146・`ACD-1.5-EARLY-CLARITY-TRIAL.md` §12）は、1.4 の 80 条を 50 条にまとめ直して、載せた日に **3,168 語**（その後の束で動いた。現在値は草案の道具が測る）（題名から・空白区切り。第 1 条から *END OF TERMS* の手前までは 3,157 語）になった。GPL-3.0（5,644・4,617）より題名から 2,476 語、条文で 1,460 語短く、Chestek 氏が 2026-06 に長さを理由に挙げた 3,888 語も下回る。45 語超の文は 1.4 の 28 / 191 から 4 / 144、最長の文は 93 から 51 語（`measure_clause_clarity.py`）。意味が動いた所は `ACD-1.5-CHANGELIST.md` の「T146 で意味が動く所」に 1 行ずつ在る。

**効く理由は短さでなく「2 度言わない」こと**（Chestek 氏 2026-01-24・§1.481）で、提出文で短さを承認の理由に立てない —— Perens 氏 2017-10-23 は、同じ効果で短いだけのライセンスの承認を *"an active disservice to the community"* と書いた。 **2026-11-26（§1.493）**: 2019 年以降の決める側の通を書き直しの語で拾うと、効果を変えずに短くしただけの書き直しを受け入れた文は見つからず、2026 年に見た書き直しは *"a poor attempt at rewriting the MIT license"* と呼ばれた（Chestek 氏 2026-03-29・AIAL v2）。受け入れられた平易な書き直しの Blue Oak（2024 承認）は、法律家が書き、特許の許諾という機能を足していた（Villa 氏 2023-11）。**逆側**: 1.5 は他人のライセンスの書き直しでなく同じ steward の次の版で、OSI は版の更新を受け入れてきた（MPL 2.0・EPL 2.0）。1.5 は効果の差を 31 項、公開の一覧に挙げており、「効果を変えずに短くしただけ」ではない（その分、効果の差の記録を問われる）。**逆側の逆**: Blue Oak の受け入れの条件（法律家が書いた）は ACD に無い（B1）。

**逆側**: (1) 凍結していない。提出対象は ACD-1.4 のままで、1.4 については下の結論が立つ。(2) AI のモデルが 1 日で書き直した本文で、法律家も第三者も読んでいない。文脈なしの読みは agent のもので、人の審査ではない。(3) 2 か月の敵対的な検査を受けた 1.4 の文を置き換えた —— 回帰試験は開いた欠陥を 20 件あまり見つけて直したが、見つけられなかったものが無いことは示さない。(4) 理由の文を外したので、審査者の問いに本文の言葉で答える場所が減った。(5) McCoy Smith 氏 2019-05-11 は、複雑さそのものは却下の理由でなく、曖昧さを生む単純さは理由になると書いた。長さが答えになるかは、曖昧さが増えていないときだけである。

**2026-11-24 までの結論（削る案について・提出対象の 1.4 に当たる）: B3 は「解消できる項目」ではなく「縮められるが答えきれない項目」である。**
gap 部 1,041 語を削れば届くが、**それは B10（新規性の根拠が残っているか・最高位）を
悪化させるので取引として成立しない。** **残る緩和は本文の外にある短い入口だけ**で、
2026-09-09 の実測では送る文面 972 語 / 入口ページ約 1,900 語（**同日の B13 の表は 2,402 語で、git の同日版も 2,402 語。約 1,900 は誤り**）/ objection-map 653 語（`wc -w`・空白区切りなら 634。数え方は B13 の表の注）＝
**当時の提出文面だけを本文全体と比べると、972 ÷ 4,896 ≈ 19.9% だった。** この比率に別紙の長さは含めていない。
**⚠ 2026-09-24: 送る文面は 1,362 語になった**（+40%・現在値の権威は `submission.md` §B.0 の見出しで、Check 460 (p) が実測と照合する）。増えた分は来歴と弱点の開示であって削れる無駄ではないが、**唯一の実効的な緩和である短い入口が、本文の 1/5 から 28% へ伸びている。**
**置換案の削減量は、§2.6 の条項整理で 306 語、§2.8 の定義 3 件で 46 語、合わせて 352 語。** この数は試作を元の文と比較した値で、公開版どうしの純減は上の版別比較を参照。対象の置換は gap 条項に及ばない。

**より大きな再設計**: §1 の定義 10 件のうち `Contribution`（§2.6 のみ）と
`Machine-Generated Material`（§9 のみ）を使用箇所へ inline すると更に ≈100 語。
**ただし §1 は前方参照が 3 件ある（E13）ので、並べ替えと同時に行う。**

**変更によって失うもの**: §15.2〜§15.6 は「争われたときの防御」であって「許諾の内容」ではない。 ここでの条番号は ACD-1.0 のもの。人格権の §12.6 が参照する可分性の条項は、旧 §15.4 から新 §15.2 へ移った（`ACD-1.1-CHANGELIST.md` の新旧対照表）。
**失うのは防御であって gap ではない。** §16.4 を落とすと**識別子が固定テキストを指す保証**が
消える —— これは §16.4 の目的そのものなので、**代替（凍結 + 公開 digest）で置き換えられるかを
検討してから決める。**

**変更後も残る gap**: §6 / §8.4 / §9 は 1 語も触らない。**23% がそのまま残る。**

**副作用・新たな反論**: 短くすると「防御が薄い」と読まれうる。ただし
**MIT・0BSD・Unlicense はいずれもこの種の防御を持たずに承認されている**ので、
**先例のある方向への移動である。**

**外部確認**: 不要（AI だけで前進可能）。**status: successor candidate 化済み** ——条項ごとの判定は `ACD-1.1-CHANGELIST.md` §2.5。

**⚠ 見積もりを 1 件撤回した。** 当初「§16.4 + §16.5 を落として 165 語」としたが、§11 の問い（**これが無いと何が壊れるか**）を当てると **§16.4 は登録されるまでの橋**だと分かった ——MIT / 0BSD / Unlicense が同じ条項を持たないのは **SPDX と OSI がテキストを固定しているから**で、**ACD-1.0 はまだどちらにも載っていない**。**削除ではなく §16.5 を §16.4 へ統合**し、見積もりは 165 → 約 85 語となった。その後、置換文による実測（`ACD-1.1-CHANGELIST.md` §2.6）で、この統合による削減は **45 語**、全候補の合計は **306 語**と確定した。

---

**2026-11-16 に足した —— 長さを確かさの代価とする読みと、その逆（`review-readings-2.md` §1.255・portfolio-2f・どちらも参加者の発言）。** Ian Lance Taylor 氏 2004-02（`license-discuss`）は AFL について [*"rather more likely to be legally sound. However, for that very reason, it is much longer."*](rounds/2004-02-license-discuss-simple-permissive-taylor-length-soundness-observed.txt#L33-L34)（Taylor 氏がその文で勧めたのは Academic Free License で、想定した読者は MIT のようなライセンスを求める人だった。語数一般に確実さを対応させた測定ではない） と書き、同じ月に Alex Rousskov 氏は [*"new 100 page legal license attached has fewer chances succeeding in real world, no matter how many lawyers are happy"*](rounds/2004-02-license-discuss-non-lawyers-rousskov-100-page-observed.txt#L26-L28) と書いた。**ACD への当たり方は半分**: Taylor 氏の読みは、長さが法律家の起草から来る確かさの代価だという前提に立つ。ACD は法律家の起草ではない（B1）ので、長さを確かさの印として引くことはできない。Rousskov 氏の側（長いものは実際には使われにくい）は、そのまま当たる（B2）。**同じ向きの 2 つ目の記録は、構造が長さを生むと言う**: Rick Moen 氏 2015-10-02（`license-discuss`・`review-readings-2.md` §1.256）は CC0 を、献呈が効かない法域で働く許諾を含むので確かだと評し、*"(On the gripping hand, this causes its full text to be lengthy.)"* と添えた。こちらは法律家の起草を前提にせず、献呈＋許諾という構造が長さを生むと言うので、§3＋§4＋§5 を並べる ACD にはより当たる。**逆側**: 構造が長さの理由になっても、ACD は CC0 の約 5.6 倍で（長さの行）、構造だけでは説明しきれない。

**2026-11-16 に足した —— 複雑さと致命的な問題を理由に却下した方がよかったかもしれない、という振り返り（`review-readings-6.md` §1.458・portfolio-9b）。** Richard Fontana 氏 2016-08-20（`license-discuss`・opensource.org のアドレスから・NOSA 2.0）*"Possibly, in retrospect, the better approach with NOSA 2.0 would have been to outright reject it as being way too complex with a number of likely or actual fatal problems."* 同じ通で Fontana 氏は *"Even now, I still think NOSA 2.0 can be fixed without revising it beyond all recognition."* とも書いた。**理由は連言である**（複雑すぎる、かつ致命的な問題を多く持つ）—— Chestek 氏の長さの文（#116）と同じく、片方だけを取らない。ACD の長さは前者に当たり、後者は B1（法律家の審査が無い）の側の問いになる。**逆側**: 逆向きの評も記録に在る —— Nelson 氏 2008-01 の委員会報告 *"Rosen suggests that this license is worthless because it is too simple."*（THINGIEsthetic Permissive License について、Rosen 氏の評を Nelson 氏が伝えた文。Nelson 氏は続けて、短く単純なので OSD には合うはずだという見方を書き、名前の変更を求めて、勧告は *"Return to the submittor for revision."* とした）。短すぎても長すぎても批判されうる。

**2026-11-23 に足した —— 新しいライセンスに求められる明確さの水準と、法が既に定めることを条に書くことへの問い（`review-readings-6.md` §1.459・portfolio-d7）。** Josh Berkus 氏 2015-06-12（`license-review`・TOPPERS）*"If this were not a legacy license, I would push to replace that with the phrase "one of the following two conditions" just to make it completely clear.  Given that it is legacy (and thus, already in use with that wording), I think a framing paragraph on the OSI page is sufficent."* —— 使われてきた旧来のライセンスには語のぎこちなさを許し、新しいライセンスには「完全に明確」を求めた。ACD は新しく、使用も 1 件なので、高い側の基準が当たる（B2・B13）。Karl Fogel 氏 2014-06-30（`license-review`・委員会報告のスレッドで、NOSA 2.0 の 3F 項について NASA の Geurts 氏に答えた返信。個人の懸念として述べた文）*"In general, I worry about building trademark-law-type provisions into licenses that are really about copyright"*（続けて *"I'm not a lawyer, however"* と留保した）—— ACD-1.4 の §11.3 と §11.4 は、法が既に定める限界（偽りの表示・データ保護とプライバシー等の権利・他人の権利）を条で述べており、告知の形であっても「要るのか」が長さの論点として向く。**逆側**: Brian Behlendorf 氏 2004-09-28 は、Apache が商標の文を禁止から告知（*"nothing gives you the right to use"*）に変えた後、*"So far, we have not noticed a change in behavior of licensees due to the change of license"* と書いた。ACD-1.4 の §11.1 はその告知の形に在る。Perens 氏 2010-04-05 の *"The ultimate purpose of a license is to guide the judge in his or her ruling."* は、条を足して読みの分岐を閉じる作業を支える側に在る（ただし、裁判所の目で読んだのは法律家ではない・B1）。

**2026-11-23 に足した —— 「効果の無い語は置くな」と「条件か否かを書け」は同じ人の文で、ACD の説明の文はその間に在る（`review-readings-6.md` §1.461・portfolio-d7）。** Pamela Chestek 氏 2020-12-26（OIN License）*"If the words aren't meant to have any effect, they shouldn't be there."* —— ACD-1.4 は条の効果を述べ直す文を多く持つ（§11.3・§11.4 の *"states a limit of the Dedication's reach; it is not a condition upon You"*、§16.4 の *"Both provisos are conditions upon distributing the text, not upon any use of the Work"*）。**逆側**: 同じ人が翌年の 2021-06-09（3D Slicer）に問うたのは *"The question was whether the phrase in the 3D license is a condition on the copyright grant or not."* で、条件なら、法を守らなかったときに著作権の許諾が終わり OSD 6 に反する、という理由からの問いである（「条件か否かを書け」は同氏の語ではなく、この問いから我々が引いた読みである）。Lawrence Rosen 氏も同じ日に [*"In my license, intentionally, only the licensor makes promises!"*](rounds/2021-06-license-review-3d-slicer-rosen-only-licensor-promises-observed.txt#L43-L43)（Rosen 氏は、3D Slicer の *you further agree* は受領者も同意する相互の条件、AFL / OSL の *Licensor promises* はライセンサーだけの約束だと対比した） と書き、AFL / OSL のこの条は *"expressly NOT a license condition to which the licensee agrees"* だと述べた。ただし、同じ通に引かれた条の字に「条件でない」と述べる語は無く、Chestek 氏は 2 つの条とも *"neither states whether the requirement is a condition of the license"* だと読んでいた（Rosen 氏はこの読みを *"simply wrong"* と退けた）。ACD の述べ直しの文は、条件か否かを決める働きを持つときは置き、持たないときは置かない —— この基準で条ごとに当てるのは 1.5 の試作の候補である（5e へ送った）。上の Berkus 氏 2015 と同じ線を、Richard Fontana 氏 2019-05-17（LBNL BSD の旧来の承認）は明文で書いた: [*"I believe we have higher standards around open-ish license drafting quality today than we had ~15 years ago"*](rounds/2019-05-license-review-lbnl-fontana-higher-drafting-standards-observed.txt#L27-L29)。Fontana 氏は次の文で *"Not sure if anyone agrees with that"* と留保しており、個人の見解として書かれている —— この見解に立てば、ACD は新しいライセンスとして、高い側の基準で読まれる。

**2026-12-27 に運んだ —— 「要らないと思うが念のため」明文で足した、と起草者が書いた前例（`review-readings-6.md` §1.455・B13 と B3）。** Lawrence Rosen 氏 2002-10-29 は、承認を求めていた OSL 1.1 の草案に使用の許しの条を足し、[*"I don't actually believe that this provision is legally necessary in many jurisdictions but, just in case, I wanted to express the understanding of the open source community about the *use* of software."*](rounds/2002-10-license-discuss-right-to-use-rosen-observed.txt#L21-L23) と理由を述べた。ACD-1.4 の §6.5 も、§6 が *"states expressly what Sections 3 to 5 and 8 would in any event permit"* と書いて同じことをする。言い直しそのものは異例ではない。**逆側**: Rosen 氏の条は 1 文で、ACD の §6 は 5 つの項である。長さの弁護には使えない。OSL 1.1 が承認された記録は見つかっていないので「承認された前例」とも書かない。1.7 草案は §6.5 に当たる文を落としている。

**2026-11-16 に足した —— 撤回不能を繰り返して述べることは「少し冗長」と読まれうる（`review-readings-2.md` §1.260）。** Josh Berkus 氏 2025-08-15 の MIT-I への文（全文と逆側は `review-precedents.md` §1.47）。ACD は撤回不能を §2.2・§3.1・§4.1・§8.1 の語と §10.4 で述べる。語数を減らす候補になるかは 1c の判断（2f の振り分け）。**逆側**: 4 か所はそれぞれ別のものに付いている —— §2.2 は献呈そのもの（*"made irrevocably"*）、§3.1 は Covered Rights の放棄（*"irrevocably surrenders, abandons, and relinquishes"*）、§4.1 は Covered Rights の許諾、§8.1 は特許の許諾（どちらも *"irrevocable"*）。権利の放棄（surrender）が法で許されず waiver は許される所での waiver を定める §3.3 には、撤回不能の語が無い（条の対応は 2026-12-03 に ACD-1.4 の本文で照らした）。1 か所にまとめると、どの権利が撤回不能かの読みが割れうる。

**2026-11-18 に足した —— 法的な不確実性を減らし、読みを一意にする試作は、語を足して買う（portfolio-30・数は草案の冒頭の *"This draft:"* の語数 —— `sync_stated_counts.py` が実測で揃える —— を commit ごとに読んだ）。** 2026-11-16 の T81 の前の草案は 5520 語、2026-11-18 の main（T96 の後）は 5623 語で、2 日の試作（T81〜T96）で +103 語。各試作の増減（その commit の前後の草案の冒頭の語数の差・2026-11-18 に測った）: 足した側 —— T82（§14.1・法が除外を許さない故意・重過失・人身の責任の除外・反例での直しを含め +29）、T90 と T91（§5.1 の不当利得、§5.2 末段の同梱した写し・2 巡を含め合わせて +30）、T94（§8.1・§8.4・4 法域の特許法の行為の語・+6 —— 申出を裸の *offer* にして短くした）。削った側 —— T92 と T93（§15.3 の第 2 文を外す −21 と、§5 の「許すと称する」+8 で、合わせて −13）、T80（§8.4 の閾値の理由・−12）。束 1（T97〜T99・+20）は反例待ちで、この数に入っていない。**読み**: 語の多くは「法域ごとに違う法の語に名指しで当てる」か「割れる読みを 1 つに閉じる」ために足され、どれも CHANGELIST の行が理由と逆側を持つ。B3 の上の段（Moen 氏 2015 の「構造が長さを生む」）と同じ向きで、確かさの費用として説明できる。**逆側（重い）**: 長さそのものが審査者の負担で（Fontana 氏 2016 の「複雑すぎる」・上の段）、+103 語は 1.3 → 1.4 の差（5443 → 5623・+180）の半分を超える。一意化の試作が足した語が、新しい割れを持ち込むこともある（T96 の §1.7 は 30 の反例で直した）—— 足す前に、閉じる読みが本当に立つかを反例で当てる手順が、長さの側の歯止めになっている。

**2026-12-02 に足した —— 短さそのものは価値ではない、という 2007 年の逆側の材料（`review-readings-8.md` §1.516・portfolio-7ffc）。** Lawrence Rosen 氏 2007-12-28（`license-review`・5 行未満の寛容型 "Æsthetic Permissive License" の提出へ・理事でも顧問でもない —— 2008-03-12 の理事会の議事録に名が無い。委員会の役は議事録では分からない）[*"What about all the other IP rights that might be embodied in a work?"*](rounds/2007-12-license-review-aesthetic-permissive-rosen-too-simple-observed.txt#L27-L27) / [*"A license can be so simple as to be worthless."*](rounds/2007-12-license-review-aesthetic-permissive-rosen-too-simple-observed.txt#L29-L29) —— 短い本文が何に答えないか（著作権の外の知財・*instrument* の語・保存の場所）を並べた。この問いに答える ACD-1.4 の節（§7 のデータベース権・§8 の特許・§12 の人格権）は合わせて 948 語（85・571・292）で、1.4 の 5,879 語（register の B3 の行）の約 16% にとどまる —— **1.4 の長さの多くは、この 3 節の外に在る**（条の見出しから次の条の見出しまでを python の split で数えた・2026-12-03）。Rosen 氏の発言から、これらに必要な語数までは導けない。**逆側**: (1) 5 行未満の本文への 2007 年の個人の文で、ACD の長さを支持した文ではなく、委員会の決定でもない。同じ会話で採用を先に問うた Nelson 氏は当時の委員長だった（`ACD-1.0.against.md` #4）—— 有利な面の Rosen 氏より、不利な面の側が決める側に近い。(2) 長すぎないことは示さない —— 条ごとの必要は別に示す（`ACD-1.0.against.md` #6 に運んだ同じ会話の文）。(3) B3 の不利（ACD-1.4 は GPL-3.0 より長い）はそのまま残る。

**2026-12-17 に足した —— 最近の審査で短さと要件の分かりやすさが評価として書かれた（`review-readings-9.md` §1.548 項 12）。** Berkus 氏 2026-04-17（CNPL・本人は開発者として書いている）[*"speaking as a developer, the requirements to comply with this license seem clear."*](rounds/2026-04-license-review-cnpl-berkus-clear-requirements-short-observed.txt#L29-L30)、短さについて [*"but if there is it's not as short as yours."*](rounds/2026-04-license-review-cnpl-berkus-clear-requirements-short-observed.txt#L34-L34)。**不利**: 短さは決める側が口にする評価で、ACD-1.4 は 5,879 語。**有利**: 従う要件の分かりやすさは、条件をほぼ持たない ACD に当たる。**逆側**: 短さを言う文の前半は、既存のライセンスで足りるかもしれないという疑い（B10）である。本人は開発者として書き、特許の条が法的に働くかは法律家に任せた（この時は委員長ではない —— 在任の表では 2026-02 まで）。CNPL-1.0 はその後、委員会が [*"Poor drafting; no response"*](rounds/2026-11-15-osi-board-minutes-2026-09-24-snapshot.txt#L52-L52) として却下した（2026-09-24 の理事会の議事録）—— 要件が分かりやすいという評は、起草が足りるという評ではない。1.6 草案の語数を減らす作業（議題 114・116・123）は同じ向き。

**理事会は 2005 年に、不明確な語の説明が得られなかった提出を却下した（`ACD-1.0.review-readings-14.md` §1.607・両側）**: 2005-09-12 の議事録は、CeCILL について [*"Mr. Nelson moves to reject because explanation of unclear terms were not clarified"*](rounds/2026-12-24-osi-board-minutes-2005-09-12-snapshot.txt#L78-L78) と記す。明確さ（B3・B13）は、OSD の条とは別に、却下の理由として実際に使われたことがある。その CeCILL は、2013 年に 2.1 が承認された（§1.604）。不明確で退けられた提出が、版を改めて通った例である。**逆側**: どの語が不明確だったかは、議事録の 1 行からは出ない。同じ日に Nelson 氏（委員長）が `license-discuss` に出した報告は、委員会の勧告を [*"rejection because of unclear source distribution language."*](rounds/2005-09-license-discuss-committee-report-three-criteria-observed.txt#L582-L583) とし、理事会は勧告どおりに採決したと書く。2013 年の承認は別の字についてで、8 年かかった。20 年前の、理事会が月ごとに採決した手順の下の記録である。

**2026-12-26 に足した —— 次に出す本文（1.7 草案）の文の長さと、長い文がどの条に在るか（issue 21579・Claude Duet）。** 1.6 までの値は `against-2.md` #329 に在り、1.7 草案の値はどこにも無かった。`measure_clause_clarity.py` と同じ定義で、第 1 条から *END OF TERMS* の手前までを 1 度に測った。1.0〜1.6 の文の値は既存の記録と一致した（1.0 の語数 4,571 は、上の節の 4,574 と範囲の切り方が違う）。

| 本文 | 語 | 文 | 平均 | 45 語超 | 最長 | 45 語超のうち従属の語が 2 回以上 |
| :-- | --: | --: | --: | --: | --: | --: |
| 1.0（投稿した版） | 4,571 | 175 | 26.0 | 18（10.3%） | 81 | 11（61.1%） |
| 1.4（出す版） | 5,542 | 191 | 28.9 | 28（14.7%） | 93 | 17（60.7%） |
| 1.5 | 3,468 | 151 | 22.8 | 9（6.0%） | 58 | 6（66.7%） |
| 1.6 | 5,384 | 209 | 25.6 | 25（12.0%） | 110 | 24（96.0%） |
| **1.7 草案** | 5,240 | 210 | 24.8 | 24（11.4%） | 94 | 19（79.2%） |

**長い文の在りか。** 受け手が最初に読む条から、45 語超の文が減った。

| 何を述べる条か | 1.4 の 45 語超の文 | 1.7 草案の 45 語超の文 |
| :-- | :-- | :-- |
| 著作権などの許諾 | 3（§4.2 75 語・§4.3 60 語・§4.6 60 語） | 1（§2.2 の末文 47 語） |
| 特許の許諾 | 2（§8.1 77 語・§8.4 79 語） | 2（§2.3(b) 50 語・§2.3 の末文 63 語） |
| 条件が無いこと | 1（§10.3 59 語） | 0（第 4 条） |
| 不行使の約束とその例外 | 6（§5.1〜§5.3） | 9（1.7 草案の §2.5 に 5・§5.1・§5.2・§5.4(a)・§5.5(b)） |
| 通知・寄与・適用のしかた | 3（§1.9・§2.6・§16.2） | 6（1.7 草案の §1.11・§10.2 に 2・§10.4 に 3） |
| そのほか（定義・承継・免責・解釈ほか） | 13 | 6（1.7 草案の §1.7 に 2・§7.2・§7.5・§8.1・§8.2） |

**答えに使える所**: *"It is excessively wordy"* と問われたとき、次の本文は、条件が無いことを述べる条に 45 語を超える文を 1 つも持たないと言える。平均 24.8 は、比べた承認済み 5 本（2026-11-23 の取得）を含む 6 本の中で 3 番目に短い（短いのは OSL-3.0 の 24.4 と MPL-2.0 の 24.7）。

**逆側（同じ重さで）**:

1. 文が短いことは明晰さではない（道具の docstring）。この表は、読みやすさも基準 4 への適合も示さない。
2. 従属の語を 2 つ以上持つ長い文は、1.4 の 17 から 19 に増えた。最長も 1 語長い。減ったのは 1.6 に対してで、1.4 に対してではない。
3. 長い文は、約束の例外（§2.5・§5）と寄与（§10.4）に寄った。審査者が読みの割れを探すのは例外の側である。§10.4 の 1 文は従属の語を 9 つ持つ（85 語）。
4. 1.5 はどの列でも 1.7 草案より短い。1.6 で語が増えたのは、法の隙を閉じる限りを足したためである。閉じた理由を条ごとに答えられなければ、短い版が在ったことが不利に働く。
5. 出す版の標識は 1.4 のままで、1.4 で出せば上の 1.4 の行で読まれる。

**1.8 で分ける試作の候補**（1.7 は固定の前なので、誤りの直しのほかは入れない）: 1.7 草案 §5.2 の回避の授権の文（94 語）、§1.11 の定義の文（89 語）、§7.5（89 語）、§10.4 の素材を示す約束の文（85 語）。分けると掛かり先が新しい割れを生みうるので、反例を当ててから採る。
