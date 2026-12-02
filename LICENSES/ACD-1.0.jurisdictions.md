---
file: LICENSES/ACD-1.0.jurisdictions.md
audience: ai, human (提出者), 監査人, 採用検討者, 学術研究者, 第三者全般
last-updated: 2026-12-02
canonical-ref: LICENSES/ACD-1.0.txt (凍結中の本文・唯一の権威) / LICENSES/ACD-1.0.clause-reference.md (逐条リファレンス) / LICENSES/ACD-1.0.review-responses-clauses.md (§31 に日本法の論点)
---

# ACD-1.0 — 法域別に「どこが問いになるか」

```
本書の性質 : **答えではなく、問いの所在と本文の手当ての地図**である
            弁護士の確認を経ていない (READY-TO-SUBMIT.md「残る弱点」1)
書き方     : 各法域について「問い」「本文の手当て (条番号)」「確立していないこと」の 3 段
禁じ手     : **断定しない。** 助言を得ていない領域で法理を断定するのは、
            review-responses-meta.md Q10 が警告する
            「confidently invented doctrine」の実演にほかならない
```

> **版の注（2026-11-29・72）**: 本書は ACD-1.0 のために書き始めた。**版を名乗らない「本文の手当て」の条番号と §1 の表は 1.0 の番号と構造**で、後から足した段（日付つきの追記）の多くは提出対象の **ACD-1.4** の本文に当てて書いてある（その段は版か日付と試作の番号を名乗る）。番号が 2 つの版で別の条を指す所がある —— **§15.4 は 1.0 では切り離し（1.4 では §15.2）、1.4 では「英語が正文」**。1.4 で構造が変わった所は §1 の表の下の「ACD-1.4 では」に並べた。審査者に 1.4 について答えるときは、そこと `ACD-1.4.txt` で当て直す。

## 0. なぜこの文書があるのか

「あなたの国では効くかもしれないが、うちの国では効かないのでは」は、公有化型の instrument に
**必ず**向けられる。そのとき有効なのは、法理を語ることではなく **「その問いは認識していて、
本文のここで手当てしてある」と条番号で示すこと**である。

**手当てがあることと、それが有効であることは別**である。本書は前者しか主張しない。

## 1. 全法域に共通する構造（これが答えの土台）

どの法域の話であっても、答えの骨格は同じである。

| 層 | 条項 | 本文が用意する手当て（その効力を確認した表ではない） |
|---|---|---|
| 放棄（public domain 化）| §3.1 / §3.2 | §3.3（公有化を許さず waiver を許す法なら waive する）→ それも駄目なら §15.4 が最小限の修正、修正できなければ**その法域に限る**切り離しを求める |
| ライセンス | §4.1〜§4.3 | **§3 の成否を許諾の条件にしない**（§4.4）。当該法域での許諾の成立・効力は別の確認事項 |
| 不行使の約束 | §5.1〜§5.3 | §5.3 は承継人にも及ぶと定める。約束の効力と承継人に対する拘束力は、それぞれ当該法域での確認事項 |
| 特許 | §8.1 / §8.4 | ライセンスが無効なら §8.6 が**同じ範囲の不行使の約束**へ切り替わる |
| 人格権 | §12.1 | 一身専属・譲渡不能・放棄不能の法域では §12.2 が**不行使の約束**へ切り替わる |

**§2.4 が「§3・§4・§5・§6 は互いに独立」と定めているのが要**である。段階的なフォールバック
（まず §3、駄目なら §4）ではなく、**本文は利用者に §3 が効いたかを判定する義務を課さない**
（§4.4 が明示。1.0 では §8.6・§12.2 は法域ごとに切り替わる層で、1.4 はそれも並置にして §12.2 が §12.1 について同じことを言う）。
これは本文上の条件の説明であり、**独立と宣言した各層が当該法域で有効だという確認ではない**。

**ACD-1.4 では（上の表は 1.0 の番号と構造・2026-11-29 に 72 が 1.4 の本文に当てて足した）**: 1.0 の表の
特許と人格権の行は「効かなければ約束へ切り替わる」二段構えで、**1.4 はその 2 つも並置にした**。
§8.6 の不行使の約束は *"does not wait for either licence to be held ineffective: it is given for every jurisdiction"*、
§12.2 の約束と同意は *"given for every jurisdiction, whether or not Section 12.1 has effect there"*（T101）。
不行使の約束が承継人に及ぶのは 1.0 では §5.3、1.4 では §5.3 が §2.8 の人を名指す（法の許す限り）。
切り離しは 1.0 の §15.4、1.4 の §15.2（*"it is to be treated as severed as to that jurisdiction only"*）。
**逆側**: 並置にしても、ある法域で §3・§4・§5 のどれも効かない場合に §15.2 の改釈と切り離しだけで目的が残るとは言えない
（§10）。どの層も効かない法域の有無は、我々には確かめられていない。

> **English (use when asked "does this work in my country?"):**
>
> The honest answer is that I cannot confirm the effect of each layer in each jurisdiction.
> The text makes Sections 3, 4, 5 and 6 independent (Section 2.4), and does not make the
> Section 4 grant depend on Section 3 being ineffective (Section 4.4). Section 5 is a separate
> covenant, but its enforceability also needs to be assessed. Section 15.4 (Section 15.2 in
> ACD-1.4) calls for reformation or severance **as to that jurisdiction only**; that instruction
> does not establish that another layer will remain effective. The drafting therefore removes
> a dependency on abandonment failing, but it does not prove that permission survives every
> legal objection. We have not established that at least one layer will operate in every
> jurisdiction; the limits in this document's Section 10 below apply to this answer too.

---

## 2. 日本（**Dedicator（適用者）の所在地**・必ず問われる）

**問い**: 著作権を放棄できるのか。人格権は放棄できるのか。

**本文の手当て**: §3.3（公有化が不可で waiver を法が許すなら waive する）/ §4.4（§3 に依存しないライセンス）/
§12.1（可能な範囲で放棄）→ §12.2（一身専属・譲渡不能・放棄不能なら不行使の約束）/ §12.3（**この Work に限定**）/
§12.4（承継人）。

**確立していないこと**: 著作権法は放棄の手続を定めておらず、放棄の可否は条文上明らかではない。
人格権については 59 条が一身専属と定めており、放棄は認められないとするのが一般的な理解である。
**§12.2 の不行使特約が、どこまでの範囲で・誰に対して効くかは、助言を得ていない。** 条文で言える狭まり（2026-11-16・portfolio-30）: 59 条 *「著作者人格権は、著作者の一身に専属し、譲渡することができない。」* は譲渡を禁じるが、不行使の約束を禁じる文は無い。死後については 60 条ただし書が、著作者の意を害しない行為を外す（`rounds/2026-11-16-minpo-chosakukenho-e-gov-api-snapshot.txt`・下の 2b の段）。
`review-responses-boilerplate.md` Q31 に詳しい姿勢を書いてある。

**取り戻しの問い（2026-11-08 追記・e-Gov 法令 API で原典）**: 著作者が考えを変えて取り戻す規定は、
出版権についてだけ在る。84 条 3 項は「複製権等保有者である著作者は、その著作物の内容が自己の確信に
適合しなくなつたときは、その著作物の出版行為等を廃絶するために、出版権者に通知してその出版権を消滅させる
ことができる。」と定め、ただし書で損害の事前の賠償を求める。出版権は権利を「専有する」もの（80 条 1 項）で、
§4 の非独占の許諾はそれに当たらないので、この規定は §4 に及ばない。§2.8 の *"A transferee takes subject
to it to that extent"*（1.4・1.0 は *"A transferee takes subject to them"*）は、63 条の 2「利用権は、当該利用権に係る著作物の著作権を取得した者その他の第三者に対抗することが
できる。」と同じ向きである（登録は要らない）。**確立していないこと**: 方式も相手方の特定も無い一方的な
付与である §4 が 63 条の「利用の許諾」に当たり、受領者の地位が 63 条の 2 の「利用権」に当たるかは、
助言を得ていない。

**なぜ §12.3 が限定しているか**: §12.3 は §12.2 の不行使の約束を Work に限る。無制限の約束より、**限定したほうが生き残る**という判断による（§12.1 の放棄は §12.3 の限りの外）。

**§2.3（知らない受け手）（2026-11-16 追記・我々の読み・条文は未取得）**: 日本でも、§4 を著作権法 63 条の利用の許諾（契約）と読めば、民法 527 条（承諾の通知を要しない場合は、承諾の意思表示と認めるべき事実があった時に契約が成立する）の下で、申込みを知らない受け手に「承諾の意思表示と認めるべき事実」が在るかという、ドイツ（§3 の段）と同じ問いが立つ。**有利な面（弱い）**: 著作権法は放棄の手続を定めておらず、放棄の可否は条文上明らかでない（上の「確立していないこと」の段）。放棄を認める読みが立つなら、§3 が効く分、知らない受け手の地位が §4 の成立に頼る場面は少なくなる —— ただしその読みの出典（学説・判例）は取っていない（2026-11-20 訂正・portfolio-30: 11-16 にここへ「著作財産権の放棄は一般に可能と解されている」と出典なしに書き、同じ節の本体と食い違っていた・portfolio-50 の照合で見つかった）。条文は後で e-Gov 法令 API から取れた: 527 条 *「申込者の意思表示又は取引上の慣習により承諾の通知を必要としない場合には、契約は、承諾の意思表示と認めるべき事実があった時に成立する。」*（`rounds/2026-11-16-minpo-chosakukenho-e-gov-api-snapshot.txt`）。

### 2a. 30 条の 4 —— 例外は広い。だが**但書がある**（2026-09-19 に原典で確認）

**e-Gov の法令 API から取得した本文**（`345AC0000000048`）:

> **第三十条の四** 著作物は、次に掲げる場合その他の当該著作物に表現された思想又は感情を自ら
> 享受し又は他人に享受させることを目的としない場合には、その必要と認められる限度において、
> いずれの方法によるかを問わず、利用することができる。**ただし、当該著作物の種類及び用途並びに
> 当該利用の態様に照らし著作権者の利益を不当に害することとなる場合は、この限りでない。**
> …　二　**情報解析**（多数の著作物その他の大量の情報から、当該情報を構成する言語、音、影像
> その他の要素に係る情報を抽出し、比較、分類その他の解析を行うことをいう。）の用に供する場合

**日本の例外は非営利に限られない。** その意味で **§6 の追加価値は、EU や英国より小さく見える** ——
**そこまでは我々に不利な事実である**（`review-corpus.md` にも同趣旨が書いてある）。

**しかし但書がある。** 「著作権者の利益を不当に害する」かどうかは**当てはめの問題**で、
**学習用に販売されているデータセットのような事例をめぐって議論が続いている。**
**権利者本人の明示の許諾があれば、その当てはめを争う必要が無くなる。**

**つまり日本における §6 の価値は「例外が無いから要る」ではなく、
「例外はあるが条件付きで、その条件の当てはめを消せる」である。** ——**主張を弱い方へ言い直す。**

**⚠ 但書とは別に、*入口*の条件も当てはめである（2026-09-20 に外部レビューが指摘し、原典で確かめた）。**
30 条の 4 の本文は **「享受し又は他人に享受させることを目的としない場合」**に限って許す。
**享受目的が併存する利用**（学習と同時に鑑賞・提供の目的を持つ場合）や、
**学習データに類似する出力を意図的に得る利用**では、**そもそも入口の条件を満たさない**と
論じられうる ——**但書（「利益を不当に害する」）に進む前に落ちる経路がもう 1 本ある。**
**§6 の価値はここでも同じ形である** ——**権利者本人の明示の許諾は、この入口の当てはめも消す。**
**⚠ ただしこれは我々の読みではなく、条文の構造から言えることに限る** ——
**どの利用が「享受目的の併存」に当たるかの実務は、我々は測っていない。**

### 2b. 59 条と 60 条 —— §12.2 と §12.4 に、それぞれ対応する条文がある

> **第五十九条** 著作者人格権は、著作者の一身に専属し、譲渡することができない。
> **第六十条** 著作物を公衆に提供し、又は提示する者は、**その著作物の著作者が存しなくなつた後に
> おいても**、著作者が存しているとしたならばその著作者人格権の侵害となるべき行為をしてはならない。

**59 条は「譲渡できない」と述べる。** 放棄の可否は条文が直接答えておらず、
**実務は不行使特約（＝約束）で扱う** ——**これが §12.2 の形そのものである。**

**60 条は §12.4 の日本における referent である。** §12.4 は
*"any person entitled to exercise or enforce Moral Rights in the Work after the Dedicator's death"*
まで、1.0 では *"to the fullest extent the law permits the Dedicator to bind them"*（1.4 は *"to the fullest extent the law permits"*）拘束すると述べており、**60 条（および 116 条の遺族による請求）が、まさにその「死後に行使しうる者」を
作っている。** **§12.4 は抽象的な用心ではなく、名前のある制度に対応している。**

---

**2026-11-16 追記 —— 条文の逐語と、不確実性を狭める 3 つの条（portfolio-30・`rounds/2026-11-16-minpo-chosakukenho-e-gov-api-snapshot.txt`・我々の読み）**:
(1) **§2.8（承継人の拘束）は、著作権法 63 条の 2 が裏づける（①に近い）**。*「利用権は、当該利用権に係る著作物の著作権を取得した者その他の第三者に対抗することができる。」* —— 2020 年の改正以後、利用の許諾で生じた利用権は、登録なしに著作権の譲受人に対抗できる。§4 の許しを 63 条の許諾と読む限り、Dedicator が著作権を譲っても受け手の許しは残る。**逆側**: 63 条 3 項は利用権を *「著作権者の承諾を得ない限り、譲渡することができない。」* とするが、§4.1 が *"transferable"* と書くので、その承諾は本文にある。知らない受け手（§2.3 の段）に利用権が成立するかは別の問い。
(2) **§2.2・§8.2 と贈与の解除は、550 条の 2 つの絞りで当たりにくい**。*「書面によらない贈与は、各当事者が解除をすることができる。ただし、履行の終わった部分については、この限りでない。」* —— ACD は公表された書面で、付与は公表の時に効力を生じる（履行が終わる）と読む。ドイツ・フランスの忘恩による撤回（§3・§4 の段）に当たる条文は、民法の贈与の節に無い（判例に背信的な行為による解除を認めた例があるとされるが、確かめていない）。前提として、549 条は贈与に *「相手方が受諾をすることによって」* と受諾を求めるので、知らない受け手に対しては、贈与としても成立しない。
(3) **§12.2・§12.4 と死後の保護は、60 条ただし書が狭める**。59 条 *「著作者人格権は、著作者の一身に専属し、譲渡することができない。」* —— 1.0〜1.3 の §12.2 が名指す *"personal to the author, inalienable"* に当たる（1.4 草案の §12.2 は T101 で引き金を持たなくなり、約束と同意が全法域で §12.1 と並んで働くので、59 条に当たるかを問わない）。60 条は死後も侵害となるべき行為を禁じるが、ただし書は *「その行為の性質及び程度、社会的事情の変動その他によりその行為が当該著作者の意を害しないと認められる場合は、この限りでない。」* —— 著作者が生前に §12.2 で不行使を約し、同意を与えたことは、その行為が著作者の意を害しないことの強い材料になる。§12.4 が遺族（116 条）を拘束するかは本文の主張で、60 条ただし書はそれとは別の道で同じ結果に寄る。

**§14.1 と消費者契約法 —— 事業者でない Dedicator には当たらず、事業者なら 8 条 3 項が「法の許す限り」型の書き方を問う（2026-11-16 追記・portfolio-30・`rounds/2026-11-16-shohisha-keiyaku-ho-2-8-e-gov-api-snapshot.txt`・我々の読み）**: 2 条 2 項は事業者を *「法人その他の団体及び事業として又は事業のために契約の当事者となる場合における個人」* とし、3 項は消費者契約を *「消費者と事業者との間で締結される契約」* とする —— 事業の外で無償に ACD を当てる個人には、8 条がそもそも当たらない（英国の UCTA 1 条 3 項・§7 と同じ向き・狭まる）。事業者が当てる場合、8 条 1 項 1 号は責任の *「全部を免除し」* する条項を、2 号は故意・重過失の責任の *「一部を免除し」* する条項を無効とする —— T82 の除外（法が除外を許さない故意・重過失の責任）は 2 号の範疇と重なる。**新しい論点（逆側）**: 8 条 3 項 *「当該条項において事業者、その代表者又はその使用する者の重大な過失を除く過失による行為にのみ適用されることを明らかにしていないものは、無効とする。」* —— 一部免除の条項は、軽過失にだけ当たることを明示しないと無効になる。§14.1 は *"EXCEPT FOR ANY LIABILITY FOR WILFUL MISCONDUCT, GROSS NEGLIGENCE, ..."* と故意・重過失を名指して外すので、「軽過失にのみ当たる」ことを語で示していると読める（T82 がこの点も閉じた）。ただし除外は *"IN EACH CASE WHERE APPLICABLE LAW DOES NOT PERMIT IT TO BE EXCLUDED"* に条件づけてあり（旧文は T82 の草案の語を引いていた・T102 で替わった）、3 項の「明らかにしていない」に当たると読まれる余地は残る（確立していない・問い 9）。

