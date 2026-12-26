# PIV17 の手書きの冊（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-26）／元の zip の sha256: `390c4b09eeae2560…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。どれを採ったかは [READINGS-C.md](READINGS-C.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

## 最初に確認する修正案

### PIV17-0001　T458の参照先を守秘付き寄与の項へ戻す

1.6比較のT458から1.0比較の第29項へ進むと、§3.2の機械生成物に着く。通知期限の根拠を追えない。

第64項で通知時限、第66項で守秘・最初の提供・部分除外を確認する。第29項は§3.2のままにする。　PR案 ・ 個別差分

### PIV17-0002　短縮4群が同じ第33項を参照する問題を解消する

1.0比較の第33項は§4.2。短縮4群の出典として読むと、§1.3や§10.6の変更理由を検証できない。

4群の増減 -35、-22、-39、-52 と変更数が維持され、試作の出典がそれぞれ1.7の変更記録になること。　PR案 ・ 個別差分

### PIV17-0003　討議限定の除外と本人限定の除外を分ける

共同提出で一人が付けた「討議のみ」の表示を、変更一覧は本人限定とも読ませる。§1.11の最初の除外には本人限定の文言がない。採用目的も別要件。

採用意図のない未表示資料、同時に討議限定と明記した資料、本人だけの非寄与表示を別々に評価する。両比較表で後者だけを本人単位にする。　PR案 ・ 個別差分

### PIV17-0004　上流者から直接許諾がある場合と再許諾しかない場合を分ける

LH-135とE108の説明では、上流の権利を変えない§6.1から、上流者が全員に直接許諾したと推論している。中間者だけが条件付き再許諾を受ける契約は別に検討が要る。

上流の直接許諾がある例と、再許諾だけが経路の例を比較する。後者のOSD 7と審査基準3の判断を保留し、下流に新たな条件を課さない。　PR案 ・ 個別差分

### PIV17-0005　既存特許を承継前から支配していたケースを残す

合併前から買い手が所有する請求項でも、被買収会社に無償で再許諾できる権限が既にあれば、§1.7の支配を独立に満たし得る。開示24の断定ではこの経路が消える。

合併のみ、合併前に支配あり、買い手自身の別途適用、の3例を区別する。§7.2を自社特許一般の許諾に拡張しない。　PR案 ・ 個別差分

### PIV17-0006　§7.2(c)の限定が死後の関係者に及ぶ箇所を示す

1.0比較の第50項は先頭で全条項が全員を拘束すると読める。§7.2(c)だけで対象になる人には条項限定がある。1.4比較の第48項にも同じ留保が要る。

他の承継資格のない死後の権利行使者に、登記文書への署名義務や全特許の義務を導かない。　PR案 ・ 個別差分

### PIV17-0007　非公開の寄与が未採用でも独立の適用を妨げない

1.4比較の第61項と1.0比較の第66項にある never は、未採用の守秘パッチを著者が後日別途公開する場合まで永久に排除するように読める。

守秘が解除された後、本人が自分のサイトに適切な通知を添えて公開する場合は§10.2で別に検討する。　PR案 ・ 個別差分

### PIV17-0008　§2.3(a)の結合制限を計算利用へ持ち込まない

想定外の結合は一律に対象外とする第18項では、同じ行為が§2.3(b)の独立の要件を満たすかを検討できない。

予想外の併用だけを根拠とする主張と、作品が教える特徴を計算利用する主張を分ける。§2.3(b)も支配と侵害が前提。　PR案 ・ 個別差分

### PIV17-0009　登録意匠を定義に含めることと許諾の成立を分ける

1.4比較第12項と1.0比較第14項は、登録意匠なら当然に許諾と不行使の両方があると読める。定義を満たすだけでは足りない。

支配のない保有意匠では§2.3の許諾を断定しない。対象行為との関連を欠く場合は§2.5(b)も自動的に認めない。　PR案 ・ 個別差分

### PIV17-0010　出所情報の変更に付く目的・付与者・対象の限定を保つ

第36項は提供済みのコピーと使用目的の条件を省き、1.0比較の第39項は情報を付けた主体も読み取りにくい。

第三者が独自に付けた情報、未提供のコピー、虚偽の推奨表示を作る変更につき、§5.2の積極的な許可を推定しない。　PR案 ・ 個別差分

