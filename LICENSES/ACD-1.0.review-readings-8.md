---
file: LICENSES/ACD-1.0.review-readings-8.md
audience: OSI license-review / license-discuss participants, licence reviewers, 監査人
last-updated: 2026-12-03
reachable-via: ACD-1.0.review-readings.md
canonical-ref: LICENSES/ACD-1.0.review-readings.md / LICENSES/ACD-1.0.review-readings-7.md / LICENSES/READ-THREADS.txt / LICENSES/AS-OF.md
---

# 採掘の記録の続き（節 1.511 から）

`ACD-1.0.review-readings-7.md` が 800 行（Check 454）に届き、byte でも readings-6 を分けた上限（200,000 B）を越えていた（2026-11-29）ので、節 1.511 からの節をここへ置く。節の形・反映の欄・引用の規律は readings-7 と同じ。節番号は readings-7 の続きで、文書をまたいで重ならない（Check 500 が重複を止める）。readings-7 の既存の節は動かしていない。

## 1.511 §1.510 の物差しの割れに、理事の 3 つ目の声 ——「OSD は手段で、目的はソフトウェアの自由」「起草者の意図は外し、ライセンスの働きだけを見る」（Piana 氏 2026-08-31）、OSD の条に当たらなくても「一覧に加える要件を満たさない」（Piana 氏 2026-01-16・IDCIYMI）（B10・B2・against #130・2026-11-29）

**方法**: §1.510 と同じ 2026 年の未引用の 223 文のうち、Piana 氏（17 文）と Berkus 氏（12 文）の分を全部読み、ACD に当たる 2 通の前後を写しで開いた。どちらの通も `rounds/` に写しが在るが、下の文はドシエの md に逐語で無い（IDCIYMI の審査は against-2 と reviewer-positions §1.140 が委員会の告知の側から読んでいる）。

