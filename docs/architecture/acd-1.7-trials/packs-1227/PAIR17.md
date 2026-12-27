# PAIR17 の手書きの冊（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-27）／元の zip の sha256: `3b63dd462fc659f6…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。どれを採ったかは [READINGS-A.md](READINGS-A.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

## ACD 1.7 ｜ 先に判断する21組

### PAIR17-0001 ｜ 同時に入れても固定値が合わない組合せを明示する

P0 ・ §7.2、§7.5 ・ 1.7-47、1.7-48、1.7-51 ・ N8 ・ Issue ・ PR

#21656 に #21663 を先に積んでも後に積んでも、一覧の正規化値は dae7f70d60be… になり、印の fce50120526d… と違う。両方ともテキスト差分は適用できる。

**提案**　固定案の採否の前に、変更一覧の最終形を一つ選ぶ。#21663 の承継範囲を採るなら、最終形を使って既存手続の開始日と四つの値を改めて確認する。

> Check the proposed pin against the assembled change list. A clean application of both patches leaves a different list, in either order.

**限界**　#21663 の採否は内容で決める。合わない値だけを差し替えて古い起算日を使う根拠にはならない。

**採否の確認**　#21656 単独は一致、#21663 との二件は順序を反転しても一覧だけ不一致と再現する。

### PAIR17-0002 ｜ 比較資料だけを直す場合の検査対象を分ける

P0 ・ §4.4、§10.5 ・ 1.7-32 ・ N4 N8 ・ Issue ・ PR

#21671 は二冊を同時に直す。#21675 が触る比較元は1.0。ファイル名が似ているため、どちらも固定の対象外という扱いになり得る。

**提案**　#21671 を1.4比較の変更と1.0比較の変更に分けて判断する。1.0の側は#21675と一緒に照合し、1.4の側だけを固定対象の変更として扱う。

> Track the two baselines separately. The public-discussion comparison is not the document supplied to the two readers.

**限界**　固定対象外でも1.0比較の正確さは必要。#21675 の生成された写しは今回の四点照合の範囲外。

**採否の確認**　#21656 と #21675 で一致し、#21656 と #21671 で不一致。変更先の二冊を一つのチェック欄にしない。

### PAIR17-0003 ｜ §7.2(c)で行使だけができる人を落とさない

P0 ・ §7.2、§2.5、§2.6 ・ 1.7-48 ・ N3 N4 ・ Issue ・ PR

1.4 §12.4 と草案 §7.2(c) は exercise or enforce の両方を挙げる。1.7-48 は enforce だけを挙げ、#21663 後にもこの差が残る。死後に同意の可否だけを決められる人を例にする。

**提案**　1.7-48 末尾の主語を両方の動詞に合わせる。1.0比較の項50にも同じ確認を行い、1.4では既にあった範囲と新たな範囲を分ける。

> Both texts refer to persons entitled to exercise or enforce Moral Rights after death. Section 7.2(c) also addresses dissolution and the Dedicator’s personal interests as an author. It binds those persons for Sections 2.5(c) and 2.6, which includes the waiver.

**限界**　enforce を広義の総称と読める。行使者の追加そのものを新しい効果だと書くのは誤り。

**採否の確認**　旧§12.4にある consent と covenant を維持し、1.7の waiver への参照、死後と解散後、行使のみの例を説明できる。

### PAIR17-0004 ｜ §8.2(c)の援助例外を列挙された違反に限る

P0 ・ §8.2、§7.6、§10.4、§2.5 ・ 1.7-52、1.7-55、1.7-63 ・ N2 N3 ・ Issue ・ PR

1.7-55 の in breach of the covenants は全ての約束を指すようにも読める。§8.2(c)前段は特定の五条、後段は三条。署名の遅延・識別の漏れだけの損害とは区別する。

**提案**　1.7-55 と1.0比較の項58で前段の列挙を再現し、法が求める援助、単純な不履行、履行命令を別文にする。

> For assertion or exercise, and for authorisation or assistance except as required by law, read the breach against Sections 2.5, 5.1, 5.2, 5.3 and 5.6. The separate breach limb names Sections 3.1, 5.1 and 7.5. An order to perform is addressed independently.

**限界**　この列挙だけで個別の賠償責任は発生しない。(a)(b)の例外も独立。

**採否の確認**　§7.6署名の命令と通常の遅延損害で答えを分け、§5.1が両列にあることを保持する。

### PAIR17-0005 ｜ 守秘下の拒否声明と狭い通知の期限を分ける

