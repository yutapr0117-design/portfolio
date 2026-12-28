# TEXT28 の手書きの冊（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-28）／元の zip の sha256: `5e4deee92a87f350…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。元の文書の中の番号は `CQ17R NNNNN`。どれを採ったかは [READINGS-D.md](READINGS-D.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

## 26件の重点案をどう読むか

起草支援　OpenAI Codex（ChatGPT） · 内部検討用

最初の判定は、現行文のまま両方の事例を説明できるかどうか。説明が一致し、差分に独立の効果がなければ採らない。説明が分かれたら、下記の前提を一つだけ変えて再読する。番号は投稿前の管理用。

### 先に対照する二つの判断

|事実|提案での帰結|残る問題|
|---|---|---|
|団体が自己名義で包括留保をした。献呈前の委託しか立証されていない|72001 によれば委託だけでは本人の留保に数えない|当事者の権限、団体自身の権利、本人が撤回できる範囲は別に確認する|
|同じ会員が自作を対象にするよう明示的に指図した|72001 の保護から外す|実際の違反の成否は §3.1 本文と §8.2(c) で読み直す|
|窓口 A の供給者にだけ受領者登録を義務付ける法があると仮定する|72002 ではその範囲の登録だけで提供者の違反にはしない|窓口 B から取得した人の許諾を A の登録に結び付けない|
|A の運営者が同時に商用利用禁止への同意を取る|72002 では禁止への同意まで保護しない|独立した他者のサービス規約の効力や外部法上の義務は断定しない|

両方とも §8.2(c) の免責例外を直接変えない。前段の誓約違反と扱われる範囲が変わり得る。これは受領者保護を弱める可能性もあるため、献呈者側だけに有利な仕組みにならないかを反対側からも検討する。

### 比較用の差分

|ファイル|CQ17R|適用後の語数|用途|
|---|---|---:|---|
|initial.patch|72001・72002|5,320|既知の限界 LH-147、LH-148 の読みを比較|
|shortlist.patch|72001・72002・72006・72012・72018・72023|5,394|二論点に同梱、後発法人、契約終了、代理権を加えた読み|
|policy.patch|72003・72004・72005|5,358|特許出願中の補償、外部参照、上流の遡及を法務検討|

全て同じ基準（5,251語）からの差分。重ねて適用しない。語数は区切り線以降の空白区切りで、名称・版・見出し・番号・末尾表示を含む比較値。

### 条文ごとの採否メモ

A は先に読み比べる案。B は権利義務の変動や運用負担について別途判断が要る案。いずれも合議を経ていない。

#### 72001　§3.1　管理団体による自主的な留保の帰属を限定する

A · N3 · +41 語　Issue　PR　差分

献呈前の委託先が自らの名で全楽曲の採掘を拒否した。委託しただけで会員の違反になるか。

> A Reservation made by a collective management organisation in its own name is not made by the Dedicator solely because of an earlier assignment or entrustment under Section 2.5(a). This rule does not cover a Reservation the Dedicator directs or adopts.

献呈者が指示も採用もしていない団体独自の宣言を本人の行為に算入しない。 献呈後に本人が留保を指示した場合は保護しない。撤回可能な範囲と団体自身の権利を変えない。

#### 72002　§5.1　法定の登録手続を一つの供給経路に限定する

A · N6 · +28 語　Issue　PR　差分

直接配布に限って法律が利用者登録を義務付けるとき、窓口の開設だけで誓約違反になるか。

> The Dedicator does not impose registration to the extent that applicable law requires the Dedicator to register recipients for that particular supply. No permission here depends on registration.

その供給について法が提供者に強制する登録の最小限のみを区別し、許諾取得に登録を要求しない。 任意の用途申告、他経路の利用者の登録や規約への同意はこの扱いから外す。

#### 72003　§2.5　出願公開後から登録までの行為への補償請求を扱う

B · N8 · +37 語　Issue　PR　差分

登録後に特許侵害ではなく出願中の行為の補償として請求すれば、不行使の対象から外れるか。

> Paragraph (b) also covers compensation for an act during the pendency of an application if, had the patent then been in force as granted, that paragraph would have covered the act under a claim of that patent.

最終的に成立した請求項で同じ行為を判定し、該当する補償請求も(b)に含める。 不成立の請求項や他人の独立した請求を消さない。第三者を援助する旧契約の例外も維持する。

