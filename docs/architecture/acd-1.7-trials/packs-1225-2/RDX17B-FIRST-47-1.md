# RDX17b の手書きの冊 1 —— 優先 47 の前半と、判断の順（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-25）／元の zip の sha256: `b4920e749568c126…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。冊の中の相対の link は元の zip の中を指す。 **番号は `RDX17-NNNN` だが、別の zip（`rdx17.xz`）と重なる別の物なので、ここでは RDX17b と呼ぶ。**

## ACD 1.7を選ぶ理由が残るか

作成　OpenAI Codex / ChatGPT（OpenAI）　｜　AI生成・未採用の内部検討案

### どの事例なら既存案で足りないか

一つの取引に限定する。仮にDが検索用データと処理ソフトを公開し、Rがデータを抽出し、そこから学んだ特徴を持つモデルを販売する。原作の写しは同梱しない。Dは関係する特許を支配し、問題の行為が請求項を実施するとの仮定を置く。これは比較例で、採用案件ではない。

まずDの権利、対象の行為、侵害すると仮定する特徴、どこから学んだかの記録、引き渡した物を一つずつ特定する。単に学習に使ったことと、特徴を学んだことは違う。§2.3(b)の教示・具現化・抽出・学習のどの経路にも根拠がなければ、ACDの優位をそこに置けない。§2.5(b)の不行使も別に調べる。

| 反対仮説 | 検証する境界 | 差を主張しない条件 |
| --- | --- | --- |
| 0BSD、MIT-0、Unlicense で十分 | 実際に必要な権利と行為。黙示の余地を除外しない | 通常の利用、改変、販売で足り、明示の特許許諾を要する実例がない |
| Blue Oak で十分 | ソフトを用いる行為と、モデルだけの販売の二段階。コピーが動く場合だけ通知の条件を調べる | 利用者が選んだ手法を原作が教えない場合、むしろ比較先が広い可能性がある |
| UPL で十分 | Larger Workの指定とそこへの寄与、通知が付く対象 | 指定と寄与で対象が覆われ、既存の表示方法で業務が回る |
| CERN-OHL-P で十分 | Productに該当すると仮定し、§4、§5.2、§6.1、§6.2を別々に読む | 必要侵害とACDの因果の限定について一般的な優劣を付けない。通知、補償、終了の差が当事者に影響しない |
| Apache-2.0 または BSD-2-Clause-Patent で十分 | どの寄稿が組み込まれ、いつの組合せで侵害するか | 実際の請求項が寄稿や該当の組合せだけで足り、配布条件にも支障がない |

もう一つの対照例では、原作の写しも一緒に配る。通知条件の有無はこの二つの事例で変わり得る。「モデルだけ」の事例に原作コピーの再配布条件を持ち込まない。既存ライセンスに別の特許誓約を添えれば十分という反論には、二文書を別々に管理する実際の負担を示す。実例がなければ、必要性は未確認と記す。

### 次版のレビューで残す判断

| 確認点 | 成果物 | 見直し条件 |
| --- | --- | --- |
| E109〜E111 | 比較元、権利者、行為、対象、日付、方向、廃止する旧項がそろった一行 | 同一の差に「変わらない」と「狭くなる」が共存する。比較元を分けて書き直す |
| OSD 3、5、6、9 | 同じ条件の派生物、別組織、業務利用、独立の同梱物を分けた四例 | どれかが別契約や指定の手段に依存する。適合の断言を保留する |
| 1.7の短縮 | 各候補の前後の英文、読みの変わる反例と不採用理由 | 主体、例外、時点、射程が変わる。同義短縮の束から外す |
| 法務・採用・投稿 | 版が一致する実在資料、公開可能な確認先、担当者が実際に確かめた日 | AI作成案を専門家の判断や第三者の証言に数えない。人による確認まで空欄を保つ |

### 審査資料の英文のたたき台

> The proposed use case concerns the sale of a model whose relevant feature was learned from the supplied material. We would need evidence connecting that feature to the material and identifying a claim the Dedicator controls. A copy embedded in the model would raise a different question. An alternative licence may already cover the sale. The comparison should turn on the actual claim, any notice that must accompany what is conveyed, and the effect of a specified dispute. The example does not establish adoption or an unmet need.

この英文は仮説の整理に使う。リストへの投稿文としては作っていない。実際の提出時は提出者自身が文面とその時点の規則を確認する。

OSIの定義 ・ 新規審査と提出の手続 ・ 拒否理由の例 ・ リポジトリの懸念事項 ・ 既知の限界

---

## RDX17-0001　承継人自身の特許を一つの方向で説明する

### 確認する場面

