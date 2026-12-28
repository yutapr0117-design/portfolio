# FORK17 の手書きの冊 1/2（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-28）／元の zip の sha256: `76d73e431d8c518c…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。元の zip では、1 組が `FORK17-NNNN.issue.md`・`.pr.md`・`.patch` の 3 つの file で、分野の dir に分かれている。ここでは名の後ろの部分だけを file の名にした。どれを採ったかは [READINGS-A.md](READINGS-A.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

## 先に判断する32件

OpenAI Codex (ChatGPT)　｜　内部検討用。英語の案はいずれも未採用。

### FORK17-0001　学習用コードの例で抽出・学習の二経路を残す

P0 ・ GAP / N3 ・ Issue ・ PR ・ 差分

開示第2節9項の総論には四経路があるが、後の推論例では教示・具現が必要に見える。コードからの抽出・混合学習がないという前提が例に欠ける。

#### 変更前

[対象箇所](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7.known-limits.md#L95)

> where the Work is a dataset and the claim covers a method of training on it, the dataset neither teaches nor embodies the method, so the claim is not reached; where the Work is training code and the claim covers an inference technique that the trained model performs, it is reached only if the code teaches or embodies that technique

#### 置換案

> if a dataset neither teaches nor embodies the training method and the method is neither extracted nor learned from its content, paragraph (b) supplies no route for that method. For an inference technique used by a trained model, check whether the training code teaches or embodies the technique or whether it was extracted or learned from the code’s content, including through processing with other material

**確認条件**　推論方式をコードから抽出したという事実だけを加えたとき、教示の有無だけでは排除できなくなる。無関係な訓練方式は引き続き除外する。

**留保**　古い試作の説明と現行文の読みを分ける。実際に学習したか、支配があるか、対象行為が抵触するかは別に立証する。

[§2.3](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L180-L205) ・ [§1.8](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L102-L106) ・ [§1.9](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L108-L112)　｜　[新規審査基準](https://opensource.org/licenses/review-process)

---

### FORK17-0002　集中管理団体への先行譲渡を当該権利に限定する

P0 ・ OSD7 / N3 ・ Issue ・ PR ・ 差分

開示第2節3項の gives nothing は録音の一部だけを譲った作者の残余権や独立の約束まで消えたと読める。

#### 変更前

[対象箇所](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7.known-limits.md#L83)

> An author who already assigned rights to a collecting society or publisher gives nothing, and that body could sue the recipient.

#### 置換案

> An author who assigned a right before dedication and never regained it cannot grant that right by authorship alone. The assignee may still have a claim. Check separately what the author retained, later acquired or could grant under a licence, and which promises the author made.

**確認条件**　録音の一権利だけ譲渡しコードの権利は保持した例で、両者への回答を分けられる。

**留保**　先行譲渡と委託を区別する。§2.5(a)の識別義務を通常の出版社へ広げない。

[§1.6](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L80-L88) ・ [§2.2](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L165-L178) ・ [§2.5](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L216-L255) ・ [§6.1](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L397-L403)　｜　[OSD](https://opensource.org/osd) ・ [新規審査基準](https://opensource.org/licenses/review-process)

---

### FORK17-0003　狭い通知の期限に対象版の収録条件を戻す

P0 ・ N3 / N5 / OSD7 ・ Issue ・ PR ・ 差分

1.6との差の説明中の material だけでは、寄与単体の送付や旧版の引渡しを期限に使いかねない。

#### 変更前

[対象箇所](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/CHANGES-ACD-1.7-FROM-1.6.txt#L28)

>       material in confidence may then place a narrower notice until the
>       material is first made available; read the other way, the ACD-1.6 wording

#### 置換案

>       material in confidence may place a narrower notice up to and including
>       the first time anyone makes the intended host material available as
>       Section 10.2 describes with the Contribution included. On the other
>       reading, the ACD-1.6 wording

**確認条件**　空の旧版、寄与を含む秘密版、寄与を含む適格な提供の順に渡す。最後の時点だけを拾い、同時の指定も含める。

**留保**　§10.4の本人単位の拒否時点とは分ける。1.4との差の固定用一覧とは別ファイル。

[§10.2](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L549-L578) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L584-L612)　｜　[OSD](https://opensource.org/osd) ・ [新規審査基準](https://opensource.org/licenses/review-process)

---

### FORK17-0004　投稿受付条件が欠けた場合の識別範囲を限定する

P0 ・ N1 / N6 / OSD7 ・ Issue ・ PR ・ 差分

開示第2節25項の最後の要約では、非献呈の素材ならすべて表示するとも、別途適用済みの投稿は必ず表示不要とも読める。

#### 変更前

[対象箇所](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7.known-limits.md#L125)

> Section 10.4 has the Dedicator identify material that is included but not dedicated.

#### 置換案

> Section 10.4 requires the including Dedicator to identify the submissions it specifies, including material submitted for inclusion that was not a Contribution. Check any independent application separately. For partial exclusions, record the persons concerned and flag missing identifications within that Section’s privacy limits.

**確認条件**　別途献呈したが事前告知のないパッチと、そもそも投稿経路を通らない外部素材を区別し、部分除外の匿名者を実名公開しない。

**留保**　個別の適用があるかは別の問い。受領者一般へ台帳作成を要求しない。

[§1.11](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L121-L135) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L584-L612)　｜　[OSD](https://opensource.org/osd) ・ [新規審査基準](https://opensource.org/licenses/review-process)

---

### FORK17-0005　作品の集合物を配る根拠に§4.3を併記する

P0 ・ OSD3 / OSD9 ・ Issue ・ PR ・ 差分

開示第2節8項はadaptationの範囲に焦点を当てるため、集合物の配布について別の条に直接ある語を見落としやすい。

#### 変更前

[対象箇所](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7.known-limits.md#L93)

> The four modification words and the one distribution word are deliberately left unchanged (agenda 34).

#### 置換案

> For distribution, Section 4.3 separately names a collection containing the Work. That helps with a collection that contains it, while leaving open how to classify a derivative that contains no identifiable copy. The wording of Section 2.2 was retained (agenda 34).

**確認条件**　同梱アーカイブは§4.3へ案内し、独立実装の派生物性は未決のまま残す。

**留保**　§4.3末尾の§5への留保と、他のソフトの権利を維持する。

[§2.2](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L165-L178) ・ [§4.3](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L314-L318) ・ [§5.1](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L327-L331)　｜　[OSD](https://opensource.org/osd)

---

### FORK17-0006　「効果は同じ」の評価主体と反対読みへの導線を補う

P1 ・ N3 / N4 ・ Issue ・ PR ・ 差分

逐条表は圧縮による効果を同じと判定する一方、1.6との差の冒頭は受領者に広い可能性を七か所に残している。判断の重みが異なる。

#### 変更前

[対象箇所](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-CLAUSE-REFERENCE-DRAFT.md#L12)

> 草案の条文を変える commit は、この表の行も直す

#### 置換案

> 草案の条文を変える commit は、この表の行も直す
>
> 表の「効果は同じ」は議題 136 の基準による起草側の評価である。受領者に少し広く読めると指摘された七か所（§1.11・§2.6・§4.4・§6.1・§6.4・§7.2(b)・§9.1）は [1.6 との差の冒頭](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/CHANGES-ACD-1.7-FROM-1.6.txt) と、そこに示す二人の読みの記録も参照する。

**確認条件**　七か所と元資料の列挙が一致し、意図した変更§2.1と§10.2をその七か所に加えていない。

**留保**　七か所で効果が確実に変わったと断定しない。表の列、項数、語数欄は維持する。

[§1.11](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L121-L135) ・ [§2.6](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L257-L265) ・ [§4.4](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L320-L323) ・ [§6.1](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L397-L403) ・ [§6.4](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L416-L421) ・ [§7.2](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L433-L452) ・ [§9.1](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L511-L517)　｜　[新規審査基準](https://opensource.org/licenses/review-process)

---

### FORK17-0007　秘密義務のない一人が代理受領者のときを除く

P1 ・ N3 / N6 ・ Issue ・ PR ・ 差分

逐条表の§10.2は非秘密の一人への提供を例にするが、本人の代理として受領する者も非秘密であり得る。

#### 変更前

[対象箇所](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-CLAUSE-REFERENCE-DRAFT.md#L54)

> （守秘義務を負わない 1 人への交付も含む）

#### 置換案

> （本人のために受け取る者ではなく、かつ守秘義務も負わない 1 人への所定の交付を含む）

**確認条件**　本人のために受け取る配送代理人と、独立の購入者を、守秘義務なしに固定して比べる。後者だけが例になる。

**留保**　代理は形式的な肩書だけでは確定しない。同時の指定を排除しない。

[§10.2](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L549-L578) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L584-L612)　｜　[新規審査基準](https://opensource.org/licenses/review-process)

---

### FORK17-0008　証拠不足を否定の証拠として扱わない

P1 ・ N3 / GAP ・ Issue ・ PR ・ 差分

開示第2節5項は混合学習の証明困難を述べる。教示や具現の資料が別にある場合と、全く入力の履歴しかない場合を切り分けたい。

#### 変更前

[対象箇所](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7.known-limits.md#L87)

> The text does not decide the burden of proof, following the errata E6 line

#### 置換案

> An input log alone does not establish extraction or learning. Check separately whether the Work teaches or embodies the feature. Keep an unknown origin distinct from evidence that all four routes fail. The text does not decide the burden of proof, following the errata E6 line

**確認条件**　入力ログだけ、教示した記述あり、独立起源かつ四経路なし、の三例が別々の扱いになる。

**留保**　追跡用ログを利用の必須条件に加えない。法定の立証責任は未判断。

[§2.3](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L180-L205) ・ [§2.5](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L216-L255)　｜　[新規審査基準](https://opensource.org/licenses/review-process)

---

### FORK17-0009　モデル販売の例から(b)だけを取り除く反証試験

P0 ・ GAP / N7 ・ Issue ・ PR ・ 差分

典型例が§2.3(a)でも救われるなら、(b)を独立の差とする根拠が弱い。

#### 英語の検討メモ

Hold the seller, claim and transaction fixed. Assume a model contains no copy, is outside the derivative route, and implements a feature learned from the Work. The Dedicator can license the claim and the sale would otherwise infringe it. Remove paragraph (b) in the thought experiment. Identify any remaining express licence for this sale, then test the competing licences on the same facts.

**確認条件**　派生物の仮定だけを反転させ、(a)が別に成立し得るなら独自の実例から外す。

**留保**　先に実例と請求項対照の裏付けを得る。思考実験は需要又は既存許諾の不足の証拠にはならない。

[§1.8](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L102-L106) ・ [§2.3](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L180-L205) ・ [§2.4](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L207-L214) ・ [§4.1](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L294-L298)　｜　[新規審査基準](https://opensource.org/licenses/review-process)

---

### FORK17-0010　Blue Oakで最も強い反論を先に試す

P0 ・ GAP / N7 ・ Issue ・ PR ・ 差分

結果だけの販売で元のソフトのコピーを渡さなければ、通知の差をその取引の負担と呼べない場合がある。

#### 英語の検討メモ

Try the broad reading of Blue Oak’s patent grant first. Separate processing the software, selling a model alone, and shipping the model with a copy of the code. For the second transaction, identify a reason to read the patent clause narrowly before claiming a difference. For the third, compare the notice and cure provisions.

**確認条件**　コードを同梱する場合としない場合を併記する。後者で通知が必ず必要という記載を残さない。

**留保**　承諾条項も別途比較する。Blue Oakが同じ結果を与え得るなら、その反論を明記する。

[§2.3](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L180-L205) ・ [§4.1](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L294-L298) ・ [§4.2](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L300-L312)　｜　[新規審査基準](https://opensource.org/licenses/review-process) ・ [BlueOak-1.0.0](https://opensource.org/license/BlueOak-1.0.0)

---

### FORK17-0011　UPLのLarger Worksに最も有利な仮定を置く

P0 ・ GAP / N7 ・ Issue ・ PR ・ 差分

比較製品がリストに載っていない例だけでは、列挙可能な製品に対するUPLの強さが抜ける。

#### 英語の検討メモ

Use a generated software product that is expressly listed in lrgrwrks.txt and to which the licensor contributes. Test a second product created after the list was shipped. Compare patent scope for each, then examine notices on copies or substantial portions of the Software separately.

**確認条件**　既知の製品と未知の後発製品を分け、指定の有無と入力コピーの有無を二列にする。

**留保**　学習済み重みが必ず指定可能なソフトウェアであるとは置かない。

[§1.8](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L102-L106) ・ [§2.3](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L180-L205) ・ [§4.2](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L300-L312)　｜　[新規審査基準](https://opensource.org/licenses/review-process) ・ [UPL-1.0](https://opensource.org/license/UPL-1.0)

---

### FORK17-0012　Apacheの反訴と第三者からの被訴を切り分ける

P1 ・ GAP / N7 ・ Issue ・ PR ・ 差分

訴訟一般で終了すると要約すると、相手から提訴された売り手だけを例に不当な差を作る。

#### 英語の検討メモ

Compare a passive defendant with a recipient who files a patent counterclaim alleging infringement by the Work. Track which patent licence for which Work is at issue. Keep copyright permission in a separate column.

**確認条件**　相手の提訴、本人の対象特許反訴、無関係の著作権訴訟で同じ結論にしない。

**留保**　ACDの非終了も他者の権利を消さない。

[§2.3](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L180-L205) ・ [§2.4](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L207-L214) ・ [§4.1](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L294-L298)　｜　[新規審査基準](https://opensource.org/licenses/review-process) ・ [Apache-2.0](https://opensource.org/license/Apache-2.0)

---

### FORK17-0013　BSD+Patentの結合時点を実際の取込版で比べる

P1 ・ GAP / N7 ・ Issue ・ PR ・ 差分

両文とも寄与と結合を扱うが、未採用の投稿と取込み後の別部品は同じ事案ではない。

#### 英語の検討メモ

Record the branch at submission, the tree at first inclusion, and the released tree. For BSD+Patent, examine necessary infringement on addition. For a contribution dedicated only through Section 10.4, test the ACD snapshot separately and retain the independent single-component question.

**確認条件**　未採用の投稿では取込みのあった前提を外し、ACDの提出時の代替基準を確認する。

**留保**　二つのContribution定義を先に照合し、一方の該当性を他方へ移さない。

[§1.11](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L121-L135) ・ [§2.3](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L180-L205) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L584-L612)　｜　[新規審査基準](https://opensource.org/licenses/review-process) ・ [BSD-2-Clause-Patent](https://opensource.org/license/BSD-2-Clause-Patent)

---

### FORK17-0014　0BSDで足りる事業者を比較対象に残す

P1 ・ GAP / N7 ・ Issue ・ PR ・ 差分

特許を持たないコード作者の例で、訓練という語があることだけを独自性に使うのは弱い。

#### 英語の検討メモ

Ask a distributor using 0BSD which concrete transaction it cannot already complete. If the answer is limited to ordinary copying and modification, retire that example. A meaningful comparison needs an identifiable patent claim, a licensor able to grant it and a downstream act.

**確認条件**　特許を持たない例を負の対照とし、特許がある例でも支配権を別途確認する。

**留保**　特許への明示言及がないことから、黙示的な許諾もないとは言えない。

[§2.2](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L165-L178) ・ [§2.3](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L180-L205) ・ [§4.2](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L300-L312)　｜　[新規審査基準](https://opensource.org/licenses/review-process) ・ [0BSD](https://opensource.org/license/0BSD)

---

### FORK17-0015　MIT-0の広い利用許可と特許の明文を別の欄に置く

P1 ・ GAP / N7 ・ Issue ・ PR ・ 差分

再許諾や販売ができるという理由だけでは、MIT-0で欠ける具体的な根拠を示せない。

#### 英語の検討メモ

Give MIT-0 full credit for broad software dealings, including sublicensing and sales. Identify the exact patent permission sought for a separate generated product. Mark the absence of express patent wording separately from any implied permission under applicable law.

**確認条件**　再許諾の可否のみを独自性の欄から除き、法による含意を未確認として残す。

**留保**　販売先が受けるソフトウェアのコピーと生成物だけの場合を混ぜない。

[§2.2](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L165-L178) ・ [§2.3](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L180-L205) ・ [§6.1](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L397-L403)　｜　[新規審査基準](https://opensource.org/licenses/review-process) ・ [MIT-0](https://opensource.org/license/MIT-0)

---

### FORK17-0016　Unlicenseの放棄が有効な場合も対照に含める

P1 ・ GAP / N7 ・ Issue ・ PR ・ 差分

放棄できない法域だけでは独立許諾が必要な理由を過大に見せる。

#### 英語の検討メモ

Run the same copyright example once with an effective public-domain dedication and once without. Identify the permission language still available in each text. Reserve the patent question for a separate transaction involving an actual claim.

**確認条件**　両文の許諾文を確認し、放棄が無効なら直ちに全権利が欠けるという説明を除く。

**留保**　公有化の法的効力は国別の検討事項。

[§2.1](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L152-L163) ・ [§2.2](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L165-L178) ・ [§2.7](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L267-L272)　｜　[新規審査基準](https://opensource.org/licenses/review-process) ・ [Unlicense](https://opensource.org/license/Unlicense)

---

### FORK17-0017　有償の複製と有償の許諾を領収書で分ける

P1 ・ OSD1 ・ Issue ・ PR ・ 差分

複製代の例外を、再配布一回ごとの利用料を要求できる根拠として読ませない。

#### 英語の検討メモ

Keep a receipt for one delivered copy next to a proposed royalty for each downstream sale. Ask which amount the Dedicator is collecting and for what. Section 5.4(c) separates the copy or service from payment for permission. A downstream seller can set its own sale price.

**確認条件**　複製を有償で渡した後、受領者が別価格で再配布できるかを確認する。

**留保**　支払済みのサービス契約や第三者料金の適否は別。

[§2.2](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L165-L178) ・ [§2.4](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L207-L214) ・ [§4.3](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L314-L318) ・ [§5.4](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L351-L370)　｜　[OSD](https://opensource.org/osd)

---

### FORK17-0018　ソース配布の許可と実際の入手を二段で示す

P0 ・ OSD2 / N6 ・ Issue ・ PR ・ 差分

バイナリだけを掲げた実例で、ソースを渡す許可を入手可能性の証明と誤認する恐れがある。

#### 英語の検討メモ

Record the editable source revision, retrieval method, cost and relation to the distributed binary. Identify the files a developer would edit. Record source distribution permission separately. The absence of a disclosure duty in Section 4.2 supplies no download location.

**確認条件**　別の開発者が編集に使える元ファイルを実際に入手できるまで、実例の欄を未確認にする。

**留保**　これは適用例の検証であり、全受領者に新たな提供義務を課す案ではない。

[§2.2](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L165-L178) ・ [§4.2](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L300-L312) ・ [§8.1](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L480-L489)　｜　[OSD](https://opensource.org/osd) ・ [新規審査基準](https://opensource.org/licenses/review-process)

---

### FORK17-0019　改変物を同じ条件で配る手順を実演する

P0 ・ OSD3 / N1 ・ Issue ・ PR ・ 差分

元の通知を残すだけで自作部分にも同じ条項が自動適用されると誤認し得る。

#### 英語の検討メモ

Modify one source file, retain the original author’s notice and prepare a separate, deliberate application to the modifier’s own change. Show the distribution of both on the same terms. Compare a second branch where the modifier only preserves the inherited notice.

**確認条件**　二枝の差が自作部分への適用だけで、元部分の直接許諾は維持されることを示す。

**留保**　実際に不可逆の献呈は行わず、表示例は模擬ファイルに置く。

[§2.2](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L165-L178) ・ [§4.3](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L314-L318) ・ [§10.2](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L549-L578) ・ [§10.3](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L580-L582)　｜　[OSD](https://opensource.org/osd) ・ [新規審査基準](https://opensource.org/licenses/review-process)

---

### FORK17-0020　変更ビルドと変更したライセンス文書を別々に配る

P1 ・ OSD4 / N8 ・ Issue ・ PR ・ 差分

ライセンス名の保護が実行ファイルの名称指定と取り違えられる。

#### 英語の検討メモ

Place an executable built from modified source beside an edited copy of the licence. Apply the document naming rule to the edited text. For the executable, examine the software grant and any separate trademark interests.

**確認条件**　実行ファイルを改名しなくても§10.5だけでは拒否されず、改変した文書の名称は別途検査される。

**留保**　商標又は虚偽表示に関する許諾を主張しない。

[§1.2](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L58-L60) ・ [§2.2](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L165-L178) ・ [§10.5](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L614-L630) ・ [§10.7](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L636-L639)　｜　[OSD](https://opensource.org/osd) ・ [新規審査基準](https://opensource.org/licenses/review-process)

---

### FORK17-0021　匿名の受領と登記書類の請求を分ける

P1 ・ OSD5 / N2 ・ Issue ・ PR ・ 差分

登記のための身元情報の不足が、受領者資格を左右するかのように見える。

#### 英語の検討メモ

Test a pseudonymous recipient and an incorporated recipient receiving identical copies. Add a request for a register-specific signature only in a second step. Document any recordation obstacle separately from the direct licence.

**確認条件**　受領者の属性だけを替えた二例で、直接許諾の説明が変わらない。

**留保**　公簿への記録や公示の効力まで同等とは断言できない。

[§1.4](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L70-L72) ・ [§2.4](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L207-L214) ・ [§4.2](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L300-L312) ・ [§7.6](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L472-L476)　｜　[OSD](https://opensource.org/osd) ・ [新規審査基準](https://opensource.org/licenses/review-process)

---

### FORK17-0022　研究限定のお願いが規約に移ったときの主体を特定する

P1 ・ OSD6 / N3 ・ Issue ・ PR ・ 差分

用途制限の希望、別契約、純粋なサービス条件が同じものに見える。

#### 英語の検討メモ

Compare a citation request in a README, a field restriction imposed by the Dedicator on a delivered copy, and a rule governing only a hosted computation. Identify the actor, the copy and the object of the term before applying Section 5.

**確認条件**　営利利用の可否を三例で点検し、サービスの例外を複製に持ち出さない。

**留保**　合意の成否や独立の契約違反をここでは判定しない。

[§4.2](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L300-L312) ・ [§4.4](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L320-L323) ・ [§5.1](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L327-L331) ・ [§5.5](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L372-L380)　｜　[OSD](https://opensource.org/osd) ・ [新規審査基準](https://opensource.org/licenses/review-process)

---

### FORK17-0023　通知のないミラーからの受領で追加同意を点検する

P1 ・ OSD7 / N5 ・ Issue ・ PR ・ 差分

許諾が直接であることと、特定法域で承諾が必要な可能性に同じ回答を使えない。

#### 英語の検討メモ

Trace one file through two mirrors. Identify the original Dedicator as the source of the direct grant. Where acceptance is required by law, identify what conduct might accept the standing offer and record the period before that conduct as unresolved.

**確認条件**　ミラーが独自のライセンスを一つ発行しなくても、元の許諾経路を説明できる。

**留保**　現地法での成立時点と未知の受領者による承諾は未確定。

[§2.4](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L207-L214) ・ [§4.2](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L300-L312) ・ [§6.1](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L397-L403)　｜　[OSD](https://opensource.org/osd) ・ [新規審査基準](https://opensource.org/licenses/review-process)

---

### FORK17-0024　製品から切り出した部品の著作権と特許を分ける

P1 ・ OSD8 / N3 ・ Issue ・ PR ・ 差分

結合で抵触する請求項の変化を、特定製品に入っていなければ当該コードが使えないという制限と混同し得る。

#### 英語の検討メモ

Extract a separable parser and redistribute it alone. Trace its copyright grant without the original product. Then repeat the patent analysis on the parser alone and on the documented combination. A change in the technical act calls for a separate claim analysis.

**確認条件**　製品名だけの変更と、実際に機能が減る変更の二例を区別する。

**留保**　抽出物の由来と可分性が不明なら結論を保留する。

[§1.2](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L58-L60) ・ [§2.2](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L165-L178) ・ [§2.3](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L180-L205) ・ [§2.4](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L207-L214)　｜　[OSD](https://opensource.org/osd) ・ [新規審査基準](https://opensource.org/licenses/review-process)

---

### FORK17-0025　隣の独立アプリに条件を及ぼさないことを示す

P1 ・ OSD9 / N3 ・ Issue ・ PR ・ 差分

一枚のイメージに入れたというだけで二つのアプリに同じ条件が付くという読みを防ぐ。

#### 英語の検討メモ

Use a disk image containing the Work and a separately authored program. Label their distinct boundaries, grants and notices. Repeat with a copied function inside the other program. Track the copied part under Section 5.6 without extending the analysis to the entire image.

**確認条件**　単純な並置と実際のコード複製を別の表にして、独立部分の条件が変更されないことを示す。

**留保**　§5.6が参照する献呈者の他素材という前提を満たす例で後段を試す。

[§1.2](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L58-L60) ・ [§4.3](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L314-L318) ・ [§5.5](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L372-L380) ・ [§5.6](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L382-L393)　｜　[OSD](https://opensource.org/osd) ・ [新規審査基準](https://opensource.org/licenses/review-process)

---

### FORK17-0026　送信画面がない投稿経路を確認する

P1 ・ OSD10 / N6 ・ Issue ・ PR ・ 差分

送信前の告知を表示できない手段が、利用者全員に特定の画面を要求する条件と誤解され得る。

#### 英語の検討メモ

Trace ordinary use from removable media, a patch sent by email with prior notice at the submission point, and an automated upload with no such notice. Evaluate the contribution route in each submission separately. Preserve the original recipient’s grant in all three examples.

**確認条件**　画面もアカウントもない受領者にクリックを求めず、投稿ルートだけを再評価する。

**留保**　メールの事前表示が実際に要件を満たすかは事実の確認を要する。

[§1.11](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L121-L135) ・ [§2.4](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L207-L214) ・ [§4.2](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L300-L312) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L584-L612)　｜　[OSD](https://opensource.org/osd) ・ [新規審査基準](https://opensource.org/licenses/review-process)

---

### FORK17-0027　二人の独立した採用者が本文を変えずに使えるか試す

P1 ・ N1 / N2 ・ Issue ・ PR ・ 差分

Stewardだけに認める文書上の行為が、作品の権利での優遇と取り違えられる。

#### 英語の検討メモ

Use the same unedited terms for two unrelated hypothetical publishers. Change only their external notices and material descriptions. Identify exactly one document-governance action that differs for the Steward, then check whether it changes either publisher’s software grant.

**確認条件**　同じ版の本文のまま別々の告知を作り、作品上の許諾に差がないかを確認する。

**留保**　法域や権原の相違による差は別に記録する。

[§1.3](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L62-L68) ・ [§10.1](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L531-L547) ・ [§10.3](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L580-L582) ・ [§10.6](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L632-L634) ・ [§10.7](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L636-L639)　｜　[新規審査基準](https://opensource.org/licenses/review-process)

---

### FORK17-0028　受領者も献呈者になる例で§9.1の使い過ぎを防ぐ

P1 ・ N2 / N3 / N5 ・ Issue ・ PR ・ 差分

受領者に有利な解釈を、同じ人物が負う約束や責任制限にも機械的に適用し得る。

#### 英語の検討メモ

Give one developer three roles across three files. They receive the first, dedicate their own edit to the second and acquire a listed right in the third. Label the capacity in which each interpretive argument is advanced. Check Section 8 independently.

**確認条件**　同じ人物でも受領、本人の献呈、承継拘束を入れ替え、解釈規則が使える範囲を区別する。

**留保**　文言で支えられない許諾を解釈原則だけで作らない。

[§4.1](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L294-L298) ・ [§7.2](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L433-L452) ・ [§8.2](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L491-L507) ・ [§9.1](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L511-L517)　｜　[新規審査基準](https://opensource.org/licenses/review-process)

---

### FORK17-0029　無告知のパッチが混在する実装の手間を測る

P0 ・ N6 / OSD7 ・ Issue ・ PR ・ 差分

事前告知の欠落そのものと、組込み後に除外資料を識別できない問題は独立している。

#### 英語の検討メモ

Build a disposable fixture with three submissions. Give one a full prior notice, one only a repository badge, and one a person-specific exclusion. Ask an uninvolved maintainer to recover the affected files and pseudonymous actors from the accompanying record. Record misses and elapsed time.

**確認条件**　識別できないものを空欄のまま残さず未知と記録する。架空の成功件数を置かない。

**留保**　この実地試験の実施と、法的に十分な開示かの判断は未了。

[§1.11](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L121-L135) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L584-L612) ・ [§8.2](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L491-L507)　｜　[OSD](https://opensource.org/osd) ・ [新規審査基準](https://opensource.org/licenses/review-process)

---

### FORK17-0030　原文だけで判断できる範囲を示す

P1 ・ N4 / N8 ・ Issue ・ PR ・ 差分

解説や試験コードがないと許諾が発生しない構成に読まれないようにする。

#### 英語の検討メモ

Give a reader only the proposed English terms. Ask who grants the copyright licence, what limits the patent grant, and how the document is applied. Record every answer that instead relies on an FAQ, a test result or a changing external policy. Route material gaps back to the drafter.

**確認条件**　根拠欄は本文の節番号で埋め、説明資料を追加条件として参照する行を残さない。

**留保**　事実の確認や外部法の適用まで不要になるわけではない。

[§1.1](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L56-L56) ・ [§2.7](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L267-L272) ・ [§9.3](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L526-L527) ・ [§10.7](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L636-L639)　｜　[新規審査基準](https://opensource.org/licenses/review-process)

---

### FORK17-0031　審査へ回す版・法務確認・実利用を同じ版で照合する

P0 ・ PROC / N8 ・ Issue ・ PR ・ 差分

議論された版、採用中の版、候補の版を混ぜると、利用実績と法務確認の説明を誤る。

#### 英語の検討メモ

Keep a version-specific register with the exact plain-text candidate, the steward and human submitter, contact details, any existing identifiers, projects actually using that version, and the scope and authorship of any legal review. Check OSD 3, 5, 6 and 9 explicitly. Verify current submission instructions again on the day of a decision.

**確認条件**　1.6の適用を1.7の実績へ転記しない。弁護士による確認、識別子、投稿権限が不明なら未確認と記録する。

**留保**　提出を促す完成メールではない。候補決定や公開投稿はオーナーの判断に残す。

[§1.1](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L56-L56) ・ [§10.1](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L531-L547) ・ [§10.3](https://github.com/yutapr0117-design/portfolio/blob/e3c34602455e0748fa0961155ee4ae06c506e029/LICENSES/ACD-1.7-DRAFT.txt#L580-L582)　｜　[新規審査基準](https://opensource.org/licenses/review-process)

---
