# LENS17 の手書きの冊（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-26）／元の zip の sha256: `a4244a575634d250…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。どれを採ったかは [READINGS-A.md](READINGS-A.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

## ACD 1.7 の判断メモ

**最初に確認するのは上流からの許諾経路。** 0003 と 0014 は、同じ仮定に依存する二つの説明を直す案。両方を合わせた英文差分は説明文に限る。どちらの読みを採るかを本文で決めるのは別の判断となる。

### 1　直接許諾のない第三者に何が届くか

権利者Aは仲介者Bに、末端の受取人Cにも表示を課す場合だけ再許諾を認める。AからCへの別の許諾はない。BがACDを適用したとき、§2.2末尾は「Bが他者への義務違反や支払なしで与えられるもの」に範囲を絞る。ここでは、ほかに利用の根拠はないものとする。

|前提|厳しく読む場合|条件付きの再許諾を残す場合|
|---|---|---|
|AからCにも同じ利用について別に許諾がある|少なくともAからの経路を調べられる|Bからの条件とは別にAの許諾を調べられる|
|AはBにのみ許諾し、Cにも表示が必要|Bは無条件で与えられないため、当該部分にBからの許諾が出ない可能性|Cが表示条件に従う場合にBから許諾を受けられる可能性|
|B自身が表示すればよく、Cには表示を課さなくてよい|Bが履行できるなら前行の障害は除かれる|同じ前提でBの権限を再確認できる|

§2.4 の直接許諾でいう提供者は、その範囲にACDを適用した献呈者。§6.1は他者の権利を扱うが、A自身がCに別の許諾をした事実までは示さない。上流ライセンスに直接許諾があれば、その文面から示す。上の仮定を実在のMIT許諾一般に当てはめない。

0189の判定表で、Xを「AからCへの別許諾」、Yを「Bに再許諾権あり」とする。**Yだけ成立する列**に注目する。Cの行為の根拠が失われ得るなら、OSD 7に加え、新規基準3の適用上の重大性を再評価する。OSDの適否を自動で決める表ではない。

- 0003 は現行の限界一覧の第2部19項と概説の3か所を修正する案。0014 は旧版のE108とそのまとめを修正する案。旧版の凍結本文には触れない。
- 0023 は無条件のまま与えられる権利に限る方向の本文案。条件付きで得られたはずの権利が消えるおそれがある。説明文2件の採否から、この案の採否を推定しない。
- 担当者には、上流条項の現物、当事者ごとの授権、表示主体と表示する時点を確認してもらう。上流からの直許諾が常にあるとの前提を立証できなければ、二つの読みの差を未決のまま開示する。

### 2　先に照合する文言

|順|検討案|確認する反例|見落とすと何が変わるか|
|---|---|---|---|
|1|0003・0014|上流が仲介者だけに許諾|下流が依拠できる利用権の有無|
|2|0015|単独の明示教示なしに複数資料から特徴を学習|§2.3(b)が挙げる抽出と学習も区別できるか|
|3|0018|死後、実演家の権利とは別の保護を行使|§7.2(c)が特定の条だけに及び、後半が著作者を名指す点。LH-142と照合|
|4|0019|他者による権利行使を任意で支援|主張と行使の違い。法定の助力と旧契約上の助力の違い|
|5|0004|特許のない独自実装|派生性で§5.1の追加条件に関する約束も変わる可能性|
|6|0001・0002|権利を譲り受けた人の再販、原作品を含む編集物の頒布|§4.1の資格別の留保と§4.3の頒布の根拠|
|7|0016・0017・0020|一部譲渡、作品と無関係の承継特許、取得後の再配布条件|説明をすべての権利・すべての制約へ広げていないか|

**確認の費用**　20件を全部入れると説明が長くなる。原文から誤読の余地を指摘できる箇所を優先し、例示を増やすだけの案は保留できる。変更一覧の項数・向きは動かさず、別の項で同じ点をすでに扱っていないかも読む。1.7-48の比較元への§1.2追加も、本文の字で確認する。

### 3　新規ライセンスを必要とする実例

0043 は、実際にあるプロジェクトが最も近い承認済みライセンスで困る場面を記録する提案。三つの条件をまず確かめる。

1. 通知維持を下流へ求められない具体的な配布経路があるか。無表示での再配布だけなら0BSDとMIT-0も調べる。
2. 放棄の意思表示のほかに、保有する特許のどの行為を明示的に許諾したいのか。The Unlicense、UPL、Blue Oak、BSD+Patentと比較する。
3. 予約の撤回や他の素材の扱いも含め、一つの文書でなければ解決できない運用上の問題があるか。短い既存許諾と別の意思表示で足りる場合も記録する。

実在する採用者の証言、審査担当者の回答、法的確認は作っていない。立証用の空欄シートで未確認点を区別した。0028のソース入手実例、0039の曖昧さによる影響も、先に人が確認する項目とした。