D社を吸収したS社は自社特許Pを合併前から持つ。Dから取得したQと同じ表に載せると、1.5-3と1.6-60の矛盾が戻る。

### 英文の説明案

Against 1.4, the draft narrows the successor reading for recipients. Succession alone does not bring S’s own P into the grant. For Q acquired from D after application, test §7.2 and the original grant separately. There is no new change on this point from frozen 1.6.

### 採否の確認

比較元を1.4と1.6の二列に固定。S自身が別途適用した例を加え、Pについて結論が変わり得る根拠を§1.3に求める。

1.4からの効果比較を1.6からの新規変更件数に入れず、旧項は履歴扱いにする。訂正の完了は管理者が新一覧と照合して判断する。

### 読み合わせ

- 比較元 1.4　§1.4 L84-L89 ・ §2.8 L190-L194 ・ §8.1 L388-L395
- 草案 1.7　§1.3 L61-L68 ・ §7.2 L437-L457 ・ §2.3 L182-L207 ・ §1.7 L90-L101
- 短縮試案　§1.3 L32-L38 ・ §7.2 L399-L418 ・ §2.3 L149-L174 ・ §1.7 L60-L70
- 審査の観点　新規基準 3　重大な曖昧さ
- 資料　E109 L66

主条 §1.3 は草案 87 語、短縮試案 78 語（-9 語）。 条番号を除く空白区切り。法的な同等性は未判定。

## RDX17-0002　出発点だっただけの作品を学習原因から外す

### 確認する場面

1.5-6と1.6-71を同時に引用すると、学習用の入力に一度現れたことだけで請求項に届きかねない。

### 英文の説明案

Use §2.3(b) as the final test. Processing or starting from the Work alone does not show extraction or learning. Test teaching and embodiment separately. A feature learned from mixed material can qualify without a minimum quantity.

### 採否の確認

特徴の由来が別の入力だけと判明する例を置く。単一入力でも当然に可とせず、旧文の結論を独立に残さない。

1.4からの効果比較を1.6からの新規変更件数に入れず、旧項は履歴扱いにする。訂正の完了は管理者が新一覧と照合して判断する。

### 読み合わせ

- 比較元 1.4　§8.4 L411-L425
- 草案 1.7　§2.3 L182-L207 ・ §1.8 L103-L107 ・ §1.9 L109-L113
- 短縮試案　§2.3 L149-L174 ・ §1.8 L72-L76 ・ §1.9 L78-L82
- 審査の観点　新規基準 7　既存手段で埋まらない必要性
- 資料　E110 L67

主条 §2.3 は草案 254 語、短縮試案 248 語（-6 語）。 条番号を除く空白区切り。法的な同等性は未判定。

## RDX17-0003　黙示の許諾の制限を特許に限定する

### 確認する場面

1.5-15、1.6-10、1.6-43の一般化と、1.6-66の限定が両方残ると何を排除するのか決まらない。

### 英文の説明案

Section 6.1 limits extra patent licences inferred from this instrument. It preserves what law may imply from the Dedicator’s own supply and separately preserves exhaustion and statutory limits.

### 採否の確認

自らの供給からの黙示と、本文だけからの拡張を対照。著作権一般を否定する行を廃し、1.6-66との対応を記す。

1.4からの効果比較を1.6からの新規変更件数に入れず、旧項は履歴扱いにする。訂正の完了は管理者が新一覧と照合して判断する。

### 読み合わせ

- 比較元 1.4　§8.3 L407-L409 ・ §8.5 L427-L433
- 草案 1.7　§6.1 L401-L407 ・ §2.3 L182-L207
- 短縮試案　§6.1 L364-L370 ・ §2.3 L149-L174
- 審査の観点　新規基準 3　重大な曖昧さ
- 資料　E110 L67

主条 §6.1 は草案 87 語、短縮試案 78 語（-9 語）。 条番号を除く空白区切り。法的な同等性は未判定。

## RDX17-0004　投稿システムの受信記録と投稿前表示を区別

### 確認する場面

1.6-59の機械向け表示の説明を1.6-68の説明と併記すると、受付後の自動返信で寄稿者への告知を代用できてしまう。

### 英文の説明案

For §1.11 identify the person shown the notice, the submission point, and the moment before submission. A system log proving receipt alone does not establish that display.

### 採否の確認

人が操作する画面と代理投稿を一例ずつ記録。送信者、本人、受信機を分け、無人投稿は証拠がなければ保留する。

1.4からの効果比較を1.6からの新規変更件数に入れず、旧項は履歴扱いにする。訂正の完了は管理者が新一覧と照合して判断する。

### 読み合わせ

