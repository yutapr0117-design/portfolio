# FV17 の部品 —— 論点 150 と場面 111（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-25）／元の zip の sha256: `518366fc9fa942b9…`。** `FV17-0001`〜`1998` の 1,998 組は、1 つの場面の論点 3 つに事実を 1 つずつ置き、そのうち 1 つの事実だけを替えた比較である。残る 2 組（1999 = 検査の道具・2000 = ED17 の 25 問の対照表）は `fv17-parts.json` に元の字のまま在る。未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。

句と行は、採用の前の 1.7 の草案（`02490932e4`）の字。「→」の右は、その事実のときに残すべき読み。

## 論点（条の順）

| 番号 | 条 | 論点 | 問い | 事実 → 残すべき読み | 句 | 1.6 の一覧の項 |
| --: | :-- | :-- | :-- | :-- | :-- | :-- |
| 141 | §1.2 | 配布物からの独立 | Which permissions travel with the extracted component? | 分離可能な一ファイルを抽出 → 分離部分の定義を確認<br>部品を単独パッケージとして再配布 → 元製品への同梱を前提としない<br>ライセンス本文だけを切り出す → 作品の定義から文書の規定へ切り替える | `each separable part` | None |
| 42 | §1.3 | 権利の存在と適用 | Does the absence of a right also settle the status of the person who applied the text? | 本人の権利が現に存在 → 権利の種類と範囲を確定<br>保護の有無が後で決まる → 適用者の地位を直ちに否定しない<br>権利の不存在が後で判明 → 存在しない権利を創設しない | `each person who applies` | 1.5-1 |
| 84 | §1.3 | 通常配布の授権 | Was this specific release within the agent's authority? | 経営者が当該配布を承認 → 通常の公開でも授権経路を確認<br>一般的なOSS方針だけが存在 → 今回の授権は事実確認へ<br>配布権限のない部外者が公開 → 会社の適用と断定しない | `with that person's authority` | 1.6-15 |
| 72 | §1.4 | 自動処理の関係者 | Who operates the system and for whom does it act? | 自社が自社のため運用 → 運用者と本人が重なる<br>業者が顧客を代理して運用 → 運用者と顧客の両方を追う<br>無関係な観察者が閲覧 → 閲覧だけでは運用や代理を示さない | `its operator and anyone on whose behalf it acts` | 1.5-35 |
| 98 | §1.4 | 許諾を行使する主体 | Does status as You depend on already exercising a permission? | 行使前の個人 → Youに既に含まれる<br>作動中の自動システム → システムを定義に含める<br>未稼働の自動システム → 行使済みという前提を加えない | `whether or not exercising a permission` | 1.6-31 |
| 43 | §1.5 | 人格権を持つとされる者 | Is the claimant a performer, author or merely an owner of a copy? | 作品の著者 → 著作者を明示した定義を参照<br>作品の実演家 → 実演家の人格権も定義に含む<br>録音の購入者にすぎない → 購入だけで人格権者とはしない | `authors or performers` | 1.5-2 |
| 16 | §1.7 | 合併後の請求項の帰属 | Which entity still owns or controls the claim after the merger? | 元の献呈者が存続し取得 → 後取得分も定義候補<br>別の存続会社のみが従前から所有 → 元の献呈者の後取得ではない<br>元の献呈者が適用後に所有し後に譲渡 → 所有終了後も定義に残る経路あり | `or controls, when the Dedicator applies this Dedication or at any later time` | 1.5-3 |
| 23 | §1.7 | 支配の推移 | At what point was control gained, lost or regained? | 適用時だけ支配あり → 後の喪失から過去の許諾取消しを導かない<br>喪失後に支配を回復 → 再支配の期間も対象候補<br>適用前に失い以後回復なし → 以前の支配だけでは時期を満たさない | `at the time in question` | 1.6-55 |
| 78 | §1.7 | 非特許権についての約束の権限 | Can this party make the covenant without a breach or payment? | 義務違反も他者への支払もなく約束可能 → 支配の定義を検討<br>他者への支払が必須 → 支払の制約を見落とさない<br>株主だが約束する権限なし → 議決権だけで支配を認定しない | `otherwise to make as to it the covenant in Section 2.5` | 1.6-7 |
| 44 | §1.8 | 自動処理後の成果 | Is the object being classified the product of processing or a copy contained in it? | コンパイルした複製 → 複製自体をResultから除く<br>処理で作った埋め込み → 出力データとしてResultを検討<br>出力に含まれる原作の複製 → 出力全体と収録された複製を区別 | `including object code compiled from it` | 1.5-4 |
| 147 | §1.9 | 機械処理の用途 | Which processing activity does the text identify? | 検索用の索引作成 → 索引作成の経路を確認<br>モデル評価の入力 → 評価の明示と特許の個別要件を分ける<br>学習出力を配布 → 結果の配布も計算利用に含める | `indexing, retrieval, analysis` | None |
| 7 | §1.11 | 投稿通知の届け先 | Was the notice shown to the person submitting the material? | 投稿者本人の画面に事前表示 → 本人への提示あり<br>送信サーバーだけに返す → 人への提示を欠く<br>別の管理者だけに表示 → 本人に示したとまではいえない | `to the person submitting it before it is submitted` | 1.6-59 |
| 21 | §1.11 | 表示の時期 | Which submission occurred after the notice was actually displayed? | 初回送信より前に表示 → 初回の時間条件を満たし得る<br>送信直後に初表示 → 最初の送信には遅い<br>初回後に表示し再送 → 再送について別個に判定 | `shown, where the material is submitted` | 1.6-68 |
| 31 | §1.11 | 投稿先の表示内容 | Does the venue describe incoming material separately from its existing release? | 既存の配布物の版名だけ → 投稿物についての説明を欠く<br>収録目的の投稿への適用を明記 → 投稿への適用を説明済み<br>受領後に検討するとだけ記載 → 投稿時の適用を示していない | `material submitted for inclusion is dedicated` | 1.6-13 |
| 32 | §1.11 | 特許に関する掲示 | Does the submission notice expressly include the patent licence? | 寄与に特許許諾も含むと明示 → 特許を含む旨の表示あり<br>特許には一切触れない → 版名だけでは特許の明示を補えない<br>特許は別途交渉と記載 → 寄与に含めるという表示と矛盾 | `and that this includes its patent licence` | 1.6-39 |
| 57 | §1.11 | 投稿を扱う別条件 | Are other terms substituted for ACD or does the venue only ask for provenance? | 由来の説明だけを求める → §5.4(d)だけで別条件とはしない<br>寄与は別ライセンスのみと明示 → 置換による除外を照合<br>別条件を課していない → 別条件の除外は働かない | `under other terms instead` | 1.5-20 |
| 125 | §1.11 | 非寄与の印の権限 | Was authority to mark an exclusion given separately from permission to upload? | 本人が本人のために表示 → 本人の除外を照合<br>代理人が明示授権により表示 → 授権した人の分を調べる<br>送信の権限しかない代理人 → 除外を決める権限を推定しない | `with whose authority that person marks it` | 1.6-77 |
| 129 | §1.11 | 議論専用の意思表示 | When and in what record was the discussion-only mark made? | 送信時に素材内へ明記 → 同時の印を確認<br>送信時に同伴する公開記録へ明記 → 記録による表示の経路を確認<br>送信後に私信で初めて表明 → 送信時の印を欠く | `marked, when it is sent` | 1.6-86 |
| 8 | §1.12 | 素材ごとの時間軸 | Which application date belongs to this particular material? | 公開済み旧ファイルに4月適用 → 旧ファイルは4月を基準<br>6月の追加分に同月初適用 → 追加分の基準は6月<br>先行版と追加分の適用日が不明 → 最初の公開日で代用しない | `the time the Dedicator applied it to that material` | 1.6-65 |
| 9 | §1.12 | 適用を検討する主体 | Does the applicant hold or potentially hold rights of its own? | 自分の権利を持つ個人 → 個人として資格を検討<br>自社の権利を持つ法人 → anyoneから法人を除かない<br>他人の権利しかなく代理権もない団体 → 資格の根拠として法人という事実だけでは不足 | `"anyone", "everyone", "someone", and "whoever"` | 1.6-88 |
| 35 | §1.12 | 工業所有権の種類 | How does the definition treat a right with no numbered claims? | 請求項番号のない登録意匠 → 保護される意匠を請求項と読む<br>実用新案 → 特許の定義経由で調べる<br>商標登録だけ → 登録された事実だけで特許扱いしない | `the design that a registered design protects is its claim` | 1.6-84 |
| 111 | §1.12 | 対象となる利用 | Which expressly named act is being treated as a use? | 有償販売 → 販売の明示を維持<br>翻訳して頒布 → 翻訳と頒布を別々に列挙確認<br>第三者へ製造を委託 → 特許の製造委託の文言と侵害の関係を確認 | `includes every act that Section 2.2 or 2.3 names` | 1.6-48 |
| 22 | §2.1 | 他の権利者の範囲 | Does the person hold a share or merely use the right under a licence? | 他の共有者全員が持分に適用 → 共有者側の解除条件を確認<br>未適用で拘束もない共有者が残る → 持分移転のおそれがあれば延期候補<br>持分のない被許諾者だけが未参加 → 草案のholderを持分のある人に限定できるか保留 | `every other holder of that right` | 1.6-79 |
| 63 | §2.1 | 報酬を請求する権利の根拠 | Does the monetary entitlement arise under a Covered Right? | 対象権利に由来する法定報酬 → 対象権利との結び付きを確認<br>対象権利から独立した賦課金 → 利用を契機とするだけでは不足<br>別契約の保守対価 → サービス料に対象権利の放棄を直結させない | `under the Covered Rights to compensation` | 1.5-26 |
| 77 | §2.1 | 対象報酬の発生時 | Did the entitlement arise before or after application? | 適用前に既に発生 → 先行発生分も検討<br>適用後に新規発生 → 後発分も時期の範囲内<br>発生日が争われている → 適用前という理由だけの排除を避ける | `whether it arose before or after` | 1.6-6 |
| 107 | §2.1 | 放棄時の持分の行方 | To whom would the share pass if it were surrendered? | 他の共同所有者へ移る → 他の共有者の参加を確認<br>他の者へ移らず消滅 → 持分の移転を理由に延期しない<br>移転先が共同所有者か不明 → holderとco-ownerの差を明示する | `if surrender would pass that share to another holder` | 1.6-42 |
| 69 | §2.2 | データの利用方法 | Does the asserted right cover extraction, re-use or both? | 収録内容を一括抽出 → 抽出の明示を確認<br>毎日部分抽出を反復 → 頻度の上限を補わない<br>抽出結果を再利用 → 再利用の明示を残す | `extract, re-utilise` | 1.5-32 |
| 132 | §2.2 | 上流の許可範囲 | How much can the licensee pass on without breaching its upstream terms? | 無償で義務に反せず再許諾可能 → その範囲で§2.2を照合<br>再許諾に他人への支払が必須 → 支払条件で付与範囲が限られる<br>後日制約が解除 → 後の時点で許諾できる範囲も調べる | `without breaching an obligation to, or incurring a payment to, another person` | 1.6-96 |
| 135 | §2.2 | 改変のためのソース提供 | Where can a programmer obtain the source form they would normally edit? | 編集に使う原本を同梱 → 配布物側の入手性を確認<br>公開の取得先を別に案内 → 実際に変更用原本へ到達できるか確認<br>生成済みバイナリだけで取得先なし → 許諾の存在だけでOSD第2項の充足を報告しない | `source, object or any other form` | None |
| 137 | §2.2 | 改変したソースの渡し方 | Can a distributor ship modified source files as well as the resulting binaries? | 変更済みソースを丸ごと公開 → 変更ファイルそのものの頒布を確認<br>差分だけを公開 → 選べる方法を唯一の必須方式としない<br>変更済みソースからビルドして頒布 → 改変とオブジェクト形式の双方を確認 | `adapt, modify, translate` | None |
| 2 | §2.3 | 特徴の由来 | What links the feature to the content beyond the fact that processing took place? | 作品が当該特徴を教える → 教示の経路を残す<br>評価の開始点に使っただけ → 学習・抽出の根拠が足りない<br>内容から特徴を抽出 → 抽出と侵害する特徴との結び付きを照合 | `or was the starting point` | 1.6-71 |
| 12 | §2.3 | 許諾に要する支払 | Could the Dedicator license without paying someone else at the relevant time? | 当初から無償で許諾でき他の制約なし → 適用時の支配を検討<br>他人への支払が常時必要 → 所有だけでは支配を満たさない<br>後日支払条項が終了し制約も消滅 → 終了後の支配も調べる | `controls when this Dedication is applied or at any later time` | 1.6-20 |
| 17 | §2.3 | 学習資料と追加特徴 | Can learning from the Work be distinguished from learning solely from other sources? | 作品と他資料から共同で学習 → 他資料との併用は排除理由にならない<br>他資料だけに由来 → 作品との関連付けが不足<br>手作業で無関係の要素を追加 → 学習経路に入れず(a)を別に調べる | `by processing it alone or with other material` | 1.5-6 |
| 33 | §2.3 | 対象行為と侵害の関係 | Which act would infringe and through which connection to the Work? | 作品内の技術だけで侵害 → 作品についての(a)を照合<br>出力中の教示された特徴で侵害 → 結果側の(b)を検討<br>行為による侵害がない → 許諾の侵害要件が立たない | `the infringement is caused by subject matter in the Work` | 1.6-78 |
| 34 | §2.3 | 一般の組合せ先 | What makes the combination partner fall within the general rule? | 説明書に利用先を記載 → 文書化の経路を確認<br>文書はないが合理的に利用を予想 → 合理的予想の枝を残す<br>設計も記述も合理的予想もない → 一般の組合せ条件が不足 | `designed, documented, or reasonably expected to be used` | 1.6-63 |
| 37 | §2.3 | 提出物の収録状況 | Which target snapshot applies if the contribution was never included? | 守秘義務なしで提出し不採用が確定 → 寄与経由だけなら提出時を参照<br>後日初めて収録 → 初回収録時を参照<br>採否が未決定 → 永久に未収録と決めつけない | `if that Contribution was never included in it, when that Contribution was submitted` | 1.6-1 |
| 38 | §2.3 | 投稿経路だけの組合せ | Which material was this specific contribution submitted for? | 提出先本体と組合せ → 提出先の基準時を確定する<br>別の推奨プラットフォームと組合せ → 推奨だけで特則の相手を増やさない<br>投稿者の対象作品だけを使用 → 組合せ先の限定とは別に単独経路を読む | `the only material in paragraph (a)` | 1.6-92 |
| 39 | §2.3 | 献呈者自身の適用経路 | How did this particular Dedicator apply the text? | 寄与経由だけ → 提出先に限定する特則を確認<br>自身の通知でも適用 → 寄与限定の前提が崩れる<br>通知適用後に第三者が再投稿 → 先の本人の通常経路を維持 | `only as Section 10.4 states` | 1.6-93 |
| 40 | §2.3 | 同じ人の寄与の収録日 | When was each contribution first included in the target? | 最初の修正は2月に収録 → 最初の分は2月に固定<br>次の修正は4月に初収録 → 後の分は4月に固定<br>最初の修正を5月に再収録 → 再収録で初回日を更新しない | `when that Contribution was first included in it` | 1.6-94 |
| 41 | §2.3 | 相手素材の追加時点 | Was the intervening material part of the relevant target at that time? | 最初の寄与の初回収録時に存在 → 当時の提出先に含めて調べる<br>第三者が収録後に追加 → 以前の提出先へ遡及させない<br>同じ人自身の別の寄与 → 自身の作品部分同士の経路も確認 | `subject matter in each of the Dedicator's Contributions` | 1.6-95 |
| 46 | §2.4 | 複製の供給経路 | Who gives the recipient its licence when the intermediary changes? | 献呈者から取得 → 直接許諾の起点を確認<br>無関係なミラーから取得 → 供給者の交代だけで直接経路は消えない<br>販売業者が別条件も提示 → 販売業者の与える分と直接の許諾を区別 | `directly from the Dedicator` | 1.5-7 |
| 82 | §2.4 | 受領者の最初の行動 | How far apart are application and first receipt by this person? | 適用と同日に初取得 → 適用時と受領時が同日<br>適用から1年後に初取得 → 受領日へ開始時をずらさない<br>まだ複製未取得 → 取得を必須としない文と法上の承諾を分ける | `even without prior receipt or action by that person` | 1.6-12 |
| 90 | §2.4 | 権利期間の変化 | Which right's term, extension or revival is being measured? | 保護期間の延長 → 延長期間まで検討<br>権利が復活 → 復活の文言を落とさない<br>権利が満了し復活なし → 期間満了と許諾の撤回を分ける | `including any extension, restoration or revival` | 1.6-22 |
| 102 | §2.4 | 未利用の期間 | Is the supposed lapse attributable solely to non-use? | 一度も使用していない → 未行使だけで失効しない<br>長期休止後に再開 → 休止期間を自動失効条件としない<br>権利期間そのものが終了 → 未行使と満了を区別 | `None of these licences lapses because it is not exercised` | 1.6-35 |
| 3 | §2.5 | 他人の特許行使の援助 | Was helping the patent owner required on the terms in force at application? | 適用前の契約が当時から援助を要求 → 非所有で行使資格があれば例外候補<br>適用後に援助条項を追加 → 後付けの義務は例外外<br>契約は援助を許容するだけ → 義務付けを欠く | `as that contract stood when the Dedicator applied this Dedication` | 1.6-41 |
| 13 | §2.5 | 会社による人格権行使への関与 | Who actually assisted or authorised the assertion of Moral Rights? | 従業員の請求を援助 → 他人への援助も検討<br>第三者が独立に提訴 → 会社自身の行為と推定しない<br>会社が従業員の行使を授権 → 授権も不行使約束の動詞に含む | `any Moral Rights in the Work` | 1.5-8 |
| 14 | §2.5 | 旧契約が求める行為 | Does the contract require assistance with another owner's patent or something else? | 他者所有特許の行使を援助 → §2.5(b)の各条件を調べる<br>人格的利益の主張を援助 → 特許の例外を(d)に移さない<br>自ら特許訴訟を提起 → 他者への援助とは区別 | `as required by a contract that the Dedicator made` | 1.6-54 |
| 25 | §2.5 | 先行委託の継続 | Did the member consent to the change in the society's terms? | 適用時の契約のまま継続 → 撤回等を求めない例外候補<br>本人の同意なく条件変更 → 一方的変更も例外候補<br>本人が新条件に合意 → 先行条件の例外が続くと即断しない | `as later changed without the Dedicator's agreement` | 1.6-61 |
| 26 | §2.5 | 報酬の流れ | Who seeks money from the recipient and who receives a later distribution? | 本人が利用者に直接徴収 → 可能な範囲の直接徴収放棄を照合<br>団体が利用者に請求 → 本人の放棄だけで団体の請求を否定しない<br>団体が本人へ分配 → 直接徴収と分配の受領は別 | `collect royalties directly from You` | 1.6-69 |
| 27 | §2.5 | 委託素材の表示時期 | Did disclosure accompany the material at the relevant event? | 対象素材への適用時に表示 → 適用時の表示を確認<br>別の委託素材を追加した際に表示 → 収録の時点を照合<br>問合せが来てから初めて告知 → 同伴表示の時点を満たすか要再検討 | `when it applies this Dedication to, or includes in the Work, that material` | 1.6-75 |
| 28 | §2.5 | 委託情報の対応 | Can a reader match each organisation to the material and rights it manages? | 団体と素材と権利の対応表あり → 三要素を特定する手掛かりあり<br>複数の団体名だけを列記 → どの素材の権利か特定できない<br>素材と権利だけを表示 → 委託先の識別を欠く | `the organisation, the material, and the rights` | 1.6-83 |
| 36 | §2.5 | 請求項に対する地位 | Is this party able to enforce a claim it cannot license? | 所有せず行使権限だけを持つ → 不行使約束の追加経路を確認<br>所有するが許諾権限はない → 所有と許諾の支配を分ける<br>所有も支配も行使権限もない → 別の定義経路がなければ対象に入れない | `and that such an act would infringe as Section 2.3 states` | 1.6-56 |
| 47 | §2.5 | 残余請求の理由 | What makes the use wrongful according to the claim? | 許可された利用自体を不法と主張 → 利用理由の枝を確認<br>作品に含まれる内容を理由に請求 → 内容理由の枝を確認<br>無関係の外部資料の権利だけが争点 → 作品が道具であるだけでは不足 | `by reason of its being such a use or of what the Work contains` | 1.5-9 |
| 56 | §2.5 | 請求を持ち出す者 | Which person would be bound by the promise relied upon? | 献呈者本人 → 本人の約束の対象を確認<br>後の譲受人 → §7.2の拘束条件を確認<br>無関係な権利者 → 本人の約束で第三者の権利を消さない | `any Covered Right for any use of the Work or any Result` | 1.5-19 |
| 89 | §2.5 | 製品取得の経路 | Is the protection asserted in respect of the very thing obtained? | 製造者から直接取得 → 取得物に関する保護を検討<br>中古市場で取得 → 間接取得も対象候補<br>別の製品を独自製造 → 取得した物だけの保護を流用しない | `in respect of that thing` | 1.6-21 |
| 24 | §2.6 | 放棄される人格権の帰属 | Whose Moral Rights could this particular Dedicator waive? | 本人だけが保有 → 本人の権利として検討<br>共同著作者の一人だけが適用 → 他の著作者分の放棄を導かない<br>制作会社が実演家分の放棄まで表明 → 制作会社自身の権利を特定する | `The Dedicator waives all the Dedicator's Moral Rights in the Work` | 1.6-3 |
| 73 | §2.6 | 人格権に関わる受領物 | Does receipt of a Result alone bring this person within the consent language? | 翻訳物だけを取得 → 派生物経由の同意範囲を確認<br>出力だけを取得 → Covered MaterialのResultを忘れない<br>取得経路が不明 → 受領経路とYou本人の経路を分ける | `anyone who receives Covered Material from anyone` | 1.5-36 |
| 79 | §2.6 | 人格権に関わる行為 | Does the consent address this omission or unforeseen act? | 死後に氏名を省略 → 死亡後の不作為も文言上検討<br>生前に作品を翻訳 → 翻訳の例示を確認<br>予見しなかった方法で改変 → 予見可能性を必須条件にしない | `even after the Dedicator's death` | 1.6-8 |
| 109 | §2.6 | 既存の別作品の利用 | Is the other material used as contained in the Work or independently? | 組み込まれた引用部分のみ → 収録された限度で照合<br>別作品全体を単独で使用 → 部分収録を理由に同意を広げない<br>非収録の章だけ使用 → 収録部分の留保を適用しない | `except as to any part of it as contained in the Work` | 1.6-45 |
| 96 | §3.1 | 採掘に関する留保 | Does the later reservation identify the particular Work? | 献呈者が作品を個別に指定 → 特定する留保をしない約束を検討<br>目録全体について一般的な留保 → 特定の有無と撤回可能性を分ける<br>第三者が独自に信号を付与 → 本人の違反と他人の信号を分ける | `covenants to make none that identifies the Work` | 1.6-28 |
| 150 | §3.1 | 機械可読の留保信号 | Whose signal is being interpreted and whose rights could it affect? | 本人作成のメタデータ → 本文の撤回文と整合を検証<br>第三者がヘッダーを追加 → 第三者の権利を当然には消さない<br>機械的な指定がない → 信号の欠如を独立の権原にしない | `protocol element` | None |
| 66 | §3.2 | 生成工程 | What part was generated and what does the text say about having to identify it? | 自動生成後に人が編集 → 人の編集だけで生成部分を除かない<br>全て手作業 → §3.2の反対解釈で保証を作らない<br>自動生成の範囲が不明 → 生成部分の特定を利用条件にしない | `any part of the Work generated by an automated system` | 1.5-29 |
| 71 | §4.1 | 受領者の行動 | Is any claimed loss of permission based only on litigation or inaction? | 献呈者を提訴 → 訴訟を理由に許諾を終了させない<br>別の事業者を提訴 → 訴訟相手だけで終了条件を作らない<br>権利行使を見合わせた → 不作為を理由とする自動終了を導かない | `including litigation by You against anyone` | 1.5-34 |
| 11 | §4.2 | 法が承諾を求める対象 | For which legal act does the law require acceptance? | 利用許諾のみ → その許諾について申込みを検討<br>同意や放棄も対象 → それらも申込みの列挙に入る<br>どの行為にも承諾不要 → 条文から新しい同意手続を作らない | `any licence, consent, waiver or covenant` | 1.6-52 |
| 116 | §4.2 | 申込みの後の出来事 | Which event intervened before the offer was accepted? | 献呈者が死亡 → 死亡後にも存続する文を確認<br>法人が解散 → 解散の明示を維持<br>対象権利を譲渡 → 申込みの存続と相手への拘束を分ける | `It survives the Dedicator's death or dissolution` | 1.6-58 |
| 126 | §4.2 | 承諾を検討する時期 | For which underlying right is the acceptance window still open? | 対象権利が存続中 → 権利期間内の申込みを確認<br>一方の権利だけ期間満了 → 他方の期間を別計算<br>対象権利の期間が不明 → 全てを最短の期間に丸めない | `can be accepted for the full term of each right` | 1.6-80 |
| 138 | §4.2 | 利用者に課す資格 | Does the summary introduce a qualification based on identity or group membership? | 個人にだけ認めると要約 → 法人を除く読みを退ける<br>特定団体の会員だけと要約 → 団体による制限を作らない<br>利用者の種類を限定しない → 主体の別で権限が変わらないことを確認 | `identity of any person` | None |
| 139 | §4.2 | 利用分野についての説明 | Can the software be used in a business as well as in research? | 研究用に限定と記載 → 研究限定の誤記を指摘<br>業務利用も含むと記載 → 業務を除く条項がないかを照合<br>非営利活動だけと記載 → 営利利用の排除を加えない | `field of endeavour` | None |
| 140 | §4.2 | 受領者の追加手続 | Is another agreement being treated as a prerequisite for receiving the rights? | 受取後の署名を要求 → 受領者の署名を一律条件にしない<br>配布元への通知を要求 → 通知不要の文を確認<br>手続を一切要求しない → 法が別途承諾を求める場合を注記 | `inform anyone of anything` | None |
| 143 | §4.2 | 利用技術についての案内 | Would the permission survive a change of technology or delivery channel? | 特定の端末が必須と記載 → 技術を利用条件に追加しない<br>コマンド操作だけで取得 → 特定画面の操作を許諾条件にしない<br>新方式の媒体で供給 → 未登場の手段を除外しない | `group, or technology` | None |
| 148 | §4.2 | 競合する返事 | Did proposing different terms end the standing offer? | 条件変更を提案 → 異条件提案だけで申込みは終了しない<br>許諾行為を実行 → 承諾となり得る行為を確認<br>一切返答がない → 沈黙だけで承諾を認定しない | `A response that proposes different terms` | None |
| 136 | §4.3 | 改変した成果の頒布条件 | Can the modified work be distributed on the original terms? | 元と同じACDで提供 → 同じ条件での提供経路を残す<br>追加部分に別の条件 → 自分が与える分と既存分を分ける<br>既存の許諾も置換すると表示 → 先行付与の縮小を退ける | `any terms You choose` | None |
| 142 | §4.3 | 併配する別ソフト | What terms, if any, are imposed on independently distributed software? | 独自条件の別アプリを同梱 → 別アプリの条件をACDで一律指定しない<br>別ライセンスのツールを同じ媒体に収録 → 媒体の共通性と権利の一体性を分ける<br>一つの改変物へ統合 → 単なる併配と区別し他の許諾も確認 | `collection containing it` | None |
| 48 | §4.4 | 引用を求める伝え方 | Can the request for credit be distinguished from an independently imposed term? | 謝辞を推奨 → 希望から義務を作らない<br>強い言葉で出典を要求 → 文体だけで許諾を条件化しない<br>別契約として署名を要求 → 希望と区別し§5.1も検討 | `including for attribution or citation` | 1.5-10 |
| 61 | §5.1 | 出力に課す義務の根拠 | What triggers the obligation imposed on the Result? | Resultだから再利用を禁止 → 結果物であることを理由とする制限を調べる<br>別の有償保守への支払 → 保守の対価と利用許可を分ける<br>出力中の他人の権利だけが根拠 → 献呈者の義務賦課と切り分ける | `by reason of its being a Result` | 1.5-24 |
| 49 | §5.2 | 対象となる複製 | Had the relevant copy actually been made available? | 外部に提供した複製 → 提供済みという限定を満たす<br>保管庫内の未提供の複製 → 提供済みの文言を広げない<br>提供の有無が争われる複製 → 提供の証拠を先に求める | `use of a copy of the Work that has been made available` | 1.5-11 |
| 100 | §5.2 | 識別情報への変更 | Does a change to identifying information introduce a false representation? | 番号を削除 → 番号も対象情報に含むかを確認<br>表記を正しく修正 → 虚偽表示の除外に直結させない<br>献呈者の推薦を虚偽に追加 → 変更の許可から除く例を検討 | `other than an alteration that makes a false representation` | 1.6-33 |
| 51 | §5.4 | 氏名に基づく請求 | Is the name being used to indicate origin? | 商品の出所を示す名として主張 → 出所表示の例外を点検<br>人格的利益を理由に主張 → 単なる名称の例外として処理しない<br>名を含むが出所を示さない表示 → 名前があるだけで例外を満たさない | `a name used as an indication of origin` | 1.5-13 |
| 76 | §5.4 | 禁止した表示の種類 | Does the prohibited representation fit the specific description in the text? | 献呈者による虚偽の推薦 → §6.3の表示への例外を確認<br>無関係な製品寸法の誤記 → §6.3の虚偽と一括しない<br>実際の出所を正しく記載 → 虚偽表示の前提を欠く | `or an obligation not to make a false representation that Section 6.3 describes` | 1.6-5 |
| 106 | §5.4 | 提出者への個別要請 | Is the submission term about the contribution or about downstream use? | 寄与の由来を申告 → 利用を縛らなければ寄与条件の例外候補<br>受領した作品の販売を禁止 → 利用制限を寄与条件で救わない<br>結果の利用ごとに報告を義務付け → Resultに関する義務を見落とさない | `asked of the person submitting a Contribution` | 1.6-40 |
| 117 | §5.4 | フォークに残る表示 | Does this claim rest solely on keeping the original notice? | 受領時の通知だけを保持 → 保持だけに基づく請求の除外を確認<br>虚偽の推薦を新たに付記 → 単なる保持の扱いを広げない<br>作者表示を省略しただけ → 省略だけの例外を確認 | `retaining a notice that came with the Work` | 1.6-62 |
| 120 | §5.4 | 名称の使用目的 | Does the reference identify origin truthfully or claim an endorsement? | 出所を真実に即して記載 → 指示的使用を確認<br>自社ブランドの標章に採用 → 指示的使用だけでは処理できない<br>虚偽の公式提携を標榜 → 虚偽の関係表示を確認 | `on nominative reference that Section 6.2 describes` | 1.6-70 |
| 134 | §5.4 | 頒布対価 | What does the agreed price purchase? | 記録媒体の複製代を合意 → 複製の対価として§5.4(c)を確認<br>保守サービス料を合意 → 役務の対価と許可を区別<br>献呈者が再配布ごとに許諾料を要求 → 利用許可への支払を例外としない | `for a copy that the Dedicator provides` | None |
| 5 | §5.5 | 複製提供サービスの規約 | Does the service term limit only the rate of obtaining the copy? | 毎分の取得数だけを制限 → 速度だけの例外を検討<br>取得後の配布を禁止 → 取得速度の範囲外<br>毎分上限と再利用禁止を併記 → 後者まで例外に含めない | `except a term limiting only the rate of obtaining it` | 1.6-85 |
| 10 | §5.5 | 自動取得への条件 | Would the service still reject a client that observes the stated rate? | 手動取得に限定 → 手段制限は速度だけの例外外<br>方式を問わず毎秒1件 → 頻度だけなら例外候補<br>アカウント作成を必須化 → 認証を速度制限と同一視しない | `only the rate of obtaining it` | 1.6-90 |
| 80 | §5.6 | 自社製品に含む部分 | What remains a copy of the Work within the larger product? | 原作品の全体を収録 → 製品と作品の範囲を区別<br>分離可能な一部だけを収録 → 部分複製も作品として追う<br>無関係な独自部分のみ → 作品の収録を理由に独自部分へ広げない | `the terms or measures it names` | 1.6-9 |
| 122 | §5.6 | データベース中の抽出範囲 | Is the requested extraction confined to the Work? | 作品部分だけを取得 → 対象作品の抽出を守る約束を検討<br>独自部分まで一括取得 → 独自部分の根拠を別途確認<br>無関係な独自部分だけを抽出 → 作品のための約束を流用しない | `against extraction or re-utilisation of what is the Work` | 1.6-73 |
| 124 | §5.6 | 大きな編集物の権利 | Which right in the enclosing material is actually at issue? | 収録した作品に関する権利 → 作品部分の経路を残す<br>周辺の独自素材だけの権利 → 周辺素材への許諾を自動で作らない<br>収録作品に結び付く特許 → 特許許諾の要件を別に照合 | `other than a right in the Work, a Covered Right, a Patent Claim` | 1.6-76 |
| 128 | §5.6 | 他の素材の請求 | Is the residual claim still covered after applying the exclusions? | 実際に§2.5(d)が届く請求 → 参照先に含めて検討<br>§5.5(a)で除外済み → 参照だけで再度含めない<br>根拠となる素材が不明 → どの部分への権利か特定する | `a claim that Section 2.5(d) reaches` | 1.6-82 |
| 130 | §5.6 | 複製を扱う目的 | Which part of the intended use concerns the Work itself? | 作品部分について許諾された利用 → 許諾された目的と対象部分を確認<br>周辺の独自素材だけを利用 → その目的まで保護を広げない<br>作品と外側の両方を利用 → 対象となる範囲を分けて検討 | `in order to exercise, as to what is the Work` | 1.6-87 |
| 4 | §6.1 | 供給をした人と物 | Whose supply could support a licence independently implied by law? | 献呈者がソフトを単体交付 → 作品自体の供給を含む<br>献呈者が搭載品を交付 → 他の物の供給も留保<br>独立の第三者のみが交付 → 献呈者自身の供給とはいえない | `the Dedicator's own supply of the Work or anything else` | 1.6-43 |
| 6 | §6.1 | 黙示許諾の根拠 | Is the asserted implication drawn from the text or from another legal basis? | 本文だけから追加の特許許諾を推論 → 明文を超える推論を排除<br>供給から法が導く特許許諾を主張 → 供給の留保を別に検討<br>非特許の黙示許諾を主張 → 特許限定の冒頭文で一律に退けない | `no patent licence by implication` | 1.5-15 |
| 19 | §6.1 | 供給に基づく法の扱い | What licence, if any, does the law infer from the supply? | 適用法が供給から許諾を導くと仮定 → その独立の許諾を排除しない<br>適用法が許諾を導かないと仮定 → 留保だけでは許諾を生まない<br>適用法が未確定 → 法的成否を未決として残す | `excludes no licence that the law implies` | 1.6-66 |
| 20 | §6.1 | 独立に主張する根拠 | Would the recipient still have an independent defence without an express grant? | 権利の消尽 → 消尽の成否を別途確認<br>制定法上の例外 → この条文で法定例外を排除しない<br>第三者との個別契約 → 法定の例外と同一視しない | `or the exhaustion of a right` | 1.6-10 |
| 70 | §6.2 | 制作者と献呈者 | Are the maker and the later Dedicator the same person? | 同一人物が制作・適用 → 制作者の記述と献呈者の一致を確認<br>譲受会社が適用 → 作者の記述と現権利者を分ける<br>複数人が制作し一人だけ適用 → 制作者全員の適用を推定しない | `where it came from, and who made it` | 1.5-33 |
| 52 | §6.3 | 作者欄の内容 | Does the statement positively misidentify an author or merely omit a name? | 作者名を単に省略 → 省略だけでは虚偽表示ではない<br>無関係な作品の作者と虚偽記載 → 虚偽の著作表示として照合<br>既存の作者通知をそのまま保持 → 通知の保持を虚偽表示にしない | `Neither omitting attribution alone` | 1.5-14 |
| 75 | §6.4 | 他人の肖像利用の根拠 | Is authority for the likeness asserted solely in the capacity of Dedicator? | 献呈者の立場だけ → 本人以外の許可を代替しない<br>本人から別途代理権を得た → 別授権の範囲を確認<br>本人が独自に承諾 → 外部の承諾とACDの付与を区別 | `in the Dedicator's capacity as a Dedicator` | 1.6-4 |
| 81 | §6.5 | 他条から主張する権利 | Which permission is actually given in words elsewhere? | §2.2に明示された改変 → 明示許諾を維持する経路を確認<br>記載のない商標許諾 → 留保条項から商標権を作らない<br>虚偽推薦への同意を主張 → §6.3の例外を先に照合 | `except as Section 6.3 states` | 1.6-11 |
| 64 | §7.1 | 提供後の献呈者の態度 | What effect is attributed to delay or silence after supply? | 長期間沈黙 → 沈黙を理由に元の範囲を縮めない<br>権利行使を遅延 → 遅延だけでは許諾範囲を狭めない<br>後から追加制限を公表 → 先行提供分の縮小を認めない | `silence, delay or non-enforcement` | 1.5-27 |
| 1 | §7.2 | 存続会社の特許 | What did the successor acquire from the Dedicator, and what did it already own? | 適用後に消滅会社から承継 → 取得分として§7.2(a)を読む<br>合併前から自社保有 → 承継だけでは固有分に届かない<br>合併後に自社が独自に出願 → 新規出願を取得した財産に混ぜない | `as to what they acquire from the Dedicator` | 1.6-60 |
| 18 | §7.2 | 人格的利益の管理者 | Who may protect personal interests after death or dissolution? | 死亡後に行使資格を得た者 → 死亡後の資格を§7.2(c)で確認<br>解散後に保護権限を得た者 → 解散後の経路も確認<br>単なる資産保管担当者 → 保管だけから人格権行使資格を推定しない | `after the Dedicator's death or dissolution` | 1.6-46 |
| 60 | §7.2 | 排他的な権利を受けた者 | What entitlement accompanies the exclusive licence? | 行使資格を取得済み → 行使資格の経路を確認<br>侵害について回収資格だけを取得 → 回収の経路も残す<br>独占性だけで両権限なし → 独占性のみで拘束を断定しない | `is or becomes entitled to enforce it, or to recover for its infringement` | 1.5-23 |
| 74 | §7.2 | 独占契約後の変更 | Was the right to recover acquired after the licence began? | 後日行使資格を取得 → 後発の資格も検討<br>後日回収資格だけを取得 → 行使権だけに限定しない<br>資格の追加は交渉中 → 未成立の変更を織り込まない | `or becomes entitled to enforce it, or to recover` | 1.6-2 |
| 118 | §7.2 | 担保の行使資格 | Has the secured party become entitled to enforce the right? | 担保設定のみで資格なし → 設定だけから拘束を推定しない<br>後発の行使資格あり → その取得時点を点検<br>行使資格が争われている → 担保の存在と資格を別に立証 | `if that person becomes entitled to enforce it` | 1.6-64 |
| 146 | §7.3 | 会社の清算・倒産 | Is suspension attributed solely to the proceeding or an officer's act? | 倒産手続の開始 → 手続だけでの停止を否定する文を確認<br>解散手続に入った → 解散と権利期間の満了を区別<br>管財人が整理を実行 → 管財人の行為と強行法を別途確認 | `or is suspended` | None |
| 65 | §7.4 | 受領したもの | What did this beneficiary actually receive? | 派生物だけを仲介者から受領 → 派生物経由の受益者を確認<br>出力のみを第三者から受領 → Resultの受領も調べる<br>関連物を何も取得していない → 受領以外の取得資格の有無を確認 | `Anyone who receives Covered Material` | 1.5-28 |
| 95 | §7.4 | 受益者としての資格 | Which acquisition or receipt supports beneficiary status? | 受領した作品がある → 対象物受領の枝を確認<br>許諾行為による物を間接取得 → 物の取得による枝を確認<br>Youに当たるだけで受領も取得もない → 定義だけでは受益者といえない | `every covenant and undertaking` | 1.6-27 |
| 86 | §7.5 | 残余請求と移転時期 | Which claim rested on the right when it was transferred? | 譲渡時に請求の根拠が存在 → 移転時点の結び付きを確認<br>移転後に別の根拠が発生 → 譲渡時に遡って自動算入しない<br>譲渡時の根拠が不明 → 当時の権利関係を要確認 | `when it is transferred or licensed` | 1.6-17 |
| 114 | §7.6 | 公的登録の書類 | Which public register requires this document, and who pays? | 登録簿が要求し費用も請求者が負担 → 署名約束の要件を確認<br>任意の私的な推薦書を求める → 公的登録の要件を欠く<br>本人が費用を負担するよう求める → 請求者負担との違いを示す | `on request and at the requester's expense` | 1.6-51 |
| 15 | §8.1 | 保証の種類 | Which warranty does the recipient believe the supplier gave? | 権原の保証 → 権原の列挙を確認<br>第三者権利の非侵害保証 → 非侵害も免責の列挙対象<br>各法域での条項の有効性保証 → 条項の実効性に関する別の文言を確認 | `TO THE FULLEST EXTENT THE LAW PERMITS` | 1.6-91 |
| 93 | §8.1 | 利用者が信頼した事実 | What reliance was invited and what effectiveness was warranted? | 撤回しない意思表示 → 信頼を促す文を保持<br>方式不足を主張しない約束 → §5.3を免責で消さない<br>全法域で有効との思い込み → 実効性の保証へ広げない | `neither of those Sections warrants` | 1.6-25 |
| 108 | §8.1 | 権原免責への法的制約 | How much of the title disclaimer does the assumed law allow? | 法が免責を許すと仮定 → 権原の列挙を確認<br>一部だけ許すと仮定 → 冒頭の法令限定を適用<br>一切許さないと仮定 → 免責が必ず有効とはせず分離を検討 | `INCLUDING ANY WARRANTY OF TITLE` | 1.6-44 |
| 29 | §8.2 | 責任の類型 | Which type of liability is claimed, even if local law permits exclusion? | 重過失に基づく損害 → 免責可能な法域でも(a)の例外<br>普通過失による物損のみ → 重過失の例外以外を調べる<br>故意の不正行為 → 独立した除外類型を使う | `wilful misconduct, or gross negligence` | 1.6-29 |
| 30 | §8.2 | 損害と因果関係 | Which head of liability, if any, requires a link to negligence? | 過失による人身被害 → 過失と身体被害の経路を確認<br>詐欺による経済損害 → 詐欺に人身被害を要求しない<br>過失と関係しない身体被害 → 過失の枝では結論を出さない | `personal injury resulting from negligence, or for fraud` | 1.6-57 |
| 58 | §8.2 | 損失の生じた経路 | Does the asserted loss arise from the Work, a Result or another transaction? | 作品の利用から損失 → 作品に由来する枝を確認<br>生成結果だけの利用から損失 → Resultの明示を残す<br>独立した別契約だけが原因 → この免責の関連性を先に確認 | `OR OF ANY RESULT` | 1.5-21 |
| 88 | §8.2 | 移転条項違反への請求 | Is the claimant seeking performance or damages for breach? | §7.5の約束違反の損害賠償 → §8.2(c)の除外を確認<br>約束の履行命令を求める → 命令を制限しない末文と命令の可否を分ける<br>単なる資産価値の下落 → 約束違反を別途確かめる | `a covenant in Section 3.1, 5.1, or 7.5` | 1.6-19 |
| 94 | §8.2 | 請求への協力 | Was the assistance legally compelled, contractually required or voluntary? | 証言を法令で強制 → 法の要求に関する留保を確認<br>自発的に提訴を援助 → 約束違反の要件を確認<br>個別契約に協力条項がある → 法令の強制とは別に契約の射程を調べる | `other than as the law requires` | 1.6-26 |
| 113 | §8.2 | 契約上の条件 | Does the claim allege breach of the covenant against collateral conditions? | 献呈者が利用地域を限定 → §5.1違反の可能性を点検<br>献呈者が毎回の利用報告を要求 → 課す義務として検討<br>作品と無関係な保守業務だけを規律 → 作品に関する制限と分ける | `a breach of a covenant in Section 3.1, 5.1, or 7.5` | 1.6-50 |
| 131 | §8.2 | 留保に関する請求の根拠 | Whose act would constitute the alleged breach of the reservation promise? | 作品を特定する留保を本人が新設 → §3.1違反に対する§8.2(c)を確認<br>第三者が付した表示だけ → 献呈者の違反と即断しない<br>表示の作成者が不明 → 義務主体を先に特定 | `breach of a covenant in Section 3.1` | 1.6-89 |
| 50 | §9.1 | 解釈を争う立場 | In what capacity does the person invoke the interpretation rule? | 受領者として複数の読みを提示 → 文言上可能な有利な読みを調べる<br>献呈者として主張 → その人の献呈者としての利益には用いない<br>承継による拘束を受ける資格で主張 → §7.2の立場の留保を確認 | `the one giving You more prevails` | 1.5-12 |
| 103 | §9.1 | 有利な解釈を求める対象 | Is the disputed provision in the section excluded from the favourable reading? | 改変の許可範囲 → §9.1の本文上の限界を調べる<br>責任制限の広さ → §8への適用除外を確認<br>保証の有無 → 免責にも同じ除外を適用 | `Section 9.1 does not apply to Section 8` | 1.6-36 |
| 112 | §9.1 | 解釈の対象物 | What brings the disputed item within Covered Material? | 改変した派生物 → Covered Materialの派生物経路<br>直接の出力 → Resultを介する経路<br>同梱した無関係の別ソフト → 同梱の事実だけでは対象にしない | `As to Covered Material` | 1.6-49 |
| 97 | §9.2 | 一部無効への対応 | Where can the provision lawfully be reformed? | 必要最小限の修正が可能 → その法域で修正を検討<br>法が修正を認めない → 当該法域での分離を確認<br>無効の判断がまだない → 無効を前提とした分離を先取りしない | `If it cannot be reformed, it is treated as severed there only` | 1.6-30 |
| 121 | §9.2 | 無効とされた範囲 | Can the invalid portion stand on its own? | 独立して成り立つ一文 → 一部分だけを検討単位にする<br>単独では意味を持たない断片 → 独立部分の要件を再確認<br>条全体が無効とされた → 当該条と残部の扱いを分ける | `any part of one that can stand alone` | 1.6-72 |
| 145 | §9.3 | 翻訳上の判断 | Which language governs if the translation diverges? | 英語版と訳文が衝突 → 英語優先の文を保持<br>訳文に英語優先の表示なし → 訳文の配布例外の条件を再確認<br>訳文だけが裁判地を指定 → 原文に裁判地選択を補わない | `This English text prevails` | None |
| 59 | §10.1 | 通知例の参照方法 | How is the licence identified independently of the example notice? | 版付きの正式名だけを使用 → 例文全体を必須としない<br>短い有効な識別子だけを使用 → 識別子経由で本文を参照<br>免責文だけで名称も識別子もない → 免責の記載だけで適用表示にならない | `The work is provided as is, without warranty` | 1.5-22 |
| 87 | §10.1 | 投稿条件の提示経路 | How would a submitter encounter the statement before sending? | 投稿画面内に全文を表示 → 提示の場所を確認<br>別ページに保存しただけ → 保存だけで本人表示とはしない<br>完了メールで初めて表示 → 事後通知を事前表示にしない | `Material submitted for inclusion in this work` | 1.6-18 |
| 110 | §10.1 | 通知の読み手が主張する権利 | Which words of the full text qualify the summary? | ロゴの自由利用 → 商標等の除外を確認<br>献呈者の人格的利益への許諾 → 不行使約束と付与を区別<br>本文の複製許可 → 文書自体の§10.5へ進む | `the full text governs` | 1.6-47 |
| 53 | §10.2 | 他者の通知の扱い | Would a reasonable recipient understand this as applying the text to new material? | 目録に版名を記録しただけ → 記録だけでは新たな適用を導かない<br>適用対象を明示して自らの通知として提示 → 新しい対象への適用として受け手の理解を確認<br>論評中で名称を引用 → 言及と適用を区別 | `nor mentioning this Dedication` | 1.5-16 |
| 68 | §10.2 | 通知を置いた人 | Who placed the notice and with what authority? | 本人が配置 → 本人による配置を確認<br>明示授権のある代理人が配置 → 本人の行為として検討<br>無関係な転載者が無断で配置 → 本人の通知としては扱わない | `a notice placed with a Dedicator's authority` | 1.5-31 |
| 83 | §10.2 | ファイル単位の表示 | Does the notice identify alternative terms or merely reserve rights? | 著作権者名だけを記載 → 別の条件を指定していない<br>定型の権利留保だけ → 他条件への切替えを推定しない<br>代替ライセンスを明示 → 範囲と時期の要件も確認 | `that names no other licence or terms` | 1.6-14 |
| 85 | §10.2 | 署名としての通知 | What is adopted as a signature, and which formalities remain a question of law? | 実名と日付を記載 → 例示と署名要件を区別<br>仮名を使用 → 仮名の例示を保持<br>識別子だけで日付なし → 例の省略だけで法的無効と断じない | `as the Dedicator's signature` | 1.6-16 |
| 91 | §10.2 | 通常の提供先 | To whom was the material made available and in what capacity? | 一般公開 → 公衆への提供を確認<br>独立の受領者に守秘義務なく交付 → 単独の受領者経路を検討<br>秘密保持下の受領者だけ → 通常経路の非秘密要件を欠く | `nor under an obligation of confidence` | 1.6-23 |
| 92 | §10.2 | 受領通知と新しい素材 | Was any act beyond retaining an existing notice directed at the new file? | 既存の通知を残し自作物を併置 → 自作物への適用を推定しない<br>自作ファイルに適用通知を明記 → 自作ファイルを対象として確認<br>目録から受領版の名称に言及 → 単なる参照を適用としない | `even where one adds material of one's own beside it` | 1.6-24 |
| 99 | §10.2 | 一部を別条件にする時期 | When was the alternative notice first placed? | 最初の適用より前に指定 → 先行指定の範囲を確認<br>適用と同時に指定 → 同時点を期限に含める<br>適用より後に初指定 → 既に適用した部分を遡って外さない | `no later than the time Section 10.2 states` | 1.6-32 |
| 104 | §10.2 | 局所的な追加文 | Does this notice substitute other terms or merely add a request? | 引用を希望する → 希望だけで別条件へ移さない<br>ACDに追加義務を併記 → 追加と置換を区別<br>ACDに代えて別条件を指定 → 期限と対象を満たすか確認 | `puts under other terms instead of this Dedication` | 1.6-37 |
| 119 | §10.2 | 投稿時の一文 | Is this an opt-out by a contributor or an ordinary request by a distributor? | 提出者が特許を与えないと明言 → 適式な場合の§10.4の全部留保を検討<br>配布者が感想を希望 → 通常の要望の扱いへ<br>追加条件の主体が不明 → 提出者の表明か先に判定 | `Except as to a statement that Section 10.4 describes` | 1.6-67 |
| 55 | §10.3 | 適用先の事業 | Can a new adopter apply the same instrument without a project-specific rewrite? | 大学の新規教材 → 学校名への本文差し替えは不要<br>別会社の有償製品 → 営利主体だけを理由に資格を失わない<br>個人による独立した移植 → 最初のプロジェクトとの関係を求めない | `without permission from or notice to the authors` | 1.5-18 |
| 45 | §10.4 | 従業員による投稿の権限 | On whose authority was this submission made? | 会社がこの投稿を明示承認 → この会社の権限での寄与として検討<br>本人だけの権限で投稿 → 会社の適用を自動推定しない<br>一般的な社内方針しかない → この投稿への授権範囲を確認 | `on whose authority, the submitter's own included` | 1.5-5 |
| 54 | §10.4 | 作者と投稿の関係 | Did the maker submit the material or authorise its submission? | 外注作者が自ら投稿 → 本人の権限での投稿を確認<br>外注作者が発注者に投稿を授権 → 本人を代理した経路を確認<br>発注者が独断で投稿 → 作者であるだけでは§10.4の適用者にならない | `Each person on whose authority` | 1.5-17 |
| 62 | §10.4 | 寄与の中の他人の部分 | Which part was merely forwarded with another person's notice? | 元の通知付きで転送しただけ → その部分の通過例外を確認<br>自作部分を併せて提出 → 自作部分まで転送扱いにしない<br>他人の通知を外して提出 → 通知付き転送の要件を再点検 | `only passed on with another person's notice` | 1.5-25 |
| 101 | §10.4 | 秘密寄与の後の出来事 | When was the material first supplied with the confidential contribution included? | 収録した版を初めて公衆へ提供 → 提供時と提出時を分けて参照<br>寄与を含めず公開 → 当該寄与を含む初提供ではない<br>内部保管のまま → 通常の公衆提供を推定しない | `is first made available by anyone, with it included` | 1.6-34 |
| 105 | §10.4 | 本人の寄与時の留保 | Was part of the dedication expressly withheld for this contributor? | 特許許諾だけを明示的に留保 → 適式なら本人分を全体として留保<br>許諾全体を適式に拒否 → 本人の不適用を記録<br>留保はなく説明を照会しただけ → 照会を当然の拒否としない | `withholding any part of what this Dedication gives` | 1.6-38 |
| 115 | §10.4 | 共同投稿者の留保の範囲 | Which people authorised the statement withholding permission? | 甲自身のためだけに表明 → 乙の適用を残す<br>甲が乙からの授権でも表明 → 授権された範囲を乙にも反映<br>乙の授権の有無が未確認 → 他人分の不適用を保留 | `does not affect another person's application` | 1.6-53 |
| 127 | §10.4 | 除外された人の表示 | Can the excluded people be distinguished without publishing a new identity? | 公開した仮名で識別 → 仮名による表示を確認<br>公表していない実名を要求 → 新たな実名公開の義務を作らない<br>一部の人物を識別できない → 未特定者の有無の表示を調べる | `name, pseudonym, or other identifier` | 1.6-81 |
| 67 | §10.5 | 管理者による版の公表 | Has a non-draft version already used this version number or identifier? | 未使用の版番号と識別子 → 新版の配布例外を調べる<br>既存の確定版の番号を再利用 → 未使用の条件に抵触し得る<br>草案と明記した時にだけ使用 → 草案の例外を確認 | `a new version that the Steward publishes` | 1.5-30 |
| 144 | §10.5 | 文書の変更方式 | Has the wording changed or only its presentation? | インデントだけを変更 → 書式上の変更を本文改変に含めない<br>翻訳である旨と英語優先を明記 → 翻訳についての例外を点検<br>条文の意味を改変 → 名称と識別子の制約を点検 | `Line breaks, indentation and markup` | None |
| 149 | §10.5 | 改訂ライセンスの名称 | Does the modified document use a reserved name or identifier? | 旧正式名を含む別の名 → 正式名を含む制約を確認<br>小文字でacd-と数字を連結 → 識別子の大文字小文字を区別しない<br>独自の名称と識別子を採用 → 二つの禁止パターンの双方を確認 | `in either case regardless of case` | None |
| 133 | §10.6 | 役職の移転 | From whom did the assignee acquire the Steward role? | 在任の管理者から役職を譲受 → 役職の承継経路を確認<br>本文の複製だけを入手 → 地位の譲渡を推定しない<br>移転元の地位が不明 → itsの指示先を明示して権限を再確認 | `the last assignee of that role from its holder` | 1.6-97 |
| 123 | §10.7 | 改変した対象 | Is the modified object the software or the licence document? | ライセンス文書の本文 → 文書の名称条件を点検<br>プログラムだけを改変 → 文書の名称条件を移さない<br>版名を変えず別媒体に原文を複製 → 逐語複製の経路を確認 | `Section 6.1 does not limit the permissions` | 1.6-74 |

