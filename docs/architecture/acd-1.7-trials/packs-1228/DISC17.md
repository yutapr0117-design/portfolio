# DISC17 の手書きの冊（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-28）／元の zip の sha256: `72ab3bfea57542ab…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。どれを採ったかは [READINGS-A.md](READINGS-A.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

## 審査前に答えをそろえる問い

[対象草案](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt)の§2.5(a)と§10.4は、配布物に添えて判断できるようにする約束を含む。実際の運用でどこまで判別できるか、誰の負担か、表示が消えても何が残るかを分けて検討する。証拠が欠けるときに権利の有無を決めつけない。

**最初に選ぶ例**　0009 の場合、送信時は§1.11の寄与として成立し、誰も不適用を表明していない。その後の素材の切り分けが時限内でも、受け手がそれを知れるとは限らない。次の順に検討する。

1. §10.2によって別条件に置かれた範囲と時点を特定する。送信時に特許だけを留保する例と区別する。
2. §10.4末尾にある三つの識別の契機に一つずつ当てる。後発の通知まで “stated otherwise” に含める読み、提出時の表明に限る読みを並べる。
3. 投稿者と組み入れる献呈者が別人なら、後者がその通知を知り得たか記録する。知る手段のない約束だとすれば、実際に履行できるかが争点になる。
4. 両方の読みで同じ表示にできるなら実例を出す。義務の有無に実質差が残るなら本文を検討する人に戻す。解説の追記だけで閉じない。

### Reviewer note in English

A project incorporates a confidential two-function patch. Before the first qualifying release, the contributor places one function under different terms. The draft addresses when that narrower notice may be placed. Does the incorporating Dedicator have to identify that function under §10.4 if no one opted out at submission and the patch qualified as a Contribution? If so, what information could the Dedicator actually obtain at release? If not, how would an outside recipient discover the boundary?

As a control, consider an express refusal at submission by one represented party. The draft addresses identifying excluded people and indicating whether anyone remains unidentified, while protecting undisclosed identities. That is a distinct fact pattern. A missing record at a later mirror need not end a prior grant. Silence cannot establish that a missing grant ever arose.

The examples test whether a small record can preserve selected relationships. They establish neither title nor the enforceability of a duty. The optional format, checker and explanatory notes are outside the proposed licence.

### 新規ライセンスの8基準