- 比較元 1.4　§1.9 L121-L128 ・ §2.6 L168-L182
- 草案 1.7　§1.11 L122-L136 ・ §1.4 L70-L72 ・ §10.4 L592-L620
- 短縮試案　§1.11 L91-L105 ・ §1.4 L40-L42 ・ §10.4 L549-L577
- 審査の観点　新規基準 6　現時点での履行可能性
- 資料　E110 L67

主条 §1.11 は草案 185 語、短縮試案 181 語（-4 語）。 条番号を除く空白区切り。法的な同等性は未判定。

## RDX17-0005　作品の追加日を最初の公開日で上書きしない

### 確認する場面

1.6-65と1.6-68のうち、後から加えた素材の基準日を作品全体の最初の日に固定する説明が残る。

### 英文の説明案

Use the Dedicator’s application date for the material in question. Adding a file in June does not give it the February date of an unrelated file. Treat the contribution route separately.

### 採否の確認

2月のAと6月のBを同じ配布物へ収録。Bの基準日を明記し、どの権利のどの時点を調べるかを付す。

1.4からの効果比較を1.6からの新規変更件数に入れず、旧項は履歴扱いにする。訂正の完了は管理者が新一覧と照合して判断する。

### 読み合わせ

- 比較元 1.4　§2.1 L140-L141 ・ §16.2 L648-L661
- 草案 1.7　§1.12 L138-L146 ・ §10.2 L556-L586 ・ §1.7 L90-L101
- 短縮試案　§1.12 L107-L115 ・ §10.2 L514-L543 ・ §1.7 L60-L70
- 審査の観点　新規基準 3　重大な曖昧さ
- 資料　E110 L67

主条 §1.12 は草案 98 語、短縮試案 97 語（-1 語）。 条番号を除く空白区切り。法的な同等性は未判定。

## RDX17-0006　別素材とコピーに対する例外の順序を固定

### 確認する場面

1.6-85、1.6-88を後続の1.6-90、91と並べると、別素材への規約が内部の原作の写しにも及ぶと読める。

### 英文の説明案

Read §5.5 together with §5.6. A Dedicator may have separate rights in other material. A copy of the Work inside that material remains the Work. The service proviso addresses only the rate of obtaining the copy.

### 採否の確認

単独の出力、原作を含む出力、写しを返すサービスの順で記述。旧文は履歴欄に移し、速度については次の訂正を優先する。

1.4からの効果比較を1.6からの新規変更件数に入れず、旧項は履歴扱いにする。訂正の完了は管理者が新一覧と照合して判断する。

### 読み合わせ

- 比較元 1.4　§5.2 L280-L322 ・ §4.5 L248-L255
- 草案 1.7　§5.5 L376-L384 ・ §5.6 L386-L397 ・ §5.1 L330-L334 ・ §2.5 L218-L257
- 短縮試案　§5.5 L339-L347 ・ §5.6 L349-L360 ・ §5.1 L294-L298 ・ §2.5 L185-L224
- 審査の観点　OSD 9　他のソフトへの非干渉
- 資料　E110 L67

主条 §5.5 は草案 77 語、短縮試案 75 語（-2 語）。 条番号を除く空白区切り。法的な同等性は未判定。

## RDX17-0007　承諾の申込みが及ぶ対象を四つに分ける

### 確認する場面

1.6-52を残すと1.6-79が説明した同意、放棄、誓約の扱いが許諾だけに戻る。

### 英文の説明案

If law requires acceptance, §4.2 addresses a licence, consent, waiver or covenant. Notice of acceptance is waived. A permitted act may accept the offer. The provision does not demand an extra agreement from every recipient.

### 採否の確認

署名をしない再受領者と、同意が問題になる法域を別に試す。mayを自動成立の断言に変えない。

1.4からの効果比較を1.6からの新規変更件数に入れず、旧項は履歴扱いにする。訂正の完了は管理者が新一覧と照合して判断する。

### 読み合わせ

- 比較元 1.4　§2.3 L149-L152 ・ §4.6 L257-L263
- 草案 1.7　§4.2 L302-L315 ・ §2.4 L209-L216 ・ §7.2 L437-L457
- 短縮試案　§4.2 L268-L280 ・ §2.4 L176-L183 ・ §7.2 L399-L418
- 審査の観点　OSD 7　許諾の伝達
- 資料　E110 L67

主条 §4.2 は草案 154 語、短縮試案 143 語（-11 語）。 条番号を除く空白区切り。法的な同等性は未判定。

## RDX17-0008　後に取得した権利と初めて支配する時点を分離

### 確認する場面

1.6-20と1.6-55を同じ文のまま残すと、所有、支配、権利行使の資格が同時に始まると誤読される。