P0 ・ §1.11、§10.2、§10.4 ・ 1.7-10、1.7-11、1.7-60、1.7-61、1.7-62 ・ N3 N5 ・ Issue ・ PR

同じ守秘パッチで送信後、収録交付前にファイルの別ライセンス通知と提出者の一部拒否声明が同時に届く。1.7-61だけを読むと両方が自動的に間に合うように読める。

**提案**　1.7-61の期限説明に、§10.4のみなしが名指す先は§10.2であると添える。§1.11の印と§10.4本人の声明には別々の時点と記録場所を残す。

> For the narrower notice, the deferred time is specified for Section 10.2. Do not assume the same extension for every mark in Section 1.11 or every statement in Section 10.4.

**限界**　条全体を一貫して読む反対説があり得る。遅れた声明の失効までは断定しない。

**採否の確認**　送信時、守秘中、外部の独立した一名への初回収録交付の三時点を図示し、二種類の通知を同じ列にしない。

### PAIR17-0006 ｜ 通過しただけの素材を非寄与と決めつけない

P1 ・ §1.11、§10.4、§10.2 ・ 1.7-59、1.7-61、1.7-63 ・ N3 N6 OSD7 ・ Issue ・ PR

他人の通知付き素材を単に取り次いだ人は§10.4冒頭で自分の献呈から外れる。素材自体が§1.11の要件を満たす場合もあり、同条後半の識別契機と一対一で対応しない。

**提案**　当人の適用、素材の寄与資格、収録者の識別という三欄を作る。§10.4後段の列挙に明示的な該当根拠がないときは保留する。

> A forwarding exception for a person does not itself classify the material as a non-Contribution. Identify the separate trigger, if any, for the including Dedicator’s disclosure.

**限界**　取り次ぎがそもそも組込み目的でない場合は別。上流の許諾も消えない。

**採否の確認**　意図して転送、単なる引用、討議専用の明示の三例で、誰の権利とどの表示を調べたかが残る。

### PAIR17-0007 ｜ §2.1と§2.2の only を説明上の仮定に戻す

P1 ・ §1.6、§2.1、§2.2 ・ 1.7-14、1.7-16 ・ N3 N4 ・ Issue ・ PR

1.7-14・16の only under a licence は、草案の has under a licence にない限定。自作部分と上流の別持分を同時に扱う提供者で、権原を人単位で判定しやすい。

**提案**　only を外し、許諾を通じて持つ権利に限った説明とする。旧版での E108 の別読みは残す。

> Apply the limitation to the right the Dedicator has under a licence. Test separately any right held independently, even where both interests concern the same file.

**限界**　二つの権原が同一の権利を対象とする法的扱いは保留。only は典型例の意味だった可能性もある。

**採否の確認**　自作部分を持つだけで上流の制限が消えず、上流条件が自作部分全体にも一律に広がらない。

### PAIR17-0008 ｜ 特許の裏付けを寄与ごとの初収録版で示す

P1 ・ §1.3、§2.3、§10.4 ・ 1.7-18、1.7-19 ・ N3 N5 OSD3 ・ Issue ・ PR

同じ提出者の修正Aを版1、修正Bを版3で採用。組合せ相手は版2で追加された。最新の版だけで確認するとAにもBと同じ相手が存在したように見える。

**提案**　組合せ相手、初収録版、未収録時の送信版、設計・文書・合理的予見の根拠を寄与ごとに記録する。

> For a contribution-only Dedicator, identify the receiving material at each contribution’s first inclusion, or at submission if never included. Keep the ordinary combination test and the separate feature test in paragraph (b).

**限界**　別の直接適用も行う人まで寄与限定に固定しない。#21659 の LH-144 の反対説を残す。

**採否の確認**　例でAの相手は当時範囲外、Bは当時範囲内。未採用の第三件は送信時に戻り、(b)に時点限定を持ち込まない。

### PAIR17-0009 ｜ 請求項の支配と契約上の援助を分ける

P1 ・ §1.7、§1.12、§2.3、§2.5 ・ 1.7-7、1.7-18、1.7-21、1.7-22 ・ N3 N6 ・ Issue ・ PR

権利者への援助を求める旧契約があり、献呈者は行使権だけを持つ。契約を更新して援助範囲を増やすと、増加分まで例外に見える。

**提案**　素材ごとの適用時に存在した契約文、義務の範囲、所有・支配・行使権の三点を記録する。

> Check the assistance duty against the pre-existing contract as it stood at application to this material. The exception concerns specified help to the owner and does not itself grant a patent licence.

**限界**　後の契約でも旧契約の履行を記録しただけの場合がある。新旧の日付だけで排除しない。

