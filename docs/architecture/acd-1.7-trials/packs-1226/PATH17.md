# PATH17 の手書きの冊（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-26）／元の zip の sha256: `a40667d73e11c100…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。元の文書の中の番号は `CQ17R NNNN`。どれを採ったかは [READINGS-C.md](READINGS-C.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

## 最初に判断すること

**1.7の説明で先に確認したいのは、合併前から存在した許諾の経路である。** 1001のPR は、変更1.7-47と開示24を横に置く。存続会社が特許を以前から持っていた事実だけでは、旧会社がその請求項を許諾できたかは分からない。旧会社がすでに制御し得た事例を比較に残し、承継だけを理由にした結論と分ける。

前版の内部審査の記録（71–74行）では、重大とされた論点は5つ。承継人に関する差の説明が食い違った。この資料は1.7の正式な内部審査を実施していない。

|検討順|最初に開く資料|判断が変わる境界|
|---|---|---|
|1　承継人|1001・1019|特許を誰が持ち、誰が無償で許諾できたか。原社の制御、買い手による別の献呈も記録する。|
|2　寄稿者|1002・1004|受付時の事前表示、後日の独立適用、守秘差分の初回提供を一つの日時にまとめない。|
|3　管理団体|1006・1405|委託日、素材の適用日、組込日を別欄に置く。直接徴収を放棄できても団体からの請求が残り得る。|
|4　特許範囲|1005・1018|登録意匠の分類、請求項の制御、特徴の由来、行為を分解する。|
|5　責任制限|1009・1801|§8.1が保証を扱う対象と§8.2が損害を扱う対象、例外と責任発生の根拠を分ける。|

### 文案の優先度

- 1001、1002、1003、1004、1005、1006、1007は、原文より断定的に読める説明や、前提が省かれている箇所を優先して確認する。
- 1008〜1012は読者が単独の項目から隣の根拠をたどりやすくする編集案。説明が既に足りるなら現状を維持する。
- 1013〜1016は本文の比較実験。特に1014の *later* は同時に追加した制限を落としかねず、1016の *source* は出所とソースコードの間で読みが割れる。当面は両方とも原文維持を勧める。1015の語順変更では語数は減らない。

### 既存ライセンスとの比較

1017・1018の実証手順で、すでに承認されたライセンスで足りる事例を先に取り除く。残る主張について、実在の配布者、実際の配布方法、必要な権利、既存の許諾が足りない理由を残す。今回の仮定から実需や独自性の立証はできない。

### 提出を考える前に