以下の番号は [OSIの審査手続](https://opensource.org/licenses/review-process) の新規基準の掲載順。各行は検討課題である。

| 基準 | 今回確認すること | 不十分な場合に残す記録 |
|---|---|---|
| 1 再利用性 | 別の団体や個人も§10.3で同じ文を使えるか。管理団体を持たない人にも同じ説明が通るか | 特定の投稿サービスや特定の台帳を前提にした箇所 |
| 2 当事者の扱い | §4.1で立場が変わる境界と§7.4・§8.2で残る救済を対照 | 同じ行為でも受領者、献呈者、承継人で変わる部分 |
| 3 重要な曖昧さ | 0009・0015・0019の二つの読みで実際の義務や扱える対象が変わるか | 未確定の当事者と具体的な不利益 |
| 4 文の明瞭さ | 一般公開、適格な個別提供、送信を区別できるか | 読み手が最初に選んだ時点と根拠の語 |
| 5 各適用形態 | 全員除外、一部除外、別経路での適用、代理人による提出を対照 | 今回の有限の例で網羅できない経路 |
| 6 今履行できるか | 事前の管理関係と一部の人の留保を同時に説明できるか | 身元を開示せずに判別できない例や後から知る事実 |
| 7 既存案の不足 | 同じ配布者が既存ライセンスと自主的な台帳で足りるか | 実際に解消できない問題と第三者の裏付け |
| 8 完結性 | 外部ツール、ウェブページ、添付例なしで全文が機能するか | 外部資料でしか決められない結論 |

### OSDの照合

[Open Source Definition](https://opensource.org/osd) の各要件への問い。特に3・5・6・9は新規申請時にも明示的な説明を用意する。ここでは適合を宣言しない。

| OSD | 草案 | 受け手の側で試す行為 |
|---|---|---|
| 1 | §§2.2, 2.4, 2.5(a), 5.4(c) | 混載して販売する。許諾料、合意したサービス代、他者が主張する使用料を分ける |
| 2 | §§2.2, 4.2 | 修正に使うソースとビルド済み形式を配る。実配布ではソース入手経路と費用も確認する |
| **3** | §§2.2, 4.3, 5.1 | 許諾のある関数を改変し、同じ条件で渡す。第三者の未許諾箇所を先に分ける |
| 4 | §§2.2, 4.2, 6.2–6.3 | 変更済みソースとそのビルドを配る。虚偽の推薦表示や商標の問題を分離する |
| **5** | §§1.4, 4.1–4.2, 10.4 | 仮名利用者、会社、個人について同じ利用を比べ、役割と身元を混同しない |
| **6** | §§1.9, 2.2, 3.1, 4.2 | 商用、研究、計算処理のいずれでも分野による追加制限がないか試す |
| 7 | §§2.4, 4.2, 10.4 | 間接取得者が別契約を結ぶ必要の有無と、許諾元の証拠の有無を分ける |
| 8 | §§1.2, 2.4, 4.3 | 添付表を失った単体の関数でも成立済みの権利が維持されるか確認する |
| **9** | §§1.3, 4.1–4.3, 5.5–5.6 | 同梱した独立プログラムに識別、公開又は同一条件の義務を及ぼしていないか確認する |
| 10 | §§1.11, 10.1–10.4 | 紙、メール、フォームで同じ事前提示が可能か試す。人又は自動システムという表現からJSONを必須にしない |

### 既存の選択肢を先に試す

| 比較対象 | 近い用途 | ACDを追加する前に確かめること |
|---|---|---|
| [0BSD](https://opensource.org/license/0bsd) | 短い許諾での再配布 | 単純な配布なら任意の出所表で足りるか。特許の明示と元の当事者の約束に実需があるか |
| [The Unlicense](https://opensource.org/license/unlicense) | 著作権を公有に委ねる意図と広い利用 | 特許、先行委託、共同提出の除外を一つの文にする必要があるか |
| [Apache-2.0](https://opensource.org/license/apache-2.0) §§1, 3–5 | 特許許諾、寄与、再配布の具体的条件 | 特許訴訟時の扱い、変更や通知の維持、寄与の要件を比較。条件を外した際に失う情報も測る |
| [UPL-1.0](https://opensource.org/license/upl-1.0) | 特許と組み合わせ、表示の維持 | 対象とする組み合わせ、コピー又は実質部分への表示条件、通常の再配布者が負う作業を比較 |

この4例は比較の出発点。既存ライセンス全体に同等の組み合わせがないという調査結果ではない。識別の仕組みを別の運用で代替できるなら、その事実も残す。特許許諾が広いという主張には、実際に差が出る請求項と当事者の証拠が要る。

### 申請の前に残ること

対象版とされる全文、既存の識別子の有無、提案する名前、管理者・実際の個人提出者と連絡先、使用プロジェクト、法的レビューと起草者の経歴、OSD全体への説明、比較と既存案の不足を、人が確認した記録に基づいて記す。タグは利用可能な場合に確認する。版を取り違えず、草案の説明で未確認の欄を埋めない。草案冒頭によれば法律家によるレビューは未実施。AIによる照合はその代替にはならない。

実際の採用者がいれば、同一素材の元配布・再配布の一例で、第三者が添付情報から対象と不明点をどこまで復元できたか確かめる。結果を先に決めず、不一致も残す。公開の審査中に文言を変更する場合はOSIの取下げ・再提出手続を確認する。この資料から申請、送信、投稿は行わない。

## DISC17　優先24組

0001 と 0002 で提供の時点を揃え、0003 と 0004 で英文開示の範囲を絞る。0009 の表示の空白は、条文の読みを決めるまで残す。

**0001–0008** は補足資料の差分。**0009–0024** は検討メモの追加案。どの案も草案本文・変更一覧・固定の印を変更しない。新規の数字はOSIの新規ライセンス審査基準の順番。法的な判断や投票を示さない。

<a id="d1"></a>

### DISC17-0001　守秘付きの寄与を先に提供したのが別人なら、いつ効くか

解説の修正　・　Issue　・　差分　／　新規3・4

1.7の表は1.6の解説に案内する。そこに「場の持ち主の公開」と「誰かが公開」が同居する。権限のある配布担当が月曜に対象製品を独立の顧客へ通知付きで渡し、運営者が金曜に公開した場合、木曜の狭い通知の扱いが逆転し得る。

1.6の解説35行目の二つの表現を歴史的な説明として残し、1.7の表に判定条件を直接書く。月曜に寄与を含み、提供先が本人のために受け取らず守秘義務もないなら、月曜を使う。誰でも無権限で発効させられるとは読まない。

**現行の該当部分**　1.6 と同じ

**置換案**　1.6 と同じ。守秘付きの寄与では、§10.2 上の提出時は、寄与を含む対象物が誰によってであれ同条の要件を満たして初めて提供された時。場の持ち主による一般公開に限らない

**確認**　月曜の交付が適格なら木曜は期限後。顧客に守秘義務があれば、他に適格な交付がない限り金曜が最初になる。

[§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584-L612) ・ [§10.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L549-L578)　[修正位置 L56](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-CLAUSE-REFERENCE-DRAFT.md#L56)　[参照元の1.6の表](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.6.clause-reference.md#L35)

<a id="d2"></a>

### DISC17-0002　守秘義務のない社内代理人への交付で時計が進むか

解説の修正　・　Issue　・　差分　／　新規3・5

逐条表の括弧は「守秘義務を負わない1人」だけを挙げる。本人に代わって受け取る検品担当に渡し、翌日に独立の顧客へ同じ通知付きで渡した場合、前者を起点と誤読しやすい。

受け手については二つの否定を両方確かめる。SWITCH17-0008に近いが、同時に置かれた通知を含むことと、肩書きより受領の立場で読む点を加える。

**現行の該当部分**　（守秘義務を負わない 1 人への交付も含む）

**置換案**　（通知を伴い、適用する本人のために受け取るのでも守秘義務を負って受け取るのでもない 1 人への交付も含む。同時に置いた狭い通知も期限内）

**確認**　本人のために受領する場合、守秘義務だけある場合、どちらもない場合を並べ、最後の例だけがこの私的交付経路を通る。

[§10.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L549-L578) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584-L612)　[修正位置 L54](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-CLAUSE-REFERENCE-DRAFT.md#L54)

<a id="d3"></a>

### DISC17-0003　管理団体へ一つの権利を移すと、残った権利もゼロか

解説の修正　・　Issue　・　差分　／　新規3・OSD 3

既知の限界の第2部3項は、譲渡済みの著作者について “gives nothing” と記す。録音の一権利だけを譲渡し、同梱のソースコードの権利を保有する人まで全体を与えられないと読める。

譲渡と管理委託を同一視せず、譲渡済みで別の許諾権限もない権利だけに限定する。後の再取得は§1.6の問題として残す。相手の請求が必ず成立するとも言わない。

**現行の該当部分**　An author who already assigned rights to a collecting society or publisher gives nothing, and that body could sue the recipient.

**置換案**　An author cannot license a right already assigned to a collecting society or publisher while the author lacks authority to license it. That body could sue the recipient. The author may still hold or acquire other rights in the Work.

**確認**　録音の権利が戻らない場合にも保有するコードへの付与は残る。譲渡のない管理委託は別途権限を確認する。

[§1.6](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L80-L88) ・ [§2.5(a)](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216-L232) ・ [§2.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L165-L178) ・ [§6.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L397-L403)　[修正位置 L83](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7.known-limits.md#L83)

<a id="d4"></a>

### DISC17-0004　適切な投稿通知なしに届いた素材に、別の許諾が既にある場合

解説の修正　・　Issue　・　差分　／　新規3・OSD 7

投稿の前日に同じパッチを著作者が適切な通知付きで公開し、翌日に通知表示のない窓口から送った。既知の限界25の末尾近くにある「含まれるが献呈されていない素材」は、既存の独立した適用まで消えたと読める。

§10.4の識別の契機を、組み入れた献呈者と投稿時の事実で記述する。別経路の許諾の有無をその表示だけから断定しない。既に独立適用への留保がある前文とも揃える。

**現行の該当部分**　Section 10.4 has the Dedicator identify material that is included but not dedicated.

**置換案**　Section 10.4 requires a Dedicator who includes such material with the Work, or causes its inclusion, to identify it. That identifies a gap in the submission route. A separate application to the same material can still stand.

**確認**　先行公開の有無を切り替えても投稿時の事実は同じ。仮に単なる再配布者へ渡っても、その人に識別作業を移さない。

[§1.11](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L121-L135) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584-L612) ・ [§10.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L549-L578) ・ [§1.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L62-L68)　[修正位置 L125](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7.known-limits.md#L125)

<a id="d5"></a>

### DISC17-0005　通知した時刻を記録しても、誰に見せたか分からない

解説の修正　・　Issue　・　差分　／　新規6・OSD 10

送信後に返信メールで説明する経路と、投稿直前に同じ説明を本人に示す経路では、保存された通知の本文は同じになる。どちらを寄与として数えたかが本文の保存だけでは分からない。

投稿欄の存在やURLの記録を、提出者がその場で事前に示された事実の証明として扱わない。提示と実際の読了も分ける。保存方法やUIは指定しない。

**現行の該当部分**　1.6 と同じ

**置換案**　1.6 と同じ。組入れ目的の提出には、提出される場で、提出の前に、提出者への提示が必要。献呈に特許許諾を含む旨も示す。表示の機会だけから提示を推定しない

**確認**　特許を含む案内を事後にしか出さなかった例は要件を満たさず、提示の記録がないだけなら事実不明とする。

[§1.11](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L121-L135) ・ [§10.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L531-L547) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584-L612)　[修正位置 L23](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-CLAUSE-REFERENCE-DRAFT.md#L23)

<a id="d6"></a>

### DISC17-0006　管理団体の名前だけで、どの素材の何の権利か分かるか

解説の修正　・　Issue　・　差分　／　新規6・OSD 1

二つの音源と二つの権利を扱う団体を列挙しても、権利と音源の対応が交換されたら分からない。1.7の表は1.6の長い変更履歴に委ねている。

団体、対象素材、権利を一組として読める説明にする。直接徴収の放棄と管理団体自体の請求は別に検討する。形式の例を義務化しない。

**現行の該当部分**　1.6 と同じ

**置換案**　1.6 と同じ。(a) で適用前に管理団体へ譲渡・委託した権利は、その素材に適用する時又は Work に含める時に、団体・素材・権利の対応を人又は自動システムが判別できる形で Work に添えて示す

**確認**　同じ団体が複数の権利を扱う例と、同じ権利が素材ごとに異なる団体に渡る例の双方から対応関係を復元できる。

[§2.5(a)](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216-L232) ・ [§1.6](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L80-L88) ・ [§6.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L397-L403)　[修正位置 L29](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-CLAUSE-REFERENCE-DRAFT.md#L29)

<a id="d7"></a>

### DISC17-0007　受領前から持つ許諾と、表示の履行を求める立場は同じか

解説の修正　・　Issue　・　差分　／　新規2・3

まだ何も受け取っていない利用候補者と、結果を受領した人に同じ説明を返すと、直接許諾を持つことと、識別の約束に受益者として依拠できることを混同する。

§7.4の取得対象を示す。履行命令を責任制限の外に置く文だけから、実際の命令や損害賠償の成否は決められない。

**現行の該当部分**　1.6 と同じ

**置換案**　1.6 と同じ。Covered Material の受領者又は §2.3 所定の行為で作られた物の直接・間接の取得者が、法の許す限り受益者として約束に依拠できる。§2.4 の許諾の始期や §8.2 の救済の範囲は別に読む

**確認**　作品も結果も対象物も未取得の人に§2.4の説明は残し、§7.4の列に勝手に加えない。結果だけの受領者は落とさない。

[§7.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L458-L461) ・ [§2.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L207-L214) ・ [§8.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L491-L507) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584-L612)　[修正位置 L46](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-CLAUSE-REFERENCE-DRAFT.md#L46)

<a id="d8"></a>

### DISC17-0008　通知例を置けば、全ての投稿と特許が対象になるか

解説の修正　・　Issue　・　差分　／　新規4・6

通知例の特許許諾と提出に関する二文だけを読むと、許諾可能な請求項がない場合や、提出者が明示的に外した場合にも断定が残る。

例文を変えず、解説から請求項の範囲と投稿時の要件に案内する。例の表示と実体の付与の区別を保つ。

**現行の該当部分**　1.6 と同じ

**置換案**　1.6 と同じ。例文は要約。特許許諾が届く請求項は §2.3、投稿が寄与となる要件は §1.11、誰が何に適用するかは §10.4 を参照。識別子だけでは寄与の事前表示に必要な内容を満たさない

**確認**　識別子だけの通知は適用通知の候補に残す。提出の事前表示には追加内容が要り、許諾対象が空でもおかしくない。

[§10.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L531-L547) ・ [§1.11](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L121-L135) ・ [§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180-L205) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584-L612)　[修正位置 L53](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-CLAUSE-REFERENCE-DRAFT.md#L53)

<a id="d9"></a>

### DISC17-0009　狭い通知だけで外れた部分は§10.4で識別されるか

審査用メモ　・　Issue　・　差分　／　新規3・6

守秘付きの一つの寄与に二つの関数がある。送信時には留保がなく、適格な初回提供の前に本人が一方だけを別条件に置く。これを§10.4末尾のどの契機で表示するか。T458の期限解決だけでは判定しにくい。

Test the late, narrower notice against each trigger. At sending there was no contrary statement. The patch qualified under §1.11. A later exclusion of one function under §10.2 need not undo that status. One reading therefore leaves a gap in the identification undertaking. On another, “stated otherwise” includes the later notice. Show the notice voluntarily while the scope is disputed. Do not silently widen the undertaking.

**採用前に比較する英文案**　Add to the list of material to identify — “or that a narrower notice under Section 10.2 puts under other terms”. This extends the duty if the narrower reading is right. Before adopting it, test a notice the incorporating Dedicator never received.

**確認**　送信時に一部の許諾を留保する例と、その後に素材の一部を別条件に置く例を分離。双方の読みで受領者の結論が変わるなら、解説で決着させず本文の再検討へ送る。

[§10.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L549-L578) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584-L612) ・ [§1.11](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L121-L135)　[既知の限界21](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7.known-limits.md#L119)

<a id="d10"></a>

### DISC17-0010　本人の別ルートの献呈まで否定する比較文になっていないか

審査用メモ　・　Issue　・　差分　／　新規3・4

1.0からの差の第66項は、提出も授権もしない制作者が献呈者にならないと書く。1.4からの差の1.7-61にある経路の限定がない。制作会社が納品前に自ら適用を済ませた例を想定する。

Proposed final sentence for item 66 before the historical comparison — “A person who made material but neither submits it nor authorises its submission does not become a Dedicator of it by that submission.” Preserve a separate application under §10.2. In the earlier pass-through sentence specify “another person’s notice of this Dedication” to exclude an unrelated copyright legend.

**確認**　1.0起点516–527行と1.4起点522–534行で「提出で生じない」と「他の経路もない」を分ける。後発の並行案が同じ限定を採っていればそちらを優先。

[§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584-L612) ・ [§10.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L549-L578) ・ [§1.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L62-L68)　[1.0起点の第66項](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7-FROM-1.0.txt#L516-L527) ・ [1.4起点の第61項](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L522-L534)

<a id="d11"></a>

### DISC17-0011　1.4にもあった識別手段の例示が消えた意味は何か

審査用メモ　・　Issue　・　差分　／　新規4・6

1.4の§2.6は識別方法を§16.2の通知になぞらえる。1.7はこの参照を繰り返さない。1.7-63は人の識別と未成立の投稿を扱うので、旧版から様式まで厳しくなったと思わせないか。

Reading aid for item 1.7-63 — “The earlier analogy to the ways a notice can identify material (§16.2) is no longer express. Both texts ask for an accompanying form that makes the exclusion determinable.” A range in a source file may still serve. Do not infer either a mandatory format or a new right to omit the material.

**確認**　1.4の168–178行と648–661行を読み、範囲を特定できる添付表を両版で試す。形式を拘束する差が実証できなければ非規範の補足に留める。

[§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584-L612) ・ [§10.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L549-L578)　[1.4の§2.6](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L168-L178) ・ [1.4の§16.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L648-L661) ・ [1.4起点の第63項](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L544-L550)

<a id="d12"></a>

### DISC17-0012　投稿者の名で代理元の留保も特定できるか

審査用メモ　・　Issue　・　差分　／　新規6・OSD 5

共同の投稿名「oak」で本人と代理元の二者が送る。代理元だけが授権した留保がある。表示が単に「oak除外」なら、本人まで外れるように読める。

In file A, the submitting author participates. One represented party is excluded for this submission and remains unidentified. The shared account alone does not distinguish the two. Use an existing public submission identifier if it resolves the ambiguity. Otherwise report the unresolved person without disclosing a private identity.

**確認**　本人のみ、代理元のみ、両者の三通りを第三者が識別できるか比較。私的実名を求めず、区別不能ならその限界を記す。

[§1.11](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L121-L135) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584-L612) ・ [§1.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L62-L68)

<a id="d13"></a>

### DISC17-0013　受領時の表示から元の提出画面を立証できるか

審査用メモ　・　Issue　・　差分　／　新規5・6

同じPR本文が残っても、提出前に表示された場合と、提出後に追記された場合がある。保管された本文だけから特許を含む事前提示を認定しない。

Replay one submission with the notice shown before dispatch and a second with the same words inserted afterwards. Both final pages can be identical. A reviewer needs the earlier event to tell these histories apart. If no history survives, record uncertainty. No new recordkeeping term follows.

**確認**　前者のみ表示要件を満たす。提示時刻の欠落は事後提示と区別する。別の適用経路があれば独立に扱う。

[§1.11](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L121-L135) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584-L612) ・ [§10.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L531-L547)

<a id="d14"></a>

### DISC17-0014　投稿窓口で「送れば必ず効く」と断定してよいか

審査用メモ　・　Issue　・　差分　／　新規4・OSD 10

並行案#21590は1.6の画面向けである。1.7へ移す場合、例外のある投稿や、別人の通知を添えて渡すだけの部分にも及ぶような一般化を避けたい。

For public submissions only, after the full notice naming the version and patent licence — “If your material qualifies as a Contribution and you do not opt out, dedication can take effect on submission even if the change is never merged. See §§1.11 and 10.4 for exclusions and confidential submissions.” Keep the express patent sentence visible before sending.

**確認**　この追記だけを提示文にしない。提示文全体に特許を含む明示があることを確認し、1.7への適用版変更を前提にしない。

[§1.11](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L121-L135) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584-L612) ・ [§7.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L428-L431)　[並行PR #21590](https://github.com/yutapr0117-design/portfolio/pull/21590)（1.6向けの提案）

<a id="d15"></a>

### DISC17-0015　管理委託が終了しても過去の委託を表示するのか

審査用メモ　・　Issue　・　差分　／　新規3・6

4月に委託し6月に全て戻り、8月に適用。引揚げ等を要しない期間の限定はあるが、識別文の “so assigned or entrusted” にもかかるかは試す価値がある。

Keep two readings open. The historical reading identifies even an ended mandate because it was made before dedication. The continuing-interest reading limits the record to a mandate still relevant at application or inclusion. An example can identify the former organisation and mark the mandate ended without suggesting a current claim.

**採用前に比較する英文案**　If historical coverage is intended, try “including any such assignment or entrustment that has ended” after “the rights it so assigned or entrusted”. Require a cost check for projects without historical records. If the concern is solely live mandates, retain that issue as a separate policy choice.

**確認**　終了前の現役委託を対照にし、表示の要否と現在の請求の可否を別欄にする。終了案件を自動判定に含めない。

[§2.5(a)](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216-L232) ・ [§1.6](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L80-L88) ・ [§2.7](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L267-L272)　[比較の第21項](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L201-L210) ・ [第23項](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L245-L251)

<a id="d16"></a>

### DISC17-0016　同じ団体名と権利名でも対応先が入れ替わると分かるか

審査用メモ　・　Issue　・　差分　／　新規6・OSD 1

音声Aの複製を団体北が、音声Bの演奏を団体南が扱う。団体名、素材名、権利名を別々に整列すると、Aの演奏を南が扱うという誤読も可能になる。

Compare two rows, “North / A / reproduction” and “South / B / performance”, with three independent lists. Swap only the materials. Each list stays unchanged while both answers change. A plain sentence per relationship also works. No prescribed syntax follows.

**確認**　団体別の件数だけが同じ誤対応を検出する。権利関係の記載が請求の成立や許諾の欠如を確定しない。

[§2.5(a)](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216-L232) ・ [§6.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L397-L403)

<a id="d17"></a>

### DISC17-0017　二つの義務が一つのファイルに重なるとどちらが消えるか

審査用メモ　・　Issue　・　差分　／　新規6・OSD 7

配布者Dが自分の録音について事前に一権利を委託した。録音の別の持分について投稿者Eだけが留保する。Dの管理団体をEの代理人と取り違える可能性がある。

Track the mandate of D and the exclusion of E independently for the same clip. The collecting body represents the specified right of D. E is the excluded participant on the submission route. Neither entry supplies the missing authority for the other. One combined notice may carry both relations.

**確認**　片方の行だけを落とす二つの実験で残った方の判断が変わらない。出所の異なる二権利を一括処理しない。

[§1.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L62-L68) ・ [§2.5(a)](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216-L232) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584-L612)

<a id="d18"></a>

### DISC17-0018　再配布先で表示を失うと元の許諾は消えるか

審査用メモ　・　Issue　・　差分　／　OSD 7・8

適切な添付表が元の配布物にだけ残り、献呈も承継も行わないミラーがコードだけを配る。後の利用者は除外範囲を調べにくい。

The mirror can lose evidence without extinguishing a grant that arose. A recipient also cannot infer from silence that every author granted rights. Compare the original bundle to the extracted file. Treat a missing map at this hop as an information gap. Voluntary forwarding can help.

**確認**　再配布者の同梱義務を創設せず、元の適用事実と第三者権利の不明点を別に答える。

[§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300-L312) ・ [§4.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L294-L298) ・ [§2.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L207-L214) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584-L612)

<a id="d19"></a>

### DISC17-0019　未特定者がいるという表示だけで実際に履行可能か

審査用メモ　・　Issue　・　差分　／　新規3・6

同じ箇所について未特定の二者のうち一者だけが留保。実名を明かさず、該当する人を示す情報も残っていない。「未特定あり」は範囲の曖昧さを解消しない。

An unresolved-person flag answers whether someone remains unidentified. It may leave a recipient unable to tell which of two parties withheld permission. Describe that loss expressly. Test whether the clause permits the uncertainty or instead demands identification that cannot be supplied. Seek a text-level decision if the latter is plausible.

**採用前に比較する英文案**　For the partial-exclusion limb, compare “those persons so far as the Dedicator can identify them without making a private identity public, and whether any remain unidentified”. This may weaken protection by letting a lack of records excuse an otherwise required identification. Test that adverse reading first.

**確認**　匿名が一人の場合と二人の場合で、存在の表示と個別の同定可能性を別判定する。未特定フラグだけで法的履行済みと出力しない。

[§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584-L612) ・ [§7.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L458-L461) ・ [§8.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L491-L507)

<a id="d20"></a>

### DISC17-0020　表示を求める救済と、表示漏れによる損失の補償は同じか

審査用メモ　・　Issue　・　差分　／　新規2・3

権利の行使や幇助はなく、団体名だけを書き落とした。利用者は一覧の訂正と調査費用の賠償を求める。この二つに同じ結論を返せるか。

Section 8.2 leaves an order to perform an undertaking outside its limitation. Mere omission is different from assertion, exercise, authorisation or assistance under paragraph (c). Consider (a), (b) and applicable law separately. The text alone awards neither an order nor money.

**確認**　義務の存在、受益者の範囲、責任制限の例外、裁判所の判断を混同しない。故意等を仮定した場合は結論を再検討。

[§8.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L491-L507) ・ [§2.5(a)](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216-L232) ・ [§7.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L458-L461) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584-L612)

<a id="d21"></a>

### DISC17-0021　既存の無条件に近い許諾に任意の表を添えれば足りるか

審査用メモ　・　Issue　・　差分　／　新規7・既存比較

配布者が自主的に除外表を出せば目的を満たせるなら、新しいライセンスを増やす理由が弱い。単に表示例が便利だという理由を取り除く。

For a simple release, compare 0BSD with a voluntary inventory and the Unlicense with the same inventory. Both can carry information. Ask what breaks without a commitment by the party introducing an exception and an express patent grant of the tested scope. If nothing does, prefer the simpler option for that use.

**確認**　匿名化した現実の利用事例で、任意表示が失われた時の具体的な障害と、ACDでも解けない点を収集する。ここで挙げる設例を実績に数えない。

[§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180-L205) ・ [§2.5(a)](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216-L232) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584-L612)　[0BSD](https://opensource.org/license/0bsd) ・ [Unlicense](https://opensource.org/license/unlicense)

<a id="d22"></a>

### DISC17-0022　特許許諾つきの既存ライセンスを選ばない根拠はあるか

審査用メモ　・　Issue　・　差分　／　新規7・OSD 9

特許の明記自体は新規性を示さない。小さな関数を製品に組み込む人と、除外を伴う合流を決める人を別にして、双方の負担を比較したい。

Apache-2.0 §§3–5 cover patents, redistribution and submissions. UPL-1.0 provides patent language and a notice condition, with a route for listed Larger Works. Test whether a project actually needs a specific commitment at inclusion while an ordinary downstream distributor need not reproduce notices under the instrument. Compare the evidentiary loss that choice creates.

**確認**　特許範囲の同等性は仮定しない。UPLの表示義務は全複製又は実質部分の条件に即して扱う。既存案で満たせるなら不足を主張しない。

[§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180-L205) ・ [§4.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L294-L298) ・ [§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300-L312) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584-L612)　[Apache-2.0](https://opensource.org/license/apache-2.0) ・ [UPL-1.0](https://opensource.org/license/upl-1.0)

<a id="d23"></a>

### DISC17-0023　ソースを編集できる形で入手できることをどう示すか

審査用メモ　・　Issue　・　差分　／　OSD 2・3・4

バイナリだけの導入例では、配布の許可を示しても、利用者が修正に使う形式のソースに到達できるかは分からない。

Record the release identifier, preferred editable source, retrieval method and any reproduction cost. Check whether the source builds a modified binary and whether that binary can be distributed. The draft allows disclosure without requiring it. Verify a real distribution separately before describing it as evidence.

**確認**　実在を確認していない配布例には仮想と明記。中間生成物だけの場合や取得方法が検証できない場合は実証未了にする。

[§2.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L165-L178) ・ [§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300-L312) ・ [§1.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L58-L60)　[OSD](https://opensource.org/osd)

<a id="d24"></a>

### DISC17-0024　評価用データが独立した採用例や法務意見に数えられないか

審査用メモ　・　Issue　・　差分　／　申請情報・新規8

同一作者の設例を大量に増やしても第三者の採用実績にはならない。討議・提出対象・実際の適用・候補の四つの版に異なる証拠がある。

Keep a separate record for the named candidate, each independently verified deployment, the person submitting, the steward and contact details, and any legal review. Attach the complete plain text only after authorisation. Identify any existing identifiers accurately. State the OSD case, including 3, 5, 6 and 9. Keep the optional checker outside the instrument.

**確認**　このZIPで承認、提出、法律家の関与、外部採用を示さない。独立した証拠がない欄は未確認とし、投稿や申請を自動化しない。

[§10.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L531-L547) ・ [§10.7](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L636-L639)　[OSIの審査手続](https://opensource.org/licenses/review-process)
