---
file: LICENSES/ACD-1.0.review-readings-8.md
audience: OSI license-review / license-discuss participants, licence reviewers, 監査人
last-updated: 2026-11-29
reachable-via: ACD-1.0.review-readings.md
canonical-ref: LICENSES/ACD-1.0.review-readings.md / LICENSES/ACD-1.0.review-readings-7.md / LICENSES/READ-THREADS.txt / LICENSES/AS-OF.md
---

# 採掘の記録の続き（節 1.511 から）

`ACD-1.0.review-readings-7.md` が 800 行（Check 454）に届き、byte でも readings-6 を分けた上限（200,000 B）を越えていた（2026-11-29）ので、節 1.511 からの節をここへ置く。節の形・反映の欄・引用の規律は readings-7 と同じ。節番号は readings-7 の続きで、文書をまたいで重ならない（Check 500 が重複を止める）。readings-7 の既存の節は動かしていない。

## 1.511 §1.510 の物差しの割れに、理事の 3 つ目の声 ——「OSD は手段で、目的はソフトウェアの自由」「起草者の意図は外し、ライセンスの働きだけを見る」（Piana 氏 2026-08-31）、OSD の条に当たらなくても「一覧に加える要件を満たさない」（Piana 氏 2026-01-16・IDCIYMI）（B10・B2・against #130・2026-11-29）

**方法**: §1.510 と同じ 2026 年の未引用の 223 文のうち、Piana 氏（17 文）と Berkus 氏（12 文）の分を全部読み、ACD に当たる 2 通の前後を写しで開いた。どちらの通も `rounds/` に写しが在るが、下の文はドシエの md に逐語で無い（IDCIYMI の審査は against-2 と reviewer-positions §1.140 が委員会の告知の側から読んでいる）。

| 発言 | 誰が（その時の役） | 向き |
| :-- | :-- | :-- |
| *"for sure me must exclude the intent of the drafter. Only the operation of the license if *per se* it violates OSD *and/or* impairs the Software Freedom principles. OSD is a means to an end, the end is Software Freedom, that at least is my take."* | Carlo Piana 氏 2026-08-31（理事・OpenMDW の審査・`license-review`） | 両側。§1.510 の 2 つの物差しのうち、目的を自由に置く点では元委員長（Chestek 氏）の側に立つ。だが量る物を「起草者の意図」でなくライセンスの「働き」に限った —— 「一者を優位に置くように**設計された**」（Chestek 氏 08-30）より狭く、ACD の起草の経緯（AI が書いた・B14）や動機は量る物に入らない（有利）。§16.4 の Steward の名の例外は「働き」として問われうる（不利・#179） |
| *"This is a total waste of time and energy and I personally invite all submitters NOT to do that unless there are really compelling legal reasons, or proof of widespread adoption, both totally absent here."* / *"I take the view that this license does not meet the requirements for being added to the list of officially approved licenses, although per se does not seem to violate any OSD rule, at a cursory evaluation."* | Piana 氏 2026-01-16（理事・*"in his personal capacity"*・IDCIYMI-1.0 の審査） | 不利（B10・B2）。OSD の条に当たらなくても、一覧に加える要件を満たさないことがある、と理事が書いた。足りない物として「強い法的な理由」か「広い採用の証拠」を挙げた —— ACD は後者を持たず（B2）、前者を B10 の gap で示すしかない |
| *"the addition of aspirational language in legal text, especially without a clear indication that this is not legal text, is IMHO a source of potentially confusing language"* | Piana 氏 2026-01-16（同じ通） | 有利な向き。ACD-1.4 の前文は見出しで作用の条から分けられ、自分を *"not part of the operative terms"* と言う（TRIAL §6 が前文を外す案を退けた理由と同じ線）—— 「法的な文でないことの明示」を持つ |

**ACD-1.4 への当て。** Piana 氏の 2 通は、against #130（列挙できる試験を全部通っても承認は保証されない）を、理事の個人の文で裏づける —— OSD に当たらない MIT 型の提出に「一覧に加える要件を満たさない」と書いた。足りない物の名指し（強い法的な理由・広い採用）は、ACD の B10 と B2 にそのまま当たる。一方、08-31 の「起草者の意図は外し、働きだけを見る」は、審査が ACD の起草の経緯ではなく本文の働きを量る、という読みの支えになる。

**逆側。** (1) 2 通とも Piana 氏が *"my take"* / *"I personally"* / *"in his personal capacity"* と断った個人の文で、委員会や理事会の判断ではない。(2) IDCIYMI は MIT からの小さな改変で、ACD のように既存の承認済みに無い効果を主張する提出ではない —— 「強い法的な理由」を ACD が持つかは B10 の gap が立つかに掛かり、この文はそれを決めない。(3) 「意図を外す」は OpenMDW の終了の条の文脈で、起草の経緯（AI が書いたこと）を量らないとまで述べた文ではない。

**この節が establish しないこと。** ACD が「一覧に加える要件」を満たすこと、または満たさないこと。起草の経緯が審査で問われないこと。

**反映**: B10（Piana 氏 2026-01-16 の「強い法的な理由」—— gap が立つかに掛かる）/ B2（同じ文の「広い採用の証拠」）/ against #130（OSD に当たらなくても一覧に加える要件を満たさない、の理事の文）/ 入口（議題 40 の 1 文に Piana 氏の「働きだけを見る」を足すかは 7f へ）/ errata なし。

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
