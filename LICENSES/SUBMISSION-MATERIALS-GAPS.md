---
file: LICENSES/SUBMISSION-MATERIALS-GAPS.md
audience: オーナー（license-review への提出メールを自分の言葉で書く人）/ 次のセッションの実装者
last-updated: 2026-12-26
canonical-ref: LICENSES/SUBMISSION-MATERIALS.md §1（OSI が求める項目と、我々の事実）/ LICENSES/ACD-1.0.against.md #269 (a) / LICENSES/ACD-1.4.txt（表が引く条）/ LICENSES/ACD-1.7-DRAFT.txt（末尾の当て直しの行き先）
---

# license-review へ出すときの材料 —— gap ごとに、ACD 自身はそれを果たしているか（`SUBMISSION-MATERIALS.md` §1b の分冊）

**これは文面ではなく材料である**（`SUBMISSION-MATERIALS.md` の冒頭と同じ）。提出メールはオーナーが自分の言葉で書いて送る（B14）。2026-12-17 に、親の文書が byte の予算（Check 495）の advisory（120,000）を 546 B 越えたので、§1b の小節だけをここへ移した —— 中身は 1 字も変えていない。OSI が求める項目の表（463b が読む）と §0d（468 が読む）は親に残した。

### 1b. gap ごとに、ACD 自身はそれを果たしているか（`against.md` #269 (a)・2026-11-04）

上の gap の行は「既存のライセンスに無い」ことの確かめ方しか持っていない。審査者は続けて「では、この文書はそれを実際に果たしているか」を問う（Tiemann 氏 2007 *"if a license is submitted with promise X, then we should evaluate promise X as well as the OSD"*・`review-doctrine.md` §1.127）。約束ごとに、**作用として果たしているのか、明示しているだけなのか**を分けて書く。分類は 2026-11-03 の B10 再検証（承認済み 10 本の原文に法的作用で当てた・`ACD-OSI-BOTTLENECKS-EXTERNAL.md` B10 節）による。条番号は 1.4 草案のもので、確定した ACD-1.4 でもそのまま成り立つ（区切り線以降が byte で同じ・2026-11-23）。

