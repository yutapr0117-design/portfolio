# ORDER17B の手書きの冊 2/3（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-28）／元の zip の sha256: `6008de3e63bb63bd…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。元の文書の中の番号は `ORDER17-NNNN` で、前に受けた別の zip と重なる。この置き場では `ORDER17B` と呼ぶ。どれを採ったかは [READINGS-A.md](READINGS-A.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

### ORDER17-0028　出願の移転と登録後の請求項

出荷時までに、定義上のPatent Claimを追跡対象に入れるか。

譲渡後の出願について献呈者に支配はなく、買戻しまで成立特許も保有しない。出願を取得した時点では単独所有。

A 献呈する　／　B 出願を取得　／　C 出願を第三者に移す　／　D その出願から特許が成立　／　E 成立した特許を買い戻す　／　F 製品の出荷

前提の順序　B→C、C→D、D→E。矢印は前後関係を示す。同時発生を除く。

甲　適用後に出願を保有した経路と、成立後に特許自体を保有した経路を追う。いずれも適用後に判定する。

乙　成立後の特許自体の保有だけを追う。

着眼語　“later granted on an application”　／　[変更一覧 1.7-7](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L68)

完了条件　甲と乙の答えが違う並びを特定し、次の限界を明示する。権利発生前の補償、登録後に許諾できたか、§2.5(b)の約束を別欄に残す。

新規基準3　｜　[§1.7](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L90)・[§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180)・[§7.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L463)

英語の説明案を内部メモに記録する。

> List the application chain before testing control of an issued claim. Being a Patent Claim alone does not answer the licensing question.

ORDER17-0435 の例　A→C、A→F が追加で分かるとき

- 両方とも該当せず　A → B → C → F → D → E
- 甲のみ該当　A → B → C → D → F → E
- 両方とも該当　A → B → C → D → E → F

確認する記録　出願移転の履歴、登録公報、買戻し証書、出荷台帳

留保　権利発生前の補償、登録後に許諾できたか、§2.5(b)の約束を別欄に残す。

関連試験　ORDER17-0435 〜 ORDER17-0455。甲乙は比較仮説で、両方が同等に妥当との評価を含まない。

### ORDER17-0029　上流の同意と再許諾の空白

複製までに§2.2の無条件で再許諾できる機会が成立したか。

許諾期間中、同意と支払免除が共に必要で、両者とも有効になった後は終了まで撤回されない。上流からの直接許諾は仮定しない。

A 献呈する　／　B 上流ライセンスを取得　／　C 再許諾への同意が発効　／　D 第三者への支払が不要になる　／　E 上流ライセンスが終了　／　F 下流が複製

前提の順序　B→E。矢印は前後関係を示す。同時発生を除く。

甲　献呈、取得、同意、支払免除の全てが終了と複製より早ければ拾う。

乙　複製時に上流ライセンスも有効な場合だけ拾う。

着眼語　“when Section 2.2 first reaches that right”　／　[変更一覧 1.7-16](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L146)

完了条件　甲と乙の答えが違う並びを特定し、次の限界を明示する。存続と過去の行為への遡及は準拠法に残す。条件付きでのみ許される再許諾を同一扱いしない。

OSD 7　｜　[§2.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L165)・[§1.6](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L80)・[§2.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L207)

英語の説明案を内部メモに記録する。

> Record the first point at which the upstream licence allowed the grant without payment or breach. Ask separately whether a grant survives termination.

ORDER17-0456 の例　A→C、A→D、C→F、D→F、E→F が追加で分かるとき

- 両方とも該当せず　A → B → C → E → D → F
- 甲のみ該当　A → B → C → D → E → F

確認する記録　元契約、同意記録、料金免除、終了通知、複製ログ

留保　存続と過去の行為への遡及は準拠法に残す。条件付きでのみ許される再許諾を同一扱いしない。

関連試験　ORDER17-0456 〜 ORDER17-0564。甲乙は比較仮説で、両方が同等に妥当との評価を含まない。

