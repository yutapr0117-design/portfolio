# ORDER17B の手書きの冊 3/3（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-28）／元の zip の sha256: `6008de3e63bb63bd…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。元の文書の中の番号は `ORDER17-NNNN` で、前に受けた別の zip と重なる。この置き場では `ORDER17B` と呼ぶ。どれを採ったかは [READINGS-A.md](READINGS-A.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

### ORDER17-0045　譲渡時に存在した請求の根拠

当該譲渡を§7.5の請求の根拠の分岐で点検するか。

署名と移転の効力発生日は異なる。対象は§2.5(d)で扱う請求の根拠に限り、他の種類として§7.5に列挙されない。

A 献呈する　／　B 対象の利用が生じ請求が発生　／　C 請求が消滅　／　D 基礎権利を譲渡　／　E 譲渡契約に署名　／　F 移転を監査

前提の順序　B→C、E→D、D→F。矢印は前後関係を示す。同時発生を除く。

甲　効力発生日に献呈後で、対象の請求が存在したかを見る。

乙　契約署名日の状態だけで決める。

着眼語　“when it is transferred or licensed”　／　[変更一覧 1.7-51](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L435)

完了条件　甲と乙の答えが違う並びを特定し、次の限界を明示する。担保権設定に同じ基準日が明記されたとは扱わない。準拠法で実際の移転日を確認する。

新規基準3　｜　[§7.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L463)・[§2.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216)・[§6.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L416)

英語の説明案を内部メモに記録する。

> For the underlying right, record whether the relevant claim rested on it when transfer took effect. Keep execution and effective dates distinct.

ORDER17-1695 の例　A→D、B→E、E→C が追加で分かるとき

- 両方とも該当せず　B → E → A → C → D → F
- 乙のみ該当　A → B → E → C → D → F
- 甲のみ該当　B → E → A → D → C → F
- 両方とも該当　A → B → E → D → C → F

確認する記録　署名日、効力発生日、請求の発生・消滅を示す原本

留保　担保権設定に同じ基準日が明記されたとは扱わない。準拠法で実際の移転日を確認する。

関連試験　ORDER17-1695 〜 ORDER17-1802。甲乙は比較仮説で、両方が同等に妥当との評価を含まない。

### ORDER17-0046　別条件を付した投稿先と再投稿

収録した再送分について、Contributionに当たらない経路を表示検討に回すか。

各送信前にAの表示があれば有効で、表示は保持される。別条件は§5.4(d)だけではない。再送分の受付記録を点検し、以前の適用が消えるとは考えない。

A 所定の事前表示を見せる　／　B 投稿者が初送信　／　C 同じ内容を再送信　／　D 別条件を適用し始める　／　E 別条件の適用終了　／　F プロジェクトが再送分を収録

前提の順序　B→C、C→F。矢印は前後関係を示す。同時発生を除く。

甲　実際に取り込んだ再送時の表示と別条件を見る。

乙　内容が同じなので初回の受付記録だけで決める。

着眼語　“is not a Contribution”　／　[変更一覧 1.7-63](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L544)

完了条件　甲と乙の答えが違う並びを特定し、次の限界を明示する。既に他経路で適用された部分まで未許諾と表示しない。自動再試行で意思表示が一度しかない場合は別に扱う。

新規基準5　｜　[§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584)・[§1.11](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L121)・[§10.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L549)

英語の説明案を内部メモに記録する。

> Track the submission actually included and keep any independent earlier dedication visible. A failed route does not rescind an earlier grant.

ORDER17-1803 の例　A→B、B→E、D→C が追加で分かるとき

- 両方とも該当せず　A → B → D → E → C → F
- 乙のみ該当　A → D → B → E → C → F
- 甲のみ該当　A → B → D → C → E → F
- 両方とも該当　A → D → B → C → E → F

確認する記録　各送信の受付番号、告知表示履歴、別条件の期間、採用した受付番号