### PIV17-0011　T577を効果変更の例外に加え、LH-140の未解決部分を明記する

逐条の別解集冒頭は例外をT458だけとするが、同じ資料の§19.5はT577も効果変更としている。逐条表でも「1.6 と同じ」と効果変更が隣り合う。

T458とT577の2件を列挙し、T577は語数差ゼロかつ効果差あり、T579は語数差+1かつ効果差なしと読める。　PR案 ・ 個別差分

### PIV17-0012　1.6比較で守秘中の送信時と適用時を分ける

旧文の不明点は狭い通知を置く期限。旧§10.4も守秘付き寄与の§10.2上の提出時を繰り延べており、送信時点で献呈成立とまでは言えない。

送信日、部分除外日、寄与を含む対象の初回提供日を置き、旧版の期限を送信と読んでも適用時が送信に早まらないことを確認。　PR案 ・ 個別差分

### PIV17-0013　登記文書への署名と身元の一般公開を区別する

1.0比較第55項は未公開の身元を開示する必要がないとする。草案では publicly が2回あり、登記窓口だけへの情報提供まで免除したとは明記しない。

本人確認を内部だけで行う窓口と、身元を公表する窓口を分ける。いずれでも登録成功を保証しない。　PR案 ・ 個別差分

### PIV17-0014　非侵害の明示と旧版の独立した保証免責を区別する

両一覧の免責説明では、草案§8.1に NON-INFRINGEMENT が残ることを読み落としやすい。消えたのは旧§13.2の重ね書き。

旧§13.1と草案§8.1には非侵害、旧§13.2には別の一文がある。正確性と無欠陥の列挙は草案で消える。　PR案 ・ 個別差分

### PIV17-0015　免責の例外で除外不能と制限不能の2段階を区別する

第55項末尾は法が責任の制限を一切許さない場合に、旧版がなお責任を限定できたとも読める。旧§14.2は免除不能でも一定の上限設定が許されるときの扱いを定めている。

全面免除不可でも上限設定は可能な場合、いずれも不可の場合を分け、旧§14.1の留保も残す。　PR案 ・ 個別差分

### PIV17-0016　著作者の別作品に埋めた部分の記述方向を正す

第24項の except as contained in the Work は何が含まれているかを省き、別作品全体にも同意が及ぶと誤読され得る。

長編から抜き出した1ページだけに適用した例で、残りの章の改変について同意を読み込まない。　PR案 ・ 個別差分

### PIV17-0017　提供のみを行う者のResultも§5.5(a)で照合する

第22項が自作のResultだけを挙げる一方、§5.5(a)は自ら提供した別素材についてもその者の権利を扱う。

第三者作成の出力を献呈者が権利を持って提供する場合と、出力中の原作品のコピーを区別する。§5.6の保護を残す。　PR案 ・ 個別差分

### PIV17-0018　受領していない利用者の受益者説明に取得経路を残す

第49項と第52項は受領の有無を強調する。製造委託で直接又は間接に得た物も§7.4の別経路なので、作品の未受領だけで判定しない。

原作品のコピーを受け取らず§2.3の対象行為で作られた物を間接に取得した利用者を、受益者から外さない。　PR案 ・ 個別差分

### PIV17-0019　限定表示を置ける相手を秘密保持の有無だけで決めない

開示第21項は守秘義務を負わない外部者への提供を例示するが、外部の代理受領者や通知のない送付まで含める余地がある。

秘密保持のない社外代理人、通知なしの第三者、通知を添えた独立の受領者を対照し、最後だけを時限の例にする。　PR案 ・ 個別差分

### PIV17-0020　OSD 3の説明を内部の低評価から配布経路の確認に変える

開示の第8項にあるOSD 3への回答はE94の内部評価だけ。改変版や集合物を作ることと、その同条件配布の根拠を追えない。

改変と集合を分け§2.2、§4.3、§4.1を突き合わせる。第三者の独立した構成物の権利は含めない。　PR案 ・ 個別差分

### PIV17-0021　第7.5条の担保設定を全ての権利へ広げない

二つの比較表で§7.5の対象を草案が到達する全ての権利に見せている。別素材の権利は§5.6で制限される範囲に限られる。