#### 72004　§5.2　権利表示への参照だけが付いた複製を扱う

A · N3 · +33 語　Issue　PR　差分

ファイルに権利者名はなく、その一覧へ直接つながる参照だけが付いている。参照の除去も許されるか。

> Information identifying a person, the Work or terms under this Section includes a reference that identifies them by pointing to an external record. Authority over the reference alone confers none over that record.

権利者等の識別に使う参照を識別情報に含める。 参照先の改ざん、無関係な案内リンク、第三者自身による添付に許可を拡張しない。

#### 72005　§2.2　後発の再許諾権限が過去に及ぶ範囲を固定する

B · N3 · +37 語　Issue　PR　差分

四月の利用後、六月に再許諾権限を取得した。過去分を含まない承諾で四月分も許諾済みになるか。

> For a right held under a licence, a later enlargement of the Dedicator's authority covers earlier acts only to the extent that the enlarged authority permits that grant for those acts on the terms of this Section.

上流から過去の行為を含める権限を取得した範囲でのみ遡及を認める。 将来に限定された同意は過去の利用を覆わない。権利者本人からの別の許諾を妨げない。

#### 72006　§4.3　同じ媒体で配る別ソフトへの条件波及を明文で遮断する

A · OSD 9 · +16 語　Issue　PR　差分

インストーラー一つで配る独立アプリにも、同じ契約条件や開示が必要と読めるか。

> This Dedication imposes no terms on other software merely because it is distributed with the Work.

同一配布物への収録だけでは他のソフトに条件が生じないことを明記する。 組み込まれたWork自体の扱いと独立アプリの権利者の条件は維持する。

#### 72007　§4.2　編集用の元形式に対する閲覧と流通を明示する

A · OSD 2 · +23 語　Issue　PR　差分

独自の生成器から得た中間出力だけがsourceと呼ばれ、実際の修正用ファイルは配れないとの読みが生じないか。

> You may study, modify and redistribute the Work in the form preferred for making changes. Nothing here requires anyone to supply a copy.

Workに属する実際の改変用形式を直接の許諾対象として示す。 未提供の別ファイルやビルド環境の引き渡し義務は作らない。実際の提供形態は別に検証する。

#### 72008　§1.11　投稿待ち行列で差し替えられた告知を除く

B · N3 · +24 語　Issue　PR　差分

送信予約後に初めて特許条項が表示された。サーバー到着前なら事前表示で足りるか。

> For a queued submission, notice must be shown before the submitter gives the last instruction after which the submitter can no longer stop dispatch.

撤回不能な送信を承認する時点までに示された表示を判定基準にする。 取消し可能な下書き保存を送信扱いしない。新たな通知の下で改めて許可した投稿は再判定する。

#### 72009　§10.2　同順位で矛盾する適用範囲の表示に優先則を置く

B · N4 · +39 語　Issue　PR　差分

一つのファイルに作者が同時に同じ範囲でACD単独と別条件限定を明記した。どちらで公開したことになるか。

> Equally specific notices placed together by the same person do not newly apply this Dedication to the same material if one expressly rules out the choice the other offers. An express choice between licences is not such a conflict.

同一人、同時、同範囲で明らかに排他的な指定に限り、この表示による新規適用を認めない。 選択式デュアルライセンスや過去に成立した許諾は残す。適用範囲を狭めるため合議を要する。

#### 72010　§10.4　一部の寄与者の除外に訂正手段を設ける

B · N6 · +31 語　Issue　PR　差分

共同投稿のうち一人の除外が、後から判明した。訂正のため過去の全受領者を把握し直す必要があるか。

> A Dedicator who discovers an error in an identification required by this Section will correct it in subsequent supplies by that Dedicator. This duty requires no recall or tracing of recipients.

除外を把握した献呈者自身の次回以降の供給分で訂正する約束を設ける。 元の特定義務の違反を免除せず、受領者の追跡や既配布物の回収を要求しない。

#### 72011　§2.3　同じ寄稿の採用が複数の枝で競合した場合を扱う

B · N3 · +30 語　Issue　PR　差分

同じ提出先の二つの版に全く同時に最初の取込みがあった。どちらとの組合せを評価するか。

> If two or more versions of the same target first incorporate a Contribution simultaneously, apply the preceding paragraph to each version separately. Do not combine those versions for that purpose.

どちらの実在した版も別々に評価する。 両方の版を混ぜた架空の版や単なる後続移植を対象に加えない。