### ORDER17-0030　特許権者への協力と契約改定

献呈後に行う今回の提供について旧契約の例外を使う根拠があるか。

献呈者は権利行使できるが特許を所有しない。契約による履行期は請求後に義務が有効な時。法令の強制はなく、他の支援はない。

A 献呈する　／　B 旧契約を締結　／　C 技術資料の提出義務を追加　／　D 提出義務を廃止　／　E 権利者が資料を請求　／　F 献呈者が資料を提供

前提の順序　B→C、C→D、E→F。矢印は前後関係を示す。同時発生を除く。

甲　献呈時点と提供時点の両方で同じ義務があったかを問う。

乙　締結だけが献呈より早ければ後から増えた義務も拾う。

着眼語　“as that contract stood when the Dedicator applied”　／　[変更一覧 1.7-21](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L201)

完了条件　甲と乙の答えが違う並びを特定し、次の限界を明示する。契約上必要な範囲を超える資料、法令による強制、責任制限の例外を同じ判定に含めない。

新規基準6　｜　[§2.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216)・[§8.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L491)・[§1.7](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L90)

英語の説明案を内部メモに記録する。

> Compare the specific assistance given with the duty in the contract as it stood on dedication and with the live duty at performance.

ORDER17-0565 の例　A→F、B→A、F→D が追加で分かるとき

- 両方とも該当せず　B → A → E → F → C → D
- 乙のみ該当　B → A → C → E → F → D
- 両方とも該当　B → C → A → E → F → D

確認する記録　契約原本、変更合意、権利者の請求と提供の記録

留保　契約上必要な範囲を超える資料、法令による強制、責任制限の例外を同じ判定に含めない。

関連試験　ORDER17-0565 〜 ORDER17-0599。甲乙は比較仮説で、両方が同等に妥当との評価を含まない。

### ORDER17-0031　管理団体への委託と合意変更

点検時に委託の維持について§2.5(a)の例外を援用する余地があるか。

CとDは別々の条件変更。委託時の条件からの合意変更は撤回されず、変更した部分は対象の権利に関係する。

A 献呈する　／　B 権利を管理団体に委託　／　C 本人の合意なく約款が変わる　／　D 本人の同意で条件を変更　／　E 委託を終了　／　F 団体からの請求を点検

前提の順序　B→C、B→D、C→E、D→E。矢印は前後関係を示す。同時発生を除く。

甲　献呈前の委託であり、点検時まで本人が変更に同意していないことを求める。

乙　献呈前の委託が継続中なら変更経緯を問わない。

着眼語　“as later changed without the Dedicator's agreement”　／　[変更一覧 1.7-21](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L201)

完了条件　甲と乙の答えが違う並びを特定し、次の限界を明示する。合意が献呈前のものでも原約款に含めない仮定。then agreed が指す日には別の読みがあり得る。§3.1の留保は判定外。

新規基準6　｜　[§2.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216)・[§3.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L276)・[§8.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L491)

英語の説明案を内部メモに記録する。

> Separate a unilateral tariff change from a change the Dedicator accepted. Preserve the disclosure and direct-collection checks in either case.

ORDER17-0600 の例　A→D、B→A、F→E が追加で分かるとき

- 両方とも該当せず　B → C → F → A → D → E
- 乙のみ該当　B → A → C → D → F → E
- 両方とも該当　B → A → C → F → D → E

確認する記録　委託契約、変更履歴、同意の記録、終了日

留保　合意が献呈前のものでも原約款に含めない仮定。then agreed が指す日には別の読みがあり得る。§3.1の留保は判定外。

関連試験　ORDER17-0600 〜 ORDER17-0629。甲乙は比較仮説で、両方が同等に妥当との評価を含まない。

### ORDER17-0032　以前の独占許諾と新たな支援

監査までに許可または支援を献呈後の行為として精査するか。