### 英文の説明案

Record separately when D owns a claim, when D can license it without breach or payment, and when D can enforce it. Apply the control test to §2.3 and the distinct covenant test to §2.5(b).

### 採否の確認

初日から所有し、半年後に支払条件が外れる例を通す。旧項の時点表現を根拠に独立の遡及効果を加えない。

1.4からの効果比較を1.6からの新規変更件数に入れず、旧項は履歴扱いにする。訂正の完了は管理者が新一覧と照合して判断する。

### 読み合わせ

- 比較元 1.4　§1.5 L91-L100 ・ §8.5 L427-L433
- 草案 1.7　§1.6 L80-L88 ・ §1.7 L90-L101 ・ §2.3 L182-L207 ・ §2.5 L218-L257
- 短縮試案　§1.6 L50-L58 ・ §1.7 L60-L70 ・ §2.3 L149-L174 ・ §2.5 L185-L224
- 審査の観点　新規基準 3　重大な曖昧さ
- 資料　E110 L67

主条 §1.6 は草案 96 語、短縮試案 91 語（-5 語）。 条番号を除く空白区切り。法的な同等性は未判定。

## RDX17-0009　人格権の不行使と放棄で主語を混ぜない

### 確認する場面

1.5-8と1.6-3を整理する際に、§2.5(c)の目的語を§2.6の放棄と同じ表現に言い換えるおそれがある。

### 英文の説明案

Section 2.5(c) describes what the Dedicator promises not to assert, exercise, authorise or assist. Section 2.6 identifies whose Moral Rights the Dedicator waives. Neither statement supplies another author’s consent.

### 採否の確認

共著者の独自行使と献呈者がそれを援助する場合を分ける。§6.3の虚偽表示と§6.1の留保を落とさない。

1.4からの効果比較を1.6からの新規変更件数に入れず、旧項は履歴扱いにする。訂正の完了は管理者が新一覧と照合して判断する。

### 読み合わせ

- 比較元 1.4　§12.1 L535-L536 ・ §12.2 L538-L546
- 草案 1.7　§2.5 L218-L257 ・ §2.6 L259-L267 ・ §6.1 L401-L407 ・ §6.3 L414-L418
- 短縮試案　§2.5 L185-L224 ・ §2.6 L226-L234 ・ §6.1 L364-L370 ・ §6.3 L376-L380
- 審査の観点　OSD 3　派生物
- 資料　E110 L67

主条 §2.5 は草案 382 語、短縮試案 377 語（-5 語）。 条番号を除く空白区切り。法的な同等性は未判定。

## RDX17-0010　取得頻度の上限と指定クライアントを切り分ける

### 確認する場面

1.6-90にある取得手段の例外は§5.5(b)にない。1.6-91の方向も1.4を基準に読み直す必要がある。

### 英文の説明案

Against 1.4, allowing a rate-only term can narrow recipient protection. Section 5.5(b) does not add a general exception for the technical means of obtaining a supplied copy. The subsequent use of the copy is separate.

### 採否の確認

毎分10回だけの上限に専用アプリの指定を加えた場合、後者を同じ例外で正当化しない。1.5からの向きを転用しない。

1.4からの効果比較を1.6からの新規変更件数に入れず、旧項は履歴扱いにする。訂正の完了は管理者が新一覧と照合して判断する。

### 読み合わせ

- 比較元 1.4　§5.2 L280-L322
- 草案 1.7　§5.5 L376-L384 ・ §5.6 L386-L397 ・ §5.1 L330-L334
- 短縮試案　§5.5 L339-L347 ・ §5.6 L349-L360 ・ §5.1 L294-L298
- 審査の観点　OSD 10　技術中立性
- 資料　E111 L68

主条 §5.5 は草案 77 語、短縮試案 75 語（-2 語）。 条番号を除く空白区切り。法的な同等性は未判定。

## RDX17-0011　先行契約の条番号を2.5(b)に固定

### 確認する場面

1.6-54は特許援助の例外を§2.5(d)と指した。実際には(b)であり、(d)は別の請求を扱う。

### 英文の説明案

The earlier-contract qualification belongs to §2.5(b). Use the contract as it stood when the Dedicator applied the Dedication. Section 2.5(d) is not the citation for patent assistance.

### 採否の確認

適用前の契約と適用後に追加された協力条項を分ける。該当文の直前が(b)、直後が(c)であることを確認する。

1.4からの効果比較を1.6からの新規変更件数に入れず、旧項は履歴扱いにする。訂正の完了は管理者が新一覧と照合して判断する。

### 読み合わせ

