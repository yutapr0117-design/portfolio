# TRACE27 の手書きの冊 2/2（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-28）／元の zip の sha256: `c1272c240054cb51…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。どれを採ったかは [READINGS-B.md](READINGS-B.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

#### [TRACE27-0023] 選択のみでも教示を別に読む対照例を作る

対応　Issue案　｜　TRACE27-0023

Hold the chosen candidate fixed. Add a worked algorithm to the benchmark documentation. Ask whether it teaches the disputed feature independently of the selection run. Compare the actual method and the documented one before using that route.

**確認方法**　仮定を一つずつ確認する。選択結果を固定したまま説明書の有無だけを変更し、手順と出力一致を区別する。

対象　`docs/architecture/acd-1.7-trials/trace27/notes/TRACE27-0023.md`　｜　変更差分

参照　[ACD-1.7-DRAFT.txt L193](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L193)　[ACD-1.7.known-limits.md L115](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7.known-limits.md#L115)

---

#### [TRACE27-0024] コピーが入った重みファイルで作用する経路を分ける

重みに配布辞書が混入している。全体をResultと呼んでも同梱コピーの扱いは決まらない。

**完了条件**　辞書を削除した版と重みだけを替えた版を区別し、どの請求項を仮定したか記す。

ACD 1.7草案　§1.8・§2.3(a)(b)・§5.6　｜　新規基準3・4（明確さ）

参照　[ACD-1.7-DRAFT.txt L102](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L102)　[ACD-1.7-DRAFT.txt L180](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L180)　[ACD-1.7-DRAFT.txt L382](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L382)

#### [TRACE27-0024] 埋込辞書と推定値を別の対象として追う

対応　Issue案　｜　TRACE27-0024

Map the copied lookup block, fitted parameters and read-out code separately. For a claim on the dictionary block examine the Work route. For a learned rule ask where the feature came from. T and S keep an embedded copy in the source category.

**確認方法**　仮定を一つずつ確認する。辞書を削除した版と重みだけを替えた版を区別し、どの請求項を仮定したか記す。

対象　`docs/architecture/acd-1.7-trials/trace27/notes/TRACE27-0024.md`　｜　変更差分

参照　[ACD-1.7-DRAFT.txt L102](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L102)　[ACD-1.7-DRAFT.txt L180](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L180)　[ACD-1.7-DRAFT.txt L382](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L382)

---

#### [TRACE27-0025] 評価データと学習手法を混同した比較を除く

提供されたものは数値表だけで、仮の特許は元々ツールに入っていた最適化手法にかかる。

**完了条件**　対象ソフトとデータの範囲、権限、同意と通知の負担を記録し、ACDの方が広いと先に決めない。

ACD 1.7草案　§2.3(b)・§6.1　｜　新規基準7（必要性）

参照　[ACD-1.7-DRAFT.txt L193](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L193)　[ACD-1.7.known-limits.md L115](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7.known-limits.md#L115)　[BlueOak-1.0.0](https://opensource.org/license/blueoak-1.0.0)

#### [TRACE27-0025] 同じ学習器に別の入力を渡す対照例を追加する

対応　Issue案　｜　TRACE27-0025

Keep the optimiser fixed. Ask what in the input teaches or embodies that method. Under Blue Oak ask if the conduct is doing something with the licensed software and whether the contributor can license the claim. Verify its conditions before finding an advantage.

**確認方法**　仮定を一つずつ確認する。対象ソフトとデータの範囲、権限、同意と通知の負担を記録し、ACDの方が広いと先に決めない。

対象　`docs/architecture/acd-1.7-trials/trace27/notes/TRACE27-0025.md`　｜　変更差分

参照　[ACD-1.7-DRAFT.txt L193](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L193)　[ACD-1.7.known-limits.md L115](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7.known-limits.md#L115)　[BlueOak-1.0.0](https://opensource.org/license/blueoak-1.0.0)

---

#### [TRACE27-0026] データから出た設計図と製造物の保護を混ぜない

生成した設計図を工場で加工した後に実物だけを買った。Resultのデータ定義で購入品まで決められない。

**完了条件**　製造許諾、購入後の不行使、受益者の3欄を埋める。物品を自動でResultに入れない。

ACD 1.7草案　§1.8・§2.5(b)・§7.4　｜　新規基準3・4（明確さ）

参照　[ACD-1.7-DRAFT.txt L102](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L102)　[ACD-1.7-DRAFT.txt L234](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L234)

#### [TRACE27-0026] 実物の買主が頼れる約束を別欄に置く

対応　Issue案　｜　TRACE27-0026

Name the output file and the object separately. Ask whether the object is derived from the Work and whether its holder obtained something made by a described act. A beneficiary argument and a manufacturing licence answer different questions.

**確認方法**　仮定を一つずつ確認する。製造許諾、購入後の不行使、受益者の3欄を埋める。物品を自動でResultに入れない。

対象　`docs/architecture/acd-1.7-trials/trace27/notes/TRACE27-0026.md`　｜　変更差分

参照　[ACD-1.7-DRAFT.txt L102](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L102)　[ACD-1.7-DRAFT.txt L234](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L234)

---

#### [TRACE27-0027] 二次モデルが教師の出力だけを読んだ場合を比較する

元のソフトにアクセスせず、教師の応答を使って軽量モデルを作った。間接生成だけでは特徴の流入元を確定できない。

**完了条件**　教師出力の入替前後、事前学習済みモデル、対象機能の3記録を任意に照合し、不明を許す。

ACD 1.7草案　§1.8・§2.3(b)　｜　新規基準3・4（明確さ）

参照　[ACD-1.7-DRAFT.txt L102](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L102)　[ACD-1.7-DRAFT.txt L193](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L193)

#### [TRACE27-0027] 間接生成と特徴の由来を二段で記録する

対応　Issue案　｜　TRACE27-0027

Track the teacher outputs, the student’s pretraining and the disputed behaviour separately. T and S include indirect data. That connects the artefact, but a feature inherited from an unrelated student baseline still needs independent analysis.

**確認方法**　仮定を一つずつ確認する。教師出力の入替前後、事前学習済みモデル、対象機能の3記録を任意に照合し、不明を許す。

対象　`docs/architecture/acd-1.7-trials/trace27/notes/TRACE27-0027.md`　｜　変更差分

参照　[ACD-1.7-DRAFT.txt L102](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L102)　[ACD-1.7-DRAFT.txt L193](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L193)

---

#### [TRACE27-0028] 完全な出力一致があっても既存ソフトの条件は消えない

生成表とともに別ライブラリをバイナリで同梱する。配布者が草案だけを見て全通知を省く恐れがある。

**完了条件**　独立ライブラリを抜いた再配布と比較し、通知条件の出所を示す。

ACD 1.7草案　§4.1・§4.3・§6.1　｜　OSD 9

参照　[ACD-1.7-DRAFT.txt L294](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L294)　[ACD-1.7-DRAFT.txt L397](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L397)　[BSD-2-Clause-Patent](https://opensource.org/license/bsd-2-clause-patent)

#### [TRACE27-0028] 独立の配布物を混ぜたときの表示義務を分ける

対応　Issue案　｜　TRACE27-0028

For a separately licensed BSD+Patent library, inspect its binary redistribution condition even when the generated table itself carries no notice duty. Record whether the library is present and who supplied it. ACD imposes no new blanket rule on its independent neighbour.

**確認方法**　仮定を一つずつ確認する。独立ライブラリを抜いた再配布と比較し、通知条件の出所を示す。

対象　`docs/architecture/acd-1.7-trials/trace27/notes/TRACE27-0028.md`　｜　変更差分

参照　[ACD-1.7-DRAFT.txt L294](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L294)　[ACD-1.7-DRAFT.txt L397](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L397)　[BSD-2-Clause-Patent](https://opensource.org/license/bsd-2-clause-patent)

---

#### [TRACE27-0029] 事前の特許約束が不要な採用者を必要性の件数から外す

一社だけが持つコードを無表示で配布したいが、管理者はモデル特許の明示を求めていない。

**完了条件**　必要な行為、明文の必要性とその理由を一つずつ記す。不足が示されなければこの例を根拠から外す。

ACD 1.7草案　§2.2・§4.2　｜　新規基準7（必要性）

参照　[ACD-1.7-DRAFT.txt L165](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L165)　[ACD-1.7-DRAFT.txt L300](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L300)　[0BSD](https://opensource.org/license/0bsd)　[reasons](https://opensource.org/licenses/common-reasons-for-rejection-of-licenses)

#### [TRACE27-0029] 0BSDを選べる小規模ソフトの除外条件を置く

対応　Issue案　｜　TRACE27-0029

Test 0BSD against the stated software use first. Ask whether an express grant for a particular model feature changes the release decision. Patent silence by itself does not show a prohibition or establish the effect of an implied licence.

**確認方法**　仮定を一つずつ確認する。必要な行為、明文の必要性とその理由を一つずつ記す。不足が示されなければこの例を根拠から外す。

対象　`docs/architecture/acd-1.7-trials/trace27/notes/TRACE27-0029.md`　｜　変更差分

参照　[ACD-1.7-DRAFT.txt L165](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L165)　[ACD-1.7-DRAFT.txt L300](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L300)　[0BSD](https://opensource.org/license/0bsd)　[reasons](https://opensource.org/licenses/common-reasons-for-rejection-of-licenses)

---

#### [TRACE27-0030] MIT-0で足りる再許諾と、受領前の直接付与を分ける

受託者はまだソフトを受け取っていない。単に再許諾できることと、その時点での直接許諾は同じ問いではない。

**完了条件**　取得前に必要な行為を特定できた場合だけ、直接付与日を差として一覧に残す。

ACD 1.7草案　§2.2・§2.4　｜　新規基準7（必要性）

参照　[ACD-1.7-DRAFT.txt L207](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L207)　[MIT-0](https://opensource.org/license/mit-0)

#### [TRACE27-0030] 配布前の委託先が実際に必要とする権限を調べる

対応　Issue案　｜　TRACE27-0030

MIT-0 expressly permits sublicensing and refers to obtaining a copy. Identify an actual pre-receipt act requiring permission. If none exists, exclude earlier attachment from the practical case for a new licence.

**確認方法**　仮定を一つずつ確認する。取得前に必要な行為を特定できた場合だけ、直接付与日を差として一覧に残す。

対象　`docs/architecture/acd-1.7-trials/trace27/notes/TRACE27-0030.md`　｜　変更差分

参照　[ACD-1.7-DRAFT.txt L207](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L207)　[MIT-0](https://opensource.org/license/mit-0)

---

#### [TRACE27-0031] Unlicenseで満たせる公有化と追加で必要な行為を切り離す

公有化を望むという回答だけで特許付きの新しい文書が必要だと集計できない。

**完了条件**　公有化の意向しか得られない回答は、特許別紙の必要件数に入れない。

ACD 1.7草案　§2.1・§2.3　｜　新規基準7（必要性）

参照　[ACD-1.7-DRAFT.txt L180](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L180)　[Unlicense](https://opensource.org/license/unlicense)

#### [TRACE27-0031] 公有化を動機にした回答へ特許の再質問を添える

対応　Issue案　｜　TRACE27-0031

Record the goal served by a public-domain dedication. Ask which model, output or processing act still needs explicit patent wording, and who can give it. A preference for familiar terminology cannot answer this question.

**確認方法**　仮定を一つずつ確認する。公有化の意向しか得られない回答は、特許別紙の必要件数に入れない。

対象　`docs/architecture/acd-1.7-trials/trace27/notes/TRACE27-0031.md`　｜　変更差分

参照　[ACD-1.7-DRAFT.txt L180](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L180)　[Unlicense](https://opensource.org/license/unlicense)

---

#### [TRACE27-0032] 指定可能な上位製品はUPLの反例として先に確認する

組込み製品名が決まっており、所定の表示も同梱可能。未指定の将来モデルの事例をそのまま使えない。

**完了条件**　製品の指定だけから許諾を断定せず、寄与と対象特許を確認する。未確定のモデルは別行にする。

ACD 1.7草案　§2.3(a)・§4.2　｜　新規基準7（必要性）

参照　[ACD-1.7-DRAFT.txt L180](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L180)　[UPL-1.0](https://opensource.org/license/upl-1.0)

#### [TRACE27-0032] 製品名の分かる一社配布を比較の対照群に加える

対応　Issue案　｜　TRACE27-0032

Check the actual Larger Work entry, the contribution to that work and the relevant patent right. Record whether notice can travel with the copies. If all practical needs are met, remove the named device from the gap argument.

**確認方法**　仮定を一つずつ確認する。製品の指定だけから許諾を断定せず、寄与と対象特許を確認する。未確定のモデルは別行にする。

対象　`docs/architecture/acd-1.7-trials/trace27/notes/TRACE27-0032.md`　｜　変更差分

参照　[ACD-1.7-DRAFT.txt L180](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L180)　[UPL-1.0](https://opensource.org/license/upl-1.0)

---

#### [TRACE27-0033] 特許訴訟の種類を区別して既存案を再評価する

訴訟一般で終了するという比較は広すぎる。関係のないハードウェア訴訟を対照に置く。

**完了条件**　二つの訴状で対象が違うことを示し、著作権許諾の終了まで推論しない。

ACD 1.7草案　§4.1・§2.4　｜　新規基準7（必要性）

参照　[ACD-1.7-DRAFT.txt L294](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L294)　[Apache-2.0](https://opensource.org/license/apache-2.0)

#### [TRACE27-0033] Apache-2.0の対象請求と無関係な訴訟を対置する

対応　Issue案　｜　TRACE27-0033

Compare a patent suit alleging infringement by the Work or an incorporated Contribution with one solely about unrelated hardware. Read Apache §3 against the actual allegation, then the draft’s non-termination text. Consider §4 distribution conditions separately.

**確認方法**　仮定を一つずつ確認する。二つの訴状で対象が違うことを示し、著作権許諾の終了まで推論しない。

対象　`docs/architecture/acd-1.7-trials/trace27/notes/TRACE27-0033.md`　｜　変更差分

参照　[ACD-1.7-DRAFT.txt L294](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L294)　[Apache-2.0](https://opensource.org/license/apache-2.0)

---

#### [TRACE27-0034] 通知を受けた後の補正機会を比較表に残す

通知を忘れた初回配布だけを切り取るとBlue Oakの是正扱いを落とす。

**完了条件**　規則への同意、配布時の提供、通知後の対応、最終の扱いを分けて比較する。

ACD 1.7草案　§4.1・§4.2　｜　新規基準7（必要性）

参照　[ACD-1.7-DRAFT.txt L300](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L300)　[BlueOak-1.0.0](https://opensource.org/license/blueoak-1.0.0)

#### [TRACE27-0034] Blue Oakの是正期間を含む再配布例を追加する

対応　Issue案　｜　TRACE27-0034

Record the written notice date and practical compliance steps during the following 30 days. Distinguish the undertaking to give a copy or link from the result of missing it. Compare this cost with the draft’s ordinary-recipient position.

**確認方法**　仮定を一つずつ確認する。規則への同意、配布時の提供、通知後の対応、最終の扱いを分けて比較する。

対象　`docs/architecture/acd-1.7-trials/trace27/notes/TRACE27-0034.md`　｜　変更差分

参照　[ACD-1.7-DRAFT.txt L300](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L300)　[BlueOak-1.0.0](https://opensource.org/license/blueoak-1.0.0)

---

#### [TRACE27-0035] 提出パケットに入れるのは採用判断の変わる実例だけにする

実験で出力が一致しても、利用者が既存許諾を採用できなかった事実は示せない。

**完了条件**　同意済みの実例、匿名の参考、仮想例を区別し、比較で採用先が変わらない回答を新設理由に数えない。

ACD 1.7草案　§2.3・§4.1　｜　新規基準7（必要性）

参照　[REVIEWERS.md L129](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/REVIEWERS.md#L129)　[review](https://opensource.org/licenses/review-process)

#### [TRACE27-0035] 採用者への質問を一件ずつ検証できる形にする

対応　Issue案　｜　TRACE27-0035

Ask the maintainer to name the software release, intended act, missing express term, closest approved alternative, and why a short additional permission would or would not work. Preserve negative answers. Ask separately whether the information may be made public.

**確認方法**　仮定を一つずつ確認する。同意済みの実例、匿名の参考、仮想例を区別し、比較で採用先が変わらない回答を新設理由に数えない。

対象　`docs/architecture/acd-1.7-trials/trace27/notes/TRACE27-0035.md`　｜　変更差分

参照　[REVIEWERS.md L129](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/REVIEWERS.md#L129)　[review](https://opensource.org/licenses/review-process)

---

#### [TRACE27-0036] 法的レビューで比較した版を取り違えない

旧版や別紙だけへの意見が1.7の法的レビューとして伝わる危険がある。

**完了条件**　草案全体、対象条だけ、比較用英文だけを別行にする。未確認の氏名、権限、評価を補わない。

ACD 1.7草案　§1.7・§2.3・§6.1　｜　新規申請の説明事項

参照　[ACD-1.7-DRAFT.txt L90](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L90)　[review](https://opensource.org/licenses/review-process)

#### [TRACE27-0036] TとSと草案のレビュー記録を分ける

対応　Issue案　｜　TRACE27-0036

For each text record the exact revision, drafting role, reviewer capacity, date, jurisdictions considered, scope and exclusions. Until verified, keep the review field open. No synthetic run, AI author line or informal comment establishes legal review.

**確認方法**　仮定を一つずつ確認する。草案全体、対象条だけ、比較用英文だけを別行にする。未確認の氏名、権限、評価を補わない。

対象　`docs/architecture/acd-1.7-trials/trace27/notes/TRACE27-0036.md`　｜　変更差分

参照　[ACD-1.7-DRAFT.txt L90](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L90)　[review](https://opensource.org/licenses/review-process)

---

#### [TRACE27-0037] 選択経路を説明できなくても使用条件を増やさない

第三者が完成した表だけを配布した。質問票のログ欄を埋められないことと、許諾を失うことが混ざりやすい。

**完了条件**　ログを持たない受領者が回答できる選択肢を用意し、追加同意や特定ツールを要求しない。

ACD 1.7草案　§2.3・§4.2・§6.1　｜　OSD 7・10

参照　[ACD-1.7-DRAFT.txt L300](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L300)　[ACD-1.7-DRAFT.txt L193](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L193)　[ACD-1.7-DRAFT.txt L397](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L397)

#### [TRACE27-0037] 出所が欠けた配布先向けの英文回答を追加する

対応　Issue案　｜　TRACE27-0037

A recipient can lack the records needed to explain a feature. The draft does not require a recipient to supply a training log to keep permission. The reach of a particular patent grant can remain uncertain. Record “unknown” without turning this comparison into a distribution condition.

**確認方法**　仮定を一つずつ確認する。ログを持たない受領者が回答できる選択肢を用意し、追加同意や特定ツールを要求しない。

対象　`docs/architecture/acd-1.7-trials/trace27/notes/TRACE27-0037.md`　｜　変更差分

参照　[ACD-1.7-DRAFT.txt L300](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L300)　[ACD-1.7-DRAFT.txt L193](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L193)　[ACD-1.7-DRAFT.txt L397](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L397)

---

#### [TRACE27-0038] 1.7の比較結果を1.4の提出判断へ流用しない

別紙と1.7の比較に意味があっても、現在の提出対象は1.4であり、そのまま申請資料に入れられない。

**完了条件**　提出版が決まるまで説明を保留する欄と、比較結果が崩れた場合に主張を引く欄を残す。

ACD 1.7草案　§2.3(b)・§4.1　｜　新規基準7・8

参照　[ACD-1.4.txt L411](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.4.txt#L411)　[ACD-1.7-DRAFT.txt L193](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L193)　[review](https://opensource.org/licenses/review-process)

#### [TRACE27-0038] 採否保留と再比較の条件を記録する

対応　Issue案　｜　TRACE27-0038

Keep the selected version and comparison date visible. If a short add-on suffices for the stated use, narrow or retire that justification. If a material unmet need survives, compare the full chosen text again. OSI reviews a complete licence. The specimens here are internal comparisons.

**確認方法**　仮定を一つずつ確認する。提出版が決まるまで説明を保留する欄と、比較結果が崩れた場合に主張を引く欄を残す。

対象　`docs/architecture/acd-1.7-trials/trace27/notes/TRACE27-0038.md`　｜　変更差分

参照　[ACD-1.4.txt L411](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.4.txt#L411)　[ACD-1.7-DRAFT.txt L193](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L193)　[review](https://opensource.org/licenses/review-process)

---

#### [TRACE27-0039] Q3の対照実験を最小の行変更まで再現する

学習履歴が違うことを最終出力だけから推定すると、同じ表に圧縮された二つの処理を同一視する。

**完了条件**　元の一致、指定した一行変更の結果、単一行全探索、最小の除去集合を記録する。

ACD 1.7草案　§2.3(b)・§4.2　｜　新規基準3・4（明確さ）

参照　[QUESTIONS-FOR-PRACTITIONERS.md L30](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/QUESTIONS-FOR-PRACTITIONERS.md#L30)　[ACD-1.7-DRAFT.txt L193](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L193)

#### [TRACE27-0039] 出力全24点を比較する標準ライブラリ版の再計算器を加える

対応　Issue案　｜　TRACE27-0039

期待値を計算に使わず、BとWから学習表、固定候補、採点数を復元する。出力一致で特許の結論は出さない。

**確認方法**　0041と0081の個別JSONをそれぞれ引数に渡す。後者では単一行の全探索でも差が出ない。期待値を1ビット変えたコピーは失敗する。

対象　`docs/architecture/acd-1.7-trials/trace27/replay.py`　｜　変更差分

参照　[QUESTIONS-FOR-PRACTITIONERS.md L30](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/QUESTIONS-FOR-PRACTITIONERS.md#L30)　[ACD-1.7-DRAFT.txt L193](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L193)

---

#### [TRACE27-0040] 全体で差が出るのに対象点だけでは差を見落とす件数を示す

最終表、対象の一点、個別行の変更で得られる情報量が異なる。工程の差を、法的な権利の差と混同しやすい。

**完了条件**　2,000例が重複のない三分類になり、失敗した対照も残る。

ACD 1.7草案　§1.8・§2.3(b)・§4.2　｜　新規基準7（必要性）

参照　[ACD-1.7.known-limits.md L115](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7.known-limits.md#L115)　[QUESTIONS-FOR-PRACTITIONERS.md L30](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/QUESTIONS-FOR-PRACTITIONERS.md#L30)　[ACD-OSI-BOTTLENECKS-B10.md L133](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-OSI-BOTTLENECKS-B10.md#L133)

#### [TRACE27-0040] Q3の有限例を三分類し再現手順と限界を記す

対応　Issue案　｜　TRACE27-0040

個別に指定した変更では対象点で971組、別の点だけで676組が分かれた。353組は全点で一致。全行を一つずつ調べる別の実験と区別する。

**確認方法**　0039を全事例に実行し、対象点の差、全表の差、削除集合の数を再集計する。

対象　`docs/architecture/acd-1.7-trials/trace27/RESULTS.md`　｜　変更差分

参照　[ACD-1.7.known-limits.md L115](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7.known-limits.md#L115)　[QUESTIONS-FOR-PRACTITIONERS.md L30](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/QUESTIONS-FOR-PRACTITIONERS.md#L30)　[ACD-OSI-BOTTLENECKS-B10.md L133](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-OSI-BOTTLENECKS-B10.md#L133)