#### 72012　§2.4　適用後に設立された法人の取得時を明示する

A · OSD 7 · +18 語　Issue　PR　差分

公開の翌年に設立した会社は、適用時に存在しなかったため直接の許諾を受けられないのか。

> A person coming into existence later holds the licences directly on coming into existence, for their remaining terms.

後発の主体には成立した時点で直接許諾を及ぼす。 存続期間の再起算や既に消滅した権利の復活は生じない。

#### 72013　§7.5　過去分の請求権だけを切り出す譲渡を捕捉する

B · N8 · +29 語　Issue　PR　差分

特許を保持したまま損害賠償の債権だけを売却すれば、不行使の実効性を失わせられるか。

> The same covenant applies to a separate transfer of a claim for payment arising from an act against which Section 2.5 bars the Dedicator from asserting the underlying right.

不行使対象の行為から生じる金銭請求の単独移転にも同じ譲渡時の約束をかける。 譲受人への対抗可否を保証しない。独立した債権の担保化への影響を確認する。

#### 72014　§7.6　公開台帳が匿名の署名方式を受け付ける場合を扱う

B · N6 · +25 語　Issue　PR　差分

実名欄があるものの、登録所が非公開の代替署名を受理する。公開拒否を理由に一切署名しなくてよいか。

> If the register accepts a form available to the Dedicator that avoids such disclosure, the Dedicator will sign in that form on the same terms.

当該当事者が現に使える非公開の代替方式があれば、署名の約束をその方式に及ぼす。 公開しか許されないときの保護は維持する。登録の成否は保証しない。

#### 72015　§6.3　改変版への無回答を承認と装う場合を扱う

B · OSD 3 · +23 語　Issue　PR　差分

フォークの作者が上流から返事のないことを事実と異なる公式認定に変えた。無回答だけで承認が成立するか。

> Silence alone does not signify approval under this Section. Truthfully reporting that the Dedicator gave no reply does not by itself represent approval.

無回答自体から承認を導かず、返事がなかったとの事実報告を保護する。 実際に別の方法で得た承認や独立した商標権は別に評価する。

#### 72016　§8.2　履行の代わりに払う金銭の位置を定める

B · N3 · +25 語　Issue　PR　差分

署名を命じる裁判と、署名不能による損失の補償は両方とも履行命令の例外に入るか。

> The saving for an order to perform does not by itself extend to damages awarded in place of performance. Paragraphs (a) to (c) remain unaffected.

履行命令の留保だけを根拠に代償的損害賠償まで例外に含めない。 強行法、故意、詐欺、明示的な責任留保には触れない。救済を狭め得るので法務判断が必要。

#### 72017　§5.4　複合請求のうち独立して支払う額を切り分ける

B · OSD 1 · +22 語　Issue　PR　差分

保守料金と複製回数に応じたライセンス料を一枚の請求書にした場合、全額がサービス代になるか。

> For a combined charge, paragraph (c) saves only the amount agreed for the copy or service independently of any charge for permission.

利用許可を買わなくても支払うと合意した部分だけを例外に残す。 独立した保守料は残す。売上連動という形式だけで取引全体を禁止しない。

#### 72018　§5.5　サービス契約終了後の端末内の複製を守る

A · OSD 8 · +23 語　Issue　PR　差分

契約終了時に配布済みクライアント内のWorkの削除を要求できるか。

> Ending a service does not bring a requirement to delete a copy of the Work already supplied into the exception in paragraph (b).

サービス終了を理由に受領済みWorkを消す契約をサービス例外から外す。 サーバー利用権の延長や第三者の秘密情報の保持を認めない。

#### 72019　§5.6　埋め込み部分を識別するための一時複製を扱う

B · N3 · +35 語　Issue　PR　差分

埋め込み箇所の特定に短時間だけ全体を展開する必要がある。外側の権利でその工程を止められるか。

> The covenant against assertion in this Section extends to transient copies of the surrounding material to the extent necessary to locate and extract the Work. It does not thereby extend to distributing that surrounding material.

識別と抽出に必要な一時複製について外側の素材に対する献呈者の権利行使を制限する。 外側の保存や再頒布を当然には許諾しない。第三者の権利も残る。

#### 72020　§9.2　一部無効を補う際に新しい下流義務を作らない

B · N5 · +27 語　Issue　PR　差分