- 比較元 1.4　§8.6 L435-L443
- 草案 1.7　§2.5 L218-L257 ・ §2.3 L182-L207
- 短縮試案　§2.5 L185-L224 ・ §2.3 L149-L174
- 審査の観点　新規基準 4　文法と明瞭さ
- 資料　E111 L68

主条 §2.5 は草案 382 語、短縮試案 377 語（-5 語）。 条番号を除く空白区切り。法的な同等性は未判定。

## RDX17-0012　8.1冒頭の独自の留保を明記

### 確認する場面

1.6-91の説明では§8.1に固有の法令上の限度が見えない。

### 英文の説明案

Section 8.1 states its own legal limit at the start. Section 2.7 supplies a general rule as well. The disclaimer preserves §5.3 and the reliance invited in §7.1 without guaranteeing effectiveness.

### 採否の確認

§2.7への参照を隠しても§8.1の留保を指せること。依拠の招請と効力保証を区別する。

1.4からの効果比較を1.6からの新規変更件数に入れず、旧項は履歴扱いにする。訂正の完了は管理者が新一覧と照合して判断する。

### 読み合わせ

- 比較元 1.4　§13.1 L569-L572 ・ §13.2 L574-L577
- 草案 1.7　§8.1 L485-L494 ・ §2.7 L269-L274 ・ §5.3 L350-L352 ・ §7.1 L432-L435
- 短縮試案　§8.1 L446-L455 ・ §2.7 L236-L241 ・ §5.3 L314-L316 ・ §7.1 L394-L397
- 審査の観点　新規基準 4　文法と明瞭さ
- 資料　E111 L68

主条 §8.1 は草案 106 語、短縮試案 100 語（-6 語）。 条番号を除く空白区切り。法的な同等性は未判定。

## RDX17-0013　特許権者への援助を許す境界を説明

### 確認する場面

1.6-41の説明だけでは、所有を伴わない行使権限と契約上の義務を両方確認できない。

### 英文の説明案

Under §2.5(b), D may assist the owner where D can enforce the claim but does not own it, only as required by the pre-application contract as it then stood. This exception is not permission for D to assert its own claim.

### 採否の確認

任意の援助、自ら所有する請求項、適用後の契約拡張を各一件除外。§8.2(c)の責任の例外を別項で読む。

1.4からの効果比較を1.6からの新規変更件数に入れず、旧項は履歴扱いにする。訂正の完了は管理者が新一覧と照合して判断する。

### 読み合わせ

- 比較元 1.4　§8.6 L435-L443
- 草案 1.7　§2.5 L218-L257 ・ §1.7 L90-L101 ・ §8.2 L496-L512
- 短縮試案　§2.5 L185-L224 ・ §1.7 L60-L70 ・ §8.2 L457-L473
- 審査の観点　新規基準 3　重大な曖昧さ
- 資料　E111 L68

主条 §2.5 は草案 382 語、短縮試案 377 語（-5 語）。 条番号を除く空白区切り。法的な同等性は未判定。

## RDX17-0014　徴収団体と献呈者の請求を分ける

### 確認する場面

先に管理団体へ委託した利用料を、献呈者の直接徴収放棄だけでゼロと見積もる危険がある。

### 英文の説明案

Identify the organisation, material and rights. D waives direct collection to the extent possible. Earlier management rights can remain, so this does not establish that every third-party charge disappears.

### 採否の確認

先行委託が継続する例で団体欄を残す。Dの同意による条件変更と同意なしの変更を比較し、未解決事項として表示する。

差を主張する場合は比較元の条と変更対象の条を対で記録し、外部法が決める点を切り分ける。

### 読み合わせ

- 比較元 1.4　§3.2 L210-L214 ・ §5.1 L268-L278
- 草案 1.7　§2.5 L218-L257 ・ §2.1 L153-L165 ・ §6.1 L401-L407
- 短縮試案　§2.5 L185-L224 ・ §2.1 L122-L133 ・ §6.1 L364-L370
- 審査の観点　OSD 1　自由な再頒布
- 資料　E107 L64

主条 §2.5 は草案 382 語、短縮試案 377 語（-5 語）。 条番号を除く空白区切り。法的な同等性は未判定。

## RDX17-0015　条件付きの再許諾を過大に説明しない

### 確認する場面

上流で通知保持の義務がある素材を含む。権利の定義を明らかにしたことから無条件の再許諾まで導けるか。

### 英文の説明案

Sections 2.1 and 2.2 address rights held under licence in different ways. Do not infer that upstream notice conditions disappear. Conditional sublicensing still merits separate review under LH-135.

### 採否の確認

E108の処理とLH-135の留保を別々に記録。上流の原権利者をDと取り違えず、再許諾が何もない読みも残す。

