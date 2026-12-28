# REBASE17 の手書きの冊 1/2（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-28）／元の zip の sha256: `db04fdb926612e24…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。元の file の名は `ISSUE.md` と `PR.md`。どれを採ったかは [READINGS-A.md](READINGS-A.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

## ACD 1.7　先に読む26件

最初の8件は変更一覧の読みに関する提案。本文の変更や独立読解の判定を含まない。続く18件は公開審査の論点別に、確認する事例と反対の読みを併記した。英語は説明用の文案である。

### REBASE17-0001　コピーの分類だけで特許許諾を確定しない

草案　[§1.7](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L90-L100)、[§1.8](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L102-L106)、[§1.9](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L108-L112)、[§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180-L205)
変更一覧　[1.7-8](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L79-L85)（main） / [1.7-8](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L84-L90)（PR 21656 案）
審査の観点　[新規基準 3 重大な曖昧さ](https://opensource.org/licenses/review-process)

#### 事例

出力に元コードがそのまま入る。そのコピーを売る行為と、コードを自動処理する行為を一つにすると、§2.3(b)の検討が消える。

照合句　`so the patent licence reaches it as the Work`

この項の文面は2版で同じ。上の照合句は両版に残る。

#### 英文の補足候補

> For the copy as Work, test §2.3(a), including control and causation. Separately test any act of Computational Use under §2.3(b). Classification of the copy does not settle either test.

#### 確認方法

特許が支配下にない場合と、単なる処理だけの場合の二つで許諾を自動的に肯定しない。

#### 反対の読み・限界

一覧は対象の分類だけを短く述べたとも読める。両経路が常に成立するとは書かない。

---

### REBASE17-0002　登録意匠の分類と許諾の成立を分ける

草案　[§1.12](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L137-L145)、[§1.7](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L90-L100)、[§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180-L205)、[§2.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216-L255)
変更一覧　[1.7-12](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L115-L122)（main） / [1.7-12](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L121-L128)（PR 21656 案）
審査の観点　[新規基準 5 適用形態の網羅](https://opensource.org/licenses/review-process)

#### 事例

共同保有の登録意匠を、他者への支払いなしには許諾できない。特許扱いにするだけで許諾が成立すると読めば、項18の支配要件と整合しない。

照合句　`so they are licensed and covenanted`

この項の文面は2版で同じ。上の照合句は両版に残る。

#### 英文の補足候補

> The draft treats these rights as patents. Apply the claim, control and infringement tests for the licence and assess the covenant separately. The surrender of Covered Rights does not apply to them.

#### 確認方法

支配あり・なしの両例で分類は同じでも許諾の結論を分け、項13にも同じ限定が必要か見る。

#### 反対の読み・限界

節番号自体が限定を取り込むという読みもある。法域での分類を断定しない。

---

### REBASE17-0003　直接取得の始点と後発の特許を分ける

草案　[§1.6](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L80-L88)、[§1.7](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L90-L100)、[§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180-L205)、[§2.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L207-L214)
変更一覧　[1.7-20](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L194-L200)（main） / [1.7-20](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L202-L208)（PR 21656 案）
審査の観点　[新規基準 3 重大な曖昧さ](https://opensource.org/licenses/review-process)

#### 事例

適用時点では支配せず、その後に支配を得た請求項を例に、直接取得の時点を過去の行為への遡及免責と誤読できるか検討する。

照合句　`from the time the Dedication is applied`

この項の文面は2版で同じ。上の照合句は両版に残る。

#### 英文の補足候補

> Section 2.4 fixes a direct relationship from application. For a later-acquired right or later-controlled claim, also ask when the relevant grant first reaches it. Do not infer the treatment of earlier acts from §2.4 alone.

#### 確認方法

適用日、支配取得日、実施日の順が違う二例を並べ、過去の実施の扱いが決まらなければ未解決と記す。

#### 反対の読み・限界

§2.4の文言を弱めず、時点の解釈は審査用の問いとして残す。

---

### REBASE17-0004　責任制限の二つの列挙を復元する

草案　[§8.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L491-L507)、[§2.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216-L255)、[§3.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L276-L283)、[§5.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L327-L331)、[§5.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L333-L345)、[§5.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L347-L349)、[§5.6](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L382-L393)、[§7.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L463-L470)、[§7.6](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L472-L476)
変更一覧　[1.7-55](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L461-L472)（main） / [1.7-55](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L479-L490)（PR 21656 案）
審査の観点　[新規基準 3 重大な曖昧さ](https://opensource.org/licenses/review-process)

#### 事例

公簿の署名を拒む事例と、権利の主張を他人に手伝わせた事例では、対象条文も救済も同じではない。

照合句　`in breach of the covenants`

この項の文面は2版で同じ。上の照合句は両版に残る。

#### 英文の補足候補

> For §§2.5, 5.1, 5.2, 5.3 and 5.6, §8.2(c) addresses assertion or exercise in breach, and also authorising or assisting another to do either unless required by law. It separately lists breach of a covenant in §§3.1, 5.1 and 7.5. The final sentence preserves orders to perform.

#### 確認方法

§5.1を両方に残す。§7.6の署名に関する履行命令と損害賠償を分離し、法が要求する場合の限定も残す。

#### 反対の読み・限界

既存PR 21696は検査の修正。ここでは一覧の説明に法定の援助の限定を明記できるかを扱う。

---

### REBASE17-0005　守秘寄与の時計を二つに分ける

草案　[§1.11](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L121-L135)、[§10.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L549-L578)、[§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584-L612)、[§7.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L433-L452)、[§7.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L463-L470)
変更一覧　[1.7-61](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L522-L534)（main） / [1.7-61](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L540-L552)（PR 21656 案）
審査の観点　[新規基準 4 英文の明瞭性](https://opensource.org/licenses/review-process)

#### 事例

月曜に守秘で提出し、水曜に対象を限定する別条件の通知を置き、金曜に初めて組込み済み製品を公開する。水曜の通知と権利の基準日を同じ時点で評価すると、月曜からの移転を落とし得る。

照合句　`until it is made available`

この項の文面は2版で同じ。上の照合句は両版に残る。

#### 英文の補足候補

> For a confidential submission, identify the actual submission and the first qualifying release with the material included. Use the deemed time for §10.2, including the narrower-notice deadline. Show separately which earlier rights and transfers §10.4 reaches upon release.

#### 確認方法

未公開の例と公開と同時に別条件を置く例を追加し、§10.2の期限を含む表現と、他の条に擬制を広げないことを確認する。

#### 反対の読み・限界

一覧は先の文で時点を述べている。補足は同時刻の境界を明確にするためで、遡及効を保証しない。

---

### REBASE17-0006　項22の「既に対象」の先行詞を固定する

草案　[§1.7](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L90-L100)、[§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180-L205)、[§2.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216-L255)、[§5.6](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L382-L393)
変更一覧　[1.7-22](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L224-L244)（main） / [1.7-22](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L234-L256)（PR 21656 案）
審査の観点　[新規基準 3 重大な曖昧さ](https://opensource.org/licenses/review-process)

#### 事例

他者所有で行使だけ可能な請求項と、自ら所有して自由に許諾できない請求項を比較する。旧§8.6に両者が必ず入るとの読みを避けたい。

照合句　`which ACD-1.4 Section 8.6 already covered`

この項の文面は2版で異なる。上の照合句は両版に残る。

#### 英文の補足候補

> Separate claims enforceable without ownership from owned claims that cannot freely be licensed. The reference to former §8.6 concerns the latter where the old grant tests were met. Check control for the former under the earlier text and retain the §5.6 qualification for the draft.

#### 確認方法

非所有かつ非支配と、所有かつ非支配を別の行に置く。項21の事前契約による援助の例外も確認する。

#### 反対の読み・限界

PR 21656は§5.6の限定を補う。旧版のwhichの指示範囲は別に検討し、既存の限定は消さない。

---

### REBASE17-0007　寄与者の組合せ限定を(a)にとどめる

草案　[§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180-L205)、[§1.8](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L102-L106)、[§1.9](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L108-L112)、[§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584-L612)
変更一覧　[1.7-18](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L162-L181)（main） / [1.7-18](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L168-L188)（PR 21656 案）
審査の観点　[新規基準 5 適用形態の網羅](https://opensource.org/licenses/review-process)

#### 事例

寄与を取り込んだ後で別資料と一緒に学習したモデルを扱う。プロジェクトのスナップショットの制約を、学習特徴の判定にも持ち込むと説明が過度に狭くなる。

照合句　`a person who gives only Contributions`

この項の文面は2版で異なる。上の照合句は両版に残る。

#### 英文の補足候補

> The special project snapshot for a contribution-only Dedicator limits combinations in paragraph (a). For a Result or Computational Use, test paragraph (b) separately, including any feature learned together with other material.

#### 確認方法

項19の混合学習例で、(a)の時点制約だけを理由に(b)まで否定しない。両方で支配要件は残す。

#### 反対の読み・限界

PR 21656が対象資料の表現を改める。直前の括弧でも(a)に限定できるため、再編集が有益かを先に判断する。

---

### REBASE17-0008　譲渡対象のうち、どの出願が該当するかを示す

草案　[§7.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L433-L452)、[§7.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L463-L470)、[§2.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216-L255)、[§5.6](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L382-L393)
変更一覧　[1.7-48](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L412-L422)（main） / [1.7-48](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L428-L438)（PR 21656 案）
審査の観点　[新規基準 3 重大な曖昧さ](https://opensource.org/licenses/review-process)

#### 事例

同じ売買契約に、Workに関係する出願と無関係な出願が入っている。出願一般という要約では二つを識別できない。

照合句　`those who later take an application`

この項の文面は2版で同じ。上の照合句は両版に残る。

#### 英文の補足候補

> For §7.2(b), identify an application of the kind specified in §7.5, on which a claim within §2.5(b) may be granted. Check the time of transfer and the distinct conditions for exclusive licences and security interests.

#### 確認方法

対象出願と無関係な出願を分け、§7.2(a)が別途働く承継と、単一資産の取引を区別する。

#### 反対の読み・限界

PR 21663の対象拡充案と対照する。その案でこの限定も明示されるなら本案は重ねない。

---

### REBASE17-0009　有償の混載配布で支払先を分ける

草案　[§2.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L165-L178)、[§2.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L207-L214)、[§2.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216-L255)、[§5.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L351-L370)
変更一覧　[1.7-16](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L146-L153)、[1.7-21](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L201-L223)、[1.7-23](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L245-L251)（main） / [1.7-16](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L152-L159)、[1.7-21](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L209-L233)、[1.7-23](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L257-L263)（PR 21656 案）
審査の観点　[OSD 1 自由な再頒布](https://opensource.org/osd)

#### 事例

A社がソフトを別製品と同梱して販売する。B社が配布用コピーを納品し、管理団体も料金を求めたと仮定する。

比較の軸　販売価格・納品対価・許諾料

#### 英語の説明案

> Separate the distributor’s sale price, an agreed delivery charge and a fee for permission. The draft authorises sale and describes the licences as royalty-free. An earlier collective mandate can leave an outside claim unresolved.

#### 確認方法

請求主体、支払原因、対象権を三列で示し、再販売の許諾料を献呈者が要求できるとの読みに根拠がないか調べる。

#### 反対の読み・限界

管理団体の権限まで消えるとは主張しない。実際に再配布が妨げられる権利があれば残す。

---

### REBASE17-0010　編集用ソースの実在をリリース単位で確認する

草案　[§2.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L165-L178)、[§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300-L312)、[§8.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L480-L489)
変更一覧　[1.7-16](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L146-L153)、[1.7-30](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L292-L299)（main） / [1.7-16](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L152-L159)、[1.7-30](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L304-L311)（PR 21656 案）
審査の観点　[OSD 2 ソースコード](https://opensource.org/osd)

#### 事例

バイナリのみのミラーと、開発者が編集するソースを同梱する配布物を比較する。

比較の軸　編集用ソースへの経路

#### 英語の説明案

> Section 2.2 permits both source and object distribution. Section 4.2 imposes no general source-disclosure duty. Record where a recipient can obtain the preferred form for modification, on what terms and at what cost, for each release examined.

#### 確認方法

版、対応する編集用ソース、入手経路、費用を記録する。経路の証拠がなければ配布物については未確認とする。

#### 反対の読み・限界

許諾の記載だけでは実際の入手性を立証できない。条文の可否と配布実態を区別する。

---

### REBASE17-0011　改変者が同じ条件を選ぶ経路を示す

草案　[§2.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L165-L178)、[§4.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L314-L318)、[§5.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L327-L331)、[§10.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L580-L582)
変更一覧　[1.7-16](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L146-L153)、[1.7-31](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L300-L305)（main） / [1.7-16](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L152-L159)、[1.7-31](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L312-L317)（PR 21656 案）
審査の観点　[OSD 3 派生物](https://opensource.org/osd)

#### 事例

独立の改変者が追加分も同じ条件にして再配布する。別の改変者は追加分を独自条件で配る。

比較の軸　原作品と追加分の二層

#### 英語の説明案

> The grant covers modification and distribution of adaptations. A modifier can choose the same terms for authorised additions. Choosing other terms for those additions cannot reduce the original direct grant.

#### 確認方法

追加分の権限、適用通知、原作への直接許諾を分け、同一条件の選択が可能かと強制されるかを別々に答える。

#### 反対の読み・限界

他者から受けた素材を自由に再許諾できるとは限らない。§2.2末文の適用を確認する。

---

### REBASE17-0012　改変ビルドと文書の改名を区別する

草案　[§2.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L165-L178)、[§6.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L405-L408)、[§6.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L410-L414)、[§10.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L614-L630)
変更一覧　[1.7-17](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L154-L161)、[1.7-44](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L384-L388)（main） / [1.7-17](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L160-L167)、[1.7-44](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L400-L404)（PR 21656 案）
審査の観点　[OSD 4 著作者のソースコードの完全性](https://opensource.org/osd)

#### 事例

修正済みソースとそこから作った実行ファイルを配る。原作者が推薦したように見える説明だけを次の例で加える。

比較の軸　改変ソース・ビルド・推薦表示

#### 英語の説明案

> The adaptation grant covers distribution in source and object forms. False endorsement can fall outside specific protections. The naming rule in §10.5 concerns changes to the instrument itself.

#### 確認方法

両形式の頒布の根拠を特定し、虚偽表示を理由にすべての改変を禁止したり、パッチだけに限定したりしない。

#### 反対の読み・限界

名称や商標について別の権利がある場合は別に評価する。

---

### REBASE17-0013　同じ立場で個人と組織を比較する

草案　[§1.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L70-L72)、[§4.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L294-L298)、[§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300-L312)、[§7.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L433-L452)
変更一覧　[1.7-4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L58-L60)、[1.7-28](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L279-L284)、[1.7-30](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L292-L299)（main） / [1.7-4](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L59-L61)、[1.7-28](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L291-L296)、[1.7-30](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L304-L311)（PR 21656 案）
審査の観点　[OSD 5 個人・集団の非差別](https://opensource.org/osd)

#### 事例

個人と法人が同じコピーを受け取る。次は一方だけが権利を譲り受ける。

比較の軸　利用者の属性と取得した権利

#### 英語の説明案

> Compare like roles first. The permissions extend across identities and scales. If a party acquires rights, identify exactly what additional obligations attach to that asset and whether the same rule applies to any acquirer.

#### 確認方法

個人・法人を交換して結論が変わらないことを確認する。譲受けのある例だけに別の理由を付ける。

#### 反対の読み・限界

役割による区別にも実質的な排除がないか点検する。条項名だけで差別なしと結論しない。

---

### REBASE17-0014　営利の学習と非営利の学習で同じ検査を使う

草案　[§1.9](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L108-L112)、[§2.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L165-L178)、[§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180-L205)、[§3.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L276-L283)、[§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300-L312)
変更一覧　[1.7-16](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L146-L153)、[1.7-18](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L162-L181)、[1.7-25](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L259-L265)（main） / [1.7-16](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L152-L159)、[1.7-18](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L168-L188)、[1.7-25](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L271-L277)（PR 21656 案）
審査の観点　[OSD 6 利用分野の非差別](https://opensource.org/osd)

#### 事例

同一の学習処理を大学と有料サービスが行う。次に発明の特徴が外部資料だけに由来した場合を試す。

比較の軸　利用目的と特許範囲

#### 英語の説明案

> Commercial purpose does not change the any-purpose language. Control of the relevant patent claim and the origin of a feature remain separate tests, regardless of the user’s field.

#### 確認方法

利用目的だけを変えた二例で同じ根拠を示す。外部由来に替えた場合は§2.3(b)で説明する。

#### 反対の読み・限界

機械学習の明記が他分野を制限しないか、定義の列挙が例示であることも確認する。

---

### REBASE17-0015　ミラー先の受領者に追加契約が必要かを検証する

草案　[§2.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L207-L214)、[§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300-L312)、[§4.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L314-L318)、[§7.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L458-L461)
変更一覧　[1.7-20](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L194-L200)、[1.7-30](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L292-L299)、[1.7-49](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L423-L428)、[1.7-50](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L429-L434)（main） / [1.7-20](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L202-L208)、[1.7-30](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L304-L311)、[1.7-49](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L439-L444)、[1.7-50](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L445-L450)（PR 21656 案）
審査の観点　[OSD 7 追加契約を要しない下流への許諾](https://opensource.org/osd)

#### 事例

再配布者が独自契約を付け、最終受領者が署名しない。法が受諾を要する仮定も加える。

比較の軸　直接許諾・受諾・受益者

#### 英語の説明案

> Identify the direct licence independently of the supplier. Where law requires acceptance, the text offers a route through a permitted act. Entitlement to rely on covenants under §7.4 has its own receipt test.

#### 確認方法

署名を求める中間者の独自条件を原許諾の条件として扱わない。法上の成立、直接取得、約束への依拠を分ける。

#### 反対の読み・限界

申込みが全法域で成立するとの実証はない。約束の受益者が狭くなる項49を併記する。

---

### REBASE17-0016　パッケージから取り出した一ファイルを追跡する

草案　[§1.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L58-L60)、[§2.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L207-L214)、[§10.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L549-L578)
変更一覧　[1.7-1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L40-L43)、[1.7-59](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L499-L510)、[1.7-60](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L511-L521)（main） / [1.7-1](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L40-L43)、[1.7-59](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L517-L528)、[1.7-60](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L529-L539)（PR 21656 案）
審査の観点　[OSD 8 特定製品への非依存](https://opensource.org/osd)

#### 事例

ライブラリを抜き出し、親製品の名称と画面を取り去る。取り出す前から別表示で除外されたファイルと比べる。

比較の軸　抽出と適用範囲

#### 英語の説明案

> Trace coverage at the original application. For a covered separable part, the draft does not make the parent product a prerequisite. An effective narrower notice can change the initial scope.

#### 確認方法

製品名の削除と、最初から適用外であることを別々の判断として記録する。

#### 反対の読み・限界

表示が残らないと調査は難しくなる。証明が難しいことと権利喪失を同一視しない。

---

### REBASE17-0017　独立プログラムと埋め込みコピーを分ける

草案　[§1.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L62-L68)、[§4.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L314-L318)、[§5.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L372-L380)、[§5.6](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L382-L393)
変更一覧　[1.7-31](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L300-L305)、[1.7-39](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L352-L359)、[1.7-40](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L360-L366)、[1.7-41](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L367-L373)（main） / [1.7-31](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L312-L317)、[1.7-39](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L364-L371)、[1.7-40](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L372-L382)、[1.7-41](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L383-L389)（PR 21656 案）
審査の観点　[OSD 9 他のソフトウェアへの制限](https://opensource.org/osd)

#### 事例

同じ配布媒体上の無関係なプログラムと、元コードを実際に含むプログラムを比較する。

比較の軸　同梱だけの例と包含の例

#### 英語の説明案

> Mere co-distribution does not require relicensing an independent neighbour. If the other material embeds a copy, trace the copy and the Dedicator’s commitments without extending them wholesale to neighbouring code.

#### 確認方法

独立部分への条件が発生するという主張には対象者と根拠条項を要求する。§5.6が残すコピーを図示する。

#### 反対の読み・限界

由来物の定義が曖昧な境界例は独立プログラムの例から除いて別に記録する。

---

### REBASE17-0018　画面のない経路で通知を検証する

草案　[§1.11](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L121-L135)、[§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300-L312)、[§10.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L531-L547)、[§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584-L612)
変更一覧　[1.7-10](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L91-L103)、[1.7-30](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L292-L299)、[1.7-58](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L487-L498)（main） / [1.7-10](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L99-L109)、[1.7-30](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L304-L311)、[1.7-58](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L505-L516)（PR 21656 案）
審査の観点　[OSD 10 技術中立性](https://opensource.org/osd)

#### 事例

ウェブ投稿とメール経由の寄与を比べる。さらに通知を見ずにコピーを使うだけの受領者を置く。

比較の軸　受領者と送信者の経路

#### 英語の説明案

> No particular interface is specified for ordinary exercise. For contributions, document how the notice including patent terms is shown before submission in each channel tested. A missing display can change contribution status.

#### 確認方法

特定の機器や画面操作を利用者の要件にしない。自動投稿で誰にいつ表示されたか分からなければ寄与成立を保留する。

#### 反対の読み・限界

「shown」の実装が機械経路を事実上排除する可能性を残す。表示した証拠と閲読の証拠は別に扱う。

---

### REBASE17-0019　別の組織による再利用の予行

草案　[§1.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L62-L68)、[§10.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L531-L547)、[§10.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L549-L578)、[§10.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L580-L582)
変更一覧　[1.7-58](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L487-L498)、[1.7-59](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L499-L510)（main） / [1.7-58](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L505-L516)、[1.7-59](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L517-L528)（PR 21656 案）
審査の観点　[新規基準 1 再利用可能性](https://opensource.org/licenses/review-process)

#### 事例

個人開発者と会社が異なる素材に同じ英語本文を使う。片方の通知だけを代理人が出す。

比較の軸　適用者を差し替える試験

#### 英語の説明案

> Keep the instrument fixed. Put the identity, date and material-specific details in the external notice. Document the representative’s authority separately for the organisational example.

#### 確認方法

本文の差分ゼロ、対象物と権限の確認、起草者への個別許可不要の三点を照合する。

#### 反対の読み・限界

この試験は利用実績を示さない。仮想の組織を採用者に数えない。

---

### REBASE17-0020　無保証とStewardの例外を別々に審査する

草案　[§8.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L480-L489)、[§8.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L491-L507)、[§10.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L614-L630)、[§10.6](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L632-L634)、[§10.7](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L636-L639)
変更一覧　[1.7-53](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L447-L455)、[1.7-54](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L456-L460)、[1.7-55](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L461-L472)（main） / [1.7-53](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L463-L471)、[1.7-54](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L472-L478)、[1.7-55](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L479-L490)（PR 21656 案）
審査の観点　[新規基準 2 許諾者の構造的な優遇の有無](https://opensource.org/licenses/review-process)

#### 事例

無改変の再配布者、追加分を献呈した再配布者、本文の管理者を比較する。

比較の軸　保護を受ける者と権限を持つ者

#### 英語の説明案

> Identify who benefits from each disclaimer or liability limit. Separately test whether the Steward’s versioning role can change terms already received for software. Keep the disadvantage to a distributor who has made no dedication visible.

#### 確認方法

再配布者に献呈者と同じ責任制限が及ぶと推測しない。識別子の例外がソフトウェアの権利まで左右するか示す。

#### 反対の読み・限界

管理者の権限が文書だけでも、責任制限の非対称性は残り得る。両者を相殺しない。

---

### REBASE17-0021　評価だけで選んだモデルの特許判断を保留する

草案　[§1.8](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L102-L106)、[§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180-L205)、[§9.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L511-L517)
変更一覧　[1.7-18](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L162-L181)、[1.7-19](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L182-L193)（main） / [1.7-18](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L168-L188)、[1.7-19](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L189-L201)（PR 21656 案）
審査の観点　[新規基準 3 重大な曖昧さ](https://opensource.org/licenses/review-process)

#### 事例

二つの既存モデルの精度を測って一つを選んだ。対照はデータから侵害特徴を実際に学習したモデルとする。

比較の軸　選択と特徴の獲得

#### 英語の説明案

> Record whether the feature existed before evaluation. A selection decision can depend on the Work even where the feature itself came from elsewhere. If the provenance evidence is missing, leave the claim analysis open.

#### 確認方法

特徴、入力、処理、支配を別に記録し、いずれの読みでも結果が同じかを表示する。

#### 反対の読み・限界

評価手順そのものが別の請求項に関係する場合は別件にする。§9.1だけで事実は補えない。

---

### REBASE17-0022　移転の約束を短い文で説明する

草案　[§7.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L433-L452)、[§7.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L463-L470)、[§2.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216-L255)、[§5.6](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L382-L393)
変更一覧　[1.7-47](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L402-L411)、[1.7-48](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L412-L422)、[1.7-51](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L435-L440)（main） / [1.7-47](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L418-L427)、[1.7-48](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L428-L438)、[1.7-51](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L451-L456)（PR 21656 案）
審査の観点　[新規基準 4 英文の明瞭性](https://opensource.org/licenses/review-process)

#### 事例

担保権設定だけの例と、担保権者が後から行使権を得る例を分ける。

比較の軸　移転側と取得側

#### 英語の説明案

> The Dedicator promises to keep the specified transactions subject to the instrument. For the other party, identify which asset moved, when it moved and whether the required enforcement power exists.

#### 確認方法

列挙された対象、行為、発動条件の三欄を作る。移転自体を義務とする読みが残るかを記録する。

#### 反対の読み・限界

PR 21673の条文試作とは別に、これは解説用の表現。条文変更の採否を先取りしない。

---

### REBASE17-0023　通知と留保の三経路を検証する

草案　[§1.11](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L121-L135)、[§10.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L549-L578)、[§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584-L612)
変更一覧　[1.7-10](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L91-L103)、[1.7-11](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L104-L114)、[1.7-61](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L522-L534)、[1.7-62](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L535-L543)、[1.7-63](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L544-L550)（main） / [1.7-10](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L99-L109)、[1.7-11](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L110-L120)、[1.7-61](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L540-L552)、[1.7-62](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L553-L561)、[1.7-63](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt#L562-L568)（PR 21656 案）
審査の観点　[新規基準 5 適用形態の網羅](https://opensource.org/licenses/review-process)

#### 事例

事前の特許通知がない投稿、二人のうち一人だけが除外を表示した投稿、全体に議論専用と表示した投稿を比べる。

比較の軸　入力経路ごとの分岐

#### 英語の説明案

> Test qualification before applying any default. A discussion-only mark and a person-specific exclusion have different scopes. Trace each principal’s authority before describing coverage or the including Dedicator’s duty.

#### 確認方法

三例とも未許諾の素材を明記し、その素材を同梱する際の識別と、他の経路による許諾の有無を分ける。

#### 反対の読み・限界

三例で全変種を証明できない。守秘、代理、時点が重なる例は別途確認する。

---