同一データベースで原作品の抽出を妨げる権利と独自の残余部分だけに及ぶ権利を区別する。　PR案 ・ 個別差分

### PIV17-0022　既に提供されたコピーの対象を献呈者自身の配布に限定しない

第35項の末尾は1.4だけが献呈者自身の配布していないコピーに届くと読める。草案§5.2でも提供行為の主体は明示されていない。

第三者が提供したコピーと誰も提供していないコピーを区別し、前者の未確定な読みをLH-4に残す。　PR案 ・ 個別差分

### PIV17-0023　比較元の同一条番号が角括弧内で重複したら報告する

旧条の被覆を集合で集計する前に同一項内の転記ミスが消えている。第1項の1.3を二度並べても現行検査に通る。

旧条を一つ重複すると1件を検出し、異なる小項目を同じ条に集約しても誤検出しない。　PR案 ・ 個別差分

### PIV17-0024　削除表で同じ旧条を二度数える転記を検出する

No change in effectにある重複検査がRemovedにはない。たとえば1.4比較の旧6.5を説明違いで二度置いても集合に埋もれる。

削除表で同じ番号を二度記載したら報告する。説明内にある参照は件数に入れない。　PR案 ・ 個別差分

### PIV17-0025　数字だけの項番号から現行版の資料を参照しても許す

1.0比較は項番号が数字だけ。これを版番号の代わりに使うと、正しい1.7へのファイル参照を他版扱いする。

比較表の表題が示す現行版を許可する。1.6のファイル名は引き続き検出し、表題のない既存試験も維持する。　PR案 ・ 個別差分

### PIV17-0026　数字形式のSee Sectionも実際の項に照合する

1.0比較のような数字だけの項を指す文では、既存のSEE正規表現は対象を取得しない。存在しない項への参照でも検出されない。

数字形式 (2) と版付き (1.7-2) を検査する。項と主条が合う場合は通し、欠番と条の食い違いを検出する。　PR案 ・ 個別差分

### PIV17-0027　版間参照の検査

第1案と第2案を採る前後で、1.6比較から1.0比較へのリンクを検査する。対象はこの草案のみ。

## 1.7草案で検討する6つの英文候補

### PIV17-2039　派生物の配布と同条件の選択を明記する

利用者が新しい集合物を作れたとして、adaptation と呼ばない成果物の配布まで許諾されるかを一文で確認できるようにする。

**現行の範囲**　[§2.2 該当箇所](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L171)

> and sublicense the Work and any adaptation of it.

**置換を検討する文言（+37語）**

> and sublicense the Work and any adaptation of it. To the extent of the Covered Rights licensed here, You may distribute derivative works based on the Work and collective works containing it on the terms of this Dedication or on other terms as Section 4.3 provides.

**確認例**　別プログラムのソース公開や権利付与は生じない。含まれる第三者素材は§6.1で別判定とする。

**反対理由**　追加文が同条件での配布を第三者部分にも及ぼすと読まれるなら見送る。§4.3の末文を残し、1.4比較の第16・17項とLH-52を再点検する。

[§2.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L165) ・ [§4.3](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L314) ・ [§6.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L397)

### PIV17-2040　通常の受領者と承継人を同じ一文で混同しない

§7.2の対象が自分から適用しなかった者も含むことと、§8の免責が受領時の行為を求めないことを二文に分ける。

**現行の範囲**　[§4.1 該当箇所](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L294)

> This Dedication imposes no condition, obligation, or restriction upon You in respect of Covered Material, other than in Your capacity as a Dedicator, so far as Section 7.2 binds You, or as Section 8 states.

**置換を検討する文言（+8語）**

> This Dedication imposes no condition, obligation, or restriction upon You in respect of Covered Material except in Your capacity as a Dedicator or to the extent Section 7.2 binds You. Section 8 remains effective and requires no act by You as a recipient.

**確認例**　一般の配布者、権利だけを買った者、独占的な利用者、本人の4例で、履行すべき約束と損害責任を別々に列挙する。

**反対理由**　§8を例外列挙から移すと免責の効き方が変わり得る。第28・29項と§9.1の除外に戻り、責任範囲が変わる場合は明確化だけと扱わない。