### 4　次の判断までに残すもの

内部の手順では参照時点で固定の印は pending、結果は none。適用中の版は1.6で、提出準備の比較元は1.4。議題179の記録に従い、このZIPの行き先は受入台帳に記録できる。期限後の提案や効果を動かす案は別扱いとし、再固定を要するかは管理者が実際の版で判断する。7日間はリポジトリ内部の手順である。このZIPを内部審査の独立した読み手への入力に加えない。

OSIの手順と資料を参照。AIが作成した本資料を公開メーリングリストへ一括で転送しない。自然人の提出者が採否、必要性、法律家の関与、問い合わせへの回答を自分で確認する。OSI提出、承認、正式な審査の実施を表す記録は含まない。

## 変更一覧 3組　changes

### LENS17-0018　死後保護の対象者と拘束される条を特定する

LENS17-0018　／　変更一覧　／　P0　／　LH-142

実演家の人格権そのものと、権利とは別に遺族へ生じる保護を比べる。

#### 変更一覧を照合　1.7-48　死後保護の対象者と拘束される条を特定する

**変更一覧　1.7-48**　LH-142　／　語数差 +31（空白区切り）

変更前

> Those who may enforce personal interests after a dissolution, as well as after a death, are bound however their entitlement arose.

置換候補

> For Sections 2.5(c) and 2.6, paragraph (c) also covers those entitled after death or dissolution to exercise or enforce the Dedicator's Moral Rights in the Work or a protection of the Dedicator's personal interests as an author, however that entitlement arose. Only the first limb expressly includes performers through Section 1.5.

比較元に実演家を名指していなかった1.4の定義§1.2も加える。

英文の説明だけを変更する。草案の解釈を確定したり、台帳を閉じたりしない。

#### 判断を保留する条件と確認事項

§7.2(c)の対象条とas an authorの限定を残す。「or performer」を本文へ加えない。既知の限界第3部28項と一致させる。

