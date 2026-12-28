# SPLIT17 の手書きの冊（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-28）／元の zip の sha256: `a6a5e6cc0901d3ca…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。どれを採ったかは [READINGS-B.md](READINGS-B.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

## 判断の順序

OpenAI Codex（ChatGPT・AI生成）　｜　検索画面　｜　検証記録

**最初の判断は、何を変えれば配布者の行動が変わるか。** 1.7の開示には、直近の四つの読みが既にある。今回の提案はその再発見を主張しない。許諾、不行使、例外、実際の入手可能性をそれぞれ別に判定し、二つの読みのどちらを採るかで何が変わるかを示す。参照は [ACD-1.6-LEGAL-HOLES-REMAINING-2.md L40-L43](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.6-LEGAL-HOLES-REMAINING-2.md#L40-L43) と [ACD-1.7.known-limits.md L146-L149](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7.known-limits.md#L146-L149)。

### 1　今の文書で直せるところ

| 最初の組 | 事実 | 先に行う判断 |
|---|---|---|
| 0001・0002 | 項目14の末尾には一ファイルだけの否定表示という追加の読みがある | 当初の17項の点検に含めたと誤解させず、必要な一ファイルの許諾を確認する |
| 0003・0005 | 非Resultの派生物もあり、非所有の特許にも許諾できるものがある | 定義への該当を一つずつ調べる |
| 0004・0008 | 既存の許可が残っても、買い手が唯一のソース提供者になり得る | 対応するソースを第三者が実際に入手できるか確かめる |
| 0010 | 採用手引きの共有持分の説明に、他の保有者へ移る条件がない | 1.6の holder と1.7の co-owner の違いを残す |
| 0011 | 台帳は固定済みと書く一方、同じコミットのGATE-PINはpending | 記録時点の履歴を確認し、日付の根拠を一本化する |

### 2　読みが分かれる境界

| 論点 | 条件を一つ替える例 | 判断への影響 |
|---|---|---|
| LH-143 | 0029 で提供者を「利用者製」に変更 | 行使権限しかないのでDの明示許諾はどちらもない。Dの別素材を介した不行使の争いだけが消える |
| LH-144 | 0224 で「他人の通知の転送」に変更 | 無関係な自作物があると人ごとの読みではZも加わる。転送だけなら初回収録時のXだけが残る |
| LH-145 | 0701 で「実行の許可料」に変更 | 例外を引き継いでも利用許可料は代金例外に入らない。計算予約の判断は維持する |
| LH-146 | 1269 で「対応版の公開複製」に変更 | 主経路は待機中に終了するが、予備でそろう。主経路の規約解釈は未解決のまま |

**検証例の読み方**　A〜Cでは仮説間の出力差が445組、差が出ない対照が675組。Dでは観察期間内の未完が270組、完了が630組。仮定を一様に列挙した件数で、実社会での発生率や重要度を推定できない。入力条件と出力は 判定規則 にまとめた。

### 3　OSIの判断に備える

[公開審査手順](https://opensource.org/licenses/review-process)の新規基準3では、二つの解釈で当事者の行動が実質的に変わるかを検討する。新規基準5では各適用形態で[OSD](https://opensource.org/osd)を満たすか確認する。特許という語の有無だけで結論を出さず、譲受人の条件が写しの再配布を妨げるか、改変できる形のソースを入手できるかを別に問う。公開コピーの有無や取得費用は、配布事例ごとの証拠が要る。

新規基準7の検討には 同じ一件の比較 を使う。分量を増やすことは新たなライセンスの必要性を示す証拠にならない。既存の一つで用が足りる場合や、1.7でも必要な行為が外れる場合は、その案件を新設理由から外す。1.7の提出への切替は未決。今回の資料をそのまま申請には使わない。

## 同じソフトウェア配布で既存許諾を試す

OpenAI Codex（ChatGPT・AI生成）　｜　0027　｜　[OSIの審査手順](https://opensource.org/licenses/review-process)

**現状は仮説。** 独立した利用者による必要性、確定した特許範囲、第三者の法務意見は未収集。以下は一件を通して比較するための用紙。

#### 一つの仮想注文

会社Dが圧縮器Wのコードを製品プロジェクトPに寄稿した。購入者は対応する編集用ソースを入手し、Wを組み込んだ装置を改変して再販売する。Dは寄稿とは別のデータセットにも自分で通知を置いた。製造者は当初の部品Xと後発の部品Zについて、別々の請求項を想定する。Xは初回収録時から存在し、Zとの使用は文書化済みだが初回には含まれていない。記録媒体の有償納入と、実行一回ごとの許可料は別の要求とする。

初めに、説明書や同梱資料で帰属表示を残せるかを試す。「表示を減らしたい」だけでは、表示のある既存許諾を候補から外さない。部品Zも必要か、Dに許諾権限があるかを次に確かめる。

| 比較する許諾 | 同じ注文で調べること | この案を新設理由から外す場合 |
|---|---|---|
| [0BSD](https://opensource.org/license/0bsd) | 明示の特許許諾は契約上または技術上、本当に必要か | 無表示での再配布だけで足りる。黙示の許諾の有無は未判定 |
| [UPL-1.0](https://opensource.org/license/upl-1.0) | 無改変のソフトウェアに関する範囲、Larger Workの指定、必要な表示を製品ごとに確認する | 該当する機器・ソフトウェアが対象で、必要な表示も残せる |
| [BSD-2-Clause-Patent](https://opensource.org/license/bsd-2-clause-patent) | 必要侵害の有無、追加した人、追加時点の組合せ、ソース・バイナリそれぞれの表示を確認する | 後発Zは不要で、必要な組合せを覆い表示も可能 |
| [Apache-2.0](https://opensource.org/license/apache-2.0) | §3の寄稿先と必要侵害、係争が当の作品等に関するものか、§4の頒布条件を確認する | 関連する訴訟の差がなく、必要な行為を許諾でき、§4を実行できる |
| [1.7草案](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L180-L205) | XとZを分けて§2.3(a)を当てる。追加の通知がない対照も用意する。機器の製造だけでResultの規定を当てない | Dが支配していない、Zが読みにより外れる、又は他の権利者が残り、求める確実性を示せない |

#### 実例へ差し替える欄

- 配布物の版、関係者の役割、観察日、根拠公開の可否　＿＿
- 必須の行為とそれが必要な理由、不要な希望、最小限譲れる点　＿＿
- 送信先と初回収録の版、結合の根拠、改変可能なソースの取得経路　＿＿
- 請求項別の支配、所有、行使資格。見ていない契約は未確認と記す　＿＿
- 既存許諾で試したこと、成功した代替手段、残った支障の一次記録　＿＿
- 同じ支障を草案が解消する箇所、逆の解釈、第三者の確認範囲　＿＿
- 判定　既存案で充足 ／ 両案とも不足 ／ 情報不足 ／ 差が残り専門家確認へ

#### 送付を決める前の確認

OSIの[手順](https://opensource.org/licenses/review-process)と[OSD](https://opensource.org/osd)を再確認し、提出者となる自然人とスチュワード、連絡先、唯一の版名、プレーンテキストの完全な本文、使用プロジェクト、既存識別子の有無、該当するタグ、OSD全体と特に3・5・6・9への適合根拠を整理する。既存許諾で埋まらない必要性と最も近い承認済み許諾との差、弁護士による起草・審査の有無と範囲を明記する。本人が確認するまで適合の宣誓文にしない。ライセンス審査メーリングリストの参加、照会への応答、審査中の版を差し替えない運用も確認する。

## 先頭28組　個別提案

---

### SPLIT17-0001　項目14の「適用しない」が解釈の分かれない側に入っている

開示の冒頭は項目14を解釈が分かれない項に数え、同じ行の後半と本文では分かれると説明する。

**確認する例**　一括通知の下にあるファイルの明示の否定、単なる権利留保、他条件への置換の三つを区別できる。

**PR案　項目14の否定表示と錯誤を冒頭で分ける**

錯誤の効果を法に委ね、別条件を名指さない明示の否定だけを独立させる。

**受入条件**　一括通知の下にあるファイルの明示の否定、単なる権利留保、他条件への置換の三つを区別できる。

元の版と提案の英文を差分で照合する。ライセンスの文言は維持する。

> … - Items 1, 3, 4, 5, 9, 10, 12, 24 and 25 do not describe a split in reading: each is a limit the drafters chose, or a matter of title, proof or the law, and Section 9.1 does not change it. Item 14 leaves mistake to the law. It also records a split on an express exclusion naming no alternative terms. As in item 18, Section 9.1 may not settle which material is covered. Item 21 is closed; its number is kept. The …

Issue　／　PR案　／　Git差分

---

### SPLIT17-0002　17項の点検外にある否定表示を結論から追えるか

末尾は残りの全項が単なる限界だとする。項目14の追記には、同梱ソースの一部がそもそも許諾されるかという別の問いがある。

**確認する例**　公開物がその一ファイルなしに改変できない場合に、別の許諾経路も確認する。過去の審査数は増やさない。

**PR案　17項という集計の範囲と追加の反例を明示する**

過去の点検数を保ち、未集計の読みを追記する。ビルドに必須のファイルだけが明示的に否定された例を示す。

**受入条件**　公開物がその一ファイルなしに改変できない場合に、別の許諾経路も確認する。過去の審査数は増やさない。

元の版と提案の英文を差分で照合する。ライセンスの文言は維持する。

> … facts, and it covers only the seventeen items here (Section 3 is left to the law). The later example in Section 2, item 14, is outside that count. If the only editable source for a required module bears a bare exclusion, identify what covers that module under each reading before relying on OSD 2 or 3; the errata name other splits in ACD-1.4, which is …

Issue　／　PR案　／　Git差分

---

### SPLIT17-0003　Result以外の派生物にも§9.1の入口がある

項目26への前書きはResult以外の製品を一律に外す。§1.13は原作から派生するものも列挙している。

**確認する例**　自動処理の産物ではない手書きの移植版と、単に同梱する独立アプリで同じ結論を先取りしない。

**PR案　項目26にResultでない派生物の分岐を戻す**

派生性の有無を先に問う。境界自体が争われるときは解決を保留する。

**受入条件**　自動処理の産物ではない手書きの移植版と、単に同梱する独立アプリで同じ結論を先取りしない。

元の版と提案の英文を差分で照合する。ライセンスの文言は維持する。

> … Section 9.1 favours the reading that keeps the promise; a product that is not a Result can still be Covered Material if it is derived from the Work (Sections 1.13 and 9.1). If derivation itself is in dispute, see item 15. For material outside Section 1.13 the rule does not decide this question. - Items 27, 28 and 29: Section 9.1 favours …

Issue　／　PR案　／　Git差分

---

### SPLIT17-0004　承継後に唯一のソース提供者が変わる場合を項目28が落とす

「誰もその承継人から写しを得る必要はない」という説明に続き、次項は唯一の提供者を想定している。

**確認する例**　既存の写しを再配布できても、対応する編集用ソースが買収先だけにある例を排除しない。

**PR案　承継後の許諾と唯一の入手経路を分ける**

既にある許可と入手手段を分け、唯一の配布元なら次項で検証する。

**受入条件**　既存の写しを再配布できても、対応する編集用ソースが買収先だけにある例を排除しない。

元の版と提案の英文を差分で照合する。ライセンスの文言は維持する。

> … on, not what You may do with the Work. The licences do not change with the owner (Section 2.4). A person who already has a copy need not get it again. If that owner alone supplies the corresponding source, the separate access question in item 29 still matters. - Item 29 concerns how fast one service hands …

Issue　／　PR案　／　Git差分

---

### SPLIT17-0005　非所有でも許諾権限を持つ請求項を項目26から分ける

非所有だけではPatent Claimの外とはいえない。自由に許諾できる者や過去に支配した出願もある。

**確認する例**　他者の特許を無償で許諾できる例と、行使しかできない例が同じ分類に入らない。

**PR案　行使のみの前提に支配と後発特許の確認を加える**

定義上のPatent Claimから外れる請求項に絞り、所有権だけでは選別できないことを示す。

**受入条件**　他者の特許を無償で許諾できる例と、行使しかできない例が同じ分類に入らない。

元の版と提案の英文を差分で照合する。ライセンスの文言は維持する。

> … a patent claim that the Dedicator can enforce but that falls outside the defined Patent Claims (check control and earlier applications under Section 1.7 as well as ownership), as to something other than the Work. No criterion …

Issue　／　PR案　／　Git差分

---

### SPLIT17-0006　閉じた列の点検から後日見つかった§5.6へ辿れない

四例の一覧は五例目の可能性を留保したまま終わる。同じ冊の項目26にその候補がある。

**確認する例**　特許が素材の中の権利に当たらない読みも残し、第五の欠陥と断定しない。

**PR案　元の四例の後に項目26への参照を置く**

当初の四例の件数を変えず、権利が素材に属すると読んだ場合だけ問題になると記す。

**受入条件**　特許が素材の中の権利に当たらない読みも残し、第五の欠陥と断定しない。

元の版と提案の英文を差分で照合する。ライセンスの文言は維持する。

> … and says nothing at all on removing such information. A later candidate for a fifth is Section 5.6 (Section 2 of this list, item 26). If a patent claim counts as a right in that material, the list may omit a claim the Dedicator can only enforce. The original pass did not settle that question. We read the text once, in order, and Section …

Issue　／　PR案　／　Git差分

---

### SPLIT17-0007　Apacheの比較だけでは別の自作物を出す影響が見えない

別ファイルの公表で旧寄稿の射程が動くかが問い。Apache §3にも同じ仕組みがあると読まれる恐れがある。

**確認する例**　同じ寄稿を固定したまま、別作品への通知だけでApacheの条文にも同じ切替があるとは説明しない。

**PR案　項目27で比較する請求項と組合せの時点を揃える**

比較対象を追加先との組合せに限定し、必要侵害と初回収録時点を別々に扱う。

**受入条件**　同じ寄稿を固定したまま、別作品への通知だけでApacheの条文にも同じ切替があるとは説明しない。

元の版と提案の英文を差分で照合する。ライセンスの文言は維持する。

> … a person who only contributes gives, and Apache-2.0 §3 also addresses combinations with the work to which the contribution was submitted. It tests licensable claims necessarily infringed by the contribution alone or such a combination. That comparison does not resolve our first-inclusion date or the effect of a separate release. - Item 28 concerns what a later owner may …

Issue　／　PR案　／　Git差分

---

### SPLIT17-0008　1.6の取得速度の説明が配布専用サーバーにも読める

手引きは速度だけなら約束の外と説明する。例外の文は、他人のためにWorkを実行するサービスに言及している。

**確認する例**　静的ミラー、実行兼配布サービス、登録を要求するサービスの三つに同じ助言をしない。

**PR案　実行サービスと単なるミラーを採用手引きで区別する**

実行と写しの提供がそろう例に絞る。未記載の実装制限と事実上の拒否を未決として残す。

**受入条件**　静的ミラー、実行兼配布サービス、登録を要求するサービスの三つに同じ助言をしない。

元の版と提案の英文を差分で照合する。ライセンスの文言は維持する。

> … work. The words do not settle which is right. In ACD-1.6, if you run the Work for others through a service that also supplies a copy, Section 5.5(b) excepts a term limiting only how fast that copy is obtained. Do not assume this covers a download-only mirror, a registration requirement or a ban on automated collection. An unwritten server limit and a rate that prevents delivery raise separate questions. This is a reading of the text without legal review. - If you also run the work as a …

Issue　／　PR案　／　Git差分

---

### SPLIT17-0009　手引きの「全版で§5.2(b)」が1.6で別の条を指す

全版共通との表現は、直後に扱う新しい版で誤った番号を探させる。

**確認する例**　1.6の§5.2で存在しない(b)を探さず、§5.1と§§5.4–5.6を確認できる。

**PR案　付帯条件の約束を旧版§5.2(b)と後継§5.1に分ける**

番号の有効範囲と例外条項を併記する。

**受入条件**　1.6の§5.2で存在しない(b)を探さず、§5.1と§§5.4–5.6を確認できる。

元の版と提案の英文を差分で照合する。ライセンスの文言は維持する。

> … site's terms of service before you apply it. In ACD-1.0 through ACD-1.4, §5.2(b) is a promise not to impose, by contract or terms of service, any obligation in respect of the work that the Dedication does not impose itself. For ACD-1.5 and ACD-1.6 start with Section 5.1 instead. In ACD-1.6 read it with Sections 5.4 to 5.6. ACD-1.4 excepts your trademarks or name and a payment; …

Issue　／　PR案　／　Git差分

---

### SPLIT17-0010　採用手引きが共有持分の放棄を一律に待たせている

適用中の1.6について、手引きの(5)には他の保有者へ持分が移るという前提がない。待つ間の保護も許諾だけと読める。

**確認する例**　放棄しても他者へ移らない事例で待機させず、移る事例で§2.5の独立した約束を落とさない。

**PR案　共有持分の移転先を先に確認し、独立する保護を残す**

移転が起きるときだけの例外とし、1.6のholderを1.7のco-ownerに取り替えずに説明する。

**受入条件**　放棄しても他者へ移らない事例で待機させず、移る事例で§2.5の独立した約束を落とさない。

元の版と提案の英文を差分で照合する。ライセンスの文言は維持する。

> … have not made public (its Section 10.4). (5) If surrender would pass your co-owner’s share to another holder, Section 2.1 excepts the share until every other holder of that right has applied the Dedication to its share or is bound under Section 7.2. Where no such transfer would occur, this exception does not delay surrender. The licence and applicable covenants stand independently (Section 2.7). (6) If the Work sits inside your own product …

Issue　／　PR案　／　Git差分

---

### SPLIT17-0011　LH-144の「印を打った後」とGATE-PINの状態が一致しない

台帳では固定済みが見送り理由だが、基準コミットでは印はpending。本文の方針決定と固定日の記録を区別する。

**確認する例**　印の前後で説明が変わらず、7日の起点はGATE-PINだけから読める。採用前に当時の履歴も確認する。

**PR案　LH-144の見送り理由を採決と固定の二段に分ける**

見送り方針を残し、固定済みとの説明だけを議題187の記録に合わせる。

**受入条件**　印の前後で説明が変わらず、7日の起点はGATE-PINだけから読める。採用前に当時の履歴も確認する。

元の版と提案の英文を差分で照合する。ライセンスの文言は維持する。

> … applies this Dedication only as Section 10.4 states の形）。1.7 は議題 187 の方針に沿い開示にとどめる。固定日は ACD-1.7-GATE.md の GATE-PIN で確認する。逆側: (1) 素材ごとに見る読みも立つ（1.12 は時をそう見る）。(2) 同じ素材の場面は LH-133 で閉じた。(3) 受け手に広い側なので、9.1 はこの読みを支える —— 重いのは寄与する人の側だけ  /  残る（政策で残す: 語で閉じうるが、1.7 の本文を動かさない方針 —— 1.8 の試作へ。開示の一覧 §2 の 27）  /   /  LH-145 …

Issue　／　PR案　／　Git差分

---

### SPLIT17-0012　同一の重みでも誰が提供したかを実務者の回答から復元できない

コピーと周辺物を分けても、献呈者が他人のモデルを再配信した場合を特定できない。

**確認する例**　受領者が独自作成した重みを、後に献呈者が配布した時点を記録できる。

**PR案　問2にResultの作成者と提供者を分記する欄を足す**

実際に観測した作成と配布だけを尋ねる。特許の判断を回答者に求めない。

**受入条件**　受領者が独自作成した重みを、後に献呈者が配布した時点を記録できる。

元の版と提案の英文を差分で照合する。ライセンスの文言は維持する。

> … and its presence does not classify the whole package. For the draft, who made the surrounding artefact and who made it available? Record each separately, with unknowns left open (Sections 5.5(a) and 5.6).  /   /  3  /  §8.4  /  1.7 §2.3(b) …

Issue　／　PR案　／　Git差分

---

### SPLIT17-0013　問3でモデル全体の学習記録が個々の特徴の根拠に流用される

学習用データを共有する二つの特徴のうち、一つの特徴についてしか由来が分からない場合を区別したい。

**確認する例**　仕様書に書かれた補正方法と、由来の不明な圧縮処理に同じ証拠を機械的に当てない。

**PR案　一つのモデルの二つの特徴に別々の出典欄を設ける**

二つの特徴の出典を一行ずつ記録し、片方だけに情報がある場合を残す。

**受入条件**　仕様書に書かれた補正方法と、由来の不明な圧縮処理に同じ証拠を機械的に当てない。

元の版と提案の英文を差分で照合する。ライセンスの文言は維持する。

> … 3  /  §8.4  /  1.7 §2.3(b)  /  For two features of the same model, give a separate evidence row for each (a teaching passage, an implementation, a trace of extraction, or a training comparison). If the evidence identifies just one feature, leave the other unresolved. The draft's patent licence reaches a feature the Work …

Issue　／　PR案　／　Git差分

---

### SPLIT17-0014　クローラーの停止記録だけでは取得制限と権利留保を区別できない

同じ取得中止でも、留保を読んだときと待機中に期限が切れたときでは必要な追加調査が異なる。

**確認する例**　留保信号なしの中断、信号ありの中断、記録欠落を別の理由で残せる。

**PR案　問4で取得の失敗と留保を検出した結果を分記する**

対象の版と配信形態を指定し、応答上の制限を留保の証拠に流用しない質問を加える。

**受入条件**　留保信号なしの中断、信号ありの中断、記録欠落を別の理由で残せる。

元の版と提案の英文を差分で照合する。ライセンスの文言は維持する。

> … the tool can observe at each point in distribution. For the 1.7 draft, if the service runs the Work for others and also supplies copies, record any published rate term, the observed delivery schedule and the tool’s reason for stopping separately. A failed transfer by itself identifies no Reservation (Sections 1.10, 3.1 and 5.5(b)). ## 5. What form would let a loader find …

Issue　／　PR案　／　Git差分

---

### SPLIT17-0015　1.7-22の非所有請求項が自社モデルでも常に残るか

「行使できる」の一語だけで請求項を説明すると、自社の別素材について§5.6の列を通らない。

**具体例**　Dは特許権者から行使権限だけを受ける。Dが提供するモデルにWが教えた特徴がある。受領者自身が訓練して提供したモデルでも同じか。

**PR案　1.7-22に添える非所有請求項の限定案を分離する**

1.7-22に添える非所有請求項の限定案を分離する。

> Where the claim is enforceable by the Dedicator but falls outside Patent Claims, the promise may be narrower for other material the Dedicator supplies. Section 5.6 leaves open whether the claim is a right in that material. Neither reading creates a Section 2.3 licence for that claim.

**採否の基準**　1.4 §8.6がそもそも覆わない例と明記する。独立の権利者まで拘束する説明なら見送る。

Issue　／　PR案　／　Git差分

---

### SPLIT17-0016　1.7-18と19で別作品の公表後に旧寄稿の相手が変わるか

組合せの拡大と初回収録による限定を、同じ人が二つの資格で行為した場合にも追えるようにする。

**具体例**　初回収録時に無いが結合を設計済みの部品Y。寄稿者が無関係なZも自分で献呈した後にYを使う。

**PR案　1.7-18と19を同じ時系列で説明する**

1.7-18と19を同じ時系列で説明する。

> A separate notice on unrelated material may change who counts as a contributor only. On a per-material reading the earlier combination limit survives. On a per-person reading the ordinary combination test may apply to that earlier contribution too.

**採否の基準**　§2.3(b)にこの限定を移さず、1.4の組合せ自体に異論があったことを保つ。

Issue　／　PR案　／　Git差分

---

### SPLIT17-0017　1.7-38の提供者と1.7-47の買い手が別人になる

写しの代金の例外は献呈者を名指す。買い手を自動的に献呈者にすると、買い手の既存特許についての説明と衝突する。

**具体例**　承継したSが実費で記録媒体を納入。別の注文では利用回数ごとの許可料を求める。

**PR案　写しの代金を受け取る承継人の留保を提案する**

写しの代金を受け取る承継人の留保を提案する。

> A bound successor does not become a Dedicator merely by acquiring rights. Whether the copy and service exceptions travel with the promises is open. A charge for permission to use the Work fails the payment exception even if it travels.

**採否の基準**　例外なしから直ちに代金禁止を導かず、個々の約束が及ぶかを別途確認する。

Issue　／　PR案　／　Git差分

---

### SPLIT17-0018　1.7-39の速度規約に実装だけの制御が紛れ込む

配信ログが同じでも、規約の有無と実際に取得できるかは別の事実。

**具体例**　取得を毎時1個に制限するサービスで、必須の二片目を渡す前に公開が終了する。

**PR案　1.7-39に配信記録の読み方を添える**

1.7-39に配信記録の読み方を添える。

> The exception names a term about rate. A server setting without a term and a nominal rate that prevents completion remain open cases. Check how the matching source can actually be obtained, separately from what a recipient may do with a copy.

**採否の基準**　回線速度の最低値を作らず、実際に使える公開経路の存否を残す。

Issue　／　PR案　／　Git差分

---

### SPLIT17-0019　§5.6の列を短くする案がPatent Claim全体を落とさないか

台帳の圧縮案で定義語を置き換えると、§2.5(b)の行為ごとの要件と定義上の請求項集合が同じかを証明する必要がある。

**具体例**　現在は侵害する行為がない保有特許と、今は行使できるだけの他人の特許を並べる。

**PR案　定義語を維持したまま不行使だけを保存する案を比べる**

定義語を維持したまま不行使だけを保存する案を比べる。

> Add after the list in Section 5.6 for discussion only — “The preceding sentence does not limit the covenant in Section 2.5(b).”

**採否の基準**　不行使だけの保持を選ぶ場合の案。無条件に許諾を拡大したり、旧契約上の援助例外を消したりする読みが残るなら戻す。

Issue　／　PR案　／　Git差分

---

### SPLIT17-0020　別の素材の通知と寄稿そのものへの再適用を区別できるか

人ごとの読みに立つと、無関係な新作が以前の寄稿の組合せに波及し得る。

**具体例**　同じ補正ファイルを再公開する場合と、無関係な文書だけを献呈する場合を対照する。

**PR案　§2.3末段の条件を各寄稿について一度ずつ判定する案を置く**

§2.3末段の条件を各寄稿について一度ずつ判定する案を置く。

> Trial replacement for the last paragraph of 2.3 — “For each Contribution to which the Dedicator applies this Dedication only under Section 10.4, the only combination material in paragraph (a) is the material to which that Contribution was submitted, as it stood at first inclusion or, if never included, at submission.”

**採否の基準**　寄稿の半分だけを別途献呈したときの単位を先に決める。全体への意図しない拡張があれば保留する。

Issue　／　PR案　／　Git差分

---

### SPLIT17-0021　承継人へ例外を移す場合に新たな許諾主体まで生まれないか

承継人をあらゆる場面で献呈者とみなす解決策は、取得していない権利にまで影響し得る。

**具体例**　買い手の提供する有償保守と、その買い手が以前から保有していた独自特許を分ける。

**PR案　§7.2で例外を移す場合の上限を試す**

§7.2で例外を移す場合の上限を試す。

> Trial addition to 7.2 — “Only in applying a covenant that binds a person under this Section, Sections 5.4(c) and 5.5 apply to that person as they do to the Dedicator, subject to Section 5.6. This does not make that person a Dedicator.”

**採否の基準**　例外の承継を選ぶ場合のみ使う。§5.6の写しの保護が同じ人に届かない、又は承継前の特許が加わるなら採らない。

Issue　／　PR案　／　Git差分

---

### SPLIT17-0022　速度制限にmeasureを足すと自動取得の禁止まで入るか

実装上の速度制御を明示しても、取得者や手段による排除まで例外に含めたくない。

**具体例**　同じ上限をすべての手段に課す例と、自動取得だけ上限をゼロにする例を区別する。

**PR案　対象を時間あたりの取得量に閉じる試案を残す**

対象を時間あたりの取得量に閉じる試案を残す。

> Trial ending for 5.5(b) — “except a term or measure that limits only the rate of obtaining the copy and neither prevents completion nor distinguishes between methods of retrieval.”

**採否の基準**　事実上の拒否の尺度を別途吟味する。サービスの永続義務や絶対速度の保証を生むなら採らない。

Issue　／　PR案　／　Git差分

---

### SPLIT17-0023　コードを無表示で配りたいだけなら0BSDで足りるか

無表示だけを根拠に新規ライセンスを求めると既存の選択肢が残る。

**具体例**　圧縮器を静的に組み込んだ製品。配布元と購入者が明示の特許許諾を必須にしているかを別々に尋ねる。

**PR案　無表示の要望から明示の特許許諾だけを外す**

無表示の要望から明示の特許許諾だけを外す。

> First try 0BSD for the software. Ask for a concrete claim and act for which an express grant matters. The absence of express patent language does not settle rights implied by law.

**採否の基準**　0BSDで実際に採用可能ならこの案件を根拠から外す。ACDでも§2.3の支配と因果がなければ比較を止める。

Issue　／　PR案　／　Git差分

---

### SPLIT17-0024　UPLのLarger Work指定で将来の部品まで足りるか

未指定の製品を比較するとき、無改変のSoftware自体を覆う経路を見落とし得る。

**具体例**　ソフトを搭載する機器Aは指定済み。後発機器Bは未指定だが、寄稿先の当初構成には現れない。

**PR案　列挙できる製品と未確定の組合せを分けて判定する**

列挙できる製品と未確定の組合せを分けて判定する。

> Check the unmodified Software first, then the hardware or software listed as a Larger Work. Record whether the copyright notice and a UPL reference can travel with the copies. Test the later product against the ACD contribution limit too.

**採否の基準**　UPLで足りる場合や、後発機器がACDの初回収録制限で外れる場合に優位を主張しない。

Issue　／　PR案　／　Git差分

---

### SPLIT17-0025　採用時の組合せだけならBSD+Patentを排除できるか

追加時と後日の組合せを混ぜると、双方の限定を正しく比較できない。

**具体例**　追加時からあるデコーダーと、後付けの変換器を分け、同じ請求項がどの時点で必要になるかを調べる。

**PR案　同じ追加時点の必要侵害と初回収録を比較する**

同じ追加時点の必要侵害と初回収録を比較する。

> Record who added the contribution, the combination at that time, necessary infringement and the redistribution materials. Then check whether the same act is inside draft Section 2.3(a). Neither time test alone proves coverage.

**採否の基準**　追加時の組合せだけで運用でき、文書に必要な表示を残せるなら既存案を優先候補に戻す。

Issue　／　PR案　／　Git差分

---

### SPLIT17-0026　Apacheの特許終了条件を実際に踏む案件か

特許訴訟ならすべて終了すると扱うと、ACDの差を過大に見せる。

**具体例**　同じ配布物を使う当事者が、無関係な製品を訴える例と、そのWorkを対象に特許侵害を主張する例を比較する。

**PR案　権利者と訴えの対象を固定して終了条件を照合する**

権利者と訴えの対象を固定して終了条件を照合する。

> Test the allegation in Apache Section 3 against the actual Work or incorporated Contribution. Compare draft Section 4.1 only after testing the initial grant. A licence that never attached cannot be preserved by a non-termination clause.

**採否の基準**　実案件に差が出ない場合は訴訟だけで新設の必要性を主張しない。Apache §4の条件を別途評価する。

Issue　／　PR案　／　Git差分

---

### SPLIT17-0027　一つの案件で既存の許諾がすべて不足する証拠はあるか

案件ごとに別の希望を集めても、既存許諾で埋まらない一つの必要性を示せない。独立の採用事例はこの資料では未確認。

**具体例**　同じ組込み製品で、部品、配布形態、必要な特許行為、表示できない事情、寄稿者が例外を受け入れられるかを記録する。

**PR案　提出可否を左右する一件の記録欄を作る**

提出可否を左右する一件の記録欄を作る。

> Use one transaction. Identify the exact version, act, claim, control, combination date, distribution constraints and independent evidence. Record the best existing licence and the smallest concession that makes it work. Log a negative result just as prominently.

**採否の基準**　既存の一つで十分、ACDも不十分、実例未確認のいずれかなら根拠は保留。個人名・連絡先、法務確認の有無、利用実績、OSD適合の根拠も確認する。

Issue　／　PR案　／　Git差分

---

### SPLIT17-0028　別解釈を選んだときに変わる結果を再現できるか

採否と検証を分離する。固定値にした期待値だけを読んでも、どの事実に依存するかは判別しにくい。

**受入条件**　同じ入力の重複と期待値の不一致を検出し、一例だけでも再計算できる。

**PR案　4分野の判定を再計算する検査を追加する**

標準ライブラリだけでJSONを読み、4分野の出力と対照条件を確認する。

**確認**　適用後にこのファイルをPython 3で実行する。引数は一つのJSONまたはディレクトリ。全件ならディレクトリの後に `--full` を指定する。事例を一つ以上別途選ぶ。解釈の妥当性は人が確認する。

Issue　／　PR案　／　Git差分
