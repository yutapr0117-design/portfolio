# EDIT28B の手書きの冊（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-28）／元の zip の sha256: `30c514ac6e4d1b77…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。元の文書の中の番号は `EDIT28-NNNN` で、同じ回の `EDIT28A` と重なる。元の `EDIT28-R01`〜`R16` は、ここでは 2049〜2064 とした。どれを採ったかは [READINGS-D.md](READINGS-D.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

## ACDを別のライセンスとして必要とするか

[OSIの新規審査の基準](https://opensource.org/licenses/review-process) に沿い、既存案で足りる場合を先に書き出す。下表は明示された条文の比較で、黙示の権利や個別法域の帰結は判定しない。

|OSI掲載の比較対象|すでに達成できること|ACDで追加の検討を要する差|
|---|---|---|
|[0BSD](https://opensource.org/license/0bsd)|有償・無償での利用、複製、改変、配布を短い許諾で扱える。|包括的な明示の特許条項や投稿時の適用手順を列挙していない。この二つが不要な配布なら短さが有力。|
|[MIT-0](https://opensource.org/license/mit-0)|再許諾、販売、結合などを具体的に認める。|ACDの§2.3(b)のように処理と特徴の因果を規定していない。R04の販売例だけなら独自の必要性を説明しにくい。|
|[The Unlicense](https://opensource.org/license/unlicense)|著作権の公有化の意思と、ソース・実行形式の広い利用を表す。|ACDで並置する明示の特許許諾、権利不行使、登録協力まで同じ形で規定していない。公有化だけを狙う場合はこの差に意味があるか。|
|[Apache-2.0 §§3–4](https://opensource.org/license/apache-2-0)|寄与と組合せを基準とする明示の特許許諾、訴訟時の特許条項、再配布上の義務を置く。|ACDは§4で通常の受領者の負担を抑えつつ、§2.3(b)で処理後の特徴を別に扱う。通知維持に支障のない案件ではApache-2.0で足りる可能性を残す。|

### 検証する仮説

ソフトウェアの一部が自動処理を経て別の製品に組み込まれた場合に、支配できる特許請求項のどこまでが許諾されるかを明記しつつ、一般の受領者に通知保持・追加契約・学習記録の作成を課さずに済むことに実需があるか。比較対象の一つと任意の運用で同じ不確実性を解けるなら、独立ライセンスとしての根拠は弱まる。

|読者が試す事実|必要性を裏付け得る資料|仮説を弱める結果|
|---|---|---|
|許諾者に由来する入力が機能に寄与し、別入力でも同じ機能を作れた。|§2.3の支配、侵害対象、処理経路を切り分けた匿名の具体例。E案の前後で判断が変わる箇所。|特徴との因果を事実上示せず、例示を増やしても依拠できない。|
|一般の再配布者が記録のない古い部品を含む改変物を再頒布した。|R04・R05・R08に沿った上流からの権利と、独自部分の別許諾の境界。|MIT-0等で支障なく運用でき、特許以外の目的でACD特有の文が要らない。|
|共同投稿で一人が非公開の部分留保を行い、他の作者は献呈を望む。|B案の受領時刻、本人の権限、配布物で確認できる範囲。実名や私信本文は不要。|担当者しか留保を知り得ず、下流が実際の許諾範囲をたどれない。|

これらは試験事例で、実在の採用実績を示すものではない。実案件の裏付け、類似ライセンスの追加調査、法的レビューの有無を分けて記録する。条文の例を増やすことで解けない問題は、開示と運用の課題として残す。

## 最初の読み合わせ

有料の編集ソフトにACDの部品を組み込んだ会社が、改変したモジュールを別契約で頒布した。購入者がその条件を断り、後に販売会社は解散した。このとき原版の権利者が何を直接与えたか、購入者が自分で作るコピーの代金を誰が請求できるかを、一人の購入者の視点で読む。

1. **R04　配布の入口**　改変モジュールの一部を同じ条件で販売できると明記。追加コードの権利処理も必要になる。OSD 1・2・3。
2. **R05　経路が消える場合**　販売元の存続も取得経路の証明も契約上の条件にしない。草案の適用を示す事実自体は依然として必要。OSD 7・8。
3. **R08　別契約を拒否した後**　元からの直接許諾と追加の権利を分ける。既に結んだ別契約に反する行為まで許す読みを避ける。OSD 3・7・9。
4. **R10　複製単価の意味**　供給者の役務が終わった後の自己複製に利用料を転嫁できるか点検。献呈者の約束と、単なる販売者の自由を混同しない。OSD 1・7。

4件のうち、R04は既存許諾の明確化を狙う。R05は証明を条件化する余地を狭める。R08は別契約がない場合を明示する。R10は金銭例外を実質的に狭め得るため、役務の継続中の反例で先に検討する。

|Issue・PR|条|判断すること|語数増分|
|---|---|---|---:|
|R04・PR|§2.2|改変物の一部分だけを原条件で販売できることを動詞で示す|+38|
|R05・PR|§2.4|消滅した配布元が持つアカウントを経由しない直接許諾|+23|
|R08・PR|§4.3|他条件の提案を拒否した受領者に残る範囲を区切る|+12|
|R10・PR|§5.4|支払済みの写しに後から課された販売単位の料金を区別する|+13|
|R01・PR|§1.8|交換可能な辞書とプログラムを一緒に格納した場合の判定単位|+34|
|R02・PR|§1.3|同じ社名での二つの公開行為を独立に扱う|+19|
|R03・PR|§2.1|共有者が部分的に交替したときに放棄の保留をいつ解くか|+16|
|R06・PR|§3.1|同じ配信信号で別の資料にだけ留保が残る場合を明文化する|+22|
|R07・PR|§3.2|生成部分を人手で置換した版を改めて適用した場合の範囲|+28|
|R09・PR|§4.4|ソフトの表示設定に埋め込まれた引用依頼の効力|+21|
|R11・PR|§5.4|投稿時の身元確認が将来の改変者まで拘束しないようにする|+17|
|R12・PR|§6.3|差分に残った過去の署名を新版への賛同と区別する|+24|
|R13・PR|§6.4|合唱のうち一人だけが献呈した録音で誰の約束かを特定する|+18|
|R14・PR|§7.4|部品が製品に組み込まれた後の受益者の位置付け|+31|
|R15・PR|§8.2|公開後に判明した識別漏れの補正と損害賠償を区別する|+23|
|R16・PR|§9.2|一部分の補正が別の有効な許諾を連動して縮めるのを防ぐ|+19|

### 八つの論点で最初に比べる案

選定基準は第三者の権利を作らないこと、受領者の追加負担を避けること、意思表示と時点を確認できること。選択案の語数を単純合計せず、複数を残す場合は 短縮版 と読み合わせる。

|比較画面|条|優先比較案|選んだ理由|
|---|---|---|---|
|A　複数の版を指す通知|§10.2|EDIT28-0244・PR|略称を拾い、単一通知内の排他的な衝突では適用を推定しない。外部表示の証拠を特定しやすい。|
|B　非公開で届く寄与の辞退|§10.4|EDIT28-0351・PR|受領権限がある窓口で期限内に到達を確認する。遅れた声明で過去の権利が変わる危険を避ける。|
|C　投稿を経ずに持ち込んだ素材|§10.4|EDIT28-0735・PR|許諾の調査前でも断片の範囲を示し、既知の条件を添えて再配布の判断材料を残す。訂正は次回に限定する。|
|D　承諾を要する場合の代替経路|§4.2|EDIT28-0964・PR|自動化と代理を明記し、受動的な受領を避ける。広い請求放棄と法定消滅後の更新を増やさない。|
|E　学習した特徴の由来|§2.3|EDIT28-1280・PR|代替入力と補完入力の両方を示し、変更後も残る特徴と立証例を列挙する。必須ログは設けない。|
|F　独立して成立する人格権の同意|§2.6|EDIT28-1536・PR|一般の同意が効かない場合に検討できるよう、具体的な実演・移植・教育利用まで明示する。|
|G　公簿に許諾を登録する手続|§7.6|EDIT28-1741・PR|授権の確認が済めば本人に重ねて尋ねない。登録事務を署名中心に絞り、立替えの範囲を示す。|
|H　改稿の比較資料を配布する権限|§10.5|EDIT28-2003・PR|差分と抜粋の両方を扱い、未採用部分を明示する。比較者の実名や固定の公開URLを要求しない。|

### 読みが食い違ったら

Bの 0351 と 0383 は、同時発送されて投稿後に届いた辞退を異なって扱う。前者なら期限に間に合わず、後者なら到着後に投稿時へ遡る。配布済みの複製に誰が依拠できたか、訂正が遅れた間に何が起きるかを優先して比較する。後者は保留とした。

## Editorial impact notes for the combined patch

Prepared by OpenAI Codex (ChatGPT, AI-generated). This is an internal comparison against the recorded 1.7 working text. Recompute the final differences from 1.4 before changing the repository's official list. A change can affect more than one party.

|Section|Candidate effect relative to the working text|Adverse reading to test|
|---|---|---|
|2.2 · R04|Names paid sales and same-terms distribution of part of an adaptation in source or object form. Keeps the other-terms route.|Check the licence-in limit in the last sentence. The author of an independent addition may never have authorised its distribution.|
|2.4 · R05|Makes the grant independent of a lasting supplier relationship or a documented chain of supply.|Do not mistake this for proof that an unidentified file was dedicated.|
|4.3 · R08|Neither answer to a downstream offer changes the direct permissions. Rejection alone conveys no new rights.|A separate binding agreement or an independently licensed addition may have effects of its own.|
|5.4(c) · R10|Excludes charges for self-made copies with no further service from the payment carve-out. This may tighten the Dedicator's covenant.|Test a hosted service actually making each copy and a mixed charge for media and future reproduction.|
|10.2 · A|Two more spellings qualify. Conflicting exclusive versions no longer suffice. A later link change cannot rewrite the version.|Report the expansion and the possible loss separately. A genuine choice of versions is different from inconsistent exclusive designations.|
|10.4 · B|An authorised private refusal received by actual submission can take effect. This may shrink the material on which recipients rely.|Public evidence may be incomplete. Reconcile items 61 to 63 and preserve the rule for a single person's partial refusal.|
|10.4 · C|Adds a duty for the importing Dedicator even absent any submission. Third-party rights remain untouched.|Separate confidential terms and items without a file path. Assess the cost of identifying all imports.|
|4.2 · D|Identifies possible evidence of acceptance and limits what the Dedicator will rely on where acceptance matters.|It does not guarantee that an offer survives death or that a court accepts evidence of automation.|
|2.3(b) · E|Adds indirect learning and redundant inputs as cases of actual contribution. No mandatory training records.|Scope may expand under both the patent grant and the non-assertion covenant. Check mixed-input processing which teaches no infringing feature.|
|2.6 · F|Adds separate consents within existing limits. Practical protection may broaden where general consent alone fails.|Check a performer who never applied the instrument and a false claim of endorsement.|
|7.6 · G|Recognises agents and advance official fees. Separates recording from grant effectiveness.|An advance fee may impede registration. A mandatory identity disclosure can still block it.|
|10.5 · H|Expands the document-use route for identified comparisons. Revisit its current classification as unchanged.|Protect source identification without authorising official-looking forks or adding conditions on software.|

For the four-change version use rows R04, R05, R08 and R10. For the condensed eight use rows A to H. For the sixteen-change version use the individual PR notes for R01 to R16. These notes do not replace review of the full text.
