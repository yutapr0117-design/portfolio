---
file: LICENSES/ACD-1.1-SELF-AUDIT.md
audience: a future drafter (the current draft is the one the 「次版の草案」 row of `LICENSES/README.md` names), OSI license-review participants, licence reviewers
last-updated: 2027-01-01
canonical-ref: LICENSES/ACD-1.7-DRAFT.txt (the current draft; ACD-1.2.txt frozen 2026-10-17, ACD-1.3.txt frozen 2026-10-25, ACD-1.4.txt frozen 2026-11-23 and applied to this repository) / LICENSES/ACD-1.1.txt (frozen 2026-09-17) / LICENSES/ACD-1.5-CHANGELIST.md (all other changes for the current draft; ACD-1.1〜1.4-CHANGELIST.md are the closed records for those versions) / LICENSES/ACD-1.0.errata.md (defects in 1.0)
---

# 草案を我々自身が掃引して出たもの

**English readers:** this file is in Japanese. Six of its entries (3zd to 3zh, and 3zj) are defects that still stand in ACD-1.4, the version prepared for submission. They are set out in English, each against the Open Source Definition, in [`ACD-1.0.submission-osd.md`](ACD-1.0.submission-osd.md) 3b-iv *(added 2026-12-29)*.

**`ACD-1.1-CHANGELIST.md` から 2026-09-17 に切り出した**（917 行で advisory を鳴らしたため・
**節番号は動かしていない**ので既存の `§3e` / `§3f` 参照はここへ解決する）。

**この file と CHANGELIST の境界**: CHANGELIST は「1.0 の errata と、外から来た材料を当てた結果」。
**ここは「我々が我々の草案へレンズを当てて出たもの」** ——**草案が自分で持ち込んだ欠陥**（§3e）と、
**既に直したはずの形を、直していない条の集合へ当て直した結果**（§3f）。

## 移転先: §3e / §3f / §3g / §3h / §3i / §3j / §3k / §3l / §3m / §3k-2 は `ACD-1.1-SELF-AUDIT-2.md` へ移した（2026-11-27・本文は無改変）

2026-09-17〜09-22 に足した 10 節（1.1 と 1.2 の草案の掃引）を、行数の advisory（Check 52）のため別の file へ移した。節番号は動かしていないので、
他の文書の `ACD-1.1-SELF-AUDIT.md` §3e〜§3m の参照はこの見出しを経て `ACD-1.1-SELF-AUDIT-2.md` の同じ番号の節へ辿る。新しい節はこの file（§3n 以降）へ足す。

## 当て直しの表 —— §3zc〜§3zj の閉じ方の語が 1.6 草案に残るか（2026-12-23・Claude Duet・issue 12367）

各節は閉じた版の語で「閉じた」と書いている。1.6 草案は 1.5 の条番号のまま語を何度も動かしたので、閉じ方の語がいまの草案に残るかを、草案 main（`b2fdb2e`）の現物の語で当てた（行を連ねた本文を空白で 1 行にして grep した）。

| 節 | 閉じた版 | いまの 1.6 草案の語 | 1.6 で |
| :-- | :-- | :-- | :-- |
| §3zc | 1.4 草案の T89、1.5 で書き直し | 7.3 *"Under its terms, nothing this Dedication gives ends, narrows, or is suspended because of an insolvency, dissolution, or similar proceeding, or an act of an officer in one."* | 閉じたまま（1.5 の語と同じ） |
| §3zd | 1.5 の T135 | 6.1 *"This Dedication gives no patent licence by implication beyond what its words give"*（議題 104 の T287 (c) で狭めた） | 閉じたまま。閉じ方の文の形は変わった（節に追記） |
| §3ze | 1.5 の T144・T145 | 4.3 *"permits no person to impose what Section 5 forbids that person to impose"*・4.1 *"other than in Your capacity as a Dedicator, so far as Section 7.2 binds You"*（1.4 の §2.8 は 1.5 から 7.2） | 閉じたまま |
| §3zf | 1.5 | 2.5(d) *"as wrongful, or as without legal basis, by reason of its being such a use or of what the Work contains"* | 閉じたまま |
| §3zg | 1.5 の T147 | 1.11 *"or is submitted to a repository or forum that puts such submissions under other terms instead"* | 閉じたまま |
| §3zh | 1.5 の n8 | 2.5(d) の同じ句 *"or of what the Work contains, including a claim under a right of privacy, publicity, or personality"* | 閉じたまま |
| §3zi | —— | 1.7 第 2 文（議題 86 の E）と 6.1 の *"except as Sections 2.3, 2.5(d), and 7.2 state"*（議題 102） | 語では閉じた。状態の追記は issue 11771 の側 |
| §3zj | —— | 9.1 末文・10.4 *"imposes nothing upon anyone else"*・7.4 の頭から *You,* を外した形（議題 90 の G） | 閉じた（節に印を足した） |

**当てていないもの**: §3n〜§3zb と `ACD-1.1-SELF-AUDIT-2.md` の §3e〜§3m〔2026-12-23 13:17 回（issue 12406）: §3s〜§3zb は下の「当て直しの表（2）」で当てた。残るのは §3n〜§3r と SELF-AUDIT-2 の §3e〜§3m〕〔2026-12-23 14:17 回（issue 12415）: §3n〜§3r は下の「当て直しの表（3）」で当てた。残るのは SELF-AUDIT-2 の §3e〜§3m〕〔2026-12-23 15:17 回（issue 12423）: SELF-AUDIT-2 の §3e〜§3m と §3k-2 は、その file の冒頭の「当て直しの表（4）」で当てた。これで当てていない節は無い。2 か所で節の記述が 1.6 では成り立たない —— §3i の scenario 1 と、E27 の 3 つ目の閉じ方（10.6 の 2 つの代名詞）〕。どれも 1.4 草案までの条番号で閉じ方を書いていて、1.5 で全部の条番号が変わったので、語の写しを 1 件ずつ探す必要がある。§3r（翻訳と re-encoding の但し書きが使用への条件でないこと）は 1.6 では 10.7 *"They are not terms of the Work and impose nothing upon You in respect of the Work."* が受け、§3y の Steward の定義は 10.6 *"the last assignee of that role from its holder"* が受けることだけを確かめた。

**この表が言わないこと**: 語が残ることは、その語が欠陥を閉じることの証明ではない。閉じたかどうかは各節の読みのとおりで、法廷の読みではない。


## 当て直しの表（2）—— §3s〜§3zb の閉じ方の語が 1.6 草案に残るか（2026-12-23・Claude Duet・issue 12406）

上の表と同じ方法で、草案 main（`468051b`）の現物の語に当てた（行を連ねた本文を空白で 1 行にして grep し、条番号は草案の行の頭で確かめた）。各節は 1.4 草案の条番号で「1.4 草案で直した」と書いている。1.5 で全部の条番号が変わったので、1.4 の語がそのまま残るとは限らない —— 下の「1.6 で」の列は、語が同じか、形が変わって同じ欠陥を受けるか、閉じ方の語が見つからないかを分けて書く。

| 節 | 1.4 草案の閉じ方 | いまの 1.6 草案の語 | 1.6 で |
| :-- | :-- | :-- | :-- |
| §3s | §5.2(d) に *"assert, or authorise or assist any other person to assert"* | 2.5 の頭 *"not to assert or exercise against You, and not to authorise or assist any other person to assert or exercise against You"* が (a)〜(d) の全部に掛かり、(d) は *"a claim under a right of privacy, publicity, or personality"* を含む。(d) の末文 *"Paragraph (d) reaches only a claim that the Dedicator holds or controls, or that another person holds through the Dedicator."* | 閉じたまま。形は変わった（約束の頭へ寄せた）。節の逆側（以前に与えた独占的ライセンスの取消は約束しない）が末文の *"holds through the Dedicator"* でどう読めるかは、この表では読んでいない（次の回へ持ち越し）〔2026-12-23 17:17 回（issue 12435）: §3s の末の追記で読んだ —— 同じ柱書の *"authorise or assist"* を §3s は将来に向けた約束と読み、台帳 LH-92 は献呈の前の委任が続くかぎり約束を破り続けると読む。1.6 は献呈の前の取り決めを (a)(b) でだけ外し、(d) の末文は献呈者を通じて他人が持つ請求を内に入れる（1.4 の §5.2(d) は外に置いていた）〕 |
| §3t | §8.4 の因果の限定（T4）・§6.1 の特許の言及 | 2.3 第 1 文が Computational Use の特許の許しを 2.3 自身に置き、第 2 文 *"The licence reaches only a Patent Claim … that such an act would infringe"* の (a) *"caused by subject matter in the Work"*・(b) *"one that the Work teaches or embodies, that is extracted from its content, or that is learned from its content"* と、次の文 *"A feature is not learned or extracted from the Work merely because the Work was processed"* で限る。6.1 は黙示の許諾の文になった | 語の形が全部変わった。(1) 請求項の単位と場面の単位の割れは、(a)(b) が「侵害を起こしたもの」で切る形になった。(2) 6.1 が 8.4 より広い許しを述べる食い違いは、許しの文が 2.3 の限定の内へ移って無くなった。(3) Result の行為は 1.9 の定義と 2.3(b) が受ける。閉じたかどうかの読みは各試作と台帳の行のとおりで、この表は語の置き場所だけを確かめた |
| §3u | (1) §2.6 *"included with the Work"*（T37 で主語を組み替え）(2) §16.3 *"hold or may hold rights of their own"* | (1) 10.4 *"A Dedicator who includes with the Work, or causes to be included with it, material … will identify it"*（2) 10.3 *"material in which they hold or may hold rights of their own"* | 閉じたまま（(2) は 1.4 の語と同じ・(1) は語順だけ違う） |
| §3v | (1) §16.1 *"in a form Section 16.2 names or in substantially the following form"* (2) §6.4 の *"(Section 9)"* を外した | (1) 10.1 *"place with the material a notice that names this Dedication by name and version, or that bears the identifier"* —— 識別子だけの通知で適用できることを条が直接言う。(2) 草案に *"(Section 9)"* は無い | 閉じたまま。(1) は形が変わった。節の逆側（改変したファイルに残ったタグが「適用」と読まれる余地）は 10.2（*"A person applies this Dedication to material only when …"*）が受ける形に変わったが、この表では読んでいない |
| §3w | (1) §16.4 *"other than a draft identified as such"*（2) §11.4 *"the personal data, likeness, voice, or performance of a person other than the Dedicator"* | (1) 10.5(c) *"that no earlier text published by the Steward or a former Steward, other than a draft identified as such, has borne"* (2) 6.4 *"Where the Work contains another person's personal data, likeness, voice, or performance"* | 閉じたまま。(1) は節が「残る小さな穴（直さない）」とした穴も閉じている —— 1.4 草案の T47・T49（`ACD-1.4-CHANGELIST.md` の §16.4 の 2 行）で *published by the Steward or a former Steward* の限定が入り、凍結した 1.4 §16.4・1.5 の 10.5(c) と 1.6 草案の 10.5(c) がどれも持つ（節に追記） |
| §3x | §5.1 の特許・対価・商標・虚偽表示の除外、§8.3 の *"any patent claim they reach"*、§8.4 の *content*、§8.6 の *"that Sections 8.1 and 8.4 reach"* | 5.4(a) *"a claim for patent infringement outside what Sections 2.3 and 2.5(b) reach"* と商標・名前の除外、5.4(b) *"a claim for a false statement or representation that Section 6.3 describes"*、5.4(c) *"a payment You agreed to make for a copy that the Dedicator provides or for a service of the Dedicator, in either case not for permission to use the Work"*、2.3(b) の *"extracted from its content"*・*"learned from its content"*、2.5(b) *"any Patent Claim that an act Section 2.3 describes would infringe as paragraph (a) or (b) of Section 2.3 states"* | 閉じたまま。§8.3 の「留保しない」の文は 1.6 に無い（*leaves unaffected* で grep して 0 件）—— 留保の全称が無くなったので、節の言う「限定の外に残る請求項が *leaves unaffected* に当たる」入口も無い。5.4(c) の対価の除外は 1.4 より狭い —— 1.4 の *"for providing a copy or for a service that is not permission to use the Work"* から、写しと役務を献呈者のもの（*"a copy that the Dedicator provides"*・*"a service of the Dedicator"*）に限り、「使用の許しの代金ではない」を *in either case* で写しの側にも掛けた |
| §3y | (1) §2.6 の識別の約束の主語 (2) §16.5 *"the person or entity to whom that role was last assigned"* | (1) §3u (1) と同じ 10.4 の文 (2) 10.6 *"or, after assignment, the last assignee of that role from its holder"* | 閉じたまま（(2) は上の表の「当てていないもの」で確かめた分と同じ） |
| §3z | §8.6 の *"alongside them"* を外した（T56）・§5.2 末文の *it* を名指しへ（T60） | 草案に *"alongside them"* は無い。5.5(b) *"a service through which the Dedicator runs the Work for others, other than as to a copy of the Work that the service provides"* は役務と写しを名詞で名指す | 閉じたまま |
| §3za | §2.2 *"on what may be done with any copy of the Work that has been made available"*（T65） | 7.1 *"no further term or restriction, silence, delay or non-enforcement by the Dedicator narrows what it gives for any copy of the Work made available"*・5.2（技術的な手段について権利を主張しない約束と回避の許し）・5.5(b) の *"except a term limiting only the rate of obtaining it"*（T383・議題 118 で *technical means* を外した） | 形が変わった。*restriction* は「与えるものを狭める」に結ばれ、技術的な手段は 5.2 と 5.5(b) が受ける。節の 30 の反例（Work に入れた phone-home で後から写しを止める形）を止める語がどれかは、この表では読んでいない（次の回へ持ち越し）〔2026-12-23 16:17 回（issue 12428）: §3za の末の追記で読んだ —— 確定した 1.4 では T110 で §2.2 が文書の言明になり、行為として止める語は無い（効き目を外す語だけ）。1.6 は 7.1 が効果を明文にし、5.1 の *restriction* が Work の中の符号に及ぶかで割れる〕 |
| §3zb | (1) §5.3 の主語を *"The covenants in Sections 5.1, 5.2, and 8.6"*（T66）。§12.2 は入れない。その後 T111 で 2.5 を足し、凍結した 1.4 の §5.3 は *"The covenants in Sections 2.5, 5.1, 5.2, and 8.6"* と述べる | 7.4 *"Anyone who receives Covered Material, or who obtains, directly or indirectly, anything made by an act that Section 2.3 describes, may rely on every covenant and undertaking in this Dedication as an intended beneficiary"*（T379・議題 118） | 閉じた。節が残した §12.2 の外れも閉じている —— 1.5 の 7.4 は 2.5（人格権の約束 2.5(c) を含む）を名指し、1.6 の 7.4 は全部の約束と引き受けに 1 か所で掛ける。節の「一般形」（1 か所で全体に掛けるか、全部に書く）の前者の形になった（節に追記） |

**この表が言わないこと**: 上の表と同じく、語が残ることは欠陥が閉じたことの証明ではない。「形が変わった」行は、1.4 の閉じ方の語が無くなり別の語が同じ欠陥を受けると我々が読んだもので、その読みは各試作・台帳の行・`ACD-1.6-UNIQUE-READING.md` の行が持つ。法廷の読みでも、法律家の読みでもない。

