# PATH17B の手書きの冊 1/2（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-28）／元の zip の sha256: `2fa40e6977457a20…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。元の文書の中の番号は `PATH17-NNNN` で、前に受けた別の zip と重なる。この置き場では `PATH17B` と呼ぶ。どれを採ったかは [READINGS-C.md](READINGS-C.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

## OSI審査に備えるための論点

### 最初に反証してほしい主張

**条件を付けずに下流へ届く権利はどこまでか。** 上流がDだけに表示保持を条件として再許諾を認め、利用者には直接許諾していない場合、§2.2の末尾は配布の可否そのものを変え得る。0001 は追加条件が必要な部分を明示的に外す。その分、上流の許諾が要る部分が残る。これを「混在するコードの全体を無条件で配れる」と要約しない。既存の承認ライセンスでも同じ問題が起き得ることと、ACDの文言が曖昧でよいことは別に検討する。

### 評価の物差し

[Open Source Definition](https://opensource.org/osd) の各項をO1〜O10、[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) の掲載順をN1〜N8と表記する。番号は内部索引用。規則にはない成功率や合格点は設けない。

| 観点 | 具体的に確かめること | 出発点 |
|---|---|---|
| O1・O2 | 販売を認める効果とソースの取得経路を別々に示せるか | §2.2、§4.2、§5.4(c)、0007 |
| O3・O4 | 派生物の原条件配布、改変ソース、ビルド済みの配布は明瞭か | 0006 と 0016 |
| O5・O6 | 同じ配布行為で個人を会社に、教育を商用に替えてもACD自身の許諾が揺れないか | §1.4、§1.12、§4.2。上流の別権利は別欄 |
| O7・O8 | 別途の合意や特定の製品を経由せず、抽出した部分でも直接許諾が残るか | §1.2、§2.4、0012 |
| O9・O10 | 同梱した独立作品に条件が広がらず、通知を特定UIに固定していないか | §4.3、§10.1、§10.2。§1.11は寄与の場面 |
| N1・N2 | 無関係なプロジェクトも同文で使え、承継した権利が本来の義務を免れないか | §10.3、0003、0008、0020 |
| N3・N4 | どちらの読みによるかで許諾や請求の可否に差が出るか | 0001、0002、0004、0032 |
| N5・N6 | 共同の権利、未特定の投稿者、公開しない本人情報があっても適用・履行できるか | 0010、0014、0023 |
| N7・N8 | 既存の承認例で足りない具体的場面があり、FAQを読まずに本文から判断できるか | 下記の比較。0017 は特に慎重に扱う |

### 既存の選択肢で十分な場合

| 承認済みの比較対象 | ACDを選ぶ理由が弱まる場合 | ACDで追加検証する差 |
|---|---|---|
| [MIT-0](https://opensource.org/license/mit-0) | 短く広いソフトウェア許諾だけで足りる | 明示の特許文言が必要な具体例。沈黙だけから禁止とは推定しない |
| [UPL-1.0](https://opensource.org/license/upl-1.0) | 指定した大きな作品と通知を管理できる | モデルや出力の機能がWorkから来るが、組合せを事前に指定できない例 |
| [BSD-2-Clause-Patent](https://opensource.org/license/bsd-2-clause-patent) | 寄与と追加時の組合せで十分で表示も残せる | §2.3(a)の組合せと(b)の由来を別に照合。未収録時にも注意 |
| [BlueOak-1.0.0](https://opensource.org/license/blueoak-1.0.0) | 対象ソフトの利用を広く扱え、通知の運用にも支障がない | Workが評価に使われただけでは§2.3(b)に届かない例を反対証拠にする |
| [Apache-2.0](https://opensource.org/license/apache-2.0) | 通知と特許訴訟時の終了規則を採用できる | §4.1の終了なしという選択が、権利を提供する側にとってどれだけ重いか |

**提案する説明の核（検討用英文）**

> Consider a recipient distributing a model whose relevant feature was learned from a work supplied by a patent holder. The draft asks what the feature came from and what the holder could license. Its proposed distinction is an express route for that feature without a recipient notice condition or a patent-litigation termination clause. Running a work through an evaluation pipeline alone may fall short. The need for this combination still requires evidence from actual projects.

表は近い五例との比較に限る。「世界で唯一」という主張や必要性の実証には使えない。実際のプロジェクトで、どの既存条項のために何ができず、どの草案文で初めて解決するのかを、選択に不利なケースも含めて記録したい。

### 提出候補と混同しないために

今回読んだ[リポジトリの草案](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7-DRAFT.txt)は法的レビューなし、未投稿、未適用と明記する。ここでの改稿もAI作成で、弁護士の評価はない。OSIの新規申請では実際の利用実績、法的レビューの経緯、類似ライセンスとの差と未充足の需要、完全な単純テキスト、提出者等の情報、OSDへの適合表明（特に3・5・6・9）等を公式手順で再確認する。今回の作成者名義は提案の出所であり、法的な提出者や権利者を意味しない。このZIPをそのまま提出文書にはしない。

## 比較例で何を確かめるか

各群は異なる事実軸が三つあり、それぞれ八つの状態を取る。比較例のうち一つの軸だけを替え、少なくとも一つの出力欄が異なる対照例を各PR案に結び付けた。「一軸」は一つの配布経路や一組の権限関係を指し、個々の軸の内部で複数の事実が連動する場合がある。同じ結論に達する別事例も含む。以下は選んだ仮定に基づく集計で、実社会での出現率や承認の見込みを表さない。

### 配布する権利　0045–0556

献呈者の自作部分についての表示、上流ライブラリの許諾、予定行為を組み合わせた。§10.2の明示否定を有効・無効、§2.2の追加条件付き再許諾の移転を否定・肯定とした四通りを、他の法律上の根拠を足さずに比較する。私的な上流条件は架空で、表示条件は配布時に発動すると置く。表示のある設例は指定内容を完全に残したとする。独立許諾の有無も設例どおりに固定する。

0045 では明示否定を尊重すると本体の根拠を失い、条件付き再許諾を除外すると接続部の根拠を失う。両方の読みを逆にすると二点が揃う。0046 は上流表示を外すので、条件付きの経路を許容しても接続部の根拠にならない。全512例のうち、0001＋0002と0017＋0018の仮定で少なくとも片方の根拠が変わるのは293例、二点がともに揃うかが変わるのは196例。別申込みを認める読みにおいて、許される行為の条件を満たせるときは申込みを受けたものとした。

### ソース入手　0557–1068

編集に用いるファイル二点、提供条件、代替先を組み合わせた。AとBはともに必要。原サービスの総量は実効速度×提供期間、再開不可のときは一ファイルごとにも接続上限をかける。取得権限は別途確認済みとする。元からの同梱、同版・編集用・周知・費用条件を満たす代替経路を先に差し引き、残りを原サービスから取得する。秒数とサイズは合成値で、公開期間内に配布元の仮定上の回線で転送を完了できるかだけを測る。恒久的なホスティングを求める試験ではない。

0640 では52 KiBのファイルを必要とするが、6 KiB/秒で8秒ごとに切れるため1接続で48 KiBしか届かない。0648 では再開できるため二点計66 KiBを取得できる。0638 は代替先から大きな方を入手できる例。元サービス単独で揃うものは328例、別経路を含めると402例。補う最小のファイル集合は `add` 欄にある。空文字は追加不要を意味する。

### 特許と不行使　1069–1580

請求項の履歴、外側の処理結果の供給者と構成、特徴の由来を組み合わせた。§2.3(b)に絞り、特許が有効で対象行為が当該請求項を侵害するという仮定で、明示の許諾とDの不行使を分けた。§2.3(a)の組合せに関する0005はこの集計に含まない。

1197 は適用前に売り行使だけ可能。1325 は適用時に出願を持ち、成立後に許諾できない。どちらもここで明示許諾は出ないが、後者では§1.7の経路がある。§5.6の狭い読みから0004へ替えた場合に不行使の欄が動くのは48例で、32例が該当、16例は特徴の由来が未確認のため保留となる。支配が続くと仮定した例だけで、支配終了後の対抗力を証明することはできない。

### 受益者と救済　1581–2092

行為、依拠する人の立場、想定する損失・請求を組み合わせた。§7.4の受益者の記述は、請求原因や因果関係を自動で与えない。金銭と履行命令は独立に分類する。個別の法律による強行規定は明記した場合だけ仮定する。

1588 では除外の識別漏れを、1716 では公簿への署名拒否を扱う。履行命令が免責規定の外にあることは共通で、通常の金銭責任については0021〜0023のうち該当する一案を使うと48例で制限内から制限外に変わる。複数の例外が重なるときは(a)、(b)を先に表示する。§5.3で単に方式を争う行為が請求の主張に当たるかは両論を残す。

### 再現と限界

判定表 は三軸の事実とその仮定から期待値を計算する。検査 は別表や分割転送の模擬計算で主要な欄と対照例を照合する。英文を意味解析して法的な正しさを判定するものではない。前提を変えれば期待値も変わる。各事例は実在人物・団体の行為を表さない。

## 草案の改稿32案と補足12案

検索画面　・　概要　・　統合案の差分

各項で英文の該当部分を置き換える。短い断片は個別差分で前後を確認できる。統合試案に採ったものも含め、すべて検討中。

### 統合試案に選んだ14案

#### 0001　§2.2　条件付きの再許諾を受領者に自動継承させない

Issue案　・　PR案　・　差分　｜　本文 +27 語　｜　N3 N5 O7

上流がDにだけ通知保持付きで再許諾を認め、利用者には直接許諾しない。§2.2末尾には条件ごと渡す読みと、許諾が届かない読みがある。

**現行**

> As to a Covered Right the Dedicator has under a licence, the licence in Section 2.2 reaches only what, when Section 2.2 first reaches that right or at any later time, the Dedicator may grant without breaching an obligation to, or incurring a payment to, another person.

**修正案**

> As to a Covered Right the Dedicator has under a licence, the licence in Section 2.2 reaches only what, when Section 2.2 first reaches that right or at any later time, the Dedicator may grant without breaching an obligation to, or incurring a payment to, another person. This grant excludes any part of a right that the Dedicator can sublicense only on additional conditions for You. An independent licence from its owner is unaffected.

受領者への追加条件が不可欠な権利部分を外す。Dの自作部分と上流の直接許諾を温存する。 条件を守れる人にも再許諾が届かなくなる。上流からの直接許諾や無条件で渡せる範囲を先に確保したい。

**判定例**　上流の許可が表示付きのみならD経由は空。無条件の複製と条件付きの販売が分かれていれば複製は残る。

#### 0002　§10.2　特定ファイルの明示的な適用除外を定義する

Issue案　・　PR案　・　差分　｜　本文 +14 語　｜　N3 N4 O7

公開時に全体の通知と一緒に一つのファイルへ「ACDを適用しない」とだけ記した。別の許諾名が無くても除かれるか。

**現行**

> puts under other terms instead of this Dedication.

**修正案**

> puts under other terms instead of this Dedication or expressly excludes from this Dedication. This exclusion does not revoke an earlier application.

権限者が期限内に特定した除外を認める。単なる権利留保や追加条件の規則を残す。 除外後の権利根拠は別途必要になる。既に許諾したものを後から撤回する道にしない。

**判定例**　同日付の明示除外と、All rights reserved だけの行を区別。既存の適用も独立に確認する。

#### 0003　§4.1　受領者・献呈者・承継人の資格を別々に書く

Issue案　・　PR案　・　差分　｜　本文 +1 語　｜　N2 N3 O7

Dの特許を買った者が同時にコードの利用者でもある。§7.2が誰に掛かるかで、買主の約束と利用者としての自由が混ざる。

**現行**

> other than in Your capacity as a Dedicator, so far as Section 7.2 binds You, or as Section 8 states.

**修正案**

> except in Your capacity as a Dedicator or to the extent Section 7.2 binds You. Section 8 addresses warranties and liability.

例外を二つの独立した資格に分け、免責の参照を独立文にする。 免責を例外の列から外すと§4.1との優先関係を再度問われ得る。§6.5と§8を併読する。

**判定例**　取得した権利では§7.2が働き、以前から持つ無関係の特許は取得だけで追加されず、通常の利用者に義務が増えない。

#### 0004　§5.6　行使権しかない特許にも不行使の約束を残す

Issue案　・　PR案　・　差分　｜　本文 +2 語　｜　N3 N5 N7

Dは適用前に特許を売り、行使権だけを残した。Dの別製品に当たる請求項を§5.6が不行使の約束から落とし得る。

**現行**

> a Patent Claim, or a claim that Section 2.5(d) reaches.

**修正案**

> a Patent Claim, or a claim that Section 2.5(b) or 2.5(d) reaches.

§2.5(b)の対象を例外に明示する。§2.3の特許許諾と、所有者の権利は変えない。 Dが自社製品について行える請求も減り得る。適用前の契約で必要な支援に関する留保は残す。

**判定例**　適用時以降に所有も支配もなく行使のみ可能な請求項を使い、Dの不行使は残り、特許許諾と第三者の拘束は増えない。

#### 0005　§2.3　寄与の組合せ制限を同じ素材ごとに判定する

Issue案　・　PR案　・　差分　｜　本文 -14 語　｜　N3 N5 N7

寄与Aの後に同じ人が無関係のBを通常の通知で公開した。Aの組合せ特許まで広がる読みが残る。

**現行**

> Where the Dedicator applies this Dedication to the Work only as Section 10.4 states, the only material in paragraph (a) with which subject matter in each of the Dedicator's Contributions is combined is the material that Contribution was submitted for inclusion in,

**修正案**

> For each Contribution to which the Dedicator applies this Dedication only under Section 10.4, paragraph (a) considers combinations only with the material for which that Contribution was submitted,

only の判定単位を寄与ごとに絞る。最初の収録時点と未収録時の基準を維持する。 一人分のWork全体で見る広い読みからは狭くなる。部分的に同じ素材を重ねて公開した場合は同一性の記録が要る。

**判定例**　Aと別のBへの通知では制限が残る。Aそのものにも独立に適用した場合と、(b)の処理結果を分ける。

#### 0006　§2.2　改変物と集合物を配布の目的語にも入れる

Issue案　・　PR案　・　差分　｜　本文 +15 語　｜　O3 O4 O9 N4

翻案に当たらない派生物を原条件で再配布する。作成の列には派生物・集合物があるが、配布の末尾は翻案までとなっている。

**現行**

> the Work and any adaptation of it.

**修正案**

> the Work, any adaptation or other derivative work of it, and any collection containing it, to the extent of the Covered Rights.

作成と配布の列のずれを埋め、他者の寄与への許諾を避ける。 冒頭の包括許諾と§4.3で足りる読みが強い。列挙の追加が限定解釈を誘う可能性もある。

**判定例**　改変したソースとビルド済みの派生物を同じ条件で配布でき、同梱した独立ライブラリに新たな条件が付かない。

#### 0007　§5.5　取得速度と取得不能を区別する

Issue案　・　PR案　・　差分　｜　本文 +21 語　｜　O2 O10 N3

サービスが毎分の帯域を許すが、転送完了前に毎回切断し再開もできない。技術的制御と明記された条項で扱いが割れる。

**現行**

> except a term limiting only the rate of obtaining it.

**修正案**

> except a term or measure that limits only the rate of obtaining it and permits retrieval of a complete copy, in one transfer or in parts, while the copy is offered.

速度だけの制限を技術措置にも広げ、実際に完了できる場合に絞る。既取得物の利用に触れない。 提供期間をいつ確定できるかは残る。§8.1の提供継続義務を作らず、利用者・回線差をどこまで見るかが課題。

**判定例**　同じ速度で、再開不能のまま中断する経路と、分割再開して全量が届く経路を比較。取得後の利用制限はどちらにも足さない。

#### 0009　§10.1　通知例で権利放棄の範囲を言い過ぎない

Issue案　・　PR案　・　差分　｜　本文 +4 語　｜　N3 N4 N6

通知例だけ読んだ人が、他人のコードや人格上の権利まで処理済みと誤解する。

**現行**

> No rights in this work are reserved. No conditions are imposed on the work.

**修正案**

> Section 4.1 states the exceptions to the rule of no conditions. Others may hold rights in the work.

通知の冒頭に他者の権利が残り得ることを示し、例外のある§4.1を絶対化しない。 冒頭の無条件性が読みにくくなる。例外の中身は全文を読まないと把握できない。

**判定例**　抜粋を読んでも第三者の権利処理を保証しない。寄与先の特許通知と全文優先の文を保つ。

#### 0010　§10.4　寄与の表示と別経路での適用を混同させない

Issue案　・　PR案　・　差分　｜　本文 +14 語　｜　N3 N6 O7

以前に独立して献呈したコードを、今度は議論専用として投稿した後に収録した。表示から過去の許諾も消えたように読める。

**現行**

> can determine what this Dedication does not cover.

**修正案**

> can identify what is excluded under this submission route. This identification does not determine coverage under any other application of this Dedication.

表示の意味を今回の投稿経路に限る。独立の適用の存否を確定する調査責任を足さない。 収録された素材全体の権利地図を欲しい人には情報が足りない。公開者が任意に別経路の証拠を添える余地を残す。

**判定例**　今回の除外表示を維持しつつ、過去の公開通知を読んだ受領者が旧許諾を使える。非公開の実名を要求しない。

#### 0011　§1.8　結果の中の複製と結果全体を切り分ける

Issue案　・　PR案　・　差分　｜　本文 +13 語　｜　N3 N7 O2

出力に元のソース一行が残った。埋め込まれた写しがResultではないため、出力全体も外す解釈を試す。

**現行**

> is not itself a Result.

**修正案**

> is not itself a Result. Its presence alone does not prevent the surrounding data from being a Result.

複製部分にWorkの扱いを残したまま外側の処理結果を判定する。 全体が複製といえる場合の境界は残る。複製を包むだけで特許の範囲が広がらないよう§2.3(b)を保つ。

**判定例**　コンパイルしただけのオブジェクトは複製。コード片を含む新たな埋め込みデータは外側を別に判定する。

#### 0012　§7.4　受益者の条項で直接許諾を狭めない

Issue案　・　PR案　・　差分　｜　本文 +12 語　｜　O7 N3

まだ写しを取っていない利用者が、受益者の列にいないため直接許諾も持たないと読む。

**現行**

> as an intended beneficiary, to the fullest extent the law permits.

**修正案**

> as an intended beneficiary, to the fullest extent the law permits. This Section does not limit who holds a licence under Section 2.4.

約束に依拠できる人の列と、許諾の始期・相手方を分ける。 §2.4と重なる。これを加えても、未受領者が独立に約束を執行できるかは決まらない。

**判定例**　未受領者に§2.4を認め、§7.4に基づく依拠の明記は受領・取得後とする。

#### 0016　§4.3　同条件での再配布を明示する

Issue案　・　PR案　・　差分　｜　本文 +11 語　｜　O3 O9 N4

改変版を再配布する際に、原条件で配れることが「どんな条件でも」からの推論に留まる。

**現行**

> and any adaptation or collection containing it, on any terms You choose, including terms incompatible with this Dedication.

**修正案**

> any adaptation or other derivative work of it, and any collection containing it on any terms You choose, including the terms of this Dedication and terms incompatible with it.

同じ条件という選択肢を明示し、独自部分に異なる条件を選ぶ自由も残す。 原条件を選ぶと新しい素材への適用を意味する場合がある。単なる通知の保持と区別する。

**判定例**　同条件の改変版と別条件の自作追加部分をともに許し、§5の制限と元の直接許諾を残す。

#### 0025　§1.7　一度支配したが所有していない請求項の扱いを揃える

Issue案　・　PR案　・　差分　｜　本文 +1 語　｜　N3 N4

許諾できる支配だけが一時的にあり、後に終了した。定義の前半は支配を含むが、存続文は所有しか名指さない。

**現行**

> A claim the Dedicator owns, solely or jointly, when applying this Dedication or at any later time remains a Patent Claim after the Dedicator ceases to own it,

**修正案**

> A claim the Dedicator owns (solely or jointly) or controls when applying this Dedication or at any later time remains a Patent Claim after that ownership or control ends,

定義の時点基準と存続文を合わせる。第三者を新たに拘束する効果にはしない。 既に前半で足りる読みがある。支配終了後の対抗力はこの用語だけでは決まらない。

**判定例**　一時支配、適用前だけの支配、行使しかできない場合を分け、特許権者が拘束されるとは書かない。

#### 0032　§7.5　担保設定時の請求の基準時を明記する

Issue案　・　PR案　・　差分　｜　本文 +7 語　｜　N3 N5

Dが§2.5(d)の請求の基礎となる権利に担保だけ設定した。主節は担保を含むが従属節にはその時点がない。

**現行**

> when it is transferred or licensed,

**修正案**

> when it is transferred, exclusively licensed, or made subject to the security interest,

担保設定時にも基礎となる請求の有無を判定する。単なる担保と実際に行使権を得る場合を分ける。 授権範囲を広げる変更になり得る。譲渡と違って担保だけでは支配が移らないため§7.2(b)の要件を残す。

**判定例**　担保設定時のDの約束を確認し、行使資格をまだ得ていない担保権者の拘束を先取りしない。

### 別に比較する18案

#### 0008　§7.2　承継した約束に付く例外を同じ範囲で引き継ぐ

Issue案　・　PR案　・　差分　｜　本文 +33 語　｜　O1 N2 N3

権利を取得した会社が有償で写しを渡す。§1.3で献呈者にならないため、料金に関する例外の主語とずれる。

**現行**

> This Dedication binds, to the fullest extent the law permits:

**修正案**

> Each person bound by this Section has the benefit of the exceptions in Sections 5.4 and 5.5 as if that person were the Dedicator, solely as to the obligations that bind that person. This Dedication binds, to the fullest extent the law permits:

引き継ぐ義務の範囲だけ例外を対称に適用し、会社全体を献呈者にはしない。 §5.4(c)以外の例外まで買主が使える。受領者保護を優先して料金だけに限る選択もある。

**判定例**　写しの代金と利用許諾の対価を分ける。取得外の資産、新たな独自のサービスに自動で義務を作らない。

#### 0013　§8.2　履行命令と金銭責任の判定を分ける

Issue案　・　PR案　・　差分　｜　本文 +17 語　｜　N2 N3

登録書類への署名拒否について、履行命令が免責の外なら損害賠償も自動で認められるという読みが生じる。

**現行**

> Section 8.2 does not limit an order to perform a covenant or undertaking in this Dedication.

**修正案**

> Section 8.2 does not limit an order to perform a covenant or undertaking in this Dedication. That exception does not itself create a right to such an order or determine liability for damages.

免責から外すことの射程だけを書く。新しい救済を作らない。 否定文が増え、免責のない法域でも救済を否定したと誤読され得る。

**判定例**　単純な署名拒否で履行命令と賠償を別にし、同じ拒否が故意の違法行為と認定された例でも(a)を残す。

#### 0014　§2.1　共有持分の帰属と放棄行為による移転を分ける

Issue案　・　PR案　・　差分　｜　本文 +15 語　｜　N3 N4

持分が法の作用で他人に渡る場合を想定する直後に、放棄は何も移転しないと書くため両立が見えにくい。

**現行**

> Surrender transfers no rights.

**修正案**

> The Dedicator makes no assignment by surrender. This does not prevent a right from passing by operation of law.

任意の譲渡と法の作用を区別し、共有者向け例外がいつ止まるかには触れない。 法の作用を広く認める表現は、放棄を譲渡と扱う法域で当初の防御を弱める可能性がある。

**判定例**　放棄で別の共有者へ帰属する場合は先に例外を適用。第三者に帰属する仮設例と区別する。

#### 0015　§2.5　既存契約による支援の例外を支援だけに結び付ける

Issue案　・　PR案　・　差分　｜　本文 +12 語　｜　N3 N6

所有者から求められた協力義務を、行使権者本人が受領者を訴える許可まで広げて読む。

**現行**

> the Dedicator applied this Dedication;

**修正案**

> the Dedicator applied this Dedication. This exception does not permit the Dedicator itself to assert the claim;

適用前の契約で必要な支援と、本人の独立行使を分ける。 共同原告としての参加が必須の契約に抵触し得る。既存契約を事前に読む必要がある。

**判定例**　資料を渡す協力と、自ら原告として権利行使する場合を分け、契約の事後拡張を除く。

#### 0017　§2.2　上流条件を受け入れる人に限り別個の再許諾を認める

Issue案　・　PR案　・　差分　｜　本文 +32 語　｜　N3 N5 N8 O7

Dには表示条件付きでだけ再許諾する権限がある。条件付きでも受領を望む利用者がいる。

**現行**

> As to a Covered Right the Dedicator has under a licence, the licence in Section 2.2 reaches only what, when Section 2.2 first reaches that right or at any later time, the Dedicator may grant without breaching an obligation to, or incurring a payment to, another person.

**修正案**

> As to a Covered Right the Dedicator has under a licence, the licence in Section 2.2 reaches only what, when Section 2.2 first reaches that right or at any later time, the Dedicator may grant without breaching an obligation to, or incurring a payment to, another person. If that right can be sublicensed only on the owner's conditions, the Dedicator separately offers that sublicence on those conditions to the extent authorised. They do not qualify any other grant here.

別個の申込みとして明記し、条件を満たせる人の経路を残す。0001と択一。 見えない条件を取り込む危険がある。条件が非商用限定なら別経路もオープンとは扱えない。N5・N8の難点が大きく、比較専用。

**判定例**　上流禁止なら申込みなし。許容範囲内でも条件文が不明なら配布可と結論しない。

#### 0018　§10.2　除外には置き換える条件の特定を求める

Issue案　・　PR案　・　差分　｜　本文 +11 語　｜　N3 N6

配布物中の一行で適用を否定したが、代わりの条件は書かなかった。

**現行**

> puts under other terms instead of this Dedication.

**修正案**

> puts under other terms instead of this Dedication. A statement of exclusion that identifies no alternative terms is insufficient.

「ACDではない」だけでは足りないと定める。0002と択一。 明示的な拒否を無効にして意に反する適用を招く。権限のない第三者の行為まで有効にはできない。

**判定例**　対象外を最初から全体通知の対象に含めない場合と、対象に含むが拒否だけ添えた場合を区別。§10.4の辞退に波及させない。

#### 0019　§5.5　速度だけの規約に限って例外を認める

Issue案　・　PR案　・　差分　｜　本文 +12 語　｜　O2 O10 N3

規約に書かずサーバーだけが抑制する。文言上の例外が技術的措置も含むか。

**現行**

> except a term limiting only the rate of obtaining it.

**修正案**

> except a term limiting only the rate of obtaining it. This exception for a term does not extend to a technical measure.

規約だけを例外に残し、措置はほかの条文で判断する。0007と択一。 取得を実質的に拒否する規約の限界は残る。技術的措置の存在が当然に違反になるわけでもない。

**判定例**　毎秒の上限を同じにし、規約のみ・措置のみ・両方の三つを比べる。措置の適法性までは断定しない。

#### 0020　§7.2　承継人に写しとサービスの対価だけを明記する

Issue案　・　PR案　・　差分　｜　本文 +21 語　｜　O1 N2 N3

買主が原価で記録媒体を売る場面に絞って、料金例外の主語のずれを直したい。

**現行**

> This Dedication binds, to the fullest extent the law permits:

**修正案**

> Section 5.4(c) applies also to a copy or service provided by a person bound under this Section, on the same terms. This Dedication binds, to the fullest extent the law permits:

§5.4(c)だけを明示し§5.5まで広げない。0008と択一。 他の例外は承継人に使わせないという反対解釈が生じ得る。

**判定例**　写しの供給への合意済み支払だけに効かせ、再配布ごとのライセンス料を外す。

#### 0021　§8.2　除外情報を欠いたときの賠償免責を見直す

Issue案　・　PR案　・　差分　｜　本文 +12 語　｜　N2 N6

除外された寄与の表示漏れで下流が損害を被った。単なる不表示は権利行使ではない。

**現行**

> in Section 3.1, 5.1, or 7.5.

**修正案**

> in Section 3.1, 5.1, or 7.5, or of the undertaking to identify material and persons under Section 10.4.

§10.4の識別義務違反を免責の例外へ加える。賠償責任自体を新設しない。 大量の寄与を扱う無償の献呈者も重い危険を負う。§10.4の匿名性の留保を維持する。

**判定例**　単純な記載漏れの扱いだけ変え、守秘した実名の非開示、単なる受領者、履行命令の結論は保つ。

#### 0022　§8.2　管理団体の識別漏れを権利行使と別に挙げる

Issue案　・　PR案　・　差分　｜　本文 +14 語　｜　N2 N6

管理団体名を示さずD自らは請求しない。§2.5が(c)に列挙されただけで不表示も含むか。

**現行**

> in Section 3.1, 5.1, or 7.5.

**修正案**

> in Section 3.1, 5.1, or 7.5, or of the undertaking to identify the organisation, material and rights under Section 2.5(a).

識別の不履行を明示して単なる不作為にも例外を広げる。 団体が請求する権利は残る。被害と因果が別に必要となる可能性を説明する。

**判定例**　団体の請求のみでDの違反とせず、適用前に委ねた対象の表示漏れと、正しい表示後の請求を分ける。

#### 0023　§8.2　公簿への署名の不履行を免責例外に含める

Issue案　・　PR案　・　差分　｜　本文 +1 語　｜　N2 N6

登録に必要な署名を拒否した後で権利が移り、履行命令だけでは間に合わないと仮定する。

**現行**

> in Section 3.1, 5.1, or 7.5.

**修正案**

> in Section 3.1, 5.1, 7.5, or 7.6.

§7.6の約束も賠償免責から外す。 匿名の献呈者には本人情報の公開を求めない。費用の担保と真に公簿に必要な文書の特定が要る。

**判定例**　費用を依頼者が負担する登録必須書面で試し、私的な証明書への署名拒否とは分ける。

#### 0024　§1.2　物そのものの所有権をWorkから切り離す

Issue案　・　PR案　・　差分　｜　本文 +10 語　｜　N3 N5

一点物の原稿に通知を貼った。媒体の所有権が許諾や放棄の対象かが問題になる。

**現行**

> this Dedication's text.

**修正案**

> this Dedication's text. Ownership of a physical object embodying the material is unaffected.

原物の所有関係を動かさず、そこに表現された素材を対象にする。 媒体所有に基づく請求まで§2.5(d)から外すと読まれる余地がある。デジタル媒体の保有権と利用権も分ける。

**判定例**　原稿の引渡しを求められず、適法に得た画像の複製・改変の許諾は残る。

#### 0026　§2.3　評価に使った事実と特徴の由来を区別する

Issue案　・　PR案　・　差分　｜　本文 +8 語　｜　N3 N7

評価データで既存の二モデルを順位付けしただけで、その発明がデータから来た扱いになるか。

**現行**

> or was the starting point for what was made.

**修正案**

> was used to evaluate or select a model, or was the starting point for what was made.

単なる評価・選別を由来の十分条件から外し、実際に教示・体現した特徴は残す。 評価で新たな特徴を取り込んだ場合まで排除すると狭すぎる。merely の作用を残す。

**判定例**　評価のみと、比較中に内容から新しい規則を抽出した場合を分ける。

#### 0027　§2.5　管理委託の例外を契約更新の時点で区別する

Issue案　・　PR案　・　差分　｜　本文 +16 語　｜　N3 N6

団体が一方的に規約を変えた後、Dが別条件で更新契約を結ぶ。適用前の委託扱いが続くか。

**現行**

> as later changed without the Dedicator's agreement.

**修正案**

> as later changed without the Dedicator's agreement. A renewal on changed terms agreed to by the Dedicator does not qualify under this exception.

同意した変更後の更新について例外の終点を置く。 契約による自動更新に黙示の同意があるかまでは決まらない。権利が自動的に戻るとはいえない。

**判定例**　一方的変更と合意変更を比較し、いずれでも団体の権利の消滅を推定しない。

#### 0028　§4.2　ソース開示の免除とソースの配布許可を併記する

Issue案　・　PR案　・　差分　｜　本文 +16 語　｜　O2 N4

受領者に開示義務がないことを、ソースを配れない、または常に手に入るという説明に転用してしまう。

**現行**

> inform anyone of anything.

**修正案**

> inform anyone of anything. Section 2.2 permits distribution in source and object form whether or not You exercise both permissions.

許可と義務を明示的に分ける。配布物の入手経路に関する確認を残す。 §2.2の反復。ライセンス外の配布実態について条文は保証しない。

**判定例**　ソースのみ・バイナリのみの配布許可を確認し、後者の入手経路をOSD 2の別欄に記録する。

#### 0029　§2.6　別作品に共通する素材をWork内の利用に限定する

Issue案　・　PR案　・　差分　｜　本文 +6 語　｜　N5 O7 O8

同じ映像断片が献呈済み教材と、別の未献呈作品の双方にある。共通部分をどの経路から取ったか追えない。

**現行**

> except as to any part of it as contained in the Work.

**修正案**

> except for the part incorporated into the Work and uses of that part as taken from the Work.

未献呈作品の原版から直接取った場合を切り離す試案。 入手経路の立証を受領者に負わせると§2.4の趣旨に反する。採用を保留し、同一性を重視する現行との比較に限る。

**判定例**　教材からの抽出、未献呈原版からの抽出、出所不明の同じ断片を分け、経路による不利益を記録する。

#### 0030　§9.1　境界が争われる場合にも解釈規則を及ぼす

Issue案　・　PR案　・　差分　｜　本文 +5 語　｜　N3 N5

裸の否定と公開通知が重なり、対象範囲を先に決めないと解釈規則が使えない。

**現行**

> For Covered Material, the reading giving You more prevails.

**修正案**

> The reading giving You more prevails, including in determining whether material is Covered Material.

対象範囲の争いにも同じ優先規則を与える。 権限の問題を解釈で補う危険があり、原物や特許にも波及し得る。0002・0024との相互作用を別に審査する。

**判定例**　曖昧な範囲でだけ働かせ、明示された別条件、他人の権利、§8の免責を上書きしない。

#### 0031　§5.2　権利者ではない実演者の識別情報も列挙する

Issue案　・　PR案　・　差分　｜　本文 +7 語　｜　N3 N5

Dが添えた実演者名が、作者や現在の権利者を表さない。列挙から外れる可能性がある。

**現行**

> the Work, its author, a holder of a right in it, or terms of its use,

**修正案**

> the Work, its author, a performer or producer credited in it, a holder of a right in it, or terms of its use,

識別情報の例を広げ、Dが与えられる範囲に限定したまま扱う。 第三者の人格権や法令上の制限は解消しない。虚偽の表示は例外のまま残る。

**判定例**　Dが付したクレジットと独立第三者が付したものを分け、虚偽の推薦表示を許さない。
