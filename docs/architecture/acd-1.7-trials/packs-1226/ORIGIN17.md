# ORIGIN17 の手書きの冊（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-26）／元の zip の sha256: `bbb792501674cb34…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。どれを採ったかは [READINGS-C.md](READINGS-C.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

## 1.7を固定する前に照合する箇所

[議題185](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-CHANGELIST.md#L84) と [審査手順の第2項](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-GATE.md#L16) によると、基準の締切は2026年12月25日21時（日本時間）。このZIPは締切後の検討材料。固定対象の誤りに当たるかを担当者が判断する。2,040組全体の消化を固定の前提にしない。確認したコミットでは固定日は未記入。

### まず比較文の正確さを確かめる

| 照合先 | 読み手が取り違え得る点 | 決め手と提案 |
| --- | --- | --- |
| 0003　1.7-22 | 旧版でモデル関係の約束が全くなかったか。行使権を保有するだけでどんな請求項も約束に入るか | 1.4 §5.1と§6.4で対象行為を分ける。1.7 §2.5(b)が§2.3へ返す要件も確認する。[PR 21574](https://github.com/yutapr0117-design/portfolio/pull/21574) と重なる部分を一度だけ扱う |
| 0009　1.7-48 | 解散後の人格的利益を守る人が全ての約束について拘束されるか | §7.2(c)の冒頭は§2.5(c)と§2.6を名指す。末尾は著作者としての利益に触れる。両方を明示する |
| 0010　1.7-55 | 他人の権利行使を助けた場合と、自ら権利を行使した場合のどちらが責任制限から外れるか | 1.4 §14.2の既存範囲を明示し、§8.2(c)が他人への授権・幇助を扱う範囲と法的強制の限定を照合する |
| 0008　1.7-41 | 資料の抽出後、再利用だけが争われたときにも約束が残るか | §5.6は再利用にも触れる。措置を適用した主体の省略で、第三者の権限にまで及ぶ印象を残さない |

### その次に区別するもの

- 0001、0002、0005、0006、0007、0011は変更一覧の精度を上げる候補。省略が実際の差を逆転させるかどうかを見て判断する。
- 0004、0012は開示資料に置く例。**同じ結果で来歴が異なり得る事実だけで条文の欠陥とは判定できない。** 選択と学習を区別できる事実が残るなら、本文変更を見送る余地がある。
- 0013〜0016は条文の別案。現行案での反例が解決できず、変更で別の曖昧さを生まない場合に限って比較する。採否は未定。残りは検討資料と試験で、正式な審査報告として扱わない。

**英語での要約案**

> The distributed program alone may not reveal how a feature arose. A fitted setting and a pre-existing setting can be identical. A score can change which program ships without changing either candidate. Ask separately what the Work supplied, what act the claim covers, whether the Dedicator could grant the licence, and whose conduct the covenant reaches. These questions do not create a record-keeping condition.

## 英文修正12件と条文試案4件

固定コミットに対する候補。1〜12は資料だけを編集し、13〜16は比較用メモを追加する。判断の根拠を明確にするため、語数は対象の範囲だけを数えた。

### ORIGIN17-0001　旧版にも教示・体現のみなしがあったことを残す

[1.7-18 対象行](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/CHANGES-ACD-1.7.txt#L161-L168) ・ [1.7 §2.3](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L180-L206) ・ [1.4 §8.4](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.4.txt#L411-L426)

旧版の因果関係だけを読むと、仕様が既に機能を教えていた場合まで新規の許諾に数えやすい。

**対象**　`LICENSES/CHANGES-ACD-1.7.txt` L161–168　／　英文の増減 +1 語（空白区切り）

**現行の抜粋**

> which does not bind that licensee. For models and outputs, the infringing feature must be one the Work teaches or embodies, or one extracted or learned from it; a feature does not count merely because the Work was processed or was the starting point. ACD-1.4 asked only that the feature result, in whole or in part, from the content of the Work. Using the Work only to evaluate, align, or select may not by itself make that link, and may be read as outside the licence for models and outputs.

**置換案**

> which does not bind that prior licensee merely as such. For Computational Use or a Result, the infringing feature must be taught or embodied by the Work, or extracted or learned from its content. Processing the Work or starting with it does not by itself show learning or extraction. ACD-1.4 required the feature to result at least in part from the content and counted a feature the Work taught or embodied on that basis. Neither text sets a minimum quantity. Evaluation, alignment or selection alone may fall short under the draft.

**確かめ方**　同じ機能を明記した仕様と、採点だけに使った資料を比べる。旧版の教示・体現のみなしと分量の下限がない点を双方に記し、評価・整列・選択は事実次第とする。

**見送り条件**　旧版にもあった説明で差分が埋もれるなら、みなしの一文だけに縮める。

### ORIGIN17-0002　混合学習で許諾が広がる比較対象を絞る

[1.7-19 対象行](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/CHANGES-ACD-1.7.txt#L180-L182) ・ [1.7 §2.3](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L180-L206) ・ [1.4 §8.4](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.4.txt#L411-L426)

旧版にも部分的な因果関係を認める文がある。混合学習の全件を新たに保護するという説明は強すぎる。

**対象**　`LICENSES/CHANGES-ACD-1.7.txt` L180–182　／　英文の増減 +24 語（空白区切り）

**現行の抜粋**

> (errata E95). For a model or an output, a feature learned from the Work together with other material counts; ACD-1.4 left every feature added to the Work to its Section 8.1.

**置換案**

> (errata E95). For a Result, this draft expressly counts learning the feature from the Work's content together with other material. ACD-1.4 already allowed a feature to result in part from that content, but sent a feature added to the Work itself to Section 8.1 alone. Mixed inputs do not by themselves show a wider grant.

**確かめ方**　混合した学習データから得た機能と、元の作品自体へ機能を追加した場合を分ける。旧版で既に結果物に達する例を拡大の根拠に数えない。

**見送り条件**　両方の読みで同じ機能に届く場合には、拡大の例を組合せ側に限定する。

### ORIGIN17-0003　行使権だけを持つ場合にも行為と機能の要件を残す

[1.7-22 対象行](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/CHANGES-ACD-1.7.txt#L217-L221) ・ [1.7 §2.5](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L216-L256) ・ [1.4 §8.6](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.4.txt#L435-L445) ・ [関連PR 21574](https://github.com/yutapr0117-design/portfolio/pull/21574)

不行使の約束の説明だけでは、行使できる全特許や全製品が対象に見える。

**対象**　`LICENSES/CHANGES-ACD-1.7.txt` L217–221　／　英文の増減 +23 語（空白区切り）

**現行の抜粋**

> (Section 6.4) and no covenant. Paragraph (b) covers a claim the Dedicator owns but may not freely license, and one it may enforce but does not own, and protects anyone who obtains, directly or indirectly, a thing made by an act that Section 2.3 describes, in respect of that thing.

**置換案**

> (Section 6.4). Its Section 5.1 promised not to assert Covered Rights for use of the Work. Here the promise names use of a Result too. Paragraph (b) can reach a claim the Dedicator owns but cannot freely license, or may enforce without owning. The act must still infringe as Section 2.3 describes. Protection also extends to anyone obtaining, directly or indirectly, a thing made by such an act, in respect of that thing.

**確かめ方**　Dに行使権だけがあると仮定する。作品に由来する機能と独立の追加機能を比べ、Dの行使を抑える約束から所有者本人の許諾を導かない。

**見送り条件**　直前の旧版の約束についてはPR 21574を先に照合し、競合する部分は重ねない。

### ORIGIN17-0004　同一の配布物から機能の由来を復元できない例を添える

[LH-24 対象行](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7.known-limits.md#L87) ・ [1.7 §2.3](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L180-L206) ・ [1.4 §8.4](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.4.txt#L411-L426)

立証の難しさを述べる項目に、どの証拠でも判別できないかを示す最小例がない。

**対象**　`LICENSES/ACD-1.7.known-limits.md` L87–87　／　英文の増減 +44 語（空白区切り）

**現行の抜粋（この後に追記）**

> Other side: readers independently proposed a presumption.

**追記案**

> For example, a program fitted to a table and a pre-existing program merely scored on another table can ship as identical bytes. The bytes alone do not say which process supplied the feature. This example imposes no duty to keep or disclose training records.

**確かめ方**　同じ設定を観測表から推定した場合と、既存設定のまま採点した場合で、配布物だけを見た人が断定できないことを示す。証拠保存を利用条件にしない。

**見送り条件**　個人情報や非公開の学習入力を公開するよう求める読みに傾くなら採らない。

### ORIGIN17-0005　モデル内部のコピーと容器全体を分けて検討する

[1.7-8 対象行](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/CHANGES-ACD-1.7.txt#L78-L84) ・ [1.7 §1.8](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L102-L107) ・ [1.4 §8.4](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.4.txt#L411-L426)

コピーが作品に分類されても、その分類だけでは具体的請求項への許諾は確定しない。

**対象**　`LICENSES/CHANGES-ACD-1.7.txt` L78–84　／　英文の増減 +14 語（空白区切り）

**現行の抜粋**

> is the Work and not a Result, so the patent licence reaches it as the Work (Section 2.3(a)).

**置換案**

> is the Work, not itself a Result. For that copy, test the claim under Section 2.3(a), including the control requirement in Section 2.3. The surrounding model or output is a separate question.

**確かめ方**　出力中のコード片とその周囲の推定結果を別行にし、作品中の対象事項と請求項の支配を別々に確認する。

**見送り条件**　コピー一つでモデル全体が作品に変わるように読めたら戻す。

### ORIGIN17-0006　寄与を再収録したときの比較対象を最初の収録時に置く

[1.7-18 対象行](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/CHANGES-ACD-1.7.txt#L169-L171) ・ [1.7 §2.3](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L180-L206) ・ [1.4 §8.1](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.4.txt#L388-L396)

同じ修正が除去後に再収録されると、単に収録時と書くだけではどの版と組み合わせるかが曖昧になる。

**対象**　`LICENSES/CHANGES-ACD-1.7.txt` L169–171　／　英文の増減 +7 語（空白区切り）

**現行の抜粋**

> and a person who gives only Contributions licenses the combination with the project only as it stood when the Contribution went in, or when it was sent if it never went in.

**置換案**

> and where a Dedicator applies the Dedication to the Work only under Section 10.4, Section 2.3(a) considers each Contribution with the material it was sent for, as that material stood at first inclusion or, if never included, at submission.

**確かめ方**　版2で収録、版3で削除、版4で再収録した例では版2を選ぶ。一度も収録されない場合は送付時の説明も保つ。

**見送り条件**　この時点制限を学習した特徴にも及ぼす読みになる場合は見送る。

### ORIGIN17-0007　管理団体の表示から機械が対象を識別できる点を補う

[1.7-23 対象行](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/CHANGES-ACD-1.7.txt#L228-L230) ・ [1.7 §2.5](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L216-L256) ・ [1.4 §5.1](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.4.txt#L268-L279)

団体名だけの別表では、どの部分の何の権利かをたどれない。

**対象**　`LICENSES/CHANGES-ACD-1.7.txt` L228–230　／　英文の増減 +12 語（空白区切り）

**現行の抜粋**

> organisation must identify the organisation, the material, and the right, in a form that accompanies the Work, when it applies the Dedication to that material or includes it in the Work.

**置換案**

> organisation must identify the organisation, the material and the rights so assigned or entrusted, in a form accompanying the Work that lets a person or an automated system determine them, when applying the Dedication to that material or including it in the Work.

**確かめ方**　画像と音声を別の団体に預けた例で、同梱表示から素材、権利、団体を対応付ける。特定の形式を必須にしない。

**見送り条件**　機械可読形式だけを義務づける記述になれば採らない。

### ORIGIN17-0008　外側の素材にある作品を再利用する場合も説明する

[1.7-41 対象行](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/CHANGES-ACD-1.7.txt#L331-L336) ・ [1.7 §5.6](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L382-L394) ・ [1.4 §5.2](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.4.txt#L280-L323)

抽出後に再利用だけが争われる例と、第三者が設けた措置の例を区別する。

**対象**　`LICENSES/CHANGES-ACD-1.7.txt` L331–336　／　英文の増減 +7 語（空白区切り）

**現行の抜粋**

> not to use its rights in that material to stop You extracting the Work, and waives any power to forbid getting past a measure on that material in order to use the Work.

**置換案**

> not to assert rights in that material against extracting or re-utilising the Work. The Dedicator waives any power under circumvention law to forbid getting past a measure it applies to that material to exercise a permission given for the Work.

**確かめ方**　抽出と再利用の両方を明記し、技術的措置の主体と目的を限定する。外側全体への権利付与と読めないこと。

**見送り条件**　外部事業者の措置にまで放棄を広げて読めるなら戻す。

### ORIGIN17-0009　解散後に拘束される人を二つの条に限定して示す

[1.7-48 対象行](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/CHANGES-ACD-1.7.txt#L373-L380) ・ [1.7 §7.2](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L433-L453) ・ [1.4 §12.4](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.4.txt#L553-L556)

解散後の人格的利益を守る人に、特許や登録の約束も当然に及ぶように読める。

**対象**　`LICENSES/CHANGES-ACD-1.7.txt` L373–380　／　英文の増減 +19 語（空白区切り）

**現行の抜粋**

> Those who may enforce personal interests after a dissolution, as well as after a death, are bound however their entitlement arose.

**置換案**

> For Sections 2.5(c) and 2.6, the draft also names those entitled, however that came about, to exercise or enforce the Dedicator's Moral Rights in the Work or protection of the Dedicator's personal interests as an author after death or dissolution.

**確かめ方**　実演家の人格権の行使と著作者としての別個の保護を分け、§2.5(c)・§2.6に対象を限定する。

**見送り条件**　別の法律が実演家に与える独立保護まで解決したと読めるなら採らない。

### ORIGIN17-0010　他人の権利行使への協力と自分の違反を区別する

[1.7-55 対象行](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/CHANGES-ACD-1.7.txt#L414-L423) ・ [1.7 §8.2](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L491-L508) ・ [1.4 §14.2](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.4.txt#L594-L601)

請求を主張する行為と権利を行使する行為は別に列挙される。法令の強制がある場合の例外も位置が重要になる。

**対象**　`LICENSES/CHANGES-ACD-1.7.txt` L414–423　／　英文の増減 +38 語（空白区切り）

**現行の抜粋**

> Also outside it are authorising or assisting another person to assert a claim in breach of the covenants, other than as the law requires,

**置換案**

> ACD-1.4 Section 14.2 already left some acts by the Dedicator outside its limit. Section 8.2(c) now leaves out liability for asserting a claim or exercising a right in breach of Section 2.5, 5.1, 5.2, 5.3 or 5.6 and, unless required by law, for authorising or assisting another to do either in breach of those Sections. The limit also leaves out liability for

**確かめ方**　差止め以外の権利行使を助けた場合を読み、法令による強制の限定を他人への授権・幇助に置く。責任の発生自体を断定しない。

**見送り条件**　列挙にない条の違反を免責の外へ移す場合は不採用。

### ORIGIN17-0011　除外された寄与者の表示を再配布者へ転嫁しない

[1.7-63 対象行](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/CHANGES-ACD-1.7.txt#L490-L496) ・ [1.7 §10.4](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L584-L613) ・ [1.4 §2.6](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.4.txt#L168-L183)

複数著者の一人が適用を拒んだ際、表示責任の主体や匿名を維持する手段が一覧では追いにくい。

**対象**　`LICENSES/CHANGES-ACD-1.7.txt` L490–496　／　英文の増減 +35 語（空白区切り）

**現行の抜粋（この後に追記）**

> It must also identify material that was sent for inclusion but is not a Contribution, for example because no notice was shown.

**追記案**

> The undertaking binds that Dedicator alone. The identifier used on submission, including a pseudonym, may be used. The information must accompany the Work so a person or an automated system can tell what is excluded.

**確かめ方**　取り込む献呈者と単なる再配布者を分け、寄与時の仮名で表示できることを示す。

**見送り条件**　名前の新規収集や第三者への開示を求める読みが残れば見送る。

### ORIGIN17-0012　評価で選んだ既存モデルを学習の証拠として扱わない

[LH-54 対象行](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7.known-limits.md#L95) ・ [1.7 §2.3](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L180-L206) ・ [1.4 §8.4](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.4.txt#L411-L426)

順位が入れ替わる事実から機能の学習を推定すると、選んだ原因と設計した原因が混じる。

**対象**　`LICENSES/ACD-1.7.known-limits.md` L95–95　／　英文の増減 +44 語（空白区切り）

**現行の抜粋（この後に追記）**

> Other side: datasets are among the components for which the checklist of OSI's Open Source AI Definition asks for OSI-approved terms (`ACD-1.0.dig-2026-09.md` §1.95, in Japanese), so the first case falls where that checklist looks; the burden of showing where a feature came from is item 5.

**追記案**

> Changing an evaluation set may change which finished model is released without changing either model. That observation identifies a selection decision. It does not settle whether the Work taught or embodied the feature or whether the feature was extracted or learned from its content.

**確かめ方**　既存の二モデルの順位しか変わらない場合と、評価資料そのものが請求項の機能を教える場合を分ける。

**見送り条件**　新しい一律の選択除外に見えるなら不採用。

### ORIGIN17-0013　完成済みの候補を選ぶだけの処理を明記する

[LH-24・54 対象行](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L197-L198) ・ [1.7 §2.3](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L180-L206) ・ [1.4 §8.4](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.4.txt#L411-L426)

選択と学習の線引きを入れると、単なる順位の変更を学習の根拠とする読みを減らせるか。

**対象**　`LICENSES/ACD-1.7-DRAFT.txt` L197–198　／　英文の増減 +9 語（空白区切り）

**現行の抜粋**

> A feature is not learned or extracted from the Work merely because the Work was processed, or was the starting point for what was made.

**置換案**

> A feature is not learned or extracted from the Work merely because the Work was processed, served as a starting point, or was used only to choose among finished candidates without changing their features.

**確かめ方**　候補が固定なら順位の変化だけで学習としない。資料が機能自体を教える場合や、重みを再学習する場合を排除しない。1.7-18・19と不行使の約束への波及を再点検する。

**見送り条件**　選択による許諾を狭め得る。選択自体が対象機能の場合まで外れるなら保留。

### ORIGIN17-0014　一部のコピーと他の出力の分類を条文で切り分ける

[1.7-8 対象行](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L104-L106) ・ [1.7 §1.8](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L102-L107) ・ [1.4 §8.4](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.4.txt#L411-L426)

出力に原文が一行残っただけで結果物全体をコピー扱いするリスクを検討する。

**対象**　`LICENSES/ACD-1.7-DRAFT.txt` L104–106　／　英文の増減 +21 語（空白区切り）

**現行の抜粋（この後に追記）**

> A copy of the Work in any form, including object code compiled from it and a copy contained in a Result, is not itself a Result.

**追記案**

> The presence of such a copy does not by itself determine whether other material in the same output is a Result.

**確かめ方**　断片を除いた部分も自動処理に由来するかを個別判断する。複製物全体を形式変換した場合に、その一文から新たな許諾を導かない。

**見送り条件**　混合出力を過度に分割し、全体を一体として扱う読みを狭め得る。1.7-8・9と§5.6に影響があれば保留する。

### ORIGIN17-0015　条件なしの原則と責任制限を別の文にする

[LH-98 対象行](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L295-L296) ・ [1.7 §4.1](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L294-L299) ・ [1.4 §10.1](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.4.txt#L471-L474)

三つの例外を並べると、免責が利用者の新たな義務のように読める。

**対象**　`LICENSES/ACD-1.7-DRAFT.txt` L295–296　／　英文の増減 +1 語（空白区切り）

**現行の抜粋**

> in respect of Covered Material, other than in Your capacity as a Dedicator, so far as Section 7.2 binds You, or as Section 8 states.

**置換案**

> in respect of Covered Material except in Your capacity as a Dedicator or to the extent Section 7.2 binds You. This rule leaves Section 8 intact.

**確かめ方**　受領者、献呈者を兼ねる人、§7.2の承継人を別々に当てる。§8の効力を保ちつつ受領者に受諾や通知を求めない。1.7-28・29を再評価する。

**見送り条件**　責任制限を条件から外すことで合意成立の読みが変わるなら採らない。

### ORIGIN17-0016　比較資料の見出しで原版を特定する場合の扱いを試す

[PR 21624 対象行](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L618-L620) ・ [1.7 §10.5](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L614-L631) ・ [1.4 §16.4](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.4.txt#L669-L690) ・ [関連PR 21624](https://github.com/yutapr0117-design/portfolio/pull/21624)

新たなライセンスと誤認されない見え消しまで、版名を含む題で配れないか。

**対象**　`LICENSES/ACD-1.7-DRAFT.txt` L618–620　／　英文の増減 +28 語（空白区切り）

**現行の抜粋**

> not modifications.

**置換案**

> not modifications. A comparison may name the texts it compares in its title if it identifies itself as a comparison, marks the changes, and assigns no identifier to the comparison.

**確かめ方**　原文と差分を識別して比較と明示する場合だけを試す。変更済み全文を公式版と称する例、識別子を流用する例は許さない。1.4との差なしという記載も再判定する。

**見送り条件**　名称の制約に新しい例外を作る実質変更。現行の識別性を落とす場合や、比較との表示だけで改変版を流通できるなら見送る。

## 既存候補5本・OSD全10項・新規ライセンス基準8項

各欄は検討用の仮例と英文。実在の採用実績やOSIによる評価を示さない。番号は公式ページ内の掲載順。

### ORIGIN17-0017　0BSD ｜ 無条件の再配布だけで足りる案件を候補から外す

合成データのパラメータ表を表示なしで配る。提供者は関連特許を確認しておらず、採用者も明示の特許条項を求めていない。

> 0BSD allows broad use and redistribution without a notice condition. Identify a concrete reason to insist on an express patent promise before treating this workflow as a gap. Silence does not settle implied rights.

0BSDで配布できれば新設理由に数えない。別の特許確約も許容されるなら、文書を二つに分けた場合の承継や追跡の実費を比較する。

[1.7 §2.3](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L180-L206) ・ [1.7 §4.1](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L294-L299) ・ [1.7 §2.5](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L216-L256) ・ [OSIの原文](https://opensource.org/license/0bsd)

### ORIGIN17-0018　Apache-2.0 ｜ 寄与と対象プロジェクトで必ず実施する機能を先に調べる

推論コードの寄与単独で必ず実施する請求項と、別に得たモデルでだけ問題になる請求項を分ける。

> Check Apache §3 first for claims necessarily infringed by the contribution alone or with the work it was submitted to. Record the act and §4 distribution steps. A model trained later needs its own scope analysis.

§3の対象に入り§4の条件を処理できる例を外す。特許訴訟による終了が実務を妨げると主張する場合は誰が何を提訴するかを示す。

[1.7 §2.3](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L180-L206) ・ [1.7 §4.1](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L294-L299) ・ [1.7 §4.2](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L300-L313) ・ [OSIの原文](https://opensource.org/license/apache-2.0)

### ORIGIN17-0019　BSD-2-Clause-Patent ｜ 追加時点での組合せと学習後にできた機能を分ける

修正を取り込んだ時点で既に実施する場合と、後の別データで初めて成立する場合を比較する。

> Record the contribution, the receiving work at addition, and necessity at that time under BSD+Patent. The later model may require separate analysis. Test actual notice retention before claiming friction.

同梱通知を維持でき、追加時点の必然性で足りれば新設理由から除く。後発の組合せを一律に草案の対象にもしない。

[1.7 §2.3](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L180-L206) ・ [1.7 §10.4](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L584-L613) ・ [OSIの原文](https://opensource.org/license/bsd-2-clause-patent)

### ORIGIN17-0020　BlueOak-1.0.0 ｜ 同じソフトウェアに対する広い特許許諾を対照に置く

配布対象がプログラムそのものか、別のモデルかを記録する。配布先に全文か参照先を渡せると仮定する。

> Check the scope of “this software” in Blue Oak's patent grant. Record what the recipient receives under its notices rule. Ask whether a separate model falls within the software in this particular distribution.

同一ソフトに収まり告知も可能なら既存候補を残す。別モデルの扱いは明記の有無と解釈を区別し、対象外とは即断しない。

[1.7 §1.8](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L102-L107) ・ [1.7 §2.3](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L180-L206) ・ [1.7 §4.2](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L300-L313) ・ [OSIの原文](https://opensource.org/license/BlueOak-1.0.0)

### ORIGIN17-0021　AFL-3.0 ｜ 原作品に体現された機能を既存選択肢で再判定する

参照実装を変換して配る案件で、AFLの原作品に体現される請求項かを調べる。

> AFL §2 addresses claims embodied in the original work as furnished. Test whether the output qualifies as a derivative work. Check attribution, source access and the patent action clause independently of that scope test.

原作品と派生物で足りるか、ソース、表示、訴訟条項に対応できるかを別欄に残す。対象が同じなら出力という呼び名だけで差別化しない。

[1.7 §1.8](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L102-L107) ・ [1.7 §2.3](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L180-L206) ・ [1.7 §4.2](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L300-L313) ・ [OSIの原文](https://opensource.org/license/AFL-3.0)

### ORIGIN17-0022　OSD 1 ｜ 媒体の有償提供と利用料の強制を区別する

配布者はUSBを販売し、受領者は収録ソフトを別途無償配布する。

> Separate a price agreed for a copy supplied by the Dedicator from a royalty demanded on further distribution.

後の配布に対する支払や許可が必要と読めるなら、請求主体と根拠条を記録して再検討する。

[1.7 §2.2](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L165-L179) ・ [1.7 §2.4](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L207-L215) ・ [1.7 §5.4](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L351-L371) ・ [OSIの原文](https://opensource.org/osd)

### ORIGIN17-0023　OSD 2 ｜ 編集用ソースの入手経路を配布例で確かめる

バイナリ配布ページが終了し、生成済み中間コードだけが残った。

> The draft permits source and object distribution. Check that the example project actually offers the preferred editable form by a public, affordable route when it distributes only binaries in the package.

開発者が使う元の形式と取得経路を確認するまで、その配布例を成功例と呼ばない。草案に開示義務を付け足さない。

[1.7 §2.2](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L165-L179) ・ [1.7 §4.2](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L300-L313) ・ [OSIの原文](https://opensource.org/osd)

### ORIGIN17-0024　OSD 3 ｜ 改変した集合物を同条件で再配布する経路を示す

二つのファイルの一方を翻訳し、新規ファイルとまとめて原版と同じ条件で配る。

> Read the permission to prepare derivative and collective works with the distribution clauses. Distinguish permission over the original from authority to dedicate the added file.

改変と集合のどちらでも許諾の根拠を示す。adaptationに含まれない読みもLH-52に残し、追加分の権限は別途確認する。

[1.7 §2.2](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L165-L179) ・ [1.7 §4.3](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L314-L319) ・ [1.7 §5.1](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L327-L332) ・ [OSIの原文](https://opensource.org/osd)

### ORIGIN17-0025　OSD 4 ｜ 改変コードの名称と改変したライセンスの名称を分ける

コードだけに修正を施してビルドし、ライセンスの本文は変えない。

> Test distribution of the modified source and binary. The naming rule in §10.5 concerns the licence document. Review trademark questions separately.

パッチ差分しか配れない、またはコードの改名が必須という説明を検出したら§10.7へ戻る。

[1.7 §2.2](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L165-L179) ・ [1.7 §6.2](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L405-L409) ・ [1.7 §10.5](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L614-L631) ・ [1.7 §10.7](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L636-L641) ・ [OSIの原文](https://opensource.org/osd)

### ORIGIN17-0026　OSD 5 ｜ 利用者の属性と承継による拘束を別に評価する

個人・会社・非営利団体が同じファイルを取得する。次に一社だけが原著作者の権利を取得する。

> Change the identity of a passive recipient while keeping the chain of title fixed. Then change title alone and identify any additional undertakings.

受領者の属性だけで権利が減る読みを報告する。承継人の追加負担が及ぶ取得資産を明示する。

[1.7 §1.4](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L70-L73) ・ [1.7 §4.2](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L300-L313) ・ [1.7 §7.2](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L433-L453) ・ [OSIの原文](https://opensource.org/osd)

### ORIGIN17-0027　OSD 6 ｜ 学習だけを禁じる追記がある配布物を隔離する

全体の通知に研究目的のみと書き足す場合と、一つの資料を別条件に置く場合を比べる。

> Compare adding a field restriction to an application notice with placing identified material under separate terms. Record any genuine conflict about what was dedicated.

利用分野による制約を草案の選択肢にしない。対象の特定や意思表示に争いが残るファイルを合格例から外す。

[1.7 §3.1](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L276-L284) ・ [1.7 §4.2](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L300-L313) ・ [1.7 §10.2](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L549-L579) ・ [OSIの原文](https://opensource.org/osd)

### ORIGIN17-0028　OSD 7 ｜ 受領者への直接の許諾と受益者の立場を混同しない

二次配布先は別契約を結んでいない。配布前の利用者はまだコピーを受け取っていない。

> Identify the direct licence, the fallback offer where acceptance is needed, and the narrower beneficiary clause separately. Test the recipient who has signed nothing.

直接許諾を§7.4だけから導かない。受諾を要する法の下でいつ有効になるかはLH-70の未決事項に戻す。

[1.7 §2.4](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L207-L215) ・ [1.7 §4.2](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L300-L313) ・ [1.7 §7.4](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L458-L462) ・ [OSIの原文](https://opensource.org/osd)

### ORIGIN17-0029　OSD 8 ｜ 部品を別製品へ移すときの差を行為別に示す

同じコードを単体で再配布し、次に別の機器と組み合わせる。

> Test the unchanged component outside its package first. Only then vary the surrounding combination and identify whether it implicates a different patent claim.

元パッケージへの加入を取り出しの条件としない。別の組合せ特許に届かないことと配布先による制限を分ける。

[1.7 §1.2](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L58-L61) ・ [1.7 §2.3](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L180-L206) ・ [1.7 §5.6](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L382-L394) ・ [OSIの原文](https://opensource.org/osd)

### ORIGIN17-0030　OSD 9 ｜ 同梱する独立プログラムに約束が及ぶかを検討する

同じインストーラに別会社の編集ツールを入れる。次に編集ツール内へ原作の一部を入れる。

> Compare mere co-distribution with embedding a copy. Identify the obligor of §5.1 before attributing any restriction to the separate program.

独立プログラムの利用条件が変わる読みを洗い出す。同じ媒体で配るだけで献呈者になるとは扱わない。

[1.7 §4.3](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L314-L319) ・ [1.7 §5.1](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L327-L332) ・ [1.7 §5.5](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L372-L381) ・ [OSIの原文](https://opensource.org/osd)

### ORIGIN17-0031　OSD 10 ｜ メールと画面で同じ投稿前通知を検証する

メール受付とWeb受付の両方で投稿前に同じ文を見せる。配布物の利用はオフラインでも行う。

> Compare the timing, place and content of notice on two contribution channels. Test ordinary use without any click or account as a separate operation.

利用時の画面同意を条件にしない。メールの通知が投稿場所で提示されたかが不明なら、寄与の成立を保留する。

[1.7 §1.11](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L121-L136) ・ [1.7 §4.2](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L300-L313) ・ [1.7 §10.1](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L531-L548) ・ [OSIの原文](https://opensource.org/osd)

### ORIGIN17-0032　新規 1 ｜ 別の献呈者でも定義を書き換えず適用できるか

個人と財団が同じ権利を持つ同一の仮例を作り、通知の差だけを見る。

> Change the licensor while holding rights and authority constant. Check that the terms still work without editing the document or obtaining the Steward's permission.

固有名の変更が通知だけで済むことを確認する。版名の管理権限が素材の許諾に及ぶ読みは記録する。

[1.7 §1.3](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L62-L69) ・ [1.7 §10.3](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L580-L583) ・ [1.7 §10.6](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L632-L635) ・ [OSIの原文](https://opensource.org/licenses/review-process)

### ORIGIN17-0033　新規 2 ｜ 献呈者だけが得る利益と追加の約束を同時に示す

同じ事故で献呈者と単なる再配布者が請求を受ける。どちらも別の免責文を置いていない。

> Compare the protection of a Dedicator with that of a passive redistributor. Identify the additional covenants borne by the Dedicator. Do not assume one offsets the other.

免責の差を開示し、再配布者が自分で文を足せることだけで構造上の優遇が消えるとは結論しない。

[1.7 §4.3](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L314-L319) ・ [1.7 §5.1](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L327-L332) ・ [1.7 §8.2](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L491-L508) ・ [OSIの原文](https://opensource.org/licenses/review-process)

### ORIGIN17-0034　新規 3 ｜ 選定にしか使わないデータで結論が割れる場合を残す

完成した二候補に点を付け、順位で公開先を変える。どちらの機能も変更しない。

> Distinguish an evidentiary gap from disagreement over the meaning of learning. If the same complete facts produce materially different grants, send the wording back for review.

完全な記録でも異なる結果なら、単なる立証の難しさとして閉じない。§9.1で一方の解釈に決着したと扱わない。

[1.7 §1.8](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L102-L107) ・ [1.7 §2.3](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L180-L206) ・ [1.7 §9.1](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L511-L518) ・ [OSIの原文](https://opensource.org/licenses/review-process)

### ORIGIN17-0035　新規 4 ｜ 投稿の除外を決める主語と時点を復元する

雇用主の権限で投稿した本人が、自分のためだけに不適用を表明した。

> Ask readers to identify the speaker, principal, scope of authority, time, place and effect of the statement for each person. Read the discussion-only exclusion separately.

同じ印が全員に効く読みと本人だけに効く読みを区別し、どの語で判定したかを残す。

[1.7 §1.11](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L121-L136) ・ [1.7 §10.4](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L584-L613) ・ [OSIの原文](https://opensource.org/licenses/review-process)

### ORIGIN17-0036　新規 5 ｜ 追加条件と寄与時の留保で結果を比較する

同じ特許留保を全体の通知、寄与時の宣言、別条件を指定する狭い通知にそれぞれ置く。

> Classify each variant by person and material before testing the freedoms that remain. Keep unclear scope visible. Check OSD 3, 5, 6 and 9 expressly on every in-scope variant.

条件付きACDを有効な選択肢として残していないかを調べる。材料が対象外となる場合と判別不能な場合も記録する。

[1.7 §10.1](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L531-L548) ・ [1.7 §10.2](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L549-L579) ・ [1.7 §10.4](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L584-L613) ・ [OSIの原文](https://opensource.org/licenses/review-process)

### ORIGIN17-0037　新規 6 ｜ 未知の寄与者名と登録要請を実際に処理できるか

匿名の除外部分、管理団体へ預けた録音、公開登録に署名が必要な権利を同時に含む。

> Rehearse the accompanying disclosures using a pseudonym and an explicit unidentified entry. Cost the signature request and check whether the register requires public identity.

登録要件を確認できない場合は履行済みとしない。献呈者の負担を単なる利用者へ移さない。

[1.7 §2.5](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L216-L256) ・ [1.7 §7.6](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L472-L477) ・ [1.7 §10.4](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L584-L613) ・ [OSIの原文](https://opensource.org/licenses/review-process)

### ORIGIN17-0038　新規 7 ｜ 既存案で工程を完走できる場合に新設理由を撤回する

許諾できる請求項、機能の由来、配布対象、通知可否、訴訟条項の受容可否を先に固定する。

> Run the same release through each plausible existing licence. Record what actually fails, who needs the missing permission and whether a separate patent grant would solve it.

具体的な導入者の証拠がない限り需要は仮説。どれかで完走できる工程をそのまま独自性の根拠に使わない。

[1.7 §2.3](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L180-L206) ・ [1.7 §2.4](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L207-L215) ・ [1.7 §4.1](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L294-L299) ・ [OSIの原文](https://opensource.org/licenses/review-process)

### ORIGIN17-0039　新規 8 ｜ 通知例だけで全文の不足を補っていないか

通知、FAQ、このZIPを外し、定義から適用方法までの十節だけを渡す。

> Locate each operative permission and limit inside the ten sections. Treat the example notice as a summary and explanatory material as non-operative.

重要な許諾がFAQにしかない場合は本文の問題に戻す。外部文書を加えないと成立しない主張を削る。

[1.7 §1.1](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L56-L57) ・ [1.7 §10.1](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L531-L548) ・ [1.7 §10.7](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt#L636-L641) ・ [OSIの原文](https://opensource.org/licenses/review-process)