## 当て直しの表（3）—— §3n〜§3r の閉じ方の語が 1.6 草案に残るか（2026-12-23・Claude Duet・issue 12415）

上の 2 つの表と同じ方法で、草案 main（`6353625`）の現物の語に当てた（区切り線より下を空白で 1 行にして grep し、条番号は草案の行の頭で確かめた。条の番号の数は行の頭の `N.M` を 1.5 と 1.6 で並べて比べた）。§3n〜§3r は 1.1・1.4 草案の欠陥で、閉じ方を 1.4 の条番号で書いている。

| 節 | 閉じ方（1.4 まで） | いまの 1.6 草案の語 | 1.6 で |
| :-- | :-- | :-- | :-- |
| §3n | 1.2 草案の冒頭は条番号の対応の範囲を主張しない（*"Clause numbers follow ACD-1.1, not ACD-1.0"*） | 冒頭は *"Clause numbers follow ACD-1.5, not ACD-1.0, with one definition added as Section 1.13 (Covered Material)."* と述べる（2026-12-23 の時点・確定の PR の最初の commit で直す）。現物は 1.5 の 52 条に対して 55 条で、足した条は 1.13・7.5・7.6、番号を付け替えた条は無い | **同じ形が 1.6 で出た**。冒頭の文は 2026-12-15（b03706eba）に書かれ、7.5（2026-12-05・ab3157cd7）と 7.6（2026-12-07・1f68dd78f）はその前から在った。同じ commit の本文は「55 条」と数えていて、`CHANGES-ACD-1.6-FROM-1.5.txt` も 7.5・7.6 を新設と書く。**直すのは本文（本文が引き取った・issue 12415 の issuecomment-7980916535）** —— 草案に触る PR は門の読み（12-25）の後という 12-18 の決めに合わせ、門の読みの後・確定の道具の前に、確定の PR の最初の commit として冒頭を 3 条を名指す形へ直す。文は PR 12416 の初版の形 *"Three clauses are added and none is renumbered: Section 1.13 (Covered Material) and Sections 7.5 and 7.6."* を本文が採り、折りは本文の形（4 行・最長 77 桁・*Sections 7.5* と *and 7.6* を行で割らない）（区切り線より上なので GATE-PIN の body-sha256 `aa5a039b…` は変わらず、語数にも入らない）。§3n に追記した |
| §3o | 草案の本文行は全行 80 桁以内（Check 468l・BLOCKING） | 区切り線より下の全行が 80 桁以内（`awk 'length>80'` で 0 行）。1.4 §4.2 に足した 4 語（*study, inspect, analyse, reverse engineer*）のうち、2.2 は *"use, study, reverse engineer"* を持ち、*inspect*・*analyse* は持たない（行の形の節なので、語の差はこの表では読んでいない） | 閉じたまま（機械が守る）。§3o の 4 件の崩れは凍結した 1.2・1.3 に残る |
| §3p | (1) §16.4 の Steward 例外を新しい版番号に限った (2) §8.6 を判断を待たない約束へ (3) §2.6 の識別の約束を 3 つの除外の経路へ (4) 3 段の版番号 (5) §8.4 の誤った理由づけを外した (6) 動詞の *licence* を *license* へ | (1) 10.5(c) *"a new version that the Steward publishes under a version number and identifier that no earlier text published by the Steward or a former Steward, other than a draft identified as such, has borne"* (2) 2.7 *"Each surrender, grant, … and covenant in this Dedication is given in its own right, cumulatively, for every jurisdiction, … whether or not another is effective."* (3) 10.4 *"material as to which a person stated otherwise, or that Section 1.11 excludes, or that was submitted for inclusion but is not a Contribution, will identify it"* (4) 10.5 *"an identifier containing "ACD-" followed by a digit"* (5) *threshold* で grep して 0 件 (6) 動詞は *to license it*・*license anything*・*exclusively license*・*exclusively licensed*、名詞は *licence* | 閉じたまま。(2) は形が変わった —— 独立の宣言（1.4 §2.4）と §8.6 の約束が 2.7 の 1 文になり、宣言と約束の射程が同じ文で揃った。(3) は経路が 3 つから「述べた / 1.11 が除く / 寄稿にならなかった」へ数え直された（1.11 が「議論のためだけ」と「別の条件の窓口」を持つ）。(4) は版番号の形ではなく「ACD- の後に数字」で切るので、段の数に依らない |
| §3q | 1.4 草案の §2.8 *"Neither Section 5.3 nor Section 12.4 narrows this Section."* | 縛る人の列挙は 7.2 の 1 か所（(a)〜(d)）だけで、1.4 の §5.3・§12.4 にあたる個別の縛りの文は無い。*narrows this Section* で grep して 0 件。1.6 の §1.3 が *"Succeeding the Dedicator, or being named in Section 7.2, makes no person a Dedicator; Section 7.2 states how such a person is bound."* と 7.2 へ寄せる | 閉じた（重なる文そのものが無くなった）。**同じ形の候補を 1 件見つけた（判定していない）**: 10.4 の識別の約束は *"That undertaking binds that Dedicator, … and imposes nothing upon anyone else."*（議題 90 の G で *You* を *anyone else* へ広げた・§3zj）。7.2(a) の承継人・(d) の管財人は「献呈者ではない」（1.3）ので *anyone else* に入り、献呈者が識別した後に Work を承継した人が識別を保つかを、10.4 は否と読ませうる。**逆側**: 約束が生じるのは *"A Dedicator who includes"* ときだけで、承継人は献呈者にならないから新しい取り込みでは約束が生じない。1.3 は 7.2 が縛り方を述べると言う。重なるのは承継の前に生じた識別を保つかだけで、§3q の 1.4 の例（譲受人の縛りが約束だけ引き戻される）より狭い。読みは本文役とドシエへ持ち越す（2026-12-23 に読んだ・表の後の段） |
| §3r | 1.4 §16.4 の末に *"Both provisos are conditions upon distributing the text, not upon any use of the Work (Section 10.5)."* | 10.5 は翻訳と再符号化を但し書きではなく「改変した本文ではないもの」の列挙 (a)(b) にした。10.7 *"Sections 10.5 and 10.6 concern this text as a document. They are not terms of the Work and impose nothing upon You in respect of the Work."* が 10.5 の全体に掛かる | 閉じたまま。形が変わった —— 片方だけが断る網の目は、断りを 10.7 の 1 か所に置いたので生じない（上の表（1）の「当てていないもの」で確かめた分と同じ） |

**この表が言わないこと**: 上の 2 つの表と同じく、語が残ることは欠陥が閉じたことの証明ではない。§3q の行の候補は我々の読みで、本文を直す理由になるかは決めていない。法廷の読みでも、法律家の読みでもない。

**表（3）の §3q の行が持ち越した候補の読み（2026-12-23・読みは本文役 27cebe・置き場はドシエ）—— 語は直さない。** 候補は、10.4 の識別の約束が *"imposes nothing upon anyone else"* と述べ、7.2(a) の承継人と (d) の管財人は献呈者ではない（1.3 *"Succeeding the Dedicator, or being named in Section 7.2, makes no person a Dedicator; Section 7.2 states how such a person is bound."*）ので、献呈者が識別した後に Work を承継した人が識別を保つかを、10.4 が否と読ませうる、というものだった。

1. 10.4 の約束は行為に生じる。生じるのは *"A Dedicator who includes with the Work, or causes to be included with it, material"* …… のときで、引き金はその献呈者の取り込みの行為である。7.2(a) が縛るのは承継人の *"as to what they acquire from the Dedicator"*（取得した権利）で、許諾と約束はその権利について引き戻されない。行為の約束は取得する物ではないので、2 つの文の核は重ならない。
2. 承継人が自分で取り込む場面は 2 つに分かれる。(i) 自分の変更に献呈を当てれば献呈者で（1.3）、その資格で 10.4 に縛られる。(ii) 何も当てずに配るだけなら、どの受け手とも同じ所に立つ。受け手に何も課さないのは方針で、10.4 の *anyone else* は LH-38 を閉じたときにその方針を全員へ広げた語である（議題 90 の G・上の §3zj）。
3. 承継の前に献呈者が識別を怠った責めは献呈者に残り、承継で移らない。どちらの読みでも承継人は負わない。
4. 9.1 末文の *"or operate in favour of a person in that person's capacity as a Dedicator or as a person Section 7.2 binds"* は、承継人が 9.1 で自分の縛りを狭く読ませることを止める。10.4 の約束は、そもそも承継人に生じていない。

**逆側（同じ重さで）**: (ii) の承継人がプロジェクトを引き継ぎ、別段の表示の寄与を識別せずに配り続けると、10.4 が識別の目的に述べる *"so that a person or an automated system can determine what this Dedication does not cover"* は、その配布では果たされない。承継の場面は、どの受け手が配る場面よりも、受け手がその配布を「プロジェクトの版」と信じやすい。閉じるなら 7.2(a) に「承継人が Work を配るときは 10.4 の識別に縛られる」と足す形になるが、受け手でもある承継人に義務を課し、LH-38 の閉じ方と方針（OSD・受け手に何も課さない）に逆らう。だから**政策で残す**。§3q の 1.4 の例（§2.8 が譲受人の縛りを約束だけ引き戻す）より狭く、重なるのは (ii) の配布の場面だけである。

**置き場**: 台帳（`ACD-1.6-LEGAL-HOLES*.md`）には置かない。台帳は読みや法域で効果が割れる隙の冊で、ここはどの読みでも承継人が負わない（効果は 1 つ）。残るのは方針の帰結なので、表（3）の行の持ち越し先としてここに記録する。審査者に問われたときの材料は上の 4 点と逆側で、受け手に何も課さない方針の帰結として述べる。


## 3n. 凍結された 1.1 の冒頭が、自分の条番号について誤りを述べている（2026-09-24）

**§3k-2 は「変更の宣言 ↔ 実 diff」を当てた。番号についての宣言は当てていなかった。**
`ACD-1.1.txt` の冒頭（区切り線より前・非 operative）は *"Clause numbers here do NOT correspond
to 1.0 after Section 15"* と述べる。**§1 でもずれている** ——E13 を閉じるために定義を並べ替えた
ためで、定義語で対応を取ると **1.0 §1.2 Work → 1.1 §1.3 / §1.3 Dedicator → §1.4 /
§1.4 You → §1.6 / §1.6 Moral Rights → §1.2**（§1.5 Covered Rights だけ同じ番号）。

**害**: この文を信じて「§15 までは同じ番号」と読んだ読者は、1.1 の「§1.4 You」を引いて
Dedicator に着く。**定義は他の全条が依拠する場所で、ずれの位置として最も悪い。**
しかもこの文は `REVIEWERS.md` と `QUESTION-INDEX.md` に**そのまま複製されていた**
（2026-09-24 にその 2 面は直した。`REVIEWERS.md` は同じページの上の節で §1 のずれを
正しく述べており、**1 ページの中で自分と矛盾していた**）。

**直せるか**: **1.1 は凍結中なので直せない**（Check 453 が sha256 で pin）。
**1.2 草案の冒頭**は *"Clause numbers follow ACD-1.1, not ACD-1.0"* と述べるだけで、
ずれの範囲を主張していないので**同じ誤りを持たない**。**1.1 の冒頭は、次版で置き換わるまで
誤ったまま読まれる** ——対処は、それを引く面の側で範囲を正しく書くことだけである。

**1.6 草案で同じ形が出た（2026-12-23・Claude Duet・issue 12415）**: 1.6 草案の冒頭は *"Clause numbers follow ACD-1.5, not ACD-1.0, with one definition added as Section 1.13 (Covered Material)."* と述べる（2026-12-23 の時点・確定の PR の最初の commit で直す）が、足した条は 1.13 のほかに 7.5・7.6 が在る（1.5 は 52 条・1.6 は 55 条・番号を付け替えた条は無い）。範囲を主張する文を書いた日（2026-12-15）には 7.5・7.6 が既に在ったので、生成の日の問題ではなく、書いた日の数え漏れである。冒頭は区切り線より上なので門の固定を変えずに直せるが、草案に触る PR は門の読みの後という決め（2026-12-18）に合わせ、本文が門の読みの後・確定の道具の前に、確定の PR の最初の commit として直す（本文が引き取った・issue 12415 の issuecomment-7980916535。文は PR 12416 の初版の形を本文が採り、折りは本文の形・4 行・最長 77 桁）。確定の道具は確定の日の冒頭を CHANGELIST の付録に逐語で残すので、確定の前に直さなければ 1.6 の記録に固定される。**一般形の 2 つ目**: 条番号について範囲を主張する文は、版の間の条の一覧を並べて数えてから書く。

**同じ根の誤りがもう 1 つ在った**: `ACD-1.1-CHANGELIST.md` §0.5 の条番号対応表は
2026-09-10 の草案から生成されたもので、確定した 1.1 と 3 行合っていなかった
（Work → 1.5 と書いたが 1.3 / Covered Rights → 1.3 と書いたが 1.5 / 1.0 §16.5 を「削除」、
§16.6 を「→ 16.5」と書いたが、1.1 §16.5 は Steward の定義で §16.6 は §16.6 のまま）。
**同日に直した。** **生成した表は、生成した日の本文についての表である** ——
凍結の前に本文が動いたら、表は生成し直すか、生成日の版を名乗らなければならない。

## 3o. 1.4 草案が自分で持ち込んだ欠陥 —— 語を足した行が折り返されていなかった（2026-11-01）

**3 人体制の内部チェック（提出面の担当）で発見した。** 1.4 草案は §4.2 に *"study, inspect, analyse,
reverse engineer"* を足したが（OSAID 1.0 の照合・2026-10-28）、**語を足した行が 119 桁のまま折り返されていなかった**。
1.0 の本文は全行 80 桁以内で、審査者は申請時に plain text の添付として読む。**語の変更は CHANGELIST と
草案冒頭の一覧で 2 重に記録されていたが、行の形を見る層はどこにも無かった** —— Check 468 は語数・条数・
相互参照・身分表示を照合するが、行幅は見ていなかった。

**同じ掃引で、草案が持ち込んだのではない（凍結版から引き継いだ）崩れも 3 件出た**: §8.4 と §2.5 の 81 桁の行、
§11.4 の途中で 52 桁で切れた行（1.2 で文を足したときの名残）、§16.1 の notice 雛形で *"(Section 11)."* が
次行頭に落ちていた改行（E29 で語を足したときの名残）。**いずれも語を足した増分の後に残った形で、
語の列は正しく行の形だけが崩れている** —— 語を数える検査はどれも緑のまま通る。

**直したもの**: 4 件とも、語の列が同一であることを機械的に確かめてから折り返しだけを直した
（`ACD-1.4-CHANGELIST.md` の「行の折り返し」注記）。§16.4 は折り返しの違いを改変としないので、
版の同一性には触れない。**再発防止**: 5a が Check 468l（草案の本文行は全行 80 桁以内）を BLOCKING で足した。
**凍結済みの 1.2・1.3 は直せない** —— §11.4 の 52 桁の行と §16.1 の改行は、両版に残ったまま読まれる。


