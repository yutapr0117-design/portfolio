# TRACE27 の手書きの冊 1/2（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-28）／元の zip の sha256: `c1272c240054cb51…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。どれを採ったかは [READINGS-B.md](READINGS-B.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

## 新しいライセンスが必要な場面をどう見分けるか

**最初に決めるのは、誰のどの行為に、どこまで明示の特許許諾が必要か。** 草案 §2.3(b) の「学んだ特徴」に絞ると、採点だけで既存モデルを選んだ人に届くかが残る。選んだモデルの使用にも許諾を広げれば、提供者が自分の素材より前から存在する機能まで許す場合が出てくる。

#### 1　既存案で足りる側から読む

**0002**　比較文書は、すでにあるライセンスを組み合わせた場合と、新しい文を書き足した場合を同じ段落で扱っている。新たな特許許諾を書き足す H1-g が、失敗例でも成功し得る例でもあるように見える。先に整理する。

**0009**　T の241語は、0BSDが適用されるソフトと埋め込み例に加える仮の特許許諾。利用者への条件を増やさず、内容に由来する特徴に関する明文の許諾を置く。**0010**　S の283語では、既定のモデルから別の固定候補へ採点で切り替えた場合の使用にも及ぶ文を足した。英文の差分は一段落。両案とも未発行・未審査。語数は別添の本文だけを空白で分割したもので、0BSDや配布通知を含まない。

**0011**　この比較だけで「既存ライセンスと追加許諾では実現できない」という主張は支持できない。T は1.7の特許許諾の一部を試すための短文で、寄稿時の組合せ制限、非主張の範囲、承継、人格権や献呈を再現しない。TとSの一方を実際に配布する提案でもない。移転、再配布、著作権と特許の許諾主体が違う場面を含めて再検討する。

#### 2　違いを観測してから、条文に戻る

**0007**　1.4にも内容による部分的な因果の記述がある。混合学習を名指したことを一律に許諾拡大として数えない。**0008**　実務者が同じ出力しか持たない場合に、何を区別できるかを問う。

| 試す順序 | 操作 | 見る点 |
| --- | --- | --- |
| **0041** | E2を外す | E4で学習だけが既定表に戻る。選択表の勝者は同じ |
| **0081** | B2の正解を反転 | 二つの経路は既定表に戻る。ほかの一行を試しても全表一致 |
| **0147** | 一行ずつ除去、次に一行を反転 | 一行除去では見えず、A4またはD4の反転で見える。除去だけならA3とA4の同時除去が一例 |

**0040**　結果と計算式を参照。選択だけで変わるときは、入力がなければ結果が違ったという説明だけで、学習の有無を立証できない。Wがその特徴を教えた、体現した、抽出元だった可能性は独立に残す。S が助ける場面ほど、元々ある技術をどこまで提供者に引き受けてもらうのか、逆の質問も必要になる。

#### 3　採用に結びつく証拠だけを残す

**0035**　採用者への確認票は空欄のまま。判断を変えた配布物、行為、権利者、足りない効果を記録する。実例の出所と引用許可が未確認なら外向けの証拠にしない。**0037**　ログを出さない人に義務を追加しない。立証できないことと、許諾条件を満たさないことを区別する。

| 確認結果 | 取る方針 |
| --- | --- |
| 承認済みの一つで目的を達成できる | この事例を必要性の主張から除く |
| Tまたは同等の追加文で足りる | 別紙で足りないと言わない。既存案に戻す判断も残す |
| 選択だけの使用まで明示してほしい | Sとの差と提供者の負担を明示し、草案で実現済みとしない |
| 別紙の方式で解けない具体的な事例が残る | 選定版の文言、対照本文、配布経路、反例を並べて専門家と確認する |
| 実例が取れない | 仮説のまま保持する。シミュレーションを採用実績として数えない |

#### English summary for internal review

What practical release decision would change if a patent permission accompanied 0BSD? A short specimen can name models and outputs, avoid recipient conditions, and rule out termination for litigation. It leaves work to do on contribution scope, non-assertion and succession. A selection-specific extension has a separate cost. It can reach use of a pre-existing feature whose only connection with the examples is a changed winner. In our constructed cases the same complete decision table can be exported after either fitting or selection, even when removing the benchmark changes the answer in both. The observations cannot decide patent scope. We need a documented release decision, including the strongest alternative that would have worked, before relying on this distinction as a practical reason for a new licence.

#### 参照した審査資料

