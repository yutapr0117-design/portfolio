# MIX17B の手書きの冊（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-28）／元の zip の sha256: `47b707e177459bb8…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。元の文書の中の番号は `MIX17-NNNN` で、同じ回の `MIX17A` と重なる。どれを採ったかは [READINGS-B.md](READINGS-B.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

## 審査に使うときの判断材料

**一番大きい未決事項**は、条件付き再許諾を認める場合と認めない場合に、同じ配布物を販売できる人が変わり得ること。たとえば0032では、同じ二部品のソースに出所と版情報を添えたとき、Pはどちらの読みでも経路がある。Qの経路は読み次第で変わる。原権利者から直接許可を得た人の成功例だけを集めると、この差を見落とす。

### 先に判断すること

1. 原権利者から実際に受領者へ直接許可があるかをファイルごとに確認する。上流の条件を満たしても権限が届かない例があれば、0003 の説明を検討する。説明で本文の法的効果は変更できない。
2. 条文を後に再検討する場合は 0013 と 0014 を比較する。条件を持ち込まない案は権限を渡せない部品が生じる。一方、持ち込む案では受領者が上流から何を求められるかを本文から読めない可能性がある。**後者を現状のまま採ることは勧めない。** いずれも本文の変更に進む前に対象権利の単位、§2.4の許諾条件、§4と§5の約束を照合する。
3. 0002 と 0012 は併読する。§7.2により約束を負う販売者自身の立場を調べる。購入者の権利が維持されることだけでは、この問いは残る。
4. 0026 で実例と反証を記録する。実例がなければ仮説と明示する。既存ライセンスで足りる事例は新設理由の集計から外す。

### OSIの公開基準との対応