## 場面（18 組ずつ）

| 番号 | 場面 | 論点 | 見る点 |
| :-- | :-- | :-- | :-- |
| 0001〜0018 | 合併直後の製品出荷 | 1 存続会社の特許・12 許諾に要する支払・33 対象行為と侵害の関係 | 会社が引き継いだ財産と、個別の行為に必要な許諾を別々に記述する。 |
| 0019〜0036 | 事業譲渡に伴う特許台帳の更新 | 16 合併後の請求項の帰属・23 支配の推移・90 権利期間の変化 | 新たに所有した時期、支配の回復、権利自体の期間を一つの日付に畳まない。 |
| 0037〜0054 | 特許権者への訴訟協力 | 3 他人の特許行使の援助・94 請求への協力・29 責任の類型 | 契約に由来する援助と法令上の強制を分け、別に争われた損害についても例外を確認する。 |
| 0055〜0072 | 専用実施権者が関与する請求 | 36 請求項に対する地位・14 旧契約が求める行為・60 排他的な権利を受けた者 | 請求できる資格と、請求してよい理由を分けて読む。独占性の検査は契約の別の受け手について行う。 |
| 0073〜0090 | 機器の再販売での黙示許諾 | 4 供給をした人と物・20 独立に主張する根拠・89 製品取得の経路 | 供給した者と現在の購入者を区別し、消尽などの独立の根拠を残す。 |
| 0091〜0108 | 推論サービスと知財の留保 | 6 黙示許諾の根拠・19 供給に基づく法の扱い・56 請求を持ち出す者 | 本文からの推論と、供給の事実を根拠にした法の扱いを別々に記載する。請求主体を特定する。 |
| 0109〜0126 | 独占契約と担保権が並ぶ台帳 | 60 排他的な権利を受けた者・118 担保の行使資格・88 移転条項違反への請求 | 独占的な被許諾者と担保権者の資格を別の行で記し、献呈者の移転約束の問題を残す。 |
| 0127〜0144 | 登録意匠を組み込む端末の販売 | 35 工業所有権の種類・34 一般の組合せ先・12 許諾に要する支払 | 登録された権利の種類、組合せの根拠、許諾能力の三点を明記する。 |
| 0145〜0162 | 学習結果を使う機能の特許説明 | 2 特徴の由来・36 請求項に対する地位・147 機械処理の用途 | データの利用方法から個別の特徴の由来や請求できる権限を推測しない。 |
| 0163〜0180 | 外部モデルを含む配布物 | 17 学習資料と追加特徴・44 自動処理後の成果・33 対象行為と侵害の関係 | 追加特徴の来歴を調べ、同梱されるファイルの種別や別の侵害主張から切り離す。 |
| 0181〜0198 | 投稿時の特許許諾の説明 | 37 提出物の収録状況・45 従業員による投稿の権限・32 特許に関する掲示 | 提出先の基準日と会社の授権は寄与に該当した場合の検査。通知の不足を先に記録する。 |
| 0199〜0216 | 寄与者が別製品も開発する場合 | 38 投稿経路だけの組合せ・40 同じ人の寄与の収録日・35 工業所有権の種類 | 提出物ごとに組合せの相手を特定する。権利の種類を理由に組合せを広げない。 |
| 0217〜0234 | 再投稿後の追加機能 | 39 献呈者自身の適用経路・41 相手素材の追加時点・33 対象行為と侵害の関係 | 同一の素材でも適用経路を献呈者ごとに確かめ、後から増えた部分を区別する。 |
| 0235〜0252 | 出願後の権利変動と許諾期間 | 23 支配の推移・90 権利期間の変化・116 申込みの後の出来事 | 支配の時期、存続期間、承諾のための申込みの存続を区別する。 |
| 0253〜0270 | 担保付き製品の二次市場 | 118 担保の行使資格・89 製品取得の経路・20 独立に主張する根拠 | 担保権者への拘束と、製品の取得者が主張する保護を別の当事者の問題として扱う。 |
| 0271〜0288 | 無償許諾に制約のある部品 | 12 許諾に要する支払・132 上流の許可範囲・134 頒布対価 | 上流の特許と著作権の許諾能力を分け、利用者から受け取る代金の性質を別に点検する。 |
| 0289〜0306 | 複数の権利を扱う移転契約 | 86 残余請求と移転時期・74 独占契約後の変更・116 申込みの後の出来事 | 移転時の他の請求、別の独占契約の後発資格、申込みの継続を別の日付で追う。 |
| 0307〜0324 | 権利者が清算に入った場合 | 18 人格的利益の管理者・146 会社の清算・倒産・126 承諾を検討する時期 | 人格的利益の管理者と事業資産の担当者を分け、承諾期間は権利ごとに照らす。 |
| 0325〜0342 | 特許の行使と受領者からの訴訟 | 71 受領者の行動・3 他人の特許行使の援助・94 請求への協力 | 利用者が訴えたことを、献呈者が別の権利者を援助できる根拠に変えない。法令での協力を別件として記す。 |
| 0343〜0360 | 機器の供給と第三者権利 | 19 供給に基づく法の扱い・35 工業所有権の種類・75 他人の肖像利用の根拠 | 供給に関する法の留保から、登録意匠や広告用肖像の許可を自動で導かない。 |
| 0361〜0378 | APIからの初回寄与 | 7 投稿通知の届け先・31 投稿先の表示内容・32 特許に関する掲示 | 誰が表示を受けたか、寄与への適用が書かれたか、特許を明示したかを別々に残す。 |
| 0379〜0396 | 投稿フォームの差し替え | 21 表示の時期・32 特許に関する掲示・57 投稿を扱う別条件 | 送信の前後と特許の記載を固定したうえで、別条件の有無を検討する。 |
| 0397〜0414 | 外注コードの受入れ | 54 作者と投稿の関係・57 投稿を扱う別条件・129 議論専用の意思表示 | 外注先の授権、提出先の条件、議論専用の表示を併読し、採用と献呈を区別する。 |
| 0415〜0432 | 複数社で提出した修正 | 45 従業員による投稿の権限・115 共同投稿者の留保の範囲・127 除外された人の表示 | 会社の授権、別の共同投稿者の留保、対象者表示の三つを相互に推定しない。 |
| 0433〜0450 | 秘密レビューからの公開 | 101 秘密寄与の後の出来事・125 非寄与の印の権限・86 残余請求と移転時期 | 公開の契機、非寄与の表示をする権限、関連権利の譲渡時の状況を別に記録する。 |
| 0451〜0468 | 投稿物の一部だけを除く申告 | 125 非寄与の印の権限・127 除外された人の表示・87 投稿条件の提示経路 | 非寄与を決める権限と、除外範囲を示すための識別を区別する。投稿画面も別途確認する。 |
| 0469〜0486 | 社内の代理投稿と投稿通知 | 87 投稿条件の提示経路・45 従業員による投稿の権限・106 提出者への個別要請 | 通知の到達だけで代理権を証明せず、寄与に求める条件を下流へ移さない。 |
| 0487〜0504 | フォークから送る修正のレビュー | 62 寄与の中の他人の部分・105 本人の寄与時の留保・31 投稿先の表示内容 | 既存部分と自作部分を分け、投稿通知の不足を個人の留保で補わない。 |
| 0505〜0522 | 共同投稿の留保と出所 | 115 共同投稿者の留保の範囲・62 寄与の中の他人の部分・129 議論専用の意思表示 | 表明が誰の分かと、どの素材の分かを別々に照らす。議論用の表示も判定する。 |
| 0523〜0540 | 一部を別条件とする提出 | 119 投稿時の一文・99 一部を別条件にする時期・68 通知を置いた人 | 投稿時の表明と、通常配布で置かれた局所通知の期限・権限を同じ規則で処理しない。 |
| 0541〜0558 | 議論中のパッチと最終送信 | 129 議論専用の意思表示・21 表示の時期・54 作者と投稿の関係 | 議論専用の印と投稿先の表示時点を別の出来事として記録し、投稿者と作者を混ぜない。 |
| 0559〜0576 | 投稿者が特許を留保したとき | 105 本人の寄与時の留保・32 特許に関する掲示・7 投稿通知の届け先 | 投稿先での事前通知と投稿者自身の留保は異なる。投稿者ごとに適用の可否を検討する。 |
| 0577〜0594 | 権限を委ねたプロジェクト公開 | 68 通知を置いた人・92 受領通知と新しい素材・85 署名としての通知 | 通知の配置者と対象範囲を特定し、署名の効力を自動認定しない。 |
| 0595〜0612 | 文書に収録した他社の表示 | 53 他者の通知の扱い・83 ファイル単位の表示・104 局所的な追加文 | 引用した他人の通知、個別ファイルの権利表示、配布者の希望を分けて読む。 |
| 0613〜0630 | ライセンスファイルだけを更新した配布 | 59 通知例の参照方法・99 一部を別条件にする時期・110 通知の読み手が主張する権利 | どの素材にいつ適用したかを確認する。短い通知で権利の除外を上書きしない。 |
| 0631〜0648 | 社内の移植と社外への引渡し | 84 通常配布の授権・91 通常の提供先・141 配布物からの独立 | 内部の承認、実際の提供相手、取り出した部分の範囲を個別に確認する。 |
| 0649〜0666 | 一つの配布物に複数の表示がある場合 | 83 ファイル単位の表示・68 通知を置いた人・53 他者の通知の扱い | 本人が置いた表示と他人の表示の記録を区別し、対象ごとに別条件を確認する。 |
| 0667〜0684 | 仮名で公開する共同制作物 | 85 署名としての通知・70 制作者と献呈者・127 除外された人の表示 | 通知者、制作者、一部の対象外の人を別の欄で扱う。 |
| 0685〜0702 | 企業の有償フォーク | 9 適用を検討する主体・136 改変した成果の頒布条件・113 契約上の条件 | 法人が使えることから、配布者が元の権利を縮められるという結論を出さない。 |
| 0703〜0720 | 初めて知った利用者への申込み | 11 法が承諾を求める対象・82 受領者の最初の行動・148 競合する返事 | 取得時の事実、法が要求する承諾、異なる条件への返答をそれぞれ記載する。 |
| 0721〜0738 | 有償ミラーの再配布 | 134 頒布対価・46 複製の供給経路・5 複製提供サービスの規約 | 対価の対象と許諾元を区別し、提供サービスの取得条件を再配布条件へ移さない。 |
| 0739〜0756 | ソースを別の場所で配る製品 | 135 改変のためのソース提供・137 改変したソースの渡し方・46 複製の供給経路 | ソースを配れるかと現物が手に入るかを別々に評価する。改変ファイルの頒布方式は別のテスト版で照合する。 |
| 0757〜0774 | 改変ソフトの再頒布案内 | 136 改変した成果の頒布条件・137 改変したソースの渡し方・140 受領者の追加手続 | 改変物を同条件で頒布できる経路を消さず、署名などの手続を受領者へ転嫁しない。 |
| 0775〜0792 | 原作者名を残した改変版 | 137 改変したソースの渡し方・117 フォークに残る表示・70 制作者と献呈者 | 頒布方法と表示の真実性を切り分け、出所表示を作者の承認とみなさない。 |
| 0793〜0810 | 団体向け利用ガイド | 138 利用者に課す資格・9 適用を検討する主体・98 許諾を行使する主体 | 適用者の資格と受領者の資格を混ぜず、会員限定などの追加条件を避ける。 |
| 0811〜0828 | 研究と商用利用が混在するサービス | 139 利用分野についての説明・147 機械処理の用途・134 頒布対価 | 分野を制限する説明と、処理方法の列挙や合意した料金の説明を区別する。 |
| 0829〜0846 | 小売店での引渡し手順 | 140 受領者の追加手続・46 複製の供給経路・11 法が承諾を求める対象 | 受領先が別の契約を結ばなければ元の許諾を持てないと書かない。法上の論点を別記する。 |
| 0847〜0864 | 再梱包による部品の取り出し | 141 配布物からの独立・112 解釈の対象物・136 改変した成果の頒布条件 | 作品の範囲、解釈規定の対象、別の改変部分の条件を分ける。 |
| 0865〜0882 | 独自アプリを含むインストーラー | 142 併配する別ソフト・61 出力に課す義務の根拠・136 改変した成果の頒布条件 | 単に一緒に配ったアプリと、作品由来の出力への制限を区別する。 |
| 0883〜0900 | ウェブ画面のない自動配信 | 143 利用技術についての案内・140 受領者の追加手続・72 自動処理の関係者 | 利用許可に画面操作を求めないことと、代理で処理する者の位置を別に示す。 |
| 0901〜0918 | 教育機関に提供する開発キット | 55 適用先の事業・139 利用分野についての説明・135 改変のためのソース提供 | 他者も適用できること、用途制限の有無、改変用ソースの実際の提供を分ける。 |
| 0919〜0936 | 法人が運営する代理取得システム | 72 自動処理の関係者・98 許諾を行使する主体・138 利用者に課す資格 | 処理を頼んだ人、実際のシステム、利用者の範囲を別々に確かめる。 |
| 0937〜0954 | 新しい媒体での長期保管 | 143 利用技術についての案内・90 権利期間の変化・64 提供後の献呈者の態度 | 技術の変化と権利期間の変化を混同せず、保管中の沈黙の効果を確認する。 |
| 0955〜0972 | 再配布版の引用ルール | 48 引用を求める伝え方・52 作者欄の内容・134 頒布対価 | 引用にまつわる要望、虚偽表示、対価は独立した問題として記載する。 |
| 0973〜0990 | 販売と翻訳を含む取引 | 111 対象となる利用・136 改変した成果の頒布条件・47 残余請求の理由 | 利用の種類から元の許諾が消えるとせず、別の請求の理由を調べる。 |
| 0991〜1008 | 分割して使う教材 | 141 配布物からの独立・80 自社製品に含む部分・109 既存の別作品の利用 | 取り出す部分、収録製品の権利、別の旧教材への同意を混ぜない。 |
| 1009〜1026 | 離れた受領者への配布 | 46 複製の供給経路・65 受領したもの・71 受領者の行動 | 複製の供給経路と別の受益者の受領経路を併記し、訴訟時の扱いを区別する。 |
| 1027〜1044 | サービス経由で入手する実行形式 | 5 複製提供サービスの規約・135 改変のためのソース提供・143 利用技術についての案内 | 取得の速度、改変可能なソースへの経路、技術の指定を別に読めるようにする。 |
| 1045〜1062 | ダウンロード時の会員登録 | 10 自動取得への条件・138 利用者に課す資格・140 受領者の追加手続 | アクセスの仕組みと、取得済みの作品を利用できる人の範囲を別々に調べる。 |
| 1063〜1080 | 契約条件付きの更新サービス | 113 契約上の条件・134 頒布対価・102 未利用の期間 | 利用許可とサービスの支払を分け、更新しない場合に元の許諾がどうなるかを確認する。 |
| 1081〜1098 | 複数作品のロイヤルティ管理 | 25 先行委託の継続・26 報酬の流れ・8 素材ごとの時間軸 | 団体との先行関係、受領者の支払先、素材ごとの適用日を分ける。 |
| 1099〜1116 | 団体委託済みの素材の追加 | 27 委託素材の表示時期・28 委託情報の対応・25 先行委託の継続 | いつ表示したか、何を表示したか、例外対象の委託が続いているかを分ける。 |
| 1117〜1134 | 過去の利用分を含む決算 | 63 報酬を請求する権利の根拠・77 対象報酬の発生時・26 報酬の流れ | 金銭請求の発生原因、発生日、徴収の経路を混同しない。発生日の検査は対象報酬について行う。 |
| 1135〜1152 | 上流の権利者と徴収団体 | 132 上流の許可範囲・25 先行委託の継続・28 委託情報の対応 | 素材の再許諾条件と、別途委託した権利の例外を同じ免除と扱わない。 |
| 1153〜1170 | 作品内の権利識別番号 | 28 委託情報の対応・100 識別情報への変更・49 対象となる複製 | 委託先表示の要件と識別情報に関する許可を分け、提供された複製かを確認する。 |
| 1171〜1188 | 配信カタログの説明 | 26 報酬の流れ・27 委託素材の表示時期・96 採掘に関する留保 | 直接徴収、収録時の表示、目録上の留保を別々に記録する。 |
| 1189〜1206 | 共有財産の権利処理 | 22 他の権利者の範囲・107 放棄時の持分の行方・132 上流の許可範囲 | 共有持分と他の許諾素材を区別する。移転が起こらないときは共有者の条件を仮定の検査にとどめる。 |
| 1207〜1224 | 権利の有無が不確かな創作物 | 42 権利の存在と適用・66 生成工程・15 保証の種類 | 生成過程、適用者が持つ権利、保証の放棄を個別に説明する。 |
| 1225〜1242 | 子会社の権利と代表者の公開 | 78 非特許権についての約束の権限・84 通常配布の授権・86 残余請求と移転時期 | グループ会社内であっても支配、公開の授権、権利の移動を個別に確認する。 |
| 1243〜1260 | 古い素材の再利用 | 8 素材ごとの時間軸・109 既存の別作品の利用・77 対象報酬の発生時 | 版全体の公開日から別の旧作の範囲や報酬請求の時期を決めない。 |
| 1261〜1278 | 実演家の音声を使った作品 | 43 人格権を持つとされる者・75 他人の肖像利用の根拠・79 人格権に関わる行為 | 実演家の人格権、他人の肖像等への別の許可、利用方法への同意を区別する。 |
| 1279〜1296 | 社員が作った共同著作物 | 13 会社による人格権行使への関与・24 放棄される人格権の帰属・70 制作者と献呈者 | 会社の援助行為と本人が放棄できる権利を別々に検査し、氏名の役割を特定する。 |
| 1297〜1314 | 翻訳者と著作者のクレジット | 79 人格権に関わる行為・52 作者欄の内容・48 引用を求める伝え方 | 氏名を省く同意、虚偽の表示、単なる引用希望を分けて読む。 |
| 1315〜1332 | 生成物を第三者に配信する場合 | 73 人格権に関わる受領物・47 残余請求の理由・65 受領したもの | 人格権の同意と残余請求の不行使を分け、さらに別の受領者の立場を確認する。 |
| 1333〜1350 | 提供者と本人の権利が違う場合 | 75 他人の肖像利用の根拠・56 請求を持ち出す者・78 非特許権についての約束の権限 | 別の代理権があるかを確認し、誰が請求に拘束されるかと、誰が約束できるかを区別する。 |
| 1351〜1368 | 名称の使用を伴う宣伝 | 51 氏名に基づく請求・120 名称の使用目的・76 禁止した表示の種類 | 同じ名があっても、請求の性質、利用の目的、禁止した表示の種類を区別する。 |
| 1369〜1386 | フォークの謝辞と公式提携の説明 | 117 フォークに残る表示・70 制作者と献呈者・81 他条から主張する権利 | 残した表示と新規に加えた説明を区別し、他条の留保で新たな商標許諾を作らない。 |
| 1387〜1404 | 同じ氏名がブランドと作者名を兼ねる場合 | 52 作者欄の内容・51 氏名に基づく請求・110 通知の読み手が主張する権利 | 作者欄の表示、請求に使う権利、通知の意味を分けて記す。 |
| 1405〜1422 | 解散した制作会社の旧作 | 18 人格的利益の管理者・24 放棄される人格権の帰属・109 既存の別作品の利用 | 管理者が行使できる権利と、元の適用者が与えた放棄の範囲を別の主体について確認する。 |
| 1423〜1440 | 著作者が複数いるモデル教材 | 24 放棄される人格権の帰属・73 人格権に関わる受領物・43 人格権を持つとされる者 | 権利を持つ人と受領した人を分け、同意の相手を権利の帰属から推測しない。 |
| 1441〜1458 | 他の素材と同梱したデータ集 | 80 自社製品に含む部分・122 データベース中の抽出範囲・69 データの利用方法 | コピーが作品である範囲と、抽出に関する約束を分け、対象外のレコードに広げない。 |
| 1459〜1476 | 再構成したデータベース | 124 大きな編集物の権利・128 他の素材の請求・122 データベース中の抽出範囲 | §5.6の参照を使う前に、残余請求の除外と作品の範囲を各々確認する。 |
| 1477〜1494 | 編集物を提供する配信者 | 49 対象となる複製・130 複製を扱う目的・124 大きな編集物の権利 | 提供された複製への条項と、周辺素材に関する目的の限定を混同しない。 |
| 1495〜1512 | ファイルの来歴を編集する際の表示 | 100 識別情報への変更・76 禁止した表示の種類・120 名称の使用目的 | 情報を変更する許可と虚偽表示への例外を区別し、別欄での名称使用を点検する。 |
| 1513〜1530 | 組込みソフトと付属資料 | 130 複製を扱う目的・141 配布物からの独立・142 併配する別ソフト | 対象部分の切り出し、周辺素材の利用、別プログラムへの条件の波及を区別する。 |
| 1531〜1548 | 上流データの二次利用 | 69 データの利用方法・132 上流の許可範囲・56 請求を持ち出す者 | 列挙された抽出行為だけで上流の許諾制約や第三者の権利を消さない。 |
| 1549〜1566 | 検索用コーパスの公開 | 147 機械処理の用途・150 機械可読の留保信号・96 採掘に関する留保 | 計算利用の範囲、配信時の信号、将来の留保に関する約束を別々に確認する。 |
| 1567〜1584 | 出力と複製を併載した製品 | 44 自動処理後の成果・61 出力に課す義務の根拠・58 損失の生じた経路 | ファイル分類と独立の出力制限を混同せず、主張された損失の原因を記録する。 |
| 1585〜1602 | 第三者の素材から作る報告書 | 47 残余請求の理由・73 人格権に関わる受領物・66 生成工程 | 外部の権利者と受領者への同意を切り分け、自動生成部分への表明の範囲を確認する。 |
| 1603〜1620 | 将来の機械利用を巡る請求 | 131 留保に関する請求の根拠・2 特徴の由来・147 機械処理の用途 | 留保の設定者と特徴の由来を分け、処理方法だけから特許の結論を作らない。 |
| 1621〜1638 | 不行使の約束と損害の発生 | 29 責任の類型・58 損失の生じた経路・94 請求への協力 | 損失の対象を確定し、個別の免責除外と他者を援助した場合の扱いを確認する。 |
| 1639〜1656 | 免責条項の法域別レビュー | 30 損害と因果関係・108 権原免責への法的制約・97 一部無効への対応 | 人身損害や詐欺を保証の免責と混ぜず、条項が無効な場合の扱いを独立に検討する。 |
| 1657〜1674 | 保証を求める問い合わせ | 15 保証の種類・93 利用者が信頼した事実・59 通知例の参照方法 | 保証の対象、信頼を促す文、通知例を別の層として説明する。 |
| 1675〜1692 | ライセンス登録後の紛争 | 114 公的登録の書類・88 移転条項違反への請求・95 受益者としての資格 | 署名請求を、別の移転契約違反への救済や受益者資格から切り離す。 |
| 1693〜1710 | 譲渡に伴う登録の申請 | 86 残余請求と移転時期・114 公的登録の書類・118 担保の行使資格 | 移転時の権利を先に整理し、公的登録への協力と担保の行使資格を別々に扱う。 |
| 1711〜1728 | 利用規約による制限と損害賠償 | 113 契約上の条件・29 責任の類型・103 有利な解釈を求める対象 | 規約の義務付け、別の不法行為の類型、免責の解釈を分けて確かめる。 |
| 1729〜1746 | 長期不使用後の紛争 | 102 未利用の期間・71 受領者の行動・82 受領者の最初の行動 | 受領時からの経過と現在の訴訟を自動終了の根拠にしない。権利の期間を別に確認する。 |
| 1747〜1764 | 解散後に初めて利用する者 | 116 申込みの後の出来事・126 承諾を検討する時期・148 競合する返事 | 申込みが存続する事由と承諾できる期間を区別し、受領者の返答を別に検査する。 |
| 1765〜1782 | 配布者が変わった後の追加契約 | 148 競合する返事・11 法が承諾を求める対象・64 提供後の献呈者の態度 | 対案への返事、法が承諾を求める範囲、追加条件による既得の許諾への影響を分ける。 |
| 1783〜1800 | 受領者と譲受人を兼ねる会社 | 50 解釈を争う立場・95 受益者としての資格・98 許諾を行使する主体 | Youの定義から受益者としての資格や解釈上の優遇まで一律に導かない。 |
| 1801〜1818 | 解釈が分かれた派生ソフト | 112 解釈の対象物・103 有利な解釈を求める対象・50 解釈を争う立場 | 対象物と争点を先に分け、主張している人の立場を確認する。 |
| 1819〜1836 | 地域ごとの強行法と部分無効 | 121 無効とされた範囲・97 一部無効への対応・145 翻訳上の判断 | 無効となった範囲を固定してから現地の救済手段を確認する。訳文だけで準拠法を指定しない。 |
| 1837〜1854 | 免責が一部認められない場合 | 108 権原免責への法的制約・121 無効とされた範囲・93 利用者が信頼した事実 | 権原の免責が認められる程度、分離できる部分、残る約束を区別する。 |
| 1855〜1872 | 本文の別言語版とソフトの翻訳 | 144 文書の変更方式・111 対象となる利用・145 翻訳上の判断 | 文書の翻訳に関する条件を、翻訳したソフト自体の頒布条件へ転用しない。別の訳文も照合する。 |
| 1873〜1890 | 管理者の交代と文書改訂 | 133 役職の移転・67 管理者による版の公表・149 改訂ライセンスの名称 | 役職の移転、公式新版の識別子、第三者の改訂に関する制約を別々に見る。 |
| 1891〜1908 | 名称を変えた文書と改変版ソフト | 123 改変した対象・149 改訂ライセンスの名称・136 改変した成果の頒布条件 | 名称の検査は別に用意した改訂文書に限り、ソフトの頒布に自動適用しない。 |
| 1909〜1926 | ライセンス自体を収録する教材 | 144 文書の変更方式・123 改変した対象・141 配布物からの独立 | 教材本体、資料としての本文、付録の別の版を区別して文書の制約を照合する。 |
| 1927〜1944 | 国際配布の短い通知 | 145 翻訳上の判断・59 通知例の参照方法・110 通知の読み手が主張する権利 | 英語優先の扱いと短い通知の効力を分け、通知例が与えない権利を説明する。 |
| 1945〜1962 | 役職の承継と事業の承継 | 133 役職の移転・1 存続会社の特許・146 会社の清算・倒産 | 管理者の地位、企業が保有する特許、清算中の権利を一つの承継として扱わない。 |
| 1963〜1980 | 投稿者向け条項と受領者の自由 | 106 提出者への個別要請・57 投稿を扱う別条件・113 契約上の条件 | 投稿前の手続要請を下流の利用条件へ変えず、代替条件の有無と効果を分ける。 |
| 1981〜1998 | 権利関係に穴がある要約の見直し | 81 他条から主張する権利・42 権利の存在と適用・110 通知の読み手が主張する権利 | 明示された許諾、現実に存在する権利、通知の読み手の期待を分けて説明する。 |