利用だけを理由とする§2.5(d)の請求で、他の例外はない。期間終了後の支援はこの検査から外す。

A 献呈する　／　B 独占的な権利行使を許可　／　C 独占期間が終了　／　D 許諾先が利用者へ請求　／　E 献呈者が請求を支援　／　F 対応を監査

前提の順序　B→D、D→C、D→E、E→F。矢印は前後関係を示す。同時発生を除く。

甲　新規の授権か有効期間内の新規の支援だけを拾う。

乙　献呈後にも授権期間が続けば、それだけで拾う。

着眼語　“that another person holds through the Dedicator”　／　[変更一覧 1.7-22](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L224)

完了条件　甲と乙の答えが違う並びを特定し、次の限界を明示する。既存許諾の存続自体を違反と扱うかは未確定。第三者の請求が当然消滅するという説明には使わない。

新規基準3　｜　[§2.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216)・[§6.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L416)・[§7.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L433)

英語の説明案を内部メモに記録する。

> Test a fresh authorisation or assistance independently of an earlier exclusive licence that merely remains in force.

ORDER17-0630 の例　A→C、E→C が追加で分かるとき

- 両方とも該当せず　B → D → E → F → A → C
- 乙のみ該当　B → D → E → A → C → F
- 両方とも該当　A → B → D → E → C → F

確認する記録　独占許諾書、対象請求、支援依頼と応答、期間満了日

留保　既存許諾の存続自体を違反と扱うかは未確定。第三者の請求が当然消滅するという説明には使わない。

関連試験　ORDER17-0630 〜 ORDER17-0669。甲乙は比較仮説で、両方が同等に妥当との評価を含まない。

### ORDER17-0033　独占ライセンシーの回収権

確認時に現役の独占ライセンシーを§7.2(b)で特定する根拠があるか。

確認する相手は譲受人でも承継人でもなく、独占許諾だけを受ける。CとDは別日に発生し終了まで残る。

A 献呈する　／　B 独占許諾が始まる　／　C 差止めの行使権を得る　／　D 第三者から賠償を回収する権限を得る　／　E 独占許諾が終了　／　F 係争相手を確認

前提の順序　B→C、B→D、C→E、D→E。矢印は前後関係を示す。同時発生を除く。

甲　献呈後の独占許諾で行使権か回収権が生じたことを求める。

乙　行使権だけを認め、回収権だけの期間を落とす。

着眼語　“or recover for its infringement against others”　／　[変更一覧 1.7-48](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L412)

完了条件　甲と乙の答えが違う並びを特定し、次の限界を明示する。独占の終了後も既発生の拘束が残るかは別問題。担保権者に回収権の基準を転用しない。

新規基準3　｜　[§7.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L433)・[§7.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L463)・[§1.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L62)

英語の説明案を内部メモに記録する。

> For an exclusive licensee, test the power to recover as well as the power to enforce. Record when each began.

ORDER17-0670 の例　A→B、F→E が追加で分かるとき

- 両方とも該当せず　A → B → F → C → D → E
- 甲のみ該当　A → B → D → F → C → E
- 両方とも該当　A → B → C → D → F → E

確認する記録　独占許諾書、差止め権限、回収条項、失効日

留保　独占の終了後も既発生の拘束が残るかは別問題。担保権者に回収権の基準を転用しない。

関連試験　ORDER17-0670 〜 ORDER17-0683。甲乙は比較仮説で、両方が同等に妥当との評価を含まない。

### ORDER17-0034　合併と自社特許の追加適用

輸入までに存続会社の独自特許について許諾できる期間があったか。

存続会社の特許は第三者から取得し保有中は自由に許諾できる。組合せ等の要件を満たし、Dは権限ある独立の適用。

A 元会社が献呈　／　B 存続会社が元会社を吸収　／　C 存続会社が独自特許を取得　／　D 存続会社が同じ作品に自ら適用　／　E 存続会社が独自特許を売却　／　F 製品の輸入