**採否の確認**　旧契約の義務、更新で増えた義務、自発的協力を分離し、本人の権利主張と混ぜない。

### PAIR17-0010 ｜ 直接の許諾と受益者の地位を分離する

P1 ・ §1.4、§2.4、§7.4 ・ 1.7-4、1.7-20、1.7-49、1.7-50 ・ N3 OSD7 ・ Issue ・ PR

予定利用者がまだ何も受領していないとき、§2.4の直接許諾と§7.4の列挙が異なる。製品を間接取得した者を同じ未受領者にすると逆方向の誤りになる。

**提案**　直接許諾と約束を援用する受益者の欄を分ける。製品についてはどの§2.3行為から生じたかも求める。

> Direct licensing under Section 2.4 does not require prior receipt. For Section 7.4, identify receipt of Covered Material or acquisition of a thing made by a described act, including indirect acquisition.

**限界**　§7.4に明記されない者の全救済を否定する読みは避ける。

**採否の確認**　受領なし、結果の受領、間接取得の三例で許諾の欄を不用意に反転させない。

### PAIR17-0011 ｜ 虚偽表示の例外が他の条へ届く道を示す

P1 ・ §5.2、§5.4、§6.3、§6.5 ・ 1.7-36、1.7-37、1.7-44 ・ N3 OSD4 ・ Issue ・ PR

1.7-44 は§6.3が直接名指す三か所を示す。表示情報の改変と契約上の禁止には§5.2と§5.4(b)からも同じ表現への参照がある。

**提案**　1.7-44 から項36・37へ二本の参照を加え、帰属省略、既存通知の保持、虚偽の推薦を作る書換えを区別する。

> Section 6.3 names three provisions directly. Sections 5.2 and 5.4(b) also refer back to the representation it describes. See items 1.7-36 and 1.7-37.

**限界**　全許諾が取り消されるという意味にしない。省略だけの事例に虚偽表示の判断を広げない。

**採否の確認**　著者表示を消しただけの例と、推薦を捏造した例で§5.2の確認を分ける。

### PAIR17-0012 ｜ 共同保有の例外の終了を権利単位で示す

P1 ・ §1.6、§2.1、§2.2、§2.7、§7.2 ・ 1.7-14、1.7-15 ・ N3 N5 ・ Issue ・ PR

コードの共有者全員は適用済み、同梱DBの共有者一人は未拘束。持分の帰属先が別の共有者になる場合に、一方の例外終了を全体へ広げる危険がある。

**提案**　持分ごとに他の共有者全員の適用又は拘束を確認する。一般規則、持分の例外、許諾の独立性を分けて説明する。

> The count is per right. Satisfying it for the code does not settle a database share. Section 2.2 supplies an independent licence route, subject to its own scope.

**限界**　独占ライセンスが共有に当たるか、ある法域で持分が誰に移るかは条文だけからは決められない。

**採否の確認**　二権利の判定を別々に記録し、放棄の完成や公有化をテスト結果と呼ばない。

### PAIR17-0013 ｜ 取得頻度と利用回数の境界を反例で示す

P1 ・ §5.1、§5.5、§5.6 ・ 1.7-39、1.7-40、1.7-41 ・ OSD1 OSD6 OSD10 N3 ・ Issue ・ PR

サービスがコピーを返し、一時間あたりの取得数を定める場合と、取得後の実行回数を定める場合で対象が変わる。#21659 の LH-146 が残す未決点もある。

**提案**　取得頻度だけの明文、実行回数、複合条件、文面のないサーバー設定を四行で示す。

> The exception names a term limiting only the rate of obtaining a copy. A cap on executions after receipt addresses a different act. A server setting without an expressed term needs separate analysis.

**限界**　最低速度や実質的な拒絶に当たる限界値を創作しない。

**採否の確認**　実行制限や複合条項を頻度だけの例外として通さず、実装だけの例は保留にする。

### PAIR17-0014 ｜ 第三者の権利と管理団体の表示を混ぜない

P1 ・ §1.12、§2.5、§6.1 ・ 1.7-21、1.7-23 ・ N3 N6 OSD1 ・ Issue ・ PR

同一団体が二つの素材を管理する。一方だけが適用前の委託で、改定への同意も異なる。団体名だけの説明ではどの素材を誰が請求できるかが分からない。

**提案**　素材、権利、団体、適用時点を一行で関連付ける。約款変更と本人の同意を別列にし、不明なら保留する。

> Name the organisation, affected material and rights together. Separate the Dedicator’s waiver of direct collection to the extent possible from the organisation’s own position.

