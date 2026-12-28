# VARY17 の手書きの冊（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-28）／元の zip の sha256: `c09d6dd6b32c378a…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。どれを採ったかは [READINGS-A.md](READINGS-A.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

## 先に判断する24組

各案のリンク先には個別差分もあります。P1 は解釈・必要性に関する案、P2 は記録を検証しやすくする案です。1.7 草案の本文、1.4 からの変更一覧、事前に決めた判定条件と指示文には変更を加えません。

[審査手続と新規基準](https://opensource.org/licenses/review-process) ・ [OSD](https://opensource.org/osd)

### VARY17-0001　持分放棄の入口と終了時の二か所に co-owner を反映

逐条表の要約からは移転先だけが変わったように読める。他の共有者が全員適用し、非共有の被許諾者だけが未適用なら、終了要件の母集団が決め手になる。

共有持分の放棄の例外（T577・LH-140）。放棄で他の共有者に持分が移るときに限り、当該権利の他の共有者全員が各自の持分に適用するか §7.2 で拘束されるまで続く。1.6 の holder を両方で co-owner に替えた。共有の成否は適用法に残る

**確認**　1.6 の holder を広く読んだ場合と比較し、非共有の被許諾者を数えない。誰が共有者か未確定の場合は保留する。

[ACD-1.7-CLAUSE-REFERENCE-DRAFT.md L25](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-CLAUSE-REFERENCE-DRAFT.md#L25) ・ [§2.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L152-L163) ・ [§7.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L433-L452) ・ [§2.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L165-L178) ・ [ACD-1.6.txt L147-151](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.6.txt#L147-L151) ・ [CHANGES-ACD-1.7-FROM-1.6.txt L61-79](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7-FROM-1.6.txt#L61-L79)

### VARY17-0002　守秘義務のない代理保管を公開時点から外す

守秘を負わない一人にも渡せば足りるという括弧書きでは、提供者のために受け取る保管者のケースを見落とす。

守秘下の寄与について、狭い通知の期限を、当該寄与を含む提出先の素材が §10.2 の形で初めて提供される時に揃える。通知を伴う一般公開のほか、提供者のために受け取るのでも守秘義務の下で受け取るのでもない一人への交付を含む（T458・LH-139）

**確認**　本人の代理保管だけのT1では期限を切らず、寄与入りの版を適式に独立顧客へ初めて渡すT2を拾う。

[ACD-1.7-CLAUSE-REFERENCE-DRAFT.md L54](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-CLAUSE-REFERENCE-DRAFT.md#L54) ・ [§10.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L549-L578) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584-L612) ・ [ACD-1.7-UNIQUE-READING.md L25](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-UNIQUE-READING.md#L25) ・ [ACD-1.6.txt L565-570](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.6.txt#L565-L570)

### VARY17-0003　単体パッチの流出と組込み済みの提供を英語版差分で分ける

1.6 比較の material is first made available だけでは、パッチ単体の漏えいや、寄与を除いたプロジェクト公開でも期限が来るように読める。

material in confidence may place a narrower notice up to the first time anyone makes the project material available with that Contribution included, as Section 10.2 describes. On the other reading, ACD-1.6 asked for that notice by the time the material was sent, although the Dedication applied to it only from that later time. Narrower for recipients in that case only. (+3 words.)

**確認**　寄与を除いた公開と、適式に寄与を含めた最初の提供とで異なる期限を示す。送信時に本人が行う不適用表明には影響させない。

[CHANGES-ACD-1.7-FROM-1.6.txt L28](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7-FROM-1.6.txt#L28) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584-L612) ・ [§10.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L549-L578) ・ [ACD-1.7-DRAFT.txt L595-600](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L595-L600)

### VARY17-0004　起草者の表示例をSPDXの識別子規則と整合させる

既知の限界の項14は ACD-1.7 AND MIT を SPDX 式の例として掲げる。草案自身の短い識別子を SPDX 登録名と誤認し得る。別人の MIT 素材が混在する場合も切り分けたい。

Consider a Dedicator who controls the whole file and adds MIT terms to its own dedication. In SPDX 2.3 notation the example would use a local reference, `LicenseRef-ACD-1.7 AND MIT` (Annex D and Section 10 of that specification). AND denotes simultaneous compliance. Our reading of Sections 10.2, 4.1 and 7.1 gives the added terms no effect on that dedication, so the expression would misdescribe our reading (agenda 97). This example does not remove conditions imposed by an independent rightsholder on a separate component.

**確認**　ローカル参照を使い、AND が同時遵守を表すことと、作者自身の追記に関する草案の読みを区別する。独立の MIT 部品を除外しない。

[ACD-1.7.known-limits.md L105](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7.known-limits.md#L105) ・ [§10.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L531-L547) ・ [§10.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L549-L578) ・ [§6.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L397-L403) ・ [SPDX 2.3 Annex D](https://github.com/spdx/spdx-spec/blob/v2.3/chapters/SPDX-license-expressions.md) ・ [§10](https://github.com/spdx/spdx-spec/blob/v2.3/chapters/other-licensing-information-detected.md) ・ [License List](https://spdx.org/licenses/)

### VARY17-0005　送信前に提示する通知とリポジトリの識別子を分ける

同じ短い識別子でも、作品への適用通知と寄与者への事前表示では要件が違う。メール経由の投稿はテンプレートの存在から確認できない。

1.6 と同じ。組込み目的の提出には、提出場所で送信前に提出者へ献呈と特許許諾の両方を示す。討議専用の印による素材全体の除外と、非寄与の印による本人及び授権者の除外を区別する。§10.4 の識別は組み込む側が別途検討する

**確認**　識別子だけ、特許の記載なし、投稿後のみ、送信前に二事項を表示の四例を分ける。適用外素材の識別も追う。

[ACD-1.7-CLAUSE-REFERENCE-DRAFT.md L23](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-CLAUSE-REFERENCE-DRAFT.md#L23) ・ [§1.11](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L121-L135) ・ [§10.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L531-L547) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584-L612) ・ [ACD-1.7.known-limits.md L125](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7.known-limits.md#L125)

### VARY17-0006　個人の一部留保と全員への適用拒否を区別する

雇用主だけが特許を留保したときに、本人の他の付与と開発者自身の付与のどちらが失われるかを表だけでは追えない。

1.6 と同じ。提出の権限を与えた各人について別に判断する。提出時の所定の表示で一部を留保すれば、当人分は §10.4 による適用全部を留保する。他人の適用は残り得る。守秘時の §10.2 用の時点と区別する

**確認**　雇用主の留保は同社分の§10.4による適用全体、開発者の適用は別とする。提示が完全に欠けた場合は§1.11に戻る。

[ACD-1.7-CLAUSE-REFERENCE-DRAFT.md L56](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-CLAUSE-REFERENCE-DRAFT.md#L56) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584-L612) ・ [§1.11](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L121-L135) ・ [§1.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L62-L68) ・ [ACD-1.7-FIRST-CLARITY-TRIAL.md L129-136](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-FIRST-CLARITY-TRIAL.md#L129-L136)

### VARY17-0007　提出先の取込みと別フォークの採用を区別する

パッチがフォークに先に入ったとき、どの版と組み合わせるのか。支配を後から得る時点と混ぜると、後のライブラリにまで許諾が及ぶ説明になる。

1.6 と同じ。§10.4 による適用だけの場合、§2.3(a) で寄与と組み合わせる相手は、提出先の素材に初めて入った時のその素材。そこへ入らなければ提出時のその素材を使う。請求項を支配する時点は別に判定する

**確認**　本家の初回取込み、未取込み、別フォークだけの取込みを分ける。§2.3(b)の特徴由来にはこの限定を移さない。

[ACD-1.7-CLAUSE-REFERENCE-DRAFT.md L27](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-CLAUSE-REFERENCE-DRAFT.md#L27) ・ [§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180-L205) ・ [§1.7](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L90-L100) ・ [§2.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216-L255) ・ [ACD-1.7-UNIQUE-READING.md L60](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-UNIQUE-READING.md#L60)

### VARY17-0008　請求項の所有と自由に許諾できる範囲を二段で読む

所有者が先行する独占許諾のため支配を持たないとき、定義だけで全利用への特許許諾があるように読める。

1.6 と同じ。所有又は支配等による Patent Claims への該当と、§2.3 の許諾に必要な適用時以降の支配を分ける。他人に対する義務違反又は支払を伴う許諾には制約があり、§2.5(b) の約束も別に調べる

**確認**　全期間支配なしと後発支配を別に扱い、§2.5(b)の不行使を第三者の特許許諾と呼ばない。

[ACD-1.7-CLAUSE-REFERENCE-DRAFT.md L21](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-CLAUSE-REFERENCE-DRAFT.md#L21) ・ [§1.7](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L90-L100) ・ [§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180-L205) ・ [§2.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216-L255)

### VARY17-0009　分離した部品の直接許諾と受益者の範囲を区別する

受領前からの直接許諾を説明する際に、受領していない人も全員が§7.4の受益者だと言い切りやすい。

1.6 と同じ。誰が渡したかにかかわらず、適用時から本人ごとに直接許諾する旨を定める。法が受諾を求める場合の §4.2 と、受領等を挙げる §7.4 の受益者の範囲は別に読む

**確認**　複製の入手前と、派生物だけを受け取った後を分け、受諾が必要な法域では§4.2を検討する。

[ACD-1.7-CLAUSE-REFERENCE-DRAFT.md L28](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-CLAUSE-REFERENCE-DRAFT.md#L28) ・ [§2.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L207-L214) ・ [§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300-L312) ・ [§7.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L458-L461) ・ [CHANGES-ACD-1.7.txt L423-434](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L423-L434)

### VARY17-0010　管理団体への事前委託と本人の直接徴収を分ける

管理団体の取立てを防げると読むと利用者に過大な保証を与える。本人の直接徴収・委託の維持・表示の三つに分ける。

1.6 と同じ。(a) の事前委託等が当初の条件又は本人が同意せずに変わった条件で続く間は、撤回等を求めない。本人は可能な範囲で直接徴収を放棄し、対象素材への適用又は組込みの際に団体・素材・権利を同伴表示する。団体の請求権は別に残り得る

**確認**　合意なしの条件変更と本人が同意した変更の扱いを区別し、表示だけで管理団体側の請求が消えないことを示す。

[ACD-1.7-CLAUSE-REFERENCE-DRAFT.md L29](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-CLAUSE-REFERENCE-DRAFT.md#L29) ・ [§2.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216-L255) ・ [§6.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L397-L403) ・ [§8.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L491-L507) ・ [CHANGES-ACD-1.7.txt L245-251](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L245-L251)

### VARY17-0011　取得頻度の条件を取得後の実行制限から切り離す

実行サービスがコピーも渡すとき、サーバー側の約款を配布後の複製へそのまま当てると、利用者の権限を狭く説明してしまう。

1.6 と同じ。§2.5(d)・§5.1・§5.2 に関する例外。サービスの提供する Work の複製には取得頻度だけを限る条項が挙げられる。取得済みの複製を何に使えるかは §5.6 を読む。技術的な制限一般を許すとは書かない

**確認**　通常の取得回数制限とローカルの起動回数制限を対比し、実質的に拒否と同じ低い速度は未解決のまま残す。

[ACD-1.7-CLAUSE-REFERENCE-DRAFT.md L38](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-CLAUSE-REFERENCE-DRAFT.md#L38) ・ [§5.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L372-L380) ・ [§5.6](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L382-L393) ・ [§5.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L327-L331) ・ [CHANGES-ACD-1.7.txt L352-359](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L352-L359)

### VARY17-0012　虚偽の推薦に関する除外を許諾全体の終了と誤読させない

単に著者名を省く例と、著者が改変版を推薦したと偽る例とで、対象になる約束と残る権限が異なる。

1.6 と同じ。虚偽の著作・推薦等を §2.5(c)・(d) と §2.6 から外す。表示の省略だけ、又は伴っていた通知の保持は別。情報の改変は §5.2、請求等の例外は §5.4(b) も参照する。§4.1 の許諾終了事由は生じない

**確認**　§2.5(c)・(d)と§2.6を特定し、§5.2の独自の参照と§4.1の非終了を保持する。

[ACD-1.7-CLAUSE-REFERENCE-DRAFT.md L41](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-CLAUSE-REFERENCE-DRAFT.md#L41) ・ [§6.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L410-L414) ・ [§5.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L333-L345) ・ [§5.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L351-L370) ・ [§4.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L294-L298)

### VARY17-0013　T440 を四回並べる箇所を、採った四つの操作に対応させる

T458 の末尾は T440 を四回並べる。7冊目の T440 は六組あり、転送を短縮した案など不採用の二組まで現行案と混同し得る。

同じ条の T440 は 7 冊目 §274 の第 1・3・5・6 組（本文の同伴、ファイル名と区切り、§4.4 の希望、識別子の大小文字）。第 2・4 組は含めない。T458 が扱う狭い通知の期限とは別に照合する

**確認**　1.6 で前の句が各一回、1.7 で後の句が一回なのは第1・3・5・6組だけ。合計−11語。第2・4組の後の句はゼロ。

[ACD-1.7-UNIQUE-READING.md L25](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-UNIQUE-READING.md#L25) ・ [§10.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L549-L578) ・ [§10.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L531-L547) ・ [§4.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L320-L323) ・ [ACD-1.6-SEVENTH-CLARITY-TRIAL.md L348-362](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.6-SEVENTH-CLARITY-TRIAL.md#L348-L362)

### VARY17-0014　E113 の「同じ字」を将来の留保に関する約束に限定する

E113 の説明対象は将来の約束だが、節全体が同じ字との読みは T484 で there を落とした箇所と衝突する。

§3.1 第1文を同文とし、第2文は T484 で短縮したことを区別する。

**確認**　第1文の約束と第2文の信号を分け、1.6 第2文だけに there が残ることを照合する。履歴と採決は保存する。

[ACD-1.7-CHANGELIST.md L40](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-CHANGELIST.md#L40) ・ [§3.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L276-L283) ・ [§8.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L491-L507) ・ [ACD-1.6.txt L269-276](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.6.txt#L269-L276) ・ [CHANGES-ACD-1.7.txt L259-265](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L259-L265)

### VARY17-0015　試作一覧の対象を全57節と旧集計44節で区別する

冒頭の「この冊の44節」は §406〜417 と §419 の追加後に全体数として読めない。議決後の参考案と従前の42節を混ぜない。

旧集計の母数を §292〜334 と §418 の44節に限定する。

**確認**　見出しを数えると §292〜334 は43節、§406〜419 は14節。旧表の対象42節と対応する44行を区別する。

[ACD-1.7-FIRST-CLARITY-TRIAL.md L12](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-FIRST-CLARITY-TRIAL.md#L12) ・ [§2.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L152-L163) ・ [§2.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L165-L178) ・ [§7.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L463-L470) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584-L612)

### VARY17-0016　復元前の六つの短縮量と現行の語数差を並記する

各節末は戻す前の値と明記している。節の冒頭だけを拾うとT466で読点を消しただけの変更まで2語減と見える。

**採用後の語数差の補足**　各節末の注に従い、戻す前の値は履歴として残す。下表は、掲載中の前後の句だけを空白で区切り、後から前を引いた値。節ごとの元の集計との差がある六件を示す。草案全体の 5,395 語から 5,251 語への集計には加算しない。

| 試作 | 戻す前の記録 | 現在の各組の語数（前 → 後） | 掲載形の差 |
|---|---:|---|---:|
| §293 T459 | -9 | 24 → 20、42 → 43、12 → 10 | -5 |
| §295 T461 | -3 | 19 → 18 | -1 |
| §296 T462 | -3 | 41 → 39 | -2 |
| §300 T466 | -2 | 28 → 28 | 0 |
| §313 T479 | -6 | 26 → 21 | -5 |
| §325 T491 | -4 | 25 → 22 | -3 |

**確認**　42節44組を再計算し、差の出た6節の掲載形を付記。試作時の値と復元の注、全体の差−144語を残す。

[ACD-1.7-FIRST-CLARITY-TRIAL.md L14](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-FIRST-CLARITY-TRIAL.md#L14) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584-L612) ・ [§5.6](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L382-L393) ・ [§7.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L433-L452) ・ [§7.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L454-L456) ・ [§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180-L205) ・ [§5.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L351-L370) ・ [ACD-1.7-FIRST-CLARITY-TRIAL.md L689-711](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-FIRST-CLARITY-TRIAL.md#L689-L711)

### VARY17-0017　既存の無表示ライセンスで足りる例を先に固定する

作者名の表示を要求しないだけなら既存の短いライセンスで足りる可能性がある。差が生じる利用事実を先に絞りたい。

**比較する場面**　小さな変換ライブラリの作者は、利用者がクレジットを省き、有料アプリに変更版を含めることだけを望む。特許についての明示の約束は求めていない。

- [0BSD](https://opensource.org/license/0bsd) と [MIT-0](https://opensource.org/license/MIT-0) には、この用途を妨げる表示の条件は見当たらない。[Unlicense](https://opensource.org/license/unlicense) は著作権を手放す意図も示す。ここで比較を止めれば、長い規約を新設する必要は示せていない。
- 条件を一つ追加する。配布者は、ライブラリの処理から得たデータに係る特定の実施行為について、作者が支配する特許の明示の許諾を必要とする。この三本文にその明示の条項は見当たらない。黙示の許諾の有無は扱わない。
- 次に §2.3(b) の特徴由来と §1.7 の支配を実証する。処理を通しただけ、他人の特許、由来不明のいずれかならこの例は保留。表示を許容する場合は UPL と BSD+Patent の比較も残る。

**記録欄**　事例は仮想。実際の利用主体、代替を試した記録、公開可能な根拠は未取得。

**確認**　明示の特許許諾が不要な事例を新設の証拠から除き、必要な場合も具体的な請求項と対象行為が埋まるまで保留する。

[§1.7](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L90-L100) ・ [§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180-L205) ・ [§4.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L294-L298) ・ [§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300-L312) ・ [ACD-OSI-BOTTLENECKS.md L35](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-OSI-BOTTLENECKS.md#L35)

### VARY17-0018　UPLの列挙可能な装置を先に反例として試す

より大きな製品にも及ぶ特許許諾自体を独自性と呼ぶと、UPL の Larger Works を説明できない。

**置き換えの試験**　制御ソフトを既知の機器 H に提供する。提供者は H に寄与し、該当する特許の許諾権限を持つものと置く。

1. [UPL 1.0](https://opensource.org/license/UPL-1.0) の Larger Works として機器 H を lrgrwrks.txt に列挙でき、コピー等で著作権表示と許諾表示又は参照を保てるなら、まずその手段を検討する。H の存在だけでは ACD の必要性は示せない。
2. 次に、下流が未知の環境で作る出力データ R だけを比べる。R を列挙装置と即断せず、ソフトウェア又はハードウェアへの寄与に当たる根拠があるかを問う。
3. ACD 側でも R が単なるオブジェクトコードなら §1.8 の Result から外して §2.3(a) に戻す。§2.3(b) に頼るなら、使った機能そのものの由来を確かめる。

**撤回条件**　実需が H だけ、または R に至る説明が処理履歴だけなら、この比較を新設の根拠から落とす。

**確認**　装置が列挙済みか、提供者がその装置へ寄与したか、後で生じるデータと区別できるかを記録する。

[§1.8](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L102-L106) ・ [§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180-L205) ・ [§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300-L312) ・ [ACD-1.7.known-limits.md L95](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7.known-limits.md#L95)

### VARY17-0019　BSD+Patentの取込み時点に対して未採用の寄与を試す

取込み時の組合せ許諾は既存の本文にもある。未採用のパッチで差が生じるかを同じ事実で検討する。

**共通の仮定**　作者が有効な事前表示の下で、守秘なくプロジェクト P にパッチを寄与する。支配する請求項は P との想定された組合せだけで必然的に侵害される。直接適用はない。

| 事実 | [BSD+Patent](https://opensource.org/license/BSDplusPatent) の組合せの文 | 1.7 §2.3(a) と末段 |
|---|---|---|
| P が一度も取り込まない | 実際に加えた組合せが示せない | P の提出時点の姿で検討する |
| P が機能を保って取り込む | 取り込んだ時点の必要侵害を確認する | 初回取込み時点の P を使う |
| 侵害に必要な機能が初回取込み後にだけ加わる | 追加時の必要侵害がない | 寄与だけによる適用では後の版を使えない |

単体の付与、他の提供者による許諾、実際の侵害成立はこの表の外。未採用の部分を利用する経路がなければ第1行は実需の証拠にならない。

**確認**　未採用、初回取込み、後日だけ依存先が加わる三列を残し、他の単体経路を除いて比較する。

[§1.11](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L121-L135) ・ [§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180-L205) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584-L612) ・ [CHANGES-ACD-1.7.txt L162-193](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L162-L193)

### VARY17-0020　Apacheの特許終了事由を一般の訴訟と取り違えない

訴訟一般で特許許諾が終わるという比較は過大。逆に「終了なし」を権利の有効期間を超える保証と読まれる危険がある。

[Apache-2.0 §3](https://opensource.org/license/Apache-2.0) の比較対象は、その Work について付与された特許許諾。請求が作品や組み込まれた寄与による直接又は寄与侵害を主張するかを調べる。反訴等も検討対象になる。

- 取引先に未払代金を請求しただけなら、指定された特許訴訟との一致がない。この事実では差が出ない。
- 当該作品が特許を直接侵害すると利用者が反訴した場合は、同条の提訴時の終了を検討する。1.7 §4.1 は利用者の訴訟を挙げて許諾がこの文書の下で終了・縮小しないとする。
- 両方で比較可能な特許許諾が最初に存在していたことを先に置く。1.7 §2.4 は各権利の期間を定める。侵害の有無や法による失効はこの比較では決まらない。

権利者が防御的な終了条項を必要とするなら、ACD の方が不向きな選択肢にもなる。

**確認**　通常の売掛金訴訟と対象作品の特許侵害を主張する反訴を区別する。権利の満了を両方の評価から外す。

[§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180-L205) ・ [§2.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L207-L214) ・ [§4.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L294-L298) ・ [ACD-OSI-BOTTLENECKS.md L35](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-OSI-BOTTLENECKS.md#L35)

### VARY17-0021　代替ライセンスを併記した場合に利益だけを合算しない

MIT-0 と Apache-2.0 の選択肢を用意すれば、無表示と明示の特許許諾の両方が当然にそろうか。

**対照**　同じ権利者が同じコードを [MIT-0](https://opensource.org/license/MIT-0) と [Apache-2.0](https://opensource.org/license/Apache-2.0) で提供できると仮定。利用者は変更したファイルを無表示で再配布し、同時に受ける特許許諾を明示の文言で説明したい。

- OR の枝ごとに、許諾の出所、再配布時の条件、特許訴訟の効果を記録する。MIT-0 の枝だけを選んだことから Apache §3 が独立して使えると推定しない。
- AND で同時遵守を表すなら、Apache §4 の配布条件の扱いを明示する。表示条件が消えるという説明には別の根拠が要る。
- 権利者が独立の特許許諾を無条件に付けられる場合は、その方法で要求が満たせるかも試す。OSI に例外単体を提出する前提は置かない。

**反証**　独立の許諾で当事者が困っていないなら、新設の必要を裏付ける実例に数えない。

**確認**　選択、同時遵守、別途の独立した特許許諾を区別する。自由に組み合わせられるとする根拠があれば再評価する。

[§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180-L205) ・ [§4.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L294-L298) ・ [§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300-L312) ・ [SPDX 2.3 Annex D](https://github.com/spdx/spdx-spec/blob/v2.3/chapters/SPDX-license-expressions.md) ・ [§10](https://github.com/spdx/spdx-spec/blob/v2.3/chapters/other-licensing-information-detected.md) ・ [License List](https://spdx.org/licenses/)

### VARY17-0022　改変して配る権限を同じ条件での再配布まで追う

派生物を作る動詞だけでは OSD 3 の再配布の答えが欠ける。集合物全体と第三者の部品を分けて扱いたい。

**判定課題**　受領者が変更したソースを同一条件で公開し、同じ版のバイナリにも独立した別製品を同梱する。

1. §2.2 の広い冒頭と列挙、§1.12 の例示の扱い、§4.3 の配布条件の選択を順に読む。改変版の作成と頒布の双方を挙げる。§4.2 がソース開示を義務付けないことと、配布例に実際のソース入手手段があるかは別に記録する。
2. §2.2 の後段で配布対象に使う adaptation と derivative / collective works が完全に重なるかは既知の論点 E94。§4.3 は集合物を明記する。語がずれた場合に冒頭の許諾で足りるかを反対側から読む。
3. 別製品自体への条件付けを強制しないことと、改変者自身も献呈者となった範囲で §5.1 が働くことを区別する。混在部分の第三者条件には §6.1 も確認する。

同一条件で再配布できない具体的な派生物が残ったら、OSD 3 の肯定を保留して本文の検討に戻す。

**確認**　改変ソース、コンパイル後の改変版、独立ライブラリの同梱を区別する。§2.2 の adaptation の割れも開示する。

[§1.12](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L137-L145) ・ [§2.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L165-L178) ・ [§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300-L312) ・ [§4.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L314-L318) ・ [§5.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L327-L331) ・ [§6.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L397-L403) ・ [§9.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L511-L517) ・ [ACD-1.7.known-limits.md L93](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7.known-limits.md#L93) ・ [ACD-1.7-FIRST-CLARITY-TRIAL.md L557-568](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-FIRST-CLARITY-TRIAL.md#L557-L568)

### VARY17-0023　後から権利を取得した者の有償配布を二つの読みで検証する

元の献呈者は複製代金を請求できても、承継人が約束だけを引き継ぐ読みだと差が生じる。別経路で無償取得できることだけでは、本人が売れるかに答えていない。

**同じ販売を三人で比較**　独立ソフトを集めた媒体の一つとして Work の複製を有償配布。代金は媒体と複製の提供だけに合意したもの。実行許可の対価はゼロ。

| 販売者 | 分析の出発点 |
|---|---|
| 一般の再配布者 | §4.3 の条件選択を確認。独立に適用せず §7.2 にも該当しない |
| 献呈者 | §5.1 と §5.4(c) を併読。本人が提供する複製の代金を切り分ける |
| 権利を取得した承継人 | §1.3 により承継だけで献呈者にはならない。§7.2 が及ぶ範囲で例外も付いてくるかが問題 |

読みAは例外込みの約束を承継する。読みBは文中で献呈者と名指した例外を承継人には使わせない。後者が実際に販売を妨げるなら、他の人から入手できる事実だけで OSD 1 の any party への回答を終えない。例外の承継に関する法的評価を求める。

**確認**　同額で販売する三者を比較し、承継人に制限が及ぶ読みを未解決として残す。

[§1.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L62-L68) ・ [§4.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L294-L298) ・ [§5.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L327-L331) ・ [§5.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L351-L370) ・ [§7.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L433-L452) ・ [§9.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L511-L517) ・ [ACD-1.7.known-limits.md L42](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7.known-limits.md#L42) ・ [CHANGES-ACD-1.7.txt L402-422](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L402-L422)

### VARY17-0024　必要性を検証する独立利用者の記録を空欄のまま渡す

仮想事例、所有者自身の採用、独立した利用者の実績が同一欄だと新ライセンスの需要を過大評価する。

**未記入の記録票。外部照会や採用実績を示すものではない。**

| 確認項目 | 記録 |
|---|---|
| 実際のソフト、公開版、入手できるソースと配布形態 | 未取得 |
| 所有者と独立した利用主体か、役割の確認 | 未確認 |
| 試した既存ライセンス、採用できなかった条項、実際に止まった行為 | 未取得 |
| §2.3 の対象行為、支配、特徴由来について公開可能な証拠 | 未取得 |
| 条件付きの代替や個別許諾で足りるか | 未判定 |
| 第三者が検証できる記録と引用への同意 | 未取得 |
| 誰がどの版のどの箇所を法的にレビューしたか | 草案L14では法的レビューなし。変更時に再確認 |
| 提出担当の自然人、管理者の連絡先、質問に応答する担当 | 未記入 |

独立採用件数に作業用の下限を置かない。未取得の欄を仮想データで埋めない。提出版を選ぶ際は OSD 全項と特に 3・5・6・9、近い承認済みライセンスとの比較、法的レビュー歴、実際の利用例を版ごとに照合する。

**確認**　第三者が実際に既存案で困った証拠がないときは未取得のままにする。利用者の承諾、法的レビュー歴、提出者の身元を別々に扱う。

[§1.7](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L90-L100) ・ [§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180-L205) ・ [§4.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L294-L298) ・ [§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300-L312) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584-L612) ・ [ACD-1.7-DRAFT.txt L12-20](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L12-L20) ・ [ACD-OSI-BOTTLENECKS.md L35-39](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-OSI-BOTTLENECKS.md#L35-L39)