留保　既に他経路で適用された部分まで未許諾と表示しない。自動再試行で意思表示が一度しかない場合は別に扱う。

関連試験　ORDER17-1803 〜 ORDER17-1910。甲乙は比較仮説で、両方が同等に妥当との評価を含まない。

### ORDER17-0047　死後に人格的利益を行使できる人

確認時に死後の行使権限を持つ者として§7.2(c)の確認先に含めるか。

特定の人が、指定を受けた後の一定期間だけ作者の人格的利益を保護できると仮定する。相続や個別譲渡の経路は使わない。

A 作者が献呈　／　B 作者が死亡　／　C 指定を受ける　／　D 行使権限の始期　／　E 行使権限の終期　／　F 請求の相手を確認

前提の順序　A→B、C→D、D→E。矢印は前後関係を示す。同時発生を除く。

甲　指定自体が生前でも死後に権限を行使できれば拾う。

乙　死亡後に指定を受けた人だけを拾う。

着眼語　“however that entitlement arose”　／　[変更一覧 1.7-48](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L412)

完了条件　甲と乙の答えが違う並びを特定し、次の限界を明示する。生前の指定が有効か、死後保護を制限できるかは適用法に委ねる。全条項がその人を拘束するという意味ではない。

新規基準3　｜　[§7.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L433)・[§2.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216)・[§2.6](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L257)

英語の説明案を内部メモに記録する。

> Ask who can exercise the relevant protection after death, even if designated earlier. Keep the scope to Sections 2.5(c) and 2.6.

ORDER17-1911 の例　B→F、F→E が追加で分かるとき

- 両方とも該当せず　A → B → C → F → D → E
- 甲のみ該当　A → C → B → D → F → E
- 両方とも該当　A → B → C → D → F → E

確認する記録　指定書、死亡の記録、行使可能期間、請求日

留保　生前の指定が有効か、死後保護を制限できるかは適用法に委ねる。全条項がその人を拘束するという意味ではない。

関連試験　ORDER17-1911 〜 ORDER17-1940。甲乙は比較仮説で、両方が同等に妥当との評価を含まない。

### ORDER17-0048　二つの素材に由来する特許の支配

販売までに、特徴の由来となった素材の適用後に支配が成立したか。

同じ献呈者が二つの素材を提供。請求項に係る特徴は辞書の内容だけから学習されており、解析器は特徴を教えず、具体化もしない。

A 解析器に適用　／　B 辞書に別途適用　／　C 許諾権限が発生　／　D 許諾権限が終了　／　E 解析器と辞書を一つの製品に統合　／　F 製品を販売

前提の順序　C→D、E→F。矢印は前後関係を示す。同時発生を除く。

甲　由来のある辞書に限り、適用後の支配を確認する。

乙　同じ人の二素材の早い方を一律に用いる。

着眼語　“as to any material”　／　[変更一覧 1.7-19](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L182)

完了条件　甲と乙の答えが違う並びを特定し、次の限界を明示する。一括して別のWorkとして献呈した場合、または双方が独立に教えた場合にはこの前提を使わない。

新規基準3　｜　[§1.12](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L137)・[§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180)・[§1.7](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L90)

英語の説明案を内部メモに記録する。

> Date the grant analysis from the material that supplied the feature. Packaging two inputs together does not establish that both taught it.

ORDER17-1941 の例　A→B、A→D、C→A、F→D が追加で分かるとき

- 両方とも該当せず　C → E → F → A → B → D
- 乙のみ該当　C → A → E → F → B → D
- 両方とも該当　C → A → B → E → F → D

確認する記録　素材別の適用日、抽出記録、支配の期間、配布契約

留保　一括して別のWorkとして献呈した場合、または双方が独立に教えた場合にはこの前提を使わない。

関連試験　ORDER17-1941 〜 ORDER17-2048。甲乙は比較仮説で、両方が同等に妥当との評価を含まない。