| 約束 | 分類 | 確かめる指し先 | 逆側 |
| :-- | :-- | :-- | :-- |
| 機械が判定できる許諾（PREAMBLE・§6.5） | 果たしている（ただし確定した版で） | 確定した版の記述子 `ACD-<版>.machine.json` の `permissions.machineLearningTraining` / `textAndDataMining`（→ §6.1）と `reservationsAndLimits.tdmReservation: false`（→ §6.2）。記述子が引く条の実在は Check 451a、公開 manifest の boolean との一致は Check 451c が守る。1.3 では `ACD-1.3.machine.json` で確かめられる | 1.4 の記述子 `ACD-1.4.machine.json` は 2026-11-23 の確定で作った（E10 を 1.4 について閉じた）。1.4 の記述子は §9 も指す（`machineGeneratedMaterial` の §9.2・§9.3・2026-11-26 に確かめた）。1.0〜1.3 の記述子は §9 を指すキーを持たない（#269 (b)）。`license-discuss` に出した 1.0 を読む審査者には、この穴がそのまま在る |
| 学習・TDM の明示許諾（§6.1） | **明示しているだけ** | §6.5 の第 1 文が自分でそう述べる（1.0〜1.2 は *"Section 6 states expressly what Sections 3 to 5 would in any event permit"*、1.3 で *and 8* を足した（2026-11-29 訂正・portfolio-72 が版ごとの本文で確かめた）。1.4 草案は T108 で *"Section 6 operates on its own footing (Section 2.4) and also states expressly what …"* —— 独立の足場でもあるが、許す範囲は §3〜§5・§8 と同じ） | 0BSD や BlueOak（*"everything with this software"*）も、作用としては学習を許している。「既存は学習を許さない」と書けば誤り。法が学習を許す法域（日本の著作権法 30 条の 4 など・`rounds/2026-11-19-jp-chosakukenho-19-20-30-4-tokkyoho-68-78-94-99-snapshot.txt`）では、§6.1 が足す作用はさらに小さい。§6.5 の理由（許諾があるかを機械が判定しなくて済む）は、どの法域でも同じに効く |
| 留保しないこと・留保の撤回（§6.2・§6.3）と、付随条件を課さないこと（§5.2(b)・商標と名前の権利、合意した支払いの例外つき） | 作用として果たしている（Dedicator 自身の行為の範囲で） | 本文の §6.2・§6.3・§5.2(b)。記述子の `tdmReservation: false`（→ §6.2）。問いが現実であることの例: ハンブルク上級地裁 2025-12-10（*Kneschke v. LAION*・Az. 5 U 104/24）は、機械可読の形式を欠く留保は効かなかったと判断した（`ACD-1.0.jurisdictions.md`）。**当時の根拠は裁判所の press release**。2026-12-01 の AI による第三者掲載の判決文の照合では、形式を技術で限定せず、2021 年後半の利用時点の機械可読性が主張・立証されなかったという理由だった。現在・将来の自然言語の留保の無効へ一般化しない（`ACD-1.0.jurisdictions-sources.md` §9a (9)）。本人・弁護士の既読を意味しない。BGH への Revision が許可されていて確定しておらず、UrhG 60d 条により研究目的の TDM は留保の有無に関係なく通る | 他の権利者が自分の権利で付けた留保は撤回できない —— §6.3 自身が *"the Dedicator has no power to withdraw it"* と述べる（依拠しない旨の放棄はどの留保にも及ぶ） |
| データベース権の抽出・再利用（§7.2） | 作用として果たしている | §7.2 の *"extract and re-utilise the whole or any substantial part … repeatedly and systematically"*（sui generis 権の行為の語）。記述子の `databaseExtraction`（→ §7.2） | WordNet はデータベースを許諾の対象に含む（copyright のライセンスとして）。sui generis 権を名指す点が違う |
| 条件ゼロの特許許諾（§8.1・§8.2） | 果たしている | §8.2 の *"subject to no condition and are not terminable by the Dedicator under this Dedication on any ground"*、記述子の `patentRetaliation: false`（→ §8.2） | 特許としての作用は BSD-2-Clause-Patent・UPL・BlueOak と同じ型で、違いとして立証できるのは条件の有無だけ（範囲の書き方は文書ごとに違う） |
| モデル・出力に届く特許許諾（§8.4） | 作用として果たしている | §1.5 が特許を Covered Rights から除くので §6.4 だけでは届かない（§1.5・§6.4・§8.3 から読める。1.4 では §8.4 が理由を自分で述べる文を外した・T54・`ACD-1.4-SECOND-CLARITY-TRIAL.md` §14.28）。§8.4 は §8.1 末尾の内容限定を *"deliberately absent"* として外している。記述子の `patentUseForTraining`（→ §8.4） | 広さは費用でもある（`against.md` #16）。CERN-OHL-P-2.0 は Products に届くが内容限定を持つ（`submission-reference.md` の比較）。**ただし §8.4 も 1.1 から因果の限定を持つので、請求項の範囲の差は主張しない** —— 立つのは条件と終了を持たない組み合わせである（`ACD-1.0.gap-measurements.md` §1.133）。**Apache-2.0 との差は 1 文で言う**: Apache-2.0 §3 は [*"those patent claims licensable by such Contributor that are necessarily infringed by their Contribution(s) alone or by combination of their Contribution(s) with the Work"*](https://www.apache.org/licenses/LICENSE-2.0) に限り、作品から生じたモデルや出力を名指さない。§8.4 はそれを名指し、条件も終了も持たない。**作品を超えて届く特許許諾には承認の先例がある**: UPL は「Larger Works」へ届く特許許諾を持って承認された（理事会 2015-02-04・賛成 7・反対 0・棄権 2。[*"Board agreed the UPL is OSD compliant, however concerned about further changes."*](rounds/2015-02-04-osi-board-minutes-upl-approval-observed.txt#L6-L6)。議決は *"subject to the clarification of the language discussed"* の条件つきである〔2026-12-27 補い（採掘）: 引用が文の途中で切れ、条件と棄権を落としていた〕）。審査で Rosen 氏は、OSD は作品を超える特許許諾を求めず、多くのライセンスは Larger Works などを足して *"to be more generous than the OSD requires"* と述べている（2014-04-15・`ACD-1.0.gap-measurements.md` §1.154）。§8.4 の伸びはこの「OSD が求めるより気前のよい」側に入る —— OSD の問題にならない代わりに、OSD 適合の理由にもならない。その審査の逆側: Fontana 氏は同じ日に *"this license goes way beyond to the opposite extreme"* と述べ（ただし *"not sure if this is an OSI/OSD issue"*）、UPL は承認の前に範囲を *"the unmodified Software as contributed to or provided by such licensor"* と Larger Works に狭めた。§8.1 の *"as made available by the Dedicator"* は同じ形だが、§8.4 のモデルと出力への伸びはその外にある。**逆側**: Fontana 氏は Apache-2.0 に無い小さな特許の機能について *"may be more likely to raise doubts among potential users"* と述べている（`against.md` #308）。新しさは承認の理由であると同時に、疑いの理由にもなる。**もう 1 つの逆側**: 特許を保ちたい献呈者は ACD を選べない。データの供給源として自然な大学や研究機関がそうで、CC0 の審査（2012-02）では、CC が特許を除いた理由を献呈者が *"wanted to monetize them"* ことと伝えている（`ACD-1.0.gap-measurements.md` §1.153・`against.md` #311）。その人たちには CC0 が在り（特許を §4(a) で留保したまま献呈できる。ただし CC0 は OSI 未承認なので、OSI の一覧の中の代わりではない）、ACD はソフトウェアと学習の利用者を献呈者自身の特許の罠から守る側を選んだ（他人の特許は守らない・§8.5）、と書ける |
| §3 の有効性に依存しない公有化等価の地位（§3 + §4） | 果たしている | §4.4 の *"granted independently of Section 3, and not as a fallback for it"* と §2.4 | 献呈と許諾を並べる形には Unlicense の先例がある |
| 機械生成物（§9） | **宣言しているだけ** | §9.2 *"asserts no right in Machine-Generated Material"*・§9.3（判定しなくてよい） | 包括的な許諾に、付与としての作用を足さない。記述子は 1.4 から §9 を「Dedicator が主張しない」（`rightAssertedByDedicator: false`）の形で持つ（上の 1 行目） |
| 人格権（§12） | permissive に対しては果たしている | §12.1（放棄）・§12.2（不行使の約束と、別の文の同意・1.4 草案の T67。1.0〜1.3 は放棄できない法域でだけ放棄に代わって働いたが、1.4 草案は T101 で引き金を外し、全法域で §12.1 と並んで与える。§12.3〜§12.5 と §2.4 も同意を名指す） | EUPL-1.2 に放棄の先例がある。同意の形は Sado 氏が 2025 年に list で示した条と同じ構造（`review-readings-2.md` §1.218） |