**人格権の 19 条・20 条と、特許の通常実施権（2026-11-20 追記・portfolio-30・オーナーの依頼で法令を分担して読んだ分・`rounds/2026-11-19-jp-chosakukenho-19-20-30-4-tokkyoho-68-78-94-99-snapshot.txt`・我々の読み）**:
(1) **§10.2（表示を求めない）を 19 条 3 項が法の側から支える**: *「著作者名の表示は、著作物の利用の目的及び態様に照らし著作者が創作者であることを主張する利益を害するおそれがないと認められるときは、公正な慣行に反しない限り、省略することができる。」* —— 表示の省略は、条件つきながら法そのものが認める。§12.2 の約束と同意は、その条件の外の省略にも及ぶ。
(2) **T122（§11.3 と §12）への当たり方**: 19 条 1 項後段は *「その著作物を原著作物とする二次的著作物の公衆への提供又は提示に際しての原著作物の著作者名の表示についても、同様とする。」* —— 改変版（二次的著作物）を出すときの元の著作者名の表示にも、氏名表示権が及ぶ。日本の氏名表示権は「名を表示するかしないか」の権利で、英国 84 条のような「偽の帰属」を名指す権利ではない。元の表示を残したまま改変版を出す受け手（30 が T122 に送った反例）は、日本では氏名表示権の侵害より、同一性保持権（20 条）と §12.2 の同意の側の問いになる。
(3) **20 条 2 項 3 号はプログラムの改変の一部を外す**: *「特定の電子計算機においては実行し得ないプログラムの著作物を当該電子計算機において実行し得るようにするため、又はプログラムの著作物を電子計算機においてより効果的に実行し得るようにするために必要な改変」* は同一性保持権の外 —— 英国（81 条 2 項）ほど広くないが、ソフトウェアの改変の一部を法が外す。
(4) **§2.8 と §8 は特許の側でも 99 条が裏づける（狭まる向き）**: *「通常実施権は、その発生後にその特許権若しくは専用実施権又はその特許権についての専用実施権を取得した者に対しても、その効力を有する。」* —— 著作権の 63 条の 2（上の段）と同じく、§8.1 の許諾を 78 条の通常実施権と読む限り、特許権の譲受人に対抗できる。**§8.1 の *"transferable"* と、94 条 1 項の承諾主体・移転経路は分けて確認する**。[同項](https://laws.e-gov.go.jp/law/334AC0000000121)は、列挙された裁定による通常実施権を除き、実施の事業とともにする移転、所要の権利者の承諾を得た移転、相続その他の一般承継という別の経路を定める。承諾を使う経路では特許権者の承諾が要り、**専用実施権についての通常実施権なら、特許権者と専用実施権者の両方の承諾**を要する。献呈者の *"transferable"* という表示をその者の承諾の意思表示と読むとしても、それだけで別の権利者の承諾まで代替するとはいえない。この表示が必要な各当事者の有効な事前承諾となるかは、同項の存在だけでは確定しない。**照合の来歴（2026-12-01・AI〔ChatGPT〕）**: e-Gov の検索収録本文で 94 条 1 項全体を照合した。直接表示からは本文を取得できなかった。旧写しは同項の冒頭を逐語、後半を道具の言い換えとして残した観測記録であり、後半の承諾主体を省いた旧説明を今回補正する。著者本人や弁護士による検討の完了を意味しない。68 条は特許権の効力を *「業として」* の実施に限るので、業でない受け手の行為はもともと特許の外。

**§5.1・§8.1・§8.6 —— 許諾だけでは下流の第三者への権利行使は止まらない、と知財高裁が述べた（2026-11-20 追記・portfolio-30・判決要旨は `rounds/2026-11-19-jp-ip-high-court-2023-10-04-r3-ne-10061-non-assert-snapshot.txt`・我々の読み）**: 知財高裁 令和5年10月4日（令和3年(ネ)第10061号）の判決要旨 2(1) は、特許の実施許諾契約に *「不起訴の合意に関する条項もないから」*、許諾者が、許諾を受けた者の販売した機械装置で第三者が生産した製品に *「本件の特許権を行使してはならないとの義務を負うと解することはできない」* とした（許諾を受けた者は契約の当事者、第三者は当事者でない）。**有利な面**: ACD は両方を持つ —— §8.1 の許諾は契約の相手を名指さず、§1.6 の *You*（許しを行使する者すべて）に与えられ、§2.3 で知らなくても持てる。§8.6 は *"covenants not to assert … against You"* の不起訴の約束を、許諾の有効性を待たずに置く。要旨が「無かったから」権利行使が妨げられなかった 2 つを、ACD は文で持つ。**不利な面・確立していないこと**: 要旨は不起訴の合意の有効性を正面から判示していない（無かった事例）。§8.6 が契約の当事者でない下流の第三者のために効くか（第三者のためにする契約・民法 537 条の受益の意思表示）は、§2.3 の段と同じ問いに戻る。**判決の全文（2026-11-20 追記・`rounds/2026-11-19-jp-ip-high-court-2023-10-04-full-text-third-party-term-snapshot.txt`）**: 全文に「第三者のためにする」と 537 条の語は無く、判決はこの問いに触れていない。ただし裁判所が探した条項の形は、*「一審原告が機械を製造し、これを第三者に販売した場合に、一審原告に付与した独占的通常実施権に起因して、」* *「その第三者に対する一審被告による本件特許権の行使が妨げられる旨の定めは何ら存せず」* —— 許諾を受けた者の買主への権利行使を妨げる旨の定め。ACD では §8.1 の許諾が *transferable* で *"transfer the Work or anything derived from it"* を含み、§8.6 の約束が *You*（§1.6・許しを行使する者すべて）に向くので、買主はそれ自体 *You* として約束の名宛人になる —— 第三者のためにする契約の構成に頼らずに済む読みが立つ（我々の読み・判決はそのような定めの効果を判示していない）。

**§1.4・§1.9 —— 職務上の著作物では、寄与を出した社員でなく使用者が権利を持つ（2026-11-27 追記・portfolio-72（本文の役）・`rounds/2026-11-19-jp-chosakukenho-15-urhg-43-69b-employee-works-snapshot.txt`・我々の読み）**: 著作権法 15 条 2 項は *「法人等の発意に基づきその法人等の業務に従事する者が職務上作成するプログラムの著作物の著作者は、その作成の時における契約、勤務規則その他に別段の定めがない限り、その法人等とする。」* —— プログラムでは、法人等の名義で公表するかを問わず、使用者が著作者（著作権と人格権の両方の持ち主）になる。プログラムでない著作物は 1 項が、法人等の名義の下に公表するものに限る。**1.4 への当たり方**: §1.4 の Dedicator は *"to the extent that person or entity holds or may hold Covered Rights, Moral Rights, or patent claims in it"* の者（かつこの Dedication を適用した者）なので、社員が業務で書いた patch を適用した（§2.6 の提出をした）使用者が Dedicator になり、社員は持つ権利が無い限りで Dedicator でない。§1.9 の寄与は *"by or on behalf of the person"* の提出で、社員の提出は使用者のための提出と読めるので、§2.6 の *"the person making it becomes a Dedicator"* は使用者に掛かる側で読むのが自然である。1.5 草案の 10.4 は *"each person on whose authority … it is submitted"* を名指してこれを語で言う。**ドイツは向きが違う**: UrhG 69b 条 1 項は *"so ist ausschließlich der Arbeitgeber zur Ausübung aller vermögensrechtlichen Befugnisse an dem Computerprogramm berechtigt, sofern nichts anderes vereinbart ist."* —— 使用者が持つのは財産的な権能の行使で、著作者は社員のまま人格権も社員に残る。UrhG 43 条はプログラム以外の職務上の著作物に、雇用関係の *"Inhalt oder dem Wesen"* から別のことが生じない限り、著作者の規定を当てる。ゆえにドイツでは、使用者が Covered Rights の Dedicator、社員が人格権の Dedicator になりうる 2 人の形で、1.4 §2.6 の単数の *"the person making it"* は社員を、*"by or on behalf of"* は使用者を指しうる —— 1.5 草案の 10.4 が「作って出した人と、権限を与えた人のそれぞれ」と書いたのは、社員の人格権を落とさないためである（`ACD-1.5-CLARITY-TRIAL.md` の議題 19）。**確立していないこと**: (1) 15 条の「別段の定め」と 69b 条の *"sofern nichts anderes vereinbart ist"* は契約で外せるので、どちらが Dedicator かは雇用契約による。(2) ドイツで社員が業務として出した寄与について、§2.6 / 10.4 で Dedicator になった社員が負う人格権の約束と同意（1.4 §12.2・1.5 草案 2.5(c)・2.6）が社員自身の意思表示として効くかは、第 3 節の人格権の限界と同じ問いで、助言を得ていない。(3) 15 条の要件は同じ写しの文が持つ 3 つ —— *「法人等の発意に基づき」*、*「その法人等の業務に従事する者が」*、*「職務上作成する」* —— で、社員が自分の発意で業務の外の OSS に出した patch は「発意」を欠き、社員が著作者（人格権も）になる。そのとき §2.6 の *"the person making it"* は社員で、使用者は Dedicator でない。どちらかは事実の問いで、派遣・業務委託という呼び名だけでは帰属を確定できない（7f の反例・2026-11-27。当時は「業務に従事する者」を扱う判例を未取得。2026-12-01 に下の最高裁判決を照合）。(4) 社員が権限なく使用者の権利の Covered Rights を ACD で出した場合、Dedicator でない者の適用は使用者の権利に及ばない（§1.4 の *"to the extent"*・1.5 草案の §6.1）—— 受け手から見ると、権利の無い寄与が混じる危険で、ACD に固有ではない（どのライセンスの寄与でも同じ）。 そのとき社員は持つ権利が無いので献呈は空になるが、§2.6 で Dedicator になった社員が §5・§8.6・§12.2 の約束と同意だけを負うかは 1.4 の語では読めない（約束そのものは §2.6 でなくそれらの条に在る（2026-11-29 に 1.4 の本文に当てて直した））。1.5 草案の 10.4 も *"on whose authority"* なので、権限の無い提出は同じ穴である（7f・2026-11-27）。

**§1.4・§1.9 —— 雇用関係が争われるときの実態判断（2026-12-01 追記）**: 最高裁第二小法廷・平成15年4月11日・平成13(受)216（通称 RGB アドベンチャー事件）の[裁判所公式判決 PDF](https://www.courts.go.jp/assets/hanrei/hanrei-pdf-62498.pdf)を別の AI（ChatGPT）が全 4 頁読んだと書く（写しは rounds/ に無く我々は未読。事件番号・日付・結果も[裁判所の事件詳細](https://www.courts.go.jp/hanrei/62498/detail2/index.html)で照合）。理由 4(1)–(2) は、15 条 1 項の「法人等の業務に従事する者」について、雇用関係の存否が争われる場合には、実際の指揮監督、労務と支払いの関係、業務の進め方、対価の額・支払方法等を総合して判断するとした。原審が在留資格や雇用契約書の有無などの形式的事情を主な根拠にしていたため、指揮監督の有無等の審理を求めて破棄差戻しにした。**ACD への当たり方（同 AI の当て方）**: 提出者に雇用契約書が無いだけで本人が権利を持つと決めず、実態を確認して §1.4 の保有範囲と §1.9 の提出権限を判断する材料になる。**残る問い**: 判決は図画と 15 条 1 項の事案で、最高裁が当該会社への帰属を最終確定したものでも、独立した請負人やあらゆる派遣先を著作者にしたものでもない。プログラムに関する 2 項への適用と個々の寄与の事実認定は分けて確認する。職務著作が成立することと、会社が ACD で出す権限を提出者に与えたことも別であり、判決は後者を答えない。

**§12.2 —— 「放棄する」と書いた条項を、裁判所は不行使の合意として読んだ（2026-11-30 追記・portfolio-72・判例は別の AI（Muse）の PR 4594 が挙げた・courts.go.jp の判決 PDF から手元で取り出した写しは `rounds/2026-11-30-jp-tose-2023-yamato-2001-moral-rights-nonexercise-snapshot.txt`・3 件とも主文から裁判官名まで取り出し、引いた片の前後を読んだ・我々の読み）**: トーセ事件の原審（東京地方裁判所 令和5年5月31日判決・令和3年（ワ）第13311号）は、業務委託契約の約定「成果物の著作者人格権を甲及び甲の指定する第三者に対する関係で放棄し、甲による本件プログラムの著作権の行使及び甲の著作権に基づく第三者による権利の行使に対し、著作者人格権を含む一切の権利を主張しない」を引き、「原告と被告トーセの間で本件各動画につき著作者人格権の不行使の合意がされたと認められるから、原告の被告トーセに対する著作者人格権侵害に基づく損害賠償請求は理由がない」とした。控訴審（知的財産高等裁判所 令和5年11月28日判決・令和5年（ネ）第10073号）も「仮に、争点７で原告が主張するとおり原告が本件ソフトの著作者であるとしても、原告は、同条第３項の約定により、被告トーセとの間で、本件ソフトに係る著作者人格権を行使しない旨の合意をしたものと認められる」とした（著作者性は仮定のまま）。宇宙戦艦ヤマト事件（東京地方裁判所 平成11年（ワ）第17262号・判決の PDF に言渡しの日の印字は無く、口頭弁論終結は平成13年3月14日）は、対価のある譲渡契約から「被告東北新社（又は，その許諾を受けた者）による本件各著作物を利用する行為が，原告の著作者人格権を害するなど通常の利用形態に著しく反する特段の事情の存在する場合はさておき，そのような事情の存在しない通常の利用行為に関する限りは，原告は，本件譲渡契約によって，原告の有する著作者人格権に基づく権利を行使しない旨を約した（原告が同被告に対して許諾した，あるいは，請求権を放棄する旨約した。）と解するのが合理的である」とした（PR 4594 の引用は読点を「、」にしていた。判決は「，」）。3 件とも、我々が取り出した字に 59 条への言及は無い。**有利な向き**: 「放棄」の文言を不行使の合意として生かした例が 2001 年の地裁と 2023 年の 2 審に在り、§12.1 の放棄が 59 条で効かなくても、§12.2 の不行使の約束（1.5 の 2.5(c)）と同じ形が日本で働く足場になる。**確立していないこと**: どれも対価のある双務の契約（業務委託・譲渡）の当事者の間の事案で、公衆に向けた一方的な約束の成立までは裏づけない。トーセ事件の結論は被告トーセに対するものに留まり、「指定する第三者」への効力は判断していない。ヤマト事件は「通常の利用形態に著しく反する特段の事情の存在する場合はさておき」と限るので、名誉・声望を著しく害する利用に約定が及ぶかは開いたまま —— §12.2 の約束と 1.4 の §12.2 の同意（1.5 の 2.6）がそこまで封じるかは、上の「確立していないこと」と同じ問い（`QUESTIONS-FOR-COUNSEL.md` 問 3）。

## 3. ドイツ（公有化否定の代表例として必ず引かれる）

**問い**: 著作権は譲渡も放棄もできないのではないか。作者が考えを変えたら取り戻せるのでは。

**本文の手当て**: §3.3 / §4.4（§3 の成否を条件とせずに**通常のライセンス**を与える）/ §2.2（撤回不能の
意思表明）/ §2.5（**信頼が目的であり、方式や約因の欠如を理由に撤回できる・無効と主張せず、法域が効果を与える限り禁反言で縛られる**）/
§15.4（最小限に改め、改められなければその法域に限り切り離す）。

**確立していないこと**: 著作権の完全な放棄が認められないという理解は広く共有されているが、
**不行使の約束や撤回不能のライセンスがどこまで拘束するかは、助言を得ていない。** 法律家の意見と条文で狭まった所（2026-11-16・portfolio-30）: UrhG 29 条 2 項は *"schuldrechtliche Einwilligungen und Vereinbarungen"* *" zu Verwertungsrechten"* を許す取引に挙げ（`rounds/2026-11-16-urhg-29-gesetze-im-internet-snapshot.txt`）、ベルリンの弁護士 Kreutzer 氏は CC0 の同じ形の約束を *"pactum de non petendo that would prevent him from enforcing these rights anyway."* と評した（`rounds/2026-11-16-kreutzer-cc0-german-law-analysis-snapshot.txt`・意見であって判決ではない）。撤回不能の側は、贈与の忘恩による撤回（530・533 条）と 42 条の撤回が残る（下の段）。

**§15.4 を根拠に挙げるときの但し書き（2026-08-30 追記）**: §15.4 には機構が 2 つある ——
**①無効な条項を有効となる最小限に reform する**、②reform できなければ**その法域に限って
切り離す**。ドイツ法は標準約款について *geltungserhaltende Reduktion*（有効性を保つ縮減）を
一般に認めず、無効な条項は縮められるのではなく脱落する、と理解されている。つまり
**この法域では①が使えない可能性がある**。

本文は①が使えない場合に②の severance を置き、**§4.4 でライセンスを §3 から独立して与えている**。
これは §3 の成否を §4 の許諾の条件にしていないという設計であって、ドイツ法上も §4 が無傷で残ると
確認したものではない。切り離しの効力、許諾の成立・拘束力、下で扱う法定の撤回をそれぞれ確かめる必要がある。
①が使えない場合にも利用者の地位が変わらないと、この条項だけから結論することはできない。

**確立していないこと（追加）**: そもそも ACD-1.0 が標準約款（AGB）に当たるかが不明である ——
対価も交換もなく、相手方に条件を課す当事者もいない一方的な付与だからである。当たらなければ
Reduktion の制限もそのままには及ばない。**どちらであるかは助言を得ていない。** 本書の方針どおり、ここでは問いとして置く。 定義で言える狭まり（2026-11-16・portfolio-30・`rounds/2026-11-16-bgb-305-310-gesetze-im-internet-snapshot.txt`）: 305 条 1 項は AGB を *"Allgemeine Geschäftsbedingungen sind alle für eine Vielzahl von Verträgen vorformulierten Vertragsbedingungen,"* *"die eine Vertragspartei (Verwender) der anderen Vertragspartei bei Abschluss eines Vertrags stellt."* と定める —— 多数の受け手に同じ文で当てる点は当たり、問いは「契約」と「示す（stellt）」の側に残る（§2.3 の段の契約の成立と同じ根）。310 条 1 項は *"§ 305 Absatz 2 und 3, § 308 Nummer 1, 2 bis 9 und § 309 finden keine Anwendung auf Allgemeine Geschäftsbedingungen,"* *" die gegenüber einem Unternehmer, einer juristischen Person des öffentlichen Rechts"* … —— 受け手が事業者なら 309 条（T82 で当てた 7 号を含む）は直接は当たらず、307 条だけが残る。受け手が消費者なら、310 条 3 項 1 号で AGB は事業者が示したものとみなされる。

**ドイツの実務家の見解（2026-11-08 追記）**: Unlicense の審査（2020-05-19）で、Pamela Chestek 氏が
ドイツの弁護士 Till Jaeger 氏の見解を本人の許可を得てリストに載せた（`rounds/2020-05-license-review-unlicense-veto-observed.txt`・
`ACD-1.0.reviewer-positions.md` §1.140 の「法域」）: *"Under German law the Unlicense would work as a license."*、
*"it is the prevailing opinion that even without such license language a public domain dedication needs to be
interpreted as a license without license conditions (but moral rights still apply)."* この読みなら、§3 の
surrender はドイツでも少なくとも §4 と同じ作用（条件の無い許諾）に読まれ、上の「§3 が脱落しても §4 が残る」
より強い。ただし、それは §4.4 の本文上の独立性だけから出る結論ではなく、この見解の読みに依る。
**逆側**: 1 人の見解で、Unlicense についてのものである。人格権は残る（§12 の領分）。同じ通で、
権利者の決定以外の理由で公有の作品（公的機関の作品）には当てはまらないとも述べている。

**取り戻しの条文（2026-11-08 追記・gesetze-im-internet.de で原典）**: 「作者が考えを変えたら取り戻せる
のでは」という問いには条文がある。UrhG 42 条 1 項（`rounds/2026-11-29-urhg-42-44b-60d-gesetze-im-internet-snapshot.txt`）は *„Der Urheber kann ein Nutzungsrecht gegenüber dem
Inhaber zurückrufen, wenn das Werk seiner Überzeugung nicht mehr entspricht und ihm deshalb die Verwertung
des Werkes nicht mehr zugemutet werden kann."*、2 項は *„Auf das Rückrufsrecht kann im voraus nicht
verzichtet werden. Seine Ausübung kann nicht ausgeschlossen werden."* と定め、3 項は、著作者が利用権者の支出を補償するか担保を立てて初めて撤回が効くとする
（*„Der Rückruf wird erst wirksam, wenn der Urheber die Aufwendungen ersetzt oder Sicherheit dafür geleistet hat."*）が、利用権者が撤回の宣言から 3 か月以内に支出を知らせなければ、撤回は補償や担保を待たずに期間の満了で効く（*„kommt er dieser Pflicht nicht nach, so wird der Rückruf bereits mit Ablauf dieser Frist wirksam."*・`rounds/2026-11-29-urhg-42-abs3-gesetze-im-internet-snapshot.txt`・2026-11-29 に 3 項の写しに当てて直した —— 旧文は「補償を払うまで効かない」とだけ書き、4 文目を落としていた）。**§2.2 の irrevocable（1.0〜1.3 の語）は、この撤回を事前に排除できない。** 1.4 の §2.2 は *"This Dedication is made irrevocably. Nothing in this Dedication permits the Dedicator to withdraw it"* と文書の言明にした（T109・T110）ので字面では衝突しないが、法の撤回が効くことは変わらない。 42 条は
どの Nutzungsrecht にも掛かるので、permissive なライセンスで出した作品も同じ立場にある。41 条（不行使
による撤回）は *„Inhaber eines ausschließlichen Nutzungsrechts"* に限られ、§4 の非独占の許諾には及ばない。
**有利な面**: UrhG は *„unentgeltlich ein einfaches Nutzungsrecht für jedermann"*（誰にでも無償で単純な
利用権を与えること）を 4 か所で明文の例外にしている（31a 条 1 項 2 文・32 条 3 項 3 文・32a 条 3 項
3 文・32c 条 3 項 2 文）。§4 はこの形で、法はこの形を予定している。**確立していないこと**: 42 条の撤回が
無償で公衆に与えた許諾にどう働くかと、31a 条 1 項 4 文の撤回権（未知の利用方法）が 2 文の無償の許諾に
及ぶかは、文言が答えず、助言を得ていない。

> **English:**
>
> Section 4.4 grants a licence independently of whether Section 3 achieves a surrender.
> That is a statement about the text: it does not establish that severance preserves the
> licence, or that the licence is valid and irrevocable under German law. Its formation and
> effect remain subject to the unresolved questions in this section. An effective licence
> remains subject to the author's statutory recall for
> changed conviction (section 42 of the UrhG), which cannot be waived in advance and takes effect once the
> holder is compensated or, if the holder does not reply to the author's notice in time, when that period ends (see the German paragraph above); a permissive licence is in the same position.
> Section 5 is a separate covenant. Section 2.5 addresses the "no consideration, no
> formality" objection by stating that reliance is the purpose, not a side effect. Neither
> provision by itself establishes the enforceability of the promised protection.

---

**目的移転の原則（2026-11-16 追記・`rounds/2026-11-16-urhg-31-5-gesetze-im-internet-snapshot.txt`・WebFetch の逐語の片）**: UrhG 31 条 5 項は *„Sind bei der Einräumung eines Nutzungsrechts die Nutzungsarten nicht ausdrücklich einzeln bezeichnet,"* *„so bestimmt sich nach dem von beiden Partnern zugrunde gelegten Vertragszweck, auf welche Nutzungsarten es sich erstreckt."* と定め、同じことが *„ob ein Nutzungsrecht eingeräumt wird"* にも当たるとする。利用の種類が明示されていなければ、許諾は契約の目的で、多くは狭く読まれる。**ACD への当たり方**: 1.4 草案の §4.2 は利用の種類を名指しで並べ（分析・保存・複製・翻案など）、§6.1 は Computational Use（§1.7 が学習とテキスト・データ・マイニングを名指す定義語）を Dedicator の権利について明示で許す（2026-11-29 に 1.4 の本文に当てて直した）。§6.5 の「明示する理由」は、T79 で「沈黙は許しの有無を推論に委ねる」と書き直した —— この条は、その推論がドイツでは目的で狭く働きうることの根拠になる（portfolio-30 が T79 への反例として当てた）。**確立していないこと**: 31 条 5 項は「両当事者が前提とした契約の目的」を言うので、相手方の居ない一方的な公の許諾（§4）にどう当たるかは分からない。ACD は目的を前文（学ばれるための作品）と §6 に書くので、当たるとしても目的は学習を含む、と読むのは我々の読みで、助言を得ていない（`QUESTIONS-FOR-COUNSEL.md` 問 6）。

**§14（責任の制限）にも縮減の不可が当たりうる（2026-11-16 追記・`review-readings-2.md` §1.258・portfolio-2f）**: 上の「有効性を保つ縮減を認めない」の段は §15.4 と §3 にだけ当てていた。Pamela Chestek 氏 2023-02-18（`license-discuss`）は、責任を「法の許す最大限まで」制限する型の条について [*"the clause isn't effective in the same way in some countries and would instead be ignored altogether, leading to liability for everything"*](rounds/2023-02-license-discuss-unless-required-chestek-unwaivable-observed.txt#L61-L63) と書いた。1.0〜1.3 の §14.1 は *"TO THE FULLEST EXTENT PERMITTED BY APPLICABLE LAW"* で始まり（1.4 は除外の句を頭に置いた・下の段）、§14.2 は許されない責任を *"limited to the greatest extent that law permits"* とする —— どちらも縮減に頼る形で、ACD が標準約款に当たると読まれれば、ドイツでは §14 の全体が脱落しうる。**有利な面（同じ通）**: *"in some countries there are different standards of liability for gifts versus an exchange"*。ドイツ民法 521 条は *„Der Schenker hat nur Vorsatz und grobe Fahrlässigkeit zu vertreten."*（贈与者は故意と重過失についてのみ責任を負う・`https://www.gesetze-im-internet.de/bgb/__521.html`・2026-11-16 に WebFetch で取得）。ACD の付与は無償なので、§14 が脱落しても、責任の基準がこの規定で軽くなると読む余地がある。**確立していないこと**: 一方的な公の付与が贈与（Schenkung）に当たるか、標準約款に当たるかは、どちらも助言を得ていない（`QUESTIONS-FOR-COUNSEL.md` 問 9）。

**1.4 草案の答え（T82・2026-11-16・`ACD-1.4-THIRD-CLARITY-TRIAL.md` §15.22）**: 上の段は 1.0〜1.3 の §14（凍結した版）についての読みで、1.4 草案は §14.1 の頭に *"EXCEPT FOR ANY LIABILITY FOR WILFUL MISCONDUCT, GROSS NEGLIGENCE, DEATH, OR PERSONAL INJURY THAT APPLICABLE LAW DOES NOT PERMIT TO BE EXCLUDED, WHICH NOTHING IN SECTION 14 LIMITS,"* を置いた（2026-11-18 の T102 で、条件を *"IN EACH CASE WHERE APPLICABLE LAW DOES NOT PERMIT IT TO BE EXCLUDED"* にして 4 つの範疇に掛けた）。先例は EUPL-1.2 §8 と、その起草者 Patrice-Emmanuel Schmitz 氏 2010-10-07（`license-review`・netX）の理由 *"In European countries, and especially in Germany, courts have invalidated general exclusions, and even exclusions "to the extend allowed by the law" are considered as unfair regarding contract & protection of consumers law."*（`rounds/2010-10-license-review-netx-schmitz-liability-exclusion-observed.txt`）。**約款と読まれた場合（我々の読み）**: BGB 309 条 7 号が除外も制限も禁じる範疇（a: 生命・身体・健康の侵害は過失でも、b: その他の損害は重過失）は名指した 4 つの範疇と重なるので、条件が満たされて除外が働き、*"WHICH NOTHING IN SECTION 14 LIMITS"* が §14.2 による「制限」を閉じる。残りの全部免責は 7 号に当たらない範囲で立ちうる。**免責の検討では行為者も分ける（2026-12-01・AI（ChatGPT）が公式原文を照合して訂正）**: [BGB 276 条 3 項](https://www.gesetze-im-internet.de/bgb/__276.html)は債務者自身の故意による責任の事前免除を禁じる。一方、[278 条](https://www.gesetze-im-internet.de/bgb/__278.html)は法定代理人・債務の履行に用いる者の帰責を定め、第 2 文で 276 条 3 項を適用しないと明記する。したがって、第三者の故意に対する責任まで 276 条 3 項だけで一律に事前免責不能とは言えず、§14.1 に残る責任を「故意だけ」とも結論しない。別に [309 条 7 号](https://www.gesetze-im-internet.de/bgb/__309.html)が適用される約款では、法定代理人・履行補助者の故意による義務違反の損害も同号の対象に含まれる。278 条の例外は約款の免責を一般に有効にするものではない。贈与・約款の適用要件、法人の機関などの行為が本人の行為と帰属されるか、ACD の具体的な免責の効力は、この条文照合だけでは決めない。条文の写しは `rounds/2026-11-16-bgb-276-307-309-521-524-gesetze-im-internet-snapshot.txt`（WebFetch の逐語の片で、バイト単位の写しではない）。**逆側**: (1) 307 条 1 項 2 文は *„Eine unangemessene Benachteiligung kann sich auch daraus ergeben, dass die Bestimmung nicht klar und verständlich ist."* で、除外を「法が除外を許さない」に条件づけた形は、読み手に法の中身を知らせないので透明性の要件で問われうる（範疇を名指した分だけ、裸の「法の許す限り」より透明と読むが、確立していない）。(2) 307 条は契約の本質的な義務の違反の責任を軽過失でも外させないと読まれてきたが、無償の一方的な付与に本質的な義務が在るかは分からない。(3) 無条件の除外（EUPL の形）の方がドイツでは堅いが、除外を許す法域でも Dedicator に責任を残すので採らなかった（9b の反例・B2 の採用者の負担）。(4) Andrew Wilson 氏（Intel）は同じ会話で、責任を少しでも残すライセンスが許容型と組み合わせられるかを問うた（同じ写し）—— T82 は除外を法が除外を許さない場合に限ったので、MIT などの全部免責が実際に効く以上の責任は残さないと読む。 **T82 が閉じたのは 4 つの範疇だけである（portfolio-50 の指摘）**: 1.4 でも §14.2 は縮減の形（*"limited to the greatest extent that law permits"*）のまま残り、4 つの範疇の外で法が除外も制限も許さない責任（逆側 (2) の本質的な義務の違反など）には、上の段の「有効性を保つ縮減を認めない」がそのまま当たる。1.4 が §14 のドイツでの問題を全部閉じたとは読まない。

**§14 の頭の「法の許す限り」の句と、免責が法域で無効になりうること（2026-11-30 追記・`review-readings-7.md` §1.500・portfolio-7f・我々の読み）**: 1.4 の §14.1 は大文字の免責の頭の除外の句（故意・重過失・死亡・身体傷害）の後に *"AND TO THE FULLEST EXTENT PERMITTED BY APPLICABLE LAW"* を置き（1.0〜1.3 ではこの句が頭）、§14.2 は法が除外を許さない責任を法の許す限りに縮める。**有利な側**: Simon Phipps 氏は 2025-03-13（`license-review`・ドイツ法に合わせた提出への返事・自ら非法律家と書いて）、免責の条を *"I wonder if the whole section should be boxed"* と、法の限界を大文字の免責の中に置く形を勧めた —— §14.1 の「法の許す限り」の句はこの形である。**効果を足さないという側**: Pamela Chestek 氏は 2025-01-07（同じ提出・*"in my personal capacity"* と断って）、米国では句が無くても *"But most likely a could would just ignore the attempt and allow the limitation to the extent it is lawful."* と書き、適法な境界を書くことの利点を問うた —— 米国では、「法の許す限り」の句も §14.2 も効果を足さない読みになる。**不利な側**: Carlo Piana 氏は 2026-05-04（別の提出への返事）、*"Please note that the disclaimer of liability might be considered null or inapplicable under some jurisdictions (I can name two principles under which it could be invalid under Italian Law)."* と書いた。どう書けば避けられるかは述べていない。縮減を認めない法域で §14 の全体が落ちうる読み（上の段・Chestek 氏 2023-02-18）は、「法の許す限り」の句では救われない —— 救いうるのは、限界を名指す §14.1 の除外の句と §14.2 である。**確立していないこと**: イタリア法の 2 つの原理が何で、§14.1・§14.2 に当たるか（法律家への問い・B1）。3 人の 2025〜2026 年の役は、ここでは確かめていない。

**§2.3（知らない受け手）—— §4 を契約と読むと、知らない受け手には成立しない読みが立つ（2026-11-16 追記・portfolio-1c の問い・我々の読み）**: 1.4 草案の §2.3 は *"To hold a permission granted here, You need not know of this Dedication"* と言う。ドイツでは §4 の許諾は Nutzungsrecht を与える契約と読まれやすく、BGB 151 条は *"Der Vertrag kommt durch die Annahme des Antrags zustande,"* *"ohne dass die Annahme dem Antragenden gegenüber erklärt zu werden braucht,"* と、受諾の「表示」を要しない場合を定めるが、受諾そのものは要する（`https://www.gesetze-im-internet.de/bgb/__151.html`・2026-11-16 に WebFetch で取得・写しは `rounds/2026-11-16-bgb-151-gesetze-im-internet-snapshot.txt`）。申込みを知らない受け手には受諾の意思が無いので、その受け手との間に §4 の契約は成立しない、と読む余地がある。**別の道**: 連邦通常裁判所 2010-04-29 I ZR 69/08（Vorschaubilder I・BGHZ 185, 291）の「schlichte Einwilligung」（権利者の一方的な同意）。判決によれば、同意を受けた者は *"weder ein dingliches Recht noch einen schuldrechtlichen Anspruch oder ein sonstiges gegen den Willen des Rechtsinhabers durchsetzbares Recht erwirbt"* が、同意は *"als Erlaubnis zur Rechtmäßigkeit der Handlung führt"*。また同意は *"keine auf den Eintritt einer solchen Rechtsfolge gerichtete rechtsgeschäftliche Willenserklärung"* を要しない（`rounds/2026-11-30-de-bgh-i-zr-69-08-vorschaubilder-einwilligung-snapshot.txt`・2026-11-30 に出版社の判決全文の PDF から取り、理由の e) aa)〜cc) と Leitsatz c) を読んだ。2026-11-16 は dejure の写しが HTTP 429 で取れず、言い換えで書いていた）。受諾を要しないうえ、判決は画像を守らずにネットに置いた行いを、検索エンジンの事業者への同意として *"an einen unbestimmten Personenkreis gerichtet"* と読んだ。公の献呈を全員への同意と読めば、知らない受け手にも働きうる。ただし判決の事案は画像の検索で、献呈ではない。**逆側**: 判決は *"Eine Einwilligung kann zwar mit Wirkung für die Zukunft widerrufen werden (vgl. § 183 Satz 1 BGB)."* と述べるので、この道では §2.2 の撤回不能と食い違う。判決はその撤回に反対の行い（*"eines gegenläufigen Verhaltens"*・画像を守る措置）を要するとしたが、それは撤回の形についてで、撤回できないとは言っていない。そして同意は受けた者に権利を与えないので、§4 が与えるという撤回できない許諾の代わりにはならない。ただし撤回までの行為は適法になり、知らない受け手の撤回までの使用を侵害にしない —— この道が与えるのはそこまでである。§2.3 の末文 *"nothing You do or fail to do can cause You to lose one"* は受け手の行為についての文なので、Dedicator の撤回とは字面で衝突しないが、受け手の地位が撤回に耐えるとは言えない。§2.5 の禁反言は信頼を要するので知らない受け手を救わないが、§2.5 の約束（約因や方式の欠けを理由に撤回できると主張しない）は信頼に依らず、§5.3 で受け手が援用できる（法域がその援用に効果を与える限り）。§3 の放棄はドイツでは効かない（上の段）。against #321（委員長 2002 と Rosen 氏 2004 の assent）と同じ根の問いで、確立していない（`QUESTIONS-FOR-COUNSEL.md` 問 1）。

