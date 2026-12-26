# TRACE17B の手書きの冊（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-26）／元の zip の sha256: `39b6e48e2be4bfb5…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。元の文書の中の番号は `TRACE17-NNNN` で、先に受けた別の zip と重なる。この置き場では `TRACE17B` と呼ぶ。どれを採ったかは [READINGS-B.md](READINGS-B.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

## 1.7の審査準備で先に決めたいこと

**最初は変更一覧41、変更一覧7、限界一覧の先行独占契約の3件。** 次に2つの特許を比べる事例で、説明から判断を再現できるかを確かめる。3件とも説明資料の案で、草案の権利範囲を動かさずに比較できる。

### 1　抽出できた後の再利用を、資料にも書く

1.7草案§5.6の例として、配布者が別途用意した索引データベースに、献呈したコードを入れた場合を考える。利用者は既にコードを抽出しており、次にそのコードを自分の製品で使いたい。変更一覧1.7-41にある extracting しか説明に残らないと、別素材についての権利を根拠に再利用を拒めるかという問いに答えづらい。本文には re-utilising もある。

0001は両方の行為を明記する。後続の放棄は献呈者がその素材に適用した措置、該当する法律上の権限、作品について与えた許可を行使する目的の範囲に絞る。他の者の措置、索引全体の自由な利用、法令上の適法性まで断言しない。見送る場合も、査読用の問いには抽出済みの例を残す。

### 2　特許では時系列を一つ書く

|段階|請求項P|請求項Q|
|---|---|---|
|適用時|所有。先行契約により自由に許諾できない|所有。同じく許諾できない|
|適用後|旧契約が終わり、§1.7にいう制御を得た|先行契約が続き、制御できる時点が一度もない|
|現在の行為|§2.3の他の要件も満たすとき、明示許諾を検討|献呈者の§2.5(b)の不行使を検討。先行する独占先の行使権は別問題|
|残す問い|制御前の行為にどこまで届くか|独占先自身の行使を止める別の根拠があるか|

