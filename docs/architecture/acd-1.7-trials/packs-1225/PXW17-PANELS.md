# PXW17 の部品 —— 場面 43 と事実 474（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-25）／元の zip の sha256: `34a9bfa4f73ea44b…`。** `PXW17-0001`〜`2000` の 2,000 組は、1 つの場面の事実を 2 つだけ「確認／未確認」に切り替えた真理値表である。未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。

**式は、その説明に要る記録の仮説で、本文の要件ではない**（`&` = 両方・`|` = どちらか）。句は、議題 141 の採決の前の試案（5,198 語）の字。

## 場面

| 場面 | 番号 | 題 | 問い | 前提 | 英文 | 式 |
| :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| P01 | 0001〜0047 | 寄稿の入口 | 投稿画面の保存記録から、パッチが寄稿の入口を満たすと説明できるか | 権限ある開発者がコードを送る。議論専用表示、他条件への置換、本人の除外指定がないことは別途確認済み。投稿先の公衆提供と招待は両方あり得る。 | Distinguish an invitation to contribute from the notice actually shown to a submitter. | `A&B&(C\|D)&(E\|F)&G&H&I&J&K` |
| P02 | 0048〜0094 | 投稿者ごとの適用 | 提出した法人の新規部分について、適用を説明する記録がそろうか | 従業員が法人のために提出した混合パッチ。提出者ごとの適用を確認する。両表示場所を調べ、明示した記録が残る事例に限る。 | Keep the authority to submit distinct from the authority to withhold a grant. | `A&B&C&(D\|E)&F&(G\|H)&I&J&K` |
| P03 | 0095〜0141 | 通常の適用時点 | 別の人へ渡す配布経路のどこで通常の適用を説明できるか | 社内の保管だけだったソフトを配布する。寄稿経路は使わない。通知の対象が明示された経路だけを選び、無指定時の既定範囲は扱わない。 | Separate a valid notice from the event that makes the identified material available. | `(A\|B)&C&(D\|(E&F&G))&(H\|I\|J)&K` |
| P04 | 0142〜0188 | 狭い表示の優先 | 同じ配布物の一部分に限って別条件の指定を認める資料がそろうか | 作者が一般表示と限定表示を置いた。通常配布とし、同じ範囲を複数の方法で示せる。条件追加だけの通知を別条件へ読み替えない。 | Identify the smaller unit and the time at which its alternative terms were put in place. | `A&(B\|C\|D\|E)&(F\|G)&H&I&J&K` |
| P05 | 0189〜0235 | 守秘投稿の時間差 | 守秘付きの寄稿について、提出日と公開日を混ぜずに権利の推移を記録できるか | 守秘下で提出し、権利移転の後に初めて公開した事例を検査する。寄稿の成立と権限は前提で、当初の提出日を公開日で上書きしない。 | Track the two dates even when the public release and the original submission have different actors. | `A&B&C&D&E&(F\|(G&H))&I&J&K` |
| P06 | 0236〜0282 | 除外素材の識別 | 寄稿から外れた素材について同梱時の説明に必要な証拠をそろえられるか | 一部の人だけが除外された同梱素材を調べる。提出に使った識別子で該当者を指せる場合の点検例。実名の新規公開を求めない。 | Disclose the affected scope without demanding a new public identity. | `(A\|B)&(C\|D\|E)&F&G&H&I&(J\|K\|L)` |
| P07 | 0283〜0329 | 作品の特許 | 制御器の販売または貸出しを作品由来の特許許諾に結び付けられるか | 独立に適用したメーカーの制御コード。支配は各時点で一体として調べる。対象請求項と抵触の評価は専門家の入力とし、販売と貸出しは同じ仕様で検討する。 | A claim, a covered act and the cause of infringement each need evidence. | `A&(B\|C)&(D\|E)&F&G&(H\|I\|J\|K)` |
| P08 | 0330〜0376 | 学習した特徴 | 出力された設計を使う行為について、特徴が入力由来と説明できるか | 設計生成の工程と出力を追跡する。対象の請求項と支配は確認済み。単なる処理履歴だけを特徴由来の証拠にしない。 | Ask where the particular feature came from before relying on a processing log. | `A&B&(C\|D)&(E\|F\|G\|(H&(I\|J)))&K` |
| P09 | 0377〜0423 | 寄稿限定の組合せ | 採用されたパッチに組合せの特則を当てる時に必要な版を決められるか | 寄稿者の追加部分が組合せによる抵触の原因であると仮定する。採用済みパッチの提出日と初回収録日の間にホストが変わった。支配は確認済み。 | Freeze the host at first inclusion for this route and keep later releases out of the evidence. | `A&B&C&D&E&F&(G\|H\|I)&(J\|K)` |
| P10 | 0424〜0470 | 支配の証拠 | 許諾できる能力と所有を別々に記録して特許許諾の条件を点検できるか | 既に確認した無償性・非独占性・期間等に加え、同じ請求項の権限記録を照合する。選んだ支配時点は適用時かそれ以降に限る。 | Title and contractual freedom to license are separate checks. | `(A\|B\|C\|D)&E&F&G&H&I&J&K` |
| P11 | 0471〜0517 | 特許の不行使 | 許諾が不明な請求項について不行使の約束の根拠を別に示せるか | 献呈者自身の主張が問題。製品の取得経路には一括証明と個別の証明を想定する。どちらも当該製品についての主張に限る。 | The promise has its own claim and beneficiary inquiries even if control is uncertain. | `(A\|B)&C&(D\|E)&(F\|G\|(H&(I\|J)&K))` |
| P12 | 0518〜0564 | 既存の援助契約 | 特許権者への援助という狭い例外を使う根拠がそろうか | 非所有者である献呈者が他者の権利行使を助ける。独自の請求や任意の協力は含めない。 | Read the required assistance against the version of the contract in force at application. | `A&B&C&(D\|E)&F&G&H&I&J&K` |
| P13 | 0565〜0611 | 自動処理の範囲 | 入力側と結果側の両方について、計算利用の例を少なくとも一つずつ示せるか | 一つの検索サービスに入力工程と出力工程がある。両工程の少なくとも一例ずつの説明を求める。 | Keep upstream processing and downstream uses of a Result visible in the same explanation. | `(A\|B\|C\|D\|E\|F)&G&H&(I\|J\|K)` |
| P14 | 0612〜0658 | 学習留保の撤回 | 識別可能な学習留保を撤回する経路を説明できるか | 配信物と利用規約に同じ方針が現れた。第三者が持つ独立の権利や技術的なアクセスの可否は判定しない。 | Do not infer power to withdraw every external signal from an instruction about how to read it. | `(A\|B\|C\|D\|E)&F&(G\|H)&I&J&K` |
| P15 | 0659〜0705 | データベース再利用 | 作品内のデータを取り出す許諾の説明が当該権利に届くか | 提供者自身が保有する同一の表の権利について、利用を検討する。個人データへの別の権限は推定しない。 | Identify the database interest, the particular material and the requested act separately. | `A&(B\|C\|D)&(E\|F)&(G\|H\|I)&J&K` |
| P16 | 0706〜0752 | 他人からの許諾 | 借りた素材に関する再許諾の到達範囲を絞れるか | 編集ソフトの第三者の図版について、同じ契約、同じ行為、同じ評価時点の記録を照合する。 | The rights holder's ability to grant a particular use is the relevant ceiling. | `A&B&(C\|D)&E&F&G&(H\|I\|J\|K)` |
| P17 | 0753〜0799 | 共有持分の例外 | 持分放棄の例外を終了できると説明する記録がそろうか | 共有者は本人と甲、乙、丙の四者だけ。放棄で持分が他の共有者へ移る法制を仮定する。現地法の効果は別途検討する。 | Account for every other co-owner, allowing a different route for each one. | `A&B&C&D&E&(F\|G)&(H\|I)&(J\|K)` |
| P18 | 0800〜0846 | 対価請求権 | 対価の請求を少なくとも一件、対応する放棄の経路と発生時点に結べるか | 単独で保有する権利に基づく対価を扱う。複数種類の請求が共存する案件で少なくとも一つの経路を調べる。 | Identify the underlying right before moving from surrender to a payment claim. | `A&B&(C\|(D&E))&(F\|G)&(H\|I\|J\|K)` |
| P19 | 0847〜0893 | 著作者人格権 | 人格権に関する同意を特定の行為に結び付けられるか | 作品の一部を改変して翻訳する受領者。該当の権利を侵害し得るとの仮定で同意を検討する。別作品への同意は推定しない。 | Identify the right, its holder and the act covered by consent separately. | `(A\|B\|C)&D&(E\|F)&(G\|H\|I)&J&K` |
| P20 | 0894〜0940 | 集団管理の継続 | 管理団体への従前の委託が存続する場合に必要な説明を再現できるか | 作者が作品を出す前に管理を団体へ委ねた。適用または収録時の表示を調べる。取戻しと直接請求を区別する。 | The collective management exception and the accompanying disclosure answer different questions. | `(A\|B)&C&D&(E\|F)&G&H&I&J&K` |
| P21 | 0941〜0987 | 作品内容に基づく請求 | 著作権以外の請求を不行使約束の検討に乗せられるか | 請求書に複数の理由が書かれた。特別な例外、契約、他人の権利については別途調査する。 | Trace the pleaded reason, rather than merely noting that a tool was used. | `(A\|B)&(C\|D)&(E\|F)&(G\|H)&(I\|J\|K)` |
| P22 | 0988〜1034 | 表示の誤認 | 虚偽の表示に関する例外をどの約束に当てるか説明できるか | 改変版の広告に原作者の氏名を掲載。既存の権利表示とは別の文言を検査する。 | Separate the specific false assertion from an ordinary retained notice. | `A&B&C&(D\|E\|F\|G\|H)&(I\|J\|K)` |
| P23 | 1035〜1081 | 名称の請求 | 標章等に関する除外を検討する際、保護された使い方を誤って含めずに済むか | 表示保持、表示省略、指示的な参照を組み合わせただけの場合もこの経路から除く。独立した別の根拠がある請求を点検する。 | Test the exceptions to the trademark carve-out before relying on the broader exclusion. | `(A\|B)&C&D&E&F&G&H&I&(J\|K)` |
| P24 | 1082〜1128 | 識別情報の変更 | 作品の写しの識別情報を変更する権限を限定して読めるか | 配布用ファイルのメタデータを編集する。外部の法による適否は判定せず、献呈者の文書上の権限だけを追う。 | Map the information to the available copy and the party who attached it. | `(A\|B\|C\|D\|E)&(F\|G)&H&I&(J\|K)` |
| P25 | 1129〜1174 | サービスの写し | サービスの写しに対する制限を例外の外で再検討する記録がそろうか | サーバー上の実行と利用者が取り出した写しに別条件がある。取得の頻度しか制限しない場合を切り離す。 | Separate service access from control over a copy already provided. | `A&B&C&D&E&F&(G\|H)&(I\|J\|K)` |
| P26 | 1175〜1220 | 別素材の中の作品 | 抽出・再利用の不行使と、集合物に含まれる権利の例外を一つ以上説明できるか | 作者の別商品に元の辞書が含まれる。商品全体の権利を得たという結論を避ける。 | Preserve the extraction promise without extending a licence to the entire container. | `A&(B\|C)&D&E&(F\|G)&H&(I\|J\|K)` |
| P27 | 1221〜1266 | 追加条件 | 献呈者による追加制限を、約束に照らして再検討する資料があるか | 献呈者自身が後から利用者に義務を課したとの申立て。契約の効力自体は判断しない。 | Identify the actor, affected object and additional burden before evaluating the exceptions. | `(A\|B\|C\|D\|E)&(F\|G\|(H&I))&J&K` |
| P28 | 1267〜1312 | 直接許諾の継続 | 配布経路が変わった後の非終了の説明を再現できるか | 配布経路の変更や利用の中断を経た同じ作品。別の許諾に基づく独自条件は含めない。 | Keep the identity of the grantor fixed when the distributor changes. | `(A\|B)&C&D&E&(F\|G\|H\|I\|J\|K)` |
| P29 | 1313〜1358 | 受諾を要する法域 | 申込みと受諾行為を結ぶ記録を再現できるか | 受諾が必要という仮定の下で、権利移転や反対提案後にも申込みを参照できるかを検討する。 | Record offer survival and the act relied on for acceptance as different facts. | `A&(B\|C\|D\|E)&F&G&H&(I\|J\|K)` |
| P30 | 1359〜1404 | 権利の移転 | 取引書面を確認し、個別資産に第7.5条を適用する説明を用意できるか | 複数資産を一括取引する。条件と対象の記録は同じ明細行で対応させる。第2.5条(d)の基礎権利の時点は譲渡または許諾の場面に限る。 | Match the transaction form and the actual asset on the same schedule entry. | `(A\|B\|C)&(D\|E\|F\|(G&H)\|I\|J)&K` |
| P31 | 1405〜1450 | 死後の拘束 | 死後の人格的利益の保護を誰が行使できるか追えるか | 死亡または解散の後に複数の請求が出た。現地法が与える権限を前提とし、各経路は別事例として調べる。 | Check the holder of posthumous powers without turning that person into a new Dedicator. | `A&(B\|C)&(D\|E)&(F\|G)&(H\|I)&J&K` |
| P32 | 1451〜1496 | 公簿への記録 | 匿名性を残す登録書面の署名依頼を組み立てられるか | 保守者が登録のための署名を求める。登録制度の存在は外部で確認し、権限と費用の負担を混ぜない。 | Separate a signature required for registration from a demand for a new public identity. | `A&B&C&D&E&(F\|G)&(H\|I)&J&K` |
| P33 | 1497〜1542 | 免責の例外 | 故意等と人身損害について免責の例外を区別できるか | ソフトの欠陥に関する複数の請求。損害が発生した前提で、賠償義務の有無ではなく例外を検討する経路だけを分類する。 | An exception to a limitation does not establish liability or the amount of damages. | `A&(B\|C\|D)&(((E\|F)&G)\|H\|I\|J\|K)` |
| P34 | 1543〜1588 | 誓約違反の救済 | 免責から外す誓約違反の二つの経路を識別できるか | 第5.1条は独立した誓約違反の経路で点検する。本人の主張、他者への援助、移転契約違反を個別に仕分けする。 | Do not attach the qualification for compelled assistance to the Dedicator's own assertion. | `A&(((B\|C\|((D\|E)&F))&(G\|H))\|I\|J\|K)` |
| P35 | 1589〜1634 | 利用者に有利な解釈 | 解釈規則の入口と適用対象外の役割を区別できるか | 同じ組織が別の素材については献呈者でもある。今回の素材、争点、役割で区切って検討する。 | Test the capacity in which a party invokes the rule and the section in dispute. | `(A\|B\|C)&D&E&F&G&(H\|I\|J\|K)` |
| P36 | 1635〜1680 | 地域限定の処理 | 一地域の執行不能な規定を直す経路と切離しを整理できるか | 法域別の判断記録を精査する。どの法が適用されるかは本検査で確定しない。 | Keep local reformation, local severance and the remainder of the document distinct. | `(A\|B)&(C\|D)&E&((F&G&H&I)\|J)&K` |
| P37 | 1681〜1720 | 文書の再配布 | 本文の名前を保てる形式の扱いを説明できるか | 文書自体を同じ名称で配る形式を別々の見本で調べる。版番号等の比較では、草案と明示された旧文書を除く。 | Distinguish document handling from conditions on the accompanying software. | `A&(B\|C\|D\|(E&F)\|(G&H)\|(I&J&K))` |
| P38 | 1721〜1766 | 出所の説明 | 真実の識別を許諾と混同せずに説明できるか | 独立した配布者が展示会で来歴を紹介する。ロゴの一般的な使用や提携関係の表示は別に確認する。 | Identify the nominative use and keep the absence of a trademark grant distinct from a restriction on the Work. | `(A\|B\|C\|D)&(E\|F\|G)&H&I&J&K` |
| P39 | 1767〜1813 | 自動処理の依頼 | 外部のシステムが使った許可を発注者に説明するための記録はそろうか | 発注者と運用会社が異なる。システムの行為、受益者の役割、生成物の権利の不確実性を一緒に確認する。 | Identify whose permission was exercised without importing a warranty about machine-generated material. | `A&B&(C\|D)&(E\|F\|G)&H&I&J&K` |
| P40 | 1814〜1860 | 移転と倒産 | 事業の承継や倒産の後も何に依拠できるか区別できるか | 管財人等が関与し、写しが既に提供された事例。手続と受益、提供者の後の行動を併読する。現地法の結論は出さない。 | Keep contractual continuity, the officer's role and intended beneficiary status separate. | `(A\|B\|C)&D&(E\|F)&(G\|H)&I&J&K` |
| P41 | 1861〜1906 | 形式を理由にした撤回 | 放棄の成否を棚上げして独立の許諾を検討できるか | 提供者が契約形式や対価の不足を主張した。依拠の意思と効力の保証を分けて記録する。 | Preserving a separate grant does not promise that every mechanism works in every jurisdiction. | `(A\|B)&(C\|D)&E&(F\|G)&H&I&J&K` |
| P42 | 1907〜1953 | 新版と翻訳 | 管理者による版と翻訳を切り分けて作品に適用する説明を点検できるか | 正規の版を採用する人が参考訳と英語を照合する。管理権限の記録は移転前と移転後の見本に分ける。 | Identify the steward and controlling language before treating a version label as evidence of application. | `A&(B\|C)&D&E&(F\|G)&H&I&J&K` |
| P43 | 1954〜2000 | 別条件の再配布 | 互換性のない別条件を含む配布で、元の許諾と追加部分を分けて説明できるか | 元の許諾を受けた事業者が別の製品を販売する。元の許諾と自分の提供範囲を混ぜない。 | Map each term to its grantor and object before assessing a mixed distribution. | `(A\|B\|C)&D&E&(F\|G)&H&I&J&K` |