**§8.2・§2.2 と贈与の撤回、31a 条の撤回権、§13・§14 の手前の 327 条（2026-11-16 追記・portfolio-30・portfolio-50 の依頼・条文は `rounds/2026-11-16-bgb-530-533-327-urhg-31a-gesetze-im-internet-snapshot.txt`・我々の読み）**:
(1) **贈与なら、ひどい忘恩による撤回は事前に放棄できない（1.0〜1.3 の §8.2 の *"not terminable by the Dedicator on any ground"* と §2.2 がドイツで偽になりうる）**。〔2026-11-16 の後の注・portfolio-50: この段を受けて 1.4 草案は T85 で §8.2 を *"not terminable by the Dedicator under this Dedication on any ground"* にした —— 文書による終了が無いことを述べる文になり、法定の撤回とは食い違わない。§2.2 も束 4（T109・T110）で *"This Dedication is made irrevocably. Nothing in this Dedication permits the Dedicator to withdraw it …"* と文書の言明にした（2026-11-19）。1.0〜1.3 の §8.2 と §2.2 にはこの段がそのまま当たる。〕530 条 1 項 *"Eine Schenkung kann widerrufen werden, wenn sich der Beschenkte durch eine schwere Verfehlung gegen den Schenker oder"* *"einen nahen Angehörigen des Schenkers groben Undanks schuldig macht."*、533 条 *"Auf das Widerrufsrecht kann erst verzichtet werden, wenn der Undank dem Widerrufsberechtigten bekannt geworden ist."* **絞り（不確実性が狭まる向き）**: 撤回はその忘恩を犯した受贈者に対してだけで、他の受け手の許しには及ばないと読む。§8.2 が名指す *"patent litigation by You against the Dedicator"* について言えば、自分の特許権を裁判で行使することは、それだけでは「重い非行」による忘恩に当たりにくいと読む（権利の行使は違法な行為ではない）—— ただし確かめていない。前提の「ACD は贈与か」は問い 9 と同じで、決まっていない。
(2) **31a 条（未知の利用方法）**: 1 項 2 文は *"Der Schriftform bedarf es nicht, wenn der Urheber unentgeltlich ein einfaches Nutzungsrecht"* *"für jedermann einräumt."* —— §4 の形には書面が要らない（上の段の有利な面の逐語の裏づけ）。**混同の回避（2026-12-02 追記）**: 1 項 3 文 *"Schließt der Urheber einen Vertrag nach Satz 1 mit einer Verwertungsgesellschaft,"* *"so genügt die Textform."* は別の例外で、相手方は管理団体（Verwertungsgesellschaft）に限られ、効果は書面形式が不要になることではなく Textform で足りることである。2 文の無償・万人向けの例外とは相手方も効果も異なるので、§4 の形の根拠として 3 文を引かない（同じ文が段の頭の写し（2026-11-16 取得）の 31a 条に在る。PR 6423 の作者は 2026-12-02 に現行本文で照合したと書く）。撤回権（1 項 4 文 *"Der Urheber kann diese Rechtseinräumung oder die Verpflichtung hierzu widerrufen."*）が 2 文の付与に及ぶかは、上の段が「文言が答えない」と書いたとおりで、4 項は事前の放棄を禁じる。**条文から言える狭まり**: 撤回権が消える仕組み（1 項 5 文）は、相手方が新しい利用の意図を著作者の最後の住所へ知らせてから 3 か月で、特定の契約の相手を前提にしている。2 項は撤回権が *"Es erlischt mit dem Tod des Urhebers."* —— 撤回権は著作者の生涯に限られ、Dedicator が著作者でない権利の承継人なら、この撤回権は Dedicator の手には無い。
(3) **327 条（デジタル製品の消費者規定）は、無償の自由なソフトウェアに当たらない（§13・§14 の手前の狭まり）**。1 項 1 文は *"gegen Zahlung"* *"eines Preises"* の契約に限り、6 項 6 号は、価格を払わず *"im Rahmen einer freien und quelloffenen Lizenz"* 提供されるソフトウェア（個人データを安全性・互換性・相互運用性の改善にだけ使う場合）を外す。2f が取った EU の 2 つの指令（`rounds/2026-11-16-eu-product-liability-and-digital-content-foss-snapshot.txt`・§6）のドイツの置き換えの側も同じ線にある。**逆側**: 6 項 6 号は「ソフトウェア」と書く —— ACD のデータや文書の部分には、この除外の語は当たらない（1 項 1 文の「価格」の要件で外れる読みは残る）。

**§2.9（倒産）—— ドイツの管財人の道具は 2 つで、ACD への当たり方が逆になる（2026-11-16 追記・portfolio-30・条文は `rounds/2026-11-16-inso-103-129-134-143-gesetze-im-internet-snapshot.txt`・我々の読み）**:
(1) **履行選択（InsO 103 条）は当たりにくい（不確実性が減る向き）**。103 条は *"Ist ein gegenseitiger Vertrag zur Zeit der Eröffnung des Insolvenzverfahrens vom Schuldner und vom anderen Teil nicht"* … と、双務の契約に限る。ACD の受け手は Work について何も負わない（§10.1・寄与して Dedicator になった者の §2.6 の約束は除く）ので、§4 を契約と読んでも給付と反対給付の関係が無く、管財人が履行を拒んで許しを止める道は、この条からは開かないと読む。米国で問われる「executory contract」（問い 8）のドイツでの対応物は、ACD の形に当たりにくい。
(2) **無償の給付の否認（134 条・129 条・143 条）は当たりうる（新しい不確実性）**。134 条 1 項は *"Anfechtbar ist eine unentgeltliche Leistung des Schuldners, es sei denn, sie ist früher als vier Jahre"* *"vor dem Antrag auf Eröffnung des Insolvenzverfahrens vorgenommen worden."* —— Dedicator が申立ての前 4 年以内に ACD を当てていれば、その付与は無償の給付として否認の対象になりうる。1.0 の §2.9 *"No insolvency, bankruptcy, administration, … or similar proceeding"* … は、法律が管財人に与えた否認を止められないのに言い切っていた（T81 の §10.4 と同じ型）。1.4 の §2.9 は *"Nothing in this Dedication is, under its terms, … suspended by … any act of a trustee, administrator …"* と条項の上の言明に限ったので食い違わないが、否認そのものは法の問いとして残る。**絞り**: 否認には債権者を害することが要る（129 条 1 項 *"und die Insolvenzgläubiger benachteiligen"*）—— 非独占で無償の許しが、権利そのものを残す財団の価値を下げるかは争いうる。返還は、善意の受け手には利得の限度に限られる（143 条 2 項 *"Der Empfänger einer unentgeltlichen Leistung hat diese nur zurückzugewähren, soweit er durch sie bereichert ist."*）。**確立していないこと**: 公の付与が「給付（Leistung）」に当たるか、否認の効果が既に写しを持つ受け手の許しに及ぶか（将来に向けてか）、受け手の誰に対して行使されるか。本文では消せない（③・`QUESTIONS-FOR-COUNSEL.md` 問 8）。

**§12.2・§12.4 の条文上の足場（2026-11-16 追記・portfolio-30・portfolio-2f の振り分け・条文は `rounds/2026-11-16-urhg-14-30-39-bgb-1922-1967-gesetze-im-internet-snapshot.txt`・我々の読み）**:
(1) **§12.2 の同意は、変更について法が予定する形に当たる（不確実性が狭まる向き）**。39 条 1 項は *"Der Inhaber eines Nutzungsrechts darf das Werk, dessen Titel oder Urheberbezeichnung (§ 10 Abs. 1) nicht ändern,"* *"wenn nichts anderes vereinbart ist."* —— 変更の禁止は合意で外せる、と法自身が書く。§4 を契約と読めば、§12.2 の同意はその「別段の合意」に当たる。**残る核**: 14 条 *"Der Urheber hat das Recht, eine Entstellung oder eine andere Beeinträchtigung seines Werkes zu verbieten,"* *"die geeignet ist, seine berechtigten geistigen oder persönlichen Interessen am Werk zu gefährden."* —— あらゆる将来の歪曲への包括的な事前の同意は、この核に届かないと解されてきた（確かめていない）。その部分は §12.6 と §15.2 が受ける。§12.5 は §11.3 に当たる行い（偽の帰属）を、§12.1 の放棄と §12.2 の約束と同意の外に置くので、核のうち名を偽る側とは衝突しない。
(2) **§12.4 は法の承継の線と同じ向き（①に近い）**。30 条 *"Der Rechtsnachfolger des Urhebers hat die dem Urheber nach diesem Gesetz zustehenden Rechte,"* *"soweit nichts anderes bestimmt ist."*、BGB 1922 条 1 項は相続人が財産を *"als Ganzes"* 承継するとし、1967 条 1 項 *"Der Erbe haftet für die Nachlassverbindlichkeiten."* —— 死後に人格権を行使する者は相続人で、相続人は被相続人の債務（約束）を承継する。§4 と §12.2 が契約として成立している限り、§12.4 の拘束は法が既に与える結果を述べている。**確立していないこと**: 契約として成立しない受け手（§2.3 の段の知らない受け手）に対しては、約束が債務として相続人に移るかは別の問いになる。

**UrhG 29 条 —— 法が許す取引の列に、§4・§5・§12.2 の形がそのまま並ぶ（2026-11-16 追記・portfolio-30・条文は `rounds/2026-11-16-urhg-29-gesetze-im-internet-snapshot.txt`・我々の読み）**: 1 項 *"(1) Das Urheberrecht ist nicht übertragbar, es sei denn, es wird in Erfüllung einer Verfügung von Todes wegen"* … —— 著作権そのものは生前に移せない（§3 の放棄が効かない、上の段の根）。2 項 *"(2) Zulässig sind die Einräumung von Nutzungsrechten"* …（31 条を指す括弧）… *"schuldrechtliche Einwilligungen und Vereinbarungen"* *" zu Verwertungsrechten sowie die in"* …（39 条を指す）… *"geregelten Rechtsgeschäfte über Urheberpersönlichkeitsrechte."*（条番号の括弧は Check 471 が本ドシエの節と取り違えるので省いた。全文は写しに在る） —— 法が許すと名指す 4 つの形は、ACD の 3 つの条（§4・§5・§12.2 —— §12.2 は同意と人格権の取引の 2 つに当たる）に当たる: 利用権の付与（§4）、債権的な同意（§12.2 の consent と、§2.3 の段の schlichte Einwilligung の近く）、利用権についての合意（§5 の不行使の約束）、39 条の人格権についての取引（§12.2・上の §12.2 の段）。**不確実性が狭まる向き**: §3 が効かない法域の代表であるドイツで、§4・§5・§12.2 の形が法の列に在ることが、条文で言える。**残ること**: 「債権的な」同意と合意は契約として成立して初めて働くので、知らない受け手（§2.3 の段）と、包括的な事前の同意の限界（14 条の段）は、この条では閉じない。