前提の順序　A→B、C→E。矢印は前後関係を示す。同時発生を除く。

甲　存続会社が自ら適用した後の権限だけを数える。

乙　吸収だけでも存続会社が新たな献呈者になると扱う。

着眼語　“Neither succession to the Dedicator”　／　[変更一覧 1.7-47](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L402)

完了条件　甲と乙の答えが違う並びを特定し、次の限界を明示する。合併元から取得した資産は別に追跡する。Dが単なる旧表示の転記なら再現条件を満たさない。

新規基準1　｜　[§1.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L62)・[§7.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L433)・[§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180)

英語の説明案を内部メモに記録する。

> Record the surviving company’s own act of dedication, if any, separately from the merger and trace its own patents from that act.

ORDER17-0684 の例　B→D、C→F、D→E が追加で分かるとき

- 両方とも該当せず　A → C → F → B → D → E
- 乙のみ該当　A → B → C → F → D → E
- 両方とも該当　A → B → C → D → E → F

確認する記録　合併契約、独自特許の取得・売却、存続会社自身の適用記録

留保　合併元から取得した資産は別に追跡する。Dが単なる旧表示の転記なら再現条件を満たさない。

関連試験　ORDER17-0684 〜 ORDER17-0792。甲乙は比較仮説で、両方が同等に妥当との評価を含まない。

### ORDER17-0035　担保の回収権と行使権

調査時点で担保の条項にある行使権限まで発生したか。

担保権者に独占許諾も権利移転もない。Cは侵害による金銭の回収だけを認め、Dまで本人の行使を許さない設定。

A 献呈する　／　B 担保設定　／　C 債権回収だけの権限が発生　／　D 対象権利自体を行使可能になる　／　E 担保を抹消　／　F 現役の担保権者を調べる

前提の順序　B→C、B→D、C→E、D→E。矢印は前後関係を示す。同時発生を除く。

甲　担保の分岐ではDを待つ。

乙　独占許諾と同じくCでも満たすとみなす。

着眼語　“a security interest in it is granted”　／　[変更一覧 1.7-48](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L412)

完了条件　甲と乙の答えが違う並びを特定し、次の限界を明示する。同じ人が独占許諾を受けている場合や、回収自体が権利行使に当たる場合を切り離す。

新規基準4　｜　[§7.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L433)・[§7.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L463)・[§2.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216)

英語の説明案を内部メモに記録する。

> In the security-interest branch, check entitlement to enforce the right itself. Keep the recovery alternative in the exclusive-licence branch.

ORDER17-0793 の例　A→B、F→E が追加で分かるとき

- 両方とも該当せず　A → B → F → C → D → E
- 乙のみ該当　A → B → C → F → D → E
- 両方とも該当　A → B → C → D → F → E

確認する記録　担保契約、回収委任、行使通知、抹消証書

留保　同じ人が独占許諾を受けている場合や、回収自体が権利行使に当たる場合を切り離す。

関連試験　ORDER17-0793 〜 ORDER17-0806。甲乙は比較仮説で、両方が同等に妥当との評価を含まない。

### ORDER17-0036　事前表示と二段階の送信

§1.11の事前表示と投稿先の条件を共に満たすか。

送信の場所で同じ利用者がAを読む。切替期間だけ別条件が投稿に優先し、単なる事務条項ではない。利用者の留保はなく、同時刻の操作は除く。

A 送信元の画面で完全な告知を表示　／　B 利用者が内容を確定して送信　／　C サーバーが受領　／　D 送信後も開いた画面を閉じる　／　E 同じ画面で別条件への切替が発効　／　F 切替が終了

前提の順序　B→C、B→D、A→D、E→F。矢印は前後関係を示す。同時発生を除く。

甲　利用者が送信を確定したBで両要件を見る。

乙　受信側の記録Cで両要件を見る。

着眼語　“before it is submitted”　／　[変更一覧 1.7-10](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L91)