差を主張する場合は比較元の条と変更対象の条を対で記録し、外部法が決める点を切り分ける。

### 読み合わせ

- 比較元 1.4　§2.7 L184-L188 ・ §4.1 L222-L224
- 草案 1.7　§2.1 L153-L165 ・ §2.2 L167-L180 ・ §6.1 L401-L407
- 短縮試案　§2.1 L122-L133 ・ §2.2 L135-L147 ・ §6.1 L364-L370
- 審査の観点　OSD 7　許諾の伝達
- 資料　E108 L65

主条 §2.1 は草案 139 語、短縮試案 134 語（-5 語）。 条番号を除く空白区切り。法的な同等性は未判定。

## RDX17-0016　重大過失の責任について比較元を明示

### 確認する場面

責任制限が法令上許されると仮定した場合、1.4の例外と1.7草案の列挙の違いが表に表れるか。

### 英文の説明案

In §8.2(a), fraud, wilful misconduct and gross negligence are listed independently of the mandatory-law floor in (b). The death and personal injury limb specifies negligence. Compare the qualifier in 1.4 §14.1.

### 採否の確認

責任制限を許す仮定と許さない仮定で比較し、傷害の修飾範囲を誤って詐欺に掛けない。

差を主張する場合は比較元の条と変更対象の条を対で記録し、外部法が決める点を切り分ける。

### 読み合わせ

- 比較元 1.4　§14.1 L585-L592 ・ §14.2 L594-L599
- 草案 1.7　§8.2 L496-L512 ・ §8.1 L485-L494
- 短縮試案　§8.2 L457-L473 ・ §8.1 L446-L455
- 審査の観点　新規基準 2　許諾者への構造的優遇
- 資料　1.6の審査記録 L71-L72

主条 §8.2 は草案 143 語、短縮試案 143 語（+0 語）。 条番号を除く空白区切り。法的な同等性は未判定。

## RDX17-0017　派生物の頒布と集合物の頒布を二段で実証

### 確認する場面

翻訳、ライブラリを改造した派生物、未改変のツール集で頒布動詞の目的語がそろうか。

### 英文の説明案

Preparation is explicit in §2.2. For distribution, identify the adaptation or collection under §4.3. A derivative falling outside both descriptions is a question to resolve before claiming complete coverage.

### 採否の確認

派生物であってadaptationでもcollectionでもない反例を求め、成立するならOSD 3の肯定判断を保留。解釈準則だけで埋めない。

残す読みと変更する読みを両方記す。既存の判断を更新するには、文言か根拠がどこで変わったかを併記する。

### 読み合わせ

- 比較元 1.4　§4.2 L226-L232 ・ §4.5 L248-L255
- 草案 1.7　§2.2 L167-L180 ・ §4.3 L317-L321 ・ §1.2 L57-L59
- 短縮試案　§2.2 L135-L147 ・ §4.3 L282-L286 ・ §1.2 L28-L30
- 審査の観点　OSD 3　派生物
- 資料　LH-52 L89

主条 §2.2 は草案 149 語、短縮試案 142 語（-7 語）。 条番号を除く空白区切り。法的な同等性は未判定。

## RDX17-0018　守秘下の寄稿の時系列を別々に記録

### 確認する場面

1日提出、2日部分除外、3日収録公開。提出という名詞が実際の送信とみなし時点を行き来する。

### 英文の説明案

For §10.2, test the trial’s reference to the time a contribution is submitted against the deemed date in §10.4. Track the actual sending date separately for the rights and transfer questions.

### 採否の確認

1日を採る読みと3日を採る読みで2日の通知が間に合うかを示す。3日に収録されない対照例では発動を仮定しない。

残す読みと変更する読みを両方記す。既存の判断を更新するには、文言か根拠がどこで変わったかを併記する。

### 読み合わせ

- 比較元 1.4　§2.6 L168-L182 ・ §16.2 L648-L661
- 草案 1.7　§10.2 L556-L586 ・ §10.4 L592-L620 ・ §7.5 L468-L475
- 短縮試案　§10.2 L514-L543 ・ §10.4 L549-L577 ・ §7.5 L429-L436
- 審査の観点　新規基準 3　重大な曖昧さ
- 資料　LH-139 L115

主条 §10.2 は草案 364 語、短縮試案 355 語（-9 語）。 条番号を除く空白区切り。法的な同等性は未判定。

## RDX17-0019　許諾を受けた人が共有者でない場合を残す

### 確認する場面

共有者全員が適用していても古いライセンシーが適用していない。holderとco-ownerの違いが放棄の終期を変え得る。

### 英文の説明案

