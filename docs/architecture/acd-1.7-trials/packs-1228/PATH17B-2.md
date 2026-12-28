# PATH17B の手書きの冊 2/2（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-28）／元の zip の sha256: `2fa40e6977457a20…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。元の文書の中の番号は `PATH17-NNNN` で、前に受けた別の zip と重なる。この置き場では `PATH17B` と呼ぶ。どれを採ったかは [READINGS-C.md](READINGS-C.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

### 現行の補足文書を直す12案

#### 0033　§10.2　第14項を解釈が分かれない項目の列から外す

Issue案　・　PR案　・　差分　｜　本文の増減なし　｜　N3 N4

一文目で第14項を解釈差なしとし、同じ行の次の文で一つの差を認めている。

**現行**

> 10, 12, 14, 24 and 25

**修正案**

> 10, 12, 24 and 25

分類だけを直し、本文に残る二つの読みを維持する。0034と同時に確認する。 元の集計の17件に足すと過去の検査実績が変わる。ここでは件数を増やさない。

**判定例**　第14項が同じ行の両陣営に入らず、後段の明示否定の例が残る。

#### 0034　§10.2　17項目の集計と後発の明示否定を分ける

Issue案　・　PR案　・　差分　｜　本文の増減なし　｜　N3 N5

後段の総括が、残りの全項目は解釈の分かれを含まないと読める。

**現行**

> the other items of Section 2 state a limit rather than two readings, and those of Section 3 are left to the law

**修正案**

> excluding the bare exclusion discussed separately in Section 2, item 14, and questions of law in Section 3

検査対象の17件を保持し、第14項の後発事例を別枠と明記する。0033と一緒に読む。 別枠を隠れた検査対象と受け取らせないため、再検査済みとは書かない。

**判定例**　列挙された8＋9を維持し、第14項と第21項の状態を変えない。

#### 0035　§1.13　Result以外の派生物にも解釈規則を当てる

Issue案　・　PR案　・　差分　｜　本文の増減なし　｜　N3 N4

Dの製品がResultでなくてもWorkから派生した物ならCovered Materialになり得る。「その他すべて」は過大。

**現行**

> for any other product Section 9.1 does not decide it.

**修正案**

> a product derived from the Work is also Covered Material under Section 1.13. For a product outside Covered Material, Section 9.1 does not decide it.

§1.13の独立した派生物経路を復元する。 派生の定義は未確定。物理的な製品なら全て派生するという読みも避ける。

**判定例**　Result、非Resultの派生物、どちらでもない独立製品を分け、最後だけ規則から外す。

#### 0036　§2.5　行使できるだけの請求項の時点を揃える

Issue案　・　PR案　・　差分　｜　本文の増減なし　｜　N3 N5

現在の非所有だけで第26項に入れると、適用後に売却した請求項まで紛れ込む。

**現行**

> can enforce but does not own, as to something other than the Work.

**修正案**

> can enforce but that falls outside the definition of Patent Claim in Section 1.7, in relation to the Dedicator's other material.

更新後の1.7-22と同じく§1.7の定義に戻し、時点と出願経路を両方含める。 後願からの請求項という別の経路は第26項本体とともに追加で確認する。

**判定例**　適用前の売却と適用後の売却を逆に分類しない。

#### 0037　§1.7　出願段階の支配から成立した請求項を除く

Issue案　・　PR案　・　差分　｜　本文の増減なし　｜　N3 N4

出願を支配した後で売り、成立後は行使権しかない。成立請求項の所有履歴だけからPatent Claimでないと言えない。

**現行**

> when it applied this Dedication or later, is not a Patent Claim

**修正案**

> when it applied this Dedication or later, and which did not issue on an application the Dedicator owned or controlled at either time, is not a Patent Claim

出願経路に明示の否定条件を加える。0036の要約と1.7-22に照合する。 出願を支配した意味は別論点。Patent Claimでも§2.3の支配判定は独立。

**判定例**　出願保有だけで§2.3の許諾を与えず、§1.7定義の経路は残る。

#### 0038　§2.3　合併前に支配していた時点を限定する

Issue案　・　PR案　・　差分　｜　本文の増減なし　｜　N3 N5

適用より前に支配を失った請求項も「合併前」には含まれる。

**現行**

> one that the Dedicator itself controlled before the merger is licensed as any other.

**修正案**

> a claim the Dedicator controlled at or after application and before the merger is subject to the remaining tests in Section 2.3.

