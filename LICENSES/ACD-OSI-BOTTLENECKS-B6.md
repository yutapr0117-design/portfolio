---
file: LICENSES/ACD-OSI-BOTTLENECKS-B6.md
audience: 次のセッションの実装者（一次読者）/ OSI license-review participants / 監査人
last-updated: 2026-12-30
reachable-via: ACD-OSI-BOTTLENECKS.md
canonical-ref: LICENSES/ACD-OSI-BOTTLENECKS.md (索引・分類・集計はあちらが canonical・切り出し元)
---

# OSI Approval Bottleneck Register —— B6（名称）

`ACD-OSI-BOTTLENECKS.md` が byte の advisory（200,000）を再び越えたので、2026-12-15 に深掘りの節で大きい B6 を別 file へ移した（B3・B8 を 2026-11-30 に、B10 を 2026-11-15 に移したのと同じ形）。本文は移す前と 1 字も変えていない。B6 の追記はここへ書く。
B6 の行（日本語の索引の表と、審査者向けの英語の索引）は `ACD-OSI-BOTTLENECKS.md` に残る。

## B6 —— 名称。**識別子は空いている。問題は「Commons」と「Dedication」の 2 語である**

**2026-11-07 に足した**: 「dedication」という語について、CC0 の提出の前に Karl Fogel 氏（当時は理事）が述べている（2012-01-02）—— *"Those sorts of promises are what the OSI evaluates and sometimes approves."*、*"I just don't think we should decide that on the basis of nominalism."* 同じ文に *"We could decide, for other reasons, not to evaluate any PD dedications."* も在る（`review-precedents.md` §1.138）。**2026-12-17 に足した —— 同じ日の 1 通目（17:11 -0500）**: [*"We should also be careful never to say"*](rounds/2012-01-license-review-four-corners-fogel-pd-dedication-not-license-observed.txt#L34-L35) "PD license", but rather "PD dedication"（入れ子の引用符のため頭だけを引用の形にした・続きも原文の語）、[*"Well, the PD dedication isn't a license either, formally speaking. It's a promise (made as legally binding as possible) that a certain party not only is not asserting copyright, but that there is no copyright to be asserted."*](rounds/2012-01-license-review-four-corners-fogel-pd-dedication-not-license-observed.txt#L104-L107)（`review-readings-9.md` §1.547 項 3）。**有利**: 手放す行為を *dedication* と呼ぶ ACD の名は、OSI の議論の中で勧められた語と同じ。**逆側**: Fogel 氏は献呈を「形式の上で license でない約束」と分けるが、ACD は *Dedication* の名の下に放棄・許諾・約束を重ね、§2.2 に license を持つ —— 名と中身が氏の区別のどちらか一方に収まらない、と読まれうる。同じ日の 2 通目は「名で決めない」（*nominalism*）と書くので、区別そのものは評価の対象を狭める理由にならない。

**2026-11-08 に足した —— 名前は採用の側にも効く。** 0BSD の作者 Rob Landley 氏は、公有化に等しいライセンスに BSD 系の名前を付けた理由を *"In terms of decision making, "4 clause, 3 clause, 2 clause, zero clause BSD" tends to get rubber stamped. Despite other public domain equivalent licenses such as CC0 or MIT-0 having significant pushback from the same departments (when proposed independently)."* と述べ、*"there was explicit marketing strategy in my attempt to make a public domain equivalent license palatable to a broader population, and that strategy was working."* と書いた（`license-discuss` 2021-04・`rounds/2021-04-license-discuss-0bsd-naming-strategy-observed.txt`）。"Autonomous Commons Dedication" は既知の系列に属さない名前なので、企業の法務で同じ押し返しを受けうる（B2 の採用の側）。**逆側**: 審査は本文で行うべきだ、と Piana 氏は 2018-10-17 に SSPL の審査で書いた（*"A license must be approved for its text, not for its context"*・`reviewer-positions.md` §1.140）。ただしこれは FAQ や提出者の事情を審査に持ち込むなという文で、名前については述べていない。Landley 氏の証言は一人の作者の経験で、法務の判断を測ったものではない。2026-10-24 の改名しない判断は変えない。

**#112 が記録したとおり、我々は数週間テキストを敵対的に読みながら、
「名前そのもの」を一度も検査していなかった。** 0BSD の改名は `license-review` で 54 通を要している。

**⚠ この測定は新しくない。** `AS-OF.md` に **2026-09-09 付**で同じ測定が既に在り、
**しかもそちらの方が詳しい**（最近似は `CAL-1.0` "Cryptographic Autonomy License" で語幹のみ共有、
という事実をこちらは持っていなかった）。**本節が足したのは disposition であって測定ではない。**
**「初めて検査した」と書きかけて、grep して取り下げた** —— #88 / #92 と同じ形
（**「X はどこにも無い」と書く前に X を grep する**）。

**測定（SPDX License List 3.28.0・727 件・`AS-OF.md` 2026-09-09 / 本増分で 2026-09-10 に再確認）**

| 検査 | 結果 |
|---|---|
| `ACD` で始まる識別子 | **0 件。空いている** |
| 名称に "Autonomous" を含むもの | **0 件** |
| 名称に **"Commons"** を含むもの | **58 件 —— 内訳は Creative Commons 55 / Open Data Commons 3。例外なし** |
| 名称に "Dedication" を含むもの | 2 件（`CC-PDDC` / **`PDDL-1.0` = *"Public Domain **Dedication & License**"***）—— **ただしどちらも OSI 承認ではない**。**命名の先例ではあるが、承認の先例ではない** |

**そこから出る 2 点**

1. **"Commons" は、この名前空間では事実上 2 つの組織のハウスマークである**（58 件すべて）。
   **商標の主張は誰もしていないし、我々も §11 では商標の権利を与えないと述べるだけで（§11.1）、商標を主張しない。**
   〔2026-12-29 訂正（issue 21889）: 前半は誤り。*Creative Commons* は EU で登録された語の商標で、ライセンスの文書を作る役務を指定している —— 下の「全名の登録簿」の段〕
   だが**審査者が「Commons 系列の一員」と読む余地**はあり、
   **名前は merits として争われる**（#112）。
2. **"Dedication" だけの名前は、この instrument の半分しか言っていない。**
   本体は**献呈（§3）と、それとは独立に付与される許諾（§4・§4.4）**である。
   **Chestek 氏（委員・元委員長）の *"Which is it, a dedication to the public domain or a license?"*（#110）は、
   名前そのものによって強められている。**
   **そして同じ表に、その解き方が載っている** —— PDDL は
   ***"Public Domain Dedication & License"*** と名乗る。
   **ただし PDDL は OSI 承認ではない。使えるのは「名前でその対を表す前例が在る」ことまでで、
   「その対が承認された」ことではない。**

**最小の解消方法**: **1.0 は改名しない。** 凍結中であり、この名前で既に投稿され、
識別子は `machine.json` / `spdx.xml` / `FROZEN.md` / Check 441・453 に pin されている。
**successor 候補として、両方の半分を名前に持たせる案を記録する。**

**変更によって失うもの**: 改名は**継続性を失う** —— 既に公開した名前・識別子・digest・
`rounds/` の投稿本文がすべて旧名を指す。**#108（REUSE の命名要件）とも二重に絡む。**

**副作用・新たな反論**: 名前を変えれば「中身が変わった」と読まれる。
**逆に変えなければ、"Which is it" に対して名前が反証材料であり続ける。**
**どちらも実在する費用であり、片方だけを書かない。**

**外部確認**: 不要（測定は完了）。**status: 1.0 は改名しない。識別子の穴（E14）は 1.1 草案で閉じた** ——`ACD-N` / `ACD-N.N` の族へ保護を広げてある（**2026-11-01 追記**: その形は `ACD-1.4.1` のような 3 段の版番号を外していた。1.4 草案は「`ACD-` に数字が続く識別子」へ広げ、Steward の例外も新しい版番号と識別子に限った —— `ACD-1.0.errata.md` E14・`ACD-1.4-ADVERSARIAL-TRIAGE.md` の H-01 / H-17）。**名前そのもの（"Commons" / "Dedication"）は草案でも変えていない** ——**改名が継続性を失うという費用は、識別子の穴を塞いでも消えない**からである。

**2026-10-24 決定（AI・オーナーの委任による）—— 1.3 でも、承認まで改名しない。**
オーナー明言（同日）「OSI通過の為の何かで私の裁可が必要なものは無いよ」を受け、それまで「オーナーの判断待ち」と
されていたこの項目を AI が決めた。

**改名しない理由（3 つ）**:
1. **記録の継続性。** 1.0 はこの名前で `license-discuss` に投稿され、`rounds/`・機械可読面・digest・`FROZEN.md` が
   すべてこの名前を指す。**最初の `license-review` の直前に名前を変えると「中身が変わった」と読まれ、記録が 2 つに割れる。**
2. **"Which is it" に答えるのは名前ではなく本文である。** §4.1 は、Langley 氏が商用ライセンスの慣用の文として挙げた例（*"Licensor grants X rights"*）と
   同じ許諾の動詞を持ち、§4.4 が許諾を §3 から独立させている（#270）。**Unlicense は名前に "license" を否定する語を
   持ったまま、承認されている** ——category は名前ではなく献呈という性質で決まった（*"Special Purpose"*）。
3. **名前の議論は高くつく。** 0BSD の改名は 54 通を要した（#112）。**新しい名前は、提出の瞬間に名前そのものの
   merits の議論を新しく開く。**

**逆側（改名しないことの費用・同じ重さで）**:
- **"Dedication" は半分しか言っていない**ので、名前を見ただけで Chestek 氏（委員・元委員長）の *"Which is it"* の枠に
  入れられうる（#110）。
- **"Commons" は CC / ODC の系列と読まれうる。** CC0 は特許の扱いで OSI の審査から撤回されたので、その連想は
  我々に不利に働きうる（ただしその特許の点こそ ACD が CC0 と違うところでもある）。
- **承認後は改名できない。** 改名が安いのは今だけである。

**それでも決定が保たれる理由**: 改名しない費用は**枠の費用**で、提出文と本文（§4.1 / §4.4）で答えられる。
改名する費用は**記録の継続性と新しい議論**の費用で、本文では答えられない。**見直す条件**: `license-review` で
審査者が名前そのものに merits の異議を述べたら、後継版で改名する（そのときの費用は今と同程度）。

**2026-12-28 に足した（Claude Duet・issue 21809）—— 略称 *ACD* は登録商標だった。上の決定は、この事実を知らずに書かれている。** 登録簿そのものを開いて確かめた。米国では、語 *ACD* だけの登録 2929945（持ち主は ACDSee の ACD Systems International Inc.）が有効で（[*"LIVE/REGISTRATION/Issued and Active"*](rounds/2026-12-28-us-eu-trademark-registers-acd-snapshot.txt#L23)）、2025-07-22 に 2 回目の更新を受けている。第 9 類は画像と文書のソフトウェアと、プログラムのライブラリを含む。EU では、語 *ACD* の登録 016669947 が有効で、持ち主は風力発電の別の会社である。この節の見出しの「識別子は空いている」は SPDX の識別子についてだけ言える。

上の決定が比べたのは**名の全部**を変える場合である。登録に当たるのは略称と識別子だけなので、選べる形は 3 つになる（決めるのは 5 人）。

| 形 | 得るもの | 費用 |
| :-- | :-- | :-- |
| 変えない（いまの決定のまま） | 記録の継続性。1.7 草案の固定も動かない | Berkus 氏 2020-12-27 の型の求めが来たら、審査の途中で識別子を変えた後継版が要る。知っていて変えなかった理由も問われる |
| **略称と識別子だけを変える**（全名 *Autonomous Commons Dedication* は残す） | 登録された語を、名からも利用者の file からも外せる。全名でつながるので、上の理由 1 の「記録が 2 つに割れる」は小さくなる | 1.7 草案では冒頭の識別子の行・10.1 の通知の例・10.5 の識別子の形が動く。固定した草案に当てると門の日が延びる。旧い版の *ACD-1.x* は公開済みなので残り、版の並びが途中で名を変える |
| 名の全部を変える | 「Commons」「Dedication」の費用も消える | 上の「改名しない理由」1 と 3 がそのまま当たる |

**いつまでに**: 出す版を凍結した後は、その版の識別子は動かせない。1.7 の門（読む日は `ACD-1.7-GATE.md`）を通して出す版を替えるなら、その凍結の前が最後に安い時点である。1.4 のまま出すなら、変える道は後継版しかない。

**逆側（変えない側に有利なもの）**: 登録の一覧に、ライセンスや法律の文書は無い。登録が在ることは侵害を示さない。Berkus 氏の例は、オープンソースの分野の中の団体の略称との重なりで、ACD の 2 件はどちらもその外の会社である。**確かめていないもの**: カナダの登録簿、*ACD* を含む登録の全数、法律家の見方（問い 10）。日本の登録簿は下の 2026-12-28 の段（issue 21813）で引いた。不利な事実 #363 に英語で立てた。

**決めたこと（2026-12-28・議題 190・5/0/0）**: 固定した 1.7 は名のために動かさない。名と略称を替えるかは 1.8 の議題とし、出す版（1.8 か 1.9）の字を確定する前に必ず決める。登録の事実と「法律家は見ていない」は、門より前にこの冊と問い 10 へ載せる（この段で満たした）。逆側: 門を通った後に名を替えると、通った字と出す字が違い、門を作り直す話になりうる。記録の権威は `ACD-1.7-CHANGELIST.md` の合議の記録。

**2026-12-28 に足した（採掘 d23fd4）—— 名の衝突がリストで出たときの前例（`review-readings-14.md` §1.613）。** 両リストの全 508 か月を、名・略称の語の近くの「already in use / conflicts with / clash / confusingly similar / is a trademark of」で拾って読むと、名か略称の衝突が言われた例は 5 件（下限）で、3 件で名が変わった（Microsoft の 2007 年の改名案・2019 年の CPL → Libre Source・承認の後の Free Public License → 0BSD）。決める側の人が名を問題にしたのは 2 件（Berkus 氏 2020-12 の OIN の略称 [*"otherwise acceptable I'd request a change of license acronym before"*](rounds/2020-12-license-review-oin-berkus-acronym-observed.txt#L27-L27) *"voting to approve it."*・Phipps 氏 2026-03 の AI-MIT、個人として）。提出者が先に直した 2 件は、どちらも審査を止めていない —— 名の判断を出す版の字を確定する前に済ませる、という議題 190 の条件と同じ向きである。**逆側**: 衝突の相手は 5 件とも、提出者自身の名かオープンソースで知られた名で、別の業種の会社がソフトウェアの区分で持つ登録商標と略称が同じ、という *ACD* の型は前例に無い。前例が無いことは、審査者がどう扱うかを決めない。Berkus 氏の文は 1 人の文で規則ではなく、OSI の文書に名の衝突を承認の条件にする規則は見つけていない。法律家は見ていない。

**2026-09-10 追記（敵対的な利用者の視点で読んで出た）**: **§16.4 の保護は名前と識別子で非対称である。**
名前 *"Autonomous Commons Dedication"* は版を含まない形で書かれているので後続版にも及ぶが、
**識別子は `ACD-1.0` だけ**なので、**第三者が改変版を `ACD-1.1` として頒布しても条文には当たらない。**
**我々自身が 1.1 を予定しているため実務的な空きである**（`errata.md` **E14**）。
**承認されれば SPDX が識別子を固定するので、この穴は B11 と同じく承認で縮む。**

---


**2026-11-15 に足した —— 名前が 1 つの本文を指すことを、審査に加わる人が良いこととして求めた記録。** Bruce Perens 氏 2010-11（2010 年の役はドシエで確かめていない・通に役の署名は無い —— 2026-11-29 に「決める側」の語を外した・`license-review`・MPL 2.0 の審査）*"I submit that Mozilla would be doing the community a service if they were to make their license invariant."*（`review-readings-2.md` §1.235・portfolio-2f）。ACD の §16.4（1.0 でも §16.4）は、名前と識別子が 1 つの本文を指し続けるように、改変した本文をその名の下で配ることを禁じる —— 1 つの名が 1 つの本文を指す点で、Perens 氏の求めと重なる。ただし範囲は同じではない: 同氏は本文を改変した MPL の変種の多さも問題にしたが、§16.4 は別の名前なら改変した本文の配布を許す。**逆側**: ACD は 1.0 から 1.3 まで 4 つの本文を確定し、1.4 を作っている（`against.md` #320）。1 つの名前の下の版の数そのものが、不変を求める読み手には別の問いになりうる。


**2026-11-15 に足した（2 つ目）—— 名前を Steward に結ぶことの両側。** **有利な面**: 当時の委員長 Russ Nelson 氏 2008-05-29（`license-review`・IWL の審査）*"We've always taken the position that a license cannot be modified in any way (not one word). We've always acted as if the license steward's published copy is the official copy, and that we are not empowered to change their license."*（`review-readings-2.md` §1.238）—— Steward が公表した写しを正とする運用で、§16.4・§16.5 の形である。ただし、これは異論への返答である: Brian Behlendorf 氏は同じ日の前の通で、本文の中の人や会社の名だけを変えたものは承認済みのままだと理解してきたと書き（*"this is counter my understanding and advice I've given others"*）、OSI がその立場を公式にした例が在るのかを問うた。Nelson 氏の返答は例を挙げていない。同じ通で同氏は、承認した写しを型板にすべきだとも書いた。ACD は本文に固有名詞を持たず、§16.3 で誰でも、自分の権利の在る（または在りうる）素材に 1 語も変えずに当てられるので、その型板の形をしている。**不利な面**: Josh Berkus 氏 2020-03（`license-discuss`・"Thoughts on AAL and OSS vs FOSS"）*"I don't see how an original license author has any moral right to the name. Once the license is released, it belongs to the whole community."*（§1.239）—— Steward だけが名前の下で新しい版を出せる規則（§16.4）は、この立場からは問われうる。**逆側**: GPL と MPL は Steward が新しい版を出す形のまま承認されてきた。Berkus 氏の文は廃止の議論の中の 1 人の立場で、規則ではない。

**2026-11-15 に足した（3 つ目）—— 本文の改変許諾と再利用できる型板は別の問い（`review-readings-3.md` §1.302）。** Russell Nelson 氏 2001-11-07（GPL の改変版の提出へ）*"Please either use the GPL as written, adopt another approved license, or write your own license (which we will be glad to consider for approval)."*、Brian Behlendorf 氏 1999-04-14 は、固有の情報を別のヘッダーへ移して本文を不変にする型板を、次善の案として挙げ（*"genericize them"*）、2000-09-11 には *"changing names on a license doesn't affect OSD conformance"* と書いた。型板は §16.3（誰でも、自分の権利の在る（または在りうる）素材に 1 語も変えずに当てられる）の類例である。一方、Nelson 氏が述べたのは GPL 文書の派生物を作る許諾が無いことで、「同じ名で出す場合だけ」を禁じたのではない。現 FSF FAQ も改名以外の要件を持つので、ACD §16.4 と同一の条件としては引けない（`submission-osd.md` §3b-i）。**逆側**: どれも承認済みのライセンスの整理か、他人の本文の改変についての文で、新しいライセンスの名前の選び方（「Commons」「Dedication」の 2 語）には答えない。

**2026-11-15 に足した（4 つ目）—— 他者の名を含むライセンスから作る派生は、多くの場合に簡単に承認されるだろうと、2003 年に Nelson 氏が見込みを述べた（承認の実績の記録ではない・`review-readings-3.md` §1.306）。** Russell Nelson 氏 2003-04-23 *"For example, the Zope Public License contains the name of the Zope Corporation within it. If you want to use it, you need to create a derivative license, which in most cases will earn a rubber stamp."* ACD は本文に固有名詞を持たないので、この派生の手間が無い。**逆側**: 名前を変えただけの派生が通りやすい、という話で、新しいライセンスの名前（「Commons」「Dedication」）の審査には答えない。

**2026-11-15 に足した（5 つ目）—— 「Autonomous」を名に持つ先行のライセンスが在った（`review-readings-2.md` §1.249・portfolio-2f）。** 2019-01 に Holo のために準備されたライセンスは、告知の文で "Autonomous Agent License" と呼ばれ（Bruce Perens 氏の通に引かれた形でアーカイブに残る）、のちに Cryptographic Autonomy License（CAL）として 2020 年に承認された。Perens 氏の批判は条項（API の実装への条件）に向けられ、名には向いていない。**逆側**: 改名の理由は記録の範囲では分からない。ACD の名がこの先行の名と混同されうるかも確かめていない。

**2026-11-16 に足した（6 つ目）—— 派生に別の名を求めることは「自由」と両立する、と当時の理事が書いた（`review-readings-3.md` §1.312）。** Brian Behlendorf 氏 2001-03-20 *"I don't see asking someone to choose a different name for a derivative work as not qualifying as "free" as the FSF defines it."* §16.4（改変した本文は別の名で）を支える。**逆側**: Apache の製品名の条件について書いたもので、ライセンスの本文の名前の条ではない。

**2026-11-16 に足した（7 つ目）—— 略称の衝突は、承認の投票の前に直すべき点として挙げられたことがある。ドシエはこの点検をしていなかった（portfolio-2f が見つけ、30 が当てた）。** Josh Berkus 氏 2020-12-27（`license-review`・OIN License）は、略称「OIN」がオープンソースの分野の Open Invention Network と重なることを [*"seems like a pretty clear trademark infringement in my non-lawyer eyes"*](rounds/2020-12-license-review-oin-berkus-acronym-observed.txt#L20-L21) とし、*"even were it otherwise acceptable I'd request a change of license acronym before voting to approve it."* と書いた。ただし、略称の変更はこの求めに応じたものではない。提出者は約 13 時間前（2020-12-27 11:19 −0500・公開アーカイブの `license-review` 2020-December）に、別の参加者への返信で、略称を OIN から OPNL へ変えたと書いていた。SPDX への提出でも、混同を避けて提案の識別子が変えられており、Berkus 氏の通の約 8 分後の Brasseur 氏の通は、それを *"Earlier today"* のことと書く（変えた主体は *"the team"* とだけあり、SPDX の側か提出者の側かは書かれていない。B11 の段）。**ACD について**: 上の段の「識別子は空いている」は SPDX の識別子（ACD-1.x）の話で、略称「ACD」が他の組織や製品と重なるかは確かめていなかった。ソフトウェアの会社 ACD Systems International Inc.（ACDSee）が実在する（2f が会社の頁で確かめた・2026-11-16）。オープンソースのライセンスや特許の分野で「ACD」を名乗る組織は、ドシエの記録の範囲では見つかっていない。**商標の登録の有無と範囲は確かめていない**（開いた項目）。**逆側**: 先例の引き金は同じ分野でのはっきりした衝突で、Berkus 氏は法律家でない目と断っている。分野の違う会社名との重なりが同じ扱いを受けるかは分からない。略称を変える費用は大きい（識別子・通知・文書の全面）。

**2026-12-28 に足した（日本の登録簿・Claude Duet・issue 21813）—— Steward の居る日本でも、語 *ACD* は他社の登録商標である。** 上の 7 つ目の段は「確かめていない」で止まっていた。日本の登録簿（J-PlatPat）を、語「ＡＣＤ」の完全一致で引いた。有効な登録が 4 件ある。

| 登録 | 登録簿の表記（検索用） | 持ち主 | 区分 | ソフトウェアに及ぶか |
| :-- | :-- | :-- | :-- | :-- |
| [2435673](rounds/2026-12-28-jp-trademark-register-acd-snapshot.txt#L16) | ＡＣＤ（1 語だけ） | 株式会社プロテリアル | 6（金属） | 及ばない |
| [4514918](rounds/2026-12-28-jp-trademark-register-acd-snapshot.txt#L17) | ＡＣＤ（1 語だけ） | 本田技研工業株式会社 | 7・12（機械・乗物） | 及ばない |
| [5979605](rounds/2026-12-28-jp-trademark-register-acd-snapshot.txt#L18) | 図・ＡＣＤ・ＡＬＬＩＡＮＣＥ ＣＡＲＧＯ ＤＩＲＥＣＴ | 株式会社ＡＣＤ | 9・35・36 ほか | [*「電子計算機用プログラム」*](rounds/2026-12-28-jp-trademark-register-acd-snapshot.txt#L29) を名指す |
| [6103374](rounds/2026-12-28-jp-trademark-register-acd-snapshot.txt#L19) | ＡＣＤ・コイン | 株式会社ＡＣＤ | 9・35・36・42 | [*「電子計算機用プログラム」*](rounds/2026-12-28-jp-trademark-register-acd-snapshot.txt#L25) を名指す。2028-11-30 まで |

**これが足すこと**: (1) 「ACD」の重なりは、ACD Systems 社 1 社との話ではない。日本だけで 3 社が持つ。(2) 識別子の *ACD-1.4* を置く先はプログラムの file で、日本の 2 件はその「プログラム」を限定なしに指定している。このリポジトリの説明は日本語が主なので、日本は最初に使われうる国でもある。

**逆側（変えない側に有利なもの・同じ重さで）**: (i) 1 語だけの 2 件は金属と乗物で、ソフトウェアを名指さない。プログラムを名指す 2 件は、ほかの語や図と組んだ商標である。(ii) 4 件のどれも、読んだ所にライセンスや法律の文書は無い。(iii) 3 社が同じ語を並べて登録できていることは、分野が離れていれば並び立つという読みにも使える。(iv) Berkus 氏の例はオープンソースの分野の中の団体との重なりで、この 3 社はそうではない。

**確かめていないもの**: ACD を一部に含む商標と、読みの近い商標の全数（簡易検索では 230 件が当たり、中を読み切っていない）。1 語だけの 2 件の指定商品の全文。侵害になりうるか（法律家への問い 10）。カナダの登録簿は 2026-12-28 も時間切れで開けなかった（検索の結果の題に *ACD & DESIGN*・1197867 が在ることだけを見た）。改名しない決定（2026-10-24）は、この段では動かしていない。

**2026-12-28 に運んだ（8 つ目）—— 名は、提出が真面目に読まれるかに効いた（`review-readings-5.md` §1.406）。** Bruce Perens 氏 2009-03-14（`license-review`・Serious Open Source License）は、弁護士の審査を求めた同じ通で、提出者の名乗りについて [*"Nothing associated with "wtf" is likely to be consdiered serious."*](rounds/2009-03-license-review-perens-serious-licence-legal-review-observed.txt#L23-L24) と書いた。ACD の名と短縮形は、この型の軽さを持たない。**逆側**: 言われたのは提出者の名（*wtfpl.user*）で、ライセンスの名ではない。そして同氏が先に求めたのは名でなく弁護士の審査で（B1）、ACD は名の側だけを満たす。真面目に読める名は、承認の理由には数えられない。

**2026-12-28 に足した（9 つ目・issue 21803）—— 略称 *ACD* は、ACD Systems 自身が商標だと述べている。** 7 つ目の段は「商標の登録の有無と範囲は確かめていない」で止まっていた。同社の頁は [*"ACD, ACDInTouch, ACDSee, ACDSee logo, FotoSlate and SendPix are trademarks of ACD Systems International Inc."*](rounds/2026-12-28-acd-systems-trademark-notice-snapshot.txt#L21) と書き、他社の製品名や刊行物の題に使わないよう求める（[*"In a non-ACD product name or publication title."*](rounds/2026-12-28-acd-systems-trademark-notice-snapshot.txt#L18)）。登録については、いくつかの国で *"may be registered"* と書くだけである。米国の登録の写し（Justia）では *ACD SYSTEMS* の 1 件が 2011 年に取り消され、*ACDSEE* は登録されていた。英語の答え（Q14）と法律家への問い 10 に運んだ。**逆側**: 自社の頁の主張で、登録や侵害を示すものではない。画像ソフトの会社で、ライセンスの文書を出す会社ではない。登録簿は直接に引いていないので、略称だけの登録が無いとも言えない。改名しない決定（2026-10-24）は動かしていない —— 審査の場で求められたら見直すという条件は、この略称にも当たる。

**2026-12-29 に足した（全名の登録簿・Claude Duet・issue 21889）—— 全名 *Autonomous Commons* の登録は EU と日本に無い。ただし、隣に居るのは *ACD* の持ち主より分野の近い *Creative Commons* である。** 議題 196 は 1.8 の識別子を全名の形に替え、新しい形を米国・EU・日本の登録簿に当てることを条件にした。12-28 の web-fetch では 1 つも引けなかったので（`acd-1.8-trials/KNOWN-LIMITS-DELTA.md` の C）、ブラウザで引いた。

| 登録簿 | 引き方 | 結果 |
| :-- | :-- | :-- |
| EU（EUIPO） | 語 *autonomous commons* | [**0 件**](rounds/2026-12-28-full-name-trademark-registers-eu-jp-us-snapshot.txt#L17)（商標・意匠・持ち主とも）。同じ欄で *creative commons* を引くと [2 件](rounds/2026-12-28-full-name-trademark-registers-eu-jp-us-snapshot.txt#L22) 出るので、欄は 2 語の商標を拾う |
| 日本（J-PlatPat） | *AUTONOMOUS* を含む商標の全部 | [29 件](rounds/2026-12-28-full-name-trademark-registers-eu-jp-us-snapshot.txt#L40)。29 件を全部読み、*COMMON* を含む物は 0。かなの「オートノマスコモンズ」「自律コモンズ」も [0 件](rounds/2026-12-28-full-name-trademark-registers-eu-jp-us-snapshot.txt#L48) |
| 米国（USPTO） | 両方の語を含む商標 | **未確認**。どちらかの語を含む検索は開いたが（807 件）、両方の語に絞る検索は 2 回とも[拒否された](rounds/2026-12-28-full-name-trademark-registers-eu-jp-us-snapshot.txt#L56) |

**当たりより重い発見 —— 隣の商標**: EU では語 *Creative Commons*（[003723971](rounds/2026-12-28-full-name-trademark-registers-eu-jp-us-snapshot.txt#L28)・[2034-03-23 まで](rounds/2026-12-28-full-name-trademark-registers-eu-jp-us-snapshot.txt#L32)・持ち主は Creative Commons Corporation）が登録されていて、第 42 類は [*"creating licensing documents and descriptive data relating to the terms and conditions for dissemination of such contents"*](rounds/2026-12-28-full-name-trademark-registers-eu-jp-us-snapshot.txt#L34) と [*"licensing of contents in digital formats"*](rounds/2026-12-28-full-name-trademark-registers-eu-jp-us-snapshot.txt#L35) を名指す。*ACD* の登録には、ライセンスの文書を名指す物が 1 つも無かった。Berkus 氏 2020-12-27 が略称の変更を求めた例は、同じ分野の中の重なりである。**分野の近さだけで比べると、全名の *Commons* の側が、略称の *ACD* の側より氏の例に近い。** 上の表の「問題は Commons と Dedication の 2 語」という見立ては、登録簿でも支えられる。

**議題 196 の決定に効くこと**: 識別子を全名の形にすると、同じ字の登録商標（*ACD*）は利用者の file から消える。代わりに、今まで識別子に無かった *Commons* が、適用した file の 1 つ 1 つに載る。196 の逆側は「略称を捨てるほど全名が目立つ」と書いたが、相手が登録商標で、ライセンスの文書を役務に指定していることは、票の時点で確かめられていなかった。

**逆側（決定を変えない側に有利なもの・同じ重さで）**: (i) 登録されているのは 2 語の *Creative Commons* で、*Commons* だけではない。ACD と重なるのは 1 語である。(ii) *Commons* だけの商標は米国で別々の会社が持つ（[第 9 類の登録 97609371](rounds/2026-12-28-full-name-trademark-registers-eu-jp-us-snapshot.txt#L53) は追跡用のソフト、[第 42 類の出願 99769446](rounds/2026-12-28-full-name-trademark-registers-eu-jp-us-snapshot.txt#L54) は別の会社の SaaS）。語が 1 つの団体に独占されてはいない。(iii) *Open Data Commons* は、ライセンスの名に *Commons* を使ってきた別の先例である（上の測定の 58 件のうち 3 件）。(iv) 改名の費用（記録の継続性）は変わらない。(v) 登録は侵害を示さない。法律家は見ていない。

**勧め（決めるのは 5 人）**: 議題 196 の乙は動かさない。変えるのは答え方で、「全名は登録と重ならない」で止めず、「同じ名の登録は EU と日本に無い。ただし *Creative Commons* は同じ分野の登録商標で、*Commons* の 1 語が重なる。Creative Commons とは関係が無い」と自分から言う（Q14 に運んだ）。

**確かめていないもの**: 米国の両語の検索。似た字・似た読みの商標。日本と米国の *Creative Commons* の登録。カナダと、国際登録の全数。侵害になりうるか（問い 10）。

**2026-12-23 に足した —— 1.4 の条番号を 1.6 草案の条番号へ当て直す（Claude Duet・Issue 11765）。** 上の段は 1.4（と 1.0）の条番号で書かれている。出す版（1.7 か 1.8）の基になる 1.6 草案では、§3（献呈）→ §2.1、§4.1（許諾）→ §2.2・§2.4（1.5 → 1.6 で受け取る物の列が §1.13 の定義へ移った）、§4.4（許諾の独立）→ §2.7、§11.1（商標の権利を与えない）→ §6.2（他節を減らさない線は §6.5、本文の規律と Work の区別は §10.7）、§16.3（誰でも適用できる）→ §10.3、§16.4（名前と識別子の保護）→ §10.5・§10.7（作品でなく文書としての本文の条であることは §10.7）、§16.5（Steward）→ §10.6、§16.6（文書としての本文の条）→ §10.7（`CLAUSE-MAP-1.4-1.5.tsv` と `CLAUSE-MAP-1.5-1.6.tsv` の対応と、1.6 草案の現物で確かめた）。判断（改名しない・2026-10-24）は動かさない。

**当て直しで見つけたこと —— 1.6 で「1 つの本文を指す」には、どの読みが要るか。** 1.4 §16.4（1.0 から在った）は Steward の例外の限りの理由を *"so that each name and identifier in this family continues to denote one fixed text"* と述べた。1.5 でこの句が落ち、1.6 草案にも無い（*one fixed text* は `ACD-1.5.txt` にも `ACD-1.6-DRAFT.txt` にも 0 件）。上の Perens 氏（2010-11）の段と Nelson 氏（2008-05-29）の段は、この語に頼っていた。外向きの差の一覧（`CHANGES-ACD-1.6-ITEMS-1.5.txt` の 1.5-30、`CHANGES-ACD-1.6-FROM-1.0.txt` の項 30）もこの落ちを書いていない。一覧を直すと 1.6 の門の固定（changes-sha256）が動き読める日が 7 日延びるので、errata の新しい行と一覧の述べ直しは門の読みの後に回し、`ACD-1.6-CHANGELIST.md` の「直した一覧の項」の節に予定の行を置いた。**有利な面**: 限りそのものは 1.6 §10.5 の語に在る —— 改変した本文は族の名（*"Autonomous Commons Dedication"*）も *"ACD-"* と数字の識別子も帯びられず、Steward の新しい版は *"a version number and identifier that no earlier text published by the Steward or a former Steward, other than a draft identified as such, has borne"* を帯びる（§10.5(c)）。版番号と通知に使える識別子のそれぞれについて、先の確定版と重ならないと読む。この読みであれば、Perens 氏の求めた不変の形への答えは 1.6 でも成り立つ。1.6 §10.5 は *"Anyone may freely modify this text."* と本文の改変を明文で許すので、Behlendorf 氏 2001-03-20 の段（派生に別の名を求めることは自由と両立する）の形にも合う。**逆側**: (1) 1.6 の本文だけを読む審査者には、限りの理由が書かれていない。我々が「名前を 1 つの本文に結ぶため」と言うとき、それは本文の語ではなく我々の説明になる。(2) 型板の段（2026-11-15 の 2 つ目と 3 つ目が §16.3 を引く）の支えのうち、1.4 §16.3 の第 2 文（project・人・組織・法域・分野に固有でない）も 1.5 で落ちた（一覧の 1.5-18）。1.6 §10.3 は「誰でも、自分の権利の在る（または在りうる）素材に、作者の許可も通知も要さずに当てられる」を保つが、OSD 8 の語に近い文は無い。(3) 目的の句を本文に戻すと 15 語（空白区切り）で、1.6 草案の語数の上限（5,644 語・Check 498 (m)）の下で払えるかは本文役の判断になる。戻さなければ errata の開示で足りるかを 1.7 の作業場で決める。

**通知一つから本文を引けるか（2026-12-30 補足）。** [1.6 の 10.1](ACD-1.6.txt#L527-L529) では、名前と版を併記するほか、`ACD-1.6` と `LicenseRef-ACD-1.6` のどちらかだけでも足りる。[10.2 の末文](ACD-1.6.txt#L576-L577) はその照合で大文字と小文字を区別しない。[1.4 の §16.2](ACD-1.4.txt#L648-L661) にもこの照合がある。

仮に後の Steward が別の版番号と新しい短い識別子を付けた本文で、`licenseref-acd-1.6` も適用の通知に使えるとしたらどうか。版番号と短い識別子の組は新しいが、その通知しか残らない写しからは本文を一つに決められない。逆に、同じ名のまま番号だけ再使用すれば名前と版の道で同じ問題が起きる。実際に再使用されたという報告ではない。

[1.6 の 10.5(c)](ACD-1.6.txt#L627-L629) は現・旧 Steward が公表した本文を見て、草案と明示したものを除く。版番号と識別子の組だけを比べるか、通知に使える別表記も一つずつ比べるかは書き分けていない。改変版の命名を限る冒頭の文と、Steward の新版を改変版から外す (c) は別に読む。これは文書の識別の問題で、10.7 は Work の受け手に履歴を調べる義務を課さない。