**同じ構造（放棄・許諾・不行使の約束）を、ドイツの弁護士が既に読んでいる —— 上の段の「我々の読み」の 3 つが、公開された法律家の意見で裏づけられる（2026-11-16 追記・portfolio-30・portfolio-2f が取得・`rounds/2026-11-16-kreutzer-cc0-german-law-analysis-snapshot.txt`）**: Till Kreutzer 氏（ベルリンの弁護士・2011 年頃・CC0 のドイツ法上の分析・McCoy Smith 氏が 2020 年の Unlicense の審査で引いた）。
(1) **§3 は効かない（上の段と同じ）**: *"A waiver of the author's right as such is not valid under German copyright law."* —— 根は UrhG 29 条 1 項（上の段の写し）。
(2) **§4 の形は効く（狭まる向き）**: *"The bottom line is that the CC0 license fallback is – according to my opinion – legally effective."*、さらに *"public domain licenses (which"* *"cannot be interpreted as a waiver of rights under the German copyright, see above) are reinterpreted as"* *"unconditional, unlimited, non-exclusive (i.e. public) licenses"* が学説の通説だと書く —— 許諾の条が無くても公の許諾に読み替えられる。ACD の §4 は fallback でなく独立に立つ（§4.4）が、この読み替えの通説は同じ向きに働く。
(3) **§5 の不行使の約束は有効（狭まる向き・§2.3 の段と `ACD-1.4-THIRD-CLARITY-TRIAL.md` §18.2 の §5.1 の ③ の一部を閉じる）**: *"pactum de non petendo that would prevent him from enforcing these rights anyway."*（*"valid and legally binding"* と評する）。29 条 2 項が許す *"Vereinbarungen"* の形に、弁護士の意見が当てはめた。
(4) **§12.2 の包括的な同意の限界**: Kreutzer は、包括的・無制限の人格権の免責は通説で無効だが、それでライセンス自体が無効になるのではなく、例えば著作者が歪曲を止める余地が残ると述べる（[原著 §3.3、p.13](https://www.rd-alliance.org/sites/default/files/cc0-analysis-kreuzer.pdf#page=13)）。**2026-12-01（JST）の訂正**: 保存した抜粋の [7] は 2026-11-16 に続文まで補われており、「取り出しの窓の外で取れていない」という旧説明は残さない。原著の p.11・p.13 は別の AI（PR 5888 の作者・body は AI-generated proposal）が読んだと書くもので、我々の照合ではない（手元の写しは rounds の抜粋）。これは CC0 についての弁護士の見解で、ACD §12.2 の約束・同意の有効性や、§12.3 の Work への限定が十分かを判断したものではない。
**逆側**: 1 人の弁護士の 2011 年頃の意見で、判決でも制定法でもない。2021 年の UrhG の改正（DSM 指令の置き換え）の後に読み直された記録は見ていない。ACD の §4.4 は fallback でない点で CC0 と構造が違う。

**§14.2・§15.2 と BGB 306 条 —— 約款と読まれた場合、無効な条項は縮められず、法律の規定が代わる（2026-11-18 追記・portfolio-30・portfolio-9b の台帳の依頼・条文は `rounds/2026-11-18-bgb-306-gesetze-im-internet-snapshot.txt`・我々の読み）**: 306 条 2 項 *"(2) Soweit die Bestimmungen nicht Vertragsbestandteil geworden oder unwirksam sind, richtet sich der Inhalt"* *" des Vertrags nach den gesetzlichen Vorschriften."* —— 無効な約款の条項の代わりは法律の規定で、条項を有効な限度まで縮めて残すのではない（その縮減の禁止は連邦通常裁判所の判例で、判決は取得していない）。**§15.2 への当たり方（狭まる向き）**: §15.2 の第 2 文（改められなければその法域で切り離したものと扱い、残りは効くものと扱う・*"to be treated as severed"*）は、306 条 1 項 *"(1) Sind Allgemeine Geschäftsbedingungen ganz oder teilweise nicht Vertragsbestandteil geworden oder"* *" unwirksam, so bleibt der Vertrag im Übrigen wirksam."* と同じ向きで、法律が既に与える結果を述べている。第 1 文（改め）は約款には当たらず、306 条 2 項が代わる。**§14.2 への当たり方**: *"limited to the greatest extent that law permits"* は縮減の形で、約款と読まれれば効かず、責任は法律の規定に戻る —— 贈与と読まれれば BGB 521 条（故意と重過失のみ・上の段）、そうでなければ一般の規定。T82 の除外は、外す範疇を名指しているので、この縮減に頼らない。**確立していないこと**: ACD が約款か（305 条 1 項・上の段）。306 条 3 項（契約の残りに拘束されることが一方にとって酷なら契約全体が無効）が、無償の付与で働く場面は考えにくいと読むが、確かめていない。

## 4. フランス（人格権が最も強い）

**問い**: 人格権は永久・不可譲・時効にかからないのではないか。

**本文の手当て**: §12.1 →（譲渡不能・放棄不能なら）§12.2 の不行使の約束 / §12.3（Work 限定）/
§12.4（死後に行使しうる者まで）/ §12.5（**虚偽の帰属に対抗する利益は残す**）/ §12.6（可分）。

**確立していないこと**: 不行使の約束が人格権について有効かは争いがありうる。**§12.5 で 虚偽帰属への対抗利益を残しているのは、全部を捨てさせない設計だが、それで足りるかは 助言を得ていない。** 条文で言える所（2026-11-16・portfolio-30）: 知的財産法典の第 L121-1 条は *"L'auteur jouit du droit au respect de son nom, de sa qualité et de son oeuvre."* —— 名前の尊重は権利の 3 つの柱の 1 つとして名指されており、§12.5 が残す偽の帰属への対抗は、その柱の 1 つにそのまま当たる。残る 2 つ（qualité と oeuvre）は §12.2 の約束と同意の下に在り、ソフトウェアでは L121-7 が法の側で狭める（下の段）。条文の写しは `rounds/2026-11-16-cpi-l121-1-l121-7-legifrance-snapshot.txt`。

**撤回の条文（2026-11-08 追記・Légifrance で原典）**: フランスには人格権としての撤回権がある。
L121-4 は *« Nonobstant la cession de son droit d'exploitation, l'auteur, même postérieurement à la
publication de son oeuvre, jouit d'un droit de repentir ou de retrait vis-à-vis du cessionnaire. »* と
定め、行使には相手方への事前の補償を要する。**ソフトウェアは外れる**: L121-7 は *« Sauf stipulation
contraire plus favorable à l'auteur d'un logiciel, celui-ci ne peut : »* と始まり、その 2° が
*« Exercer son droit de repentir ou de retrait. »* である。**データセットや文書の Work には L121-4 が
残る**ので、§2.2 の irrevocable（1.0〜1.3 の語・1.4 は文書の言明・T109）はそこで無条件には立たない。**有利な面**: L122-7-1（2006 年創設）は
*« L'auteur est libre de mettre ses oeuvres gratuitement à la disposition du public »* と、無償で公衆に
提供する自由を明文で認める。**確立していないこと**: 無償・非独占で誰にでも与えた許諾の受領者が
L121-4 の *cessionnaire* に当たるか。L121-4 の本文は、取得の道具が断片で返したものを繋いだもので、
1 か所の句読点が欠けている（25 が 2026-11-08 に取得）。

---

**§8.2・§2.2 と贈与の撤回 —— フランスでは撤回の事由が法律で限られ、§8.2 が偽になる範囲は狭い（2026-11-16 追記・portfolio-30・portfolio-50 の依頼・条文は `rounds/2026-11-16-code-civil-931-953-955-957-960-legifrance-snapshot.txt`・我々の読み）**: 民法典 953 条は、生存者間の贈与の撤回を *"pour cause d'inexécution des conditions sous lesquelles elle"* *"aura été faite, pour cause d'ingratitude, et pour cause de survenance d'enfants."* の 3 つに限る。ACD に当てると: (i) 条件の不履行 —— ACD は Work について受け手に条件を課さない（§10.1）ので当たらない。(ii) 忘恩 —— 955 条が 3 つの場合（*"1° Si le donataire a attenté à la vie du donateur ;"*、*"2° S'il s'est rendu coupable envers lui de sévices, délits ou injures graves ;"*、*"3° S'il lui refuse des aliments."*）に限る。特許権を訴訟で行使することだけから忘恩に当たるとはいえないが、訴訟に伴う行為や事情を問わず全て適用外ともいえない。955 条には重大な侮辱や扶養の拒絶もあり、「重い犯罪」に絞らない（2026-12-01 の照合は下）。その受け手に対する撤回には、957 条の 1 年の期間も別に当たる。(iii) 子の出生 —— 960 条は *"si l'acte de donation le prévoit"* に限る。ACD は定めないので当たらない。**前提がさらに狭める**: 931 条は *"Tous actes portant donation entre vifs seront passés devant notaires dans la forme ordinaire des contrats ;"* *"et il en restera minute, sous peine de nullité."* —— 公証の無い ACD は、方式の上では生存者間の贈与として成立しにくい。判例が方式を求めない手渡しの贈与（don manuel）や間接の贈与に当たるかは、確かめていない。**結論の向き**: ドイツ（§3 の段・530 条は「重い非行」と開いた語）よりフランスの方が、§8.2 の言い切りが偽になる範囲は狭い。**逆側**: 955 条の忘恩の要件を満たす行為をした受け手に対しては、贈与と読まれる限り、1.0〜1.3 の §8.2 の *"on any ground"* は偽になる（1.4 の §8.2 は *"not terminable by the Dedicator under this Dedication on any ground"* と文書の言明にした（T85）ので字面では偽にならないが、撤回が効くことは変わらない）。

**955 条の類型と訴訟の評価（2026-12-01・別の AI（ChatGPT）が Légifrance で読んだと書くもの・我々は未読・写しは無い）**: [公式の 955 条](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006433887/2026-07-23) の列挙を読んだと書く。[破毀院 2017-10-25・no.16-21.136](https://www.legifrance.gouv.fr/juri/id/JURITEXT000035925174?init=true&page=1&query=16-21.136&searchField=ALL&tab_selection=all) の第二の上告理由への応答は、夫婦間の事情を踏まえて不貞関係が重大な侮辱に当たるとした判断を維持した（同 AI の要約）。[同 2015-02-11・no.14-12.012](https://www.legifrance.gouv.fr/juri/id/JURITEXT000030240278) は、建築許可を争う訴訟などの事実が955条の類型に当たらないとした原審の評価を尊重して上告を退けた（こちらは Légifrance の検索索引の判決理由と添付の上告理由を読んだ。直接取得は403）。これらは民事上の忘恩の評価の例で、ACDや特許訴訟の判例ではない。後者の上告人が述べる「訴訟でも忘恩に当たりうる」という主張を、破毀院の判示として採らない。**同 AI の読み**は、正当な権利行使だけで忘恩とする根拠は得ていないが、訴訟という類型に一律の免除があるとも確認していない、という範囲に留まる。

**§12.2・§12.4 と CPI L121-1・L121-7（2026-11-16 追記・portfolio-30・portfolio-2f の振り分け・条文は `rounds/2026-11-16-cpi-l121-1-l121-7-legifrance-snapshot.txt`・我々の読み）**:
(1) **フランスは 1.0〜1.3 の §12.2 の「inalienable」の法域に当たる**（1.4 草案の §12.2 は T101 で引き金を持たず全法域で働くので、当たるかを問わない）。L121-1 は *"Il est perpétuel, inaliénable et imprescriptible."* —— 1.0〜1.3 では §12.1 の放棄は当たらず、§12.2 の不行使の約束が働く側になる（同意は 1.4 の §12.2 にだけ在り、1.4 では約束と同意がどの法域でも並ぶ）。**残る不確実性**: 一般的で事前の、将来のあらゆる改変への同意が、尊重を求める権利（*"droit au respect de son nom, de sa qualité et de son oeuvre"*）の核に届くかは、ドイツの 14 条と同じく確立していない。届かない部分は §12.6 と §15.2 が受ける。
(2) **ソフトウェアでは法律そのものが狭めている（不確実性が狭まる向き）**。L121-7 は *"Sauf stipulation contraire plus favorable à l'auteur d'un logiciel, celui-ci ne peut :"* *"1° S'opposer à la modification du logiciel par le cessionnaire des droits mentionnés au 2° de l'article L. 122-6,"* *" lorsqu'elle n'est préjudiciable ni à son honneur ni à sa réputation ;"* —— ソフトウェアの著作者は、名誉や声望を害さない改変に反対できない。§12.2 の約束は、ソフトウェアについては法が既に与える結果と同じ向きにある。**逆側**: 1° は「権利の譲受人（cessionnaire）」の改変についての文で、非独占の公衆への許諾の受け手が cessionnaire に当たるかは確かめていない。名誉や声望を害する改変は、法がなお著作者に残す。
(3) **§12.4 と死後の行使者 —— 権利ごとに確認する**: L121-1 は、氏名・資格・著作物の尊重を求める権利が死後に相続人へ承継され、その行使を遺言で第三者に委ねられるとする。 逐語は *"Il est transmissible à cause de mort aux héritiers de l'auteur."*、*"L'exercice peut être conféré à un tiers en vertu de dispositions testamentaires."*（`rounds/2026-11-16-cpi-l121-1-l121-7-legifrance-snapshot.txt`）。相続人が被相続人の生前の約束に拘束されるかは、権利が一身専属であることとの関係で確立していない（日本の 60 条ただし書のような、著作者の意思に寄せる明文は、取得した条には無い）。この 2 つの経路は同条の権利についての説明で、人格権全体の死後の行使者を尽くすものではない。**遺作の公表権は L121-2 の特則による**: 著作者が指定した遺言執行者がその生涯にわたり行使し、その者がいないか死亡した後は、著作者の別段の意思がない限り、直系卑属、条文条件を満たす配偶者、遺産の全部又は一部を承継するその他の相続人、包括受遺者又は将来財産全部の受贈者、の順で行使する。配偶者についての条件も同条で確認する必要がある。この公表権は L123-1 の排他的な財産権の期間が満了した後も行使されうる。§12.4 が名指す死後の人格権の行使者を確かめる際は、L121-1 の承継と L121-2 の公表権の行使順位を分けて調べる。**確立していないこと**: 行使者を特定できることと、その者が著作者の生前の約束や包括的な同意に拘束されることは別である。L121-2 の著作者の意思への留保も、後順位の行使者を定める文に在るもので、あらゆる利用への事前同意の有効性を確定しない。**照合の来歴（2026-12-01・別の AI（ChatGPT）が読んだと書くもの・L121-2 は我々の写しに無い）**: [L121-1・L121-2 の公式条文](https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006069414/LEGISCTA000006146349/2026-10-06)と [L121-2 の全 3 段落](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006278892/2026-10-27)を検索索引に表示された全文で照合した（1992-07-03 以来の施行版。条文ページの直接取得は 403）。提出者本人や弁護士の検討完了を示すものではない。

**§15.4（英語が正文）とトゥーボン法（2026-11-18 追記・portfolio-30・portfolio-9b の台帳の依頼・条文は `rounds/2026-11-18-loi-toubon-94-665-art-2-5-legifrance-snapshot.txt`・我々の読み）**: 5 条は、公法人か公役務を担う私人が当事者の契約について *"Quels qu'en soient l'objet et les formes, les contrats auxquels une personne morale de droit public ou une personne privée"* *"exécutant une mission de service public sont parties sont rédigés en langue française."* とする —— フランスの公的機関が ACD を当てる、または受け取る場面では、英語だけの本文はこの条に当たりうる。2 条は財・製品・役務の *"la désignation, l'offre, la présentation, le mode d'emploi"* と保証の条件にフランス語を求める。**狭まる向き**: 5 条は公法人と公役務の当事者に限られ、私人どうしには及ばない。2 条は製品や役務の表示と保証についての条で、無償の公の許諾がそれに当たるかは疑わしく、当たっても 1.4 草案の §15.4（1.0 の §15.8）は翻訳を禁じていない（*"A translation is for convenience only"*）—— フランス語の翻訳を添えれば 2 条の要求は満たしうる。**確立していないこと**: 5 条の場面で、英語を正文とする §15.4 そのものが効くか（翻訳が正文と食い違ったときにどちらが勝つか）。もう 1 つは採用者の側の問い（portfolio-9b の指摘・2026-11-18）: ACD を当てた製品や役務をフランスの消費者へ出す採用者にとって、2 条の *"la description de l'étendue"* *"et des conditions de garantie d'un bien, d'un produit ou d'un service"* に、§13 の保証の否認が当たるか —— 当たるなら、その採用者はフランス語の訳を添える必要があり、それは採用者の義務で、Dedication が受け手に課す条件ではない（§10.1）。`ADOPTING.md` に書くかは 50 の判断。

## 5. 米国

**問い**: 著作権法に放棄の手続が無いのに、public domain に置けるのか。倒産したらどうなるか。

**本文の手当て**: §4.4（ライセンスが独立）/ §2.5（禁反言）/ §2.9（管財人は §2.8 の「譲受人」に当たると明示）/ §2.8。**版の注（2026-11-16）**: 1.0 の §2.9 は「適用の時点で履行が完了し、継続する義務が無いので未履行双務契約ではない」と分類まで言い切ったが、その分類と結果の言い切りは欠陥として外した（errata E5・E30）。1.4 草案の §2.9 は、その条項の上で（*"under its terms"*）Dedicator についての倒産の手続や管財人の行為を条件にせず、それで止まりも戻りもしないことと、管財人が §2.8 の移転先であることだけを述べる（2026-11-29 に 1.4 の本文に当てて直した）。

**§2.9 の位置づけ**: 未履行双務契約であれば管財人が拒絶しうるので、11 U.S.C. §365(n) のような保護規定に頼る構図になる。**2019 年の最高裁判決がこの構図を狭めた**（2026-11-16・portfolio-2f が取得・`rounds/2026-11-16-us-bankruptcy-tempnology-and-365n-snapshot.txt`）: *Mission Product Holdings v. Tempnology* は *"Rejection of a contract—any contract—in bankruptcy operates not as a rescission but as a breach"*、*"Such an act cannot rescind rights that the contract previously granted"* と判示した。米国では、(i) 受領者に義務の無い ACD の許諾は「双方に履行が残る」契約に当たらないと読め（我々の読み・判決は ACD のような付与を扱っていない）、(ii) 当たっても、拒絶そのものは、破産外の契約違反後にも存続する権利を遡って取り消す効果を持たない —— §365(n) の選択に頼らずに。**限界（2026-11-30 訂正）**: 判決本文 pp.9–12 は、存続する権利を破産外の法で確かめることと、§§544–553 の否認（avoidance）を拒絶から分ける。§548(a) もその例として挙げられており、米国で既存の付与があらゆる倒産法上の手段に耐えるとは判示していない（`rounds/2026-11-30-us-tempnology-rejection-avoidance-snapshot.txt`）。

**確立していないこと**: (i) の分類を裁判所が採るか。国境を越える場合の *Jaffé v. Samsung* の衡量（#178。判決は事案の事実と 4 日の証拠調べに依って、§1522(a) の衡量で §365(n) を米国の特許の受け手に及ぼした破産裁判所の裁量を是認し、§1506 の公序の例外がその衡量を締め出さないとした —— 一般の規則ではなく裁量の判断で、特許の許諾について、Tempnology（2019）より前の判断・`rounds/2026-11-19-us-jaffe-v-samsung-4th-cir-2013-snapshot.txt`）。米国の外では、ドイツの倒産法を 30 が読んだ（§3 の §2.9 の段・`rounds/2026-11-16-inso-103-129-134-143-gesetze-im-internet-snapshot.txt`）: 管財人の履行選択（103 条）は、受け手が何も負わないので当たりにくいが、無償の給付の否認（134 条）は申立ての前 4 年の内の付与に当たりうる —— 履行選択と否認は別の道具である。米国にも §548(a) など法定要件を持つ否認権があるので、Tempnology の拒絶についての結論だけから、米国では付与が否認されずドイツではされうる、という対比はできない。ACD の公の付与が各法の対象となるか、個別の要件を満たすかは別途確認を要する（2026-11-16 に予定の書き方から結果へ書き換えた・portfolio-50）。

**§8 と §2.8 —— 特許の移転と、ドイツの承継保護・米国の登録（2026-11-20 追記・portfolio-50・条文は `rounds/2026-11-20-patent-usc-patg-berne-trips-snapshot.txt`・我々の読み）**: ドイツ PatG 15 条 3 項 *"Ein Rechtsübergang oder die Erteilung einer Lizenz berührt nicht Lizenzen, die Dritten vorher erteilt worden sind."* —— §8.1・§8.4 の許諾は、後に特許を譲り受けた者に対しても残る（§2.8 が言うことを法が既にする）。米国 35 U.S.C. 261 条は *"An interest that constitutes an assignment, grant or conveyance shall be void as against any subsequent purchaser"* *"or mortgagee for a valuable consideration, without notice, unless it is recorded in the Patent and Trademark Office"* —— 公への非独占の許諾がこの *interest* に当たるかは判例を読んでいない（**確立していないこと**・問い 1 (j)）。侵害の行為は 271 条 (a) が *makes, uses, offers to sell, or sells* と *imports* を挙げ、§8.1・§8.4 の列挙（T94）はそれを含む。条約の側では、TRIPS 28 条 1 項 (b) が方法の特許を *"the product obtained directly by that process"* に及ぼし、特許の学習方法で直接得たモデルも、侵害する特徴が Work の中身から（全部か一部が）生じる —— Work がその方法を教えるか具える —— なら §8.4 の語の内に在る（1.4 §8.4 の因果の限り）。

### 5a. 法定の終了権（17 U.S.C. §203）—— 「irrevocable」は、米国の §4 については statute に負ける

**2026-09-19 に原典で確認した**（`https://www.law.cornell.edu/uscode/text/17/203`）。写しとの境目は引用ごとに違う: (a) の引用は、頭の文の全文を 125 字以内の片で継いだ 2026-11-30 の写し `rounds/2026-11-30-us-17-usc-203-a-opening-sentence-snapshot.txt` に全部在る（2026-11-19 の写し `rounds/2026-11-19-us-17-usc-203-1201-snapshot.txt` は *"grant of a transfer"* で切れていて、下の帰結が依拠する *"or license"* を持たなかった）。(a)(5) の引用は 2026-11-19 の写しの片 *"Termination of the grant may be effected notwithstanding any agreement to the contrary"* の中に収まり、その後の語は引いていない。下で引く (b) の *"all rights … that were covered by the terminated grants"* も、同じ写しの片の中に収まる。
条文はこう定める:

> *"the exclusive or nonexclusive **grant of a transfer or license** of copyright or of any right
> under a copyright, **executed by the author** … otherwise than by will, is subject to
> termination …"*（§203(a)）
> *"Termination of the grant may be effected **notwithstanding any agreement to the contrary** …"*（§203(a)(5)）

**帰結を隠さずに書く。** §4 は **licence** であり、**§203 はそれに届く。**
**§2.2 と §4.1 の *"irrevocable"* は、米国で著作者本人（またはその承継者）が 35 年後に行う
法定の終了を止められない** ——*"notwithstanding any agreement to the contrary"* がそう述べている。
**本文の語がどれほど強くても、この点では statute が勝つ。**

**本文の手当ては §15.4 である**（1.1 / 1.2 草案では §15.2。無効なら当該法域についてのみ改釈・可分）。
**つまり文書が「誤っている」のではなく、当該法域で当該条が縮む、という構造になっている。**

**そして、ここで三重構造が初めて冗長でなくなる。**

| 条 | §203 に対して |
| :-- | :-- |
| **§4（ライセンス）** | **届く。** 終了されうる |
| **§3（放棄・献呈）** | **§203 の語は *"transfer or license"* である。放棄はそのどちらでもない**（権利を移すのではなく消す）——**条文の文言上は届かない** |
| **§5（不主張の約束）** | **grant ではない。** §203(b) が復帰させるのは *"all rights … that were covered by the terminated grants"* であって covenant ではない |

**⚠ この表が establish しないこと**: **米国法上の著作権放棄は判例法の領域で、確立した手続が無い**
（この文書の §5 冒頭の問いがまさにそれ）。**「§3 は §203 に届かないから安全」ではなく、
「§3 が有効なら §203 の射程外にある」**である ——**二重の不確実性が直列につながっている。**
**§5 の生存も同様に未確定**で、*"agreement to the contrary"* と読まれれば同じ運命になりうる。

**言えるのはここまで**: **§3 / §4 / §5 が並置されていることは、§203 に対しては
「同じことを 3 回言っている」ではなく「効き方の違う 3 つを置いている」。**

### 5c. リスト自身が同じ条文を「心配すべき橋」と呼び、同じスレッドで献呈の効果も述べている（2026-09-27 追加）

**5a は §203 を statute から見つけた。** 2026-09-27 に `license-discuss` の
"Can copyrights be abandoned to the public domain?"（2012-08・全 34 通・
`rounds/2012-08-license-discuss-copyright-abandonment-observed-1of3.txt` ほか）を読むと、
**同じ条文が、リスト上で実務弁護士の口から名指しされている。**

**🔴 不利 —— §203 は「リストが知っている危険」である。**

Lawrence Rosen 氏（オープンソース法の実務家）は、人格権の危険を論じる当時の
License Committee 委員長 Russ Nelson 氏に対してこう返している:

> *"If you want to worry about copyright law, **consider 17 USC 203**. [1] Tell me what you
> experience as you drive over that bridge...."*（2012-08-18）

Nelson 氏の返事は *"I'll tell you in 35 years."* ——**35 年という期間を、両者とも正確に
理解したうえでの応酬である。**

**5a の評価は変わらない**（§4 は licence なので §203 に届き、§15.4 / 次版 §15.2 が縮退を受ける）。
**変わるのは位置づけだけである** —— **これは我々が文献から掘り出した理屈ではなく、
リストの住人が「本当に心配すべきもの」として名前で呼んでいる条文**である。
**審査で持ち出される可能性は、その分だけ高い。**

**🟢 有利 —— 放棄の可否が不確かでも、明確な献呈は効果を持つ（§2.5 の外からの裏づけ）**

Tom Callaway 氏（当時 Fedora の法務窓口）は、Red Hat Legal との検討結果としてこう述べている:

> *"if someone is **explicitly and clearly abandoning** their copyright on a work (as in CC-0,
> for example), treating that work in good faith as being in the public domain presented a
> **very minimal amount of risk**, especially since **such a declaration, were it to go to
> trial, would likely limit the effectiveness of the copyright 'holder' suing for
> infringement**."*（2012-08-14）
>
> *"We're **not attempting to pronounce that public domain declarations are legally possible
> everywhere**, but we are saying that … where there is **clear intent** from a copyright
> holder for unrestricted permissions on works, we feel it is safe for us to treat them as if
> they were in the public domain."*（同 08-14）

**これは ACD-1.0 §2.5（約因や方式の欠けを理由に争わない約束と、法域が効果を与える限りの estoppel）が本文の中で述べていることの、外からの裏づけである** ——
**「放棄が有効か」を決めなくても、明確な意思表示は、後から翻す側の立場を弱める。**
**しかも述べているのは、承認済みライセンスを大量に扱う頒布者の側**であり、
**採用を判断する実務者が実際に使っている物差しでもある。**

**⚠ 逆側 3 つ。** **(1)** Callaway 氏は *"very minimal"* であって *"none"* とは言っていない。
**(2)** 述べているのは Fedora / Red Hat の**採用判断**であって、**OSI の承認基準ではない。**
**(3)** 2012 年の発言で、**§203 の 35 年は当時まだ誰にとっても将来の話だった**
（1978 年以降の grant が最初に終了可能になるのは 2013 年以降）。

**2026-11-12 の追記 —— 同じ点は 2007 年に、*perpetual* の語について述べられていた。** "Question on OSD #5"（`license-discuss` 2007-11・54 通・`rounds/2007-11-license-discuss-question-on-osd-5-perpetual-observed.txt` に 3 通）で、John Cowan 氏は Rick Moen 氏が挙げた 3 つの試験について *"since the GPLv2 nowhere says it is perpetual (nor can any U.S. copyright license be truly perpetual given the provisions in U.S. law for license recapture), it obviously violates the second test you mention"* と書いた（2007-11-27）。ACD の §4.1 と §8.1 は *"irrevocable, perpetual"* と書くので、この括弧の中の文は ACD の *perpetual* の語にそのまま当たる（*irrevocable* の側は 5a が扱う）。5a の読み（§4 は合衆国では §203 に服し、§15 が縮退を受ける）と同じで、新しい不利な事実ではない。**逆側**: Cowan 氏は同じスレッドで自分を法律家でないと書いており（*"IANAL"*・2007-11-22）、文は試験の当てはめについての傍論である。同じスレッドで Arnoud Engelfriet 氏（欧州の弁理士と署名）は、ライセンスの外の NDA について *"the software still is BSD. I just can't distribute it."* と書いた（2007-11-24）。ACD の外で受領者が結ぶ約束は ACD を変えない、という §4.6（*"Terms You add govern what You give; they do not narrow what the Dedicator has already given"*）と §10.1 の読みと同じ向きである。

**同じ追記の逆側（2003）**: list の弁護士は 4 年早く、*perpetual* の語を残すべきだと書いていた。Lawrence E. Rosen 氏は OSL の期間の語について *"I hope that parties contracting under the Open Software License (OSL, www.rosenlaw.com/osl2.0.html) really mean "perpetual" as "until the end of time."  The fact that copyright law provides an escape mechanism to protect against unequal bargaining power at the beginning of a copyright term shouldn't prevent parties from saying "perpetual" when they honestly, sincerely, presently intend it to be forever."* と書き、[*"Since the 35-year option-to-terminate rule (17 U.S.C. 203) doesn't even apply to a work made for hire, is it practical to worry about it in most software licenses?"*](rounds/2003-08-license-discuss-osl-perpetual-and-section-203-observed.txt#L63-L65) と問うた（`license-discuss` 2003-08-27・`rounds/2003-08-license-discuss-osl-perpetual-and-section-203-observed.txt`）。同じ会話で Ian Lance Taylor 氏は、著作権が切れると OSL も切れることを *"actually a drawback, not a benefit"* と書いた。ACD の *perpetual* は、Rosen 氏の言う「今の意図」の表明として読める。**逆側の逆側**: 職務著作に §203 が及ばないのは雇用者の側の著作物で、個人が書いて ACD を当てた著作物には及ぶ。AI が生成した素材の著作者が誰かという問い（B14・`jurisdictions.md` の別の節）とは別である。Rosen 氏の文は 2003 年の実務家の見通しで、判断ではない。

### 5b. 人格権（17 U.S.C. §106A・VARA）—— 署名・作品と用途の特定を、実際の適用書面で確かめる

**2026-09-19 に原典で確認した**（`https://www.law.cornell.edu/uscode/text/17/106A`。(e)(1) の全文は 2026-11-16 の写し `rounds/2026-11-16-us-ucc-vara-and-eu-trademark-snapshot.txt` の [5] に、片を継いだ形で在る）:

> *"The rights conferred by subsection (a) **may not be transferred**, but those rights may be waived
> if the author **expressly agrees to such waiver in a written instrument signed by the author**.
> Such instrument shall **specifically identify the work, and uses of that work**, to which the
> waiver applies …"*（§106A(e)(1)。**2026-11-01 に冒頭の 1 句を補った** —— 旧版は *"those rights
> may be waived"* から引いており、下の結論が依拠する当の句を落としていた）

**無署名の LICENSE file を公開するだけでは、著作者が署名した書面という要件を満たさない。**
ただし、ACD を適用するすべての場合に署名書面が無いと決めることはできない（2026-11-30 訂正）。
`ADOPTING.md` が案内する任意の署名通知などが添えられる場合は、その書面も含めて要件を検討する。
**署名があっても、著作物とその用途を具体的に特定する要件は別に残る。** §12.1 の一般的な文と
個別の通知でその要件を満たすか、git の署名が著作者による当該書面への署名になるかは確認していない。
原典の要件は `rounds/2026-11-30-us-vara-formality-scope-snapshot.txt`、適用手順と留保は
`ADOPTING.md` の署名の節にある。

**§12.2 は別の約束を置くが、方式の要件から外れることまでは保証しない。** 1.0〜1.3 は
*"Where the law of a jurisdiction provides that Moral Rights are personal to the author, **inalienable**,
or incapable of waiver, Section 12.1 does not apply … and instead the Dedicator covenants not to exercise"*
と述べている。§106A(e)(1) は covenant と呼べば放棄の要件を免れるとは定めておらず、
裁判所が §12.2 の約束や 1.4 の同意にも同じ特定・方式を求めるかは未確認である。

**⚠ 当たっているのは 3 つの語のうち *inalienable* である（2026-11-01 訂正）。** 旧版はここで
*"incapable of waiver"* を引いていたが、**VARA の権利は作品・用途の特定などの法定要件を満たす署名書面により放棄できる**ので、
その語には当たらない。§12.2 を発動させるのは §106A(e)(1) 冒頭の *"may not be transferred"*
（譲渡できない＝inalienable）である。**結論は変わらない** —— 3 語は「or」で並んでいるので
1 つ当たれば足りる —— が、**根拠に引く語を取り違えると、「放棄できるのだから §12.2 は働かない」
という反論にそのまま道を開く。** **1.4 草案（T101・2026-11-19）は引き金を無くし、§12.2 の約束と同意を全法域で §12.1 と並べたので、この語の取り違えの道は本文から消えた。** 1.4 草案の §12 を VARA と英国 CDPA に当てた検討（2026-11-01・
`ACD-1.4-CHANGELIST.md`）が気付いた。

**⚠ ただし射程を誇張しない。** **VARA が及ぶのは *works of visual art* だけ**であり、その定義は
絵画・素描・版画・彫刻・展示目的の限定部数の写真に限られ、**映画その他の audiovisual work は
定義から明文で除かれている。** **ソフトウェアは対象外である。**
**したがって ACD の典型的な対象物について、VARA はそもそもほとんど発動しない** ——
**この節は「米国には人格権の問題がある」ではなく、「あるとしても §12.2 が受け止める形になっている」
ことを示すためにある。**

**⚠ §12.2 自体の有効性は未確認である。** 方式の要件の適用と、**covenant が裁判所で
執行されるか**の両方について、外部の法律意見が要る（register B1）。

---

### 5d. list の法学の教員は 2000 年に、放棄の抗弁が 1976 年法の下で生きているかを疑った（2026-11-12 追加）

`license-discuss` 2000 年 8 月の "The different between GPL and non-license"（8 通・`rounds/2000-08-license-discuss-gpl-and-non-license-observed.txt`）。上の **問い**（著作権法に放棄の手続が無いのに、public domain に置けるのか）を、法学の教員が list で直接扱った、読んだ中で最も古い記録である。Rod Dixon 氏は同じ年の通に *"Visiting Assistant Professor of Law"*（Rutgers University Law School - Camden）と署名している。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| 公有に置くかを著作権者は選べない（原文は *choice* を強調）—— *"as to whether to put/transfer/cede a work to the public domain."*、[*"The public domain status of a work operates as a matter of law."*](rounds/2000-08-license-discuss-gpl-and-non-license-observed.txt#L139-L140) | Rod Dixon 氏 2000-08-10 | **不利な面。** 公有は法の作用で生じる状態で、著作権者が選んで置けるものではない、という立場。ACD の §3 はまさにその選択の宣言である |
| *"The continued vitality of the defense of abandonment is in serious doubt except for, perhaps, copyright disputes occurring under the pre-1976 Copyright Act"*、訴えないことで権利を手放すことはできても（原文は *abandon* を強調）*"this is not the same as public domain."* | Dixon 氏 2000-08-10 | **不利な面。** 放棄が働くのは 1909 年法の下の争いぐらいで、いまの法の下では、訴えないことで放棄に近いことはできても公有にはならない、という見通し。ここで疑われているのは侵害訴訟で被告が持ち出す放棄の抗弁で、§3 の献呈の宣言とは場面が違う。だが §3 が受領者を守るのは、著作権者が訴えたときに受領者が §3 の放棄を持ち出す場面なので、抗弁が疑われるなら §3 も合衆国では同じ疑いを受けうる（2026-11-12 に portfolio-aa の指摘で一段を足した） |
| *"There is nothing within the US copyright statute which prevents an author or copyrightholder from ceding rights to a work."* | Karsten M. Self 氏 2000-08-10 | 逆側。制定法に禁じる規定は無い、という反論。同氏は法律家でない（*"I claim no authority in this area"*） |
| *"the U.S. Copyright office accepts and registers affidavits by the author of a work that the author has abandoned copyright. That suggests that the defense of abandonment is still possible."* | John Cowan 氏 2000-08-10 | 逆側。著作権局が放棄の宣誓書を受け付けて登録している、という事実からの推論。Dixon 氏はその後の通で、訴えを起こすこと自体が放棄の意思の主張を弱めると答えた |
| *"I believe there are doctrines under contract law -- estoppal, possibly -- which act as a bar from granting broad rights to something at one point in time then reversing yourself later."* | Self 氏 2000-08-10 | ACD の §2.5 と同じ向きの手当て。同氏は自分に権威が無いと書いた |

**読み。** Dixon 氏の見通しが正しければ、§3 は合衆国では働かず、受領者を支えるのは §4 の許諾と §5 の約束である。ACD が §3 と §4 を並べ、§4.4 で §4 を §3 から独立させているのはこのためで、B4 と B5 の答えはこの不利な読みを前提にしている。**ただしそれは §4 と §5 が働くことを示さない** —— §4 は合衆国では 203 条の終了権に服し（5a）、対価の無い許諾が撤回されうるか（`against.md` #324・`QUESTIONS-FOR-COUNSEL.md` 問 1 (i)）、署名の無い許諾が後の譲受人に優先するか（問 1 (j)）が残る。

**この節が establish しないこと。** 2000 年の 1 人の法学の教員の見通しで、判例でも OSI の判断でもない。この節を置いた 2026-11-12 には、Dixon 氏が挙げた理由（1976 年法で公表と表示の方式が要らなくなったこと、訴えることが放棄の意思と矛盾すること）を、その後の判例に当てていなかった。下の追記はその照合である。Cowan 氏が挙げた CNI の 1994 年の投稿は開いていない。同じ月の "Abandonment" での同氏の文（公有に入った作品はそこに留まる）は、公有に入れば戻らないという別の点で、§3 が効くかどうかとは別である（`review-readings.md` §1.191）。

**2000 年の見通しと、その後の裁判例（2026-12-01 追記）**: 第9巡回区 *Doc’s Dream v. Dolores Press* の [2020-05-13 公刊判決、no.18-56073](https://cdn.ca9.uscourts.gov/datastore/opinions/2020/05/13/18-56073.pdf) の14頁を別の AI（ChatGPT）が読んだと書く（我々は未読・写しは rounds/ に無い）。pp.11–12 は著作権放棄の外形的な行為と意思の要件を引き、法理が裁判所に由来するから著作権法の外だという原審の理由を退ける。結論は、放棄の確認請求にも §505 の弁護士費用の裁量が及びうるというもの（pp.13–14）で、ACDの献呈を有効とする判断ではない。1976年法下で法理が生きているかという古い疑問を、後続判例未照合のまま現在の不利な根拠とはしない。

本案の [2019-03-15 memorandum、no.18-55288 ほか](https://cdn.ca9.uscourts.gov/datastore/memoranda/2019/03/15/18-55288.pdf) も pp.1–3・10–12 を同 AI が読んだと書く。この文書は Rule 36-3 の例外を除き先例でないと冒頭に明記する。完全な放棄の主張は、著作者が一貫して権利を主張していた証拠により退けられ、後に出した限定的な放棄・naked licence の理論の当否は判断されなかった。無料で公開したこと、特定の許しを与えたこと、権利を捨てる意思を示したことを同じにしないための事例である。**残る問い**は、ACD の §3 と適用通知が必要な意思・対象範囲を満たすか、並行する §4 とどう読まれるかである。

**§1.9 —— 米国の職務著作でも寄与の権利は使用者に帰属する（2026-11-27 追記・portfolio-72・`rounds/2026-11-19-us-17-usc-101-wmfh-106-201-snapshot.txt`・我々の読み）**: 17 U.S.C. §101 は職務著作を *"a work prepared by an employee within the scope of his or her employment"* と定め、§201(b) は *"In the case of a work made for hire, the employer or other person for whom the work was prepared"* … *"is considered the author for purposes of this title, and, unless the parties have expressly agreed"* … *"otherwise in a written instrument signed by them, owns all of the rights comprised in the copyright."* と言う。**1.4 への当たり方**: 社員が職務で出した寄与の権利は使用者のもので、§1.9 の提出（意図の判定は *"by or on behalf of the person for that purpose"*）として §2.6 で使用者が Dedicator になる読みは日本の 15 条（第 2 節の段）と同じ向きである。委託の著作物（§101 の (2)）は列の類型で、かつ署名した書面の合意があるときだけ職務著作になるので、外部の請負人が出した寄与は普通は請負人自身の権利で、§2.6 / 1.5 草案 10.4 の「作って出した人」が Dedicator になる。**確立していないこと**: 社員の寄与が *"within the scope of his or her employment"* か（業務外の時間に書いた OSS への寄与）は事実の問いで、ACD の文では決まらない —— 10.4 が「作って出した人」と「権限を与えた人」の両方を名指すのは、どちらが持っていても献呈が効く形にするためで、この問いに答えるものではない。

**§2.9 —— 倒産法の「知的財産」の定義に、ACD が与えるものの 2 つが入り、1 つが入らない（2026-11-27 追記・portfolio-72・`rounds/2026-11-19-us-11-usc-101-35a-intellectual-property-snapshot.txt`・我々の読み）**: 11 U.S.C. §101(35A) は *"The term “intellectual property” means—"* として *"(A) trade secret; (B) invention, process, design, or plant protected under title 35; (C) patent application;"* *"(D) plant variety; (E) work of authorship protected under title 17; or"* *"(F) mask work protected under chapter 9 of title 17;"* を挙げ、*"to the extent protected by applicable nonbankruptcy law."* で閉じる。**1.4 への当たり方**: §4（著作権の許諾）は (E)、§8（特許の許諾）は (B) と (C) に当たるので、§365(n) の保護の対象を決めるこの定義の内にある（§365(n) の本文と *Tempnology* は上の §2.9 の位置づけの段と `rounds/2026-11-16-us-bankruptcy-tempnology-and-365n-snapshot.txt`）。列に無いのは商標と sui generis のデータベース権で、ACD は商標を与えない（§11.1・1.5 草案 6.2）ので前者は欠けない。データベース権は米国に在る権利ではないので、米国の倒産の手続で問われない。§2.9 は保護の規定に頼る前に、条項の上で（*"under its terms"*）倒産の手続や管財人の行為を条件にせず、それで止まりも戻りもしないことを述べ、管財人を §2.8 の移転先とする —— 定義の内に在ることは、§2.9 の文が効かない場合の受け皿が在ることを示すにとどまる。**確立していないこと**: (1) *"to the extent protected by applicable nonbankruptcy law"* は、§3 の放棄が効いて公有になった部分には保護すべき権利が残らないことを示す —— 放棄が効けば拒絶の対象が無く、効かなければ §4 の許諾が (E) として残る、という 2 段の読みは我々のもので、裁判所の確認は無い。(2) **定義の内でも、§365(n) が働くのは未履行の契約を拒絶したときである**（7f の反例・2026-11-27）。*Tempnology* が引く定義は *"performance remains due to some extent on both sides"*（上の段の写し）で、受け手に義務の無い ACD（§10.1）は未履行でないと読む側が強い —— そうなら拒絶そのものが当たらず、(35A) の内か外かは働かない（受け手に有利な向き）。ただし未履行でないと言い切った 1.0 §2.9 の文は errata E5・E30 で外した欠陥で、Dedicator の側の約束（§5・§8.6）を未履行の義務と見る裁判所はありうる。定義の内に在ることは、その場合の受け皿にとどまる。(3) (A) の営業秘密が Covered Rights に入るかは、定義（1.4 §1.5）が名指さず確立していない（§1.5 の *"any right of similar effect"* に当たるかの問い）。そのうえで、1.4 §5.1 第 2 文と 1.5 草案 2.5(d) の一般の約束は受け手への営業秘密の請求に届く（`ACD-1.5-CLARITY-TRIAL.md` §15）—— 約束が §365(n) の「知的財産の許諾」に当たるかは確かめていない。

### 5e. §402(d) の *access* は「適法な著作物へアクセスできたか」で判断された —— 第 7 巡回区 *Gonzalez*（2026-12-01 追記・PR 6269 から・判決本文は我々は未読・当て方は我々の読み）

17 U.S.C. §402(d) は、被告が *access* を持っていた公表された phonorecord に法定の形と位置で著作権表示が在れば、無辜の侵害の抗弁に *no weight* を与えるとする（§504(c)(2) の減額への効き方）。*BMG Music v. Gonzalez*, 430 F.3d 888 (7th Cir. 2005)（KaZaA でダウンロードした被告の事案。地裁は 30 曲 × $750 = $22,500 の法定損害を認めた）は、被告が実際に保持したデータ自体に表示が無くてもこの抗弁は退けられるとした。決め手の文は *"the statutory question is whether \"access\" to legitimate works was available rather than whether infringers earlier in the chain attached copyright notices to the pirated works"* で、続けて *"Gonzalez readily could have learned, had she inquired, that the music was under copyright."* と述べる（別の AI（PR 6269 の作者）が https://law.justia.com/cases/federal/appellate-courts/F3/430/888/505413/ で 2026-12-01 に読んだと書く。我々は rounds/ に写しを持たず、読んでいない）。

**ACD への当たり方（狭まる向き・我々の読み）**: 通知の効果は「受け手が実際にその表示を見たか」ではなく「適法な著作物へアクセスできたか」で判断されうる、という控訴院の読みは、ACD の適用通知（1.4 §16.1・§16.2 の識別子）が公開されていることが、後の紛争で notice の事実を強める方向に働く。**確立していないこと・逆側**: *Gonzalez* は侵害者側の無辜の抗弁の事案で、献呈の有効性、許諾の優先（§205(e)）、善意の買主の例外のいずれも判断していない。この判決をそれらの根拠として引かない。§402(d) の表示は §401・§402 の著作権表示の形の話で、ACD の適用通知はその形ではない —— notice の事実を強めるという読みは類推にとどまる。第 5 巡回区の同方向の判断（*Maverick*）との対照は repo の外の記録で、我々は読んでいない。

## 6. EU（TDM と DB 権）

**問い**: TDM の opt-out はどうなっているのか。データベース権は。

**本文の手当て**: §1.10（**Reservation の定義が DSM 指令 4 条 3 項を名指しする** ——
本文が引用する唯一の外部法令）/ §6.2（**留保しない**と明言）/ §6.3（他者の留保も、できる限りで撤回し依拠を否認する。他者の留保を打ち消すとは言わないのは §6.2）/
§7.1（DB 権も Covered Right）/ §7.2（**extraction / re-utilisation** の語で反復的・体系的な
利用を許す）。

**なぜ §6.2 が要るのか**: 4 条 3 項の opt-out は「**留保したか**」で決まる。許諾の言明だけでは
「留保していない」ことの表明にならない —— **沈黙が意味を持つ領域**だからである。

**確立していないこと**: 機械可読な留保の様式やその解釈は各国実装・実務の形成途上である。
§1.10 は「機械可読な信号・プロトコル要素・ヘッダ」を広く含む書き方にしてあるが、**将来の
標準に自動的に追随するとは主張していない**。

---

### 6a. 放棄できない報酬請求権 —— §3.2 が名指しで surrender すると書いているもの（2026-09-19 に原典で確認）

**§3.2 は surrender の射程をこう述べる**: *"includes any right to **compensation, remuneration,
levy, or royalty** arising from any use of the Work."*
**EU にはそれを放棄できないと定める条文がある。**

**Directive 2006/115/EC（貸与権・公貸権）第 5 条「Unwaivable right to equitable remuneration」**:

> *"1. Where an author or performer has transferred or assigned his rental right concerning a
> **phonogram or an original or copy of a film** to a phonogram or film producer, that author or
> performer **shall retain the right to obtain an equitable remuneration for the rental**.
> 2. **The right to obtain an equitable remuneration for rental cannot be waived by authors or
> performers.**"*

**同第 6 条（公貸権）は第 5 条の賃貸報酬と分ける（2026-11-30 訂正）**: [官報本文の WIPO Lex 掲載](https://www.wipo.int/wipolex/en/legislation/details/5815)を別の AI（ChatGPT・PR 5780 の作者）が全項読んだと書くもので、我々の照合ではなく、指令 2006/115 の写しは rounds に無い。6 条 1 項は、少なくとも著作者が報酬を得ること（*"provided that at least authors obtain a remuneration for such lending"*）を条件に公貸の排他権からの例外を認め、2 項は録音物・映画・プログラムについて排他権を適用しない場合の報酬を定める。ただし、**3 項は加盟国が特定のカテゴリーの施設を 1・2 項の報酬の支払いから免除することを認める**。すべての公貸について例外なく報酬の支払いを要すると読んではいけない。国内法が適法に設けた免除の対象施設なら支払義務がない場合があるが、ACD の適用それ自体を指令上の免除とは扱わない。第 5 条の賃貸報酬の放棄不能と、第 6 条の公貸の制度・施設免除は異なる規則であり、具体的な施設の支払義務は国内実装に当てて確認する。

### なぜ ACD に当たりうるのか

- **§1.2 の Work は *audiovisual material* を含む**（1.1 / 1.2 草案では §1.3）。 映画や録音物へ適用されれば射程に入りうる。
- **§4.2 は *lend, rent* を明示的に許諾している。**
- **§3.2 は報酬請求権を surrender の対象として名指ししている。**

### それでも利用者の立場は変わらない —— 3 つの理由

1. **§3.2 は §3.1 の射程を述べる文であり、§3.1 は *"to the fullest extent permitted by the law of
   each jurisdiction"* を持つ。** 放棄できない法域では**その分だけ縮む。本文は不可能を主張していない。**
2. **報酬は多くの場合、利用者ではなく機器の製造者・輸入者や図書館制度から徴収機構を通じて支払われる。**
   **放棄できない報酬請求権が残っても、それは You に対する義務にならない。**
3. **第 5 条の要件は「producer への rental right の譲渡」**である。ACD は producer への譲渡ではなく
   万人への放棄・許諾なので、**そのまま当てはまるかは自明でない。**

### ⚠ それでも記録する理由

**§3.2 を単独で読むと絶対的に見える。** E19 / E21 で直したのと同じ形である ——
**ただし §3.2 は *"The surrender in Section 3.1, and any waiver under Section 3.3, are made …"*（1.4・T117。1.0〜1.3 は *"The surrender in Section 3.1 is made"*）と明示的に §3.1 へ錨を下ろしているので、
本掃引が定めた規則（錨がある条は clean）に従い、本文は変えない。**
**変えるのは、この事実が我々の側から先に述べられているかどうかである。**

**⚠ 確立しないこと**: 各国の実装は一様でない（ドイツは著作権法 27 条（`rounds/2026-11-29-urhg-27-gesetze-im-internet-snapshot.txt`）が貸与・公貸に報酬請求権を置くなど、
指令より踏み込む例がある）。**本書はどの国内法がどこまで及ぶかを判断しない。**
**私的複製の補償金（2026-11-30 に原典を当てた・`rounds/2026-11-30-eu-directive-2001-29-art-5-2-fair-compensation-snapshot.txt`）**: 情報社会指令 2001/29 の 5 条 2 項は、紙への複写の例外（(a)）を *"provided that the rightholders receive fair compensation"*、私的複製の例外（(b)）を *"on condition that the rightholders receive fair compensation"* と、権利者が公正な補償を受けることを条件に置く。**指令の文は、その補償を権利者が放棄できるかを言わない。** **Luksan（C-277/10、2012-02-09、ECLI:EU:C:2012:65）による限定（2026-12-01・別の AI（ChatGPT・PR 5848 と PR 5880 の作者）が [EUR-Lex の公式判決](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A62010CJ0277)の検索取得された 89・99〜109 段と主文を読んだと書くもので、我々は未読・判決全文のバイト単位の写しは rounds に無い）**: 旧記録は指令だけを読み、Luksan 判決を未読としていた。同 AI の読みでは、判決は映画の主たる監督と製作者の間の権利帰属を扱い、89・99 段は補償についての問いを私的複製の例外である 5 条 2 項 (b) の補償に限る。100〜107 段は、その例外を設けた加盟国の補償確保義務と放棄を両立しないものと読み、映画の主たる監督がこの公正な補償を放棄できるとする国内法を EU 法が許さないとする。主文 3 は監督への原始的な権利帰属、主文 4（109 段の結論）は製作者への移転の法律上の推定を、反証の可否にかかわらず認めないことを述べる。したがって、この範囲では放棄できないことを単なる未読の伝聞として残さない。**§3.2 への当たり方**: この射程の補償には §3.1 の「法の許す限り」の限定が働く、という材料になる。紙への複写（(a)）や他の報酬すべての放棄不能を、この判決だけから導かず、ACD §3.2 の放棄も §3.1 の法の許す範囲を超えてこれを消すとは読まない。この読みは提出者本人の既読や弁護士のレビュー完了を意味せず、各国の実装と個別の ACD 適用の判断は残る。放棄できないなら §3.2 の報酬の放棄はその分だけ効かないが、補償を払うのは機器や媒体の製造者・輸入者などで、You への義務にはならない（上の理由 2）。

**フランスの追及権（droit de suite）—— L122-8（2026-11-30 追記・別の AI（Muse）の PR 4759 の案を、Légifrance の現行の本文に当てて直した・`rounds/2026-11-30-fr-cpi-l122-8-r122-3-r122-4-droit-de-suite-snapshot.txt`）**: 知的財産法典の L122-8 は追及権を *"un droit inaliénable de participation au produit de toute vente d'une oeuvre"* と定める。*inaliénable* は譲渡できないの意で、L122-8 が実装する EU の追及権指令 2001/84 の 1 条 1 項は、加盟国に追及権を *"an inalienable right, which cannot be waived, even in advance"* と定めるよう求める（`rounds/2026-11-30-eu-directive-2001-84-resale-right-art-1-snapshot.txt`・legislation.gov.uk の as adopted の PDF を手元で取り出した）。L122-8 の *inaliénable* をこの語の実装と読めば、事前の放棄もできず、§3.2 の報酬の放棄はその分だけ効かない（フランスの条がこの読みどおりかを裁判例で確かめてはいない）。指令の 1 条 4 項も *"The royalty shall be payable by the seller."* と言う。ただし *"Le droit de suite est à la charge du vendeur."* で、支払いの責任は *"au professionnel intervenant dans la vente"* にあり、You への義務にはならない（上の理由 2 と同じ形）。**EU・EEA 加盟国の国民でない著作者の受益には追加の条件がある**（[R122-4](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000020085901)、2008-12-25 施行版）。相互主義の経路では、自国法が EU・EEA 加盟国の著作者とその権利承継人にも同じ権利を認め、自国でその権利の行使を認める期間内であることを要する。相互主義によらない経路では、著作者が芸術活動の経歴中に **フランスの芸術活動に参加したことと、連続でなくても合計 5 年以上フランスに居住したことの両方**を満たし、申請を受けた文化大臣が委員会の意見を経て認める必要がある。5 年居住や申請だけで受益が確定するのではない。同条は L123-7 にいう権利承継人も扱う。**対象作品の条件（2026-12-01・別の AI（ChatGPT）が R122-3 を追加照合したと書くもので、我々の写しは L122-8・R122-3・R122-4 の 2026-11-30 の片まで）**: [R122-3](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000045961575/2026-02-10) は、著作者自身が創作した美術の原作品を対象とし、第 2 段落では、限定部数で著作者の責任の下に制作され、番号・署名・その他の方法で著作者の正当な授権が示されたものを原作品として扱う。番号・署名・その他の授権は選択肢であり、全部を要求する条ではない。この共通要件の下で、e) の署名のある写真は形式・媒体を問わず 30 部以内、f) の視聴覚・デジタル媒体上の造形作品は 12 部以内となる。**部数だけでは足り **照合の来歴（2026-12-01・別の AI〔ChatGPT〕が読んだと書くもの）**: Légifrance の検索収録本文の 2 段落を確認したと書く。直接取得は 403 だった。上記の旧写しも芸術活動への参加条件を注で記録しており、旧説明がその条件を落としていたことを訂正する。著者本人や弁護士による追加確認を意味しない。日本の著作権法に追及権が無ければ、日本の著作者は互恵の道では受益しない —— 日本に追及権が無いことを、Muse は導入文献（小川明子「我が国における追及権導入に関わる諸問題」比較法学 51 巻 2 号）と CISAC で確かめたと書くが、我々はどちらも読んでおらず、条文の不在も確かめていない。**逆側**: 対象の作品には署名のある写真は 30 部まで、視聴覚・デジタル媒体の造形作品は 12 部までが入り（R122-3 e)・f)）、ACD で配った写真の複製がこの「原作品」に当たるかは条文だけでは決まらない。Muse の PR は限定部数を R122-2、互恵と居住を R122-3 に帰していたが、現行の本文ではそれぞれ R122-3（2022-06-25 から）と R122-4 に在る。

---

**§13・§14 —— 2 つの EU 指令は、無償の自由なソフトウェアを先に外している（2026-11-16 追記・portfolio-2f が取得・`rounds/2026-11-16-eu-product-liability-and-digital-content-foss-snapshot.txt`）**: 製造物責任指令 2024/2853 の第 2 条 2 項は、商業活動の外で開発・供給される自由でオープンソースのソフトウェアに適用しない。デジタルコンテンツ指令 2019/770 の第 3 条 5 項 (f) も、価格も限られた目的以外の個人データも無い FOSS を外す。無償の Dedicator は、§13・§14 が効くかを問う前に、2 つの指令の外にいる。ドイツの置き換えの側は §3 の段（BGB 327 条 6 項 6 号）。**逆側**: 会社が商業活動の過程で ACD を当てれば 2024/2853 が適用され、同指令の第 15 条により、§14 は製造物責任を契約で制限・排除できない。ACD のデータや文書の部分が指令の「ソフトウェア」に当たるかは、指令から決まらない。

**ACD-1.4 §13.3 と EU サイバーレジリエンス法（CRA）—— 本文が保守を約束しないことと法定義務を分ける（2026-12-01・別の AI（ChatGPT）が EUR-Lex の検索索引で読んだと書くもので、我々は原文に当てていない）**: [規則 (EU) 2024/2847](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32024R2847) の 2 条は、機器・ネットワークへの接続を含むデジタル要素付き製品の市場提供を扱い、3 条 (22) は商業活動の過程での供給を、有料・無料の両方について定義する。したがって「無償の Dedicator」だけでは適用外と判断できない。FOSS にはソースコードの公開と自由な許諾の両方が要る（3 条 (48)）。[欧州委員会の FOSS 説明](https://digital-strategy.ec.europa.eu/en/policies/cra-open-source) は、非商業の供給、自己の責任下にない FOSS へのコード寄与、メーカーとしての市場投入を区別する。

対象メーカーには 13 条 (8) の支援期間中の脆弱性対処等があり、製造者以外の法人が 3 条 (14) の条件を満たす **open-source software steward** であれば、24 条の方針策定・当局との協力・関与範囲に応じた報告という別の義務がある。この法的な役割は、ACD 本文の版を公表する **Steward（ACD-1.4 §16.5）** の役割名だけでは決まらない。

**時期を分ける。** 原則の適用は 2027-12-11 からで、14 条のメーカーの悪用中の脆弱性・深刻な事故の報告は 2026-09-11 から（71 条）。既存製品の扱いは 69 条を確認する。[委員会の報告義務の説明](https://digital-strategy.ec.europa.eu/en/policies/cra-reporting) は、24 条 (3) の steward の報告開始を 2027-12-11 としている。保守・支援の全義務が 2026 年から適用されるとは読まない。**ACD への読み**: §13.3 の義務不設定はこれらの法定義務を消さず、逆に ACD の適用だけで対象主体になるわけでもない。製品と実際の供給・支援の形を特定して当てはめる必要があり、個々の Dedicator の該当性は未確認である。取得した短い原文片と要約の境目は `rounds/2026-12-01-eu-cra-support-and-reporting-snapshot.txt` に記録した。

**§1.5 —— 報道出版者の権利（DSM 指令 15 条）は Covered Rights の「似た権利」に入り、記事の著者の権利は残る（2026-11-27 追記・portfolio-72・`rounds/2026-11-19-eu-dsm-2019-790-art-15-snapshot.txt`・我々の読み）**: 15 条 1 項は加盟国に *"publishers of press publications established in a Member State"* へ *"for the online use of their press publications by information society service providers"* の権利を与えさせ、2 項は *"The rights provided for in paragraph 1 shall leave intact and shall in no way affect any rights provided"* … *"for in Union law to authors and other rightholders, in respect of the works and other subject matter incorporated"* … *"in a press publication."* と言う。**1.4 への当たり方**: §1.5 の Covered Rights は *"rights in performances, broadcast and recording rights, sui generis database rights, rights against unfair extraction, and any right of similar effect"* を挙げ、報道出版者の権利は著作権の隣接の権利として *"any right of similar effect"* に入ると読む（1.5 草案 1.6 は *"any similar right"*）。出版者が ACD を当てれば、出版者のこの権利は §3 で（各法域の法の許す限り）手放され、§4 で許諾され、情報社会サービスの提供者への請求は §5.1 が止める（模型の学習のための取得がこの権利の及ぶ「online use」に当たるかは各国の実装で、ここでは言わない・7f）。2 項により、記事に入った著者の著作権は出版者の献呈で動かない —— §1.4 の *"to the extent that person or entity holds or may hold Covered Rights, Moral Rights, or patent claims in it"* と同じ限りで、出版者の献呈は著者の権利に及ばない（1.5 草案の §6.1 の *"affects no right held by a person other than the Dedicator"*）。**逆側・確立していないこと**: (1) 15 条の権利は加盟国の法で実装され、名と範囲が国ごとに違う（ドイツの Presseverleger の権利など・写しは指令だけ）ので、「似た権利」に入るかは国の実装の語で決まる。(2) 写しは 15 条の 1 項と 2 項だけで、権利の期間・私的利用や hyperlink や短い抜粋の例外・著者への収入の分配を定める他の項は取っていない —— 出版者が献呈して収入が無くなるとき、著者の分配の請求（出版者に対する・ACD の外の契約の問い）と食い違いうるかは、その項を取ってから読む（7f の反例・2026-11-27・出版者が採用をためらう事情なら B2 の側）。(3) 受け手から見ると、出版者の ACD は記事の著者の権利を外さないので、著者が別に許諾していない記事を使う人は著作権の側の許しを別に要する —— ACD の通知が記事全体を覆うように見える危険で、1.4 の §2.7（*"this Dedication neither affects nor purports to affect those rights, and nothing in it is a representation that such material is unencumbered"*）と §1.4 の限り、1.5 草案の §6.1 の *"is no representation that the Work is free of such rights"* が受ける。

## 7. 英国

**問い**: 人格権の扱いが他の欧州法域と違うのでは。**機械生成著作物に条文があるのでは**。

**本文の手当て**: §12.1（英国では放棄が可能とされているので §12.1 が直接働きうる）/
§9.1〜§9.3（**機械生成物の権利の存否を利用者の経路から外す**）。

**ここが英国固有で重要**: 英国著作権法は **computer-generated works** について明文を持つ
（著作者を「創作に必要な手配をした者」とする趣旨の規定）。つまり**他の多くの法域と違い、
権利が存在しうる**。§9.2 は「存在しなければ何も足さず何も奪わない／**存在すれば §3〜§8 と
§12 が全面適用される**」と両方向を書いてあるので、この違いで利用者の立場は変わらない。

**確立していないこと**: 当該規定の適用範囲・存続期間の扱い・生成 AI への当てはめは議論が
続いている。**本書はその議論に立ち入らない。**

**§14.1（T82 の後）と UCTA —— 規制は事業上の責任に限られる（2026-11-16 追記・portfolio-30・条文は `rounds/2026-11-16-ucta-1977-s1-s2-legislation-gov-uk-snapshot.txt`・我々の読み）**: UCTA 1 条 3 項は、2〜7 条を *" only to business liability, that is liability for breach of obligations or duties arising—"* *"(a)from things done or to be done by a person in the course of a business (whether his own business or another's); or"* に限る。事業の外で無償に ACD を当てる個人の Dedicator には、2 条の規制がそもそも当たらない（不確実性が狭まる向き）。事業として当てる場合は 2 条 1 項 *"exclude or restrict his liability for death or personal injury resulting from negligence."* が当たり、2 項は他の損害の過失の責任の除外を合理性の要件に服させる。T82 の除外（法が除外を許さない故意・重過失・死亡・人身の責任）は 1 項と同じ向きで、*"WHICH NOTHING IN SECTION 14 LIMITS"* が 1 項の「制限（restrict）」の禁止にも合う。**確立していないこと**: 2 項の合理性の要件を、無償の公の付与の免責が満たすか（費用を取らないことは合理性の側に働くと読むが、確かめていない）。消費者への通知は 2 条 4 項で消費者権利法 2015 の側に移る（`rounds/2026-11-16-consumer-rights-act-2015-s2-s61-s65-legislation-gov-uk-snapshot.txt`）。その Part 2 は *"This Part applies to a contract between a trader and a consumer."* と、通知については *"(b)purports to exclude or restrict a trader's liability to a consumer."* に限り、trader は *"a person acting for purposes relating to that person's trade, business, craft or profession,"* —— UCTA と同じく、事業の外の個人の Dedicator には当たらない。事業者が当てる場合は 65 条 1 項 *"A trader cannot by a term of a consumer contract or by a consumer notice exclude or restrict liability for death or"* *"personal injury resulting from negligence."* が当たり、T82 の除外と同じ向きにある。

### 7a. 原典（2026-09-19 に legislation.gov.uk で確認）

> **s.9(3)** *"In the case of a literary, dramatic, musical or artistic work which is
> **computer-generated**, the author shall be taken to be **the person by whom the arrangements
> necessary for the creation of the work are undertaken**."*
> **s.178** *"**computer-generated**, in relation to a work, means that the work is generated by
> computer in circumstances such that **there is no human author of the work**."*

**英国は「人間の著作者がいない」ことを前提にしたうえで、著作者を擬制する。**

### 7b. 同じ材料が、英国では権利を持ち、米国では持たない —— これが §9 の存在理由である

**米国著作権局は 2025 年の報告で、純粋な AI 生成物それ自体には人間の著作者性が無く
著作権適格が無いとの立場を示している**（`review-corpus.md`）。**英国は s.9(3) で著作者を擬制する。**

**つまり同一の機械生成材料が、一方の法域では権利の対象で、他方では対象でない。**
**§9.3 が *"You are not required to determine which parts of the Work are Machine-Generated
Material"* と述べているのは、この状況に対してである** ——**利用者が法域ごとに権利の存否を
判定しなくてよいようにする。**

**これは §9 が冗長でないことの、条文に基づく最短の証明である**（「権利が無いなら §9 は要らない」
という反論は、**権利が有る法域を挙げれば足りる**）。

### 7c. TDM —— 英国の例外は**非営利研究に限られ、しかも謝辞を要求する**

> **s.29A(1)** *"… for the **sole purpose of research for a non-commercial purpose**, and
> (b) the copy is **accompanied by a sufficient acknowledgement**"*
> **s.29A(5)** *"To the extent that a term of a contract purports to prevent or restrict the making
> of a copy which, by virtue of this section, would not infringe copyright, **that term is
> unenforceable**."*

**したがって英国では、商用の学習に法定の例外が無い。** そして**法定例外を使う場合は謝辞が要る。**
**ACD は商用の Computational Use を明示的に許し（§6.1）、謝辞を求めない（§10.2）** ——
**英国においては、法定例外より広く、かつ条件が少ない。**

**⚠ 逆側**: s.29A(5) は**契約で例外を狭めることを禁じる**規定である。
**ACD は何も狭めていないので衝突しない**が、**この条が示しているのは「英国は例外を契約より優先させる」
という政策**であって、**我々の許諾が優越することの根拠ではない。**

### 7d. 人格権 —— 放棄には署名が要る。だが**同意には要らない**

> **s.87(1)** *"It is not an infringement of any of the rights conferred by this Chapter to do any
> act to which the person entitled to the right has **consented**."*
> **s.87(2)** *"Any of those rights may be **waived by instrument in writing signed by the person**
> giving up the right."*

**§12.1 を「waiver」として読むと s.87(2) の署名要件に当たる** ——リポジトリに置かれた file は
署名された instrument ではない。**しかし s.87(1) は「consent」を形式要件なしで認めている。**

**§12.2 が発動する根拠は s.94 である**（*"The rights conferred by Chapter IV (moral rights) are
**not assignable**."*・2026-11-01 に原典で確認）—— 英国の人格権は署名書面で放棄できるので
1.0〜1.3 の §12.2 の *"incapable of waiver"* には当たらず、当たるのは *"inalienable"* である（§5b の米国と同じ形。1.0〜1.3 の §12.2 の引き金の話で、1.4 の §12.2 は T101 で引き金を持たず全法域で働く）。

**§12.2 の不行使の約束は、この consent の形に写る。**
**米国（VARA）と同じ構図だが、英国のほうが着地が良い** ——**明文の consent 経路がある。**

**⚠ 確立しないこと**: §12.1 / §12.2 が英国法上 consent と評価されるかは**我々の読みであって
助言ではない**（register B1）。s.87(3) は waiver が *"subject to revocation"* とされうるとも定めており、
**撤回可能性の議論はここでは扱わない。**

---


**§2.8・§12.2・§2.5 と CDPA 87 条 3 項 4 項・90 条 4 項（2026-11-16 追記・portfolio-30・条文は `rounds/2026-11-16-cdpa-1988-s87-s90-legislation-gov-uk-snapshot.txt`・我々の読み）**:
(1) **§2.8（譲受人の拘束）は 90 条 4 項が裏づける（狭まる向き）**。*"A licence granted by a copyright owner is binding on every successor in title to his interest in the copyright,"* *"except a purchaser in good faith for valuable consideration and without notice (actual or constructive) of the licence"* —— 英国では許諾は承継人を法律で拘束し、外れるのは許諾を知らず、知りえなかった有償の善意の買主だけ。ACD は公開され、写しには通知（§16.1・§16.2 の識別子）が付いていることが多いので（§10.2 は受け手が外してよいとする）、「擬制された知（constructive notice）」の無い買主は考えにくいと読む（確かめていない）。§4 の許しが 90 条 4 項の licence に当たる限り、日本の 63 条の 2（§2b）と同じく、§2.8 は法が既にすることを述べる。
(2) **§12.2 は 87 条 4 項の下に在る（狭まる向き）**。*"(4)Nothing in this Chapter shall be construed as excluding the operation of the general law of contract or estoppel"* *"in relation to an informal waiver or other transaction in relation to any of the rights mentioned in subsection (1)."* —— 署名の無い放棄（§12.1 が 87 条 2 項に届かない場合）でも、人格権の取引には契約と禁反言の一般法が働くと法自身が書く。§12.2 の約束と同意は、まさにこの道。87 条 3 項 (a) は放棄が *"to works generally, and may relate to existing"* *"or future works"* に及びうるとし、包括的な形を法が予定している（§12.3 は ACD の約束を the Work に限るので、それより狭い）。**範囲の限り（2026-11-17 に直した・portfolio-30 自身の誤りの是正）**: 87 条は第 4 章（人格権）の条で、4 項の *"Nothing in this Chapter"* は人格権の取引についてだけ言える。§2.5（約因や方式の欠けを理由に Dedication を撤回できると主張しない約束と禁反言）の対象は主に経済的な権利なので、87 条 4 項は §2.5 の足場にならない。英国での §2.5 の足場は判例法の約束的禁反言だけで、制定法の裏づけは無い。その禁反言が請求の根拠にならないことは、控訴院の Harvey v Dunbar Assets（2017）第 62 段落が *"it cannot alone confer positive rights on the promisee"* *"(often expressed by saying that the doctrine operates as a shield and not as a sword)"* と述べる（`rounds/2026-11-17-harvey-v-dunbar-2017-ewca-civ-60-promissory-estoppel-snapshot.txt`・保証の事件で、一般論として引く・2026-11-17 に Find Case Law から取得）。§2.5 は Dedicator の主張を止める盾として書いてあるので、剣にならないことはその働きを削らない（portfolio-2f の読み）。逆側: 盾は Dedicator の主張を止めるだけで、撤回の効力そのものを消すとは限らない。

**2026-11-30 追記（擬制の notice の基準は「重大な過失」、立証責任は二段階 —— Ware v Lord Egmont・Pilcher v Rawlins。判例は別の AI（Muse）の PR 4637 が挙げ、72 が後の判決と写しで照らした・我々の読み）**: 上の (1) の「擬制された知の無い買主は考えにくい」という読みに、擬制の notice の古典的な基準と立証責任の配分を当てる。Ware v Lord Egmont (1854) 4 De G M & G 460（Lord Cranworth）は、現実の notice が無ければ、買主が notice を取得しえただけでなく取得すべきだったと言え、*"but for his gross negligence in the conduct of the business in question"* 取得していただろう場合に限って擬制の notice を認める —— *"not only that he might have acquired, but also that he ought to have acquired it, but for his gross negligence in the conduct of the business in question."*（Ware の判決録そのものは読んでいない。United States v. Detroit Timber & Lumber Co., 200 U.S. 321 (1906) が Wilson v. Wall と Sugden を経て引く形で、https://www.law.cornell.edu/supremecourt/text/200/321 で 2026-11-30 に読んだ。LII の写しには OCR の誤りがある）。問いは「慎重な注意で取得しえたか」でなく「取得しなかったことが重大な過失だったか」である。Muse の PR 4637 は、同じ定式の整理（Haji Abdul Gafur v Ahmedabad Municipal Corporation (1966)）として、買主が売主の権原について *"proper and usual inquiries"* を怠り合理的な説明が無ければ重大な過失に当たると書くが、我々はその判決を読んでいない（not read・Detroit Timber にその句は無い）。その読みなら、公開された Work の通知を見た買主には現実の notice があり、見なかった買主にも、通常の照会で通知に至ったと言えれば擬制の notice が生じうる —— (1) の読みを支える向きである。ただしこれは土地の権原の取引の定式で、ソフトウェアの著作権の買主にとっての「通常の照会」が何か（コードの検査か、リポジトリの LICENSE の確認か、譲渡人の表明への依拠か）についての著作権に固有の権威は見つかっていない。立証責任は Pilcher v Rawlins (1872) LR 7 Ch App 259 の二段階である（https://www.uniset.ca/other/cs3/LR7ChApp259.html で 2026-11-30 に読んだ・`QUESTIONS-FOR-COUNSEL-LAW.md` の問い 1 の法の側にも同じ片）。買主はまず、有償で買い、支払いの時に notice を持たなかったことを示す（James LJ p. 269: 買主は対価と notice の有無について *"may be interrogated and tested to any extent"*）。それが満たされた後は、衡平法上の原告が抗弁を反証しなければならない（Lord Hatherley LC p. 268: *"the Plaintiff in equity must disprove the plea before he can proceed any further with his suit"*）。**逆側**: 同じ判決の Mellish LJ（p. 272）は、買主が一度も見ていない証書の内容について notice を受けたものとする Master of the Rolls の規則を *"I am of opinion most clearly that it ought not to be so laid down."* と退けた。通知を見ていない買主に、通知が在るだけで擬制の notice を受けたものとされるかは、(1) の読みへの留保になる。Hatherley LC の説示も、Carter v Carter 型の事案（買主が権原を立てる唯一の証書の表面に信託が現れている場合）についての留保つきである。**確立していないこと**: Jones v Smith (1841) 1 Hare 43 の控訴の結論は読んでいない（not read）。s.90(4) という制定法の例外の訴訟で立証責任がどう配分されるかについての直接の権威は無く、法律家への問い（`QUESTIONS-FOR-COUNSEL.md` 問 1 (l) の第 4 の点）に残る。

**§12（人格権）と CDPA の人格権の章 —— ソフトウェアには表示と改変の権利が当たらず、残るのは偽の帰属の権利だけ（2026-11-20 追記・portfolio-30・オーナーの依頼で法令を分担して読んだ分・条文は `rounds/2026-11-20-cdpa-1988-s9-s78-s79-s81-s84-s94-legislation-gov-uk-snapshot.txt`・我々の読み）**:
(1) **表示と改変の権利はプログラムとコンピュータ生成物に当たらない（§12 の問いが法律の段階で大きく狭まる）**。79 条 2 項は表示の権利（77 条）について *"The right does not apply in relation to the following descriptions of work—"* *"(a) a computer program;"* … *"(c) any computer-generated work."*、81 条 2 項は改変に異議を述べる権利（80 条）について *"The right does not apply to a computer program or to any computer-generated work."* —— ソフトウェアの Work には、英国ではこの 2 つの人格権がもともと無く、§12.1 の放棄も §12.2 の約束も当たる先が無い。さらに 78 条 1 項は、表示の権利は *"unless the right has been asserted"* の限りで侵害されないとし、主張には署名ある書面などを要する（2 項）—— ACD はこれを主張しない。
(2) **残るのは偽の帰属の権利（84 条）で、プログラムの例外が無い**。84 条 1 項 *"(a)not to have a literary, dramatic, musical or artistic work falsely attributed to him as author, and"* —— プログラムは言語の著作物に当たるので、Dedicator は改変版を自分の作として出されることに、この権利で向かえる。2 項は偽の帰属の付いた写しを *"issues to the public"* する者、5 項は事業の過程でそれを持ち・扱う者を侵害者とする。
(3) **T122 の向きへの当たり方**: 英国のソフトウェアでは、人格権のうち実際に残るのは 84 条だけで、それは §11.3（偽の表示は Dedication の外）が守ろうとする利益と同じ —— (A)（§12.1 の放棄が 84 条にも及ぶ）なら、ソフトウェアについて英国で残る唯一の人格権を放棄させることになり、(B)（84 条は残す）なら §11.3 と揃う。1.4 は §12.5（*"Neither the waiver in Section 12.1 nor the covenant and the consent in Section 12.2 extend to conduct falling within Section 11.3"*・T122）で (B) を採った。加えて、87 条 2 項は放棄に署名ある書面を求めるので、署名の無い ACD の §12.1 は英国では放棄として働かず（87 条 4 項の契約・禁反言の道は残る・上の段）、(A) が実際に英国で手放させる力も弱い。
(4) **9 条 3 項と 178 条の範囲**: コンピュータ生成物の著作者は *"the person by whom the arrangements necessary for the creation of the work are undertaken"*（§7a の段と同じ）。ただし法の *computer-generated* は [178 条](https://www.legislation.gov.uk/ukpga/1988/48/section/178) が人間の著作者のいない場合として定義している。人が編集・選択していても含む ACD §1.8 の Machine-Generated Material の分類だけで、79 条・81 条の例外を適用してはならない。その例外が外すのは各々 77 条と 80 条の権利であって、人格権の章全体ではなく、[84 条](https://www.legislation.gov.uk/ukpga/1988/48/section/84) の偽の帰属の検討は残る。ACD §9 の存否を問わない設計は、法の定義の判定や §11.3・§12.5 の虚偽表示との境界を消さない。個々の素材の著作者性と、当該表示が法的に虚偽の帰属となるかは未検証である（2026-11-30・別の AI（ChatGPT・PR 5764 と PR 5765 の作者）が legislation.gov.uk の現行の 79・81・84・178 条を読んだと書くもので、我々の照合ではない。我々が持つ写しは `rounds/2026-11-20-cdpa-1988-s9-s78-s79-s81-s84-s94-legislation-gov-uk-snapshot.txt` の 9・78・79・81・84・94 条だけで、178 条の写しは rounds に無く、我々は読んでいない）。
(5) **第 4 章の他の権利も、条件を満たす対象では別に確認する（2026-11-30・別の AI（ChatGPT・PR 5765 の作者）が legislation.gov.uk の 85 条を読んだと書く追補。85 条の写しは rounds に無く、我々は読んでいない）**: [85 条](https://www.legislation.gov.uk/ukpga/1988/48/section/85/data.html) は、私的・家庭内の目的で写真の撮影又は映画の製作を委託した者について、成果物に著作権が存続するとき、公衆への発行・展示上映・伝達に関するプライバシーの権利を定め、同条 2 項は例外も置く（同 AI の要約）。AI 生成画像がこの条の写真・映画に当たり保護されるとは、ここでは判定しない。これは委託者の権利であり、著作者の権利を定義する ACD §1.2 の Moral Rights に当然に含めない。§11.4 はプライバシーの権利による許しを与えないとするので、§12 の検討だけでこの問いが解決したとも扱わない。
**確立していないこと**: 1.4 草案の §12 は「Moral Rights」を §1.2 で広く定めるので、英国のどの権利に当たるかは本文の語ではなく法が決める（上の読みは法の側の結論で、裁判所の確認は無い）。データや文書など、プログラムでない Work には 77 条・80 条が当たり、そこでは §12 の問いはそのまま残る。

**§7（データベース権）と §6（TDM）—— 英国のデータベース権は 1997 年の規則に在り、§7.2 と同じ線を法が引く（2026-11-20 追記・portfolio-30・オーナーの依頼で法令を分担して読んだ分・条文は `rounds/2026-11-19-uk-database-regulations-1997-cdpa-29a-snapshot.txt`・我々の読み）**:
(1) **置き場所**: 英国の独自データベース権は CDPA ではなく Copyright and Rights in Databases Regulations 1997 に在る —— 13 条 1 項 *"A property right ("database right") subsists, in accordance with this Part, in a database if there has been a substantial"* *"investment in obtaining, verifying or presenting the contents of the database."*、2 項は著作物であるか否かを問わない。オーナーが貼った外の AI のまとめは「CDPA がデータベース権を定める」と書いていたが、条文はこの規則（照合は 50 が 1 か所に記録する）。
(2) **§7.2 と規則の線が揃う（狭まる向き）**: 16 条 1 項は *"extracts or re-utilises all or a substantial part of the contents"* を侵害とし、2 項は *"the repeated and systematic extraction or re-utilisation of insubstantial"* *"parts of the contents of a database may amount to the extraction or re-utilisation of a substantial part of those contents."* —— §7.2 の *"the whole or any substantial part … repeatedly and systematically"* は、侵害となりうる行為をちょうど覆う。19 条 1 項は適法な利用者が実質的でない部分を *"for any purpose"* 抽出・再利用できるとし、2 項はそれを妨げる契約の条項を無効にする —— EU の DB 指令 8 条・15 条（`rounds/2026-11-16-eu-database-directive-snapshot.txt`）と同じ形。
(3) **§6 と CDPA 29A 条**: 29A 条 1 項の TDM の例外は *"for the sole purpose of research for a non-commercial purpose"* に限られ、*"(b) the copy is accompanied by a sufficient acknowledgement"* を求める（§7c の段と同じ）。5 項は、例外が許す複製を妨げる契約の条項を *"unenforceable"* とする。ACD の §6.1 は目的を問わず条件も付けずに計算の利用を許す（Dedicator 自身の Covered Rights と §8 の届く特許について・§2.7）ので、その範囲では英国の例外より広く、例外に頼る必要が無い（Work の中の他人の素材には例外が要る）。

**§5.2(a) と T124（回避の授権と放棄）—— 英国の技術的手段の条は、守る対象を「著作権者が許していない行為」に限る（2026-11-20 追記・portfolio-30・portfolio-50 と 2f の §1.269 の依頼・条文は `rounds/2026-11-19-cdpa-1988-s296-s296za-s296zf-snapshot.txt`・我々の読み）**: 296ZF 条 3 項 (a) は保護を *"the prevention or restriction of acts that are not authorised by the copyright owner"* *" of that work and are restricted by copyright"* と定め、1 項は技術的手段を *"other than a computer program"* の著作物に限る。プログラムの側は 296 条で、6 項は技術的手段を *"intended to prevent or restrict acts that are not authorised by the copyright owner of that computer program"* とし、1 項 (b) は手段を扱う者を *"knowing or having reason to believe that it will be used to make infringing copies"* の場合に限る。**読み（狭まる向き）**: ACD の §4 は著作権が制限する行為を全部許すので、許された行為を妨げる手段は、英国では著作物でもプログラムでも法律が守る「技術的手段」の保護に当たらない —— 2f が EU の指令 2001/29 6 条 3 項で示した読み（§1.269）と同じ形。ACD の下で作る写しは侵害の写しでないので、296 条の手段の取引の規制も働きにくい。T124 の授権と放棄は、この読みを本文の側から確かめる。**確立していないこと**: 手段が Work の許された行為と許されていない行為（例: 他人の素材と混ざった部分）の両方を妨げるときの扱い。

**§5.1 と §2.5 —— ACD は英国の捺印証書（deed）にならない（2026-11-20 追記・portfolio-30・条文は `rounds/2026-11-19-uk-lpmpa-1989-s1-deeds-snapshot.txt`・我々の読み）**: Law of Property (Miscellaneous Provisions) Act 1989 1 条 2 項は、文書が deed であるには *"it makes it clear on its face that it is intended to be a deed"* と *"it is validly executed as a deed"* の両方を求め、3 項は個人の有効な作成を *"(i)by him in the presence of a witness who attests the signature"*（または指図による署名と 2 人の証人）と *"(b)it is delivered as a deed"* に限る。ACD は自らを deed と名乗らず、証人の証明も交付も無い公開の文書なので、英国で deed として効くことはない。**読み**: 英国では、§5 の約束を約因の無い一方的な約束として強制する道（deed）は閉じている。§5 は、受け手の行為に対価が在ると読める場合の契約、§2.5 の禁反言（約束による禁反言は英国では抗弁としてだけ働く —— 控訴院 Harvey v Dunbar Assets [2017] EWCA Civ 60 の第 62 段落 *"it cannot alone confer positive rights on the promisee"* *"(often expressed by saying that the doctrine operates as a shield and not as a sword)"*・`rounds/2026-11-17-harvey-v-dunbar-2017-ewca-civ-60-promissory-estoppel-snapshot.txt`。2026-11-20 訂正: 先に「判例は未取得」と書いたが、30 自身が 11-17 にこの写しを置いていた・2f の指摘）、そして §3 の放棄・§4 の許諾の側で働く。**逆側（狭まる向きではない）**: §5 の約束を Dedicator に対して積極的に強制する（訴えて履行させる）道は、英国では弱い。**確立していないこと**: 公開の許諾の受け手の行為（複製・配布）が約因になるか（約因の判例は未取得）。

**§2.2 と §4.1 —— 英国の無償の許諾の撤回（2026-11-20 追記・portfolio-30・判決の写しは `rounds/2026-11-19-uk-fisher-v-brooker-2008-ewca-civ-287-gratuitous-licence-snapshot.txt`・我々の読み）**: 控訴院 Fisher v Brooker [2008] EWCA Civ 287 で Mummery LJ は、著作権の許諾は *"It can be implied from conduct."* *"It may be for a consideration or gratuitous, exclusive or non-exclusive, revocable or irrevocable, of limited duration"* と述べた（第 34 段落 (2)）。一部反対の David Richards J は、黙認から法が推定する無償の許諾について *"Such a presumed licence is prima facie revocable on reasonable notice."*（第 120 段落）と述べた。**有利な面**: 前者は、無償であることと撤回不能であることを並べて挙げ、両立を語の上で排除しない。後者は推定された許諾についての言明で、撤回不能と書いた明示の許諾についてではない。**不利な面**: 英国で無償の許諾を撤回不能にするものは、約因か deed（上の LP(MP)A 1989 の段で ACD は deed にならない）か禁反言で、禁反言は抗弁としてだけ働く（Harvey v Dunbar）。ACD の §2.2 の撤回不能は、英国では §2.5 の禁反言と、受け手の信頼に頼る。**判決の後半（2026-11-20 追記・`rounds/2026-11-19-uk-fisher-v-brooker-2008-paras-136-141-snapshot.txt`）**: 多数は Mummery LJ と Sir Paul Kennedy（第 141 段落 *"I agree with Lord Justice Mummery that this appeal should be allowed to the extent that he has indicated"*）。一部反対の David Richards J は第 136 段落で *"The licence is revocable unless the defendant has acted to his detriment such that revocation would be unconscionable."* と述べ、第 138 段落で *"nothing less than estoppel could terminate the right to revoke the implied licence."* とまとめた —— 黙示の無償の許諾について、撤回を止めるのは受け手の不利益に基づく禁反言だけ、という読み。ACD の §2.5 は、まさにその信頼と不利益を足場にする（狭まる向き: §2.5 の役が英国で明確になる。広がる向き: 不利益を被っていない受け手には、英国では撤回を止める足場が §2.5 からは出ない）。**上告審の結論（2026-11-20 追記・後の判決の要約で・`rounds/2026-11-19-uk-noel-redding-v-sony-2026-fisher-v-brooker-hl-snapshot.txt`）**: 上告審の本体は parliament.uk が 403、Find Case Law が 404 で取れない。高等法院 Noel Redding Estate v Sony [2026] EWHC 983 (Ch) は第 580 段落で、上告が認められ第 1 審の第 2・第 3 の宣言（共有と、黙示の許諾の撤回）が戻されたと記録し、第 581 段落で Lord Hope の文 *"But it would be a very strong thing, in the absence of a proprietary estoppel, to deny him the opportunity of"* *"exercising his right of property in his own share of the copyright."* を引く。**読み（不利な側に寄る）**: 上告審は控訴院の多数ではなく第 1 審と一部反対の側に立ち、黙認から推定された無償の許諾は撤回でき、撤回を止めるのは禁反言だけ、という結果になった。ACD への当たり方: 推定の許諾についての結論で、撤回不能を書いた明示の許諾（§2.2）についてではない。ただ英国で無償の許諾の撤回を止める足場が禁反言（§2.5）と信頼に在ることは、上告審の結論とも合う。**確立していないこと**: 上告審の本体の逐語（後の判決の引用を経た文だけを持つ）と、明示の無償の撤回不能の許諾についての英国の判例。

**§2.3（知らない受け手）と §4.1 —— 英国では侵害の要件が「著作権者の licence なしに」で、非独占の許諾は方式を要しない（2026-11-20 追記・portfolio-30・条文は `rounds/2026-11-19-cdpa-1988-s16-s92-licence-snapshot.txt`・我々の読み）**: 16 条 2 項 *"(2)Copyright in a work is infringed by a person who without the licence of the copyright owner does, or"* *"authorises another to do, any of the acts restricted by the copyright."* —— 侵害かどうかは、行為が著作権者の licence の内に在るかで決まり、条文は受け手が licence を知っていることも受諾したことも要件にしない。書面と署名を求めるのは 92 条 1 項の独占的許諾（*"a licence in writing signed by or on behalf of the copyright owner"*）だけで、非独占の許諾は口頭でも行為からでもよい（Fisher v Brooker 控訴院 34 段落 (2) *"It can be implied from conduct."*・上の段）。**有利な面（狭まる向き）**: 英国では §4.1 を bare licence（契約でない許し）と読めるので、ドイツや日本（§3・§2 の段）で立つ「受諾が無ければ契約が成立しない」という問いが、侵害の成否について立ちにくい —— 知らない受け手の行為も、著作権者が与えた licence の内なら侵害でない。**不利な面・確立していないこと**: bare licence は撤回できると読まれる（Fisher v Brooker の上告審の結論・上の段）ので、§2.3 の地位は英国で「撤回されるまで」になりうる —— 止めるのは §2.5 の禁反言と信頼で、知らない受け手は信頼していないので §2.5 からは足場が出ない（§2.3 と §2.5 の組み合わせの弱点）。受け手が知らないことを要件にしない読みは条文の語からの我々の読みで、判例を取っていない。
## 8. その他の法域

個別に扱っていない法域については、**§1 の構造がそのまま答え**になる。§15.4（1.4 の §15.2）が「無効な条項は最小限に改め、改められなければ
その法域に限り切り離す」と定めているので、**未知の法域があること自体は設計に織り込まれている**。

**スペイン —— 撤回権（derecho de retirada）は条文で言える所まで（2026-12-02 追記・Muse の PR 6565 から・条文は BOE 公式の統合本文 BOE-A-1996-8930（頁の表示は「Última actualización, publicada el 30/03/2022」）で、採掘が 2026-12-02 に 14 条の柱書き・6.º とその次の段・15 条 1 項と 2 項の逐語を確かめた・当て方は我々の読み）**: スペインは個別に扱っていなかった法域だが、TRLPI（知的財産法統合本文）14 条については条文で言える。14 条は柱書きで著作者の権利を *"derechos irrenunciables e inalienables"*（放棄できず、譲渡できない権利）とし、6º は *"Retirar la obra del comercio, por cambio de sus convicciones intelectuales o morales, previa indemnización de daños y perjuicios a los titulares de derechos de explotación."* —— 知的・道徳的信念の変化を理由に、利用権者への損害賠償を先に払って、著作物を流通から撤回できる。撤回の後に利用を再開するときは、従前の利用権者に原条件と合理的に類似の条件で優先的に提供しなければならない（14 条 6º の次の段）。**当たり方**（提出対象の 1.4 では人格権の放棄は §12.1、同意と不行使の約束は §12.2、撤回できない許諾は §2.2・§4.1。以下の 1.5 草案の条番号は、確定も適用もしていない草案のもの）: 1.5 草案 §2.6 の人格権の放棄は、14 条の柱書きの放棄不可に当たる。§2.4・§7.1 の取消不可の表示は、条文に沿って読めば 6º の撤回権を排除しない。§2.5(c) の不行使の約束が撤回権に及ぶかは条文は答えず、正面の学説は取っていない（未決）。**死後の行使についての本文の観察**: 死後の行使者を定める 15 条は、行使できる権利として 3.º・4.º（1 項）と、未公表の著作物についての 1.º（2 項）を挙げ、6.º の撤回権を挙げていない。撤回権が著作者の生存中に限られることと整合する読みは本文から可能だが、15 条の列挙の趣旨を論じる学説は取っていないので、相続人は撤回できないとまでは書かない。**確立していないこと**: (i) 公衆ライセンスの利用権者が不特定多数である場合に、撤回の意思表示の到達と事前の賠償がどう働くか。(ii) §2.5(c) の不行使の約束と 6º の撤回権の優劣。いずれも助言を得ていない。

---

**§ 9（外から届いた、未読の法源）と § 9a（その原典の読み）は、2026-11-16 に `ACD-1.0.jurisdictions-sources.md` へ移した**（本文は同じ・番号もそちらが持つ。ただしこの文書の §9・§9a は 2026-11-28 からオーストラリアの節に使っている —— 別物）。法域ごとの読みに一次の法源を足し続けると、この文書が 1,000 行の上限（Check 365）に届くため。
**ベルギー —— 未知の利用形態についての授与は無効で、条文はライセンスの授与を明示する（2026-12-02 追記・経済法典の現行統合本文を送る直前に逐語再確認）**: 経済法典（Code de droit économique）XI.167 条 1 項 6 段は *« Nonobstant toute disposition contraire, la cession des droits ou l'octroi d'une licence concernant des formes d'exploitation encore inconnues est nulle. »* と定める —— 反対のいかなる規定にもかかわらず、未知の利用形態についての権利譲渡**またはライセンスの授与**は無効である。文言がライセンスの授与を名指すため、§3（1.5 草案 §2.1）の献呈の形をとっても、実効的なフォールバックである §4（同 §2.2）のライセンス層についてはこの無効を回避できない（ドイツの §31a の「未知態様は残る」と同型の問題が、ベルギーでは無効の形で現れる）。**有利な面**: XI.167/1 条の比例報酬の留保は *« Lorsqu'un auteur a cédé ou donné sous licence ses droits exclusifs pour l'exploitation de ses oeuvres dans le cadre d'une convention d'exploitation, il conserve le droit de percevoir une rémunération appropriée et proportionnelle. »* と、独占権を exploitation 契約で授与した場合に限る文言であり、非独占の公衆ライセンスには文言上及ばない。**確立していないこと**: (i) 譲受人のいない純粋な放棄（surrender）そのものが 6 段の « cession … ou … licence » のいずれにも当たらないという読みは条文上あり得るが、これを正面から論じる学説は見つかっていない。(ii) 同項 4 段の明示決定（*« Pour chaque mode d'exploitation, la rémunération de l'auteur, l'étendue et la durée de la cession ou de la licence doivent être déterminées expressément. »*）と、royalty-free と明示すること（ゼロと定めること）の関係も未確認。雇用・発注契約の場合の例外（同条 3 項）は公衆ライセンスには無関係。



---

## 8a. カナダ

<!-- この節番号は、§8 と §9 のあいだに挿入した番号である。§10 以下は繰り上げていない（他の文書が `jurisdictions.md` §10 を指しているため）。オーストラリアの §9 と同じく、節の順序を動かさずに足している。 -->

**この節の出自（2026-11-30・72）**: 別の AI（Muse）の PR 4869 の案を、72 が 1.4 と 1.5 草案の本文に当てて直し、載せた。法の文で我々が写しに当てたのは 13 条 (3)(4)(7)・14 条 (1)・14.1 条 (2)〜(4) だけ（`rounds/2026-11-30-ca-copyright-act-13-14-14-1-snapshot.txt`・Justice Laws・Act current to 2026-11-12）。ほかの条（6・12・28.1・28.2・57・80〜82）の読み、実務家の記事（Cassels・Smart Biggar）、Scassa の講演、大学図書館のガイダンス、2011 年の投稿、2025・2026 年の予算の発表は Muse が読んだと書くもので、**我々は読んでいない**。

**私的複製の媒体・用途に関する追補（2026-12-01・AI〔ChatGPT〕）**: 下の 79〜81 条の区別は、別の AI が [Justice Laws の 79 条](https://laws-lois.justice.gc.ca/eng/acts/C-42/section-79.html)・[80 条](https://laws-lois.justice.gc.ca/eng/acts/C-42/section-80.html)・[81 条](https://laws-lois.justice.gc.ca/eng/acts/C-42/section-81.html)を直接照合して訂正した（Act current to 2026-11-12、last amended 2024-11-07）。上の出自は当時の記録であり、この照合を著者本人や弁護士の検討完了としない。

**問い** — カナダでは、著作権の放棄に法的な手続がなく、公の献呈が著作権を消滅させるかを扱った判例も見つからない。ACD の献呈と人格権の放棄・同意の条項は、カナダではどこまで効くか。あわせて、死後 25 年で自動に起きる復帰権、譲渡・許諾の方式と登録の優先順位、職務著作の帰属の三つの装置が、献呈と許諾にどう当たるか。

**本文の手当て** — 1.4 §3.1 は Covered Rights を各法域の法の許す限り放棄（surrender）し、§3.3 は放棄が許されず権利を手放す（waive）ことだけが許される法域で waive し、§4.4 は §4.1 の許諾を §3 の成否から独立させる。§12.1 は各法域の法の許す限り人格権を waive し、§12.2 は同意と不行使の誓約を置く。§15.2 は、ある条項が無効とされた場合にその条項を最小限に修正し、修正できなければその法域についてのみ切り離して残りを存続させる。カナダでは、献呈の有効性そのものが不確かであるため、§4.1 の許諾（§4.4 が §3 の成否から独立させる —— 受け皿ではなく並んで立つ）と §15.2 の分離可能性が、献呈の成否に左右されない実効の柱になる。人格権については、カナダは放棄を明文で認め方式も定めないので、§12.1 の放棄が最も素直に立つ法域である。復帰権と方式については、§4.1 の非独占の許諾が両方の装置の射程外であることが、主たる層を守る。職務著作については、使用者が著作権の第一所有者になり著作者は社員のままで人格権は社員に残る二分を、1.5 草案 10.4 は、寄与を作って出した人と、出すことを授権した人の二人をそれぞれ Dedicator にすることで受ける（CHANGES の 17）。1.4 §2.6 は *"the person making it becomes a Dedicator"* と言い、それが社員か、社員が使用者のために出したときの使用者かを語で決めない（§1.9 *"by or on behalf of the person"* —— §2 の段は使用者と読む）。社員が Dedicator になるのは、社員が持つ権利の限りでだけ（§1.4）。

### 原典

- *Copyright Act*, R.S.C. 1985, c. C-42, ss. 6, 12, 13, 14, 14.1, 14.2, 28.1, 28.2, 57, 80–82（官報テキスト、lois.justice.gc.ca）。13・14・14.1 条の引く部分は 2026-11-30 に 72 が写しを置いた（上の出自の段）。ほかの条は Muse の読み。
- Cassels, "A Message from Your Future: Reversion of Copyright in Canada"（2022-11-11 公開・2026-11-05 更新）。
- Smart Biggar, "The Copyright Ownership Boomerang: Automatic Reversionary Interests in Canada"（復帰権の2判決の整理。https://www.smartbiggar.ca/insights/publication/the-copyright-ownership-boomerang--automatic-reversionary-interests-in-canada、2026-11-30 に読んだ）。
- Teresa Scassa, "Table Scraps or a Full Course Meal? The Public Domain in Canadian Copyright Law", Meredith Lectures (2007)。
- カナダの大学図書館のガイダンス（Mount Royal 大学・Lethbridge 大学・Niagara College）—— CC0 を公有への献呈の有効な手段として扱う。
- 追及権の未制定と 2025・2026 予算での意向表明（Legal500・CARFAC・Hugh Stephens の整理）。

### 献呈

カナダ著作権法に、著作権の放棄の手続を定める条文はない。公の献呈が著作権を消滅させるかを正面から扱ったカナダの判例も、今回の検索では見つからなかった。Scassa は、カナダの公有は「残り物」（leftovers）で構成され、判例での公有への言及は稀で通り一遍のものに留まる、と述べる。すなわちカナダ法は、意図的な献呈による公有の形成を、判例・学説の面でほとんど扱っていない。実務の扱いは二層である。カナダの大学図書館のガイダンスは、CC0 を公有への献呈の有効な手段として扱う。CIPO には献呈への関与はなく、著作権の自発的な登録を扱うだけである。他方、2011 年の CivicAccess-discuss への Glen Newton の投稿（2011-01-13）では *"you cannot put a newly created work into the public domain in Canada … you can license it to that it is [sic], for almost all intents and purposes, in the public domain. But the copyright holder still holds the copyright."* と、献呈ではなく許諾で公有に近い状態を作るべきだという見方が示されている。原文の *"to that it is"* は *"so that it is"* の誤記と読めるが、引用は原文のままとし [sic] を付けた（http://civicaccess.416.s1.nabble.com/Open-Data-Motion-for-Montreal-td2901i20.html で 2026-11-30 に確認。PR 4331 は無断で *"so that it is"* に直していた）。**確立していないこと** — カナダで §3.1 の献呈が著作権の消滅として効くかは確立していない。実務のガイダンスは CC0 を有効としつつ、法理の面では献呈の効力は未確定である、という二層の状態である（§3、§4）。

### 復帰権

s. 14(1): 著作者が第一所有者である場合、生前の譲渡・権利の付与は、著作者の死後 25 年を超えては効かず、復帰権は著作者の死と同時に「いかなる反対の合意にもかかわらず」遺産の法定代理人に帰属し、復帰権の処分についての著作者の合意は無効である。米国の §203 と違い、通知も行使の手続も要らず自動で起きる。英国が起源だが英国では廃止され、現在はカナダ固有の制度である。**§4.1 は射程外**: Cassels は明言する — *"Reversion applies only to an assignment or exclusive licence. A non-exclusive licence or a bare permission to use is not subject to reversion."* ACD §4.1 は非独占の許諾なので、s. 14(1) の射程に入らない。s. 13(7) が独占的許諾の付与を「権利の付与」と明言していることの裏返しでもある。**§3.1 は譲渡と読まれれば掛かる**: §3.1 の surrender に譲受人がいないので譲渡そのものかは疑問だが、もしカナダの裁判所が §3.1 を譲渡と読めば、s. 14(1) により著作者の死後 25 年で著作権は遺産に戻り、「full term」の献呈は死後 25 年で切れる。著作権の存続期間は著作者の死後 70 年（2022-12-30 から）なので、戻る期間は死後 25 年から死後 70 年までの 45 年間になる。復帰の条件は、著作者が第一所有者であること（職務著作で使用者が第一所有者の場合は復帰しない）、対象が「work」であること（録音物・実演は対象外）、集合著作物でないこと、遺言による譲渡でないことである。**確立していないこと** — §3.1 を譲渡と読むかは確立していない。1.4 §2.8（1.5 草案 §7.2(a)）が承継人・相続人を拘束する旨を書いても、s. 14(1) は復帰権の処分についての合意を無効とするので、遺産の復帰権そのものは縛れない。§5.1 の不行使の約束が、復帰で権利を取り戻した遺産を縛るかも確立していない。復帰権を論じた判決は、Smart Biggar の記事によれば 2 件しかない。*Kelley Estate v. Roy* (2002 FCT 950) が s. 14(1) の譲渡への適用と契約による回避の不可を、*Drouin (Estate of Côté-Drouin) c. Seed* (2019 QCCS 848) が s. 14(2) の集合著作物の例外の適用を、それぞれ確認したに留まり、解釈は与えていない（§2、§3）。判決本文は未読で、記事は https://www.smartbiggar.ca/insights/publication/the-copyright-ownership-boomerang--automatic-reversionary-interests-in-canada で 2026-11-30 に読んだ。*Kelley* の判決本文は CanLII（https://www.canlii.org/en/ca/fct/doc/2002/2002fct950/2002fct950.html）にある。

### 方式と登録

s. 13(4): 譲渡も権利の付与も、所有者（またはその正当に授権された代理人）が署名した書面でなければ有効にならない。ただし s. 13(7) が独占的許諾の付与を「権利の付与」に明言していることの裏返しで、非独占の許諾は「権利の付与」ではなく単なる使用の許可と読まれ、書面も署名も要らない（実務家の整理）。したがって ACD §4.1 の許諾は、カナダでは署名のない通知だけでも有効に働く。米国の §205(e)（非独占の許諾の優先にも署名のある書面を要する）とは違う点である。**§3.1 は譲渡と読まれれば署名が要る**: §3.1 の surrender が assignment と読まれれば、s. 13(4) により署名のない適用では譲渡として無効になる。署名のある適用通知（`ADOPTING.md` が案内する任意の手順）は、この場合の s. 13(4) の要件を満たしうるほか、s. 57(1) の登録の証拠にもなる。s. 57(1): 登録官は、譲渡または「権利を付与する許諾」について、証拠と手数料が提出されれば登録する。s. 57(3): 登録されていない先の譲渡・許諾は、有償で現実の通知なく権利を取得した後の譲受人・被許諾者に対しては無効になる。ただしこの条も「権利を付与する許諾」に限られるので、非独占の許諾である §4.1 には当たらない。**公開の通知が「現実の通知」になる**: s. 57(3) の後の譲受人が「現実の通知なく」取得した場合にだけ先の譲渡が無効になるので、Work とともに公開された §16.2 の識別子・通知は、後の譲受人に対する現実の通知として働きうる。§3.1 を譲渡と読んだ場合でも、公開の通知がある限り、後の譲受人は「通知なく」取得したとは言いにくくなる。**確立していないこと** — §3.1 を譲渡と読むかは確立していない。s. 57(3) の「現実の通知」に公開の通知が当たるかは推論で、判例の確認がない。非独占の許諾に書面を要しない旨は実務家の整理によるもので、判例の逐語は取っていない（§3、§4）。

### 人格権

s. 14.1(2): *"Moral rights may not be assigned but may be waived in whole or in part."* — 人格権は譲渡できないが、全部または一部を放棄できる。ドイツ・フランス・日本と違い、カナダは放棄を明文で認める。ACD §12.1 の放棄は、カナダでは法定の経路にそのまま乗る。**書面の要件がない**: s. 14.1(2) は放棄の方式を定めない。英国の CDPA 87 条 (2)・米国の VARA §106A(e)(1) と違い、カナダの放棄には署名も書面も要らない。実務家の整理は *"No form is prescribed for a waiver, but an unwritten one is hard to prove."* と述べる。ACD §12.1 の放棄は、通知の形でも方式の要件では落ちない。s. 14.1(3): 著作権の譲渡だけでは、それだけでは人格権の放棄にならない。したがって §3.1 の surrender だけでは人格権は放棄されず、§12.1 の明示の放棄が要る、という ACD の二層の設計は、カナダ法の区別と正面から合う。s. 14.1(4): 著作権の所有者または被許諾者に有利になされた人格権の放棄は、その所有者・被許諾者が使用を認めた者も援用できる。ACD の §12.1 の放棄は受益者を名指さないが、§12.2 の不行使の約束と同意は *"against You or against any person who receives the Work from You"* と You と受け手に向くので、各 You がそれを援用でき、サブライセンスの連鎖とも合う。s. 28.1: 著作者の人格権に反する行為・不作為は、著作者の同意がない限り人格権の侵害になる。ACD §12.2 の同意は、放棄の有効性とは別に、侵害の成否そのものを消す同意として直接働く。s. 28.2(1): 完全性の権利が侵害されるのは、著作者の名誉・声望を害して、著作物が歪曲・毀損・改変されるか、製品・サービス・cause・機関と関連して使われる場合に限る。s. 28.2(2): 絵画・彫刻・版画では、歪曲・毀損・改変があれば害があったものとみなされる。すなわちソフトウェアでは、著作者が名誉・声望への害を示さなければならず、ハードルが高い。**最初の公表の分類は、ACD の定義との関係を分ける**: カナダの [s. 14.1(1)](https://laws-lois.justice.gc.ca/eng/acts/C-42/section-14.1.html) は完全性・帰属・匿名の人格権を定め、[s. 3(1)](https://laws-lois.justice.gc.ca/eng/acts/C-42/section-3.html) は未公表の作品を公表する排他的権利を copyright に含める（2026-12-01（JST）・別の AI（PR 5881 の作者）が Justice Laws の本文を読んだと書くもので、我々の照合ではない。写しは rounds に無い）。しかし ACD-1.4 §1.2 は最初の公表の支配を Moral Rights の列に置き、§1.5 は Moral Rights を Covered Rights から外す。経済権だから §3.1・§4.1 が既に運び、効果の欠落が無いとは確定できない。§1.2 を人格的な公表の権利に限って読むなら Covered Rights として §3〜§5 が扱うが、列挙を広く読むなら §12 の放棄・約束・同意が扱う。どの分類・足場が働くかは法律家への問い 1・3 に残し、異なる足場が同じ効力を与えるとは判定しない。**逆側**: 献呈した Work は普通公表済みで、§12.1 が法の許す限り放棄するので、どちらの足場でも結果はほぼ同じという読みが残る（1.4 逐条 §1.2・SECOND §14.41）。1.5 草案の §1.5・§1.6 の分類にも同じ問いが残る（UNIQUE §19.1）。**確立していないこと** — 不特定多数に有利な放棄が s. 14.1(4) の「被許諾者に有利な放棄」に当たるかは確立していない。1.4 §12.4（1.5 草案 §7.2(c)）が死後の行使者を「法が許す限り」拘束するが、承継人が当事者でない約束にどこまで拘束されるかも確立していない（§12）。

### 職務著作

s. 13(3): 雇用契約・徒弟契約の下で職務上作られた著作物の著作権の第一所有者は使用者になる（別段の合意がない限り）。英国の CDPA 11 条 (2) と同じ型で、日本（使用者が著作者になる）・ドイツ（使用者は財産的権能の行使のみ）・韓国（法人等が著作者になる）とは違う。カナダでは使用者が著作権を原始取得するが、著作者は社員のままで、人格権は社員に残る（s. 14.1 の著作者は社員）。したがって使用者が社員の書いたコードに ACD を適用しても、社員の人格権は放棄されない。§12.1 は Dedicator が Work の人格権を放棄する文で、Dedicator は自分の持つ権利しか放棄できない（1.4 §2.7 *"This Dedication reaches only rights the Dedicator holds"*）ので、使用者を Dedicator とする限り社員の人格権に届かない。ただしソフトウェアでは、s. 28.2(1) の名誉・声望への害の要件があり、社員の人格権の実務上の射程は狭い。1.4 §2.6 と 1.5 草案 10.4 の当たり方: 1.4 §2.6 の「寄与を出した人」が社員か使用者かは語で決まらず（上の「本文の手当て」）、社員は持つ権利の限りでだけ Dedicator になる。1.5 草案 10.4 は出すことを授権した人も Dedicator にするので、社員が使用者の授権で出せば二人ともなり、カナダの二分を覆える。ただし使用者が社員の関与なしに出した場合、どちらの版でも社員は Dedicator にならず、社員の人格権は残る。**確立していないこと** — 使用者が社員の関与なしに提出した場合に社員の人格権が残ることは条文で言えるが、その人格権を社員が別途放棄・同意する手続を ACD の適用がどう用意するかは、条文が答えない（§2、§12）。委託・業務委託は別で、contract for services の場合は作成者が著作権を保持し、委託者は書面の合意がなければ第一所有者にならない。会社が委託先の書いたコードに ACD を適用しても、譲渡がなければ会社は権利を持たず、献呈は空になる。1.4 §2.7 が「Dedicator 以外の者の権利に及ばない」と書くので本文は守られるが、適用者の誤解の余地は残る。

### 私的複製・追及権・王室著作権・存続期間

s. 80(1): 録音物に収められた音楽著作物・その実演・それらを収めた録音物の全部又は実質的部分を、**複製者本人の私的使用のため、音声記録媒体へ複製する行為**を、(2) の制限に従い非侵害とする。s. 79 は、消費者が通常その目的に使う種類の媒体（規則で除外される種類を除く）である「音声記録媒体」と、音が一度も固定されていない媒体などの「ブランクの音声記録媒体」を分ける。**s. 80(1) の媒体は前者であり、後者だけに限られない。** (2) は販売・貸出、業としてのその展示・申出、商業目的の有無を問わない頒布、電気通信による公衆伝達、公の演奏を行い又は行わせることを目的とする複製を除く。これに対し、s. 81(1): 適格な著作者・実演家・製作者に、ブランクの音声記録媒体の製造者・輸入者からの報酬を受ける権利を与える。s. 81(2): その報酬の権利に s. 13(4)〜(7) を準用する。放棄の規定はない。§3.2 の報酬・課金の放棄は、この法定の報酬請求権の分だけ効かない可能性がある。ただし対象は音楽に限られ、ソフトウェアには当たらない。また報酬の負担は製造者・輸入者で、徴収は指定された徴収団体を通じて行われ、You に対する義務にはならない。**追及権は存在しない**: カナダに追及権はない。2025 年予算（2025-11-04 発表）で、政府は著作権法を改正して追及権を創設する意向を表明したが、立法は実現しなかった。2026 年予算（2026-11-05 発表）でも同じ意向が繰り返され、2027 年春の経済報告で協議の手続を発表するとされた。すなわち現時点では、§3.1 の放棄が追及権に当たる場面はカナダにはない。**王室著作権（s. 12）**: 国王・政府部門が自ら、又はその指示・管理の下で、著作物を**作成する経路と公表する経路**を置く（著作者との合意に従う）。政府の職員が職務で作った著作物は作成の経路の例で、個人が Dedicator になるのではなく国王が第一所有者になる —— ただし s. 12 は職務上の作成だけで帰属を決める規定ではない。[Keatley Surveying v. Teranet, 2019 SCC 43](https://decisions.scc-csc.ca/scc-csc/scc-csc/en/17918/1/document.do) は、作成又は公表への十分な指示・管理を問い、民間の測量者が作成した図面についてオンタリオの公表過程への管理の下で王室著作権が成立したとする（別の AI（ChatGPT）が最高裁の公式要旨を読んだと書くもので、判決 PDF は 403・写しは rounds/ に無く、我々は未読）。s. 12 の帰属が成立する場合の期間は、最初の公表の年の残りとその後 50 年間。**存続期間は著作者の死後 70 年**: 2022-12-30 から、著作権は原則として著作者の死後 70 年まで存続する（s. 6）。延長は遡及しない。1.4 §3.1 の献呈は、法の認める限りでの献呈であり、死後 70 年の保護期間の延長も正面から受ける。**確立していないこと** — 追及権が創設されれば §3.1 の放棄の射程が変わるが、創設されるかも、その内容も確立していない。2027 年春の経済報告での協議の発表を待つ（§3）。

---

## 9. オーストラリア

<!-- この節番号は、2026-11-16 に §9／§9a の出典が `ACD-1.0.jurisdictions-sources.md` へ移されたときに空いた番号を再利用している。§10 以下は繰り上げていない（他の文書が `jurisdictions.md` §10 を指しているため）。 -->

**問い** — オーストラリアでは、著作権の放棄（献呈）に法的な手続がなく、位置付けはコモンロー上も不確かである。さらに人格権は放棄できないうえ、2026 年の連邦裁判所の判断で包括的な事前の放棄（waiver）は無効とされた。ACD の献呈と人格権の放棄・同意の条項は、オーストラリアではどこまで効くか。

**本文の手当て** — 1.4 §3.1 は Covered Rights を *"to the fullest extent permitted by the law of each jurisdiction"* 放棄（surrender）し、§3.3 は放棄が認められず権利を手放せるだけの法域で権利を手放す（waive）。§4.1 の許諾は §4.4 のとおり *"granted independently of Section 3, and not as a fallback for it"* で、§3 が効く法域でも効かない法域でも並んで立つ（2026-11-28 に 72 が 1.4 の本文に当てて直した）。§12.1 は各法域の法の許す限り人格権を放棄し、§12.2 は同意と不行使の誓約を置く。§15.2 は、ある条項が無効とされた場合に最小限に修正し、修正できなければその法域についてのみ切り離すと規定する。オーストラリアでも、§4.1 の許諾と §15.2 の分離可能性を §3 の献呈と別に評価する設計である。ただし、献呈から独立して書かれていることは、それらの成立・有効性が確認されたことを意味せず、献呈の成否にかかわらず許諾が必ず残るという結論にはならない。人格権については、§12.1 の放棄が効かない見込みが強く、§12.2 の同意も特定の行為に向けたものでなければならず、包括的な事前同意は効かないため、§12.2 の誓約（不行使の約束）の方が実効の柱になる。

### 9a. 原典

- *Copyright Act 1968* (Cth), Compilation No. 65（2026 年 4 月 2 日施行）、Authorised Version C2026C00138。以下の引用は `rounds/2026-11-28-au-copyright-act-1968-s33-s40-s195am-s195an-s195awa-s195ax-s196-s197-snapshot.txt` に写しを置いた（同ファイルの冒頭の注意書きを参照）。
- Greenleaf & Li, "China's Copyright Public Domain: A Comparison with Australia" (2017) 27(3) *Australian Intellectual Property Journal* 147（2.6 節「Public domain dedications」）。
- *McCallum v Projector Films Pty Ltd* [2026] FCA 173（連邦裁判所、Shariff J、責任判断）——**判決本文は未読**。以下の要旨は、Johnson Winter Slattery、Piper Alderman、Clayton Utz の各法律事務所の解説と、*Journal of Intellectual Property Law & Practice* (2026) 21(8) 522 の要旨で確認した。判決本文の取得と照合は残課題である。別の AI（Muse）の PR 4452 は、2026-11-29 に連邦裁判所の判決の頁（https://www.judgments.fedcourt.gov.au/judgments/Judgments/fca/single/2026/2026fca0173）で全 981 段落を読み、包括的な放棄を無効とした段を [689]–[690]、特定の同意・禁反言・s 195AW(2) の全行為への同意を未判断とした段を [593]・[690] と書いたが、同じ日に同じ頁は 7f と 72 の取得で 403 で、写しは rounds/ に無く、我々は再現していない（段落の番号は Muse の記述のまま・2026-11-29 に 72 が PR 4452 を閉じて載せた）。

### 9b. 献呈

オーストラリアには、著作権の放棄（relinquishment）のための法令上の手続がない。Greenleaf & Li は「There is no statutory procedure for the relinquishing of copyright in Australia, where the position is uncertain at common law, and further complicated by moral rights provisions.」と述べている（同論文 2.6 節）。著作権は s 196(1) で譲渡可能な財産権とされ、譲渡は s 196(3) で署名のある書面を要する。将来の著作権の譲渡も s 197(1) で署名のある合意を要する。譲渡が書面を要するのに対し、放棄の方式や効力について法は沈黙しており、コモンロー上も確立していない。**確立していないこと** — オーストラリア法のもとで §3.1 の献呈が著作権の消滅として効くかは確立していない（§3、§4、§16）。§4.1 の許諾は §3 の成否と独立に与えられる（§4.4・発動の条件を持たない）。その許諾が献呈者の後継者（successor in title）を拘束するかは s 196(4) が「著作権の所有者が付与したライセンス」を前提とする。§3 が効かず献呈者が所有者のまま残る場合は、その前提に当たると読めるが、未検証である。§3 が効いて権利が残らない場合は、後継者に移る権利が無い。どちらも確立していない（§2.8、§3、§4）（2026-11-28 に 72 が 1.4 の本文に当てて直した。PR 4314 は §4.1 を「献呈が効かない場合に発動するフォールバック」と書いていた）。Creative Commons Australia は、CC0 がオーストラリアで有効である可能性が高いと考えているが、確定的な司法判断はないと Greenleaf & Li は記している（同論文 2.6 節）。ACD の場合も同じく、献呈の有効性を断定できない。出典は `rounds/2026-11-28-au-copyright-act-1968-s33-s40-s195am-s195an-s195awa-s195ax-s196-s197-snapshot.txt`。

### 9c. 人格権

オーストラリアの人格権（Part IX）は、帰属権、虚偽帰属に対する権利、同一性保持権の三つである（Greenleaf & Li、同論文 2.6 節、脚注 84）。人格権は譲渡できない——s 195AN(3) は人格権が「譲渡、遺言、又は法律の作用による承継によって移転しない」と定める。放棄の規定はなく、侵害に対する同意だけが認められる（同論文の脚注 84 は当時の番号で s 195AW を引く。現行の Compilation No. 65 では s 195AWA に当たる）。同意は s 195AWA(2) で書面を要し、s 195AWA(3) は「特定の行為又は不作為」又は「特定の種類の行為又は不作為」と「特定の著作物」を特定しなければ効力を生じないと定める。包括的な事前同意は効かない。*McCallum* [2026] FCA 173 は、9a の解説によれば、包括的な人格権の放棄を直接に判断した初めてのオーストラリアの判決である（判決本文は未読なので、以下は解説の要旨）。Shariff J は、契約条項 6.2（「The Director waives all moral or other similar rights in respect of the Documentary or the Development Materials that the Director may be entitled to under the laws of any jurisdiction throughout the world in perpetuity.」）は有効な同意に当たらないとした。Part IX の文言・文脈・目的は、包括的な放棄を支持しない。同意は、特定の行為に向けられ、情報を得たうえでのものでなければならない（この言い回しが判決の語か解説の語かは確かめていない）。この問いは `QUESTIONS-FOR-COUNSEL.md` 質問 3(e)「Consent as well as a covenant」でも立てられている。**確立していないこと** — オーストラリアで §12.1 の放棄が効くかは、*McCallum* により否定的な見込みが強いが、控訴審の判断はまだなく、確立していない（§12）。§12.2 の同意が s 195AWA(3) の「特定の行為」の要件を満たすかも確立していない（§12）。ライセンス本文の同意は、特定の行為を指定していないため、s 195AWA(3) の要件を満たさない見込みである。したがってオーストラリアでは、§12.2 の誓約（献呈者が人格権の侵害を主張しないという約束）が、放棄や同意よりも実効の柱になる。ただし誓約自体が人格権の侵害の主張をどこまで封じるかは、*McCallum* の射程外であり確立していない（§12）。出典は `rounds/2026-11-28-au-copyright-act-1968-s33-s40-s195am-s195an-s195awa-s195ax-s196-s197-snapshot.txt`。

### 9d. テキスト・データ・マイニング

オーストラリアには、テキスト・データ・マイニング（TDM）のための一般的な例外がない。フェア・ディーリングは列挙された目的に限られる（研究・学習のための s 40、批評・評論のための s 41、パロディ・風刺のための s 41A、報道のための s 42 等）。米国のような一般的なフェアユースもない。TDM の例外の導入をめぐる政府・委員会の動き（2025〜2026 年）は別の AI の PR 4314 に書かれていたが、写しも一次資料も取っていないので、ここでは書かない（未確認）（2026-11-28 に 72 が 1.4 の本文に当てて直した）。別の AI の PR 4452 は司法長官の 2025-10-26 の発表の頁を 2026-11-29 に読んだと書くが、72 が同じ日に同じ頁を 1 回試すとタイムアウトで、写しは無い（未確認のまま）。**確立していないこと** — オーストラリアで、学習用データの複製が s 40 の研究・学習のフェア・ディーリングに当たるかは確立していない（§6）。s 40 は目的と性格、著作物の性質、合理的な期間内に通常の商業価格で入手できるか、潜在的な市場への影響、複製部分の量と実質性を考慮する（s 40(2)）。学習のための大量複製がこの枠に収まるかは、未検証である（§6）。出典は `rounds/2026-11-28-au-copyright-act-1968-s33-s40-s195am-s195an-s195awa-s195ax-s196-s197-snapshot.txt`。

### 9e. データベース権

オーストラリアには、EU のような独自の（sui generis）データベース権がない。オーストラリア著作権協議会（Australian Copyright Council）のファクトシート G066v14（2023 年 4 月）は、「No specific law exists in Australia protecting databases. Databases may only be protected if they fall under general copyright law.」と述べる。（*IceTV v Nine Network* [2009] HCA 14 を引く提案もあったが、判決は読んでいない（未読）ので、その読みは書かない（2026-11-28 に 72 が 1.4 の本文に当てて直した）。別の AI の PR 4452 は高等裁判所の公式 PDF から共同判決の [135]・[139] を引いたが、2026-11-29 にその PDF は 7e と 72 の取得でタイムアウト、AustLII は 403、11-30 も同じ PDF はタイムアウトで、別の配信先（eresources.hcourt.gov.au の downloadPdf）は判決の一覧の頁へ 301 で、我々は再現していない（未読のまま）。）したがって、データベース権を定める ACD の条項は、オーストラリアでは権利そのものが存在しないため、著作権の側面でのみ意味を持つ。

## 10. この文書の限界（先に自分から述べる）

1. **弁護士の確認を経ていない。** 本書は条文と公開された一般的理解の対応づけであり、
   法的助言ではない。
2. **各法域の記述は「問いの所在」であって結論ではない。** 「確立していないこと」の節を
   各所に置いてあるのはそのためである。
3. **法は動く。** 本書は 2026-08-27 に、DSM 指令 4 条 3 項のほかは条文番号を挙げない方針で書き始めた。
   その後、原典で読んだ条文を番号と逐語で引くようになった（2026-09-19 以降の 2a・6a・7a、2026-11-16 の
   各法域の段）。逐語は `rounds/` の写しに置き、写しの見出しに取得の日と方法（多くは WebFetch の片で、
   byte の写しではない）を書いてある。番号を挙げた分だけ正確さの保証が要るので、引く前に写しで確かめる。
4. **訂正を歓迎する。** とくに §12（人格権）と §2.9（1.0 の non-executory の言い切り・1.4 で外した・E5・E30）は、指摘を最も得たい面である。

> **English (closing, if the thread turns to jurisdictions):**
>
> I have written down where I think the questions are, jurisdiction by jurisdiction, and
> which clause is meant to answer each one. I have deliberately not written down what I think
> the law is, because I have not had counsel look at this and I would rather be shown to have
> mapped the questions than to have guessed the answers.

---

**Lost?** [`QUESTION-INDEX.md`](QUESTION-INDEX.md) indexes every worked entry in this directory by
the question it answers. [`AS-OF.md`](AS-OF.md) lists which claims about the outside world were
verified when. [`ACD-1.0.against.md`](ACD-1.0.against.md) is the case against approving this.