放棄が無効な地域で、代わりに全ての受領者に表示を要求して存続させる余地があるか。

> A reformation that would itself impose a new duty on You solely as a recipient is unavailable under this Section. Duties imposed independently by law are unaffected.

契約内部の補正手段が新たな受領者義務を作るなら、その手段を退けて分離手順を使う。 法律が直接課す義務は排除しない。分離の結果として現地の権利が狭まる可能性を検討する。

#### 72021　§1.9　結果を入力にした二段目の処理を明確にする

A · N4 · -3 語　Issue　PR　差分

最初の処理結果だけを二段目で読み込む場合も計算利用か。

> "Computational Use" means any automated processing of the Work or a Result, including copying, indexing, retrieval, analysis, text and data mining, training, fine-tuning, evaluating, aligning, distilling or otherwise developing machine learning models, and the making, distribution and use of a Result.

結果の自動処理を明示し、元ファイルを再読込する要件を設けない。 別の特許特徴が原作から学習されたとの推定は追加しない。

#### 72022　§2.6　同意の撤回が法的に有効な場合の別個の約束を明示する

B · N3 · +22 語　Issue　PR　差分

著作者が人格権についての同意だけを適法に撤回した。不行使まで自動で消えるか。

> A withdrawal of consent effective under applicable law leaves Section 2.5(c) in place to the extent that covenant can independently take effect.

撤回が同意に効く限りでも、独立に有効な不行使は残す。 強行法が約束自体も無効にする場合を覆さない。

#### 72023　§5.3　署名の方式と無権限の署名を切り分ける

A · N4 · +17 語　Issue　PR　差分

他人が代理権なく投稿した場合まで、署名形式の抗弁を捨てたと扱われるか。

> Lack of authority to act for another person is not a want of formality under this Section.

真正な権限がなかったとの抗弁を方式の抗弁から外す。 署名が紙でないことだけでは、授権がなかったことにならない。

#### 72024　§6.2　互換性の事実表示と新製品の命名を区別する

A · OSD 4 · +28 語　Issue　PR　差分

移植版が元のAPI名を挙げて互換性を説明するだけで、新製品への商標使用許諾が必要になるか。

> Nominative reference includes truthfully identifying the Work to describe compatibility with it. This does not license use of a mark as a badge of origin for another product.

正確な互換性の説明を指示的な参照の例に含める。 自製品の出所として商標を使う権利は付与しない。外部法の判断も留保する。

#### 72025　§4.4　要望を受け入れたとの推定を利用行為から切り離す

B · OSD 6 · +22 語　Issue　PR　差分

研究用途だけにしてほしいという希望を読んだ後に実行した。行為だけで約束が独立に成立するか。

> The Dedicator covenants not to treat exercise of a permission here, by itself, as assent to any such request, preference or expectation.

許諾の行使のみを根拠に希望への同意を主張しないとの誓約を設ける。 別途合意に至った事実や§5.1の禁止の射程を変えない。新しい誓約の責任範囲も確認する。

#### 72026　§9.3　外部資料の更新で正文が変わらないようにする

A · N8 · +9 語　Issue　PR　差分

公開後の解説やFAQが独自の例外を追加した。文書の更新だけで以前の許諾まで変更されるか。

> This Dedication chooses no governing law or forum. Its English text prevails over translations. Changes to external guidance do not amend that text.

解説の変更と適用された英語本文を区別し、文書内での準拠法と法廷の中立を保つ。 別の権利者が別途与えた追加の許可や法律の変更は妨げない。

## 何を短い条文で解くべきか

内部検討用 · 2026-12-28 · 起草支援　OpenAI Codex（ChatGPT）

### 既存の選択肢で足りるか