完了条件　甲と乙の答えが違う並びを特定し、次の限界を明示する。送信後にも取消可能なキューではBが提出か要確認。告知には献呈と特許許諾の両方が必要。

新規基準6　｜　[§1.11](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L121)・[§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584)・[§5.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L351)

英語の説明案を内部メモに記録する。

> For queued submissions, record what the submitter saw before committing the send and which terms applied then. Retain the server receipt separately.

ORDER17-0807 の例　A→C、B→E、C→F が追加で分かるとき

- 両方とも該当せず　B → A → D → E → C → F
- 乙のみ該当　B → A → C → D → E → F
- 甲のみ該当　A → B → D → E → C → F
- 両方とも該当　A → B → C → D → E → F

確認する記録　画面表示イベント、送信確定、受信時刻、規約の適用履歴

留保　送信後にも取消可能なキューではBが提出か要確認。告知には献呈と特許許諾の両方が必要。

関連試験　ORDER17-0807 〜 ORDER17-0915。甲乙は比較仮説で、両方が同等に妥当との評価を含まない。

### ORDER17-0037　代理受領と守秘終了の間の交付

一般公開よりも先に、私的な交付自体が直接適用の経路になるか。

献呈者本人が所定の表示を付けて交付する。Eの時点で代理人なら本人のために受領し、守秘中なら受領にも守秘が及ぶ。F以外に公表はない。

A 代理権の始期　／　B 代理権の終期　／　C 守秘の始期　／　D 守秘の終期　／　E 表示付きの私的交付　／　F 一般公開

前提の順序　A→B、C→D。矢印は前後関係を示す。同時発生を除く。

甲　守秘と代理受領が共になく、交付が公開より早いことを求める。

乙　守秘だけを確認し代理関係を落とす。

着眼語　“neither on that person's behalf”　／　[変更一覧 1.7-59](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L499)

完了条件　甲と乙の答えが違う並びを特定し、次の限界を明示する。代理契約が存在するだけでは不足。実際に誰のために当該複製を受けたかが問題になる。

OSD 7　｜　[§10.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L549)・[§1.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L62)・[§2.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L207)

英語の説明案を内部メモに記録する。

> For the first private delivery, check whose behalf the recipient acted on as well as any duty of confidence. A later public release is a separate event.

ORDER17-0916 の例　A→E、B→C、E→F、E→D が追加で分かるとき

- 両方とも該当せず　A → B → C → E → D → F
- 乙のみ該当　A → E → B → C → D → F
- 両方とも該当　A → B → E → C → D → F

確認する記録　委任状、守秘期間、引渡し控え、公開日

留保　代理契約が存在するだけでは不足。実際に誰のために当該複製を受けたかが問題になる。

関連試験　ORDER17-0916 〜 ORDER17-1024。甲乙は比較仮説で、両方が同等に妥当との評価を含まない。

### ORDER17-0038　受益者としての取得と直接許諾

検討時に§7.4が名指す受領または取得の記録があるか。

Bでは依頼者に何も渡らず、Dはその処理の結果。C・Eは別経路から届く。適用前に同じ物を受領した者も取得歴に含める仮説を置く。

A 献呈する　／　B 遠隔で処理だけを依頼　／　C 原作の写しを受領　／　D 処理結果を受領　／　E §2.3の行為で作った物を間接取得　／　F 約束への依拠を検討

前提の順序　B→D。矢印は前後関係を示す。同時発生を除く。

甲　献呈後の確認時点でC、D、Eのどれかを要する。

乙　遠隔依頼Bだけでも受領に数える。

着眼語　“Anyone receiving Covered Material”　／　[変更一覧 1.7-49](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L423)

完了条件　甲と乙の答えが違う並びを特定し、次の限界を明示する。受益者としての請求可能性は各法域に残る。受領がないだけで§2.4の直接許諾を否定しない。

OSD 7　｜　[§7.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L458)・[§2.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L207)・[§1.13](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L147)