適用時以後かつ合併前という窓と侵害要件を併記する。 承継人の独立した適用があれば別経路を調べる必要がある。

**判定例**　適用前に支配を失っただけの特許を許諾欄に入れず、存続した支配は§2.3へ渡す。

#### 0039　§5.4　買主しか配布しない場合の取得可能性を保留する

Issue案　・　PR案　・　差分　｜　本文の増減なし　｜　O2 O7

最終の保管者が一人でミラーがない。誰も買主から写しを得る必要がないとは言えない。

**現行**

> Nobody needs a copy from that owner, and the licences do not change with the owner (Section 2.4).

**修正案**

> The licences do not change with the owner (Section 2.4). Whether a copy can in fact be obtained elsewhere is a separate question, especially for source code (item 29).

許諾が存続することと、別経路にファイルが残ることを分離する。 買主へ新たな提供義務を作らないようにする。

**判定例**　唯一の配布元が停止した例で直接許諾が消えず、代替取得は未確認と表示。

#### 0040　§5.5　利用できるソースの質と周知も確認する

Issue案　・　PR案　・　差分　｜　本文の増減なし　｜　O2

ダウンロードが成功しても届くのが圧縮済みの生成コードだけなら、編集用ソースを確認できない。

**現行**

> OSD 2 asks for a means of obtaining the source

**修正案**

> Where source is absent from a distribution, OSD 2 looks for a well-publicized route to the form programmers prefer to edit, at no more than reasonable reproduction cost

速度の例の前に、配布物にソースがない時の確認内容を足す。 この説明がライセンスにソース提供義務を足すように読まれないよう配布物の話に限る。

**判定例**　完全な編集用ファイルと生成物、公開経路と伝聞の経路を区別する。

#### 0041　§8.2　履行命令が必ず得られるとの推測を避ける

Issue案　・　PR案　・　差分　｜　本文の増減なし　｜　N3 N4

救済を免責対象から外すことと裁判所の権限を与えることは別。

**現行**

> A court can still order the Dedicator to perform them (Section 8.2, last sentence)

**修正案**

> Section 8.2 leaves any otherwise available order to perform them outside its limit (last sentence)

条文が決めている免責範囲だけに記述を絞る。 現行説明も可能性しか述べない読みがあり、変更は精度のため。

**判定例**　履行命令を請求できる根拠は別に残り、損害の例外(a)(b)も消えない。

#### 0042　§7.4　物品の取得と特許の約束の射程を分ける

Issue案　・　PR案　・　差分　｜　本文の増減なし　｜　N3 N4

出力から作った物品の購入者に依拠の記述があっても、全特許への不行使ではない。

**現行**

> A person who obtains a thing made by an act Section 2.3 describes has the covenant in Section 2.5(b)

**修正案**

> A person who obtains a thing made by an act Section 2.3 describes may rely on the covenant to the extent Section 7.4 provides. Which claims it reaches still depends on Section 2.5(b)

受益者の範囲と権利の実体の二段に分ける。 物品が派生物かどうかの問題は残る。

**判定例**　取得を確認しても独立の第三者特許を自動で対象にしない。

#### 0043　§10.2　守秘投稿を含む対象物が最初に提供される時を書き切る

Issue案　・　PR案　・　差分　｜　本文の増減なし　｜　N3 N4

修正の単独送付と、その修正を収録した対象物の提供が異なる日に行われた。1.6比較文のmaterialだけではどちらか読み分けにくい。

**現行**

> until the material is first made available

**修正案**

> until the intended host material is first made available with the Contribution included, as Section 10.2 specifies

§10.4の擬制対象を明記する。 投稿時の全面辞退期限にまで擬制が広がるとの誤読を避ける。

**判定例**　守秘先のみへの送付と、収録して独立した非守秘先一人に渡した時を区別する。

#### 0044　§2.1　holderの読みを閉じた範囲を限定する

Issue案　・　PR案　・　差分　｜　本文の増減なし　｜　N3 N4

二人が同じ排他的な権利を取得した時に、被許諾者が共有者にもなり得る点を後段で認めている。

**現行**

> The new words end both readings.

**修正案**

> A licence alone no longer suffices. Whether its holder is also a co-owner remains a question of law.

被許諾者であるだけの場合と共有者を兼ねる場合を区別する。 法域別の結論には踏み込まない。後段と少し重なる。

**判定例**　非独占の利用許諾と共同保有する排他的権利を区別し、共有者以外への帰属例も残す。
