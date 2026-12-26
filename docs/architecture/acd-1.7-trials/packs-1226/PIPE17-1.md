# PIPE17 の手書きの冊 1/2（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-26）／元の zip の sha256: `08a3de30cac8ad87…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。どれを採ったかは [READINGS-B.md](READINGS-B.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

## 比較記録と実務者向け質問集

OpenAI Codex / ChatGPT（OpenAI）　／　未投稿　／　非規範・採否未定

### PIPE17-0001　Q3で1.6から変わっていない特許の一文を特定する

A　／　新規4　／　[Q3 比較表・元の記述](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/QUESTIONS-FOR-PRACTITIONERS.md#L29)　／　草案 [§2.3](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L180)　／　[1.5](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.5.txt#L139)・[1.6](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.6.txt#L173)

1.5の最終文は証拠の述べ方だった。1.6で学習・抽出の否定形に変わり、1.7の同じ箇所はそのまま。寄稿者の組合せを扱う次の段落と混同しやすい。

元の語句

> ACD-1.6 rewords this sentence, and the 1.7 draft again, to

差し替え案

> In ACD-1.6 and in the ACD-1.7 draft the sentence reads

**確認方法**　1.5、1.6、1.7の§2.3(b)末文を空白正規化して比較。1.5≠1.6、1.6＝1.7となること。§2.3全体の同一性を主張しない。

### PIPE17-0002　ベンチマークでの選択と、明示された教示を切り分ける

A　／　新規3・7　／　[1.7-18・元の記述](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/CHANGES-ACD-1.7.txt#L155)　／　草案 [§1.8](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L102)、[§1.9](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L108)、[§2.3](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L180)　／　1.4 [§6.1](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L333)、[§8.1](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L388)、[§8.4](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L411)、[§8.5](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L427)

評価しか行わなかった場合でも、ベンチマークの内容自体が問題の特徴を教えている場合がある。選択だけで学習を証明できない例に、教示経路まで閉じる読みを持ち込まない。

元の語句

> outside the licence for models and outputs.

差し替え案

> outside the licence for models and outputs. Check separately whether the Work itself teaches or embodies that feature, even where its use was limited to evaluation.

**確認方法**　正答番号しか収めない評価表と、機能の実装手順を収めた評価表で、同じ候補を選ぶ。後者に残る教示経路を読み手が挙げられること。

### PIPE17-0003　他資料と共同で学んだ特徴と、後から付けた機能を区別する

A　／　新規3・7　／　[1.7-19・元の記述](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/CHANGES-ACD-1.7.txt#L174)　／　草案 [§1.8](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L102)、[§2.3](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L180)　／　1.4 [§8.1](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L388)、[§8.4](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L411)

旧§8.4には一部でも内容に起因する場合という語がある。共同学習のすべてが旧版の外にあったように読むと、変更の利点が大きく見える。

元の語句

> ACD-1.4 left every feature added to the Work to its Section 8.1.

差し替え案

> ACD-1.4 left a feature added to the Work to its Section 8.1. Its Section 8.4 could already reach a feature of an output resulting in part from the content of the Work. The express reference to learning with other material settles that case here.

**確認方法**　同じ機能を外付けした版と、二つの資料で学んだモデルで読み分ける。旧§8.4の in part が対照に残ること。

### PIPE17-0004　寄稿の受付条件だけでは別条件による除外にならない場合を示す

A　／　新規6　／　[1.7-10・元の記述](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/CHANGES-ACD-1.7.txt#L89)　／　草案 [§1.11](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L121)、[§5.4](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L351)、[§10.4](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L584)　／　1.4 [§1.9](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L121)

来歴を答える受付条件があるだけで、寄稿に別の利用条件を課したと読める。§1.11には§5.4(d)単独の扱いが明記されている。

元の語句

> under other terms is not a Contribution, and a mark

差し替え案

> under other terms instead is not a Contribution. A term about the Contribution within Section 5.4(d) alone does not have that effect. A mark

**確認方法**　来歴の確認だけを求めた受付と、別ライセンスを代わりに適用する受付で、同じ除外理由を使わないこと。

### PIPE17-0005　埋め込まれたコピーそのものと処理行為を別に問う

A　／　新規3　／　[1.7-8・元の記述](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/CHANGES-ACD-1.7.txt#L78)　／　草案 [§1.8](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L102)、[§1.9](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L108)、[§2.3](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L180)　／　1.4 [§1.7](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L109)、[§5.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L280)、[§8.4](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L411)

原作を内部に持つモデルを例に、コピーの分類から処理行為まで§2.3(a)だけで決める誤読が生じうる。

元の語句

> so the patent licence reaches it as the Work (Section 2.3(a)).

差し替え案

> so Section 2.3(a) is the test for it as the Work. Whether an act of processing it qualifies under Section 2.3(b) is a separate question.

**確認方法**　同梱されたコンパイル済みコピーの移転と、そのコピーを入力にした処理に別々の行を用意する。どちらについても特許許諾を断定しない。

### PIPE17-0006　間接的なResultに及ぶ約束に献呈者自身の別素材の限界を添える

B　／　新規3　／　[1.7-9・元の記述](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/CHANGES-ACD-1.7.txt#L85)　／　草案 [§1.8](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L102)、[§2.5](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L216)、[§5.5](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L372)、[§5.6](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L382)　／　1.4 [§1.7](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L109)、[§8.4](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L411)

1.7-9だけを読むと、献呈者が作った別素材に対する固有の権利まで§2.5(d)で常に封じたように見える。1.7-22と同じ境界を示したい。

元の語句

> (Section 2.5(d)).

差し替え案

> (Section 2.5(d)), subject to Sections 5.4 and 5.5. For a copy of the Work within the material described in Section 5.5, see Section 5.6.

**確認方法**　受領者の生成物、献呈者の別素材、その中の原作コピーを分けて確認する。§5.5が§2.5全体に及ぶとは書かない。

### PIPE17-0007　登録意匠の分類と個別の許諾要件を分ける

B　／　新規3　／　[1.7-12・元の記述](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/CHANGES-ACD-1.7.txt#L111)　／　草案 [§1.7](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L90)、[§1.12](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L137)、[§2.3](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L180)、[§2.5](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L216)　／　1.4 [§1.5](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L91)、[§3.1](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L205)、[§4.1](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L222)、[§8.1](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L388)、[§15.5](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L622)

特許として扱うという定義だけでは、献呈者が自由に許諾できない請求項も自動的に許諾されたとは言えない。

元の語句

> so it is licensed and covenanted by Sections 2.3 and 2.5(b), and is not surrendered.

差し替え案

> so Sections 2.3 and 2.5(b) govern it, each subject to its own limits. It is not surrendered.

**確認方法**　同じ意匠について管理できる場合と所有だけの場合を比べ、約束と許諾を別の欄にできること。

### PIPE17-0008　実用新案を含める定義と特許許諾の到達範囲を区別する

B　／　新規3　／　[1.7-13・元の記述](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/CHANGES-ACD-1.7.txt#L119)　／　草案 [§1.7](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L90)、[§1.12](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L137)、[§2.3](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L180)、[§2.5](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L216)　／　1.4 [§15.5](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L622)

実用新案と呼ばれるだけで、作品と無関係な実施まで許諾する読みを防ぐ。

元の語句

> so the patent licence and covenant reach them.

差し替え案

> so the patent licence and covenant can reach them where their respective tests are met.

**確認方法**　同じ献呈者の実用新案でも、問題の実施行為との関係がない例に自動で許諾を付けない。

### PIPE17-0009　上流から後日再許諾できるようになった場合を含める

B　／　OSD 7・新規3　／　[1.7-16・元の記述](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/CHANGES-ACD-1.7.txt#L140)　／　草案 [§1.6](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L80)、[§2.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L165)、[§2.4](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L207)　／　1.4 [§4.1](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L222)、[§4.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L226)、[§6.1](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L333)、[§7.1](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L376)、[§7.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L380)

上流契約が後に変更されると、最初に再許諾できなかった利用が許される場合がある。§2.2末尾の時点を抜かすと最初の契約だけで読み切ってしまう。

元の語句

> the Dedicator may pass on without breaking a duty to, or owing a payment to, another person.

差し替え案

> the Dedicator may pass on without breaking a duty to, or owing a payment to, another person, when Section 2.2 first reaches that right or at any later time.

**確認方法**　有償再許諾だけの時点と、無償の再許諾を上流が認めた後の時点を別に読む。遡及効を足さない。

### PIPE17-0010　権利情報を変更できる場面に提供済みコピーと利用目的を戻す

B　／　新規3・4　／　[1.7-36・元の記述](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/CHANGES-ACD-1.7.txt#L294)　／　草案 [§5.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L333)、[§6.3](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L410)　／　1.4 [§5.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L280)

情報を付した主体しか示さない要約では、提供されていないコピーや目的要件を落とす。直前の項は技術的措置に絞っている。

元の語句

> where the Dedicator or someone on its behalf attached it, and waives any power to forbid that, unless the alteration makes a false representation.

差し替え案

> where the Dedicator or someone on its behalf attached it to a copy made available, for a use the Dedication permits or purports to permit. An alteration making a false representation under Section 6.3 is excepted. The waiver concerns the laws described in Section 5.2.

**確認方法**　提供されていない写し、出所を偽る変更、法の範囲の三点を探せること。外部法上の有効性を述べない。

### PIPE17-0011　支払例外に利用許諾の対価を含めないことを明記する

A　／　OSD 1　／　[1.7-38・元の記述](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/CHANGES-ACD-1.7.txt#L309)　／　草案 [§4.1](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L294)、[§5.1](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L327)、[§5.4](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L351)　／　1.4 [§5.1](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L268)、[§5.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L280)、[§11.1](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L499)

コピーの販売価格と利用許諾料をひとまとめにすると、販売名目の従量許諾料も例外に見える。

元の語句

> only a copy or a service that the Dedicator itself provides.

差し替え案

> only a payment You agreed to make for a copy or service the Dedicator itself provides, in neither case for permission to use the Work.

**確認方法**　媒体一枚の合意代金と実行ごとの許諾対価を比べる。後者を§5.4(c)の文言だけで例外に入れない。

### PIPE17-0012　別素材からの抽出に続く再利用と権限放棄の範囲を書く

B　／　OSD 8・9　／　[1.7-41・元の記述](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/CHANGES-ACD-1.7.txt#L331)　／　草案 [§5.5](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L372)、[§5.6](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L382)　／　1.4 [§5.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L280)

一覧では取り出す行為しか見えず、権限放棄も適用した者や法律に関係なく広がるように読める。

元の語句

> stop You extracting the Work, and waives any power to forbid getting past a measure on that material in order to use the Work.

差し替え案

> stop You extracting or re-utilising the Work. It waives its power under a law on circumvention to forbid getting past a measure it applies to that material, to the extent done to exercise a permission given as to the Work.

**確認方法**　原作の抽出とその後の再利用を追い、他人の別素材全体の自由な使用まで読み込まないこと。

### PIPE17-0013　死後の人格的利益に関する拘束を二つの条に限定する

B　／　新規3・5　／　[1.7-48・元の記述](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/CHANGES-ACD-1.7.txt#L373)　／　草案 [§1.5](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L74)、[§2.5](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L216)、[§2.6](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L257)、[§7.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L433)　／　1.4 [§2.8](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L190)、[§2.9](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L196)、[§12.4](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L553)

§7.2(c)で指定された人に、専らその資格により特許の約束や登録署名まで課す読みを避ける。

元の語句

> Those who may enforce personal interests after a dissolution, as well as after a death, are bound however their entitlement arose.

差し替え案

> For Sections 2.5(c) and 2.6, the persons named in Section 7.2(c) are bound however their entitlement arose. That paragraph covers dissolution as well as death.

**確認方法**　§7.2(c)だけに当たる人と、別に(a)にも当たる人を対照する。前者に(c)だけから§7.6を及ぼさない。

### PIPE17-0014　受益者の比較元に1.4のYouを残す

A　／　新規4　／　[1.7-50・元の記述](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/CHANGES-ACD-1.7.txt#L387)　／　草案 [§1.4](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L70)、[§7.4](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L458)　／　1.4 [§4.6](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L257)、[§5.3](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L324)、[§12.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L538)

旧§5.3はYouとそこから原作を受け取った者の両方を挙げる。新一覧1.7-49と1.7-50を単独で読んでも同じ出発点にしたい。

元の語句

> ACD-1.4 named four Sections and those who receive the Work.

差し替え案

> ACD-1.4 Section 5.3 named four Sections and allowed reliance by You and by anyone receiving the Work directly or indirectly from You.

**確認方法**　原作をまだ受け取らず許可を行使した人を旧§1.6と§5.3でたどる。1.7-49の説明と突き合わせる。

### PIPE17-0015　移転時に負担を付ける資産を§7.5の列挙に合わせる

B　／　新規3・6　／　[1.7-51・元の記述](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/CHANGES-ACD-1.7.txt#L392)　／　草案 [§2.5](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L216)、[§5.6](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L382)、[§7.5](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L463)、[§8.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L491)　／　1.4 [§2.8](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L190)

一般に献呈の対象になる権利と、移転時に約束の対象になる権利の集合が同一とは限らない。特に§5.6に関係する別素材では限定がある。

元の語句

> a right, claim, or application that the Dedication reaches only subject to the Dedication.

差し替え案

> the assets listed in Section 7.5 only subject to the Dedication. Rights in other material described in Section 5.6 are included only to the extent that Section limits them.

**確認方法**　別素材の中の原作部分を再利用する場面と、外側の独立した権利の移転を分ける。資産全部を一律に拘束しない。

### PIPE17-0016　権利付与を狭く読む準則について第8条の留保を加える

B　／　新規4　／　[1.7-56・元の記述](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/CHANGES-ACD-1.7.txt#L424)　／　草案 [§8.1](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L480)、[§8.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L491)、[§9.1](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L511)　／　1.4 [§15.1](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L604)、[§15.6](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L628)

旧§15.6には起草者不利の準則と被許諾者に対する狭い解釈の二つがある。新§9.1の第8条除外を前者だけの変更として読ませない。

元の語句

> ACD-1.4 set it aside for the disclaimers too.

差し替え案

> ACD-1.4 set it aside for the disclaimers too. Section 9.1 also sets aside a rule construing grants narrowly against grantees, subject to the same exclusion of Section 8.

**確認方法**　第8条自体に許諾があるとは仮定しない。解釈規則を排除しないことと、外部法がその規則を採ることを区別する。

### PIPE17-0017　旧版の十分な通知と新たな適用行為を区別する

A　／　OSD 7・新規3　／　[1.7-59・元の記述](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/CHANGES-ACD-1.7.txt#L447)　／　草案 [§10.1](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L531)、[§10.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L549)　／　1.4 [§16.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L648)

旧版でも§16.2冒頭はすでに献呈者が適用した素材を主語にしていた。識別子の付随だけで誰の素材も適用済みと決めたとは読めない。

元の語句

> Under ACD-1.4, material "accompanied by" the identifier had sufficient notice, and none of this was said.

差し替え案

> ACD-1.4 Section 16.2 addressed sufficient notice for material to which a Dedicator had applied the Dedication. It did not spell out these limits on the act of application.

**確認方法**　既に適用済みの素材に識別子を付けて転送するときと、自分の新作に初めて適用するときを別に読む。

### PIPE17-0018　Q1にResultを入力とする後段の検討を足す

B　／　新規3・4　／　[Q1・元の記述](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/QUESTIONS-FOR-PRACTITIONERS.md#L45)　／　草案 [§1.8](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L102)、[§1.9](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L108)、[§1.12](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L137)

原作を直接処理したかを尋ねるだけでは、先行工程の結果の利用という独立の論点を記録しにくい。

元の語句

> At which step is it unclear whether that component processes the Work itself?

差し替え案

> At which step is it unclear whether that component processes the Work itself?
>
> **Separate draft check (ACD-1.7 §§1.8–1.9).** If a component sees only earlier output, identify any copy of the Work inside it. Then ask whether the component makes, distributes or uses a Result. Record both answers even if the component never reads the original input directly.

**確認方法**　Q1で原作の直接入力なし、生成データありの二列を同時に残せること。

### PIPE17-0019　Q3に特徴の選抜・変化・教示を別々に残す

A　／　新規3・7　／　[Q3・元の記述](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/QUESTIONS-FOR-PRACTITIONERS.md#L89)　／　草案 [§1.7](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L90)、[§2.3](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L180)、[§2.5](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L216)

前後二つのチェックポイントだけでは、評価を使った候補選択や丸めで隠れた寄与を切り分けられない。

元の語句

> For an example under §8.4, describe

差し替え案

> **Separate draft check (ACD-1.7 §2.3(b)).** Hold the candidate models fixed and vary only a benchmark. Did a different model win, did the feature itself change, or did both stay the same? In a second run, vary one training input and keep the selection procedure fixed. Record intermediate values before rounding. Ask separately whether the Work teaches or embodies the feature. Neither experiment settles patent coverage.
>
> For an example under §8.4, describe

**確認方法**　候補だけ変わる実験と、中間値だけ変わる実験に別の回答欄があること。

### PIPE17-0020　Q5で一部の寄稿者だけが除外された記録を扱う

A　／　新規6・OSD 10　／　[Q5・元の記述](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/QUESTIONS-FOR-PRACTITIONERS.md#L111)　／　草案 [§1.11](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L121)、[§4.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L300)、[§10.4](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L584)

行番号二つを追跡できても、共同寄稿者の一人の分だけが除外だった場合の確認が残る。

元の語句

> **The question:** what would a dataset

差し替え案

> **Separate draft check (ACD-1.7 §10.4).** Suppose only one of two contributors withheld a grant for a record that was included. Can the loader preserve the submitted identifier and the indication of whether anyone remains unidentified after a split? Use invented identifiers. Explain what information accompanied the Work and which fields the loader supplied itself. This exercise prescribes no format and places no new duty on recipients.
>
> **The question:** what would a dataset

**確認方法**　二人分の共同寄稿の一方だけを保留し、欠落と未特定を区別できること。実名や固定形式を要求しないこと。

## 審査基準と反証

OpenAI Codex / ChatGPT（OpenAI）　／　未投稿　／　非規範・採否未定

### PIPE17-0021　配布代金を受け取るのは誰か

B　／　OSD 1　／　草案 [§2.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L165)、[§2.4](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L207)、[§4.1](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L294)、[§5.4](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L351)　／　[OSD](https://opensource.org/osd)

学習ツールと別会社のエディタを一つの有償媒体に入れる。購入後に献呈者が一部の代金を要求する。

The distributor may sell the bundle. Separate an agreed price for a copy supplied by the Dedicator from a charge to exercise the permission or a royalty on someone else's resale. Identify the payee and the act being priced.

献呈者による媒体の販売と、別会社の再販売に対する自動徴収の二つの請求書を突き合わせる。

**確認方法**　前者だけを§5.4(c)の候補にする。販売する自由と対価を取る権原を分ける。

### PIPE17-0022　実行ファイルだけを含む例でソース入手経路を確認する

B　／　OSD 2　／　草案 [§1.8](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L102)、[§2.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L165)、[§4.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L300)　／　[OSD](https://opensource.org/osd)

実行ファイルとその実行結果だけを配ったツールに、生成済みの中間ファイルだけが添付されている。

Record the preferred form for modifying the program and how the public can obtain it. The draft permits distributing source and object code. The absence of a duty to disclose source does not establish availability for this release.

配布例の編集用ソースの場所、再頒布可否、料金、版の対応を第三者が再確認する。

**確認方法**　ソース不明なら配布例を未確認に戻す。下流の一律公開義務は足さない。

### PIPE17-0023　修正した学習スクリプトを同条件で渡す

A　／　OSD 3　／　草案 [§2.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L165)、[§4.3](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L314)、[§5.1](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L327)、[§10.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L549)　／　[OSD](https://opensource.org/osd)

甲のスクリプトに乙が独自の校正処理を加えた。乙の追記にも同条件を明示したい。

Trace the right to modify the original, the right to distribute the adaptation under the same terms, and the act by which the author of the new code applies those terms. Test a fork where only the upstream notice survives.

旧表示を残しただけの版と、追記も対象と分かる表示を乙が置いた版を比較する。

**確認方法**　同条件の選択可能性と追記への自動適用を混ぜない。adaptationの外にある派生物の懸念も記録する。

### PIPE17-0024　改変ソースからのビルドと文書改名の規則を分ける

B　／　OSD 4　／　草案 [§1.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L58)、[§1.8](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L102)、[§2.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L165)、[§4.3](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L314)、[§10.7](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L636)　／　[OSD](https://opensource.org/osd)

コンパイラを修正し、その実行ファイルを元のソフト名で配る場合にライセンス文書の名称制限が引用された。

Ask the reader to identify the permission to distribute an adaptation in object form and then to locate the separate rule for the licence document. Keep trademark questions outside that naming rule.

ソース修正版とそのビルドを別々に読み、§10.5の主語を特定する。

**確認方法**　文書の名称規則からソフトの改名やパッチ配布限定を導いたら説明を直す。商標については§6.2を別に確認する。

### PIPE17-0025　同じソフトを匿名の個人と法人に渡す

B　／　OSD 5　／　草案 [§1.4](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L70)、[§2.4](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L207)、[§4.1](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L294)、[§4.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L300)　／　[OSD](https://opensource.org/osd)

一方だけが企業登録できる窓口を使った。その経路を使わず同じ版を受け取った個人の権利が変わるか。

Compare the grant to the two recipients. Separate the operator of an automated tool from the person for whom it acts. Record a barrier to obtaining a copy separately from a condition on exercising rights after receipt.

仲介者経由の匿名取得と法人による直接取得を各一件読み、同じ許諾に到達する根拠を置く。

**確認方法**　居住地・法人格・組織への所属を許諾要件にしていないかと、配布窓口の扱いを別々に記録する。

### PIPE17-0026　機械学習以外の商用利用にも同じ一般許諾が及ぶか

B　／　OSD 6　／　草案 [§1.9](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L108)、[§2.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L165)、[§3.1](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L276)、[§4.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L300)、[§5.1](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L327)　／　[OSD](https://opensource.org/osd)

同じ処理器で商用の在庫管理と無償の学習実験を行う。配布ページには研究目的を好む旨がある。

Use the general grant first for both activities. Check whether a stated preference has been converted into a separate service term. A reference to machine learning in the text does not exhaust the allowed purposes.

希望の文と必須の利用規約を別々に§4.4、§5.1、§5.5で読む。

**確認方法**　分野の限定、サービス自体の条件、特許の対象範囲を区別し、特許の範囲だけから分野制限を推定しない。

### PIPE17-0027　由来記録を失った第三取得者の受領条件を調べる

A　／　OSD 7　／　草案 [§2.4](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L207)、[§4.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L300)、[§4.3](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L314)、[§10.4](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L584)　／　[OSD](https://opensource.org/osd) ・ [Q](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/QUESTIONS-FOR-PRACTITIONERS.md#L8)

元の配布では未適用部分が明示されていたが、ミラーがその記録を落とした。

Record separately the original grant, the recipient's evidence of its scope and the undertaking of the Dedicator who included the excluded material. A missing manifest cannot expand a grant or by itself show loss of an existing permission.

判定ツールがholdを返す例で、受領者に追加契約が必要と読む根拠が本当にあるかを問う。

**確認方法**　適用範囲の立証不足と権利移転の条件を混同した説明を修正する。§4.2の承諾留保も併記する。

### PIPE17-0028　抽出した単独ライブラリに元製品への復帰を求めない

B　／　OSD 8　／　草案 [§1.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L58)、[§2.3](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L180)、[§2.4](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L207)、[§5.6](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L382)　／　[OSD](https://opensource.org/osd)

大きな配布物から関数ライブラリを取り出し、別の実装に入れる。新しい組合せは想定されていなかった。

Compare rights in the extracted library before and after extraction. Ask a second question about a claim infringed only by the new combination. Keep the technical scope of a patent distinct from dependence on a particular distribution.

ライブラリ単体で同じ動作をする場合と、別製品の連携だけに由来する実施を分ける。

**確認方法**　取り出すだけで著作権許諾が消える読みが残れば要再検討。組合せの特許範囲は別欄に置く。

### PIPE17-0029　同じ媒体に置いた別パッケージへの波及を検査する

A　／　OSD 9　／　草案 [§1.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L58)、[§4.3](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L314)、[§5.5](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L372)、[§5.6](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L382)、[§10.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L549)　／　[OSD](https://opensource.org/osd)

権利者が別々の二つのプログラムを同じアーカイブに収録した。上位表示の対象が曖昧な場合も試す。

Draw the file boundary around each program. Check authority and the scope of the notice before inferring any grant. Then ask whether a condition is imposed on the independent neighbour solely because of aggregation.

独立した隣接物と、その内部に原作コピーを含む物で、§5.6が扱う対象を明示する。

**確認方法**　別プログラムの条件変更を要求する読みが残る場合は§10.2の表示と§1.3の権限を再確認する。

### PIPE17-0030　画面のない経路での寄稿とソフトの受領を分ける

B　／　OSD 10　／　草案 [§1.11](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L121)、[§4.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L300)、[§10.1](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L531)、[§10.4](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L584)　／　[OSD](https://opensource.org/osd) ・ [Q](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/QUESTIONS-FOR-PRACTITIONERS.md#L8)

ブラウザでの投稿と、表示を同封したオフラインの受け渡しを比べる。自動同期には入力画面がない。

Test whether a person saw the required information at the point of submission. Ask separately whether receiving or using the software requires any particular interface. Try paper and a plain-text client as controls.

ウェブ画面のボタンがないと一般許諾が成立しないと読まれた箇所を記録し、寄稿の成立要件と照合する。

**確認方法**　入力への説明と利用者の条件を別にする。特定の画面、機械可読形式、クリック操作を必須としない。

### PIPE17-0031　同じ権利を持つ二人の適用者を入れ替える

B　／　新規1　／　草案 [§1.3](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L62)、[§1.7](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L90)、[§2.3](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L180)、[§10.3](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L580)、[§10.6](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L632)　／　[Review](https://opensource.org/licenses/review-process)

同一の権利関係を仮定し、初代Stewardと無関係の団体を適用者として入れ替える。次に片方だけに特許を与える。

First hold title and authority constant while changing the licensor. Then vary the patent portfolio alone. Identify any difference caused solely by the licensor's identity and test separately the Steward's ability to publish the document.

同一資産での差と資産の差を別々に記録する。新しい文書を発行できる者については§10.5も読む。

**確認方法**　固有名の差で実体的な許諾が変わる場合は再利用可能性への反例として残す。

### PIPE17-0032　免責と配布者の負担を同じ事実で対照する

B　／　新規2　／　草案 [§4.1](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L294)、[§5.1](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L327)、[§5.5](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L372)、[§8.1](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L480)、[§8.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L491)　／　[Review](https://opensource.org/licenses/review-process) ・ [B](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-OSI-BOTTLENECKS.md#L17)

同じ欠陥による損失について、原作者と、適用表示を置かない単純な再配布者の扱いを読む。

For the same loss, identify the beneficiary of each disclaimer and every exception to the liability limit. Ask which party also bears the covenants. State the strongest argument that the asymmetry favours the licensor.

再配布者の免責も当然に同じだと仮定せず、約束の負担と責任制限を条別に記録する。

**確認方法**　負担があることだけで優遇が解消するとは結論しない。法務判断を要する点として列挙する。

### PIPE17-0033　一件の選抜で二つの読みが実害を変えるかを測る

A　／　新規3　／　草案 [§1.8](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L102)、[§2.3](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L180)、[§2.5](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L216)、[§9.1](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L511)　／　[Review](https://opensource.org/licenses/review-process) ・ [LH](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7.known-limits.md#L87)

候補モデルが同じ機能を備えたまま入れ替わる場合に、ベンチマークの内容がその特徴を教示するかで読み分ける。

Hold ownership, control, infringement and the act constant as assumptions. Vary only whether the example teaches the disputed feature. If two readers reach different results on identical evidence, name the words that drove the split and the concrete consequence.

実験結果を伏せて二人の回答を別々に記録する。事実認定の相違と同一事実に対する解釈差を分ける。

**確認方法**　許諾の有無に差が残るなら実質的曖昧さの候補として残す。§9.1を自動的な解決と扱わない。

### PIPE17-0034　長い寄稿定義の修飾先を英語で復元する

B　／　新規4　／　草案 [§1.11](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L121)、[§5.4](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L351)、[§10.4](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L584)　／　[Review](https://opensource.org/licenses/review-process)

代理人が提出し、本人にだけ非寄稿の印がある。別の例では議論用の印を付ける。

Ask each reader to underline the submitter, the authorising person, the notice and the time of display. Then ask which exclusion covers the whole submission and which is specific to a person. Keep the two exclusion sentences visible.

原文だけを使う読みと一覧を添えた読みで、誰を除外したかの回答を比較する。

**確認方法**　一覧を読む前だけ正答できる場合は解説を直す。原文だけでも割れるなら句の分割を再審査する。

### PIPE17-0035　守秘下の一部留保を通常の公開と並べる

B　／　新規5　／　草案 [§1.11](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L121)、[§2.3](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L180)、[§4.1](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L294)、[§10.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L549)、[§10.4](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L584)　／　[Review](https://opensource.org/licenses/review-process) ・ [OSD](https://opensource.org/osd)

代理提出から初回収録までに一人が狭い通知を置いた。送信時の全体留保と時点が異なる。

Write down the actual submission, any statement at submission, each narrower notice and the first qualifying release with the material included. Evaluate the original and added material separately under both publication paths.

守秘ありとなしの時点表を作り、適用者、素材、権限と範囲に差が生じる位置を示す。

**確認方法**　各経路で同条件の再配布が可能かを確認し、未適用素材への権限を推定しない。二例で網羅を主張しない。

### PIPE17-0036　匿名性を保ったまま収録時の二種類の識別を行えるか

A　／　新規6　／　草案 [§2.5](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L216)、[§4.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L300)、[§7.6](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L472)、[§10.4](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L584)　／　[Review](https://opensource.org/licenses/review-process) ・ [Q](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/QUESTIONS-FOR-PRACTITIONERS.md#L8)

集団管理の対象と、共同寄稿者の一部だけが除外された資料を同じ版に収録する。

Prepare two separate records. One identifies the organisation, material and rights under Section 2.5(a). The other identifies exclusions and the status of unnamed contributors under Section 10.4. Try each on the medium used for release.

識別できる情報と足りない情報を実際に二欄へ書く。公的登録の署名要求は別場面で試す。

**確認方法**　実名の強制、存在しない識別子の発明、第三者の記録欠落のいずれかが必要なら実行可能性を保留する。

### PIPE17-0037　既存ライセンスで足りる最強の対案から検討する

A　／　新規7　／　草案 [§1.8](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L102)、[§2.3](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L180)、[§2.4](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L207)、[§4.1](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L294)、[§4.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L300)　／　[Review](https://opensource.org/licenses/review-process) ・ [UPL](https://opensource.org/license/upl-1.0) ・ [BSD+Patent](https://opensource.org/license/bsd-2-clause-patent)

原作と将来の生成物を区別し、既知の製品名を列挙可能なケースと、将来の不特定の出力を比べる。

Try UPL with a named larger work. Check that the candidate qualifies, that the relevant patents are included, and when notices travel. Test BSD+Patent at the point of incorporation. Identify a concrete downstream act still left out and whether the draft actually reaches it.

用途、誰のどの権利、必要な行為、特許との関連、表示コストを一件分記入する。実例がなければ仮説と明記する。

**確認方法**　既存案で足りれば新設理由から削除する。未知の出力があるだけでは§2.3(b)の優位は示せない。

### PIPE17-0038　説明用ファイルがなくても条件を特定できるか

B　／　新規8　／　草案 [§1.1](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L56)、[§2.7](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L267)、[§9.3](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L526)、[§10.1](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L531)、[§10.7](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L636)　／　[Review](https://opensource.org/licenses/review-process)

一覧、実験、適用例の外部リンクを外し、英語の定義と許諾だけから対象と条件を特定できるかを読む。

Give a reader the complete candidate text and no companion files. Ask where the grant, control test, scope, exclusions, application method and rules about the document appear. Log any answer that requires an external supplement.

原文だけで判定できない箇所を記録し、手続上の提出添付と§10.1の適用通知を別にする。

**確認方法**　追加資料を読まないと許諾自体が成立しないなら見直す。試験コードを規範文の一部にしない。

### PIPE17-0039　法務・採用・投稿主体の証拠を別々に保管する

A　／　B1・B2・B14　／　草案 [§1.1](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L56)、[§9.3](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L526)、[§10.3](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L580)　／　[Review](https://opensource.org/licenses/review-process) ・ [B](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-OSI-BOTTLENECKS.md#L17) ・ [AI](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/REVIEWERS.md#L251) ・ [Q](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/QUESTIONS-FOR-PRACTITIONERS.md#L8)

テストが全件通った後、実務家の検証・第三者採用・法務確認の各欄が埋まったと誤って集計される。

Maintain separate entries for legal review, use of the exact version, and review by a practitioner. Record date, scope, public source and permission to cite. Leave absent evidence unknown. A natural person must decide what to submit and be able to answer for it.

採用事例はリポジトリの版と適用範囲を照合し、フォーク数で代用しない。AI生成資料の来歴と、人が自ら書く対外文を区別する。

**確認方法**　本資料から増える実務家回答数、弁護士確認数、第三者採用数は全て0。外部投稿前に当時の規則を確かめる。

### PIPE17-0040　無表示と特許保護のどちらが不可欠かを反証する

A　／　B7・B10　／　草案 [§1.7](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L90)、[§2.3](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L180)、[§2.4](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L207)、[§2.5](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L216)、[§4.1](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L294)　／　[Review](https://opensource.org/licenses/review-process) ・ [0BSD](https://opensource.org/license/0bsd) ・ [MIT-0](https://opensource.org/license/mit-0) ・ [Apache](https://opensource.org/license/apache-2.0) ・ [B](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-OSI-BOTTLENECKS.md#L17)

モデル製作者が再配布の負担と特許の懸念を同時に挙げるが、問題の請求項も表示の実費も示せない。

Start with 0BSD and MIT-0 for the low-notice case. Neither text expressly names a patent grant. Test Apache 2.0 for its contribution-based patent scope, the specified litigation trigger and redistribution duties. Identify the least demanding option that works and record why the others fail.

明示の特許条項がないことを黙示許諾の否定にしない。Apacheの終了事由は対象の訴訟に限定し、特許を断定せず実務家の反例を待つ。

**確認方法**　候補の必要性が消える条件も書く。ACDでも特徴との結び付きが示せなければ、特許上の利点は未確認とする。

## 英文試案と見送り条件

OpenAI Codex / ChatGPT（OpenAI）　／　未投稿　／　非規範・採否未定

### PIPE17-0041　コピーを格納した容器全体の分類を早合点しない

B　／　新規3　／　草案 [§1.8](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L102)、[§1.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L58)、[§1.9](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L108)、[§2.3](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L180)

検索索引に原文の一節がある。原文を抜いた索引にも生成経路が残るかを問う。

§1.8 の一部分（比較用、空白を正規化）

> A copy of the Work in any form, including object code compiled from it and a copy contained in a Result, is not itself a Result.

**英文の候補**　単純な空白区切りで +8 語

> A copy of the Work is itself excluded in every form, including object code compiled from it. Where data contain such a copy, assess the rest of the data separately under the first sentence.

**意図**　コピー箇所と周辺の生成データを二段階で判定できる。

**確認方法**　原文と候補を別々に読み、対象と当事者に差が出るかを記録。assess が受領者に調査を求める新たな義務と読まれたら採用しない。分離できないデータで範囲が動く場合も保留。

### PIPE17-0042　原作の直接入力がない後段でのResultの利用を示す

B　／　新規3・4　／　草案 [§1.9](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L108)、[§1.8](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L102)、[§1.12](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L137)、[§2.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L165)

公開済みの埋め込みだけを受け取った人が検索に使う。後段で原作を再読していない。

§1.9 の一部分（比較用、空白を正規化）

> and the making, distribution, and use of a Result.

**英文の候補**　単純な空白区切りで +6 語

> and also includes making, distributing, or using a Result even without processing the Work again.

**意図**　定義の列挙が前半の processing に取り込まれる読みを弱める。

**確認方法**　原文と候補を別々に読み、対象と当事者に差が出るかを記録。人の手作業まで対象が広がり§2.3の実施範囲が変わるなら実質変更。文頭との接続も再点検する。