英語の説明案を内部メモに記録する。

> Track receipt of material or acquisition of a qualifying thing independently of holding a direct licence. A remote request alone does not document receipt.

ORDER17-1025 の例　A→C、B→F、C→D、F→E が追加で分かるとき

- 両方とも該当せず　B → F → A → C → D → E
- 乙のみ該当　A → B → F → C → D → E
- 両方とも該当　A → B → C → D → F → E

確認する記録　サービス依頼、コピー取得、結果返却、間接取得の各伝票

留保　受益者としての請求可能性は各法域に残る。受領がないだけで§2.4の直接許諾を否定しない。

関連試験　ORDER17-1025 〜 ORDER17-1133。甲乙は比較仮説で、両方が同等に妥当との評価を含まない。

### ORDER17-0039　異なる提案と承諾の機会

権利の期間内に少なくとも一度、承諾の候補となる行為があるか。

承諾が必要で、対象期間内の複製・翻訳・明示の意思表示がそれぞれ承諾となり得ると仮定。別条件は合意されず、期間の復活もない。

A 献呈する　／　B 利用者が異なる条件を提案　／　C 利用者が複製　／　D 利用者が翻訳　／　E 当該権利の期間が終了　／　F 利用者が明示の承諾を送付

前提の順序　A→B、A→E。矢印は前後関係を示す。同時発生を除く。

甲　異条件の提案で申込みは失われない。

乙　異条件の提案で新しい承諾の機会が終わると仮定する。

着眼語　“A response that proposes different terms”　／　[変更一覧 1.7-30](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L292)

完了条件　甲と乙の答えが違う並びを特定し、次の限界を明示する。現地法でその行為が承諾となるかは判定しない。無承諾で成り立つ場合に手順を要求しない。

OSD 7　｜　[§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300)・[§2.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L207)・[§7.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L428)

英語の説明案を内部メモに記録する。

> Record a permitted act that may accept the offer even after a counterproposal. Check the term of the relevant right independently.

ORDER17-1134 の例　B→F、C→E、D→A、C→B が追加で分かるとき

- 両方とも該当せず　C → D → A → B → E → F
- 甲のみ該当　C → D → A → B → F → E
- 両方とも該当　D → A → C → B → E → F

確認する記録　送信した提案、作業履歴、期間満了、意思表示の記録

留保　現地法でその行為が承諾となるかは判定しない。無承諾で成り立つ場合に手順を要求しない。

関連試験　ORDER17-1134 〜 ORDER17-1242。甲乙は比較仮説で、両方が同等に妥当との評価を含まない。

### ORDER17-0040　登録署名と身元の公開歴

署名の判断時に実名公開が必要で、既に本人が公表したと扱えるか。

登録に文書が必要であり、署名すれば当該実名が公表される期間だけを調べる。C以外の公表は第三者によるもの。

A 許諾が成立　／　B 登録機関の実名公開要件が発効　／　C 献呈者が自ら同じ実名を公開　／　D 費用負担付きで署名を請求　／　E 署名の可否を判断　／　F 公開要件が終了

前提の順序　A→D、D→E、B→F。矢印は前後関係を示す。同時発生を除く。

甲　署名を判断する時点までの本人による公表を数える。

乙　請求日までの本人による公表だけを数える。

着眼語　“has not already disclosed publicly”　／　[変更一覧 1.7-52](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L441)

完了条件　甲と乙の答えが違う並びを特定し、次の限界を明示する。判断日と署名日が同じとする。非公開の登録手続、署名命令と損害賠償の区別を維持する。

新規基準6　｜　[§7.6](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L472)・[§8.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L491)・[§2.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L207)

英語の説明案を内部メモに記録する。

> If signing makes an identity public, record what the Dedicator had disclosed at the request and what changed by signing. Flag a difference for review.

ORDER17-1243 の例　E→F、C→B が追加で分かるとき