**限界**　団体名等の識別と、その例外が改定後も続くかは別問題。管理団体の権利が消えたと書かない。

**採否の確認**　同意のない改定と同意した改定で、識別の記録を失わず例外の検討だけを切り替える。

### PAIR17-0015 ｜ 実演家の人格権に関する方向ラベルを限定する

P1 ・ §1.5、§1.6、§2.5、§2.6 ・ 1.7-5、1.7-24 ・ N3 N5 ・ Issue ・ PR

#21656 の項5は E92 の別読みも記す一方、見出しは広がる方向。旧版で既に Covered Rights に含まれた読みでは手段が置き換わり、常に利益が増えたとはいえない。

**提案**　方向の前提を明記し、旧版に含まれなかった場合と含まれた場合を二行にする。

> The wider reading assumes the former text left these performer interests out. On E92’s alternative reading the legal route changes, and the relative protection needs separate assessment.

**限界**　#21656 が別読み自体を既に記した点を認める。追加する価値は方向ラベルの読み違い防止に限る。

**採否の確認**　E92の両枝に対して、ライセンスと放棄・同意・不行使のどれが根拠かを説明できる。

### PAIR17-0016 ｜ 提供者の法的立場が変わるときに料金を再検討する

P1 ・ §1.3、§5.4、§5.5、§7.2、§9.1 ・ 1.7-28、1.7-38、1.7-47、1.7-48、1.7-57 ・ OSD1 N2 N3 ・ Issue ・ PR

買収後の配布者は§7.2で拘束されても自動で献呈者にはならない。§5.4(c)の複製代の例外を受け継ぐかで販売の説明が変わる。

**提案**　#21659 LH-145 の二説に、通常の再配布者、献呈者、拘束される承継人の比較を付ける。

> An ordinary redistributor, the original Dedicator and a bound successor are different cases. If the last sells copies it supplies, does the exception travel with the covenant or stay personal to the Dedicator?

**限界**　代金取得の全面的禁止とも全面的許可とも決めない。法的確認を要する販売例として残す。

**採否の確認**　誰が何を販売したかを明記し、承継人の事例が未解決のまま全変種に適合すると断言しない。

### PAIR17-0017 ｜ 短い既存ライセンスで足りる条件を先に書く

P1 ・ §2.1、§2.2、§2.3、§2.7、§4.1、§4.2 ・ 1.7-18、1.7-19、1.7-29、1.7-30 ・ N7 ・ Issue ・ PR

条件を課さない配布だけなら0BSD、MIT-0、Unlicenseでも目的を満たせる可能性がある。用語の違いだけでは新規性を説明できない。

**提案**　比較対象に同じソフトウェア事例を当て、モデル中の特徴に関する明示の特許許諾が実際の採用判断を変えるかを聞く。

> If the project only needs permission to redistribute code without carrying notices, a short existing licence may suffice. What changes when the claimed feature is learned from the code and survives only in parameters?

**限界**　既存の文面に明文がないことから黙示の許諾もないとは推定しない。実例がなければ仮説と記す。

**採否の確認**　既存案で十分なケースと残る必要性を一つずつ示し、差が採用に影響しないなら主張を弱める。

### PAIR17-0018 ｜ 特許条項を持つ既存案への反証条件を決める

P1 ・ §1.8、§2.3、§2.4、§4.1、§4.2 ・ 1.7-8、1.7-18、1.7-19、1.7-20、1.7-29 ・ N7 N3 ・ Issue ・ PR

UPL、Blue Oak、BSD+Patent、Apacheには明文の特許条項がある。「特許を明記」だけではこれらとの差にならない。

**提案**　同じ実施例で、特許の対象、再配布時の表示、訴訟に伴う終了、学習した特徴の到達点を切り分ける。

> Compare a downstream model that does not contain a copy of the program. Identify the infringing feature and the grantor’s control. If a single approved text already supplies the needed result on acceptable terms, narrow the gap claim.

**限界**　既存の方が広い許諾を与える可能性も書く。併用できる別の契約が同等かも問いとして残す。

**採否の確認**　同じ例で既存案を優先する条件と、草案側の対象外となる単なる評価利用の両方を示す。

### PAIR17-0019 ｜ ソースの入手可能性と開示義務を切り分ける

P1 ・ §1.2、§2.2、§4.2、§4.3 ・ 1.7-1、1.7-17、1.7-30、1.7-31 ・ OSD2 OSD3 OSD4 ・ Issue ・ PR

ソースを公開する契約義務がないという説明だけでは、実際に編集可能なソースが手に入るかは分からない。