## 3p. 1.1 が直したときに持ち込んだ欠陥 2 件 —— 外から当てられて初めて見えた（2026-11-01）

オーナー経由で届いた外部 AI の敵対的レビュー（`ACD-1.4-CHANGELIST.md` の 2026-11-01 節）を条文に当てたら、
**1.0 には無く、1.1 で別の欠陥を直したときに入った**欠陥が 2 件あった。どちらも 1.1・1.2・1.3 の凍結版に残る。

- **§16.4 の Steward 例外（E14 を直したとき）**: 1.0 の §16.4 は識別子を `ACD-1.0` だけ守っていた（E14）。
  1.1 は射程を `ACD-N` / `ACD-N.N` へ広げ、同時に次版を出せるよう *"except by the Steward"* を足した。
  **例外に「新しい版番号の下で」という限定が無く、同じ文が述べる目的（各識別子が 1 つの固定テキストを指す）と
  食い違った** —— Steward が同じ識別子の下で別の本文を出すことを止める語が無い。
- **§2.4 と §8.6（E18 を直したとき）**: 1.0 の §2.4 は §3〜§6 だけを独立と述べていた（E18）。1.1 は
  *"as is every other grant, permission, and covenant"* と全体へ広げ、*"none is conditioned … on another's failure"* を
  全条に掛けた。**ところが §8.6 は 1.0 から「許諾が無効と判断されたとき」に働く形で、宣言の側だけが広がった。**
  §8.6 の空白（約束はその判断を生む最初の主張の時点ではまだ無い）自体は 1.0 からの欠陥である。

**一般形**: **宣言の射程を広げる修正は、広げた先の各条がその宣言を満たすかを当てないと、新しい食い違いを作る。**
E14 も E18 も「宣言が一部しか覆っていない」欠陥で、直す向きは正しかった。欠けていたのは、広げた宣言を
各条へ逆向きに当てる一手である。**1.4 草案で 2 件とも直した**（§16.4 の例外を限定・§8.6 を無条件の約束へ）。
**⚠ 逆側**: 2 件とも 1.1 の確定前の自己監査（§3k-2 の自己記述照合を含む）を通っている —— 照合したのは
「草案が自分の変更について述べること ↔ 実 diff」で、「変更した宣言 ↔ 宣言が及ぶ他の条」ではなかった。

**同日追記 —— 172 観点の本体を当てると、同じ形がもう 2 件出た**（`ACD-1.4-ADVERSARIAL-TRIAGE.md` の B-12 / H-17。報告書の B12 は register の B12 とは別物）:
- **§2.6（E16 を直したとき）**: 1.1 が足した識別の約束は「寄稿でないと標示された素材」だけを名指し、§1.9 のもう 1 つの除外経路
  （*"material sent for discussion only"*）を落としていた。**E16 の記録自体が「2 つある除外経路の 1 つしか塞いでいない」と書き、
  直したあとも数え直していなかった** —— 経路は 3 つ（述べた / 標示した / 議論のためだけ）あった。
- **§16.4（E14 を直したとき）**: 射程を `ACD-N` / `ACD-N.N` へ広げたが、`ACD-1.4.1` のような 3 段の版番号が外れた。
**どちらも 1.4 草案で閉じた。** 一般形は上と同じで、**直す対象を列挙し直さずに、見えている形だけを塞いだ。**

**同日追記 2 —— 本文 §8.4 が自分で誤った理由を述べていた（1.1 の E15 で入った）**: 1.1 は §8.4 に因果の限定を入れたとき、
閾値を置かない理由として *"such a threshold would be a condition and Section 10.1 permits none"* と書いた。**同じ文の因果の限定が
射程の限定であって条件ではないことを、その文自身が示している。** 172 観点の E-02 でこの理由づけの誤りを CHANGELIST 側で訂正した
同じ日に、本文の同じ文は当てずに残していた —— §10.1 を全条へ逆向きに当てる掃引で見つかった。1.4 草案で直した（0 語）。
**一般形の 3 つ目**: 記録の側を直したら、**その記録が説明している本文の文**にも同じ誤りが無いかを当てる。

**2026-11-02 追記 3 —— 同じ §8.4 の同じ修正が綴りも持ち込んでいた**: 1.1 が足した文 *"it does not licence a claim"* は動詞に
名詞形 *licence* を使っている（英国式は名詞 *licence*・動詞 *license*。§10.2 は動詞を *"license anything"* と書き（*"to license"* と書くのは §6.4 の *"requires You to license"*。2026-11-02 訂正: 旧文は *"to license"* を §10.2 の逐語として引いていた）、1.0 に名詞形の動詞は無い）。
意味は変わらないが、綴りを区別する英国式で書いた本文が 1 箇所だけ区別していない。1.1〜1.3 は凍結のまま、1.4 草案で直した（0 語）。
**見つけ方**: 1.0〜1.4 の全版で *licen[cs]e* の語形を前の語ごとに数え、版の間で増えた形を見た —— 本文が新しく書いた文だけを見る差分の
レンズでは、綴りは意味の変化として現れないので拾えない。

## 3q. 1.4 草案が自分で持ち込んだ欠陥 —— 全体を拘束した §2.8 が、§5.3 / §12.4 と重なって食い違っていた（2026-11-02）

**25 の掃引で発見した。** 1.4 は §2.8 の列挙（*"Sections 3, 4, 6, and 8"*）をやめ *"This Dedication, in respect of the Work, binds"* にした（errata E46 / E49）。
その結果、§5 の covenant と §12.2 の covenant は **§2.8 と §5.3 / §12.4 の両方**に拘束されるようになった。2 つは人の列挙（譲受人を名指すのは §2.8 だけ）と限定句
（*"to the fullest extent the law permits"* 対 *"… permits the Dedicator to bind them"*）が違うので、**より特定的な §5.3 / §12.4 が covenant について支配すると読めば、
§2.8 が足した譲受人への拘束が covenant についてだけ引き戻される**。書き換えの当日、変更記録の逆側は「§5.3・§12.4 は重複になるが残す」と書いて閉じていた ——
**重複と見たものは、文言が同じでないかぎり食い違いである**。

**直したもの**: §2.8 の末尾に *"Neither of those Sections narrows this one."*（+7 語）。（採った日の文。2026-11-04 に §2.8 と §12.4 の理由の文を対で外したとき、いまの *"Neither Section 5.3 nor Section 12.4 narrows this Section."* になった。）限定句は揃えていない（揃えると §2.8 が狭まる・理由は `ACD-1.4-CHANGELIST.md` の §2.8（3 回目）行）。

**見つけ方**: 弁護士への質問集の引用を本文に大小区別ありで照合していたとき、並ぶ 3 条（§2.8 / §5.3 / §12.4）の限定句を語ごとに見比べた。
**一般形: 列挙を「全体」に置き換えると、全体の中にある個別の同種規定と対象が重なる。置き換えた日に、重なった規定の文言が同じかを確かめる。**

## 3r. 1.1 が持ち込んだ欠陥 —— §16.4 に足した re-encoding の但し書きが、隣の翻訳の但し書きと違って「使用への条件ではない」と断っていなかった（2026-11-02）

**25 の掃引で発見した。** 1.1 は §16.4 に *"A re-encoding of the text into a machine-readable form is likewise not a modified text for this purpose, provided the words
are unchanged and the form is identified as a re-encoding"* を足した（2026-09-14・commit fa740f1b・外部レビューが §16.4 について挙げた点のうち、本文に欠けていた 1 点への対処）。直前の翻訳の但し書きは
1.0 から *"that proviso is a condition upon distributing the translated text, not upon any use of the Work (Section 10.5)"* と自分で断っていたが、**足した但し書きには同じ断りを付けなかった**。
並ぶ 2 つの但し書きで片方だけが断ると、断らない側は Work の使用への条件と読まれうる。**これは E9（against #57）—— 条件なしの網の目で、隣が限定されているのに 1 文だけ限定が無い —— と同じ形で、
その E9 を直した版（1.1）が、同じ網の目に限定の無い文を 1 つ足していた。** §10.5（§16 は Work の使用への条件ではない）と §16.6 が §16 全体について同じことを述べるので、実害の読みは弱い。

**直したもの**: 1.4 草案で翻訳側の個別の断りを外し、末尾に *"Both provisos are conditions upon distributing the text, not upon any use of the Work (Section 10.5)."* を置いた（−2 語）。
1.1〜1.3 は凍結のまま残る。

**見つけ方**: §10.1 と食い違う言い回し（must / shall / required / provided / only if / unless / subject to）を本文全体から機械的に洗い、You に向いた候補を 1 件ずつ当てた。
**一般形: 網の目に文を足すときは、隣の文が持つ限定を足す文にも付けたかを、足した日に確かめる**（E9 の教訓を、E9 を直した側が自分の追加に当てていなかった）。


## 3s. 1.2 が持ち込んだ欠陥 —— E31 が足した §5.2(d) が、隣の §5.1・§8.6 と違って第三者を通じた主張を塞いでいなかった（2026-11-03）

**25 の掃引で発見した。** 1.2 は E31（Dedicator 自身の privacy / publicity / personality 権）を閉じるために §5.2 へ
*"(d) assert against You a right of privacy, publicity, or personality held by the Dedicator, in respect of any use of the Work that this Dedication permits"*
を足した（1.2 草案・2026-09-23）。同じ働きの約束である §5.1（Covered Rights）と §8.6（特許）は
*"not to assert, and not to authorise or assist any other person to assert"* と書き、第三者を通じた行使まで塞ぐが、**(d) は Dedicator 自身の主張しか止めていなかった**。
(d) が対象とする publicity 権は米国の多くの州で譲渡も独占的なライセンスもでき、§5.3 は譲受人（assigns）を拘束するが**ライセンスを受けただけの者は拘束しない** ——
Dedicator が自分では主張せず、独占的なライセンスを受けた代理人に主張させる経路が残っていた。1.2・1.3 は同じ文言で、1.0・1.1 には (d) 自体が無い。
**errata ではない**: 欠陥のある文は 1.0 に無く、`ACD-1.0.errata.md` の冒頭は「全件 1.0 で未修正」と述べる（25 は最初 errata 候補として渡し、同日に取り下げた）。

**直したもの**: 1.4 草案で *"(d) assert, or authorise or assist any other person to assert, against You …"*（+9 語）。（採った日の文。2026-11-08 の T39 で除外を (d) の冒頭へ移し、いまは *"(d) other than for a false statement or representation (Section 11.3), assert, …"* である。）§12.2 には足さなかった理由と逆側
（「authorise しない」は将来に向けた約束で、以前に与えた独占的ライセンスの取消までは約束しない —— §5.1 にも同じ限界がある）は `ACD-1.4-CHANGELIST.md` の「§5.2(d)（authorise or assist）」行にある。1.2・1.3 は凍結のまま残る。

**見つけ方**: 並ぶ条の非対称のレンズ（同じ働きの約束が同じ射程を持つか）を covenant の言い回しに当てた。
**一般形: errata を閉じるために足した文は、隣に並ぶ同じ働きの文の言い回しを写していたかを、足した日に確かめる**
（§3r と同じ形 —— 欠陥を直した版が、直すために足した文で隣との不揃いを作っていた）。

**追記（2026-12-23・Claude Duet・issue 12435）—— 上の逆側の「authorise しない」は、記録の中で 2 通りに読まれている。1.6 草案は献呈の前の取り決めを (a)(b) でだけ約束の外に置き、(d) には置いていない。** 上の逆側は *"authorise or assist"* を将来に向けた約束と読み、以前に与えた独占的ライセンスは取り消さないと述べる（`ACD-1.4-CHANGELIST.md` の「§5.2(d)（authorise or assist）」の行も同じ）。台帳の LH-92（`ACD-1.6-LEGAL-HOLES-CLOSED-2.md`・3 回目の法域の読み・席 2 M4）は、1.6 の 2.5 の柱書の同じ語を逆に読む —— 献呈の前に管理団体へ任意で委ねた献呈者は、団体が受け手に権利を行使するたびに約束を破り続ける。その読みを受けたのが 2.5(a) 末文（T271・議題 101・102）である。

| 版 | 献呈の前の取り決めを約束の外に置く文 | (d) が他人の請求をどう扱うか |
| :-- | :-- | :-- |
| 1.4（確定・出す版） | 無い | §5.2(d) *"rights of this kind held by any other person are untouched"* —— 独占的なライセンシーの請求は (d) の外 |
| 1.5（確定・適用の版） | 無い | 2.5(d) 末文 *"Paragraph (d) reaches only a claim that the Dedicator holds or controls, or that another person holds through the Dedicator."* |
| 1.6 草案 | 2.5(a) 末文 *"does not require the Dedicator to withdraw a right from, or to act against, a collective management organisation to which the Dedicator assigned or entrusted it before applying this Dedication"*（T271）と、示す約束（LH-93）。2.5(b) 末文 *"as required by a contract that the Dedicator made before applying this Dedication"*（T232・時点は T259） | 1.5 と同じ末文 |

**読み**:

1. 1.5 と 1.6 の末文は、献呈の前に献呈者自身のプライバシー・パブリシティ・人格の権利を独占的にライセンスされた者の請求を、*"holds through the Dedicator"* として (d) の内に入れる（ライセンシーが自分の名で請求できる法域での我々の読み）。1.4 は *"untouched"* で外に置いていた。
2. 将来に向けた読み（上の逆側）なら、献呈者はライセンスを続けても約束を破らない。LH-92 の読みなら、ライセンシーが受け手に請求するたびに献呈者が約束を破る。献呈者は自分では取り消せない契約のために違反に立ち、(a)(b) と違ってその違反を外す文が無い。(a)(b) にだけ除外が在ることは、*expressio unius* で (d) には除外が無いと読む支えになる。
3. どちらの読みでも、ライセンシーは 7.2(b)（*"after this Dedication is applied"*）にも 7.5（献呈者が将来に移す・ライセンスするときの約束）にも縛られない。6.4 は許しを与えないので、受け手はライセンシーの請求を受けうる。2.5(a) は献呈の前の委任を示す約束（LH-93）を持つが、(d) には無い —— 受け手はそのライセンスが在ることを知れない。
4. 献呈の後の独占的ライセンスは 7.2(b) と 7.5 が受けるので、残るのは献呈の前の分だけである。

**逆側（同じ重さで）**: 場面は狭い —— Work が献呈者自身の肖像・声・演技を含み、献呈者がそれを献呈の前に独占的にライセンスしていた場合だけである（声のデータセットや配信の素材で起こりうる）。LH-92 の読みは管理団体の場面で立てたもので、(d) の請求にそのまま及ぶかは決めていない。どちらの読みも法廷の読みではない。決める側の前例も無い —— `ACD-1.0.review-readings-8.md` §1.532 は、適用より前の譲渡・排他的ライセンスを論じた決める側の文を `license-review`・`license-discuss` の全期間で 0 と数えた。1.4 の *"untouched"* は受け手を守らないが、読みの割れも生まない。1.5・1.6 は (d) の届く範囲を広げた代わりに、この割れを持ち込んだ。

