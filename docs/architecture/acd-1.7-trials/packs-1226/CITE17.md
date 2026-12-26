# CITE17 の手書きの冊（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-26）／元の zip の sha256: `d2739dee263c8af5…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。元の文書の中の番号は `CQ17R NNNN`。どれを採ったかは [READINGS-C.md](READINGS-C.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

## 先に判断する12組

対象コミット [6dc0ed80](https://github.com/yutapr0117-design/portfolio/tree/6dc0ed8020bc9023bf00d5d5e27214cb46991338) ｜ 作成　ChatGPT（OpenAI Codex）

最初の8組は1.4からの変更一覧、後の4組は1.0からの変更一覧に対する英文の提案。各組の差分は前後の文脈を含む。表の番号はGitHubのIssue番号とは別に管理する。

| 番号 | 対象 | 提案 | ファイル |
|---|---|---|---|
| 5001 | 1.4比較 1.7-18 | 特徴の由来を計算利用そのものでも問う | Issue ｜ PR ｜ 差分 |
| 5002 | 1.4比較 1.7-19 | 一般の組合せ許諾に寄与者限定の但し書きを結び付ける | Issue ｜ PR ｜ 差分 |
| 5003 | 1.4比較 1.7-23 | 管理委託の識別を受け手が判別できる形で示す | Issue ｜ PR ｜ 差分 |
| 5004 | 1.4比較 1.7-36 | 権利管理情報の改変に掛かる複製と目的を明記する | Issue ｜ PR ｜ 差分 |
| 5005 | 1.4比較 1.7-48 | 死後に権利を行使する人が拘束される条項を限定する | Issue ｜ PR ｜ 差分 |
| 5006 | 1.4比較 1.7-51 | 移転条件の対象を列挙された権利に絞る | Issue ｜ PR ｜ 差分 |
| 5007 | 1.4比較 1.7-55 | 請求の援助と権利行使の援助を両方記載する | Issue ｜ PR ｜ 差分 |
| 5008 | 1.4比較 1.7-61 | 請負人が別途行う適用の可能性を残す | Issue ｜ PR ｜ 差分 |
| 5009 | 1.0比較 第42項 | 自作せず提供だけした別素材も例外の対象として示す | Issue ｜ PR ｜ 差分 |
| 5010 | 1.0比較 第66項 | 守秘で送った後の譲渡について遡及する二条を追記する | Issue ｜ PR ｜ 差分 |
| 5011 | 1.0比較 第69項 | 改訂文書の識別子で数字の位置を区別する | Issue ｜ PR ｜ 差分 |
| 5012 | 1.0比較 第71項 | 明示された草案の番号を正式版に使う場合を分ける | Issue ｜ PR ｜ 差分 |

### 5001　特徴の由来を計算利用そのものでも問う

評価用の処理を社内だけで実行し、モデルも出力も渡さない。 一覧の主語がモデルと出力だけだと、計算行為自体の特許許諾を広く読み得る。

§2.3(b)の対象を計算利用にも広げて記述する。評価だけで由来が確定するとは書かない。

**変更前の抜粋**

> For models and outputs, the infringing feature

**変更後の抜粋**

> For Computational Use, models and outputs, the infringing feature

参照　[1.4比較 1.7-18](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/CHANGES-ACD-1.7.txt#L155-L173) ・ [1.7 §2.3](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L180-L205) ・ [1.4 §8.4](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.4.txt#L411-L425)

### 5002　一般の組合せ許諾に寄与者限定の但し書きを結び付ける

採用後に別売りの周辺機器が推奨構成に加わる。寄与だけで適用した人と、製品全体に適用した人がいる。 拡大方向の項だけを読むと、寄与者の特許も後年の推奨構成へ及ぶように見える。

組合せの一般則の直後に対象者と例外の所在を示す。初回採用時と未採用時は狭まる側の説明に残す。

**変更前の抜粋**

> does so on any theory of infringement.

**変更後の抜粋**

> does so on any theory of infringement. For a person who applies the Dedication only by contributing, the last paragraph of Section 2.3 limits the combinations for each Contribution.

参照　[1.4比較 1.7-19](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/CHANGES-ACD-1.7.txt#L174-L182) ・ [1.7 §2.3](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L180-L205) ・ [1.4比較 1.7-18](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/CHANGES-ACD-1.7.txt#L155-L173)

### 5003　管理委託の識別を受け手が判別できる形で示す

委託団体と権利の名前は二つずつ書かれているが、どの曲に対応するかが分からない。 項目名の列挙だけでは、伴う記録から誰が何を判別できるようにするのかが抜け落ちる。

人又は自動システムが対応を把握できるという到達点を記す。特定のファイル形式を義務付けない。

**変更前の抜粋**

> right, in a form that accompanies the Work, when it applies the

**変更後の抜粋**

> right, in a form that accompanies the Work and lets a person or an automated system determine them, when it applies the

参照　[1.4比較 1.7-23](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/CHANGES-ACD-1.7.txt#L226-L230) ・ [1.7 §2.5](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L216-L255)

### 5004　権利管理情報の改変に掛かる複製と目的を明記する

同じ作者情報が非公開の控えと公開済みのコピーに付き、利用目的が異なる。 対象の複製と目的が省略されると、誰が情報を付けたかだけで許可が決まるように読める。

公開範囲、行為の目的、§6.3に該当する虚偽表示の三点を情報の変更にも対応させる。

**変更前の抜粋**

> terms, where the Dedicator or someone on its behalf attached it, and waives any power to forbid that, unless the alteration makes a false representation.

**変更後の抜粋**

> terms, where the Dedicator or someone on its behalf attached it to a copy of the Work that has been made available. This authorisation is for a use the Dedication permits or purports to permit and excludes alterations making a false representation under Section 6.3. The Dedicator waives any power under the laws named in Section 5.2 to forbid what it authorises.

参照　[1.4比較 1.7-36](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/CHANGES-ACD-1.7.txt#L294-L301) ・ [1.7 §5.2](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L333-L345)

### 5005　死後に権利を行使する人が拘束される条項を限定する

相続で財産権を取得していない人が、作者の死後に人格的利益だけを保護する。 後段が無限定だと、その人に移転時や登記時の約束まで掛かるか判別できない。

§7.2(c)の資格だけで拘束される条項を二つに限定して示す。別の資格での拘束は留保する。

**変更前の抜粋**

> Those who may enforce personal interests after a dissolution, as well as after a death, are bound however their entitlement arose.

**変更後の抜粋**

> For Sections 2.5(c) and 2.6, Section 7.2(c) binds those entitled to exercise or enforce the Dedicator's Moral Rights in the Work or protection of the Dedicator's personal interests as an author after dissolution as well as death, however that entitlement arose.

参照　[1.4比較 1.7-48](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/CHANGES-ACD-1.7.txt#L373-L380) ・ [1.7 §7.2](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L433-L452)

### 5006　移転条件の対象を列挙された権利に絞る

原作を収録した別の有償資料について、所有者がその権利を一括譲渡する。 一覧の包括的な表現では、別素材に関する権利の全体が同じ制約を受けるように見える。

§7.5の列挙へ戻し、別素材に関する権利について§5.6が及ぶ限りという境界を示す。

**変更前の抜粋**

> a right, claim, or application that the Dedication reaches only subject to the Dedication.

**変更後の抜粋**

> a right, claim, or application listed in Section 7.5 only subject to the Dedication. A right in the other material described in Section 5.6 is included only to the extent that Section 5.6 limits it.

参照　[1.4比較 1.7-51](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/CHANGES-ACD-1.7.txt#L392-L397) ・ [1.7 §7.5](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L463-L470) ・ [1.7 §5.6](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L382-L393)

### 5007　請求の援助と権利行使の援助を両方記載する

献呈者が別人に権利行使を許可するが、相手は訴訟で請求を立てていない。 一覧は他者の請求への援助だけを述べる。原文の either が受ける二つの行為が読み取れない。

他人による権利行使を加え、法令上要求される場合の除外と該当する五つの条を明示する。

**変更前の抜粋**

> authorising or assisting another person to assert a claim in breach of the covenants, other than as the law requires,

**変更後の抜粋**

> authorising or assisting another person, other than as the law requires, to assert a claim or exercise a right in breach of Section 2.5, 5.1, 5.2, 5.3, or 5.6,

参照　[1.4比較 1.7-55](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/CHANGES-ACD-1.7.txt#L414-L423) ・ [1.7 §8.2](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L491-L507) ・ [1.4 §14.2](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.4.txt#L594-L599)

### 5008　請負人が別途行う適用の可能性を残す

請負人が投稿を授権していない一方、自分のサイトでは同じ素材に適用している。 一覧の末尾が無条件だと、投稿経由とは独立した適用まで否定するように読める。

否定の対象を当該投稿による地位取得に限定する。本人の独立した公開には§10.2を使う。

**変更前の抜粋**

> does not become a Dedicator of it. ACD-1.4 said none of this.

**変更後の抜粋**

> does not become a Dedicator of it by that submission alone. ACD-1.4 said none of this.

参照　[1.4比較 1.7-61](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/CHANGES-ACD-1.7.txt#L468-L480) ・ [1.7 §10.4](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L584-L612) ・ [1.7 §10.2](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L549-L578)

### 5009　自作せず提供だけした別素材も例外の対象として示す

別人の生成した出力について権利を取得した献呈者が、その出力を提供する。 自作の場合だけを挙げると、提供のみの経路と、提供者自身の権利に限るという二つの境界を見落としやすい。

制作と提供を併記し、第三者の権利や内部の原作に対する制限に広げない。

**変更前の抜粋**

> rights in its other material, a Result it makes included,

**変更後の抜粋**

> rights in other material it makes or makes available, including a Result,

参照　[1.0比較 第42項](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/CHANGES-ACD-1.7-FROM-1.0.txt#L301-L313) ・ [1.7 §5.5](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L372-L380) ・ [1.7 §5.6](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L382-L393)

### 5010　守秘で送った後の譲渡について遡及する二条を追記する

守秘投稿の翌月に権利が譲渡され、その後に修正を含む版が公開される。 送信時に持った権利の説明だけでは、公開後に移転関係の規定をどの時点から当てるかが抜ける。

公開を前提に§7.2と§7.5が送信時から適用されることを示す。未公開のままの場合を変えない。

**変更前の抜粋**

> person held when it was sent; until it is made available,

**変更後の抜粋**

> person held when it was sent, and Sections 7.2 and 7.5 then apply as from that submission; until it is made available,

参照　[1.0比較 第66項](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/CHANGES-ACD-1.7-FROM-1.0.txt#L490-L501) ・ [1.7 §10.4](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L584-L612) ・ [1.4比較 1.7-61](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/CHANGES-ACD-1.7.txt#L468-L480)

### 5011　改訂文書の識別子で数字の位置を区別する

別名の改訂文書に acd-X2 と acd-2X の識別子を順に付ける。 数字をどこかに含めば足りる読みでは前者まで禁止する。§10.5はハイフンに続く数字を指定する。

この文字列条件だけなら後者が該当する。名称の条件と大文字小文字の扱いはそのまま保つ。

**変更前の抜粋**

> any identifier containing "ACD-" and a digit, in capitals or not

**変更後の抜粋**

> any identifier containing "ACD-" immediately followed by a digit, regardless of case

参照　[1.0比較 第69項](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/CHANGES-ACD-1.7-FROM-1.0.txt#L520-L524) ・ [1.7 §10.5](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L614-L630)

### 5012　明示された草案の番号を正式版に使う場合を分ける

管理者が草案と明記した版の番号と識別子を確定時にも使う。 未使用という一語だけだと、過去の草案や旧管理者が公表した確定版の扱いが抜ける。

管理者の範囲と草案の例外を明記する。既存の確定版の再使用には広げない。

**変更前の抜粋**

> with a number and identifier not used before (Section 10.5(c))

**変更後の抜粋**

> with a version number and identifier that no earlier text published by that or a former Steward has borne, except a draft identified as such (Section 10.5(c))

参照　[1.0比較 第71項](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/CHANGES-ACD-1.7-FROM-1.0.txt#L530-L535) ・ [1.7 §10.5](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L614-L630) ・ [1.7 §10.6](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L632-L634)

## ACD 1.7を読み直すための16問

### 読み手が短時間で確認できること

草案で最初に確かめる点は、**利用者が得る許諾**と、**自分の素材に適用した人が別に負う約束**の境界である。例えば、転送した人、権限を得て投稿した人、権利を買った人に同じ結論を当てない。§4.1・§7.2・§10.4と既知の限界2.16を一緒に読む。

[OSIの審査手続](https://opensource.org/licenses/review-process) と [Open Source Definition](https://opensource.org/osd) を確認した。申請時には全体への適合を説明し、特に3・5・6・9を明示する。新規ライセンスなら既存の選択肢で埋まらない必要性、近い承認済み文書との比較、起草者と法的レビューの実情も必要になる。適合を表明する前に、次の反例への回答を確認する。

| OSD | 最小の反例 | 対応 | 残す証拠 |
|---|---|---|---|
| 1 | コピーの代金に加えて転売ごとに課金 | 5026 | §2.4と§5.4(c)で対価の対象を分ける |
| 2 | バイナリと処理済み中間ファイルしかない | 5016 | §2.2に加え、実際に改変に使えるソースを入手できる場所 |
| **3** | 編集した成果物を同じ条件で再頒布 | 5017 | §2.2・§4.3と既知の限界2.8。作成と頒布を両方説明 |
| 4 | ソフトの名前を変えず、規約文書だけ改編 | 5028 | §10.5と§10.7の適用対象 |
| **5** | 法人の代理システムが人より先に受領 | 5015 | §1.4・§1.12の人と本人への到達 |
| **6** | 大学と事業会社が同じ索引を作る | 5022 | §2.2・§4.2・§5.1を配布経路別に確認 |
| 7 | 元サイト停止後のミラー経由の利用 | 5019 | §2.4の直接性と、法が承諾を求める場合の§4.2 |
| 8 | スイートの一部を単独配布 | 5014 | §1.2と§2.4を確認し、投稿要件と分離 |
| **9** | 別条件のアプリを同梱 | 5025 | §4.3・§5.1が誰に何を課すか |
| 10 | 画面のない自動同期 | 5023 | §4.2で特定のUIを要求していないか |

5013は本文と補助文書の境界、5027は取得頻度とコピーの利用制限の区別を扱う。規約の説明を一覧で補うとき、一覧だけに新たな義務や例外を作らない。

### 新しいライセンスが必要になる場面

| 組 | 比較相手 | 先に検討する選択肢 | ACD側に残る説明責任 |
|---|---|---|---|
| 5018 | [0BSD](https://opensource.org/license/0bsd) | 表示条件を付けずにソフトを利用・複製・改変・頒布させたいだけなら、短い許諾で目的を満たす可能性がある | §2.3の明示的な特許許諾が必要な実装例と、対象外となる請求項を一つずつ示す |
| 5020 | [MIT-0](https://opensource.org/license/mit-0) | 帰属表示を要求せず、再許諾や販売まで明記したい場合に検討する | §2.5(b)の不行使と第三者に対する許諾の違いを具体化する |
| 5021 | [Apache-2.0](https://opensource.org/license/apache-2.0) | §3に明示の特許許諾があり、特定の特許訴訟でその許諾が終了する | §4.1の終了させない設計を選ぶ理由と、係争時に失う防御手段を両方示す |
| 5024 | [BSD+Patent](https://opensource.org/license/bsd-2-clause-patent) | 通知を保持・再掲できるソースとバイナリの頒布で、特許許諾も欲しい場合に検討する | 表示条件を外す必要性と、権利の来歴を確認しにくくなる代償を記録する |

これら4種との比較だけで新規性は立証できない。具体的な採用者、既存ライセンスを使えなかった理由、ACDによって解決する条件、逆に失う保護の記録が必要。組数を利用実績に換算しない。

### 英語の説明案

*For internal review. These questions do not form part of the terms.*

Can a distributor sell a modified build without a separate agreement with the original publisher? Start with §§2.2, 2.4 and 4.3. Then identify whose rights the distributor relies on. A third party’s conditions may still matter under §6.1. If the distributor also dedicates a change, review its own promises separately. If it only passes on an existing notice, examine §10.2 before treating it as a Dedicator.

For patents, ask who controlled the claim, which feature caused the alleged infringement, and what the project contained when the contribution first went in. Read §2.3 alongside §2.5(b). A covenant by the Dedicator does not by itself answer what an earlier exclusive licensee can assert.

### 公開前に事実で埋める項目

- 申請する確定版の英文と識別子、管理者、自然人の申請者、問い合わせ先。草案や他版の承認状態を転記しない。
- その版を実際に適用しているプロジェクトと記録。現行1.6の使用を1.7の実績として扱わない。
- 弁護士による起草・レビューの有無と範囲。AI検査の結果は別欄に置く。
- 版の固定後に変更する場合は、[内部の固定手順](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-GATE.md) と、正式審査中の版変更に関するOSIの手続をそれぞれ確認する。