**2013 年の規則の 5 項目との対照**（Villa 氏 2013-05-07 が示した規則の頁・`review-readings-2.md` §1.246・2026-11-16）: 1「確定の前に出し、意見で改訂できるようにする」→ 1.0 を `license-discuss` に出した経路（2026-08）と、出す版を 30 日置く段 6b。凍結した版は直さず次の版で直す手順は、改訂の場を次の版に置くもので、この項目と食い違わない。2「新しいライセンスの理由」→ 上の「何を達成したいか」の行と `REVIEWERS.md` の "In one screen"。3「最も近い承認済みとの比較」→ `REVIEWERS.md` の "Nearest approved licences" と "The new language, next to the nearest approved text" の表、`ACD-1.0.comparison.md`。4「法的な分析」→ **出せるものが無い**（上の「法的レビュー」の行・B1・問いは `QUESTIONS-FOR-COUNSEL.md`）。5「増殖の区分」→ 上の「増殖の区分」の行。**逆側**: 2013 年の規則は過去の版で、いまの頁の項目は §1.76 が照合した。過去の版の項目に答えることは、いまの要件を満たすことの代わりにならない。

**ACD の呼び方**（`review-readings-2.md` §1.243・2026-11-16 に点検）: Woolley 氏は *"There is no such thing as a public domain licence."* と書き、その種の文書を放棄の試みと代わりの許諾の組み合わせと描いた（2015-01-07）。入口と提出の文書（`REVIEWERS.md`・この文書・`ACD-1.0.submission*.md`・`ADOPTING.md`・FAQ）は「public domain licence」と 1 度も呼んでいない（grep で 0 件）。`REVIEWERS.md` の "What it is" は、公衆への著作権と隣接権の献呈と、それと独立に与える許諾（§4.4）の 2 つとして呼ぶ。**残る曖昧さ**: 散文の *the licence* は、文書全体を指すときと §4 の許諾を指すときがある（`REVIEWERS.md` に 31 回）。投稿と審査の返信で、全体は *ACD* か *the Dedication*、§4 は *the licence in §4* と書き分けると、Woolley 氏の言う 2 つの部分を混ぜずに済む（オーナーの言葉で）。