0003は適用前に全て手放した権利を履歴だけで算入しないための編集。0009は、先行独占の存在だけで将来の制御まで否定する読みを避ける。論点は[既存Issue 19623](https://github.com/yutapr0117-design/portfolio/issues/19623)とも関連するため、既存記録を先に確認する。対応する設例はD04とD08。過去の実施の遡及、第三者に対する効力、実際の侵害に関する判断は含めない。

### 3　「新しいライセンスを要する理由」を反証できる形にする

仮説は、ソフトの通常の受領者に表示の継承を求めず、訴訟を理由に許諾を終了させず、ソフトの内容に由来するモデルや出力の特定の侵害特徴にも、制御可能な特許の明文許諾を設ける組合せに実務上の需要がある、というもの。特許の明示だけで差は説明しきれない。

|比較先|先に検討すべき強み|同じ事例で調べる差|
|---|---|---|
|[0BSD](https://opensource.org/license/0bsd)|表示条件を置かず、短い文面で有償の改変・再配布にも対応できる|明文の特許条項を本当に必要とする利用者か。不要ならこれで足りる可能性が高い|
|[Blue Oak 1.0.0](https://opensource.org/license/BlueOak-1.0.0)|現在・将来、寄稿者が許諾可能な特許について広い文言を持つ|ソフト自体を使う行為で足りるか。複製物に本文かリンクを渡せるか。通知後の是正と終了も比較する|
|[UPL 1.0](https://opensource.org/license/UPL-1.0)|指定したより大きなソフト・ハードを含められる|対象を列挙できるか。将来のモデルを含むという主張は別途検証する。通知保持の費用を測る|
|[BSD+Patent](https://opensource.org/license/bsd-2-clause-patent)|後に取得する請求項も含めた明示的な許諾がある|寄稿単体や追加時の組合せの必然的な侵害で足りるか。ソースとバイナリの表示条件を満たせるか|
|[Apache 2.0](https://opensource.org/license/apache-2.0)|寄稿と結合に関する許諾に加え、表示や再配布の扱いを具体化する|§3の特定の特許訴訟に伴う終了と§4の再配布条件が実際の障害か。第三者特許の問題は残る|

比較先の一覧は限定した。ACDの方が常に広いという推論には使えない。たとえば混合学習と評価のみを分けられず、該当する特徴が作品に結び付くことを示せなければ、ACDの§2.3(b)を具体的な利点に数えにくい。既知の限界第2部5と9も読む。

**保留する条件**　独立した利用者が必要とする具体的行為、実際に制御可能な請求項、比較先で満たせない点のいずれかが確認できなければ、必要性は未立証として扱う。実例はこのZIPで架空に補わない。記録用CSVには確認する問いを置いた。第三者の秘密情報を含めない形で根拠への参照を記録できる。

### 4　判断が分かれる8例

|テーマ|対照|チェックすること|
|---|---|---|
|A 0018|送信直前と送信後|送信時に示した文言を確認。別経路の適用は0010で検討|
|B 0406|一社への納品と本人のための受領|一社だけでも独立の受領になり得る。単なる代理関係と区別|
|C 0795|混合学習と評価だけ|処理履歴に加え、侵害特徴の由来を特定|
|D 0903|後日の制御と継続する独占|許諾と不行使を別に記載|
|E 1204|取得後の再配布と取得速度|サービス提供者の条件が手元の写しに及ぶかを確認|
|F 1473|改変ビルドとソース同封|改変後の配布許可、ソース配布の自由、ソース提供義務を区別|
|G 1953|回収権と担保権|独占先の回収権を担保権者の行使資格と混同しない|
|H 2405|署名の履行命令と未署名の賠償|§8.2末尾と例外号はそれぞれ別に点検|

### 5　提出前の扱い

OSIの公開手順では、新規ライセンスの提出者は自然人。比較先、必要性、法的なレビューの実績、適用例などの事実確認が必要になる。申請者の意見や確認実績をAIの名義で代行しない。AIが大部分を生成した投稿についての[モデレーター告知](https://lists.opensource.org/pipermail/license-review_lists.opensource.org/attachments/20260909/098b6d98/attachment.htm)を踏まえ、ここに含む英文や対照表の一括送信は避ける。人による独立の検討と、その人の言葉での説明を前提とする。

内部審査の記録は確認したコミットでは固定日が未設定で、審査結果の記載もない。この資料は作業場の比較用であり、独立読解の入力には加えない。内部の選定とOSIによる公開審査は別の判断である。

## 比較の根拠と適用範囲

2026年12月25日　／　ChatGPT（OpenAI Codex）　AI生成

### リポジトリの作業時点

[yutapr0117-design/portfolio の 9f5fea9397b78369070cef8580314f3633112db8](https://github.com/yutapr0117-design/portfolio/tree/9f5fea9397b78369070cef8580314f3633112db8) で固定。現行の main とは後から差が出る可能性がある。ZIPの manifest.json に各ファイルの元URL、Git blob、SHA-256を記録した。保管した9点は変更していない。原資料内の相対リンクは元のリポジトリの配置を前提とする。

|原資料|読み方|
|---|---|
|凍結の記録・1.4・1.6|審査準備の比較元は1.4、適用中は1.6。いずれも編集対象外|
|1.7草案|通常の§番号はこの本文。区切り線以降を空白で分割して5,251語・主条55。1.7は未適用、未提出。法的な確認は受けていないと冒頭にある|
|1.4比較・1.6比較|1.7-xx は1.4との比較一覧にある番号。1.6からの変更とは異なる。直前の[一覧4項の修正](https://github.com/yutapr0117-design/portfolio/commit/0fdc2cdf4ed09f0657ef93c1e7062569f878432f)を含む版を参照|
|既知の限界|第2部21・25、第3部26・27の記述に対する置換候補を0009〜0012に収録|
|起草と合議の記録・内部審査|議題179と手順を参照。編集すれば内部での固定・検査の前提が変わり得る。内部の最終判断は行っていない|

関連する既存作業は [1.7比較資料の索引](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/docs/architecture/acd-1.7-trials/README.md)、[Issue 19555](https://github.com/yutapr0117-design/portfolio/issues/19555)、[Issue 19623](https://github.com/yutapr0117-design/portfolio/issues/19623)、[Issue 21532](https://github.com/yutapr0117-design/portfolio/issues/21532) など。既存案件があるときは補足候補として扱う。ZIPのIDに対応するGitHub上の登録はない。

### OSIの公開資料

- [The Open Source Definition](https://opensource.org/osd) の10項をOSD 1〜10と呼ぶ。以下は着眼点である。
- [The License Review process](https://opensource.org/licenses/review-process) の新規ライセンス向け基準を掲載順にN1〜N8と略記。公式の審査番号や点数ではない。
- [Mailing List Code of Conduct](https://opensource.org/codeofconduct) と [2026年9月9日のモデレーター告知](https://lists.opensource.org/pipermail/license-review_lists.opensource.org/attachments/20260909/098b6d98/attachment.htm) を区別した。前者の表示更新日は2026年12月9日。更新日だけでAIについて予告された改定内容を推測しない。後者はAIが全部または大部分を作成したと疑われるメッセージの扱いと、著者による慎重な確認に言及する。ACDの可否についての個別判断ではない。
- 承認済みの[0BSD](https://opensource.org/license/0bsd)、[Blue Oak](https://opensource.org/license/BlueOak-1.0.0)、[UPL](https://opensource.org/license/UPL-1.0)、[BSD+Patent](https://opensource.org/license/bsd-2-clause-patent)、[Apache 2.0](https://opensource.org/license/apache-2.0)を比較。現時点の利用例や法的効果はこの比較から確定できない。

### どの点をどこから確認するか

|OSD|この草案での問い|参照候補|
|---|---|---|
|1 再配布|販売の自由と写しの代金、許可の料金を切り分けたか|F01・E02・E09、§§2.2、5.4(c)|
|2 ソース|ソース・バイナリの配布が許され、実際の提供物でも編集に望ましい形式を入手できるか|F02・F09、§§2.2、4.2。ライセンスだけで実物の入手可能性は証明できない|
|3 派生物|改変と同条件での配布の双方を説明できるか|F02・F03、§§2.2、4.3、限界一覧第2部8|
|4 ソースの完全性|改変後ビルドを配れて、作品名と文書名を混同していないか|F02・B11、§§10.5–10.7|
|5 人・集団|競合企業や未登録者にも同じ権利か|F08・E03、§§1.4、4.2|
|6 分野|研究だけという追加文から用途制限を読み込まないか|B17・F06、§§4.2、5.1、10.2|
|7 下流|中継による再契約や、権利者を超えた許諾を想定していないか|F12・F24、§§2.2、2.4、4.2|
|8 製品独立|部品を単独で配れるか|F05・B03、§§1.2、10.2|
|9 同梱物|独立の部品に条件を波及させていないか|F04・E15、§§4.3、5.5|
|10 技術中立|投稿時の告知と利用時の同意画面を区別できるか|A01・F11、§§1.11、4.2|

|新規基準|確認する問い|
|---|---|
|N1 再利用可能性|別の許諾者が同じ本文を使えるか。§10.3と、文書に関するStewardの例外を§10.5〜10.7で切り分ける|
|N2 許諾者への偏り|§8の責任制限の受益者と、単なる中継者の立場が異なる理由を確認する。Hと限界一覧第2部20を参照|
|N3 重要な曖昧さ|二つの読みで実際の可否が変わる最小の反例を探す。D04・D08と、§4.1の限界一覧第2部16を別々に確認|
|N4 明瞭さ|0014〜0017で主語、例外、修飾範囲、時点の読解が改善するかを第三者に確認|
|N5 適用形態|複数の権利者・投稿窓口で、同じ権利説明が通用するか。A・B・Gで対象ごとに比較|
|N6 現実の履行|除外寄稿の識別情報を添付できるか。0002で仮名、未特定、提供形式を確認|
|N7 未充足の必要性|比較表と空欄の記録用紙で代替案に対する検証を行う|
|N8 完結性|FAQやこの資料を読まなくても許諾、条件、例外を判断できるか。§1.1と§10.1、全文を確認|

申請時は自然人による対応、単純テキスト形式の対象版、固有名、利用実績の有無、管理者・提出者と連絡先、既存識別子の有無、該当するタグ、OSD全体と特に3・5・6・9の説明、既存案との差、法的確認の有無と起草の経緯を、当日の公式手順で再確認する。草案中の短い識別子は公式登録の証拠にはならない。

## 英文の置換の表

| 番号 | 当たる所 | いまの文 | 案 | 確かめること |
| :-- | :-- | :-- | :-- | :-- |
| TRACE17-0001 | 変更 1.7-41 | the Dedicator promises not to use its rights in that material to stop You extracting the Work, and waives any power to forbid getting past a measure on that material in order to use the Work. | the Dedicator promises not to assert rights in that material against extracting or re-utilising the Work. For a measure it applies to that material, the Dedicator also waives any power under a law on circumvention to forbid getting past it to the extent this is done to exercise a permission the Dedication gives as to the Work. | 前段は抽出と再利用を共に含める。末段の放棄は献呈者の措置と作品に対する許可の行使に限る。 |
| TRACE17-0002 | 変更 1.7-63 | It need not reveal an identity they have kept private. | It may use the name, pseudonym or other identifier used to submit the material and need not make a non-public identity public. The identification must accompany the Work in a form a person or automated system can use. Only that Dedicator has this duty. | 仮名の使用、特定できない人の有無、表示の所在を残す。受領者への新義務は作らない。 |
| TRACE17-0003 | 変更 1.7-7 | A claim the Dedicator owned stays a Patent Claim after the Dedicator parts with it, and a claim later granted on an application the Dedicator owned or controlled is one. | A claim owned when this Dedication is applied or at any later time remains a Patent Claim after the Dedicator parts with it. A claim later granted on an application the Dedicator owned or controlled at such a time is also a Patent Claim. | 適用時かそれ以後という条件を所有と出願の両方に掛ける。制御は別段で判断する。 |
| TRACE17-0004 | 変更 1.7-12 | A registered design is treated as a patent, so it is licensed and covenanted by Sections 2.3 and 2.5(b), and is not surrendered. | A registered design is treated as a patent and its protected design as the claim. Sections 2.3 and 2.5(b) apply on their respective terms. Section 2.1 does not surrender that patent right. | 意匠に特許の規定が適用されることを伝え、各条の要件を残す。 |
| TRACE17-0005 | 変更 1.7-8 | so the patent licence reaches it as the Work (Section 2.3(a)). | so the copy itself is assessed as the Work under Section 2.3(a), subject to that Section's requirements. Section 2.3(b) separately addresses Computational Use and Results. | 写しについて(a)の対象分類を述べ、計算利用の(b)と明示許諾の要件を保持する。 |
| TRACE17-0006 | 変更 1.7-36 | The Dedicator also authorises removing or altering information that identifies the Work, its author, a holder of a right in it, or its terms, where the Dedicator or someone on its behalf attached it, and waives any power to forbid that, unless the alteration makes a false representation. | The Dedicator also authorises removing or altering identifying information, including a number or code representing it, attached by or for it to a copy made available, for the purpose of a use the Dedication permits or purports to permit. This covers information identifying the Work, its author, a right holder or terms of use. An alteration making a false representation under Section 6.3 is excepted. Section 5.2 also waives the specified powers to forbid those acts. | 公開先を公衆だけに限定せず、目的に permits と purports to permit の両方を残す。 |
| TRACE17-0007 | 変更 1.7-23 | A Dedicator who assigned or entrusted a right to a collective management organisation must identify the organisation, the material, and the right, in a form that accompanies the Work, when it applies the Dedication to that material or includes it in the Work. | For rights assigned or entrusted to a collective management organisation before applying this Dedication, the Dedicator must identify the organisation, material and rights when applying the Dedication to that material or including it in the Work. The identification accompanies the Work in a form a person or automated system can use. | 対象を前段の委託に結び付け、特定する三項と時点、読める形式を保持する。 |
| TRACE17-0008 | 変更 1.7-51 | The Dedicator promises to transfer, license exclusively, or charge a right, claim, or application that the Dedication reaches only subject to the Dedication. | The Dedicator promises to make any transfer, exclusive licence or grant of a security interest involving the rights, claims and applications listed in Section 7.5 subject to the Dedication. The list includes a right in other material only to the extent Section 5.6 limits that right. | §7.5の列挙が範囲を決め、§5.6に限りがあり、移転元が約束することを残す。 |
| TRACE17-0009 | 既知の限界 L181 | Where the Dedicator granted an exclusive patent licence before applying this Dedication, the Dedicator cannot license within its scope without breaching an obligation, so does not control those claims under Section 1.7, and the Section 2.3 licence, which *"reaches only a Patent Claim that the Dedicator controls"*, does not reach that scope; | If an earlier exclusive patent licence prevents the Dedicator from licensing a claim on the required terms at application and at every later time, the Section 2.3 licence does not reach it. If the Dedicator later gains control under Section 1.7, reassess Section 2.3 then, leaving the treatment of earlier acts open. As to the earlier licence alone, | 過去に一度も制御できなかった場合に限定する。後日の許諾と過去の実施の扱いを分ける。 |
| TRACE17-0010 | 既知の限界 L125 | their authors apply nothing by sending them, and You get no dedication and no patent licence from those authors or their employers, unless they apply this Dedication themselves. | submission alone gives You no dedication or patent licence from the authors or their employers through Section 10.4. Check separately for an application by each of them or with that person's authority under Section 10.2. | 送付だけでは成立しないことと、別経路の権限ある適用の余地を併記する。 |
| TRACE17-0011 | 既知の限界 L119 | which a release to one outsider who owes no confidence can be. | which can occur on delivery with the required notice to one person receiving it neither on the provider's behalf nor under an obligation of confidence. | 非公衆への提供では守秘と代理の両方を確認する。寄稿を含む対象物と告知も必要。 |
| TRACE17-0012 | 既知の限界 L179 | so it reaches a right once the upstream owner consents; whether | so if the upstream owner's consent removes the last obstacle to a grant without breach or payment to another person, that grant comes within Section 2.2 at that point. Whether | 同意で最後の障害が消える場合だけを明示し、遡及効は保留する。 |
| TRACE17-0013 | 草案 §10.1 | A patent licence is granted. | A patent licence is granted within the limits of Section 2.3. | 寄稿の特許告知は別に残す。既に本文にある範囲を例からたどれるようにする。 |
| TRACE17-0014 | 草案 §7.2 | any person to whom a right, claim, or application that Section 7.5 describes is, after this Dedication is applied, transferred, or exclusively licensed if the licensee is or becomes entitled to enforce it or recover for its infringement against others, or in whose favour a security interest in it is granted, if that person becomes entitled to enforce it; | as to a right, claim or application that Section 7.5 describes, anyone to whom it is transferred after this Dedication is applied, anyone granted an exclusive licence to it after that time who is or becomes entitled to enforce it or recover for its infringement against others, and anyone granted a security interest in it after that time who becomes entitled to enforce it; | 譲渡、独占、担保の主語と時点を分離する。独占先の後発の権限を消さない。 |
| TRACE17-0015 | 草案 §2.3 | Where the Dedicator applies this Dedication to the Work only as Section 10.4 states, the only material in paragraph (a) with which subject matter in each of the Dedicator's Contributions is combined is the material that Contribution was submitted for inclusion in, taken as it stood at that Contribution's first inclusion in it or, if never included in it, at that Contribution's submission. | If the Dedicator applies this Dedication to the Work only under Section 10.4, paragraph (a) considers combinations of subject matter in each Contribution only with the material for which that Contribution was submitted for inclusion. Take that material as it stood when it first included the Contribution or, if it never included the Contribution, when the Contribution was submitted. | §10.4だけで適用した場合に限る。(a)の結合だけを扱い、初採用と不採用を区別する。 |
| TRACE17-0016 | 草案 §8.2 | liability for asserting a claim or exercising a right, or, other than as the law requires, authorising or assisting another person to do either, in breach of Section 2.5, 5.1, 5.2, 5.3, or 5.6, or for a breach of a covenant in Section 3.1, 5.1, or 7.5. | liability for breach of a covenant in Section 3.1, 5.1, or 7.5, or for a breach of Section 2.5, 5.1, 5.2, 5.3, or 5.6 by asserting a claim, exercising a right or, except as required by law, authorising or assisting another person to assert a claim or exercise a right. | 援助・授権にだけ法的強制の例外を付ける。§5.1が二つの群に現れる理由を消さない。 |
| TRACE17-0017 | 草案 §5.5 | terms or measures the Dedicator applies to that material or to a service through which the Dedicator runs the Work for others, other than as to a copy of the Work that the service provides, except a term limiting only the rate of obtaining it. | terms or measures the Dedicator applies to that material or to a service through which the Dedicator runs the Work for others. This paragraph does not exclude terms or measures as to a copy of the Work the service provides. It does exclude a term limiting only the rate of obtaining that copy. | 別素材の扱いは保ち、サービスから渡す作品の写しを特定し、取得速度だけを制限する条件を区別する。 |