## 事実

| 場面と記号 | 条 | 事実 | 句 |
| :-- | :-- | :-- | :-- |
| P01 A | §1.11 | 収録を意図した送信の記録 | `intentionally submitted` |
| P01 B | §1.11 | 送信主体が本人または代理であることを確認 | `on behalf of a person` |
| P01 C | §1.11 | 収録先が献呈者の作品 | `Work of a Dedicator` |
| P01 D | §1.11 | 収録先が献呈表示付きの素材 | `material offered with a notice` |
| P01 E | §1.11 | 投稿先が対象を公衆に提供 | `to the public` |
| P01 F | §1.11 | 投稿先が寄稿招待者に提供 | `those invited to contribute` |
| P01 G | §1.11 | 送信場所での表示 | `where the material is submitted` |
| P01 H | §1.11 | 実際の送信者への提示 | `to the person submitting` |
| P01 I | §1.11 | 送信前に提示した時刻 | `before it is submitted` |
| P01 J | §1.11 | 収録用の投稿が献呈される旨 | `material submitted for inclusion is dedicated` |
| P01 K | §1.11 | 特許許諾を含む旨 | `includes its patent licence` |
| P02 A | §10.4 | 法人による投稿権限の付与 | `on whose authority` |
| P02 B | §10.4 | 寄稿が実際に提出された記録 | `is submitted applies` |
| P02 C | §10.4 | 他人の表示を付けた単なる転送ではない部分の識別 | `only passed on` |
| P02 D | §10.4 | 本人側が保存した法人の全意思表示 | `that person, or` |
| P02 E | §10.4 | 権限者が保存した法人の全意思表示 | `another with that person's authority` |
| P02 F | §10.4 | 提出時点での表示を保存 | `states at submission` |
| P02 G | §10.4 | 投稿内に完全な意思表示がある | `in the Contribution` |
| P02 H | §10.4 | 同時公開の記録に完全な意思表示がある | `a record published with it` |
| P02 I | §10.4 | 法人について不適用の表示がない | `does not apply this Dedication` |
| P02 J | §10.4 | 一部だけの留保もない | `withholding any part` |
| P02 K | §10.4 | 別人の留保を法人に帰属させていない | `does not affect another person's` |
| P03 A | §10.2 | 本人が配布した記録 | `that person, or` |
| P03 B | §10.2 | 代理配布の権限と実行記録 | `another with that person's authority` |
| P03 C | §10.2 | 対象に通知を添えた事実 | `with such a notice` |
| P03 D | §10.2 | 一般公開の記録 | `to the public` |
| P03 E | §10.2 | 特定受領者へ実際に到達 | `someone who receives` |
| P03 F | §10.2 | 受領者は配布者のための受取人ではない | `neither on that person's behalf` |
| P03 G | §10.2 | 受領に守秘義務がない | `nor under an obligation of confidence` |
| P03 H | §10.1 | 通知が名称と版を明示 | `name and version` |
| P03 I | §10.1 | 通知に短い識別子がある | `"ACD-1.7" or` |
| P03 J | §10.1 | 通知に LicenseRef 形式の指定がある | `"LicenseRef-ACD-1.7"` |
| P03 K | §10.2 | 通知と対象素材の対応が一意 | `material it identifies` |
| P04 A | §10.2 | 全体より狭い通知を特定 | `a narrower notice` |
| P04 B | §10.2 | 通知の文言で範囲を識別 | `by its words` |
| P04 C | §10.2 | コメントの位置で範囲を識別 | `a comment within a file` |
| P04 D | §10.2 | ファイル名による参照で範囲を識別 | `a filename referring to other material` |
| P04 E | §10.2 | 区間マーカーで範囲を識別 | `markers delimiting part` |
| P04 F | §10.2 | 本人が限定表示を付した記録 | `the Dedicator placed` |
| P04 G | §10.2 | 権限者が限定表示を付した記録 | `placed with a Dedicator's authority` |
| P04 H | §10.2 | 適用時点以前の表示 | `no later than the time` |
| P04 I | §10.2 | 別条件に置き換える明示 | `under other terms instead` |
| P04 J | §10.2 | 条件の上乗せだけではない | `adds terms` |
| P04 K | §10.2 | 学習拒否の信号だけではない | `only a Reservation` |
| P05 A | §10.4 | 提出時の守秘義務 | `obligation of confidence` |
| P05 B | §10.4 | 元の提出日時 | `when it was submitted` |
| P05 C | §10.4 | 初めて提供した日時 | `first made available` |
| P05 D | §10.4 | 公開版に当該投稿を含む | `with it included` |
| P05 E | §10.2 | 公開時に適切な表示を伴う | `with such a notice` |
| P05 F | §10.2 | 一般に公開 | `to the public` |
| P05 G | §10.2 | 受領済みの独立した相手 | `neither on that person's behalf` |
| P05 H | §10.2 | 後の受領には守秘義務がない | `nor under an obligation of confidence` |
| P05 I | §10.4 | 提出時点の保有権利の記録 | `every right the person held` |
| P05 J | §7.2 | 移転先の取得範囲の確認 | `what they acquire` |
| P05 K | §7.5 | 移転に付した条件の確認 | `only subject to this Dedication` |
| P06 A | §10.4 | 献呈者が直接同梱 | `includes with the Work` |
| P06 B | §10.4 | 献呈者が同梱を手配 | `causes to be included` |
| P06 C | §10.4 | 個別の不適用表示を確認 | `a person stated otherwise` |
| P06 D | §10.4 | 定義による除外を確認 | `that Section 1.11 excludes` |
| P06 E | §10.4 | 収録向けだが寄稿に該当しない記録 | `was submitted for inclusion but is not` |
| P06 F | §10.4 | 該当素材を識別 | `identify that material` |
| P06 G | §10.4 | どの人だけが対象外かを識別 | `excluded only as to some persons` |
| P06 H | §10.4 | 未特定者の有無を表示 | `whether any of them is not identified` |
| P06 I | §10.4 | 配布物に判別できる記録を添付 | `accompanies the Work` |
| P06 J | §10.4 | 提出時の氏名による対応 | `by the name` |
| P06 K | §10.4 | 提出時の仮名による対応 | `pseudonym` |
| P06 L | §10.4 | 提出時の別の識別子による対応 | `other identifier` |
| P07 A | §1.7 | 対象が定義上の特許請求項 | `claims of patents` |
| P07 B | §2.3 | 適用時点で支配 | `controls when` |
| P07 C | §2.3 | 後の時点で支配 | `or at any later time` |
| P07 D | §2.3 | 販売の実績 | `use, offer, sell` |
| P07 E | §2.3 | 貸出しの実績 | `sell, lend, lease` |
| P07 F | §2.3 | 選んだ行為が対象請求項に抵触するとの前提 | `such an act would infringe` |
| P07 G | §2.3 | 原因が作品内の技術事項 | `caused by subject matter in the Work` |
| P07 H | §2.3 | 作品単体での原因を確認 | `alone or combined` |
| P07 I | §2.3 | 組合せを意図した設計 | `it is designed` |
| P07 J | §2.3 | 組合せが文書に記載 | `documented` |
| P07 K | §2.3 | 当該組合せを合理的に予期できる根拠 | `reasonably expected` |
| P08 A | §1.8 | 作品を自動処理した記録 | `automated processing of the Work` |
| P08 B | §1.8 | 単なる作品の複製を区別した出力 | `is not itself a Result` |
| P08 C | §1.8 | 直接の処理結果としての追跡 | `directly or indirectly` |
| P08 D | §1.8 | 中間生成物を経た追跡 | `indirectly, from` |
| P08 E | §2.3 | 作品が特徴を教示 | `Work teaches` |
| P08 F | §2.3 | 作品が特徴を実装 | `or embodies` |
| P08 G | §2.3 | 特徴を内容から抽出 | `extracted from its content` |
| P08 H | §2.3 | 当該特徴を内容から学習 | `learned from its content` |
| P08 I | §2.3 | 単独処理の工程記録 | `processing it alone` |
| P08 J | §2.3 | 混合処理の工程記録 | `with other material` |
| P08 K | §2.3 | 特定した利用行為と請求項の対応 | `such an act would infringe` |
| P09 A | §2.3 | 適用が寄稿経路だけ | `only as Section 10.4 states` |
| P09 B | §1.11 | 収録向けに送った事実 | `for inclusion` |
| P09 C | §10.4 | 当該寄稿を認めた本人 | `on whose authority` |
| P09 D | §2.3 | 対象寄稿を個別に特定 | `each of the Dedicator's Contributions` |
| P09 E | §2.3 | 当該寄稿の収録先 | `submitted for inclusion in` |
| P09 F | §2.3 | 初めて収録された時点の内容 | `first inclusion in it` |
| P09 G | §2.3 | その組合せを設計 | `it is designed` |
| P09 H | §2.3 | その組合せを記録 | `documented` |
| P09 I | §2.3 | 合理的に予期された組合せ | `reasonably expected` |
| P09 J | §2.3 | 自社で対象製品を製造 | `make, have made` |
| P09 K | §2.3 | 同じ製品を委託製造 | `have made, use` |
| P10 A | §1.7 | 単独で所有した記録 | `owns, solely` |
| P10 B | §1.7 | 共同で所有した記録 | `or jointly` |
| P10 C | §1.7 | 適用時の支配を示す記録 | `controls, when applying` |
| P10 D | §1.7 | 要件を満たす出願からの登録記録 | `later granted on an application` |
| P10 E | §1.7 | 支配を調べる日時の固定 | `time in question` |
| P10 F | §1.7 | 当該請求項を許諾する権限 | `has the right` |
| P10 G | §1.7 | 他者への義務違反なし | `without breaching` |
| P10 H | §1.7 | 他者への支払発生なし | `incurring a payment` |
| P10 I | §2.4 | 全世界で許諾できる | `worldwide` |
| P10 J | §2.4 | 再許諾を認められる | `sublicensable` |
| P10 K | §2.4 | 移転を認められる | `transferable` |
| P11 A | §2.5 | 定義上の請求項である資料 | `any Patent Claim` |
| P11 B | §2.5 | 献呈者が行使できる別の特許請求項 | `entitled to enforce` |
| P11 C | §2.5 | 列挙した行為による抵触を確認 | `an act Section 2.3 describes` |
| P11 D | §2.3 | 作品に由来する条件を満たす | `caused by subject matter` |
| P11 E | §2.3 | 計算利用または結果の特徴に関する条件を満たす | `infringing feature` |
| P11 F | §2.5 | 実行者に対する対象行為の主張 | `for any such act` |
| P11 G | §2.5 | 対象製品の取得・製造経路と主張内容を一括確認した記録 | `against anyone who obtains` |
| P11 H | §2.5 | 対象の行為で作った物を識別 | `anything made by an act` |
| P11 I | §2.5 | 直接の取得を確認 | `directly or indirectly` |
| P11 J | §2.5 | 間接の取得経路を確認 | `indirectly, anything` |
| P11 K | §2.5 | その物についての主張 | `in respect of that thing` |
| P12 A | §2.5 | 相手は請求項の所有者 | `assisting the owner` |
| P12 B | §2.5 | 献呈者に行使権限がある | `entitled to enforce but` |
| P12 C | §2.5 | 献呈者に所有権がない | `does not own` |
| P12 D | §2.5 | 所有者の主張を援助 | `to assert or` |
| P12 E | §2.5 | 所有者の権利行使を援助 | `exercise it, as required` |
| P12 F | §2.5 | 契約上必須の援助 | `as required by a contract` |
| P12 G | §2.5 | 献呈者が適用前に締結 | `the Dedicator made before` |
| P12 H | §2.5 | 当時の契約版を保存 | `as that contract stood` |
| P12 I | §2.5 | 当該素材の適用日を確認 | `applied this Dedication` |
| P12 J | §1.12 | 同じ契約で他の素材への適用日と区別 | `as to any material` |
| P12 K | §2.5 | 援助する特許の請求項番号の対応 | `claim of a patent` |
| P13 A | §1.9 | 索引作成の記録 | `indexing` |
| P13 B | §1.9 | 情報検索の記録 | `retrieval` |
| P13 C | §1.9 | 分析の記録 | `analysis` |
| P13 D | §1.9 | テキスト・データ採掘の記録 | `text and data mining` |
| P13 E | §1.9 | 追加学習の記録 | `fine-tune` |
| P13 F | §1.9 | 評価処理の記録 | `evaluate` |
| P13 G | §1.8 | 対象作品から得た結果との対応 | `from automated processing` |
| P13 H | §1.8 | 結果内の作品の複製を切り分けた記録 | `a copy contained in a Result` |
| P13 I | §1.9 | 結果の作成 | `the making` |
| P13 J | §1.9 | 結果の配布 | `distribution, and use` |
| P13 K | §1.9 | 結果の使用 | `use of a Result` |
| P14 A | §1.10 | 表示として残った通知 | `acts, notices` |
| P14 B | §1.10 | 機械可読のメタデータ | `metadata` |
| P14 C | §1.10 | 通信規約上の要素 | `protocol elements` |
| P14 D | §1.10 | 拒否を伝える信号 | `signals` |
| P14 E | §1.10 | 契約条項の記録 | `contractual terms` |
| P14 F | §1.10 | 権利者による拒否の趣旨 | `a rightsholder purports` |
| P14 G | §1.10 | 採掘への許可を留保 | `text and data mining` |
| P14 H | §1.10 | モデル開発への許可を留保 | `development of a machine` |
| P14 I | §3.1 | 対象作品との対応 | `in respect of the Work` |
| P14 J | §3.1 | 献呈者に撤回できる権限 | `can withdraw` |
| P14 K | §3.1 | 作成時期だけで対象外にしない照合 | `whenever made` |
| P15 A | §1.2 | 表を対象として指定 | `applied this Dedication to` |
| P15 B | §1.6 | 表の編集著作権 | `copyright` |
| P15 C | §1.6 | 独自のデータベース権 | `database rights` |
| P15 D | §1.6 | 不公正な抽出に対する権利 | `unfair extraction` |
| P15 E | §1.6 | 適用時からの保有 | `Dedicator holds` |
| P15 F | §1.6 | 後発取得の記録 | `later hold` |
| P15 G | §2.2 | 抽出する計画 | `extract, re-utilise` |
| P15 H | §2.2 | 再利用する計画 | `re-utilise, adapt` |
| P15 I | §2.2 | 複製する計画 | `reproduce, extract` |
| P15 J | §1.6 | 特許の問題を分離 | `exclude patent rights` |
| P15 K | §6.4 | データ保護法上の評価を別に確保 | `data protection law` |
| P16 A | §2.1 | 上流から許諾を受けた権利 | `under a licence` |
| P16 B | §2.2 | 対象権利に該当 | `a Covered Right` |
| P16 C | §2.2 | 最初の到達時点の記録 | `first reaches that right` |
| P16 D | §2.2 | 後の評価時点の記録 | `at any later time` |
| P16 E | §2.2 | 当該行為を許せる範囲 | `the Dedicator may grant` |
| P16 F | §2.2 | 義務に反しない | `without breaching` |
| P16 G | §2.2 | 他者への支払を生じない | `incurring a payment` |
| P16 H | §2.2 | 図版を改変 | `modify, translate` |
| P16 I | §2.2 | 図中の語を翻訳 | `translate, arrange` |
| P16 J | §2.2 | 図版を展示 | `display, broadcast` |
| P16 K | §2.2 | 図版を配布 | `publish, distribute` |
| P17 A | §2.1 | 対象持分を特定 | `A co-owner's share` |
| P17 B | §2.1 | 放棄で移転する前提 | `would pass it` |
| P17 C | §2.1 | 移転先が他の共有者 | `to another co-owner` |
| P17 D | §2.1 | 他の共有者の全員を確認 | `every other co-owner` |
| P17 E | §2.1 | 同一の権利の持分を照合 | `of that right` |
| P17 F | §2.1 | 甲が自己の持分に適用 | `applied this Dedication` |
| P17 G | §7.2 | 甲が承継等で拘束される前提 | `This Dedication binds` |
| P17 H | §2.1 | 乙が自己の持分に適用 | `to its share` |
| P17 I | §7.2 | 乙が現地法の許す範囲で拘束される前提 | `fullest extent` |
| P17 J | §2.1 | 丙が自己の持分に適用 | `has applied` |
| P17 K | §2.1 | 丙が第7.2条で拘束される前提 | `bound by it` |
| P18 A | §2.1 | 対象権利の特定 | `all Covered Rights` |
| P18 B | §2.1 | 許諾によって得た権利を除外 | `Neither reaches` |
| P18 C | §2.1 | 放棄が効力を持つ対象権利の記録 | `irrevocably surrenders` |
| P18 D | §2.1 | 放棄のうち surrender の経路を使えない権利 | `waived but not surrendered` |
| P18 E | §2.1 | その権利について waiver が可能 | `law permits to be waived` |
| P18 F | §2.1 | 適用前に生じた対価 | `arose before` |
| P18 G | §2.1 | 適用後に生じた対価 | `or after` |
| P18 H | §2.1 | 補償金の請求 | `compensation` |
| P18 I | §2.1 | 報酬の請求 | `remuneration` |
| P18 J | §2.1 | 賦課金の請求 | `levy` |
| P18 K | §2.1 | 使用料の請求 | `royalty` |
| P19 A | §1.5 | 氏名表示に関する権利 | `identified` |
| P19 B | §1.5 | 名誉を害する扱いに対する権利 | `derogatory treatment` |
| P19 C | §1.5 | 最初の公表に関する権利 | `first publication` |
| P19 D | §2.6 | 該当する権利を献呈者が持つ | `Dedicator's Moral Rights` |
| P19 E | §2.6 | 利用者自身が行う | `by You` |
| P19 F | §2.6 | 対象素材の受領者による行為 | `anyone who receives` |
| P19 G | §2.6 | 著者名の省略 | `omitting authors' names` |
| P19 H | §2.6 | 内容の変更 | `modifying` |
| P19 I | §2.6 | 翻訳の実施 | `translating` |
| P19 J | §2.6 | 作品に含まれる範囲だけを特定 | `contained in the Work` |
| P19 K | §6.3 | 虚偽の関係表示に当たらない | `false representation` |
| P20 A | §2.5 | 権利を団体に譲渡済み | `assigned or entrusted` |
| P20 B | §2.5 | 管理委託の記録 | `entrusted it` |
| P20 C | §2.5 | 献呈前の関係 | `before applying` |
| P20 D | §2.5 | 現時点でも継続 | `assignment or entrustment continues` |
| P20 E | §2.5 | 当時の条件で継続 | `terms then agreed` |
| P20 F | §2.5 | 本人の同意なしの変更による継続 | `without the Dedicator's agreement` |
| P20 G | §2.5 | 団体を識別 | `the organisation` |
| P20 H | §2.5 | 対象素材を識別 | `the material, and the rights` |
| P20 I | §2.5 | 管理に移した権利を識別 | `rights it so assigned` |
| P20 J | §2.5 | 記録を作品に添付 | `accompanies the Work` |
| P20 K | §2.5 | 利用者から直接徴収する権利を別途照合 | `collect royalties directly` |
| P21 A | §2.5 | 作品の利用に対する請求 | `a use of the Work` |
| P21 B | §2.5 | 結果の利用に対する請求 | `or of any Result` |
| P21 C | §2.5 | 明示的な許可がある | `Dedication permits` |
| P21 D | §2.5 | 許可を意図する文がある | `purports to permit` |
| P21 E | §2.5 | 違法だと主張 | `as wrongful` |
| P21 F | §2.5 | 法的根拠がないと主張 | `without legal basis` |
| P21 G | §2.5 | その利用という事実が請求理由 | `its being such a use` |
| P21 H | §2.5 | 作品の内容が請求理由 | `what the Work contains` |
| P21 I | §2.5 | 献呈者が請求を保有 | `Dedicator holds` |
| P21 J | §2.5 | 献呈者が請求を支配 | `holds or controls` |
| P21 K | §2.5 | 別人が献呈者を通じて保有 | `through the Dedicator` |
| P22 A | §6.3 | 表示が虚偽である根拠 | `false representation` |
| P22 B | §6.3 | 表示の対象が献呈者 | `the Dedicator` |
| P22 C | §6.3 | 単なる既存通知の保持を超える積極的な記述 | `retaining a notice` |
| P22 D | §6.3 | 著作したとの表示 | `authored` |
| P22 E | §6.3 | 推薦したとの表示 | `endorsed` |
| P22 F | §6.3 | 承認したとの表示 | `approved` |
| P22 G | §6.3 | 資金を出したとの表示 | `sponsored` |
| P22 H | §6.3 | 関係があるとの表示 | `associated with` |
| P22 I | §2.5 | 人格権を行使しない約束を援用 | `any Moral Rights in the Work` |
| P22 J | §2.5 | その他の請求の約束を援用 | `any other claim` |
| P22 K | §2.6 | 同意を援用 | `The Dedicator consents` |
| P23 A | §5.4 | 商標権に基づく行為 | `rights in a trademark` |
| P23 B | §5.4 | 出所を示す名称の権利に基づく行為 | `indication of origin` |
| P23 C | §5.4 | 私生活上の権利を除外 | `right of privacy` |
| P23 D | §5.4 | パブリシティ権を除外 | `publicity, or personality` |
| P23 E | §5.4 | 人格に関する権利を除外 | `or personality` |
| P23 F | §5.4 | 既存通知の保持のみという根拠を除外 | `retaining a notice` |
| P23 G | §5.4 | 表示省略のみという根拠を除外 | `omitting attribution` |
| P23 H | §5.4 | 指示的な参照のみという根拠を除外 | `nominative reference` |
| P23 I | §5.4 | 保護された行為を禁じる義務を除外 | `obligation not to do` |
| P23 J | §5.4 | その他請求の不行使が争点 | `Sections 2.5(d) and 5.1` |
| P23 K | §5.1 | 外部から課す条件が争点 | `other collateral means` |
| P24 A | §5.2 | 作品を示す情報 | `identifies the Work` |
| P24 B | §5.2 | 作者を示す情報 | `its author` |
| P24 C | §5.2 | 権利者を示す情報 | `a holder of a right` |
| P24 D | §5.2 | 利用条件を示す情報 | `terms of its use` |
| P24 E | §5.2 | 識別情報を表す番号 | `number or code` |
| P24 F | §5.2 | 献呈者本人が付与 | `by or on behalf` |
| P24 G | §5.2 | 代理人が付与 | `on behalf of the Dedicator` |
| P24 H | §5.2 | 提供済みの作品の写し | `has been made available` |
| P24 I | §5.2 | 虚偽の表示を作らない変更 | `except an alteration` |
| P24 J | §5.2 | 許可された利用が目的 | `use this Dedication permits` |
| P24 K | §5.2 | 許可を意図した利用が目的 | `purports to permit` |
| P25 A | §5.5 | 提供者自身が運営する役務 | `service through which` |
| P25 B | §5.5 | 他人のために作品を実行 | `runs the Work for others` |
| P25 C | §5.5 | サービスが作品の写しを提供 | `service provides` |
| P25 D | §5.5 | 取得頻度だけの制限ではない | `rate of obtaining` |
| P25 E | §5.6 | 取り出した部分が元作品に該当 | `remains the Work` |
| P25 F | §5.6 | 写しの利用を制限 | `done with that copy` |
| P25 G | §5.5 | 利用条件として課す | `terms or measures` |
| P25 H | §5.5 | 技術的制限として課す | `measures the Dedicator applies` |
| P25 I | §5.5 | 請求の約束を照合 | `Sections 2.5(d)` |
| P25 J | §5.1 | 付加条件の約束を照合 | `condition, obligation` |
| P25 K | §5.2 | 制限措置の約束を照合 | `measure restricting access` |
| P26 A | §5.5 | 作品と異なる集合物を識別 | `other than the Work` |
| P26 B | §5.5 | 作者が制作した | `Dedicator makes` |
| P26 C | §5.5 | 作者が提供した | `makes available` |
| P26 D | §5.6 | 中に元の部分の複製がある | `copy of part of the Work` |
| P26 E | §5.6 | 別素材に関する権利が争点 | `rights in that material` |
| P26 F | §5.6 | 抽出が問題 | `against extracting` |
| P26 G | §5.6 | 再利用が問題 | `or re-utilising` |
| P26 H | §5.6 | 集合物全体の許諾を推定していない | `nothing as to a right` |
| P26 I | §5.6 | 個別の対象権利を点検 | `a Covered Right` |
| P26 J | §5.6 | 個別の請求項を点検 | `a Patent Claim` |
| P26 K | §5.6 | 別の請求に関する約束を点検 | `claim that Section 2.5(d)` |
| P27 A | §5.1 | 契約で課した | `by contract` |
| P27 B | §5.1 | 利用規約で課した | `terms of service` |
| P27 C | §5.1 | 利用方針で課した | `acceptable-use policy` |
| P27 D | §5.1 | アクセスの条件にした | `access condition` |
| P27 E | §5.1 | 登録を要求 | `registration requirement` |
| P27 F | §5.1 | 作品が対象 | `in respect of the Work` |
| P27 G | §5.1 | 派生物が対象 | `anything derived from it` |
| P27 H | §5.1 | 結果が対象 | `any Result` |
| P27 I | §5.1 | 結果であることが理由 | `by reason of its being a Result` |
| P27 J | §5.1 | 本文にない負担 | `does not itself impose` |
| P27 K | §5.6 | 第5.4〜5.6条を照合し当該制限は適用除外の外 | `what may be done` |
| P28 A | §2.2 | 対象権利の許諾が成立する前提 | `grants You a licence` |
| P28 B | §2.3 | 特許許諾が成立する前提 | `under the Patent Claims` |
| P28 C | §2.4 | 元の提供者を特定 | `directly from the Dedicator` |
| P28 D | §2.4 | 素材ごとの適用時点 | `application of this Dedication` |
| P28 E | §2.4 | 対象権利の期間内 | `full term` |
| P28 F | §2.4 | 長期間の不行使 | `not exercised` |
| P28 G | §2.4 | 供給経路の変更 | `whoever supplied` |
| P28 H | §2.4 | 期間の延長 | `extension` |
| P28 I | §2.4 | 権利の回復 | `restoration` |
| P28 J | §2.4 | 権利の復活 | `revival` |
| P28 K | §4.1 | 受領者による訴訟 | `including litigation` |
| P29 A | §4.2 | 受諾を要する前提 | `law requires acceptance` |
| P29 B | §4.2 | 許諾が問題 | `any licence` |
| P29 C | §4.2 | 同意が問題 | `consent, waiver` |
| P29 D | §4.2 | 権利放棄が問題 | `waiver or covenant` |
| P29 E | §4.2 | 誓約が問題 | `covenant here` |
| P29 F | §4.2 | 申込みの対象を確認 | `irrevocable offer` |
| P29 G | §4.2 | 許可行為による受諾を検討 | `act permitted here` |
| P29 H | §4.2 | 対象権利の期間を照合 | `full term of each right` |
| P29 I | §4.2 | 権利の移転を経た | `survives any transfer` |
| P29 J | §4.2 | 死亡または解散を経た | `death or dissolution` |
| P29 K | §4.2 | 異なる条件を提案した履歴 | `proposes different terms` |
| P30 A | §7.5 | 譲渡 | `to transfer` |
| P30 B | §7.5 | 独占的な許諾 | `exclusively license` |
| P30 C | §7.5 | 担保権の設定 | `security interest` |
| P30 D | §7.5 | 対象権利に該当 | `a Covered Right` |
| P30 E | §7.5 | 定義された特許請求項 | `a Patent Claim` |
| P30 F | §7.5 | 第2.5条(b)の行使権 | `a right to enforce one` |
| P30 G | §7.5 | その他の請求の基礎となる権利 | `a right on which rests` |
| P30 H | §7.5 | 移転・許諾時の第2.5条(d)との対応 | `when it is transferred or licensed` |
| P30 I | §7.5 | 対象請求項が成立し得る出願 | `an application on which` |
| P30 J | §7.5 | 別素材に関して制限される部分 | `to the extent that Section 5.6` |
| P30 K | §7.5 | 取引書面に献呈の扱いを確認 | `only subject to` |
| P31 A | §7.2 | 本人の死後の権限者を特定 | `anyone entitled` |
| P31 B | §7.2 | 死亡の記録 | `death or dissolution` |
| P31 C | §7.2 | 解散の記録 | `dissolution the Dedicator's` |
| P31 D | §7.2 | 行使権限 | `to exercise` |
| P31 E | §7.2 | 執行権限 | `or enforce after` |
| P31 F | §7.2 | 作品に関する人格権 | `Moral Rights in the Work` |
| P31 G | §7.2 | 作者としての人格的利益の保護 | `personal interests as an author` |
| P31 H | §7.2 | 不行使の約束の範囲 | `Sections 2.5(c)` |
| P31 I | §7.2 | 放棄・同意の範囲 | `and 2.6` |
| P31 J | §7.2 | 法の許容限度を確認 | `fullest extent the law permits` |
| P31 K | §1.3 | 新たな献呈者と誤認していない | `makes anyone a Dedicator` |
| P32 A | §7.6 | 具体的な依頼 | `on request` |
| P32 B | §7.6 | 依頼者の費用負担 | `requester's expense` |
| P32 C | §7.6 | 公的な記録機関 | `public register` |
| P32 D | §7.6 | 必要な書類の特定 | `any document` |
| P32 E | §7.6 | 依頼者の許諾を記録する目的 | `to record the requester's licence` |
| P32 F | §7.6 | 対象権利の許諾を登録 | `Section 2.2` |
| P32 G | §7.6 | 特許許諾を登録 | `or 2.3` |
| P32 H | §7.6 | 未公表の身元を公開せず手続できる | `not already disclosed publicly` |
| P32 I | §7.6 | 必要な身元だけ既に本人が公開 | `disclosed publicly` |
| P32 J | §7.6 | 署名を行う献呈者を特定 | `covenants to sign` |
| P32 K | §2.4 | 依頼者の許諾経路を記録 | `holds these licences` |
| P33 A | §8.2 | 請求先が当該献呈者 | `THE DEDICATOR IS NOT LIABLE` |
| P33 B | §8.2 | 献呈に起因する損害 | `THIS DEDICATION` |
| P33 C | §8.2 | 作品利用に起因 | `USE OF THE WORK` |
| P33 D | §8.2 | 結果利用に起因 | `ANY RESULT` |
| P33 E | §8.2 | 死亡の記録 | `death or personal injury` |
| P33 F | §8.2 | 人身損害の記録 | `personal injury` |
| P33 G | §8.2 | その損害と過失の因果関係 | `resulting from negligence` |
| P33 H | §8.2 | 詐欺を仮定する資料 | `fraud` |
| P33 I | §8.2 | 故意の不正行為の資料 | `wilful misconduct` |
| P33 J | §8.2 | 重大な過失の資料 | `gross negligence` |
| P33 K | §8.2 | 法が制限を許さない他の責任 | `any other liability` |
| P34 A | §8.2 | 献呈者の責任が争点 | `THE DEDICATOR` |
| P34 B | §8.2 | 本人が請求を主張 | `asserting a claim` |
| P34 C | §8.2 | 本人が権利を行使 | `exercising a right` |
| P34 D | §8.2 | 他人の主張または行使を許可 | `authorising` |
| P34 E | §8.2 | 他人の主張または行使を援助 | `assisting another person` |
| P34 F | §8.2 | 法による強制がない | `other than as the law requires` |
| P34 G | §8.2 | 第2.5条の違反として整理 | `breach of Section 2.5` |
| P34 H | §8.2 | 第5.2条、5.3条、5.6条のいずれかの違反 | `5.2, 5.3, or 5.6` |
| P34 I | §8.2 | 第3.1条の誓約違反 | `covenant in Section 3.1` |
| P34 J | §8.2 | 第5.1条の誓約違反 | `3.1, 5.1, or 7.5` |
| P34 K | §8.2 | 第7.5条の誓約違反 | `or 7.5` |
| P35 A | §1.13 | 作品が対象 | `means the Work` |
| P35 B | §1.13 | 派生物が対象 | `anything derived` |
| P35 C | §1.13 | 結果が対象 | `any Result` |
| P35 D | §9.1 | 第8条以外の争点 | `does not apply to Section 8` |
| P35 E | §9.1 | 献呈者の資格で援用していない | `capacity as a Dedicator` |
| P35 F | §9.1 | 承継等で拘束された資格で援用していない | `as a person Section 7.2 binds` |
| P35 G | §9.1 | 文言が許す読みの範囲 | `that its words allow` |
| P35 H | §9.1 | 許可の広さを比較 | `widest permission` |
| P35 I | §9.1 | 義務の少なさを比較 | `least obligation` |
| P35 J | §9.1 | 起草者不利の解釈を検査 | `against its drafter` |
| P35 K | §9.1 | 受許者に狭く読む規則を検査 | `narrowly against grantees` |
| P36 A | §9.2 | 独立した一節が対象 | `A Section` |
| P36 B | §9.2 | 独立して成立する一部が対象 | `part of one that can stand alone` |
| P36 C | §9.2 | 無効と判断 | `held invalid` |
| P36 D | §9.2 | 執行不能と判断 | `unenforceable` |
| P36 E | §9.2 | 該当する法域を固定 | `in a jurisdiction` |
| P36 F | §9.2 | 当該地で修正可能 | `where lawful` |
| P36 G | §9.2 | 必要範囲内の修正 | `only as necessary` |
| P36 H | §9.2 | 元の目的を保存 | `preserving its purpose` |
| P36 I | §9.2 | 許可の縮小を現地の必要範囲に限定 | `only as that jurisdiction requires` |
| P36 J | §9.2 | 修正不能のため現地だけで切離し | `cannot be reformed` |
| P36 K | §9.2 | 残りの規定を存続させる処理 | `rest remains` |
| P37 A | §10.7 | 対象がライセンス文書である | `as a document` |
| P37 B | §10.5 | 逐語的な写し | `verbatim` |
| P37 C | §10.5 | 差が改行だけ | `Line breaks` |
| P37 D | §10.5 | 差が字下げ・マークアップだけ | `indentation and markup` |
| P37 E | §10.5 | 翻訳であることを表示 | `translation identified as such` |
| P37 F | §10.5 | 英語優先を記載 | `English text prevails` |
| P37 G | §10.5 | 再符号化と明示 | `re-encoding identified as such` |
| P37 H | §10.5 | 語が不変 | `leaving the words unchanged` |
| P37 I | §10.5 | 管理者が公開する新版 | `Steward publishes` |
| P37 J | §10.5 | 過去の確定文書で未使用の版番号 | `version number` |
| P37 K | §10.5 | 過去の確定文書で未使用の識別子 | `and identifier` |
| P38 A | §6.2 | 商標への言及 | `trademark` |
| P38 B | §6.2 | 商号への言及 | `trade name` |
| P38 C | §6.2 | ロゴへの言及 | `logo` |
| P38 D | §6.2 | 個人名への言及 | `personal name` |
| P38 E | §6.2 | 対象作品を指す | `Work's identity` |
| P38 F | §6.2 | 来歴を述べる | `provenance` |
| P38 G | §6.2 | 制作者を述べる | `makers` |
| P38 H | §6.2 | 真実の記述を確認 | `stating truthfully` |
| P38 I | §6.2 | 標章の権利を許諾扱いにしていない | `grants no right` |
| P38 J | §6.5 | 作品への利用条件を加えていない | `imposes no condition` |
| P38 K | §4.4 | 表示の希望だけで義務としない | `attribution or citation` |
| P39 A | §1.4 | 処理したシステムを識別 | `automated system` |
| P39 B | §1.4 | システムが行使した許可 | `permission an automated system exercises` |
| P39 C | §1.4 | 運用者との対応 | `its operator` |
| P39 D | §1.4 | 発注者のために動いた記録 | `anyone it acts for` |
| P39 E | §1.9 | モデル学習の作業 | `train, fine-tune` |
| P39 F | §1.9 | 調整または蒸留の作業 | `align, distil` |
| P39 G | §1.9 | 採掘の作業 | `text and data mining` |
| P39 H | §3.2 | 元作品の自動生成部分を扱う場面 | `automatically generated part of the Work` |
| P39 I | §3.2 | 生成部分の判別を許諾条件としない | `No permission here depends` |
| P39 J | §8.1 | 権利の存在を保証していない | `ANY RIGHT'S EXISTENCE` |
| P39 K | §6.1 | 他人の権利がないと保証していない | `free of such rights` |
| P40 A | §7.3 | 倒産手続の記録 | `insolvency` |
| P40 B | §7.3 | 解散手続の記録 | `dissolution` |
| P40 C | §7.3 | 類似手続の記録 | `similar proceeding` |
| P40 D | §7.2 | 当該手続の管財人等を識別 | `similar officer` |
| P40 E | §7.4 | 対象素材を受領した | `receiving Covered Material` |
| P40 F | §7.4 | 第2.3条に記述された行為の製品を取得した | `anything made by an act` |
| P40 G | §7.1 | 条件追加または沈黙の記録 | `restrictions, silence` |
| P40 H | §7.1 | 遅延または権利不行使の記録 | `delay or non-enforcement` |
| P40 I | §7.1 | 提供済みの写しを特定 | `copy of the Work made available` |
| P40 J | §7.4 | 依拠する約束と受益者を対応 | `as an intended beneficiary` |
| P40 K | §7.3 | 文書の規定と法の実際の効果を区別 | `Under its terms` |
| P41 A | §5.3 | 対価の不足という主張 | `consideration` |
| P41 B | §5.3 | 方式の不足という主張 | `formality` |
| P41 C | §5.3 | 撤回可能という結論を主張 | `revocable` |
| P41 D | §5.3 | 無効という結論を主張 | `ineffective` |
| P41 E | §5.3 | 主張者が献呈者 | `Dedicator covenants` |
| P41 F | §2.2 | 対象権利の許諾を特定 | `exercise all Covered` |
| P41 G | §2.3 | 特許許諾を特定 | `grants You a licence` |
| P41 H | §2.7 | 他の仕組みへの非依存を確認 | `whether or not another is effective` |
| P41 I | §7.1 | 依拠させる意図を確認 | `intending others to rely` |
| P41 J | §8.1 | 無保証が誓約を狭めないことを確認 | `does not limit Section 5.3` |
| P41 K | §8.1 | 有効性の保証を導いていない | `neither of those Sections warrants` |
| P42 A | §1.1 | 本文の範囲を固定 | `Sections 1 to 10` |
| P42 B | §10.6 | 最初の公表者に管理権限がある場合の証明 | `person who first published` |
| P42 C | §10.6 | 最後の正当な譲受人に管理権限がある場合の証明 | `role's last assignee` |
| P42 D | §10.5 | 翻訳であると明記 | `translation identified` |
| P42 E | §9.3 | 英語が優先するとの表示を確認 | `English text prevails` |
| P42 F | §10.3 | 適用者の自己の権利を確認 | `Anyone holding` |
| P42 G | §10.3 | 適用者が自己の権利を持つ可能性の記録 | `potentially holding` |
| P42 H | §10.3 | 文書の作者の承諾を条件にしない | `without permission` |
| P42 I | §9.3 | 言語から法廷や準拠法を決めていない | `neither governing law nor forum` |
| P42 J | §10.7 | 文書の改変規則を作品に転嫁していない | `terms of the Work` |
| P42 K | §10.1 | 使用する版の名称と版番号を確認 | `name and version` |
| P43 A | §4.3 | 原作品を配布 | `distribute the Work` |
| P43 B | §4.3 | 改変版を配布 | `any adaptation` |
| P43 C | §4.3 | 作品を含む集合物を配布 | `collection containing` |
| P43 D | §4.3 | 別条件と元の条件の衝突を特定 | `terms incompatible` |
| P43 E | §4.3 | 自分が許せる対象を限定 | `what You give` |
| P43 F | §2.4 | 献呈者からの直接許諾を確認 | `directly from the Dedicator` |
| P43 G | §4.3 | 元の給付を狭めない留保を確認 | `without narrowing what the Dedicator gives` |
| P43 H | §4.3 | 第五節で禁止された条件を除外 | `what Section 5 forbids` |
| P43 I | §4.1 | 再配布者が別の部分の献呈者かを確認 | `capacity as a Dedicator` |
| P43 J | §6.1 | 第三者の権利を独立に照合 | `anyone other than the Dedicator` |
| P43 K | §4.4 | 希望の記述を別条件と混同していない | `preferences and expectations` |