新しいライセンスの必要性は、最も短い既存の選択肢でも困る一例を示して検討する。[OSI の審査手順](https://opensource.org/licenses/review-process)にある新規申請の比較・法的レビューの説明と、新規ライセンス基準第7項を参照。以下は作業仮説で、全ライセンスを対象とした新規性の証明ではない。

**具体例**　ある開発者がソースを献呈する。受領者はその一部を別製品に同梱し、さらに機械処理で得た特徴を実装に使う。著作権上の自由、表示を維持しない自由、献呈者の特許許諾の境界、本人の不行使、本人の後発の留保の扱いを、別契約なしに説明したい。特許は、対象行為、請求項を許諾できる権限、Work と侵害特徴との関係を順に問う。単に学習に使った事実だけで全特許を許諾する設計にはしない。

|比較対象（OSI の本文）|既存の方法でできること|ACD 側が追加の長さを正当化するために示すこと|
|---|---|---|
|[The Unlicense](https://opensource.org/license/unlicense)|著作権の公有化の意図と広い利用の自由を簡潔に示す。|§2.3 の明示の特許許諾と §2.5(b) の不行使が別々に必要になる事例を示す。出願時の補償は 72003 で追加するか決める。|
|[Zero-Clause BSD](https://opensource.org/license/0bsd)|対価の有無を問わず、利用・改変・配布等を短文で許可する。|再配布だけなら簡潔な許可で足りる可能性が高い。自分で課す後付けの制約を §5.1 で抑える理由と機能を 72002 で試す。|
|[MIT No Attribution](https://opensource.org/license/mit-0)|表示維持を要求せず、販売や再許諾を含む広い自由を与える。|明示の留保撤回と不行使が、単に表示義務を課さない許諾に対して持つ意味を 72001 の委託例で示す。|
|[UPL 1.0](https://opensource.org/license/upl-1.0)|著作権に加えて特許を明示的に扱い、一定のより大きな作品も扱う。著作権表示と許諾表示または参照に関する条件がある。|特許を明記したことだけを新規性としない。表示条件を置かず、対象となる組合せや処理結果の由来をどう限定するかを §2.3 と 72011 で比較する。|

**反対意見への備え**　この事例が単なる併用の要望なら、長い新規本文を採る必要性は弱い。利用者が既存ライセンスで実際に困る意思決定を一件、第三者の権利を含めて再現する。候補間の違いが消えたら、その追加条文を削る。機械学習をしないソフトの配布にも同じ自由が残ることを確認する。

### 確認する順序

1. 実際のソースとビルド成果物を想定する。改変に適した形式の入手可能性を別に確かめる。72007 の許諾文だけで配布実務の問題が解消したとは扱わない。
2. 改変・販売・同梱・分離・オフライン利用で、追加の義務がないかを読む。特に §4.1 の献呈者という立場、§5 の例外、§7.2 の承継を一緒に確認する。
3. 権利者を一人増やし、他人が権利を持つ部分まで許諾したと読めないかを試す。機械的な権利信号は許諾権限の証明にならない。
4. 72001 と 72002 で責任が狭まる側からも読む。献呈者のみが構造的に有利になっていないかを吟味する。避けられない外部義務と私的な選択を区別できなければ文を戻す。
5. 対象外の例に限る条文はまず補足資料へ移す。補足を外して許諾範囲が変わるなら本文で解決する。公表の際には当事者による法的確認の有無、作成経緯と未解決点を正確に説明する。

### 索引の読み方

「N」は [OSI の新規ライセンス基準](https://opensource.org/licenses/review-process) の順番をこの資料内で略記したもの。「OSD」は [Open Source Definition](https://opensource.org/osd) の番号。どちらも合格判定ではない。各案には主な一観点だけを付した。全ての条文案が OSI から要請されたと解釈しないこと。

|新規基準|ここでの問い|照合先|
|---|---|---|
|N1|別の献呈者にそのまま適用できるか|§1.3、§10.2、§10.4|
|N2|献呈者だけに片寄った扱いがないか|§5.1、§5.4–5.6、§8.2|
|N3|解釈の分岐で結論が変わるか|72001、72005、72011|
|N4|係り受けや主体が明確か|72009、72021、72023|
|N5|別の適用の仕方でも OSD に従えるか|72020 と §2.7|
|N6|実際に守れるか|72002、72008、72010、72014|
|N7|先行するライセンスで実現しにくい何を解くか|上の比較と実際の利用事例|
|N8|正文だけで許諾が完結するか|72003、72013、72026|

### 適用前の資料

[基準コミット](https://github.com/yutapr0117-design/portfolio/commit/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d) の LICENSES 以下にある草案、既知の限界、解釈台帳、差分一覧、審査手順を前提とした。LH-65、LH-117、LH-136、LH-147、LH-148 はリポジトリ側の論点番号。各国法や団体規約の効力を独自に確定したものではない。第三者の権利、法が許さない放棄、法的な対抗可能性は専門家の確認事項として残る。

ここでの AI 名義は起草支援の表示。自然人の申請者、権利者、法律家の署名や OSI の支持を表さない。