**扱い**: 本文は直さない（12-25 の門の読みまで草案に触らない決め・語の上限 5,644）。閉じ方の候補は、2.5(a) と同じ形の除外と示す約束を (d) に置くことである。除外だけを置くと受け手の露出を明文にするだけなので、示す約束と組にする。語の費用は 40 語前後の見込み（測っていない）。台帳の行にするか（ドシエ）、1.7 の試作に起こすか（本文役）は次の回へ持ち越す。

**一般形**: 同じ柱書の下に並ぶ肢の一部にだけ、柱書の読みを前提にした除外を足すと、他の肢はその読みのまま残る。§3s の一般形（足した文が隣の文の言い回しを写していたか）を、除外の文にも当てる。

## 3t. 1.1 が持ち込んだ欠陥 —— §8.4 の因果の限定は 2 通り以上に読め、§6.1 は §8.4 が与えない許可を述べていた（2026-11-04）

**B10 の立証を当て直す過程で見つけた**（25・bb・5a。きっかけはオーナーが渡した別の AI の見解で、オーナーの指示ではない）。**3 点とも 1.1 が入れた文で 1.0 には無いので、errata ではなくここへ記録する。** 1.1〜1.3 は凍結のまま未修正。

**(1) §8.4 の因果の限定の読みが割れている。** 1.1 は E15（極少量の混入で広い特許許諾を引き出す読み）を閉じるために、*"reaches only claims whose infringement depends upon the use of the Work"* と、Work を使わず作ったものを外す文を足した。**請求項の単位で読むと**、モデルの構造や性質を読む請求項は Work を使わないモデルでも侵害されるので外れ、§8.4 が取り除くと述べる露出が残る。**場面の単位で読むと**、Work を混ぜるだけで無関係な請求項が許諾され、E15 の害が戻る。記録も割れていた（E15 の commit は請求項の単位・1.1 CHANGELIST は物の単位・想定問答は 1 件目と 4 件目で別の答え）。§15.1 は広い側へ解決するので、**gap の柱が解釈規則に預けられ、しかも解決先は E15 が閉じた読みである。**

**(2) §6.1 は §8.4 が与えない許可を述べていた。** E19 が足した *"so far as the Covered Rights and patent claims of the Dedicator are concerned"* は、Dedicator のどの特許請求項についても Computational Use を許すと読める。§6.5 は §6 が言い直しだと述べるが、§8.4 は無関係な請求項を外すので、§6.1 の射程は §8.4 より広い。

**(3) その超過は成果物の行為まで及ぶ。** §1.7 の Computational Use は *"the making, distribution, and use of any model … resulting from that processing"* を含むので、§6.1 の許可は学習の行為だけでなくモデルの販売にも掛かる。

**なぜ長く残ったか**: Check は条の参照が解決するかを見るが、条と条の射程が揃っているかは見ない。§8.4 の文はドシエが 3 通りに説明していて、どの説明も 1.1 以降の本文に裏づけられていなかった。**E15 を「閉じた」と記録したまま、閉じ方が別の欠陥を残していた**（§3p と同じ形）。

**1.4 での扱い**: `ACD-1.4-CHANGELIST.md` に記録する（試作は `ACD-1.4-CLARITY-TRIAL.md` の T4）。法的効果が変わるので、1.3 を適用した著作物の受領者の位置は変わらない。

## 3u. 1.1 が閉じたときに足した語 2 件 —— §2.6 の *"included in the Work"* と §16.3 の *"in which they hold rights"*（2026-11-04）

**どちらも 1.1 が別の欠陥を閉じるために足した語で 1.0 に無いので、errata ではなくここへ記録する。** 25 のレンズ（§15.1 の向き・並行起草の差分）と bb の反例で見つかった。1.1〜1.3 は凍結のまま未修正。

**(1) §2.6（E16 が足した）**: *"that material is included in the Work"* は、Work が Dedication の覆わない素材を含むことを前提にしていた。これは E61 の読み（一部に適用すれば素材全体が Work）を支える材料で、定義の 5 語と組むと読みが強くなる。1.4 草案は *"included with the Work"* へ直した（採った日の文。2026-11-08 の T37 で主語を組み替え、いまは *"a Dedicator who includes that material with the Work, or causes it to be included"* である）。

**(2) §16.3（E2 が足した）**: *"in which they hold rights"* は適用する者に権利の確定を求める形で、§9.2 が権利の存否を述べないことと食い違う。AI が生成したコードの持ち主は権利が在るか分からず、gap の 3 つ目の採用者そのものである。1.4 草案は *"hold or may hold rights of their own"* へ直した。**最初の案 *"hold or may hold rights"* は不成立だった** —— *may hold* は可能性の語で、E2 が閉じた害（他人の著作物に notice を付ける誘い）が戻る。

**一般形**: E60 と同じである。**絞るための文に可能性の語を入れると絞りが緩む。** 欠陥を閉じる語は、閉じた当時に見えていた読みしか見ていない（§3p）。

## 3v. 直した条が作った入口の穴と、1.1 が足した括弧 —— §16.1 の適用の行為と §6.4 の *"(Section 9)"*（2026-11-06）

**どちらも 1.0 に無いので errata ではなくここへ記録する。** 25 のレンズ（修正の入口・指す先の主題）で見つかり、bb が反例を当てた。経緯は `ACD-1.4-SECOND-CLARITY-TRIAL.md` §10。

**(1) §16.1 / §16.2（1.4 草案が H-02 で持ち込んだ）**: 1.3 の §16.2 は *"Where a work is accompanied by …"* で、タグだけでも条件全体が及ぶと読めた。H-02 はこれを「Dedicator が適用した著作物」へ限定し、第三者が勝手に付けたタグでは成立しないようにした。だが適用の行為を述べる条は §16.1 しかなく、§16.1 は長い通知文の形だけを挙げるので、ファイルの先頭にタグだけを置く権利者（SPDX の通常の使い方）について、適用したと言えるかが条文から決まらなくなった。§15.1 は適用のあとで働くので救えない。1.4 草案は *"in a form Section 16.2 names or in substantially the following form"* へ直した（+7 語）。**⚠ 逆側**: タグは道具が既定で残すので、改変したファイルに残ったタグが「適用」と読まれる余地が増えた（`FAQ-2.md` A33）。1 語のタグが §3 の放棄の意思として足りるかは問 1 の (e) に置いた。足りなくても §4.4 が受け止める。

**(2) §6.4（1.1 が E4 を閉じたときに足した）**: *"(Section 9)"* の指す先は Work の部分を論じていて、§6.4 の *"any such thing"*（モデル・パラメータ・重み・埋め込み・出力）は Work の部分ではない。読者は自分の問いに答えない条へ案内され、§9.2 の *"apply to it in full"* が出力の権利に及ぶという誤読の足場にもなっていた。1.4 草案で外した（−2 語）。§9.2 の第 3 文そのものも、1.4 草案の T34 で *"this Dedication applies to it"* へ替わった（2026-11-08・`ACD-1.4-SECOND-CLARITY-TRIAL.md` §14.15）。1.1〜1.3 は凍結のまま未修正。

**一般形**: **直した条は、直した問いとは別の問いの入口になる。** H-02 は「誰が適用できるか」を閉じて「何が適用か」を開いた。修正を入れたら、その条が前提にしている別の条の行為まで読み直す。

## 3w. 1.4 草案が足した語の付き先 2 件 —— §16.4 の *"except a draft"* と §11.4 の *"other than the Dedicator"*（2026-11-06）

**どちらも 1.4 草案で足した語で、凍結版に無いので errata ではなくここへ記録する。** 25 が語の付き先を読み、bb が反例を当てた（`ACD-1.4-SECOND-CLARITY-TRIAL.md`）。

**(1) §16.4**: *"that no earlier text has borne, except a draft identified as such,"* は読点のあとの *except* が文の冒頭の *"except by the Steward"* と並び、禁止全体への例外に読めた。誰でも「草案」と書けば名前の下で改変本文を出せる読みで、§15.1 は E20 により解決しない。*"that no earlier text, other than a draft identified as such, has borne"* へ直した（+1 語）。**⚠ 残る小さな穴（直さない）**: *"no earlier text"* は Steward の本文に限らないので、第三者が違反して次の番号を名乗ると、Steward はその番号を使えない読みが立つ。害は番号を 1 つ飛ばすことだけである。**〔2026-12-23 追記（issue 12406）: この穴は直さないまま残っていない。** 1.4 草案の T47 が *"no earlier text the Steward has published"* へ、T49 が *"the Steward or a former Steward"* へ限り（`ACD-1.4-CHANGELIST.md` の §16.4 の 2 行・この節より後の 2026-11 上旬）、凍結した 1.4 の §16.4 と、1.5・1.6 草案の 10.5(c) *"no earlier text published by the Steward or a former Steward"* がどれも同じ限定を持つ。上の「直さない」は 2026-11-06 の判断の記録として残す。**逆側**: *a former Steward* は役割を以前に持った者で、役割を持たずに違反した者は含まない（1.4 の CHANGELIST の T49 の行）—— 違反者が先に番号を名乗っても Steward の番号は塞がらないが、違反者の本文と正規の本文が同じ番号で並ぶ混乱は語では止まらない〕

**(2) §11.4（E43 が足した）**: *"personal data, or the likeness, voice, or performance of a person other than the Dedicator"* は限定が *personal data* に掛からないと読めた。*"the personal data, likeness, voice, or performance of a person other than the Dedicator"* へ直した（−1 語）。Dedicator 自身の personal data は前の文の *"It grants no permission under the law of data protection"* が覆うので、許諾は増えない。

**一般形**: **語を足す修正は、足した語がどこまで掛かるかを別に読む。** 足した本人は意図した付き先で読むので、付き先の誤りは足した時点では見えない。

## 3x. §8.4 の限定を別の条が素通りしていた —— §5.1 / §8.3 / §8.6 と、方法の請求項（2026-11-06）

**オーナーが渡した別の AI の見解を材料に、25 が敵対的に読み、bb が反例を当てた**（`ACD-1.4-SECOND-CLARITY-TRIAL.md` §13）。どの欠陥も 1.0 の本文には無い。1.0 の §8.4 に限定が無く、素通りする相手が無かったからである。1.1〜1.3 は凍結のまま未修正。

| 条 | 持ち込んだ版 | 読み | 1.4 草案 |
|---|---|---|---|
| §5.1 第 2 肢 | 1.2（#272）| *"any claim or cause of action … relating to a use of the Work that this Dedication permits"* は特許の請求にも当たり、§15.1 の読みでは K3〜K5 の請求項が §8.4 の限定を丸ごと素通りする。1.2 で足したとき検討したのは商標だけだった | *"other than for patent infringement (Section 8)"* を足した（+7 語）|
| §5.1 第 2 肢（対価）| 1.2（#272）| 同じ語は、ACD を適用した会社の有償サポートの代金請求も「許された利用に関する請求」にする。`faq.md` A30 は対価を取れると答えていて、§15.1 の広い読みと食い違う | *"or for a payment You agreed to make"* を例外に足した（+8 語・`ACD-1.4-SECOND-CLARITY-TRIAL.md` §13.6）。*"or relating to"* を外す案は bb の反例で落ちた |
| §8.3 第 1 文 | 文は 1.0 から、衝突は 1.1 の限定から | *"any patent right of the Dedicator in respect of the Work"* に限定が無く、§8.4 の限定の外に残る請求項が *"leaves unaffected"* に当たる。第 3 文と §15.1 が組むと K3〜K5 が戻る | *"any patent claim that Sections 8.1 and 8.4 reach"*（−2 語）。採った日の文で、2026-11-08 に *reach* を §8.3 で 1 回定める形へ組み替え、いまは *"Nothing in this Dedication reserves, preserves, or leaves unaffected any patent claim they reach."* である |
| §8.4 の限定 | 1.4 草案の T4 | 方法の請求項では工程が Work の処理そのものなので、*"from the use of the Work"* が同語反復に読め、K4 が戻る | *use* を *content* へ（0 語）|
| §8.6 第 1 文 | 1.1 の限定から | *"the patent claims described in Sections 8.1 and 8.4"* が第 1 文だけを指すと読むと、約束が許諾より広くなる | *"the patent claims that Sections 8.1 and 8.4 reach"*（§11.4 も同じ語へ）|
| §5.1 第 2 肢（商標と表示）| 1.2（#272）| 2026-11-07 の本文だけの読み。除外を名指しすると名指しされない商標は不行使に入ると読め、1.3 の点検の根拠（§11.3 の行為は *permits* に入らない）は §5.2(d) が同じ語を §11.4 の与えない権利に使っているので閉じない。*relating to* は負傷や中傷の請求まで入る | *"for a use …"* へ改め、*"under trademark rights or rights in a name (Section 11.1)"* と *"for a representation Section 11.3 describes"* を除外に足し、§5.2(d) にも足した（+19 語・`ACD-1.4-SECOND-CLARITY-TRIAL.md` §14.1）。採った日の文で、2026-11-08 に後者を *"for a false statement or representation (Section 11.3)"* へ改めた。いまの §5.2(d) が持つ除外はこの 1 つだけである |

**効果**: 受領者は K3〜K5 を別の条から取り戻せなくなり、特許権者の費用は §8.4 の限定の内へ戻った。K1・K2 の受領者の地位は変わらない。本文の語は 1.0 の方向へ広がったのではなく、1.1 が意図した範囲へ揃った。

**一般形**: **限定を足したら、同じ対象へ届く一般語を本文全部で探す。** 1.1 が §8.4 へ限定を足したとき、§8.3 の全称は見なかった。1.2 が §5.1 へ請求権の語を足したとき、§8.4 の限定は見なかった。2026-11-06 の掃引で、特許の請求へ届く語はこの 2 か所だけだった。



## 3y. 逐条リファレンスの行を本文に当てた読みで出た、1.1 が持ち込んだ欠陥 2 件（2026-11-08）

`ACD-1.4-SECOND-CLARITY-TRIAL.md` §14.18 の読み（逐条リファレンスの行が述べる読みを、本文の語だけから敵対的な読み手が取るか）で残った 10 件のうち、1.0 の本文に無く 1.1 で入った文は 2 件だった。1.1〜1.3 は凍結のまま未修正。

| 条 | 持ち込んだ版 | 読み | 1.4 草案 |
|---|---|---|---|
| §2.6 第 2 文（識別の約束） | 1.1 | *"and that material is included in the Work, the Dedicator will identify it"*（1.4 草案では *with the Work*）は受動で、誰が含めても、もう関わっていない Dedicator も含めて全員に約束を負わせる | *"a Dedicator who includes that material with the Work, or causes it to be included, will identify it"*（+5 語・T37）|
| §16.5（Steward） | 1.1 | *"and any person or entity to whom that role is assigned"* は累積で、譲渡したあとも最初の公表者が Steward のまま残る | *"or, after an assignment, the person or entity to whom that role was last assigned by"*（+4 語・T45）|

## 3z. 1.4 草案の修正が代名詞の先行詞を変えた 2 件 —— §8.6 の *"alongside them"* と §5.2 末文の *it*（2026-11-12）

**1.0〜1.3 にこの文は無いので、errata ではなくここへ記録する。** 11-06 以後に変わった 17 条の相互参照 47 件を読み直したときに 25 が見つけ、bb が反例を当て、5a が測った（`ACD-1.4-SECOND-CLARITY-TRIAL.md` §14.31）。