[OSIの手順](https://opensource.org/licenses/review-process)に照らし、提出する自然人と管理者の連絡先、プレーンテキスト全文、実際の利用状況、名称と版、既存識別子、利用可能な分類、法律家による起草・確認歴、近いライセンスとの差を確認する。[OSD](https://opensource.org/osd)の全項、特に3、5、6、9を説明できるかを確かめる。未確認の情報を埋めた体裁で提出しない。審査中に本文の変更が必要になった場合の手順も公式案内で確認する。

プロジェクトの条件はOSIの手順と別に扱う。基準コミットでは GATE-PIN は pending。新しい固定状況を確かめ、受領の記録には 取り込み一覧 と 個別台帳 を使える。正式な独立読解にここでの回答や判定を混ぜない。

## 英文の置換候補16件

各案を基準から単独で試す。最初の12件は説明資料、最後の4件は草案本文を対象とする。いずれも人の判断が必要な比較案。

### CQ17R-1001　承継前から原社が制御できた特許を「買い手の固有特許」から切り分ける

合併前から買い手が特許を所有。原社が§1.7の制御を満たす場合と満たさない場合で、§2.3の侵害要件は同じとする。

変更1.7-47の by that alone が開示24の具体例に無い。名義が買い手でも、原社に適用時から無償許諾権限があれば別経路がある。

#### 現行の抜粋

> After a merger the surviving company may hold a patent of its own that reads on the Work, and nothing in this Dedication licenses it to You.

#### 置換候補　27 → 35語（+8）

> Suppose the survivor holds a patent independently of the merger. If the original Dedicator never controlled the claim and the survivor does not separately dedicate the Work, succession alone supplies no licence under that patent.

承継だけで買い手が献呈者になる、又は原社から得た既存の許諾が消えると読める案は戻す。

[限界 L124 L124](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7.known-limits.md#L124)　[§1.3 L67](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L67)　[§1.7 L91](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L91)　[§2.3 L184](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L184)　[§7.2 L436](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L436)　[1.7-47 L367](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/CHANGES-ACD-1.7.txt#L367)

### CQ17R-1002　事前表示を欠いた寄稿後の独立した代理適用を明示する

通知を見なかった外部開発者が、後日、明示的に委任した担当者を通じて差分を告知付きで公衆に提供した。

開示25の themselves は本人の再投稿だけで足りる、又は代理人を使えないと読める。§1.3 と§10.2は権限を得た他人の行為も扱う。

#### 現行の抜粋

> unless they apply this Dedication themselves.

#### 置換候補　6 → 15語（+9）

> unless they apply this Dedication separately, in person or through someone acting with their authority.

最初の送信が遡って Contribution になる、又は無権限者による再掲で足りると読める案は退ける。

[限界 L125 L125](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7.known-limits.md#L125)　[§1.11 L125–126](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L125-L126)　[§10.2 L550](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L550)　[1.7-59 L448–449](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/CHANGES-ACD-1.7.txt#L448-L449)

### CQ17R-1003　寄稿条件の例外を契約上の権限の付与と区別する

寄稿元についての申告だけを求める場合と、同じ用紙で学習利用を禁じる場合を比較する。

変更37の may impose は二つの約束の適用除外を積極的な権限として要約している。他の条の効力まで除きかねない。

#### 現行の抜粋

> The Dedicator may impose, by its terms, an obligation not to make a false representation of the kind Section 6.3 describes; and it may ask the person submitting a Contribution to agree to terms about that Contribution, if they neither restrict the use of the Work or a Result nor impose an obligation in respect of that use.

#### 置換候補　58 → 51語（-7）

> Sections 2.5(d) and 5.1 do not reach an obligation against a false representation of the kind Section 6.3 describes. Nor do they reach a term about a Contribution asked of its submitter unless it restricts use of the Work or any Result or imposes an obligation in respect of that use.

§5.2まで例外に入る、又は申告用紙を通じた利用禁止が通る案は見送る。

[1.7-37 L303–307](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/CHANGES-ACD-1.7.txt#L303-L307)　[§5.4 L351](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L351)　[§5.4 L368](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L368)　[§1.11 L132](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L132)

### CQ17R-1004　非公開のまま終わった寄稿に遡及効果を結び付けない

守秘差分を送信後に権利を譲渡した。収録して外部提供する場合と、差分を破棄した場合を比べる。

変更61の never と then が隣接し、不成立時にも譲渡条項が遡るように読める。

#### 現行の抜粋

> and never if it is not, though it then reaches every right the person held when it was sent, and Sections 7.2 and 7.5 apply as from that time;

#### 置換候補　29 → 39語（+10）

> and never by that route if this does not happen. Only if it happens does the dedication reach back to every right the person held when the Contribution was sent, with Sections 7.2 and 7.5 applying as from sending;

不収録でもこの経路で遡及する、又は§10.2の独立適用が不可能になる案は採らない。

[1.7-61 L474–476](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/CHANGES-ACD-1.7.txt#L474-L476)　[§10.4 L598](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L598)　[§10.4 L600](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L600)　[§10.2 L569–570](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L569-L570)

### CQ17R-1005　登録意匠の分類と個別の許諾成立を区別する

登録意匠を共有する者が、許諾に別の共有者への支払を要する。§2.5(b)の不行使だけが残り得るかを読む。

変更12は意匠の分類だけで許諾と約束の両方が成立するように読める。§2.3には制御と侵害の限定がある。

#### 現行の抜粋

> so it is licensed and covenanted by Sections 2.3 and 2.5(b), and is not surrendered.

#### 置換候補　15 → 22語（+7）

> so it is tested under Sections 2.3 and 2.5(b), each on its own terms, and is outside the surrender of Covered Rights.

登録意匠が一般の放棄に戻るか、制御の無い請求項が必ず許諾される案は退ける。

[1.7-12 L112–114](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/CHANGES-ACD-1.7.txt#L112-L114)　[§1.12 L139–140](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L139-L140)　[§2.3 L185](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L185)　[§2.5 L235–236](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L235-L236)

### CQ17R-1006　管理団体の識別義務に先行委託の時点を残す

同一団体への二件の委託のうち、一件は対象素材への適用前、他方は適用後。各時点で記録の対象を挙げる。

変更23だけを読むと適用後に始まる委託まで同じ義務の対象になり得る。§2.5(a)の so は先に挙げた委託を受ける。

#### 現行の抜粋

> a right to a collective management organisation must identify

#### 置換候補　9 → 13語（+4）

> a right to a collective management organisation before applying the Dedication must identify

適用後の委託が常に許されると断定したり、組込み時の識別を落とす案は退ける。

[1.7-23 L227–228](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/CHANGES-ACD-1.7.txt#L227-L228)　[§2.5 L223](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L223)　[§2.5 L229–230](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L229-L230)　[§1.12 L144–145](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L144-L145)

### CQ17R-1007　開示11と15でMITの明示特許許諾の説明をそろえる

同じソフトをMITとApache-2.0で別々に読む。明文の特許許諾と、内容を理由にした別種請求の不行使を別欄にする。

開示11の一括比較はMITも明示の特許許諾を持つように見える。開示15の区別を残し、比較の中心を一般的不行使に絞る。

#### 現行の抜粋

> licences that grant only copyright and patent rights, such as MIT and Apache-2.0, leave all such claims with the licensor,

#### 置換候補　20 → 21語（+1）

> neither MIT nor Apache-2.0 states the same general covenant. MIT has no express patent grant, while Apache-2.0 has a defined one,

黙示許諾の有無まで決めるか、Apache-2.0の特許許諾を無限定とする案は退ける。

Issue　PR　検証差分　置換差分　[MIT](https://opensource.org/license/mit)　[Apache-2.0](https://opensource.org/license/apache-2.0)

[限界 L35 L35](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7.known-limits.md#L35)　[§2.5 L251–252](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L251-L252)　[限界 L36 L36](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7.known-limits.md#L36)

### CQ17R-1008　人手で確認した生成箇所にも§3.2が言及することを示す

自動生成した式を人が査読し、独立した手書き関数を隣に加えた。どの部分を生成物と仮定したかを記す。

変更26では自動生成後の編集が明示されず、確認だけで§3.2を外す解釈が残る。

#### 現行の抜粋

> The statement that no representation is made that any right subsists is confined to the parts an automated system generated;

#### 置換候補　20 → 32語（+12）

> In Section 3.2, the statement that no representation is made that any right subsists is confined to parts generated by an automated system, even if a person directed, reviewed or edited them;

あらゆる混合作品を一律に生成物にする案、又は§8.1の一般免責を狭める案は採らない。

[1.7-26 L244–245](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/CHANGES-ACD-1.7.txt#L244-L245)　[§3.2 L286–287](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L286-L287)　[1.7-27 L252–253](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/CHANGES-ACD-1.7.txt#L252-L253)　[§8.1 L484](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L484)

### CQ17R-1009　出力の損害制限と無保証の対象を同じ表にしない

原作を含まない埋め込みが誤った検索結果を返した。提供者の地位と、何について何の責任を問うかを分ける。

変更54の主語を明記し、§8.1と§8.2で Result を明示するかの差だけを記述する。

#### 現行の抜粋

> The limit also covers loss from the use of a Result, and "ANY LOSS OR DAMAGE" in place of a list of kinds.

#### 置換候補　23 → 34語（+11）

> The Dedicator's liability limit expressly includes use of a Result and replaces an enumeration with "ANY LOSS OR DAMAGE". This does not add Results to the subject of the warranty disclaimer in Section 8.1.

保証が必ず存在する、あるいは再配布者も当然に免責される案は戻す。

[1.7-54 L411–413](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/CHANGES-ACD-1.7.txt#L411-L413)　[§8.2 L493](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L493)　[§8.1 L480](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L480)　[限界 L103 L103](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7.known-limits.md#L103)

### CQ17R-1010　間接受領者が約束に依拠する資格を変更50にも書く

製造委託品の転得者と、まだ受領していない同業者について、許諾と約束への依拠を二列で記録する。

変更49は受益者資格を明記するが、変更50は依拠可能とのみ書く。直接許諾の起点を受領日と誤解し得る。

#### 現行の抜粋

> may rely on every covenant and undertaking, as far as the law permits;

#### 置換候補　13 → 17語（+4）

> may rely on every covenant and undertaking as an intended beneficiary, as far as the law permits;

§2.4まで受領を必要とするか、第三者が必ず訴えられると断言する案は見送る。

[1.7-50 L390–391](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/CHANGES-ACD-1.7.txt#L390-L391)　[§7.4 L460](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L460)　[§2.4 L214](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L214)　[1.7-49 L383–384](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/CHANGES-ACD-1.7.txt#L383-L384)

### CQ17R-1011　出力に関する追加条件の禁止から適用除外へ案内する

献呈者のサービスの利用料と、そこから取得した原作の再利用料を分ける。

変更34だけを抜き出すと、提供者の別素材やサービスにまで同じ制限が及ぶと読める。

#### 現行の抜粋

> The promise not to impose terms covers things derived from the Work, and a Result as a Result, and names conditions and restrictions as well as obligations.

#### 置換候補　27 → 37語（+10）

> The promise extends to things derived from the Work and to a Result by reason of its being a Result. It names conditions and restrictions as well as obligations. Sections 5.4 and 5.5 still delimit that promise.

出力なら常に全ての条件が無効になる、又は原作の写しが別素材になる案は採らない。

[1.7-34 L286–288](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/CHANGES-ACD-1.7.txt#L286-L288)　[§5.1 L330](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L330)　[§5.4 L364](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L364)　[§5.5 L379](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L379)　[§5.6 L383–384](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L383-L384)

### CQ17R-1012　直接許諾の開始と承諾を要する場合を一緒に読めるようにする

仲介ミラーの閉鎖後に初めてソフトを実行する。許諾の出所と、現地法が承諾を要求するという仮定を分けて追う。

変更20だけから、どの法域でも承諾が不要だと結論できない。変更30の申込みの扱いへの入口を置く。

#### 現行の抜粋

> The licences do not lapse because they are not used, and each person holds them directly from the Dedicator from the time the Dedication is applied, even before receiving the Work or doing anything.

#### 置換候補　34 → 36語（+2）

> Each person holds the licences directly from the Dedicator from application, regardless of the supplier and before receipt or action. Non-use does not end them. Read this timing with Section 4.2 where the law requires acceptance.

ミラー経由に別契約が必要になる、又は全法域で承諾が必須になる読みは避ける。

[1.7-20 L184–186](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/CHANGES-ACD-1.7.txt#L184-L186)　[§2.4 L213](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L213)　[§4.2 L302–303](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L302-L303)　[1.7-30 L267–268](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/CHANGES-ACD-1.7.txt#L267-L268)

### CQ17R-1013　帰属の要望を簡潔にし、許諾への影響も残す

配布元が引用を強く求める。応じない場合に条件、義務、許諾縮減がそれぞれ生じるかを確認する。

三つの動詞を二つに減らす。constitute と impose の差により、明示的な要望の効力が変わらないかが焦点。

#### 現行の抜粋

> constitute no condition, create no obligation and limit no permission.

#### 置換候補　10 → 9語（-1）

> impose no condition or obligation and limit no permission.

要望自体が既存の条件を構成するという説明を排除できなくなるなら原文を保つ。

[§4.4 L322–323](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L322-L323)　[§4.1 L294](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L294)　[1.7-32 L278–279](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/CHANGES-ACD-1.7.txt#L278-L279)

### CQ17R-1014　追加制限と時間の経過を列挙する語の掛かり方を試す

同じ提供時点で添付した追加規約と、一年後に掲載した規約を比較する。

later は短いが further の追加性と時間順序が同じか疑問がある。短縮を拒むべき事例も残す。

#### 現行の抜粋

> no further term or restriction, silence, delay or non-enforcement by the Dedicator narrows what it gives for any copy of the Work made available.

#### 置換候補　24 → 23語（-1）

> no later term, restriction, silence, delay or non-enforcement by the Dedicator narrows what it gives for any copy of the Work made available.

同時の別規約を第7条の保護から落とすなら棄却する。§5.1が別にあるだけで同効扱いしない。

[§7.1 L429–431](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L429-L431)　[§5.1 L328–329](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L328-L329)　[1.7-46 L358](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/CHANGES-ACD-1.7.txt#L358)

### CQ17R-1015　公開継続が不要となる対象を目的語の後に置く

ホスト停止後も写しは残る。保守、支援、防御、公開継続と、それを受けた人の許諾を分けて確認する。

keep available the Work の目的語を前へ移し、maintain 等が同じ Work を受けるかを確認する。

#### 現行の抜粋

> The Dedicator need not maintain, support, defend or keep available the Work.

#### 置換候補　12 → 12語（+0）

> The Dedicator need not maintain, support, defend or keep the Work available.

順序変更で防御や保守の対象が広がる、又は既存の許諾が終わると読まれる場合は採らない。

[§8.1 L488–489](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L488-L489)　[§7.1 L430–431](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L430-L431)　[1.7-53 L410](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/CHANGES-ACD-1.7.txt#L410)

### CQ17R-1016　出所を示す利用と推薦を受けたとの表示を分けて短縮する

移植版に元の入手先と制作者を表示する場合と、推薦されたと偽る場合を対照にする。

source が出所とソースコードの二義を持つ。三つの例が短縮後にも別々に残るかを比較する。

#### 現行の抜粋

> Section 6.2 does not restrict nominative reference, including stating truthfully what the Work is, where it came from, and who made it.

#### 置換候補　22 → 19語（-3）

> Section 6.2 leaves nominative reference unrestricted, including truthful statements of what the Work is, its source and its maker.

source がコードに狭まる、又は商標権を与えると読まれる案は退ける。

[§6.2 L406–408](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L406-L408)　[§6.3 L410](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L410)　[§5.4 L358](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L358)　[1.7-38 L313](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/CHANGES-ACD-1.7.txt#L313)

## 新しいライセンスが必要かを検討する

検討するのは、実際に使う人が既存の許諾で何を達成できないのかという問いである。[新規基準7と提出項目](https://opensource.org/licenses/review-process)を参照。下の二例は仮説で、利用者の証言や採用記録を代替しない。

1. 実在の配布者が誰からどの素材を受け取り、どんな形で次の利用者に渡すかを図やファイル名で特定する。
2. 既存ライセンスに置き換える。満たせる要件は除き、残った費用、許諾の空白、表示の制約を実際の成果物で確かめる。
3. 残った要件について、同じ権利者の権限内でACDが解決できることを確かめる。別の権利者の同意が必要な問題は分ける。
4. 比較対象で足りた場合はその結果を保存する。例外や権利の帰属が未検証なら結論を保留する。

記録用CSVに証拠を残す。六つの比較相手を選んだ範囲での検討であり、承認済み全ライセンスに対する独自性は立証していない。

### CQ17R-1017　配布先が表示を保持できないとき、既存の短い許諾で足りるか

ソースは別途公開され、機器にも外装にもクレジットを加えられないと仮定する。最初は作者単独のコードを再配布し、次に権利者の異なる辞書データを同梱する。

ライセンスを一つ増やす理由を、文の長さや条項の数から導けない。表示欄のない組込み機器に小さなパーサを入れる一つの利用経路で比較する。

#### 英語の検討メモ

> 0BSD permits redistribution without a notice-retention condition. The Unlicense pairs broad software permissions with an express copyright dedication. MIT asks for its copyright and permission notices in copies or substantial portions. Check whether the distributor can ship notices. If no additional permission from this same rightsholder is actually needed, record the existing solution. An unrelated database owner must be considered separately.

ソフトの利用・改変・販売だけが要件なら0BSDを退ける理由が弱い。第三者の辞書の許諾不足はACDでも解決しない。文書への表示が可能になればMITも再評価する。

Issue　PR　検証差分　[0BSD](https://opensource.org/license/0bsd)　[Unlicense](https://opensource.org/license/Unlicense)　[MIT](https://opensource.org/license/mit)

[§2.2 L166](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L166)　[§4.2 L301](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L301)　[§1.6 L82–83](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L82-L83)　[§6.1 L402](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L402)　[§2.1 L154–155](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L154-L155)

### CQ17R-1018　既存の特許条項で処理結果まで足りるかを一つの配布経路で検証する

同じ提供者がコードと辞書を保有し、共に処理して学んだ特徴を含む重みを第三者が再配布する。請求項をライセンス可能と仮定した場合だけを対象にする。対照では原作を評価時にしか使わない。

独自性を主張する前に、寄稿した実装、指定された組合せ、学習後に別途渡す重みが同一の特許のどの行為に関係するかを比較したい。

#### 英語の検討メモ

> For BSD+Patent, test necessary infringement by the contribution or its combination at addition. For Apache 2.0, test section 3 against the contribution and the work to which it was submitted. For UPL 1.0, identify the unmodified software and each listed larger work. Ask which, if any, already reaches the proposed shipment of weights. Under the draft, also prove the link to the feature. Evaluation alone does not establish that link.

既存ライセンスの対象に必要な行為が入る、特徴と内容の関係が示せない、又は第三者の請求項である場合は、この事例による差別化を保留する。

Issue　PR　検証差分　[BSD+Patent](https://opensource.org/license/bsd-2-clause-patent)　[Apache-2.0](https://opensource.org/license/apache-2.0)　[UPL-1.0](https://opensource.org/license/UPL-1.0)

[§1.7 L93–94](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L93-L94)　[§2.3 L195](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L195)　[§2.3 L198](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L198)　[§1.8 L102](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L102)　[§2.5 L235–236](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L235-L236)
