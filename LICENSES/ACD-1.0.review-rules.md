---
file: LICENSES/ACD-1.0.review-rules.md
audience: OSI license-review / license-discuss participants, licence reviewers, 監査人
last-updated: 2026-12-30
canonical-ref: LICENSES/ACD-1.0.review-corpus.md (アーカイブ全体の測定) / LICENSES/ACD-1.0.review-precedents.md (個別スレッドの読み) / LICENSES/ACD-1.0.board-decisions.md (理事会の決定) / LICENSES/rounds/ (原典の保存)
---

# OSI が**公表している規則**を原典で読んだもの（§1.70 / §1.76 / §1.81 / §1.82 / §1.86）

**この file は `ACD-1.0.review-corpus.md` から 2026-09-15 に切り出した。** 分けた理由は
行数ではなく**資料の種類**である ——**本 file は「OSI が公表しているページ」を原典で読んだ記録**で、
corpus は**メーリングリストのアーカイブ全体を測った記録**、`review-precedents.md` は
**個別スレッドの読み**、`board-decisions.md` は**理事会という別の発話主体の記録**である。

**資料の種類を分ける。公表ページの規則、リスト上の議論・勧告・決定通知、理事会議事録を区別し、決定の通知と議事録は突き合わせる。**
**1 つの file に置くと「誰が言ったか」が節の位置から読めなくなる。**

**節番号は動かしていない。** §1.70 は §1.70 のまま、この file にある ——
**既存の参照をすべて有効に保つため**（`review-precedents.md` / `review-corpus.md` の分割と同じ規約）。
**新しい節をどこに足すかの規則**: **公表ページの逐条 → 本 file、アーカイブ全体の測定 → corpus、
個別スレッドの読み → precedents、理事会の決定 → board-decisions。**

## 1.70 **新規ライセンスに適用される 8 つの基準**（原典・2026-09-11 取得）と、ACD-1.0 の当たり方

**このドシエは、これを一度も条ごとに当てていなかった。** `review-process` ページは #77 で
「提出時に何を出すか」のために読んだが、**同じページの「License approval standards」節、
すなわち承認の基準そのものは、`Standard for New Licenses` という語で 1 度引用しただけだった**
（R5・§1.67）。**逐語は以下**（`https://opensource.org/licenses/review-process` ——
ページ自身が *"Last modified on March 13, 2024"* と述べている。2026-09-11 取得）。

**⚠ 検出器の注意**: このページを最初に走査したとき「該当なし」と出た ——
**`Standard for New Licenses` を大文字のまま探したが、ページ上の見出しは
`Standard for new licenses` である。** 大小の 1 文字で「基準は存在しない」と読むところだった。