- [OSIの審査手続](https://opensource.org/licenses/review-process)。新規基準の7と8、類似ライセンスとの対照、法的レビューの経緯を照合。追加許諾単体の承認申請は想定しない。
- [OSD](https://opensource.org/osd) と [よくある却下理由](https://opensource.org/licenses/common-reasons-for-rejection-of-licenses)。特許に沈黙する既存本文を、特許許諾の明示的な排除と同じに扱わない。
- [リポジトリ内の比較仮説 H1-g](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-OSI-BOTTLENECKS-B10.md#L127-L142) と [実務者向け質問 Q3](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/QUESTIONS-FOR-PRACTITIONERS.md#L82-L93)。新たな許諾を足す方法との比較は、この案件で試す反論の一つ。OSIの独立した必須試験とは扱わない。
- 原典と版の一覧　／　先頭40組

## 先頭40組　Issue案とPR案

#### [TRACE27-0001] 「数百語」の見積もりを、根拠が移転した後も追えるようにする

短い特許許諾で足りるという説明が、B10の移転案内に着地する。推定と実測を区別しないと1.7の全規定まで再現できると読まれる。

**完了条件**　移動先でH1-gと150〜400語の推定を確認でき、1.7の実測に化けない。

ACD 1.7草案　§2.3・§2.4　｜　新規基準7（必要性）

参照　[REVIEWERS.md L147](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/REVIEWERS.md#L147)　[ACD-OSI-BOTTLENECKS-B10.md L133](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-OSI-BOTTLENECKS-B10.md#L133)

#### [TRACE27-0001] H1-gの表に直接リンクし、見積もりの対象を限定する

対応　Issue案　｜　TRACE27-0001

REVIEWERS.md の基準行 147 を更新する。変更するのは説明部分だけで、比較元の条文は維持する。

See [B10, H1-g](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-OSI-BOTTLENECKS-B10.md#L133) for the estimate behind “a few hundred words”. It concerns the patent proposal above, not the cost of reproducing every undertaking in a successor draft.

**確認方法**　変更箇所を前後の段落と照合する。移動先でH1-gと150〜400語の推定を確認でき、1.7の実測に化けない。 既存の参照チェックと更新日の扱いも採用時に確認する。

対象　`LICENSES/REVIEWERS.md`　｜　変更差分

参照　[REVIEWERS.md L147](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/REVIEWERS.md#L147)　[ACD-OSI-BOTTLENECKS-B10.md L133](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-OSI-BOTTLENECKS-B10.md#L133)

---

#### [TRACE27-0002] 既製の組合せが失敗した根拠に、成功し得るH1-gが混ざる

H1-gを既存の組合せで足りないという文の根拠に置き、数行後には穴を埋められる例にも挙げている。

**完了条件**　承認済み本文をそのまま組み合わせた場合と、新しく条文を起草する場合を別々に読める。

ACD 1.7草案　§2.3・§4.1　｜　新規基準7（必要性）

参照　[ACD-1.0.comparison.md L147](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.0.comparison.md#L147)　[ACD-OSI-BOTTLENECKS-B10.md L133](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-OSI-BOTTLENECKS-B10.md#L133)

#### [TRACE27-0002] 既存条文の組合せと、新たな特許許諾の検討を分ける

対応　Issue案　｜　TRACE27-0002

ACD-1.0.comparison.md の基準行 147 を更新する。変更するのは説明部分だけで、比較元の条文は維持する。

(gap measurements §1.133). The separate pledge considered in H1-f and the custom grant in H1-g are different tests.

**確認方法**　変更箇所を前後の段落と照合する。承認済み本文をそのまま組み合わせた場合と、新しく条文を起草する場合を別々に読める。 既存の参照チェックと更新日の扱いも採用時に確認する。

対象　`LICENSES/ACD-1.0.comparison.md`　｜　変更差分

参照　[ACD-1.0.comparison.md L147](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.0.comparison.md#L147)　[ACD-OSI-BOTTLENECKS-B10.md L133](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-OSI-BOTTLENECKS-B10.md#L133)

---

#### [TRACE27-0003] 別紙を落とした再配布でも権利と発見可能性を分けて記録する

0BSD配布の下流で作者の別紙を再取得できない場合がある。直接付与の存続と、下流が条文を読めることを一つの結論にしている。

**完了条件**　直接付与で、写しにも外部記録にも通知が残らない例を読んでも、消滅や到達を自動判定しない。

ACD 1.7草案　§2.4・§4.2　｜　OSD 7・新規基準7

参照　[ACD-OSI-BOTTLENECKS-B10.md L129](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-OSI-BOTTLENECKS-B10.md#L129)　[0BSD](https://opensource.org/license/0bsd)

#### [TRACE27-0003] H1-gの「通知と一緒に移る」に無表示の反例を加える

対応　Issue案　｜　TRACE27-0003

ACD-OSI-BOTTLENECKS-B10.md の基準行 129 を更新する。変更するのは説明部分だけで、比較元の条文は維持する。

H1-f は別の誓約、H1-g は追加の許諾を扱う。誰が誰に何を与えるかと、受領者がその文を入手できるかは別に確かめる。例えば [0BSD](https://opensource.org/license/0bsd) 自体は再配布者に通知の保存を求めない。別紙が落ちた写しで、直接の許諾が消えたとも、受領者がその許諾を確認できるとも、これだけでは言えない。

**確認方法**　変更箇所を前後の段落と照合する。直接付与で、写しにも外部記録にも通知が残らない例を読んでも、消滅や到達を自動判定しない。 既存の参照チェックと更新日の扱いも採用時に確認する。

対象　`LICENSES/ACD-OSI-BOTTLENECKS-B10.md`　｜　変更差分

参照　[ACD-OSI-BOTTLENECKS-B10.md L129](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-OSI-BOTTLENECKS-B10.md#L129)　[0BSD](https://opensource.org/license/0bsd)

---

#### [TRACE27-0004] 未掲載の例外を機械で読めないと一律に扱う記述を改める

REVIEWERSの説明とB10で、未掲載の例外の扱いが異なる。登録状況だけから個別製品の認識結果は導けない。

**完了条件**　WITHの右辺と組合せ全体の識別を区別し、特定の走査器の挙動を予告しない。

ACD 1.7草案　§10.1・§10.2　｜　新規基準7（必要性）

参照　[ACD-OSI-BOTTLENECKS-B10.md L139](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-OSI-BOTTLENECKS-B10.md#L139)　[SPDX](https://spdx.github.io/spdx-spec/v2.3.1/SPDX-license-expressions/#d44-exception-with-operator)　[REVIEWERS.md L135](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/REVIEWERS.md#L135)

#### [TRACE27-0004] SPDX 2.3.1の記法と走査器の実測を分離する

対応　Issue案　｜　TRACE27-0004

ACD-OSI-BOTTLENECKS-B10.md の基準行 139 を更新する。変更するのは説明部分だけで、比較元の条文は維持する。

- **書ける (2) 識別子**　[SPDX 2.3.1 Annex D.4.4](https://spdx.github.io/spdx-spec/v2.3.1/SPDX-license-expressions/#d44-exception-with-operator) で未掲載の例外として表す場合、組合せ全体に一つの `LicenseRef` を使う。`WITH` の右側に任意の名前は置けない。式の妥当性、対応する全文を得られるか、個別の走査器が何と認識するかは別々に調べる。追加した文の法的レビューも別に残る。

**確認方法**　変更箇所を前後の段落と照合する。WITHの右辺と組合せ全体の識別を区別し、特定の走査器の挙動を予告しない。 既存の参照チェックと更新日の扱いも採用時に確認する。

対象　`LICENSES/ACD-OSI-BOTTLENECKS-B10.md`　｜　変更差分

参照　[ACD-OSI-BOTTLENECKS-B10.md L139](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-OSI-BOTTLENECKS-B10.md#L139)　[SPDX](https://spdx.github.io/spdx-spec/v2.3.1/SPDX-license-expressions/#d44-exception-with-operator)　[REVIEWERS.md L135](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/REVIEWERS.md#L135)

---

#### [TRACE27-0005] 比較の三要素のうち訴訟時の扱いを別紙の仕様に戻す

§8.1と§8.4だけを挙げると、別紙に訴訟終了条項を加えた案も同等と扱いかねない。1.7では§8.2が責任制限に変わっている。

**完了条件**　特許訴訟で終了する仮案を同じ組合せから外せる。条番号は1.4と明記する。

ACD 1.7草案　§2.4・§4.1　｜　新規基準7（必要性）

参照　[ACD-1.0.comparison.md L150](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.0.comparison.md#L150)　[ACD-1.4.txt L397](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.4.txt#L397)

#### [TRACE27-0005] 1.4 §8.2の終了防止を比較条件に明記する

対応　Issue案　｜　TRACE27-0005

ACD-1.0.comparison.md の基準行 150 を更新する。変更するのは説明部分だけで、比較元の条文は維持する。

modelled on ACD-1.4 §§8.1 and 8.4, preserving the protection against termination in §8.2, for instance

**確認方法**　変更箇所を前後の段落と照合する。特許訴訟で終了する仮案を同じ組合せから外せる。条番号は1.4と明記する。 既存の参照チェックと更新日の扱いも採用時に確認する。

対象　`LICENSES/ACD-1.0.comparison.md`　｜　変更差分

参照　[ACD-1.0.comparison.md L150](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.0.comparison.md#L150)　[ACD-1.4.txt L397](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.4.txt#L397)

---

#### [TRACE27-0006] Q3の冒頭で学習を唯一の判定条件に見せない

学習がない結果でも、説明書が当該の手順を教えている場合がある。設問冒頭だけでは1.4の後半と1.7の抽出を落としやすい。

**完了条件**　再学習をしない抽出と、既存実装への教示の二例を後続の引用に結び付けられる。

ACD 1.7草案　§1.8・§2.3(b)　｜　新規基準3・4（明確さ）

参照　[QUESTIONS-FOR-PRACTITIONERS.md L30](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/QUESTIONS-FOR-PRACTITIONERS.md#L30)　[ACD-1.4.txt L421](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.4.txt#L421)　[ACD-1.7-DRAFT.txt L193](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L193)

#### [TRACE27-0006] Q3で両版に共通する教示と実装を先に示す

対応　Issue案　｜　TRACE27-0006

QUESTIONS-FOR-PRACTITIONERS.md の基準行 30 を更新する。変更するのは説明部分だけで、比較元の条文は維持する。

The draft replaces a test of whether the feature results from the content, at least in part, with four links to check. Both texts expressly address teaching and embodiment.

**確認方法**　変更箇所を前後の段落と照合する。再学習をしない抽出と、既存実装への教示の二例を後続の引用に結び付けられる。 既存の参照チェックと更新日の扱いも採用時に確認する。

対象　`LICENSES/QUESTIONS-FOR-PRACTITIONERS.md`　｜　変更差分

参照　[QUESTIONS-FOR-PRACTITIONERS.md L30](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/QUESTIONS-FOR-PRACTITIONERS.md#L30)　[ACD-1.4.txt L421](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.4.txt#L421)　[ACD-1.7-DRAFT.txt L193](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L193)

---

#### [TRACE27-0007] 共同学習を一律に許諾拡大と読める箇所で、従来の部分的因果を残す

既知の限界は他素材との学習を拡大と要約している。変更一覧は、1.4の部分的因果と、Workへの追加を§8.1に戻す文も取り上げる。

**完了条件**　混合データで学んだ事実だけでは旧版との差を断定せず、何がWorkに加わったのかを問う。

ACD 1.7草案　§2.3(b)　｜　新規基準3・4（明確さ）

参照　[ACD-1.7.known-limits.md L115](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7.known-limits.md#L115)　[CHANGES-ACD-1.7.txt L182](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/CHANGES-ACD-1.7.txt#L182)　[ACD-1.4.txt L420](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.4.txt#L420)

#### [TRACE27-0007] 既知の限界9で拡大を主張できる比較例を限定する

対応　Issue案　｜　TRACE27-0007

ACD-1.7.known-limits.md の基準行 115 を更新する。変更するのは説明部分だけで、比較元の条文は維持する。

For joint training, ACD-1.4 already spoke of a feature resulting in part from the content. This draft expressly includes learning with other material. To show a gain in scope, identify the feature and explain why Section 8.4 of ACD-1.4 would have left it to Section 8.1. A benchmark that merely helps select a model illustrates the possible loss described in item 1.7-18. Compare items 1.7-18 and 1.7-19 of `CHANGES-ACD-1.7.txt`.

**確認方法**　変更箇所を前後の段落と照合する。混合データで学んだ事実だけでは旧版との差を断定せず、何がWorkに加わったのかを問う。 既存の参照チェックと更新日の扱いも採用時に確認する。

対象　`LICENSES/ACD-1.7.known-limits.md`　｜　変更差分

参照　[ACD-1.7.known-limits.md L115](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7.known-limits.md#L115)　[CHANGES-ACD-1.7.txt L182](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/CHANGES-ACD-1.7.txt#L182)　[ACD-1.4.txt L420](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.4.txt#L420)

---

#### [TRACE27-0008] 同じ結果を返す二つの処理をQ3で区別できるか

利用者が持つ最終表を比較しても、再推定と既存表の選択が同じ振る舞いをすることがある。

**完了条件**　既存の記録だけで回答でき、識別不能を答えとして残せる。記録義務を作らない。

ACD 1.7草案　§2.3(b)・§4.2　｜　新規基準3・4（明確さ）

参照　[QUESTIONS-FOR-PRACTITIONERS.md L93](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/QUESTIONS-FOR-PRACTITIONERS.md#L93)　[ACD-1.7.known-limits.md L107](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7.known-limits.md#L107)

#### [TRACE27-0008] 最終出力が一致する場合の追問を実務者向けに追加する

対応　Issue案　｜　TRACE27-0008

QUESTIONS-FOR-PRACTITIONERS.md の基準行 93 を更新する。補足は任意の検証例として扱う。

separately.

Optional check for the 1.7 draft, §2.3(b). Two runs export the same decision table. One fits to examples from the Work. The other scores two fixed tables against those examples and selects one. Which record, if available, distinguishes how the disputed entry arose? If removing one example changes both runs in the same way, what remains unknown? This exercise asks for no new records as a condition of use.

**確認方法**　変更箇所を前後の段落と照合する。既存の記録だけで回答でき、識別不能を答えとして残せる。記録義務を作らない。 既存の参照チェックと更新日の扱いも採用時に確認する。

対象　`LICENSES/QUESTIONS-FOR-PRACTITIONERS.md`　｜　変更差分

参照　[QUESTIONS-FOR-PRACTITIONERS.md L93](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/QUESTIONS-FOR-PRACTITIONERS.md#L93)　[ACD-1.7.known-limits.md L107](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7.known-limits.md#L107)

---

#### [TRACE27-0009] 0BSDに加える特許許諾の長さを、比較できる実文で測る

H1-gの150〜400語は推定。比較可能な実文がないと、必要な制約が入っているかを反証できない。

**完了条件**　直接付与・特許請求項の範囲・無条件・不終了・モデルと出力・特徴の由来を別々に指せる。

ACD 1.7草案　§1.7・§2.3・§2.4・§4.1　｜　新規基準7（必要性）

参照　[ACD-OSI-BOTTLENECKS-B10.md L133](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-OSI-BOTTLENECKS-B10.md#L133)　[0BSD](https://opensource.org/license/0bsd)　[ACD-1.7-DRAFT.txt L180](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L180)

#### [TRACE27-0009] 内容と特徴の関係を残した英語試案Tを追加する

対応　Issue案　｜　TRACE27-0009

比較対象を単独の提供者によるソフトウェアと埋め込み例に絞った。特許部分241語。第三者の権利、寄稿、承継、献呈、各国での効力を再現したとは扱わない。

**確認方法**　本文だけを空白で分割し241語。学習せず既存モデルを選んだだけなら、内容とのつながりをどこから読むかを問う。

対象　`docs/architecture/acd-1.7-trials/trace27/T.md`　｜　変更差分

参照　[ACD-OSI-BOTTLENECKS-B10.md L133](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-OSI-BOTTLENECKS-B10.md#L133)　[0BSD](https://opensource.org/license/0bsd)　[ACD-1.7-DRAFT.txt L180](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L180)

---

#### [TRACE27-0010] 選んだだけの既存モデルに許諾を広げると誰が負担するか

特許保有者がすでに完成したモデルの選択まで引き受けるかで、必要な別紙の範囲が変わる。

**完了条件**　採点による選択で既定値が変わる場合と変わらない場合、選んだ後の使用と販売を分ける。

ACD 1.7草案　§1.8・§2.3(b)・§6.1　｜　新規基準7（必要性）

参照　[ACD-OSI-BOTTLENECKS-B10.md L133](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-OSI-BOTTLENECKS-B10.md#L133)　[0BSD](https://opensource.org/license/0bsd)　[ACD-1.7-DRAFT.txt L180](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L180)

#### [TRACE27-0010] 選択による既存モデルの使用だけを追加した試案Sを置く

対応　Issue案　｜　TRACE27-0010

Tに42語の独立した段落を追加。追加の経路は既定モデルを置き換えたときの使用に限る。選択先の全権利を取得するという意味を持たせない。

**確認方法**　Sの追加段落を除くとTと一致する。想定した請求項にかかる機能が選択前からある場合で、提供者側の拡大負担を記録する。

対象　`docs/architecture/acd-1.7-trials/trace27/S.md`　｜　変更差分

参照　[ACD-OSI-BOTTLENECKS-B10.md L133](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-OSI-BOTTLENECKS-B10.md#L133)　[0BSD](https://opensource.org/license/0bsd)　[ACD-1.7-DRAFT.txt L180](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L180)

---

#### [TRACE27-0011] 別添の42語で何が動き、何が残るか

選択を含めれば別紙を短くできるというだけでは、権利の広がりが必要以上でないかを判断できない。

**完了条件**　判定表に学習、入替あり、入替なしを各1行置く。Tと草案で教示・実装・抽出が残る場合は保留する。

ACD 1.7草案　§2.3(b)・§4.1　｜　新規基準7（必要性）

参照　[ACD-OSI-BOTTLENECKS-B10.md L133](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-OSI-BOTTLENECKS-B10.md#L133)　[ACD-1.7-DRAFT.txt L193](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L193)　[QUESTIONS-FOR-PRACTITIONERS.md L30](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/QUESTIONS-FOR-PRACTITIONERS.md#L30)

#### [TRACE27-0011] TとSを選択前後の3経路で照合する

対応　Issue案　｜　TRACE27-0011

Compare three routes. A feature learned from the examples can engage the shared language in T and S. Fixed candidates and a changed winner open a separate use route in S. Scoring that keeps the default does not trigger that route. In every row identify the actor, the claim and the act before comparing coverage.

**確認方法**　仮定を一つずつ確認する。判定表に学習、入替あり、入替なしを各1行置く。Tと草案で教示・実装・抽出が残る場合は保留する。

対象　`docs/architecture/acd-1.7-trials/trace27/notes/TRACE27-0011.md`　｜　変更差分

参照　[ACD-OSI-BOTTLENECKS-B10.md L133](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-OSI-BOTTLENECKS-B10.md#L133)　[ACD-1.7-DRAFT.txt L193](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L193)　[QUESTIONS-FOR-PRACTITIONERS.md L30](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/QUESTIONS-FOR-PRACTITIONERS.md#L30)

---

#### [TRACE27-0012] 別紙の短さを、省略した動詞まで含めて評価する

TとSの列挙では貸与、賃貸、保管、所持等が落ちる。販売や移転だけで全行為が読めると仮定しない。

**完了条件**　貸出、賃貸、保管、所持を個別に採点し、語がない場合と実質的に届かない場合を別欄にする。

ACD 1.7草案　§2.3・§1.12　｜　新規基準3・4（明確さ）

参照　[ACD-1.7-DRAFT.txt L180](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L180)　[ACD-OSI-BOTTLENECKS-B10.md L133](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-OSI-BOTTLENECKS-B10.md#L133)

#### [TRACE27-0012] 特許許諾の動詞を行為ごとに訳し分ける

対応　Issue案　｜　TRACE27-0012

Trace an appliance held in a warehouse, lent to an evaluator, then leased. Section 2.3 names keeping, possession, lending and leasing. The short texts name transfer and use. Ask which event, if any, needs a separate express verb. Count an omission before calling it a loss of rights.

**確認方法**　仮定を一つずつ確認する。貸出、賃貸、保管、所持を個別に採点し、語がない場合と実質的に届かない場合を別欄にする。

対象　`docs/architecture/acd-1.7-trials/trace27/notes/TRACE27-0012.md`　｜　変更差分

参照　[ACD-1.7-DRAFT.txt L180](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L180)　[ACD-OSI-BOTTLENECKS-B10.md L133](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-OSI-BOTTLENECKS-B10.md#L133)

---

#### [TRACE27-0013] 同じ表の使用者と販売者で選択例外を分離する

事前学習した装置を選んで顧客に販売し、顧客が稼働させた。選択とその後の行為者が異なる。

**完了条件**　選ぶ人、売る人、使う人と、それぞれが頼る文を3列に記す。

ACD 1.7草案　§2.3(b)・§2.4　｜　新規基準7（必要性）

参照　[ACD-1.7-DRAFT.txt L193](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L193)　[ACD-1.7-DRAFT.txt L207](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L207)

#### [TRACE27-0013] Sを選択後の再販に拡張しない事例を置く

対応　Issue案　｜　TRACE27-0013

In S the added sentence speaks of use. Establish whether the buyer is using the model selected by the benchmark. Check the seller’s sale under the common paragraph separately. A model-use finding alone does not resolve the sale.

**確認方法**　仮定を一つずつ確認する。選ぶ人、売る人、使う人と、それぞれが頼る文を3列に記す。

対象　`docs/architecture/acd-1.7-trials/trace27/notes/TRACE27-0013.md`　｜　変更差分

参照　[ACD-1.7-DRAFT.txt L193](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L193)　[ACD-1.7-DRAFT.txt L207](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L207)

---

#### [TRACE27-0014] 追加した特許許諾の起点は公開だけで足りるか

一社だけが守秘義務も代理関係もなく通知付きの実装を受領し、一般公開は翌月になる。

**完了条件**　非公開納入時と一般公開時を別々に記録し、publication の意味が未確定なら同日と扱わない。

ACD 1.7草案　§10.2・§2.4　｜　新規基準3・4（明確さ）

参照　[ACD-1.7-DRAFT.txt L549](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L549)　[ACD-1.7-DRAFT.txt L207](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L207)

#### [TRACE27-0014] 秘密でない一社への先行提供を比較に加える

対応　Issue案　｜　TRACE27-0014

A release to one independent recipient can qualify under the draft. T and S start on publication of the notice. Record the meaning of publication for a private delivery before assigning the start date. A public mirror a month later may supply evidence for only one of the two dates.

**確認方法**　仮定を一つずつ確認する。非公開納入時と一般公開時を別々に記録し、publication の意味が未確定なら同日と扱わない。

対象　`docs/architecture/acd-1.7-trials/trace27/notes/TRACE27-0014.md`　｜　変更差分

参照　[ACD-1.7-DRAFT.txt L549](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L549)　[ACD-1.7-DRAFT.txt L207](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L207)

---

#### [TRACE27-0015] 共同所有だが許諾できない請求項で残る保護を特定する

Aは共有者だが他者の同意がなく、仮定上は無償許諾できない。Tの許諾権限だけを見てACDの効果全部を比較してしまう。

**完了条件**　支配を欠く期間、Aの行使約束、共同所有者の権限を分け、第三者の許諾を仮定しない。

ACD 1.7草案　§1.7・§2.3・§2.5(b)　｜　新規基準7（必要性）

参照　[ACD-1.7-DRAFT.txt L90](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L90)　[ACD-1.7-DRAFT.txt L234](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L234)　[ACD-1.7-DRAFT.txt L397](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L397)

#### [TRACE27-0015] 許諾と不行使を別行にした共同所有例を加える

対応　Issue案　｜　TRACE27-0015

Stipulate an owned claim meeting the act and causal tests but no control at any relevant time. Check the draft’s personal non-assertion covenant separately. T and S supply no matching express covenant. Obtain the co-owner’s position independently.

**確認方法**　仮定を一つずつ確認する。支配を欠く期間、Aの行使約束、共同所有者の権限を分け、第三者の許諾を仮定しない。

対象　`docs/architecture/acd-1.7-trials/trace27/notes/TRACE27-0015.md`　｜　変更差分

参照　[ACD-1.7-DRAFT.txt L90](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L90)　[ACD-1.7-DRAFT.txt L234](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L234)　[ACD-1.7-DRAFT.txt L397](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L397)

---

#### [TRACE27-0016] 権限回復後の許諾を回復前の出荷へ遡らせない

公開時は有償同意が必要で、翌年に限って無償許諾が可能になった。公開からの直接付与という文と後発権限の時点が交差する。

**完了条件**　公開・権限取得・二度の出荷の日付と、遡及に関する保留を残す。

ACD 1.7草案　§1.7・§2.3・§2.4　｜　新規基準3・4（明確さ）

参照　[ACD-1.7-DRAFT.txt L90](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L90)　[ACD-1.7-DRAFT.txt L180](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L180)　[ACD-1.7-DRAFT.txt L207](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L207)

#### [TRACE27-0016] 制約が外れた日で二つの請求項を照合する

対応　Issue案　｜　TRACE27-0016

Separate two shipments, one before and one after control first exists. Test the later shipment first. For the earlier act, ask whether the start clause settles accrued liability. Do not fill that gap by backdating authority.

**確認方法**　仮定を一つずつ確認する。公開・権限取得・二度の出荷の日付と、遡及に関する保留を残す。

対象　`docs/architecture/acd-1.7-trials/trace27/notes/TRACE27-0016.md`　｜　変更差分

参照　[ACD-1.7-DRAFT.txt L90](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L90)　[ACD-1.7-DRAFT.txt L180](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L180)　[ACD-1.7-DRAFT.txt L207](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L207)

---

#### [TRACE27-0017] 出願の譲渡後に登録された特許の扱いを比べる

出願中に資産移転があり、登録された時点では元の提供者に許諾権限がない。

**完了条件**　譲渡人の約束と譲受人に対する効力を別欄にし、出願の定義だけで許諾済みにしない。

ACD 1.7草案　§1.7・§7.2・§7.5　｜　新規基準7（必要性）

参照　[ACD-1.7-DRAFT.txt L90](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L90)　[ACD-1.7-DRAFT.txt L433](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L433)　[ACD-1.7-DRAFT.txt L463](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L463)

#### [TRACE27-0017] 出願と成立した請求項の二段階を残す

対応　Issue案　｜　TRACE27-0017

Track who controlled the application, who later controlled the granted claim and what the transfer said. The draft addresses the application and transfer. Its definition alone does not establish an effective licence from the new owner. Neither short text spells out that chain.

**確認方法**　仮定を一つずつ確認する。譲渡人の約束と譲受人に対する効力を別欄にし、出願の定義だけで許諾済みにしない。

対象　`docs/architecture/acd-1.7-trials/trace27/notes/TRACE27-0017.md`　｜　変更差分

参照　[ACD-1.7-DRAFT.txt L90](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L90)　[ACD-1.7-DRAFT.txt L433](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L433)　[ACD-1.7-DRAFT.txt L463](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L463)

---

#### [TRACE27-0018] 実施を委託した工場が利用者でもある場合を切り分ける

工場は注文分を製造しているが、余剰分を自社ブランドでも製造する。委託者のhave madeだけでは後者の説明にならない。

**完了条件**　委託分と自社分に異なる行を作り、対象の組合せと直接許諾を各行で確認する。

ACD 1.7草案　§2.3(a)・§2.4　｜　新規基準7（必要性）

参照　[ACD-1.7-DRAFT.txt L180](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L180)　[ACD-1.7-DRAFT.txt L207](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L207)　[UPL-1.0](https://opensource.org/license/upl-1.0)

#### [TRACE27-0018] 製造委託と独自の量産を分けて比較する

対応　Issue案　｜　TRACE27-0018

Identify a direct grant to the factory for its independent production. Reevaluate the combination actually manufactured. UPL also expressly addresses having made, so the outsourcing verb alone does not differentiate the proposal.

**確認方法**　仮定を一つずつ確認する。委託分と自社分に異なる行を作り、対象の組合せと直接許諾を各行で確認する。

対象　`docs/architecture/acd-1.7-trials/trace27/notes/TRACE27-0018.md`　｜　変更差分

参照　[ACD-1.7-DRAFT.txt L180](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L180)　[ACD-1.7-DRAFT.txt L207](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L207)　[UPL-1.0](https://opensource.org/license/upl-1.0)

---

#### [TRACE27-0019] 寄稿だけで加わる人の許諾主体が別紙に現れない

管理者が別紙を公開しても、パッチ提供者が同じ許諾をしたことにはならない。逆に草案も事前表示などの成立要件がある。

**完了条件**　サイト所有者、本人、雇用主の3者ごとに権限と表示を確認し、欠ける場合を残す。

ACD 1.7草案　§1.11・§10.4・§2.3　｜　新規基準6（履行可能性）

参照　[ACD-1.7-DRAFT.txt L121](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L121)　[ACD-1.7-DRAFT.txt L584](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L584)　[ACD-1.7-DRAFT.txt L200](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L200)

#### [TRACE27-0019] 投稿画面と明示の配布通知を対応させる

対応　Issue案　｜　TRACE27-0019

Trace one patch with prior venue notice and one without it. Test authority, purpose, exclusions, confidentiality and any separate release by the sender. T and S require an identified grantor. An operator’s own notice supplies no evidence of another person’s authority.

**確認方法**　仮定を一つずつ確認する。サイト所有者、本人、雇用主の3者ごとに権限と表示を確認し、欠ける場合を残す。

対象　`docs/architecture/acd-1.7-trials/trace27/notes/TRACE27-0019.md`　｜　変更差分

参照　[ACD-1.7-DRAFT.txt L121](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L121)　[ACD-1.7-DRAFT.txt L584](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L584)　[ACD-1.7-DRAFT.txt L200](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L200)

---

#### [TRACE27-0020] 初回収録後に新しい連携先が増えたときの組合せ

P版に取り込んだ後、P+1で別の拡張モジュールが加わる。初回収録時の組合せと後発の連携先は違う。

**完了条件**　初回に含まれない拡張を明記し、未収録なら送付時を見る。単独の侵害仮定を混ぜない。

ACD 1.7草案　§2.3(a)・§10.4　｜　新規基準7（必要性）

参照　[ACD-1.7-DRAFT.txt L200](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L200)　[BSD-2-Clause-Patent](https://opensource.org/license/bsd-2-clause-patent)

#### [TRACE27-0020] 寄稿者の特許負担を二つの時点で比較する

対応　Issue案　｜　TRACE27-0020

Assume the grantor applied the draft solely through contribution. Identify the first inclusion snapshot and the later module. T and S do not carry this contribution cap. BSD+Patent imposes its own necessary-infringement and addition-time tests. Each needs a separate finding.

**確認方法**　仮定を一つずつ確認する。初回に含まれない拡張を明記し、未収録なら送付時を見る。単独の侵害仮定を混ぜない。

対象　`docs/architecture/acd-1.7-trials/trace27/notes/TRACE27-0020.md`　｜　変更差分

参照　[ACD-1.7-DRAFT.txt L200](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L200)　[BSD-2-Clause-Patent](https://opensource.org/license/bsd-2-clause-patent)

---

#### [TRACE27-0021] 別ファイルを後で公開した寄稿者のonlyを比較に残す

一人が寄稿したXとは別にYに直接通知する。全体でonlyを判定するとXの組合せ上限まで変わり得る。

**完了条件**　XとYの重なりがゼロの図を作り、上限の消長が読みに依存することを残す。

ACD 1.7草案　§1.3・§2.3・§10.2　｜　新規基準3・4（明確さ）

参照　[ACD-1.7.known-limits.md L147](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7.known-limits.md#L147)　[ACD-1.7-DRAFT.txt L200](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L200)　[ACD-1.7-DRAFT.txt L549](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L549)

#### [TRACE27-0021] LH-144の二つの読みを別紙の適用単位で試す

対応　Issue案　｜　TRACE27-0021

Run the cap once per contribution and once per person’s combined Work. T and S identify software in a release notice, so their unit of comparison is different. A later non-overlapping release is the control.

**確認方法**　仮定を一つずつ確認する。XとYの重なりがゼロの図を作り、上限の消長が読みに依存することを残す。

対象　`docs/architecture/acd-1.7-trials/trace27/notes/TRACE27-0021.md`　｜　変更差分

参照　[ACD-1.7.known-limits.md L147](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7.known-limits.md#L147)　[ACD-1.7-DRAFT.txt L200](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L200)　[ACD-1.7-DRAFT.txt L549](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L549)

---

#### [TRACE27-0022] 抽出した既存ルールを学習の記録がないだけで外さない

モデルを再学習せず、配布コードの定数を読んで閾値だけを書き出す。評価で既存候補を選ぶ場合と見かけが似ている。

**完了条件**　入力箇所、変換先、コピーかどうかを指定し、単なる候補採点と区別する。

ACD 1.7草案　§2.3(b)・§1.8　｜　新規基準3・4（明確さ）

参照　[ACD-1.7-DRAFT.txt L193](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L193)　[ACD-1.7-DRAFT.txt L102](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L102)

#### [TRACE27-0022] 固定辞書から閾値を読む反例を追加する

対応　Issue案　｜　TRACE27-0022

Trace the exact value read and the transformation applied. Check extraction separately from learning. If the output is just a copy, classify the copied part before using the Result route. A frozen checkpoint does not settle the question.

**確認方法**　仮定を一つずつ確認する。入力箇所、変換先、コピーかどうかを指定し、単なる候補採点と区別する。

対象　`docs/architecture/acd-1.7-trials/trace27/notes/TRACE27-0022.md`　｜　変更差分

参照　[ACD-1.7-DRAFT.txt L193](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L193)　[ACD-1.7-DRAFT.txt L102](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L102)

---

#### [TRACE27-0023] 採点表自体が判定方法を教える例を残す

正解例だけのベンチマークに、正解を生成する明示の手順を追加する。学習ログはどちらにもない。

**完了条件**　選択結果を固定したまま説明書の有無だけを変更し、手順と出力一致を区別する。

ACD 1.7草案　§2.3(b)・§1.9　｜　新規基準3・4（明確さ）

参照　[ACD-1.7-DRAFT.txt L193](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7-DRAFT.txt#L193)　[ACD-1.7.known-limits.md L115](https://github.com/yutapr0117-design/portfolio/blob/fb8981eba4ffb1910a404db8aa079eeb5eee5201/LICENSES/ACD-1.7.known-limits.md#L115)
