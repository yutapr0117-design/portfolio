---
file: LICENSES/ACD-1.0.review-readings-8.md
audience: OSI license-review / license-discuss participants, licence reviewers, 監査人
last-updated: 2026-12-23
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
| *"This is a total waste of time and energy and I personally invite all submitters NOT to do that unless there are really compelling legal reasons, or proof of widespread adoption, both totally absent here."* / [*"I take the view that this license does not meet the requirements for being added to the list of officially approved licenses, although per se does not seem to violate any OSD rule, at a cursory evaluation."*](rounds/2004-to-2026-license-lists-rule-census-cited-observed-4of6.txt#L213-L213) | Piana 氏 2026-01-16（理事・*"in his personal capacity"*・IDCIYMI-1.0 の審査） | 不利（B10・B2）。Piana 氏は、一読した範囲では OSD 違反は見当たらないとしつつ（*"at a cursory evaluation"*）、一覧に加える要件を満たさないと読んだ（*"I take the view"*・署名は個人の立場）—— OSD の条に当たらなくても一覧の要件を満たさないことがある、と理事が書いた。ただし OSD の評価は一読のもので、OSD に適合すると正式に認められたライセンスを退けた例ではない。足りない物として「強い法的な理由」か「広い採用の証拠」を挙げた —— この助言に答える材料として、ACD は広い採用の証拠を持たず（B2）、既存の手段では埋まらない法的な必要性を B10 で説明する。ただし、この二択は Piana 氏が提出を控えるよう勧めた際のもので、正式な承認要件を列挙したものではない |
| *"the addition of aspirational language in legal text, especially without a clear indication that this is not legal text, is IMHO a source of potentially confusing language"* | Piana 氏 2026-01-16（同じ通） | 有利な向き。ACD-1.4 の前文は見出しで作用の条から分けられ、自分を *"not part of the operative terms"* と言う（TRIAL §6 が前文を外す案を退けた理由と同じ線）—— 「法的な文でないことの明示」を持つ点は有利である。ただし発言の especially は、表示がない場合に混乱の懸念が特に強いという意味で、表示さえあれば前文と本文が矛盾してもよいという根拠にはならない |

**ACD-1.4 への当て。** Piana 氏の 2 通は、against #130（列挙できる試験を全部通っても承認は保証されない）を、理事の個人の文で裏づける —— 一読では OSD 違反が見当たらないと同氏が評した MIT 型の提出に「一覧に加える要件を満たさない」と書いた。足りない物の名指し（強い法的な理由・広い採用）は、ACD の B10 と B2 にそのまま当たる。一方、08-31 の「起草者の意図は外し、働きだけを見る」は、条項の効果を意図の推測から分ける立場の材料になる。これを起草の経緯の免除には広げない。[現行の提出手順](https://opensource.org/licenses/review-process) は、法律家が起草したかを含め、受けた法的レビューの開示を求める。投稿の AI 利用を扱う B14 も、条項の効果とは別に確認する。

**逆側。** (1) 2 通とも Piana 氏が *"my take"* / *"I personally"* / *"in his personal capacity"* と断った個人の文で、委員会や理事会の判断ではない。(2) IDCIYMI は MIT からの小さな改変で、ACD のように既存の承認済みに無い効果を主張する提出ではない —— 「強い法的な理由」を ACD が持つかは B10 の gap が立つかに掛かり、この文はそれを決めない。(3) 「意図を外す」は OpenMDW の終了の条の文脈で、起草の経緯（AI が書いたこと）を量らないとまで述べた文ではない。

**この節が establish しないこと。** ACD が「一覧に加える要件」を満たすこと、または満たさないこと。起草の経緯が審査で問われないこと。

**反映**: B10（Piana 氏 2026-01-16 の「強い法的な理由」—— gap が立つかに掛かる）/ B2（同じ文の「広い採用の証拠」）/ against #130（OSD に当たらなくても一覧に加える要件を満たさない、の理事の文）/ 入口（議題 40 の 1 文に Piana 氏の「働きだけを見る」を足すかは 7f へ） → **7f（2026-11-30）: 足さない** —— 議題 40（5/0/0）は入口の表の行を 1 文に限り、Piana 氏 2026-08-31 の文は register の B10 の側に置くと決めた（PR 4411・PR 4416 で B10 に入っている）。足せば入口の主張を変える判断なので合議に要り、起草の経緯を量らないという推定（上記のとおり原文はそこまで述べていない）を理事の個人の文（*"that at least is my take"*）で入口に立てることになる/ errata なし。

## 1.512 `license-discuss` に出すことの手続きの上の位置を、いまの委員長はどう述べたか ——「承認されそうかの最初の感触を得る場として使う人もいる。そのためならそれでよい」（Smith 氏 2026-01-05）、「議論はされるが、承認の手続きには乗らない」（Smith 氏 2026-03-13）、steward でない提出者には steward の了解を（2026-01-05・2026-08-27）（B14・against #13・§1.505 の材料・2026-11-29）

**方法**: §1.510・§1.511 と同じ 2026 年の未引用の 223 文のうち、Smith 氏（45 文）の分を全部読み、手続きについての 3 通の前後を写しで開いた。3 通ともドシエの md に逐語で無い（§1.508 は同じ人の 2026-03-17 の通 —— 議論か提出か —— を持つ）。

| 発言 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| *"if you want this approved to add to the OSI list, the proper e-mail list is license-approval, not license-discuss. Some people use license-discuss as a place to get an initial sense of whether a license might get approved, so if you're doing that here, then it's OK."* / *"Indicate that you've contacted the license steward (since you are not the steward) and indicate whether they approve or disapprove of submission of this license for approval"* | McCoy Smith 氏 2026-01-05（当時は理事・のちの委員長 —— 議事録では 2026-01-16 の委員会の報告は Berkus 氏で、Smith 氏の報告は 2026-02-20 から・`license-discuss`「Adding the curl license」） | 有利（手続き）。ACD-1.0 を `license-discuss` へ出したのは、この「最初の感触を得る」使い方で、Smith 氏が「それでよい」と書いた型に当たる。後半で第三者の提出者に求めたのは、steward に連絡した事実と、その賛否の明示である。反対の場合も報告対象に含めており、連絡と賛成の取得は別である。承認の窓口は別のリストだとも書いた（`license-approval` は `license-review` を指す言い違いと読める） |
| *"You've submitted to the license-discuss list, which is where licenses are discussed, but does not result in the license being put through the approval process."* | Smith 氏 2026-03-13（委員長・AI-MIT への返事・`license-discuss`） | 不利の側の確認（against #13）。この返信で確認できるのは、`license-discuss` への投稿だけでは承認手続きが始まらないこと。ACD 自身の正式な提出・受付状況は、AI-MIT 宛ての返信ではなく ACD の送信控えと受付記録で確かめる |
| *"And I'd also like it if that submission be made by someone who has confirmed with PSF that that's what they want (which was done with the submissions of Python-2.0.1 and CNRI-Python-GPL-Compatible."* | Smith 氏 2026-08-27（委員長・`license-review`「Python licenses」） | §1.505 に当たる。Python の案件で Smith 氏は、PSF が提出を望んでいるか確認した人による提出が望ましいと述べた。すべての第三者提出に一律の同意要件を設けた発言ではない —— ACD はオーナーが Steward（1.4 §16.5）で、提出もオーナーが自分でする（ゲート 0）ので、この確認は要らない側に居る |

**ACD への当て。** 3 通は、ACD がいま居る手続きの位置を、いまの委員長の文で決める: (1) `license-discuss` への 1.0 の投稿は、承認の見込みの感触を得る正当な使い方である。(2) それは承認の手続きではない。(3) 本申請（`license-review`）を出すのは Steward 自身で、了解の確認の段は要らない。§1.505 の Fontana 氏 2020 の「通常の提出者は steward」と、§1.508 の同じ委員長の「議論か提出か」と合わせると、手続きの道筋は決める側の文で一本につながる。

**逆側。** (1) 1 通目の「それでよい」は、感触を得る場として使うことを許すだけで、感触の結果（ACD の投稿にアーカイブ上の返信が無いこと・少なくとも 3 通は moderation で拒否されたこと）が何を意味するかは述べていない。(2) 2 通目は AI-MIT が両リストへ同時に送ったことへの整理で、ACD の投稿についての文ではない。(3) 「license-approval」は委員長の言い違いと読んだが、それは我々の読みである。(4) Steward 自身の提出であっても、B14（moderator の通知）の下で、送る文はオーナーが自分の言葉で書く —— 手続きの資格は、送る文の作り方の条件を解かない。

**この節が establish しないこと。** `license-discuss` の沈黙が承認の見込みを示すこと。本申請が受け付けられること。

**反映**: B14（委員長 2026-01-05 —— discuss は感触を得る正当な場・Steward 自身の提出は了解の確認が要らない）/ against #13（委員長 2026-03-13 —— discuss は承認の手続きを始めない）/ errata なし。

## 1.513 「OSI は、少なくとも黙示に特許の許諾を与えないライセンスを長く退けてきた」と、許諾者を「最初の作者」と定めることの欠陥 —— 2026-05-22 に否決された OSCL への元委員長の所見（Chestek 氏 2026-02-20）（B10・§8・§1.4・B1 の材料・2026-11-29）

**方法**: §1.510〜§1.512 と同じ 2026 年の未引用の文のうち、Chestek 氏の OpenMDW 以外の分から、ACD の条の作りに当たる 1 通の前後を写しで開いた。Open Source Copyleft License（OSCL）1.0 は 2026-05-22 の理事会で否決された（`board-decisions.md` の否決の表）。この通は Kevin Fleming 氏の通を `>` で引いた後に本人の文が続く形で、下の文は引用の外の本人の文であることを写しで確かめた。ドシエの md に逐語で無い（READ-THREADS-2010 に件名の読了の行だけが在る）。

| 発言 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| *"The clear answer to the second bullet is that no lawyer was involved in the drafting of this license. This was evident from the first two lines."* | Pamela Chestek 氏 2026-02-20（委員・元委員長・OSCL の審査・`license-review`。「second bullet」は審査の手順の「法的レビューを述べよ・法律家が起草したか」の項） | 不利（B1）。Chestek 氏は OSCL の冒頭 2 行から法律家が起草に関与しなかったと判断した。起草後に法律家がレビューしたかまで、この引用は述べていない |
| *"The licensing party for the patent rights is the Author, the "original creator of the Software." The original creator may not be the one granting the license."* / *"The original creator may have assigned their copyright and patent rights to someone else who is granting the license. If so, the assignee is not granting the patent rights since it is the Author (who now doesn't have any) who grants the rights to them."* | Chestek 氏 2026-02-20（同じ通） | 有利（§1.4）。許諾者を「最初の作者」と固定すると、権利を譲り受けた人が許諾しても特許の許諾が立たない、という欠陥の型。ACD-1.4 の §1.4 は Dedicator を *"each person or entity applying this Dedication to the Work, to the extent that person or entity holds or may hold Covered Rights, Moral Rights, or patent claims in it"* と定め、許諾者を最初の作者に固定しない —— この欠陥の型には当たらない。特許については §8.5 が現在または将来に献呈者が所有・支配する請求項に限る。譲受人が ACD を適用できることと、個別の請求項を実際に許諾できることは別に確かめる |
| *"The OSI has long disapproved licensees that don't, at least implicitly, grant a patent license and this one in some situations may not."* | Chestek 氏 2026-02-20（同じ通） | 有利（B10・§8）。元委員長は、少なくとも黙示の特許許諾を欠くライセンスへの従来の否定的な評価を述べた。OSCL 自体への指摘は「状況によっては」許諾が成立しない可能性であり、あらゆる場合の欠落や最終的な不承認を述べたものではない —— CC0 の 4(a) の特許の否認が審査で重く見られた理由と同じ線で、ACD の §8 の明示の特許の許諾が答える側に在る |

**ACD-1.4 への当て。** 3 文は ACD の作りの 2 つ（§1.4 の Dedicator の定義・§8 の明示の特許の許諾）を、否決された提出の欠陥の側から支え、同時に B1 の重さ（本文の冒頭から法律家の起草関与を疑われうる）を足す。ACD の本文の最初の数行（題名・前文）が審査者にどう読まれるかは、この文からは分からない。

**逆側。** (1) この通は 1 人の委員による過去の審査の要約である。ただし、OSD の本文に特許の語がないことから、特許の扱いを審査基準の外とは読めない。OSI の公表した [Common reasons for rejection](https://opensource.org/licenses/common-reasons-for-rejection-of-licenses) の第 1 項は、特許を許諾しないという明示を OSD 6・7・8 の問題とし、特許に触れない文は許諾の表現から黙示の許諾を読める場合に認められうる、と区別する（2026-12-01 確認）。全てのライセンスに明示の特許条項を要求する文ではないが、個人の見解だけでもない。ACD の §8 はこの適合上の問いにも答える条であり、その射程の十分性と gap は別に評価する。(2) OSCL の否決の理由は理事会の表に書かれておらず、この通の指摘のどれが効いたかは分からない。(3) 「最初の 2 行で分かった」は OSCL の本文についてで、ACD について述べた文ではない —— だが B1 の「起草への法律家の関与を本文から問われる」という型の材料ではある。

**この節が establish しないこと。** 明示の特許条項が全てのライセンスに必須であること。§8 の存在だけで ACD の特許許諾の射程や OSD 適合が十分であること。ACD の本文から法律家の目の無さが読まれること、または読まれないこと。

**反映**: B10（Chestek 氏 2026-02-20「黙示にでも特許の許諾を与えないライセンスは長く退けられてきた」—— §8 が答える側・公表された特許除外と沈黙の区別、明示の条項が一律必須という意味ではない、の限りつき）/ B1（同じ通「法律家の目の無さは最初の 2 行で分かった」）/ errata なし。

## 1.514 決める側は FAQ と解説を、本文を直さない明確化の受け皿として勧めた —— Phipps 氏 2015・Kuhn 氏 2022・Berkus 氏 2025（議題 47 の材料・against #124 の逆側・B13・2026-11-30）

**方法**: 決める側の通の本人の文（`acd-compact/6c-mining/dec.json`・2015 年以降）から、FAQ・commentary・examples・explanatory などの語と licen の語を同じ文に持ち、ドシエに 8 語の連なりで逐語の無い文を出した（119 文）。主題が FAQ・解説の文書そのものの文を読んだ。1 文（2020-03-30 の *"annotated to the license"*）は McCoy Smith 氏の通の中に `>` の印なしで引かれた Cem Karan 氏の文で、外した。議題 47（ChatGPT の英語の事例 31 冊を入れるか）の票で cb が「事例集の量を論じた決める側の文は見ていない」と書いた限りを埋めるために当てた。

| 発言 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| *"You may want to add an FAQ to your licenses that clarifies potential confusions. In another context I found that using an FAQ to capture clarifications that did not merit changes to the license text was very helpful to developers learning about the impact of the license."* | Simon Phipps 氏 2015-10-12（ケベックのライセンスの審査・`license-review`・理事 —— 同氏の署名は 2015-04 に *"OSI President"*、2015-12 に *"Director, The Open Source Initiative"* で、10 月はそのどちらか。この通の署名は名だけ） | 有利な向き。本文を変えるに値しない明確化の受け皿として FAQ を勧めた |
| *"If the license submitter doesn't provide that FAQ, OSI should really write it as part of the approval document."* | Bradley M. Kuhn 氏 2022-12-23（Open Logistics License v1.2 の審査・`license-review`・同じ月の通で本人が *"I ask OSI's Board to REJECT acceptance"* と理事会の外から求める形で書く —— 理事でなかったことの証明ではない） | 両側。直前の文が FAQ の中身を決めている —— *"whether the license is in service to a broader FOSS community beyond the organization submitting it"*（同じ通）。明確化の FAQ ではなく、提出組織の外で誰に役立つのかという問い（B2）に答える FAQ である。想定する受益者の説明と、第三者が実際に採用したことの証拠は区別する |
| *"I do think it would be useful to have a commentary on the license in the OSI's catalog if it's approved, though, explaining exactly what this license is intended for."* | Josh Berkus 氏 2025-02-07（Luther-LAW の審査・`license-review`・本人が *"By my personal vote"* と書く・委員長の在任の表では 2025-03 から） | 有利な向き。承認の後に、用途を説明する解説をカタログに置くことを勧めた |

**ACD への当て。** (1) **against #124 の逆側**: #124 は Chestek 氏 2026-09-01 の「本文の外の説明で本文の曖昧さは直らない」を記録する。Phipps 氏の文はこれと食い違わない —— Chestek 氏が退けたのは**本文の欠陥を FAQ で直すこと**、Phipps 氏が勧めたのは**本文を変えるに値しない明確化を FAQ に置くこと**。ACD の `FAQ.md` の冒頭にある「非規範。齟齬があれば本文が勝つ」という表示は優先関係を示すが、個々の答えが後者に収まる証拠にはならない。答えが述べる許可・条件・限定を提出対象の条文に照合し、本文だけでは決まらない権利や義務を FAQ で補っていないかを確かめる必要がある。本文に実質的な曖昧さが残るなら、非規範の表示があっても本文側の問題として扱う（[新規ライセンス基準 3](https://opensource.org/licenses/review-process)）。(2) **議題 47 と B13**: 3 人とも勧めたのは 1 つの FAQ か 1 つの解説で、事例の量ではない。問いを `FAQ.md` か逐条へ移して受け皿を 1 つに保つ乙と合い、31 冊を別に足す甲を支える文は無い。(3) **B2**: Kuhn 氏の FAQ は「提出者の組織を越えて広い共同体に仕えるか」に答える FAQ である。`FAQ.md`（使う人向け・日本語）にこの問いの項は無く、答えは against #4 と入口（`REVIEWERS.md`）の 2 行が持つ —— 使っているのは作者の 1 リポジトリだけ、という答えで、Kuhn 氏の問いには不利に答えることになる。

**逆側。** (1) 3 つとも提出者への勧めで、FAQ や解説の有無が承認・不承認に効いた記録は採掘で見ていない。(2) Phipps 氏の役は前後の署名から理事と読む（10 月の通そのものは名だけの署名）。Kuhn 氏は 2022-12 に理事ではない（2022-12-16 の議事録 https://opensource.org/meeting-minutes/2022-12-16 の理事の一覧と欠席の欄に名は無い・2026-12-03 に採掘が確かめた）（census が拾った名をそのまま決める側とは書かない）。Berkus 氏はこの通の時点で委員長ではない。(3) FAQ を足しても本文の欠陥は閉じない（#124）—— この節は、FAQ を増やすことが承認の確率を上げると読む材料にはならない。(4) 事例集（worked examples）そのものの量を論じた決める側の文は、この当てでも出なかった。

**この節が establish しないこと。** OSI が提出者に FAQ を求めること。ACD の `FAQ.md` が審査で読まれること。非規範と表示した FAQ の全項目が、本文の変更を要しない明確化に収まること。

**反映**: against #124（逆側に Phipps 氏 2015-10-12 —— 本文を変えるに値しない明確化の受け皿としての FAQ・本文の欠陥を直すこととは別、の限りつき —— ドシエ役へ）/ B13（3 人の勧めは 1 つの受け皿で量ではない —— 議題 47 の乙の材料）/ B2（Kuhn 氏 2022-12-23「提出者が FAQ を出さないなら OSI が承認の文書の一部として書くべき」—— 広い共同体に仕えるかの問い）/ errata なし。

## 1.515 新しい提案に理事が最初に当てた物差し ——「派生物が何かは起草者が決められない。決められるのは copyleft の射程」「名前の制限はライセンスに属するか。商標の許諾を含まないとは言える。残りは商標法から従う」「提出の前に FOSS ライセンスの専門家の法的レビューを。我々は法的に健全に使える状態のライセンスだけを受け入れる」（Piana 氏 2026-11-30・個人の資格と明記）（B1・§5.1・§11.1・2026-12-01）

**方法**: 統合の 2026-12-01 03:33 UTC の取得で `license-discuss` の 11 月に新着 4 通が入り、census（`census_decision_statements.py threads`）が未読 1 本（2026-11-28 "[DISCUSS] FL-Copyleft License v1.0 - lightweight copyleft proposal"）を出した。提案（163.com の個人・11-28）、Piana 氏の返信（11-30）、Landley 氏の返信（11-30・決める側ではない）の 3 通を全文で読んだ。Piana 氏の通は `rounds/2026-11-license-discuss-fl-copyleft-piana-personal-capacity-observed.txt` に無改変で置いた。提案者の本文は添付（scrubbed）で、リストには説明だけが載った。

| 発言 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| [*"You cannot decide what a derivative is, you can control if the copyleft scope of the license extends to all or some of them."*](rounds/2026-11-license-discuss-fl-copyleft-piana-personal-capacity-observed.txt#L35-L35) | Carlo Piana 氏 2026-11-30（理事・`license-discuss`・末尾に *"in his personal capacity"* と明記・提案の説明だけに当て、本文は見ていないと断る） | ACD には当たらない向き。ACD は copyleft の射程を持たず、§4.2 は derivative works を**許す**だけで、何が派生物かを定めない |
| [*"Does this belong in a license? You can surely say that the license does not encompass any express or implicit license over trademarks and the very name of the license. The rest follows from TM laws."*](rounds/2026-11-license-discuss-fl-copyleft-piana-personal-capacity-observed.txt#L56-L56) | 同上 | 有利な向き。ACD-1.4 §5.1 は約束の除外に *"under trademark rights or rights in a name (Section 11.1)"* を置き、§11.1 は商標と名前の権利を献呈の外に置く —— Piana 氏が「言える」とした形。FL-Copyleft の「書面の同意なしに元の名前を使えない」という**条件**の形は取っていない |
| [*"Maybe some legal review from a FOSS licensing expert would be beneficial at some point, before submission. We only accept licenses that are ready to be used in a legally sound way."*](rounds/2026-11-license-discuss-fl-copyleft-piana-personal-capacity-observed.txt#L91-L91) | 同上 | 不利な向き（B1）。提案者の *"No formal legal counsel review has been performed yet."* への応答。Piana 氏は個人の立場と署名した通で（*"in his personal capacity"*）、提出前の専門家の法的レビューを「要件」とは書かず *"Maybe … beneficial"* と勧めた。そのうえで受け入れる側の「we」で *"We only accept licenses that are ready to be used in a legally sound way"* と書いた —— 物差しは法律家の有無でなく本文の状態である。B1 の懸念を示すが、新しい正式な受付条件をこの個人の通だけで認定はできない |

**ACD への当て。** (1) **B1**: 2026 年の決める側の文で、法的レビューを提出の前に勧めた最も新しいものになる（それより前の勧めには、同じ Piana 氏の 2026-03-18 の文などが在る —— `review-readings-7.md` §1.494。B1 の Smith 氏 2026-03-17 の文は、法的レビューと法律家の関与の有無を書くよう求めたもので、勧めではない）。形は勧め（*"Maybe"*）で、B1 が既に持つ Chestek 氏 2024-12-18 *"we do not require review by a lawyer, only recommend it"*（`REVIEWERS-RECORD.md`）と同じ線にある。この通が加えるのは、提出前の本文への期待の言い方 —— *"ready to be used in a legally sound way"* —— で、法律家の有無ではなく本文の状態を物差しにしている。ACD はこの物差しに、errata の全数と `ACD-1.0.against.md` の不利な事実で答えるほかなく、法律家の目が無いこと（B1）はそのまま残る。(2) **§5.1・§11.1**: 名前の制限を条件に置いた提案に対し、Piana 氏が個人の資格で、それはライセンスに属するのかと問い、商標と名前は「許諾に含まない」と言うことはできる（*"You can surely say"*）と書いた。ACD-1.4 の形はこれと同じで、§11.1 が商標と名前を献呈の外に置き、§5.1 の約束の除外がそれを受ける。1.5 草案でもこの形は動いていない（CHANGES に §5.1・§11.1 の項は無い）。(3) **派生物の範囲**: ACD は copyleft を持たないので当たらない。ただし「起草者が派生物を定義できない」という物差しは、§1.3 の Work の定義（*"any collection or compilation of these"*）を審査者が読むときにも効きうる —— ACD は Work の**範囲**を定義しているのであって、法の上の派生物を定義してはいない、と答える材料になる。

**逆側。** (1) Piana 氏は末尾に *"in his personal capacity"* と書き、理事会の声ではない。提案の本文も見ていない。(2) 「法的レビュー」の文は提案者の自認（レビュー未実施）への応答で、一般の要件を述べたものではない。*"We only accept"* の主語は OSI だが、そのすぐ前の文は *"Maybe"* で始まる。(3) 商標の文は「ライセンスに属するか？」という問いの形で、FL-Copyleft の条件の形を退けたと確定して読むことはできない。(4) この通は 2026-11-30 の 1 通で、他の決める側（Chestek 氏・Smith 氏・Fontana 氏）はこのスレッドに書いていない（11-30 16:43 の Landley 氏の返信まで）。

**この節が establish しないこと。** OSI が提出の前の法的レビューを要件にしていること。ACD の §5.1・§11.1 の形が審査で有利に働くこと。

**反映**: B1（Piana 氏 2026-11-30「提出の前に FOSS ライセンスの専門家の法的レビューを」「法的に健全に使える状態のライセンスだけを受け入れる」—— 個人の資格・勧めの形・受け入れの条件は本文の状態 —— ドシエ役へ）/ §5.1・§11.1（名前の制限はライセンスに属するのかと問い、許諾に含まないと言うことはできる、と Piana 氏が個人の資格で書いた —— 本文役へ・1.5 で動かす理由は無い）/ errata なし。

## 1.516 短い提出に対する 2007 年の 2 つの返答 ——「テストに合わせて書くな・ライセンスは利用者を得るために書く」（Nelson 氏）と「単純すぎて無価値になりうる・作品に含まれる他の知財は」（Rosen 氏）（B2・B3・B10・2026-12-02）

**方法**: 機械層の census の件名の MIME 復号の直し（PR 5141 を含む束）で、"Æsthetic Permissive License - For Approval"（`license-review` 2007-12）の会話の始まりが 12-28 から 12-19 に動き、候補の上で未読に戻る。この会話は 2026-11-12 に読了し、`against.md` #249・#10・#6 へ運んでいた（`READ-THREADS-LOG-2026-11-15.md`）。読み直すと、その時に運ばなかった 2 通が在った。どちらも rounds/ に無改変で置いた。提出は 5 行未満の寛容型で、提出者は *"Is under five non-blank lines of text"* を新しいライセンスの理由に挙げていた。

| 発言 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| [*"Do not "teach to the test".  Write the license that accomplishes the"*](rounds/2007-12-license-review-aesthetic-permissive-nelson-teach-to-the-test-observed.txt#L30-L30) *"goal you have in mind."* … *"You write a license to"* *"get users.  Worry about THAT and OSD compliance later."*（直前に *"Looking at other licenses and copying them is a REALLY BAD practice."*） | Russ Nelson 氏 2007-12-20（`license-review`・提出者が「承認済みの短い 5 本に合わせた版に替えると承認の見込みが上がるか」と尋ねたことへの返答・2007-12 は**委員長**（`_lib_dossier.CHAIR_TERMS` の在任 2003-05〜2010-12）で理事でもある —— 2008-03-12 の理事会の議事録（https://opensource.org/meeting-minutes/minutes20080312・2007-06-06 の後に公開された最初の会議）に Director として出席。2008-05 の通を `review-precedents.md` も委員長として引く。2026-12-03 に採掘が議事録で確かめた） | 両側。承認されそうな形に合わせて書くより、目的を果たす本文を書けという勧めは、ACD が既存の文を写さず効果から起草したことと同じ向き。同時に「ライセンスは利用者を得るために書く」は、独立した採用例を示せず、確認できた適用先が作者の 1 リポジトリにとどまるという ACD の弱点（B2・against #4）に向く |
| [*"What about all the other IP rights that might be embodied in a work?"*](rounds/2007-12-license-review-aesthetic-permissive-rosen-too-simple-observed.txt#L27-L27) / [*"A license can be so simple as to be worthless."*](rounds/2007-12-license-review-aesthetic-permissive-rosen-too-simple-observed.txt#L29-L29) | Lawrence Rosen 氏 2007-12-28（`license-review`・同じ提出へ・**理事でも顧問でもない**: いちばん近い公開の議事録 2008-03-12（https://opensource.org/meeting-minutes/minutes20080312）の理事・顧問・observer・欠席の欄に名は無い（General Counsel は Mark Radcliffe 氏）。委員会の役はこの議事録では分からない。2026-12-03 に採掘が確かめた） | 有利な向き（B3・B10）。短さそのものは価値ではなく、無保証の文の主語・「instrument」の語・保存の場所・著作権以外の知財を問うた。ACD-1.4 の長さの多くは、この問いに答える条（§7 のデータベース権・§8 の特許・§12 の人格権・§13 / §14 の主語と範囲）にある |

**ACD への当て。** (1) **B3（長さ）**: B3 は「長い」を不利として持つ。Rosen 氏の文は逆側の材料で、短い本文が何を答えないかを並べる —— ただし ACD が長すぎないことを示すものではなく、条ごとの必要は別に示す（`against.md` #6 に 2026-11-12 に運んだ「曖昧でないライセンスは決めた行数には収まらない」の文と同じ会話）。(2) **B10（gap）**: 「他の知財は」は、著作権だけを扱う短い献呈と ACD の差（特許・データベース権・人格権）を、審査する側が自分で問うた記録である。(3) **B2（採用）**: Nelson 氏の「利用者を得るために書く・OSD の適合は後」は、採用の見込みを先に問う向きで、ACD に不利に働く。2007 年の 1 人の文で、いまの公表基準（`review-rules.md` の 8 基準）は採用を承認の要件にしていない。

**逆側。** (1) どちらも 2007 年の個人の文で、委員会や理事会の決定ではない。Æsthetic は承認されていない（取り下げか止まったかはこの 2 通では分からない）。(2) Rosen 氏の問いは 5 行未満の本文へのもので、ACD の長さを支持した文ではない。(3) Nelson 氏の「OSD の適合は後」は提出者への励ましで、審査の基準を述べたものではない。

**この節が establish しないこと。** 長いライセンスが審査で有利なこと。採用が承認の要件であること。

**反映**: B3（Rosen 氏 2007-12-28「単純すぎて無価値になりうる」・短さを価値としない逆側の材料・ドシエ役へ）/ B10（同「作品に含まれる他の知財は」—— 著作権だけの短い献呈との差を審査する側が問うた記録・ドシエ役へ）/ B2（Nelson 氏 2007-12-20「ライセンスは利用者を得るために書く」・不利・against #4 の補い・ドシエ役へ）/ errata なし。

## 1.517 AI モデルの利用方針（AUP）に置かれた広い補償の義務 ——「open source の原則と緊張し、衝突しうる」「AUP という名で置くのは妙」（Fontana 氏）と「OSD に反する点は見えない」（Maffulli 氏）（§5.2(b)・§10.1・B15・2026-12-03）

**方法**: `license-discuss` の 2026-12 の写し（2026-12-03 01:40 UTC の取得・統合の PR 6840）で、"Comments on Apertus LLM Acceptable Use Policy"（2026-12-02〜03・4 通）を全文で読んだ。ACD の語は 0。起こしの Maffulli 氏の 1 通と Fontana 氏の 2 通を rounds/ に無改変で置いた。4 通目は参加者の Woolley 氏（決める側ではない）で、要旨だけを下に書く。会話は取得の時点で 4 通で、その後の通は読んでいない。Apertus は提出ではない —— モデルのライセンスは Apache-2.0 で、AUP はそれに付く別の文書である。AUP は受け手に ETH Zurich・EPFL への補償（*"indemnify, defend, and hold harmless"*）を課し、再配布の相手にも明示の同意で同じ AUP を受けさせる義務（back-to-back）を課す（起こしの通に AUP の全文が在る）。

| 発言 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| [*"Apertus is one of the few that I'd say respects the OSAID v1.0."*](rounds/2026-12-license-discuss-apertus-aup-maffulli-question-observed.txt#L16-L17) / [*"I don't see issues that would make it incompatible with the OSD."*](rounds/2026-12-license-discuss-apertus-aup-maffulli-question-observed.txt#L23-L24) / [*"Does this policy contain anything contrarian to the open source principles?"*](rounds/2026-12-license-discuss-apertus-aup-maffulli-question-observed.txt#L26-L26) | Stefano Maffulli 氏 2026-12-02（2024-09 の記録では OSI の事務局長。この通は個人のアドレスから送られた。2025-06〜2026-09 の公開議事録 13 回（`rounds/2026-09-13-osi-board-meeting-minutes-2025-06-to-2026-06.txt` と `rounds/2026-11-15-osi-board-minutes-2026-09-24-snapshot.txt`）の理事の一覧と欠席の欄に名は無く、2025-07-18 と 2025-09-18 の回には Guests として出ている。OSI の 2026-12-02 の記事は事務局長を Duane O'Brien 氏とする（§1.522）。2026-12 の委員会の役は議事録では分からない） | 問いの起こし。本人は OSD に反する点は見えないと書く |
| [*"I have generally been inclined to assume that generally worded indemnification obligations as broad as this one"*](rounds/2026-12-license-discuss-apertus-aup-fontana-indemnification-observed.txt#L53-L54) … [*"are in tension with and maybe in conflict open source principles, but I've never been able to get anyone else to pay attention to the problem."*](rounds/2026-12-license-discuss-apertus-aup-fontana-indemnification-observed.txt#L56-L58) / [*"Narrower, if oddly worded, indemnification clauses exist in some more modern FOSS licenses."*](rounds/2026-12-license-discuss-apertus-aup-fontana-indemnification-observed.txt#L58-L59) | Richard Fontana 氏 2026-12-02（2026-08 の記録では委員。2025-06〜2026-09 の公開議事録 13 回の理事の一覧と欠席の欄に名は無い。2026-12 の委員会の役は議事録では分からない） | ACD に有利な比べる材料（受け手に補償を課す義務は ACD に無い）。ただし本人の言うとおり個人の傾き |
| [*"I would add that putting that language in some appendix labeled an "Acceptable Use Policy" seems odd."*](rounds/2026-12-license-discuss-apertus-aup-fontana-indemnification-observed.txt#L75-L76) / [*"It has nothing to do with "acceptable uses""*](rounds/2026-12-license-discuss-apertus-aup-fontana-indemnification-observed.txt#L76-L77) | 同じ人・同じ日の約 3 分後 | Fontana 氏の疑問は、補償条項を「許容される用途」と題した付録に置く点にある。ACD-1.4 の §5.2(b) で確認するのは表題ではなく、献呈者が Work について付随手段で新たな義務を課すかである —— 同項は *acceptable-use policy* を付随の手段として名指して挙げ、献呈者がそれで義務を課すことを禁じるので、Fontana 氏の場面の補償の義務は、ACD では献呈者が課せない。同項には商標・名称の権利と、写し・サービスへの合意済みの支払について例外がある |

**ACD への当て。** (1) **§5.2(b)**: Dedicator は、AUP を名指して、付随の手段で義務を課さないと約束する —— [*"impose by contract, terms of service, acceptable-use policy, access condition, click-through, registration requirement, or any other collateral means an obligation in respect of the Work that this Dedication does not itself impose, and this Dedication imposes none"*](ACD-1.4.txt#L289-L293)。Apertus の形（ライセンスは寛容・別の AUP で補償と back-to-back を課す）は、ACD の下では Dedicator が自分に禁じた形である。(2) **§10.1**: [*"This Dedication imposes no condition, obligation, restriction, or requirement upon You in respect of the Work"*](ACD-1.4.txt#L471-L472)。ACD-1.4 に "indemn" の語は 0 で、受け手に補償を課す文は無い。§2.3 は受諾を要しないので、AUP の「明示の同意の行為」に当たる仕組みも無い。(3) 参加者の Woolley 氏（決める側ではない）は 12-03 に、AUP がライセンスの一部で後から分野を除く形に変えられるなら恒久のライセンスではないと書いた —— ACD §2.2 は、出した写しに後から条件を足すことを Dedicator に許さない。(4) **B15（弱い材料）**: 決める側に近い 2 人が、モデルに付く文書を OSD・OSAID と open source の原則で量っている（ソフトウェアのライセンスの外の文書を同じ原則で見る例）。主題の適格（ACD を AI の素材に当てること）を論じた文ではない。

**逆側。** (1) Fontana 氏自身が、この問題に他の誰の注意も向けられなかったと書く —— 委員会の立場でも多数の見方でもない。(2) 同じ通の、上の表で「…」と省いた括弧の中で、「明示の同意の行為」の部分を除けば、この文言に似たものが古いコミュニティのプロジェクトのライセンスの一部に在ると書き（*"there are analogues to this language in some old community project licenses"*）、より狭い補償の条項は新しい FOSS ライセンスの一部にも在ると書く —— 補償の条項が在ることは不承認の理由として述べられていない。ACD に補償が無いことは反論を 1 つ持たないだけで、承認の理由にはならない。(3) Maffulli 氏は OSD に反する点は見えないと書いた —— 決める側に近い 2 人の見方は割れている。(4) Apertus は提出ではなく、AUP は審査された文書ではない。

**この節が establish しないこと。** 広い補償の義務を持つ文書が OSD に反すること。ACD が補償の義務を持たないことが承認の理由になること。

**反映**: §5.2(b)・§10.1 の説明の材料（Fontana 氏 2026-12-02「広い補償の義務は open source の原則と緊張し、衝突しうる」・「AUP という名で置くのは妙」—— ACD に無い義務への懸念・有利だが個人の傾き。against / objection-map / SUBMISSION-MATERIALS への運びはドシエ役へ）/ B15（弱い材料・ドシエ役へ）/ errata なし。

## 1.518 委員長が新しい版の提出に求めたもの ——「前に承認された版との違いと、なぜ変えたか」（Smith 氏 2026-05）・古い版は superseded に・click-wrap の形（Berkus 氏 2026-03）（B13・SUBMISSION-MATERIALS の英文の理由・2026-12-03）

**方法**: 機械層の census の直し（PR 5328・引用した行と発言者を取り違えない）で候補に戻る会話のうち、"Python-2.0.1 and CNRI-Python-GPL-Compatible"（`license-discuss` 2026-03・8 通）と "Submission: Python-2.0.1"（`license-review` 2026-03〜05・4 通）を全文で読み、決める側の 4 通を rounds/ に無改変で置いた。役は `_lib_dossier.CHAIR_TERMS` の在任の表で確かめた（Smith 氏は 2026-01 から委員長）。

| 発言 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| [*"OSI doesn't approve separate parts of licenses, unless they are themselves stand-alone licenses being used in that way"*](rounds/2026-05-license-review-python-201-smith-explain-differences-observed.txt#L37-L38) / [*"have a clear understanding of are the differences between older licenses that have been approved and what the current license for which approval is requested"*](rounds/2026-05-license-review-python-201-smith-explain-differences-observed.txt#L38-L41) / [*"the diff file isn't helping much as it doesn't really highlight differences, it just shows whole blocks that might or might not be identical being swapped out"*](rounds/2026-05-license-review-python-201-smith-explain-differences-observed.txt#L41-L44) / [*"how they differ from the license or licenses that have been approved in the past, and why those changes were made"*](rounds/2026-05-license-review-python-201-smith-explain-differences-observed.txt#L48-L50) | McCoy Smith 氏 2026-05-14（委員長・`license-review`） | **ACD の資料に応用できる点。** Smith 氏が求めたのは、承認済みの Python ライセンスと今回の提出との差、その変更理由である。ACD-1.0 は承認済みの比較元ではないが、1.4 で何をなぜ変えたかを英語で説明すれば、単なるブロック差分より経緯を追いやすい |
| [*"2.0 will likely be tagged (if 2.0.1 is approved) as superseded"*](rounds/2026-03-license-discuss-python-201-berkus-chestek-smith-observed.txt#L156-L157) / [*"someone needs to submit it through the license approval process"*](rounds/2026-03-license-discuss-python-201-berkus-chestek-smith-observed.txt#L147-L148) | 同じ人 2026-03-17（委員長・`license-discuss`） | 新しい版の承認は正式な提出による。Smith 氏は、提出するなら同時に 2.0 を *"Voluntarily Retired"* にすることを勧め、そうしない場合は、2.0.1 が承認されれば 2.0 に superseded と表示される可能性が高いと述べた。この発言で旧版の表示変更が実施されたことや、旧版の許諾が終了することは確認できない |
| [*"The OSI generally only reacts to requests for license approval, it doesn't generally approve licenses without them being submitted."*](rounds/2026-03-license-discuss-python-201-berkus-chestek-smith-observed.txt#L43-L45) | Pamela Chestek 氏 2026-03-16（在任の表の任期を 2025-03 に終えた後の通・事務所の署名） | 手続きの事実 |
| [*"CNRI-Python-GPL-Compatible is written as a click-wrap agreement rather than a license. I don't know if this makes it non-approvable."*](rounds/2026-03-license-discuss-python-201-berkus-chestek-smith-observed.txt#L27-L28) | Josh Berkus 氏 2026-03-08（License Committee の座長の任期を 2026-02 に終えた後の通で、この時は理事（2026-03-20 の議事録が理事の任期の終わりを記す）・個人のアドレス） | 受諾の手順を持つ形への疑問。ACD §2.3 は受諾を要しないので当たらない |

**ACD への当て。** (1) **英文の理由（B13）**: `SUBMISSION-MATERIALS.md` は、変更の一覧の理由の句を 2026-11-16 に外し、英語で読める理由が日本語の CHANGELIST だけになったと認め、投稿の日に英文の理由の 1 枚を作ると書く。今の委員長が別の提出に、版の違いと「なぜ変えたか」を求め、添付の diff はブロックの入れ替えを示すだけで、あまり助けになっていないと書いた —— その 1 枚は Python の指摘に学んだ準備資料で、委員長が ACD 宛てに要求したものではない。(2) **1 本の文書であること**: ACD の §3・§4・§5 は 1 つの文書の中の並んだ部分で、別々に承認を求める部分ではない。Smith 氏の「部分は承認しない」は当たらない。(3) **click-wrap**: 1.4 の §2.3 は、ACD の効力発生や許可の保有のために受領者がクリックや署名で受諾することを求めない。これは受領者の手続の話で、1.4 の §12.2 で献呈者自身が与える同意とは主体も対象も異なる。

**逆側。** (1) Python は既存のライセンスの新しい版で、ACD は新しいライセンスである。superseded の扱いは、承認された古い版が在るときの話で、ACD の 1.0〜1.3 は承認されていない。(2) Smith 氏の求めは、混み入った Python のライセンスの束への文で、どの提出にも課す規則として書かれていない。(3) 英文の理由を作っても、理由が審査者を納得させるかは別である。

**この節が establish しないこと。** 理由の 1 枚が無いと不承認になること。ACD の版の積み重ねが審査で不利なこと。

**反映**: SUBMISSION-MATERIALS の「変更ごとの英文の理由」の行（今の委員長の 2026-05-14 の求めを根拠に足す・ドシエ役へ）/ REVISION-PROTOCOL・READY-TO-SUBMIT（1.0 → 1.4 の違いと理由を英語で 1 枚に・投稿の日でなく先に作るかは合議へ）/ B13（審査者の理解の費用・ドシエ役へ）/ errata なし。

## 1.519 承認した本文と、管理者が後で出した同じ名の版が食い違っていた —— Mulan PSL v2（Maffulli 氏・Smith 氏 2023-12）（§16.4・凍結・2026-12-03）

**方法**: 同じ直しで戻る "Question Mulan Permissive Software License"（`license-discuss` 2023-12・4 通）を全文で読み、決める側の 2 通を rounds/ に無改変で置いた。起こしは参加者の Katz 氏（決める側ではない）で、OSI の頁の管理者の版へのリンクが別のライセンス（Mulan Public License）を指していると知らせた。

| 発言 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| [*"the text of the steward version mentions January 2020, still calling the license v2"*](rounds/2023-12-license-discuss-mulan-psl-approved-vs-steward-text-observed.txt#L22-L23) / [*"I updated the page with the text of the license originally submitted."*](rounds/2023-12-license-discuss-mulan-psl-approved-vs-steward-text-observed.txt#L25-L25) | Stefano Maffulli 氏 2023-12-04（OSI の事務局長・opensource.org のアドレス） | OSI は、提出された本文を承認した本文として頁に置き直した |
| [*"There are some differences between the OSI approved version and the latest (Jan 2020) version."*](rounds/2023-12-license-discuss-mulan-psl-approved-vs-steward-text-observed.txt#L104-L104) [*"Most cosmetic, some potentially substantive."*](rounds/2023-12-license-discuss-mulan-psl-approved-vs-steward-text-observed.txt#L104-L104) | McCoy Smith 氏 2023-12-04（委員長ではない・在任の表） | 同じ名と版番号の下で、承認した本文と管理者の本文が離れていた |

**ACD への当て。** ACD-1.4 §16.4 は、名と識別子を持つ改変した本文の配布を Steward の新しい版だけに限り、[*"so that each name and identifier in this family continues to denote one fixed text"*](ACD-1.4.txt#L678-L679) と目的を書く。凍結した本文は Check 453 が sha256 で固定する。Mulan PSL v2 で起きた「同じ v2 の名で 2 つの本文」を、ACD は文書の規則と repo の固定の両方で防ぐ側に立つ。

**逆側。** (1) 食い違いは、承認の後に管理者が本文を変えたものとは言えない。管理者の本文の日付は 2020 年 1 月で、[理事会の承認は 2020-02-14](rounds/2012-to-2020-license-review-need-and-proliferation-categories-cited-observed.txt#L129-L130) である。管理者の Zhou 氏は 2025-02-11 に、承認の後は [*"not changed at all"*](rounds/2025-02-license-review-mulan-v2-chestek-no-change-without-withdrawal-observed.txt#L53-L53) と書いた。委員長の Chestek 氏は、前の通では承認の後に変えられたという報告を複数受けたと書いていたが、同じ日の返信で、OSI のサイトは [*"does not have the last version of the license"*](rounds/2025-02-license-review-mulan-v2-chestek-no-change-without-withdrawal-observed.txt#L33-L33) ようだと認めて直すと答え、混乱の原因を、審査の間に本文が何度か変わったこととした。2023-12 に頁に置かれた 2019 年 12 月の本文は、承認された最後の版ではなかった可能性が高い。この節の見出しと表の「承認した本文」も、この限りで読む。(2) ACD の Steward は 1 人で（B12）、規則を守るのも同じ 1 人である。(3) Smith 氏の「実質的かもしれない」は、差の中身を示していない。

**この節が establish しないこと。** OSI が版の固定の仕組みを承認の条件にしていること。

**反映**: B12 の逆側の材料（版の固定は 1 人の Steward でも検査できる形で在る）/ submission-reference の「どの写しも同じ本文」の行の補い（審査の側で実際に起きた食い違いの例・採掘の冊）/ errata なし。

## 1.520 審査の手順の側の 3 つ ——「提出者に議論の要約を持たせては」と「pro se の要約は pro se のライセンスと同じ扱い」（2019）・「承認が今要る事情があるか」（2024）・「legacy の承認は新しいライセンスより緩い」「内部の利用への義務は Freedom Zero に反する」（2025）（B1・B2・§10.1・2026-12-03）

**方法**: 同じ直しで戻る "The pro se license constructor"（`license-discuss` 2019-03・9 通）、"CDDL 1.1"（`license-review` 2024-07〜09・7 通）、"Legacy license suggestion: WordNet"（`license-review` 2025-04〜07・9 通）を全文で読み、決める側の 5 通を rounds/ に無改変で置いた。

| 発言 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| [*"what if the license submitter was asked to maintain the PEP."*](rounds/2019-03-license-discuss-pro-se-pep-chestek-villa-observed.txt#L42-L43) | Pamela Chestek 氏 2019-03-19（委員長に任命される 2019-05-06〜07 の理事会より前） | 提出者が提案・議論・決定の要約を持つ案。ACD の反論の台帳（objection-map・against）はこの形で、有利 |
| [*"for some (many?) submitters it is hard to tell wheat from chaff."*](rounds/2019-03-license-discuss-pro-se-pep-chestek-villa-observed.txt#L103-L104) / [*"But I suppose we could also just deal with pro se summaries the same way we deal with pro se licenses."*](rounds/2019-03-license-discuss-pro-se-pep-chestek-villa-observed.txt#L109-L110) | Luis Villa 氏 2019-03-19（2019-03 の役は確かめていない） | **不利（B1）。** 弁護士でない提出者の要約は、弁護士でない人のライセンスと同じく割り引いて読まれうる。2 つの文の間で Villa 氏は、提出者の要約は [*"not likely to be particularly useful"*](rounds/2019-03-license-discuss-pro-se-pep-chestek-villa-observed.txt#L104-L105) と書き、提出者だけが保つのではない、wiki のように参加できる道具を勧めた —— 提出者が要約を持つ形への懸念で、ACD の台帳にも当たる |
| [*"Why do you ask? Do you have a current need for the license to be approved?"*](rounds/2024-07-license-review-cddl-11-chestek-current-need-observed.txt#L21-L21) / [*"Then someone needs to formally submit it for review."*](rounds/2024-07-license-review-cddl-11-chestek-current-need-observed.txt#L64-L64) | Pamela Chestek 氏 2024-07-24・2024-09-10（委員長） | 1 つ目は、未提出の CDDL 1.1 を足す意味はあるかと尋ねた Warner 氏に、今要る事情を問うた文（B2）。2 つ目は、CDDL 1.1 は今も使われる Java のライブラリの一部で広く採られていると述べ、判断を望んだ Berkus 氏への返事で、正式な提出が要ると答えた文 |
| [*"The obligations apply to internal use. That violates Freedom Zero."*](rounds/2025-04-license-review-wordnet-smith-legacy-less-stringent-observed.txt#L25-L25) / [*"I think the legacy approval is less stringent for the sort of things I've outlined above than for newer licenses."*](rounds/2025-04-license-review-wordnet-smith-legacy-less-stringent-observed.txt#L36-L38) | McCoy Smith 氏 2025-04-30（本人が理事として書くのではないと断る・委員長ではない） | 内部の利用に義務を課さないことは ACD §10.1 の形で有利。legacy の緩さは新しいライセンスの ACD には効かない |

**ACD への当て。** (1) **台帳（有利）**: 委員長が 2019 年に出した「提出者が要約を持つ」形を、ACD は objection-map と against で既にとっている。(2) **B1（不利）**: 同じ会話で Villa 氏は、提出者は重要な指摘とそうでないものを見分けにくく、その要約も pro se のライセンスと同じに扱えばよいと書いた —— 弁護士でない人と AI が書いた ACD の台帳は、その割り引きを受けうる。(3) **B2**: 2024 年の委員長は、承認を求める者に「今要る事情」を問うた。ACD の実使用が 1 リポジトリであることは、この問いへの答えを弱くする。(4) **§10.1（有利）**: Smith 氏は内部の利用への義務を Freedom Zero への違反と読む。ACD は受け手に何も課さない。(5) **新しいライセンスの重さ**: legacy の承認は緩い —— ACD はその道を使えず、新しいライセンスの重い審査を受ける。

**逆側。** (1) Chestek 氏の 2019 年の文は問いの形の案で、手続きとして採られた記録は読んでいない。(2) Villa 氏の文は 2019 年の 1 人の文で、規則ではない。(3) Chestek 氏の 2024 年の問いは、提出されていない古いライセンスの承認を勧めた人への問いで、新しい提出にいつも課す要件としては書かれていない。(4) Smith 氏は Freedom Zero が OSD の一部でないと自分で書き、2025-05-05 には読みが分かれうると書いた。

**この節が establish しないこと。** 台帳を持つことが審査で有利になること。新しいライセンスに legacy より重い基準が文書で定められていること。

**反映**: B1（Villa 氏 2019「pro se の要約は pro se のライセンスと同じ扱い」・不利・ドシエ役へ）/ B2（Chestek 氏 2024「承認が今要る事情があるか」・ドシエ役へ）/ §10.1 の説明の材料（Smith 氏 2025 の Freedom Zero）/ objection-map の冒頭の説明（2019 年の委員長の案の形・ドシエ役へ）/ errata なし。

同じ直しで戻る残りの会話も全文で読んだ —— "OSI definition"（`license-discuss` 2021-01）は法人を締め出すライセンスが OSD 5 に反するという既存の読みの確認で（ACD §4.3 は利用者の属性・規模・目的に条件を付けない）、"Google v. Oracle"（2021-04）は判決の紹介、"License pages cleanup project underway"（2023-03）は承認済みの一覧の頁と 2007 年より前の承認の記録の探索で、どれも新しい論点はない。

## 1.521 審査の中で版を重ねた前例 —— CAL は 4 つの版を出し、承認は最後の版を名指した（Chestek 氏 2020-02）・改訂版は新しい版番号で、全ての変更と理由を 1 通に（Phipps 氏 2019-12）（議題 64・B1・B13・2026-12-03）

**方法**: 議題 64（門の読みの後の本文の作業場）で統合が「確定しない版を飛ばして次の版を出した前例」を求めた。**CAL の 4 版（原案 / Beta 2 / Beta 3 / Beta 4）・11 か月・票（8-0-1）・委員会の理由書は、`review-outcomes.md` §1.126（2026-09-27）が既に全文で読んで記録している**（この節の初版は review-precedents・readings・board-decisions だけを grep して「記録が無い」と書き、§1.126 を見落としていた・2026-12-03 に直した）。この節が足すのは、議題 64 の問い（版の名を進めること）への当てと、差し替えの文言と、Phipps 氏の規則である。写し（`~/osi-archive-cache` の `license-review` 2019-04〜2020-03）で件名の版を追い、決める側の通を全文で読んだ。CAL の通は既に rounds/ の 61 の分冊に在る。Phipps 氏の通は、提出者の返信の中の引用としてだけ在ったので、原文の 1 通を rounds/ に置いた。役は在任の表（Chestek 氏は 2019-02〜2025-03 の委員長）と理事会の議事録で確かめた（Phipps 氏は [2019-11-12](https://opensource.org/meeting-minutes/minutes2019fallf2f) と [2020-01-10](https://opensource.org/meeting-minutes/minutes20200119) の理事の一覧に名が在る。2019-12-13 の議事録は公開の一覧に無い。委員会の役はこの議事録では分からない）。

| 発言 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| [*"I am withdrawing Beta 2 and substituting Beta 3."*](rounds/2019-04-license-review-cal-approval-observed-29of61.txt#L87) / [*"Based upon ongoing discussions with the license review committee, I am withdrawing Beta 3 and substituting Beta 4 (here attached)."*](rounds/2019-04-license-review-cal-approval-observed-36of61.txt#L176-L177) | Van Lindberg 氏 2019-08-22・2019-12-04（提出者） | 事実。審査の中で版を取り下げ、次の版と差し替えた |
| [*"The four versions of the license submitted were heavily reviewed, in discussion for five months with over 350 emails submitted to license-review."*](rounds/2020-02-license-review-cal-chestek-text-severability-7-6-observed.txt#L48-L50) | Pamela Chestek 氏 2020-02-09（委員長・在任の表・委員会の勧告の _Notes_） | 委員会の勧告は、提出された 4 版が 5 か月間・350 通超の議論で詳しく検討されたと記録する。審査の厚さを示すのは各版が受けた検討であり、版数を増やすこと自体が有利とはこの記録から言えない |
| [*"approved the Cryptographic Autonomy License, Beta 4"*](rounds/2019-04-license-review-cal-approval-observed-59of61.txt#L44) / [*"The vote was 8 in favor of approval, 0 opposed, 1 abstention, and 2 members not present."*](rounds/2019-04-license-review-cal-approval-observed-59of61.txt#L47-L48) | 同じ人 2020-02-14（理事会の決定の告知） | 承認は版を名指して付く |
| [*"Please collect all the suggestions the list offer and then make a revised submission with a new version number that includes all the changes you intend to make, with an explanation of each change in the submission email (ideally with citations!). That way we have a single email to refer to in the final approval process."*](rounds/2019-12-license-review-mulan-psl-phipps-new-version-number-observed.txt#L31-L35) | Simon Phipps 氏 2019-12-06（moderator と署名・理事、上の議事録） | 改訂版の提出の形を、Mulan PSL の提出者に求めた |

**ACD への当て。** (1) **議題 64（有利）**: 承認は出された特定の版に付く。CAL は審査の中で版を 3 度差し替え、委員長の勧告はそれを「4 つの版が厚く審査された」と書き、理事会は Beta 4 を名指して承認した（§1.126 は同じ記録から「新規 ∧ 係争 ⇒ 承認されない」ではないことを読み、改訂のたびに時計が戻る費用を逆側に置いている）。ACD が門の後の改善を新しい版の名で積むこと（議題 64 の甲）は、版の名を進めること自体では前例の外に出ない。(2) **英文の理由の 1 枚（有利）**: Phipps 氏の形は、新しい版番号、全ての変更、変更ごとの説明、出典、1 通、の 5 つである。`REASONS-1.0-TO-1.4.md`（議題 62）は条ごとの語の差と変更の一覧の項を並べ、理由を出典つきで写す —— 投稿の 1 通が指せる材料はこの形に合う。今の委員長の 2026-05 の求め（§1.518）と並ぶ 2 つ目の根拠である。(3) **1 通にまとめる**: 変更を小出しにせず 1 つの版にまとめる、は `review-rules.md` の Decision Date の規則（改訂版は提出から 30 日）と同じ向きである。

**逆側。** (1) CAL の 4 つの版はどれも `license-review` に出した版で、出していない版を飛ばした前例ではない。ACD の 1.1〜1.3 は投稿していない（`REASONS-1.0-TO-1.4.md` の冒頭が既にそう書く）。この節は「出していない版を飛ばしてよい」を示さない。(2) CAL の差し替えは *"ongoing discussions with the license review committee"* に応えたもので、提出者は弁護士である。ACD の版の変更の大半は自分で見つけた欠陥に対するもので、審査の側の求めに応えたものではない（B1）。(3) Phipps 氏の文は 1 つの会話の 1 人の提出者への求めで、書かれた手続きの規則ではない。同じ会話の後の通に同じ文が何度も出るのは引用で、別の人が言い直したものではない。(4) 2023 年の委員長は、審査は workshop ではないと書いた（`against-2.md` #298）。5 か月と 350 通の CAL の型を、今の審査が同じに受けるかはこの節では示せない。版の名が増えること自体の不利（SPDX の *"finalized and will not be revised any further"*・`against.md` #296）も残る。

**この節が establish しないこと。** 審査の中で版を進めることが今の審査で中立か有利であること。OSI が理由の 1 枚の形を手続きとして求めていること。

**反映**: `ACD-1.5-CHANGELIST.md` の議題 64 の行（前例の要旨にこの節の番号を足す・統合役へ）/ SUBMISSION-MATERIALS の「変更ごとの英文の理由」の行（Phipps 氏 2019-12-06 の 5 つの形を Smith 氏 2026-05 と並ぶ根拠に・ドシエ役へ）/ B1 の逆側の材料（CAL の差し替えは委員会との議論に応えたもの・ドシエ役へ）/ errata なし。

## 1.522 OSI の記事 7 本（2026-10-19〜12-02）—— 「下流のライセンスは撤回できない」とカリフォルニア AI 透明性法の撤回の義務の緩和（US 政策担当）・OpenMDW の判断の見込み（AI Fellow）・理事会の月次の要約（§4・§10.1・B11・B15・2026-12-03）

**方法**: 統合の日次の取得（`fetch_osi_watch.py --to-cache`）の blog の一覧に在り、repo の `LICENSES/` に slug が 1 度も出ない記事を 7 本数えた（`git grep` で 0 件）。それを採掘の web-fetch の agent が 1 本ずつ 1 回読んだ（どれも HTTP 200）。下の引用は agent が逐語として返した文で、道具の制約で 125 字までの断片である（[...] は省略）。HTML を rounds/ に無改変で置いてはいない —— 逐語の照合（`verify_dossier_quotations.py`）の対象外で、使う前に頁で当て直すこと。読んだ 7 本は次のとおり。"Evolving How OSI Is Supervised – an Update from the Board Governance WG"（*"December 2, 2026"*・署名は Tracy Hinds 氏 *Outgoing Board Chair* と Ruth Suehle 氏 *Incoming Board Chair*）、ATO 2026 の講演の書き起こし 5 本（"The State of Open Source AI" 12-01・"The Latest on Public Policy and Open Source" 11-30・"The OSI Must Do More …" 12-02・"Sharing is caring" 11-25・"Is Open Source Dying?" 11-26・どれも byline は Nick Vidal 氏）、ニュースレター "Opening New Paths for Open Source"（10-19）。"Is Open Source Dying?" は、agent の道具が 71,430 字のうち 39,903 字までしか逐語で返さず、残りは読んでいない。役は記事が付けたもので、話し手のうち委員会の役を持つ人はいない（OSI の職員・事務局長・理事）。

| 発言 | 誰が（記事が付けた役） | 向き |
| :-- | :-- | :-- |
| *"And we know that in open-source licensing, that’s not how licensing works."* / *"You can’t revoke the license for somebody downstream in most cases [...]"* / *"[...] you can notify the licensee that they are not in compliance with the law instead of requiring you to revoke the license."* | Katie Steen-James 氏（OSI Senior US Policy Manager・2026-10 の講演・11-30 掲載） | カリフォルニアの法案（講演の書き起こしは "SP 1000"）が生成 AI の提供者にライセンスの撤回を求めた件について。OSI の政策担当は、多くの場合に下流のライセンスを撤回できないと述べた。修正後は撤回を必須とせず通知を選べるという説明であり、下に整理した (b)(2) にも終了と通知の二つの選択肢がある |
| *"A decision on whether or not it’s approved should be made by OSI in the next two months or so."* | Gabriel Toscano 氏（OSI Open Source AI Fellow・2026-10 の講演・12-01 掲載） | OpenMDW について。講演は 10 月なので、見込みは 12 月ごろを指す |
| *"[...] using an OSI-approved license is necessary but insufficient to meet the Open Source Definition."* / *"Weights aren’t generally subject to copyright under US law and most regulations or jurisdictions so far."* | 同じ人 | 第 1 の発言は承認済みライセンスを使うだけで定義を満たせるかを扱う。第 2 の発言で著作権について一般的見通しを述べた対象は重みであり、付随するコードや文書を含むモデル一式ではない。同じ講演で、別の 1 点を *"That’s my opinion, not OSI’s official position."* と断っている |
| *"But a lot of the work executed by the OSI, with the exception of the last few years, has been very focused on license"* [...] *"evaluation against the Open Source Definition and less on the implications of those licenses when you adopt them."* | Duane O’Brien 氏（OSI Executive Director・12-02 掲載） | 審査の手順を変えるとは述べていない |
| *"Monthly board meeting summaries"*（*"highlighting notable decisions and updates"* と続く） | 理事会（Hinds 氏・Suehle 氏の署名・12-02） | 予告されたのは注目すべき決定や更新を選んで伝える月次要約である。特定の申請への言及が要約にない場合、それだけで未決定とは判定できない。ライセンスの審査・委員会・OSD・AI の語は記事に無い |
| *"We have an open governance model and support for LicenseRef, so it’s not just OSI Approved licenses."* | Nick Vidal 氏（OSI の community manager・ClearlyDefined・11-25 掲載） | LicenseRef への対応は、承認済みライセンス以外も同サービスで扱えるという説明である。個別の ACD の登録、SPDX 識別子の付与、OSI 承認のいずれをもこの発言は確認していない。B11 が 2026-11-26 に「逐語は未照合」として書いた文の逐語（ただし上の道具の制約つき） |

**カリフォルニアの条文（講演が指した法）。** 講演の法は、カリフォルニア AI 透明性法（Business and Professions Code 22757 条以下・SB 942・2024 年）を改める SB 1000（2026）である（法律事務所の記事（Eversheds Sutherland・Morrison Foerster ほか）の題と、検索の結果の要約による同定。州議会の委員会の分析（`apcp.assembly.ca.gov`）は検索の結果に出たが読んでいない。州議会の公式の頁 `leginfo.legislature.ca.gov` は 2026-12-03 に 403 で読めなかった）。第三者のミラー（california.public.law・*"updated Sep. 30, 2026"*）で読んだ現行の B&P Code 22757.3 条 (b) の要点は、次のとおり。
- (1) covered provider が GenAI system を第三者にライセンスするときは、licensee にこの章の義務を通知する。
- (2) 改変されてこの章に従わなくなったことを知ったときは、72 時間以内に、(A) *"Terminate the licensee’s authorization to use the GenAI system"* か、(B) licensee に通知するか、のどちらかをとる。
- (3) 通知を受けた licensee は、改変するか、*"cease using or making available the licensed GenAI system"* のどちらかをとる。
- (5) 監視の義務は無い。

B&P Code 22757.1 条の covered provider は、州内で公に利用できる GenAI system を作る者で、利用者数の閾値も open source の除外も無い（同じミラー）。改正前（SB 942 の成立時）の文は、検索の結果の要約（Orrick の編纂を引く・編纂そのものは読んでいない）によれば、96 時間以内の撤回を求めていた。

**ACD への当て。** (1) **§4 の撤回できない許諾（有利・ただし決める側の文ではない）**: OSI の政策担当は、下流のライセンスを撤回できないことを open source のライセンスの働き方として述べ、それを州の立法への働きかけの根拠にした。ACD §4 の許諾は撤回できず、終了の条件を持たない —— OSI が公の場で守った形の側に在る。(2) **カリフォルニア（中立〜不利の面）**: Dedicator が covered provider に当たり、GenAI system（モデル）を ACD で出すと、改変を知ったときに (A) の終了は ACD の許諾と両立しない。現行の (B) の通知を選べば両立する。検索の要約のとおりなら、改正前の文の撤回の義務とは正面からぶつかっていた。また (b)(3) は、ACD の許諾とは別に、licensee に州法の義務（改変するか、使うのをやめる）を課す —— ACD の許諾が州法の義務を外すことは無い。(3) **OpenMDW（B10・B15）**: AI 向けのライセンスの審査の帰結が 12 月ごろに出る見込みを、OSI の職員が述べた。2026-12-03 の取得では `license-review` の 11 月に OpenMDW の通は 0 で、理事会の議事録の一覧は 2026-09-24 で終わる —— 決定の告知はまだ無い。(4) **重みの著作権（B15・§6.4）**: 話し手の理解のとおりなら、米国ではモデルに著作権の許諾が届く場面が少なく、§8.4 の特許の許諾と §6.4 の宣言の比重が上がる。(5) **理事会の月次の要約**: 出れば、議事録より早く決定（OpenMDW・ModelGo）と役を確かめられる。

**逆側。** (1) 話し手はどれも委員会の役を持たず、文は講演の口語の書き起こしである。OSD は撤回できないことを明文で求めておらず、OSI の審査の基準でもない。(2) カリフォルニアの条文は第三者のミラーで読んだ断片で、公式の文と SB 1000 の成立日（緊急法かどうか）を照らしていない。法律事務所の要約は、72 時間と通知の扱いで互いに食い違う。(3) Dedicator が covered provider に当たるかは事実の問いで、ACD の多くの Work（文書・データ）は GenAI system ではない。(4) OpenMDW の見込みは職員の見込みで、委員会と理事会の日程ではない。(5) 重みの著作権は話し手の理解で、OSI の立場と書かれていない。

**この節が establish しないこと。** OSI が撤回できないことを承認の条件にしていること。ACD がカリフォルニア法に従うこと、またはぶつかること（Dedicator の事実と法の公式の文に依る）。OpenMDW の結論の時期と中身。

**反映**: AS-OF の OpenMDW-1.1 の行（OSI の職員の「2 か月ほど」の見込み・2026-12-03 の取得で告知なし・ドシエ役へ）/ jurisdictions の米国の段（カリフォルニア B&P Code 22757.3 条 (b) の終了か通知・covered provider の閾値の削除・open source の除外の不在・公式の文は未照合・本文役へ）/ B11（ClearlyDefined の LicenseRef の文の逐語・道具の制約つき・ドシエ役へ）/ errata なし。

## 1.523 CAL の理由書の 2 つの答え ——「copyleft の届く範囲は各国の著作権の解釈に依る」を API の批判への答えの理由に挙げた・データへの適用は「ソフトウェアの再実装に必要な範囲に狭く書いてある」として受け入れた（Chestek 氏 2020-02）（against #8・B15・2026-12-04）

**方法**: `review-outcomes.md` §1.126（2026-09-27）は CAL の理由書を全文で読み、8 つの批判への答えの形を表にしている。その表の 2 つの行（API への copyleft・データへの適用）の答えのうち、各国の法の解釈への言及と、データの範囲を狭める理由を、ACD の B と register に当てた記録は無かった（「interprets copyright rights」「narrowly written」で `LICENSES/*.md` を grep して 0 件・2026-12-04）。写し `rounds/2020-02-license-review-cal-chestek-text-severability-7-6-observed.txt` の理由書の段を読み直した。理由書は委員会の勧告に付く文書で、署名は委員長の Pamela Chestek 氏（在任の表で 2019-02〜2025-03 の委員長）、理事会は 2020-02-14 に承認した（§1.521）。

| 発言 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| [*"License Committee did not view any of the criticisms as barriers to approval"*](rounds/2020-02-license-review-cal-chestek-text-severability-7-6-observed.txt#L63-L64) | 委員会の理由書 2020-02-09（委員長 Chestek 氏の署名） | 8 つの批判のどれも承認の障害と見なかった |
| [*"The reach of the copyleft is also dependent on the interpretation of the rights of copyright under each"*](rounds/2020-02-license-review-cal-chestek-text-severability-7-6-observed.txt#L73-L74) … [*"the copyleft effect will be limited by how each country interprets copyright rights"*](rounds/2020-02-license-review-cal-chestek-text-severability-7-6-observed.txt#L75-L76) | 同じ文書（「CAL は API に対して著作権を主張させる」という批判への答え） | 効果の届く範囲が国ごとの著作権の解釈に依ることを、委員会はこの批判に答える理由の 1 つとして自分で書いた（国ごとの差そのものは、8 つの批判に入っていない） |
| [*"The data aspect of the license is narrowly written to only apply where the absence of data will prevent the reimplementation of the software by another"*](rounds/2020-02-license-review-cal-chestek-text-severability-7-6-observed.txt#L78-L80) / [*"This requirement is consistent with the anti-Tivoization principle"*](rounds/2020-02-license-review-cal-chestek-text-severability-7-6-observed.txt#L87-L87) | 同じ文書（「CAL はソフトウェアだけでなくデータに及ぶ」という批判への答え） | 委員会が引いた User Data の定義には、同等の文脈で実質的に同じ利用をするための必要性に加え、受領者の既存の権利、受領者による・受領者のための生成、または受領者への譲渡という限定がある。その限定を伴う義務を GPLv3 の原則と整合するとした |

**ACD への当て。** (1) **against #8（有利な面）**: #8 は、§3 の放棄・§8.4・§12・§13/§14 の効力がどの法域でも確かめられていないことを外部に依る不利として記録している。2020 年の委員会は、CAL の copyleft の効果が国ごとの著作権の解釈で限られることを、API の批判に答える理由の 1 つとして理由書に自分で書き、そのうえで承認を勧めた。ACD-1.4 §3.1 も *"to the fullest extent permitted by the law of each jurisdiction"* と、効果が法域ごとに限られることを本文で述べる（§4.4 の許諾は §3 の効力に依らない）。ただし国ごとの差は批判として挙がっておらず、委員会がそれを障害かどうか判断した記録ではない。(2) **B15（両面）**: 委員会は、ソフトウェアのライセンスがデータに及ぶことを受け入れたが、その理由は、データの側の義務がソフトウェアの再実装に必要な範囲に狭く書かれていることだった。ACD-1.4 §1.3 は Work の例に *"data, metadata, audiovisual material"* を挙げ、データそのものを Work としうる —— ソフトウェアとの結びつきで範囲を狭めていない。2020 年の受け入れは「データに触れるライセンスは審査の外」ではないことを示すが、受け入れた理由（ソフトウェアへの狭い結びつき）は ACD の §1.3 には当たらない。

**逆側。** (1) CAL の文は copyleft の義務の届く範囲についてで、ACD の #8 が問う §3 の放棄がそもそも効くか（公有化の効力）とは問いが違う。義務が国ごとに狭まることは利用者に有利に働くが、ACD で効果が国ごとに狭まると利用者の得る許しが狭まる（§4.4 の許諾は残る）。(2) 理由書は 2020 年の 1 件で、委員会と理事会の構成も基準もその後変わった。B15 が記録する 2023 年の理事会の理由と、2021 年の委員会の基準（*"written such that they can be used for software"*）の方が新しい。(3) CAL の User Data の定義は受け手への義務（条件）を狭める文で、条件を持たない ACD（§10.1）とは働きが違う —— 似ているのは主題の範囲の問いだけである。

**この節が establish しないこと。** 法域ごとの効果の違いが、どの提出でも障害にならないこと。ACD の §1.3 の範囲が審査で受け入れられること。

**反映**: against #8 の逆側（有利な材料・2020 年の委員会が効果の国ごとの違いを障害と見なかった・ドシエ役へ）/ B15 の逆側（2020 年の委員会がデータへの適用を受け入れた理由は、ソフトウェアの再実装への狭い結びつきで、ACD-1.4 §1.3 はその理由の外にある —— 有利と不利の両方・ドシエ役へ）/ errata なし。

## 1.524 寄与者の特許の許諾が「組み合わせ」に届くとき、どの時点の組み合わせか ——「寄与の時点に許諾したものに限る形を OSI は受け入れる」（Chestek 氏 2025-02・個人の立場）と、承認済みの 2 本の書き方（門の HIGH・1.5 §2.3(a)・1.6 の種・2026-12-04）

**方法**: 2026-12-04 の門の読み（不合格・`acd-compact/gate-1204-reading/`）で、2 席がそろって HIGH を付けたのは、1.5 草案の §2.3(a) の *"including, where the Work is a Contribution, by its combination with the material it was submitted for inclusion in"* だった。席 B は、どの時点の組み合わせか（提出の時のプロジェクトか、その後に育ったプロジェクトか）が開いていると書き、席 A は寄与者と雇用主が今より多く与えることになると書いた。決める側がこの形を論じた文を探した。`review-corpus.md` の R4 はリンク無しで 1 文を引いていたので、その通を写しから rounds/ に置いた。承認済みの 2 本は、Apache-2.0 の本文と、BSD+Patent の審査の写しで見た。

| 発言・本文 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| [*"The OSI will accept a patent grant that is limited to only the claims that are necessarily infringed by the patentee's contribution (alone or in combination with the preexisting software) and temporally limited to only what was granted at the time of the contribution."*](rounds/2025-02-license-review-mgb-chestek-combination-temporal-limit-observed.txt#L87-L90) | Pamela Chestek 氏 2025-02-14（MGB 1.0 の審査・在任の表で委員長の任期の内。ただし署名は [*"(in my personal capacity)"*](rounds/2025-02-license-review-mgb-chestek-combination-temporal-limit-observed.txt#L96)） | Chestek 氏が、署名は個人の立場のまま「The OSI will accept」の形（OSI を主語にした受け入れの条件）で述べた例は、寄与単独または既存ソフトウェアとの組み合わせが必然的に侵害する請求項に限り、さらに寄与時の許諾に限るもの。時点の限定だけでこの例と同じ範囲になるわけではない |
| Apache-2.0 §3 *"by combination of their Contribution(s) with the Work to which such Contribution(s) was submitted"*（`ACD-1.0.gap-measurements.md` §1.133 が SPDX の本文から引く） | 承認済みの本文 | 組み合わせの相手を「提出された先の Work」で名指す |
| [*"if, at the time the copyrighted material was added, such addition causes such combination to be covered by the patent claim. The patent license shall not apply to any other combinations which include the copyrighted material."*](rounds/2016-01-license-review-bsd-plus-patent-approval-observed-10of10.txt#L387-L387) | McCoy Smith 氏 2016-01-27（BSD+Patent の提出者が審査の中で出し直した本文・当時は提出者で、のちの委員長）—— 承認された BSD-2-Clause-Patent の本文の語は、この節では照らしていない | 組み合わせを「加えた時点」で決め、ほかの組み合わせを明文で外す |

**ACD への当て。** (1) **1.6 の種（本文役・合議へ）**: 1.5 の §2.3(a) の組み合わせに、時点の限定を足す案。例えば *"by its combination with the material it was submitted for inclusion in, as that material stood when the Contribution was submitted"*。こうすると、Chestek 氏が受け入れる形として名指した形と、Apache-2.0・BSD+Patent が使う形に合う。門の 2 席が挙げた不安（育った後のプロジェクト全体に、寄与者と雇用主の特許が届く）も狭まる。(2) **B7（採用）**: 時点を限ると、寄与者と雇用主が予め見積もれる範囲になり、寄与を出す側の費用が下がる。(3) **一覧の項 5**: 1.6 の変更の一覧では、組み合わせへの伸びが「広くなる」ことと、その時点を書く（門の 2 席が項 5 の不正確として挙げた点）。

**逆側。** (1) Chestek 氏は個人の立場と署名し、文は「受け入れる」形の例で、それより広い許諾を退けるとは書いていない。OSD は作品を超える特許の許諾を求めず、より広い許諾は「OSD が求めるより気前がよい」側に入る（`gap-measurements.md` §1.154・UPL）。時点を限ることは承認の条件ではない。(2) 時点を限ると、受け手の守りは 1.5 より狭まる。ただし 1.4 の §8.1 は組み合わせを名指さず *"caused by subject matter contained in the Work as made available by the Dedicator"* なので、時点を限った 1.6 の形も 1.4 よりは広い。どれを採るかは本文と合議が決める。(3) Chestek 氏の *"temporally limited"* は、寄与の後に取得した請求項を外す意味にも読める。ACD は 1.4 から *"now or in future"* の請求項を許諾していて、その差はこの節では扱わない（BSD+Patent の 2016-01-27 の本文も、*"[, already acquired or hereafter acquired,]"* を括弧に入れて未決のまま示していた）。

**この節が establish しないこと。** 時点の限定が承認に必要であること。1.5 の §2.3(a) の形が審査で退けられること。

**反映**: 1.6 草案の §2.3(a)（時点の限定の試作の種・本文役と合議へ）/ 1.6 の変更の一覧の項 5（向きと時点・本文役へ）/ B7（寄与者の費用が見積もれる形・ドシエ役へ）/ `review-corpus.md` の R4（写しへのリンクと署名の限り・この PR で足した）/ errata なし。

## 1.525 献呈者が「後に取得する」特許と合併 —— BSD+Patent は GPLv3 の *"already acquired or hereafter acquired"* を足した（2016-01〜2017-03）。合併で得た特許も入ると読まれたのは Apache の許諾（Wright 氏 2016-01-22）。Apache の FAQ は「元の時点の寄与に当たる限り」（門の HIGH の 1.5 §1.3・1.6 の変更の一覧の材料・2026-12-04）

**方法**: 2026-12-04 の門の読みでは、席 A が 1.5 草案の §1.3 に HIGH を付けた。§1.3 は *"Succeeding the Dedicator, or being named in Section 7.2, makes no person a Dedicator as to anything that person holds otherwise than from the Dedicator."* と書く。席 A はこれを、合併した会社の自分の特許と、合併の後に出した特許が外れる、と読んだ。席 B は MEDIUM を付けた。承認済みの BSD-2-Clause-Patent（`gap-census.md` の 141 本の表に在る）の審査の写しで、後に取得する特許と合併を論じた文を探した。括弧を外した本文を持つ Smith 氏の 2017-03-14 の通は、これまで Fontana 氏 2017-03-31 の通の中の引用（"> "）でしか読めなかったので、rounds/ に置いた。

| 発言・本文 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| [*"We have seen very large patent portfolios transferred between companies in the past."*](rounds/2016-01-license-review-bsd-plus-patent-approval-observed-8of10.txt#L39-L40) | Nigel Tzeng 氏 2016-01-21（参加者） | *"already acquired or hereafter acquired"* を足せるか、と提出者に問うた理由 |
| [*"Note, however, that licensable patent claims include those that you acquire in the future, as long as they read on your original contribution as made at the original time."*](rounds/2016-01-license-review-bsd-plus-patent-approval-observed-9of10.txt#L30-L30) | Apache の FAQ（提出者 McCoy Smith 氏が 2016-01-22 に引いた） | 提出者が引いた Apache FAQ は、元の時点の寄与にかかる請求項なら後日取得したものも含むと説明する。後日の取得と後日のコード変更は別の事象で、この引用は Apache-2.0 §3 自体に後発取得の語があることを示さない |
| [*"the effect would also be to cover patents later acquired from non-organic sources (e.g., through M&A)"*](rounds/2016-01-license-review-bsd-plus-patent-approval-observed-10of10.txt#L189-L189) | Jim Wright 氏 2016-01-22（UPL の提出者・Oracle）。ASF への寄与についての Jim Jagielski 氏の文への返事 | Apache の許諾には合併で得た特許も入る、と読み、それを良いことと書いた。BSD+Patent の読みではない。後発取得の語が入る前の BSD+Patent の案については、同氏は 2016-01-21 に、後に与えられる特許は入らないと論じうると書き、[*"maybe you should just expressly add after-acquired patents here?"*](rounds/2016-01-license-review-bsd-plus-patent-approval-observed-10of10.txt#L69-L69) と明文で足すことを勧めた |
| [*"where such license applies only to those patent claims, already acquired or hereafter acquired, licensable by such copyright holder or contributor"*](rounds/2017-03-license-review-bsd-patent-smith-brackets-removed-hereafter-acquired-observed.txt#L37-L37) と、組み合わせの [*"if, at the time the Contribution is added, such addition causes such combination to be necessarily infringed. The patent license shall not apply to any other combinations which include the Contribution."*](rounds/2017-03-license-review-bsd-patent-smith-brackets-removed-hereafter-acquired-observed.txt#L41-L41) | McCoy Smith 氏 2017-03-14（提出者が [*"Consider this the latest and greatest version of the license."*](rounds/2017-03-license-review-bsd-patent-smith-brackets-removed-hereafter-acquired-observed.txt#L23-L23) と書いて出した本文・2016-01-27 の本文では括弧の中だった語を、括弧を外して入れた） | 後に取得する請求項を明文で入れ、組み合わせは加えた時点に限る |
| [*"I recommend that the OSI approve this license."*](rounds/2011-to-2017-license-lists-cc0-patents-and-bsd-patent-cited-observed-2of2.txt#L70-L70) | Richard Fontana 氏 2017-03-31（差出人のアドレスは opensource.org・説得力のある反対の理由が出なければ、増殖の懸念に十分注意しつつ、次の理事会に検討を求めるつもりだと書いた） | 上の本文の承認を勧めた |

**ACD への当て。** (1) **1.5 §1.3 の向き（1.6 の変更の一覧へ）**: BSD+Patent の許諾の主語は *"licensable by such copyright holder or contributor"* で、献呈者自身が「後に取得する」請求項を入れる。Wright 氏が言う「合併で得た特許」も、寄与者の側が取得した場合の話である。寄与者を買った会社がもともと持つ特許については、この審査の文は何も言っていない。1.5 の §1.7（*"now or at any later time"*）と §1.3（承継者が献呈者から受けたもの以外は外す）の組み合わせは、この形に近い。門の 2 席が挙げたのは、一覧の項 3 がその向き（1.4 の一つの読みより狭い）を書かなかった点で、1.6 の一覧ではそれを書く。(2) **1.6 では本文を変えない（本文役の答え・2026-12-04）**: 1.5 §1.7 の *"owns or controls, now or at any later time"* は取得の方法を限っていないので、「献呈者が他の会社を買って得た特許は入る」は今の文から言える。「取得の方法を問わない」を足すのは重ね言いになる。境目は 1.6 の変更の一覧の項 3 に書く: 献呈者が後に取得する請求項は、取得の方法を問わず入る。献呈者を承継する者（合併など）については、献呈者から受けたものだけが入る（§1.3）。(3) **§1.524 との関係**: Apache の FAQ の *"as made at the original time"* と、BSD+Patent の *"at the time the Contribution is added"* は、§1.524 の時点の限定の種を、もう 1 つの承認済みの本文と FAQ で支える。

**逆側。** (1) 発言者はどれも、この審査では決める側ではない。Tzeng 氏は参加者、Wright 氏は別のライセンスの提出者、Smith 氏はこの審査の提出者だった（のちに委員長）。Fontana 氏が勧めたのはライセンス全体の承認で、条ごとの判断ではない。(2) Smith 氏は 2017-03-13（UTC）に、この語は Apache にも Eclipse にも無いと書き、2016-01-21 には、大半の承認済みのライセンスが持たない明確化だと書いた。承認の条件ではない。(3) 1.5 §1.3 は、1.4 のもとで受け手が主張できた読み（承継者が「献呈者」になり、その特許も入る）を閉じる。受け手にとっての費用は消えない。BSD+Patent の文は、それを補わない。また合併では、どちらが存続する会社かで結果が分かれる。献呈者が存続すれば相手の特許は §1.7 で入り、相手が存続すれば §1.3 で外れる。形式に依る線だと言われうる（本文役の指摘）。(4) Smith 氏が 2017-03-14 に出した本文と、承認されて SPDX に載った本文が同じ語かは、この節では照らしていない（SPDX の本文の取得は、2026-12-04 にこの作業の自動の取得が止めた）。

**この節が establish しないこと。** 1.5 §1.3 の除外が審査で受け入れられること。後に取得する請求項の明文が承認に必要であること。

**反映**: 1c（本文は変えない —— 1.5 §1.7 は取得の方法を限らない。1.6 の変更の一覧の項 3 に、§1.3 の向き・境目・存続する会社で分かれる逆側を書く・本文役へ）/ §1.524（時点の限定の 2 つ目の支え）/ errata なし。

**追加の照合（2026-12-08）**: §1.524 の逆側 (4) とこの節の逆側 (4) が「この節では照らしていない」としていた点について、SPDX のライセンス一覧に載る BSD-2-Clause-Patent の本文を本ランで読み、Smith 氏が 2017-03-14 に出した本文と照らした。*"already acquired or hereafter acquired"* の句は承認本文にも逐語で在る（*"those patent claims, already acquired or hereafter acquired, licensable by such copyright holder or contributor"*）。組み合わせの文も、承認本文の *"if, at the time the Contribution is added, such addition causes such combination to be necessarily infringed. The patent license shall not apply to any other combinations which include the Contribution."* と、2017-03-14 本文の組み合わせの文と逐語で一致する。ただし承認本文は組み合わせの相手を *"combination of their Contribution(s) with the work of authorship to which such Contribution(s) was added by such copyright holder or contributor"* と定義づけてから上の文に続け、本照合で読んだ範囲はこの特許許諾の段のみである（本文の他の部分は未読）。§1.524 が引く 2016-01-27 本文の *"copyrighted material"* の語は承認本文には無く、2017-03-14 本文で *"Contribution"* に替わった語であることが、この照合で確かめられた範囲である。

## 1.526 排他的ライセンシーを約束に縛るなら、どの排他的ライセンシーか ——「第三者に請求を行使する権利を与えられた」者（OWFa 3.1.3・Rosen 氏 2013）と、無限定の「patent licensee」は広すぎるという指摘（McCoy Smith 氏 2020-01）（門の MEDIUM の 1.5 §7.2(b)・1.6 の種・2026-12-04）

**方法**: 2026-12-04 の門の読みでは、席 B が 1.5 草案の §7.2(b) *"any person to whom a Covered Right, or a Patent Claim that Section 2.3 reaches, is later transferred or exclusively licensed"* に MEDIUM を付けた。席 B は、特許や映画の権利の排他的ライセンシーが約束（5.1 を含む）に縛られることを、新しい帰結と読んだ。1.4 の §2.8 は *"is transferred"* までで、排他的な許諾を書いていない。一覧の項 23 の *"Read as the same in effect"* は誤りで、errata E103 が記録した。repo の記録と写しの中で、許諾者の側の権利を受けた者のうち、どの者を約束に縛るかを論じた文を探した。readings-2 §1.227 が OWFa の 3.1.3 を、1.4 §2.8 の先例として既に引いていた。排他的ライセンシーへの限定には当てていなかったので、ここで当てる。

| 発言・本文 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| OWFa 3.1.3 [*"intended to be binding on any future owner, assignee or exclusive licensee who has been given the right to enforce any Granted Claims against third parties."*](rounds/2013-08-license-discuss-owfa-successors-bankruptcy-observed.txt#L35-L37) | Lawrence Rosen 氏 2013-08-18（OWFa の起草に加わった法律家・OSI の元の法律顧問。当時は決める側ではない） | 引用は将来の所有者、譲受人、排他的ライセンシーを列挙し、第三者に対する Granted Claims の行使権に言及する。文言は拘束を意図するというもの。限定の句（*who has been given the right to enforce*）は少なくとも排他的ライセンシーに掛かり、縛る排他的ライセンシーを、第三者に請求を行使する権利を与えられた者に絞る読みになる（1.6 の T185 (i″) が採った線）。実際の承継人に各法域で対抗できるかは、この起草者の説明だけでは確定しない |
| [*"The parenthetical here is potentially highly problematic, as it doesn?t limit what sort of ?agent,? ?patent licensee? or ?assignee? to which it applies."*](rounds/2020-01-license-review-mulan-psl-smith-party-bare-license-observed.txt#L72-L72)、続けて *"which has been granted the right to institute patent litigation using a Contributor?s patent"* に限るなら明確にせよ、そうでなければ広すぎて *"it likely means that many entities will not wish to use the license"* | McCoy Smith 氏 2020-01-01（件名は Mulan PSL V1・論じたのは 2019-12-30 に提出された v2 の本文・2026-06 の時点の委員長。2020 年の役はこの節では確かめていない） | 無限定の「patent licensee」は、独自の特許を持つ非排他の相互許諾の相手まで拾う。行使の権利を与えられた者に限れ |
| [*"an exclusive licensee may only"*](rounds/2000-09-license-discuss-opensales-rosen-exclusive-licensee-standing-observed.txt#L21-L21) *"sue for infringement of the particular rights within the scope of its exclusive license."*、同じ通で [*"Simply because a license says that doesn't mean the court will allow the"*](rounds/2000-09-license-discuss-opensales-rosen-exclusive-licensee-standing-observed.txt#L42-L42) *"licensee to have standing to sue under the copyright."* | Lawrence E. Rosen 氏 2000-08-31（license-discuss・OSI の元の法律顧問。この通の時の役はこの節では確かめていない） | 米国の著作権では、排他的ライセンシーの訴える権利は法（17 U.S.C. 501 条(b)）から来て、自分の排他的許諾の範囲に限られる。契約に書いただけでは当事者適格は生まれない |

**ACD への当て。** (1) **1.6 の種（本文役・合議へ）**: 1.5 §7.2(b) を「排他的に許諾され、第三者に対してそれを行使する権利を与えられた者」に限る。例えば *"…is later transferred, or exclusively licensed to a person entitled to enforce it against others"*。OWFa の *"has been given the right"* は、契約で与えた権利に読める。著作権の側の排他的ライセンシーの訴える権利は、米国では法から来る（Rosen 氏 2000）ので、「与えられた」ではなく「行使できる（entitled）」で書くと、法から来る権利も契約で与えた権利も拾う。Rosen 氏の後半の文（ライセンスにそう書いてあるだけでは、裁判所が当事者適格を認めることにはならない）からも、契約の文言ではなく法の上の地位で書く方が外れにくい。受け手の守りは減らない。第三者に請求を行使する権利の無い排他的ライセンシーは、もともと受け手を訴えられないからである。一方で、席 B が挙げた「適用していない者を縛る」広さ（強い論の 4: *"exclusive licensees"*）は、OWFa と同じ範囲に狭まる。(2) **1.6 の変更の一覧の項 23**: 1.4 の *"is transferred"* に排他的ライセンシーを足したことを、「同じ効果」ではなく新しい拘束として書く（E103）。種を採るなら、その限定も書く。(3) **B1・B3**: OWFa は、法律家が起草した文書が同じ問題にどう答えたかの形で、語の出どころとして示せる（readings-2 §1.227 と同じ扱い）。

**逆側。** (1) OWFa は仕様への貢献のための合意で、OSI が承認したライセンスではない（§1.227 の逆側と同じ）。Smith 氏の指摘は、Mulan PSL の防御的な停止の引き金（受け手の側の者）についての文で、許諾者の側の権利を受けた者を縛る §7.2 とは向きが違う。共通するのは「patent licensee を無限定に書くと、拾う者が広すぎる」という起草の点だけである。(2) 「行使する権利」の有無は、排他的ライセンスの契約の中身と、各国の訴訟の当事者適格の法で決まる。限定を足すと、受け手はその有無を確かめる手間を負いうる。(3) 映画の権利の排他的ライセンシー（席 B の例）のような著作権の側の排他的ライセンシーについては、米国では法の上で自分の許諾の範囲で訴えられる（Rosen 氏 2000）ので、「行使できる者」に限っても外れる者は少ない —— つまり限定の効き目は、特許の側より小さい。英国・日本など、排他的ライセンシーの訴える権利を法がどう扱うかは、この節では確かめていない（`QUESTIONS-FOR-COUNSEL.md` の候補）。 **2026-12-04 追記（英国）**: CDPA 1988 の s.101(1) は [*"An exclusive licensee has, except against the copyright owner, the same rights and remedies"*](rounds/2026-12-04-cdpa-1988-s101-exclusive-licensee-snapshot.txt) *"in respect of matters occurring after the grant of the licence as if the licence had been an assignment."* と書き、(2) は権利と救済が著作権者と並ぶ（*"concurrent"*）とする。s.92(1) の排他的ライセンスは、著作権者が署名した書面のものに限る（`rounds/2026-11-19-cdpa-1988-s16-s92-licence-snapshot.txt`）。英国でも、書面の排他的ライセンシーは法から訴える権利を持つので、T185 (a) の *"entitled to enforce it against others"* の語で拾える。書面の無い「排他的」な許諾は s.92 の排他的ライセンスではなく、s.101 の訴える権利も無いので、限定の外に出ても受け手の守りは減らない。日本は確かめていない（独占的な利用許諾を受けた者の差止めの可否は、判例の問いで、`QUESTIONS-FOR-COUNSEL.md` の候補のまま）。 **2026-12-04 追記（日本の条文）**: 著作権法 112 条 1 項は、差止めを請求できる者を [*「著作者、著作権者、出版権者、実演家又は著作隣接権者」*](rounds/2026-12-04-jp-chosakukenho-112-injunction-standing-snapshot.txt) と挙げ、独占的な利用許諾を受けた者を挙げない。だから日本では、出版権者を除く排他的ライセンシーは、法の上で差止めを請求できない。損害賠償を求められるかは条文では決まらず、判例の問い（確かめていない）。T185 (a) の *"entitled to enforce it against others"* では、日本の独占的ライセンシーは拾われない読みが強い。拾われなくても、差止めで受け手を止められないので、その分の守りは減らない。損害賠償の資格が判例で認められるなら、本文の (a′)（*or to recover for its infringement*）で拾う必要が出る。米国（501 条(b)）・英国（s.101）とは、ここで分かれる。1.4 の §2.8 の *"is transferred"* のままに戻す、という別の案もある。

**この節が establish しないこと。** 1.5 §7.2(b) の形が審査で退けられること。行使の権利で限る形が、どの法域でも意図どおりに働くこと。

**反映**: 1c（1.6 草案の §7.2(b) を、第三者に行使する権利を与えられた排他的ライセンシーに限る種・1.6 の変更の一覧の項 23 を新しい拘束として書く・本文役と合議へ）/ errata E103（一覧の項 23 の誤り・この節は前例を足すだけ）/ `QUESTIONS-FOR-COUNSEL.md` の候補（英国・日本の著作権の排他的ライセンシーの訴える権利・ドシエ役へ）。

## 1.527 授権した者を寄与の献呈者にすることと、別の取り決めの下の寄与 ——「特許を持つのは雇用主なので、ライセンスに入るべきは雇用主だ」と「ほかの皆にはどのライセンスが当たるのか」（Perens 氏 2018-02・NOSA 2.0）（門の 1.5 §10.4・1.11 条・1.6 の表の G8・G6・2026-12-04）

**方法**: 1.6 の全数の表（本文 `acd-compact/28-1.6-inventory.md`）で、採掘の「決める側の前例」の列が「未」だった束 1 の 2 行を埋める。
- **G8**: 1.5 §10.4 *"Each person who made and submits a Contribution, and each person on whose authority, the submitter's own included, it is submitted, applies this Dedication to it and becomes a Dedicator as to it"*。席 B は MEDIUM を付け、一覧の項 17 の *"or"* は *"and"* と読むべきだと書いた（E102）。席 A は HIGH #2 で、雇用主が組み合わせに特許を許諾することになると書いた。
- **G6**: 1.5 の 1.11 条 は、*"is submitted to a repository or forum that puts such submissions under other terms instead"* を寄与から外す。席 A は MEDIUM を付けた。
NOSA 2.0 の審査の写し（rounds/ の nosa の 23 分冊）の中に、どの冊からも引かれていない Perens 氏の通が在った。通は 15of23 の末尾に始まり、16of23 に続く。

| 発言 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| [*"Or do you simply mean that I can contribute my employer's work if they've explicitly authorized me to do so (in which case they should really be the ones entering into the license, because they own the patent rights, and we want to make sure those come under the license)."*](rounds/2013-06-license-review-nosa-2-0-limbo-observed-16of23.txt#L138-L142) | Bruce Perens 氏 2018-02-21（license-review・NOSA 2.0 の *"Representation"* の条への問い。OSD の起草者。この時の OSI での役は確かめていない） | Perens 氏が想定したのは、従業員が明示の授権を受けて雇用主の作品を寄与し、対応する特許を雇用主が持つ場合である。この例では雇用主による許諾が問題になる。そのうえで氏は、授権した雇用主こそライセンスに入るべきで、雇用主の持つ特許をライセンスの下に置きたい、と書いた（1.6 草案の §10.4 が「授権した者」を献呈者にする形の支え）。雇用関係だけで各寄与の特許の帰属や代理権は確定しない |
| [*"Please explain what happens to the global Open Source community other than the U.S. Government when a the contributor has a separate agreement with the Government. What license applies to everyone else?"*](rounds/2013-06-license-review-nosa-2-0-limbo-observed-16of23.txt#L127-L129) | 同じ通（NOSA 2.0 の *"nothing herein shall supersede or modify the terms of any separate agreement"* への問い） | 寄与に別の取り決めが優先するなら、ほかの皆に何が当たるのかを明らかにせよ |
| *"Unless enforced by some other mechanism (CLA, repository TOS, etc.), it is not automatically true that contributions are under the license in the first place"* | Josh Berkus 氏 2025-12-08（readings-2 §1.232・`rounds/2025-12-license-discuss-contributor-clauses-*-observed.txt`） | Berkus 氏は、寄与した事実だけでプロジェクトと同じ条件が自動的に付くとは限らないとし、適用を裏付ける仕組みの例に CLA とリポジトリの利用条件を挙げた。ACD の比較では、別の契約の有無に加え、1.4 の §2.6（1.6 草案では §10.4）に基づく提出時の意思表示を確認する |

**ACD への当て。** (1) **G8 の支え（1.6 の一覧の項 17 へ）**: 1.5 §10.4 が、授権した者（雇用主）も献呈者にするのは、雇用主こそライセンスに入るべきだという Perens 氏の指摘と同じ向きである（氏がこの形を求めたわけではない・逆側 (1)）。雇用主が特許を持つので、その特許を許諾に入れるには雇用主を入れる必要がある。1.6 の一覧の項 17 には、*"and"*（累積）で、授権した雇用主の特許が入ることを書く。これは席 A の HIGH #2 の「寄与者と雇用主がより多く与える」の向きでもあり、その広さは §1.524 の時点の限定（T175）が狭める。(2) **G6 の両側（1.6 の一覧の項 20 へ）**: 1.5 の 1.11 条 がリポジトリ自身の条件を優先するのは、Berkus 氏の「寄与がどの条件に置かれるかは CLA やリポジトリの利用条件が決める」に合う。他方、Perens 氏の問い「ほかの皆にはどのライセンスが当たるのか」は、まさに 1.11 条 が残す空白に当たる。そういう寄与について、受け手は ACD の下で何も受けない。1.5 の答えは §10.4 の第 2 文で、組み込む献呈者に、対象外の素材を示す約束を負わせる。席 A が書いたとおり、その約束の責任は §8.2 で限られる。1.6 の一覧の項 20 には、この効果と答えを両方書く。

**逆側。** (1) Perens 氏の文は NOSA 2.0 の別の形（*"authorized to submit"* の表明）への問いで、授権した者を自動で献呈者にする条を論じたものではない。雇用主を「入れるべきだ」という文から、雇用主が提出の事実を知らないまま献呈者になる形が受け入れられるとは言えない。1.5 §10.4 は「授権した」者に限るので、知らない雇用主は入らない。それでも、授権の有無を受け手が確かめる手段は本文に無い。(2) Perens 氏の 2 つ目の問いは、NOSA 2.0 が政府との別の取り決めを優先させたことへの批判で、ACD の 1.11 条 がそれと同じ形だと読まれうる。違いは、ACD が対象外の素材を示す約束（§10.4）を持つことだけである。(3) どの発言者も、この通の時に決める側だったとは確かめていない。

**この節が establish しないこと。** 授権した者を献呈者にする条が審査で受け入れられること。1.11 条 の除外が OSD 上の問題を生むこと。

**反映**: 1c（1.6 の変更の一覧の項 17〔累積・授権した雇用主の特許〕と項 20〔他の条件の下の寄与は ACD の下で何も受けない・答えは §10.4 の示す約束・責任は §8.2〕に向きと前例を書く・本文役へ）/ 1.6 の表の前例の列（G8 = §1.527・G6 = §1.527 と readings-2 §1.232）。

## 1.528 AI の素材のライセンスと、人格・パブリシティの権利 ——「データのライセンスでは、それらの権利が行使されないようにする必要がある」（Sado 氏 2024-09・参加者）と「著作権以外の条の評価には学びが要る」（Berkus 氏 2024-09）（1.6 の表の G11・G12・2026-12-04）

**方法**: 1.6 の全数の表で、採掘の「決める側の前例」の列が「未」だった束 2 の 2 行を埋める。
- **G11**: 1.5 草案の 2.5(d) の人格の約束が、*"a use of the Work or of any Result"* と 1.8 の *"directly or indirectly"* で、間接に得た Result にも及ぶ。席 B は MEDIUM と PARTLY LISTED を付け、声を録った人が、そこから学んだモデルを蒸留したモデルの合成音声に人格権を主張できない、と書いた。
- **G12**: 1.5 草案の 5.4(a) が、名の例外を *"other than under a right of privacy, publicity, or personality"* で狭めた。席 B は MEDIUM を付け、日記の著者が人格に基づく名の権利を頼れない、と書いた。
決める側の文は、言葉を変えて当てても見つからなかった。license-review と 2022〜26 の license-discuss で、publicity / personality right / right of privacy / likeness の語を、決める側の差出人に絞って当てた。当たったのは、広告への名の使用を禁じる BSD 型の条と、CC0 の FAQ の引用だけだった。AI の審査の手順の会話（2024-09・23 通）に、どの冊からも引かれていない通が 3 通在ったので、rounds/ に置いた。

| 発言 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| [*"For example, Creative Commons licenses specify the waiver of moral rights, publicity rights, privacy rights, etc., so..  with data licenses, it will be necessary to ensure that these rights are not exercised."*](rounds/2024-09-license-review-ai-process-sado-publicity-data-licenses-observed.txt#L29-L31) | Shuji Sado 氏 2024-09-08（Open Source Group Japan 会長・決める側ではない） | AI のデータのライセンスでは、人格権・パブリシティ・プライバシーの権利が行使されないことを確かめる必要がある |
| [*"some training data might include publicity rights or other such rights. If these rights are not addressed in the license, it will be challenging to ensure free use."*](rounds/2024-09-license-review-ai-process-sado-training-data-publicity-observed.txt#L47-L50) | Sado 氏 2024-09-09（同じ会話） | Sado 氏は学習データに関係するパブリシティ等の権利が自由な利用を難しくしうると指摘した。ACD-1.4 §5.2(d) の献呈者自身の不行使と、§11.4 が扱う第三者の肖像・声などについて必要になる許可は区別する。献呈者は第三者に代わってその許可を与えられない |
| [*"the license eval on this list has been within the framework of copyright law.  I suspect that I lot of us would need some education on how to evaluate non-copyright terms; I know that I will."*](rounds/2024-09-license-review-ai-process-berkus-non-copyright-education-observed.txt#L26-L28) | Josh Berkus 氏 2024-09-09（同じ会話。この時の役はこの節では確かめていない） | Berkus 氏は、それまでのリストのライセンスの評価はすべて（原文は *"To date, all of"* で始まる）著作権法の枠組みの中だったと振り返り、自分には著作権以外の条項の評価について学習が必要だと述べた。他の参加者については推測であり、委員会全体の審査能力や権限を評価した発言ではない |

**ACD への当て。** (1) **G11・G12 の向き（1.6 の一覧へ）**: 1.5 が、人格の約束を Result と間接の受け手に広げ、名の例外から人格の権利を外したのは、Sado 氏の「データのライセンスでは、それらの権利が行使されないようにする」の向きである。受け手の自由な利用を守る側に動いた。1.6 の一覧の項 4・9・10・13 には、この向きと、個人の側の費用（席 B: 声の録音を出した人・日記の著者）を両方書く。費用の側の答えは 1.5 の 6.3（虚偽の推薦・表示の除外）で、どこまで残るかも書く。(2) **B8**: 委員長（当時）の Chestek 氏は同じ会話で、委員会は著作権以外の条を評価できると書いた（`board-decisions.md` §2g・B8）。Berkus 氏の文は、その評価に学びが要ると認めた側である。ACD の人格の条は、審査者に「新しい種類の条」として読まれうる。

**逆側。** (1) Sado 氏は決める側ではなく、文は AI の審査の手順を論じた会話の中の一般論で、ACD の形を支持したものではない。(2) Chestek 氏は 2026-06-23 に、人格権の条を足すことを *"mission creep"* と名指した（B8 の行）。ライセンスが人格の権利に手を伸ばすこと自体が、範囲の外と読まれうる。2024 年の Sado 氏の文より新しく、決める側の文である。(3) 人格・パブリシティの権利は、多くの法域で放棄や不行使の約束に限りがある。2.5(d) の約束が効かない所では、Sado 氏の言う「自由な利用」は本文では守れない（`ACD-1.0.jurisdictions.md`）。(4) 席 B が挙げた個人の費用は、1.5 の一覧に書かれていない（PARTLY LISTED）。

**この節が establish しないこと。** 1.5 の広げ方が審査で受け入れられること。Sado 氏の文が OSI の立場であること。

**反映**: 1c（1.6 の変更の一覧の項 4・9・10・13 に、人格の約束を Result と間接に広げた向き・名の例外の狭まり・個人の費用・6.3 の除外を書く・本文役へ）/ B8（Sado 氏 2024-09 を支えの側、Chestek 氏 2026-06-23 の mission creep を逆側に並べる・ドシエ役へ）/ 1.6 の表の前例の列（G11・G12 = 0〔決める側〕・参加者の文は §1.528）。

## 1.529 名を広告・宣伝に使わない義務は、承認済みのライセンスがよく持つ形 ——「この種の制限はよくある」（Smith 氏 2025-04）と W3C のライセンス（2024-08 に「新しいライセンスではない」と扱われた）（errata E87・1.6 の表の束 2・2026-12-04）

**方法**: 1.6 の全数の表で、採掘の「決める側の前例」の列が「未」だった束 2 の E87 を埋める。E87 の中身は次のとおり。1.4 の §5.2(b)（1.5 では 5.1）は、献呈者が契約・利用規約などの付随の手段で、本文が課さない義務を課さないと約束する。そこには、虚偽の表示をしない義務の例外が無い。だから、プロジェクトの利用規約にふつうに書かれる「我々が書いた・推薦したと言わない」の 1 行が、この約束を破る（`ACD-1.0.errata-2.md` の E87）。1.6 の表は「検討して残す」としている。決める側が、名を広告・宣伝に使わない義務をどう扱ったかを探した。

| 発言・本文 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| WordNet の *"may not be used in advertising or publicity"* の語について [*"is the important qualifier. Standard copyright notice with the code isn't really that."*](rounds/2025-04-license-review-wordnet-smith-advertising-publicity-common-observed.txt#L22-L23)、その脚注で [*"this sort of limitation is pretty common, a la BSD-4."*](rounds/2025-04-license-review-wordnet-smith-advertising-publicity-common-observed.txt#L25-L25) | McCoy Smith 氏 2025-04-30（license-review・WordNet の legacy の提案・当時は OSI の理事で委員長ではない。同じ日の先の通で、理事の立場での発言ではないと断っている・2026-06 の時点の委員長） | Smith 氏は advertising or publicity という限定が重要で、コードに通常の著作権表示を添えることはそれに当たらないと説明した。「よくある」はこの種の広告利用制限への所感で、表示を単に保存することまで制限する趣旨ではない |
| W3C Software and Document license の [*"The name and trademarks of copyright holders may NOT be used in"*](rounds/1999-2024-license-review-w3c-software-license-observed-6of7.txt#L694-L694) *"advertising or publicity pertaining to the work without specific, written prior permission."*（Chestek 氏 2024-08-12 の委員会の勧告に付いた本文） | 承認済みの W3C のライセンス。2023 年版は委員会の勧告を受けて、理事会が [*"is not a new license"*](rounds/1999-2024-license-review-w3c-software-license-observed-7of7.txt#L18-L22) と扱った（2024-08-16） | 承認済みのライセンス自身が、名を広告・宣伝に使うことに条件を課す。W3C の条項は、当該作品に関する広告・宣伝に著作権者の名称や商標を使うには、具体的な書面による事前許可を要すると定める。許可を得た利用も一律に禁じる条項ではない |

**ACD への当て。** (1) **E87 の向き（1.6 の試作の種・本文役と合議へ）**: 承認済みのライセンス（BSD-3-Clause の第 3 条・W3C）は、名を推薦・宣伝に使わない義務を、ライセンスそのものに書く。BSD-3-Clause の第 3 条の語は *"Neither the name of the copyright holder nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission"* で、`AS-OF-INSTRUMENTS.md` の行が SPDX の本文から 2026-09-09 に取った（`comparison.md` §1.7）。W3C の語は上の表の写しに在る。今の委員長は、その種の制限を「よくある」と書いた。ACD は本文でその義務を課さない（課さないのは ACD の設計で、利用者に有利な向き）。それでも 1.5 の 5.1 は、献呈者が付随の利用規約で同じ 1 行を課すことまで禁じる。採用者がふつうに書く行で約束を破る形は、採用の費用になる（B2）。1.6 では、5.1 に「虚偽の表示をしない（推薦・著作を装わない）という消極の義務」の例外を足す案を、試作に起こせる。E87 の訂正案（*"a negative obligation only"*）と同じ形である。(2) **1.6 の変更の一覧**: 足すなら、受け手の自由を狭めるのではなく、献呈者の約束を狭める変更だと書く。

**逆側。** (1) 1.5 の 6.3 は *"Sections 2.5(c), 2.5(d), and 2.6 do not extend to a false representation that the Dedicator authored, endorsed, approved, sponsored, or is associated with a work"* と書く。推薦を装う虚偽の表示に対する法の上の請求は、約束の外で献呈者に残る。だから、BSD-3・W3C との差は「推薦の偽装を止められるか」ではなく「契約の上の義務として課せるか」だけである。止める手段（6.3 の下の法の請求）は残る（統合の指摘）。差を大きく見せない。(2) Smith 氏の文は WordNet を legacy として承認するかの議論の中の 1 文で、ACD の約束を論じたものではない。*"a la BSD-4"* の BSD-4-Clause は、承認されていない版である。(3) 例外を足すと、「虚偽の表示」の外まで義務を広げる利用規約を、献呈者が例外の名で書く余地が生まれうる。E87 の訂正案が「消極の義務だけ」と限るのは、そのためである。

**この節が establish しないこと。** 5.1 の今の形が審査で退けられること。例外を足すことが承認に要ること。

**反映**: 1c（1.6 草案の 5.1 に、虚偽の表示をしない消極の義務の例外を足す試作の種・E87 の訂正案の形・本文役と合議へ）/ errata E87（前例の材料をこの節に足す・Status は本文が決める）/ 1.6 の表の前例の列（E87 = §1.529）。

## 1.530 「明示されていない権利は与えない」の条と、書き漏らした権利 —— データベース権や特許に触れていないことへの Piana 氏の批判（2023-01・MAPOD4D）（1.6 の表の G14 / T180・G3 / T176・2026-12-04）

**方法**: 1.6 の全数の表で、採掘の「決める側の前例」の列が「未」だった束 3 の G14 を埋める。G14 の中身: 1.4 の §7.2 は *"You may extract and re-utilise the whole or any substantial part of the contents of the Work, repeatedly and systematically, without limit and without condition"* と書いていた。1.5 草案の 2.2 では、許諾の動詞の列に *"extract, re-utilise"* が残るだけになった。席 B は LOW と NOT LISTED を付け、データベース権の承継者が「重要でない部分の反復かつ系統的な抽出は明示に入っていない」と主張しうる、と書いた（errata E105）。§6.1（1.5 の番号）は *"This Dedication gives nothing by implication beyond what its words give."* と書くので（G3）、明示の語が何を拾うかの重みが増す。決める側が、残余を与えない条と、書き漏らした権利の組み合わせを論じた文を探した。

| 発言 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| MAPOD4D の条 *"Any right not specifically expressed in this license is not granted to the licensee."* について、[*"The only rights the license mentions are under Copyright (including moral rights, which are incidentally not subject to license). There is no mention of other controlled rights necessary to use of the software, such as database rights or patents."*](rounds/2023-01-license-review-mapod4d-piana-other-rights-not-granted-observed.txt#L56-L56) | Carlo Piana 氏 2023-01-16（license-review・MAPOD4D・理事） | 残余を与えない条を置くなら、使うのに要る他の権利（データベース権・特許）を明示に与えていなければ、受け手は危うい |

**ACD への当て。** (1) **G14 / T180（1.6 の試作の種・本文役と合議へ）**: 1.5 は 6.1 で黙示の付与を排し、2.2 で「全ての Covered Rights」（1.5 の 1.6 条の定義はデータベース権を含む）と *extract, re-utilise* を与える。Piana 氏の批判の的（データベース権に全く触れない形）には当たらない。ただし、EU のデータベース権の「重要でない部分の反復かつ系統的な抽出」の規則に当たる語（1.4 §7.2 の *repeatedly and systematically, without limit*）が消えたので、席 B の主張の余地が 6.1 と並ぶと残る。1.6 では、2.2 の *extract, re-utilise* の後に、1.4 の語を戻す案（例 *"extract and re-utilise any part of its contents, repeatedly and systematically"*・+5 語前後）を試作に起こせる。語数の費用は小さく、席 B の主張を本文で閉じる。(2) **G3 / T176 の関連**: 6.1 の形は、承認済みの BSD+Patent・EPL-2.0 が持つ（readings-6 §1.466 の支え）。Piana 氏の文は、その形が受け入れられるのは明示の付与が書き漏らしを持たないときだ、という条件の側を示す。だから 6.1 を残すなら、明示の付与（2.2・2.3）の書き漏らしを先に閉じる順になる。G14 を直すことが、G3 の 6.1 を残す理由を強める。

**逆側。** (1) Piana 氏の文は、データベース権や特許に一言も触れないライセンスへの批判で、ACD 1.5 はどちらも明示に与える。席 B の主張は「語が足りない」という細い余地の話で、Piana 氏の文は直接には当たらない。(2) *extract, re-utilise* と「全ての Covered Rights の行使」で、反復かつ系統的な抽出も既に入るという読みが自然で、戻すのは重ね言いだ、という本文の立場（1.5 の縮約で外した理由）もありうる。(3) 語を戻すと、1.5 の「同じことを 1 度だけ言う」方針（議題 68 の 1.5 の説明）と食い違うように見えうる。

**この節が establish しないこと。** 1.5 の 2.2 の形で、反復かつ系統的な抽出が許諾に入らないこと。6.1 が審査で退けられること。

**反映**: 1c（1.6 草案の 2.2 に *repeatedly and systematically* を戻す T180 の種・G3 / T176 の 6.1 は明示の付与の書き漏らしを閉じてから残す順・本文役と合議へ）/ errata E105（前例の材料・Status は本文が決める）/ 1.6 の表の前例の列（G14 = §1.530・G3 の関連に §1.530）。

## 1.531 「提案を十分に練り、意味のある審査の準備ができたと確信してから戻せ」—— 行動規範の改定を予告した Vidal 氏が、版と投稿を重ねた提出者に書いたこと（2026-06-23・Linkumori）（1.6 / 1.7 をいつ出すか・2026-12-04）

**方法**: オーナーは 2026-12-04 に、改善を重ねた 1.6 か 1.7 を、Nick Vidal 氏が 2026-09-09 に予告した行動規範の改定の後に出す、と依頼した。その Vidal 氏（opensource.org の差出人・2026-09-09 の *"AI-generated emails"* の通知と同じ）が、提出の時期と形について書いた文を探した。Vidal 氏の通はアーカイブ全体で 13 通（§1.522 の後の採掘で全数を当てた）。このうち、提出者への求めを書いたのは、2026-06-23 の Linkumori の会話への 1 通だけだった。どの冊にも引かれていなかったので、rounds/ に置いた。同じ会話の Chestek 氏の 2 通（*"excessively wordy"* と *"Please do not ask for review until you have finalized your work."*）は、`objection-map.md` と readings-7 §1.481 の表が既に引いている。

| 発言 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| [*"As has been suggested by members of both license-review and license-discuss, as well as in private feedback, please respect both the community's time and the license review process"*](rounds/2026-06-license-discuss-linkumori-vidal-thoroughly-developed-observed.txt#L36-L38) | Nick Vidal 氏 2026-06-23（license-discuss・Linkumori・opensource.org の差出人。2026-09-09 の通知は同じ差出人から *"OSI Moderators"* の署名で出ており、moderator の側の人と確かめた形で書く —— 議事録の名簿の外の役なので、日付は 2026-09-09） | 審査の手順とコミュニティの時間を尊重せよ |
| [*"If the review process is not being properly understood and followed, it is difficult to expect the community to invest their time in a new submission. I encourage you to bring the license back for discussion only once you have thoroughly developed the proposal and are confident it is ready for meaningful review."*](rounds/2026-06-license-discuss-linkumori-vidal-thoroughly-developed-observed.txt#L39-L43) | 同じ通 | 提案を十分に練り、意味のある審査の準備ができたと確信してから戻せ |

**ACD への当て。** (1) **出す時期と形（計画・B14）**: オーナーの計画（改善を重ねた 1.6 か 1.7 を 1 度で出す）は、Vidal 氏の「十分に練ってから戻せ」の向きである。1.5 を出さず、門の読みと前例の列で 1.6 を練ってから出す順は、この文に合う。計画の段 6b（確定した版の新しい語を `license-discuss` に 30 日置いてから出す・`SUBMISSION-MATERIALS.md` §0 の 1・`OSI-APPROVAL-PLAN.md` §4）とも直接に当たる。6b で list へ出すのは「確定した 1.6 か 1.7 の差」の 1 回で、束ごと・試作ごとの途中の語は出さない、の支えになる（統合の指摘）。〔**2026-12-23 補い**: 出す版は 1.7 か 1.8（議題 136・例外は統合の条件 (c)）。当ての向きは同じ。逆側: 凍結した版が 1 つ増え、against-2 #320・#332 に当たる〕(2) **出す前に揃えるもの**: Vidal 氏が名指したのは *review process* の理解と遵守で、OSI の審査の手順の頁（`rounds/` の snapshot と `review-rules.md`）を出す日に読み直すことが、同じ人の求めに当たる（議題 55 の「出す日に材料の SPDX の文を読み直す」と同じ形）。(3) **CoC の改定との関係**: 改定を予告した人と、この求めを書いた人が同じなので、改定の中身も「コミュニティの時間」と「手順の遵守」の向きに沿う見込みがある。ただし、改定の中身は未公開である（§1.522 の後の見張り）。

**逆側。** (1) この通は、短い期間に版と投稿を重ねた提出者への叱責である。ACD の側も 1.0〜1.5 の版を重ね、`license-discuss` への投稿のうち少なくとも 3 通が moderation で拒否された（`FROZEN.md` の POSTING-NOTE）。審査者からは、同じ型と読まれうる。段 6b の投稿そのものも、1.0 の投稿と moderation の拒否の記録の後なので、「また来た」と読まれうる。(2) *"private feedback"* は、公開の記録に無い意見があることを示す。我々には読めない。(3) この通には役の署名が無い。moderator の側と書くのは、同じ差出人の 2026-09-09 の通知の署名（*"OSI Moderators"*）に依る。議事録の名簿の外の役で、06-23 の時点の役は確かめていない。

**この節が establish しないこと。** 1.6 か 1.7 を出せば受け入れられること。CoC の改定がこの文の向きになること。

**反映**: B14（出す時期と形の支えと、版を重ねる型への叱責の逆側・ドシエ役へ）/ `OSI-APPROVAL-PLAN.md` の §3.8 の 5（出す日に審査の手順の頁を読み直す 1 行の候補・採掘の冊・確定の PR の後に）/ 1.6 の表の VII（オーナーの言うルール改定・本文役へ）。

## 1.532 束 1 の比べ読みで新しく出た差 5 つの前例 —— 関係する人の請求、取り込まれなかった提出、後の排他的ライセンシーの起点、「失わない」の明文、報酬の権利（議題 77・2026-12-04）

**方法**: 議題 77 は、束ごとの比べ読み（not-a-gate）で出た差に、同じ日に前例を当てると決めた。束 1 の比べ読み（席 A = opus、席 B = fable・2026-12-04 13:26 UTC 起動・結果は統合の記録）で、前例の列がまだ当たっていなかった差は 5 つだった。それぞれに、決める側の文・承認の記録・承認済みのライセンスの本文を当てた。窓は `license-review` と `license-discuss` の 2000〜2026 年（`~/osi-archive-cache`・12 月は 09:33 UTC の写し）と、冊（readings・precedents・jurisdictions・QUESTIONS-FOR-COUNSEL）。「0」は、下に書いた語と窓で見つからなかったという意味である。

| 差（席・重さ） | 前例 | 向き |
| :-- | :-- | :-- |
| (1) 2.5(d) の末文が、献呈者が支配する人の請求（後見人として支配する子の請求・支配する関係会社の請求）に届き、6.1・6.4 と食い違う（席 B・HIGH・PARTLY LISTED） | 関係する人へ広く届く文について、McCoy Smith 氏（のちの委員長）2020-01-01、Mulan PSL の審査: [*"would cover a non-exclusive licensee of a general corporate patent cross-license"*](rounds/2020-01-license-review-mulan-psl-smith-party-bare-license-observed.txt#L72-L72)、そして OSD には反しないが [*"it likely means that many entities will not wish to use the license"*](rounds/2020-01-license-review-mulan-psl-smith-party-bare-license-observed.txt#L72-L72)（理由は [*"as any contractual relation it enters into with other entities that could be characterized as agency or assignment"*](rounds/2020-01-license-review-mulan-psl-smith-party-bare-license-observed.txt#L72-L72) …）。同じ審査の Mulan PSL v2 は [*"Legal Entity means the entity making a Contribution and all its Affiliates."*](rounds/2019-12-license-review-mulan-psl-v2-chinese-prevails-observed.txt#L462-L462) と定め、理事会は 2020-02-14 に [*"approved the Mulan PSL License v2. The votes was 9 in favor"*](rounds/2012-to-2020-license-review-need-and-proliferation-categories-cited-observed.txt#L130-L130) と告げた（Chestek 氏）。後見人として支配する人の請求に約束が届くことを論じた決める側の文は 0（語: *owned or controlled* / *holds or controls* / *its affiliates* / *bind its affiliates* / *parent company*・`license-review` の全期間） | 承認済みのライセンスには、与える側の範囲を関係会社まで定義で広げたもの（Mulan PSL v2）が在る —— 関係会社に届くこと自体は承認の妨げではなかった。不利: Smith 氏は、特許の許諾が終わる条の括弧書き（*agent, patent licensee or assignee*）に限定が無いことを [*"potentially highly problematic"*](rounds/2020-01-license-review-mulan-psl-smith-party-bare-license-observed.txt#L72-L72) とし、狭い意図なら明確にするよう勧めた。そこまで広く意図したのなら、OSD には反しないと思うが、**使う人が減る**（B2）だろうと書いた。そして Mulan は関係会社を「与える側の定義」に入れたのであって、他人の請求を約束で止めたのではない |
| (2) 寄与者の許諾が、取り込まれなかった（却下された）提出にも届き、寄与者が後に得た特許も数える（席 A・HIGH・LISTED だが言い切らない） | 承認済みの Apache-2.0 は、寄与者を取り込まれた提出の側に限る: [*"on behalf of whom a Contribution has been received by Licensor and subsequently incorporated within the Work"*](rounds/2026-12-09-approved-licences-contributor-origin-on-behalf-spdx-snapshot.txt#L23-L23)。2023 年に承認された Open Logistics License 1.3 も同じ形: [*"on whose behalf the Licensor(s) receive(s) any Contribution subsequently incorporated into the Subject Matter of the License."*](rounds/2022-04-license-review-open-logistics-license-observed-13of15.txt#L281-L282)。後に得た特許は、承認済みの Mulan PSL v2 が [*"owned or controlled by such Contributor now or in future"*](rounds/2019-12-license-review-mulan-psl-v2-chinese-prevails-observed.txt#L474-L474) と書く。Smith 氏は同じ句の英語の形だけを直すよう勧め（Eclipse の文を使え）、*now or in future* には触れていない（[L54 の後](rounds/2020-01-license-review-mulan-psl-smith-party-bare-license-observed.txt#L54-L54)）。合併と後の取得は §1.525、組み合わせの時点は §1.524。取り込まれなかった提出を論じた決める側の文は 0（語: *rejected / not accepted / never accepted / declined + contribution / patch / submission* と *whether or not accepted*） | 後に得た特許を数える形には、承認の記録が在る（Mulan PSL v2）。**取り込まれなかった提出に寄与者の許諾が届く形には、承認済みの最も広く使われる形（Apache-2.0）が反対の線を引いている** —— 寄与者の弁護士は、Apache より重いと読む |
| (3) 7.2(b) の *later* が何から数えるかを言わない —— 適用の前に譲渡し、献呈者に許諾の権利を残した持ち主は約束の外（席 A・PARTLY LISTED） | 排他的ライセンシーをどこまで縛るかは §1.526（OWFa 3.1.3・Rosen 氏 2013・Smith 氏 2020-01・英国 s.101・日本 112 条）。適用より前の譲渡・排他的ライセンスを論じた決める側の文は 0（語: *prior assignment / prior exclusive licen* / *already assigned / already exclusively licensed* / *assigned the copyright before*・`license-review` の全期間。2026-12-04 の後の当てで `license-discuss` の全期間へ広げても 0） | 前例は「誰を縛るか」までで、「いつから数えるか」には無い。起点は本文の語で決めるしかない |
| (4) 1.4 §2.3 の「何をしても、しなくても許しを失わない」の明文が落ちた（席 A・LOW・NOT LISTED） | MIT-I の審査（`review-precedents.md` §1.47）: 元委員長の Chestek 氏 2025-08-15 は、許諾が撤回できないことは *perpetual* と *irrevocable* の語を入れれば足りるとし、MIT は撤回不能と言わないので終了しうると書いた。その時の委員長の Berkus 氏（在任は 2025-03〜2026-02・`_lib_dossier.CHAIR_TERMS`）は明記を「少し冗長」とし、撤回の実例は無いと書いた（`review-readings-2.md` §1.260）。委員会は MIT-I を 2025-12-19 に取り下げた（`board-decisions.md`・理由は議事録に無い） | 元委員長が「足りる」と名指した語は 1.6 草案に残り、その時の委員長は明記そのものを冗長とした（下の段）。失う道を塞ぐ明文が無いことを論じた決める側の文は 0 |
| (5) 1.5-26 の一覧は片側 —— 1.4 §3.2 が届いた賦課金・報酬の権利のうち、Covered Rights でないものを 1.6 は外しうる（席 A・一覧の不正確） | 決める側の文は 0（語: *levies / levy / collecting societ / remuneration right*・両 list の 2000〜2026 年。当たったのは 2019-03 の CAL の公衆送信をめぐる Ingo 氏と Lindberg 氏の 2 通で、集中管理団体が公衆の上演の使用料を取る、という話。報酬の権利の放棄の話ではない）。法の材料は冊に在る: 指令 2006/115/EC の 5 条（貸与の報酬は放棄できない）と 6 条（公貸権）（`ACD-1.0.jurisdictions.md` の 1.0 §3.2 の段）、ドイツの実演家と 79b 条（`QUESTIONS-FOR-COUNSEL-LAW.md`） | 前例は無く、法の層が先に決める（放棄できない報酬の権利は、どの版の語でも残る）。一覧の不正確は、本文でなく一覧の語で直せる |

**1.6 草案の文（(1)・(4)・(5) の当て）。** 1.6 草案の §2.5(d) の末文は *"Paragraph (d) reaches only a claim that the Dedicator holds or controls, or that another person holds through the Dedicator."*、§6.1 は *"This Dedication affects no right held by a person other than the Dedicator, except as Section 7.2 states"*、§6.4 は *"any permission that law requires is not the Dedicator's to give"* と書く。約束は献呈者の振る舞いを縛るので、他人の権利そのものを動かさない、と読めば食い違いは解ける。ただしその読みは本文に書かれていない —— 席 B の差はそこを突く。撤回不能の語は、1.6 草案の §2.1 *"irrevocably surrenders"*、§2.4 *"irrevocable, perpetual"*、§7.1 *"This Dedication is made irrevocably."* に残る。報酬の権利は、1.6 草案の §2.1 *"any right under the Covered Rights to compensation, remuneration, levy, or royalty"* で、§1.6 の Covered Rights（*"every right in the Work"*）の内に限られる。

**1.4 の文（(4)・(5) の比べる元）。** 1.4 の §2.3 は *"nothing You do or fail to do can cause You to lose one"*、§3.2 は報酬の権利を *"arising from any use of the Work"* の範囲で含めていた。

**ACD への当て。** (1) **(2) の取り込まれなかった提出は、本文役へ渡す 1.6 の種**: Apache-2.0 と Open Logistics License は、寄与者の側の許諾を「取り込まれた」提出に限る。1.6 草案は提出だけで献呈者にする（§10.4）ので、寄与者の負担は Apache より重い。限定を足すか（例えば「取り込まれた」の要件）、足さずに一覧で言い切るかは本文役と合議。足すと、§1.11 の除外（他の条件の場）との関係と、取り込みの時点を決める語が要る。(2) **(1) は一覧で言い切る候補**: 約束が献呈者の振る舞いだけを縛り、他人の権利を動かさないことを一覧の 1.6-N に書く。Smith 氏の 2020 年の文は、広く届く文を「使う人が減る」問いとして読むので、B2 の側に記録する。(3) **(3)〜(5) は前例が無い**ので、決め手は本文の語と法の層。(5) は一覧の 1.5-26 の語を「Covered Rights の内の報酬の権利だけ」と直す候補。

**逆側。** (1) Mulan PSL v2 の承認は、関係会社を与える側の定義に入れた形の承認で、他人の請求を約束で止める形の承認ではない —— (1) の差を支える前例として使えば盛りすぎになる。(2) Apache の線は「寄与者」の定義の線で、ACD の献呈は寄与者でない人（提出だけの人）にも許諾を与えさせる別の設計である。Apache より重いことは、受け手には有利で、寄与者には不利 —— どちらの側から読むかで向きが変わる。(3) 0 と書いた所は、語と窓が狭い。とくに (3) と (5) は法律家の問いで、list に論じられていないことは、論点が無いことを意味しない。(4) Smith 氏は 2020 年の時点では委員長ではなく（委員長の在任は 2026-01 から・`_lib_dossier.CHAIR_TERMS`）、2020-12-18 の議事録の理事の名簿にも名が無い（`review-readings-7.md` の OIN の行）。委員会での役は確かめていない —— 2020-01 の文は、決める側の文としては弱い。

**この節が establish しないこと。** (1)〜(5) のどれかで審査が止まること、止まらないこと。Apache の線が承認の要件であること。

**反映**: 1c（(2) の取り込まれなかった提出の限定と (1) の言い切り・本文役の合議へ）/ 1.6 の一覧の 1.5-26 の語（(5)・本文役へ）/ B2（Smith 氏 2020-01 の「使う人が減る」・ドシエ役へ）/ 1.6 の表の前例の列（(1)〜(5)・統合へ）。

## 1.533 組み合わせの特許の許諾を何で限るか —— 承認済みの線は「取り込み」（Apache 型）と「寄与者自身が加えた時点」（CPL・BSD+Patent・MPL 型）の 2 つで、却下された寄与に課す明文は無い（1.6 の試作 T188・2026-12-04）

**方法**: 束 1 の比べ読みの席 A は、寄与者の特許の許諾が、取り込まれなかった（却下された）提出にも届くことを HIGH とした（§1.532 の (2)）。本文役は、提出で献呈者になるのは 1.0 から変わっていないことを確かめ、問いを「組み合わせの許諾（1.6 草案の §2.3(a)）を、取り込まれた寄与に限るか」に絞った（T188）。承認済みのライセンスの本文（`ACD-1.0.gap-census.md` の承認済み 141 本に在るもの）を、アーカイブの写しで当てた。決める側の文は、両 list の全期間の引用でない行に *contribution is / was / has been accepted / incorporated / merged*、*accepted / incorporated / merged into the project / work / codebase*、*until it is accepted*、*submitted but not* を当てた。

| 型 | 本文 | 承認 |
| :-- | :-- | :-- |
| (A) 取り込みで限る | Apache-2.0 の寄与者は [*"on behalf of whom a Contribution has been received by Licensor and subsequently incorporated within the Work"*](rounds/2026-12-09-approved-licences-contributor-origin-on-behalf-spdx-snapshot.txt#L23-L23) で、特許の許諾はこの寄与者から出る。Open Logistics License 1.3 も [*"on whose behalf the Licensor(s) receive(s) any Contribution subsequently incorporated into the Subject Matter of the License."*](rounds/2022-04-license-review-open-logistics-license-observed-13of15.txt#L281-L282) | Apache-2.0・OLFL-1.3（2023） |
| (B) 寄与者自身が加えた時点で限る | CPL 1.0: 寄与は [*"where such changes and/or additions to the Program originate from and are distributed by that particular Contributor"*](rounds/2001-01-license-discuss-cpl-ibm-text-combination-at-time-added-observed.txt#L68-L68) で、組み合わせは [*"if, at the time the Contribution is added by the Contributor, such addition of the Contribution causes such combination to be covered by the Licensed Patents"*](rounds/2001-01-license-discuss-cpl-ibm-text-combination-at-time-added-observed.txt#L81-L81)。BSD+Patent: [*"combination of their Contribution(s) with the work of authorship to which such Contribution(s) was added by such copyright holder or contributor, if, at the time the Contribution is added, such addition causes such combination to be necessarily infringed"*](rounds/2017-03-license-review-bsd-patent-smith-brackets-removed-hereafter-acquired-observed.txt#L41-L41)。起草した Smith 氏は、特許の許諾を [*"styled on the Apache/Eclipse model"*](rounds/2017-03-license-review-bsd-patent-smith-apache-eclipse-model-observed.txt#L25-L25) と書いた | CPL-1.0・BSD-2-Clause-Patent（2017） |
| (B′) 寄与者自身の頒布と、その寄与者の版で限る | MPL 2.0（写しは提出の本文を「>」付きで引くので、1 行ずつ引く）: 2.1(b) の特許の許諾は *either its* [*"Contributions or its Contributor Version."*](rounds/2011-12-license-review-mpl2-fogel-submission-text-contributor-version-observed.txt#L205-L205)、1.2 の Contributor Version は [*"means the combination of the Contributions of others (if any) used"*](rounds/2011-12-license-review-mpl2-fogel-submission-text-contributor-version-observed.txt#L115-L115) [*"by a Contributor and that particular Contributor's Contribution."*](rounds/2011-12-license-review-mpl2-fogel-submission-text-contributor-version-observed.txt#L116-L116)、2.2 の発効は [*"become effective for each Contribution on the date the Contributor first"*](rounds/2011-12-license-review-mpl2-fogel-submission-text-contributor-version-observed.txt#L210-L210) [*"distributes such Contribution."*](rounds/2011-12-license-review-mpl2-fogel-submission-text-contributor-version-observed.txt#L211-L211) | MPL-2.0（2012） |

**list の上で組み合わせの範囲を型に分けて論じた会話（参加者のみ・決める側の返信は無い）。** `license-discuss` 2023-02〜03 の "The ambiguous scope of the Apache License 2.0 patent grant"（3 通）。最初の通は、特許の許諾を [*"narrowly-scoped (i.e. applies just to the contributed code, examples:"*](rounds/2023-02-license-discuss-apache-scope-ygrex-narrow-wide-groups-observed.txt#L21-L21) EPL・BSD+Patent と、[*"widely-scoped (applies to the whole program as it existed at the time"*](rounds/2023-02-license-discuss-apache-scope-ygrex-narrow-wide-groups-observed.txt#L24-L24) GPLv3・UPL に分け、Apache の *combination* がどちらかを問うた（ygrex908・2023-02-09）。Weinstock 氏 2023-03-07 は、特許の請求の 5 つの要素を寄与が埋める場面を 3 つ立てた —— A（プロジェクトが既に 5 つを持つ）、B（4 つを持ち、寄与が最後の 1 つを足す）、C（3 つを持ち、寄与が 4 つ目を足し、後で別の人が最後を足す）（[*"Situation B: The project has 4 elements of the claim.  I make a contribution that adds the last element of the claim."*](rounds/2023-03-license-discuss-apache-scope-weinstock-situations-abc-observed.txt#L26-L26) ほか、写しの L25〜L27）。そして GPL 3.0 の Contributor Version を [*"that includes all the functionality when the Contributor has added their Contribution, but no subsequent Contributions (applies to A and B, not C)"*](rounds/2023-03-license-discuss-apache-scope-weinstock-situations-abc-observed.txt#L29-L29) と読み、EPL 2.0 の *at the time the Contribution is added* を挙げ、[*"It is not entirely clear what the Apache 2.0 language is intended to cover."*](rounds/2023-03-license-discuss-apache-scope-weinstock-situations-abc-observed.txt#L33-L33) と書いた。**1.6 の T175（2.3(a) の組み合わせを、提出の時のその material に固定する）は、この分け方では A と B に届き C に届かない形で、Weinstock 氏の GPL 3.0 の読みにそろう。EPL 2.0 の読み（B だけ）とは、C に届かない点だけがそろう**。（**2026-12-29 訂正・Claude Duet・issue 21879**: A に届くと書いたのは誤りで、有利な側への言いすぎだった。寄与者の *Work* はその人の寄与だけで〔1.3・10.4〕、2.3(a) は侵害が *Work* の中の主題から生じることを求める。A の寄与は請求の要素と関係の無い所に入るので、許諾は届かない。届くのは B だけで、GPL 3.0 より狭く、EPL 2.0 の読みにそろう。寄与が要素の 1 つを書き直す場面は割れる。`ACD-1.0.objection-map-reasoning.md` の O31。）最初の通は EPL を「狭い」側、GPLv3 を「広い」側に置き、Weinstock 氏も EPL 2.0 の文言を B だけに届くもの（[*"applies only to B, not A or C"*](rounds/2023-03-license-discuss-apache-scope-weinstock-situations-abc-observed.txt#L31-L31)）と読む —— EPL を GPL より狭い側に置く点は 2 人でそろう。

**却下された寄与に組み合わせの許諾を課す明文 = 0**（上の承認済みの本文と、アーカイブで当たった他の本文）。**決める側が、寄与者の特許の範囲を「取り込み」で限る理由を述べた文 = 0**（語は方法に書いた）。Smith 氏の *"Apache/Eclipse model"* は型の名指しで、理由ではない。

**読み。** (A) と (B) は、どちらも「プロジェクトが受け入れたか」でなく「寄与者の側の行為」に線を引くことがある。(A) は受け取って取り込んだこと、(B) は寄与者自身が加えたこと、(B′) は寄与者自身が頒布したこと。(B′) の MPL では、寄与者が自分で頒布した寄与には、プロジェクトに受け入れられなかったものも含みうる。その寄与者の Contributor Version の組み合わせまで許諾が届く。ただし、パッチを送ることが *distributes* に当たるかは、本文からは決まらない。1.6 の T175（§2.3(a) の時点を、提出の時のその material に固定する）は、(B) の型（*at the time the Contribution is added*）にそろっている。

**ACD への当て。** T188 の 2 つの形（本文役の試作）:
- (a) 取り込みで限ると、(A) にそろう。却下された寄与者の負担は Apache と同じになる。ただし「取り込み」の時点を決める語が要り、1.6 草案の §1.11 の除外（他の条件の場）との関係も整理が要る。
- (b) 変えないと、(B) に近い。ただし ACD の「提出」は (B) の「加えた」・(B′) の「頒布した」より手前の行為なので、どの承認済みの型よりも少し早く届く。この差は 1.6 の一覧で言い切る。

**逆側。** (1) gap-census の承認済み 141 本の全文には、ここで当てていない本文が在る（ECL-2.0・EPL-1.0 は写しで確かめていない。EPL-2.0 は Weinstock 氏の引用でだけ見た —— 本文の写しではない）。0 は、当てた本文と窓での 0 である。(2) 型の分け方は我々の読みで、決める側がこの 2 つを並べて論じた記録は無い。(3) CPL の写しは license-discuss への投稿で、承認された版の正本と同じ byte かは確かめていない。(4) (b) を支える材料として MPL を挙げるときは、*distributes* に当たるかが開いていることを同じ文に書く。

**この節が establish しないこと。** (a) と (b) のどちらが審査で受け入れられやすいか。「取り込み」の線が承認の要件であること。

**反映**: 1c（T188 の (a)・(b) の試作の前例の列・本文役へ）/ 1.6 の表の前例の列（T188・統合へ）/ B10（「承認済みの型と同じ形」の主張は、(A) と (B) のどちらに当たるかを分けて書く・ドシエ役へ）。

## 1.534 決める側が他の提出に向けた法的な指摘の型（全期間）と、1.6 草案への当て ——「強制できない文に頼る OSD 適合は適合しない」を物差しに（議題 81・束 L の源・2026-12-04）

**方法**: オーナーは 2026-12-04 に、人間の法的レビューが不要になるよう、法的な隙と矛盾を 5 人で事前に無くすことを依頼した（人間の法的レビューは OSI の必須要件ではない —— Chestek 氏 2024-12-18 の *"we do not require review by a lawyer, only recommend it"* と同じ向き）。議題 81 は束 L（台帳はドシエの `ACD-1.6-LEGAL-HOLES.md`）を決めた。採掘の受け持ちは、決める側が他の提出に向けた法的な指摘を型に分け、1.6 草案に当てること。両 list の全 508 か月で、census の `DECIDERS`・`DECIDER_ADDRS` の差出人の、引用でない行に型の語を当てた。行数は次のとおり（1 通に複数行が在りうる）。
- 曖昧（*ambiguous*）221
- 内部の矛盾（*contradict* ほか）98
- 強制できない（*unenforceable* ほか）96
- 広すぎる 20
- 冗長（*surplusage / superfluous*）17
- 定義の無い語 13
- 参照の誤り 3
- 法の概念の書き換え 1

下の表は、1.6 草案に当たる型と、当たらないことを確かめた型の両方である。

**物差し。** Josh Berkus 氏 2023-10-25（`license-discuss` "Evaluating the Enforceability of a License"）: [*"If the license complies with the OSD only by means of legal text that is unenforceable in a majority of the world, then it doesn't comply with the OSD."*](rounds/2023-10-license-discuss-enforceability-berkus-osd-only-by-unenforceable-text-observed.txt#L33-L35)。同じ通は、[*"We also regularly have licenses submitted that aren't written with legal advice and are so poorly drafted that they would not be enforceable anywhere at all."*](rounds/2023-10-license-discuss-enforceability-berkus-osd-only-by-unenforceable-text-observed.txt#L38-L40) とも書く。1.6 草案の答えの柱は §2.7（Independence）で、各々の放棄・許諾・約束が *"given in its own right, cumulatively, for every jurisdiction, and to the fullest extent the law permits, whether or not another is effective"*。献呈（§2.1）が効かない法域でも、許諾（§2.2）と約束（§2.5）が単独で立つ。

| 型 | 決める側の前例 | 1.6 草案への当て |
| :-- | :-- | :-- |
| 内部の矛盾（L1） | Berkus 氏 2020-03-27（OSSN）[*"For example, clauses (3) and (4) directly contradict each other, something that any drafting expert would have pointed out."*](rounds/2020-03-license-review-ossn-berkus-clauses-contradict-observed.txt#L44-L45)。Chestek 氏 2025-10-16（PUWL）[*"The document is internally contradictory."*](rounds/2025-10-license-discuss-puwl-chestek-chatgpt-statement-observed.txt#L63-L64)。Smith 氏 2025-09-22（MGB）[*"The grant itself is internally inconsistent"*](rounds/2025-09-license-review-mgb-smith-inconsistent-terminology-observed.txt#L40-L40) | **当たる 2 件**（下の段）。束 1 の比べ読みの席 B（2.5(d) と 6.1・6.4）と、1.5 の門の席 A の 25(c)（10.4 と 10.2） |
| 語の 2 つの意味（L2） | （内部の矛盾と同じ前例） | **当たる 1 件**: *controls* は §1.7 で特許の許諾の権利として定義され、2.5(d) では一般の請求に使われる。L1 の 1 件目と同じ直しで閉じる |
| 定義の無い語 | Chestek 氏 2023-12-11（Blue Oak）[*"It's not defined. A contributor is presumably the licensor, since"*](rounds/2023-11-to-2024-01-license-review-blue-oak-approval-observed.txt#L361-L361)（個人の資格の署名。同じ通は、この語の使い方を [*"unnecessarily confusing"*](rounds/2023-11-to-2024-01-license-review-blue-oak-approval-observed.txt#L366-L366) としつつ、OSD に反する読みは見当たらないと結ぶ。Blue Oak は承認された）。Zeppelin を承認しないよう勧めた委員会の理由書（Chestek 氏が委員長として 2024-02-25 に list へ送った）は、contribution が [*"is not defined, which means it might not be a derivative"*](rounds/2024-02-license-review-zeppelin-chestek-contribution-not-defined-observed.txt#L50-L50) で、OSD 9 に反しうるとした | **当たらない**: 1.6 草案の大文字の語を §1 の定義と突き合わせ、定義の無い語は 0（単数形の Covered Right・Patent Claim だけ）。Contribution は §1.11 が定義する。全数の確かめは機械層の道具で |
| 冗長 | Smith 氏 2025-08-14（MIT-I）[*"Since the license already says it is irrevocable, saying the copyright"*](rounds/2025-08-license-review-mit-i-smith-may-not-revoke-surplusage-observed.txt#L31-L31) 権利者は撤回してはならないと言うのは冗長だ、と続く。Chestek 氏 2025-08-15 [*"in the new paragraph is surplusage, circular or just a bad idea; so all"*](rounds/2025-08-license-review-mit-i-chestek-surplusage-circular-perpetual-irrevocable-observed.txt#L24-L24)。Chestek 氏 2025-10-06（PUWL）は「法の許す限り」の句について [*"surplusage too; it goes without saying that's the extent to which it can"*](rounds/2025-10-license-discuss-puwl-chestek-fullest-extent-surplusage-observed.txt#L43-L43) | **一部当たる**: 「法の許す限り」は 3 か所（§2.7・§7.2 柱書・§8.2）。撤回不能は 3 か所（§2.1・§2.4・§7.1）。1.4 §2.2 の第 2 文（撤回する力が無いことの言い直し）を落としたのは、Smith 氏の線にそろう（T180）。逆側: Chestek 氏 2023-02-18 は、免れられない責任を「法が求める場合を除き」で切り出すのが米国の書き方だとし、外すと悪くなると書いた（`review-readings-2.md` §1.258）—— §8.2 の句は残す理由がある |
| 強制できない条件 | Berkus 氏 2024-01-29（SADL・出力に表示を求める条件つきの AI/ML の許諾）[*"The AI/ML permission clause is interesting, but likely unenforceable."*](rounds/2024-01-license-discuss-sadl-berkus-ai-ml-clause-unenforceable-version-authority-observed.txt#L37-L37) | **当たらない（有利）**: 1.6 草案の §4.1 は *"This Dedication imposes no condition, obligation, or restriction upon You in respect of the Work or of any Result"* —— 強制の問いが立つ条件を持たない |
| 法の概念の書き換え | Piana 氏 2026-11-30（FL-Copyleft）[*"You cannot decide what a derivative is, you can control if the copyleft scope of the license extends to all or some of them."*](rounds/2026-11-license-discuss-fl-copyleft-piana-personal-capacity-observed.txt#L35-L35)。Smith 氏 2024-12-18（PBZC・公有の概念・`review-precedents.md` §1.46） | **1 件を本文へ**: §2.1 は公有化を *"in each jurisdiction that gives effect to such an act"* と法に委ねるので当たらない。§2.3(b) の *"does not by itself show that a feature was learned or extracted from it"* は、許諾の範囲を決める文として書かれている。ただし因果の証明の評価を本文で決める形に近い（T142 と同じ型）—— 本文役は T193 で、範囲の文へ書き直す形 (a) *"A feature is not learned or extracted from the Work merely because the Work was processed, or was the starting point for what was made."* を推す |
| 版の権威 | Berkus 氏 2024-01-29 [*"requires that their be an authority to determine what is an official"*](rounds/2024-01-license-discuss-sadl-berkus-ai-ml-clause-unenforceable-version-authority-observed.txt#L41-L41) SADL の *"3.0 or later"* を使う条についての文で、その条がある以上、正式な版を決める権威が要り、それを本文に書く必要がある、という指摘（ACD-1.6 に「以降の版」の条は無い） | **閉じている（有利）**: 1.6 草案は §10.5(c)・§10.6 で Steward を本文に置く |

**当たる 2 件の直しの案（本文役へ送った）。**
- (1) 1.6 草案の §2.5(d) の末文 *"Paragraph (d) reaches only a claim that the Dedicator holds or controls, or that another person holds through the Dedicator."*
  - 直し（採掘の案）: *or controls* を消す。本文役の試作 T187 は、別の形 (vi′)（§1.7 の control の定義を請求と権利に開く）を推す。
  - 理由: 支配する人の請求は、柱書の *"not to authorise or assist any other person to assert or exercise"* が献呈者の振る舞いとして止める。だから他人の権利は動かさず、§6.1 の *"This Dedication affects no right held by a person other than the Dedicator, except as Section 7.2 states"* とそろう。
- (2) 1.6 草案の §10.4 の *"each person on whose authority, the submitter's own included, it is submitted"* と、§10.2 の *"Neither passing on or recording another person's notice with the material it applies to, nor mentioning this Dedication, applies it to anything unless done to apply it."*
  - 直し: 1.5 の `ACD-1.5-EFFECT-DIFF.md` の N5 が出した語（*", other than material passed on with another person's notice,"*）を §10.4 に足す。

**ついでに閉じたもの（束 1 の比べ読みの (4)）。** 席 A が「落ちた」とした 1.4 の §2.3 の *"nothing You do or fail to do can cause You to lose one"* の働きは、1.6 草案の §4.1 の第 2 文 *"No permission given here terminates or narrows, under this Dedication, for any reason, including litigation by You against anyone."* が持つ。語は落ちたが、働きは落ちていない。1.6 の一覧で言い切れる。

**ACD への当て。** 物差し（Berkus 氏 2023-10-25）への答えは、条件が無いこと（§4.1）と、3 つの足場が互いに独立に立つこと（§2.7）である。束 L で閉じるべき穴として残るのは次の 3 つ。
- 内部の矛盾の 2 件（直しの案あり）。
- 冗長の 3 か所の「法の許す限り」のうち、§2.7 と §7.2 の要否（本文役）。
- 法域で効かない箇所（L4）: 人格権（§2.5(c)・§2.6）の放棄・不行使の約束・同意のどれも効かない法域で、改変する自由（OSD 3）が本文の何に頼るか（ドシエ役・jurisdictions の人格権の段）。

**逆側。** (1) 型の語の当て方は狭い。曖昧（221 行）は語が広く、条ごとには読んでいない。曖昧の型は、統合が起こす新しい読み（法域 × 法理の席）に当たる。(2) 物差しは Berkus 氏の個人の文で、2023-10 の時点の役は委員（委員長の在任は 2025-03〜2026-02・`_lib_dossier.CHAIR_TERMS`）。規則ではない。(3) 「当たらない」とした型も、当てたのは語と条の対応までである。法の効果の評価（強制できるか）は、法域ごとに残る —— その評価の不在は B1 のとおり開示する。(4) 冗長の前例は長さ（B3）の側の不利でもあり、1.6 草案の語数は 1.4 より少ないが、Chestek 氏の 3,888 語の物差し（`rounds/2026-06-license-discuss-linkumori-chestek-mission-creep-wordy-observed.txt`）は別に当たる。

**この節が establish しないこと。** 1.6 草案に法的な隙が無いこと。当てたのは、決める側が他の提出に向けた型の範囲である。

**反映**: 1c（§2.5(d) と §10.4 の直し・§2.3(b) の書き方・§2.7 と §7.2 の「法の許す限り」の要否・本文役へ）/ 束 L の台帳 `ACD-1.6-LEGAL-HOLES.md`（型ごとの行・ドシエ役へ）/ L4（人格権と OSD 3・ドシエ役へ）/ 1.6 の表の前例の列（束 1 の (4) は §4.1 の第 2 文が持つ・統合へ）。

§1.534 でこの文書は終わり、節 1.535 からは `ACD-1.0.review-readings-9.md` に続く（2026-12-04・§1.533・§1.534 と別の AI の訂正の束で 161,639 B になり、Check 495 の byte の advisory（160,000）を越えた。この文書の既存の節は動かしていない —— 7 つの写しの mirror が readings-8 §1.533・§1.534 を名指しているため。この冊は以後、置き換えの訂正だけにする）。