Changing both occurrences to co-owner can remove a reading that keeps the surrender exception open. Test the transferee and the other holders separately. The independent licence remains a separate route.

### 採否の確認

語数差がゼロでも効果同一と書かない。持分移転先と終了条件を両方比較し、独占的許諾の扱いを留保する。

残す読みと変更する読みを両方記す。既存の判断を更新するには、文言か根拠がどこで変わったかを併記する。

### 読み合わせ

- 比較元 1.4　§3.1 L205-L208 ・ §4.4 L242-L246
- 草案 1.7　§2.1 L153-L165 ・ §2.2 L167-L180 ・ §2.7 L269-L274 ・ §7.2 L437-L457
- 短縮試案　§2.1 L122-L133 ・ §2.2 L135-L147 ・ §2.7 L236-L241 ・ §7.2 L399-L418
- 審査の観点　新規基準 5　適用の全形態
- 資料　LH-140 L117

主条 §2.1 は草案 139 語、短縮試案 134 語（-5 語）。 条番号を除く空白区切り。法的な同等性は未判定。

## RDX17-0020　先行する独占的な人格的利益の許諾を別掲

### 確認する場面

献呈前に別の人が排他的な請求権限を得た。団体向けの例外を人格的利益にも当然に流用してよいか。

### 英文の説明案

An earlier exclusive arrangement can complicate the promise not to assist claims held through D. The collective-management text of §2.5(a) does not itself resolve §2.5(d). This is not a grant of privacy rights.

### 採否の確認

先行契約の履行と新しい援助を区別する。識別義務を新設する選択肢は効果を足すため別版候補とする。

残す読みと変更する読みを両方記す。既存の判断を更新するには、文言か根拠がどこで変わったかを併記する。

### 読み合わせ

- 比較元 1.4　§5.2 L280-L322 ・ §11.4 L519-L530
- 草案 1.7　§2.5 L218-L257 ・ §6.4 L420-L425 ・ §8.2 L496-L512
- 短縮試案　§2.5 L185-L224 ・ §6.4 L382-L387 ・ §8.2 L457-L473
- 審査の観点　新規基準 6　現時点での履行可能性
- 資料　LH-141 L119

主条 §2.5 は草案 382 語、短縮試案 377 語（-5 語）。 条番号を除く空白区切り。法的な同等性は未判定。

## RDX17-0021　送信前に必要な二つの告知を独立文にする

### 確認する場面

関係節が連続し、受信後の自動返信と事前の告知を取り違えやすい。

### 草案からの部分置換案（-7 語）

元の英文

> with a notice, shown, where the material is submitted, to the person submitting it before it is submitted, that states that material submitted for inclusion is dedicated under this Dedication and that this includes its patent licence.

候補

> with the following notice. The notice, shown to the submitter at the submission point before submission, states that this Dedication, including its patent licence, applies to material submitted for inclusion.

単独置換の試算は本文 5,388 語。上限 5,644 語。空白を正規化して§1.11内の一箇所だけを対象にする。

### 採否の確認

試案よりも時点を前に出す。独立文が定義要件から外れ、単なる運営上の推奨と読める場合は見送る。招待制で代理人が送る例も試す。

短縮試案でもこの範囲は一致する。前後の修正を併読する。効果差があれば同義の短縮として扱わない。

### 読み合わせ

- 比較元 1.4　§1.9 L121-L128 ・ §2.6 L168-L182
- 草案 1.7　§1.11 L122-L136 ・ §10.4 L592-L620
- 短縮試案　§1.11 L91-L105 ・ §10.4 L549-L577
- 審査の観点　新規基準 6　現時点での履行可能性
- 資料　語数上限 L43

主条 §1.11 は草案 185 語、短縮試案 181 語（-4 語）。 条番号を除く空白区切り。法的な同等性は未判定。

## RDX17-0022　各素材に適用した時刻を先に示す

### 確認する場面

途中で追加したファイルの日付を初期一括公開の日付に吸収する余地を減らす。

### 草案からの部分置換案（-4 語）

元の英文

> A time stated by reference to applying this Dedication is, as to any material, the time the Dedicator applied it to that material.

候補

> For any material, references to the time of application mean when the Dedicator applied this Dedication to that material.

単独置換の試算は本文 5,391 語。上限 5,644 語。空白を正規化して§1.12内の一箇所だけを対象にする。

### 採否の確認

基準時が期間の算定にも及ぶか読む。守秘提出のみなし時点や共同献呈者ごとの時点が一つに潰れるなら原文を残す。

短縮試案でもこの範囲は一致する。前後の修正を併読する。効果差があれば同義の短縮として扱わない。

### 読み合わせ