**この表が establish しないこと**: 「作用として果たしている」は、本文の文言をそのとおりに読んだときの話で、どの法域でも有効だという主張ではない（弁護士のレビューは無い・上の「法的レビュー」の行）。

### 出す版を 1.7 か 1.8 へ替える日の当て直し —— 「なぜ明示するか」の理由は、1.7 草案の本文に無い（記録・門ではない・2026-12-26・issue 21581）

**先に結論。** 1.4 は、機械学習を名指す理由を本文で述べる（§6.5 の第 2 文と前文）。1.5 がその文を外し、1.7 草案にも無い（`CHANGES-ACD-1.7.txt` の *Removed from ACD-1.4* の *preamble* と *6.5*）。**許しと約束は 1.7 草案にも在るが、理由は無い。** 下の答えを条番号だけ写し替えて送ると、審査者が本文を開いて探す文が見つからない。OSI は最初に目的を問う（親の §1 の「何を達成したいか」の行・Berkus 氏 2026-03-17）ので、この食い違いは最初の返信で見える。

**ほかの当て直しとの分担。** 上の表の 9 行のうち、留保・条件の無い特許・モデルと出力への特許・献呈に頼らない許諾・機械生成物の 5 行は [`SUBMISSION-MATERIALS-DEVICES.md`](SUBMISSION-MATERIALS-DEVICES.md) の「当て直し」の仕掛け 3・4・6・7 と理由 1・3・4 の行が（1.6 草案の語で）、データベース権の行は同じ冊の末尾の表の行 3 が持つ。ここには、どの表も持たない 3 行だけを置く。

| 上の表の行 | 1.7 草案での行き先（逐語） | 分類は変わるか（我々の読み） | 替える日に直す所 | 逆側 |
| :-- | :-- | :-- | :-- | :-- |
| 機械が判定できる許諾（1.4 の前文・§6.5） | 理由の文は**無い**。働きの側は在る: 1.7 草案 §2.2 *"The licence includes any Computational Use of the Work."*・§3.1（*"No notice, metadata, protocol element, header, robots directive, or other signal"* を留保と読まない）・§10.1 の例の通知 *"Machine learning and text and data mining are expressly permitted."*・§10.2（写しが付いていなくても全部の語が適用される） | 「果たしている」は、識別子から固定した本文と記述子へ着ける働きについてなら残る。**本文がそれを約束している、とは言えなくなる** | 約束の出どころを「本文の §6.5」から「提出者の説明」へ替える。記述子は `ACD-1.7.machine.json` が確定の日に出来てから指す（1.6 の記述子は学習の許しに 2.2、留保の無いことに 3.1 を当てている） | 1.7 草案には、機械が語だけでは決められない限りが 1.4 より多く書いてある: §2.2 の末文（許諾の下で持つ権利は、又許諾できる分だけ）と §2.5(a)（集中管理団体に預けた権利）。後者は献呈者が作品に添えて名指す約束で、名指されなければ機械には見えない |
| 学習・TDM の明示許諾（§6.1） | 1.7 草案 §1.9 と §2.2（上の行の文） | **明示しているだけ、のまま。** 1.4 は §6.5 が自分でそう認めた。1.7 草案では *includes* の語が同じことを言う —— 学習は許諾の中に入っている使い方の 1 つで、別の許しではない | 「§6.5 が自分で認める」を「§2.2 が *includes* と書く」へ | 自認の文が無いので、「なぜ名指すのか」と問われたとき本文で答えられない。1.4 の「独立の足場」（§6.5 の第 1 文の前半）は §2.7 の一般の文に移り、機械学習を名指しては言わない |
| 人格権（§12） | 1.7 草案 §2.6 *"The Dedicator waives all the Dedicator's Moral Rights in the Work."* と同じ条の同意・§2.5(c) の約束・§7.2(c)（死後に行使できる人も縛る） | permissive に対しては果たしている、のまま。§1.5 が実演家を足し、§2.6 が不作為（名の省略）を足したので、受け手に広い（一覧の 1.7-5・1.7-24） | §12.1 → 2.6 の第 1 文、§12.2 → 2.5(c) と 2.6、§12.4 → 7.2(c)、§12.5 → 6.3 | 同意が広いほど、放棄を認めない法で「広すぎる」と読まれる余地も広がる（ドイツなど・問いは `QUESTIONS-FOR-COUNSEL.md` の 3） |