[§4.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L294) ・ [§7.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L433) ・ [§8.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L491) ・ [§9.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L511)

### PIV17-2041　守秘付き寄与の二つの時点に名前を付ける

§10.2だけの提出時の擬制と、当初の提出時に持った権利や途中の移転の扱いを明示的に分ける。

**現行の範囲**　[§10.4 該当箇所](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L598)

> the Dedication so applied reaches every right the person held when it was submitted, and Sections 7.2 and 7.5 then apply as from its submission.

**置換を検討する文言（+11語）**

> on that first making available, the Dedication so applied reaches every right the person held at the original delivery of the Contribution in confidence, and Sections 7.2 and 7.5 then apply as from that original delivery.

**確認例**　守秘送信、権利譲渡、狭い通知、適格提供の順を入れ替える。未収録ならこの経路で適用されず、§10.2での独立適用を保つ。

**反対理由**　original delivery が送信日と受領日のどちらを指すかで新しい争いが生じ得る。日付をまたぐ送付で判定が分かれれば見送る。遡及の対第三者効を保証しない。

[§10.4](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L584) ・ [§10.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L549) ・ [§7.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L433) ・ [§7.5](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L463)

### PIV17-2042　例示通知の特許文を支配と対象行為に結び付ける

§10.1の短い例が、該当特許の存在や他者の特許まで保証すると読まれるのを抑える。

**現行の範囲**　[§10.1 該当箇所](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L541)

> A patent licence is granted.

**置換を検討する文言（+13語）**

> Section 2.3 grants a patent licence only for qualifying acts under claims the Dedicator controls as specified there.

**確認例**　請求項なし、保有しているが支配なし、支配ありで侵害特徴の由来なし、明示要件を満たす、の4例で確認する。投稿に関する後続文は維持する。

**反対理由**　controls を現在時だけの要件と読ませないか再読する。誤読が増える場合は例示通知の周辺説明に限定する。1.4比較第58項を確認する。

[§10.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L531) ・ [§1.7](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L90) ・ [§2.3](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L180) ・ [§2.5](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L216) ・ [§6.4](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L416)

### PIV17-2043　寄与者の結合時点が計算利用の条件に流れ込むのを防ぐ

冒頭で(a)に限ることを示し、併用の設計・文書化・合理的予想の要件を自動的に満たすとは書かない。

**現行の範囲**　[§2.3 該当箇所](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L200)

> Where the Dedicator applies this Dedication to the Work only as Section 10.4 states, the only material in paragraph (a) with which subject matter in each of the Dedicator's Contributions is combined is the material that Contribution was submitted for inclusion in, taken as it stood at that Contribution's first inclusion in it or, if never included in it, at that Contribution's submission.

**置換を検討する文言（-9語）**

> For paragraph (a) only, if the Dedicator applies this Dedication to the Work solely under Section 10.4, assess each Contribution separately. The only combination partner that may qualify is the material to which that Contribution was submitted for inclusion, as it stood at first inclusion of that Contribution or, if never included, at submission.

**確認例**　同じ請求項で単体、初回収録、未収録、後から追加、(b)だけで成立を検討する。複数寄与を1時点に束ねない。

**反対理由**　combination partner が主体に読める場合や、両経路が重なる場合の結論が変われば見送る。比較第18・19項とE95の再検討が必要。

[§2.3](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L180) ・ [§1.11](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L121) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L584)

### PIV17-2044　上流条件を受領者に課さずに渡せる範囲を選ぶ

上流の直接許諾が存在せず、条件付きでしか再許諾できない例で、ACDの経路が何を運ぶかを選択する。現行の読みの一方を明示的に捨てる案。

**現行の範囲**　[§2.2 該当箇所](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L176)

> the Dedicator may grant without breaching an obligation to, or incurring a payment to, another person.

**置換を検討する文言（+26語）**

> the Dedicator may grant on the terms of this Dedication without imposing an additional condition on You, breaching an obligation to another person, or incurring a payment to another person. This sentence does not limit a separate grant from that other person.

**確認例**　再許諾が全面自由、条件付きだけ、直接許諾と併存、追加支払ありを比べる。条件付きだけのケースでは当該経路の権利が減り得る。