**提案**　提出を検討する場合の例示ソフトウェアについて、編集用原本、ビルド方法、バイナリとの対応、改変配布の可否を別欄にする。

> For the example release, identify the preferred source for modification and the binary it builds. Section 2.2 permits distribution of both forms and of adaptations. Section 4.2 does not compel every recipient to disclose source.

**限界**　作品全般や学習重みの公開基準をこのソフトウェア事例から導かない。

**採否の確認**　実在する1.7採用例が確認できるまで欄は未確認とし、1.6適用先を1.7事例にしない。

### PAIR17-0020 ｜ 投稿時の表示をソフトウェア受領の条件と混同しない

P1 ・ §1.11、§2.4、§4.2、§10.4 ・ 1.7-10、1.7-20、1.7-30、1.7-62、1.7-63 ・ OSD5 OSD6 OSD7 OSD9 OSD10 ・ Issue ・ PR

投稿画面の事前表示を受領時の同意操作と誤認すると、非対話的なミラーや別ソフトウェア同梱時の説明が誤る。

**提案**　受領者、組込みを申し出る者、採用する献呈者の三つの行為を分け、ブラウザーを使わない受領例も示す。

> A mirror user need not submit anything. The notice in Section 1.11 concerns intentional inbound submissions. Ordinary receipt does not turn neighbouring software into a contribution or its distributor into a Dedicator.

**限界**　未表示の寄与元から必要な許諾が確保されたとは限らない。§4.2の法が承諾を要求する場合の説明も残す。

**採否の確認**　閲覧、同梱、提出、採用を一件ずつ分類し、提出要件を受領者全員に課さない。

### PAIR17-0021 ｜ 審査に出す版の証拠だけを提出記録へ移す

P1 ・ §10.1、§10.3、§10.7 ・ 1.7-58 ・ N1 N6 N8 ・ Issue ・ PR

現行適用、過去の討議、提出候補、検討草案を一行で扱うと、使用実績・法的レビュー・提出状態が混ざる。

**提案**　版ごとに、適用の証拠、法的レビューの有無、提出者の確認、比較の基準日を保持する。1.7用の文書は内部検討用と表示する。

> The repository applies 1.6. Version 1.4 remains the target identified in this snapshot. Version 1.7 is a draft with no legal review reported. Neither a test run nor an AI review establishes adoption or approval.

**限界**　固定や内部の合格でも提出候補を切り替えない。提出の判断と実行は本資料の対象外。

**採否の確認**　1.0の討議と正式審査を分け、1.7で未確認の使用実績・第三者意見・連絡先を推測で埋めない。

## 1.4比較の一覧に対する英文の部分修正候補

対象は LICENSES/CHANGES-ACD-1.7.txt の説明だけ。以下は優先提案5組の具体化で、集計に重ねていない。草案の条文、公式判断、採用済みの変更ではない。採る場合は最終形のレビューと固定手続が必要になる。提示した箇所以外は維持する。

機械照合用データには空白を畳んだ現状の抜粋と変更案を収録した。現状の抜粋はリポジトリにある文面。英語は改行を付け直す前の案。基準版に対して6か所すべての現状文を各項の中で一意に照合し、4件の並行PRの組合せでも同じか確認した。文意の妥当性は別途判断する。

### 1.7-48 ｜ PAIR17-0003

1.4 §12.4 が既に列挙していた行使と執行を、1.7で初めて導入したと読ませない。#21663 の別の追加事項は残す。

**現状の抜粋**

> Those who may enforce the Dedicator's Moral Rights in the Work, or its personal interests as an author, after its dissolution as well as after its death, are bound however their entitlement arose, for Sections 2.5(c) and 2.6.

**変更案**

> Both texts name persons entitled to exercise or enforce Moral Rights in the Work after death. Section 7.2(c) expressly covers dissolution too, includes protection of the Dedicator’s personal interests as an author, and applies however the entitlement arose. It binds these persons for Sections 2.5(c) and 2.6, including the waiver in Section 2.6. ACD-1.4 Section 12.4 named the covenant and consent.

### 1.7-55 ｜ PAIR17-0004

前段の主張・行使と、後段の違反一般を混ぜない。旧版§14.2の主張・行使の例外との対応を再確認する。

**現状の抜粋**

> Also outside it are authorising or assisting another person to assert a claim or exercise a right in breach of the covenants, other than as the law requires, breaches of the promises of Sections 3.1, 5.1, and 7.5, and any order to perform a covenant or undertaking.

**変更案**