- 両方とも該当せず　A → C → D → E → B → F
- 甲のみ該当　A → D → C → B → E → F
- 両方とも該当　A → C → B → D → E → F

確認する記録　登録要件の施行・終了日、請求控え、本人の公表履歴

留保　判断日と署名日が同じとする。非公開の登録手続、署名命令と損害賠償の区別を維持する。

関連試験　ORDER17-1243 〜 ORDER17-1270。甲乙は比較仮説で、両方が同等に妥当との評価を含まない。

### ORDER17-0041　共有持分の例外が終わる条件

照会までに全共有者の参加を理由に持分の例外が終わると読めるか。

放棄すると別の共有者に移る持分を想定する。他の共有者はXとYだけで、§7.2による代替の拘束はない。利用者は共有者ではない。

A 本人が持分を献呈　／　B 共同所有者Xが献呈　／　C 共同所有者Yが献呈　／　D 非独占の利用者が許諾を取得　／　E その許諾が終了　／　F 持分の状態を照会

前提の順序　D→E。矢印は前後関係を示す。同時発生を除く。

甲　共有者本人、X、Yが揃えばよい。

乙　現役の非独占利用者まで同じ手続が必要とする。

着眼語　“every other co-owner of that right”　／　[変更一覧 1.7-15](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L138)

完了条件　甲と乙の答えが違う並びを特定し、次の限界を明示する。共同で独占権を取得した人の法的地位は留保する。§2.2の許諾と放棄の成否を混ぜない。

新規基準3　｜　[§2.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L152)・[§7.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L433)・[§2.7](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L267)

英語の説明案を内部メモに記録する。

> List co-owners of the specific right before testing participation. A non-exclusive permission alone does not add a co-owner in this example.

ORDER17-1271 の例　A→B、B→D、C→F、F→E が追加で分かるとき

- 両方とも該当せず　A → C → F → B → D → E
- 甲のみ該当　A → B → C → D → F → E
- 両方とも該当　A → B → C → F → D → E

確認する記録　共有者ごとの持分台帳、適用日、利用許諾期間

留保　共同で独占権を取得した人の法的地位は留保する。§2.2の許諾と放棄の成否を混ぜない。

関連試験　ORDER17-1271 〜 ORDER17-1378。甲乙は比較仮説で、両方が同等に妥当との評価を含まない。

### ORDER17-0042　版番号を再利用する主体

Fで管理者の地位と正式版の未使用条件が揃うか。

C・D・Eは各時点の管理者による記録で、Fは最初の後継者による発表。番号と識別子は片方だけの既使用でも止める保守的な案で比較する。

A 最初の管理者が後継に地位を譲渡　／　B 後継が次の管理者に地位を譲渡　／　C 同じ番号の明示的な草案を公開　／　D 既存の正式版で同じ番号を使用　／　E 既存の正式版で同じ識別子を使用　／　F 後継が変更版を公開

前提の順序　A→B。矢印は前後関係を示す。同時発生を除く。

甲　明示された草案での使用を除いて確認する。

乙　草案での使用も番号を消費すると読む。

着眼語　“other than a draft identified as such”　／　[効果変更なしの一覧](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L552)

完了条件　甲と乙の答えが違う並びを特定し、次の限界を明示する。番号と識別子の組としての再利用が問題なのかは別に検討する。作品の改変・配布には転用しない。

新規基準1　｜　[§10.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L614)・[§10.6](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L632)・[§10.7](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L636)

英語の説明案を内部メモに記録する。

> Check the publisher’s role at publication and distinguish a labelled draft from an earlier release. Flag reuse of only one component for separate review.

ORDER17-1379 の例　A→F、B→E、C→B、F→D が追加で分かるとき

- 両方とも該当せず　A → C → B → E → F → D
- 甲のみ該当　A → C → F → B → D → E
- 両方とも該当　A → F → C → B → D → E

確認する記録　地位の譲渡記録、版の台帳、草案表示、発表記録

