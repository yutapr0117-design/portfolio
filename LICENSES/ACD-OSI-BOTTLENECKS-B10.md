---
file: LICENSES/ACD-OSI-BOTTLENECKS-B10.md
audience: 次のセッションの実装者（一次読者）/ OSI license-review participants / 監査人
last-updated: 2026-12-28
reachable-via: ACD-OSI-BOTTLENECKS-EXTERNAL.md
canonical-ref: LICENSES/ACD-OSI-BOTTLENECKS.md (索引・分類・集計はあちらが canonical) / LICENSES/ACD-OSI-BOTTLENECKS-EXTERNAL.md (切り出し元・他の外部依存の項目) / LICENSES/ACD-1.0.gap-measurements.md
---

# OSI Approval Bottleneck Register —— B10（gap が本当に残っているか）

`ACD-OSI-BOTTLENECKS-EXTERNAL.md` が 821 行で advisory（800）を越え、B10 がそのうち 284 行を占め、いま最も足している節だったので、
2026-11-15 に B10 を丸ごとこの file へ移した（30 の提案・9b が移した）。本文は移す前と 1 字も変えていない。B10 の追記はここへ書く。

## B10 —— gap が本当に残っているか（最重要・OSI 判断依存）

**2026-09-10 の測定（第 1 の枝は確かめられる）**: **承認済み 149 件の本文をすべて取得して数えた**
（SPDX 3.28.0・取得失敗 0）——`machine learning` **0 件** / `text and data mining` **0 件** /
`machine-generated` **0 件** / `train` 系 **1 件**（`Frameworx-1.0`・無関係な用法）/
`model` **16 件**（実見したものは *"product model"* / *"Blue Oak **Model** License"* /
*"open source **model**"* で、**機械学習のモデルではない**）。

**これが establish すること**: **どの承認済みライセンスも、これらの主題を明示的には扱っていない。**
**establish しないこと**: **機械学習が許諾されていないこと** ——permissive ライセンスは
「すべての利用」を許すことで暗黙に許している。**我々が擁護できる主張は「明示の有無」と
「沈黙が未解決に残すもの」（留保機構・モデルと出力に及ぶ特許・そもそも著作権が生じるか）であり、
それは §6.5 が述べる理由（沈黙は許否を推測に委ねる）を、この 3 つに当てたものである。**