基準の原文は [Open Source Definition](https://opensource.org/osd) と [The License Review Process](https://opensource.org/licenses/review-process) を参照。N は後者の新規審査基準の掲載順を表す本資料内の略記。以下は作成者による検討課題で、OSIの見解や適合判定を示さない。

| 観点 | 反例を先に試す | 材料 |
|---|---|---|
| OSD 1 | 後の権利者自身が複数の提供元のプログラムをまとめて売る | 0002、0012、0021 |
| OSD 2 | 編集用の入手先が事実上利用できず、オブジェクトしか手元にない | 0010、0020。試験のS/Bは配布権のみ |
| OSD 3・4 | 編集したソースとそのビルドを配れるか、同条件で渡す経路があるか | 0003、0016、M/D。名称やパッチ限定の有無も本文で確認 |
| OSD 5・6 | PとQを入れ替え、差の根拠が外部許諾か、本文が人や用途に設けた区別かを分ける | §4.2、0032 |
| OSD 7・8・9 | 再配布、部品の切り出し、隣接ソフトの三場面で、必要な追加契約と制約の出所を記録する | 0017〜0019、0022 |
| OSD 10 | 直接の受領に特定の画面操作が要るか、投稿時の事前表示と分ける | §4.2、§1.11、§10.4 |
| N1・N2 | 当事者を交換し、同じ本文を使えるか、献呈者だけに有利な構造があるかを調べる | 0002、0005、0021 |
| N3・N4 | 二つの読みで当事者の行えることが変わる箇所と、主語や限定句の欠落を分ける | 0001〜0014 |
| N5・N6 | 不利な組合せでも履行できる根拠を確認する。仮定外の契約も残る | 0018、0019、試験全体 |
| N7・N8 | 既存の選択肢で同じ取引が成立するなら理由を再評価。提出本文単独で効果を追う | 0022〜0026 |

### 既存許諾と比べる

| 公開テキスト | 比較する条件 | 反証になる例 |
|---|---|---|
| [MIT](https://opensource.org/license/mit) | 受領者への許可と著作権・許諾表示。第三者の表示をACDで取り除かない | 上流の直接許可だけで同じ配布ができる |
| [MIT-0](https://opensource.org/license/mit-0) | 広い利用と販売の許可。特許に言及しないことから法的効果の不存在までは推定しない | 表示を不要にしたいだけで他の要件がない |
| [UPL-1.0](https://opensource.org/license/upl-1.0) | Larger Worksの指定範囲、許諾できる特許、表示の負担を個別に照合する | 既知の対象を指定でき、同じ請求項も対象で、表示可能 |
| [BSD-2-Clause-Patent](https://opensource.org/license/bsd-2-clause-patent) | ソースとバイナリの表示、寄与単体と取込み時の結合に必要な特許を分離する | 問題になる行為が既にその許諾の中に収まる |

この4文書の比較から独自性全般は証明できない。特に特許については、誰が支配するどの請求項が、どの行為で、作品由来のどの特徴によって問題になるかを具体化する。ACDの明示性と、他では同じ行為を許されないことには別々の証拠が要る。

### 提出・審査の境界

[公開手続](https://opensource.org/licenses/review-process)とリポジトリ内の版選定手続を別々に扱う。新規提出時には対象となる完全なプレーンテキスト、版と名称、OSD適合の説明（特に3・5・6・9）、利用例、連絡先、既存識別子やタグの有無、新設の理由、最寄りの承認済み文書との比較、法律家による起草・審査の状況を確認する。実際の提出は自然人が担い、審査中に本文を替える場合の取下げと再提出も公式手続で確認する。AIの署名を申請者の名義に使わない。

この資料は公式提出、内部の独立した読み、法的審査のいずれも実施していない。内部の独立読者にこの資料を事前提示すると比較の前提が変わり得る。資料量を審査者の負担にしないため、外向きには判断に必要な本文と実証できた短い例に絞る。

## 先に読む26組

戻る　｜　全件索引　｜　試験仕様

最初に 0001、0002、0003、0008 を確認する。0013 と 0014 は比較用の両案で、両方を条文に入れることはできない。N はOSIの新規ライセンス審査基準の番号を指す。

| PR案 | 順位 | 要点 | 観点 |
|---|---|---|---|
| MIX17-0001 | P0 | Resultに当たらない派生物を§9.1の検討に戻す | N3・N5 |
| MIX17-0002 | P0 | 承継人自身による同梱販売をOSD 1の検討に加える | OSD 1・N3 |
| MIX17-0003 | P0 | 条件付きの再許諾が改変版を配る人に届くかを分ける | OSD 3・7・N3 |
| MIX17-0004 | P0 | 17項目という検討範囲と追加の不適用表示を分離する | N3・N4 |
| MIX17-0005 | P0 | 履行命令を出せるとの断定を§8.2の効力に絞る | N3・N4 |
| MIX17-0006 | P1 | 有体物を得た者の保護を包括的な特許許諾と区別する | N3・N4 |
| MIX17-0007 | P0 | 承継人の特許でも合併前に許諾済みの請求項を除外しない | N3・N5 |
| MIX17-0008 | P0 | 特許を所有しなくても後日の支配と出願経路を確認する | N3・N5 |
| MIX17-0009 | P1 | 寄与者の特許許諾で結合対象を決める時点を明記する | N3・N4 |
| MIX17-0010 | P1 | 機械的な低速化と再利用制限を切り離す | OSD 2・10・N3 |
| MIX17-0011 | P1 | 不行使約束の三つの根拠を一つずつ残す | N3・N4 |
| MIX17-0012 | P0 | 17項目の結論に販売者の立場から留保を加える | OSD 1・N3 |
| MIX17-0013 | P0 | 上流条件を引き継がない案を条文単位で試す | N3・N4・N8 |
| MIX17-0014 | P0 | 上流条件を引き継ぐ案と無条件条項の衝突を示す | OSD 7・N3・N5 |
| MIX17-0015 | P1 | 支払いが発生する時点を第三者の表示条件と分ける | OSD 1・N3 |
| MIX17-0016 | P1 | 同じ部品でも後日広がる再許諾権の範囲を記録する | OSD 3・N3 |
| MIX17-0017 | P1 | 同じ会社の二部品で持つ権利と預かる権利を分ける | OSD 8・9・N3 |
| MIX17-0018 | P1 | 移転可能という文言を原権利者への拘束と混同しない | OSD 7・N3 |
| MIX17-0019 | P1 | 除外表示の対象にならない外部部品を検出する | N3・N6 |
| MIX17-0020 | P1 | 単独の不適用表示でビルドが成立するかを比較する | OSD 2・3・N3 |
| MIX17-0021 | P1 | 同一価格のまま権利譲渡日だけ変える | OSD 1・N3 |
| MIX17-0022 | P1 | MITの直接許諾を条件付き再許諾の証拠に数えない | N3・N7 |
| MIX17-0023 | P1 | MIT-0で成立する二部品販売を対照群にする | OSD 1・N7 |
| MIX17-0024 | P1 | UPLで対象製品をあらかじめ指定できる場合を残す | N7 |
| MIX17-0025 | P1 | BSD+Patentの対象時点と未収録の提案を同じ表で読む | N5・N7 |
| MIX17-0026 | P0 | 提出判断を覆し得る一件の証拠を集める | N3・N6・N7・N8 |

### MIX17-0001　Resultに当たらない派生物を§9.1の検討に戻す

開示の「その他の製品」には、作品を手で改変して作った製品も入る。Resultでなくても派生物なら定義上の入口がある。

**現在の記述**

> Where that material is a Result, it is Covered Material, and Section 9.1 favours the reading that keeps the promise; for any other product Section 9.1 does not decide it.

**英文の差し替え案**

> Covered Material includes both Results and anything derived from the Work (Section 1.13). For either, test whether Section 9.1 favours keeping the promise. If the product is neither and contains no Work, do not rely on that rule for the product itself. Whether something is derived can itself be disputed (item 15).

**受入条件**　元のコードを手で書き換えた移植版と、無関係のアプリに別売する接続機器を分ける。製品を覆う請求項が§5.6の権利かどうかは保留する。

**反対の読み・見送り条件**　製品が独立であると明記済みなら短い原文で足りる。派生性から特許許諾の成立まで推定しない。

[開示 L23](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7.known-limits.md#L23)　｜　[§1.13](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L147-L148) ・ [§5.5](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L372-L380) ・ [§5.6](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L382-L393) ・ [§9.1](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L511-L517)　｜　N3・N5　[OSD](https://opensource.org/osd) ・ [新規審査基準](https://opensource.org/licenses/review-process)

### MIX17-0002　承継人自身による同梱販売をOSD 1の検討に加える

受領者が別の店から入手できても、権利を取得した店自身が有償で同梱販売できるかは残る。

**現在の記述**

> - Item 28 concerns what a later owner may charge for or put terms on, not what You may do with the Work. Nobody needs a copy from that owner, and the licences do not change with the owner (Section 2.4).

**英文の差し替え案**

> - Item 28 also concerns a seller who has acquired rights and is bound under Section 7.2. That seller is within “You” (Section 1.4). Can it sell a bundle of independently sourced programs that includes the Work? If the copy-price exception travels with the promise, the agreed price for supplying the copy can fall within Section 5.4(c). If it does not, test whether Section 5.1 restricts that sale. The buyer’s unchanged licence under Section 2.4 does not answer the seller’s OSD 1 question.

**受入条件**　権利譲渡前の通常の販売店と譲渡後の同じ店を比較し、複製の対価と使用許諾料を区別する。

**反対の読み・見送り条件**　約束に例外が当然に伴う読みなら販売に支障はない。代金の請求が§5.1に当たるかも別途要検討。

[開示 L51](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7.known-limits.md#L51)　｜　[§1.3](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L62-L68) ・ [§1.4](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L70-L72) ・ [§2.4](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L207-L214) ・ [§4.3](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L314-L318) ・ [§5.1](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L327-L331) ・ [§5.4](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L351-L370) ・ [§7.2](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L433-L452) ・ [§9.1](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L511-L517)　｜　OSD 1・N3　[OSD](https://opensource.org/osd) ・ [新規審査基準](https://opensource.org/licenses/review-process) ・ [1.7-31](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/CHANGES-ACD-1.7.txt#L322-L327)

### MIX17-0003　条件付きの再許諾が改変版を配る人に届くかを分ける

「持つ以上には与えられない」だけでは、上流の条件を満たした人が実際に再配布できるかが決まらない。

**現在の記述**

> We read no criterion as turning on that, because a person can give only what they hold, under any licence; a reviewer may weigh it.

**英文の差し替え案**

> Test a modified release where the owner permits sublicensing only with a notice and gives the recipient no direct licence. Under one reading, keeping that notice makes the route available. Under the other, keeping it cannot supply the missing permission. Distinguish a limit on the grantor’s authority from a condition imposed by this text, and assess the consequence for modification and onward distribution under OSD 3 and 7.

**受入条件**　直接許諾のないファイルで表示を同梱して両読みを比較し、次に同範囲の直接許諾を足して結論が合流することを示す。

**反対の読み・見送り条件**　外部の権利不足だけでOSD違反とは推定できない。条文による経路差だけを切り出す。

[開示 L39](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7.known-limits.md#L39)　｜　[§2.2](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L165-L178) ・ [§2.4](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L207-L214) ・ [§4.1](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L294-L298) ・ [§4.3](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L314-L318) ・ [§6.1](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L397-L403)　｜　OSD 3・7・N3　[OSD](https://opensource.org/osd) ・ [新規審査基準](https://opensource.org/licenses/review-process) ・ [1.7-16](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/CHANGES-ACD-1.7.txt#L152-L159)

### MIX17-0004　17項目という検討範囲と追加の不適用表示を分離する

項目14を解釈の分岐なしとした直後に、同じ項目の別問題が未決と書かれる。

**現在の記述**

> Items 1, 3, 4, 5, 9, 10, 12, 14, 24 and 25 do not describe a split in reading: each is a limit the drafters chose, or a matter of title, proof or the law, and Section 9.1 does not change it. Item 14 also records one split, on a notice that only says the Dedication does not apply; like item 18, it turns on what Covered Material is.

**英文の差し替え案**

> Items 1, 3, 4, 5, 9, 10, 12, 24 and 25 describe limits, title, proof or applicable law. Item 14 has two parts. The effect of a mistake is left to law. The later example of a bare denial of coverage raises a separate ambiguity about the boundary of Covered Material, like item 18. That example is outside the seventeen-item review below.

**受入条件**　本文中の17項目の既存集計は維持し、追加で発見した不適用表示の論点を集計外と分かる位置に置く。

**反対の読み・見送り条件**　過去の検査時点と現在の開示は異なる。過去の検査をやり直したとは書かない。

[開示 L25](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7.known-limits.md#L25)　｜　[§1.2](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L58-L60) ・ [§9.1](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L511-L517) ・ [§10.2](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L549-L578) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L584-L612)　｜　N3・N4　[OSD](https://opensource.org/osd) ・ [新規審査基準](https://opensource.org/licenses/review-process)

### MIX17-0005　履行命令を出せるとの断定を§8.2の効力に絞る

§8.2末文は命令を制限しないと定める。裁判所の権限まで草案が確保するという説明には飛躍がある。

**現在の記述**

> A court can still order the Dedicator to perform them (Section 8.2, last sentence); damages for not doing so are within the limit, except as Section 8.2(a) and (b) state.

**英文の差し替え案**

> Section 8.2 does not limit an order to perform these undertakings. Whether a court may issue one is a separate question. For a bare failure to perform, check Sections 8.2(a) and (b) before applying the limit to damages. If the same facts also involve assertion or exercise of a right, test Section 8.2(c) separately.

**受入条件**　登記書類への単なる署名拒否と、拒否に加えて禁止された権利行使をした例で、命令と損害賠償を別欄にする。

**反対の読み・見送り条件**　一般読者には短い説明が便利。法域ごとの救済が当然に得られるかのような読みだけを避ける。

[開示 L85](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7.known-limits.md#L85)　｜　[§2.5](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L216-L255) ・ [§7.6](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L472-L476) ・ [§8.2](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L491-L507) ・ [§9.1](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L511-L517) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L584-L612)　｜　N3・N4　[OSD](https://opensource.org/osd) ・ [新規審査基準](https://opensource.org/licenses/review-process) ・ [1.7-54〜55](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/CHANGES-ACD-1.7.txt#L492-L510)

### MIX17-0006　有体物を得た者の保護を包括的な特許許諾と区別する

モデルの製造指示を元に作った物を受け取っても、物自体がResultになるとは限らない。受益者の範囲と請求項の範囲を混同しやすい。

**現在の記述**

> A person who obtains a thing made by an act Section 2.3 describes has the covenant in Section 2.5(b);

**英文の差し替え案**

> For someone obtaining a thing made by an act described in Section 2.3, check the claim and the act under Section 2.5(b), including its exception for assistance. The ability to rely on a covenant under Section 7.4 does not by itself grant a patent licence over the thing. The question of

**受入条件**　出力データ、紙の試作品、試作品にだけ使った無関係な加工技術を三段に分けて§2.3と§2.5(b)を照合する。

**反対の読み・見送り条件**　原文も約束とだけ書く。詳述で物そのものが常に対象外だと断定しない。

[開示 L87](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7.known-limits.md#L87)　｜　[§1.8](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L102-L106) ・ [§2.3](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L180-L205) ・ [§2.5](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L216-L255) ・ [§7.4](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L458-L461)　｜　N3・N4　[OSD](https://opensource.org/osd) ・ [新規審査基準](https://opensource.org/licenses/review-process)

### MIX17-0007　承継人の特許でも合併前に許諾済みの請求項を除外しない

買収者が持つ特許でも、被買収者が合併前に支配し許諾した請求項があり得る。所有者だけでは切れない。

**現在の記述**

> After a merger the surviving company may hold a patent of its own that reads on the Work, and nothing in this Dedication licenses it to You unless that company applies this Dedication itself.

**英文の差し替え案**

> Assume that only the survivor ever controlled the claim, that the Dedicator never owned or controlled the underlying application and that there was no other Dedicator. The merger alone does not license that claim. A claim the original Dedicator already licensed under Section 2.3 calls for a different answer, even if the survivor also owned it.

**受入条件**　同じ買収者保有の二請求項の一方だけを旧献呈者が許諾済みとし、一括除外しない。

**反対の読み・見送り条件**　直前の文には既に支配の例外がある。単独で引用する必要がなければ相互参照だけでもよい。

[開示 L144](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7.known-limits.md#L144)　｜　[§1.3](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L62-L68) ・ [§1.7](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L90-L100) ・ [§2.3](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L180-L205) ・ [§2.5](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L216-L255) ・ [§7.2](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L433-L452)　｜　N3・N5　[OSD](https://opensource.org/osd) ・ [新規審査基準](https://opensource.org/licenses/review-process) ・ [1.7-18〜19](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/CHANGES-ACD-1.7.txt#L168-L201)

### MIX17-0008　特許を所有しなくても後日の支配と出願経路を確認する

登録された請求項を所有も支配もしなくても、出願時の地位からPatent Claimになる場合がある。開示の反例にはこの経路を塞ぐ前提が要る。

**現在の記述**

> A claim the Dedicator can enforce, for example as an exclusive licensee, but neither owned nor controlled when it applied this Dedication or later, is not a Patent Claim (Section 1.7) and is none of the other three.

**英文の差し替え案**

> Assume a claim the Dedicator can enforce but never owned or controlled at or after application of this Dedication. Assume also that the patent was not granted on an application the Dedicator owned or controlled at such a time (Section 1.7), and that none of the other three categories applies.

**受入条件**　献呈後に保有出願を譲渡し、登録後は行使権だけ取得した場合を対照にする。定義に入っても§2.3の支配は別に問う。

**反対の読み・見送り条件**　旧出願に由来する例を念頭に置いていない可能性がある。仮定を一文加えるだけでその意図を明確にできる。

[開示 L146](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7.known-limits.md#L146)　｜　[§1.7](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L90-L100) ・ [§2.3](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L180-L205) ・ [§2.5](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L216-L255) ・ [§5.6](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L382-L393)　｜　N3・N5　[OSD](https://opensource.org/osd) ・ [新規審査基準](https://opensource.org/licenses/review-process) ・ [1.7-18〜19](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/CHANGES-ACD-1.7.txt#L168-L201)

### MIX17-0009　寄与者の特許許諾で結合対象を決める時点を明記する

プロジェクト名だけでは初回取込みの後に追加された別部品まで固定対象に含めたように読める。

**現在の記述**

> A person who only contributes licenses combinations only with the project the Contribution was sent to, because the last paragraph of Section 2.3 applies

**英文の差し替え案**

> For Section 2.3(a), the combination limit refers to the receiving material at first inclusion, or at submission if never included. The question arises because the last paragraph of Section 2.3 starts with

**受入条件**　提出時版、初回取込版、別部品追加後の版を並べる。未採用なら提出時、採用時は初回の対象素材を参照し、(b)へ自動拡張しない。

**反対の読み・見送り条件**　同項の主題は別素材への後の通知。時点の説明を短くし、同一素材について結論を変えない。

[開示 L147](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7.known-limits.md#L147)　｜　[§1.3](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L62-L68) ・ [§1.12](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L137-L145) ・ [§2.3](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L180-L205) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L584-L612)　｜　N3・N4　[OSD](https://opensource.org/osd) ・ [新規審査基準](https://opensource.org/licenses/review-process) ・ [1.7-18〜19](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/CHANGES-ACD-1.7.txt#L168-L201)

### MIX17-0010　機械的な低速化と再利用制限を切り離す

ライセンス上の許可、サーバの設定、実際に編集用ソースを入手できるかは別問題。

**現在の記述**

> OSD 2 asks for a means of obtaining the source; a Dedicator who is the only source and serves it at a rate that amounts to a refusal would be hard to square with it on either reading.

**英文の差し替え案**

> For a binary distribution, test whether the preferred editable form is practically obtainable by a publicised route at reasonable cost. An unusable sole source route raises a distribution question under OSD 2. Separately, Section 8.1 makes no promise of continued hosting and Section 4.2 does not require source disclosure. A rate term and a server setting may be treated differently (item 29).

**受入条件**　同じ低速の配布元に実用的で周知されたミラーを追加したとき、変わるのは入手可能性の評価だけか確かめる。

**反対の読み・見送り条件**　ダウンロード速度の数値を一律の合格線にしない。代替ミラーの中身と周知も要確認。

[開示 L52](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7.known-limits.md#L52)　｜　[§2.2](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L165-L178) ・ [§4.2](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L300-L312) ・ [§5.5](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L372-L380) ・ [§5.6](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L382-L393) ・ [§8.1](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L480-L489)　｜　OSD 2・10・N3　[OSD](https://opensource.org/osd) ・ [新規審査基準](https://opensource.org/licenses/review-process)

### MIX17-0011　不行使約束の三つの根拠を一つずつ残す

独占許諾後に支配がなくても、献呈者がなお保有する請求が皆無とは本文から決まらない。

**現在の記述**

> so an exclusively licensed claim comes in only as one that *"another person holds through the Dedicator"*, and what Section 2.5 forbids

**英文の差し替え案**

> so a loss of control calls for two further inquiries. Does the Dedicator still hold the claim? Does someone else hold it through the Dedicator? In either case, what Section 2.5 forbids

**受入条件**　独占許諾後も一部を保有する例と完全に手放した例を分け、既存授権が継続行為かという別の問題は残す。

**反対の読み・見送り条件**　保有も支配もない例を想定していたなら、射程を広げずその仮定を明文化する。

[開示 L143](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7.known-limits.md#L143)　｜　[§1.7](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L90-L100) ・ [§2.5](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L216-L255) ・ [§5.4](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L351-L370) ・ [§6.1](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L397-L403)　｜　N3・N4　[OSD](https://opensource.org/osd) ・ [新規審査基準](https://opensource.org/licenses/review-process)

### MIX17-0012　17項目の結論に販売者の立場から留保を加える

普通の受領者の権利が残ることから、権利を取得した全販売者の自由が残るとは推論できない。

**現在の記述**

> So, in our reading, none of the seventeen splits takes away a freedom the criteria ask for on either reading. Item 16 is the one a reviewer has most reason to open.

**英文の差し替え案**

> For an ordinary recipient, our review of these seventeen items found no loss of an OSD freedom. Item 16 deserves particular attention. For someone bound as a later owner, test item 28 separately against OSD 1 before extending that conclusion to every seller.

**受入条件**　例外が移転しない読みの下でも束を売れる根拠を挙げられなければ、全員についての結論を留保する。

**反対の読み・見送り条件**　販売価格を付けること自体が相手への制約でない読みも記す。OSIの結論とは扱わない。

[開示 L54](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7.known-limits.md#L54)　｜　[§1.4](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L70-L72) ・ [§2.2](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L165-L178) ・ [§4.1](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L294-L298) ・ [§5.4](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L351-L370) ・ [§7.2](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L433-L452)　｜　OSD 1・N3　[OSD](https://opensource.org/osd) ・ [新規審査基準](https://opensource.org/licenses/review-process) ・ [1.7-31](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/CHANGES-ACD-1.7.txt#L322-L327)

### MIX17-0013　上流条件を引き継がない案を条文単位で試す

再許諾の条件がACDの受領条件になるのを避けようとすると、表示義務を果たせる人も権限を得ないおそれがある。

**比較のための条文候補。草案への適用は保留。**

> Where a Covered Right is held under a licence, Section 2.2 passes no permission that requires You to meet a condition of that licence. This sentence does not affect a permission You have independently of this Dedication.

**受入条件**　§2.2末尾への候補。既存の支払・義務違反の限定は残す。直接許諾のない部品で表示を付けてもACD経路は開かず、上流から直接許諾がある部品には触れないことを確認する。

**反対の読み・見送り条件**　条件を守れば配れたはずの部品を失う。0014とは択一。採否には§2.4の範囲と変更一覧1.7-16の再検討が要る。

[開示 L135](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7.known-limits.md#L135)　｜　[§2.2](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L165-L178) ・ [§2.4](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L207-L214) ・ [§4.1](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L294-L298) ・ [§5.1](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L327-L331) ・ [§6.1](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L397-L403)　｜　N3・N4・N8　[OSD](https://opensource.org/osd) ・ [新規審査基準](https://opensource.org/licenses/review-process) ・ [1.7-16](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/CHANGES-ACD-1.7.txt#L152-L159)

### MIX17-0014　上流条件を引き継ぐ案と無条件条項の衝突を示す

条件のある再許諾だけを通すと、§4.2の表示不要と§5.1の付加制限禁止との関係が不明になる。

**比較のための条文候補。草案への適用は保留。**

> If the Dedicator can sublicense a particular right only on a condition set by its owner, the permission under that right is subject to that condition alone, so far as the Dedicator may grant it under Section 2.2. No other permission depends on it.

**受入条件**　§2.2への対照文。上流が表示を求める場合と別契約を求める場合を分け、§2.4・§4・§5との整合を説明できない間は採らない。

**反対の読み・見送り条件**　条件の内容次第でOSD 7や分野制限の問題を持ち込む。0013との同時採用は不可。説明用の反対仮説として保留する。

[開示 L135](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7.known-limits.md#L135)　｜　[§2.2](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L165-L178) ・ [§2.4](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L207-L214) ・ [§4.1](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L294-L298) ・ [§4.2](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L300-L312) ・ [§5.1](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L327-L331)　｜　OSD 7・N3・N5　[OSD](https://opensource.org/osd) ・ [新規審査基準](https://opensource.org/licenses/review-process) ・ [1.7-16](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/CHANGES-ACD-1.7.txt#L152-L159)

### MIX17-0015　支払いが発生する時点を第三者の表示条件と分ける

過去に有償で取得した許諾まで、再許諾のたびに費用が生じる事例と一括して落とす危険がある。

**レビュー用の英文**

> Keep three invoices separate. A fee already paid to acquire a licence, a charge newly incurred by granting a sublicence, and a price for a copy sold by a downstream shop answer different questions. Identify the payer and the event creating each debt.

**受入条件**　再許諾で新たな支払が発生する一件だけを§2.2末尾で検討する。既払の一括金と小売の代金は独立させ、契約上の別義務はなお確認する。

**反対の読み・見送り条件**　契約の最低保証に対する充当など支払発生時期が不明なら結論を保留する。

[開示 L203](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7.known-limits.md#L203)　｜　[§1.6](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L80-L88) ・ [§2.2](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L165-L178) ・ [§2.4](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L207-L214) ・ [§6.1](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L397-L403)　｜　OSD 1・N3　[OSD](https://opensource.org/osd) ・ [新規審査基準](https://opensource.org/licenses/review-process) ・ [1.7-16](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/CHANGES-ACD-1.7.txt#L152-L159)

### MIX17-0016　同じ部品でも後日広がる再許諾権の範囲を記録する

後の許可で過去の配布まで直ちに正当化されたように説明しやすい。

**レビュー用の英文**

> At release the owner permits sublicensing only of the source. On day 30 it adds the compiled form. Ask separately about a binary distributed on day 12, the right available on day 31, and a recipient who first acts on day 40. Record whether the amendment mentions earlier acts.

**受入条件**　12日目は遡及効の根拠が要る。31日目と40日目は新しい許可の範囲を確認し、権限拡張と過去の行為を別行にする。

**反対の読み・見送り条件**　既に上流が直接配布を許していたら直接経路も併記する。法域別の遡及効は未判定。

[開示 L203](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7.known-limits.md#L203)　｜　[§1.6](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L80-L88) ・ [§1.12](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L137-L145) ・ [§2.2](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L165-L178) ・ [§2.4](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L207-L214)　｜　OSD 3・N3　[OSD](https://opensource.org/osd) ・ [新規審査基準](https://opensource.org/licenses/review-process) ・ [1.7-16](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/CHANGES-ACD-1.7.txt#L152-L159)

### MIX17-0017　同じ会社の二部品で持つ権利と預かる権利を分ける

リリース全体に一つの通知があっても、自作部分と許諾を受けた部分では放棄と再許諾の入口が異なる。

**レビュー用の英文**

> A distributor writes a command-line interface and licenses a parser from its author. Apply the surrender, waiver and licence provisions separately to each right. A limit on passing on the parser need not reduce the grant for the distributor’s interface.

**受入条件**　解析器の許諾を取り消した想定で、独立して動く自作インターフェースの許諾まで消さない。§2.1末文と§2.2末文を別々に示す。

**反対の読み・見送り条件**　二部品に同じ第三者コードが含まれるなら先に共通部分の境界を確定する。

[開示 L135](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7.known-limits.md#L135)　｜　[§1.3](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L62-L68) ・ [§1.6](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L80-L88) ・ [§2.1](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L152-L163) ・ [§2.2](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L165-L178) ・ [§2.7](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L267-L272)　｜　OSD 8・9・N3　[OSD](https://opensource.org/osd) ・ [新規審査基準](https://opensource.org/licenses/review-process) ・ [1.7-16](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/CHANGES-ACD-1.7.txt#L152-L159)

### MIX17-0018　移転可能という文言を原権利者への拘束と混同しない

上流契約自体の譲渡禁止と、下流への移転可能な許諾を出せない場合が混ざりやすい。

**レビュー用の英文**

> Give the intermediate licensor a non-transferable right and ask whether it can issue the transferable licence described in Section 2.4. Distinguish a ban on assigning its own contract from a ban on transferable sublicences. Obtain both clauses before assigning a result.

**受入条件**　契約譲渡のみ禁止、再許諾の移転も禁止、両方許可の三契約で同じ下流移転を比較する。

**反対の読み・見送り条件**　§2.2の限定を権利単位で読むか許諾全体で読むかにより結論が変わる。試験の前提として固定する。

[開示 L157](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7.known-limits.md#L157)　｜　[§2.2](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L165-L178) ・ [§2.4](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L207-L214) ・ [§6.1](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L397-L403) ・ [§7.2](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L433-L452)　｜　OSD 7・N3　[OSD](https://opensource.org/osd) ・ [新規審査基準](https://opensource.org/licenses/review-process) ・ [1.7-16](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/CHANGES-ACD-1.7.txt#L152-L159)

### MIX17-0019　除外表示の対象にならない外部部品を検出する

調達したライブラリは投稿された素材でない場合があり、除外投稿一覧が空でも再許諾権が確認されたことにはならない。

**レビュー用の英文**

> A maintainer buys a component directly and includes it without a submission for inclusion. Record its origin separately from the queue of rejected or excluded submissions. A clean Section 10.4 record cannot establish authority to sublicense the acquired component.

**受入条件**　購入契約だけのファイルと寄与者から送られたファイルを一つずつ置き、調達台帳で前者を拾う。管理団体への先行委託も独立に確認する。

**反対の読み・見送り条件**　調達台帳は任意の内部手段。利用者への条件を増やす根拠にしない。

[開示 L145](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7.known-limits.md#L145)　｜　[§1.11](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L121-L135) ・ [§2.2](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L165-L178) ・ [§2.5](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L216-L255) ・ [§8.1](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L480-L489) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L584-L612)　｜　N3・N6　[OSD](https://opensource.org/osd) ・ [新規審査基準](https://opensource.org/licenses/review-process) ・ [1.7-16](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/CHANGES-ACD-1.7.txt#L152-L159)

### MIX17-0020　単独の不適用表示でビルドが成立するかを比較する

適用対象が曖昧な一ファイルが再ビルドに必須なら影響はファイル数に比例しない。

**レビュー用の英文**

> Put a bare denial of coverage on the only editable build script and an unqualified project notice at the root. Compare the two readings with a second package that names specific alternative terms for that script. Record where modification and redistribution of the script would come from in each case.

**受入条件**　同一献呈者、同時点、投稿なしで比較する。明示した別条件で改変が可能な場合と、根拠が探せない場合を分離する。

**反対の読み・見送り条件**　実際にビルドできることと許諾上の自由は別々に確認する。個々の配布不備から本文違反とは結論しない。

[開示 L125](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7.known-limits.md#L125)　｜　[§1.2](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L58-L60) ・ [§2.2](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L165-L178) ・ [§9.1](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L511-L517) ・ [§10.2](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L549-L578)　｜　OSD 2・3・N3　[OSD](https://opensource.org/osd) ・ [新規審査基準](https://opensource.org/licenses/review-process)

### MIX17-0021　同一価格のまま権利譲渡日だけ変える

販売の自由が権利移転日を境に変わるかを、一件の取引で追えるようにする。

**レビュー用の英文**

> A shop sells one copy of a collection for 500 yen. On Tuesday it acquires rights from the Dedicator. On Wednesday it sells the same collection at the same price. If the shop is bound, does the promise travel with its exception? Repeat with a fee for permission to use the Work.

**受入条件**　月曜は単純な販売者、水曜は§7.2で拘束されると仮定する。複製代と許諾料の二種類を入れ替え、後者を§5.4(c)で救わない。

**反対の読み・見送り条件**　権利移転の効力は仮定。価格設定そのものと、追加の契約義務を課す行為を同一視しない。

[開示 L148](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7.known-limits.md#L148)　｜　[§1.3](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L62-L68) ・ [§4.3](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L314-L318) ・ [§5.1](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L327-L331) ・ [§5.4](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L351-L370) ・ [§7.2](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L433-L452) ・ [§9.1](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L511-L517)　｜　OSD 1・N3　[OSD](https://opensource.org/osd) ・ [新規審査基準](https://opensource.org/licenses/review-process) ・ [1.7-31](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/CHANGES-ACD-1.7.txt#L322-L327)

### MIX17-0022　MITの直接許諾を条件付き再許諾の証拠に数えない

上流MITの許諾だけで配れた実例を使うと、ACD経由の再許諾が必要だったことを示せない。

**レビュー用の英文**

> For an intact MIT component, document the owner’s grant to the copy holder and retain the required notices. Now replace that grant with a private agreement allowing only conditional sublicences. Only the latter isolates what Section 2.2 adds in the absence of an independent route.

**受入条件**　同じ複製で上流の直接の経路を消し、初めて結果が変わるかを測る。元のMITの表示義務をACDで消さない。

**反対の読み・見送り条件**　私契約は仮想例。実際のレビューでは許諾条項と権利者の権限に関する証拠が必要。

[開示 L135](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7.known-limits.md#L135)　｜　[§2.2](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L165-L178) ・ [§4.2](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L300-L312) ・ [§6.1](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L397-L403)　｜　N3・N7　[OSD](https://opensource.org/osd) ・ [新規審査基準](https://opensource.org/licenses/review-process) ・ [MIT](https://opensource.org/license/mit)

### MIX17-0023　MIT-0で成立する二部品販売を対照群にする

表示のない再配布が望ましいだけでは、既存の簡潔な許諾を選ばない理由が弱い。

**レビュー用の英文**

> Start with two owners granting MIT-0 directly. Price, modification and redistribution alone make a weak case for another licence. Identify a concrete additional patent-sensitive act, the claim, its controller and its link to the relevant material before counting an unmet need.

**受入条件**　同じ二部品の販売に別の請求項を仮定し、支配と行為の対応が示せなければ新設根拠に算入しない。

**反対の読み・見送り条件**　特許への明示がないことだけで他の許可がないと結論しない。仮想需要を採用実績に足さない。

[開示 L135](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7.known-limits.md#L135)　｜　[§2.2](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L165-L178) ・ [§2.3](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L180-L205) ・ [§4.2](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L300-L312) ・ [§4.3](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L314-L318)　｜　OSD 1・N7　[OSD](https://opensource.org/osd) ・ [新規審査基準](https://opensource.org/licenses/review-process) ・ [MIT-0](https://opensource.org/license/mit-0)

### MIX17-0024　UPLで対象製品をあらかじめ指定できる場合を残す

既存のUPLで対象を指定できるのに、単に結合製品というだけで新設の独自性を主張するおそれがある。

**レビュー用の英文**

> List a known combined product as a Larger Work for the UPL comparison. Test the same owner, claim, device and distribution. Record the UPL notice step separately from patent scope. If both routes work and the notice is acceptable, remove this device from the necessity argument.

**受入条件**　実際の指定箇所と対象特許の範囲を照合する。機器が対象なら表示の実費と下流での実行可能性を別欄に残す。

**反対の読み・見送り条件**　将来の未知の製品と既知の機器を一括りにしない。ACDの§2.3にも由来や支配の限定がある。

[開示 L115](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7.known-limits.md#L115)　｜　[§1.7](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L90-L100) ・ [§2.3](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L180-L205) ・ [§4.2](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L300-L312)　｜　N7　[OSD](https://opensource.org/osd) ・ [新規審査基準](https://opensource.org/licenses/review-process) ・ [UPL-1.0](https://opensource.org/license/upl-1.0) ・ [1.7-18〜19](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/CHANGES-ACD-1.7.txt#L168-L201)

### MIX17-0025　BSD+Patentの対象時点と未収録の提案を同じ表で読む

取込みのない寄与と取込時の結合を混ぜると、既存の特許条項との差が誇張される。

**レビュー用の英文**

> Submit the same patch to two repositories. One merges it at a later revision. One never merges it. Separate infringement by the contribution itself from infringement by the combination. For BSD+Patent check the addition and necessity language. For the draft check notice, authority, control and the relevant snapshot.

**受入条件**　単体と結合の二列で、採用した版と未採用の版を記録する。未採用の側で§1.11の事前告知を除去したときも比較する。

**反対の読み・見送り条件**　投稿だけで権利が成立すると置かない。BSD+Patent側も単体の経路を落とさない。

[開示 L147](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7.known-limits.md#L147)　｜　[§1.11](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L121-L135) ・ [§2.3](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L180-L205) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L584-L612)　｜　N5・N7　[OSD](https://opensource.org/osd) ・ [新規審査基準](https://opensource.org/licenses/review-process) ・ [BSD-2-Clause-Patent](https://opensource.org/license/bsd-2-clause-patent) ・ [1.7-18〜19](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/CHANGES-ACD-1.7.txt#L168-L201)

### MIX17-0026　提出判断を覆し得る一件の証拠を集める

仮説を何件並べても独立した利用実績や法的レビューは増えない。

**レビュー用の英文**

> Record one consenting user’s transaction, the exact candidate text, rights provenance, both readings, the nearest approved alternative, and a reason that alternative fails. Record contrary evidence with equal care. State who reviewed which version and what remains unreviewed. Leave unknown facts open.

**受入条件**　未確認の採用者、法律家、提出者欄を空欄で保つ。同一版の一次資料と反証がそろうまで、申請できるとの結論は出さない。

**反対の読み・見送り条件**　OSIが採用者の最低人数を新規ライセンスに要求すると表現しない。これは内部の優先順位づけ。

| 確認事項 | 根拠・確認日 |
|---|---|
| 再現可能な利用事例と公開許可 |  |
| 対象版、適用範囲、本文の照合値 |  |
| 上流の権利者と二つの読みでの結果 |  |
| 最寄りの承認済み許諾と反証 |  |
| 弁護士による起草・審査の有無と範囲 |  |
| 提出者本人、連絡先と応答体制 |  |

[開示 L54](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7.known-limits.md#L54)　｜　[§2.2](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L165-L178) ・ [§2.3](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L180-L205) ・ [§4.1](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L294-L298) ・ [§5.1](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L327-L331) ・ [§10.2](https://github.com/yutapr0117-design/portfolio/blob/9ce3bac25d10b8167fec40141c41d695eb9895e2/LICENSES/ACD-1.7-DRAFT.txt#L549-L578)　｜　N3・N6・N7・N8　[OSD](https://opensource.org/osd) ・ [新規審査基準](https://opensource.org/licenses/review-process)