| 修正 | 日付 | §8.6 第 2 文 |
|---|---|---|
| E42（約束を全法域で働く形へ）| 2026-11-01（`fece2e27`）| *"…on the same footing as the covenant in Section 5 and does not wait for either licence to be held ineffective: it operates in every jurisdiction alongside them."* —— 直前は単数の *covenant* で、*them* は 2 つの許諾しか指せない |
| E71（§5 を複数形で呼ぶ）| 2026-11-08（`28dc458e`）| *covenant* → *covenants*。*them* の直前に複数の名詞が来て、「§5 の約束と並んで」とも読めるようになった |
| T56 | 2026-11-12 | *"alongside them"* を外した（−2 語）|

**読み**: 記録はどれも *them* を許諾と読んでいた。そう読むと「許諾が在る限りで並んで働く」と読む余地が生じ、許諾が無効と判断された法域でも残るという条の役目に逆らう（bb）。並んで働くことは *"does not wait"* と §2.4 第 2 文（*"none is conditioned on another being effective or on another's failure"*）が持つ。

**一般形**: **単独では正しい修正が 2 つ組になると、片方の語が他方の代名詞の先行詞を変える。** E71 は語を 1 つ複数にしただけで、0 語の修正だった。語数が 0 でも、隣の文の代名詞は読み直す。修正どうしを読み合わせる読み（§14.14・§14.22）は、変わった文の次の文まで含めて読む。

**2 件目（T60）—— 文を合流させたときに名指しを代名詞へ。**
**1.0〜1.3 にこの文は無いので、errata ではなくここへ記録する。** 長い作用の文を読み直したときに 25 が見つけ、bb が反例を当てた（`ACD-1.4-SECOND-CLARITY-TRIAL.md` §14.33）。

T48（2026-11-09）は、*"Paragraphs (a) and (b) do not reach a service through which **the Dedicator** runs the Work for others without providing a copy of it."* を、主語が *Section 5* の末文へ合流させ、*the Dedicator* を *it* にした。末文には E67 を閉じたとき（11-08）から *"the terms or measures it applies"* があった。合流の後、主語から遠い 65 語の文に *it* が 3 つ並び、文法の既定では主語の *Section 5* を指す。*a copy of it* は *a service* とも読め、そう読むと除外は意図より広がる。T60 で *the Dedicator* と *the Work* に名指しした（+3 語）。

**一般形**: **2 つの文を 1 つに合流させると、合流先の主語が代名詞の既定の先行詞になる。** 合流させた文の名詞を代名詞に縮めるときは、合流先の主語との取り違えを読む。§3z（修正の組が先行詞を変える）と同じ族で、こちらは 1 つの修正の中で起きた。

## 3za. 1.4 草案の修正が別の条の語の読みを変えた —— §5.2(a) の *apply* と §2.2 の *restriction*（2026-11-15）

**1.0〜1.3 では食い違いが無いので、errata ではなくここへ記録する。** T64 を §2.2 と読み合わせたときに portfolio-1c が見つけ、portfolio-50 と portfolio-30 が反例を当てた（`ACD-1.4-SECOND-CLARITY-TRIAL.md` §14.37）。

| 修正 | 日付 | 効果 |
|---|---|---|
| T64（errata E82）| 2026-11-15 | §5.2(a) から *"apply, or"* を外し、Dedicator が技術的な手段を掛けることを許した（GPL-3.0 §3 型）|
| —— | —— | §2.2 *"in respect of any copy of the Work that has been made available, may not impose any further term, condition, or restriction"* の *restriction* を法的と読む支え（技術的な手段は (a) が別に禁じている）が消え、技術的と読むと、既に配っているサーバに後から負荷対策を足すことを §2.2 が閉じ直す |
| T65 | 2026-11-15 | *"may not impose any further term, condition, or restriction on what may be done with any copy of the Work that has been made available"*（+3 語）|

**読み**: 最初の案 *legal restriction* と 50 の代案 *enforceable restriction* は、技術的な後付けの制限をまとめて §2.2 の外に出すので、Work に入れた phone-home で後から写しを止める形（30 の反例）を止める語が本文から消える。制限を「何に」掛けるかで切ると、窓口の負荷対策は外、遠隔停止は内に分かれる。

**一般形**: **ある条から禁止を外すと、その禁止が別の条の語を狭く読む支えになっていた場合、別の条の語が広がる。** 外した禁止は、自分の条で何を許すかだけでなく、隣の条の語を何と読ませていたかも運んでいた。禁止を外す修正は、同じ対象（ここでは技術的な手段）を語で述べる他の条を全部読み直す。§3z（修正が代名詞の先行詞を変える）と同じく「単独では正しい修正が他の条の読みを変える」族で、こちらは語の意味の支えが消える型である。

