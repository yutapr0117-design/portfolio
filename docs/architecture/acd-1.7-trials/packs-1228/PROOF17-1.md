# PROOF17 の手書きの冊 1/2（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-28）／元の zip の sha256: `3e0ad7d34f8e35f3…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。元の文書の中の番号は `CQ17R NNNNN`。どれを採ったかは [READINGS-C.md](READINGS-C.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

## 1.7の改稿で先に決めたいこと

OpenAI Codex（ChatGPT）　｜　2026-12-27　｜　作成者側の比較資料

**最初に 60001 の方針を決める。** §2.2の最後で、権利の一部が受領者へ条件付きで届くのか、届かないのかが分かれる。ここはライセンスの効果に直接関わる。[OSIの新規ライセンス基準3](https://opensource.org/licenses/review-process) が問うのは曖昧さが適用に実質的な影響を与えるかどうかである。[草案の既知の限界 第2節19項](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7.known-limits.md#L135) もここを未解決としている。

### 判断を分ける具体例

企業Uが音声コーデックを作り、会社Dだけに、受領者へ表示義務を引き継がせる場合に限って再許諾を認めたと仮定する。Dは自作アプリと一緒にACDを付け、Rがアプリを取り出して再配布する。比較の対象は一つのコーデックに対する著作権だけとする。

| 事実 | 元の1.7で確認する点 | 60001を採ったとき |
|---|---|---|
| UからRへの許諾はなく、表示を求めなければDは違反する | §2.2により表示条件付きで通る読みと、通らない読みがある | この経路では許諾が届かない。Dのコードに関する許諾は別に残る |
| Uが別途Rへ直接許諾し、Rはその条件を満たす | Dの付与分の議論は残るが、直接の経路がある | Uの条件は直接の許諾に由来する。Dからの権利に混ぜない |
| UがDに追加条件なしでの再許諾も認める | 支払義務や他の制約が残っていないか | 調べた権利について全条件がそろえば、Dからの経路が残る |
| Uの同意はRの最初の配布より後 | §2.4の始期と§2.2の later の関係が問題になる | 過去の利用まで治癒するとは言えない。法域別確認が残る |

**推奨する選択**　本人が追加条件なしで渡せる権利に範囲を限定する方向を支持する。ただし、上流の限定許諾にしか頼れない実例があると利用者に不利になる。配布予定の一つのプロジェクトで第三者部分を特定し、各部品に直接許諾又は再許諾権限があるかを点検する。通らないものがあれば権利処理か配布範囲の見直しが先になる。新たな調査義務を受領者に課す案は含めていない。

### 優先順位と反対理由

| 順番 | 関連する差分 | 採否のところで読む反例 |
|---|---|---|
| 1 | 60002 と 60017 | 最初に§4.3だけを直す。原作の行が残らないビルド成果物と独立ソフト入りの集成物をテストし、§2.2で重ねて明示する必要性を再判定する。既に広い許諾を列挙でかえって狭めていないか |
| 2 | 60003 と 60034 | 受領後に権利を購入しても単なる受領に条件は付かない。譲受人が自己の特許全部まで許諾する読みも避ける。利用者、適用者、取得者の立場を別々に評価する |
| 3 | 60004 と 60007 | 企業が別作品を公開した途端に、昔の一行の修正について全組合せに特許許諾が広がるか。さらに執行権しかない特許を、許諾と不行使の二列で検討する。60007は約束だけを明示的に維持する |
| 4 | 60009 と 60015 | 1日に秘密送信、3日に一部だけ別条件を表示、5日に権利移転、8日に収録して初めて一般公開。投稿時の全面辞退、部分除外の期限、当初の権利、収録者の開示を分ける。公開のない場合も確かめる |
| 5 | 60010 と 60018 | 自動提出者のログだけに特許告知がある場合、実際に指示した人に事前に示されたか。短い通知例をファイルに置いても投稿窓口での告知とは限らない |
| 6 | 60005 と 60029 | 1 GiBを毎秒1 KiBで取得するには中断なしでも約12.14日かかる。24時間で消え、再開もできないなら速度の例外をそのまま説明に使えない。配信するコピーの代金と再配布許可料を区別する |

**文章量の費用**　当初の5,251語から優先案で5,392語、全案で5,631語になる。1.6の5,395語と比べると優先案でも差は3語。短縮の利点を維持したい場合は、上表を出発点に個別選択する。§10.1の短縮案は元の通知例にあったプライバシー関係の不行使の注意書きを省いている。短さを優先するか、誤解予防を優先して戻すかも判断に含める。

### 提出理由が残るか

新設の理由として検証したいのは、受領者に表示を要求しないこと、結果の特定の特徴に対する明示の特許許諾、許諾を条文上終了させない仕組みが同時に必要になる実例である。ここにある仮想例から実需は証明できない。次の反例に耐えない場合は新設理由の強さを下げて説明する。

| 比較対象 | 既存の文言で説明できること | 新設理由を取り下げる手掛かり |
|---|---|---|
| [0BSD](https://opensource.org/license/0bsd)・[MIT-0](https://opensource.org/license/mit-0) | 表示保持を条件としない広いソフトウェア利用。特許の明示はない | 解決したい問題が表示の手間だけで、特定の特許付与を必要としない |
| [Unlicense](https://opensource.org/license/unlicense) | パブリックドメインへの献呈とソフトウェアの利用・改変・配布についての明文 | ソフトウェアの献呈が主目的で、特許の明示や処理結果との関係を要しない |
| [UPL-1.0](https://opensource.org/license/UPL-1.0) | 特許と、指定されたより大きな対象の扱いがある。表示条件がある | 必要な組合せが指定範囲に入り、表示も容易なら比較優位は小さい。将来の成果物が必ず外れるとは言えない |
| [BSD-2-Clause-Patent](https://opensource.org/license/bsd-2-clause-patent) | 寄与や組合せの必然的侵害を対象とする明示の許諾とソース・バイナリの表示条件 | 実際の機能が既存の対象に収まり、表示も残せる |
| [BlueOak-1.0.0](https://opensource.org/license/BlueOak-1.0.0) | 貢献者が許諾できる特許について広い文言があり、合意や通知・是正の規定がある | 単に訓練に使う例でこの許諾が十分なら、学習という用語だけで差を主張できない |

英語での内部説明案

> We are testing a narrow claim about a distribution path. A component author controls a specific patent claim. A model developer learns the relevant feature from the component, and a downstream distributor ships the result separately. Which approved licence already gives an express grant for this feature on that path without a notice condition? If the feature came from another source, or the author cannot license the claim, this example does not support our proposal. A real example would need evidence of those premises and an explanation of why the existing options are insufficient.

### 新規ライセンス基準と提出前の作業

[OSIの審査手順](https://opensource.org/licenses/review-process) と [Open Source Definition](https://opensource.org/osd) を基準とする。N1〜N8は審査手順にある新規ライセンス向け8項目の掲載順を示すこの資料の略記。OSDの番号とは別。

| 観点 | 確認先 |
|---|---|
| N1 誰でも再利用できる | §10.3、60039、60040。プロジェクトの役職名や文書名と利用を切り離す |
| N2 許諾者を構造的に優遇しない | 60006、60014、60035。承継先の対価と識別漏れの救済の釣り合い |
| N3 重要な曖昧さを残さない | 60001、60003、60004、60007、60008、60009。結論の変わる事実を特定する |
| N4 文法と構文 | 60018、60020、60024、60034。例外の適用先を追跡する |
| N5 全適用形態の適合 | 60010、60015、60018、60027。通知、投稿、併用を別経路で試す |
| N6 提出時点で履行可能 | 60005、60010、60015、60023。実際の配布手順で負担を計測する |
| N7 既存ライセンスで埋まらない必要性 | 60016と上の比較。実例・技術者の確認・競合を反証として残す |
| N8 本文だけで完結する | 合成した全文を読む。説明資料やテストで初めて定まる義務があれば書き直す |

OSD 1は60029、2は60005と実物のソース提供、3・4は60002と60017、5・6は§4.2の末文と60003、7・8は60022、9は60027、10は60026を起点に再読する。提出に際し明示を求められる3・5・6・9は、選定した版で個別に根拠を記す。§4.2でソース開示を条件にしないことと、配布しているプログラムについて好ましい改変形式のソースを入手できることを区別する。

自然人の提出者と管理者の連絡先、英語プレーンテキスト、固有名・版・既存識別子の有無、実際の使用先、法的レビューの有無、開発にAIを使った範囲を当該版に即して確認する。適用中の1.6を1.7の実績に含めない。OSIの手順では、審査中の版を変更したい場合はその版の取下げと再提出が必要になる。リポジトリ独自の固定期間とは別の手続である。

### 変更一覧を更新する際の見落とし

[既知の限界の第25行](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7.known-limits.md#L25) は、14項を二通りに読めない群に含めた直後、14項の明示的な否定に二つの読みがあると認めている。[第56行](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7.known-limits.md#L56) も、確認した17項以外には解釈の分岐がないと読める。[14項そのもの](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7.known-limits.md#L125) は同じ問題を未決としている。集計は「検討済みの数」と「列挙できた分岐の全数」に分ける。

60008 を採らない場合に説明へ足す文案

> The seventeen entries above are the entries assessed in that pass. Item 14 also raises a separate scope question. If the only file-level statement excludes this Dedication without naming substitute terms, the two readings differ on whether a recipient has a grant for that file at all. That case needs its own assessment.

60008を採る場合の文案

> A narrower notice may expressly exclude the identified material without selecting another licence. Check the actor and the deadline. A generic reservation of rights still does not identify an exclusion on its own. A recipient may therefore have to seek a separate grant for the excluded file.

前者を使って件数だけを18に増やすと、未実施の評価を済ませたことになる。後者の場合も、§10.4の投稿時の声明、§10.2による素材単位の除外、§9.1の解釈の優先規則にはそれぞれ別の役割が残る。60008、60015、60038のどれを採るかに合わせて書き分ける。

## 1.7 草案の英文変更案　PROOF17

OpenAI Codex（ChatGPT）　｜　基準からの差。各項の効果は仮説であり、1.4との公式変更一覧の代用には使わない。

### 60001　再許諾に追加条件が必要な権利の扱い

部品の持ち主が中間者だけに再許諾を許した。表示を受領者に強制しないと中間者が違反する場合、受領者が得る権利は何か。

追加条件なしで渡せる範囲に限定し、権利者が直接与える許諾を保つ。

権利や負担の選択を伴う案。[1.7草案 §2.2](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L174-L178) の英語本文を直接変更する。語数差は +14 語。

#### 置換前

> As to a Covered Right the Dedicator has under a licence, the licence in Section 2.2 reaches only what, when Section 2.2 first reaches that right or at any later time, the Dedicator may grant without breaching an obligation to, or incurring a payment to, another person.

#### 置換後

> For a Covered Right held under a licence, this grant reaches only what the Dedicator can grant on these terms, without imposing any additional condition on You, breaching a duty to another person or incurring a payment to another person, when this grant first applies to the right or later. Any licence You hold directly from the upstream rightsholder remains separate.

### 変更一覧で再評価する効果

Narrower if a conditional pass-through was otherwise available. A downstream condition cannot be imported through the intermediary's grant. Independent upstream licences stand.

[変更一覧 1.7-16](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/CHANGES-ACD-1.7.txt#L152) を起点に1.4との差を再確認する。条件付きで渡ると期待した受領者は許諾を失い得る。上流権限を確保できない部品を同梱しない運用が必要になる。

### 検証

表示必須の限定許諾と無条件の許諾を別々に試し、上流の直接許諾を変えない。

### 60002　同じ条件での改変版とビルド成果物の配布を明記

派生ソフトの実行形式は原作のファイルをそのまま含まない。配布の対象が原作を含む翻案だけなら、同一条件で出せるかが曖昧になる。

改変したソースからのビルドと派生物・集成物を挙げ、同じ条件を選べると明記する。

先に検討する明確化案。[1.7草案 §4.3](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L314-L318) の英語本文を直接変更する。語数差は +17 語。

#### 置換前

> You may distribute the Work, and any adaptation or collection containing it, on any terms You choose, including terms incompatible with this Dedication.

#### 置換後

> Within the rights granted here, You may distribute the Work, adaptations, derivative works, collections containing the Work and software built from modified source code on the same terms as this Dedication or any other terms You choose, even incompatible ones.

### 変更一覧で再評価する効果

Expressly allows distribution under identical terms, including software built from changes. Preserves the licensor's collateral promises and the boundary of the grant.

[変更一覧 1.7-31](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/CHANGES-ACD-1.7.txt#L322) を起点に1.4との差を再確認する。第三者コードへの許諾まで拡張した印象を避けるため、権利の限界を冒頭に置く。

### 検証

原作を含まない派生バイナリを同条件で、集成中の独立ソフトを別条件で配れることを読む。第5節の留保も維持する。

### 60003　受領者と承継人の立場を分ける

企業が一度コピーを受け取り、後から権利を買う。§7.2の拘束がDedicatorだけに係ると読めば買主の約束が消える。

受領・行使を理由とする負担を排し、適用者の約束、§7.2の拘束、§8の射程を別文にする。

先に検討する明確化案。[1.7草案 §4.1](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L294-L298) の英語本文を直接変更する。語数差は +16 語。

#### 置換前

> This Dedication imposes no condition, obligation, or restriction upon You in respect of Covered Material, other than in Your capacity as a Dedicator, so far as Section 7.2 binds You, or as Section 8 states.

#### 置換後

> This Dedication imposes no condition, obligation or restriction on You in respect of Covered Material, subject only to the following provisions. You are bound as a Dedicator if You act as one. Section 7.2 independently binds the persons it names to the extent it states. Section 8 governs warranties and liability.

### 変更一覧で再評価する効果

Separates the Dedicator and other persons bound under 7.2. Preserves the effect of Section 8 and the rule against litigation-based termination.

[変更一覧 1.7-28](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/CHANGES-ACD-1.7.txt#L301) を起点に1.4との差を再確認する。二つの立場を兼ねる人が、受領者として履行を免れると読まないか確認する。

### 検証

単なる利用、権利取得、ライセンス適用の三段階で、提訴による終了も発生しないことを照合する。

### 60004　寄与だけに適用する特許の組合せ制限を素材単位にする

寄稿者が別のライブラリを自分で公開しただけで、過去の寄与に関する特許許諾がプロジェクト外へ広がる読みがある。

only の対象を同じ寄与に絞る。初回採用時点と未採用時の分岐を残す。

権利や負担の選択を伴う案。[1.7草案 §2.3](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L200-L205) の英語本文を直接変更する。語数差は -8 語。

#### 置換前

> Where the Dedicator applies this Dedication to the Work only as Section 10.4 states, the only material in paragraph (a) with which subject matter in each of the Dedicator's Contributions is combined is the material that Contribution was submitted for inclusion in, taken as it stood at that Contribution's first inclusion in it or, if never included in it, at that Contribution's submission.

#### 置換後

> For each Contribution to which the Dedicator applies this Dedication only under Section 10.4, paragraph (a) covers combinations only with the material for which that Contribution was submitted, as that material stood at first inclusion of the Contribution or, if never included, at submission. Applying this Dedication to other material does not change this limit.

### 変更一覧で再評価する効果

Potentially narrower for downstream combinations. An unrelated publication does not remove the limit for a contribution dedicated only through submission.

[変更一覧 1.7-18](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/CHANGES-ACD-1.7.txt#L168) を起点に1.4との差を再確認する。別作品を契機により広い許諾を得る読みを捨てるため、利用者には狭くなり得る。

### 検証

同一の寄与に別途適用した場合と、無関係な新作にだけ適用した場合を区別する。

### 60005　配信速度の例外から実質的な取得拒否を除く

サービスの規約とサーバー設定が同じ効果を持つ。取得が現実に終わらない設定まで速度調整に含めてよいか。

規約と技術上の措置をともに挙げ、現実的な取得を妨げるものと取得後の制約を外す。

権利や負担の選択を伴う案。[1.7草案 §5.5](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L377-L380) の英語本文を直接変更する。語数差は +15 語。

#### 置換前

> except a term limiting only the rate of obtaining it.

#### 置換後

> except a term or measure that limits only the rate of supply, leaves it practicable to obtain the copy and does not restrict subsequent use.

### 変更一覧で再評価する効果

Treats technical throttling and contractual throttling alike. A refusal in practice cannot rely on this exception. No duty to maintain a server follows.

[変更一覧 1.7-39](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/CHANGES-ACD-1.7.txt#L375) を起点に1.4との差を再確認する。実際に取得できるかはファイルサイズと回線に依存する。例外の外でも直ちに違反とは決まらない。

### 検証

同じ速度の規約と設定を同じ側に置き、完了不能の場合を区別する。ミラーで入手済みのコピーに制限を持ち込まない。

### 60006　権利の承継後も料金とサービスの例外を認める

譲受人が自ら渡した媒体の代金を請求した。約束だけを引き継ぎ、対価の例外を使えない読みがある。

引き継ぐ約束についてのみ、提供者に紐づく例外も同じ範囲で引き継がせる。

権利や負担の選択を伴う案。[1.7草案 §7.2](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L451-L452) の英語本文を直接変更する。語数差は +31 語。

#### 置換前

> proceeding Section 7.3 describes.

#### 置換後

> proceeding Section 7.3 describes. In applying Sections 5.4(c) and 5.5 to a person bound under (a) or (b), references to the Dedicator include that person only in respect of the undertaking that binds that person.

### 変更一覧で再評価する効果

Potentially less protection against charges by a successor. Carries the exceptions for copies, services and separate material along with specified undertakings.

[変更一覧 1.7-47](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/CHANGES-ACD-1.7.txt#L433) を起点に1.4との差を再確認する。受領者には従来より請求可能な相手が増える読みになる。購入者の別特許は持ち込まない。

### 検証

媒体代と利用許可料を区別し、独自の財産まで適用されないかを試す。

### 60007　執行権だけを持つ特許にも不行使の約束を残す

自社が供給するモデルに、所有も自由な許諾もできず訴える権限だけを持つ特許がかかる。§5.6の列挙に§2.5(b)の後半がない。

§2.5(b)の約束だけを維持する一文を置き、例外の列挙で特許許諾まで広がる読みを避ける。

先に検討する明確化案。[1.7草案 §5.6](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L385-L388) の英語本文を直接変更する。語数差は +21 語。

#### 置換前

> a Patent Claim, or a claim that Section 2.5(d) reaches.

#### 置換後

> a Patent Claim, or a claim that Section 2.5(d) reaches. This limit leaves the covenant in Section 2.5(b) intact even for a claim the Dedicator can enforce but does not own.

### 変更一覧で再評価する効果

Preserves the non-assertion promise for enforceable claims outside the defined Patent Claims, including as to the Dedicator's other material.

[変更一覧 1.7-41](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/CHANGES-ACD-1.7.txt#L394) を起点に1.4との差を再確認する。他社製品への権利行使に影響する可能性を確認する。第三者の特許許諾を新設しない。

### 検証

執行権のみの場合に約束を残し、無関係な請求項や契約上必要な援助にまで広げない。

### 60008　別ライセンスのない明示的な適用除外を認識する

リリース全体にACD表示があり、一ファイルだけに「このファイルにはACDを適用しない」と書かれた。別条件は指定していない。

適用しないと明示した狭い通知も同じ期限・権限のもとで有効にする。

権利や負担の選択を伴う案。[1.7草案 §10.2](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L573-L578) の英語本文を直接変更する。語数差は +29 語。

#### 置換前

> In Section 10.2, a notice placed with a Dedicator's authority

#### 置換後

> A narrower notice expressly excluding identified material from this Dedication has the same effect as one placing it under other terms, subject to the same timing and authority requirements. In Section 10.2, a notice placed with a Dedicator's authority

### 変更一覧で再評価する効果

Potentially less coverage. A timely, authorised, specific exclusion can work even without naming an alternative licence.

[変更一覧 1.7-60](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/CHANGES-ACD-1.7.txt#L553) を起点に1.4との差を再確認する。従来含まれると解釈した受領者の権利が狭まる。出所の曖昧な通知は依然として個別確認が必要。

### 検証

単なる権利留保と明示的な除外を分け、後から付けた除外に遡及効を与えない。

### 60009　秘密の寄与で実送信日と公開時点を区別する

秘密投稿後に権利を移転し、その後で本体が公開された。二つのsubmittedが同じ時点だと、移転済みの権利を拾えない。

§10.2向けのみ公開時に擬制し、保有権利と§7.2・§7.5が遡るのは実送信時と書く。

先に検討する明確化案。[1.7草案 §10.4](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L595-L599) の英語本文を直接変更する。語数差は +16 語。

#### 置換前

> as that Section states; the Dedication so applied reaches every right the person held when it was

#### 置換後

> as that Section states. For all other purposes of this Section 10.4, submission means actual sending. The Dedication so applied reaches every right within its scope that the person held when it was

### 変更一覧で再評価する効果

Makes the time of actual sending explicit for the reach back to earlier rights. The special date used for Section 10.2 remains distinct.

[変更一覧 1.7-61](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/CHANGES-ACD-1.7.txt#L564) を起点に1.4との差を再確認する。公開前に取得した第三者を実際に拘束できるかは準拠法次第。擬制で解決しない。

### 検証

送信日、譲渡日、秘密扱いの社内共有、外部への初回提供日を並べ、提供がない例も調べる。

### 60010　自動投稿時に特許を含む告知を誰が見るか定める

人が送信を設定し、後でボットが送る。特許を含む通知をボットのログだけに残した場合の扱いが不明。

窓口の表示を提出前に確認する主体を、当該送信を指図する人に結び付ける。

権利や負担の選択を伴う案。[1.7草案 §1.11](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L123-L128) の英語本文を直接変更する。語数差は +7 語。

#### 置換前

> with a notice, shown, where the material is submitted, to the person submitting it before it is submitted, that states that material submitted for inclusion is dedicated under this Dedication and that this includes its patent licence.

#### 置換後

> with a notice stating that material submitted for inclusion is dedicated under this Dedication, including its patent licence. The notice must have been shown through the submission channel before submission to the submitter or, for an automated submission, to the person directing that submission.

### 変更一覧で再評価する効果

Requires evidence that the notice reached the person directing an automated submission. Some patches could fall outside the definition.

[変更一覧 1.7-10](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/CHANGES-ACD-1.7.txt#L99) を起点に1.4との差を再確認する。無人化した一般的な自動登録が含まれない場合がある。本人の事前の包括指示の扱いを確認する。

### 検証

自動化を承認する場で事前に通知された例と、送信後にログだけを見た例を分ける。

### 60011　生成部分を特定できなくても許諾範囲を維持する

自動生成された断片を人が改訂した。asserts none が権利の不存在の保証か、行使しない約束か判然としない。

権利の存否に関する表明と行使の意思を分けて、生成箇所の調査を前提にしない。

先に検討する明確化案。[1.7草案 §3.2](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L285-L290) の英語本文を直接変更する。語数差は +4 語。

#### 置換前

> and asserts none in it.

#### 置換後

> and asserts no right in that part against You.

### 変更一覧で再評価する効果

Specifies the target of the assertion about generated material. Check whether this changes the scope of the existing denial.

[変更一覧 1.7-26](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/CHANGES-ACD-1.7.txt#L288) を起点に1.4との差を再確認する。Youの定義を通して読むため、将来の不行使まで約束したかについては第2.5節との整合を確認する。

### 検証

人手の追記がある例で、生成箇所を特定できなくても許諾が働き、第三者の権利が消えないことを確認する。

### 60012　過去の許可と新たな援助を区別する

肖像に関する請求権を独占許諾済みで、相手が独自に提訴した。旧契約が存続するだけで新たな許可といえるか。

適用前の授権の単なる存続を除き、適用後の積極的な更新・援助は別に審査する。

権利や負担の選択を伴う案。[1.7草案 §2.5](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L253-L255) の英語本文を直接変更する。語数差は +29 語。

#### 置換前

> holds through the Dedicator.

#### 置換後

> holds through the Dedicator. Under paragraph (d), the mere continuation of an authorisation given before application of this Dedication does not breach this covenant. This does not excuse renewal or assistance after application.

### 変更一覧で再評価する効果

Mere continuation of an earlier authorisation cannot by itself establish breach under paragraph (d). New assistance is assessed separately.

[変更一覧 1.7-21](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/CHANGES-ACD-1.7.txt#L209) を起点に1.4との差を再確認する。受領者に有利な継続的違反の主張を狭め得る。従前の相手が持つ請求権を消さない。

### 検証

旧契約の存続だけの場合と、適用後に新たな訴訟協力をした場合を分ける。

### 60013　有体物そのものの所有権を明示的に除く

ソース入りの試作基板に表示を付けた。実物の所有権が放棄対象に読めると寄託者と開発者の間で結論が変わる。

媒体の所有と中身の権利を切り分ける。

先に検討する明確化案。[1.7草案 §1.6](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L84-L88) の英語本文を直接変更する。語数差は +7 語。

#### 置換前

> Covered Rights exclude patent rights

#### 置換後

> Covered Rights exclude ownership of physical objects embodying the Work, patent rights

### 変更一覧で再評価する効果

Excludes physical ownership from Covered Rights even where a recipient might have argued for surrender of the object itself.

[変更一覧 1.7-6](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/CHANGES-ACD-1.7.txt#L68) を起点に1.4との差を再確認する。原作品の所有権も同時に放棄したい人には別の手続が必要になり得る。

### 検証

同じコードを二枚に書き込んだ場合、媒体の所有は変わらずコードを複製できる。

### 60014　重大な識別漏れを免責する範囲を見直す

掲載者が対象外の部品を知りながら表示せず、受領者が依存した。履行命令と金銭賠償は別の救済になる。

権利範囲を誤信させることを知った上での特定義務違反による損失を明記する。

権利や負担の選択を伴う案。[1.7草案 §8.2](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L501-L504) の英語本文を直接変更する。語数差は +23 語。

#### 置換前

> a breach of a covenant in Section 3.1, 5.1, or 7.5.

#### 置換後

> a breach of a covenant in Section 3.1, 5.1, or 7.5, or for loss caused by an omission under Section 2.5(a) or 10.4 that the Dedicator knows will mislead You about the rights granted.

### 変更一覧で再評価する効果

Adds exposure for loss caused by a knowingly misleading omission. The availability of a remedy still depends on applicable law.

[変更一覧 1.7-55](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/CHANGES-ACD-1.7.txt#L499) を起点に1.4との差を再確認する。wilful misconductと重なる可能性と、提供者のリスク増を比較する。新たな賠償原因を特定しない。

### 検証

認識がある場合と単なる誤記を区別し、法令による例外と履行命令の留保を維持する。

### 60015　秘密寄与の一部を別条件にしたときも識別対象に含める

秘密の投稿後、公開前にその一部が別条件になった。投稿そのものがContributionのままなら既存の列挙から漏れる可能性がある。

寄与の一部を§10.2の狭い通知で外した場合を明記する。

権利や負担の選択を伴う案。[1.7草案 §10.4](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L601-L607) の英語本文を直接変更する。語数差は +12 語。

#### 置換前

> material as to which a person stated otherwise, or that Section 1.11 excludes, or that was submitted for inclusion but is not a Contribution will identify

#### 置換後

> material as to which a person stated otherwise, material excluded by Section 1.11, any part of a Contribution excluded by a narrower notice under Section 10.2, or material submitted for inclusion that is not a Contribution will identify

### 変更一覧で再評価する効果

Makes the including Dedicator identify narrower exclusions within contributed material. This can increase the cost of intake.

[変更一覧 1.7-63](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/CHANGES-ACD-1.7.txt#L588) を起点に1.4との差を再確認する。収録者が把握できない通知まで探す負担を検証する。単なる再配布者に新しい条件を付けない。

### 検証

一つの入力のうち別条件の部分だけを表示し、寄与者ごとの例外と匿名性を残す。

### 60016　既存モデルの選抜だけで特徴の由来を推定しない

評価用データが勝者を変えたが、請求項に関係する機能は以前から存在した。選抜だけで学習と扱うと特許範囲を過大に示す。

選抜の事実だけでは抽出・学習に足りないと明記し、教示・具現の独立経路を保つ。

先に検討する明確化案。[1.7草案 §2.3](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L193-L198) の英語本文を直接変更する。語数差は +3 語。

#### 置換前

> the Work was processed, or was the starting point for what was made.

#### 置換後

> the Work was processed, was a starting point, or was used to choose among existing models.

### 変更一覧で再評価する効果

Choosing an existing model alone does not establish extraction or learning. Teaching and embodiment remain possible grounds.

[変更一覧 1.7-18](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/CHANGES-ACD-1.7.txt#L168) を起点に1.4との差を再確認する。探索で新しい構成を組み立てる例との境界がある。評価行為自体の許諾は変えない。

### 検証

既存候補の順位付けだけの場合と、特徴が内容から実際に抽出された場合を比較する。

### 60017　列挙された行為に派生物と集成物の頒布を含める

作成は明記されても翻案に当たらない集成物の頒布が読み取りにくい。

列挙の目的語をそろえ、集成の他の素材に権利を与えない。

先に検討する明確化案。[1.7草案 §2.2](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L165-L172) の英語本文を直接変更する。語数差は +12 語。

#### 置換前

> sublicense the Work and any adaptation of it.

#### 置換後

> sublicense the Work, adaptations and derivative works of it, and collections containing it, to the extent of the Covered Rights.

### 変更一覧で再評価する効果

Names distribution of derivative works and collections expressly within the Covered Rights. Check other contributors' independent rights.

[変更一覧 1.7-17](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/CHANGES-ACD-1.7.txt#L160) を起点に1.4との差を再確認する。派生物の派生物を際限なく列挙する必要はない。第1文の包括性を残す。

### 検証

集成本体を売れるが、第三者の個別素材について新たな権利は得ない。

### 60018　通知例で特許の全許諾や全寄与の自動適用を約束しない

窓口で通知例だけを読む人は、無権限で送った素材、未支配の請求項、除外した寄与まで対象と考え得る。

適用対象、権利の範囲、寄与の告知、第三者の権利を短い英文にまとめる。

先に検討する明確化案。[1.7草案 §10.1](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L535-L545) の英語本文を直接変更する。語数差は -19 語。

#### 置換前

> [Name or pseudonym] released this work on [date] under the Autonomous Commons Dedication 1.7 (ACD-1.7). No rights in this work are reserved. No conditions are imposed on the work. No trademark or other name, privacy, publicity, personality or data protection rights are granted (Section 6, though Section 2.5(d) covenants not to assert some claims of privacy, publicity, or personality). Machine learning and text and data mining are expressly permitted. A patent licence is granted. The work comes as is, without warranty. Section 8 excludes or limits each Dedicator's liability. Material submitted for inclusion in this work is dedicated under ACD-1.7, including its patent licence. This notice summarises; the full text governs.

#### 置換後

> [Name or pseudonym] released [identified material] on [date] under the Autonomous Commons Dedication 1.7 (ACD-1.7). You may use, modify and redistribute it, including for machine learning and text and data mining. No condition is imposed merely for receiving or using it. Patent coverage is limited by Section 2.3. Third-party rights may remain. No trademark, name, privacy, publicity, personality or data protection rights are granted. Section 8 addresses warranties and liability. Material submitted for inclusion is dedicated under ACD-1.7, including its patent licence, subject to Sections 1.11 and 10.4. The full text governs.

### 変更一覧で再評価する効果

Replaces categorical assurances in the example with bounded statements on patents, third parties and submissions. The text still governs.

[変更一覧 1.7-58](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/CHANGES-ACD-1.7.txt#L527) を起点に1.4との差を再確認する。通知に参照を詰め込み過ぎると、投稿前の特許告知が読まれなくなる。

### 検証

§1.11が求める寄与と特許の明示が残り、単なる受領に表示義務が増えない。

### 60019　モデルの配布物に含まれる複製と残余データを別々に分類する

モデルとソースの複製が同じアーカイブに入り、複製があるだけで全体をResultから外す読みが生じる。

同梱だけで他の部分の分類を決めない。

先に検討する明確化案。[1.7草案 §1.8](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L102-L106) の英語本文を直接変更する。語数差は +18 語。

#### 置換前

> is not itself a Result.

#### 置換後

> is not itself a Result. Packaging a copy with other material does not by itself determine whether that other material is a Result.

### 変更一覧で再評価する効果

Packaging alone does not classify the remaining artefacts. Copies and other data require separate analysis.

[変更一覧 1.7-8](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/CHANGES-ACD-1.7.txt#L84) を起点に1.4との差を再確認する。一つの不可分な表現の何が複製かは事実認定に残る。

### 検証

既存の設定ファイルを同梱しても生成データにはならず、重みとコピーを個別に判定できる。

### 60020　請求項の支配と他の権利の支配を別に定義する

特許を持つが許諾には第三者への支払いが必要な場合、所有と支配を同一視できない。

二つの権能を分け、どちらにも義務違反と支払いの制約を明記する。

先に検討する明確化案。[1.7草案 §1.7](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L90-L96) の英語本文を直接変更する。語数差は -3 語。

#### 置換前

> The Dedicator controls a claim or right if, and only if, at the time in question, the Dedicator has the right, without breaching an obligation to, or incurring a payment to, another person, to license it as Sections 2.3 and 2.4 state if it is a claim of a patent, and otherwise to make as to it the covenant in Section 2.5.

#### 置換後

> Control means the right, at the time in question, to license a patent claim on the terms of Sections 2.3 and 2.4 or, for any other right or claim, to give the covenant in Section 2.5. In either case the Dedicator must be able to do so without breaching a duty to or incurring a payment to another person.

### 変更一覧で再評価する効果

Presents control as two powers subject to a common no-breach and no-payment test. Separate ownership and scope questions remain.

[変更一覧 1.7-7](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/CHANGES-ACD-1.7.txt#L72) を起点に1.4との差を再確認する。許可の時点と実施時点を混同しないよう条文の時点を残す。