- 比較元 1.4　§2.1 L140-L141 ・ §16.2 L648-L661
- 草案 1.7　§1.12 L138-L146 ・ §10.2 L556-L586 ・ §10.4 L592-L620
- 短縮試案　§1.12 L107-L115 ・ §10.2 L514-L543 ・ §10.4 L549-L577
- 審査の観点　新規基準 3　重大な曖昧さ
- 資料　語数上限 L43

主条 §1.12 は草案 98 語、短縮試案 97 語（-1 語）。 条番号を除く空白区切り。法的な同等性は未判定。

## RDX17-0023　共同所有と支配を後日の権利にも結び直す

### 確認する場面

所有を失った請求項の残存と、後から登録になった請求項の定義を分割して読めるようにする。

### 草案からの部分置換案（-9 語）

元の英文

> A claim that the Dedicator owns, solely or jointly, when the Dedicator applies this Dedication or at any later time remains a Patent Claim after the Dedicator ceases to own it, and a claim of a patent later granted on an application that the Dedicator owned or controlled at such a time is a Patent Claim.

候補

> A claim owned solely or jointly by the Dedicator at application of this Dedication or later remains a Patent Claim after the Dedicator ceases to own it. Patent Claims also include claims of patents later granted on applications the Dedicator owned or controlled at any such time.

単独置換の試算は本文 5,386 語。上限 5,644 語。空白を正規化して§1.7内の一箇所だけを対象にする。

### 採否の確認

後日の取得を含む任意の時刻と「二時点」だけを取る読みを比較。特許出願日と献呈時点が同じ日だと読めれば採用しない。

短縮試案では置換元が既に変化している。両案は併用せず、条全体でどちらを採るか決める。効果差があれば同義の短縮として扱わない。

### 読み合わせ

- 比較元 1.4　§8.5 L427-L433
- 草案 1.7　§1.7 L90-L101 ・ §2.3 L182-L207 ・ §2.5 L218-L257
- 短縮試案　§1.7 L60-L70 ・ §2.3 L149-L174 ・ §2.5 L185-L224
- 審査の観点　新規基準 3　重大な曖昧さ
- 資料　語数上限 L43

主条 §1.7 は草案 144 語、短縮試案 138 語（-6 語）。 条番号を除く空白区切り。法的な同等性は未判定。

## RDX17-0024　寄稿だけで適用した場合の比較時点を独立文にする

### 確認する場面

未採用なら送信、採用済みなら初収録という二つの基準日を文末まで待たずに読めるか。

### 草案からの部分置換案（-15 語）

元の英文

> Where the Dedicator applies this Dedication to the Work only as Section 10.4 states, the only material in paragraph (a) with which subject matter in each of the Dedicator's Contributions is combined is the material that Contribution was submitted for inclusion in, taken as it stood when that Contribution was first included in it or, if that Contribution was never included in it, when that Contribution was submitted.

候補

> If the Dedicator applies this Dedication to the Work solely under Section 10.4, paragraph (a) considers subject matter in each of that Dedicator's Contributions alone or combined only with the material that Contribution was submitted for inclusion in. Use its state at first inclusion of that Contribution or, if never included, at submission.

単独置換の試算は本文 5,380 語。上限 5,644 語。空白を正規化して§2.3内の一箇所だけを対象にする。

### 採否の確認

単独実施が排除される読み、組合せ先を投稿先サービスと読む余地、(b)への漏れが一つでもあれば撤回。二つの寄稿が別日に採用された例で比べる。

短縮試案では置換元が既に変化している。両案は併用せず、条全体でどちらを採るか決める。効果差があれば同義の短縮として扱わない。

### 読み合わせ

- 比較元 1.4　§8.1 L388-L395 ・ §2.6 L168-L182
- 草案 1.7　§2.3 L182-L207 ・ §10.4 L592-L620 ・ §1.11 L122-L136
- 短縮試案　§2.3 L149-L174 ・ §10.4 L549-L577 ・ §1.11 L91-L105
- 審査の観点　OSD 3　派生物
- 資料　語数上限 L43

主条 §2.3 は草案 254 語、短縮試案 248 語（-6 語）。 条番号を除く空白区切り。法的な同等性は未判定。

## 使う前に読む注（5 人の読みの「直し」）

元の字は直していない。使うときは、右の行のとおりに読む。全部の読みは [READINGS-2.md](READINGS-2.md)。

| 記号 | 注 |
| :-- | :-- |
| 0001〜0013 | 変更の一覧を条ごとに書き直した（議題 173）ので、13 とも答えが在る（統合） |
| 0021・0022 | 採らない（統合の理由は READINGS-2） |