> Section 8.2(c) addresses asserting a claim or exercising a right in breach of Section 2.5, 5.1, 5.2, 5.3, or 5.6. It also covers authorising or assisting another person to do either in breach of those provisions, except as required by law. Breaches of covenants in Sections 3.1, 5.1, and 7.5 are separately listed. The limit does not cover an order to perform a covenant or undertaking.

### 1.7-61 ｜ PAIR17-0005

同時点を含むことを示し、別の拒否声明に対しては解釈の余地を残す。

**現状の抜粋**

> until it is made available, a narrower notice placed by or for that person can still put part of it under other terms.

**変更案**

> a narrower notice placed by or for that person no later than that first qualifying availability can still put part of it under other terms. The deferred submission time is stated for Section 10.2. The text does not expressly extend it to the marks in Section 1.11 or the statements in Section 10.4.

### 1.7-14 ｜ PAIR17-0007

ライセンス由来の権利を示す限定を本文と一致させる。

**現状の抜粋**

> a right the Dedicator has only under a licence from someone else

**変更案**

> a right the Dedicator has under a licence from someone else

### 1.7-16 ｜ PAIR17-0007

項14と揃え、本人が別の権原を持つ場合を勝手に処理しない。

**現状の抜粋**

> Where the Dedicator has a Covered Right only under a licence from someone else,

**変更案**

> As to a Covered Right the Dedicator has under a licence from someone else,

### 1.7-44 ｜ PAIR17-0011

§6.3からの直接の除外と、§5.2等からの参照を区別する。

**現状の抜粋**

> What a false representation falls outside of is named: Sections 2.5(c), 2.5(d), and 2.6, and not the whole Dedication.

**変更案**

> Section 6.3 directly excludes such a false representation from Sections 2.5(c), 2.5(d), and 2.6. Sections 5.2 and 5.4(b) also refer to it (items 1.7-36 and 1.7-37). The text does not make the representation grounds for losing every permission.

## 固定案と並行修正 ｜ 適用順を変えても残る差