**第 2・第 3 の枝も同日に測った**: **92 / 149 が特許に言及する**が、`output` を含む 30 件のうち
**主要 10 件では `output` が `patent` の 250 字以内に一度も現れない**（GPL 系の output の文 —— GPL-3.0 §2 の *"The output from running a covered work is covered by this License only if the output, given its content, constitutes a covered work."*、GPL-2.0 §0 の
*"the output from the Program is covered only if its contents constitute a work based on the Program"* —— は、出力の内容が対象著作物となる場合を定める文で、**出力一般への独立の特許許諾を示すものではない**。ただし GPL-3.0 の特許範囲を否定する根拠にもならず、§11 の contributor version / essential patent claims を別に適用する（[原文](https://opensource.org/license/gpl-3.0)）。2026-11-30 訂正: 前の文はこの 2 つを混ぜた句を逐語のように引いていた）。**`subsist` は 149 件中 0 件** ——
**権利が「生じているか」という語彙を使う承認済みライセンスは 1 つも無い。**
**establish しないこと**: 解釈上 output に及ばないこと。**測れるのは語の不在であって、効果は裁判所が決める。**

**残る枝は依然として OSI の判断である** ——**gap が在ることと、その gap が新しいライセンスを
承認するに足ることは別**であり、後者は測れない。

**gap を担う条項は 3 つに絞られる**（B3 の測定より）——
**§6**（ML / TDM の明示的許諾と Reservation の否認）/ **§8.4**（特許がモデル・出力に及ぶ）/
**§9**（機械生成物に権利が存するか否かと無関係に許諾が成立する）。

> **⚠ 2026-12-25 の印（この下の「3 つ」は 2026-09 の書き方で、いまの主張ではない）**: 2026-11-03 と 11-04 の当て直し（この節の下の表と G1 の結論）で、§6.1・§6.4・§9 は効果の差を立証できない側へ移した。提出の材料（`ACD-1.0.submission.md` §B.0 の 4）は、差を **§8.4（モデルと出力に及ぶ特許の許諾）・§10.1（作品について条件なし）・§8.2（終了なし）の組合せ 1 つ**に絞り、§6・§7・§9 を独自性の根拠にしないと書く。「この 3 つを削ると基準 7 を満たさなくなる」も、§6 と §9 については成り立たない。

**この 3 つが 3 つである理由は、歴史である**（2026-09-16 追記・`comparison.md` §1.3）——
**既存の無条件系は「AI について寛容」なのではなく「AI について沈黙している」。** AI が利用形態でなかった時代に書かれたので、沈黙に費用が無かった。**変わったのは、3 つの問い（利用形態 / 生成物 / 権利の存否）が帰結を持つようになったこと**で、§6 / §8.4 / §9 はその 3 つに 1 つずつ対応している。
**⚠ そして最強の反論も同じ枠から出る** —— *「全部渡す」許諾は既に 3 つとも覆っているのだから、明示は長さだけを足す*。**これは #84 と B3 の合わせ技で、この枠はそれを打ち negate しない。****争点を「どれだけ許すか」から「その許諾が、行動する側に読めるか」へ移すだけである**（§6.5）。
**読めることに価値を認めない審査者に対しては、3 軸は冗長へ畳まれる。それが、この議論が実際に負ける形である。**

**この 3 つを削ると、ACD-1.0 は 0BSD / Unlicense に収束する** ——**そして承認基準 7（*"The license must fill a gap that currently existing licenses do not fill"*・`review-rules.md` §1.70）を満たさなくなる。**
*（2026-09-15 訂正: ここは長く、**どの文書にも存在しない節番号**を「の失敗」として引いていた。意図は復元できないので、番号ではなく**何が失敗するのか**を書いた。Check 471 (e) が検出。**訂正の注記に、訂正した当の記法を書き写さないこと** ——本日 3 度目の自己マッチである。）*
**逆にこの 3 つ以外はすべて削減候補である。**

**判断が OSI 側にある部分**: 「この 3 つは既存の承認済みライセンスで代替できないか」。
**現時点で我々が示せるのは、6 本（MIT / MIT-0 / 0BSD / Apache-2.0 / CC0 / Unlicense）の
どれもこの 3 つを同時には持たない、という事実まで**である。

### 2026-11-03 再検証 —— 語句ではなく法的作用で当て直した。**新規欠陥なし**

オーナーが渡した外部 AI の見解（指示ではない）を受けて、3 人の判断で、25 が**ドシエを読まずに** 1.4 草案の条文を承認済みの最近傍 10 本（0BSD / MIT / UPL / BSD-2-Clause-Patent / BlueOak / CERN-OHL-P / Apache-2.0 / EUPL / Unlicense / WordNet）の原文へ当て、bb がドシエ側の既存の反論と回答を棚卸しして突き合わせた。

| 条 | 最近傍に対する**作用** |
|---|---|
| §6.1 学習の許諾 | **新しくない**（0BSD・BlueOak の包括許諾が既に覆う。§6.5 自身も、§3〜§5・§8 が既に許すことの明示だと述べる）|
| §6.2 / §6.3 / §5.2(b) | **新しい** —— Dedicator 自身の留保の否認・依拠の放棄・付随条件を課さない約束（商標・名と、合意した支払いを除く）。範囲は Dedicator 自身の行為に限られる |
| §6.4 | MIT の notice 条件がモデルに及ぶかという不確実性を除く。0BSD に対しては明示だけ |
| §7 データベース権 | **明示としては新しい。作用としては**、MIT / 0BSD の無限定の許可（著作権に限られていない）が及ぶ読みを**反証できない**（2026-11-04 訂正・下の「原典による立証」H2。旧文は「新しい —— 承認済みの許諾は copyright と patent に限られる」）|
| §8.1 | BSD-2-Clause-Patent / UPL / BlueOak と作用は同じ。差は条件の有無だけ（#241 (2)）|
| §8.4 | **明示としては新しい**（モデル・出力を名指す）。**請求項の範囲の差（§8.1 型の内容の限定を外した点）は立証できない** —— CERN-OHL-P の *"necessarily infringed by exercising rights under the Covered Source"* は、学習を権利の行使と読めば、1.1〜1.3 の §8.4 の *"only claims whose infringement depends upon the use of the Work"* とほぼ同じ形になる（ACD-1.4 は *"reaches a claim only where the feature that infringes it results, in whole or in part, from the content of the Work"* で、侵害する特徴の単位で限る。どちらも Work との因果で限る点は同じ・2026-11-24 に 1.4 の語へ当て直した）。**作用として立つのは「作品を超える対象への特許許諾 ∧ 条件も終了の条も無い」の組み合わせ**（2026-11-04 訂正・下の「原典による立証」G1）。費用は #16 |
| §9 | 付与としての作用は無く、宣言（主張しない）と、許諾がその問いに依らないという定め（§9.3）にとどまる |
| §12 | 人格権への明文の対処は EUPL に先例（#241 (3)）。ACD の放棄・独立した誓約・同意という構造まで同一という意味ではない（2026-12-01・説明訂正）|

**9 月 20 日以降にこの節が引いていなかった記録**（いずれも既に `against.md` に在り、ここでは指し先だけを置く）: #211（Fontana 氏「既存のライセンスで足りる」——gap 3）/ #233（CC0 スレッドの最強の反論）/ #241（承認済み 141 本の census が主張を 4 点狭めた —— **§8.4 について言えるのは「モデルを名指す承認済みは無い」まで**）/ #264（CAL-1.0）/ #269（**gap は存在理由であると同時に、果たしているかを測られる基準**・`[OPEN]`）/ #276（帰属ゼロ + 明示特許の組み合わせへの反対・(f) の vanity テストは我々には閉じられない）。

**2026-12-25 追記 —— この主張を取り下げる条件（作成: OpenAI Codex・試案の dir の DT17-GAP・PR 20495 で届いた未採用の比較資料）**: 組込み機器のライブラリを例に、(1) 再配布に通知を求めない (2) 対象の組合せの特許を製造委託まで明文で追える (3) 提供者が後から規約で用途を禁じないと約束する、の 3 つを同時に要る場面を置き、0BSD・MIT-0・UPL-1.0・Apache-2.0 で足りる条件を先に試す。**当事者から 3 つを同時に要る実例が得られるまで、この例による必要性の主張は取り下げる**、と資料自身が書いている。使い方: 審査者へは「3 つを同時に要る人には差が在る」までを言い、「そういう人が居る」は B2（使用の実例）の側の未証明として分ける。逆側: 4 本との比較なので、残る承認済みで足りないことは示さない（全数は `ACD-1.0.gap-measurements.md` §1.97・§1.133）。3 つ目は、別の約束（追加の許諾）を足せば既存のライセンスでも作れる（下の H1-g）。

**残余（いずれも外部判断で、この増分では減らせない）**: (1) 作用として新しいのは §6.2 / §6.3 / §5.2(b)（限定つき）と §8.4 + §8.2 の組み合わせ（2026-11-04 に原典で立証・§7 と「§8.4 の内容限定の除去」は同日に外した）で、**それが承認基準 7 の「gap」に足りるか**は OSI の判断 / (2) 新しくない部分（§6.1 / §6.4 / §9）の価値は「確実性・読めること」で、**読めることに価値を認めない審査者には冗長へ畳まれる**（上の「最強の反論」そのもの）/ (3) #276 (f) と #255 の前半（具体的な用途を示せ）は採用の捏造なしには答えられない。**この再検証が減らした OSI 側の未解決は 0 件で、ドシエ側で直したのは説明 1 件**（`submission-reference.md` の「§8.4 の新しさは名指しだけ」→ 内容限定の除去も、25 が担当）。

### 2026-11-04 原典による立証 —— 既存ライセンスでは達成できない効果は、少なくとも 1 件あるか（差の狭さは `gap-measurements.md` §1.137）
**条文の対置・141 本の分割の証明・場面ごとの効果・Before/After・OSI 基準との対応は `ACD-1.0.gap-measurements.md` §1.133。** **オーナーが渡した外部 AI の見解（指示ではない・2026-11-04 にオーナーが明言）が置いた成功条件**: 既存ライセンスでは達成できない ACD 固有の法的効果を、**少なくとも 1 件、比較対象の原典と具体的条文で**裏付ける。できなければ未達と書く。 **分担**: 敵対仮説と B15 は bb・比較対象の条文の逐語照合は 5a（SPDX 原文 141 本・1.4 草案・`rounds/`・21 件中 20 件一致、残る 1 件は引用符の形で修正済み）・条文の対置は 25。

#### 敵対仮説（「既存ライセンスでも実現できる」）と反証
**比較対象の原文は SPDX `license-list-data` から取得した**（`generate_gap_census.py --fetch`・141/141・2026-11-04）。逐語の照合は 5a。

**G1. §8.4 —— 計算的利用から生じたモデル・出力の製造・使用・販売・輸入に及ぶ、無条件で、Dedicator がこの献呈の下では終了できない特許許諾**

**H1-e の再検討（2026-12-30）—— 同じモデルを売る二人のうち、一人だけが特許権者と取引した場合。** [Rosen 氏の指摘](rounds/2006-07-license-discuss-broad-institute-bipl-observed-2of3.txt#L332-L340)（2006-07-14・別の提出）は、黙示の許諾に頼る危うさを述べた。販売に及ばないという判断まではしていない。

- **何を売るか。** [MIT](https://opensource.org/license/mit) と [MIT-0](https://opensource.org/license/mit-0) はソフトウェアの複製の販売を許す（前者には複製等への表示条件がある）。[0BSD](https://opensource.org/license/0bsd) は有償の配布を、[Unlicense](https://opensource.org/license/unlicense) はソフトウェアの販売を許す。特許権者 D がプログラム S を公開した。甲と乙はそれぞれ S を学習に使い、S の複製を含まないモデル M を売る。S の複製を売る許しだけでは答えが出ない。
- **誰に何を伝えたか。** D は甲に M の製造販売を働きかけ、仕様や見本を渡し、長年にわたり甲から M を購入した。乙は公開された S だけを得て独立に同じ M を作った。米国の [Wang Laboratories v. Mitsubishi, 103 F.3d 1571 (Fed. Cir. 1997)](https://law.justia.com/cases/federal/appellate-courts/F3/103/1571/518294/) は、メモリーモジュールの製造販売について、6 年間のやり取りと対価を踏まえて撤回不能・無償の黙示の許諾を認めた。衡平法上の禁反言に近いとしたが、その抗弁自体の成立を前提にしていない。甲には同意を推認する材料があり、乙に同じ取引の事実はない。この判決は公開ライセンスもモデルも扱っておらず、甲乙の結論は決められない。
- **同じ事実を ACD-1.4 に当てる。** D が S を ACD-1.4 で公開した場合を考える。両者による M の販売が D 所有の請求項に触れ、侵害する特徴を S が教えていたとする。[§1.7](ACD-1.4.txt#L109-L115) と [§§8.2–8.5](ACD-1.4.txt#L397-L433) によれば、甲も乙も D との個別の取引を示さずに販売に対する無条件の特許許諾を条文で示せる。D はこの献呈の下で終了できない。特徴が別の資料だけに由来し S が教えも体現もしない場合、§8.4 からはこの結論は出ない。甲と D の取引はその場合も別に検討する。

| 敵対仮説 | 比較対象の条文（原文）| 反証 | 判定 |
|---|---|---|---|
| H1-a: BlueOak で足りる | *"Each contributor licenses you to do everything with this software that would otherwise infringe any patent claims they can license or become able to license."* | 対象はこのソフトウェアで行うこと。後のモデルの使用・販売との関係は具体的な対象と行為次第で、モデルというだけでは除外できない。**範囲の差は未立証**。原文で確認できる別の差として *"The rules of this license are both obligations under that agreement and conditions to your license"*（Acceptance）・Excuse による条件付きの終了がある。ただし、Notices 違反の**書面通知から 30 日以内に遵守のため実行可能なすべての措置を取れば許諾を保持できる**。単なる違反や通知からの日数だけで終了とはしない（2026-11-30 訂正）。ACD §8.2 は *"subject to no condition and are not terminable"* | **条件・終了の差は確認できる。モデル販売が必ず範囲外という旧説明は撤回**（[BlueOak 原文](https://opensource.org/license/BlueOak-1.0.0)）|
| H1-b: CERN-OHL-P の Products で足りる（**敵対側の最強の筋** —— 5a）| §1.4 *"'Product' means any device, component, work or physical object … arising from the use, application or processing of Covered Source"* / §6.1 *"patent license to Make, have Made, use, offer to sell, sell, import, and otherwise transfer the Covered Source and Products, where such licence applies only to those patent claims … necessarily infringed by exercising rights under the Covered Source as Conveyed by that Licensor"* / §6.1 *"irrevocable (except as stated in this section 6, or where terminated by the Licensor for cause)"* / §6.2 *"If You institute patent litigation … any rights granted to You under this Licence shall terminate"* / §4 *"You may Make Products, and/or Convey them, provided that You ensure that the recipient of the Product has access to any Notices"* | **請求項の範囲では反証できない** —— ACD §8.4 は 1.1〜1.3 で *"This Section reaches only claims whose infringement depends upon the use of the Work"* と、ACD-1.4 で *"reaches a claim only where the feature that infringes it results, in whole or in part, from the content of the Work"* と限っており、学習を「Covered Source の下での権利の行使」と読めば、CERN の *necessarily infringed by exercising rights under the Covered Source* とほぼ同じ形の限定になる（**下書きの初版は「元の資料が実施しない請求項まで及ぶ」と書いたが、言い過ぎだった**）。**反証できるのは条件と終了の側**: モデルが Product なら、それを渡すたびに §4 の通知の条件が掛かり、特許許諾は §6.2（特許訴訟）と *"for cause"* で終わりうる。ACD では、モデル・出力について何も負わず（§6.4 *"You owe nothing under this Dedication in respect of any of them"*・§10.1。1.0〜1.3 の語は *"under this Dedication"* を持たなかった —— 2026-11-24 に 1.4 の本文へ当て直した）、特許許諾は *"subject to no condition and are not terminable by the Dedicator under this Dedication on any ground"*（§8.2・T85 の後の文） | **条件と終了の側でのみ反証できた** |
| H1-c: UPL で足りる | *"… patent rights … covering either (i) the unmodified Software … or (ii) the Larger Works (as defined below) … (b) any piece of software and/or hardware listed in the lrgrwrks.txt file"* | Larger Work は同梱の `lrgrwrks.txt` に列挙され、licensor が Software を寄与した対象であることを要する。モデルや後の版がこの要件を満たすことを本文は一律には排除していない。§1.135 の R6 が認める代替案と合わせ、列挙・寄与の実態で判断する。通知条件は残る（[原文](https://opensource.org/license/upl-1.0)）| **通知条件の差は確認できる。モデルへの到達不能という旧判定は撤回** |
| H1-d: Apache-2.0 / BSD-2-Clause-Patent で足りる | Apache: *"necessarily infringed by their Contribution(s) alone or by combination of their Contribution(s) with the Work"* / BSD-2-Clause-Patent: *"necessarily infringed by: (a) their Contribution …"*・*"The patent license shall not apply to any other combinations which include the Contribution."* | 請求項は Contribution（と Work との組み合わせ）に限られる。学習で得たモデルは Contribution でも Work でもない。**逆側**（PR 5722・2026-11-30）: Work 自体がモデルである場合はこの反証が届かない（問 2(h)）。モデルという種類だけでは Work・Contribution 又は対象ソフトウェアの外とは言えず、何を提供・寄与したか、どの組合せか、許諾できるどの請求項が必然的に侵害されるかを [Apache §§1・3](https://www.apache.org/licenses/LICENSE-2.0) と [BSD-2-Clause-Patent 本文](https://opensource.org/license/bsd-2-clause-patent) に当てて確かめる | **反証できた**（学習で得たモデルの一般の場面。Work 自体がモデルの場合は届かない） |
| H1-e: 0BSD / MIT / MIT-0 / Unlicense で足りる（黙示の許諾）| 4 本とも特許を明記しないが、ソフトウェアの有償配布や販売を許す（直前の対照）| ソフトウェアとは別のモデルの販売について、特許権者の言動まで調べずに黙示の許諾を否定できない。逆に、複製の販売を許す文だけからモデルへの特許許諾は読めない | **明文の差は残る。具体的な取引で同じ効果を得られる可能性は未反証** |
| H1-f: 承認済みライセンス + 別の特許の誓約で足りる | —（ライセンスではない）| 経路は在る（Landley 氏 #276 (e)・`comparison.md` §5.5）。**承認済み本文だけの比較とは分けるが、代替案からは排除しない。** 両文書を同梱でき、下流受領者が依拠できるかは誓約の受益者・範囲・終了・承継の条文による。別文書というだけで下流に効かないとは言えない | **効果は具体的な誓約次第。別文書だから実現不能という反証にはならない**|

**H1-b の再検討（2027-01-02）—— 仲介者が別の条件でソースを渡せば、元の特許許諾も無条件になるか。**

特許権者 D が学習用コード S を公開し、仲介者 R がコメントだけを直して別条件で C に配る。C は S からモデル M を作り、M だけを売る。R に D の特許を別途許諾する権限はない。M が [Product](rounds/2026-12-24-approved-licences-cern-ohl-p-2-0-full-text-spdx-snapshot.txt#L51-L53) に当たり、売る行為が両方の特許許諾に入ると仮定して、請求項の範囲の優劣は問わない。

- **R が渡すもの。** [CERN-OHL-P-2.0 §§3.3–3.4](rounds/2026-12-24-approved-licences-cern-ohl-p-2-0-full-text-spdx-snapshot.txt#L104-L120) は別条件での配布を認める。その場合も R は必要な通知を残し、変更日と変更の概要を含む変更通知を加え、C にこのライセンスの写しを渡す。C が M を売る際に適用のある通知へ買い手がアクセスできるようにする [§4](rounds/2026-12-24-approved-licences-cern-ohl-p-2-0-full-text-spdx-snapshot.txt#L123-L127) とは、渡す人も対象も違う。
- **C が頼る許諾。** [§2.2](rounds/2026-12-24-approved-licences-cern-ohl-p-2-0-full-text-spdx-snapshot.txt#L83-L84) で D から C に直接届く [§6.1 の特許許諾](rounds/2026-12-24-approved-licences-cern-ohl-p-2-0-full-text-spdx-snapshot.txt#L165-L174) には、このライセンスの条件が付く。R の別条件に終了条項がなくても、C が D からこの条項で許諾された特許の無効確認を求めれば、[§6.2](rounds/2026-12-24-approved-licences-cern-ohl-p-2-0-full-text-spdx-snapshot.txt#L176-L182) により開始日に CERN の下での C の権利は終了する。§3.4 は D の特許についてその後も使える別の許諾を与えていない。
- **D が最初から ACD-1.4 を選んだ場合。** [§§4.5–4.6](ACD-1.4.txt#L248-L263) により R の別条件は D の許諾を狭めない。S が教えた特徴が D の請求項に触れるとき、[§8.4](ACD-1.4.txt#L411-L425) の許諾は同じ申立てでも [§8.2](ACD-1.4.txt#L397-L405) により献呈の下で D が終了させられない。逆に、S が CERN のままで R がコメントを ACD にしても、[§2.7](ACD-1.4.txt#L184-L188) は D の特許に届かない。

この差が利くのは、C が無効確認を求めた後も同じ明文の許諾に頼って販売を続けたい場合である。ACD を選ぶ D はこの申立てを理由に許諾を終了させる手段を失う。D 自身が同じ販売を無条件で許す独立の誓約を C に与えれば、その誓約が争いの後も効く限り、この点は H1-f でも足りる。実際にその需要があるかは別に確かめる。

**2026-11-15 に足した —— G1 の特許の面の出典: CC0 をめぐって `license-review` の参加者が述べたこと（`review-readings.md` §1.164・`review-readings-2.md` §1.245・portfolio-2f）。** Richard Fontana 氏 2012-02-18 は、CC0 を今起草するなら *"those two words "or patent" might not be in the document, and something else might be there in its place"* と書き、Bruce Perens 氏 2012-02-17 は [*"Requiring an explicit patent grant in new licenses /might/ be over-reaching. Being sensitive about disclaimers of patent grants and their potential to harm developers is probably appropriate."*](rounds/2012-02-license-review-cc0-submission-patent-statements-observed.txt#L29-L32) と書いた。Russ Nelson 氏 2012-05-21 は Svoboda の審査で [*"It's only not OSI approved because it doesn't do what it can't do, and what people think it should do -- solve the problem of patents."*](rounds/2012-05-license-review-svoboda-nelson-cc0-length-observed.txt#L32-L33) と述べた。ACD の §8 は、CC0 の 4(a) が除外を置いた場所に明示の許諾を置く。**逆側**: (i) どれも個人の発言で（3 人とも、2012-02-01 と 2012-04-04 の理事会の議事録に理事として載っていない。Nelson 氏は 2012-02-17 に、Perens 氏も自分も理事ではないと書き、上の引用と同じ通では、Board Observer の職が廃止されて [*"I'm now an ordinary mortal"*](rounds/2012-05-license-review-svoboda-nelson-cc0-length-observed.txt#L24-L24) と書いた）、委員会が理由としたのは除外の文（4(a)）であって許諾の不在ではない（Chestek 氏 2023-08-10・`review-outcomes.md`・against-2）。(ii) Perens 氏は明示の許諾を要件にすることを「行き過ぎかもしれない」と書いた —— ACD の §8 が要件を満たすための条ではなく、除外をしない形の 1 つにすぎないことを示す。(iii) CC0 は Creative Commons が取り下げたので、特許の点を埋めれば承認されたかは分からない。

**2026-11-16 に足した —— G1 の形を、CC0 の審査中に Perens 氏が提案していた（`gap-measurements.md` §1.150・古い節の反映）。** Bruce Perens 氏 2012-02-19（Fontana 氏と同意見だと述べて）[*"CC should be asked to add language to CC0: an explicit permission to make use of patent claims necessary to use the software in the form that was dedicated or licensed. This should apply to both public domain, and the fallback license."*](rounds/2012-02-license-review-cc0-patent-consultation-observed.txt#L16-L19) ACD の §8 は §3 と §4 のどちらにも依らずに立つ（§2.4）ので、この形に当たる。**逆側**: 提案の範囲は「献呈された形のまま使うのに要る請求項」までで、§8.4 はそれを越える（#305）。Russ Nelson 氏は 2012-02-21 に、同じスレッドで、罠を仕掛ける者は特許を別の法人に持たせる、と書いた —— §8.5 は、Dedicator が所有も支配もしていない関連会社の特許に届かない（#310）。

**G1 の結論: 少なくとも 1 件、立証できた —— 立つのは 2 つの性質の組み合わせとしてである。** **(i) 作品・寄与を超える対象への特許許諾**を持つのは、census の分類（`generate_gap_census.py`・SPDX `8791eda`・2026-10-28・取得 2026-11-04。2026-12-03 に SPDX `4103e93`・2026-11-25 で取り直して作り直しても、141 本の分類は 1 件も動かず S2 / S3 は同じ 7 本）で S2 / S3 の **7 本**（BlueOak-1.0.0 / CERN-OHL-P / S / W-2.0 / EUPL-1.1 / EUPL-1.2 / UPL-1.0）で、**7 本すべてが原文で明示された条件を持ち**（BlueOak *"You must ensure that everyone who gets a copy … also gets the text of this license or a link to <https://blueoakcouncil.org/license/1.0.0>"*・CERN-OHL-P *"provided that You: a) retain Notices"*・CERN-OHL-S 第 4 条 / W 4.1 *"provided that You either provide each recipient with a copy of the Complete Source or ensure that each recipient is notified of the Source Location of the Complete Source"*・EUPL *"must include a copy of such notices and a copy of the Licence with every copy"*・UPL *"This license is subject to the following condition"*）、**UPL 以外の 6 本は終了の定めも持つ**（BlueOak は Excuse の書面通知と是正措置の条件つき・上表 H1-a、CERN *"terminated by the Licensor for cause"* / *"shall terminate as of the date such process is initiated"*・EUPL *"will terminate automatically upon any breach"*）。**よって 141 本のうち、(i) と (ii) 条件も終了の条も無いこと を同時に持つものは 0 本で、ACD §8.4 + §8.2 は両方を持つ**（5a が全数で機械的に確認）。**再現と固定**: この 0 本は `python3 .github/scripts/generate_gap_census.py --fetch` のあと `python3 .github/scripts/measure_patent_reach.py` で、条件と終了の文の逐語つきで出し直せる（5a・PR 2407）。効果を運ぶ句（§8.4 の 2 句と §8.2）は Check 468u が草案の中で固定する（PR 2405）。**限界**: S1 の 58 本が本当にモデル・出力に届かないかは census の分類（人が読んだ判定）に依拠しており、裁判所の解釈ではない。**請求項の範囲そのものの差は立証できない**（1.1〜1.3 の §8.4 の *"only claims whose infringement depends upon the use of the Work"*、ACD-1.4 の *"reaches a claim only where the feature that infringes it results, in whole or in part, from the content of the Work"* と、CERN の限定は、どれも因果で限るほぼ同じ形）。**⚠ 費用（同じ重さで）**: この広さと無条件は #16（特許を持つ組織は受け入れにくい）と #276（帰属ゼロ + 特許許諾は「特許の放棄に等しい」）の当の原因で、**gap であると同時に採用を下げる理由**（B7）でもある。 **そして組み合わせで立つこと自体に反論が在る** —— Berkus 氏 *"It's not the goal of the OSI to have licenses for every possible combination of conditions"*（2026-10-14・0BSD-P への返信で、ACD を名指したものではない・#276）。答えの範囲は `ACD-1.0.gap-measurements.md` §1.133「確立しないこと」6。 **同日後半の独立の再検証で 3 点動いた**（§1.133「独立の再検証」）: 母集団は OSI の頁だけに在る 8 本を足しても結論不変 / 既存ライセンスの組み合わせでは出ないが、別個の誓約では出る（gap は「不可能」ではなく「審査済みの 1 本に無い」）/ **§8.4 末文に 2 読みがあり、モデルの販売に届く範囲は解釈に依存する**。B15 との緊張は未解消で、条文比較・解釈・OSI 判断の 3 つに分けて置いた。

**G2. §7 —— sui generis のデータベース権の抽出・再利用の許可**

| 敵対仮説 | 条文 | 反証 | 判定 |
|---|---|---|---|
| H2: MIT / 0BSD の無限定の許可が及ぶ | MIT *"to deal in the Software without restriction"*・0BSD *"Permission to use, copy, modify, and/or distribute this software for any purpose"* —— どちらも許可を著作権に限っていない | 141 本に *sui generis* / *database right* の語は 0（census）。**だが MIT・0BSD の許可は著作権に限られていないので、データベース権に及ぶ読みは成り立つ** | **反証できない** —— **独自 gap の根拠から外す**。ACD §7 の効果は「明示による確実性」として扱う |

**G3. §6.2 —— 機械可読な合図を、置いた人を問わず、Dedicator の権利について Reservation と読まない**

| 敵対仮説 | 反証 | 判定 |
|---|---|---|
| H3: どの許諾も、許諾が働く限り TDM の留保とは無関係なので足りる | その通り —— 留保（DSM 指令 4 条 3 項）が効くのは**例外**についてで、ライセンスの許可は別の経路である。§6.2 が効果を持つのは、**受領者がライセンスではなく例外に依って使う場面か、許諾が無効とされた場面**だけ | **一部だけ反証できる**（その場面では既存ライセンスに対応する文が無い・Kneschke v. LAION が「機械可読な留保」の帰属を問題にした）—— 独自 gap としては**限定つき** |

**2026-12-26 の補い（Claude Duet・issue #21593）—— G3 の「場面だけ」に、もう 1 つ場面が在る。** EU の AI 法 53 条 1 項 (c) は、汎用 AI モデルの提供者に、4 条 3 項の留保を見つけて従う方針を置く義務を負わせる（[道具を通した片](rounds/2026-11-16-eu-tdm-and-conflict-of-laws-snapshot.txt#L79)）。この義務は「許諾が在るか」でなく「その合図は権利者の留保か」を問うので、許諾が働く場面でも、合図の読み方に答える文が役に立つ。§6.2 はその問いに、Dedicator の権利について答える。オープンソースで出すモデルの提供者にも残る —— [53 条 2 項](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-53) が外すのは 1 項の (a) と (b) だけである（道具を通して 2026-12-26 に読んだ）。**逆側（同じ重さ）**: (1) 提供者が許諾に依るなら例外も留保も要らない、という H3 の筋は崩れない。足りるのは「疑いを 1 つ減らす」までで、許しは増えない。(2) 行動規範の署名者は robots.txt の指示に従うと約束していて、ライセンスの文はそれを動かさない。(3) ライセンスの 1 文が 53 条の「見つける」を満たすと言った当局も裁判所も、我々は知らない。(4) 義務は提供者のもので、基準 7 がこれを gap と数えるかは OSI の判断である。**判定は「限定つき」のまま動かさない。** 審査者に向けた答えは `ACD-1.0.review-responses-clauses.md` §6 の「§6.2 が扱っているのは仮想の問題ではないのか」の末の 2 段（*Who needs the sentence*）。出す版を 1.7 草案の系列に替えた日は、条を §3.1（*"No notice, metadata, protocol element, header, robots directive, or other signal associated with the Work, whoever placed it, is to be read as a Reservation"*）と §1.10 へ当て直す。

**G4. §12 —— 人格権の放棄と、放棄が効くかを問わずどの法域についても与える不行使の約束と同意・承継人の拘束（法の許す限り）**

| 敵対仮説 | 条文 | 反証 | 判定 |
|---|---|---|---|
| H4: EUPL で足りる | EUPL-1.2 *"In the countries where moral rights apply, the Licensor waives his right to exercise his moral right to the extent allowed by law"* | EUPL の続く句は、列挙された財産権の許諾を有効にする目的を述べる。ACD-1.4 は §12.1 の放棄と別に、成否を問わない §12.2 の誓約と同意を置く。EUPL の当該文には、この別立ての誓約・同意は書かれていない | **2026-12-01・説明訂正** —— 相手方と承継人だけが差、又は同じ働きだとは本文比較だけで言えない。人格権への明文の対処という先例は残す。効力の差と独自 gap は立証せず、G4 の独自 gap の根拠へ戻さない |

**除外したもの**: §9（機械生成物）は付与ではなく宣言 / §3 + §4 の独立は Unlicense も献呈と許可を並べている —— どちらも「既存では達成できない法的効果」の根拠にしない。

#### B15（主題適格）とのトレードオフ
**G1 を強めても B15 は悪化しない、と判断する。** 理由: §8.4 の対象は**Work の計算的利用と、その結果のモデル・パラメータ等についての行為への特許の許諾**で、パラメータそのものを Work に加えるものではない。Chestek 氏の境界 *"cross over into data … when tied to software"* の内側にある、と我々は読む（同じ文は *"but not a license altogether unrelated to software"* と続く。ソフトウェアと結びつかない Work に使われたときは、外側と読まれうる・B15）。 **⚠ 逆側**: (i) Fontana 氏は [*"the OSI contemplates that things other than OSI-approved licenses might be suitable for model parameters"*](rounds/2026-09-14-license-review-openmdw-thread-observed.txt#L150-L153) と述べており（2026-09-11・OpenMDW-1.1 の審査で、OSAID のチェックリストについて）、§8.4 がモデルを名指すこと自体が「モデルについてのライセンス」と読まれる余地がある。ただし同じ文は *"but that does not apply to code or model architecture materials"* と続き、氏は同じ通で、OpenMDW は通常の OSI 承認ライセンスとして提出されているので [*"the OSAID is completely irrelevant here"*](rounds/2026-09-14-license-review-openmdw-thread-observed.txt#L171-L174) とも書いている。

(ii) [凍結版 §1.3](ACD-1.4.txt#L79-L82) の例示はコード、文書、データ等で、パラメータ・重み・設定の明記はない（1.4 の作業中に「機械学習モデルのパラメータ・重み・設定」を一度足し、B15 のために外して凍結 1.3 と同文に戻した —— `ACD-1.4-CHANGELIST.md` の §1.3 と §1.3（2 回目）の行。この段の旧い版は「1.4 で §1.3 に足した」と書いていたが、凍結本文に照らすと誤り）。一方、[§1.7](ACD-1.4.txt#L108-L114) の定義と [§8.4](ACD-1.4.txt#L411-L417) は、Work の計算的利用から生じたモデル、パラメータ集合、重みを名指すので、**この名指しは B15 を自分から出す側に働く**（25 が逆側として記録済み）。**G1 の根拠も、モデルを扱うことへの B15 の懸念も、この特許許諾の対象に即して検討する** —— B10 を立てるのに B15 を悪化させる変更は要らない。

### 2026-11-15 —— 委員会の問いは「既存のライセンスで」ではなく「既存＋追加の許諾で」だった（H1-g・against #325）

**きっかけ**: Shuji Sado 氏 2026-01-24（`license-review`・Project Tick v2 への返信）*"Before a full OSD review, it would help to provide either a redline against GPLv3/AGPLv3 or a short "innovations only" excerpt, along with a brief explanation of why existing OSI-approved licenses plus additional permissions/exceptions or guidance cannot achieve the same goals."*（`review-readings.md` §1.205・portfolio-2f）。上の 2026-11-04 の立証は H1-f（承認済みライセンス＋別の特許の誓約）を「ライセンスでは、を外したときにだけ成り立つ」として退けた。追加の許諾（例外）は別の誓約ではなくライセンスに足す許諾なので、H1-f とは分けて見る（H1-f も、上の行のとおり今は代替案から排除していない）。0BSD は通知の保存を求めないので、足した文が写しと一緒に移るとは限らないが、これは ACD も同じである（1.4 §10.2）。（2026-12-27 訂正: 旧い文は「誓約は移らず、追加の許諾は通知と一緒に移る」と言い切っていた。）

| 敵対仮説 | 反証の試み | 判定 |
|---|---|---|
| **H1-g: 0BSD に追加の許諾（§8.1・§8.4・§8.2 の形の特許許諾）を足せば G1 は足りる** | 追加の許諾は許諾を足す文なので、モデル・出力に及び、条件も終了の条も無い特許許諾を書ける。0BSD の *"for any purpose"* は計算的利用に及び、§6.2・§6.3 の合図の扱いは通知（ガイダンス）で述べられる。足すのに要る語は G1 だけなら §8.1・§8.2・§8.4 の作用の文で約 150〜400 語（どこまで写すかで変わる・語数は数えていない見積もり）| **反証できない。** G1 は「既存のライセンスでは」作れないが、「既存＋追加の許諾では」作れる |
| H1-g′: §3・§5・§12 も追加できる | 文書としては足せる。ただし §3 を足すと許諾ではなく献呈の文になり、OSI の FAQ が審査の対象外とする公有化の側に入る。§5・§12 は G2〜G4 の判定どおり独自 gap の根拠にしていない。ただし H4 の EUPL 比較は人格権への明文の対処という先例で、ACD の別立ての誓約・同意と同じ作用を証明したものではない（2026-12-01・説明訂正） | **反証できない**（量が増えるだけ）|

**この問いへの答えの形（書けること・書けないこと）**:
- **書けない**: 「§8.4 の射程は追加の許諾では作れない」。追加の許諾にはどんな射程の特許許諾も書ける（portfolio-1c の最初の見立てを 30 が退けた・2026-11-15）。
- **書ける (1) 先例**: BSD-2-Clause-Patent は「BSD-2＋明示の特許許諾」を 1 本の新しいライセンスとして出し、2017-04-05 に承認された（`gap-measurements.md` §1.137 の追記・against #235）。提出文は [*"a simple permissive license that is compatible with the GNU General Public License (GPL), version 2, but which also has an express patent grant included"*](rounds/2016-01-license-review-bsd-plus-patent-approval-observed-1of10.txt#L24-L26) で、スレッドに「BSD-2＋別の例外にせよ」という投稿は見つからない（2016-01 と 2017 の `license-review` の件名に BSD+Patent を持つ投稿を *addendum / rider / separate patent / patent pledge / instead of a new license / just use* で grep・引用行を除く・2026-11-15）。この引用が直接示すのは提出者が挙げた目的（GPLv2 互換と明示の特許許諾の両立）である。承認に至った経過は別に検討する（#235）。GPLv2 との両立は ACD の理由には無く、ACD と重なるのは明示の特許許諾だけである。
- **書ける (2) 識別子**: *"0BSD WITH <新しい例外>"* は、SPDX 2.3.1 では例外が例外一覧に載っているときの書き方で、未掲載なら組合せ全体を 1 つの `LicenseRef` で表す（Annex D.4.4・`REVIEWERS.md`）。個別の走査器が読むかは別の問いである。独自の条文を識別し説明する費用（B11）は残るが、未掲載の今の ACD も同じ費用を負う。例外の文そのものも審査されない法的な文で、B1 を小さな文へ移すだけである。
- **書ける (3) 量**: ACD の残り（§3・§5・§12・§9・§2）は G2〜G4 と「除外したもの」で独自 gap の根拠にしていない部分で、それを含めて 1 本にするかは差の主張ではなく形の選択である、と認める。

**⚠ 逆側**: (i) 2026 年の委員会がこの問いを立てているので、2016 年の先例は「当時は問われなかった」以上の意味を持たないかもしれない。(ii) (2) の「B1 を小さな文へ移す」は、小さな文の方が審査しやすいと読まれれば、かえって既存＋例外を勧める理由になる（B3・B13）。(iii) 宛先は GPL を写した互恵型の草案で、例外の型は GPL の linking exception を念頭に置いている。許容型の土台に特許の許諾を例外として足す形が実務で受け入れられるかは、この立証の外にある。

### 2026-11-15 —— 新しい効果を主張するほど、審査は長く割れる（L0-R・2017）

当時の委員の Josh Berkus 氏は、法律家が単独で出した新しいライセンスの審査で、提出者に [*"a license which does several things which no license previously approved by the OSI does. If you thought that reviewing such a license was going to be either fast or straightforwards, or that committee members would be unanimous in our evaluation of criteria or recommendations, then I'm sorry."*](rounds/2017-11-license-review-l0r-berkus-novel-not-fast-observed.txt#L30-L35) と書いた（`license-review` 2017-11-13・`review-readings-2.md` §1.229・portfolio-2f）。**L0-R の複数の新しい仕組みについて、短期の審査や全員一致を期待できないと Berkus 氏が述べた。ACD の審査期間や意見の分かれ方を測った記録ではないが、それでも gap を強く言うほど審査は長く割れうる** —— gap の主張は承認されるべき理由であると同時に、審査を長くする理由でもある。同じ審査で Bruce Perens 氏は [*"those who make use of the Open Source software and do not modify or redistribute it, there should be as close to *no legal load* as possible"*](rounds/2017-09-license-review-license-zero-reciprocal-observed-13of22.txt#L283-L290) と書いた（2017-10-24）。ACD は使う人に何も課さない（§10.1 —— Dedicator として行うことは除く・§2.3）ので、新しさの側で時間がかかっても、Perens 氏が挙げたこの点では争点を作りにくい。ただしこれは同氏 1 人の整理で（本人は、大半は OSD に含意されていると書いた）、承認の要件として合意されていたわけではない —— Berkus 氏は直後の返信で [*"Is this an actual requirement for OSI license certification?"*](rounds/2017-09-license-review-license-zero-reciprocal-observed-13of22.txt#L353-L357) と問い、AGPL がなぜその要件を免れるのかという問いも残ると書いた。

同じ線の文は 2008 年にも在る —— IWL の審査で、Sleepycat を少し直せば再利用できるという提出者の説明に、当時の委員長 Russ Nelson 氏が 2008-05-29 に答えた [*"the community has come to realize that more Open Source licenses are not a good thing."*](rounds/2008-05-license-review-iwl-nelson-existing-license-observed.txt#L21-L35)（§1.238）。この文はライセンスが増えることについてで、審査の長さや割れには触れていない。同じ返答で氏はその前に *"It's definitely NOT a good idea to seek OSD compliance by starting with an existing license."* と書き、既存のライセンスから始めて OSD 適合を求めることも勧めていない。**逆側**: L0-R は使用を条件にする型で、Berkus 氏の文が割れを予告した中身（条件の新しさ）は ACD に無い。ACD の新しさは許諾と約束の範囲（§8.4・§5・§6）で、割れるとすれば H1-g（既存＋追加の許諾で足りるか）の側である。

### 2026-11-15 —— 2001 年には「新しさが無くても OSD に合えば退けられない」と書かれていた（`review-readings-3.md` §1.301）

当時の理事 Russell Nelson 氏 2001-08-05 *"Some of the licenses ARE innovative, and it's not clear that we can reject the ones which aren't so innovative given that they comply with the open source definition."*、事務局長 Lawrence Rosen 氏 2001-09-26 *"OSI approves licenses if and only if the license is consistent with the provisions of the published Open Source Definition."*。同じ年に Rosen 氏は、審査の優先度として、差・広く応用できる有用なライセンス上または事業上の考え方を扱うか・使用・起草の質・必要性の説明の明確さ・共同体の関心の 6 項を挙げた（2001-01-19・本人の提案）。**逆側**: これは今の基準ではない。2008 年の委員長（上の Nelson 氏の同じ人）は *"more Open Source licenses are not a good thing"* と書き、委員会は後に差を問うようになった。古い基準を有利に引くなら、それが今の基準でないことを同じ文で言う —— 現役の委員の Pamela Chestek 氏は 2019-07 に *"I disagree with your framing that every license must be approved unless we can point to a specific rule broken."* と書き、Richard Fontana 氏は 2026-08-28 にその由来を、新奇な条項を持つライセンスは OSD の特定の条に反すると名指せない限り承認を強いられる、という起草者の主張への対応だと説明した（`reviewer-positions.md` の「一般的な規則の移り変わり」・`board-decisions.md` §2h）。2001 年の記録が示すのは、差の問いが承認の可否ではなく優先度として始まった、という経過だけである。

同じ Nelson 氏は翌年の 2002-10-03、冗長だと見た提出者に [*"I'd really, really like you to consider using an existing license."*](rounds/2002-10-license-discuss-enetwizard-nelson-redundant-observed.txt#L45-L45) と求めたうえで、[*"If, in the end, against best advice, you want your own license approved, you'll get it."*](rounds/2002-10-license-discuss-enetwizard-nelson-redundant-observed.txt#L46-L47) と書き、10-07 には [*"Is not having your name on the license sufficient reason for us to approve a redundant license?"*](rounds/2002-10-license-discuss-moral-rights-nelson-volunteers-observed.txt#L37-L39) と問うた（`review-readings-6.md` §1.452・2026-12-27 に運んだ）。**不利な側**: ACD が答えるべき問いは「自分の名の付いた本文が欲しいからではないか」で、答えは名ではなく、既存のどの本文でも受け手が得られない物（§8.4・§10.1・§8.2 の組）でなければならない。**逆側**: 「求めるなら得られる」は 2002 年の 1 人の理事の見込みで、2025-07-18 の理事会の議事録は、重複していて使われていない提出を「承認されない」状態に留める道を述べている（`board-decisions.md` §2）。有利な前例としては引けない。

### 2026-11-15 —— 委員長が「自分の見る限り承認できる」とした提出に、増殖への懸念も示した例（OVPL・2005・理事会は後に OSD 5 を理由に不承認・`review-readings-4.md` §1.350・portfolio-50）

当時の license approval committee の委員長 Russell Nelson 氏 2005-08-19（2005-02-09 に第三者から OSI の新しい会長と呼ばれた・`license-discuss` 2005-02。2005-08 に会長だったかは確かめていない） *"It's approvable as far as I can see. However we also have license proliferation issues to worry about."* —— OSD に合うと認めたうえで、増殖を理由に別の道（CDDL への改善の取り込み）を求めた。B10 の「差は承認の可否ではなく優先度として始まった」（上の 2001 年の段）は、2005 年には可否の手前で働いていた。**逆側**: 同じ通で同氏は *"This is just my opinion, and I can be talked out of it."* と書き、処方は「CDDL の改善は CDDL へ入れよ」だった。ACD は既存のライセンスの派生ではないので、処方はそのまま当たらない。当たるのは「増殖は OSD への適合と別に問われる」という点である。**その後**: 理事会は 2005-09-12 に、CDDL の変更についての話し合いの結果を待つという勧告どおり保留とし（委員会の報告は、実装の変更を CDDL へ入れる案を、重複を避け読みやすくするためと説明していた）、2005-11-11 には、増殖には触れずに、grant-back が OSD 5 に反するとして OVPL を承認しなかった。増殖だけを理由に不承認となった例ではない。

### 2026-11-15 —— OSD の起草者と当時の理事が述べた目標を、ACD は文字どおりに満たす（`review-readings-6.md` §1.451・portfolio-9b）

Bruce Perens 氏 2002-01-20 [*"One of the goals of the OSD was to have software that the user could run without having to read the license or take any special action."*](rounds/2002-01-license-discuss-advertising-perens-run-observed.txt#L37-L38)、Russell Nelson 氏 2002 は、OSD は [*"If you have a copy of this software, you can do anything you want with it."*](rounds/2002-02-license-discuss-advertising-nelson-use-observed.txt#L31-L32) と言うべきだったと書いた。

ACD-1.4 の [§10.1〜§10.2](ACD-1.4.txt#L471-L478) は、Work を単に使う受領者に条件や通知義務を課さない。§10.1 は、その人が自ら Dedicator として行う行為を区別する。**逆側**: MIT と 0BSD も同じ目標をほぼ満たすので、これは B10 の問い（既存のライセンスで足りないのは何か）には答えない。有利な材料として使えるのは、「条件を持たない形は OSD の目標に沿う」という点だけである。 **2026-11-16 に足した逆側（9b の全文での当て直し・`review-readings-6.md` §1.451）**: 同じ Perens 氏は 2002-03-13 に *"It is very tempting to ask for the OSD to say "no requirements connected with use, whatsoever". But I don't believe that's what we should do."* と書き、使用に要件を一切置かないことを OSD の原則にするのには反対した。Lawrence Rosen 氏は 2002-01-20 に帰属表示を求める条を [*"All-in-all, I praise the advertising clause and encourage it to be used."*](rounds/2002-01-license-discuss-advertising-rosen-praise-observed.txt#L58-L58) と称えた。「条件が無いこと」は、決める側にとって無条件の美点ではなかった —— 上の目標の文は「読まずに使える」ことの目標で、条件の無さを原則とする主張ではない。

### 2026-11-15 —— 2005 年の委員長も「OSD に合うものを全部か、良いものだけか」を決めていなかった（`review-readings.md` §1.177・portfolio-2f）

Russell Nelson 氏 2005-09-01 [*"Does OSI certify all licenses that comply with the OSD?"*](rounds/2005-09-license-discuss-license-proliferation-observed.txt#L26-L26) と [*"Does OSI certify all good licenses that comply with the OSD?"*](rounds/2005-09-license-discuss-license-proliferation-observed.txt#L30-L30) を並べ、[*"In other words, do we take into account the interests of the community?"*](rounds/2005-09-license-discuss-license-proliferation-observed.txt#L32-L33) と問うた。Lawrence Rosen 氏は同じ日に [*"my opinion has always been that OSI should approve licenses that comply with the OSD. Period."*](rounds/2005-09-license-discuss-license-proliferation-observed.txt#L68-L69) と答え、理事の Eric S. Raymond 氏は同じ月に、3 つの基準（読める・再利用できる・重複しない）を *"supplemental to the OSD"* とし、[*"we have to be more strict about what we allow in."*](rounds/2005-09-license-discuss-license-proliferation-observed.txt#L273-L274) と書いた。上の 2001 年の段（新しさが無くても退けられない）から 2005 年のこの段を経て、この議論では差を承認前に問う立場と、OSD 適合で足りるとする立場が並んでいた。理事の Raymond 氏は前者を方針として述べており、2001 年の段からは前者の側へ動いた。**逆側**: Raymond 氏の文は方針の説明で、理事会の議決の文そのものではない。ただし 3 つの基準は理事会が通したものである —— 同氏は同じ通で [*"the version we passed"*](rounds/2005-09-license-discuss-license-proliferation-observed.txt#L264-L264) と書き、Nelson 氏も 2005-09-04 に [*"we (the board) converted the long-standing recommendations into requirements (unique, readable, and reusable)."*](rounds/2005-09-license-discuss-license-proliferation-observed.txt#L219-L221) と書いた。Nelson 氏は 2005-09-08 の委員会報告で、list の支持が無いとして基準の撤回を求めたが、2005-09-12 の改めた報告ではその求めを外し、理事会が 3 月に通して公表した基準が 8 月に誤って消えたので [*"They need to be restored to their proper place."*](rounds/2005-09-license-discuss-committee-report-three-criteria-observed.txt#L322-L324) と書いた。Nelson 氏 2005-09-04 [*"We can change our reasons for approval over time, but not over parties asking for approval."*](rounds/2005-09-license-discuss-license-proliferation-observed.txt#L199-L201) —— 基準は時とともに変わるので、2005 年の基準も提出の日の運用とは限らない。

### 2026-11-15 —— 2013 年の議論は、新しいライセンスの問いを「OSD に合うか」と「既存の全てと十分に違うか」に置いた（`review-readings-2.md` §1.223・9b が反映）

新しいライセンスの承認を「まず `license-discuss`、問いは OSD と十分な差、形式の不備は門前で戻す」に寄せ、使用の数を要件にする案は鶏と卵として退けた議論である。B10 の問い（既存で足りるか）は、この 2 つ目の問いそのものである。**逆側**: 同じ会話の基準率は厳しく、2012〜13 年の新しいライセンスは既存の新版を除いて全部退けられた（Berkus 氏の数え方・我々は数え直していない）。

### 2026-11-15 —— 効果が重複するライセンスの例外は「判例の新しい展開」と「明白な法的欠陥」だ、と Perens 氏が書いた（2018・`review-readings-2.md` §1.224・9b が反映）

差の言い方をこの 2 つの例外の語に合わせれば、審査者が既に持っている枠で B10 を読める。**逆側**: 例外は判例（case law）と書かれていて、ACD が依る EU 指令の留保は立法である。また Perens 氏の注意書きは OSI の規則ではない（本人が断っている）。

### 2026-11-16 —— 許可型の変種の増殖に、元の事務局長が「もう断るべき」と書いた（`review-readings-3.md` §1.311）

Lawrence Rosen 氏 2020-08-18（`license-discuss`）は、承認済みの BSD 型のライセンスが増えていることを *"ludicrous"* と呼び、*"OSI should simply refuse to do it anymore!"* と書いた。Josh Berkus 氏は 2020-08-21 に *"For such a short license, BSD has an awful lot of variations."* と添えた。ACD は条件の無い許可型の文書として、0BSD・MIT-0・Unlicense と同じ棚に置かれうるので、差が認められなければこの線に当たる。**逆側**: 文は同じ効果の言い換え（BSD の変種）に向けたもので、G1 の差が立てば当たらない。同じ Rosen 氏が 2005 年には「OSD に合えば承認すべき」と書いており（上の 2005 年の段）、2020 年の文は Rosen 氏個人の立場が動いた記録である（2020 年の同氏は OSI の役職に無く、委員会や理事会の運用が変わったことは示さない）。文は、Nelson 氏の付け替えの提案（無承諾の付け替えは法に反する、が通の主題）に反対する通の中で *"Although I do agree that ..."* と付け加えた一文である。Berkus 氏の文は *"Gotta be the bikeshed problem."* と続く軽い一言で、重くは使わない。

### 2026-11-16 —— 2013 年に Josh Berkus 氏は、立証の責任を提出者に置き、「必要であること」をその 3 つ目に挙げた（`review-readings-2.md` §1.253・portfolio-2f）

Scripting Free Software License の審査で Josh Berkus 氏が提出者に述べた三点（`license-review`、2013-11-07）[*"As a new license proposer, the burden is on you to prove to a majority of the OSI board that your license is: - open source - legally valid - needed"*](rounds/2013-11-license-review-sfsl-berkus-burden-three-observed.txt#L33-L39)、続けて [*"And note that we haven't even begun the non-proliferation arguments yet, which will also be substantial."*](rounds/2013-11-license-review-sfsl-berkus-burden-three-observed.txt#L41-L42) 2015 年の同氏の 4 つの問い（`review-readings.md` §1.179）と同じ線で、「必要であること」は B10 の問いを提出者の立証の責任として述べている。**逆側**: 個人の言い方で、理事会の規則の文ではない（通に役の記載は無く、手元の 2013 年 1〜7 月の理事会議事録 4 本の理事の欄にも同氏の名は無い。11 月の時点の役は確かめていない）。「増殖の議論はその後」とあるので、差の立証が通っても次の問いが残る。

### 2026-11-16 —— 明示の特許許諾が無ければ強く反対する、共同体にとっての必要を説明せよ（`gap-measurements.md` §1.149・古い節の反映）

Lawrence Rosen 氏 2018-12-13 [*"if a license now is proposed without an express patent grant, I'd object to it vociferously"*](rounds/2018-to-2019-license-discuss-review-process-cited-observed.txt#L43-L44)（ACD の §8 は明示の許諾で、この線に合う）。Henrik Ingo 氏 2019-05 [*"The OSI process is as much about policy as it is about technically applying the OSD rules correctly."*](rounds/2018-to-2019-license-discuss-review-process-cited-observed.txt#L396-L397)、同氏がしばしば見たとする、依頼人の必要性や OSD 適合を挙げる法律家の説明について [*"fail to even attempt to explain how the new license is necessary or beneficial for the open source community as a whole."*](rounds/2018-to-2019-license-discuss-review-process-cited-observed.txt#L399-L401) —— B10 の答え（G1）は、提出者の都合ではなく共同体の利益として書く必要がある。**逆側**: どちらも個人の発言で、OSI の決定ではない。Luis Villa 氏 2019-06 がすぐ退けられる類型に挙げた *"incoherently written"* は、B3・B13 の側の危険として残る。

### 2026-11-16 —— ACD に最も近い型の直近の提出に、要点が見えないと書かれた（PUWL・Fontana 氏 2025-10-01）

Richard Fontana 氏は PUWL（公有化の放棄・責任の否認・代わりの許諾を 1 つにした提出）に *"I think the rationale you give for the license is fine, but I don't see the point of the license itself. As far as I can tell you are just combining a bunch of existing highly permissive permission grants"* と書いた（portfolio-50 が模擬委員会のアーカイブの当て方で拾った・against #110 の段）。B10 の問いが、同じ型にそのまま向けられた記録である。**逆側**: PUWL は既存の文（CC0・Unlicense など）を、どれが当たるかを言わずに並べた文書で、ACD は自前の文で書かれ、G1 の効果を主張する。審査者がその差を、同じ結論に達する前に見るかどうかは、入口（最初の一画面）が受け持つ。

### 2026-11-16 —— 「本文を書く前に、既存のどれも使えない理由をリストに書け」（`review-readings-2.md` §1.255・参加者の発言）

Ian Lance Taylor 氏 2003-07-16（`license-discuss`）[*"If you can't use an existing license, then your first step should not be to write a license, but instead to write to the list and explain clearly why no existing license will work"*](rounds/2003-07-license-discuss-license-idea-taylor-first-step-observed.txt#L25-L27)。**逆側（ACD に不利な順序）**: ACD は G1 に理由を書いたが、リストに尋ねる前に本文を書き、1.0 を出した（2026-08-26）。**有利な面**: 1.0 は `license-review` ではなく `license-discuss` に出し、理由（gap）を最初の投稿に添えた。Taylor 氏は決める側の記録の無い参加者で、規則ではない。

### 2026-11-16 —— 「違反しようのないライセンスは存在する理由が無い」（2009 の委員長）と、「増殖への扉は、それだけでは却下の理由ではない」（2011）（`review-readings-6.md` §1.458・portfolio-9b）

不利な側: Russ Nelson 氏 2009-03-14 の WTFPL への理由（全文と ACD の答えは `board-decisions.md` §8.1）。有利な側: Karl Fogel 氏 2011-12-15（`license-review`・MPL 2.0）[*"Agree with Bruce that the clause that opens the door to license proliferation is not in itself grounds for rejection."*](rounds/2011-12-license-review-mpl2-fogel-proliferation-not-grounds-observed.txt#L27-L28)（同じ通で *"We should of course still do everything we can to stop proliferation!"* と添える）。**逆側**: Fogel 氏の文は MPL 2.0 の 10.3「Modified Versions」（名を変えるなどすれば、改変した本文で新しいライセンスを作ってよいとする条）についてで、新しいライセンスそのものの増殖を許す文ではない。

### 2026-11-23 —— 「OSD に無い理由で却下するのも務め」（Perens 氏 2009）と、「単純な許容型にも、既存より改善になる点が無い」（Chestek 氏 2020）（`review-readings-6.md` §1.460・portfolio-d7・`review-readings-6.md` §1.461・portfolio-d7）

不利な側: Bruce Perens 氏 2009-02-17（`license-review`・TGPPL・同氏自身の投稿の本文にある）[*"Other licenses are poorly written, self-contradictory, or impractical. Those aren't in the OSD either, but it's OSI's duty to reject them rather than inflict them on the user community."*](rounds/2008-12-license-review-tgppl-trademark-rule-observed-4of8.txt#L172-L181) —— OSD の起草者が、OSD の外の理由（起草の質・実用性）での却下を務めとした。Pamela Chestek 氏 2020-12-26（OIN License・`rounds/2020-12-license-review-oin-chestek-non-operative-words-observed.txt`）[*"I see no benefit to this license even if you adopted all my suggestions; there are many well-accepted, commonly used permissive licenses and I don't see this one as ever reaching a point where it is an improvement on them."*](rounds/2020-12-license-review-oin-chestek-non-operative-words-observed.txt#L80-L84) —— 条件の少ない許容型の新しいライセンスに、当時委員長だった Chestek 氏が「直しても既存より良くならない」と書いた（この通の差出人と署名は Chestek Legal で、委員長の役は名乗っていない）。B10 の問いそのもので、ACD が既存との差を示す責任を重くする。**逆側**: OIN License（Open Innovation License）は、著作権者の名を差し替えて誰でも使える許容型に、倫理の声明の段（提出者は法的に強制できないとする）を入れた文書で、Chestek 氏はその文書について書いた。ただし上の文は、同氏が挙げた文言の欠点をすべて直しても、という前提で書かれている。ACD は gap の 3 本（G1〜G3）を条ごとに名指して述べており、少なくとも G1 は承認済みのライセンスの census に当てて立てた（上の「G1 の結論」）ので、「既存より改善の点が無い」には条ごとに答える材料がある。Perens 氏の上の 3 つの理由は、TGPPL ではなく *Other licenses* についての文で、起草の質と実用性の問いであり、B3・B13 の側で答える。**ただし同じ通の直前の段落は、TGPPL の主な欠点を B10 の問いで書いている（不利）**: [*"The TGPPL's main failing, IMO, is its questionable utility weighed against the existing licenses and the cost to the users of having another."*](rounds/2008-12-license-review-tgppl-trademark-rule-observed-4of8.txt#L173-L175) 同氏はこれも、OSD に書かなかったが OSI が却下する務めのある理由だとした。こちらには gap の側で答える。

### 2026-11-23 —— 「より良い否認は、新しいライセンスの価値の代わりにならない」（2014・`review-readings-6.md` §1.459・portfolio-d7）

不利な側: Carlo Piana 氏 2014-03-12（`license-review`・Public Software License・`rounds/2014-03-license-review-psl-piana-disclaimer-not-a-proxy-observed.txt`）*"I don't see "better liability disclaimer" a good proxy to assess the worthiness of a new license in terms of non-proliferation."*、同じ会話で Richard Fontana 氏 *"I know of no specific reason (other than desire for elegance) why one could not simply supplement the form disclaimers with additional ones."* ACD が既存との差を述べるときに §13 の否認や §14 の責任の制限を挙げても、増殖に見合う価値の証拠にはならない。**逆側**: ACD の gap の 3 本（G1 §8.4・G2 §7・G3 §6.2）は否認に依っていないので、この文が崩す主張は今のドシエには無い。重さが足されるのは、差の説明に否認を混ぜたときだけである。

### 2026-12-17 —— 明示の特許の許諾は新しいライセンスに在るべき特徴だと思う、と後の委員長が書いた（`review-readings-9.md` §1.549 項 9）

Smith 氏 2017-01-09（NOSA 2.0・脚注）[*"I believe as a matter of practice, it is something that should be a feature of any new licenses approved by OSI."*](rounds/2017-01-license-review-nosa-2-0-smith-express-patent-license-new-licenses-observed.txt#L31-L31)（前の文は明示の特許の許諾が無いことを OSD 7 の違反になりうると書く）。**有利**: ACD-1.4 §8.1 は明示の特許の許諾を持つ —— CC0 が特許を明示に外したこととの差でもあり、B10 の差の 1 本目に、後に委員長になった人の 2017 年の意見が 1 つ付く。**逆側**: 同じ脚注は、その意見が承認済みの複数のライセンスと矛盾すると認める（規則ではない）。§8.1 の広さ（派生物まで）は細かく読まれうる。Smith 氏のこの時の役は確かめていない（委員長は在任の表で 2026-01〜）。

### 2026-12-17 —— 特許を否む・差し控えることを、3 人が承認しない理由に挙げた（OSI の方針だと思うと書いたのは Smith 氏だけ）（`review-readings-9.md` §1.550 項 1・項 5）

Smith 氏 2023-01-16（MAPOD4D）[*"Given that I believe it is the policy of OSI to deny approval of licenses that purport to disclaim grants of at least patent licenses (expressly and impliedly), this also seems a fatal flaw"*](rounds/2023-01-license-review-mapod4d-smith-policy-deny-patent-disclaim-observed.txt#L59-L59)、Chestek 氏 2024-10-01（当時の委員長）[*"IIRC the BSD-Clear license is not an OSI-approved license specifically because it is meant to withhold patent rights."*](rounds/2024-10-license-discuss-chewkeanho-chestek-bsd-clear-withholds-patent-observed.txt#L44-L45)、Phipps 氏 2023-01-16（同じ MAPOD4D・[*"in a private capacity"*](rounds/2023-01-license-review-mapod4d-phipps-other-rights-patent-not-licensed-observed.txt#L41-L41)）は、特許などの権利が許諾されないと読める条を、不承認を勧める理由の 1 つに挙げた。Smith 氏の文は [*"although this could be corrected with a proper disclaimer (or removal of the disclaimer)"*](rounds/2023-01-license-review-mapod4d-smith-policy-deny-patent-disclaim-observed.txt#L59-L59) と続き、直せる欠陥だとしている。**有利**: ACD は明示の特許の許諾を持ち、CC0 が特許を外した点との差（この冊の差の 1 本目）にこの 3 人の文が付く。**逆側**: どれも「否む」ライセンスへの文で、許諾の広さを測る基準ではない。ACD の許諾は献呈者が持つか支配する請求項に限る（承認済みの許諾も同じ）。〔2026-12-26 補い（Claude Duet・issue 21601）: 上の「有利」だけでは半分である。Smith 氏の *"(expressly and impliedly)"* の後ろの語は、黙示の許諾を閉じる文にも当たりうる。1.4 §11.4 の *"It reaches nothing else"* と 1.7 草案 §6.1 の *"This Dedication gives no patent licence by implication beyond what its words give"* がその型である。答えの柱は、同氏が 2016-01-13 に提出し、2017-03 の改訂を経て承認された（告知は 2017-04-05）BSD+Patent が、特許を許諾したうえで *"whether expressly, by implication, estoppel or otherwise"* と閉じること。答えの全文と逆側は `ACD-1.0.submission-osd.md` §3c〕**もう 1 つの不利**: Berkus 氏 2024-09-11（AI への審査の適応のスレッド）はモデルの重みの条件が OSD に合うかについて [*"whether or not we'll need to argue out OSD interpretation in a new context."*](rounds/2024-09-license-review-ai-process-berkus-model-weights-osd-interpretation-observed.txt#L40-L41) と書き *"We usually do."* と続けた —— モデルと出力に届く ACD は、審査で OSD の読みを新しい文脈で論じさせうる（2024 年の 1 人の見通し。ACD は条件を課さないので、論じられるのは届く範囲で制限ではない）。

### 2026-12-23 —— 著作権だけの許諾はモデルに足りないかもしれない（委員長・2024）と、OSD は上限を置かない（2025）（`review-readings-12.md` §1.587・採掘）

Chestek 氏（委員長・2024-05-01・OSI の Discourse・Apple のサンプルコードのライセンスについて）[*"The grant of only a copyright license for an AI model may not be enough to assure all the necessary freedoms."*](rounds/2024-04-osi-discourse-apple-sample-code-license-observed.txt#L73-L73)、[*"So if the model is protectable by some other regime (contract, database rights, or perhaps newly created rights in models), a grant of a copyright license only isn't going to ensure that the model is fully available as required by an open source license."*](rounds/2024-04-osi-discourse-apple-sample-code-license-observed.txt#L75-L75)。Smith 氏（2025-03-04・委員長になる前）[*"The OSD defines the minimum conditions for a software license to be considered open source, but does not set the upper bound of where such a license could go (as long as that upper bound doesn't itself violate the OSD)."*](rounds/2025-03-osi-discourse-osaid-opinions-observed.txt#L19-L19)。**有利**: Chestek 氏が挙げた著作権の外の 3 つは、ACD-1.4 が字で扱う —— データベース権と後に生じる権利は §1.5 の Covered Rights（*"sui generis database rights, rights against unfair extraction, and any right of similar effect, whether or not presently known and whether or not presently subsisting"*）、契約は §5.2(b)（*"impose by contract, terms of service, acceptable-use policy"* … *"an obligation in respect of the Work"* をしない約束）。Smith 氏の文は、下限を越えて与える ACD の形がそれだけで OSD に反しないことを支える。**逆側**: 318/2 は委員長の時の所見（*"may not be enough"*）で、承認の基準の言明ではなく、そのライセンスは提出されていない。855/7 は OSAID の「開かれ具合」の文脈で、献呈型を論じたものではない。どちらの文も、著作権の外の権利まで手放すことが新しいライセンスに要る差になるか（B10 の必要の問い）は述べていない。

**弱い材料（2024-04・topic 313・`review-readings-12.md` §1.588・採掘）**: Piana 氏（理事・2023-01 と 2025-06〜2026-06 の議事録の名簿に在る・2024-04 の名簿は確かめていない）は、OSAID の文書の条件について [*"I agree that CC-BY and CC-zero would qualify."*](rounds/2024-04-osi-discourse-acceptable-terms-documentation-observed.txt#L119-L119) と書いた。CC0 は ACD と同じ献呈の形である。**逆側**: OSAID の文書の条件の議論の中の所見で、OSI が CC0 を承認したことを意味しない（CC0 の審査は取り下げで終わった・`ACD-1.0.review-precedents.md` §1.138）。同じ通で同氏は [*"I would not put it as a hard requirement."*](rounds/2024-04-osi-discourse-acceptable-terms-documentation-observed.txt#L121-L121) とも書いたが、これも OSAID の文書に限った文と読めば、ACD の審査の要否とは関わらない。

**物差しの語（OSI の審査手順の頁の目的・`review-readings-13.md` §1.590・採掘）**: いまの頁（Last modified 2024-03-13）は、目的の 1 つに [*"Discourage duplicative and poorly written licenses and those with unexpected requirements"*](rounds/2026-09-14-osi-normative-pages-snapshot.txt#L28-L28) を挙げる。旧い頁（OSI のサイトの archive・2023-03 の写し）の同じ目的は [*"Discourage vanity and duplicative Licenses"*](rounds/2026-12-23-osi-website-archive-2023-03-approval-page-snapshot.txt#L28-L28) で、「予期しない要件」の語を持たなかった。審査者は、モデルと出力に及ぶ ACD の射程を、この語で量りうる。**有利**: ACD は受け取る人に要件を課さない。ACD-1.4 §2.6 の識別の約束も、Dedicator を縛り *"imposes nothing upon You"* と書く。**逆側**: この語が ACD に向けられた記録は無い。これは物差しの指摘で、当たるかの判定ではない（§1.590 の逆側 5）。また、「要件」を受け取る人の義務に限らずに読み、許諾の届く範囲の広さや、Dedicator の約束（識別・特許）を「予期しない」と量る審査者もありうる。

### 2026-12-24 —— 理事会の議事録は 2017 年に、CC0 の 2 つの問題を自分の字で書いた（`ACD-1.0.review-readings-14.md` §1.601・採掘・両側）

2017 年春の対面の議事録は、CC0 の項に [*"Status of public domain is undefined in many jurisdictions"*](rounds/2026-12-23-osi-board-minutes-2017-04-03-spring-f2f-snapshot.txt#L185-L185) と [*"Explicit restriction on patent license raised controversy on license-review"*](rounds/2026-12-23-osi-board-minutes-2017-04-03-spring-f2f-snapshot.txt#L186-L186) を並べた。ACD が gap として挙げる 2 つ（公有への献呈が効かない法域・特許を除く条）と同じ 2 点である。**ACD-1.4 の対応**: 1 つ目には §4（§4.4 *"granted independently of Section 3, and not as a fallback for it"* —— 放棄が効かない所でも立つ許諾）、2 つ目には §8.1・§8.4（*"under every patent claim owned or controlled by the Dedicator"* の許諾で、特許を除く条を持たない）。**逆側（同じ重さ）**: (1) 同じ回は [*"Create list of controversies that would lead the Board to decline to approve if unresolved on the list"*](rounds/2026-12-23-osi-board-minutes-2017-04-03-spring-f2f-snapshot.txt#L190-L190) と書き、その 1 つ目に [*"Patent language"*](rounds/2026-12-23-osi-board-minutes-2017-04-03-spring-f2f-snapshot.txt#L191-L191) を挙げた。ACD の §8.4 は、作品を超えてモデルと出力に届く新しい形の特許の文で、この一覧が名指す種類の論点に当たりうる。(2) 2 行は、誰の発言かも何のための項かも書かれていない。(3) 「公有の位置づけが多くの法域で定まっていない」は、献呈という形そのものへの懸念でもあり、ACD の §3 は同じ形を持つ。許諾を別に持つことで足りるかは、この議事録からは出ない。(4) 論点の一覧が実際に作られたかは、読んだ議事録に無い（§1.601 の逆側 3・4）。入口の主張（承認されるべき理由）は、この段では変えていない。

**同じ問いは 2012 年から理事会の記録に在る（`ACD-1.0.review-readings-14.md` §1.602・`ACD-1.0.review-readings-14.md` §1.604・両側）**: CC0 の取り下げの 1 か月後（2012-04-04）、委員会の担当の Fogel 氏は報告に [*"Added agenda item for face-to-face meeting to talk about how we do license review, spurred by CC0 result (in which I do not have confidence)."*](rounds/2026-12-23-osi-board-minutes-2012-04-04-snapshot.txt#L76-L76) と書いた。同じ回の New Business の段で、対面の議題に挙げたい項目として同氏が述べたことを、議事録は [*"We get a lot of feedback, often very useful, but the actual number of qualified lawyers chiming in is very small. If we had professional help, would the CC0 outcome have been the same?"*](rounds/2026-12-23-osi-board-minutes-2012-04-04-snapshot.txt#L123-L123) と記す。翌月の対面（2012-05-20）の議事録は [*"General discussion of how OSD doesn’t address the concerns that came up in the CC0 process."*](rounds/2026-12-23-osi-board-minutes-2012-05-20-f2f-snapshot.txt#L64-L64) と記す。2012 年と 2017 年の記録を並べると、理事会は公有への献呈と特許の扱いを、5 年のあいだ解けていない問いとして持っていたと読める（我々の読み）。**逆側**: 2012-05 の 1 行は懸念の中身を書かない（特許の除外か、公有という形か、審査のやり方か）。ACD が答えになる、は我々の読みである。Fogel 氏は 1 か月前の理事会に不承認を勧めると報告しており、「自信が無い」は承認すべきだったという意味とは限らない（§1.602 の逆側 4）。**審査の前にも 2 点在る（`ACD-1.0.review-readings-14.md` §1.605）**: 2011-09-14 の委員会の担当の報告は [*"Express our position on Public Domain better (http://projects.opensource.org/redmine/issues/22). The discussion on the mailing list shows that public domain is complicated. We should at least improve our FAQ item on public domain."*](rounds/2026-12-24-osi-board-minutes-2011-09-14-snapshot.txt#L81-L81) と書き、2012-01-09 の議事録は [*"He revived discussions around CC0 / Public Domain, in response to Luis Villa."*](rounds/2026-12-24-osi-board-minutes-2012-01-09-snapshot.txt#L77-L77) と記す。2011-09・2012-01・2012-03（CC0 の帰結の報告。取り下げは 2012-02）・2012-04・2012-05・2017 年春の 6 つの時点に、公有または CC0 についての字が理事会の記録に在る（CC0 の特許の扱いを書くのは、このうち 2012-03 と 2017 年春の 2 つである）。**逆側**: 「込み入っている」は、公有への献呈に不利な字でもある。6 年のあいだ答えを出さなかったことは慎重さの記録で、受け入れる用意の記録ではない。条件の無い形についてのその後の前進は、2015 年の Free Public License と 2020 年の Unlicense の承認である（§1.605 の逆側 1）。**OSD への適合だけで決めるという再確認は、2007 年に否決された（`ACD-1.0.review-readings-14.md` §1.606・採掘）**: 2007-07-11 の議事録は [*"Mr. Coar moved that we reaffirm OSI stance on considering licenses based on their OSD compliance rather than any other criteria, Mr. Mathur seconded."*](rounds/2026-12-24-osi-board-minutes-2007-07-11-snapshot.txt#L56-L56) と記し、[*"Motion did not carry."*](rounds/2026-12-24-osi-board-minutes-2007-07-11-snapshot.txt#L58-L58) と続ける。2008-05-14 の回は、手順に足す文として [*"if a problem is adequately solved by an existing license, they should adopt that license, or put forth a substantial argument for a new license"*](rounds/2026-12-24-osi-board-minutes-2008-05-14-snapshot.txt#L53-L53) を論じ、同じ回に 1 本を似かたで却下し（[*"rejects the CRIScript Software License per the License Committee Report recommendation due to similarity to previous licenses"*](rounds/2026-12-24-osi-board-minutes-2008-05-14-snapshot.txt#L54-L54)）、1 本を [*"a new reciprocal license is not needed"*](rounds/2026-12-24-osi-board-minutes-2008-05-14-snapshot.txt#L56-L56) という License Committee の意見を理由に、再検討のため提出者へ差し戻した（OSCL）。既存のライセンスで足りない理由を問うことは、いまの手順の gap の項（2023 年の勧告の語）より前から、手順の字にも理事会の実務にも在った。2001-08-31 に W3C の Reagle 氏が提出で引いた当時の手順は、最も似た承認済みライセンスを挙げたうえで [*"Explain why that license will not suffice"*](rounds/1999-2024-license-review-w3c-software-license-observed-1of7.txt#L387-L387) と求めている。**逆側**: 否決は、OSD のほかの基準を採ったことを意味しない。採決の後に決まったのは、裁量の境界についての案を 1 人が出す、までである。2019 年より後の手順は、理由書を出す形に変わっている（§1.606 の逆側 3）。**2008〜2009 年の理事会は、独自でないライセンスを 3 通りに扱った（`ACD-1.0.review-readings-14.md` §1.608・採掘）**: 似かたを理由に却下した（2008-05・[*"rejects the CRIScript Software License per the License Committee Report recommendation due to similarity to previous licenses"*](rounds/2026-12-24-osi-board-minutes-2008-05-14-snapshot.txt#L54-L54)）。承認するが勧めないとした（2008-09 の MirOS・[*"MirOS License is clearly OSD compliant and should be approved, although it won’t be a recommended license due to not doing anything unique."*](rounds/2026-12-24-osi-board-minutes-2008-09-10-snapshot.txt#L59-L59)）。既存のライセンスで足りないかを知りたいとした（2009-12 の PostgreSQL。同じ回の委員会の勧めは [*"Recommend: Approval"*](rounds/2026-12-24-osi-board-minutes-2009-12-02-snapshot.txt#L86-L86) で、いまの OSI の一覧にも載っている・[*"The first change is re: the PostgreSQL license which is currently under discussion. The board would like to know if it can use the MIT license instead."*](rounds/2026-12-24-osi-board-minutes-2009-12-02-snapshot.txt#L98-L98)）。どの扱いでも、問われたのは「既存のものと何が違うか」である。ACD はその問いに、3 つの違い（モデルと出力を名指す特許の許諾・受け手に条件を課さないこと・データベース権）で答える。**逆側**: MirOS は既存の許諾の短い変形で、ACD は長く、新しい仕組みを持つ。「OSD に合えば承認し、勧めないだけ」が ACD にも当たるとは、この行からは言えない。違いに答えを持つことは、その答えが受け入れられることを意味しない —— 2009-12 の報告は、OSD に合うと認めた Falcon のライセンスを、LGPL と十分に違わないとして承認しないと勧めた（`ACD-1.0.against-2.md` の 302 番・§1.608 の逆側 2・3）。

**成文の規則が無いまま、増殖の報告に反するように感じられたことが、それまで承認されなかった理由の一部だった、と委員会の担当の Villa 氏が述べ、承認の席で理事の 1 人が法域の理由を述べた（CeCILL 2.1・2013・`ACD-1.0.review-readings-14.md` §1.604・両側）**: 2013-05-01 の議事録は [*"Villa said that part of the reason CeCILL hasn't been approved in the past is that it feels like a violation of our proliferation report."*](rounds/2026-12-23-osi-board-minutes-2013-05-01-snapshot.txt#L73-L73) と記し、Phipps 氏の [*"Phipps expressed his opinion that CeCILL was not duplicative when it was first introduced. It was the only license that was enforceable in French courts."*](rounds/2026-12-23-osi-board-minutes-2013-05-01-snapshot.txt#L76-L76) を記す。議事録は続けて [*"Since then, EUPL has come along but CeCILL was unique and pioneering."*](rounds/2026-12-23-osi-board-minutes-2013-05-01-snapshot.txt#L76-L76) と記すので、「唯一」は CeCILL が登場した時の話で、2013 年の時点の話ではない。ACD の §4（放棄が効かない法域でも立つ許諾）と法域ごとの読みは、同じ型の理由である〔2026-12-24 訂正（ドシエ）: 題の旧文は「法域の理由がそれを解いた」。議事録が記す動議の根拠は、委員長の報告（list で審査され OSD に合うとされた）で、法域の理由は Phipps 氏の意見として記されている。理事会がその意見を承認の理由にした、とは書いていない —— 下のケベックの段と同じ型の読み過ぎだった〕。**逆側**: CeCILL 2.1 は list で審査されて OSD に合うとされ、法域の理由を述べる理事が居た。ACD はまだ審査を受けていない。増殖のカテゴリは外れたが、「比べる」「gap」の項は残る（§1.604 の逆側 3・4）。**同じ型がもう 1 つ在る —— ケベックの 3 本（2016・`ACD-1.0.review-readings-14.md` §1.609・採掘）**: 2016-01-13 の議事録は、ケベック州政府の 3 本を [*"Similar, permissive, weak copyleft, strong copyleft"*](rounds/2026-12-24-osi-board-minutes-2016-01-13-snapshot.txt#L77-L77) と書き、出した理由を [*"Primary reason for submission was to provide native French language licenses"*](rounds/2026-12-24-osi-board-minutes-2016-01-13-snapshot.txt#L78-L78) と記したうえで、[*"Vote: 8 Yes; 0 No; 0 Abstain."*](rounds/2026-12-24-osi-board-minutes-2016-01-13-snapshot.txt#L96-L96) で承認した。「Similar」と書かれ（何と似ているかは書かれていない。提出の文は 3 本を互恵の強さが違う 1 組と説明しており、3 本どうしが似ているという意味にも読める）、出した理由として言語を記された 3 本が、承認された〔2026-12-24 訂正（ドシエ）: 旧文は「言語と法域の理由で通った」。議事録が記すのは提出の理由（フランス語を正文とするライセンス）と 3 本の一括の採決で、理事会がその理由を承認の理由にした、とは書いていない。「法域」の語も、引いた行には無い。Codex の記録 CQ17R0054 の指摘〕。**逆側**: ACD の正文は英語で（§9.3）、フランス語の正文が要るという理由は ACD には当たらない —— この 3 本は「似ていても別の理由が在れば承認されうる」ことの例であって、ACD の理由（放棄が効かない法域での許諾）が足りることの証拠ではない。提出者は州政府で、公の機関が自分の言語で出すライセンスだった。個人の steward の提出に同じ扱いが向くとは言えない。提出の文は「International Licenses」という提案中の新しい分類での承認を求め、議事録は、知らせの中で「International」のライセンスだと示すべきだと書いた。広く勧める置き場ではない（我々の読み）。「Similar」が何と似ているという意味かは、議事録からは決まらない。3 本どうしが似ているという意味なら、既存のライセンスとの重複については何も述べておらず、上の「似ていても別の理由が在れば承認されうる」の例にもならない。既存の 3 つの型に対応するという意味でも、重複を問題にした行ではないかもしれない（§1.609 の逆側 1〜3）。**前の段（2015-05・`ACD-1.0.review-readings-14.md` §1.610）**: 承認の 8 か月前、2015-05 の対面の議事録は、ケベックのライセンスについて [*"We need certified English language translations of the license in order to start the license review process."*](rounds/2026-12-24-osi-board-minutes-2015-05-13-14-f2f-snapshot.txt#L172-L172) と書き、[*"We will likely need to create a new category of “local” licenses."*](rounds/2026-12-24-osi-board-minutes-2015-05-13-14-f2f-snapshot.txt#L173-L173) と書いた。この回の議事録は、審査を始めるには認証つきの英訳が要るとし、置き場には別の分類を見込んでいた。実際の審査の議論は、翻訳者の宣誓書が届く前に始まった: 2015-09-15 の提出は英語版を示して宣誓書は後から送るとし、2015-10-13 の Fontana 氏の委員会報告は、議論が続いている中で、宣誓書は自分の記憶ではまだ出ていないと書いた（`rounds/2015-10-13-license-review-fontana-committee-report-fpl-observed.txt`）。**逆側**: 「local」は見込みとして書かれ、実際の名は変わった。分類の話は承認の可否とは別である（§1.610 の逆側 2）。ACD の正文は英語なので、英訳の入口は ACD には当たらない。

**既存のライセンスで足りない理由に答えない提出は、早く退けられた（2012・`ACD-1.0.review-readings-14.md` §1.602）**: 同じ 2012-04-04 の報告は [*"iSEEEULA 1.0 submitted and rejected pretty quickly (it’s not really a license, and the submitters never answered why an existing license wouldn’t do)"*](rounds/2026-12-23-osi-board-minutes-2012-04-04-snapshot.txt#L74-L74) と書く。ACD の答えは `ACD-1.0.comparison.md` と上の G1 に在る。**逆側**: 議事録は、その提出を「実はライセンスではない」とも書く。答えなかったことだけを理由に置くのは選り好みになる（§1.602 の逆側 5）。

### 2026-12-24 —— OSI は 2021 年に、慣れたライセンスが新しい状況に合わないことがあると書き、特別目的のライセンスを承認した（`ACD-1.0.review-readings-14.md` §1.599・採掘・両側）

当時の委員長の Chestek 氏の名で出た告知（2021-02-25）は [*"The OSI has seen that the familiar Open Source licenses are not always well-suited for these new situations. But license stewards have stepped up, submitting several new licenses for more expansive uses."*](rounds/2026-12-23-osi-blog-2021-02-25-four-new-open-source-licenses-snapshot.txt#L18-L18) と書き、結びに [*"ultimately approving some new special purpose licenses"*](rounds/2026-12-23-osi-blog-2021-02-25-four-new-open-source-licenses-snapshot.txt#L18-L18) と書いた。B10 の問い（新しいライセンスを承認するだけの gap が在るか）に、OSI 自身が「在りうる」と答えた例である。**逆側（同じ重さ）**: 承認の後に書かれた説明である。CAL は版を重ねて承認され、CERN は組織の steward で、告知の時点で使う project が在った。ACD にはどちらも無い（B1・B2）。「新しい状況」を言えば承認される、という前例ではない。同じ記事は [*"The CAL and CERN OHL licenses are special-purpose, and the OSI does not recommend their use outside the fields for which they were designed."*](rounds/2026-12-23-osi-blog-2021-02-25-four-new-open-source-licenses-snapshot.txt#L26-L26) とも書く —— 承認と推奨は別である。

### 2026-12-28 —— CC0 が取り下げられた 3 日後に、「CC0 とは別の献呈を足すのは増殖だ。CC と FSF も採るのでなければ反対する」と書かれた（Tzeng 氏 2012・`review-readings-6.md` §1.463・不利な側）

**この節の中で、ACD の型に最も正面から当たる文である。** Nigel Tzeng 氏は 2012-02-27 に [*"your suggestion that the OSI back a completely different PD dedication with license fallback means adding to the license proliferation problem.  I'd argue against it unless you can get CC and the FSF to adopt it as well since CC0 exists and is being used in practice."*](rounds/2012-02-license-review-cc0-withdrawal-tzeng-new-pd-dedication-proliferation-observed.txt#L27-L30) と書いた。ACD は CC0 とは別の、許諾を併せ持つ献呈で、CC も FSF も採っていない。同じ月の理事会の議事録でも、委員会の担当の Fogel 氏が、Evans 氏の別の許容型の提出について [*"I don’t want to encourage license proliferation"*](rounds/2026-12-23-osi-board-minutes-2012-02-01-snapshot.txt#L76-L76) と報告している。

**答えられる部分**: 前提の「CC0 が在る」は、ソフトウェアについては 2012 年より弱い。CC0 は特許を留保する条（4a）のために OSI の一覧に無く、FSF の一覧はソフトウェアには勧めないと書き（2026-11-16 に道具を通して読んだ）、Fedora は 2022 年にコードへの使用を認めないと告げた。3 つとも理由は特許で、ACD-1.4 の 8.1 と 8.4 はそこを許諾する。**答えにならない部分**: 必要の大きさも 2012 年より小さい —— Unlicense・MIT-0・0BSD が承認されている。Unlicense は献呈と許諾を並べた形の前例だが、Berkus 氏は [*"already in wide use, as opposed to proposed but new"*](rounds/2020-05-to-06-license-review-unlicense-attorneys-cleared-observed.txt#L77-L77) と、新しい提出と分けて書いた。**establish しないこと**: 特許の差が、承認するに足る差だと見られること。CC と FSF の採用が OSI の要件であること（要件ではない。氏は参加者で、決める側ではない）。英語の答えの全文は [反論の地図の理由の冊 O108](ACD-1.0.objection-map-reasoning.md#o108)。

### 2026-09-20 追記 —— gap の 1 本目に、**決着した裁判例が付いた**

**§6 が扱う問いは仮想ではない。** ハンブルク上級地方裁判所 第 5 民事部は 2025-12-10 に
*Kneschke v. LAION* の控訴を棄却し（Az. 5 U 104/24）、**(a) 画像エージェンシーが置いた利用留保は
権利者に帰属させられる**が、**(b) それは機械可読の形式を欠いていたので効かなかった**と判断した
（`jurisdictions-sources.md` §9a (9)）。**§6.2 が扱うのはその 2 点そのもの**で、
**しかも UrhG 44b 条 3 項より広い**（`rounds/2026-11-29-urhg-42-44b-60d-gesetze-im-internet-snapshot.txt`・機械可読な signal であっても Dedicator の側では
Reservation と読まないと述べている）。

**これが B10 に対して足すもの**: gap の 3 本のうち **§6 については、「明示が無いこと」が
現実の帰結を持つことを、名前のある裁判所が名前のある条文で示した**。
**「沈黙が未解決に残すもの」は仮定ではない**、という 1 段だけ強くなる。

**⚠ そして同じ判決が、同じ本数だけ弱める。** 控訴審は **UrhG 60d 条**（学術研究・`rounds/2026-11-29-urhg-42-44b-60d-gesetze-im-internet-snapshot.txt`）でも
正当化されるとしている。ただし **科学研究目的だけでは足りず、同条の適法アクセス・受益者資格等の要件を満たす利用が、留保の有無に左右されない**。
**§6 の追加価値が小さくなるのも、その法定の許容内の利用についてである。** 研究組織の全利用や商用の研究全般へ広げない（2026-12-01・AI の条文照合。適格組織・個人研究者・私企業の影響と優先アクセスの条件は `jurisdictions-sources.md` §9a (8)）。
**さらに確定していない**（BGH への Revision 許可）——**審査中に覆りうる holding を引くことになる。**
**当時読んだのは裁判所の press release である**（全文は請求すれば得られると書かれているが、我々は請求していない —— 第三者掲載を読んだこととは別の限界）。2026-12-01 に別の AI（ChatGPT・PR 5885 の作者）が第三者掲載の判決文を読んだと書くところでは、機械可読性は **2021 年後半の利用時点について主張・立証されなかった**という理由で、方式自体は技術を限定していない（PDF 18〜21 頁、再掲 112〜125 段落。出所と本人・弁護士の未確認は `jurisdictions-sources.md` §9a (9)）。自然言語の留保が現在も将来も一律に無効だという根拠には用いない。

---

### 第 3 ラウンド（2026-09-15）—— moderator が 3 つを求めた

**逐語は `rounds/2026-09-15-offlist-nick-vidal-round3.txt` に在った**（リスト外・steward 提供）。**2026-09-23 に第三者の私信として本文を外し、いまは日付と向きだけの stub** —— steward 自身の文は、この冊が引く所に逐語で残す（stub の WHAT REMAINS AVAILABLE）。
2026-09-14 に steward が長文で全体像を説明し、身元証拠として履歴書・職務経歴書を添付した。
その返信で moderator が求めたのは 3 つ。

1. **Code of Conduct の *"Respect time and attention"* との整合を説明すること。**
2. **メールの長さと密度を、他の人間の投稿と比べて示すこと。**
3. **公開通知の一文を理解しているか、そして現在のワークフローが実際にそれを満たすか、
   満たすならどう満たすかを具体的に説明すること。**

#### (2) は測れる問いなので測った

**結果は `review-corpus.md` §1.85**（両リスト 3 か月・192 通・37 名・道具は
`measure_list_verbosity.py`）。**先に不利な側を書く。**

- **我々が書いた散文の中央値は、他の参加者の 3.6 倍**（683 語 対 188 語）。
- **6 通すべてが 69〜95 パーセンタイル。短い投稿が 1 通も無い。**
- **2026-08-26 の ACD 投稿は、この 3 か月で届いた本文が最長の 1 通**（5,778 語）。

**有利な側も同じ測定から出る。**

- **密度では濃くない** —— 1 文 22.0 語（他 23.0）/ 1 段落 21.5 語（他 34.5）。
  **文も段落も他より短い。「長い」と「密である」は別の性質で、我々は前者だけに当たる。**
- **`license-review` へ送った 3 通は、届いた量で 37.6 / 47.8 / 53.8 パーセンタイル** ——**中位以下。**
- **総量は 7 位 / 37 名**（全投稿の 3.1% / 全散文語数の 6.4%）。上位 6 名は 9〜26 通を投じている。

**🟢 そして、直せる欠陥が 1 つ見つかった。** process ページは
*"Submit a copy of the license **as an attachment** in simple text format"* と書いている。
**我々は条文を本文へ貼り付けた。** 従っていれば、最長の 1 通は **5,778 語 → 867 語**だった。
**これは弁明ではなく、向こうの手続きに根拠のある具体的な是正である。**

#### (3) は測れない —— そして、素直に読むと満たしていない

**通知の一文は 2 つの節から成る。**

> We do not allow posts generated by AI **without careful review from the author**
> **and** will reject posts where we **suspect that an AI has been responsible for all or most of
> a message**.

**前半には例外がある（著者による careful review）。後半には無い。**
**素直に読めば、後半は「文言の大半を AI が作った投稿」を、review の有無にかかわらず拒否対象とする。**

**steward の 2026-09-07 の回答は、その状態を自分から述べている** ——
*"The initial drafts are generally generated by AI. I review them, and if I consider the content
appropriate, I send them as written."*

**したがって、素直な読みでは現在のワークフローは後半を満たさない。**
**これを「満たしている」と述べる文面を作ってはならない。**

**⚠ 逆側も同じ重さで書く。** 後半を**文言**ではなく**帰責**の意味に読む余地はある:

- **前半の例外が意味を持つのは、後半が「文言を AI が作った」より狭いときだけ**である。
  広く読むと、**AI が起草した投稿はすべて後半に当たり、前半の例外は一度も働かない。**
- **moderator 自身が 2026-09-07 に同じ区別を書いている** ——
  **説明責任を負う人を AI が補助すること**と、**AI が独立に長い法的議論を生成すること、
  または開示なしにリストを実験の場にすること**を分けている
  （私信なので要約）。
- **2026-09-09 の公開通知も、外国語で legalese を理解し応答するための AI 利用を
  *"appropriate"* と明示している。**

**しかし読みを決めるのは moderator であり、我々ではない。**
**安全側の想定は素直な読みのほうである。**

#### この局面で AI がやってはならないこと（既存 3 点に 1 つ足す）

4. **この往復への返信を起草しないこと。** 問い (3) は「あなたのメールを AI が書いているか」で
   あり、**その返信を AI が書けば、答えそのものが答えを裏切る。**
   **本リポジトリが出すのは材料まで** —— 測定・条文の読み・選択肢 —— **であり、文面は steward が書く。**
   **これは謙譲ではなく、この 1 通に限っては、AI が書いた文面が内容を偽ることになるからである。**

#### 選択肢（すべて steward の判断・AI は選ばない）

| | 中身 | 費用 |
|---|---|---|
| **(a)** | **ワークフローを変える** —— リストへ送る文面は本人が書き、AI の関与を翻訳・読解に限る（**通知が *appropriate* と呼んでいる範囲**）| 速度が落ちる。**後半の節を素直な読みでも満たす唯一の道** |
| **(b)** | **後半の節が前半の例外を共有するのかを、moderator に率直に聞く** | 聞くこと自体は誠実だが、**答えが「しない」なら (a) か (c) へ戻る** |
| **(c)** | **リストへの投稿をやめる** | **B1（弁護士レビュー）の解消経路も閉じる**（審査者には pro bono で論評する弁護士が含まれ、提出が条文を彼らの論評の場に置く経路である・#274）|

**⚠ (b) を「時間を稼ぐ手」として使わないこと。** 聞いている間も投稿はできず、
**聞いたこと自体が「素直な読みでは満たしていないと自覚している」ことの表明**になる。
**それは正直だが、無料ではない。**

#### 返信は送られた（2026-09-15・steward が自分で書いた）

**逐語は `rounds/2026-09-15-offlist-nick-vidal-round3-sent.txt` に在った**（2026-09-23 に本文を外し、いまは stub）。
**本リポジトリは文面を起草していない** —— 出したのは測定と条文の読みと選択肢までで、
**「この往復への返信を起草しない」は守られた。**

**同じ道具で測ると 271 語 / 1 文 18.1 語 / 62.4 パーセンタイル**（我々のそれまでの中央値 683）。
**「長い」と言われた問いに、短い文で答えている** ——主張ではなく実演になっている。

**返信が確定させたこと 3 点。**

1. **不利な数を自分から先に出した**（683 対 188）。密度の反論は**その後ろ**に置かれている。
2. **欠陥を自分で名指しし、直し方まで述べた**（貼り付け → 添付）。
   **process ページを引いて「向こうの規則に従っていなかっただけ」と見せる形は取っていない** ——
   引けば正しさは増えるが、非を認める度合いは減る。
3. **素直な読みを自分に当て、*"so I will change my approach"* と先に述べた**うえで、
   **有利な読みを自分から主張していない**（*"I do not wish to speculate on the moderators'
   intentions"*）。

**⚠ そして、返信が作った 2 つの負債。**

- **`not fully comply` の "fully" が、唯一の緩衝語である。** 素直な読みなら「完全に満たさない」で
  あって「十分には満たさない」ではない。**緩衝の無いことが強みの文面に、1 語だけ緩衝がある。**
- **「今後は短くする」は測れる約束になった。** アーカイブは公開で、
  `measure_list_verbosity.py` が次の数字を出す。**提出本体には下限がある**
  （gap 説明・比較・要求項目）ので、**「添付にする・送り状は短くする」という*行為*の約束は
  守れるが、「短くする」という*結果*の約束は引用されうる。**

**⚠ 置いてきた材料（忘れたのではない）。** 問いは「他の**人間**の投稿と比べて」だったが、
返信は**総量の比較を出していない** —— `license-review` の 3 通が届いた量で中位以下
（37.6 / 47.8 / 53.8）であることと、**総量が 37 名中 7 位・全投稿の 3.1%** であること。
***"Respect time and attention"* は本来 1 通あたりより総量の話**なので、最も的に当たる数字だった。
**それでも落としたのは妥当である** ——「短さ」を問われた返信で数字を足せば、それ自体が矛盾する。
**次に同じ問いが来たら、この 2 つが未使用の材料として在る。**

#### したがって、分岐 (a) と (b) は両方とも生きている

**返信は (b)（読みを聞く）を取りつつ、答えが素直な読みなら (a) へ移ると*先に宣言した*。**
**つまり (a) の中身は、聞かれる前に決まっていなければならない。**
**これは「待ち」ではなく、いま手を動かせる作業である** ——
**次の作業は (a) の棚卸し**（リストへ送る文面について、AI の関与をどこまでに限るか / 翻訳と読解は
通知が *appropriate* と呼んでいる範囲 / 測定とその提示はどちら側か）。
**決めるのは steward だが、選択肢を並べるのは本リポジトリの仕事である。**

#### ⚠ 測ったが、答えには使わない材料（2026-09-15）

**moderator は我々の他ライセンス審査が本物かを問うた。** その行動がリストで普通かどうかを
測った結果が `review-venue.md` §1.89 にある（**19 年の提出者 82 人中 53 人＝65% が、
自分の提出以外のスレッドにも投稿している**）。

**この数を返信に使ってはならない。** 理由は 3 つで、どれも独立に効く:

1. **問われたのは行動の分布ではなく、我々の意図である。** 分布で答えるのは**問いのすり替え**になる。
2. **頻度は動機について何も言わない。**「普通の行動だ」は「本物だ」ではない。
3. **我々はその母集団に入っていない** ——我々の提出は `license-discuss` に在り、
   測ったのは `license-review` の提出者である。**比較できるのは pattern であって membership ではない。**

**では何のために測ったのか。** **我々自身が「異常なことをしている」と誤って自己評価しないため**である
（#131 の「誤りは我々が悪く見える向きに偏る」の予防）。**register の内部向けの数であって、
外へ出す材料ではない。**

**2026-11-25 に足した —— 出力に条件を課さないことの支えと、出力へ広げた特許の費用（`review-readings-7.md` §1.485・§1.487・6c）。** 出力に条件を付けることについて、決める側の文は支える側に揃っている: Pamela Chestek 氏 2025-05-17 *"you are imposing a obligation that runs with the output, which has never been acceptable in an open source license."*（ModelGo）、Carlo Piana 氏 2025-05-14 *"I think that imposing anything on the output of the model is against the OSD as it is a restriction on the use of the licensed subject matter."*。ACD-1.4 は *Computational Use* の中に作成と使用を入れ、条件を課さない（§10.1・§6.4）。特許を出力へ広げたことは、広さの側では不利な語（B7 の Perens 氏 2025・Smith 氏 2018）に当たり、G1 の gap はその広さを買っている。**逆側**: Chestek 氏 2025-05-17 は引いた文の直後に *"I also realize that this is new territory, and just because it wasn't done for software doesn't mean it can't be done for model output, but it is something that needs to be thoughtfully considered."* と続け、モデルの出力については余地を残した、同氏 2025-12-03 は出力の制限が自動的に OSD 6 に当たるとは言わない、どの文も条件を課す側への異議で、課さない文を求めたものではない、*embodied* に限る承認済みの型（AFL・OSL）は出力を想定していない —— 出力に届く許諾が求められた記録も、退けられた記録も無い。

**2026-12-28 に足した —— 必要を 1 つの実際の取引で確かめた記録は無い（材料の作成: OpenAI Codex（ChatGPT）DV17-0112・取り込みと照合: Claude（ドシエ c6f743））。** DV17-0112 は、作者がデータベースと手法を公開し、別の人がそこから学んだ特徴を含むモデルだけを配り、作者が関連する請求項を支配する、という 1 つの取引を置いて、新しいライセンスの必要を確かめよと言う。この冊の「既存ライセンスでは達成できない効果」の立証（2026-11-04 の段）は、条文の作用を比べたもので、**実在の利用希望者の取引に当てたものではない**。だから、この段の取引は**仮説**として扱い、架空の利用者を作らない（B2 と同じ線）。反証の候補も同じ重さで書く: 学習だけの利用（配らないので通知の条件が働かない）と、通知を保ったまま配れる配布では、MIT-0 や Apache-2.0 で足りうる。確かめるには、実際の利用希望者・既存の案を退ける理由・権利の関係の 3 つが要る —— どれも、いまこの冊は持っていない。 **2.3(b) の独自の条についても、同じ形の試しが在る**（材料の作成: OpenAI Codex REPLAY28 の review/brief.md「反証可能な例」）: 同じ入力で、作品に書かれた方法を抜き出して使う処理と、別に設計した方法を使う処理を並べ、それぞれ誰が請求項を支配し、どの行為が 2.3(b) に入り、利用者に何が残るかを書く。この差を実際の採用者が説明できないうちは、2.3(b) の必要を立証したとは扱わない —— 不利の向きのまま、ここに置く。0BSD・MIT-0・Unlicense・Apache-2.0 などとの比べは既に在る（`ACD-1.0.gap-measurements.md`）が、それは条の比べで、この試しは取引に当てる。