**1.4 の理由の文に寄りかかっている答え（2026-12-26 に外向きの冊を語で当てた）。** 出す版を替える日に、右の列の扱いで直す。

| 1.4 の文 | 寄りかかっている所 | 1.7 草案で言えること |
| :-- | :-- | :-- |
| §6.5 第 1 文 *"states expressly what Sections 3 to 5 and 8 would in any event permit"*（重なりの自認） | `ACD-1.0.submission.md` §B.0 の 4（*§6, §7 and §9 state …*）/ `ACD-1.0.submission-reference.md` §1c / `SUBMISSION-MATERIALS-OBJECTIONS.md` の「目的そのもの」と「どの知的財産の制度」の行 / `REVIEWERS.md` の *The gap is real* と *It names training* の行 / 想定問答 A4・Q17 と、学習の許しの 2 問（`ACD-1.0.review-responses-clauses-2.md`）/ 反論の地図 O55・O105 | 言える。1.7 草案 §2.2 の *includes* を引く |
| §6.5 第 2 文の前半 *"silence on this subject leaves it to be inferred whether this is permitted"*（沈黙への理由） | `ACD-1.0.submission.md` §B.0 の 6 の *Output* / `SUBMISSION-MATERIALS-OBJECTIONS.md` の「出力に触れるのは曖昧さを生む」/ 反論の地図 O17 / `QUESTIONS-FOR-COUNSEL.md` の 6 | **本文では言えない。** 出力については理由でなく作りで答える: 出力の権利の有無に触れる 1.4 §6.4 の文は無くなり、§2.3(b) の特許の許諾、§2.5(a) の約束、§4.1（Result についても義務なし）が残る —— Chestek 氏の助言に近づいた側である（`ACD-1.0.objection-map-reasoning.md` の O17） |
| §6.5 第 2 文の後半 *"a permission that an automated system cannot determine is"* … *"no permission at all"*（目的） | 同じ 2 か所 / `ACD-1.0.comparison.md` §1.3 / 想定問答の「帰属が失われる」の問い（`ACD-1.0.review-responses-clauses.md`）/ `QUESTIONS-FOR-PRACTITIONERS.md` の 4 / `FAQ-2.md` A34 | **本文では言えない。** 提出者の説明として書き、本文の引用の形にしない |
| 前文 *"works that are meant to be learned from"*（誰のためか） | `ACD-1.0.submission.md` §B.0 の 4 の *Who it is for* / 親の §1 の「何を達成したいか」/ `REVIEWERS.md` の *What it is* / `QUESTIONS-FOR-COUNSEL.md` の 6 | **本文では言えない。** 1.7 草案 §2.2 の目的の文は *"to permit every use, known or unknown, as fully as if no Covered Right subsisted"* で、学ばれることを名指さない |

**この不在は、審査で両側に働く。**

- **有利な側**: 理由の文を条の中に置くことへの反対（Piana 氏・Berkus 氏 2026-01-16、Chestek 氏 2026-01-24・`against-2.md` #295・反論の地図 O8）は、1.7 草案では §6.5 と前文について当たらなくなる。§6.5 はその 7 条の中でいちばん長い 1 つだった。
- **不利な側**: 説明が本文の外へ出た。Chestek 氏は 2026-09-01 に、本文の外の説明は本文の働きを直さないと書いた（`against.md` #124）。だから理由は動機として述べるにとどめ、条の読み方の根拠には使わない。目的を問われた提出（親の §1）では、答えが提出者の言葉だけになる。

**この節が establish しないこと。** 1.8 の本文（本文が動けば引き直す）。1.7 草案に理由の文を戻すべきこと（外したのは 1.5 の決定で、ここではその帰結だけを書く）。語で当てたので、言い換えて寄りかかる文は落ちているかもしれない。