[§7.2](https://github.com/yutapr0117-design/portfolio/blob/f050fca21296426bc58dc2e2157dc4d373cba938/LICENSES/ACD-1.7-DRAFT.txt#L433-L452) ・ [§1.5](https://github.com/yutapr0117-design/portfolio/blob/f050fca21296426bc58dc2e2157dc4d373cba938/LICENSES/ACD-1.7-DRAFT.txt#L74-L78) ・ [§2.6](https://github.com/yutapr0117-design/portfolio/blob/f050fca21296426bc58dc2e2157dc4d373cba938/LICENSES/ACD-1.7-DRAFT.txt#L257-L265) ・ [§2.5](https://github.com/yutapr0117-design/portfolio/blob/f050fca21296426bc58dc2e2157dc4d373cba938/LICENSES/ACD-1.7-DRAFT.txt#L216-L255)

[N3](https://opensource.org/licenses/review-process) ・ [N4](https://opensource.org/licenses/review-process)　（照合先）

1.7-48 ・ LH-142 ・ [CHANGES-ACD-1.7.txt L371–378](https://github.com/yutapr0117-design/portfolio/blob/f050fca21296426bc58dc2e2157dc4d373cba938/LICENSES/CHANGES-ACD-1.7.txt#L371-L378)

---

### LENS17-0019　他者の権利行使への助力を責任制限の要約へ戻す

LENS17-0019　／　変更一覧　／　P0　／　内部HIGH・責任

請求を主張せず、他者による権利行使を任意で支援した。法律が支援を求めた場合と区別できるか。

#### 変更一覧を照合　1.7-55　他者の権利行使への助力を責任制限の要約へ戻す

**変更一覧　1.7-55**　内部HIGH・責任　／　語数差 +9（空白区切り）

変更前

> authorising or assisting another person to assert a claim in breach of the covenants, other than as the law requires,

置換候補

> authorising or assisting another person, other than as the law requires, to assert a claim or exercise a right in breach of Section 2.5, 5.1, 5.2, 5.3, or 5.6,

英文の説明だけを変更する。草案の解釈を確定したり、台帳を閉じたりしない。

#### 判断を保留する条件と確認事項

主張と行使の二動詞、列挙5条、法が求める助力の扱いを維持する。履行命令と損害賠償を分ける。

[§8.2](https://github.com/yutapr0117-design/portfolio/blob/f050fca21296426bc58dc2e2157dc4d373cba938/LICENSES/ACD-1.7-DRAFT.txt#L491-L507) ・ [§2.5](https://github.com/yutapr0117-design/portfolio/blob/f050fca21296426bc58dc2e2157dc4d373cba938/LICENSES/ACD-1.7-DRAFT.txt#L216-L255) ・ [§5.6](https://github.com/yutapr0117-design/portfolio/blob/f050fca21296426bc58dc2e2157dc4d373cba938/LICENSES/ACD-1.7-DRAFT.txt#L382-L393) ・ [§7.5](https://github.com/yutapr0117-design/portfolio/blob/f050fca21296426bc58dc2e2157dc4d373cba938/LICENSES/ACD-1.7-DRAFT.txt#L463-L470)

[N4](https://opensource.org/licenses/review-process) ・ [N5](https://opensource.org/licenses/review-process)　（照合先）

1.7-55 ・ 内部HIGH・責任 ・ [CHANGES-ACD-1.7.txt L411–420](https://github.com/yutapr0117-design/portfolio/blob/f050fca21296426bc58dc2e2157dc4d373cba938/LICENSES/CHANGES-ACD-1.7.txt#L411-L420)

---

### LENS17-0020　取得速度だけを制限する条項の範囲をそのまま写す

LENS17-0020　／　変更一覧　／　P0　／　取得速度

一分間の取得件数だけに上限を置く契約と、同じ一条項で取得後の再配布にも上限を置く契約を並べる。

#### 変更一覧を照合　1.7-39　取得速度だけを制限する条項の範囲をそのまま写す

**変更一覧　1.7-39**　取得速度　／　語数差 +19（空白区切り）

変更前

> other than as to that copy, and may limit the rate at which the copy is obtained.

置換候補

> but not as to that copy, except for a term limiting only the rate of obtaining that copy. The exception does not extend to a restriction on what may be done with the copy once obtained.

英文の説明だけを変更する。草案の解釈を確定したり、台帳を閉じたりしない。

#### 判断を保留する条件と確認事項

onlyを復元し、技術的措置一般の許容や成果物の利用制限に拡げない。前版との比較の向きは維持。

[§5.5](https://github.com/yutapr0117-design/portfolio/blob/f050fca21296426bc58dc2e2157dc4d373cba938/LICENSES/ACD-1.7-DRAFT.txt#L372-L380) ・ [§5.6](https://github.com/yutapr0117-design/portfolio/blob/f050fca21296426bc58dc2e2157dc4d373cba938/LICENSES/ACD-1.7-DRAFT.txt#L382-L393) ・ [§5.1](https://github.com/yutapr0117-design/portfolio/blob/f050fca21296426bc58dc2e2157dc4d373cba938/LICENSES/ACD-1.7-DRAFT.txt#L327-L331) ・ [§4.3](https://github.com/yutapr0117-design/portfolio/blob/f050fca21296426bc58dc2e2157dc4d373cba938/LICENSES/ACD-1.7-DRAFT.txt#L314-L318)

[OSD1](https://opensource.org/osd) ・ [OSD7](https://opensource.org/osd) ・ [N3](https://opensource.org/licenses/review-process)　（照合先）

1.7-39 ・ 取得速度 ・ [CHANGES-ACD-1.7.txt L315–321](https://github.com/yutapr0117-design/portfolio/blob/f050fca21296426bc58dc2e2157dc4d373cba938/LICENSES/CHANGES-ACD-1.7.txt#L315-L321)

## 本文の代替案 6組　alternatives

### LENS17-0021　無条件の原則から三つの留保を文として分ける

LENS17-0021　／　本文の比較案　／　別案　／　LH-98

同一の法人が配布者であり、別の作品について承継人でもある。資格に依存する義務だけを残せるか。

#### 本文の比較案を照合　案1　無条件の原則から三つの留保を文として分ける

**本文の比較案　案1**　LH-98　／　語数差 +4（空白区切り）

変更前

> This Dedication imposes no condition, obligation, or restriction upon You in respect of Covered Material, other than in Your capacity as a Dedicator, so far as Section 7.2 binds You, or as Section 8 states.

置換候補

> This Dedication imposes no condition, obligation, or restriction upon You in respect of Covered Material. This leaves intact Your duties as a Dedicator, the extent to which Section 7.2 binds You, and the disclaimers and limits in Section 8.

この案は意味を変え得る。本文の採択案とは切り離し、比較用の作業コピーだけで検討する。

#### 判断を保留する条件と確認事項

dutiesが制限や禁止を落とすなら不採用。§7.2の範囲が広がる読みを独立審査し、1.7-28と既知の限界16も再評価。

[§4.1](https://github.com/yutapr0117-design/portfolio/blob/f050fca21296426bc58dc2e2157dc4d373cba938/LICENSES/ACD-1.7-DRAFT.txt#L294-L298) ・ [§7.2](https://github.com/yutapr0117-design/portfolio/blob/f050fca21296426bc58dc2e2157dc4d373cba938/LICENSES/ACD-1.7-DRAFT.txt#L433-L452) ・ [§8.2](https://github.com/yutapr0117-design/portfolio/blob/f050fca21296426bc58dc2e2157dc4d373cba938/LICENSES/ACD-1.7-DRAFT.txt#L491-L507)

[OSD7](https://opensource.org/osd) ・ [N3](https://opensource.org/licenses/review-process)　（照合先）

案1 ・ LH-98 ・ [ACD-1.7-DRAFT.txt L294–298](https://github.com/yutapr0117-design/portfolio/blob/f050fca21296426bc58dc2e2157dc4d373cba938/LICENSES/ACD-1.7-DRAFT.txt#L294-L298)

---

### LENS17-0022　頒布動詞の目的語に二次的著作物と編集物を明記する案を試す

LENS17-0022　／　本文の比較案　／　別案　／　E94

翻案ではないと主張される編集著作物に原コードが含まれている。編集者の独自部分まで許諾したことにならないか。

#### 本文の比較案を照合　案2　頒布動詞の目的語に二次的著作物と編集物を明記する案を試す

**本文の比較案　案2**　E94　／　語数差 +13（空白区切り）

変更前

> and sublicense the Work and any adaptation of it.

置換候補

> and sublicense the Work and any adaptation, derivative work or collective work made from it, to the extent of the Covered Rights.

この案は意味を変え得る。本文の採択案とは切り離し、比較用の作業コピーだけで検討する。

#### 判断を保留する条件と確認事項

他者の追加部分への許諾や、列挙外の翻案の除外を招く場合は見送る。対象語の追加とE94の状態更新は別決定。

[§2.2](https://github.com/yutapr0117-design/portfolio/blob/f050fca21296426bc58dc2e2157dc4d373cba938/LICENSES/ACD-1.7-DRAFT.txt#L165-L178) ・ [§4.3](https://github.com/yutapr0117-design/portfolio/blob/f050fca21296426bc58dc2e2157dc4d373cba938/LICENSES/ACD-1.7-DRAFT.txt#L314-L318) ・ [§6.1](https://github.com/yutapr0117-design/portfolio/blob/f050fca21296426bc58dc2e2157dc4d373cba938/LICENSES/ACD-1.7-DRAFT.txt#L397-L403)

[OSD3](https://opensource.org/osd) ・ [OSD9](https://opensource.org/osd)　（照合先）

案2 ・ E94 ・ [ACD-1.7-DRAFT.txt L171–178](https://github.com/yutapr0117-design/portfolio/blob/f050fca21296426bc58dc2e2157dc4d373cba938/LICENSES/ACD-1.7-DRAFT.txt#L171-L178)

---

### LENS17-0023　再許諾の条件が受取人に移る場合を除く案を試す

LENS17-0023　／　本文の比較案　／　別案　／　LH-135

上流条件を中間者自身が履行できる場合と、全ての下流にも条件を課す必要がある場合を比べる。

#### 本文の比較案を照合　案3　再許諾の条件が受取人に移る場合を除く案を試す

**本文の比較案　案3**　LH-135　／　語数差 +6（空白区切り）

変更前

> the Dedicator may grant without breaching an obligation to, or incurring a payment to, another person.

置換候補

> the Dedicator may grant on the terms of this Dedication without breaching an obligation to, or incurring a payment to, another person.

この案は意味を変え得る。本文の採択案とは切り離し、比較用の作業コピーだけで検討する。

#### 判断を保留する条件と確認事項

条件付きでも取得できた権利が消えるなら実質変更。上流許諾を上書きしない。案2と同時なら§2.2全体を読み直す。

[§2.2](https://github.com/yutapr0117-design/portfolio/blob/f050fca21296426bc58dc2e2157dc4d373cba938/LICENSES/ACD-1.7-DRAFT.txt#L165-L178) ・ [§6.1](https://github.com/yutapr0117-design/portfolio/blob/f050fca21296426bc58dc2e2157dc4d373cba938/LICENSES/ACD-1.7-DRAFT.txt#L397-L403) ・ [§2.4](https://github.com/yutapr0117-design/portfolio/blob/f050fca21296426bc58dc2e2157dc4d373cba938/LICENSES/ACD-1.7-DRAFT.txt#L207-L214)

[OSD7](https://opensource.org/osd) ・ [N5](https://opensource.org/licenses/review-process)　（照合先）

案3 ・ LH-135 ・ [ACD-1.7-DRAFT.txt L176–178](https://github.com/yutapr0117-design/portfolio/blob/f050fca21296426bc58dc2e2157dc4d373cba938/LICENSES/ACD-1.7-DRAFT.txt#L176-L178)

---

### LENS17-0024　原本の物的所有を除く一文を試す

LENS17-0024　／　本文の比較案　／　別案　／　LH-115

機器に組み込んだソフトの許諾と、筐体の所有権移転が区別できるか。

#### 本文の比較案を照合　案4　原本の物的所有を除く一文を試す

**本文の比較案　案4**　LH-115　／　語数差 +13（空白区切り）

変更前

> Covered Rights exclude patent rights,

置換候補

> Covered Rights do not include title to a physical object embodying the Work. Covered Rights exclude patent rights,

この案は意味を変え得る。本文の採択案とは切り離し、比較用の作業コピーだけで検討する。

#### 判断を保留する条件と確認事項

列挙外の有体物に関する権利を逆に含める読みや、設計の複製権を除く読みが生じれば戻す。

[§1.6](https://github.com/yutapr0117-design/portfolio/blob/f050fca21296426bc58dc2e2157dc4d373cba938/LICENSES/ACD-1.7-DRAFT.txt#L80-L88) ・ [§2.1](https://github.com/yutapr0117-design/portfolio/blob/f050fca21296426bc58dc2e2157dc4d373cba938/LICENSES/ACD-1.7-DRAFT.txt#L152-L163) ・ [§2.2](https://github.com/yutapr0117-design/portfolio/blob/f050fca21296426bc58dc2e2157dc4d373cba938/LICENSES/ACD-1.7-DRAFT.txt#L165-L178)

[N3](https://opensource.org/licenses/review-process) ・ [N4](https://opensource.org/licenses/review-process)　（照合先）

案4 ・ LH-115 ・ [ACD-1.7-DRAFT.txt L84–88](https://github.com/yutapr0117-design/portfolio/blob/f050fca21296426bc58dc2e2157dc4d373cba938/LICENSES/ACD-1.7-DRAFT.txt#L84-L88)

---

### LENS17-0025　実演家の死後の別個の保護まで指す二語の費用を測る

LENS17-0025　／　本文の比較案　／　別案　／　LH-142

人格権が消滅し、別個の保護を行使する者だけが残ったと仮定する。

#### 本文の比較案を照合　案5　実演家の死後の別個の保護まで指す二語の費用を測る

**本文の比較案　案5**　LH-142　／　語数差 +2（空白区切り）

変更前

> personal interests as an author; and

置換候補

> personal interests as an author or performer; and

この案は意味を変え得る。本文の採択案とは切り離し、比較用の作業コピーだけで検討する。

#### 判断を保留する条件と確認事項

第三者に及ぶ範囲を変え得る。§7.2冒頭の法令上の限界を残す。採択前に権利者の検討を要し、現行の説明修正とは併用しない。

[§7.2](https://github.com/yutapr0117-design/portfolio/blob/f050fca21296426bc58dc2e2157dc4d373cba938/LICENSES/ACD-1.7-DRAFT.txt#L433-L452) ・ [§1.5](https://github.com/yutapr0117-design/portfolio/blob/f050fca21296426bc58dc2e2157dc4d373cba938/LICENSES/ACD-1.7-DRAFT.txt#L74-L78) ・ [§2.6](https://github.com/yutapr0117-design/portfolio/blob/f050fca21296426bc58dc2e2157dc4d373cba938/LICENSES/ACD-1.7-DRAFT.txt#L257-L265)

[N3](https://opensource.org/licenses/review-process) ・ [N6](https://opensource.org/licenses/review-process)　（照合先）

案5 ・ LH-142 ・ [ACD-1.7-DRAFT.txt L449](https://github.com/yutapr0117-design/portfolio/blob/f050fca21296426bc58dc2e2157dc4d373cba938/LICENSES/ACD-1.7-DRAFT.txt#L449)

---

### LENS17-0026　過去の授権が受動的に続く場合にだけ限定した案を比較する

LENS17-0026　／　本文の比較案　／　別案　／　LH-141

自動存続と、適用後の更新合意・行使支援を区別できるか。

#### 本文の比較案を照合　案6　過去の授権が受動的に続く場合にだけ限定した案を比較する

**本文の比較案　案6**　LH-141　／　語数差 +22（空白区切り）

変更前

> holds through the Dedicator.

置換候補

> holds through the Dedicator. For paragraph (d), the mere continuation of authority given before this Dedication was applied is not a new authorisation by the Dedicator.

この案は意味を変え得る。本文の採択案とは切り離し、比較用の作業コピーだけで検討する。

#### 判断を保留する条件と確認事項

継続自体が既存の授権かという問題が残れば採らない。合意更新や積極的支援まで免除する読みでも見送る。

[§2.5](https://github.com/yutapr0117-design/portfolio/blob/f050fca21296426bc58dc2e2157dc4d373cba938/LICENSES/ACD-1.7-DRAFT.txt#L216-L255) ・ [§5.4](https://github.com/yutapr0117-design/portfolio/blob/f050fca21296426bc58dc2e2157dc4d373cba938/LICENSES/ACD-1.7-DRAFT.txt#L351-L370) ・ [§7.2](https://github.com/yutapr0117-design/portfolio/blob/f050fca21296426bc58dc2e2157dc4d373cba938/LICENSES/ACD-1.7-DRAFT.txt#L433-L452)

[N2](https://opensource.org/licenses/review-process) ・ [N3](https://opensource.org/licenses/review-process)　（照合先）

案6 ・ LH-141 ・ [ACD-1.7-DRAFT.txt L255](https://github.com/yutapr0117-design/portfolio/blob/f050fca21296426bc58dc2e2157dc4d373cba938/LICENSES/ACD-1.7-DRAFT.txt#L255)

## 英文の置換の表

| 番号 | 当たる所 | いまの文 | 案 | 確かめること |
| :-- | :-- | :-- | :-- | :-- |
| LENS17-0001 | LH-98 | 原段落を維持 | For example, a buyer can redistribute a copy and also acquire the copyright. Ask separately what governs redistribution and which promises follow the acquired right. Section 8 does not require the buyer to do anything to redistribute the copy. | 承継による約束の及ぶ範囲が未決でも、免責を再配布の手続に変えない。1.7-28の例外の読みを断定しない。 |
| LENS17-0002 | LH-52・E94 | 原段落を維持 | Section 2.2 names preparing derivative and collective works. For distribution, Section 4.3 also names a collection containing the Work and allows the same terms to be chosen. That route does not supply rights in someone else's additions. Check separately a derivative that neither contains the Work nor clearly qualifies as an adaptation. | 原作品が入る合集と、原作品を含まず翻案性が争われる成果を分ける。後者の根拠が弱ければE94を保留する。 |
| LENS17-0003 | LH-135 | A recipient's position towards the owner is the same on either reading, because the owner's conditions apply directly (Section 6.1); words were not added (agenda 126). | Section 6.1 preserves the upstream owner's rights subject to its stated exceptions. It does not itself give the recipient a direct licence from that owner. If the owner licenses only the intermediary, the two readings may leave the recipient with a conditional sublicence or with no licence for that part. Words were not added (agenda 126). 同時に改める概要行 L29 > On 2026-02-20 the Board rejected Project Tick GPL because *"ambiguities in drafting make it impossible to determine whether or not it complies with the OSD"* (case against #268), so a reviewer can set the eight splits above (items 2, 6, 7, 8, 11, 15, 19 and 22) beside that motion. On 2026-12-22 we checked each against the ten criteria of the Definition, in our reading and not a lawyer's, to see whether either reading decides a criterion (issue 10993; item 22 was added and checked on 2026-12-22, issue 11750). The freedoms the criteria look to (redistribution, source and object form, modification and derived works, rights passing to every recipient, no discrimination) are given in Sections 2.2, 2.4, 4.1 and 4.2. Items 8 and 19, and one of the seven uses in item 7, lie in Section 2.2, and the other splits lie outside those Sections. The effect of item 19 may depend on whether the recipient has an independent upstream licence. The following notes set out the assumptions for review. 同時に改める概要行 L37 > - Item 19: distinguish what the owner permits directly from what an intermediary may grant. Neither reading rewrites the owner's terms. If the recipient has no direct grant from the owner, the readings may differ on whether the recipient can redistribute that part at all. Check OSD 1, 3 and 7 on the actual chain and consider material ambiguity separately. 同時に改める概要行 L48 > For these thirteen splits, the result depends on the acts and rights tested. In particular, examine item 16 for the scope of the exceptions and item 19 for the case without a direct upstream grant. Finding no lost OSD freedom in a particular example does not settle whether an ambiguity materially affects application. | 上流の直許諾あり・なしで回答を二通り書けること。§2.4の直接性を別人の許諾に転用しない。 |
| LENS17-0004 | LH-95 | The Dedicator has no Covered Right in that, so only the patent licence of Section 2.3 is at stake, and it still reaches the Work, as Apache-2.0 §3 reaches the Work. | Even assuming no Covered Right in that implementation, the reading can affect the patent analysis under Section 2.3(a) and the reach of the promise against collateral terms in Section 5.1. If the implementation is neither the Work nor a Result, the boundary of Covered Material matters to Sections 4.1 and 9.1 as well. | 無特許でも§5.1の約束の差が残るか確認。派生性を定義済み扱いせず、Resultの別経路を残す。 |
| LENS17-0005 | LH-60 | On the narrower reading the Dedicator keeps some claims of another kind; licences that grant only copyright and patent rights, such as MIT and Apache-2.0, leave all such claims with the licensor, and the licences of Sections 2.2 and 2.3 are unchanged. | Compare a claim based on the content alone with one based on separate conduct during use. On the narrower reading the latter may escape this promise. That does not establish that a claim exists or that it would succeed. The grants in Sections 2.2 and 2.3 are unchanged. | 請求をしない約束、請求の成否、別途必要な許諾を独立に説明する。比較先が全請求を留保するとの一般化を避ける。 |
| LENS17-0006 | LH-141 | On neither is the earlier licensee stopped from asserting the claim itself, which is also where a recipient stands under MIT and Apache-2.0. | Assume the earlier licensee is not separately bound. The split concerns whether letting its existing authority continue is itself authorising. A fresh act of assistance by the Dedicator is a different question. Neither reading alone binds that earlier licensee. | 特許についての§2.5(b)の助力例外を(d)へ移植しない。旧契約だけで第三者の行動を保証しない。 |
| LENS17-0007 | LH-4 | The licences of Sections 2.2 and 2.3 do not depend on a copy having been made available, | Once the Dedication has been applied under Section 10.2, the grants in Sections 2.2 and 2.3 do not require the recipient's particular copy to have been supplied by the Dedicator, | §10.2の成立を先に確認し、誰から複製を受け取ったかと区別する。技術的措置の扱いは別に残す。 |
| LENS17-0008 | LH-25 | - Item 6: Sections 5.4(a) and 6.2 concern trademarks and names. OSD 4 lets a licence require derived works to carry a different name, Apache-2.0 §6 grants no trademark rights, and on neither reading does this Dedication put a condition of its own on copying, changing or distributing the Work, except as Section 4.1 states. | - Item 6: Sections 5.4(a) and 6.2 concern trademarks and names. OSD 4 lets a licence require derived works to carry a different name, Apache-2.0 §6 grants no trademark rights, and on neither reading does this Dedication put a condition of its own on copying, changing or distributing the Work, except as Section 4.1 states. Keeping an origin notice, making a truthful nominative reference and inventing an endorsement are different acts. Section 6.2 grants no mark rights. For the scope of the covenants, apply the exceptions in Section 5.4(a) and (b) separately, then check Section 6.3. | 商標の許諾なしを真実の言及の禁止と書かず、虚偽推薦だけで全許諾が終了するとの読みも排除する。 |
| LENS17-0009 | LH-49 | the remaining seven uses of *work* | the remaining six occurrences of *work* and one of *works* in Sections 1 to 10 | 語境界と大小文字を固定する。§2.2は複数、§6.3は単数、§10.1は単数5回。定義語Workは除く。 |
| LENS17-0010 | LH-84 | On the narrower reading a recipient keeps whatever warranty the law implies for the Dedicator's own Results; on the wider one the position is that of any licence with a full disclaimer. | For a Result supplied by the Dedicator, ask whether Section 8.1 addresses any implied warranty. Even if it does not, Section 8.2 expressly addresses loss from using a Result, subject to its exceptions. Section 9.1 settles neither question. | 保証の有無から救済の有無を自動推論しない。§8.2(a)〜(c)と履行命令を確認できること。 |
| LENS17-0011 | LH-109 | Section 10.5 already lets anyone copy and modify it, and Section 10.7 says that Sections 10.5 and 10.6 are not terms of the Work. | Section 10.5 allows verbatim copying and modification. Distribution of a modified text must respect both naming restrictions unless an exception applies. The absence of a Steward affects the new-version route in Section 10.5(c). Section 10.7 keeps these rules separate from the Work. | 役職の承継問題をソフトウェアのフォーク禁止へ広げず、名称と識別子の双方を確認する。 |
| LENS17-0012 | LH-115 | every copy, and what may be done with it, is the same on both. | the permissions to reproduce the design can still be assessed separately. A right to make a copy does not by itself promise delivery of the physical original. | 原物の帰属を断言せず、引渡しを約束する条文の有無を確認する。所持と複製の両方を検査。 |
| LENS17-0013 | LH-140 | The licence of Section 2.2 and the covenants of Section 2.5 reach a co-owner's share on either reading, so what the criteria look to is the same (save the United States termination right that item 22 names); what is split is whether the share is also placed in the public domain, and no criterion asks that a licence also surrender. | The surrender exception does not by itself switch off Sections 2.2 or 2.5. Check separately what the Dedicator may license alone and what requires another owner's consent (Section 3 of this list, item 19). Item 22 also flags termination. No OSD criterion requires surrender. | 他の共有者の持分を一者が処分できると扱わない。§2.7の独立性と§6.1の第三者の権利を併記する。 |
| LENS17-0014 | 旧版§1.4・§1.5 | The owner's own licence reaches You directly on both, so no criterion turns on it. ACD-1.6 and the 1.7 draft close it in words (Sections 2.1 and 2.2). | If the owner also licenses You directly, that independent route survives either reading. Where only the intermediary is licensed, check its power to sublicense before drawing that conclusion. ACD-1.6 and the 1.7 draft expressly address licensed rights in Sections 2.1 and 2.2. Conditional sublicensing is the separate question in item 19 below. 同時に改める概要行 L71 の冒頭 > For E108, first check whether the owner gives the recipient a direct licence. Without it, the two readings can differ on the rights available from the intermediary. Three other splits, E89, E95 and E112, … | 所有者から受け取る場合と仲介者だけを経る場合を並べる。E108の履歴上の状態とLH-135を混同しない。 |
| LENS17-0015 | LH-54・E6 | where the Work is a dataset and the claim covers a method of training on it, the dataset neither teaches nor embodies the method, so the claim is not reached; where the Work is training code and the claim covers an inference technique that the trained model performs, it is reached only if the code teaches or embodies that technique | a training method supplied entirely from elsewhere does not qualify under paragraph (b) merely because a dataset was processed. For an inference technique used by a model trained with the Work, test all four routes: taught, embodied, extracted from the content, or learned from that content alone or together with other material. The control and infringement tests still apply | 教示・体現だけで判定を打ち切らず、因果関係がない単純処理も自動で含めない。§2.3(a)の判断は別に残す。 |
| LENS17-0016 | LH-16・E107 | An author who already assigned rights to a collecting society or publisher gives nothing, and that body could sue the recipient. | An author may have assigned only some rights to a collecting society or publisher. For rights the author no longer holds and cannot license, the recipient may face a claim from that body. Assess retained rights and rights later acquired separately. | 移転範囲、管理委託、保有する別の権利を区別し、団体に対する行動を求めない条件は維持する。 |
| LENS17-0017 | 旧版§2.8・§8.1 | On the narrower reading every claim that came from the Dedicator stays licensed, so a recipient stands where the words of GPL-3.0 and BSD-2-Clause-Patent also leave the point open (errata E112). | On the narrower reading, a claim already licensed by the Dedicator remains licensed within the original grant to the extent allowed by law. Receiving an unrelated claim does not itself bring it within that grant. For the comparison with GPL-3.0 and BSD-2-Clause-Patent see errata E112. | 既存対象、新たに取得した無関係の請求項、承継会社固有の請求項の三者を識別する。変更一覧1.7-47と照合。 |
| LENS17-0018 | LH-142 | Those who may enforce personal interests after a dissolution, as well as after a death, are bound however their entitlement arose. | For Sections 2.5(c) and 2.6, paragraph (c) also covers those entitled after death or dissolution to exercise or enforce the Dedicator's Moral Rights in the Work or a protection of the Dedicator's personal interests as an author, however that entitlement arose. Only the first limb expressly includes performers through Section 1.5. 比較元に実演家を名指していなかった1.4の定義§1.2も加える。 | §7.2(c)の対象条とas an authorの限定を残す。「or performer」を本文へ加えない。既知の限界第3部28項と一致させる。 |
| LENS17-0019 | 内部HIGH・責任 | authorising or assisting another person to assert a claim in breach of the covenants, other than as the law requires, | authorising or assisting another person, other than as the law requires, to assert a claim or exercise a right in breach of Section 2.5, 5.1, 5.2, 5.3, or 5.6, | 主張と行使の二動詞、列挙5条、法が求める助力の扱いを維持する。履行命令と損害賠償を分ける。 |
| LENS17-0020 | 取得速度 | other than as to that copy, and may limit the rate at which the copy is obtained. | but not as to that copy, except for a term limiting only the rate of obtaining that copy. The exception does not extend to a restriction on what may be done with the copy once obtained. | onlyを復元し、技術的措置一般の許容や成果物の利用制限に拡げない。前版との比較の向きは維持。 |
| LENS17-0021 | LH-98 | This Dedication imposes no condition, obligation, or restriction upon You in respect of Covered Material, other than in Your capacity as a Dedicator, so far as Section 7.2 binds You, or as Section 8 states. | This Dedication imposes no condition, obligation, or restriction upon You in respect of Covered Material. This leaves intact Your duties as a Dedicator, the extent to which Section 7.2 binds You, and the disclaimers and limits in Section 8. | dutiesが制限や禁止を落とすなら不採用。§7.2の範囲が広がる読みを独立審査し、1.7-28と既知の限界16も再評価。 |
| LENS17-0022 | E94 | and sublicense the Work and any adaptation of it. | and sublicense the Work and any adaptation, derivative work or collective work made from it, to the extent of the Covered Rights. | 他者の追加部分への許諾や、列挙外の翻案の除外を招く場合は見送る。対象語の追加とE94の状態更新は別決定。 |
| LENS17-0023 | LH-135 | the Dedicator may grant without breaching an obligation to, or incurring a payment to, another person. | the Dedicator may grant on the terms of this Dedication without breaching an obligation to, or incurring a payment to, another person. | 条件付きでも取得できた権利が消えるなら実質変更。上流許諾を上書きしない。案2と同時なら§2.2全体を読み直す。 |
| LENS17-0024 | LH-115 | Covered Rights exclude patent rights, | Covered Rights do not include title to a physical object embodying the Work. Covered Rights exclude patent rights, | 列挙外の有体物に関する権利を逆に含める読みや、設計の複製権を除く読みが生じれば戻す。 |
| LENS17-0025 | LH-142 | personal interests as an author; and | personal interests as an author or performer; and | 第三者に及ぶ範囲を変え得る。§7.2冒頭の法令上の限界を残す。採択前に権利者の検討を要し、現行の説明修正とは併用しない。 |
| LENS17-0026 | LH-141 | holds through the Dedicator. | holds through the Dedicator. For paragraph (d), the mere continuation of authority given before this Dedication was applied is not a new authorisation by the Dedicator. | 継続自体が既存の授権かという問題が残れば採らない。合意更新や積極的支援まで免除する読みでも見送る。 |