| # | 逐語（*"In addition to meeting the Open Source Definition, the following standards apply to new licenses"*） | ACD-1.0 の位置 |
|---|---|---|
| 1 | *"The license must be **reusable**, meaning that it can be used by any licensor **without changing the terms** or **having the terms achieve a different result for a different licensor**"* | **前半は測ってある** —— 固有名詞 0・条項の置換テキスト 0（§16.1 の推奨 notice の雛形 1 欄を除く）・採用に本文編集は不要（§4b）。**後半は我々が一度も検討していない** —— **§12（人格権）は法域によって効果が変わる**（放棄できる法域では放棄、できない法域では不行使の合意）。**これは条項が licensor を区別しているのではなく法が異なるのだが、「異なる licensor には異なる結果になる」と読まれうる。**（`against.md` #129）**同じ日に、同じ corpus から答えが出た** —— **OSC License v1 は、「MIT の免責がドイツ法では効かない」ことを理由に承認されている**（§1.69・委員会の理由書: *"under German law, an attempt to disclaim liability that cannot lawfully be disclaimed might create greater liability than necessary for the copyright owner"*）。**MIT は承認されたままである。****つまり OSI は、効果が法域で変わるライセンスを承認しており、しかも「効果が法域で変わること」を理由に別のライセンスを承認した。** ゆえに基準 1 の第 2 枝は「効果に法域差があってはならない」とは読めず、**「本文が特定の licensor に合わせて作られていてはならない」**（第 1 枝と同じ趣旨）と読むほかない。**§12 の本文はどの licensor に対しても同一である。**（**2026-12-25 補い**: 特許の側の前例は委員会の CAL の推薦に在る —— `against.md` #129 の同じ日の追記。英語の答えは `REVIEWERS.md` の基準の表。） 併せて、*"to the fullest extent permitted by law"* 型の免責と §15.4 の可分性は**承認済みライセンスに遍在する**同型の構造である |
| 2 | *"The license does not have terms that **structurally put the licensor in a more favored position** than any licensee"* | **受領者に条件が無いことだけでは、この基準に答えきれない。** §10.1 と Dedicator の約束（§5・§12）は受領者に有利だが、§13 の無保証と §14 の責任制限は Dedicator を保護する。「licensor にだけ有利なのは §11 の商標のみ」という旧評価は撤回する。凍結 1.0 の §2.6 は所定の条件で貢献者が Dedicator になる条であり、後の版の特定義務をここへ読み込まない（2026-12-01 訂正）。これらの保護があることと、それが基準 2 の禁止する構造的優遇に当たることは別の判断であり、本文の権利・義務・保護を役割ごとに示す必要がある。**⚠ この基準は生きている（2026-09-24 追記）** —— Pamela Chestek 氏（委員・元委員長）が 2026-09-22 に ModelGo の特許終了条項（Licensor を訴えたときだけ終了）へ当て、[*"This does put the licensor in a more favored position than a licensee"*](rounds/2026-09-24-license-review-modelgo-final-call-observed-1of3.txt#L727-L728) と述べた。提出者は翌日、誰を訴えても終了する形へ改めた（`license-review` 2026-09 アーカイブ）。**ACD-1.0 には終了条項が無い**（§10.4）ので、この特許終了条項による非対称は無い。それで基準 2 全体の評価が済むわけではない。**提出対象の 1.4 では、§16.4 の Steward 例外も説明する。** 所定の新しい版番号・識別子で改変本文を頒布する例外で、同じ識別子の本文を書き換えてよいという意味ではない。§16.6 はこれを Work ではなく文書の版管理についての規定とする。Steward と Dedicator は役割が異なり、この区別は説明の根拠だが、広い読みを反証済みとはしない（`REVIEWERS.md` の基準 2、`against.md` #221）。**2026-12-01 確認**: [公表基準 2](https://opensource.org/licenses/review-process)と 1.0 / 1.4 の本文を照合し、免責と文書の留保を落とした旧評価を訂正した|
| 3 | *"To the extent that any terms are **ambiguous, the ambiguity must not have a material effect** on the application of the license"* | **§15.1** は本文の語が許す範囲で受領者に広い許諾を与える解釈を指定する。**1.0 §15.3（1.4 §15.6）は、起草者に不利な解釈準則と、受領者に不利に許諾を狭く読む準則の両方を排除する**と書いている（旧表の「排除しない」は逆だった）。これらは解釈の方向を定めるが、重大な効果を持つ曖昧さが無いことを証明しない。§15.1 があっても §8.4 の分岐は効果を左右し、1.4 で本文を直す必要があった（`ACD-1.0.gap-measurements.md` §1.136・基準 3、`ACD-1.0.review-responses-boilerplate.md` Q22b・Q23）。法的にどこまで効くかも別の問いである |
| 4 | *"The license must be **grammatically and syntactically clear** to a speaker of the language of the license"* | **我々の生きたリスク。** 人間のオーナーが目標と全体方針を示し、条文は AI が起草した（`submission.md` §E.1）。独立した英語の編集レビューや法的レビューの記録は無い。母語のある人間が起草したとの前提では比較しない。1.0 は 4,896 語ある（B3 / #116）。**否決された「起草が粗い」3 件はいずれも我々より短い**（§1.69）|
| 5 | *"**Every possible variation** of the application of the license must meet the OSD"* | **本文を編集せず選択肢を持たないことだけでは、この基準を確認したことにならない。** 1.0 にも献呈の成否（§4.4）、再配布時に加わる条件（§4.6）、法域で条項が無効とされる場合（§15.4）という適用の分岐がある。それぞれの下で OSD の自由が保たれるかを問う。提出対象 1.4 の対応は `REVIEWERS.md` の同じ基準の行と `submission-osd.md` に置き、強行法や修正・切離しの効果まで自己証明済みとしない（2026-12-01 補完）。**2026-12-26 補い（issue 21613）**: この基準は実際に提出を止めた。理事会は 2026-02-20 に IDCIYMI-1.0 を [*"since it does not comply with the OSD in every possible variation"*](rounds/2026-09-13-osi-board-meeting-minutes-2025-06-to-2026-06.txt#L51) を理由に却下した（議事録の語は *rejects*）。議事録も委員会の告知（2026-02-14）も、どの箇所のことかは書いていない。本文の中の書き足しの欄のことだと我々は読む。審査で、その欄がこの基準に合わないと指摘されていたからである（Chestek 氏 2026-01-16 [*"Anything at all could be added here"*](rounds/2004-to-2026-license-lists-rule-census-cited-observed-4of6.txt#L300)）。1.4 の通知に条件が書き足された場合の 2 つの読みと逆側は `submission-osd.md` §3b-ii に置いた |
| 6 | *"It must be **possible to comply with the license on submission**"*（例として SSPL が挙がっている） | 受領者として Work を使う条件は無いが、Dedicator の不行使の約束（§5・§12）等は存在する。役割を分けて遵守可能性を説明する。**2026-11-30 訂正**: 旧文は「義務が 1 つも無いので、遵守は自明」と述べ、同じ表の基準 2 が挙げた Dedicator の義務を落としていた |
| 7 | *"The license must **fill a gap that currently existing licenses do not fill**"* | **gap の主張は任意ではなく要件だった。** B10 がこれに当たる。1 文の形は §B.0 と入口ページに置いた |
| 8 | *"The text must be the **complete license**; overlays like Commons Clause and exceptions like ClassPath will not be approved in isolation"* | 別のライセンスに重ねる条件や例外だけではなく、本文一式を持つ。§1.10 は EU 指令を参照するので、旧「外部参照 0 件」は正しくない。別文書の条項を取り込むことと、法律を定義の中で参照することを区別する（2026-11-30 訂正）。**2026-12-01 補足:** 指定語の不在は補助的な測定である（§1.67 R2）。完全なライセンスであるかは、許諾・条件・適用方法が本文で完結し、他の文書へ追加条件を委ねないかを読んで確認する。原典の基準 8 と引用は変わっていない |

**同じ節に、基準の外側から効く 2 文がある。どちらも我々に不利な向きである。**

1. *"**Approval of a license with the same or similar terms in the past does not bind the OSI**
   to approval of a newly submitted license."* ——**§1.69 で見つけた「MIT-CMU は *redundant* と
   名指しされて承認された」を、そのままは押せない。** 重複していても承認された例が在ることは示すが〔2026-12-25 訂正: 「障害でない」とは言えない —— 委員会は 2024-11 に Adversary Public License の理由書で、足された条件を作用しない前文へ移して提出されたと仮定した場合について *"it should be considered redundant and rejected as such"* とも書いた・`board-decisions.md` §8.10〕、
   **過去の承認は次の承認を拘束しない**と明文で述べられている。
2. *"Members of the license-review list are highly skilled … **Their consensus that a license does
   not ensure software freedom may, in some cases, be the justification for rejecting a license
   even where they cannot identify a specific aspect of the OSD or the approval guidelines below
   that is not met**."* ——**列挙された基準を全部通ることは、承認を意味しない。**
   我々の証拠戦略（OSD 逐条・機械的検証・§1.67 の規則に当たらないこと）は**必要条件の側だけを
   固めている**のであって、**十分条件は存在しない。**（`against.md` #130）

### 1.70a 基準 4（明晰さ）だけは主張ではなく測定にできる —— 承認済みライセンスとの文長比較

**⚠ この節は公開した数時間後に、同じ日のうちに全面訂正した。最初の表は誤りで、しかも
我々が最も悪く見える向きに誤っていた。** 経緯を消さずに書く ——**誤った数を出した記録の方が、
出したことを隠した記録より価値がある。**

**何が起きたか。** 文の切り方を「`. ; :` の後に**大文字・引用符・括弧**が続く位置」と定義した。
**ACD は条番号が本文と同じ行に続く形式（`8.1 The Dedicator grants …`）なので、`.` の次が数字であり
切れ目として認識されない** ——**2 つ以上の条が 1 文として数えられ、平均も最長も長文率も膨らんだ。**
**Apache-2.0 と MPL-2.0 は見出しが別行なので同じ instrument でも数値が変わらない** ——
**つまり歪みは比較対象ではなく我々の側だけに掛かっていた。**
**instrument が、我々が使っている書式だけを罰していた。**

**訂正した instrument**: 切れ目の条件に「数字 + ピリオド」を足す（`(?=[A-Z"(]|\d+\.\d|\d+\. )`）。
**検証**: 同じ変更で **Apache-2.0 と MPL-2.0 の数値は 1 文も動かない**（43 文 / 80 文のまま）——
**変わったのは条番号が行内にある text だけ**である。

| ライセンス | 文数 | 平均 | 中央値 | 最長 | **45 語超** | うち列挙型 | うち従属節 2 つ以上 |
|---|---|---|---|---|---|---|---|
| **ACD-1.0** | 179 | **27.3** | 25.0 | **85** | **11.7%** | 76.2% | **0.0%** |
| **ACD-1.1 草案** | 173 | 28.0 | 25.0 | **85** | 13.3% | 69.6% | **0.0%** |
| Apache-2.0 | 43 | 36.5 | 30.0 | 180 | 25.6% | 81.8% | 18.2% |
| MPL-2.0 | 80 | 30.0 | 25.5 | 108 | 18.8% | 66.7% | 13.3% |
| EPL-2.0 | 50 | 42.5 | 28.5 | 195 | 28.0% | 71.4% | 21.4% |
| OSL-3.0 | 47 | 34.8 | 33.0 | 119 | 23.4% | 54.5% | 0.0% |
| CDDL-1.0 | 95 | 26.3 | 24.0 | 151 | 11.6% | 63.6% | 9.1% |

**⚠ 2026-09-28 追記 —— この表は再現できない。**

**方法を書いた道具**（`.github/scripts/measure_clause_clarity.py`・定義は docstring に在る）で
同じ 6 本を測り直すと、**値が全体に動き、上の 3 つの結論が成り立たなくなる**:

| ライセンス | 文数 | 平均 | 中央値 | 最長 | 45 語超 | 従属 2 つ以上 |
|---|---|---|---|---|---|---|
| **ACD-1.0** | 175 | **26.0** | 23 | **81** | **10.3%** | **61.1%** |
| ACD-1.1 | 173 | 27.2 | 25 | 81 | 12.1% | 61.9% |
| Apache-2.0 | 50 | 31.3 | 27.0 | 110 | 22.0% | 54.5% |
| MPL-2.0 | 96 | 24.7 | 19.5 | 108 | 13.5% | 38.5% |
| EPL-2.0 | 62 | 34.2 | 25.0 | 183 | 21.0% | 61.5% |
| OSL-3.0 | 67 | 24.4 | 20 | **76** | 13.4% | 33.3% |
| CDDL-1.0 | 98 | 25.4 | 24.0 | 151 | 10.2% | 50.0% |

- **平均は 6 本中 4 番目**（OSL-3.0・MPL-2.0・CDDL-1.0 が短い）——「CDDL-1.0 だけが短い」は成り立たない。
- **最長文は 2 番目に短い**（OSL-3.0 が 76）——「6 本中で最も短い」は成り立たない。
- **従属節 2 つ以上は 61.1%**（EPL-2.0 の 61.5% に次ぐ）——「0 件」は、**方法を書いた定義では支持されない**。
- **45 語超の順位だけは保つ**（CDDL-1.0 に次いで 2 番目に低い）。

**⚠ どちらが正しいかは決められない。そして差は我々に有利な向きに出ていた。**
**対照を取った** —— ピリオド + 空白 + 大文字だけで切る粗い分割で測ると、
**OSL-3.0 は 119、Apache-2.0 は 180 で上の旧表に一致する**。
**つまり旧表は、条番号で切る規則を ACD には当て、比較群には当てていない。**
**規則を 6 本すべてに当てると我々の相対順位が下がる。**

**それでも旧表を「誤り」とは書かない** ——**旧表の方法は記録されておらず、再構成できない**。
**決められるのは「方法を書いた指標では、上の 3 つの結論は支持されない」ということだけ**である
（`against.md` #273 ／ 提出パケット §4c は実測へ差し替え済み）。

**訂正後の読み**（**⚠ 2026-09-13 の第 1 訂正時点の読みである。** 下の 4 点のうち「最長文は最も短い」と「従属節 0 件・最も軽い」の 2 点は、方法を記録した測定により **§1.70b で撤回済み**。残るのは平均・45 語超の割合が良い側にあることだけ。この注記が無いと、撤回の直後に撤回された結論が現行の読みとして並んで見えた —— 2026-09-28 追記）:

- **平均文長は比較した 5 本のうち 4 本より短い**（27.3 —— CDDL-1.0 の 26.3 に次ぐ）。
- **最長文は 6 本中で最も短い**（85 語。次点は CDDL-1.0 の 151、EPL-2.0 は 195）。
- **45 語超の割合も最小に近い**（11.7% —— CDDL-1.0 の 11.6% とほぼ同じ）。
- **従属節が 2 つ以上積まれた長文は 0 件**（Apache-2.0 は 18.2%、EPL-2.0 は 21.4%）——
  **解析の負荷という意味では、比較した中で最も軽い。**

**したがって、前の版が出した作業項目（「1.1 で長文の割合を下げる」）は撤回する。**
**下げるべき値ではなかった** ——**数字は既に比較群の良い側にあり、下げようとして列挙を切れば
語数が増えて明晰さは上がらない。** **測り直した結果、やるべきでないと分かった作業を
やらないことも成果である。**

#### 1.70b 二度目の訂正（2026-09-14）—— 表の 7 列のうち 2 列は、方法が書かれていなかった

**上の訂正は文の切り方だけを直した。** 敵対的検証（主張の種類 6）で同じ表を当たると、
**最後の 2 列「うち列挙型」「うち従属節 2 つ以上」の定義が、この節にもドシエのどこにも無い。**
**定義の無い数字は再実行できない。** そして**結論を運んでいるのはその 2 列である**
（*「解析の負荷という意味では、比較した中で最も軽い」*）。

**方法を書いて測り直した。** 道具は `.github/scripts/measure_clause_clarity.py`（committed・
定義は docstring に書いてある。切れ目は上の訂正で確定した条件、「列挙型」＝45 語超でカンマ 3 つ以上、
「従属節 2 つ以上」＝従属を導く語が 2 回以上出現）。比較対象は SPDX の清書テキスト。

| ライセンス | 文数 | 平均 | 中央値 | 最長 | 45 語超 | うち列挙型 | **うち従属節 2 つ以上** |
|---|---|---|---|---|---|---|---|
| **ACD-1.0** | 175 | 26.0 | 23 | **81** | 10.3% | 83.3% | **61.1%** |
| **ACD-1.1 草案** | 172 | 26.7 | 23.0 | 81 | 12.2% | 81.0% | **61.9%** |
| Apache-2.0 | 50 | 31.3 | 27.0 | 110 | 22.0% | 81.8% | 54.5% |
| MPL-2.0 | 96 | 24.7 | 19.5 | 108 | 13.5% | 92.3% | 38.5% |
| EPL-2.0 | 62 | 34.2 | 25.0 | 183 | 21.0% | 84.6% | 61.5% |
| OSL-3.0 | 67 | 24.4 | 20 | **76** | 13.4% | 66.7% | **33.3%** |
| CDDL-1.0 | 98 | 25.4 | 24.0 | 151 | 10.2% | 70.0% | 50.0% |

**🔴 撤回するもの（2 つ）**

1. ***「従属節が 2 つ以上積まれた長文は 0 件」*** —— 方法を書いた指標では **61.1%** で、
   **比較群の中でも高い側**に来る。**記録の 0.0% を「誤り」とは言わない** ——「積まれた」が
   *入れ子だけ*を意味していた可能性は排除できないからである。**言えるのは、
   この数字は再実行できず、方法を書いた指標では結論が逆向きになる、ということだけ。**
   **したがって *「解析の負荷という意味では、比較した中で最も軽い」* は取り下げる。**
2. ***「最長文は 6 本中で最も短い」*** —— 再実行では **OSL-3.0 が 76 語**で ACD の 81 語より短い。
   **順位が方法に依存する** のに、依存しないかのように書いていた。

**🟢 残るもの（同じ再実行で支持された）**

- **平均・中央値・45 語超の割合は、いずれも比較群の良い側**（平均 26.0 は 7 本中 3 番目に短く、
  45 語超 10.3% は**最小**）。**「代理指標では良い側にある」という register の要旨は生き残る。**
  **⚠ 2026-11-23 追記**: この 2 つの順位は 2026-09-28 の再実行（`submission-reference.md` の文長の行）で崩れていた
  （平均は 6 本中 4 番目、45 語超は 2 番目に低い）。出す版の 1.4 の本文は 28.9 / 14.7% で、どちらも 6 本中 4 番目である。
  register の「良い側にある」は 2026-11-23 に取り下げた（`against-2.md` #329）。
- **B1（弁護士レビュー無し）には何の影響も無い。** この節が動いても動かなくても、
  **1 ミリも動かない**ことは前から書いてあるとおりである。

**⚠ そしてこの訂正自身の逆側**: 審査者がこの測定を自分で走らせる見込みは高くない。
**露出しているのは「我々が引用した」という事実のほうであって、彼らが検算することではない。**
**だが我々のドシエは *"check us"* を掲げている** ——検算されない前提で数字を置くなら、
その掲示のほうが嘘になる。**だから直した。**

**この測定が establish しないもの（訂正前と同じく、ここは変わらない）**:
**短い文は明晰であることを意味しない。** 文長は代理指標であって明晰さそのものではなく、
**非母語話者の起草に固有の誤り（冠詞・前置詞・時制の一致）はこの測定に一切現れない。**
**弁護士のレビューが無いという事実（B1）は、この測定では 1 ミリも動かない。**

#### 1.70c Is ACD-1.4 harder to read than the licences OSI has approved? (added 2026-12-30, issue 22891)

**On the two scores that were used in an OSI review, the version to be submitted lands beside GPL-3.0. It is a little harder than most of the
approved texts we could measure, and harder than the ACD-1.0 we posted for discussion.**

**Where the question comes from.** In the review of the Cryptographic Autonomy License, Luis Villa answered a complaint about complexity by scoring the text:
[*"CAL and (A)GPLv3 are fairly similar in reading complexity when scored using objective reading tests, and all three are more complex than the median open source license."*](rounds/2019-04-license-review-cal-approval-observed-14of61.txt#L132-L134)
The two scores were Flesch-Kincaid (roughly, years of schooling; lower is easier) and Flesch (higher is easier). CAL was approved in 2020.

**The same two scores for ACD**, from `measure_clause_clarity.py --grade` on 2026-12-30. The method is in its docstring. One tool and one way of splitting sentences were used for every row.

| Text | Words | Words per sentence | Flesch-Kincaid | Flesch |
|---|---|---|---|---|
| BlueOak-1.0.0 | 237 | 19.8 | 10.3 | 56.1 |
| *ACD-1.5* | 3,343 | 23.1 | 12.7 | 45.1 |
| CERN-OHL-P-2.0 | 1,269 | 24.9 | 13.6 | 42.1 |
| *ACD-1.0 (posted for discussion)* | 4,365 | 25.2 | 13.9 | 40.3 |
| *ACD-1.6 (applied to this repository)* | 5,217 | 25.8 | 13.9 | 41.3 |
| MPL-2.0 | 2,264 | 24.6 | 14.0 | 38.7 |
| GPL-2.0 | 2,938 | 28.5 | 14.1 | 44.8 |
| LGPL-2.1 | 4,332 | 27.9 | 14.4 | 41.9 |
| LGPL-3.0 | 1,209 | 28.1 | 14.6 | 40.5 |
| GPL-3.0 | 5,596 | 28.4 | 14.8 | 39.7 |
| **ACD-1.4 (to be submitted)** | 5,308 | 28.7 | **15.0** | **38.5** |
| UPL-1.0 | 297 | 29.7 | 15.0 | 40.2 |
| MPL-1.1 | 3,569 | 27.2 | 15.4 | 33.2 |
| BSD-3-Clause | 223 | 27.9 | 16.7 | 25.3 |
| Apache-2.0 | 1,575 | 30.9 | 17.0 | 27.9 |
| BSD-2-Clause-Patent | 376 | 34.2 | 19.4 | 16.7 |

Of the twelve approved texts, seven score easier than ACD-1.4 on Flesch-Kincaid, one the same and four harder. On Flesch, eight are easier and four harder.
CC0-1.0, which is not OSI-approved, scores 20.4 and 18.5, the hardest of all.

**What this does not show.**

- **Twelve texts are not the approved list.** They are the ones we hold in full: four in `rounds/`, and eight in the `base-files` package of Ubuntu (13ubuntu10.5). From here we could not fetch the rest.
  Villa put GPL-3.0 above the median, so ACD-1.4 is probably above it too. That is an inference and we have not measured the median.
- **The numbers cannot be set beside anybody else's.** Syllables are estimated from vowels and not looked up. Villa used a program called `style`, and a
  [2013 table made with it](https://gondwanaland.com/mlog/2013/09/22/license-readability/) gives GPL-3.0 13.7 where we get 14.8, and BSD-3-Clause 12.5 where we get 16.7. Texts made of long lists move most. Compare rows of our table only with each other.
- **The scores count the length of sentences and words, and nothing else.** They do not see an undefined term, two clauses that disagree, or a cross-reference. On cross-references ACD-1.4 is the heaviest text we have compared ([`against.md`](ACD-1.0.against.md) #151), and none of that is in this table.
- **They are not the standard.** OSI asks that a licence be grammatically and syntactically clear to a speaker of its language. A score is evidence about effort, not a finding that a text is clear.

**What stays against us.** The changes from ACD-1.0 to ACD-1.4 made the text harder to read, by 1.1 on Flesch-Kincaid. The later versions
went back (12.7 and 13.9), and neither is the one to be submitted. A reviewer may ask why the easier text is not the one submitted. The answer is not about reading: ACD-1.5 and ACD-1.6 did not pass their own gates, and
[ACD-1.8 is the version planned for submission](REVIEWERS.md) in place of ACD-1.4. The comparison with GPL-3.0 is also not flattering by itself: GPL-3.0 asks a great deal of its reader, and a text that asks nothing of a user has less excuse for being as hard.

**測り方の限り（日本語）**: GPL・LGPL・Apache・MPL は、前文と適用の手引きも含む file の全部、ACD は条文だけ（1 条から *END OF TERMS* まで）を測った。文を `;` と `:` でも切る別の切り方では、ACD-1.4 と GPL-3.0 はどちらも 14.7 で、隣という結論は動かない。2013 年の表の値は頁をモデルを通して読んだもので、写しは置いていない。

## 1.76 要件リストを原典で 1 項目ずつ当てたら、1 件だけ答えていなかった

**§1.75 で「手続きの不備は評価の不在を招く」と分かったので、次にやることは決まっていた** ——
**求められている項目と、我々が実際に送る文面を、1 項目ずつ突き合わせる。**
`review-process` ページの "How to submit a request" を取り直し（2026-09-13）、
**legacy 8 項目 + new 3 項目**を §B.0 に当てた。

**11 項目中 10 項目は満たしていた。** 欠けていたのは 1 つだけである:

> *"Provide **any additional information** that the submitter believes would be helpful for license
> review. **For example, approval of the license by Debian, the FSF or the Fedora Project** would be
> relevant to the review process."*

**我々の答えは「無い」である。** だが**答えが「無い」の項目ほど、書かなくても文面は自然に読める**
——これは #77（ScanCode 識別子・提案 tag）で 2 度踏んだ形と同じで、
**「我々の弱点を述べる項目ほど、静かに落ちる」**という一般形になる。
`Third-party Endorsement: None (no Debian, FSF or Fedora review)` を両方の metadata block に足し、
**Check 463 の要求項目へ加えた。**

**この増分で、Check 自身の欠陥も 1 つ出た。** Check 463 の**成功メッセージ**が
*"OSI の要求 **11 項目**をすべて含む"* とリテラルで述べており、**項目を足しても 11 のままだった。**
**Check 460 が他所で禁じている「自己申告の件数が実測とずれる」を、Check 自身の成功メッセージで
やっていた** ——しかも**成功メッセージは読み手が最も信用する場所**なので、ここでの drift は最も悪い。
`len(_req463)` からの導出へ直した（現在 **12 項目**）。

**併せて、先に足した Check 460 face (p) が即座に働いた。** 文面に 1 行足した瞬間、
**申告語数 1098 と実測 1107 のずれを検出した** ——**face (p) を足したのが同じ日の午前で、
その日の午後に元を取った。**

**2026-12-28 訂正（Claude Duet・issue 21783）: 欠けは 1 件ではなく、少なくとも 2 件だった。** 上の 11 項目は、頁の *"The license submitter must:"* の箇条だけを数えていた。その直前の「誰が出せるか」の行にも must が在る:
[*"The submitter must be a natural person, ideally on behalf of the License Steward, if the latter is an organization."*](rounds/2026-09-14-osi-normative-pages-snapshot.txt#L28-L28)（新しいライセンスだけ）。§1.590 は 2026-12-23 に「オーナーは steward で自然人なので満たす」と読んでいたが、提出の材料には運んでいなかった。
提出の材料（`submission.md` §A・`SUBMISSION-MATERIALS.md` の要件表）に行を足し、要件表の行を Check 463 が見る。同じ節のほかの must は、`license-review` への加入が手順に在り（`submission.md` §B・2026-11-30）、「英語でなければ公証つきの訳」と「一族なら 1 本ずつ」は ACD に当たらない（英語の本文を 1 本だけ出す）。
**逆側**: 要件を満たすことは、提出が読まれることを意味しない（B14）。頁はなぜ自然人に限るかを書いておらず、AI の提出を想定した文だと言う根拠は無い。

## 1.81 規範文書の「読んだ」と「1 条ずつ当てた」を棚卸しし、未適用が 1 つ出た —— **Code of Conduct を我々自身に当てていなかった**

**2026-09-13 に同じ形の欠落が 3 度出たので**（提出要件の third-party endorsement / OSD 3 の後半 /
#77 の 3 件）、**承認に効く規範文書を列挙し、「読んだだけ」と「1 条ずつ当てた」を分けて数えた。**

| 規範文書 | 読んだ | **1 条ずつ当てた** | 置き場 |
|---|---|---|---|
| **Open Source Definition**（10 条）| 2026-09-06 | **✅ 2026-09-13 に完了**（4/6/7/9/10 は 09-06、1/2/3/5/8 は 09-13）| `submission-reference.md` §3 / §3b |
| **review-process "How to submit a request"**（legacy 8 + new 3）| 2026-09-06 | **✅ 2026-09-13**（1 件欠落を発見・補填）| §1.76 / Check 463（**要求項目を機械強制**）|
| **review-process "Standard for new licenses"**（8 条）| 2026-09-11 | **✅ 2026-09-11** | §1.70 |
| **review-process "License approval standards" 前文** | 2026-09-11 | **✅**（天井 2 つ）| `against.md` #130 |
| **common-reasons-for-rejection** | 2026-09-07 | **✅** | `submission-reference.md` §3c |
| **OSAID v1.0** | 2026-09-06 | **✅** | `review-responses-meta.md` Q32d |
| **SPDX inclusion principles** | 2026-09-06（**2026-10-27 に書き直され、2026-11-07 に再読**）| **✅** | `against.md` #78 / #296 |
| **Mailing List Code of Conduct** | 2026-09-09（**全文確保は 09-13**）| **❌ 我々自身の行動に当てていなかった** | **本節** |

**最後の 1 行が、いちばん当てるべきものだった** ——**2026-09-09 の通知が援用したのはこの文書である。**

### 当てた結果 —— 1 件、我々は満たしていない

**"Disclose potential conflicts"**（逐語）:
> *"List discussions often involve **interested parties**. We expect participants to be aware when
> they are conflicted due to employment or **other projects they are involved in**, and **disclose
> those interests** to other project members. … **When in doubt, over-disclose.** Perceived
> conflicts of interest are important to address, so that the lists' decisions are credible."*

**実測（2026-09-13・アーカイブの全文から）**: **`license-review` へ送った 3 通
（2026-09-03 ×2・2026-09-04）は、いずれも ACD-1.0 に一切触れていない。**
**`license-discuss` の 2026-09-06 04:47（他者のネットワーク・コピーレフト質問への回答）も
触れていない。** **つまり、他者のライセンスについて実質的な意見を述べた 4 通すべてで、
我々自身が同じ領域のライセンスを係属させていることを開示していない。**

**軽くする事情は書くが、消しはしない**: 4 通はいずれも**条文の作動についての質問と分解**であり、
承認への賛否を述べていない（2026-09-04 のものは *"I am not arguing for either outcome here"* と
明言している）。**だが CoC の基準は「賛否を述べたか」ではなく「利害があるか」であり、
*"when in doubt, over-disclose"* と書いてある。**

### やること（`REVISION-PROTOCOL.md` §3.7 に規則 7 として追加した）

**他者のライセンスについて述べるときは、1 行で開示する。** 例:
*"Disclosure: I am the steward of ACD-1.0, which is under discussion on license-discuss."*
**これは投稿再開の可否とは無関係に、こちらの側で先に決めておけることである。**

### この節が establish しないこと

**開示していなかったことが、通知の理由だったとは言えない。** 通知は AI 生成について述べており、
**利益相反には触れていない。** **2 つを結び付けるのは、我々の推測である。**
**記録するのは「CoC を当てたら 1 件出た」という事実だけである。**

## 1.82 正式審査中の本文と、変更をまとめて再提出する手続き（2026-09-13 取得・2026-12-01 解釈訂正）

**`REVISION-PROTOCOL.md` §2 の永久凍結は、このプロジェクトの版管理方針である。** OSI の
手続きにも正式審査中の本文を差し替えない規定があるが、適用する期間と行為は同じではない。
**2026-12-01 訂正:** 当初の「我々の凍結そのものが OSI の規則」という説明を、原文の範囲へ戻す。

**逐語**（`https://opensource.org/licenses/review-process`・2026-09-13 15:00 JST 取得）:

> *"However, **a license cannot be changed while it is being considered**. If the license submitter
> would like to change the language of the license, **the current version of the license should be
> withdrawn from review and an updated version submitted**."*

〔2026-12-23 補い（採掘）: 旧い頁（2023-03 の写し）は、条件つきの承認と、直す意思のある提出者のための Withhold approval を持っていた。いまの頁にはどちらも無いので、出してから直す道は取り下げと出し直しだけである —— `review-readings-13.md` §1.590〕

**これは 2 つのことを変える。**

**(1) 正式審査中の本文を動かさない義務と、独自の永久凍結を区別する。** 原文は審査されている
ライセンスについての手続きであり、`license-discuss` への意見募集を正式提出に変えるものでも、
全ての公開版の永久凍結を OSI が求めるものでもない。**こちらの凍結・固定は引き続き
`FROZEN.md` と `ACD-1.5-GATE.md` の指定に従い、この区別を本文の編集許可にはしない。**

**(2) 分岐 B の手順に、書かれていなかった一段がある。** 1.0 を `license-review` に出したあとで
次版に替えるなら、規則は「送り直す」ではなく **「取り下げてから、更新版を提出する」**である。
`REVISION-PROTOCOL.md` §2 の「1.0 は永久凍結・次版は併置」はこれと矛盾しないが、
**取り下げという手続き上の一手はどの文書にも書かれていなかった。**

**同じ段落の推奨は、採用したい変更を一度にまとめることである。**

> *"We recommend that, if changes are going to be made, that the license submitter **wait and collect
> all the desired changes in a single new submission** rather than withdrawing and resubmitting the
> same license several times."*

原文の対象は *desired changes* であり、**届いた変更提案を全て採用することではない。** 直前の文も、
提案を受けたことだけでは変更の義務にならないと述べる。採用しない判断を含めて意見に応答することと、
本文を変えることを分ける。オーナーの「届いた議論を全部取り込んだ改善版を出す」（2026-09-04）という
方針は変更をまとめる推奨と整合するが、**その方針の全てを OSI が要求しているとは書かない。**

**⚠ 新しい事実ではないもの（混ぜない）**: Decision Date の規則
（*"(a) 60 days after a license is initially submitted … or (b) 30 days after submission of a revised
version … provided that date is no earlier than 60 days after the original"*）は
**`review-responses.md` §5 の 2026-09-10 補足に既に記録されている。** 本節は再導出で確認しただけである。
**改訂版の通常の Decision Date は、初回提出日 +60 日と改訂版提出日 +30 日のうち遅い日である。**
[公表規則](https://opensource.org/licenses/review-process)は、その日付を延長できるとも述べる（別の AI（PR 5233 の作者）が 2026-12-01 にページを読んだと書く。我々の写しは `rounds/2026-09-14-osi-normative-pages-snapshot.txt`）。旧文の「初回起点のまま +30 日」は、改訂版の起算点を取り違えていた。
**なお、この公表規則と McCoy Smith 氏の *"two months from your final submission"*（2026-08-28）は
同じことを述べていない** —— 規則は改訂版の起算点を初回 +60 日と改訂 +30 日の遅い方に置き、改訂のたびに **2 か月へ戻さない。**
**どちらが実務を支配するかは我々には決められない**ので、両方を並べて置く。McCoy 氏の発言は当時の実務の説明として残すが、改訂ごとに新たな 60 日を要求する一般則をここから導かない。Decision Date は承認の保証日でも理事会の決定日でもない。

**Code of Conduct は、予告されたが 2026-09-13 15:00 JST 時点でまだ更新されていない。**
ページの自己申告は **"Last modified on November 2, 2023"** のままで、
**本文に AI への言及は 1 語も無い**（"AI" の出現はナビゲーションの "Open Source AI" のみ）。
**これは B14 についての事実であって、通知の当否についての事実ではない。**

## 1.86 Code of Conduct を 1 項ずつ当てた —— 引かれた条は 3 つの番号付き小項目を持ち、我々は 1 つしか答えていなかった

**2026-09-15 の moderator の問いは *"Respect time and attention"* を名指ししている。**
**その条を原典で読むと、番号付きの小項目が 3 つある**（逐語は
`rounds/2026-09-15-osi-mailing-list-code-of-conduct-snapshot.txt`）。
**§1.85 が答えたのは 1 だけである。**

### 🔴 まず、我々は 2 つある Code of Conduct のうち別の方を pin していた

| URL | 自称 | 我々の扱い |
|---|---|---|
| `/codeofconduct` | Page created 2007-11-19 / Last modified **2023-11-02** | **2026-09-13 に pin 済み** |
| `/code-of-conduct` | **"Code of Conduct for OSI Mailing Lists"**・created 2013-02-06 / Last modified **2023-05-04** | **2026-09-15 に pin（本増分）** |

**実測すると本文はほぼ同一**（776 語 対 789 語・差は箇条書きの番号と markup であって中身ではない）
なので、**前の pin から引いた結論に誤りは無い。** だが**リストを規律しているのは後者**であり、
**条を引かれた相手も後者**である。**「近い文書」は「その文書」ではない。**

### 🔴 そして、予告された更新はまだ起きていない

**2026-09-09 に moderators は CoC を *"updated to better reflect the use of AI"* にすると述べた。
2026-09-15 時点で、両ページとも変わっていない**（自称更新日は 2023-05-04 / 2023-11-02 のまま、
本文に AI の条項は 1 つも無い）。

**したがって、steward に引かれた規則** —— *"We do not allow posts generated by AI without careful
review from the author and will reject posts where we suspect that an AI has been responsible for
all or most of a message"* —— **は Code of Conduct には無い。** moderators のリスト投稿に在る。
**これは反論ではなく、どの文書に何が書いてあるかという事実である。**
**そして反論として使ってはならない** ——リストを運営しているのは moderators であり、
**published かどうかは、その方針が実在するかとは別の問いである。**

### 3 つの小項目に、1 つずつ当てた

| | 条文（要点）| 我々の実測 | 判定 |
|---|---|---|---|
| **1** | *"we value concision and clarity. Emails that are brief and to the point…"* | **散文の中央値 683 語 対 他 188 語（3 か月窓）／他 115 語（78 か月窓）。6 通すべてが 69〜95（3 か月）／81〜97（78 か月）パーセンタイル。**⚠ 窓を広げると悪くなる。****ただし段落は我々のほうが短く（21.5 対 26.0 語）、corpus 占有は 271 名中 42 位・全 prose 語数の 0.5%** | **🔴 当たる**（§1.85 と、その 78 か月の追記）|
| **2** | *"Conversations should remain focused and on-topic … **avoid flooding the list with long threads** by reading the entire thread first, instead of **responding quickly to many emails in a short period of time**"* | **6 通 / 活動 4 日 / 1 日最大 2 通 / 24 時間内に 3 通以上が 1 回**（2026-09-03 23:36・23:56 と 09-04 18:54 の 19.3 時間）。同じ窓で **Fontana 氏 13 回・Chestek 氏 5 回・McCoy 氏 5 回・Dolan 氏 1 回** | **🟢 当たらない（低い側）。ただし 0 ではない** |
| **3** | *"New members … should be careful to respect the time and energy of long-time list members by **doing research** … before asking questions"* | **6 通に条項・OSD の引用が計 55 件**（8/26 の投稿だけで OSD 十条中 11 の一意参照、9/6 の 1 通で条項 25 件）。**機械的に測れるのはここまで**で、「研究したか」そのものは測れない | **🟢 当たらない方向の証拠はある** |

**別条だが同じページの *"Disclose potential conflicts"* は、既に当てて外れていた** ——
他者のライセンスについて述べた 4 通すべてで、**我々が提出者であることを開示していなかった**
（#137・`REVISION-PROTOCOL.md` の規則 7 として前向きに閉じた）。

### この節が establish しないこと

**「小項目 2 と 3 に当たらない」は、小項目 1 に当たることを打ち消さない。**
CoC 自身が *"We expect it to be followed **in spirit as much as in the letter**"* と述べており、
**3 つのうち 1 つに当たれば、条に当たっている。**
**確立するのは「どこに当たり、どこに当たらないか」だけである。**


## 1.102 OSI 自身が機械可読な決定記録を公開している —— 初めて読んだ（2026-09-20）

**新しい source type である。** これまで我々が読んできたのは、メーリングリストのアーカイブ（議論）、
理事会の議事録（決定）、規範ページ（基準）の 3 つだった。**4 つ目は OSI の GitHub org と、
そこから辿れる新しい API である。**

```
https://opensource.org/api/licenses          # 一覧（126 件）
https://opensource.org/api/license/<id>      # 1 件
```

**旧 `api.opensource.org` は 404 で、`OpenSourceOrg/api` repo 自身が DEPRECATED、
`OpenSourceOrg/licenses` は UNMAINTAINED と名乗っている。** 現行の口は上の 2 つで、
`dotOrg`（opensource.org の公開 issue tracker）の **issue 199「Provide access to licenses data
via an API」が 2025-06 に閉じられた**（`#N` はこのドシエでは不利な事実の採番なので、外の採番は番号だけで書く）あとに生きている。

### 何が入っているか

各 entry に `submission_date` / `approval_date` / `submission_url`（アーカイブの当の 1 通）/
`board_minutes`（決めた回の議事録）/ `keywords`（増殖カテゴリ）/ `stewards` が在る。
**これは #139 が「我々に無い」と述べた、議論と帰結を結ぶ記録である。**
リストにも委員長の決定通知は在るが、告知だけで帰結を網羅したとは言えない（`board-decisions.md` 冒頭）。
**この API は承認日の記録から、提出の当の 1 通と議事録へリンクを張っている。**

### 測ったこと（2026-09-20 取得・126 件）

| 量 | 値 |
| :-- | :-- |
| 提出日と承認日が両方在る | **60 件**（1 件は承認日が提出日より前という明らかな誤り ——`cal-1-0` ——除外後）|
| 提出 → 承認の日数 | **中央値 83 日**／平均 128／**四分位 59〜144**／最短 7（`ms-pl` / `ms-rl`）／最長 770（`rpl-1-5`）|
| 2023 年以降に承認された分 | n=14・**中央値 82 日** |
| `submission_url` が在る | 57 / 60 |
| `board_minutes` が在る | 58 / 60 |

**⚠ この中央値は「承認された提出について」の所要である。** 否決・取り下げ・留め置きは
この一覧に現れないので、**「出せば 83 日で決まる」とは読めない。**
**我々がアーカイブから再構成した中央値 101 日（`review-corpus.md`）とは母集団が違う** ——
**2 つの数を並べるときは、どちらも「決まった場合の」所要であることと、
数え方が違うことを同じ場所に書く。**

**⚠ データ自身に誤りが在る。** `approved` の boolean は **7 件しか true でない**が、
その 7 件は 2025-07 以降の承認で、**MIT-0 や Blue Oak は `approved: false` のまま承認日を持っている。**
**フィールド名が示すものと中身が違う** ——**この API を「承認済みか」の判定に使ってはならない。**
（126 件という総数も、SPDX から数えた承認済み 149 件と合わない。）〔2026-12-23 補い（採掘）: 統合の日次の取得（2026-12-23・`~/osi-fetch/watch/2026-12-23/oso_api_licenses.json`）では、項は同じ 126 で、`approved` は 126 項のすべてが true になった（MIT-0・Blue Oak も true）。9 月の「7 件しか true でない」はもう当たらない。ただし true でない項が 1 つも無いので、この boolean はいまも承認済みかどうかを分けない。一覧には SPDX が OSI 承認とする旧版（AFL-1.1〜2.1・APSL-1.0〜1.2・OSL-2.0）の項が無く、承認済みの全部の一覧でもない（`ACD-1.0.review-readings-12.md` §1.586 の逆側 3）。提出日と承認日が両方在る項は、cal-1-0 を除いて 60 で 9 月と同じ。上の日数の表は取り直していない。〕

### 🟢 増殖カテゴリが、承認と両立している

`keywords` は OSI の増殖カテゴリそのもので、実測は
**`non-reusable` 25 / `superseded` 20 / `special-purpose` 15 / `uncategorized` 14 /
`redundant-with-more-popular` 12 / `popular-strong-community` 12 /
`other-miscellaneous` 11 / `international` 7 / `voluntarily-retired` 5 / `legacy` 4。**

**2 つが我々に直接効く。**

1. **`non-reusable` が 25 件ある**（PHP-3.01 / Multics / wxWindows / APSL-2.0 / IPL-1.0 ほか）。
   **「再利用できない」と OSI 自身が分類している 25 件は、いずれも承認されている。**
   `review-labels.md` §1.98 / §1.99 が扱う *crayon* / *vanity* のラベルは、**承認の障害として
   一貫して働いてきたわけではない。** **⚠ ただし 25 件はいずれも旧い承認で、
   現在の委員会が同じ扱いをする証拠ではない。** 我々の答えは依然 `submission-reference.md` §4b
   （固有名詞 0・置換テキスト 0（§16.1 の推奨 notice の雛形 1 欄 `<location of this file>` を除く —— 採用者が自分の notice に書く欄で、本文は編集しない））であって、この統計ではない。
2. **`redundant-with-more-popular` が 12 件ある。そこに Blue Oak が入っている** ——
   **承認日 2024-01-19、つまり最近の承認である。**
   **#84（「0BSD が在るのになぜもう 1 つ」）に対する、我々の推論ではない答えがここにある**:
   **OSI は 2024 年に 1 件承認し、そのうえでそれを「より普及したものと重複」に分類した。**
   **承認と重複は両立する。**
   **⚠ 逆側**: **分類されること自体は費用である。** 重複と名指しされたライセンスは
   採用の議論でそのラベルごと引かれるので、**B2（実使用）を悪化させる向きに働く。**

### 🔴 探して、無かったもの —— 「not approved のまま留め置く」状態は、どの公開面にも出ていない

理事会が 2025-07-18 に述べた第 3 の帰結（*"could stay in a status where it is **not approved** if it is
duplicative and not used by a project"*・`board-decisions.md` §2）を、**この機械可読な一覧の中で探した。**
**無い。** 提出日を持ち承認日を持たない entry は 23 件あるが、**中身は EPL-1.0 / OSL / CPAL-1.0 など
明らかに承認済みの古いもの**で、**データの欠落であって状態ではない**。

**つまり、その状態に置かれた提出は、外からは 1 件も見えない。**
**§3 が記録する「14 か月公表されていない」は、process ページだけの話ではなかった** ——
**機械可読な面にも出ていない。**
**⚠ これが establish するのは「公開面に無い」ことだけで、「その状態が使われていない」ことではない。**〔2026-12-23 補い（採掘）: 旧い手順の頁（2023-03 の写し）は、4 つの決定の 1 つに Withhold approval を挙げていた。要件は「直す必要があり、提出者が直す意思を持つ」ことで、理事会の 2025-07-18 の第 3 の帰結（重複して使われていなければ not approved に留まる）とは別の状態である。いまの頁には無い —— `review-readings-13.md` §1.590〕

### この source が establish しないこと

- **網羅ではない。** 126 件しか無く、承認済み全件ではない。
- **正確でもない**（`approved` の意味・`cal-1-0` の日付）。**authority が公開しているからといって、
  中身が自動的に正しいわけではない** ——**我々自身の自己申告について繰り返し学んだことが、
  相手側にも当てはまる。**
- **次に見るときは取り直す。** 上の数はすべて 2026-09-20 の取得である。

## 1.103 リストの自動フッタと、発言の資格を確かめる証拠 —— 5 つの `rounds/` file に在る文言（2026-09-21・推論の範囲を 2026-11-30 訂正）

**取得**: `license-review` / `license-discuss` の 2026-August・2026-September アーカイブ
（取得時刻 **2026-09-21T17:53Z / 17:54Z**）。**ブラウザ相当 UA。**

### フッタの文言（逐語・取得したメール群で確認）

> *"The opinions expressed in this email are those of the sender and **not necessarily those of
> the Open Source Initiative**. **Communication from the Open Source Initiative will be sent
> from an opensource.org email address.**"*

**2026-12-21 訂正（採掘・`review-readings-10.md` §1.564）**: 上の文言は `license-review` の足元である。`license-discuss` の足元は最後の文が違い、*"Official statements by the Open Source Initiative will be sent from an opensource.org email address."* と書く（下の効果 2 が対照に置く Perens 氏の `license-discuss` の返信が持つのもこちら —— [60〜61 行](rounds/2026-09-09-license-discuss-perens-reply-observed.txt#L60-L61)）。pipermail の写しは足元を落とし、返信の引用の中にだけ残るので、引用の行で数えた（`~/osi-archive-cache`・12-21 04:36 UTC の日次の取得の写し）: 2020-03〜2026-12 の写しで、`license-discuss` には主に *Official statements* の文、`license-review` には主に *Communication* の文が出る（両方が出る月があり、相互の引用と見ているが通ごとには確かめていない）。2019 年以前の写しには足元の文の行が 0。効果 1・2 の読みは変わらない —— どちらの文も「OSI のアドレスから送る」の必要条件の形で、残りの条件（公式の立場と明示され、理事会が承認したもの）は 2023-11-01 の Co-Moderator の通が明言した（§1.564）。

**これは我々が既に持っていた。** `rounds/` の 5 file（Perens 返信 / Sado 引用 / OpenMDW スレッド /
Dolan 受領 ×2）に逐語で入っている。**引用の一部として保存され、規則として読まれていなかった。**
**理事会議事録のときと同じ形である**（#186）——**持っているが、その目的で読んでいない。**

### 効果 1 —— **メールの発言を、そのまま OSI の見解とは扱わない**

ドシエは、リスト上の発言を「委員会が述べた」「OSI が述べた」と読む場面で重み付けしてきた。
フッタの「必ずしも OSI の意見ではない」は、**各メールが OSI の見解を示すと自動的に認定しない**ための注意であり、すべてのメールが個人資格だけで書かれたと証明するものではない。B1 を支える *"we do not require review by a lawyer,
only recommend it"* も、R2〜R5 も、発言者の役職と、その通でどの資格を明示したかを別に確かめる。

**⚠ フッタの有無、役職の署名、代理としての明示、本文の内容は、それぞれ異なる証拠である。** 役職の署名だけで個々の発言を理事会の決定に格上げしない。実際:

| 発言 | 明示の資格表示 | この記録が示す範囲 |
|---|---|---|
| Chestek 氏 2024-12「recommended, not a blocker」| **在り** —— *"Chair, Licensing Committee, Open Source Initiative"* と署名 | 役職の署名がある。本文と文脈を併せて扱い、署名だけで理事会の決定とはしない |
| McCoy 氏 2026-08-28「two-month review cycle」| **在り** —— *"[on behalf of the Licensing Committee]"*（**2026-09-21 に原文で確認。我々の挿入ではない**） | この通が委員会を代表する旨の明示。送信ドメインだけでは排除しない |
| Piana 氏 2024-12「OSI requires prior review by a lawyer」| **在り（逆向き）** —— *"in his own capacity"*。**同じ日に本人が撤回した（#127）** | 個人・撤回済み |
| R2〜R4（Chestek 氏 2025-02-14 の 2 通）| **在り（逆向き）** —— どちらも *"(in my personal capacity)"* と署名（[ModelGo Zero](rounds/2025-02-license-review-modelgo-zero-chestek-undefined-annexes-observed.txt#L71)・[MGB](rounds/2025-02-license-review-mgb-chestek-combination-temporal-limit-observed.txt#L96)・2026-12-26 に写しで確認） | 個人の立場。当時は委員長だが、委員会の規則として引かない |
| R5（Chestek 氏 2026-04）| **未確認** | **この照合では機関の見解としての資格を確認していない** |

**したがって R2〜R5 を「委員会が述べた規則」と呼ぶのは、確認していない資格に依っている。**
`review-corpus.md` §1.67 の見出しは「**委員会が実際に述べた**規則」と読める ——
**正しくは「委員長（当時）・委員・理事が述べた規則」であり（R1 は理事の Piana 氏、R2〜R4 は委員長在任中の Chestek 氏、R5 は委員としての Chestek 氏）、委員会の見解としての資格表示を確認したものは無い（2026-12-26: R1 と R2〜R4 は、個人の立場だと本人が書いている）。**

### 効果 2 —— **B14 の通知で確認した 3 つの特徴（我々に不利）**

**2026-09-09 の moderator 通知を、リスト自身の慣習で測ると:**

1. **`nick.vidal at opensource.org` から送られている** ——フッタが「OSI からの連絡はこの
   アドレスから送られる」と名指ししている当のアドレス。
2. **署名が "OSI Moderators"** ——個人名ではない。
3. **取り下げ（訂正）—— 残る特徴は上の 2 つである。** 旧文は「そのフッタが付いていない」と述べ、
   Perens 氏の返信に 1 件在ることを対照にしていた。その 1 件は、返信が引用した通知の側のフッタである
   （[58〜61 行](rounds/2026-09-09-license-discuss-perens-reply-observed.txt#L58-L61)・行頭が "> "）。
   つまり `license-discuss` に配信された通知にはフッタが付いていた。アーカイブの写しで 0 件なのは、写しが足元を落とすためと読む（上の 2026-12-21 訂正）。

**この通知には、OSI のドメインと組織の署名があった。** 署名と運用通知の内容を伴う、OSI からの連絡として扱う根拠である。**フッタが無いことだけを根拠に公式資格と認定せず、corpus 全体で「唯一」とも述べない。** 上の表にも、委員会を代表する旨を明示した別の通がある。

### ⚠ 逆側（同じ重さで）

- **「OSI からの連絡」は「OSI の決定」ではない。** 通知は moderation の運用と CoC 改定予告で
  あって理事会決議ではなく、**ACD-1.0 についての立場は依然 1 語も述べていない。**
  `CLAUDE.md` §7 の「組織の立場は依然不明」（2026-11-08 に `docs/session-records/CLAUDE-handoff-archive.md` へ移した 2026-09-13 の項）は**そのまま生きる** ——変わるのは
  「moderator の行為は一個人の行為ではない」という点だけである。
- **フッタの規則は必要条件であって十分条件ではない。** *"will be sent from an opensource.org
  email address"* は、そのアドレスからの全てが公式だとは述べていない。
- **二つの条件文の向きを分ける（2026-11-30 訂正）。** [process ページ](https://opensource.org/licenses/review-process) は、理事や職員が**個人資格で参加する場合に非 OSI アドレスを使うことを期待する**。その逆、すなわち「非 OSI アドレスなら個人資格」とは言っていない。McCoy 氏が法律事務所のアドレスから委員会を代表すると署名した例は、この process の文への違反例ではない。一方、**フッタの別の文「OSI からの連絡は OSI アドレスから送る」**とは表面上の緊張がある。どの条件に当てた観測なのかを区別し、送信ドメインだけで明示された資格を覆したり、規則違反と認定したりしない。
- **有利な側**: 発言を自動的に OSI の見解としない扱いは、**我々に不利な発言にも等しく掛かる** ——
  McCoy 氏の *"waivers/disclaimers of IP rights は自力では難しい"*（B1 に不利・§1.51）も、
  Landley 氏の #84 も、その通の資格と内容を確かめずに組織の判断へ置き換えない。**この扱いは片側だけを削らない。**

## 1.124 「OSI が実際に見られる canonical なテキスト」が手続上の要件である —— 改訂を告げた submitter が、その場で確かめられた（2026-09-27）

**逐語は `rounds/2026-09-24-license-review-modelgo-final-call-observed-3of3.txt`。**
ModelGo の steward が終了条項の置換文をリスト上に示したあと、McCoy Smith 氏は
2026-09-23 にこう書いた:

> *"Are you going to **update** ModelGo-BY-2.0 to reflect the new termination language below,
> and **would that be the version of the license that you are asking to be approved** by OSI? …
> I looked at the GitHub and the website for ModelGo and I hadn't seen that this revision had
> been made to the **canonical versions of the license** (which is what, ultimately, **OSI needs
> to be able to see in order to ensure we know what it is is being approved/disapproved**)."*

**steward の答えが、この規則の実務上の重さを示している** —— GitHub の本文は更新したが、
*"the text currently served from the ids.nus.edu.sg URL … is hosted on a **university server**,
and updating it **requires approval from the project manager**"* として**もう 1 つの公開複製が
古いまま残ることを自分から述べた**。

### ACD の側で何が答えているか

**この規則は、我々が既に機械強制している性質そのものである。**

| 要求 | 我々の層 |
| :-- | :-- |
| canonical なテキストが 1 つ決まっていること | `LICENSES/FROZEN.md` + **Check 453**（sha256 pin・対象 path 集合も pin） |
| 審査中に動かないこと | 同上 + `REVISION-PROTOCOL.md` §2（1.0 は永久凍結・次版は併置） |
| **配信されている形が、その 1 つと一致すること** | 週次の配信検査（`check_deployed_freshness.py`・提出パケットが "the text" として示す URL を `FROZEN.md` の pin と照合。動機は `against.md` #68 —— **repo 内の複製しか見ない層では、配信が変質したとき repo は全部緑のまま審査者だけ別のテキストを読む**） |
| **実際に審査者へ送った本文が、その 1 つと一致すること** | **Check 477**（`rounds/` の送信控えに貼り付けた本文 ↔ リポジトリの正本。**候補には凍結されていない次版の草案も入るので「凍結テキスト」とは言わない**） |

**最後の 1 行が、本節を読むまで存在しなかった層である。**
2026-08-26 に送った本文は `rounds/2026-08-26-license-discuss-sent.txt` に逐語で保存してあり、
実測すると**貼り付け部分は正規化して語単位で完全一致**する（差は保存時に付けた終端行のみ）。
**だが、それを確かめている層は 1 つも無かった** —— つまり ModelGo が現に踏んでいる失敗
（複数の複製が食い違う）を、我々は**偶然回避していただけ**だった。

### ⚠ この節が establish しないこと

**規則を満たすことは承認の条件を 1 つ満たすだけである。** McCoy 氏は同じ文で
*"may address what may be **the last concern**"* と述べており、**それは ModelGo についての
見込みであって一般則ではない。** また **Check 477 は「テキストが一致する」ことしか見ない** ——
**届いたかどうかは別の層**であり、我々の投稿が 3 通以上 moderation で拒否されている事実
（`against.md` #215 / #222）は、この層では一切救えない。

## 1.141 法律家の分析は手順の要件だった —— 2007 年 12 月に外れ、いまは開示である（2026-11-07）

提出の手順は 2007 年まで、免許を持つ法律家の分析を求めていた。同年 12 月の改定で要件は外れ、以後の手順はレビューの有無を述べさせている。要件へ戻す意見は続いたが、手順の語は戻っていない。旧い手順のページは手元に無いので、提出者がリストに引いた文から復元した（`rounds/1999-to-2026-license-lists-unread-threads-cited-observed-1of5.txt`）。〔2026-12-23 補い（採掘）: 2023-03 の旧い頁（2014-03 の Villa 氏の語を持つ版）は `rounds/2026-12-23-osi-website-archive-2023-03-approval-page-snapshot.txt` が持つ。2007 年の版は web.archive.org にしか無く、取得の経路が拒否するので、まだ手元に無い。理由の文は 2023-03 の頁にも無い —— `review-readings-13.md` §1.590〕

| 時期 | 手順の語 | 誰の文か |
| :-- | :-- | :-- |
| 2004-02 | [*"the analysis required in step three of the license approval process"*](rounds/1999-to-2026-license-lists-unread-threads-cited-observed-1of5.txt#L259-L260)（Harrison 氏は法律家に分析を頼む前に、同等の承認済みライセンスがあるかと、MPL 1.1 と全く同一の節にも完全な法律分析が要るかの 2 つを尋ねた。ここでの依頼予定は提出を検討した当人の計画である） | 提出を考えていた Ann W. Harrison 氏 |
| 2007-07 | *"Create a legal analysis of the license as it complies with the terms of the Open Source Definition. Each paragraph of the license should be followed by an explanation of how the paragraph interacts with each numbered term of the Open Source Definition. The analysis should come from a licensed practitioner of the law in your country."* | Jean-Marc Lienher 氏が `opensource.org/approval` から引いた。同じ月に Luis Villa 氏は、2 つの手順ページが *"radically different documents"* だと尋ねている |
| 2007-10 | *"the legal analysis required by step 3"* | Donovan Hawkins 氏 |
| 2007-12-12 | *"the license approval process has been dramatically revised"* | Ernest Prabhakar 氏（OSI Board Observer） |
| 2007-12-19 | 新しい手順の最初の提出が 5 項目を並べ、4 番目が *"Results of Any Legal Analysis Available"* で、答えは *"None."* | Sean B. Palmer 氏 |
| 2014-03-13 | *"our process requires"*、*"Describe any legal review the license has been through, and provide results of any legal analysis if available"* | Luis Villa 氏 |
| 2023〜 | [*"Describe any legal review the license has been through, including whether it was drafted by a lawyer."*](rounds/2026-09-14-osi-normative-pages-snapshot.txt#L28) | 作業部会の勧告（2023-01-26）の語で、いまの手順ページの語 |

**言えること。** 手順の語は「法律家の分析を出す」から「受けたレビューを述べる」へ動いた。委員長の 2024-12-18 の *"we do not require review by a lawyer, only recommend it. That is not a blocker."* はこの続きにある。

**言えないこと。** 外した理由の文は見つかっていない。議事録 2007-12-12 は *"the new approval process"* と書くだけで、分析の要件に触れていない。要件がどこまで守られていたかも分からない。Prabhakar 氏は 2004-10 に *"AFAIK there's not strict requirement for prior legal review -- though it is strongly suggested for various reasons."* と述べ、同じ時期に提出者は step 3 を守ろうとしていた。2012-01 にも John Cowan 氏は、MIT に帰属表示の条を足す案（まだ書かれていないライセンス）への助言で [*"IMHO you can reasonably ask for the outside legal review to be waived, given the simplicity of your license."*](rounds/1999-to-2026-license-lists-unread-threads-cited-observed-1of5.txt#L304-L305) と述べており、手順が変わったあとも要件のように読んだ人がいた。

**逆側。** 手順の語が緩んでも、審査の実際は緩んでいない。Bruce Perens 氏 2008-03: [*"I would think that legal review is a reasonable prerequisite before you submit a license here these days"*](rounds/1999-to-2026-license-lists-unread-threads-cited-observed-4of5.txt#L718-L719)（Perens 氏が直前に挙げたのは、意図が文から伝わらない可能性と、伝えたい意図自体が OSD に合わない可能性だった。ACD の問いでも、文案と許諾の目的を別々に確かめられる）。Josh Berkus 氏 2013-05-30: *"Personally, I don't have a problem with making legal review a de facto requirement of submitting a new license."*。McCoy Smith 氏 2021-02: *"ought to be a requirement of submission to license-review"*。どれも個人の意見で手順の語にはなっていないが、審査をするのはこの人たちである。

### レビューが無いと自分で述べた新規の提出は、少なくとも 24 件で、一覧に在るのは 1 件

2007-12 以降の `license-review` について、道具の候補数と手読みの記録がある。道具（`census_decision_statements.py noreview`・2026-11-08）の旧パターンは、提出の第 1 通から200件中13件を拾った。これは作者が弁護士でないことや起草者についての言明も含む候補数で、レビュー不在を確認した下限ではない。現在の道具は、その言明だけを不在の代わりには数えず、結果を文脈確認が要る候補として出す。修正後の全アーカイブの数は未測定である。手で読んだ24件（うち1件は返信で述べた）は別の記録で、道具の13件とそのまま比較しない。道具は最初、アーカイブを月の名の辞書順で読んで4月の返信を第1通と取り違えており、年と月の順に直して候補が7件から13件になった（portfolio-9b・PR 2610）。

Æsthetic Permissive（2007）、beer-ware（2008）、Modular Open Software（2012）、Public Software（2014・返信で述べた）、Russian Permissive（2014）、GG（2014）、Non-Coercive Copyleft（2015）、**Free Public License（2015）**、Binary Filters（2015）、YetiForce（2018）、libpng 2.0（2018・*"There was no other legal review that I'm aware of."*）、GPL-3+-with-whonix（2019）、ViraTrace（2020）、Qlovatech（2021）、Ritchey Permissive（2021）、Zeppelin（2023）、Setup Tooling（2024）、Accountable Resolver（2024）、PPPL BSD-3（2025）、Irrevocable MIT（2025）、OSCL（2026）、AI-MIT（2026）、Project Tick GPL（2026）、CompanioNation（2026）。

承認の一覧に在るのは Free Public License だけである（いまの 0BSD）。提出者は *"There hasn't been any external legal review or legal analysis of the FPL, as the only changes were the two removals mentioned above."* と述べた。legacy の提出では ICU が承認され、提出者は *"I am not aware of any published legal review of the specific text of this license"* と述べている。

**読み。** 残る 23 件の多くは別の欠陥を持っていた（条件、差別、起草の粗さ、提出の不備）ので、レビューの不在が原因だったとは言えない。承認された 1 件は ACD に最も近い型で、OSI は外部の法律家の助言を自分で取った（`board-decisions.md` §8.6）。**逆側**は、それが ISC から語を除いた短い本文で、ACD は新しい長い本文であることである（`against.md` #297）。
