# I2K の部品 —— 検証点 200 と場面 40（作成: OpenAI Codex）

**作成: OpenAI Codex（ChatGPT）／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-25）／元の zip の sha256: `d041e9a813fdc3e1…`。** `ACD17-I2K-0001`〜`2000` の 2,000 組は、下の検証点 2 つと場面 1 つの組合せである。未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。

1 行 = 1 つの検証点。**誤編集は、照らしの道具が検出できるかを試すための字で、採用の候補ではない。**句は、元の資料が当てた 1.7 の草案（採用の前）と試案の字。両方で違うときは「草案／試案」の順に書く。

## 検証点（条の順）

| 記号 | 条 | 論点 | 仮定 | 着眼点 | 英文 | 守る句 | 誤編集 |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| T01 | §1.1 | 本文の始点と終点 | 草案冒頭の作業メモを外して配布する | 本文の第1〜10節と周辺の解説を切り分ける。 | Distinguish the ten sections from surrounding commentary. | `this document's Sections 1 to 10` | `all files in the repository` |
| A01 | §1.2 | 切り離せる部分 | 単独ビルドできるパーサーを本体から抜き出す | 元の適用範囲にある分離可能な部分を、切出しだけで対象外にしない。 | A separable component can remain within the original Work when extracted. | `including each separable part` ／ `including separable parts` | `excluding separable parts` |
| A02 | §1.2 | 規約の原文 | ライセンス原文をソースと一緒に梱包する | 規約本文の利用根拠は文書用の条項で追い、作品の定義から切り離す。 | Read the document permissions separately from the definition of the Work. | `excluding this Dedication's text` | `including this Dedication's text` |
| A03 | §1.3 | 複数の適用者 | 作者と会社が各自の権利について順番に適用する | 先行者だけを適用者として記録せず、後の適用者を別に追う。 | More than one person can apply the text to the same Work. | `each person who applies` | `the first person who applies` |
| A04 | §1.3 | 本人の授権 | 配布担当者に作者が明示的な権限を与える | 本人の行為と授権を受けた行為の双方を確認し、無権限者の表示を切り離す。 | Identify the principal whose authority supports an application. | `with that person's authority` | `without that person's authority` |
| A05 | §1.3 | 各人の範囲 | 設計図とコードの権利者がそれぞれ自分の部分に適用する | 一人が適用した範囲を他の適用者に帰属させない。 | Map the Work separately for each Dedicator. | `to which that Dedicator has applied` | `to which any Dedicator has applied` |
| A06 | §1.3 | 他人の行為の失敗 | 共同配布者の片方にだけ権限の欠けがある | 一方の行為の不成立を他方の行為に波及させない。 | Failure of one application does not decide the others. | `does not affect another's` | `invalidates every other act` |
| A07 | §1.3 | 承継だけの立場 | 譲受人は独自の適用をしていない | 承継による拘束と自ら適用者になることを分記する。 | Succession can bind a person without making them a new Dedicator. | `Succeeding the Dedicator, or being named in Section 7.2, makes no person a Dedicator` ／ `Neither succession to the Dedicator nor inclusion in Section 7.2 makes anyone a Dedicator` | `Succession automatically makes a new Dedicator` |
| A08 | §1.4 | 自動システムも対象 | 受領したソースを無人ビルド装置が処理する | 自然人だけに定義を狭めず、システムと運用者を別に把握する。 | An automated system is expressly within the audience. | `every person or automated system` | `every natural person` |
| O01 | §1.5 | 実演家も含む範囲 | 朗読者が原著者とは別に参加する | 著作者のほか実演家の人格的な権利も確認する。 | Include performers in the moral-rights analysis. | `authors or performers` | `authors alone` |
| O02 | §1.5 | 最初の公表 | 未公表部分を初めて公開する | 最初の公表に関する権利を後の販売一般に広げない。 | Identify the right of first publication. | `control first publication` | `control all future sales` |
| O03 | §1.5 | 譲渡できない権利 | 人格的権利を移転できない法域を想定する | 定義への包含と放棄の効力を区別する。 | Inalienability and inclusion in the definition are different issues. | `the law declares inalienable` | `freely traded by agreement` |
| L01 | §1.6 | 後から保有する権利 | 公開後に献呈者が権利を取得する | 後発の保有も範囲に入り得る。対象は作品に関する権利に限る。 | Trace rights the Dedicator acquires later. | `or may later hold` | `at first publication only` |
| L02 | §1.6 | 未認識の権利 | 当初知られていない権利が後で認められる | 現在の知識や登録だけで定義を狭めない。 | Check rights first recognised after release. | `whether or not presently known or subsisting` | `only if presently known and registered` |
| L03 | §1.6 | データベース権 | 配列に創作性を認めないが独立の権利はある | 著作権だけで判断せずデータベース権を別に確認する。 | Consider a database right independently of copyright. | `sui generis database rights` | `copyright in original arrangements only` |
| L04 | §1.6 | 特許との境界 | 一つの成果物に著作権と特許がある | 特許を一般の放棄と混同せず特許条項に回す。 | Trace patents through the separate patent provisions. | `Covered Rights exclude patent rights` | `Covered Rights include patent rights` |
| L05 | §1.6 | 保有終了後の定義 | 権利の一部が後で移転する | 定義上の残存と譲受人を拘束できる範囲を分ける。 | Distinguish continued inclusion in the definition from current ownership. | `remains one after the Dedicator ceases to hold it` | `ends upon any transfer` |
| E01 | §1.7 | 共同保有 | 請求項の持分を他社と共有する | 共同保有も定義に入れ、許諾できるかは別に調べる。 | Joint ownership counts in the definition. Assess control separately. | `owns, solely or jointly, or controls` | `owns exclusively` |
| E02 | §1.7 | 支配の判定時 | 実施許諾できる期間が途中で変わる | 問題となる時に何ができたかを確認し、出願日だけで固定しない。 | Evaluate control at the relevant time. | `at the time in question` | `at the initial filing date only` |
| E03 | §1.7 | 第三者への義務 | 独占契約が追加の許諾を妨げる | 他人への義務違反なしに許諾できるかを調べる。 | Check whether the promised licence would breach another obligation. | `without breaching an obligation to` | `even by breaching an obligation to` |
| E04 | §1.7 | 第三者への支払い | 許諾ごとに権利者へ追加料が発生する | 支払いを発生させない権限があるか確認する。 | Check whether granting the licence would trigger a payment to another person. | `or incurring a payment to` | `even if payment is due to` |
| E05 | §1.7 | 許諾条件の全体 | 製造だけ許諾できる契約がある | 両条が定める内容を許諾できるか確認し、一つの行為に限定しない。 | Test the authority to grant the full licence on the stated terms. | `as Sections 2.3 and 2.4 state` | `only as to the act of manufacture` |
| E06 | §1.7 | 譲渡後の定義 | 適用後に特許を売却する | 以前の保有による定義への該当と現在の支配を区別する。 | A transfer need not remove a claim from the definition. | `remains a Patent Claim after` | `ceases to be a Patent Claim once` |
| E07 | §1.7 | 出願から後日成立 | 適用時の出願が数年後に登録される | 後に成立したクレームを定義から一律に外さない。 | Trace a later grant to the qualifying application. | `a patent later granted on an application` | `a patent already granted before application` |
| E10 | §1.7 | 後発の支配 | 適用の翌年に支配する権限を得る | 後で支配した時点も検討し、以前の行為への遡及は別に残す。 | Check control gained after application without assuming retroactivity. | `or controls, when the Dedicator applies this Dedication or at any later time` ／ `or controls, when applying this Dedication or at any later time` | `or controls solely at the initial filing date` |
| H01 | §1.8 | 重みと埋込み | モデルの重みと埋込みだけを引き渡す | 最終出力以外の列挙も残し、自動処理とのつながりを調べる。 | Consider intermediate weights and embeddings as well as final output. | `weight, embedding, output` | `final output alone` |
| H02 | §1.8 | 間接的な結果 | 一度得た出力をさらに要約する | 二段階の処理であることだけでは対象から外さない。 | Indirect results are within the definition. | `directly or indirectly` | `directly and immediately` |
| H03 | §1.8 | コンパイルされた複製 | コンパイルしただけの複製を配る | 自動化された生成工程とResultへの分類を混同しない。 | Compiled copies are treated as copies of the Work. | `including object code compiled from it` | `excluding compiled object code` |
| H04 | §1.8 | 出力中の複製 | モデル出力に元の作品の複製が含まれる | 出力全体と混入した複製を切り分ける。 | Classify a copy within a Result separately. | `a copy contained in a Result, is not itself a Result` | `a copy in a Result, is itself a Result` |
| H05 | §1.9 | 学習以外の処理 | 推論を使わず機械で索引を作る | 自動処理の範囲をモデル学習だけに限定しない。 | Computational Use is broader than training. | `any automated processing of the Work` | `only model training on the Work` |
| H06 | §1.9 | 検索と分析 | 既存の索引から検索と分析を行う | 取得と分析も列挙に入っていることを確認する。 | Include retrieval and analysis when tracing automated processing. | `indexing, retrieval, analysis` | `authorised indexing only` |
| H07 | §1.9 | 評価と調整 | 配布済みのモデルを評価し蒸留する | 初期訓練に参加していなくても列挙された操作を拾う。 | Check evaluation and distillation as well as initial training. | `evaluate, align, distil` | `train from scratch only` |
| H08 | §1.9 | 結果の流通 | 訓練を担当していない相手が成果物を再配布する | 作成と配布と使用を区別して対象行為を追う。 | Distribution of a Result can qualify independently of training it. | `making, distribution, and use of a Result` | `private creation of a Result alone` |
| I01 | §1.10 | 留保を述べる者 | 権利者以外の人が機械読取用ラベルを貼る | 表示を置いた人と留保を主張する権利者の立場を区別する。 | Distinguish a signal's author from the rightsholder claiming a reservation. | `a rightsholder purports to` | `any observer intends to` |
| I02 | §1.10 | 留保の目的 | データマイニングのみを拒む表示がある | モデル開発との両方を拒むことを必須にしない。 | Check mining and model development as separate purposes. | `text and data mining or for the development` | `text and data mining and also for the development` |
| I03 | §1.10 | 同様の法令 | 別の法域に類似の留保制度があると仮定する | 明示された法令以外も同様の効果を持つか調べる。 | Check laws of similar effect as well as the named provision. | `any law of similar effect` ／ `laws of similar effect` | `the named directive alone` |
| C01 | §1.11 | 提出の意思 | 巡回プログラムが未送信のパッチを拾う | 提出意思を探し、回収しただけの資料を寄与に数えない。 | Check intent to submit before relying on the contribution route. | `intentionally submitted` | `automatically collected` |
| C02 | §1.11 | 採用目的 | 再現専用の断片が議論に添付される | 採用のために送ったかを確認し、単なる参照例と分ける。 | Distinguish material offered for inclusion from illustrative material. | `for inclusion in the Work` | `for private reference outside the Work` |
| C03 | §1.11 | 代理での提出 | 会社の権限を得た担当者が修正を送る | 実際の送信者とその背後の本人を区別する。 | Identify both the submitter and anyone represented. | `by or on behalf of a person` | `personally by the sole author` |
| C04 | §1.11 | 招待された提出者 | 招待制の開発会で資料を配る | 提供先には寄与へ招待された者も含め、公衆への一般公開だけを要件にしない。 | An invited contributor group can be a relevant audience. | `to those invited to contribute` | `only to paying subscribers` |
| C05 | §1.11 | 表示する場所 | 事前通知は別の製品ページだけにある | 投稿経路での表示を確かめる。単なる公開 URL の存在だけでは足りない。 | Look for the notice at the actual point of submission. | `where the material is submitted` | `on an unrelated page` |
| C06 | §1.11 | 通知の相手 | 案内を管理者だけが読んでいる | 提出する人に示したかを別に確認する。 | Confirm that the person submitting received the display. | `to the person submitting it` | `only to the project administrator` |
| C07 | §1.11 | 提出前の時点 | マージ直前に初めて通知が現れる | 提出前に示された記録を求め、事後通知は次の提出と分ける。 | Check the notice as shown before submission. | `before it is submitted` | `after approval of the patch` |
| C08 | §1.11 | 通知内の特許許諾 | 投稿案内に著作権の記載しかない | 特許許諾を含むことを通知が述べているか確認する。 | The notice needs to say the dedication includes its patent licence. | `that this includes its patent licence` | `that patent rights may be discussed separately` |
| C09 | §1.11 | 議論専用の印 | 送信時の添付記録に議論専用と明記した | 資料と一緒に公表された記録での除外も拾う。 | Look for a contemporaneous discussion-only marking. | `as being for discussion only` | `as being ready for release` |
| C10 | §1.11 | 別条件の投稿先 | 投稿先が寄与に別ライセンスを適用する | 置き換わる条件と単なる追加書式を分け、§5.4(d)も確認する。 | Distinguish replacement terms from a supplementary submission form. | `under other terms instead` | `under any supplementary form` |
| A09 | §1.12 | 法人の扱い | 取得主体が個人事業主から法人に変わる | 法人を主体から外さず、担当者本人との権利の区別も保つ。 | An entity can qualify in its own capacity. | `"person" includes an entity` | `"person" excludes entities` |
| E08 | §1.12 | 実用新案 | 実用新案しか存在しない部品を使う | 名称だけで定義対象から除かず、他の成立要件を調べる。 | Check utility models as well as conventional patents. | `includes a utility model and a registered design` | `excludes utility models and registered designs` |
| E09 | §1.12 | 意匠と請求項 | 登録意匠に特許のような番号付き請求項がない | 保護する意匠そのものを照合対象とする。 | Use the protected design as the claim for a registered design. | `the design that a registered design protects is its claim` | `a registered design has no claim` |
| H09 | §1.13 | 派生物の範囲 | 自動編集によって派生物を作る | 原作の完全な複製以外の派生物も確認対象に残す。 | Check derived material as well as exact copies. | `anything derived from it` | `only exact replicas` |
| L06 | §2.1 | 放棄の存続期間 | 権利が後日に復活したと仮定する | 当初の期間だけで切らず延長・回復・復活を調べる。 | Check an extended or revived term as well as the initial term. | `any extension, restoration or revival` | `the initial term alone` |
| L07 | §2.1 | 共有者の例外 | 放棄で他の共有者に移る持分がある | 残る全員の適用や拘束の有無から例外が続くかを確認する。 | In a share-shifting case, check every other holder and binding succession. | `but only until every other holder` ／ `but only until every other co-owner` | `even after every other holder` |
| L08 | §2.1 | 移転との区別 | 公開直後に取得者が所有を主張する | 放棄を特定の受領者への権利移転として説明しない。 | Surrender does not convey title to a recipient. | `Surrender transfers no rights` | `Surrender transfers ownership to recipients` |
| L09 | §2.1 | 借りた権利 | 他人から再許諾可能な部品を借りた | 借用した権利を放棄せず§2.2で再許諾範囲を調べる。 | Assess licensed-in rights separately from surrender and waiver. | `Neither reaches a right the Dedicator has under a licence` | `Both dispose of every licensed-in right` |
| K01 | §2.2 | ソースと目的形式 | 実行形式をソース配布へ切り替える | 両方の形式が許され、実際のソース提供状況は別に確認する。 | Check source and object distribution separately. | `in source, object or any other form` ／ `in any form (including source and object code)` | `only in object form` |
| K02 | §2.2 | 将来の媒体 | 公開当時に存在しなかった媒体を用いる | 伝達手段の時期を理由に利用を制限しない。 | The grant contemplates future means of use. | `present or future means` | `existing media only` |
| K03 | §2.2 | 解析の許可 | 改修する前に挙動を調べる | 解析に関する明示を残し、第三者の許諾まで推定しない。 | The list expressly includes reverse engineering. | `study, reverse engineer` | `study without reverse engineering` |
| K04 | §2.2 | 抽出と再利用 | データ表を一部だけ取り出して再利用する | 閲覧だけにせず、抽出と再利用を対象権利からたどる。 | Check extraction and re-use under the relevant right. | `extract, re-utilise` | `view but never extract` |
| K05 | §2.2 | 翻訳と改変 | 別言語に移植した版を作る | 翻訳を含む改変行為を明記した箇所を保つ。 | Adaptation includes translation in the express list. | `adapt, modify, translate` | `preserve without translation` |
| K06 | §2.2 | 集合物の作成 | 独立の資料と合わせて選集を作る | 派生物と集合物を区別し、他の収録物に条件を広げない。 | Creating a collection does not relicense every item in it. | `prepare derivative and collective works of` | `prepare unmodified copies of` |
| K07 | §2.2 | 公衆への伝達 | 公開放送で作品を利用する | 放送と公衆への伝達を私的利用だけに狭めない。 | Public communication is expressly addressed. | `broadcast, communicate to the public` | `transmit only in private` |
| K08 | §2.2 | 販売と再許諾 | 有料で配り、再許諾も行う | 受領者への直接の許諾に加え販売と再許諾の明示を残す。 | Sale and sublicensing are distinct permitted acts. | `sell, and sublicense` | `give away without sublicensing` |
| F01 | §2.3 | 製造の委託 | 専門の工場に製造を委託する | 本人の製造と他者に作らせる行為の両方を拾う。 | The enumeration covers having an item made. | `make, have made, use` | `make personally, use` |
| F02 | §2.3 | 貸与と輸出 | 機器を貸し出してから国外へ移送する | 売買の有無だけでなく貸与や輸出の列挙も見る。 | Check lending, leasing and export independently of sale. | `lend, lease, import, export` | `import only` |
| F03 | §2.3 | 支配と侵害の接続 | 請求項に抵触するが許諾の支配がない | 侵害と支配の二条件を選択関係に変えない。 | Both control and the relevant infringement connection matter. | `and that such an act would infringe` | `or that such an act would infringe` |
| F04 | §2.3 | 侵害の理論 | 直接侵害以外の構成が主張される | 法的構成の名前だけで切り捨てず対象行為との関係を調べる。 | The text does not restrict the test to one infringement theory. | `on any theory` | `only by direct infringement` |
| F05 | §2.3 | 原因の所在 | 外付けの部品にだけ侵害原因がある | (a)の経路では作品内の要素に由来するかを確認する。 | Locate the causal subject matter in the Work under paragraph (a). | `caused by subject matter in the Work` | `caused solely by an unrelated addition` |
| F06 | §2.3 | 組合せの選択肢 | 設計資料にはないが説明書にある組合せを使う | 三経路を累積要件にせず、(a)末尾の寄与限定も調べる。 | Documentation can establish one of the alternative combination links. | `designed, documented, or reasonably expected` | `designed, documented, and contractually required` |
| F07 | §2.3 | 特徴の抽出 | 問題となる特徴を作品から直接抽出する | (b)の特徴の由来を処理履歴で照合する。 | Identify the actual feature extracted from the content. | `that is extracted from its content` | `that is unrelated to its content` |
| F08 | §2.3 | 混合処理 | 他資料と混ぜて一つの機能を学習する | 混合しただけでは除外せず、特徴の学習元を追う。 | Trace the feature even if the training inputs were mixed. | `by processing it alone or with other material` | `by processing it in isolation only` |
| F09 | §2.3 | 入力の割合 | 一つの例から実施対象の機能が得られる | 使用量の足切りを作らず、由来の証拠を求める。 | Input volume is no substitute for a causal connection. | `however much or little of the Work was used` | `only if a majority of the Work was used` |
| F10 | §2.3 | 寄与だけの限定 | 寄与後に権限者が全体にも別途適用する | 寄与経由だけで適用した場合か確認してから組合せの上限を読む。 | Check whether contribution was the only route of application. | `only as Section 10.4 states` | `even independently of Section 10.4` |
| K09 | §2.4 | 第三者からの経路 | 中間配布者がなくなった後も使う | 直近の販売者だけに依存せず献呈者からの直接付与を追う。 | Trace the direct licence back to the Dedicator. | `directly from the Dedicator` | `only from the immediate distributor` |
| K10 | §2.4 | 不使用期間 | 保管庫から古い版を復元する | 不使用だけを失効原因にしない。基礎となる権利の満了とは区別する。 | A period of inactivity does not itself lapse the licence. | `lapses because it is not exercised` | `survives a period of non-use` |
| G09 | §2.5 | 支配を欠く請求項 | 保有しているが単独で許諾できない | 不行使の対象を積極的な特許許諾の範囲と同一視しない。 | The non-assertion covenant can reach claims outside the grantor's control. | `whether or not the Dedicator controls it` | `only while the Dedicator controls it` |
| G10 | §2.5 | 既存契約による協力 | 契約は訴訟協力を許すだけで義務づけない | 第三者への協力が適用前の契約で要求されていたかを調べる。 | Permission to assist is different from a pre-existing obligation to assist. | `as required by a contract` | `as merely permitted by a contract` |
| O04 | §2.5 | 人格権を主張しない約束 | 作品の改変を理由に人格権を行使しようとする | 不行使と権利が消滅する効果を別に扱う。 | Check the promise about moral rights separately from waiver. | `any Moral Rights in the Work` | `only transferable economic rights` |
| O05 | §2.6 | 本人の権利だけ | 執筆者の一人だけが規約を適用する | 本人以外の人格権まで放棄されたと扱わない。 | Limit the waiver to the Dedicator's own rights. | `all the Dedicator's Moral Rights` | `all third parties' Moral Rights` |
| O06 | §2.6 | 死後の同意 | 適用者の死亡後に翻訳が行われる | 死後にも及ぶ同意の意図を残し、法的効力の限界は分ける。 | Check the intended posthumous reach of consent. | `even after the Dedicator's death` | `only during the Dedicator's lifetime` |
| O07 | §2.6 | 不作為を含む対象 | 著者名の表示を省く | 何かを行わない場合も同意の射程として確認する。 | An omission can matter as much as an affirmative act. | `every act or omission` | `deliberate affirmative acts alone` |
| O08 | §2.6 | 予見していない利用 | 当時存在しなかった加工方法を使う | 事前に予見された行為だけに限定しない。 | The consent contemplates unforeseen uses. | `whether foreseen or not` | `only if previously described` |
| O09 | §2.6 | 著者の別作品 | 旧作の一段落だけが新作に含まれる | 収録された部分の扱いを旧作全体へ広げない。 | Limit the comparison to the portion included in the Work. | `except as to any part of it as contained in the Work` | `including every edition in full` |
| L10 | §2.7 | 付与経路の独立 | ある地域で放棄の成否に争いがある | 一つの経路の失敗を別の許諾の必要条件にしない。 | The licence does not depend on proving the failure of surrender. | `whether or not another is effective` | `only if all other routes fail` |
| I04 | §3.1 | 留保の不存在 | 公開に際して学習を除外する追記が提案された | 作品について留保しないという表明との整合を確認する。 | Read the statement about existing reservations against the Work identified. | `makes no Reservation in respect of the Work` | `reserves all mining rights in the Work` |
| I05 | §3.1 | 後の留保 | 献呈後にこの作品を特定した制限を加える | 現時点の表明と将来に向けた不留保の約束を区別する。 | Check the promise concerning future reservations identifying this Work. | `covenants to make none that identifies the Work` | `may reserve this Work later` |
| I06 | §3.1 | 信号の形式 | HTTP以外の将来の埋込信号を使う | 特定プロトコルの例に列挙を閉じない。 | The channel carrying a signal need not be a particular protocol. | `robots directive, or other signal` | `robots directive alone` |
| I07 | §3.1 | 表示の設置者 | 配布サイトの運営者が表示を追加する | 設置者だけで作品の許諾が縮むとせず、独立した第三者の権利は別に扱う。 | Identify whose rights a signal could affect, regardless of who placed it. | `whoever placed it` | `only if the Dedicator placed it` |
| I08 | §3.1 | 対象権利の種類 | 表示が特許権にまで言及している | Covered RightsとPatent Claimsの両方を照合する。 | Check the treatment of both Covered Rights and Patent Claims. | `Covered Rights or Patent Claims` | `copyright alone` |
| I09 | §3.1 | 撤回の権限 | 外部カタログの留保を本人が撤回できない | 撤回権限の有無と表示への不依拠を別欄にする。 | Withdrawal depends on power to withdraw. | `has the power to withdraw` ／ `can withdraw` | `has no power to withdraw` |
| I10 | §3.1 | 留保への依拠 | 古い表示を根拠に後から制限を主張する | 留保が残っていても献呈者がそれに依拠しない旨を残す。 | Non-reliance can matter even where a signal remains visible. | `disclaims reliance on every Reservation` | `may rely on any existing Reservation` |
| H10 | §3.2 | 生成の監査 | 自動生成箇所を復元できない混在ファイルを受け取る | 生成箇所の特定を許諾条件にしない。権利の存否の保証とも分ける。 | No permission depends on a line-by-line generation audit. | `No permission here depends on the answer` | `Every permission requires authorship records` |
| J01 | §4.1 | 例外が掛かる立場 | 一人が本体の受領者で拡張の献呈者でもある | 適用者としての立場に掛かる部分を一般受領者へ拡大しない。 | Identify the capacity in which a person acts. | `in Your capacity as a Dedicator` | `whenever You receive any copy` |
| J02 | §4.1 | 権利の縮小 | 許諾を終了せず範囲だけ縮めようとする | 終了と縮小の両方を防ぐ文言を残す。 | The text addresses narrowing as well as termination. | `terminates or narrows` | `terminates but may narrow` |
| J03 | §4.1 | 訴訟の相手 | 別の企業を相手取って提訴する | 相手方の限定を加えず、独立した他のライセンスの効果と分ける。 | The litigation example is not limited to suits against the Dedicator. | `litigation by You against anyone` | `litigation against the Dedicator alone` |
| J04 | §4.2 | 事前の認識 | 取得者が事前に規約を読んでいない | 認識や登録を一般的な前提にせず法定の承諾経路も保つ。 | Look separately at awareness and any acceptance required by law. | `need not know of or accept` | `must first register and accept` |
| J05 | §4.2 | ソースの開示 | バイナリを再配布してソースの新規公開をしない | 規約による開示義務の有無と、OSD 2で問う実際の入手可能性を分離する。 | Distinguish a disclosure duty from actual source availability. | `state changes, disclose source` | `register changes and source` |
| J06 | §4.2 | 承諾の通知 | 適用法上承諾が必要でも通知窓口がない | 承諾と通知は別で、通知の免除だけで承諾が成立したとはしない。 | Acceptance and notice of acceptance are separate questions. | `waives notice of acceptance` | `requires written confirmation of acceptance` |
| J07 | §4.2 | 申込みの存続 | 利用者が別条件を提案したが協議がまとまらない | 別条件の提案だけで元の申込みが失われない。 | A proposal for different terms alone leaves the offer open. | `does not end the offer` | `revokes the standing offer` |
| J08 | §4.2 | 用途と規模 | 小規模研究から商用サービスへ移す | 利用目的や処理量で許諾を分けない。 | A change of purpose or scale alone does not narrow the permission. | `purpose, scale` | `purpose, except commercial use` |
| J09 | §4.3 | 条件の選択 | 改変した版を独自の条件で配る | 配布者自身の付与分と元の許諾を区別し、第5節も確認する。 | Distinguish a distributor's terms from the original grant. | `on any terms You choose` | `only under identical terms` |
| J10 | §4.4 | 要望の語調 | READMEが強い言葉で引用を求める | 要望の語調だけで規約上の義務を生じさせない。 | Emphatic language alone does not turn a request into a duty. | `however phrased` | `only if labelled optional` |
| N01 | §5.1 | 契約による追加条件 | アクセス時に別契約への同意を求める | 別契約という形式だけで追加条件の検討から外さない。 | Look beyond the title of the service contract. | `by contract, terms of service` | `by the licence text alone` |
| N03 | §5.1 | 登録という手段 | 配布後の利用に氏名登録を要求する | 取得後に課す登録条件を単なる案内と取り違えない。 | A registration rule can impose a collateral condition. | `registration requirement` | `post-release recommendation` |
| N04 | §5.1 | 成果物であること | 結果であることを理由に報告義務を足す | 義務が何に由来するかを調べ、別の資料への条件を一律に扱わない。 | Ask whether the burden arises solely from being a Result. | `by reason of its being a Result` | `for any unrelated reason` |
| N02 | §5.2 | 技術的措置の対象 | 提供されたコピーに閲覧制限が付いている | 販売だけでなくアクセスと利用への制限を確認し、誰の約束かも分ける。 | Check which copies the access measure affects. | `access to or use of a copy` | `only the sale of a copy` |
| Q10 | §5.3 | 対価と方式 | 対価の欠如だけを理由に取消しを主張する | 不主張の理由を対価と方式に結びつけ、すべての欠陥に広げない。 | Keep the promise about formalities and consideration within its stated bounds. | `for want of consideration or formality` | `for any defect whatsoever` |
| N05 | §5.4 | 外側の特許 | 別製品の無関係な請求項が主張される | 明記された範囲外の特許侵害を一般の約束に取り込まない。 | Distinguish claims outside the express patent provisions. | `outside what Sections 2.3 and 2.5(b) reach` | `within the scope of Section 2.3` |
| N06 | §5.4 | 表示の単なる残置 | 同梱されていた表示をそのまま残す | 表示を残しただけの請求と商標一般の利用を分ける。 | Retaining a supplied notice is distinct from adopting a brand. | `rests only on retaining a notice` | `rests on any use of a trademark` |
| N07 | §5.4 | 合意済みの代金 | 提供者が事後に請求書だけを送る | 合意の有無を確認し、請求書だけで例外としない。 | Verify agreement to the payment. | `a payment You agreed to make` | `any charge later invoiced` |
| N08 | §5.4 | 複製物とサービス | 献呈者が媒体や保守を有料で提供する | 支払先と提供物を確認し、利用許諾料と分ける。 | Identify who supplied the copy or service being paid for. | `a copy that the Dedicator provides or for a service of the Dedicator` | `any third-party service` |
| N09 | §5.4 | 利用料の除外 | 名目はサービス料だが使うごとに支払いを求める | 対価が利用の許可自体であれば料金の例外に入れない。 | A service price cannot simply stand in for a permission fee. | `not for permission to use the Work` | `including permission to use the Work` |
| N10 | §5.4 | 寄与に関する追加条件 | 投稿時に権限の確認書を求める | 寄与について投稿者に求める条項と利用者全体への制限を区別する。 | Separate terms about submission from restrictions on using the Work. | `asked of the person submitting a Contribution` | `imposed on all subsequent users` |
| M01 | §5.5 | 除外される条項 | 同じ事業者がホストと配布を行う | 列挙された条項の除外を規約全体へ及ぼさない。 | Read the exception against the enumerated provisions only. | `Sections 2.5(d), 5.1, and 5.2` | `All Sections of this Dedication` |
| M02 | §5.5 | 作品以外の資料 | 付録の別作品に独自の条件がある | 献呈した作品そのものと追加資料の扱いを分ける。 | Separate the Work from material supplied alongside it. | `other than the Work` | `including the Work itself` |
| M03 | §5.5 | 別資料となる成果物 | 献呈者自身が成果物を別に提供する | 成果物が別資料に当たる可能性を検討し、中の原作の複製を区別する。 | Check whether a Result qualifies as separate material. | `including a Result` | `excluding every Result` |
| M04 | §5.5 | 実行を担う者 | 利用者に代わりサーバーで実行する | 献呈者が他人のために実行するサービスという限定を残す。 | Identify who operates the hosted service for whom. | `the Dedicator runs the Work for others` | `any recipient runs any software` |
| M05 | §5.5 | 提供済みのコピー | サービスが利用者にローカル版を渡す | 交付した複製にサービスの例外全体を広げない。 | Isolate copies supplied by the service. | `other than as to a copy of the Work that the service provides` | `including every copy delivered by the service` |
| M06 | §5.5 | 取得速度だけの制限 | ダウンロードの回数制限がある | 取得速度に限る文言と取得した後の実行制限を分ける。 | Distinguish fetch rates from restrictions on later use. | `limiting only the rate of obtaining it` | `limiting any use after download` |
| M07 | §5.6 | 自動処理でも残る例外 | 別資料を自動分析の入力に使う | 自動処理だけで§5.5の扱いが消えるとはしない。 | Automated processing does not itself remove the separate-material exception. | `applies even to Computational Use` | `never applies to Computational Use` |
| M08 | §5.6 | 埋込複製の同一性 | 独自の手引に原作の一節を入れる | 埋め込まれた複製を作品として引き続き扱う。 | An embedded copy can remain the Work. | `remains the Work` | `becomes unlicensed content` |
| M09 | §5.6 | 複製の利用条件 | 独自の規約を付けた容器の中に原作を保存する | 周囲の条件で複製自体の利用を狭められるとしない。 | The surrounding container's terms do not displace the copy rule. | `restrict what may be done with that copy` | `govern all rights in surrounding material` |
| M10 | §5.6 | 抽出に対する不行使 | 別売りの編集物から作品だけを再利用する | 別資料への権利を使って原作の抽出・再利用を妨げない範囲を確認する。 | Separate extraction of the Work from copying the entire compilation. | `against extraction or re-utilisation of what is the Work` ／ `against extracting or re-utilising the Work` | `against viewing the container alone` |
| P01 | §6.1 | 黙示の特許範囲 | 明文の外に特許許諾を推定しようとする | 規約からの推定と供給行為に基づく法定の評価を分ける。 | An express patent grant does not imply an unlimited one. | `gives no patent licence by implication` | `gives an unrestricted implied patent licence` |
| P03 | §6.1 | 第三者権利の例外 | 第三者が権利を保有する素材が混ざる | 原則と明示された三つの参照先を区別して追う。 | Check the named exceptions to the rule on third-party rights. | `Sections 2.3, 2.5(d), and 7.2` | `Section 2.2 alone` |
| P04 | §6.2 | 標章の許諾 | 製品のマークを新規ブランドに使う | 標章の使用権を一般の作品許諾から推定しない。 | Do not infer a general trademark licence. | `grants no right in a trademark` | `grants a transferable trademark licence` |
| P05 | §6.2 | 出所の説明 | 配布元を事実として説明する | 名称を用いた事実説明を、商標の包括的な許諾と分ける。 | A truthful reference to origin is distinct from using a new brand. | `does not restrict nominative reference` | `requires prior approval of every reference` |
| P06 | §6.3 | 虚偽の後援 | フォークに虚偽の公認表示を付ける | 真実の出所説明と虚偽の公認を分け、例外の掛かる条項を特定する。 | Test the alleged false endorsement on its own facts. | `a false representation that the Dedicator` | `any truthful statement that the Dedicator` |
| P07 | §6.3 | 単なる帰属の省略 | 著者名だけが省かれた版を配る | 表示がないだけの場合と誤認させる積極的な表示を分ける。 | A missing attribution alone is not a claim of authorship. | `omitting attribution alone` ／ `Omitting attribution alone` | `Fabricating an endorsement` |
| P08 | §6.4 | データ保護法上の許可 | データ保護法に基づく同意が必要と仮定する | 規約自体を別の法的根拠の代わりにしない。 | The text supplies no independent data-protection permission. | `grants no permission under` | `automatically grants permission under` |
| P09 | §6.4 | 第三者の音声 | 録音に外部の話者の声がある | 別人のために献呈者が当然に同意できるとは説明しない。 | A guest speaker's rights require a separate inquiry. | `another person's personal data, likeness, voice, or performance` | `the Dedicator's own address only` |
| P10 | §6.4 | 不行使と許可 | 本人が一定の請求をしないと約束する | 不行使を他人の権利についての積極的な許可へ読み替えない。 | A promise concerning assertion does not supply affirmative permission. | `a promise not to assert` | `a universal grant of permission` |
| P02 | §6.5 | 例外の掛かり先 | 権利不付与の説明と不行使の約束が並ぶ | 他条で明示した内容を削る例外の参照先を§6.3に限って読む。 | Check the specific section 6.3 exception before reducing another express permission. | `except as Section 6.3 states` | `unless any Section 6 limit applies` |
| Q08 | §7.1 | 不行使による縮減 | 長年にわたり上流が権利を行使していない | 沈黙や遅延だけで既に提供した複製の許諾が狭まると扱わない。 | Delay alone does not narrow the existing grant under the text. | `silence, delay or non-enforcement` | `only a written amendment` |
| G01 | §7.2 | 承継の取得元 | 合併先が独自に開発した特許を持つ | 承継の対象と買い手の固有資産を分離する。 | Trace the acquired asset back to the Dedicator. | `what they acquire from the Dedicator` | `everything they own or later acquire` |
| G02 | §7.2 | 取得日の境界 | 適用前に一部を取得した相手が適用後も買い増す | 適用後に取得したものを(a)で識別し、他の根拠は別に調べる。 | Record which acquisitions followed application. | `from the Dedicator after this Dedication is applied` | `from the Dedicator before this Dedication is applied` |
| G04 | §7.2 | 行使権の後発取得 | 後日になって独占先が権利行使できるようになる | 契約時の一時点だけで行使権の有無を固定しない。 | An exclusive licensee can acquire enforcement authority later. | `is or becomes entitled to enforce` | `was already entitled at signing to enforce` |
| G05 | §7.2 | 担保権者の資格 | 設定時には請求項を行使できない担保権者がいる | 担保の設定と行使権限の発生を区別する。 | Distinguish taking security from becoming entitled to enforce. | `if that person becomes entitled to enforce it` | `whether or not that person may enforce it` |
| O10 | §7.2 | 死後の権利行使者 | 遺族が人格的利益だけを行使できる | 死後に扱う権利と関係する条項を確認し、包括的な経済上の義務としない。 | Check the particular posthumous interest and the provisions that bind its holder. | `the Dedicator's personal interests as an author` | `every economic interest of the estate` |
| G03 | §7.3 | 手続中の一時停止 | 適用者が倒産手続に入る | 規約上、手続による一時停止も退けていることを確認する。強行法の効力は別に扱う。 | An insolvency proceeding alone does not suspend permissions under the text. | `or is suspended because of an insolvency` | `unless suspended during an insolvency` |
| G06 | §7.4 | 間接取得者の立場 | 卸売業者を経て製造物を取得する | 対象行為による製造物の間接取得者も受益者の経路に含める。 | An indirect acquirer can have a route to beneficiary status. | `directly or indirectly, anything made` | `only by direct purchase, anything made` |
| G07 | §7.5 | 出願への拘束 | 特許成立前に出願を譲る | 将来の請求項に関する対象出願を記録する。 | Check the application before the patent issues. | `an application on which a claim` | `only an issued patent on which a claim` |
| G08 | §7.5 | 移転時の条件 | 売却契約が献呈条件を外そうとする | 移転者自身の約束と譲受人への効力を別々に扱う。 | The transfer covenant keeps the dedication attached to the transaction. | `only subject to this Dedication` | `free of this Dedication` |
| R03 | §7.6 | 登録書類の費用 | 一人の受領者が公的な登録に必要な署名を依頼する | 依頼者の負担する手続費用と全員に課す利用料を区別する。 | Separate the cost of a requested registration from a royalty. | `at the requester's expense` | `at every recipient's expense` |
| Q01 | §8.1 | 法が許す範囲 | 免責が一部認められない法域を想定する | 強行法に優先するかのような絶対的な免責表現を避ける。 | Test the limitation against what applicable law permits. | `TO THE FULLEST EXTENT THE LAW PERMITS` | `EVEN WHERE THE LAW FORBIDS IT` |
| Q02 | §8.1 | 現状有姿 | 未検証の版がそのまま提供された | 欠陥がないという保証を追加しない。 | The Work is supplied as is. | `THE WORK IS PROVIDED "AS IS"` | `THE WORK IS GUARANTEED DEFECT-FREE` |
| Q03 | §8.1 | 明示と黙示 | 明示の品質保証がない取引を想定する | 黙示や法定の保証に関する記載も残し、法が認める限度を確認する。 | Read implied and statutory warranties alongside express warranties. | `EXPRESS, IMPLIED, OR STATUTORY` | `EXPRESS ONLY` |
| Q04 | §8.1 | 権原の保証 | 提供者の権利の一部に争いがある | 所有を保証する記述と誤解させず、実際の権利者を別に確認する。 | Identify title as a distinct warranty question. | `WARRANTY OF TITLE` | `WARRANTY OF PERFORMANCE ONLY` |
| Q05 | §8.1 | 非侵害の保証 | 第三者が侵害を申し立てる | 非侵害が保証されたとは説明しない。侵害の成否とも区別する。 | Do not promise freedom from infringement. | `TITLE, NON-INFRINGEMENT, MERCHANTABILITY` | `TITLE AND MERCHANTABILITY ALONE` |
| Q06 | §8.1 | 特定目的適合性 | 特殊な業務向けに組み込む | 用途に合うことが保証されると宣言しない。 | Suitability for a particular use is a separate risk. | `FITNESS FOR A PARTICULAR PURPOSE` | `GUARANTEED SUITABILITY FOR ALL PURPOSES` |
| Q07 | §8.1 | 方式の約束を保つ | 適用者が方式の欠如を主張したいと考える | 有効性の保証がないことと§5.3の約束を取り違えない。 | The warranty disclaimer leaves section 5.3 intact. | `does not limit Section 5.3` | `displaces Section 5.3` |
| Q09 | §8.1 | 保守とサポート | 上流が開発を停止する | 保守の継続義務が規約だけから生じるとしない。 | The Dedicator undertakes no ongoing support by this clause. | `need not maintain, support` | `must indefinitely maintain and support` |
| R01 | §8.2 | 対象となる損害 | 金銭的な損失だけが主張される | 物損だけに絞らず個別の例外を別に調べる。 | The general language reaches more than property damage. | `ANY LOSS OR DAMAGE` | `PROPERTY DAMAGE ALONE` |
| R02 | §8.2 | 結果の利用 | 生成された出力の利用に損害の主張がある | 作品本体の使用だけに限定せずResultへの参照を保つ。 | Trace losses arising from use of a Result too. | `THE USE OF THE WORK OR OF ANY RESULT` | `USE OF THE ORIGINAL SOURCE ALONE` |
| R04 | §8.2 | 人身損害と過失 | 通常の過失による負傷を想定する | 死亡だけでなく過失による人身損害も明示例外として読む。 | Check ordinary negligence causing personal injury as well as death. | `death or personal injury resulting from negligence` | `death resulting from gross negligence alone` |
| R05 | §8.2 | 詐欺と故意 | 故意の不正行為が争われる | 詐欺だけに縮めず、故意と重過失も区別して残す。 | Read fraud, wilful misconduct and gross negligence separately. | `fraud, wilful misconduct, or gross negligence` | `fraud alone` |
| R06 | §8.2 | 制限できない責任 | 別の強行法上の責任が問題となる | 列挙外にも法律上限定できない責任があり得ることを示す。 | Check liability that cannot lawfully be limited. | `any other liability that the law does not permit to be limited` | `only the liabilities expressly listed above` |
| R07 | §8.2 | 法が要求する協力 | 第三者への協力を法が要求すると仮定する | 法律上の要求と任意の依頼を分け、例外を請求一般へ広げない。 | Distinguish mandatory assistance from a private request. | `other than as the law requires` | `whenever a private party asks` |
| R08 | §8.2 | 権利行使を伴う違反 | 権利を行使したことによる約束違反が争われる | 列挙した五つの条への参照と対象行為の両方を残す。 | Check the specific acts and the full list of referenced provisions. | `in breach of Section 2.5, 5.1, 5.2, 5.3, or 5.6` | `in breach of Section 2.5 alone` |
| R09 | §8.2 | 個別の約束違反 | 移転に関する約束が守られなかったと仮定する | 後半の独立した列挙で§7.5を確認し、全約束への拡張は避ける。 | The separate covenant list includes section 7.5. | `a covenant in Section 3.1, 5.1, or 7.5` | `any undertaking of any kind` |
| R10 | §8.2 | 履行命令 | 裁判で金銭ではなく履行を求める | 命令への制限がないことと現実に命令が得られることを区別する。 | Preserving an order to perform is different from guaranteeing a remedy. | `does not limit an order to perform` | `excludes every order to perform` |
| S01 | §9.1 | 最大の許諾 | 受領者の権限について二つの読みがある | 文言が許す範囲で広い許諾を残し、別の条の例外も確認する。 | Choose the widest permission within the wording. | `the widest permission` | `the narrowest permission` |
| S02 | §9.1 | 最小の負担 | 受領者に追加の手続を求める読みが出る | 本文にない義務を解釈で追加しない。 | Check the reading that imposes the least obligation within the text. | `the least obligation` | `the most onerous obligation` |
| S03 | §9.1 | 文言上の上限 | 要約だけを根拠に新たな権利を求める | 有利な解釈も明文の許す範囲に限定する。 | The words themselves bound the interpretive preference. | `that its words allow` | `regardless of what the text says` |
| S04 | §9.1 | 責任条項の扱い | 免責条項に二通りの読みが残る | 一般の有利解釈を第8節へ自動適用しない。 | Keep section 8 outside the general interpretive preference. | `does not apply to Section 8` | `governs Section 8 as well` |
| S05 | §9.1 | 当事者の資格 | 適用者が別の部分を受け取る | 個人全体を除かず、その問いでどの資格にあるかを見分ける。 | Apply the exception according to the capacity in question. | `in that person's capacity as a Dedicator` | `in any capacity whatsoever` |
| S06 | §9.2 | 部分の独立性 | 一文中の独立した部分だけが無効となる | 条全体を直ちに捨てず、独立可能な部分を確認する。 | Consider a separable part of a provision before discarding it all. | `any part of one that can stand alone` | `only whole numbered Sections` |
| S07 | §9.2 | 目的を保つ修正 | 一部の修正で有効性を回復できると仮定する | 修正で元の目的が失われないか確認する。 | Preserve the provision's purpose when reforming it. | `while preserving its purpose` | `even if its purpose is reversed` |
| S08 | §9.2 | 許諾の縮小限度 | 一法域でだけ狭い修正を求められる | 必要な範囲の修正を任意の撤回に広げない。 | Limit any reduction to what the jurisdiction requires. | `only as that jurisdiction requires` | `whenever the publisher prefers` |
| S09 | §9.2 | 地域限定の分離 | 一つの地域でしか修正不能と判断されていない | 分離を全世界の原文削除として扱わない。 | A local severance does not automatically apply elsewhere. | `severed there only` | `severed globally` |
| S10 | §9.3 | 翻訳の優先順位 | 訳文の方が新しく英語と食い違う | 翻訳の時期にかかわらず英語の優先を示す。 | The date of a translation does not displace the English text. | `This English text prevails over any translation` ／ `This English text prevails over translations` | `Every later translation prevails over this English text` |
| B01 | §10.1 | 名称と版 | 名称だけの札と版まで記した札が混在する | 名称を用いる経路では版も示す。識別子による別経路も確認する。 | When relying on the name, identify the version too. | `by name and version` | `by name alone` |
| B02 | §10.1 | 識別子の選択 | 通知にはLicenseRef形式しか書いていない | 二つの表記を同時に要求せず、SPDXでの使い方は別に判定する。 | The two identifiers are alternatives for notice purposes. | `"ACD-1.7" or "LicenseRef-ACD-1.7"` | `"ACD-1.7" and "LicenseRef-ACD-1.7"` |
| B03 | §10.2 | 本人への取次ぎ | 権利者の代理受領者だけが私的にファイルを預かる | 公衆への提供も別の経路もない場合、その引渡しだけで適用時点を確定しない。 | Delivery to the applicant's agent alone does not establish the public release route. | `neither on that person's behalf nor under an obligation of confidence` | `on that person's behalf or in confidence` |
| B04 | §10.2 | 本文の同封 | 識別可能な通知だけを小容量の媒体に添える | 十分な通知と規約全文を同封する行為を区別する。 | Adequate notice can operate without enclosing the complete text. | `whether or not a copy of this text accompanies the material` ／ `even without an accompanying copy of this text` | `only when the entire text is enclosed` |
| B05 | §10.2 | 通知の署名機能 | 署名欄のない告知を権限者が自ら置く | 法の許す範囲での署名としての扱いを残し、方式充足までは断定しない。 | The signature provision is subject to what the law permits. | `adopts such a notice as the Dedicator's signature` | `rejects any notice as a signature` |
| B06 | §10.2 | 引用と適用 | ライセンス比較表に名称と版が並ぶ | 受領者から適用を示すものと理解できるかを問う。文字列一致だけで決めない。 | Ask how a reasonable recipient would understand the reference. | `a reasonable recipient would understand` | `only the sender would understand` |
| B07 | §10.2 | 既存の通知の残置 | 受け取ったファイルの横に新しい実装を足す | 以前の表示の残置だけで追加実装にも自動適用しない。 | Leaving a received notice in place does not by itself dedicate new material. | `is not, by itself, making anything available` | `automatically makes every addition available` |
| B08 | §10.2 | 対象の指定がない通知 | 全体の通知にファイル一覧が付いていない | 他の指定がなければ、何に伴う通知かを調べる。 | If the notice names no target, identify what it accompanies. | `if it identifies none, to the material it accompanies` | `if it identifies none, to nothing` |
| B09 | §10.2 | 狭い別条件の期限 | 特定部品の別条件が公開より後に追加される | 後日に追加した表示を当初の適用範囲から遡って差し引かない。 | A later file notice does not by itself rewrite the initial scope. | `no later than the time Section 10.2 states` | `at any time after public release` |
| B10 | §10.2 | 権利留保だけの表示 | 別のライセンス名を伴わない学習留保だけがある | 留保だけで別条件への振り分けと見なさない。 | A reservation standing alone does not assign another licence. | `A notice that is only a Reservation puts nothing under other terms` | `A reservation alone imposes other terms` |
| A10 | §10.3 | 権利保有の可能性 | 自分に権利が成立するか未確定な部分がある | 保有の可能性を含める。適用したことを権利の存在証明にしない。 | Application is possible even where the applicant's own rights are uncertain. | `may hold rights of their own` ／ `potentially holding rights of their own` | `have proved exclusive ownership` |
| D01 | §10.4 | 本人ごとの適用 | 一つのアカウントで複数の権限者を代理する | アカウント名だけで決めず、誰の権限で寄与したかを列挙する。 | List the principals authorising this contribution. | `Each person on whose authority` | `Only the account owner through whom` |
| D02 | §10.4 | 取り次いだ部分 | 他人の通知付きコードと新規修正が一緒に送られる | 他人の部分を単に回送した場合の除外を残す。 | Separate material passed on with another person's notice. | `only passed on with another person's notice` | `personally authored without notice` |
| D03 | §10.4 | 寄与者の立場 | 一行の変更だけを寄与する | 寄与による適用者としての範囲をプロジェクト全体に広げない。 | The contributor's application is scoped to the contribution. | `becomes a Dedicator as to it` | `becomes a Dedicator of the entire project` |
| D04 | §10.4 | 一部を留保する宣言 | 一人が特許だけを適用しないと明記する | 当人について部分許諾になるという誤読を防ぐ。 | Partial withholding can defeat that person's entire application through this route. | `withholds all of it for the person` | `withholds only that part for the person` |
| D05 | §10.4 | 他の適用者への影響 | 二人のうち一人だけが適用を断る | 一方の留保で他の人による適用が消えると扱わない。 | One person's withholding does not defeat another's application. | `does not affect another person's application` | `cancels another person's application` |
| D06 | §10.4 | 秘密の寄与の公開 | 秘密の修正を入れていない先行版が出る | 秘密提出に関する適用時点では実際に寄与を含む提供を探す。 | For confidential submissions, look for qualifying release with the contribution included. | `is first made available by anyone, with it included` | `is first announced without that material` |
| D07 | §10.4 | 提出時の保有権利 | 秘密提出後に一部権利が移転する | 公開時点の残存権利だけでなく提出時の保有状況も記録する。 | Trace rights held at the original confidential submission. | `every right the person held when it was submitted` | `only rights still held on publication` |
| D08 | §10.4 | 承継規定の始期 | 非公開の期間に権利を担保に入れる | 秘密寄与の特則で両条の始期を提出に結びつけた箇所を確認する。 | Preserve the express look-back for sections 7.2 and 7.5. | `Sections 7.2 and 7.5 then apply as from its submission` | `Sections 7.2 and 7.5 start only on release` |
| D09 | §10.4 | 除外を明示する主体 | 対象外の投稿を取込側が一緒に収録する | 取込側の約束と下流の受領者の行為を分ける。 | Identify the including Dedicator who undertakes to flag exclusions. | `That undertaking binds that Dedicator` | `Every downstream recipient must repeat the undertaking` |
| D10 | §10.4 | 投稿者の仮名 | 投稿者が一貫して仮名を用いている | 投稿で使った識別子を確認し、新たに実名を公表させない。 | Use the submission identity without demanding a new public identity. | `pseudonym, or other identifier` | `public legal name only` |
| T02 | §10.5 | 逐語の複製 | 第三者が原文を一字も変えずに再配布する | 管理者だけに複製と配布を限らない。 | Anyone may distribute a verbatim copy of the document. | `Anyone may copy and distribute this text verbatim` | `Only the Steward may reproduce this text` |
| T03 | §10.5 | 規約の改変 | 別プロジェクトが文書自体を改変する | 改変の許可と改変文を配るときの名称を別に見る。 | Separate editing the text from naming a distributed revision. | `Anyone may freely modify this text` | `No one may revise this text` |
| T04 | §10.5 | 名称の部分一致 | 改変した文書名に元の名称を一部含める | 完全一致だけを確認して名称の制限を見落とさない。 | Check whether the reserved name occurs within a longer name. | `a name containing "Autonomous Commons Dedication"` | `only the exact name "Autonomous Commons Dedication"` |
| T05 | §10.5 | 数字付き識別子 | 改変文の識別子に数字を用いる | 数字一般への禁止にせず、接頭部との関係を確かめる。 | Check the reserved prefix and a following digit together. | `an identifier containing "ACD-" followed by a digit` | `any identifier containing any digit` |
| T06 | §10.5 | 整形だけの変更 | 行折返しと字下げだけを変更する | 整形を実質的な文面改変として扱わない。 | Formatting alone does not create a modified text. | `Line breaks, indentation and markup do not count as modifications` ／ `Line breaks, indentation and markup are not modifications` | `Formatting alone creates a modified text` |
| T07 | §10.5 | 翻訳である旨 | 表紙に翻訳である旨を追記する | 翻訳表示と英語優先の明記の両方を確認する。 | Identify a translation and state which language prevails. | `a translation identified as such` | `an unlabelled translation` |
| T09 | §10.5 | 草案番号の区別 | 現管理者が過去の公表版の番号を確認する | 草案として明記したものを過去の正式版と区別する。 | Distinguish a marked draft from a prior formal release. | `other than a draft identified as such` | `including every marked draft` |
| T08 | §10.6 | 管理者の承継 | 管理者の地位が二度移った後に別人が改変版を公開する | 役割を現保有者から最後に譲り受けた人を調べ、改変版の公開者と混同しない。 | Trace the current steward through assignments of the role. | `the last assignee of that role from its holder` ／ `the role's last assignee from the role's holder` | `any person who publishes a fork` |
| T10 | §10.7 | 作品に対する負担 | プログラムだけを改変し規約原文を残す | 文書の命名規定を実装の改名条件に転用しない。 | Document naming provisions impose no renaming rule on software. | `impose nothing upon You in respect of the Work` | `require every software fork to be renamed` |

## 場面（50 組ずつ）

| 番号 | 場面 | 状況 | 判定の基準 | 見る基準 |
| :-- | :-- | :-- | :-- | :-- |
| 0001〜0050 | 買収後の特許台帳 | 装置メーカーが開発部門を買収した。保有・支配の記録と、他者に移った権利への拘束を別々に更新する。 | 特許の定義を満たすだけで譲受人の全資産へ許諾を広げない。 | [OSI 新規ライセンス基準 5・適用形態ごとの適合](https://opensource.org/licenses/review-process) |
| 0051〜0100 | 寄与受付の画面改修 | 開発チームが投稿窓口を移行する。受付要件と、要件を満たす別の寄与の効果を二つの記録で検証する。 | 受付に失敗した投稿に寄与の効果を先取りせず、有効な投稿でも人別の例外を残す。 | [OSI 新規ライセンス基準 6・履行可能性](https://opensource.org/licenses/review-process) |
| 0101〜0150 | 製造委託の特許一覧 | 部品を外注する前に、権限を示す契約台帳と実施する機能表を照合する。 | 許諾できる請求項であることと、特定行為がその許諾に入ることを一列にしない。 | [OSI 新規ライセンス基準 7・既存ライセンスとの差](https://opensource.org/licenses/review-process) |
| 0151〜0200 | モデル出力に使われた機能 | 検索モデルと付属プログラムを配る。成果物の分類と、問題になった機能の特許上の由来を別々に確認する。 | Resultという分類だけで全ての構成の特許が許諾されたとしない。 | [OSI 新規ライセンス基準 3・適用を左右する曖昧さ](https://opensource.org/licenses/review-process) |
| 0201〜0250 | 責任の要約表 | 保守を引き継ぐ際に、上流が保証しない事項と損害請求で残る例外を見開きにする。 | 保証がないという一文で例外や個別の履行約束を打ち消さない。 | [OSI 新規ライセンス基準 4・文法・構文の明確さ](https://opensource.org/licenses/review-process) |
| 0251〜0300 | 権利者が複数いる公開物 | 複数社の成果物を一つのリリースに収める。名義ごとの適用対象と通知の成立記録を別欄にする。 | 他人の部分への権限は通知の外観だけで補えない。 | [OSI 新規ライセンス基準 1・再利用可能性](https://opensource.org/licenses/review-process) |
| 0301〜0350 | 公開通知と投稿通知 | 公開用ページと投稿用フォームを同時に改訂する。両方に規約の名称が載る。 | 作品へ適用する手続を満たしただけで、寄与を受ける際の表示も足りるとはしない。 | [OSI 新規ライセンス基準 3・適用を左右する曖昧さ](https://opensource.org/licenses/review-process) |
| 0351〜0400 | 共同寄与の特許説明 | 複数人によるパッチを含むドライバーと周辺機器を評価する。誰の適用かを特定してから実施の範囲を調べる。 | 他人の部分を取り込んだだけでその人の特許許諾を推定しない。 | [OSI 新規ライセンス基準 7・既存ライセンスとの差](https://opensource.org/licenses/review-process) |
| 0401〜0450 | 権利移転後の救済 | 事業の移転に伴い、約束の相手と責任・履行の範囲を台帳に記す。 | 承継の条だけで誰がどの損害を負うかまで決めない。 | [OSI 新規ライセンス基準 3・適用を左右する曖昧さ](https://opensource.org/licenses/review-process) |
| 0451〜0500 | 自動処理に伴う表示 | 自動収集から出力の提供までの工程と、取得した資料に付く表示の意味を調べる。 | 入力に表示が残ることだけで出力分類や権利範囲を変えない。 | [OSD 10](https://opensource.org/osd) |
| 0501〜0550 | 学習用コーパスの再利用 | 権利を受ける経路とファイルに付いた学習関連の信号を照合する。 | 表示が見当たらないことを必要な権利が全部そろった証明にしない。 | [OSD 6](https://opensource.org/osd) |
| 0551〜0600 | 改変版の販売 | オリジナルから変更版を作り第三者が配る。できる行為と条件を記す欄を分ける。 | 義務を課さないことと、ある行為を許す権利があることを別々に示す。 | [OSD 3](https://opensource.org/osd) |
| 0601〜0650 | 編集可能なソースの配布 | 権利の異なる部品を含むビルドを配る。どの権利で何を配れるかをソース提供経路と切り分ける。 | 許諾の有無から、現実に改変に適したソースを入手できるとは推定しない。 | [OSD 2](https://opensource.org/osd) |
| 0651〜0700 | ホストと持ち出した複製 | 一つのサービスで実行とダウンロードを提供する。画面の約款と交付後の権利を別に見る。 | サービスの利用条件がそのまま手元の複製を縛るとはしない。 | [OSD 8](https://opensource.org/osd) |
| 0701〜0750 | 製品に組み込んだ部品 | 独立の有償素材と一緒にコードを提供する。利用行為と同梱資料への適用範囲を切り分ける。 | 元コードを再利用できることから同梱した全素材への許諾を導かない。 | [OSD 9](https://opensource.org/osd) |
| 0751〜0800 | 利用料と上流の追加条件 | 販売窓口で購入条件と権利の説明を表示する。受領者に渡る権利について別紙の効力を確認する。 | 提供時の価格と、再利用や再配布の許可に必要とされる対価を分ける。 | [OSD 1](https://opensource.org/osd) |
| 0801〜0850 | 作者と出演者の表示 | 作者、出演者、商標権者の異なる映像付き教材に修正を入れる。人格権に関する措置と別の権利の境界をたどる。 | 当人の同意から第三者の許諾や後援を導かない。 | [OSI 新規ライセンス基準 3・適用を左右する曖昧さ](https://opensource.org/licenses/review-process) |
| 0851〜0900 | 第三者権利の説明欄 | 再配布者が配布ページに権利範囲と品質・権原の注意事項を並べる。 | 付与しない権利と保証しない事項を同じ意味にまとめない。 | [OSI 新規ライセンス基準 4・文法・構文の明確さ](https://opensource.org/licenses/review-process) |
| 0901〜0950 | 翻訳付き規約の同梱 | 複数言語の説明書に規約文を添える。どれが本文かを決めてから解釈上の優先関係を確認する。 | 解釈の規則を根拠に規約文書の配布手続を追加しない。 | [OSI 新規ライセンス基準 8・規約本文の完結性](https://opensource.org/licenses/review-process) |
| 0951〜1000 | 新しい採用者の権限 | 第三者のチームが規約を採用する。規約自体を扱う資格と作品を提供する主体を照合する。 | 文書の編集や配布ができても他人の作品を献呈する権限は発生しない。 | [OSI 新規ライセンス基準 1・再利用可能性](https://opensource.org/licenses/review-process) |
| 1001〜1050 | 複数名義の権限照合 | 雇用主と従業員の権利が異なる投稿を含む成果物を整理する。全体の名義と個々の投稿の効果を記録する。 | 一人の行為だけを全当事者の適用の証拠にしない。 | [OSD 5](https://opensource.org/osd) |
| 1051〜1100 | 後発権利と表示の更新 | 先に公開した版に新たな部品を加えた。適用の記録と実際に処分できる権利を照らす。 | 通知を置いた時点と個々の権利を取得した時点を同一視しない。 | [OSI 新規ライセンス基準 3・適用を左右する曖昧さ](https://opensource.org/licenses/review-process) |
| 1101〜1150 | 投稿条件の棚卸し | 投稿ページの規約と利用者向けの別紙が同時に更新される。寄与の成立条件と別の制約を仕分ける。 | 投稿の取扱いを理由に一般の利用者まで同じ義務を負うとしない。 | [OSI 新規ライセンス基準 6・履行可能性](https://opensource.org/licenses/review-process) |
| 1151〜1200 | 適用者別の特許リスト | 共同開発で受け入れた素材について、寄与者を確定し特許を支配できる人物を調べる。 | 提出者の特定を、すべての請求項を許諾できる証拠にしない。 | [OSI 新規ライセンス基準 7・既存ライセンスとの差](https://opensource.org/licenses/review-process) |
| 1201〜1250 | 組合せ製品の事業譲渡 | 製品の販売後に供給者が変わる。対象行為の範囲と移転後に誰が拘束されるかを再評価する。 | 従前の供給経路だけから新しい所有者の全特許を対象にしない。 | [OSI 新規ライセンス基準 3・適用を左右する曖昧さ](https://opensource.org/licenses/review-process) |
| 1251〜1300 | 出力と同梱されたコード | クラウドから結果とローカル処理用ファイルを出力する。自動処理の分類と別資料の例外を確認する。 | 応答全体の分類と、中の作品の断片を取り出す権利を区別する。 | [OSD 8](https://opensource.org/osd) |
| 1301〜1350 | 機械処理向け利用条件 | サイトの機械可読表示と人向けの条件書が共存する。権利留保の有無と付随する条項の例外を分けて記録する。 | 信号の解釈だけで別契約の効力まで確定しない。 | [OSD 6](https://opensource.org/osd) |
| 1351〜1400 | 下流の特許許諾 | 代理店を介して取得した機器で特許の許諾が問題になる。支配の要件と受領者に追加の条件があるかを併読する。 | 受領者に条件がないことから、上流の支配外の特許まで許諾されるとしない。 | [OSD 7](https://opensource.org/osd) |
| 1401〜1450 | 改変ソースからの再構築 | 翻訳・改変を含む素材で新しい版をビルドする。許される行為と作者人格に関する扱いを分けて確認する。 | 技術的な改変の許諾で、人格権についての検討が不要になるとはしない。 | [OSD 4](https://opensource.org/osd) |
| 1451〜1500 | 複数の権利層がある配布物 | 制作物に氏名、記録、ソフトウェアが混在する。対象権利を棚卸しし第三者に残る根拠を示す。 | 放棄・許諾できる権利の一覧から独立した権利まで消さない。 | [OSI 新規ライセンス基準 3・適用を左右する曖昧さ](https://opensource.org/licenses/review-process) |
| 1501〜1550 | 配布サービス終了の告知 | ホストを停止する予定だが手元に複製が残る。提供範囲と保証や保守の扱いを別々に見直す。 | サービス継続の約束がないことを理由に既存の複製を取り戻せるとしない。 | [OSI 新規ライセンス基準 2・当事者間のバランス](https://opensource.org/licenses/review-process) |
| 1551〜1600 | 改変に対する異議 | 作者名を伴う作品が改変された。誰が何に同意したかと、請求・履行についての規定を照らす。 | 同意の成否と、違反があった場合に利用できる救済を短絡させない。 | [OSI 新規ライセンス基準 3・適用を左右する曖昧さ](https://opensource.org/licenses/review-process) |
| 1601〜1650 | 権利範囲の英訳確認 | 他の権利に関する注意書きが日本語解説と英語で異なる。原文の限定と解釈規定の順序を確認する。 | 解釈上の優先だけで新しい第三者の許諾を作らない。 | [OSI 新規ライセンス基準 4・文法・構文の明確さ](https://opensource.org/licenses/review-process) |
| 1651〜1700 | 規約抜粋と保証文 | 配布書類が規約を抜粋しサポート案内を隣に置く。規約そのものと提供者の独自表示を分けて確認する。 | 抜粋を本文全体と誤認させず、独自の保証の有無も別に調べる。 | [OSI 新規ライセンス基準 8・規約本文の完結性](https://opensource.org/licenses/review-process) |
| 1701〜1750 | 裁判地の異なる責任条項 | 同じ事案を二つの地域で検討する。責任の例外と解釈・分離の規則を別欄に置く。 | 一般の解釈条項で責任の留保を書き換えない。 | [OSI 新規ライセンス基準 3・適用を左右する曖昧さ](https://opensource.org/licenses/review-process) |
| 1751〜1800 | 承継する主体の引継書 | 組織の再編があり同じコードを新旧両者が配布する。適用者の地位と後の拘束関係を確認する。 | 地位の承継を新しい自主的な適用行為として数えない。 | [OSI 新規ライセンス基準 2・当事者間のバランス](https://opensource.org/licenses/review-process) |
| 1801〜1850 | 通知を失った配布先 | 初回の公開履歴は残っているが後の媒体には全文がない。適用者の手続と利用者の負担を振り分ける。 | 初回適用の要件を全受領者に繰り返させない。 | [OSD 7](https://opensource.org/osd) |
| 1851〜1900 | 投稿者が作者でない場合 | 実演を含む資料を担当者が提出する。窓口の表示と権利主体の同意を追跡する。 | 投稿が成立したことと第三者が人格権について意思表示したことを分ける。 | [OSI 新規ライセンス基準 6・履行可能性](https://opensource.org/licenses/review-process) |
| 1901〜1950 | 自動変換された配布文書 | ビルド工程が資料と規約の表示形式を自動変換する。プログラムの出力と規約テキストを別々に分類する。 | 規約の整形や翻訳と、作品の自動処理に伴う権利の区分を混ぜない。 | [OSD 10](https://opensource.org/osd) |
| 1951〜2000 | 学習留保の翻訳と効力 | 異なる言語で付いた利用方針を評価する。信号が留保を示すかと規約本文の解釈を切り分ける。 | 表示上の制約を当然に許諾の縮減とせず、条文がどの範囲に適用されるかを確認する。 | [OSI 新規ライセンス基準 4・文法・構文の明確さ](https://opensource.org/licenses/review-process) |

## 採用の後に動いた句（当てた版の注）

上の表の字は、元の資料のまま直していない。議題 141 で決まった 1.7 の字（5,251 語・2026-12-25）では、次の句が別の字になる。この資料を使うときは、右の字で読み直す。

| 記号 | 条 | 元の句 | 決まった字 |
| :-- | :-- | :-- | :-- |
| M10 | §5.6 | `against extracting or re-utilising the Work` | `against extracting or re-utilising what is the Work` |

## 使う前に読む注（5 人の読みの「直し」）

元の字は直していない。使うときは、右の行のとおりに読む。全部の読みは [READINGS.md](READINGS.md)。

| 記号 | 注 |
| :-- | :-- |
| G08 | 英文 *keeps the dedication attached to the transaction* は条より強い。7.5 は献呈者の約束で、買い手を縛るのは 7.2(b)（法の許す限り）（採掘） |
| H07 | 仮定に「対象作品を入力に使って」が要る。1.9 の評価・調整・蒸留は、作品を入力に使う場合の列挙（採掘） |
| K05 | 英文 *Adaptation includes translation* は 2.2 の字と違う。字は *adapt, modify, translate* と並べている（機械層） |
| L07 | 英文と誤編集の *holder* は、決まった字では *co-owner*（発議 5・LH-140）（機械層） |
| I09 | 決まった字は、右の「草案」の句 *has the power to withdraw* の側（機械層） |