**判断点**　[#21656](https://github.com/yutapr0117-design/portfolio/pull/21656) の提案した印は、同PRの変更一覧に対応する。[#21663](https://github.com/yutapr0117-design/portfolio/pull/21663) と [#21671](https://github.com/yutapr0117-design/portfolio/pull/21671) は同じ一覧を編集する。採る案を決めてから、実際の一覧と固定の印を照合する必要がある。

### 確認できた範囲

[基準コミット](https://github.com/yutapr0117-design/portfolio/tree/4d813b04817737801f7c49f1a682f70b966763be)の [固定手順](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-GATE.md) は印が pending、結果が none。4件は照合時にいずれも未マージ。#21656 の日付はPR内の提案で、main で正式に期間が始まったかは別の判断となる。

| #21656 に追加するPR | 一覧の正規化値の先頭12桁 | 提案の印と比較 | 判断材料 |
| --- | --- | --- | --- |
| なし | fce50120526d | 一致 | #21656 本来の組合せ |
| #21675 | fce50120526d | 一致 | 1.0との比較だけが動く |
| #21663、または #21663 と #21675 | dae7f70d60be | 一覧だけ不一致 | 移転対象と承継人の説明を採るか |
| #21671、または #21671 と #21675 | 8b6c59fb1dfb | 一覧だけ不一致 | 旧版の表現と文書の配布範囲を追記するか |
| #21663 と #21671、または更に #21675 | 21edd4207f5d | 一覧だけ不一致 | 両修正を同時に採る場合 |

#21656 がない8通りは全て pending。全16通りに対して空集合を含む65通りの適用順を調べた。各組合せ内では全順序で同じファイル内容になった。#21656 がある8通りは2通りが一致、6通りが不一致。草案本文・門の規則・読み手への指示の照合値は変わらなかった。数値全体では、変更一覧の空白正規化後の値とファイルのバイト値を分けて記録した。

### 取り込み方を決める

- 承継人の対象が欠けていると判断する場合は、#21663 の1.4比較側を評価する。その上で PAIR17-0003 の「行使」の表現も確認する。現在の印を使い回すと、先に取り込んでも値は一致しない。
- 1.0比較だけを直す場合は [#21675](https://github.com/yutapr0117-design/portfolio/pull/21675) と、必要な1.0側の箇所を切り分ける。#21663・#21671 双方のファイルを丸ごと固定対象外に分類しない。
- 一覧を変更して採用するなら、結果の有無を先に調べ、既存手続に従って固定と7日間の扱いを決める。ここにある値を印に手で移さない。公式の読みが済んでいた場合の再読を勧める資料ではない。

### 再現

```bash
python3 checks/replay.py /path/to/portfolio
```

基準コミットの作業ツリーを読み、4ファイルのバイト一致を先に検査する。手元に基準版がない場合も 記録した16行 はそのまま読める。

作成時は GitHub のファイルとPR差分を取得し、該当する LICENSES 内の差分を一時コピーに対して各順序で git apply --check、git apply の順で実行した。単独適用では差分に載った変更後blobの接頭辞にも照合した。再現用スクリプトは 照合用の抜粋 を読み、同じ変更をメモリ内だけで行う。変更前後の英文は原PRの文面。各PRの作者名を含む題名と参照したheadは 出典一覧 に記録した。これらは照合資料で、今回作成したPR案には数えない。#21675 の生成された docs/files の写しは比較に含めていない。

照合は [_lib_gate_pin.py](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/.github/scripts/_lib_gate_pin.py) の current、[_lib_draft_counts.py](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/.github/scripts/_lib_draft_counts.py) の gate_list、[moved_clauses.py](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/.github/scripts/moved_clauses.py) の body_sha に合わせた。1.7 の主一覧は1.4との比較なので、案内の1.6比較を本文に挿入しない。空白をまとめてから SHA-256 を取る。実際のマージ可否、履歴上の時刻、他のPRの影響、CI全体、正式な合否、固定日や提出日はこの照合の対象外。

## OSI審査に向けた確認表 ｜ ACD 1.7 草案

### 新しいライセンスが必要になるのはどんな場合か

**例示するソフトウェア**　編集可能なソースとバイナリを公開した小さな画像処理ライブラリを仮定する。A社は処理方法を学習したモデルだけを出荷し、元のコードの複製を渡さない。B社は同じコードを評価に使ったが、問題の特徴は別に開発した。寄与者は関係する請求項を自由に許諾できると仮定する。これは架空の事例である。

**この例の争点**　A社では特徴が内容から学習されたとの証拠を確かめる。B社では評価ログだけから同じ結論を出せない。実際にコードを含むなら、その複製自体を Result とせず、Work の経路を別に点検する。§§1.7–1.9、2.3(a)(b)、2.5(b)、6.1。受領者に帰属表示等を要求しないこと、特許訴訟を理由に与えた許諾を本文の下で終わらせないことも同じ事例で比較する。§§4.1–4.3の主体別の限界を明記する。

**反証条件**　表示義務を受け入れられ、すでに承認された一つの文面で必要な特許範囲が十分に説明できる企画では、その文面が有力になる。特許に関する明示自体が不要なら、より短い候補もある。以下は近い候補に限った比較で、承認済みライセンスすべてに空白があることの証明ではない。

| OSI掲載の本文 | 比べる点 | ACDを選ぶ前に答える問い |
| --- | --- | --- |
| [0BSD](https://opensource.org/license/0bsd) | 短い許諾。特許の独立した明文を置かない | コードの利用と再配布だけで目的を満たすか |
| [MIT-0](https://opensource.org/license/mit-0) | 表示を保持する条件がなく、変更や販売を含む広い許諾 | 表示の不要性に加えて、何を明文化する必要があるか |
| [Unlicense](https://opensource.org/license/unlicense) | 公有への献呈とソフトウェア利用の明記 | 特許の対象や権利ごとの不行使が採否を左右するか |
| [UPL 1.0](https://opensource.org/license/upl-1.0) | ソフトウェアと指定する Larger Works に及ぶ特許条項。通知要件あり | 対象の組合せをあらかじめ指定すれば足りるか |
| [Blue Oak 1.0.0](https://opensource.org/license/BlueOak-1.0.0) | 後に許諾可能となる特許を含む。コピーの受領者への本文又はリンクの提供と是正の規定 | その特許範囲の方が有用か。コピーがないモデルでは何が残るか |
| [BSD+Patent](https://opensource.org/license/bsd-2-clause-patent) | 寄与単独と追加時の組合せについて必要な侵害を扱う。ソース・バイナリに表示等の条件 | 当時の組合せで十分か。§2.3(b)が必要な具体例はあるか |
| [Apache 2.0](https://opensource.org/license/apache-2.0) | §3の特許付与と特定の特許訴訟に伴う終了、§4の再配布条件 | 対象となる訴訟や再配布条件が実際の採用を妨げるか |

明示がないことだけから、法が補う権利まで存在しないとは結論しない。ACDにも他人の特許、支配の欠如、組合せの範囲、帰属の証明、上流条件という限界がある。

### 新規ライセンスの8基準

[N1〜N8 は OSI の Standard for new licenses の掲載順](https://opensource.org/licenses/review-process)。内部での論点整理に用いた記号。項目番号は PAIR17 の末尾を示す。

| 項目 | 1.7の根拠 | 反証又は追加で必要な確認 | 優先提案 |
| --- | --- | --- | --- |
| N1　再利用可能性 | §§10.1–10.3、10.7 | 作者と関係のない第三者が本文を変えずに適用できるか。投稿通知が別に要る場面を再現 | 0006、0020、0021 |
| N2　提供者の構造的優遇 | §§4.1、5、7.2、8 | 受領者、提供者、事業の承継人で、何を負担し誰が免責されるか。売却後の料金も検討 | 0004、0016 |
| N3　重要な曖昧さ | §§1.11、2.3、7.2、10.4 | 反対の読みで許諾、管理、救済が変わる事例を記録。実害が残れば説明資料だけでは解消できない | 0003–0016 |
| N4　文法と構文 | §§7.2(c)、7.5、8.2(c) | 主語と適用する動詞、例外のかかり先を読み手が復元できるか | 0003、0004、0007 |
| N5　適用の全変種 | §§1.3、2.1、2.3、10.2–10.4 | 守秘付き投稿、共同保有、部分除外、権利承継も追う。有限例だけで全変種を保証できない | 0005、0008、0012、0016 |
| N6　現時点での履行可能性 | §§2.5(a)、7.6、10.4 | 権利情報の欠落、匿名の共同投稿、署名と非公開の両立を実務で試す | 0006、0009、0014 |
| N7　未充足の必要性 | §§2.3、2.4、4.1、4.2 | 上の同一事例で選択が変わる証拠があるか。少なくとも一つの具体的な利用者判断を得られるか | 0017、0018 |
| N8　本文の完結性 | §§1.1、10.1、10.7 | 外部資料を外した読みでも同じ許諾になるか。比較表で本文の不足を補ったことにしない | 0001、0002、0021 |

### Open Source Definition

[OSD 原文](https://opensource.org/osd)。審査用資料を作る際は、特に 3、5、6、9 を番号で明示する。以下は確認作業である。

| OSD | 1.7の箇所 | 具体的な試し方 |
| --- | --- | --- |
| 1　再配布 | §§2.2、4.3、5.4(c) | 有償同梱を試し、販売者自身が§7.2の拘束を受ける場合も分ける |
| 2　ソース | §§2.2、4.2 | 編集に使う原本の入手経路と、両形式を配布できる文面を別に確認 |
| 3　派生物 | §§2.2、4.3 | 改変版を元と同じ条件でも配布できるか。変更した人の新規部分を別に扱う |
| 4　原作者のソースの完全性 | §§2.2、6.2–6.3 | 修正版の直接配布と、推薦を偽る表示を分ける |
| 5　個人・団体 | §§1.4、4.2 | 未登録の個人と大企業を同じ行為で比較 |
| 6　利用分野 | §§1.9、2.2、4.2 | 学習以外の商用利用や他分野の利用も含めて確認 |
| 7　受領者の権利 | §§2.4、4.2、7.4 | ミラーから受領した人に追加契約を要求しないことを確認。法定の承諾要件は別欄 |
| 8　特定製品への依存 | §§1.2、2.2、2.3(a) | 単体抽出の許諾と、特定の組合せを対象とする特許の範囲を区別 |
| 9　他のソフトウェア | §§1.11、4.3、10.2、10.4 | 同梱だけで別製品を寄与と推定しない。提供者自身の表示範囲は確認 |
| 10　技術中立性 | §§1.4、2.2、4.2、10.1 | GUIなしの受領でも成立するか。投稿時の通知と取り違えない |

### 提出を検討する時点での記録

[OSIの申請手続](https://opensource.org/licenses/review-process)に照らし、自然人である提出者、管理者と連絡先、版付きの一意な名称、本文の平文添付、使用プロジェクト、利用可能な識別子、該当するタグ、OSD適合の明示、既存案との比較、法的レビュー歴と起草者の属性を当該版で確認する。未確認の使用例を作らない。LicenseRef を公式リストへの掲載と読み替えない。討議、内部判定、正式審査、承認を分ける。

**現時点で残る証拠**　1.7自体の独立した法的レビュー、実際の利用者による既存案との選択理由、1.7採用先の検証。これらの有無を正直に開示し、すべてを一律の必須採用件数や必須の弁護士審査と呼ばない。審査中に本文を変更する必要が生じた場合は、OSIの取下げ・改訂版提出の手続を事前に確認する。審査は関係者の合意形成と理事会の判断を伴い、本表から確率は算出できない。