| 発言 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| *"for sure me must exclude the intent of the drafter. Only the operation of the license if *per se* it violates OSD *and/or* impairs the Software Freedom principles. OSD is a means to an end, the end is Software Freedom, that at least is my take."* | Carlo Piana 氏 2026-08-31（理事・OpenMDW の審査・`license-review`） | 両側。§1.510 の 2 つの物差しのうち、目的を自由に置く点では元委員長（Chestek 氏）の側に立つ。同氏は、仮定した起草者の意図でなくライセンスの働きが OSD やソフトウェアの自由を損なうかを見る、と述べた。ただし、意図を推測しないことと、誰が起草・レビューしたかの開示や投稿の作成過程（B14）を問わないことは別である。この文から ACD の AI 起草を審査対象外とは読めない。§16.4 の Steward の名の例外は「働き」として問われうる（不利・#179） |
| *"This is a total waste of time and energy and I personally invite all submitters NOT to do that unless there are really compelling legal reasons, or proof of widespread adoption, both totally absent here."* / [*"I take the view that this license does not meet the requirements for being added to the list of officially approved licenses, although per se does not seem to violate any OSD rule, at a cursory evaluation."*](rounds/2004-to-2026-license-lists-rule-census-cited-observed-4of6.txt#L213-L213) | Piana 氏 2026-01-16（理事・*"in his personal capacity"*・IDCIYMI-1.0 の審査） | 不利（B10・B2）。OSD の条に当たらなくても、一覧に加える要件を満たさないことがある、と理事が書いた。足りない物として「強い法的な理由」か「広い採用の証拠」を挙げた —— ACD は後者を持たず（B2）、前者を B10 の gap で示すしかない |
| *"the addition of aspirational language in legal text, especially without a clear indication that this is not legal text, is IMHO a source of potentially confusing language"* | Piana 氏 2026-01-16（同じ通） | 有利な向き。ACD-1.4 の前文は見出しで作用の条から分けられ、自分を *"not part of the operative terms"* と言う（TRIAL §6 が前文を外す案を退けた理由と同じ線）—— 「法的な文でないことの明示」を持つ |

**ACD-1.4 への当て。** Piana 氏の 2 通は、against #130（列挙できる試験を全部通っても承認は保証されない）を、理事の個人の文で裏づける —— OSD に当たらない MIT 型の提出に「一覧に加える要件を満たさない」と書いた。足りない物の名指し（強い法的な理由・広い採用）は、ACD の B10 と B2 にそのまま当たる。一方、08-31 の「起草者の意図は外し、働きだけを見る」は、条項の効果を意図の推測から分ける立場の材料になる。これを起草の経緯の免除には広げない。[現行の提出手順](https://opensource.org/licenses/review-process) は、法律家が起草したかを含め、受けた法的レビューの開示を求める。投稿の AI 利用を扱う B14 も、条項の効果とは別に確認する。

**逆側。** (1) 2 通とも Piana 氏が *"my take"* / *"I personally"* / *"in his personal capacity"* と断った個人の文で、委員会や理事会の判断ではない。(2) IDCIYMI は MIT からの小さな改変で、ACD のように既存の承認済みに無い効果を主張する提出ではない —— 「強い法的な理由」を ACD が持つかは B10 の gap が立つかに掛かり、この文はそれを決めない。(3) 「意図を外す」は OpenMDW の終了の条の文脈で、起草の経緯（AI が書いたこと）を量らないとまで述べた文ではない。

**この節が establish しないこと。** ACD が「一覧に加える要件」を満たすこと、または満たさないこと。起草の経緯が審査で問われないこと。

**反映**: B10（Piana 氏 2026-01-16 の「強い法的な理由」—— gap が立つかに掛かる）/ B2（同じ文の「広い採用の証拠」）/ against #130（OSD に当たらなくても一覧に加える要件を満たさない、の理事の文）/ 入口（議題 40 の 1 文に Piana 氏の「働きだけを見る」を足すかは 7f へ） → **7f（2026-11-30）: 足さない** —— 議題 40（5/0/0）は入口の表の行を 1 文に限り、Piana 氏 2026-08-31 の文は register の B10 の側に置くと決めた（PR 4411・PR 4416 で B10 に入っている）。足せば入口の主張を変える判断なので合議に要り、起草の経緯を量らないという推定（上記のとおり原文はそこまで述べていない）を理事の個人の文（*"that at least is my take"*）で入口に立てることになる/ errata なし。

## 1.512 `license-discuss` に出すことの手続きの上の位置を、いまの委員長はどう述べたか ——「承認されそうかの最初の感触を得る場として使う人もいる。そのためならそれでよい」（Smith 氏 2026-01-05）、「議論はされるが、承認の手続きには乗らない」（Smith 氏 2026-03-13）、steward でない提出者には steward の了解を（2026-01-05・2026-08-27）（B14・against #13・§1.505 の材料・2026-11-29）

**方法**: §1.510・§1.511 と同じ 2026 年の未引用の 223 文のうち、Smith 氏（45 文）の分を全部読み、手続きについての 3 通の前後を写しで開いた。3 通ともドシエの md に逐語で無い（§1.508 は同じ人の 2026-03-17 の通 —— 議論か提出か —— を持つ）。

| 発言 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| *"if you want this approved to add to the OSI list, the proper e-mail list is license-approval, not license-discuss. Some people use license-discuss as a place to get an initial sense of whether a license might get approved, so if you're doing that here, then it's OK."* / *"Indicate that you've contacted the license steward (since you are not the steward) and indicate whether they approve or disapprove of submission of this license for approval"* | McCoy Smith 氏 2026-01-05（委員長 —— 在任の表では 2026-01 から・`license-discuss`「Adding the curl license」） | 有利（手続き）。ACD-1.0 を `license-discuss` へ出したのは、この「最初の感触を得る」使い方で、委員長が「それでよい」と書いた型に当たる。承認の窓口は別のリストだとも書いた（`license-approval` は `license-review` を指す言い違いと読める） |
| *"You've submitted to the license-discuss list, which is where licenses are discussed, but does not result in the license being put through the approval process."* | Smith 氏 2026-03-13（委員長・AI-MIT への返事・`license-discuss`） | 不利の側の確認（against #13）。`license-discuss` の投稿は承認の手続きを始めない —— ACD の承認の手続きはまだ何も始まっていない、という register の読みと同じ |
| *"And I'd also like it if that submission be made by someone who has confirmed with PSF that that's what they want (which was done with the submissions of Python-2.0.1 and CNRI-Python-GPL-Compatible."* | Smith 氏 2026-08-27（委員長・`license-review`「Python licenses」） | §1.505 に当たる。steward でない人の提出には steward の了解の確認を求めた —— ACD はオーナーが Steward（1.4 §16.5）で、提出もオーナーが自分でする（ゲート 0）ので、この確認は要らない側に居る |

**ACD への当て。** 3 通は、ACD がいま居る手続きの位置を、いまの委員長の文で決める: (1) `license-discuss` への 1.0 の投稿は、承認の見込みの感触を得る正当な使い方である。(2) それは承認の手続きではない。(3) 本申請（`license-review`）を出すのは Steward 自身で、了解の確認の段は要らない。§1.505 の Fontana 氏 2020 の「通常の提出者は steward」と、§1.508 の同じ委員長の「議論か提出か」と合わせると、手続きの道筋は決める側の文で一本につながる。

**逆側。** (1) 1 通目の「それでよい」は、感触を得る場として使うことを許すだけで、感触の結果（ACD の投稿にアーカイブ上の返信が無いこと・少なくとも 3 通は moderation で拒否されたこと）が何を意味するかは述べていない。(2) 2 通目は AI-MIT が両リストへ同時に送ったことへの整理で、ACD の投稿についての文ではない。(3) 「license-approval」は委員長の言い違いと読んだが、それは我々の読みである。(4) Steward 自身の提出であっても、B14（moderator の通知）の下で、送る文はオーナーが自分の言葉で書く —— 手続きの資格は、送る文の作り方の条件を解かない。

**この節が establish しないこと。** `license-discuss` の沈黙が承認の見込みを示すこと。本申請が受け付けられること。

**反映**: B14（委員長 2026-01-05 —— discuss は感触を得る正当な場・Steward 自身の提出は了解の確認が要らない）/ against #13（委員長 2026-03-13 —— discuss は承認の手続きを始めない）/ errata なし。

## 1.513 「OSI は、少なくとも黙示に特許の許諾を与えないライセンスを長く退けてきた」と、許諾者を「最初の作者」と定めることの欠陥 —— 2026-05-22 に否決された OSCL への元委員長の所見（Chestek 氏 2026-02-20）（B10・§8・§1.4・B1 の材料・2026-11-29）

**方法**: §1.510〜§1.512 と同じ 2026 年の未引用の文のうち、Chestek 氏の OpenMDW 以外の分から、ACD の条の作りに当たる 1 通の前後を写しで開いた。Open Source Copyleft License（OSCL）1.0 は 2026-05-22 の理事会で否決された（`board-decisions.md` の否決の表）。この通は Kevin Fleming 氏の通を `>` で引いた後に本人の文が続く形で、下の文は引用の外の本人の文であることを写しで確かめた。ドシエの md に逐語で無い（READ-THREADS-2010 に件名の読了の行だけが在る）。

| 発言 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| *"The clear answer to the second bullet is that no lawyer was involved in the drafting of this license. This was evident from the first two lines."* | Pamela Chestek 氏 2026-02-20（委員・元委員長・OSCL の審査・`license-review`。「second bullet」は審査の手順の「法的レビューを述べよ・法律家が起草したか」の項） | 不利（B1）。法律家の目の無さは本文の最初の 2 行で分かった、と書いた |
| *"The licensing party for the patent rights is the Author, the "original creator of the Software." The original creator may not be the one granting the license."* / *"The original creator may have assigned their copyright and patent rights to someone else who is granting the license. If so, the assignee is not granting the patent rights since it is the Author (who now doesn't have any) who grants the rights to them."* | Chestek 氏 2026-02-20（同じ通） | 有利（§1.4）。許諾者を「最初の作者」と固定すると、権利を譲り受けた人が許諾しても特許の許諾が立たない、という欠陥の型。ACD-1.4 の §1.4 は Dedicator を *"each person or entity applying this Dedication to the Work, to the extent that person or entity holds or may hold Covered Rights, Moral Rights, or patent claims in it"* と、適用する人がその時に持つ権利で定めるので、この型に当たらない |
| *"The OSI has long disapproved licensees that don't, at least implicitly, grant a patent license and this one in some situations may not."* | Chestek 氏 2026-02-20（同じ通） | 有利（B10・§8）。特許の許諾（少なくとも黙示の）を欠くライセンスは長く退けられてきた、と元委員長が書いた —— CC0 の 4(a) の特許の否認が審査で重く見られた理由と同じ線で、ACD の §8 の明示の特許の許諾が答える側に在る |

**ACD-1.4 への当て。** 3 文は ACD の作りの 2 つ（§1.4 の Dedicator の定義・§8 の明示の特許の許諾）を、否決された提出の欠陥の側から支え、同時に B1 の重さ（本文の最初の 2 行で法律家の目の無さが分かる）を足す。ACD の本文の最初の数行（題名・前文）が審査者にどう読まれるかは、この文からは分からない。

**逆側。** (1) この通は 1 人の委員による過去の審査の要約である。ただし、OSD の本文に特許の語がないことから、特許の扱いを審査基準の外とは読めない。OSI の公表した [Common reasons for rejection](https://opensource.org/licenses/common-reasons-for-rejection-of-licenses) の第 1 項は、特許を許諾しないという明示を OSD 6・7・8 の問題とし、特許に触れない文は許諾の表現から黙示の許諾を読める場合に認められうる、と区別する（2026-12-01 確認）。全てのライセンスに明示の特許条項を要求する文ではないが、個人の見解だけでもない。ACD の §8 はこの適合上の問いにも答える条であり、その射程の十分性と gap は別に評価する。(2) OSCL の否決の理由は理事会の表に書かれておらず、この通の指摘のどれが効いたかは分からない。(3) 「最初の 2 行で分かった」は OSCL の本文についてで、ACD について述べた文ではない —— だが B1 の「法律家の目の無さは本文から読まれる」という型の材料ではある。

**この節が establish しないこと。** 明示の特許条項が全てのライセンスに必須であること。§8 の存在だけで ACD の特許許諾の射程や OSD 適合が十分であること。ACD の本文から法律家の目の無さが読まれること、または読まれないこと。

**反映**: B10（Chestek 氏 2026-02-20「黙示にでも特許の許諾を与えないライセンスは長く退けられてきた」—— §8 が答える側・公表された特許除外と沈黙の区別、明示の条項が一律必須という意味ではない、の限りつき）/ B1（同じ通「法律家の目の無さは最初の 2 行で分かった」）/ errata なし。

## 1.514 決める側は FAQ と解説を、本文を直さない明確化の受け皿として勧めた —— Phipps 氏 2015・Kuhn 氏 2022・Berkus 氏 2025（議題 47 の材料・against #124 の逆側・B13・2026-11-30）

**方法**: 決める側の通の本人の文（`acd-compact/6c-mining/dec.json`・2015 年以降）から、FAQ・commentary・examples・explanatory などの語と licen の語を同じ文に持ち、ドシエに 8 語の連なりで逐語の無い文を出した（119 文）。主題が FAQ・解説の文書そのものの文を読んだ。1 文（2020-03-30 の *"annotated to the license"*）は McCoy Smith 氏の通の中に `>` の印なしで引かれた Cem Karan 氏の文で、外した。議題 47（ChatGPT の英語の事例 31 冊を入れるか）の票で cb が「事例集の量を論じた決める側の文は見ていない」と書いた限りを埋めるために当てた。

| 発言 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| *"You may want to add an FAQ to your licenses that clarifies potential confusions. In another context I found that using an FAQ to capture clarifications that did not merit changes to the license text was very helpful to developers learning about the impact of the license."* | Simon Phipps 氏 2015-10-12（ケベックのライセンスの審査・`license-review`・理事 —— 同氏の署名は 2015-04 に *"OSI President"*、2015-12 に *"Director, The Open Source Initiative"* で、10 月はそのどちらか。この通の署名は名だけ） | 有利な向き。本文を変えるに値しない明確化の受け皿として FAQ を勧めた |
| *"If the license submitter doesn't provide that FAQ, OSI should really write it as part of the approval document."* | Bradley M. Kuhn 氏 2022-12-23（Open Logistics License v1.2 の審査・`license-review`・同じ月の通で本人が *"I ask OSI's Board to REJECT acceptance"* と理事会の外から求める形で書く —— 理事でなかったことの証明ではない） | 両側。直前の文が FAQ の中身を決めている —— *"whether the license is in service to a broader FOSS community beyond the organization submitting it"*（同じ通）。明確化の FAQ ではなく、採用の問い（B2）に答える FAQ |
| *"I do think it would be useful to have a commentary on the license in the OSI's catalog if it's approved, though, explaining exactly what this license is intended for."* | Josh Berkus 氏 2025-02-07（Luther-LAW の審査・`license-review`・本人が *"By my personal vote"* と書く・委員長の在任の表では 2025-03 から） | 有利な向き。承認の後に、用途を説明する解説をカタログに置くことを勧めた |

**ACD への当て。** (1) **against #124 の逆側**: #124 は Chestek 氏 2026-09-01 の「本文の外の説明で本文の曖昧さは直らない」を記録する。Phipps 氏の文はこれと食い違わない —— Chestek 氏が退けたのは**本文の欠陥を FAQ で直すこと**、Phipps 氏が勧めたのは**本文を変えるに値しない明確化を FAQ に置くこと**。ACD の `FAQ.md` の冒頭にある「非規範。齟齬があれば本文が勝つ」という表示は優先関係を示すが、個々の答えが後者に収まる証拠にはならない。答えが述べる許可・条件・限定を提出対象の条文に照合し、本文だけでは決まらない権利や義務を FAQ で補っていないかを確かめる必要がある。本文に実質的な曖昧さが残るなら、非規範の表示があっても本文側の問題として扱う（[新規ライセンス基準 3](https://opensource.org/licenses/review-process)）。(2) **議題 47 と B13**: 3 人とも勧めたのは 1 つの FAQ か 1 つの解説で、事例の量ではない。問いを `FAQ.md` か逐条へ移して受け皿を 1 つに保つ乙と合い、31 冊を別に足す甲を支える文は無い。(3) **B2**: Kuhn 氏の FAQ は「提出者の組織を越えて広い共同体に仕えるか」に答える FAQ である。`FAQ.md`（使う人向け・日本語）にこの問いの項は無く、答えは against #4 と入口（`REVIEWERS.md`）の 2 行が持つ —— 使っているのは作者の 1 リポジトリだけ、という答えで、Kuhn 氏の問いには不利に答えることになる。

**逆側。** (1) 3 つとも提出者への勧めで、FAQ や解説の有無が承認・不承認に効いた記録は採掘で見ていない。(2) Phipps 氏の役は前後の署名から理事と読む（10 月の通そのものは名だけの署名）。Kuhn 氏の役は確かめていない（census が拾った名をそのまま決める側とは書かない）。Berkus 氏はこの通の時点で委員長ではない。(3) FAQ を足しても本文の欠陥は閉じない（#124）—— この節は、FAQ を増やすことが承認の確率を上げると読む材料にはならない。(4) 事例集（worked examples）そのものの量を論じた決める側の文は、この当てでも出なかった。

**この節が establish しないこと。** OSI が提出者に FAQ を求めること。ACD の `FAQ.md` が審査で読まれること。非規範と表示した FAQ の全項目が、本文の変更を要しない明確化に収まること。

**反映**: against #124（逆側に Phipps 氏 2015-10-12 —— 本文を変えるに値しない明確化の受け皿としての FAQ・本文の欠陥を直すこととは別、の限りつき —— ドシエ役へ）/ B13（3 人の勧めは 1 つの受け皿で量ではない —— 議題 47 の乙の材料）/ B2（Kuhn 氏 2022-12-23「提出者が FAQ を出さないなら OSI が承認の文書の一部として書くべき」—— 広い共同体に仕えるかの問い）/ errata なし。

## 1.515 新しい提案に理事が最初に当てた物差し ——「派生物が何かは起草者が決められない。決められるのは copyleft の射程」「名前の制限はライセンスに属するか。商標の許諾を含まないとは言える。残りは商標法から従う」「提出の前に FOSS ライセンスの専門家の法的レビューを。我々は法的に健全に使える状態のライセンスだけを受け入れる」（Piana 氏 2026-11-30・個人の資格と明記）（B1・§5.1・§11.1・2026-12-01）

**方法**: 統合の 2026-12-01 03:33 UTC の取得で `license-discuss` の 11 月に新着 4 通が入り、census（`census_decision_statements.py threads`）が未読 1 本（2026-11-28 "[DISCUSS] FL-Copyleft License v1.0 - lightweight copyleft proposal"）を出した。提案（163.com の個人・11-28）、Piana 氏の返信（11-30）、Landley 氏の返信（11-30・決める側ではない）の 3 通を全文で読んだ。Piana 氏の通は `rounds/2026-11-license-discuss-fl-copyleft-piana-personal-capacity-observed.txt` に無改変で置いた。提案者の本文は添付（scrubbed）で、リストには説明だけが載った。

| 発言 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| [*"You cannot decide what a derivative is, you can control if the copyleft scope of the license extends to all or some of them."*](rounds/2026-11-license-discuss-fl-copyleft-piana-personal-capacity-observed.txt#L35-L35) | Carlo Piana 氏 2026-11-30（理事・`license-discuss`・末尾に *"in his personal capacity"* と明記・提案の説明だけに当て、本文は見ていないと断る） | ACD には当たらない向き。ACD は copyleft の射程を持たず、§4.2 は derivative works を**許す**だけで、何が派生物かを定めない |
| [*"Does this belong in a license? You can surely say that the license does not encompass any express or implicit license over trademarks and the very name of the license. The rest follows from TM laws."*](rounds/2026-11-license-discuss-fl-copyleft-piana-personal-capacity-observed.txt#L56-L56) | 同上 | 有利な向き。ACD-1.4 §5.1 は約束の除外に *"under trademark rights or rights in a name (Section 11.1)"* を置き、§11.1 は商標と名前の権利を献呈の外に置く —— Piana 氏が「言える」とした形。FL-Copyleft の「書面の同意なしに元の名前を使えない」という**条件**の形は取っていない |
| [*"Maybe some legal review from a FOSS licensing expert would be beneficial at some point, before submission. We only accept licenses that are ready to be used in a legally sound way."*](rounds/2026-11-license-discuss-fl-copyleft-piana-personal-capacity-observed.txt#L91-L91) | 同上 | 不利な向き（B1）。提案者の *"No formal legal counsel review has been performed yet."* への応答。「要件」とは書かず *"Maybe … beneficial"* で、受け入れの条件は *"legally sound"* である |

**ACD への当て。** (1) **B1**: 2026 年の決める側の文で、法的レビューを提出の前に勧めた最も新しいものになる（それまでの最新は B1 の Smith 氏 2026-03-17）。形は勧め（*"Maybe"*）で、B1 が既に持つ Chestek 氏 2024-12-18 *"we do not require review by a lawyer, only recommend it"*（`REVIEWERS-RECORD.md`）と同じ線にある。新しいのは受け入れの条件の言い方 —— *"ready to be used in a legally sound way"* —— で、法律家の有無ではなく本文の状態を物差しにしている。ACD はこの物差しに、errata の全数と `ACD-1.0.against.md` の不利な事実で答えるほかなく、法律家の目が無いこと（B1）はそのまま残る。(2) **§5.1・§11.1**: 名前の制限をライセンスの条件にせず「許諾に含まない」と言う形を、理事が自分から勧めた。ACD-1.4 の形はこれと同じで、§11.1 が商標と名前を献呈の外に置き、§5.1 の約束の除外がそれを受ける。1.5 草案でもこの形は動いていない（CHANGES に §5.1・§11.1 の項は無い）。(3) **派生物の範囲**: ACD は copyleft を持たないので当たらない。ただし「起草者が派生物を定義できない」という物差しは、§1.3 の Work の定義（*"any collection or compilation of these"*）を審査者が読むときにも効きうる —— ACD は Work の**範囲**を定義しているのであって、法の上の派生物を定義してはいない、と答える材料になる。

**逆側。** (1) Piana 氏は末尾に *"in his personal capacity"* と書き、理事会の声ではない。提案の本文も見ていない。(2) 「法的レビュー」の文は提案者の自認（レビュー未実施）への応答で、一般の要件を述べたものではない。*"We only accept"* の主語は OSI だが、そのすぐ前の文は *"Maybe"* で始まる。(3) 商標の文は「ライセンスに属するか？」という問いの形で、FL-Copyleft の条件の形を退けたと確定して読むことはできない。(4) この通は 2026-11-30 の 1 通で、他の決める側（Chestek 氏・Smith 氏・Fontana 氏）はこのスレッドに書いていない（11-30 16:43 の Landley 氏の返信まで）。

**この節が establish しないこと。** OSI が提出の前の法的レビューを要件にしていること。ACD の §5.1・§11.1 の形が審査で有利に働くこと。

**反映**: B1（Piana 氏 2026-11-30「提出の前に FOSS ライセンスの専門家の法的レビューを」「法的に健全に使える状態のライセンスだけを受け入れる」—— 個人の資格・勧めの形・受け入れの条件は本文の状態 —— ドシエ役へ）/ §5.1・§11.1（名前の制限をライセンスの条件にせず許諾に含まないと言う形を理事が勧めた —— 本文役へ・1.5 で動かす理由は無い）/ errata なし。

## 1.516 短い提出に対する 2007 年の 2 つの返答 ——「テストに合わせて書くな・ライセンスは利用者を得るために書く」（Nelson 氏）と「単純すぎて無価値になりうる・作品に含まれる他の知財は」（Rosen 氏）（B2・B3・B10・2026-12-02）

**方法**: 機械層の census の件名の MIME 復号の直し（PR 5141 を含む束）で、"Æsthetic Permissive License - For Approval"（`license-review` 2007-12）の会話の始まりが 12-28 から 12-19 に動き、候補の上で未読に戻る。この会話は 2026-11-12 に読了し、`against.md` #249・#10・#6 へ運んでいた（`READ-THREADS-LOG-2026-11-15.md`）。読み直すと、その時に運ばなかった 2 通が在った。どちらも rounds/ に無改変で置いた。提出は 5 行未満の寛容型で、提出者は *"Is under five non-blank lines of text"* を新しいライセンスの理由に挙げていた。

| 発言 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| [*"Do not "teach to the test".  Write the license that accomplishes the"*](rounds/2007-12-license-review-aesthetic-permissive-nelson-teach-to-the-test-observed.txt#L30-L30) *"goal you have in mind."* … *"You write a license to"* *"get users.  Worry about THAT and OSD compliance later."*（直前に *"Looking at other licenses and copying them is a REALLY BAD practice."*） | Russ Nelson 氏 2007-12-20（`license-review`・提出者が「承認済みの短い 5 本に合わせた版に替えると承認の見込みが上がるか」と尋ねたことへの返答・2007-12 の役は確かめていない —— 2008-05 の通を `review-precedents.md` は委員長として引く） | 両側。承認されそうな形に合わせて書くより、目的を果たす本文を書けという勧めは、ACD が既存の文を写さず効果から起草したことと同じ向き。同時に「ライセンスは利用者を得るために書く」は、利用者が作者の 1 リポジトリだけという ACD の弱点（B2・against #4）に向く |
| [*"What about all the other IP rights that might be embodied in a work?"*](rounds/2007-12-license-review-aesthetic-permissive-rosen-too-simple-observed.txt#L27-L27) / [*"A license can be so simple as to be worthless."*](rounds/2007-12-license-review-aesthetic-permissive-rosen-too-simple-observed.txt#L29-L29) | Lawrence Rosen 氏 2007-12-28（`license-review`・同じ提出へ・役は確かめていない） | 有利な向き（B3・B10）。短さそのものは価値ではなく、無保証の文の主語・「instrument」の語・保存の場所・著作権以外の知財を問うた。ACD-1.4 の長さの多くは、この問いに答える条（§7 のデータベース権・§8 の特許・§12 の人格権・§13 / §14 の主語と範囲）にある |

**ACD への当て。** (1) **B3（長さ）**: B3 は「長い」を不利として持つ。Rosen 氏の文は逆側の材料で、短い本文が何を答えないかを並べる —— ただし ACD が長すぎないことを示すものではなく、条ごとの必要は別に示す（`against.md` #6 に 2026-11-12 に運んだ「曖昧でないライセンスは決めた行数には収まらない」の文と同じ会話）。(2) **B10（gap）**: 「他の知財は」は、著作権だけを扱う短い献呈と ACD の差（特許・データベース権・人格権）を、審査する側が自分で問うた記録である。(3) **B2（採用）**: Nelson 氏の「利用者を得るために書く・OSD の適合は後」は、採用の見込みを先に問う向きで、ACD に不利に働く。2007 年の 1 人の文で、いまの公表基準（`review-rules.md` の 8 基準）は採用を承認の要件にしていない。

**逆側。** (1) どちらも 2007 年の個人の文で、委員会や理事会の決定ではない。Æsthetic は承認されていない（取り下げか止まったかはこの 2 通では分からない）。(2) Rosen 氏の問いは 5 行未満の本文へのもので、ACD の長さを支持した文ではない。(3) Nelson 氏の「OSD の適合は後」は提出者への励ましで、審査の基準を述べたものではない。

**この節が establish しないこと。** 長いライセンスが審査で有利なこと。採用が承認の要件であること。

**反映**: B3（Rosen 氏 2007-12-28「単純すぎて無価値になりうる」・短さを価値としない逆側の材料・ドシエ役へ）/ B10（同「作品に含まれる他の知財は」—— 著作権だけの短い献呈との差を審査する側が問うた記録・ドシエ役へ）/ B2（Nelson 氏 2007-12-20「ライセンスは利用者を得るために書く」・不利・against #4 の補い・ドシエ役へ）/ errata なし。

## 1.517 AI モデルの利用方針（AUP）に置かれた広い補償の義務 ——「open source の原則と緊張し、衝突しうる」「AUP という名で置くのは妙」（Fontana 氏）と「OSD に反する点は見えない」（Maffulli 氏）（§5.2(b)・§10.1・B15・2026-12-03）

**方法**: `license-discuss` の 2026-12 の写し（2026-12-03 01:40 UTC の取得・統合の PR 6840）で、"Comments on Apertus LLM Acceptable Use Policy"（2026-12-02〜03・4 通）を全文で読んだ。ACD の語は 0。起こしの Maffulli 氏の 1 通と Fontana 氏の 2 通を rounds/ に無改変で置いた。4 通目は参加者の Woolley 氏（決める側ではない）で、要旨だけを下に書く。会話は取得の時点で 4 通で、その後の通は読んでいない。Apertus は提出ではない —— モデルのライセンスは Apache-2.0 で、AUP はそれに付く別の文書である。AUP は受け手に ETH Zurich・EPFL への補償（*"indemnify, defend, and hold harmless"*）を課し、再配布の相手にも明示の同意で同じ AUP を受けさせる義務（back-to-back）を課す（起こしの通に AUP の全文が在る）。

| 発言 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| [*"Apertus is one of the few that I'd say respects the OSAID v1.0."*](rounds/2026-12-license-discuss-apertus-aup-maffulli-question-observed.txt#L16-L17) / [*"I don't see issues that would make it incompatible with the OSD."*](rounds/2026-12-license-discuss-apertus-aup-maffulli-question-observed.txt#L23-L24) / [*"Does this policy contain anything contrarian to the open source principles?"*](rounds/2026-12-license-discuss-apertus-aup-maffulli-question-observed.txt#L26-L26) | Stefano Maffulli 氏 2026-12-02（2024-09 の記録では OSI の事務局長。この通は個人のアドレスから送られ、2026-12 の役は確かめていない） | 問いの起こし。本人は OSD に反する点は見えないと書く |
| [*"I have generally been inclined to assume that generally worded indemnification obligations as broad as this one"*](rounds/2026-12-license-discuss-apertus-aup-fontana-indemnification-observed.txt#L53-L54) … [*"are in tension with and maybe in conflict open source principles, but I've never been able to get anyone else to pay attention to the problem."*](rounds/2026-12-license-discuss-apertus-aup-fontana-indemnification-observed.txt#L56-L58) / [*"Narrower, if oddly worded, indemnification clauses exist in some more modern FOSS licenses."*](rounds/2026-12-license-discuss-apertus-aup-fontana-indemnification-observed.txt#L58-L59) | Richard Fontana 氏 2026-12-02（2026-08 の記録では委員。2026-12 の役は確かめていない） | ACD に有利な比べる材料（受け手に補償を課す義務は ACD に無い）。ただし本人の言うとおり個人の傾き |
| [*"I would add that putting that language in some appendix labeled an "Acceptable Use Policy" seems odd."*](rounds/2026-12-license-discuss-apertus-aup-fontana-indemnification-observed.txt#L75-L76) / [*"It has nothing to do with "acceptable uses""*](rounds/2026-12-license-discuss-apertus-aup-fontana-indemnification-observed.txt#L76-L77) | 同じ人・同じ日の 4 分後 | 付随の文書に、名と違う義務を置く形への疑問。ACD §5.2(b) が Dedicator に禁じる形に当たる |

**ACD への当て。** (1) **§5.2(b)**: Dedicator は、AUP を名指して、付随の手段で義務を課さないと約束する —— [*"impose by contract, terms of service, acceptable-use policy, access condition, click-through, registration requirement, or any other collateral means an obligation in respect of the Work that this Dedication does not itself impose, and this Dedication imposes none"*](ACD-1.4.txt#L289-L293)。Apertus の形（ライセンスは寛容・別の AUP で補償と back-to-back を課す）は、ACD の下では Dedicator が自分に禁じた形である。(2) **§10.1**: [*"This Dedication imposes no condition, obligation, restriction, or requirement upon You in respect of the Work"*](ACD-1.4.txt#L471-L472)。ACD-1.4 に "indemn" の語は 0 で、受け手に補償を課す文は無い。§2.3 は受諾を要しないので、AUP の「明示の同意の行為」に当たる仕組みも無い。(3) 参加者の Woolley 氏（決める側ではない）は 12-03 に、AUP がライセンスの一部で後から分野を除く形に変えられるなら恒久のライセンスではないと書いた —— ACD §2.2 は、出した写しに後から条件を足すことを Dedicator に許さない。(4) **B15（弱い材料）**: 決める側に近い 2 人が、モデルに付く文書を OSD・OSAID と open source の原則で量っている（ソフトウェアのライセンスの外の文書を同じ原則で見る例）。主題の適格（ACD を AI の素材に当てること）を論じた文ではない。

**逆側。** (1) Fontana 氏自身が、この問題に他の誰の注意も向けられなかったと書く —— 委員会の立場でも多数の見方でもない。(2) 同じ通で、より狭い補償の条項は新しい FOSS ライセンスにも在ると書く —— 補償の条項が在ることは不承認の理由として述べられていない。ACD に補償が無いことは反論を 1 つ持たないだけで、承認の理由にはならない。(3) Maffulli 氏は OSD に反する点は見えないと書いた —— 決める側に近い 2 人の見方は割れている。(4) Apertus は提出ではなく、AUP は審査された文書ではない。

**この節が establish しないこと。** 広い補償の義務を持つ文書が OSD に反すること。ACD が補償の義務を持たないことが承認の理由になること。

**反映**: §5.2(b)・§10.1 の説明の材料（Fontana 氏 2026-12-02「広い補償の義務は open source の原則と緊張し、衝突しうる」・「AUP という名で置くのは妙」—— ACD に無い義務への懸念・有利だが個人の傾き。against / objection-map / SUBMISSION-MATERIALS への運びはドシエ役へ）/ B15（弱い材料・ドシエ役へ）/ errata なし。