**反対理由**　利用者が権利を失う方向の実質変更。上流が許す条件付きの経路を温存する方針なら不採用とする。採るなら混在素材の扱いと比較第16項、E108を同時に見直す。

[§2.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L165) ・ [§2.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L152) ・ [§4.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L294) ・ [§6.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L397)

## OSI審査に向けた25の問い

### OSD1　有償の複合配布をコピー代と許諾料に分ける

別会社の製品も含む配布媒体を販売する。原著者が媒体代を請求できることはロイヤルティの例外か。

A distributor sells a multi-vendor installation image. Selling and distributing the Work are named acts. The licence is royalty-free. Section 5.4(c) leaves room for agreed payment for a copy supplied by the Dedicator or its own service. It does not turn permission to redistribute into something the distributor must buy.

**検証**

価格を変えた2枚の媒体で許諾自体の対価が発生しないことを示す。共同管理団体の権利は§2.5(a)で別に確認する。

[§2.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L165) ・ [§2.4](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L207) ・ [§4.3](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L314) ・ [§5.4](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L351) ・ [OSI資料](https://opensource.org/osd)

### OSD2　バイナリを変更するための原本を示す

生成済みファイルだけを置く例では、ソース形式を許諾している説明の裏付けにならない。

Use a small buildable example. Identify the editable source, the generated intermediate and the binary. Record where a recipient gets the first and how the binary relates to it. Section 2.2 names both forms. Section 4.2 does not require source disclosure and Section 8.1 promises no continued hosting.

**検証**

編集に使うファイルとビルド手順を示す。難読化版だけ、リンク切れだけの配布例を証拠として採用しない。

[§2.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L165) ・ [§4.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L300) ・ [§8.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L480) ・ [OSI資料](https://opensource.org/osd)

### OSD3　派生物を同条件で出す経路を実演する

E94の核心は派生物を作れることと配布できることの間に残る読みにある。

Compare an edited module with a larger derivative a reviewer might decline to call an adaptation. For the module, trace modification, distribution and choice of terms. For the second example, test the general grant and Section 4.3 separately. If both narrower labels fail, ask whether all Covered Rights still reach distribution. Record the competing reading.

**検証**

同条件での配布が可能な根拠を両例で示し、狭い読みで結論が変われば条文検討に戻す。

[§2.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L165) ・ [§4.3](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L314) ・ [§6.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L397) ・ [§10.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L549) ・ [OSI資料](https://opensource.org/osd)

### OSD4　版名の留保をソフトウェアの改変条件にしない

ライセンス文書の名称制限を、改変ソフトウェアの改名義務と誤認する可能性がある。

Distribute modified source and a binary built from it. Neither a patch-only method nor a change log is required. Now edit the licence document itself. Its naming rule concerns distribution of that document. False attribution of approval is separately addressed in Section 6.3.

**検証**

原作品、改変バイナリ、変更した規約文書の3列で許可と例外を分ける。

[§2.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L165) ・ [§4.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L300) ・ [§6.3](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L410) ・ [§10.5](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L614) ・ [§10.7](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L636) ・ [OSI資料](https://opensource.org/osd)

### OSD5　投稿時の権限と一般受領者の身分を分ける

個人、法人、代理投稿者を入れ替えたとき、投稿条件が一般利用の資格に化けないか。

A person, a company and an operator using automation receive the same copy. No membership or affiliation test selects recipients. A person who authorises a submission may separately become a Dedicator of that submission. Record the act that changes the role before attributing an undertaking.

**検証**

所属だけを入れ替えても利用条件が増えず、代理投稿の権限は別欄で判定できること。

[§1.4](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L70) ・ [§4.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L294) ・ [§4.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L300) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L584) ・ [OSI資料](https://opensource.org/osd)

### OSD6　機械学習の例示が用途の限定にならないか確かめる

学習だけを強調すると、通常の商用プログラムでの利用や研究以外の利用が不明瞭になる。

Run the same library in a commercial application, a nonprofit archive and a training pipeline. The general purpose grant covers all three within its scope. Naming computational uses does not reserve the other fields. Separate permissions outside the grant, including privacy permissions, still need their own basis.

**検証**

3用途を一般許諾から追跡し、特許要件と第三者の権利を分野別の禁止と混同しない。

[§1.9](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L108) ・ [§2.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L165) ・ [§4.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L300) ・ [§5.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L327) ・ [§6.4](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L416) ・ [OSI資料](https://opensource.org/osd)

### OSD7　媒介者がいなくても許諾の経路を追えるか確かめる

ミラーから何も署名せず入手した利用者と、物を取得せず利用する人とで、直接許諾と受益者の範囲が異なる。

Trace the direct licence from the Dedicator even when the intermediary has disappeared. If acceptance is required by law, examine the standing offer separately. Section 7.4 lists beneficiaries of undertakings. It is a separate inquiry. Where the Dedicator is only a licensee, first test the scope available under Section 2.2.

**検証**

ミラー利用者に追加契約を求めず、上流権限だけを欠く例では権利を保証しない。

[§2.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L165) ・ [§2.4](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L207) ・ [§4.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L300) ・ [§7.4](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L458) ・ [OSI資料](https://opensource.org/osd)

### OSD8　単独で抽出された部品に元の権利が残るか示す

特定プロジェクトの通知を起点にすると、その中でしか使えないように見える。

Extract one separable module from a distribution and use it in a competing product. Check first whether that module was actually designated. The direct grant for material within scope does not depend on keeping the surrounding package. Modules excluded at the outset are a different case.

**検証**

同一指定部分を元パッケージ内外で比較し、当初から対象外だった素材だけを分離する。

[§1.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L58) ・ [§1.3](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L62) ・ [§2.4](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L207) ・ [§10.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L549) ・ [OSI資料](https://opensource.org/osd)

### OSD9　隣接する別製品と原作品入りの集合を区別する

同梱製品一般に§5.1の約束が及ぶという懸念に、入れ子のコピーも使って答える。

Compare an unrelated application on the same medium with a database that contains a copy of the Work. Identify each Dedicator and the designated material. Section 5.6 preserves the ability to use that copy. No common licence for every neighbouring program follows from sharing a medium.

**検証**

別製品全体の公開義務を作らず、内部の原作品に限った抽出の約束を示す。

[§1.13](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L147) ・ [§4.3](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L314) ・ [§5.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L327) ・ [§5.5](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L372) ・ [§5.6](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L382) ・ [OSI資料](https://opensource.org/osd)

### OSD10　画面のない投稿と配布を別々に評価する

投稿前表示が必要なために、画面のない経路で一般利用まで不可能になるとの懸念がある。

Compare receiving a copy on removable media with contributing through a headless queue. Receipt does not require an interface or click. A submission may fail the separate pre-submission notice test. Show what the actual submitter saw and when. If no such evidence exists, do not assume inbound rights.

**検証**

画面なしの受領には追加手順を課さず、投稿の事前通知がない場合は寄与扱いを留保する。

[§1.11](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L121) ・ [§2.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L165) ・ [§4.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L300) ・ [§10.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L549) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L584) ・ [OSI資料](https://opensource.org/osd)

### NEW1　無関係な二者が同じ文面を使えることを示す

特定のリポジトリがなくてもそのまま適用できるかを試す。

Give an individual and an unrelated company identical copies of the instrument. Put the identity and scope in separate notices. Test the identifier route and the name-plus-version route. No change to the instrument or contact with its authors is needed for either example.

**検証**

規約本文のバイト列を一致させ、通知の宛先と権限だけを個別に確認する。

[§10.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L531) ・ [§10.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L549) ・ [§10.3](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L580) ・ [OSI資料](https://opensource.org/licenses/review-process)

### NEW2　権利者だけの特権になり得る点を先に示す

免責と責任制限が単純再配布者をどう扱うかは、利用条件がないという主張だけでは分からない。

Compare the originating Dedicator and a mere intermediary facing the same loss. Identify who Section 8.2 names, whether any exception applies, and why the interpretive preference in Section 9.1 is unavailable there. Assess the effect of this asymmetry alongside the promises the Dedicator alone makes.

**検証**

LH-137の不利な例を残し、構造的優遇がないと結論するには反対説への回答を求める。

[§4.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L294) ・ [§5.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L327) ・ [§8.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L480) ・ [§8.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L491) ・ [§9.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L511) ・ [OSI資料](https://opensource.org/licenses/review-process)

### NEW3　重大な曖昧さを結論が逆転する例で測る

条件付き再許諾だけが存在し、直接許諾がない場合を最も厳しい例として扱う。

Assume an intermediary may sublicense only with a notice condition. Compare no sublicense with a sublicense on that condition. Remove any separate public grant. Can a recipient still distribute without taking on the condition? If the answer changes, escalate the wording before relying on an explanatory note.

**検証**

二つの読みで配布可否が変わる場合は説明資料だけで解決した扱いにしない。

[§2.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L165) ・ [§4.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L294) ・ [§6.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L397) ・ [§9.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L511) ・ [OSI資料](https://opensource.org/licenses/review-process)

### NEW4　§4.1の例外が何を修飾するかを検査する

後の所有者が献呈者でない場合、§7.2が独立した例外か直前の資格だけに係るかで読みが分かれる。

Have a reader mark the syntactic scope of each exception in the first sentence. Apply both parses to an ordinary recipient and to an assignee bound only by Section 7.2. List the exact act each would owe. A liability limitation by itself calls for no step by the recipient.

**検証**

読点の変更だけで拘束範囲が動かないかを記録し、差が出ればLH-98を再検討する。

[§4.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L294) ・ [§7.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L433) ・ [§8.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L491) ・ [OSI資料](https://opensource.org/licenses/review-process)

### NEW5　適用経路を交替させて特許範囲を比較する

同じ作者が投稿だけで適用した場合と自分でも配布した場合で、組合せの範囲が異なり得る。

Compare an accepted contribution, a contribution never merged and a separate direct release of the same material. Test the word only in the last paragraph of Section 2.3. Record the snapshot used for each route and any question about the effect of a later release.

**検証**

寄与以外の適用を含む場合に、寄与専用の限定を機械的に延長しない。

[§1.11](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L121) ・ [§2.3](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L180) ・ [§10.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L549) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L584) ・ [OSI資料](https://opensource.org/licenses/review-process)

### NEW6　献呈者が今すぐ作れる例外表示を試す

適用時点で手元にないデータが必要なら、履行可能性の説明にならない。

Prepare an inventory with material IDs, excluded contributors by their submitted pseudonyms, unknown identities and any relevant collective management information. Separately simulate a public register requiring an unpublished identity. Record what the Dedicator is able to sign and what remains impossible.

**検証**

秘匿名を強制開示せず、欠落記録や登録不能を見える状態にする。慣行を新しいライセンス条件にしない。

[§2.5](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L216) ・ [§7.6](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L472) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L584) ・ [OSI資料](https://opensource.org/licenses/review-process)

### NEW7　新規性の主張に反証条件を付ける

学習できるという一点だけでは既存許諾で足りない理由が弱い。

Test the conjunction of ordinary recipient freedom from notice conditions, an express patent route for qualifying learned features, and express treatment of database extraction. A comparator meeting all three on the same facts defeats this proposed distinction. Absence of an explicit term is not proof of a prohibition.

**検証**

最も近い承認済みライセンスを同じ事実で比較し、代替できる範囲と残る差を両方書く。

[§1.6](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L80) ・ [§2.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L165) ・ [§2.3](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L180) ・ [§4.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L294) ・ [OSI資料](https://opensource.org/licenses/review-process)

### NEW8　審査対象を英語の完全な一版に固定する

草案ヘッダー、変更一覧、例外開示のどれを読めば許諾が完成するのか混同させない。

Identify one complete English instrument and retain its version, boundaries and digest. Mark every comparison and worked example as explanatory. A permission that can only be found in commentary needs a textual decision. Keep the draft out of a submission until the project actually selects it.

**検証**

説明資料を全て外しても権利・条件・例外が読めるかを確認し、現状の提出候補や凍結版を変更しない。

[§1.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L56) ・ [§9.3](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L526) ・ [§10.5](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L614) ・ [§10.7](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L636) ・ [OSI資料](https://opensource.org/licenses/review-process)

### MIT0　通知不要でも明示の特許範囲を別に比較する

MIT-0の広い許可で同じ目的が達成できるとの反論がある。

Start with the ordinary redistribution use case. MIT-0 already supplies a broad permission without a carry-forward notice. Move to a controlled claim infringed by a feature learned from the Work. ACD expressly addresses this route. MIT-0 leaves any patent effect to interpretation. Test whether that explicit treatment is needed in practice.

**検証**

特許が問題にならない利用ではMIT-0が短い代替になることも明示する。

[§1.7](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L90) ・ [§2.3](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L180) ・ [§4.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L300) ・ [OSI資料](https://opensource.org/license/mit-0)

### BSD0　ゼロ条項BSDで足りる用途を切り分ける

有償利用できることをACD固有の効用としてしまう懸念がある。

Sell an unchanged library with no notice attached. Zero-Clause BSD already addresses use and distribution with or without payment. Add extraction and re-use of a separately protected database in the Work. ACD names both the right and the acts. Test practical significance without claiming that silence excludes them.

**検証**

利用料の有無とデータベース固有権の明示性を別々に判定する。

[§1.6](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L80) ・ [§2.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L165) ・ [§4.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L300) ・ [OSI資料](https://opensource.org/license/0bsd)

### UNL　パブリックドメイン化が失敗する場合を比べる

The Unlicenseの自由な配布文言を無視すると不公正な比較になる。

Assume a dedication is ineffective. The Unlicense also contains broad language allowing use and distribution. ACD states the independence of its grants and sets a specific patent test. Compare the practical result on one controlled patent claim and avoid assuming that either dedication succeeds everywhere.

**検証**

献呈の失敗だけから比較対象の全権限が消えるとしない。独立許諾と特許要件の差を残す。

[§2.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L152) ・ [§2.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L165) ・ [§2.3](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L180) ・ [§2.7](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L267) ・ [OSI資料](https://opensource.org/license/Unlicense)

### UPL　事前に指定するハードウェアと予想できる結合を比べる

UPLのLarger Worksにはハードウェアも入り、結合を明示するだけでは独自性を示せない。

Test hardware expressly listed in the UPL larger-works file against an unlisted yet reasonably expected pairing under ACD. Check patent scope, causation and control before claiming coverage. UPL has a notice condition. Its express listing may be more predictable for a known combination.

**検証**

事前に列挙した機器と列挙していない機器を交換し、§2.3末段の寄与限定も点検する。

[§2.3](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L180) ・ [§4.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L300) ・ [OSI資料](https://opensource.org/license/UPL-1.0)

### BO　学習手法自体が作品から来ない場合を示す

Blue Oakの方が広く読める場合を除くと、ACDが常に有利という誤解を生む。

Use software to train a model via an unrelated patented method. Blue Oak addresses licensable patent claims infringed by acts with the software. Its agreement and notice rules matter. Under ACD the method may lack the required link to content. Check both patent routes before concluding there is a difference.

**検証**

単に学習した事実と特徴の由来を分離し、Blue Oakの方が広い可能性も記す。

[§2.3](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L180) ・ [§4.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L294) ・ [§4.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L300) ・ [OSI資料](https://opensource.org/license/BlueOak-1.0.0)

### BSDP　未採用の組合せをBSD+Patentと比較する

寄与の結合特許に時間条件があること自体には承認済みの例がある。

Assume a patch qualifies at submission but is never added. BSD+Patent tests a combination at addition and uses necessary infringement. ACD specifies a submission-time fallback for the contribution-only route. Check the pre-submission notice and the ordinary combination test before relying on that difference.

**検証**

採用した場合も対照に置き、必要侵害と通常の侵害要件の差を残す。

[§1.11](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L121) ・ [§2.3](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L180) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L584) ・ [OSI資料](https://opensource.org/license/bsd-2-clause-patent)

### AP2　Apache-2.0の訴訟条項と寄与時点を比較する

特許付与を明記するだけではApache-2.0を置き換える理由にならない。

Fix a contributor, a qualifying combination and a later suit within Apache Section 3. Apache specifies a patent termination event and distribution conditions. ACD contains no such litigation termination and its combination route has an express snapshot. Analyse the cost of losing patent retaliation for the contributor as well as the benefit to recipients.

**検証**

訴訟による終了の違いと人ごとの利害を示す。Apacheで全ての訴訟が終了を起こすとは扱わない。

[§2.3](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L180) ・ [§4.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L294) ・ [§4.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt#L300) ・ [OSI資料](https://opensource.org/license/apache-2.0)