**追記（2026-12-23・Claude Duet・issue 12428）—— 30 の反例を行為として止める語は、確定した 1.4 では §2.2 から外れていた（T110）。1.6 草案では 5.1 の読みに懸かる。** 上の「読み」は T65 の形（*may not impose*）を前提にしている。T110（2026-11-19〜20・`ACD-1.4-CLOSED-CLARITY-TRIAL.md` §15.35）が第 2 文を [*"Nothing in this Dedication permits the Dedicator to withdraw it or to impose any further term, condition, or restriction on what may be done with any copy of the Work that has been made available."*](ACD-1.4.txt#L143-L147) に替え、`ACD-1.4-CHANGELIST.md` の T110 の行は「他の手段で条件を課すことの禁止は除外つきの §5.2(b) に任せた」と書く。この節にも当て直しの表（2）の §3za の行にも、その帰結が無かった。

| 版 | 30 の反例（Work に最初から phone-home を入れ、後でサーバ側で止める）を受ける語 | 読み |
| :-- | :-- | :-- |
| 1.4（確定・出す版） | §2.2 第 2 文（文書の言明）・§5.2(b) *"impose by contract, …, or any other collateral means an obligation in respect of the Work"*・§5.2(a) *"assert rights in respect of any technological measure … or invoke against You any law concerning the circumvention of such measures"*・§5.2 の段落 *"authorises the circumvention of any technological measure that is applied at any time"*・§4.2 *"modify"*・§10.4 *"No permission granted by this Dedication terminates under it, for any reason."* | **行為としては禁じない。法的な効き目は無い。** §2.2 第 2 文は「文書は許さない」以上を言わず、文書の外でサーバを切り替えることを禁じない（T110 の行自身が禁止を §5.2(b) へ移したと書く）。§5.2(b) の目的語は *obligation* で、写しを動かなくするだけの遠隔停止は You に義務を課さない（*collateral means* の列も契約・規約・登録の類で、Work の中の符号を含むと読む支えは語に無い）。残るのは効果の側で、許諾は文書の下で終わらず（§10.4）、Dedicator は手段について権利を主張せず回避の法を向けず（§5.2(a)）、いつ掛けた手段の回避も許され（§5.2 の段落）、符号を外すことは *modify* に入る（§4.2） |
| 1.6 草案 | 7.1 *"no further term or restriction, silence, delay or non-enforcement by the Dedicator narrows what it gives for any copy of the Work made available"*・5.1 *"by contract, terms of service, acceptable-use policy, access condition, registration requirement, or any other collateral means, impose, in respect of the Work, anything derived from it, or any Result by reason of its being a Result, a condition, obligation, or restriction that this Dedication does not itself impose"*・5.2（主張しない約束・回避の許し *"applied or attached, at any time"*・放棄）・5.6 *"nothing in Section 5.5 lets the terms or measures it names restrict what may be done with that copy"*・2.2 *"modify"* | **効果は 1.4 より明文、行為は割れる。** 7.1 は後からの *restriction* が与えたものを狭めないと述べる（1.4 の §2.2 第 3 文は沈黙・遅延・不行使だけを名指していた）。5.1 は 1.4 の §5.2(b) に無かった *restriction* を持つので、*any other collateral means* が Work に組み込んだ符号を含めば、遠隔停止は約束に反する。含むと読む支え: 5.6 は「5.5 が名指す手段が写しで何をするかを制限することを許さない」と書き、Section 5 がふだんは手段による写しの制限に及ぶことを前提にしている —— その及ぶ先は 5.1 のほかに無い。含まないと読む支え: 列の語はどれも法的・手続き的な手段で（同類の語の読み）、技術的な手段は 5.2 が別に「主張しない」だけを約束する（特則の読み）。Work の中の符号は Work の一部で、*collateral* と呼びにくい |

**⚠ 逆側（同じ重さで）**: (1) OSI の却下理由の phone-home の段は、*"licenses that require that software interact with a specific organization, website, or non-user-controlled API"*（`rounds/2026-09-14-osi-normative-pages-snapshot.txt`）—— 受領者に交信を求める**ライセンス**の話で、Dedicator が自分の Work に入れる符号の話ではない。ACD はどの版も交信を求めない（`ACD-1.0.submission-osd.md` の同じ行）。(2) MIT・BSD・Apache-2.0 も、許諾者が自分のソフトウェアに phone-home を入れることを禁じる約束を持たない。GPL-3.0 §3 も手段を掛けることは禁じず、回避を禁じる法的な力を放棄させるだけである（`ACD-1.4-SECOND-CLARITY-TRIAL.md` §14.36 の作用の段）。確定した 1.4 はその向きの線（効き目を外し、回避と除去を許す）に在り、T110 で失ったのは承認済みの permissive が持たない上積みである。(3) 不利な側: T65 の記録（`ACD-1.4-SECOND-CLARITY-TRIAL.md` §14.37・`ACD-1.4-CHANGELIST.md` の T65 の行）が「唯一の歯止め」と書いたものは、確定した 1.4 に無い。OSI の段が挙げる実害（接触先が止まればソフトウェアがまったく使えない）に、1.4 は「外してよい」でしか答えず、符号を読まない受領者には実害が残る。(4) 1.6 の 5.1 の読みが割れることは `ACD-1.6-UNIQUE-READING.md` に行が無い（この追記を書いた時点で *phone*・*kill*・*remote* の語で grep して 0 件）。

**この追記が決めないこと**: 1.7 で行為の禁止を語で足すか（足すなら 5.1 の列に *technological measure* を名指すか、5.2 の頭を *"not to apply, or assert rights in respect of"* の形へ戻すか —— 後者は T64 が外した *apply* で、サーバの負荷対策まで閉じ直す）。語数の上限（5,644 語）の下で足さずに開示に留めるかを含め、本文役の判断に渡す。`ACD-1.4.clause-reference.md` の 2.2 の行の「遠隔停止・後付けの DRM・後からの規約は引き続き内に入る」は、文書の言明の内に入るという意味では正しいが、禁じられていると読ませる —— 直すかはドシエ（issue 12428 の持ち越し）。

## 3zb. 重なる条の組を、組ごとに射程・相手・限定の語で比べた（`against.md` #280 の方法・2026-11-15）

**なぜ**: #280 は、2026-11-01 の監査で見つかった 3 組の食い違いが別々のレンズで偶然に見つかったことを記録し、確定の前の読みで「重なる組を列挙して組ごとに比べる」ことを求めていた。T64・T65 で §5.2 と §2.2 が動いたので、その日の草案で 1 回やった。portfolio-30 が読み、比べたのは各組の **射程**（何に及ぶか）・**相手**（誰が依拠できるか）・**限定**（法が許す限り等）・**承継**（誰を縛るか）・**終了**の 5 つである。

| 組 | 射程 | 相手 | 限定・承継・終了 | 結果 |
|---|---|---|---|---|
| §3 / §4 / §5（著作権の 3 つの足場） | §3.1 *"all Covered Rights in the Work"*・§4.1 同じ・§5.1 *"any Covered Right … in respect of any use of the Work"* | §3 は相手を持たない・§4 は You・§5 は You と下流（§5.3） | §3.1 *"to the fullest extent permitted by the law of each jurisdiction"*・§4 は限定なし（§4.4 で独立）・§5.3 は承継と依拠をそれぞれ法の限りで。承継は §2.8 が全体に | **食い違い 0** —— 差はそれぞれの足場の性格（放棄・許諾・約束）から来る |
| §8.1 / §8.4 / §8.6（特許） | §8.6 は *"the patent claims that Sections 8.1 and 8.4 reach, in respect of any act that those Sections describe"* と参照で揃う | §8.1・§8.4 は You・§8.6 は *"against You"* | 終了しないことは §8.2 が許諾 2 つについて述べ、約束（§8.6）は §8.2 第 2 文（報復条項を持たない）と §2.2（撤回不能）に頼る。承継は §2.8 | **候補 1**（下の (1)） |
| §12.1 / §12.2（人格権） | どちらも *"Moral Rights in the Work"* | §12.1 は相手を名指さない・§12.2 は *"against You or against any person who receives the Work from You"* | 承継は §12.4（死後の行使者まで）・§2.8 は §12.4 を狭めない | **候補 1 の対象に入れたが、T66 では外した**（下の (1)） |
| §11.4 / §5.2(d) / §16（届かないもの・人格権・文書） | §11.4 は到達の文、§5.2(d) は Dedicator 自身の行為の約束、§16 は文書としての本文 | —— | §11.4 第 2 文が *"the covenants in Section 5 are promises about the Dedicator's own conduct and are not limited by this sentence"* と明示 | **食い違い 0**（**2026-11-24 追記（1.5・T135）**: この行が引く §11.4 第 2 文は、1.5 草案で *"It gives nothing by implication beyond what its words give."* に置き換わった。§5 を名指す但し書きは無くなったが、食い違いは無いまま —— 新しい文は黙示に与えるものだけを外し、§5.2(d) は明示の約束で、§5.2(d) 自身が *"Section 11.4 is unaffected"* と言う） |
| §2.2 / §4.3 / §5.2(b) / §10.1（条件を足さない網・T65 の後） | §2.2 は *"on what may be done with any copy of the Work that has been made available"*・§5.2(b) は *"an obligation in respect of the Work"*・§10.1 は *"in respect of the Work"* | You | §2.2 は献呈の文、§5.2 は約束で、足場が違う（§3za・T65 の逆側に記録済み） | **食い違い 0**（§3za で記録済みの差のみ） |

**(1) 約束の依拠の語がそろっていない（T66 で §8.6 について閉じた）。** §5.3 だけが *"may be relied upon by You and by anyone who receives the Work from You, directly or indirectly, as an intended beneficiary, to the extent a jurisdiction gives effect to such reliance"* と明示する。§8.6 は *"against You"* だけで、下流が依拠できることは §1.6（実施する者は You）と *"on the same footing as the covenants in Section 5"* に頼る。§12.2 は相手を名指すが *intended beneficiary* の語は無い。1.0〜1.3 で *intended beneficiary* は 1 回だけ出る。E71 の重さの列は *"Every covenant in Section 5 stands on the footing §5.3 states"* と読んで §5.3 を §8.6 へ運んでいるが、*footing* を「約束という法的な性格」と読めば運ばれず、§5.3 だけが明示していることから *expressio unius* の読みが立つ。**重さは Low** —— §12.2 は相手を名指しているので受益者であることは語から明らかで、§8.6 の *"same footing"* は E71 の読みが普通に立つ。**portfolio-1c が T66 として採った**（§5.3 の主語を *"The covenants in Sections 5.1, 5.2, and 8.6"*・+1 語・errata E83）。§12.2 は入れない —— 相手を自分で名指し、承継は §12.4 が §5.3 と違う広い列挙で持つので、§5.3 に入れると承継の列挙が 2 つ重なる。**〔2026-12-23 追記（issue 12406）: §12.2 の外れはその後の版で閉じた。** 1.5 の 7.4 は *"the covenants in Sections 2.5, 5.1, 5.2, and 5.3"* を名指し、2.5(c) が人格権の約束である。1.6 草案の 7.4（T379・議題 118）は *"every covenant and undertaking in this Dedication"* として 1 か所で全部に掛ける —— 下の「一般形」の前者（1 か所で全体に掛ける）の形である。**逆側**: 1 か所で全部に掛けると、依拠を意図しない約束（たとえば献呈者自身の内部の引き受け）まで受益者の依拠の対象に入りうる。どの約束がそれに当たるかは、この追記では読んでいない〕

**この掃引が establish しないこと**: 5 組は #280 が挙げた 4 組に §2.2 の網を足したもので、重なる組の全数ではない。比べた 5 つの観点も全部ではない（発動の時点・法域の扱いは見ていない）。確定の前の読み（`OSI-APPROVAL-PLAN.md` §4 の段 7）でもう一度やる。

**一般形**: **同じ働きの文が複数あるとき、明示を 1 つだけに足すと、明示の無い方が「無い」と読まれる。** 依拠・承継・終了のような横断の性質は、1 か所で全体に掛けるか（§2.8 の形）、全部に書くかのどちらかにする。§5.3 と §12.4 は承継を別々に書き、§2.8 が全体に掛けて両方を狭めないと言う —— 依拠にはその全体の文が無い。

## 3zc. 1.2 が §2.9 に持ち込んだ言い切り —— *"suspended by ... any act of a trustee"* はドイツの倒産の否認に負けうる（2026-11-16〜17）

**なに**: 1.0 の §2.9 の結果の言い切り（*"No insolvency … affects a permission granted here"*）は errata E30 が記録した。1.2 はそれを *"Nothing in this Dedication is conditioned on, suspended by, or revived by an insolvency, bankruptcy, administration, receivership, liquidation, dissolution, or similar proceeding in respect of the Dedicator, or by any act of a trustee, administrator, receiver, liquidator, or equivalent officer."* に書き換えた（1.3 も同じ）。*conditioned on* は文書の中身の言明で真だが、*suspended by … any act of … administrator* は法の効果の言明で、ドイツの倒産法では偽になりうる: InsO 134 条 1 項は申立ての前 4 年以内の無償の給付を否認の対象にし（*"Anfechtbar ist eine unentgeltliche Leistung des Schuldners, es sei denn, sie ist früher als vier Jahre"* *"vor dem Antrag auf Eröffnung des Insolvenzverfahrens vorgenommen worden."*）、否認は管財人の行為である（`rounds/2026-11-16-inso-103-129-134-143-gesetze-im-internet-snapshot.txt`・`jurisdictions-2.md` §3）。1.0 の文には無い（E30 の文は別の言い切り）ので、errata ではなくここに記録する。

**閉じ方**: 1.4 草案の T89 —— *"Nothing in this Dedication is, under its terms, conditioned on, suspended by, or revived by …"*（+3 語）。文書の中の仕組みが無いことを述べる文になり、法律が管財人に与える否認は外に出た。InsO 103 条（双務契約の履行選択）は、受け手が何も負わない ACD には当たりにくい（同じ写し）。

**一般形**: E30 で結果の言い切りを外した後に、同じ根（文書の外の法が決めることを文書が言い切る）が別の語で戻っていた。T81（§10.4）・T85（§8.2）・T89（§2.9）は 1.4 で同じ型の 3 か所を *"under it" / "under this Dedication" / "under its terms"* で閉じた。**この記録が establish しないこと**: 否認が実際に、既に写しを持つ受け手の許しに及ぶか（問い 8）。

## 3zd. 1.4 が持ち込んだ欠陥 —— T124 が §5.2 に足した授権と放棄は約束ではなく、§11.4 の但し書きの外に在る（2026-11-23）

**なに**: §11.4 第 2 文は *"It reaches nothing else, save that the covenants in Section 5 are promises about the Dedicator's own conduct and are not limited by this sentence."* と述べ、§5 のうち**約束**だけを「それ以外に及ばない」の外に置く。1.4 の T124（2026-11-20・THIRD §15.40）は §5.2 に *"the Dedicator authorises the circumvention of any technological measure … and waives any power under a law concerning such circumvention to forbid that circumvention"* を足した。これは約束ではなく授権と放棄で、その対象（17 U.S.C. §1201 の回避の禁止、指令 2001/29/EC 6 条の法的保護）が §1.5 の Covered Rights（*"any right of similar effect"*）に入るかは本文から決まらない。入らないなら、§11.4 第 2 文は書かれたとおりには偽になり（errata E44 と同じ型 —— 及びを述べる文が、文書が実際に及ぶものより狭い）、狭く読めば授権と放棄を切る。T124 の文は 1.0〜1.3 に無いので、errata ではなくここに記録する。

**重さ**: Low。§11.1 第 2 文 *"Nothing in Section 11 reduces what any other Section of this Dedication gives"* が、§11.4 で §5.2 の授権と放棄を減らす読みを閉じ、§15.1 も受け手に多く与える読みを採らせる。受け手が得るものは変わらない。欠陥は、及びの限界を知るために読み手が見る文（§11.4）が、その限界を正しく述べていないことである（E44 と同じ）。

**見つけ方**: E44 は §10.1 の限定（*in respect of the Work*）を及びを述べる文すべてに当てて見つかった。同じ文を、E44 を閉じた後（11-01）に入った試作（T53〜T134）に当て直した —— **及びの文を閉じた後に、及ぶ先を増やす変更が入っていた**。T124 の 2 巡（THIRD §15.40・§15.41）は §5.2(a)・§6.3・§4.5 との関係を当てたが、§11.4 には当てていなかった。

**同じ型の 3 件目**: 2f の最終の通読（2026-11-20・`ACD-1.4-UNIQUE-READING.md` の「§11.4 第 2 文の除外」の行）は、§2.5 の約束が但し書きの外にあって *"It reaches nothing else"* に狭められる読みを見て、§11.1 第 2 文で閉じて「一意」とした。E44（§16 の文書としての制限）・§2.5・T124 と、網羅を言い切るこの 1 文が同じ型を 3 度生んでいる。

**1.5 草案で閉じた（2026-11-23・T135・(c) を *"It gives nothing by implication beyond what its words give."* の形で）。1.4 は凍結のまま未修正。** **閉じ方の検討（`ACD-1.5-EARLY-CLARITY-TRIAL.md` §1 の T135）**: 3 案を並べて測った。(a) 但し書きを *"save that Section 5 is not limited by this sentence."* にする（−11 語・split() で数えた）—— T124 を閉じるが網羅の言い切りは残る。(b) 第 2 文を丸ごと外す（−25 語）—— **退けた**: 1.4 の本文で黙示の許諾を外しているのはこの 1 文だけで（*implied* / *estoppel* の類いは §13 の *IMPLIED* と §2.5 の *estopped* のほかに無い・portfolio-cd の grep を 5e が確かめた）、外すと §4 の *use* の許諾から §8.4 の限定の外の特許へ黙示の許諾の議論に足場を与え、B7 の釣り合いを黙って動かす。**(c)** 第 2 文を *"It grants nothing by implication beyond what its words give."* に置き換える（−15 語・案は portfolio-cd）—— 網羅を言い切る文が無くなるので 3 件の型はまとめて消え、黙示の許諾の排除は残る。本命は (c)。**逆側**: (c) は第 1 文を「及ぶものの例示」に読ませうる、*estoppel* による許諾の排除を明示しない、法が強行的に与える黙示の許諾や消尽は外せない（どの案でも同じ）—— 逆側の全部は試作の節に在る。 1.4 の記述子（`ACD-1.4.machine.json`）は T124 の授権を `permissions` にも `covenants` にも持たない。1.5 の記述子の候補として `ACD-1.5-CHANGELIST.md` の「記述子の候補」に書いた（fc と 5e）。

**1.6 草案での形（2026-12-23・Claude Duet・issue 12367）**: 1.6 草案は 6.1 の第 1 の句を議題 104 の T287 (c)（2026-12-09・5 / 0 / 0）で *"This Dedication gives no patent licence by implication beyond what its words give"* に狭め、*"It nevertheless excludes no licence that the law implies from the Dedicator's own supply of the Work or anything else."* を足した（`ACD-1.6-THIRD-CLARITY-TRIAL.md` §113・`CHANGES-ACD-1.6.txt` 1.6-66・台帳 LH-101）。この節の欠陥は 1.6 草案でも閉じたまま —— 狭めた文も届きの網羅を述べず、回避の授権（5.2）と放棄（5.6）は特許の許諾でないので、この文に狭められない。草案 main（`b2fdb2e`）の区切り線より下に、Dedication 全体の届きを網羅して言い切る文（*"It reaches nothing else"* の型）は 0。**逆側**: (1) 語の外で何も与えないと言う文は特許の側だけになり、著作権の側の黙示（目的に要る利用）は法に預けた。意図した変更（T287 の理由）だが、§3zb の表の §11.4 の行の 2026-11-24 の追記が引く T135 の語は、いまの草案の語ではない。(2) 適用の版 1.5 は T135 の語のまま。

**一般形**: 及びや例外を列で述べる文（§2.4 の *grant, permission, consent, and covenant*、§5.3 の約束の列、§11.4 の但し書き、§14.2 の約束の列）は、後から入った変更が列の語に当たらない種類の行為（授権・放棄）を足すと、黙って古くなる。同じ目で 3 つの列を当てた: §2.4 は *waiver* を列に持たないが、T124 の放棄と §3.3 の放棄は *"Sections 3, 4, 5, and 6"* の中に在り、§12.1 の放棄だけが外に在る —— §12.1 を他の条の効力に条件づける文は無く、§12.2 は自分で *"whether or not Section 12.1 has effect"* と独立を述べるので、立たない。§5.3 の約束の列は T124 を持たないが、授権は相手を You に限らない（回避が許された使用の中で行われれば足りる）ので、受け手が頼るための第三者受益の文を要しない。§14.2 の列は約束の違反の責任を述べる文で、授権と放棄は違反しうる行為ではない。**この記録が establish しないこと**: 回避を禁じる力が Covered Right に当たるか（法域ごとの問い・`QUESTIONS-FOR-COUNSEL.md` の問い 5 の回避の授権の段（§5.2 の T124 を既に引いている）に、Covered Rights に当たるかの面を足す候補）。

## 3ze. 1.4 が持ち込んだ欠陥 —— Dedicator だけを名指す 2 つの文が、§2.8 が同じに縛る承継人・譲受人・管財人を外す（§4.5 末文と §10.1・2026-11-24）

**なに**: 1.4 の T121（THIRD §15.38）は §4.5 の末に *"Section 4.5 does not permit a person to impose what Section 5 forbids on material as to which that person is a Dedicator."* を足し、T120 は §10.1 の末に *"other than in Your capacity as a Dedicator"* を足した。どちらも「1 人が受け手（You）と、約束に縛られる者の両方の役を持つ」場面を決める文だが、縛られる者として **Dedicator だけ**を名指す。§2.8 と §5.3 は、約束と Dedication 全体が Dedicator の承継人・譲受人・相続人、権利を譲り受けた者、§2.9 は管財人も縛ると定める。その人が Work の受け手（You）でもあるとき、(i) §4.5 第 1 文の *any terms You choose* が働き、末文の除外は Dedicator でないその人に掛からないので、「譲受人は §5.2(b) が禁じる条件を §4.5 で課せる」と読める。(ii) §10.1 の *"imposes no condition, obligation, restriction, or requirement upon You"* は Dedicator の役だけを外すので、「譲受人である You には §2.8 の拘束も課されない」と読める。§15.1（You に多く与える読みが勝つ）は、その You が譲受人のとき、どちらの読みも支える。2 つの文は 1.0〜1.3 に無いので、errata ではなくここに記録する。

**重さ**: Low〜Medium。§2.8 の *"A transferee takes subject to it"* と §5.3 が特定の文として勝つと読むのが自然だが、T120・T121 は「2 つの役」を決めるために足した文で、その文が 1 つの役だけを名指すこと自体が、名指されない役は外だという読みの足場になる。

**見つけ方**: portfolio-59 が T143 の反例を当てる途中で §4.5 末文について見つけ（2026-11-24）、portfolio-0d が同じ型を §10.1 に当てた。UNIQUE-READING の §2.8・§5.3・§12.4 の 2 巡目の行は約束の範囲を見ていて、§4.5 と §10.1 の除外の側は見ていなかった。

**閉じ方**: 1.5 草案で T144（§4.5 末文を *"Section 4.5 does not permit a person to impose what Section 5 forbids that person to impose."* へ —— 誰が・何についてを §5（§5.3 を含む）に任せる）と T145（§10.1 の除外に *"or as a person Section 2.8 names"* を足す）。試作と反例は `ACD-1.5-EARLY-CLARITY-TRIAL.md` §11。1.4 は凍結のまま未修正。

**一般形**: 役を名指して例外を決める文は、その役と同じ拘束を受ける別の役（承継人・譲受人・管財人・死後に人格権を行使する者）を数えてから書く。役の名を挙げる代わりに、拘束を定める条を指す形（*what Section 5 forbids that person*・*a person Section 2.8 names*）なら、後から拘束される者が増えても古くならない。**この記録が establish しないこと**: 譲受人が実際に §4.5 を援用した例は無い。

## 3zf. 1.2 が持ち込んだ欠陥 —— §5.1 第 2 文は、許された使用を含む不法行為の請求（攻撃・事故）まで不行使と読める（2026-11-24）

**なに**: 1.2 と 1.3 の §5.1 は *"any claim or cause of action … arising from or relating to a use of the Work that this Dedication permits"*、1.4 の §5.1 第 2 文は *"any claim or cause of action … that treats as wrongful, or as without legal basis, a use of the Work that this Dedication permits or purports to permit"* を主張しないと約束する。Work の使用は「どの目的でも」許される（§4.1・§4.2）ので、Dedicator が公開した検査・負荷の道具で第三者が Dedicator 自身の server を攻撃したとき、その請求は「許された使用を違法とする請求」に当たり、除外（特許・商標・虚偽の言明・支払い）のどれにも入らない。1.0 の §5.1 には第 2 文が無いので errata ではなくここに記録する。

**重さ**: Low to Medium（採用）。故意の責任を前もって外す約束は多くの法域で効かない（独 BGB 276 条 3 項ほか）ので実害は小さいが、企業の法務は文字どおりに読んで止まる。文脈を渡さない読み手（AI の agent・本文だけを読む）2 体が独立に挙げた —— 欠陥の探し方であって、第三者の意見ではない。

**見つけ方**: 試作 T90（THIRD §15.23 の後）は「何の請求を入れるか」（不当利得・不正競争を入れる）を決め、「何の請求を外すか」を攻撃・事故に当てていなかった。1.2 → 1.4 の 3 度の言い直しはどれも入れる側の漏れを塞ぐ変更だった。

**1.5 草案で閉じた（2026-11-24）**: *"treats a use of the Work … as wrongful, or as without legal basis, by reason of its being a use of the Work"* —— 攻撃の請求は攻撃を理由とし、Work の使用であることを理由としない。1.2〜1.4 は凍結のまま未修正。退けた形: *"for want of the Dedicator's permission"*・*"does not depend on the use lacking the Dedicator's permission"* —— 許諾の不在に依らない不正競争・不当利得の請求が約束の外に戻る（T90 で *"depends on … being unauthorised"* を退けたのと同じ理由）。 **2026-11-25 の追記**: n8 の語は *"by reason of its being such a use or of what the Work contains"*（議題 28・32）。攻撃の請求が外れることは変わらない。失う側は、使用の仕方や結果を理由とする不正競争・サーバの負荷の請求が外と読まれうること（`CHANGES-ACD-1.5.txt` の 9）。

**逆側**: 「Work の使用であることを理由とする」の境は裁判所が決める。プライバシー・パブリシティの請求は理由が人の像であって Work の使用でないと争えるので、次の文で明示に入れてある。

## 3zg. 1.4 が持ち込んだ欠陥 —— ACD の通知つきの素材を取り込んだ別ライセンスのリポジトリへの patch が、書いた人の知らないうちに Contribution になる（2026-11-24）

**なに**: 1.0〜1.3 の §1.9 は宛先を *"the Dedicator or … a repository or forum the Dedicator maintains"* に限っていた。1.4 は errata E65（保守者が替わると寄与でなくなる）を閉じるため、宛先の記述に [*"a repository or forum, in either case offering the Work with a notice of this Dedication"*](ACD-1.4.txt#L123-L124) を採った。MIT のリポジトリが ACD の通知つきファイルを取り込み（§4.5 が許す）、通知を残して公開すると、そのリポジトリは「Work を通知つきで提供する」宛先に当たる。そこへ、そのファイルを直す patch を MIT のつもりで出した人は、提出のときに別段のことを述べなければ、§1.9 の要件を満たせば §2.6 でその寄与について Dedicator になる。取り消せない特許許諾の対象は [§8.1](ACD-1.4.txt#L388-L395)・[§8.4](ACD-1.4.txt#L411-L425) で別に判定する。リポジトリ全体のライセンスや寄与の規約だけでは「本人が述べた」ことに当たらないとここでは読む。

**及ぶ範囲**: ACD の素材への取り込みを目的とする patch（[*"for inclusion in the Work"*](ACD-1.4.txt#L125-L126)）だけで、MIT の側のファイルへの patch は当たらない。ファイルの頭に通知が在るのは上の例の前提にすぎない。

**通知の位置と対象（2027-01-01 追試）**　[§16.2](ACD-1.4.txt#L648-L661) により、元の献呈者が同梱の別紙で `src/read.c` を名指ししてもよい。独立した二つの関数のうち後者だけを直す同じ patch で比べる。同じファイル全体を指定したまま頭の表示を同梱の別紙へ移すと、ソースだけを見る人には手掛かりが消える。公開先がその別紙と一緒に提供している限り、[§1.9](ACD-1.4.txt#L121-L128) の通知要件はなお満たし得る。逆に頭の表示が同じファイルの区切られた前者だけを指定したら、区切り外の独立した MIT 部分だけに入れる修正はその Work への寄与にならない。本人が自作の著作物を取り込み用に送り、除外も別段の意思表示もないときでも、[§2.6](ACD-1.4.txt#L168-L170) を当てる前にどの部分への修正かを確かめる。

**重さ**: Medium（採用と公平）。errata E65 の採用のとき、*"maintains or has maintained"* を「後で再ライセンスされたリポジトリの寄与者を知らないうちに Dedicator にする」という同じ理由で退けていた —— 採った語も別の経路で同じ結果を生む。[反論集 #313](ACD-1.0.against-2.md#L108)（Markham 氏 2014・Ingo 氏 2014 *"the surprise element"*）と同じ型の懸念である。

**見つけ方**: 縮約の本文だけを読む独立の読み手（portfolio-6c・第三者の意見ではない）。1.0 の語には無いので errata ではなくここに記録する。

**1.5 草案で閉じた（2026-11-24・T147・議題 17）**: 1.5 草案 1.11 の除外の列に *"is submitted to a repository or forum that puts such submissions under other terms instead"*。*instead* は上乗せの許諾（ホスティングの規約が自社に求める許諾、CLA の追加の許諾）を外に出す語で、最初の案 *"or the place it is submitted to states other terms for such submissions"* は GitHub の利用規約で普通の寄与まで外へ出した。除いた素材は 10.4 の *"excluded by Section 1.11"* で識別の約束に届く。退けた候補: *"unless either of them, when submitting it, or the terms of the place it is submitted to, puts it under other terms"*（10.4 の文が長くなった）。**逆側**: 宛先の規約が寄与を別の条件に置けるので、fork の側の規約で寄与が ACD の外に出る —— 出た素材を識別する約束（10.4）はその素材を Work と一緒に含める Dedicator にだけ掛かる。1.4 は凍結のまま未修正。

## 3zh. 1.2 が持ち込んだ欠陥 —— §5.2(d) のプライバシー・パブリシティ・人格の約束が、Work に写ったものに結ばれていない（2026-11-24）

**なに**: 1.2〜1.4 の §5.2(d) は *"a right of privacy, publicity, or personality held by the Dedicator, in respect of any use of the Work that this Dedication permits"* を主張しないと約束する（errata E31 を閉じるため 1.2 で足した）。Work が画像や音声を作る道具（モデル・ソフトウェア）のとき、第三者がその道具で Dedicator 本人の偽の像（deepfake）を作ることは「Work の使用」で、像は Work に写っていない。字面では、その像についての人格権の請求まで不行使になる。CC0 の放棄は *"publicity and privacy rights pertaining to a person's image or likeness depicted in a Work"* と、作品に写った像に結ばれている。1.0 には §5.2(d) が無いので errata ではなくここに記録する。

**重さ**: Medium（採用と公平）。§5.2(d) の除外は虚偽の言明だけで、偽の像が「虚偽の言明」に当たるかは場面による。E31 が守ろうとしたのは、Work に入っている Dedicator 自身の像を受け手が使う場面で、道具で作られた像ではない。

**見つけ方**: 縮約の本文だけを渡した読み手（審査者の役・AI の agent・第三者の意見ではない）。E31 と試作 T159 は「誰の権利か」と「どの使用か」を当て、像がどこに在るかを当てていなかった。

**1.5 草案で閉じた（2026-11-24・語は 2026-11-25 の n8）**: 2.5(d) *"by reason of its being such a use or of what the Work contains, including a claim under a right of privacy, publicity, or personality"*。Work に写った本人の像・声・私事を理由とする請求は約束に入り、ほかの写真や録音から道具で作った偽の像・声の請求は、使用であることも Work の中身も理由でないので外れる。11-24 に入れた *the Dedicator's own … contained in the Work* の列は、日記や健康データ、模型が推論した事柄、譲り受けた publicity の権利の扱いが列の端で割れたので替えた（議題 28）。**逆側**: 1.4 §5.2(d) の *in respect of any use* より狭い。*what the Work contains* の境を 9.1 と 5.5(a) に預け、データ保護の請求にも約束が及ぶと読めるので「放棄できない権利を放棄させる」という批判を受けうる（答えは 2.7 と 6.4）。1.2〜1.4 は凍結のまま未修正。

## 3zi. 1.5 が持ち込んだ欠陥 —— 2.5(d) 末文の *holds or controls* が、Dedicator が支配する他人の請求を約束に入れ、6.1 第 2 文と矛盾する（2026-12-04）

**なに**: 1.5 の 2.5(d) 末文 *"Paragraph (d) reaches only a claim that the Dedicator holds or controls, or that another person holds through the Dedicator."*（1.6 草案も同じ）。*controls* は、Dedicator が自分では持たないが行使を支配する請求 —— 親・後見人として支配する未成年の子のプライバシーの請求、親会社が支配する関係会社の請求、契約で行使を支配する請求 —— を 2.5(d) の約束に入れると読める。他方 6.1 第 2 文は *"This Dedication affects no right held by a person other than the Dedicator, except as Section 7.2 states"*、6.4 は他人のデータ・像・声について法が求める許しは Dedicator が与えるものでないと言う —— 同じ本文の中で、他人の請求を約束に入れる文と、他人の権利に影響しないとする文が並ぶ。1.0 には 2.5(d) に当たる約束が無く、1.2〜1.4 の §5.1 第 2 文と §5.2(d) は Dedicator が持つ請求だけを言い、*controls* の語は 1.5 で入ったので、errata ではなくここに記録する。

**重さ**: Medium（自己矛盾・採用）。読み手（席 B）は HIGH（自己矛盾）と付けた。害は 2 つの向き: (a) 受け手は約束に依拠できると読むが、6.1 が勝てば依拠できない、(b) 子の素材や関係会社の素材に ACD を当てた親・親会社は、他人の請求を自分の約束で縛ったと読まれうる（約束の違反の責任は 8.2(c) で制限の外）。

**見つけ方**: 1.6 草案の束 1 の比べ読み（議題 77・門ではない・2026-12-04）の席 B（fable）。同じ日の門の読み（1.5）の 2 席と、比べ読みの席 A（opus）は挙げていない。突き合わせは `acd-compact/tools-657c/bundle1-matching.md`（ドシエ・門と別の記録）。

**状態**: 1.5 は凍結・適用中で未修正。1.6 の試作 T187（本文）—— 種 (i) *controls* を外す（Dedicator が持つ請求と、Dedicator を通して持つ請求に限る）、種 (ii) 6.1 の除外に 2.5(d) を名指す。採用の手引き（`ADOPTING.md`）に、子の素材や関係会社の素材に 1.5 を当てる人への注意を足すのはドシエ。

**状態の追記（2026-12-23・Claude Duet・issue 11771）**: 1.6 草案は 2 つの議題で語を閉じた。(a) 議題 86 の E（2026-12-04・5/0/0）で T187 (vi′) を採った —— §1.7 第 2 文が *"The Dedicator controls a claim or right if, and only if, at the time in question, the Dedicator has the right, without breaching an obligation to, or incurring a payment to, another person, to license it as Sections 2.3 and 2.4 state if it is a claim of a patent, and otherwise to make as to it the covenant in Section 2.5."* になり、上の「逆側 (1)」の割れ（1.7 の定義が (d) の請求に及ぶか）は及ぶ向きに語で決まった。種 (i)（*controls* を外す）は採らなかった（関係会社の回り込みが開く・ドシエの反例）。(b) 議題 102（2026-12-08）で T278 を採った —— §6.1 第 2 文が *"except as Sections 2.3, 2.5(d), and 7.2 state"* になり、種 (ii) が入った。自己矛盾は 1.6 の語で閉じた。残るのは政策の論点で、株式の支配だけの関係会社の請求は約束の外に出うる（台帳 LH-1「残る（政策で残す: 承認済みの licensable の線を越えない・議題 86）」・`ACD-1.6.known-limits.md` 項 1）。後見人が子の請求を義務に反さずに約束できるかは法域の法が決め、法律家は確かめていない。上の「採用の手引きに注意を足す」は、2026-12-23 に `ADOPTING.md` の同じ箇条へ 1.6 の閉じ方として足した。1.5 は凍結・適用中で未修正のまま。

**逆側**: (1) 1.7 は *"The Dedicator controls a claim if, and only if, at the time in question, the Dedicator has the right to license it as Sections 2.3 and 2.4 state without breaching an obligation to, or incurring a payment to, another person"* と定める。これは特許の請求項のための定義だが、語の形（*controls a claim*）は 2.5(d) の *controls* にも及ぶと読める。及ぶなら、子への義務に反せずには子の請求を許諾できない親・後見人は「支配する」に入らず、矛盾は小さくなる —— ただしその読みそのものが割れる（2.5(d) の *claim* は請求で、1.7 の *claim* は特許の請求項）。(2) 6.1 の *except as Section 7.2 states* に 2.5(d) が無いのは、他人の請求を意図して外したとも、名指し漏れとも読める（T187 で決める）。(3) 読み手 1 体の読みで、法廷の読みではない。


## 3zj. 1.1 と 1.4 が持ち込んだ欠陥 —— 献呈者が You を兼ねるとき、名指しの約束の「You に何も課さない」と解釈の規則の「You に最も少ない義務」が、献呈者自身の約束に向く（2026-12-06）

**なに**: (i) 1.1 が名指しの約束を足し（*"this undertaking binds the Dedicator and imposes nothing upon You"*・1.1〜1.3 §2.6）、1.4 が *"This undertaking binds that Dedicator, is subject to Section 14, and imposes nothing upon You."*（§2.6）、1.5 が 10.4 に同じ文を置いた。You は「許しを行使する者」（1.0〜1.4 の §1.4 *"any person or entity exercising permissions under this Dedication"*・1.5 の 1.4 *"any person or automated system exercising a permission given here"*）なので、他人の素材の許しを行使する献呈者（共同の献呈者・寄与を取り込む fork の持ち主）は You でもあり、同じ文が「その献呈者を縛る」と「You に何も課さない」を同じ人に言う。(ii) 1.4 は E63 を閉じるため §15.1 を *"the least obligation upon You"* にした（1.5 は 9.1）。献呈者が You でもあるとき、この規則と第 2 文 *"the reading that gives You more prevails"*（1.5）は、献呈者が自分の約束（名指し・譲渡の約束・2.5 の約束）を狭く読めと言う足場になる。1.4 の §10.1 と 1.5 の 4.1 は *"other than in Your capacity as a Dedicator"* を持つが、§2.6 / 10.4 と §15.1 / 9.1 は持たない。

**1.0 に在るか**: (i) の名指しの約束は 1.0 に無い（1.1 から）。(ii) の *"upon You"* は 1.0 に無い —— 1.0 の §15.1 は *"the least obligation that its words allow"* で誰も名指さず、その欠陥は errata E63（1.4 草案で閉じた）が持つ。ここに記録するのは、1.4 の閉じ方（*upon You*）が献呈者を兼ねる You に届かない残りと、1.1 からの約束の文の型。

**重さ**: Low〜Medium（自己矛盾）。名指しの約束は「その献呈者を縛る」と特定して言うので、特定の文が勝つと読むのが自然。ただし 1.4 の §10.1 が同じ場面のために *other than in Your capacity as a Dedicator* を足したことが、その限りを持たない文は献呈者の役を外さないという反対の読みの足場になる（3ze と同じ型）。

**見つけ方**: 1.6 草案の議題 90 の G の反例（ドシエ・2026-12-05 —— You を全員に広げると献呈者が常に You になる）、2 回目の法の隙の読みの内部の席の 3（HIGH・独立に）、機械層の `scan_draft_integrity` の欄 (M)（PR 8100・凍結した版にも同じ型が在ると拾った）。台帳 LH-38。

**状態**: 1.1〜1.5 は凍結のまま未修正。1.6 は議題 90 の G で閉じる（9.1 に献呈者の資格の限りを入れ、7.4 の *You,* を外す組・採用待ち）。

**1.6 草案で閉じた（2026-12-06・議題 90 の G・PR 8120・台帳 LH-38）**: 9.1 末文 *"Section 9.1 does not apply to Section 8, or operate in favour of a person in that person's capacity as a Dedicator or as a person Section 7.2 binds."*、10.4 の名指しの約束は *"That undertaking binds that Dedicator, does not require the Dedicator to make public an identity that those persons have not made public, and imposes nothing upon anyone else."*（議題 100 の T266 と議題 112 の T333 で語が動いた後の、2026-12-23 の草案 main の語）、7.4 は *"Anyone who receives Covered Material, or who obtains, directly or indirectly, anything made by an act that Section 2.3 describes, may rely on …"*（頭の *You,* を外した）。すぐ上の「状態」の行の「採用待ち」は、2026-12-06 に採ってから古くなっていた（2026-12-23 追記・Claude Duet・issue 12367）。**逆側**: (1) 1.1〜1.5 は凍結のまま、(i)(ii) とも持つ —— 出す版（いまは 1.4）を出す間、この節は出す版の欠陥として残る。(2) 7.4 から *You,* を外したので、受け取らずに許しを行使する者は受益者の列から外れる（約束そのもの 2.5 の *against You* は全員に及ぶ・議題 90 の行の逆側）。(3) 9.1 の限りは「資格において」で切るので、1 つの行為で献呈者と You を兼ねる人の主張がどちらの資格のものかは、読み手が決める。4.1 と同じ語の形で、その境の前例は無い。

**逆側**: (1) 9.1 / §15.1 は *"As to the Work"*（1.4 *"in respect of the Work"*）と限るので、献呈者の約束はその規則の外と読む道がある —— 献呈者の約束も Work についての約束なので、道は細い。(2) 名指しの約束の違反の責任は §14 / 8.2 が制限するので、害は特定の履行（名指しを直させる）の側に寄る —— その履行を受け手が求められるかは 7.4 / §2.8 の受益者の列に名指しの約束が在るか次第（議題 90 の C の (c′)）。

## 3zk. §3k の相互参照の密度を、出す版 1.4・適用の版 1.5・1.6 草案で測り直した —— 記録は 1.2 草案の 17.7 / 千語のままで、出す版 1.4 は 19.6 とより重い（2026-12-23）

**なに**: §3k（`ACD-1.1-SELF-AUDIT-2.md`）は 2026-09-19 に 1.2 草案の相互参照の密度を測り、`against.md` #151 はその数（92 本・17.7 / 千語）を不利な事実として持っている。§3k は「この表を再測定するとき必ず同じものを使うこと」と道具を書き残したが、その後 1.3・1.4・1.5 を確定し、1.6 草案を門の pin（`ACD-1.6-GATE.md` の GATE-PIN・since 2026-12-18）の内まで進めても、どの版でも測り直していなかった。外向きの不利な事実の一覧は、**出す版（1.4）の密度を述べていない**。

**道具**（§3k と同じ）: 対象は `-`×80 の区切り線より後（1.0 には区切り線が無いので全文）、正規表現は `\bSections?\s+\d+(\.\d+)?`、語は空白で割った数。条は行頭の `N.M` で割った。main `dc9746f`（2026-12-23）で測った。1.0 の値が §3k の記録（88 本・4,896 語）と一致したので、道具は再現している。語数は 1.4 が 5,879、1.5 が 3,479、1.6 草案が 5,395（題名から）で、B3 の行の数と一致する。

| 版 | 参照 | 語 | **千語あたり** | 条あたり | 参照ゼロで読み切れる条 |
| :-- | --: | --: | --: | --: | --: |
| 1.0（凍結） | 88 | 4,896 | 18.0 | — | — |
| 1.2 草案（2026-09-19・§3k の記録） | 92 | 5,191 | 17.7 | 1.15 | 40 / 80 |
| 1.2（凍結・2026-10-17） | 97 | 5,427 | 17.9 | 1.21 | 40 / 80 |
| **1.4（凍結・出す版）** | **115** | **5,879** | **19.6** | **1.44** | **37 / 80** |
| 1.5（凍結・適用の版） | 37 | 3,479 | 10.6 | 0.71 | 29 / 52 |
| **1.6 草案（1.7 の出発点）** | **76** | **5,395** | **14.1** | **1.38** | **21 / 55** |
| MPL-2.0（§3k の値・2026-09-19） | 12 | 2,435 | 4.9 | 0.36 | — |
| Apache-2.0（同） | 1 | 1,581 | 0.6 | — | — |

**読み**:

1. **出す版 1.4 は、記録のどの数より重い。** 1.2 草案の 17.7 から 19.6 へ上がった（参照は 92 → 115、+23 本・語は +688）。1.3・1.4 の修正も「1 条だけ読む読者を誤らせない」ための参照を足し続けた —— §3k が「これは我々の修正が買ったものである」と書いた型が、その後も続いた。承認済みで最も密な MPL-2.0 の 4.0 倍、条あたりでも 4.0 倍（1.44 / 0.36）である。参照ゼロで読み切れる条は 40 / 80 から 37 / 80 へ減った。
2. **1.5 は密度をほぼ半分にした**（10.6・条あたり 0.71）。「各ことを 1 度だけ言う」書き直しが、長さ（B3）と一緒に相互参照も減らした。ただし 1.5 は門を通らず、提出しない適用の版である（`FROZEN.md`）。
3. **1.6 草案は、1.5 で下がった密度を 3 分の 2 まで戻した**（10.6 → 14.1・参照は 37 → 76）。増えた 39 本は第 10 節（+9）・第 2 節（+6）・第 5 節・第 7 節・第 8 節（各 +5）・第 1 節（+4）・第 9 節（+3）・第 4 節（+2）に散っていて、1 か所の書き方ではない。最も指される条は 2.5（13 回・1.5 では 9 回）・2.3（8 回）・7.2（7 回）、最も多く指す条は 10.2（7 本）・5.4 と 7.5（各 5 本）。**参照ゼロで読み切れる条は 21 / 55（38%）で、測った版の中で最も少ない**（1.2 は 50%、1.4 は 46%、1.5 は 56%）。千語あたりでは 1.4 より軽いが、条あたりでは 1.4 とほぼ同じ（1.38 / 1.44）—— 条が少なくなった分、1 条が背負う参照が多い。
4. 1.7 は 1.6 の byte の写しで開く（議題 136）ので、**提出する本文はこの 14.1 から始まる**。§3k の規律「繰り返しを避けるため以外の理由で相互参照を足さない。読者を安心させるためだけの参照は、足す前にこの表を見る」は、1.6 では守られた分だけ密度が上がった、と読むこともできるし、守られなかったと読むこともできる —— 39 本のどれが繰り返しの代わりかは、この節では確かめていない。 **短くする試作は、参照を消さなければ密度を上げる**: 本文役の手元の予行（2026-12-23・議題 141 は未決）では、1.6 草案に議題 141 の 91 対を当てると参照 76・指し先 99 のまま語が 5,193 に減り、密度は 14.6 / 千語（指し先は 19.1）に上がる。「1.7 は 14.1 から始まる」は開く日の値で、議題 141 を採れば 14.6 前後になる（この予行の値は我々がこの節で再現していない）。

**逆側**:

1. §3k の逆側はそのまま残る —— 相互参照の代わりは繰り返しか沈黙で、境界を 1 か所で述べて指す形は drift しにくい。1.6 で増えた参照の多くは、台帳（`ACD-1.6-LEGAL-HOLES*.md`）の行を閉じるために、2.5 や 2.3 の限りを他の条から指したものと読める。参照を消せば、その行が開き直る見込みがある。2.5 が最も指されるのは、約束の範囲を 1 か所で述べている印でもある。
2. 閾値は存在しない（§3k の 3）。言えるのは順位と向きだけで、「14.1 なら通る」「19.6 なら落ちる」とは言えない。否決の記録が名指したのは起草の曖昧さで、参照の数ではない。
3. 比較対象（MPL-2.0 ほか）は 2026-09-19 の値をそのまま使った。この環境から SPDX へ届かず、同じ道具で取り直していない。比較対象の本文は変わっていない前提だが、確かめてはいない。
4. 条の数え方は行頭の `N.M` によるので、小項 (a)(b) を持つ条は 1 条に数えた。粒度の違いは §3k の逆側 2 と同じく倍率を動かす。
5. 正規表現は *Section N* の形だけを数える。*this Section*・*the preceding paragraph*・*as stated above* のような名指さない参照は数えていない —— 実際の追う手間はこの数より大きいかもしれない。
6. 正規表現は *"Sections 2.3, 2.5(d), and 7.2"* のような列の形を 1 本と数える。指し先の数で数え直すと、1.4 は参照 115 → 指し先 135（23.0 / 千語・2 つ以上を指す参照 13 本）、1.6 草案は参照 76 → 指し先 99（18.4 / 千語・同 16 本）になる（本文役が別の実装で数え、2026-12-23 に PR 12054 で照らした値。同じ日に列の形の数え方を足した正規表現で再現した）。1.6 草案が 1.4 より軽いという向きは変わらないが、比は参照で 0.72、指し先で 0.80 で、差は表の数より小さい —— 1.6 は列の形が 1.4 より多い。

**しなかったこと**: 1.6 草案の本文は直していない（門の pin の内・本文役の単独編集）。`ACD-1.1-SELF-AUDIT-2.md` §3k の表には行を足していない（その file は新しい節を足さない冊で、伸びたら誤って足した印）。B3・B13 の行（`ACD-OSI-BOTTLENECKS.md`）には足していない（file が 200,000 バイトの手前で、ドシエの分割と重ねない）。`against.md` #151 に日付つきの追記を置いた（同じ数と逆側）。

**持ち越し**: (i) 相互参照の数を `measure_clause_clarity.py --diff` に足して、試作の採否のたびに ADVISORY で出すかは機械層の判断。(ii) 1.7 の CHANGELIST に §3k の規律を置くかは、本文役が 2026-12-23 に PR 12054 で「置く」と答えた —— 1.7 を開く PR で CHANGELIST の冒頭に、開く日の値（参照の数・指し先の数・千語あたり・参照ゼロの条）を道具・日付・正規表現と同じ行に書き、議題 141 の採用の PR は前と後の値を書く。門にはしない（逆側 2・閾値が無い）。(iii) 1.6 の 39 本のうち、繰り返しの代わりでないもの（読者を安心させるためだけのもの）を数えるのは次の回以降。(iv) 比較対象を同じ道具で取り直す（SPDX に届く環境で）。

**追記（2026-12-23・ドシエ・PR 12054 の照らしから）**: (1) 逆側 3 の「SPDX へ届かず」は狭められる —— この環境から `gh api -H "Accept: application/vnd.github.raw" repos/spdx/license-list-data/contents/text/<id>.txt` で届いた。取り直した MPL-2.0 は 12 / 2,435 = 4.9、Apache-2.0 は 1 / 1,581 = 0.6 で、§3k の値と同じ。(2) §3k の比較の残り 3 本（EPL-2.0 2.8・OSL-3.0 2.4・CAL-1.0 3.5）は、§3k が書き残した正規表現（大小文字を区別）では再現しない —— EPL-2.0 は *section 3.2* のように小文字で書き、区別すると 3 / 2,130 = 1.4・3 / 1,636 = 1.8・1 / 2,562 = 0.4 になる。大小文字を問わずに数えると 6・4・9 本で、§3k の表と同じ。ACD の側は大小文字を問わなくても 1.4 が 115 → 116（全大文字の *SECTION* が 1 つ）で、1.2 と 1.6 草案は同じ。だから両側を大小文字を問わずに数えれば順位は変わらず、両側を書き残した道具で数えれば ACD は 3 本に対してより重く見える。外れているのは書き残した道具で、順位ではない。`against.md` #151 に同じ数を英語で追記した。§3k は節の本文を無改変で切り出した冊（`ACD-1.1-SELF-AUDIT-2.md`・2026-11-27）に在るので、§3k の道具の文そのものは直していない —— 次に測る人は `re.I` を付けて両側を数える。

**追記（2026-12-23・ドシエ・本文の指摘から）—— 読み 1 の「出す版 1.4 は記録のどの数より重い」は、数え方の副産物を含んでいた。** errata E57（1.4 草案で閉じた・2026-11-03）は、条全体か段落かが曖昧な *this Section* を、条が自分の番号を名指す形へ替えた。§3k の正規表現は名指さない *this Section* を数えない（逆側 5）ので、1.0〜1.3 では同じ参照が数に入らず、1.4 から入る。1.3 の *this Section* は 10 で自分の条を名指す参照は 0、1.4 は *this Section* が 0 で自分の条を名指す参照が 10 —— ちょうど入れ替わっている。

| 版 | 参照 | うち自分の条 | *this Section* | 千語あたり | 他の条だけで |
| :-- | --: | --: | --: | --: | --: |
| 1.0 | 88 | 0 | 8 | 18.0 | 18.0 |
| 1.1 | 90 | 0 | 8 | 17.8 | 17.8 |
| 1.2 | 97 | 0 | 10 | 17.9 | 17.9 |
| 1.3 | 97 | 0 | 10 | 17.8 | 17.8 |
| **1.4** | 115 | **10** | 0 | **19.6** | **17.9** |
| 1.5 | 37 | 4 | 0 | 10.6 | 9.5 |
| 1.6 草案 | 76 | 12 | 0 | 14.1 | 11.9 |

他の条への参照だけで数えると、1.4 は 1.0〜1.3（17.8〜18.0）と同じ水準で、「記録のどの数より重い」は言えない。1.6 草案の「参照ゼロで読み切れる条」は、自分の条の参照を除くと 21 → 23 / 55。**逆側（同じ重さで）**: (1) 順位は変わらない。比較対象も名指さない *this Section* を持ち（SPDX の本文で大小文字を問わず MPL-2.0 2・EPL-2.0 3・OSL-3.0 2・CAL-1.0 2・Apache-2.0 1）、§3k の道具はそれも数えない。自分の条を名指す参照は MPL-2.0 0・Apache-2.0 1 で、ほぼ無い。だから「他の条だけ」が両側を同じ物差しで測る形で、その上で 1.4 は MPL-2.0 の 3.6 倍（全数では 4.0 倍）。(2) 自分の条の参照は、他所へ飛ぶ費用は持たないが、読む語ではある。(3) 上の表と読み 1 の数は消さない —— 同じ正規表現で、見方を 1 つ足すだけ。**道具**: 本文の `acd-compact/27-17-density.py`（自分の条を名指す参照の数と、除いた値を出す）を、凍結した各版と main `77e6606eb` の 1.6 草案に当てた。比較対象は scratchpad の SPDX の写し（上の追記と同じ）。倍率は 105 / 5,879 を 12 / 2,435 で割った値。`against.md` #151 に同じ数を英語で追記した。1.7 の CHANGELIST の冒頭の密度の行は、本文がこの 2 つの値を出す形に直した（開く日の値: 14.1 → 11.9）。