留保　番号と識別子の組としての再利用が問題なのかは別に検討する。作品の改変・配布には転用しない。

関連試験　ORDER17-1379 〜 ORDER17-1486。甲乙は比較仮説で、両方が同等に妥当との評価を含まない。

### ORDER17-0043　別々に追加した素材と委託の基準日

点検までに、追加ファイルへの独立適用時点で有効な事前委託が存在したか。

追加ファイルの権利だけが委託対象で、期間中に契約変更はない。適用の瞬間に有効な事前委託について表示を調べ、収録時の表示義務は別にする。

A 本体を献呈　／　B 追加ファイルに独立に適用　／　C 追加ファイルの権利を団体に委託　／　D 追加ファイルを本体に収録　／　E 委託が終了　／　F 追加ファイルの表示を点検

前提の順序　A→D、B→D、C→E、A→F。矢印は前後関係を示す。同時発生を除く。

甲　追加ファイルの適用日を基準とする。

乙　本体の適用日を追加ファイルにも転用する。

着眼語　“the time the Dedicator applied it to that material”　／　[変更一覧 1.7-23](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L245)

完了条件　甲と乙の答えが違う並びを特定し、次の限界を明示する。本体の日付がまだ来ていない時点での比較を避ける。終了済みの委託まで表示が必要かは保留する。

新規基準6　｜　[§1.12](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L137)・[§2.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216)・[§1.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L62)

英語の説明案を内部メモに記録する。

> Record the application time for the material whose right was entrusted. Keep a separate row for later inclusion in a larger work.

ORDER17-1487 の例　B→F、C→A、C→B が追加で分かるとき

- 両方とも該当せず　C → E → A → B → D → F
- 乙のみ該当　C → A → E → B → D → F
- 甲のみ該当　C → B → E → A → D → F
- 両方とも該当　C → A → B → D → E → F

確認する記録　本体と追加ファイルの適用記録、委託期間、同梱表示

留保　本体の日付がまだ来ていない時点での比較を避ける。終了済みの委託まで表示が必要かは保留する。

関連試験　ORDER17-1487 〜 ORDER17-1586。甲乙は比較仮説で、両方が同等に妥当との評価を含まない。

### ORDER17-0044　留保を撤回する権限の後日取得

監査までに留保の存在と撤回権限が献呈後に重なる機会があったか。

留保は管理者が独立に設定し、献呈者に設定の責任はない。Eは元の設定期間の末日で、撤回の法的効力や技術的反映は問わない。

A 献呈する　／　B 管理者が留保を設定　／　C 献呈者が撤回権限を取得　／　D 撤回権限を失う　／　E 設定が自動失効　／　F 監査を行う

前提の順序　C→D、B→E。矢印は前後関係を示す。同時発生を除く。

甲　献呈時または以後に撤回できた期間を探す。

乙　献呈時の権限と設定だけで固定する。

着眼語　“has the power to withdraw, whenever made”　／　[変更一覧 1.7-25](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L259)

完了条件　甲と乙の答えが違う並びを特定し、次の限界を明示する。留保が有効に消えたかを機械判定しない。献呈者自身による新しい留保と、第三者による設定を分ける。

新規基準3　｜　[§3.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L276)・[§1.10](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L114)・[§6.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L397)

英語の説明案を内部メモに記録する。

> Record when power to withdraw a particular reservation was available. Distinguish a later opportunity from a representation about a third party’s rights.

ORDER17-1587 の例　A→C、A→E、A→F、B→A が追加で分かるとき

- 両方とも該当せず　B → A → E → C → D → F
- 甲のみ該当　B → A → C → D → E → F

確認する記録　設定履歴、委任の発効・終了、監査時点の原本

留保　留保が有効に消えたかを機械判定しない。献呈者自身による新しい留保と、第三者による設定を分ける。

関連試験　ORDER17-1587 〜 ORDER17-1694。甲乙は比較仮説で、両方が同等に妥当との評価を含まない。