## 採用の後に動いた句（当てた版の注）

上の表の字は、元の資料のまま直していない。議題 141 で決まった 1.7 の字（5,251 語・2026-12-25）では、次の句が別の字になる。この資料を使うときは、右の字で読み直す。

| 記号 | 条 | 元の句 | 決まった字 |
| :-- | :-- | :-- | :-- |
| P11 F | §2.5 | `for any such act` | `in respect of any such act` |
| P14 J | §3.1 | `can withdraw` | `has the power to withdraw` |
| P26 D | §5.6 | `copy of part of the Work` | `A copy of any part of the Work` |
| P28 D | §2.4 | `application of this Dedication` | `from when the Dedicator applies this Dedication` |
| P29 G | §4.2 | `act permitted here` | `An act this Dedication permits may accept the offer` |
| P36 G | §9.2 | `only as necessary` | `as little as necessary` |
| P38 E | §6.2 | `Work's identity` | `what the Work is` |
| P38 F | §6.2 | `provenance` | `where it came from` |
| P38 G | §6.2 | `makers` | `who made it` |
| P39 H | §3.2 | `automatically generated part of the Work` | `any part of the Work generated by an automated system` |
| P40 G | §7.1 | `restrictions, silence` | `no further term or restriction, silence` |
| P41 I | §7.1 | `intending others to rely` | `intends others to rely on it` |
| P43 G | §4.3 | `without narrowing what the Dedicator gives` | `do not narrow what the Dedicator gives` |

## 使う前に読む注（5 人の読みの「直し」）

元の字は直していない。使うときは、右の行のとおりに読む。全部の読みは [READINGS.md](READINGS.md)。

| 記号 | 注 |
| :-- | :-- |
| P19 | 式が 3 つの権利と 3 つの行為を必ず求めるので、条より狭く読める。1.5 は *all other rights of a personal character* を含み、2.6 の同意は *every act or omission* に及ぶ。例に無い行為が同意の外だとは読まない（機械層） |
| P20 | 2.5(a) の例外と、団体・素材・権利を示す約束は別の文で、示さなくても例外は消えない。式の `&` は「説明が足りる」の式（機械層） |
| P22 G | 「資金を出したとの表示」は *sponsored* より狭い。「後援したとの表示」が合う（機械層） |
| P35 | J と K（起草者に不利に読む規則などの排除）は、H と I（受け手に広く読む規則）と別の規則で、受け手に働く向きが違う（統合） |
