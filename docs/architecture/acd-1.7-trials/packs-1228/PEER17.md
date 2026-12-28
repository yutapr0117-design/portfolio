# PEER17 の手書きの冊（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-28）／元の zip の sha256: `e0a156395f937660…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。元の文書の中の番号は `CQ17R NNNNN`。どれを採ったかは [READINGS-A.md](READINGS-A.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

## ACD 1.7で新しい許諾が必要になる場面

### 最初に一つの案件で試す

権利者がソフトと学習用データを提供し、別の配布者がその内容から学んだ機能を持つ重みを顧客に渡す、と仮定する。顧客が必要とする権利、配布するコピー、権利者が許諾できる請求項を一つずつ特定する。モデルが特許を実施するという仮定自体に根拠がなければ、その仮定に依存する必要性は保留する。

1. **入力の利用**　[Blue Oak](https://opensource.org/license/BlueOak-1.0.0) の包括的な文言で学習時の行為を扱える可能性がある。内部の学習だけで済む用途を特許上の空白に数えない。13017
2. **出力単体の引渡し**　[CERN-OHL-P](https://opensource.org/license/CERN-OHL-P-2.0) のProductsに重みが含まれる読みを先に試す。§6.1の請求項の限定、§4の通知、§6.2の終了をそれぞれ同じ事実で比べる。対象の定義だけで結論を出さない。13016
3. **組合せの限定**　[UPL](https://opensource.org/license/UPL-1.0) の一覧に載せられる構成で足りるなら、その製品を独自性の理由から外す。ACDでも§2.3の要件を示せない組合せを便益に含めない。13018
4. **正反対の結果も残す**　受領者が必要とするのがデータを実際に引き渡してもらうことなら、§2.2の抽出許諾だけで要件を満たすとは言えない。13023

**採否の目安**　配布物と行為を固定し、近い既存許諾で実務上どんな制約が残るか、同じ条件でACDがどこを改善するかを説明する。違いが用語の明示だけなら、その点から新設の必要性を主張しない。具体的な利用者の記録や専門家の見解は今回作っていない。

### 数字をどう読むか

| 単位 | 件数 | 説明 |
|---|---:|---|
| SPDXの非推奨を除いた対象ID | 141 | リポジトリと同じ固定版。OSIの現行リストの全数とは限らない |
| 同じバイト列を1回にした本文 | 131 | 9群で複数IDが一致。法的に同じという意味は持たない |
| 原表の明示許諾系 | 65 ID / 60 本文 | 不行使に分類した行も含む。分類は原表から引き継いだ |
| S2 | 3 ID | BlueOak-1.0.0、EUPL-1.1、EUPL-1.2。作品に関する許諾の行為や必要性の限定を比較 |
| S3 | 4 ID | UPL-1.0、CERN-OHL-P・S・Wの各2.0。作品を超えた対象を名指す分類 |

7件は特許比較の候補集合。4件の全てが学習結果をカバーするとも、残る3件が学習を許さないとも判断できない。原表がS1とした58 IDについても、用途によっては反例になり得る。条件に似た文言を検出しても、想定する行為で発生する義務かは別に確かめる。

### 審査に向けた確認

[OSIの手続](https://opensource.org/licenses/review-process) は新規ライセンスの必要性、近い承認済みの案との比較、誰がどんな法律上のレビューを行ったかの説明などを求める。新設の必要性を説明できても、再利用可能性、提供者への優遇、実質的な曖昧さ、文法、適用の全変形、遵守可能性、全文の完結性は別に確認する。

- [OSD](https://opensource.org/osd) 1・2・3・4について、実際の配布物でソースの取得手段、同条件での派生版配布、変更の表示、対価を確認する。§4.2でソース開示義務がないことだけではOSD 2の確認にならない。
- OSD 5・6・7は、§4.2と§2.4を読み、特定の利用者や用途、新規の契約への依存を点検する。§7.2の例外が影響する人も分ける。13014
- OSD 8・9・10は、製品からの切り出し、独立した同梱物、特定のUIに依存しない受領を試す。寄与のための事前告知と受領者の権利の取得を混同しない。13020
- 提出時には対象版を確定し、自然人の提出者、管理者、連絡先、版ごとの採用実績、英語の平文、OSD全体と3・5・6・9の明示的な適合説明、名称、外部識別子や提案タグの有無を確認する。草案の先頭では法的レビューなしと記載している。確認できない実績や署名は補わない。
- [モデレーター告知](https://lists.opensource.org/pipermail/license-review_lists.opensource.org/attachments/20260909/098b6d98/attachment.htm) と [行動規範](https://opensource.org/codeofconduct) を尊重し、この束は内部で使う。外部への説明は担当者が根拠を精査し、自分の言葉で必要な範囲に絞る。正式審査中に本文を変更する場合はOSIの取下げ・再提出の手続を確認する。

## 優先24組 ｜ PEER17

### 比較の数え方と検査コード

#### 13001　審査案内と検査でS2の3件とS3の4件を区別する

現行のCheck 476cはS2とS3の合計を「作品を超える」数と照合する。たとえばEUPL-1.2はWork上の権利の行使に必要な範囲を対象にする。UPLのLarger Worksと同じ説明を付けると、新規性への反論を正しく扱えない。

**確認**　Check 476cを正常入力と内訳の取り違えで実行。合計7を保った入替えも検出。

Issue ・ PR ・ 差分 ・ [原典](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/REVIEWERS.md#L59)

#### 13002　比較出力を許諾対象と行為に分ける

標準出力がS2まで作品外への到達と表示し、条件らしい語のヒットを審査上の結論に読める。CERN-OHL-PとBlueOakが異なる理由を出力時点で示す。

**確認**　S2は3件、S3は4件。既存の自己試験18件と明示許諾の照合も実行。

Issue ・ PR ・ 差分 ・ [原典](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/.github/scripts/measure_patent_reach.py#L9)

#### 13003　明示許諾の照合を同一本文ごとに集計する

同じSPDX本文に別IDが付く例がある。65件の検査を独立した65種類の文言の裏付けと見なすと証拠を過大に数える。

**確認**　--expressで65 IDと本文60種類の両方を確認。

Issue ・ PR ・ 差分 ・ [原典](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/.github/scripts/measure_patent_reach.py#L159)

#### 13004　S2とS3が空なら件数ゼロの結論を止める

表からS2とS3を全てS1へ再分類した試験で、既存の通常モードは一行も調べず成功する。比較対象がないことを発見なしの意味で使えない。

**確認**　全S2・S3をS1にした一時表で終了値2。明示許諾モードは継続。

Issue ・ PR ・ 差分 ・ [原典](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/.github/scripts/measure_patent_reach.py#L207)

#### 13005　取得件数と失敗一覧の型を生成器に合わせる

failedが欠けた取得記録や空文字でも失敗なしに見える。単一行なら真偽値も整数の1に等しい。生成器が拒む入力で特許比較だけが成功する。

**確認**　failedの欠落、文字列、2種類の小数型件数を別々に拒否。

Issue ・ PR ・ 差分 ・ [原典](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/.github/scripts/measure_patent_reach.py#L98)

#### 13006　CERNの段落番号を条件抜粋に残す

CERN-OHL-Pの抽出結果がsubsection 3で終わり、原文の3.2に戻れない。番号の中の点と文末の点を分けたい。

**確認**　両モードでCERN-OHL-P-2.0のsubsection 3.2を確認。

Issue ・ PR ・ 差分 ・ [原典](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/.github/scripts/measure_patent_reach.py#L45)

#### 13007　GPLの義務を本文の条項から探す

GPL-3.0の--expressで先に拾うのは前文の説明。対象の配布形態によって条件の内容が異なるため、本文の開始を示す見出しがあればそこから検査する。

**確認**　GPL-3.0-onlyで前文から本文のInstallation Informationに関する箇所へ移った。個別の提供条件は続きも読む。

Issue ・ PR ・ 差分 ・ [原典](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/.github/scripts/measure_patent_reach.py#L162)

#### 13008　生成器と比較表に本文一致の実測値を加える

非推奨IDの除外後もCAL、MPL、OFLなどで本文が一致する。差を選択できる識別子と、異なる本文数を分けて説明する。

**確認**　141ファイルで再生成し、--checkと本文一致数を検査。

Issue ・ PR ・ 差分 ・ [原典](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/.github/scripts/generate_gap_census.py#L634)

#### 13009　時刻を無視する照合でもSPDXコミットを比較する

生成器の--checkが取得元を含む行全体を無視する。取得した日が違う場合と、参照した上流コミットの表記を変更した場合を判別できない。

**確認**　時刻だけの変更を許容。取得コミットの変更を検出。

Issue ・ PR ・ 差分 ・ [原典](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/.github/scripts/generate_gap_census.py#L766)

#### 13010　4103e93で旧版の件数を受け入れないようにする

現行表のlicenseListVersionは4103e93。Check 476は未登録版に従来の件数の和集合を許すため、同版だけを挙げて149件とする例を見逃す。

**確認**　比較表の検査と4103e93だけに旧件数149を記した入力を実行。

Issue ・ PR ・ 差分 ・ [原典](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/.github/scripts/checks_license_corpus.py#L49)

### 1.7草案の説明で補いたい事例

#### 13011　限界5に学習と選抜の対照事例を加える

評価入力が採用モデルを変えても、学習済みの特徴自体がその入力から来たとは限らない。証明責任の説明だけでは足りない。

**確認**　差分適用後に対象の項と追記を照合。1.7草案のファイルが不変であることを確認。法的評価は未実施。

Consider a benchmark that changes which of two already trained models is selected. A change in ranking alone does not show that either model learned the infringing feature from that benchmark. Separately ask whether the benchmark teaches or embodies the feature or supplies it by extraction. The answer can matter even with unchanged weights.

Issue ・ PR ・ 差分 ・ [原典](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7.known-limits.md#L87)

#### 13012　限界8で独立した配布許可とその限界を対にする

§2.2のadaptationが集成を含むかは未決でも、§4.3は作品を含む集成物を明記する。この別経路が見えないとOSD 3の確認を誤る。

**確認**　差分適用後に対象の項と追記を照合。1.7草案のファイルが不変であることを確認。法的評価は未実施。

For a collection containing the Work, Section 4.3 separately permits distribution on terms of Your choice, subject to its last sentence. That route does not settle the classification of a derivative that contains no copy of the Work. Nor does it supply rights in a third party’s contribution to the collection (Section 6.1).

Issue ・ PR ・ 差分 ・ [原典](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7.known-limits.md#L93)

#### 13013　限界13に作品部分と生成部分を分けた例を加える

学習結果に元の辞書ファイルがそのまま添付されている。全体をResultと呼ぶだけでは§8.1で何が保証否認の対象か確認できない。

**確認**　差分適用後に対象の項と追記を照合。1.7草案のファイルが不変であることを確認。法的評価は未実施。

If the Dedicator supplies weights together with an unchanged copy of the dedicated dictionary, Section 1.8 keeps that copy outside the definition of Result. The copy remains the Work. The open warranty question concerns the weights themselves. A limitation of liability under Section 8.2 cannot by itself answer that question.

Issue ・ PR ・ 差分 ・ [原典](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7.known-limits.md#L103)

#### 13014　限界16に行使権限を取得する前後の事例を加える

§7.2(b)の担保権者は権利を行使できる場合に該当する。§4.1で受領者と後の権利者を一括すると、例外がいつ問題になるかが分からない。

**確認**　差分適用後に対象の項と追記を照合。1.7草案のファイルが不変であることを確認。法的評価は未実施。

Consider a recipient whose only possible route into Section 7.2 is a security interest under paragraph (b). Ask separately when it acquires that interest and whether it becomes entitled to enforce the right. If it never has that entitlement, this route does not engage the exception. If it does, the question about the wording of Section 4.1 remains.

Issue ・ PR ・ 差分 ・ [原典](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7.known-limits.md#L109)

#### 13015　限界20に短いBoostの反対例を添える

長いライセンスの集計だけでは免責対象を短い文書で広げた例を再検査しにくい。BSL-1.0末段はソフトを配布する人も列挙する。

**確認**　差分適用後に対象の項と追記を照合。1.7草案のファイルが不変であることを確認。法的評価は未実施。

A short counterexample is the last paragraph of the [Boost Software License 1.0](https://opensource.org/license/BSL-1.0). Its liability sentence expressly includes anyone distributing the software. Compare that sentence with the subject of Section 8.2 here, independently of the warranty language in Section 8.1.

Issue ・ PR ・ 差分 ・ [原典](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7.known-limits.md#L117)

### 近いライセンスなら同じ用途に足りるか

#### 13016　CERN-OHL-P-2.0｜製品の定義と特許請求項の限定を分ける

学習済みモデルも製品だと仮定したとき、製品の定義だけで許諾対象の請求項まで決まるか。

**確認**　同じ請求項と配布形態で両者が届くなら、モデルに届くこと自体を新設理由から外す。通知と終了の実務差だけを残す。

Assume the trained artefact qualifies as a Product. Trace the necessary-infringement limit in §6.1 back to the source as conveyed. Separately test access to notices at conveyance under §4 and termination under §6.2. Under the draft, trace the infringing feature through §2.3(b) and check control. Both paths can fail even if both definitions include the artefact.

Issue ・ PR ・ 差分 ・ [原典](https://github.com/spdx/license-list-data/blob/cc4fe1ac462bd3ad3c81a07234baf7d9541ee871/text/CERN-OHL-P-2.0.txt#L34-L36)

#### 13017　BlueOak-1.0.0｜学習内利用と独立した重みの引渡しを分ける

元のソフトを渡さない閉じた環境で学習する。生成した重みだけを外に渡した時に何が変わるか。

**確認**　内部利用だけで満たされる要求を除き、出力単体の顧客に生じる差を一つ示せない限り、新規性を留保する。

Test an internal training run first. The Blue Oak permission for actions with the software may already cover it. Then assume a customer receives only weights containing no copy. Identify the act that uses a licensed claim and the object of that act. Test acceptance, copy notices and cure independently. The draft still needs the feature connection and a controlled claim.

Issue ・ PR ・ 差分 ・ [原典](https://github.com/spdx/license-list-data/blob/cc4fe1ac462bd3ad3c81a07234baf7d9541ee871/text/BlueOak-1.0.0.txt#L11-L17)

#### 13018　UPL-1.0｜同じモデルを一覧に載せた場合と載せない場合を比べる

提供時に一つの推論製品だけを指定できる。後から第三者が未知の構成を作った場合との違いを確認する。

**確認**　列挙可能な案件ならUPLで足りるという反論を先に検討し、未列挙と許諾成立を同一視しない。

Hold the claim and the contributing licensor fixed. Test a named hardware or software combination in the UPL list, then an unlisted downstream assembly. The unmodified software route remains relevant in both. For the draft, identify whether §2.3(a) or (b) is doing the work. Check the contributor limitation only in its stated setting. An unlisted assembly does not automatically satisfy either route.

Issue ・ PR ・ 差分 ・ [原典](https://github.com/spdx/license-list-data/blob/cc4fe1ac462bd3ad3c81a07234baf7d9541ee871/text/UPL-1.0.txt#L5-L15)

#### 13019　BSD-2-Clause-Patent｜採用されなかった寄与で基準時を検証する

特許告知を事前に掲示し、権限を持つ人が非機密の修正を送り、採用されなかったとする。

**確認**　単体では非侵害の事例に絞る。寄与者の地位、行為、比較基準日を独立に説明できること。

Under the draft assume §1.11 and §10.4 apply and no other application by that contributor. Fix the host as of submission for a contribution never included. Compare paragraph (b) of the BSD patent grant, which refers to the combination at addition. Keep the contribution-alone route in paragraph (a) separate. Do not assume that merely sending code makes the sender a grantor under both instruments.

Issue ・ PR ・ 差分 ・ [原典](https://github.com/spdx/license-list-data/blob/cc4fe1ac462bd3ad3c81a07234baf7d9541ee871/text/BSD-2-Clause-Patent.txt#L5-L15)

#### 13020　Apache-2.0｜寄与の定義と寄与者の定義を別に読む

課題票で修正を受け取り、採用した後にだけ特許許諾を説明した。

**確認**　旧コードと投稿部分を分離し、記録不足を承諾の証拠にしない。含める側による識別の要否を確認する。

Trace the Apache definitions of Contribution and Contributor, then §§3 and 5. A submission channel, intent, incorporation, and an overriding agreement answer different questions. For ACD, locate the actual notice shown at that channel before submission. A later repository banner cannot supply that fact. Independently check whether the author made a separate dedication.

Issue ・ PR ・ 差分 ・ [原典](https://github.com/spdx/license-list-data/blob/cc4fe1ac462bd3ad3c81a07234baf7d9541ee871/text/Apache-2.0.txt#L25-L31)

#### 13021　OLFL-1.3｜保有者を固定して取得日だけを変える

寄与時には持たなかった請求項を、後で同じ法人が取得した場合と別の承継法人が持つ場合を分ける。

**確認**　後得権の広さから買い手固有の資産への拡張を導かず、別途の適用行為の有無を記す。

Read the OLFL submission-time ownership and licensing tests before its exclusion for later modifications. In ACD, a later acquisition by the same Dedicator still needs control and the applicable infringement nexus. A merger brings a different question. Trace the particular asset from the Dedicator before treating the buyer as bound in respect of that asset.

Issue ・ PR ・ 差分 ・ [原典](https://github.com/spdx/license-list-data/blob/cc4fe1ac462bd3ad3c81a07234baf7d9541ee871/text/OLFL-1.3.txt#L95-L124)

#### 13022　MPL-2.0｜後発モジュールだけが生む請求項を切り分ける

第三者の後発モジュールでのみ実装される機能を検討する。

**確認**　通常の提供者と投稿だけをした人で二つの結果を記録し、MPL側にもContributor Versionの例外を当てる。

Remove the later module and identify the contributor’s own version under MPL §§1.2 and 1.11. Apply §2.3(b) to the cause of infringement. Under ACD first test the host snapshot for a contributor acting solely under §10.4. Then ask whether a separate dedication changes the combination analysis. Neither comparison decides a separate claim already infringed by the original contribution.

Issue ・ PR ・ 差分 ・ [原典](https://github.com/spdx/license-list-data/blob/cc4fe1ac462bd3ad3c81a07234baf7d9541ee871/text/MPL-2.0.txt#L11-L16)

#### 13023　CAL-1.0｜データの取得とデータに対する権利を別々に比較する

生成ログを必要とする利用者がホスト型サービスから移行する。

**確認**　移行に必要な引渡義務が目的ならACDが用途を満たさない可能性も明示する。出力の語数で判断しない。

Use the necessity and entitlement filters in CAL §4.2 before asking about access to User Data. Inspect the separate permissions in §§3.1 and 3.2. In the ACD draft a right to extract material that one holds does not establish that the service must provide a copy. Identify a specific duty before claiming data portability.

Issue ・ PR ・ 差分 ・ [原典](https://github.com/spdx/license-list-data/blob/cc4fe1ac462bd3ad3c81a07234baf7d9541ee871/text/CAL-1.0.txt#L74-L95)

#### 13024　GPL-3.0-only｜出力そのものと作品の写しを分離する

同じプログラムで数値だけの結果と元コードを含む出力を生成する。

**確認**　含まれる部分、独立部分、未判定部分を示す。一般的な出力の除外を特許許諾の証明にしない。

For GPL §2 ask whether the content of each output constitutes a covered work. For ACD mark the actual copy within the result under §1.8, then trace §5.6 as to that copy. Neither filename nor the fact of processing settles the classification. A permission to pass on a copy says nothing by itself about an unrelated embedded component.

Issue ・ PR ・ 差分 ・ [原典](https://github.com/spdx/license-list-data/blob/cc4fe1ac462bd3ad3c81a07234baf7d9541ee871/text/GPL-3.0-only.txt#L42)