## 採用の後に動いた句（当てた版の注）

上の表の字は、元の資料のまま直していない。議題 141 で決まった 1.7 の字（5,251 語・2026-12-25）では、次の句が別の字になる。この資料を使うときは、右の字で読み直す。

| 記号 | 条 | 元の句 | 決まった字 |
| :-- | :-- | :-- | :-- |
| 14 | §2.5 | `as required by a contract that the Dedicator made` | `as required by a contract the Dedicator made` |
| 16 | §1.7 | `or controls, when the Dedicator applies this Dedication or at any later time` | `or controls, when applying this Dedication or at any later time` |
| 20 | §6.1 | `or the exhaustion of a right` | `exhaustion of rights` |
| 22 | §2.1 | `every other holder of that right` | `every other co-owner of that right` |
| 37 | §2.3 | `if that Contribution was never included in it, when that Contribution was submitted` | `if never included in it, at that Contribution's submission` |
| 40 | §2.3 | `when that Contribution was first included in it` | `at that Contribution's first inclusion in it` |
| 49 | §5.2 | `use of a copy of the Work that has been made available` | `use of a copy of the Work made available` |
| 50 | §9.1 | `the one giving You more prevails` | `the reading giving You more prevails` |
| 52 | §6.3 | `Neither omitting attribution alone` | `Omitting attribution alone` |
| 59 | §10.1 | `The work is provided as is, without warranty` | `The work comes as is, without warranty` |
| 60 | §7.2 | `is or becomes entitled to enforce it, or to recover for its infringement` | `is or becomes entitled to enforce it or recover for its infringement` |
| 65 | §7.4 | `Anyone who receives Covered Material` | `Anyone receiving Covered Material` |
| 72 | §1.4 | `its operator and anyone on whose behalf it acts` | `its operator and anyone it acts for` |
| 74 | §7.2 | `or becomes entitled to enforce it, or to recover` | `becomes entitled to enforce it or recover` |
| 75 | §6.4 | `in the Dedicator's capacity as a Dedicator` | `merely by being the Dedicator` |
| 76 | §5.4 | `or an obligation not to make a false representation that Section 6.3 describes` | `or an obligation not to make such a false representation` |
| 82 | §2.4 | `even without prior receipt or action by that person` | `even without that person's prior receipt or action` |
| 100 | §5.2 | `other than an alteration that makes a false representation` | `except an alteration making a false representation` |
| 107 | §2.1 | `if surrender would pass that share to another holder` | `if surrender would pass it to another co-owner` |
| 116 | §4.2 | `It survives the Dedicator's death or dissolution` | `It survives any transfer or the Dedicator's death or dissolution` |
| 122 | §5.6 | `against extraction or re-utilisation of what is the Work` | `against extracting or re-utilising what is the Work` |
| 133 | §10.6 | `the last assignee of that role from its holder` | `the role's last assignee from the role's holder` |
| 135 | §2.2 | `source, object or any other form` | `in any form (including source and object code)` |
| 138 | §4.2 | `identity of any person` | `any person's, group's or technology's identity` |
| 143 | §4.2 | `group, or technology` | `any person's, group's or technology's identity` |

## 使う前に読む注（5 人の読みの「直し」）

元の字は直していない。使うときは、右の行のとおりに読む。全部の読みは [READINGS.md](READINGS.md)。

| 記号 | 注 |
| :-- | :-- |
| 76 | 1) の「献呈者による虚偽の推薦」は逆に読める。「献呈者が推薦したと偽る表示」が合う（機械層） |
| 94 | 3) の個別契約の協力には、2.5(b) に名指しの例外が在る。併読に 2.5(b) を足す（統合） |
| 22・107 | *holder* と *co-owner* の差を問う事実は、採用の後は *co-owner* に決まる（統合・ドシエ） |
| 場面 28 | 「投稿通知の不足を個人の留保で補わない」は、「1.11 の通知が無ければ寄与に当たらず、投稿者の言明では代えられない」の意味（採掘） |
