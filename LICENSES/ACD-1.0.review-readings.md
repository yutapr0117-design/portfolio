---
file: LICENSES/ACD-1.0.review-readings.md
audience: OSI license-review / license-discuss participants, licence reviewers, 監査人
last-updated: 2026-12-17
canonical-ref: LICENSES/ACD-1.0.reviewer-positions.md (主題ごとの記録) / LICENSES/ACD-1.0.gap-measurements.md (差の測定) / LICENSES/ACD-1.0.against.md
---

# 未読のスレッドと審査の帰結を読んだ記録（§1.164 以降）

`ACD-1.0.reviewer-positions.md`（§1.155〜§1.159）と `ACD-1.0.gap-measurements.md`（§1.154・§1.160〜§1.163）が予算の 900 行に近づいたので、2026-11-09 から新しい節をここに置く。**既存の節は動かしていない**ので、他の文書の `§1.1xx` の参照はそのまま元の文書で解決する。§1.xx は `ACD-1.0.*.md` の共有の採番で、この文書は §1.164 から続ける。

どの節も、原文を引き、発言者と日付を書き、ACD への当たり方と逆側を同じ表に置き、最後に「この節が establish しないこと」を書く。引用の原文は `rounds/` に置く。

## 1.164 CC0 の審査で、決める側が特許について述べたこと（記録に無かった段落）（2012-02）（2026-11-09）

`rounds/2012-02-license-review-cc0-submission-patent-statements-observed.txt`。§1.138 は審査の本体を読んだが、ここに置く段落は引いていなかった。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"I suspect, or at least would like to think, that if Creative Commons were drafting CC0 today, knowing that CC0 would be enthusiastically applied to software as well as to nonsoftware content, those two words "or patent" might not be in the document, and something else might be there in its place"* | Richard Fontana 氏 2012-02-18 | Fontana 氏は、ソフトウェアへの適用を予見していたなら CC0 の "or patent" の 2 語は無く、その場所に別のものが在ったかもしれないと述べた（代わりの文言は特定していない）。ACD §8 は、その場所に明示の許諾を置く設計で、比較できる一つの形である。同じ日に同氏は *"I've encouraged use of CC0 by Red Hat developers for certain things (such as sample code or other kinds of relatively small pieces of code)"* とも書いた |
| *"Requiring an explicit patent grant in new licenses /might/ be over-reaching. Being sensitive about disclaimers of patent grants and their potential to harm developers is probably appropriate."* | Bruce Perens 氏 2012-02-17 | Perens 氏は、新規ライセンスすべてに明示の特許許諾を求めることには行き過ぎの可能性があり、明示の除外による開発者への影響には注意を払うのが妥当だと述べた。要件の有無を決定した通ではない。ACD は除外をしない側に立つ —— 1.4 の §8.3 は、§8.1・§8.4 の行為について特許の請求を留保しないと書き、明示の許諾を置く。1.5 はその文を持たない（門の席 A の LOW）が、2.3 で明示の許諾を置く。比べるべきは、許諾が届く範囲である |
| *"We decided long ago that patents -- or any other screwy laws one country or another might invent -- are beyond the remit of OSI to worry about."* | Russ Nelson 氏 2012-02-17 | 逆側。特許は OSI の判断の外、という立場（#233 の対称性と同じ人）。同じ審査で委員会の報告は 4(a)（特許の除外）を理由に不承認を勧めた（*"Recommend disapprove"*・§1.138） |
| 承認済みライセンスを「patent」の語の有無で分けて調べ、*"So we're sort of approaching CC0 territory but aren't squarely in it, with existing OSI-approved licenses, as far as I can tell."* | Karl Fogel 氏 2012-02-18 | 特許を明示に除く承認済みの先例が無かったという調べ。ACD はその逆側（明示の許諾）に立つ |
| BSD・MIT・CC0 では特許の許諾は黙示で、*"there is possibly an unfortunate assumption by some here that implied patent licenses are enforceable in all jurisdictions"* | Lawrence Rosen 氏 2012-02-20 | 黙示の許諾に頼らず明示する理由。§8.3 の *"A dedication that gives away copyright while withholding patent rights leaves the recipient exposed"* と同じ向き |
| CC0 が付けられる作品について *"artistic works can be infringing of machine, process, and composition patents"* | Bruce Perens 氏 2012-02-20 | ソフトウェアでない作品にも特許が掛かる、という見方。ACD の §8 はデータや文書の Work にも及ぶ（B15 の主題の広さと同じ向き） |

**読み。** CC0 の審査では、明示の許諾を要件にする声（DiBona 氏 2012-03・§1.138）と、特許は OSI の判断の外とする声（Nelson 氏）の間に、「要件ではないが除外は害」という線（Perens 氏）と、「今なら除外の語は無いだろう」という見方（Fontana 氏）があった。ACD の §8 は除外の代わりに明示の許諾を置く形で、この線の上に立つ。

**この節が establish しないこと。** どれも個人の発言で、CC0 の審査の帰結は CC の取り下げである。Fontana 氏の期待は CC0 についてのもので、ACD の §8.4（モデルと出力）までは述べていない。

## 1.165 著作権の無いものに特許だけを許諾するとき —— オープンソースと両立する条件（2002・2005）（2026-11-09）

`rounds/2002-to-2005-license-discuss-standalone-patent-licences-observed.txt`。どれも Lawrence Rosen 氏の発言。

| 発言 | ACD への当たり方 |
| :-- | :-- |
| *"if the only thing that is being contributed is a patent without any copyrightable subject matter, then a standalone patent license would be needed. But that patent license must be compatible with open source. It cannot impose conditions that are incompatible with open source."*（2005-01-11） | ACD の §8 は §3・§4 に依存せずに働き（§2.4・§8.6）、素材に著作権が成立しなくても、§8 の対象行為に献呈者が所有・支配する請求項が及ぶかは別に判断する（§8.1・§8.4・§8.5）。§9.2 は権利の存在を表明せず、それ自体が特許を許諾する条項でもない。条件を 1 つも持たない（§8.2・§10.1）ので、この線の内側にある |
| *"To be compatible with open source, the patent license must at least extend to the creation of conforming implementations, and it must not forbid non-conforming implementations."*（2005-01-14） | この発言は、適合実装の作成まで特許許諾を及ぼすことと、非適合実装を禁止しないことを別々に求める。ACD-1.4 §8.1 は Work とその派生物について、献呈者が保有・支配する請求項と提供時の Work の内容に由来する侵害に許諾を限る。ある標準への適合だけで、独立実装がこの許諾を得るとはいえない。他方、1.4 の §8.1 は *"the Work or anything derived from it"* に及び、ACD は条件を課さないので（1.4 の §10.1）、非適合の実装を禁じない —— 発言の後半の求めには当たる |
| W3C の特許方針の議論で、許諾を標準の実装に限る案について *"Open source representatives were almost alone in lobbying for a patent license of unlimited scope."*、OSL と AFL の許諾は特定の実装に結ばれず *"are broader than the W3C patent grant."*（2002-11-21） | オープンソースの側は範囲の広い特許の許諾を求めていた、という記録。§8.4 の伸びの向きと合う。逆側: 同じ通は *"In most cases this field of use limitation will have little practical effect."* とも述べ、特許を持つ側の多くは限定を求めた（B7） |

**この節が establish しないこと。** どれも 2002 年と 2005 年の個人の発言で、OSI の決定ではない。標準の特許方針の文脈で述べられたもので、ACD のような献呈を論じたものではない。

## 1.166 新しい概念を持つライセンスを、弁護士が起草して出し、2 か月半後に提出者が自分で止めた —— Tidepool の審査（2013-10〜12）（2026-11-09）

`rounds/2013-10-to-12-license-review-tidepool-health-data-observed-1of2.txt` と `-2of2.txt`（13 通）。非営利の Tidepool Project が、1 型糖尿病の機器のデータを扱うソフトウェアのために出したライセンスで、提出者は *"The Tidepool license is permissive as to source code, and "copyleft" as to the open data requirement."* と書いた。ソフトウェアを使って健康データを集める者に、そのデータを本人へ開くことを求める条件を持つ。委員長の 2013-10-09 の報告は [*"Discussion is ongoing and active."*](rounds/2013-10-to-12-license-review-tidepool-health-data-observed-1of2.txt#L577-L577)・[*"No recommendation at this time."*](rounds/2013-10-to-12-license-review-tidepool-health-data-observed-1of2.txt#L579-L579) だった。2013-12-19 に提出者は、コードの大半を BSD-2-Clause で、一部を GPLv2 で出すと書き、ライセンスは GitHub で練り続け *"when we feel we have achieved a reasonable consensus on the Tidepool License and attained OSI compliance"* に移すとした。`license-review` の 2013-11〜2014-12 について、調査した件名からは、その後の議論や最終決定を特定できなかった（件名に残る報告の題を除く）。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| [*"The license was drafted by Heather Meeker of Greenberg Traurig, who also participated in the creation of the Mozilla licenses."*](rounds/2013-10-to-12-license-review-tidepool-health-data-observed-1of2.txt#L47-L47)（提出文の "Legal Review" の節） | Howard Look 氏（提出者）2013-10-05 | B1。弁護士の起草は提出文に節を立てて書かれ、それでも 2 か月半で提出者が止めた。UPL（`gap-measurements.md` §1.154）と並んで、弁護士の関与が承認を決めなかった例になる。**逆側**: 止めた理由は審査の否定ではなく、提出者自身の *"getting a new open source license right is hard - especially one with novel concepts such as the Tidepool License."*（2013-12-19）で、コードの公開を待てなかったことが大きい |
| [*"These are a combination of policy issues and textual interpretation (where the main relevant texts are this license and the OSD)."*](rounds/2013-10-to-12-license-review-tidepool-health-data-observed-1of2.txt#L482-L483)・*"Not sure how much more useful lawyers qua lawyers are, in general, for things like this."* 同じ通に Rosen 氏が *"+1."* | Richard Fontana 氏 2013-10-11、Lawrence Rosen 氏 2013-10-13 | B1。Berkus 氏の [*"That's a lawyer question, really; the license certainly looks open source from a developer perspective."*](rounds/2013-10-to-12-license-review-tidepool-health-data-observed-1of2.txt#L445-L447)（2013-10-10、OSD に適合し独自かという問いについて）への返事で、OSD 適合の問いは政策と文言の解釈だとした。2017 年の同氏の発言（`reviewer-positions.md` §1.156）と同じ向きで、4 年早い。**逆側**: 同じ通は *"Lawyers may be able to provide some insight, especially regarding how the license itself is likely to be interpreted in practice."* とも書く。ACD の新しい条項（§8.4、§7、§12）が実務でどう読まれるかは、まさにこの範囲で、我々はそれを持っていない |
| [*"its provisions are fairly easy to understand, and it does not appear to duplicate any existing license."*](rounds/2013-10-to-12-license-review-tidepool-health-data-observed-1of2.txt#L153-L154) | Josh Berkus 氏（開発者として）2013-10-05 | B10・B13。Berkus 氏は開発者として、Tidepool は理解しやすく、既存ライセンスと重複するようには見えないと述べた。ACD の差については B10 の条文比較が提出者の根拠である。**逆側**: ACD の 4,896 語（B3）は読み手の負担になりうるが、この発言では両本文の読みやすさを比較していない。ただし Berkus 氏が開発者として置いた基準（理解しやすさ）に当てれば、ACD は長さの点で不利な側に立つ |
| *"Completely unrelated to approval, have you thought of simply calling it the Health Data Software License?"* | Josh Berkus 氏 2013-10-05 | B6。steward の名を外した一般的な名前を勧めたが、本人が承認とは関係ないと断っている。Behlendorf 氏も *"Same reason we've tried to avoid vendor-specific licenses."*（2013-10-07）と書いた。ACD の名前は steward の名を含まない。**逆側**: 名前は承認の基準として述べられていないので、有利にも数えない |
| *"asking whether there are new kinds of rights worthy of protecting with the same kinds of nuances and range that we've managed with protecting access to source code and the rights to modify."* | Brian Behlendorf 氏 2013-10-07 | B10。Behlendorf 氏は、ソースへのアクセスや改変の権利と同様に、保護すべき別種の権利があるかを問いかけた。新ライセンスの必要性や、Tidepool の条項でその目的が達成できることを認めた発言ではない。**逆側（同じ通）**: *"it'd be great to avoid a proliferation of licenses with the same terms only because someone decided their personal data use cases weren't primarily"* 健康 —— 分野の名だけで分かれる同じ条件のライセンスは proliferation と読まれる。ACD を「AI 向けの CC0」と読む人には、この懸念がそのまま当たる。ACD の差は分野の名ではなく、条項の働き（§8 の特許、§7 のデータベース権、§9 の Machine-Generated Material）で立てる必要がある（#316） |
| *"Despite what the OSD literally says or doesn't say, there is an expectation in open source that there is some large zone of software user privacy"*・*"The key idea is that open source licenses are supposed to be highly unburdensome"* | Richard Fontana 氏 2013-10-07 | Fontana 氏は、内部利用にも及ぶ Tidepool の条件について、利用者のプライバシーと負担の軽さへの期待を述べた。個人が挙げた期待で、ここで OSD に独立のプライバシー要件が加わったわけではない。Cowan 氏も機械可読の形を求める部分に *"In any case, this is a technology restriction which looks to me to violate OSD #10."*（2013-10-06）と書いた。ACD は使用にも頒布にも条件を置かない（§10.1）ので、どちらにも当たらない。**逆側**: これは条件を持つライセンスへの基準で、条件が無いことを利点として述べたものではない |
| *"Given that you have decided to dual-license your software under GPLv3 (an OSI-approved license) and this new license, why are you seeking OSI approval for the new license?"* | Richard Fontana 氏 2013-10-06 | B10。承認がなぜ要るのかを、審査する側が提出者に問うた。提出者は 2013-10-24 に、繰り返し受けた懸念の 1 つとして *"3) Concern about us offering a new license at all"* を挙げた。ACD も同じ問い（なぜ既存のものと特許の許諾の組み合わせではないか）を受ける。**逆側**: Fontana 氏の問いは二重許諾を前提にしたもので、ACD は二重許諾ではない |
| *"They are the experts on privacy of electronic information and the licensing of non-software."*・*"Most of us are not also on those lists so please let us know if they recommend your license."* | Lawrence Rosen 氏 2013-10-13 | B15。ソフトウェアでないものの許諾について、審査に近い人が Creative Commons と EFF のリストを専門の場として挙げた。ACD の §1.2 は data と audiovisual material を含む。**逆側**: これは健康データの扱いに条件を課すライセンスへの発言で、OSI がソフトウェアでないものを含むライセンスを審査しないという意味ではない（data files を主題に明記したライセンスの承認は 2 度ある・`review-outcomes.md` §1.119） |
| *"I believe that because this license is coming from NASA, it should be held to a relatively high standard. I think there is a natural bias in favor of approval of the license (because of NASA's prominence, technological and cultural, as a US government agency, and because OSI has certified a predecessor license)."* | Richard Fontana 氏 2013-10-31（同じ報告のスレッドで、NOSA 2.0 について） | B12・B2。steward が著名だと承認へ自然に偏る、と審査する側の人が認め、だから高い基準で見ると述べた。ACD には著名さも先行の承認も無いので、この偏りは働かない。**逆側（有利）**: 同じ文は著名さを補正すべきだという立場で、著名でない提出者を不利に扱えとは言っていない。NOSA 2.0 は著名さがあっても 3 年半決まらなかった（`review-outcomes.md` §1.118・#317） |

**読み。** Tidepool の審査で論点になったのは、ほぼ全部が「使う者に課す条件」（データを開く義務、その形、期間、研究の例外、内部の使用）だった。ACD の新しさは条件ではなく、許諾の範囲（§8・§7・§9）にある。だから Tidepool で効いた反対の多くは ACD に当たらない。当たるのは、弁護士の関与（B1）、新しいライセンスを出すこと自体への懸念（B10）、分野の名で分かれるライセンスへの懸念（B10）、ソフトウェアでないものの専門の場（B15）、steward の著名さ（B12）の 5 つである。**有利な面**: 提出者が止めたのは審査の否定によるものではなく、待つ間コードを公開できなかったからである。ACD は 1.3 をこのリポジトリに適用したまま審査を待てるので、この理由で止まることは無い。**不利な面**: 提出者が止めた時点で、提出したライセンスで出したコードは無く、利用は既存の承認済みライセンスへ移った。新しいライセンスの利用が 1 件のまま審査が長引くのは、B2 の形と同じである。

**この節が establish しないこと。** どの発言も個人のもので、OSI の決定ではない。Tidepool は承認も不承認もされず、提出者が自分で止めた。委員長の報告は勧告をしていない。Tidepool のライセンスは条件を持ち、ACD は持たないので、Tidepool の帰結から ACD の帰結は導けない。弁護士の起草が承認を決めなかったことは、弁護士の関与が不要だということを意味しない。

## 1.167 委員長が「差は小さく価値も限られる」と書いたライセンスを、OSD 適合を理由に承認へ勧めた —— MirOS Licence（2008-07〜09）（2026-11-09）

`rounds/2008-07-to-09-license-review-miros-licence-approval-observed.txt`（8 通）。2008-07 の Nelson 氏の 2 通（*"not improvement *enough*"* と 2 つの学派）は `rounds/1999-to-2026-license-lists-unread-threads-cited-observed-4of5.txt` に在り、#302 が引いている。

**経過。** Thorsten Glaser 氏は 2008-07-05 に MirOS Licence を出し直した。提出文は自分のライセンスを *"clearly not a licence most people would want to use"* と書き、利用を「大きいプロジェクト 1 つと小さいもの 2〜3」とした。委員長の Russ Nelson 氏は 7 月に、既存のライセンスへ移るよう求め、2008-07-13 には *"Approve your license? LOTS and LOTS of people have told us not to do that. Basically, you're out-voted."* と書いた。同じ通は *"Even the entire license review committee's opinion doesn't necessarily carry the day."*・*"The MirOS License will go before the board for a vote."* とも書く。2 か月後、同じ委員長の報告（2008-09-07）は次のとおりだった —— *"The license is obviously OSD compliant, but it is Yet Another academic license of limited difference and limited value. I've asked him to use an existing academic license, but he refuses."*、そして *"Recommend: approval"*。理事会の 2008-09-10 の議事録は、RTEMS と UJIL についての修正を付けて報告を受け入れたと記録し、MirOS については、OSD に適合するので承認すべきだが、独自のことをしていないので推奨のライセンスにはならない、という趣旨を書く（https://opensource.org/meeting-minutes/minutes20080910/ を 2026-11-09 に要約する道具で読んだ。逐語の写しは置いていない）。OSI のライセンス一覧の API（`opensource.org_api_licenses.json`・2026-10-27 取得）は MirOS の承認日を 20080910 とする。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"The license is obviously OSD compliant, but it is Yet Another academic license of limited difference and limited value."*・*"Recommend: approval"* | Russ Nelson 氏（委員長）2008-09-07 | B10。差が小さく、提出者が既存のライセンスへの移行を断っても、OSD に適合することで承認が勧められた。**逆側**: 議事録の趣旨は「承認するが推奨はしない」で、2017 年の「承認して目立つ一覧には載せない」（#315）と同じ形である。同じ委員長は同じ年の 2008-05 に、MIT/X11 に近い別のライセンスに *"Recommend: rejection for similarity"* を出している（#302）。どこからが「似すぎ」かの線は、読んだ記録には無い |
| *"Approve your license? LOTS and LOTS of people have told us not to do that. Basically, you're out-voted."* | Russ Nelson 氏 2008-07-13 | B2・B10。7 月のリストの反対は、9 月の帰結を決めなかった。**逆側**: 7 月から 9 月の間に何が変わったかは、読んだ記録には書かれていない。2 か月後の勧告を「反対があっても通る」の一般則として読むことはできない |
| *"it is in active use, and because some platforms (such as BerliOS/Sourceforge/...) discriminate against licences that are not OSI approved"*、同じ人が 2008-07-09 に *"weak argumentation base here"* | Thorsten Glaser 氏（提出者）2008-07-08 | B2。利用の少なさと論拠の弱さを提出者自身が認めた提出が承認された。ACD の提出文も不利な事実を自分から述べる。**逆側**: MirOS には MirOS Project の開発者と外部の利用者があった。ACD の利用は本リポジトリ 1 件である |
| *"only used in code copyrighted by you"*、別の通で *"but I'd like to hear some stronger statement from actual European developers before I consider that a 'sufficient' reason for a new license."* | Ernest Prabhakar 氏（理事会オブザーバー・2007-09〜2009-04 の通で "OSI Board Observer" と署名（2008-07 の前後を挟む）。2008-07 の通は名だけ。理事だった記録はアーカイブに無い・2026-11-27 に訂正）2008-07-09、2008-07-10 | B2・B10。理事会オブザーバーの問いは、legacy でない新しいライセンスに十分な理由があるか、だった。ACD はまさに「steward の作品にだけ使われている新しいライセンス」の位置にある。**有利な面**: 同じ位置の MirOS は 2 か月後に承認された。**重さ**: オブザーバーは理事会の票を持たないので、決める側の問いとしての重みは理事の問いより低い |
| *"which has the interesting side-effect that the MirOS Licence also conforms to the Open Knowledge Definition (at least I think)"*（"software" の代わりに "work" の語を使ったことについて） | Thorsten Glaser 氏 2008-07-05 | B15。ソフトウェアに限らない "work" を対象に書かれたと提出文が述べたライセンスが承認された。読んだ範囲では、この点への反対は無い。data files を明記したライセンスの承認 2 件（`review-outcomes.md` §1.119）に並ぶ。**逆側**: MirOS は BSD 型の短い許諾で、ACD の §1.2 のようにソフトウェアでないものを列挙してはいない。2023 年の理事会の判断（B15）は 15 年後である |
| *"Anything multiply licensed, where at least one license is OSI-compliant, is obviously open source."* | John Cowan 氏 2008-09-07（同じ報告の RTEMS についての返信、`license-discuss`） | B4。Cowan 氏が述べたのは受領者が選ぶ二重許諾（どれか 1 つ）で、§2.4 は足場を重ねて働かせる（全部が同時に）ので、この言葉はそのままでは当たらない。ACD でも同じ結論（§4 が単独で OSD に適合すれば、§3 と §5 が並んでもオープンでなくならない）になるのは、§10.1 によってどの足場も You に条件を課さず、重ねても自由が減らないからである（2026-11-09、portfolio-aa の指摘で支えの主語を Cowan 氏から §10.1 へ移した）。**逆側**: 足場の一方が条件を持つ組には、この読みは当たらない。Cowan 氏の発言は個人のものである |

**読み。** #302 は MirOS を「OSD に適合しても承認しない」の系譜に入れて引いていたが、MirOS は承認された。7 月の反対の記録と、9 月の勧告と、承認日は、別のスレッドと別の文書に分かれていた。議論の記録に帰結は無い（`reviewer-positions.md` §1.142 と同じ教訓）。2008 年の委員会は、差の小ささも、提出者が既存のライセンスを断ったことも、利用の少なさも理由にせず、OSD への適合で承認を勧め、推奨はしなかった。ACD の提出が狙えるのは、少なくともこの形である。

**この節が establish しないこと。** 2008 年の委員会の運用で、2025 年の理事会の文（B2 の「留め置き」）より 17 年前である。議事録は要約する道具で読んだもので、逐語の照合をしていない。7 月から 9 月の間に勧告が変わった理由は記録に見つからない。MirOS は BSD 型の短い許諾で、ACD の長さ（B3）や特許の許諾（B7）は問われていない。

## 1.168 委員長は「OSD に適合するものは全部承認」がリストの声だとして 3 つの基準の撤回を求め、理事に退けられた —— 2005-09 の委員会報告と理事会の対応（2026-11-09）

`rounds/2005-09-license-discuss-committee-report-three-criteria-observed.txt`（9 通）。同じ日の理事会の議事録の側は `board-decisions.md` の 8.7 節が引いている。ここに置くのは、リストの側の記録である。

**経過。** 理事会は 2005 年 3 月に、新しいライセンスに 3 つの基準（readable・reusable・unique）を足した。委員長の Russell Nelson 氏は 2005-09-08 の報告で、OVPL にこの基準を当てようとして支持が無かったと書き、*"The license-discuss membership has spoken loudly and clearly that we should approve all licenses that comply with the OSD."*・*"Thus, we should withdraw those criteria and if we're serious about them, set about modifying the Open Source Definition."* と理事会に求めた。同じ日に理事の Eric S. Raymond 氏が *"The license-discuss membership doesn't make policy. The Board does."*・*"Those criteria were approved after due deliberation by the Board for good strategic reasons."* と返し、Mark Radcliffe 氏も *"the OSI board must make these decisions. We have done so and should follow the decision until we decide that it is incorrect."* と同意した。2005-09-12 の改訂版の報告は、撤回の提案を消して *"The three criteria (readable, reusable and unique) that the board passed and published in March got accidentally deleted in August."*・*"Most license-discuss members seem to believe that that place is in the OSD. There is not a consensus on this, though."* と書いた。

| 発言・決定 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| ACE License について *"The ACE License is a hard case because it's duplicative, not very readable and not reusable."*、決定は *"Status: deferred by the OSI board 9/12 to ask"* 再許諾できるか。OVPL は *"Recommend: deferral if you want to wait to see what Simon and Alex's negotiations produce in the way of changes to the CDDL."* のとおり保留（*"We voted to defer approval with a note"*） | Russell Nelson 氏（委員長）による理事会の対応の報告 2005-09-12、2005-09-13 | B10・B2。3 つの基準を最初に当てた日、重複を指摘された 2 本は却下ではなく保留になった。`board-decisions.md` の 8.7 節は「20 年かけて、追加テストは承認しないまま置く根拠として形を得た」と書いたが、その形は最初の適用の日から在った。**逆側**: 同じ日に Open-Realty License は *"Comments: Not a reusable license."* と書かれ、*"Recommend: rejection because of a lack of clarity of which license"* で却下された。却下の形式上の理由は、どちらの版を承認するかが不明なことである |
| *"They stepped all over my notion that readability extended across multiple licenses. You were right, I was wrong."* | Russell Nelson 氏 2005-09-13 | B3・B13。委員長は *"readable in context with other licenses; that is, if you make a derivative work from another license, you minimize the changes."*（2005-09-09）と読み、提出者は本文そのものの読みやすさと読んだ。理事会は後者を採った。ACD の読みやすさは、既存のライセンスとの差の小ささではなく、本文そのもので量られる。本文に残した理由の文は、解釈の材料として効果を運ぶものに限っている（例: §8.4 の "This is a grant in its own right and not a clarification" は狭く読む解釈への指示）。純粋な動機の文は 1.4 草案で外した（−135 語・#295）。擁護できるのは「残した理由の文は効果を運ぶ」までで、読みやすさを上げるとまでは言えない（portfolio-aa の 2026-11-10 の読み）。**逆側**: 本文そのもので量るなら、4,896 語（B3）はそのまま不利に働く |
| reusable について *"Can't name individual parties. Have to use generic terms like"* Licensor | Russell Nelson 氏 2005-09-14 | ACD は当事者を "Dedicator" と "You" で書き、1.0 は個人を名指さない。1.4 草案の §16.5 も "the Steward" を一般的に定める。2026-11-10 に portfolio-aa が 1.4 草案の本文で個人・会社・商標の名を語で探し、当たったのは法令の名（§1.10）、識別子の慣行の名（SPDX）、ライセンス自身の名前の 3 種だけだった。**逆側**: これは委員長の説明で、理事会の決定文ではない。記述子（machine.json）の steward 欄と、確定版の冒頭の作業記録は個人を名指す。記述子は本文ではないので、この基準の外である |
| *"Since it's no longer about conformance to a fairly objective specification, you really should stop referring to it as a"* certification mark | Brian Behlendorf 氏 2005-09-09 | B10。基準がウェブサイトに無かったことへの指摘。書かれていない基準の問題（`board-decisions.md` の 8.8 節にある 2013 年、2025 年の理事会の「process ページで伝える」）は 20 年前から在る。**逆側**: 個人の発言で、理事会は同じ月に基準を元の場所へ戻すとした |
| *"The license-discuss membership doesn't make policy. The Board does."* | Eric S. Raymond 氏（理事）2005-09-08 | B14 と discuss の位置。リストの多数の意見は理事会の方針を拘束しない。ACD が discuss で得た反応（あるいは沈黙）も、それだけで帰結を決めない。**有利な面**: 委員長自身がリストの多数を「OSD に適合するものは全部承認」と読んでおり、2025-07-18 の理事会の *"a license should be rejected only if it violates the OSD"*（`board-decisions.md` §2）は、却下についてはその読みに追いついている |

**読み。** 2005 年 9 月の 1 週間に、20 年後の論点が全部出ている。リストの多数は OSD への適合だけで足りると言い、理事会は方針は理事会が決めると言い、実際の審査では、重複を指摘されたライセンスを却下せずに保留した。ACD にとって大事なのは 3 つ目である。保留は 2025 年に始まった新しい運用ではない。重複の指摘に対する、最初からの扱い方である。

**この節が establish しないこと。** 2005 年の委員会と理事会の運用で、後の委員会がこの基準をどう扱ったかは別の節（`board-decisions.md` の 8.7 節・8.8 節）による。reusable と readable の中身は委員長の説明で、理事会の決定文として逐語で残っているのは議事録の側だけである。OVPL のその後の帰結は、この節では追っていない。

## 1.169 2 つの短い枝 —— 委員会の合意と理事会、1 つの道具で覆う需要、データベース権、提出者の名前（2009-01、2012-02）（2026-11-10）

`rounds/2009-to-2012-license-review-cc0-process-and-tgppl-branches-observed.txt`（4 通）と、委員長の通を含む `rounds/2012-01-to-04-license-review-cc0-cited-observed-2of2.txt`。どちらも rounds に 1 通だけ置かれていて読了に数えていなかった枝で、2026-11-10 に全部読んだ（`READ-THREADS.txt` を読了の単一の一覧にする切り替えの判定の途中）。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"Ideally, it rubber-stamps the consensus of this committee. If there are deep divisions here, the Board is unlikely to approve the license."* | Karl Fogel 氏（委員長）2012-02-22、CC0 の審査の手続きを問われて | B14・B2。Fogel 氏は理想的には理事会が委員会の合意を追認し、深い対立があれば承認の可能性は低いと説明した。ACD の discuss で返信がないことから、review で対立が生じるか、その解消で承認が決まるかは判断できない。**逆側**: 同じ通で、同氏は CC0 の価値を *"It's not that CC0 is a software license already applied to lots of programs"* と、利用の多さではなく公有化への問いに答える道具として述べた（B2 の読みには有利） |
| *"There are often not sharp divisions between software, code snippets and scripts, documentation, data files, figures, etc in scientific work"*、続けて *"Currently recognized OSI licenses do not appear applicable for these heterogeneous"* 成果物 | Carl Boettiger 氏 2012-02-22 | B15。ソフトウェアとデータと文書を 1 つの道具で覆う需要を、OSI の承認の理由として述べた利用者の声。ACD の Work の定義は 1.0 では §1.2、提出対象の 1.4 では §1.3 にあり、コードとデータ等を扱う。異種の成果をまとめたいという用途には対応するが、§2.7 により、まとめるだけで第三者の素材にまで許諾が及ぶわけではない。**逆側**: CC0 は承認されずに取り下げられた（`review-precedents.md` §1.138）。この需要は承認の帰結を変えなかった |
| *"Most free software, open source and free culture licenses do not consider database rights."* | Kuno Woudt 氏 2012-02-24 | B9。CC0 の価値の 1 つとして EU のデータベース権を扱うことを挙げた。ACD の §7 は同じ穴を受け持つ。**逆側**: データベース権への評価は一参加者の見解である。特許の除外は別に争点となり、CC は提出を取り下げた。この発言が判断にどの程度影響したかは、撤回の事実からは測れない |
| *"One of the filters for frivolity is whether someone submits the license using a pseudonym, or their real name."*、これに Perens 氏が *"The board has total freedom to reject the license, and they should."* と返し、提出者ではなく提出物を見るべきだと述べた | Russ Nelson 氏 2009-01-24、Bruce Perens 氏 2009-01-24 | B14。提出者の名前が審査の扱いに使われた記録。ACD はオーナーが本名で出し、起草の経緯（AI が大半を書いた）も開示している。**逆側**: 審査する人が提出物でなく提出者を見ることがある、という記録でもある。2009 年の発言の対象は提出者の名乗り方である。B14 の moderator の宣言が扱うのは投稿本文の作成方法であり、本名で送ればその条件を満たすという関係にはない |

**この節が establish しないこと。** どれも個人の発言で、OSI の決定ではない。Fogel 氏の「理事会は委員会の合意を追認する」は 2012 年の運用の説明である。

## 1.170 3 つの基準の元の文言 —— 立証の責任は提出者にある、と書かれていた（2005-03）（2026-11-10）

`rounds/2005-03-license-discuss-three-proposed-osd-terms-observed.txt`（11 通・スレッドは全 76 通）。§1.168 の 2005 年 9 月の報告が *"passed and published in March"* と書いた基準の、元の提案である。委員長の Russell Nelson 氏は 2005-03-02 に、OSD に 3 つの条項を足すと提案した。保存した返信には「OSD ではなく承認の手続きに置くべき」という意見があり、理事会は OSD を変えずに、承認の基準として通した（§1.168）。

| 提案の文言・発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| 11（non-duplicative）: [*"That is, it is up to the submitter to demonstrate that the license solves a problem not sufficiently addressed by an existing certified license."*](rounds/2005-03-license-discuss-three-proposed-osd-terms-observed.txt#L18-L20) | Russell Nelson 氏（委員長）2005-03-02 | B10。立証の責任は提出者にある。ACD の提出文が先に差を示すのは、この形に合う（register の B10 の行は、承認済み 141 本で達成できない効果を条文で示した）。**逆側**: 同じ委員長は *"They're judgement calls."*・*"The first term alone gives us the discretion to say"* とも書いた（2005-03-03）。示しても、足りるかは審査する側の判断である |
| 12（clearly written）: *"OSI may deny certification to licenses which, though technically correct and OSD-compliant, are so obscure and complicated that an intelligent layperson cannot be assured of knowing his or her rights and liabilities after reading it."*・*"The burden of engineering this clarity falls on the submitter."* | 同 | B3・B13。基準は語数ではなく、読んだ人が自分の権利と責任を知れるかである。ACD は §10.1 で条件が無いことを 1 文で述べ、§16.1 の通知の書式が要点を数行で述べる。**逆側**: 4,896 語を読み通さないと「何も課されない」を確かめられない、という反論は残る。Alex Bligh 氏は *"It is rather easier to right a license which is entirely permissive (or for that matter entirely restrictive) than one which says some things are allowed under some conditions, but not under others."*（2005-03-07）と書いた。条件の無いライセンスの長さは、条件の複雑さで説明できない |
| *"judge-friendliness trumps programmer-friendliness"* | John Cowan 氏 2005-03-02 | B3 の逆側（有利）。Cowan 氏が対比したのは裁判官とプログラマーにとっての読みやすさで、長文と短文ではない。ACD の長さの多くは、狭く読まれる読みを先に閉じる文で、裁判官にとっての読みやすさを優先するこの立場の側に立つ（有利）。ただしそれを言うには、どの語がどの解釈上の疑問を解くのかを条項ごとに示す必要がある。**逆側**: 個人の発言で、12 の文言（素人が読める）とは向きが違う |
| *"It's not even 100% clear that dedications to the public domain are actually effective."* | John Cowan 氏 2005-03-02 | B4・B5。公有化の宣言が効くかに 2005 年から疑いがあった。ACD が §3 の放棄に §4 の許諾を重ねる理由の 1 つに当たる。**逆側**: 同じ疑いは、公有化を中心に置くライセンスそのものへの疑いにも使える |
| 13（reusable）: *"As the sole exception, the license may name its owner and steward."* | Russell Nelson 氏 2005-03-02 | Nelson 氏の案は、再利用性に関する文言の例外として owner と steward の名を認めるものだった。ACD が個人名を置かないこと（§1.168）はこの点の比較材料になる。別の採用者が本文を修正せず使えるかは §16.3 で確かめる |
| [*"Certification should not be so subjective - it will only lead to long, drawn out arguments over whether something is detrimental or not, or duplicative or not, and make it difficult to defend a decision as more than a value judgement."*](rounds/2005-03-license-discuss-three-proposed-osd-terms-observed.txt#L257-L260) | Brian Behlendorf 氏 2005-03-03 | B10 の有利な面。重複の判定が主観に寄ることへの反対。同じ日に David A. Wheeler 氏は [*"there's a rough working consensus that the OSI should continue to accept OSS licenses that meet the current OSD, and not change the current OSD."*](rounds/2005-03-license-discuss-three-proposed-osd-terms-observed.txt#L332-L334) と、*"It appears to me (though I could be wrong)"* と断ったうえで要約し、推奨の小さな一覧を別に作る案（Behlendorf 氏が上の通で *"gold standard list"* として挙げたもの）にも、同じ留保のもとで大まかな合意が在るようだと書いて賛成した。これが後の「承認して、目立つ一覧には載せない」（§1.167、#315）の元の形である。**逆側**: 理事会はそれでも基準を通した（§1.168） |
| *"This seems like an administrative detail, not a principle of the open source movement."*・*"I'd prefer to redefine OSI Certification to add these constraints, rather than burden the OSD per se with them."* | Joel West 氏 2005-03-02、Ernest Prabhakar 氏 2005-03-02 | 3 つの基準は OSD の外に置かれた。2025 年の理事会が却下を OSD 違反に限った文（`board-decisions.md` §2）と、この置き方は合う。**逆側**: OSD の外に置かれた基準は、却下ではなく留め置きの根拠として働き続けている（§1.168） |

**読み。** 3 つの基準は、最初から「提出者が立証する」形で書かれていた。ACD の提出文が差と読みやすさの根拠を先に出すのは、この形への答えになる。同時に、OSD 適合と推奨を別々に扱う案もあり、参加者の一人が当時の議論を暫定的な合意と評した。保存した 11 通から全 76 通の賛否の割合は決められない。

**この節が establish しないこと。** 提案の文言は委員長の案で、理事会が通した文言そのものではない（理事会の側は `board-decisions.md` の 8.7 節）。読みやすさの基準に語数の線は書かれていない。

## 1.171 2007 年 7 月の委員会報告とその枝 —— ハードウェアの範囲、承認して効果を見る、後継の版の審査、誰にでも同じ手続き、擁護できる提出者（2007-07〜08）（2026-11-11）

`rounds/2007-07-to-08-license-discuss-committee-report-and-approval-process-observed.txt`（6 通）。報告のスレッド（63 通の大半は GPLv3 と LGPLv3 の互換性の議論）と、手続きをめぐる枝 "what *is* the approval process?"（36 通）を読んだ。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| Open Source Hardware License について *"No consensus on license-discuss that OSI should be in the business of Open Source Hardware."*・*"Is this a direction that OSI should go in? And, even if we do, is a license particular to hardware needed?"* | Russ Nelson 氏（委員長）2007-07-23 | B15。ソフトウェアでないものを OSI が扱うかが、2007 年に問いとして出た。**2026-11-11 訂正**: 旧文は「2007 年から問いのままだった」と書いたが、理事会は 2 か月後の 2007-09-06 に *"Status: The board encourages more discussion, as Open Source Hardware falls within the remit of the Open Source Initiative."* と答えていた（§1.173）。**逆側（有利）**: 委員会は 2021 年に CERN-OHL について *"written such that they can be used for software"* という基準を述べて承認に進んだ（register の B15・`board-decisions.md` §2e）。ACD はソフトウェアに使える形で書かれている |
| CPAL について *"My personal recommendation (as a board member, not the chair) is to approve the license and see if it achieves the Open Source effect."*・*"If such a licensed software does not achieve the Open Source effect, it will put the issue to rest."* | 同 | B2・B10。新しい要件（帰属表示）を持つライセンスを、使われ方で確かめるために承認する、という立場。CPAL は承認された。**逆側**: 委員長としてではなく個人の勧告で、CPAL には Socialtext という提出元の組織があった。ACD の新しさは要件ではなく許諾の範囲で、「効果を見る」の対象が違う |
| *"does not mean that it should be given an automatic approval."*・*"In fact, the GPLv3 is quite different from GPLv2 and deserves a standard review."* | Mark Radcliffe 氏（OSI の General Counsel）2007-07-30 | 版の扱い。承認は版から版へ受け継がれない。ACD はどの版も承認されていないので、どの版を出しても通常の審査になる。出す版を申請の日の最新版にする計画（`OSI-APPROVAL-PLAN.md` §4）は、この扱いと食い違わない。**逆側**: Chuck Swiger 氏は同じ枝で、承認済みライセンスの新しい版には詳しい法的分析が *"has generally not been needed."* と書いた。ACD にはその近道が無い |
| *"No, the problem there is that we require everyone to follow the process, even the best of friends. If we didn't, we would (very reasonably) be accused of cronyism."* | Russ Nelson 氏 2007-08-03 | B12。手続きは誰にでも同じに当てる、という委員長の説明（#317 の「著名さへの偏り」の逆側）。**逆側**: 手続きが同じでも、判断の重みは同じとは限らない（#317） |
| *"You need to find someone who is capable of doing so, as you will not be able to champion the licence through the approvals process unless you understand it inside out."*・*"There is also a preference that the person submitting be able to change it in response to feedback"* | David Woolley 氏 2007-07-31 | B14・B1。審査を通すには、提出者がライセンスを隅々まで理解して擁護できる必要がある。ACD は AI が起草し、提出と返信はオーナーが自分の言葉で行う（B14）。#318 として記録した。**有利な面**: 後半の「指摘に応じて変えられる」は ACD の steward が満たす（1.1〜1.4 の改訂） |
| *"the need for a legal analysis to be included with a submitted licence assumes that such analysis is new and not previously available to license discuss."* | Rishab Aiyer Ghosh 氏（理事）2007-08-01 | B1。2007 年には法的分析が提出の要件で、Ghosh 氏は、分析を添えるという要請が、その分析は新しくリストでまだ参照できないという前提に立つと説明した。すべての提出者に新たな分析の作成を求めた発言ではない。この要件は同じ年の 12 月に外れた（`review-rules.md` §1.141）。現在の ACD の提出準備では、受けた法的レビューの有無・内容の開示と、新たな法的分析を作成することを区別する。ACD の理由と逆側の記録は、list でまだ参照できない新しい材料を添えるという、この発言が分析に求めた趣旨に近い（有利） |

**この節が establish しないこと。** どれも 2007 年の個人の発言か委員長の報告で、理事会の決定文ではない。CPAL の承認の理由は、この報告の勧告からは確かめていない。

## 1.172 2009 年 9 月の委員会報告 —— 答えられなかった問い、足りない議論、採用者を待つ、擁護する弁護士（2009-09〜11）（2026-11-11）

`rounds/2009-09-to-11-license-review-committee-report-and-falcon-observed.txt`（6 通）。報告は 5 本すべてに承認を勧めなかった。理由は、反対の多数（MXM）、二重許諾で足りる（Signatured-GPL）、問いに答えが無かった（36 Open Software License）、既存の BSD で足りる（Azure）、議論の不足（Falcon）である。スレッドの後半（2009-11）は Falcon の審査の続きになった。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| 36 Open Software License について *"Comments: Bruce had questions, which didn't get answered."*、勧告は *"Recommend: no approval"* | Russ Nelson 氏（委員長）2009-09-01 | B14。報告は未回答の質問と、提出者に LGPL を案内したことを並べて不承認を勧告した。#318 にとって質問に答える重要性を示すが、未回答だけが勧告を決めたとは記していない。**逆側**: 答えれば足りるという記録ではない |
| Falcon について [*"Recommend: discussion has been insufficient to justify approval at this time."*](rounds/2009-09-to-11-license-review-committee-report-and-falcon-observed.txt#L69-L70) | 同 | B14・B2。議論の量の不足が、勧告を保留にする理由として書かれた。ACD の 1.0 は discuss で返信を得ていない（AS-OF）。review で議論が起きなければ、同じ形になりうる。**逆側**: 9 月の報告は Falcon を OSD に適合すると明記した上で、GPL を超える帰属表示要件を指摘し、その時点の議論では承認を正当化できないとした。ACD は条件を持たない |
| *"I believe it is wiser to wait until the need is made clear by having many adopters of this language."*・*"Yet Another License needs to be understood in its totality."* | Russ Nelson 氏 2009-09-02 | B2。必要が採用者で示されるまで待つ、という委員長の立場（#161 の 2020 年の Fontana 氏、#312 の 2014 年の Berkus 氏と同じ向きで、さらに古い）。**逆側**: 同じ委員長は前年に、採用の少ない MirOS に承認を勧めた（§1.167）。両件の勧告を比べると採用者が多くなるまで必ず待つという扱いではない。既存ライセンスとの差の大きさがこの違いを決めたかは、採用についての発言だけでは確かめられない |
| *"I submit that for OSI to approve a license, there should be an attorney willing to stand up for it and either explain why its terms or necessary or repair them."* | Bruce Perens 氏 2009-11-16 | B1。#309（同氏 2019 年）の 10 年前に、同じ要件が述べられていた。#309 に足した。**逆側**: Falcon の提出者は、2 人の弁護士が分析を書き、別の 1 人が評価して署名したと説明した（*"The license is presented together with a well-respected attorney relation."*）。それでも同氏の結論は *"Not convinced it's necessary or worth the cost in license proliferation, as existing licenses perform a very similar service."* で、弁護士の分析は帰結を決めなかった（Tidepool・§1.166、UPL・`gap-measurements.md` §1.154 に続く 3 件目） |
| *"I would tend to argue the other way around: open source defines a set of freedoms to which business models must adapt."* | Michael Tiemann 氏 2009-09-02（`opensource.org` の宛先から） | 提出者が「事業の形に必要」と述べたことへの返答。ACD の提出は事業の必要を理由にしない（#161 の逆側）。**逆側**: ACD の提出の理由（ポートフォリオの実験・AI による起草）は、別の形で審査の入力になりうる（#161・B14） |

**2026-11-11 追記（Falcon の最終の勧告）**: 2009 年 12 月分の委員会報告（2009-11-27）は、Falcon について *"Clearly OSD-compatible but"* と同じ説明を繰り返したうえで、勧告を [*"Recommend: Not different enough from the LGPL to warrant approval."*](rounds/2004-to-2009-license-lists-ecl-and-committee-report-december-2009-observed.txt#L67-L67) とした（`rounds/2004-to-2009-license-lists-ecl-and-committee-report-december-2009-observed.txt`）。9 月の「議論が足りない」は、OSD に適合すると認めたうえで「差が足りない」へ移った。#302 で扱う非増殖の論点が、OSD 適合を認めながら不承認を勧告する理由に使われた例である。この報告には Falcon に関する理事会の採決結果は載っていない。

**この節が establish しないこと。** 委員長の勧告と個人の発言で、理事会の決定文ではない。5 本の帰結（理事会が勧告どおり決めたか）は、この節では議事録に当てていない。Tiemann 氏の役職は、この通の署名からは確かめていない（宛先が `opensource.org` であることだけを書いた）。

## 1.173 理事会は 2007 年に、オープンソースハードウェアを OSI の範囲に入るとした —— 2007 年 8 月の委員会報告と理事会の対応（2026-11-11）

`rounds/2007-09-license-discuss-committee-report-august-and-board-remit-observed.txt`（4 通）。母数の動きで読まずに外れていた件名を、2026-11-11 に読んだ。§1.171 の 7 月の報告の続きである。

| 発言・決定 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| 委員会: [*"Recommend: Discussion has stalled. The board needs to direct license discuss -- is this a direction the organization should move in?"*](rounds/2007-09-license-discuss-committee-report-august-and-board-remit-observed.txt#L25-L26)、理事会: [*"Status: The board encourages more discussion, as Open Source Hardware falls within the remit of the Open Source Initiative."*](rounds/2007-09-license-discuss-committee-report-august-and-board-remit-observed.txt#L112-L113) | Russ Nelson 氏（委員長）2007-09-04、理事会の対応の報告 2007-09-06 | B15 の有利な面。オープンソースハードウェアが OSI の活動範囲に入り、さらに議論するよう促す、と理事会が述べた記録。ACD の Work はソフトウェア以外も含む（1.0 §1.2、提出対象の 1.4 §1.3）。理事会がこのとき議論を促した対象はオープンソースハードウェアであり、データやモデルを含む文書の承認適格性までは扱っていない。**逆側**: 「範囲に入る」は議論を促す答えで、承認ではない。2023 年に理事会はソフトウェアでないものを主題にした審査を不承認とし（register の B15）、2021 年の委員会は「ソフトウェアに使える形で書かれているか」を基準にした（`board-decisions.md` §2e）。議論できる範囲と個別のライセンスを承認する基準は別の問いなので、これらの記録だけで対象範囲の縮小は断定できない |
| *"I think one thing that would be helpful is for the board to consider the current open source licenses and to evaluate which ones would be usable for hardware projects. GPL, MIT, BSD all seem OK to me for hardware."* | Jamey Hicks 氏（提出者）2007-09-13 | B10 の逆側。新しい分野でも、まず既存のライセンスで足りるかを見る、という提出者自身の結論（提出者のプロジェクトは MIT を選んだ）。ACD の「AI の成果物には既存のもので足りない」という主張は、同じ問いに条文で答える必要がある（register の B10・#316） |
| *"Second was the growing realization within the organization that there were too many licenses with too few and too minor differences, and too many licenses granted simply because it was as easy as asking."*・*"Instead, we've imposed requirements which reduce our workload in analyzing licenses."* | Russ Nelson 氏 2007-09-09 | B10・B3。Nelson 氏は、差の小さいライセンスが増え、分析の作業量を減らすため手続きに要件を加えたと説明した。ACD の分量は読み手の負担として検討できる（B3）が、この発言は文章の長さを受理基準としたり、ACD の審査時間を測ったりしたものではない。**有利な面**: 同じ通は、お金を取る案を退けた理由に *"First, because some of the most interesting licenses were going to come from people like you without a monetary incentive for getting the license approved."* を挙げた。個人の提出は、承認の手続きが想定した提出者の内にある |
| GPLv3 と LGPLv3 の承認の告知: *"Due to the dramatic differences between and viable communities around both the GPLv3 family and the GPLv2 family of licenses, we will not be marking GPLv2 and LGPLv2 as redundant"* | 理事会の対応の報告 2007-09-06 | 版の扱い（§1.171 の Radcliffe 氏と同じ月）。GPL・LGPL の旧版を冗長としなかった理由として、報告は両系列の実質的な違いと、それぞれを使う共同体の存続の両方を挙げた。利用者が残ることだけで旧版の分類が決まるという一般則ではない。ACD はどの版も承認されていないので、当たるのは「前の版をどう扱うか」の先例としてだけである |

**2026-11-11 追記（食い違う記録）**: 1 年後の 2008-11-04、Bruce Perens 氏は SIL Open Font License の審査で *"OSI refused to consider the Open Hardware License because they felt their task should be limited to software."* と書いた（§1.175）。2007 年の委員長の報告が伝えたのは、理事会がハードウェアを活動範囲に含めて議論の継続を促したこと。2008 年の Perens 氏の通は、特定のライセンスを取り上げなかったという同氏の説明である。この二つの記述だけでは、理事会が方針を変更した時期や決議を特定できない。どちらの文が当時の運用を表していたかは、議事録に当てていない。

**この節が establish しないこと。** 理事会の対応は委員長が委員会へ返した報告の文で、議事録の文ではない。オープンソースハードウェアのライセンスが当時承認されたかは、この節では追っていない（Perens 氏の 2008 年の記述は「扱わなかった」と述べる）。

## 1.174 多くの大学が使うと表明した提出も、使用を制限する条件で一度止まった —— Educational Community License（2004）（2026-11-11）

`rounds/2004-to-2009-license-lists-ecl-and-committee-report-december-2009-observed.txt`（ECL の 4 通）。Sakai Project と Open Source Portfolio Initiative の役員が 2004-06-07 に出した。提出文は、複数の大学と企業が使うことに合意したと列挙し、*"Other universities and projects have indicated their interest in using the license if it receives OSI certification."* と書いた。2004-08-30 に委員長の Russell Nelson 氏は、使用への制限を理由に *"So, no go."* と返した。OSI の一覧の API（`opensource.org_api_licenses.json`・2026-10-27 取得）は ECL-1.0 と ECL-2.0 の承認日をどちらも 20070606 とし、2.0 の提出を 2007-05 とする。2004 年の提出と API 記載の承認日には約 3 年の隔たりがある。これは同一版が継続審査された期間の実測値ではない。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"Other universities and projects have indicated their interest in using the license if it receives OSI certification."* | Bradley C. Wheeler 氏（提出者）2004-06-07 | B2。提出者は、利用に合意した大学・企業を挙げた上で、それ以外の大学・プロジェクトについては承認された場合の利用に関心があると報告した。後者は利用の確約や実績とは区別して数える（2025 年の委員会が留め置きを解く条件として挙げた「使う、または関心を表明する」と同じ形・AS-OF）。ACD にはこの表明が無い（窓口は `.github/ISSUE_TEMPLATE/acd-use.yml`・AI は投稿しない）。**逆側**: 表明があっても、2004 年の提出は止まった。表明は承認の十分条件ではない |
| [*"We don't approve licenses that put restrictions on use. Copyright law doesn't allow you to restrict the use to which someone puts a copy that they have lawfully received. Only a contract can do that."*](rounds/2004-to-2009-license-lists-ecl-and-committee-report-december-2009-observed.txt#L653-L655) | Russell Nelson 氏（委員長）2004-08-30 | 有利な面。Nelson 氏が承認しないと述べた対象は、適法に受け取った写しの用途を制限するライセンスである。この制限と契約の関係についての説明から、受諾を求める契約形式一般への反対までは導けない。ACD は使用に条件を置かず（§10.1）、受け入れの行為を要らないとする（§2.3）。**逆側**: これは ECL の条件への判断で、ACD のような献呈を論じたものではない |
| *"So I think that a "permission to use" under copyright law is necessary in EU member states."* | Arnoud Engelfriet 氏 2004-08-30 | ACD の §4.2 が *"use"* を許諾の列挙の最初に置く理由の支え。EU ではプログラムを動かすことが複製に当たり、使用の許諾が要る、という読み。**逆側**: 個人の発言で、プログラムについての指令の話である。データや文書の Work には別の問いがある |
| *"I have to ask: Did you look at the original Apache license?"* | Ernest Prabhakar 氏 2004-06-07 | B10。Prabhakar 氏はこの提出者に、元の Apache ライセンスを検討したかと尋ねた。既存の選択肢について説明を準備する根拠になるが、全案件でこの問いが最初に来るとする記録ではない。ACD への同じ問いの答えは、register の B10 の行と meta Q37 |

**この節が establish しないこと。** 2004 年の審査と 2007 年の承認の間に何が変わったかは、この節では読んでいない（2.0 の審査のスレッドは別に在る）。Engelfriet 氏の読みは個人のもので、法律家の判断としては数えない。

## 1.175 SIL OFL の審査でフォントをソフトウェアとして扱う意見が出た。その後、理事会が承認した —— SIL Open Font License 1.1（2008-11〜2009-04）（2026-11-11）

`rounds/2008-11-license-review-sil-open-font-license-observed.txt`（5 通・スレッドは全 51 通）。SIL International の Nicolas Spalinger 氏が 2008-11-05 に出した。審査の大半は Perens 氏の文言への批判（文書に埋め込んだフォントを取り出せば制限を外せる、など）と、提出者の答えだった。理事会は 2009-04-01 に承認した（`board-decisions.md` の 8.9 節。同氏の懸念について *"we've never used likelihood of achieving the author's goals as a criteria for license approval"*）。OSI の一覧の API は、同じ日に IPA Font License の承認も記録している。この日付だけから、理事会が両件で同じ著作権上の解釈を採ったとは判断できない。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"OSI refused to consider the Open Hardware License because they felt their task should be limited to software."* | Bruce Perens 氏 2008-11-04 | B15 の不利な面。2008 年の時点で、OSI の範囲はソフトウェアに限る、という運用の記述。理事会が 2007-09 に述べた「範囲に入る」（§1.173）と食い違う |
| [*"Outline fonts are only copyrightable at all (in the U.S., at least) because the hints they contain are in some sense software"*](rounds/2008-11-license-review-sil-open-font-license-observed.txt#L200-L202)、提出者は Fonts are [*"software and copyrightable as such in various jurisdictions."*](rounds/2008-11-license-review-sil-open-font-license-observed.txt#L224-L224) | John Cowan 氏 2008-11-05、Nicolas Spalinger 氏 2008-11-06 | B15。審査の中で、参加者の Cowan 氏（同じ通で、自分は OSI を代弁しないと書く）と提出者が、フォントをソフトウェアとして見る意見を述べ、その後に承認された。理事会がこの見方を採ったかは、ここで読んだ記録からは分からない。提出者は同じ通で *"Fonts contains software and data."* とも書いている。2 人の見方は、2021 年の委員会の基準（ソフトウェアに使える形で書かれているか・`board-decisions.md` §2e）と同じ向きである。**ACD に当てると不利な面が強い**: ACD の §1.2 が含む data・audiovisual material は、ソフトウェアとして扱う読みが立ちにくい。OFL の承認は、ソフトウェアでないものを扱うライセンスの先例としては弱い。**有利な面**: ACD 自身はソフトウェアに使える形で書かれていて（source code、object code を列挙する）、この基準には当たる |
| [*"This doesn't prevent OSI approval."*](rounds/2008-11-license-review-sil-open-font-license-observed.txt#L631-L631) | Bruce Perens 氏 2008-11-08 | B10・B1。文言で目的を達せないという強い批判をした本人が、それは承認を妨げないと書いた。理事会の「作者の目的を達するかは承認の基準にしてこなかった」（8.9 節）と同じ向きである。**逆側**: 同氏は同じスレッドで、法的レビューを経ないライセンスを出すことに強く反対した（#309 の系譜） |
| *"Sometimes open source advocates believe they can revise copyright law by crafting special words in their licenses. That doesn't work."* | Lawrence Rosen 氏 2008-11-10 | ACD の §6.5・§9.2・§6.4 のような、法の状態について述べる文への警告。ACD はこれらの文で法を変えると称さず、権利が在るかを決めないと書く（§6.4 の *"is not decided here"* の向き）。**逆側**: 法の状態に触れる文を持つこと自体が、Rosen 氏の言う誤解を生む余地を持つ（条項別の想定問答の §6 の Perens 氏の問いと同じ根） |

**この節が establish しないこと。** OFL の承認の理由は議事録の 1 文と、この審査の発言から読んだもので、承認の告知の文は読んでいない。フォントがソフトウェアかは法域で違い、この節は決めない。Perens 氏の「OSI が拒んだ」という記述を、議事録で確かめていない。

## 1.176 権利は総称でなく名指す、正本の言語は 1 つにする —— CeCILL v2.1 の審査（2012）（2026-11-11）

`rounds/2012-04-to-05-license-review-cecill-2-1-observed.txt`（3 通・スレッドは全 19 通）。CEA・CNRS・Inria が 2012-02-27 に出した。2005 年の 2.0 は *"rejection because of unclear source distribution language"*（§1.168）で、2013 年に委員長が「増殖の報告に反するように感じられた」と述べている（`board-decisions.md` の 8.8 節）。2.1 の帰結は、この節の末尾の 2026-11-11 の追記が理事会の議事録で追った。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| [*"If two of the three main items usually understood under the term are excluded, it would be better not to use the term at all and to be clear what you're talking about."*](rounds/2012-04-to-05-license-review-cecill-2-1-observed.txt#L39-L39)（"intellectual property" の語について） | Simon Phipps 氏 2012-04-06 | 有利な面。ACD は "intellectual property" の総称を使わず（1.0 と 1.4 草案に 0 回）、§1.5 の Covered Rights で権利を列挙し、特許は §8、商標は §11.1 で別に扱う。**逆側**: 列挙は長さ（B3）の一因で、"any right of similar effect" のような受け皿の語は、総称と同じ曖昧さを一部持つ |
| [*"The court must use whatever mechanisms it normally uses to resolve ambiguity"*](rounds/2012-04-to-05-license-review-cecill-2-1-observed.txt#L79-L80)（2 つの言語の本文が共に正本のとき） | John Cowan 氏 2012-04-02 | 有利な面。CeCILL は仏語と英語の両方を正本とし、食い違いを裁判所に委ねる形だった。ACD は英語だけを正本とし、翻訳は便宜とする（1.0 の §15.8、1.4 草案の §15.4）。2 つの正本の食い違いという問いを持たない。これを有利と見るのは我々の読みで、Cowan 氏は難点として書いていない。同じ通で *"Such a case is in principle no different from a single-language text that is ambiguous."* とし、二言語の国や、条約を解釈する裁判所ではいつも起きていることだと書く。**逆側**: 英語を母語としない法域の受領者には、正本が読めない負担が残る（`jurisdictions.md`） |
| [*"Can we assume that your software license objectives are the same as those of W3C? If so, can you use the W3C licenses and not create a new one, or can you work with W3C for a unified new licensing proposal?"*](rounds/2012-04-to-05-license-review-cecill-2-1-observed.txt#L119-L121) | Lawrence Rosen 氏 2012-05-19 | B10。既存のライセンスで足りないかを問うた例である（§1.174 の Prabhakar 氏の問いと同じ向き）。この審査で最初に出た問いではない。2 つの正本が食い違ったときの扱いを問う Fogel 氏の文が、Cowan 氏の 2012-04-02 の返信にすでに引かれている。ACD の答えは register の B10 の行と meta Q37 |

**この節が establish しないこと。** 個人の発言で、CeCILL v2.1 の承認の理由ではない。

**2026-11-11 の追記 —— 2.1 の帰結: 提出から約 14 か月で承認された。** `rounds/2013-03-license-review-cecill-2-1-restart-observed.txt`（2 通）と、理事会の議事録の写し（opensource.org・2026-10-17 取得・`board-decisions.md` の 8.8 節が同じ 2013-05-01 の版を引く）。

| いつ | 記録 | ACD への当たり方 |
| :-- | :-- | :-- |
| 2010-11-03 | 理事会の議事録: 提出者が理事に状況を尋ね、以前の懸念を受け取って *"his legal team would look into it and prepare a new submission to the OSI."* | 提出の前に、以前の懸念を手にして作り直した。ACD の errata と版の扱いと同じ形 |
| 2012-04-04 | 理事会の議事録（委員長 Fogel 氏の報告）: *"CeCILL 2.1 in review; have responded to submitters with questions, am awaiting answers."* | 審査の中で、提出者への問いと答えの往復が続いた |
| 2013-03-05 | 新しい委員長の Villa 氏が list で再開: [*"as far as I can see in my archives no one raised specific issues of non-compliance with the OSD."*](rounds/2013-03-license-review-cecill-2-1-restart-observed.txt#L16-L17) と書き、[*"I was aware of their submission when I took over the chair, and still dropped the ball."*](rounds/2013-03-license-review-cecill-2-1-restart-observed.txt#L24-L25) と謝った。前の委員長の Fogel 氏も翌日に謝った | 不利な面（時間）。弁護士が起草し 3 つの公的機関が出した提出でも、委員会の手が回らず 1 年止まった。再開は提出者が改めて問い合わせたことによる。#257（NOSA 2.0 の 3 年半）と並ぶ記録。**有利な面**: 再開の基準は「OSD に適合しないという具体的な指摘が在るか」だった |
| 2013-03-06 | 理事会の議事録: 委員長が承認を提案し、別の理事が先に委員会の報告を出すよう求めた（*"first like to see the publication of a license committee report, as had been done in the past"*） | 承認の前に、list が正式に意見を言える報告を置く手順が求められた |
| 2013-03-06（list） | 委員長の報告（`rounds/2013-03-license-review-committee-reports-observed.txt`）: *"[After an absence of some time, the board has asked me to resurrect the formal license committee reports. This is the first one. Comments and suggestions on format, content, etc. are welcome.]"*、CeCILL 2.1 について *"Several clarifying questions were asked, indicating the license had been read, but no list members challenged the OSD compliance of the license itself."*、*"If anybody disagrees with my assessment of the list's comments or conclusions, please say so within the next week."* | 理事が求めた報告は、list に異議の期間（1 週間）を置く形で出た。推薦の理由は「読まれたうえで、OSD への適合に誰も異を唱えなかった」こと。いまの手順の「委員長の推薦を list に写して理事会へ」の前身である |
| 2013-03-28 | 次の報告: CeCILL 2.1 は *"Recommendation: Board should approve."*。同じ報告で、個人が起草した MOSL は OSD 9 への異議を理由に *"Recommendation: Not accept at this time."* | 同じ報告の中で、公的機関の提出は承認へ、個人の起草は「いまは受けない」へ分かれた。分けたのは起草者の属性ではなく、OSD 9 への具体的な異議が在ったかどうかである |
| 2013-05-01 | 理事会の議事録: *"It has been reviewed and discussed on the license-review mailing list and found to be compliant with the OSD."*、増殖の報告に反するように感じられたが成文の規則が無い（`board-decisions.md` の 8.8 節）。Phipps 氏は *"CeCILL was not duplicative when it was first introduced. It was the only license that was enforceable in French courts."* と述べ、*"Villa made a motion to approve the CeCILL 2.1 license. Phipps seconded. Motion passed by general consent."* | 有利な面。増殖の懸念が在っても、OSD への適合と、出たときに重複していなかったこと（特定の法廷で効くという固有の理由）で承認された。**逆側**: CeCILL の固有の理由は法域で、ACD の差（特許の側・B10）とは種類が違う。分類は決まらないまま承認された |

**同じ報告の別の提出 —— 個人の起草者への勧め。** MOSL の起草者に、Gervase Markham 氏は 2013-03-28 に *"Perhaps it would be wise to do license design using a) software which tracks changes, and b) on a site where you can also post your design goals? We seem to be re-inventing parts of the BSD Protection License and parts of the GPL here."* と書いた。ACD は git で変更を追い、設計の目的と理由を `docs/architecture/acd-license-rationale.md` と各版の CHANGELIST（`ACD-1.4-CHANGELIST.md` など）に置いている —— 勧められた形と合う有利な面である。**逆側**: 同じ文の後半（既存のライセンスの部分を作り直している）は、ACD の B10 の問いと同じ向きである。

**この追記が establish しないこと。** 議事録は要約の記録で、発言の逐語ではない。承認の理由は議事録に書かれたものに限り、ほかの理事の考えは分からない。CeCILL 2.1 が承認後にどれだけ使われたかは確かめていない。

## 1.177 「OSD に適合するものを全部か、良いものだけか」—— 委員長の問いと、理事が述べた 3 つの基準の使い方（2005-09）（2026-11-11）

`rounds/2005-09-license-discuss-license-proliferation-observed.txt`（5 通）。件名 "License Proliferation" の議論（2005-08〜09・2 か月で 106 通）は、増殖を扱う委員会ができた時期のもので、§1.168（同じ月の委員会報告）と §1.170（3 月の基準の提案）の間を埋める。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"Does OSI certify all licenses that comply with the OSD?"* か *"Does OSI certify all good licenses that comply with the OSD?"*、*"In other words, do we take into account the interests of the community?"* | Russell Nelson 氏（委員長）2005-09-01 | B10 の根の問い。2005 年に委員長自身が答えを決めていなかった。2025 年の理事会は却下を OSD 違反に限ると述べた（`board-decisions.md` §2）が、留め置きでは後者（良いものだけ）の運用が続いている（§1.168） |
| *"As I've told you often before, my opinion has always been that OSI should approve licenses that comply with the OSD. Period."*・*"But don't keep moving the goal posts when licenses try to cross into the end zone."*・良さ・必要性・法的な適切さについて *"Those needn't be conditions for approval."* | Lawrence Rosen 氏 2005-09-01 | 有利な面。OSD への適合だけで承認し、必要性は教育で扱う、という立場（2017 年にも同氏は拒む理由を新しさの欠如と OSD 不適合に限ると述べた・`reviewer-positions.md` §1.156）。**逆側**: 個人の立場で、同じ月に理事会は基準を戻した |
| *"ii) They are supplemental to the OSD."*・*"iii) We expect license-discuss to apply them when doing evaluations. The Board will consider them when making final approve/reject decidions."*・*"iv) The rationale for these new criteria is simply that we need to avoid junk licenses. At a time when we're trying to cut down even on the number of non-junk licenses in use, we have to be more strict about what we allow in."* | Eric S. Raymond 氏（理事）2005-09-24 | B10・B3・B13 の不利な面。3 つの基準（readable・reusable・unique）は OSD の補足として、リストが評価に当て、理事会が最終判断で考慮する、と理事が述べた。「使われている良いライセンスの数さえ減らそうとしている時期に、入れるものには厳しくする」。ACD の長さ（B3）と差（B10）は、この基準に当たる |
| *"simply using "number of projects that use the license" as the criterion is not the best approach - it simply shows what's trendy. The test of a license is surely how many people are willing to participate in the project that's licensed under it, both as developers and as deployers."* | Simon Phipps 氏 2005-09-02（当時は Sun の所属） | B2。Phipps 氏は採用プロジェクト数だけを物差しにせず、開発や導入に参加する意思のある人も見るよう提案した。**逆側**: ACD について確認された適用先が 1 リポジトリであることは B2 の制約として残る。開発者・導入者それぞれの参加意思は、その件数からは分からない。同氏の代わりの試験（そのライセンスのプロジェクトに参加する人の数）で見ても、ACD の適用先は 1 リポジトリで、参加者として数えられる人はほぼ居ない。同氏は 2018 年には OSI President として署名している（#274） |
| *"My understanding is that we cannot be arbitrary. We can change our reasons for approval over time, but not over parties asking for approval."* | Russell Nelson 氏 2005-09-04 | B12。理由は時とともに変えられるが、申請者ごとには変えられない（§1.171 の「仲間うちでも同じ手続き」と同じ向き）。**逆側**: 「時とともに変えられる」ので、2005 年の基準も 2025 年の運用も、提出の日の運用とは限らない |

**この節が establish しないこと。** 理事の Raymond 氏の文は理事会の方針の説明で、議事録の文ではない（議事録の側は `board-decisions.md` の 8.7 節）。Phipps 氏の役職は 2005 年のものとして書いた。

## 1.178 「OSD に適合するものを承認しない方針は、正式に定めたことがない」—— 2012 年の理事の理解と、それと食い違う記録（2026-11-11）

`rounds/2012-06-license-discuss-licensing-pages-proposal-observed.txt`（4 通）。理事の Luis Villa 氏が 2012-06 に、承認済みライセンスのページの見せ方を変える提案を出した。分類（「人気がある・広く使われている」の一覧）は変えない、という提案だった。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"I'm not sure I agree 100% with the substance of the second sentence, as (to the best of my knowledge) OSI has never formally laid out a policy or criteria by which something could be OSD-compliant but not approved and placed into at least"* どこかの分類に | Luis Villa 氏（理事）2012-06-09 | B10・B2 の有利な面。理事の理解では、OSD に適合するのに承認されず、どの分類にも置かれない、という方針は正式に定められていなかった。翌年の議事録で同氏は *"we have no written rules about non-proliferation"* と述べている（`board-decisions.md` の 8.8 節）。**逆側（記録と食い違う）**: 同氏は "to the best of my knowledge" と留保している。実際には、2005 年の Wonka（差が小さく承認しない）、2008-05 の *"Recommend: rejection for similarity"*、2009 年の Falcon の *"Not different enough from the LGPL to warrant approval."* が在る（#302・§1.172）。正式な方針が無くても、勧告の運用は在った。2025 年の理事会の留め置きは、その運用の現在の形である |
| *"3) The Board believes that it substantially duplicates an existing license."*（オープンソースだが承認されない理由として *"1) It has not been submitted for certification in proper form."*・*"2) The Board considers it a vanity license."* と並べた） | John Cowan 氏 2012-06-07 | Villa 氏の上の通が答えていた相手。リストの古参の理解では、重複は承認されない理由の 1 つだった。Villa 氏の「正式な方針は無い」と、この理解と、#302 の勧告の記録の 3 つが並ぶ。ACD に当たるのは 3 番目で、差は条文で示す（register の B10・meta Q37） |
| *"It is not perfect, but it is long-settled, and will not be revised until many months (more likely years) of work have been done."*（人気の一覧について） | Luis Villa 氏 2012-06-04 | Villa 氏は 2012 年時点で、一覧の見直しには数か月、おそらく数年の作業が必要だと見込んだ。実際の更新履歴を述べた発言ではない。その後の保守状況への評価は Phipps 氏 2020（meta Q37）を参照。ACD が分類を名乗らない理由の支え |
| *"As long as that list remains, I will object. It is inaccurate, incomplete, misleading, subject to cronyism and personal bias by members of the OSI board of directors, and does not reflect the actual importance or uses of those licenses."* | Lawrence Rosen 氏 2012-06-04 | B2。Rosen 氏が異議を唱えたのは、当時の一覧が不正確・不完全で、実際の重要性や利用を反映しないという点である。利用の証拠を審査で考慮すること全般を否定した発言ではない。**逆側**: 個人の発言で、一覧は残った |

**2026-11-12 の追記 —— 同じ年の 4 月、ライセンスのページを短い一覧へ導く案。** `rounds/2012-04-license-discuss-licenses-landing-page-observed.txt`（4 通・件名が "BSD, MIT" に変わった枝と合わせて全 45 通）。Karl Fogel 氏は *"Historically, we haven't tried to steer newcomers toward choosing the most popular / widely-recognized licenses, probably because we thought it more important to remain neutral among all OSI-approved licenses."* と書き、新しく来た人を短い一覧へ導くページを提案した。Luis Villa 氏は許容型の筆頭について *"Apache fills the same purpose[1] (permissive license) while being better drafted and properly handling patents."* と書いた —— **B10 の特許の側の有利な面**: 特許を正しく扱うことを、一覧の先頭に置く理由とした記録（`gap-measurements.md` §1.144 の Cowan 氏 2014 より 2 年早い）。Lawrence Rosen 氏は *"I would probably recommend to someone who doesn't really care about his copyright other than to give it away to use CC0 or the BSD license."* と書いた —— 献呈の型を勧める弁護士の文（有利な面）。同氏は同じ通で、OSI が利用者の事情を知らずに勧めることには反対した。John Cowan 氏は *"All that matters, finally, is an argument good enough to convince 7 out of 12 OSI board members; in practice, probably fewer."* と書いた。**逆側**: 一覧の先頭に置かれることと承認は別で、ACD が承認されても短い一覧に入るわけではない（§1.185・#322）。

**この節が establish しないこと。** Villa 氏の文は留保つきの個人の理解で、OSI の方針の文ではない。2012 年の運用の全体は、この節では数えていない。

## 1.179 審査の仕事は 4 つの問い —— OSD、独自で正当な条項、法的な健全さ、大きく持続するプロジェクト（OSET Public License・2015）（2026-11-11）

`rounds/2015-09-to-11-license-review-oset-public-license-observed.txt`（6 通）。Open Source Election Technology Foundation の依頼で Heather Meeker 氏が 2015-09-01 に出した、MPL 2.0 を元にした選挙の技術のためのライセンス。委員会は政府に有利な条項（§4）を MPL 2.0 の元の形へ戻すよう求め、本文から財団の名を外して再利用できる形にしたあと、2015-11-12 に *"The OSI has approved the OSET Foundation Public License version 2.1."* と告げた。2 か月半で、弁護士が起草し財団が出した提出である（同じ弁護士が起草した Tidepool は、提出者が自分で止めた・§1.166）。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"Our job is to decide: a) does the OSET license meet the letter and spirit of the OSD? b) does it contain unique and valid provisions, such that no existing license is sufficient? c) is it legally sound? d) is it going to be used by a significant and sustained project?"* | Josh Berkus 氏（委員会）2015-09-10 | B10・B1・B2 の不利な面。審査の仕事を 4 つの問いで述べた。ACD は (a) を満たすと主張でき、(b) は register の B10 が条文で示す。(c) は法的なレビューを受けていない（B1）。**(d) には答えられない** —— 本リポジトリ 1 件で、大きく持続するプロジェクトは無い。#312（同氏 2014「使う意思の無いライセンスには反対」）に足した。**逆側**: 個人の言い方で、委員会の規則の文ではない。同氏は翌日 *"It is NOT OUR BUSINESS to tell an OSS project that they should have a different license"* とも書いた |
| *"I don't think we've been consistently enforcing the 'recommend a proliferation category' requirement at the outset, but would you agree this license ought to be classified as 'special purpose'?"* | Richard Fontana 氏 2015-09-03 | 分類の扱い。提出者が分類を勧める手続きは一貫して当てられていなかった（meta Q37 の「分類は名乗らない」と同じ観察）。Fontana 氏は OSET を special purpose と分類することに同意するかを尋ねた。この通で分類が確定したわけではなく、ACD の提出時に分類を求められるかも別に確認する必要がある |
| *"Given the concerns expressed here about the OSET Public License privileging one class of licensees, we ask that the OSET Foundation revise the OSET Public License to revert section 4 to the corresponding ancestral version of that section in MPL 2.0."* | Richard Fontana 氏（委員会として）2015-10-14 | 受領者の一部（政府）を有利にする条項は戻すよう求められた。ACD は受領者を区別しない。受け手（*"You"*）を定める条は、1.0 と 1.5 では §1.4、1.4 では §1.6（1.4 の §1.4 は献呈者の定義）で、どれも一部の受け手を区別しない。条件を課さないと書く条は、1.0 と 1.4 では §10.1、1.5 では 4.1 である。OSET で問題になった政府受領者向けの優遇は、ACD の利用条件には無い。有利な面（2026-12-04: 旧文の「§1.4 の "You"」は 1.0 と 1.5 の番号で正しく、1.4 の番号でだけ外れていた。別の AI の PR 7341 の直しは 1.4 だけを書いていたので、版ごとに名指した） |
| 提出者の名を本文から外す提案: *"That way, the text of the license will be "templatized" for use by others."* | Heather Meeker 氏 2015-11-04 | Meeker 氏は、ほかの採用者が使える型板にするため、提出者固有の名を外すよう提案した。再利用性を点検する具体例だが、この発言だけでは修正が承認の必須条件だったかは分からない（§1.168・§1.170）。ACD の本文は個人も組織も名指さない（§1.168 の行） |

**読み。** OSET の審査は、弁護士の起草、財団の後ろ盾、具体的なプロジェクト（TrustTheVote）を持つ提出が、条項の修正と名の外しを経て 2 か月半で承認された例である。ACD が持たないのは (c) と (d) で、どちらも提出の前に記録の上で変えられない。

**この節が establish しないこと。** Berkus 氏の 4 つの問いは個人の言い方で、承認の理由として理事会が述べた文ではない。OSET の承認の議事録は読んでいない。

## 1.180 契約でないライセンスは、受領者に保証の権利を放棄させられるか —— 2002 年の承認の窓口（Nelson 氏）の懸念と反論（2026-11-11）

`rounds/2002-08-license-discuss-legal-soundness-observed.txt`（4 通・スレッドは全 88 通）。承認の窓口だった Russell Nelson 氏（License Approval Committee は 2003-04 に作られ、本人が委員長を名乗るのは 2004 年から）が 2002-08 に、理事会の決定（AFL の承認と、クリックラップを求めるライセンスの扱い）を報告して始めた議論。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"From what various legal scholars tell me, a non-contractual license (such as the GPL) cannot cause you to give up your warranty rights. Only a contract can do that."* | Russell Nelson 氏（承認の窓口）2002-08-02 | §2.3・§13・§14 の不利な面。ACD の §2.3 は受け入れの行為を要しないと述べる。**2026-12-01 訂正:** それだけで契約が成立しないとは決まらない（`review-readings-2.md` §1.261）。実際に非契約と評価され、この見解が当てはまる場合には、§13 の保証の否認と §14 の責任の制限は、受領者を縛らないかもしれない。#321 として記録した。費用を負うのは受領者ではなく Dedicator で、採用者を遠ざける向き（B2） |
| *"IMO it's not all that germane to warranty disclaimer, and I'm not buying the chain of extrapolation that leads from this case to the conclusion that click-wrap might be necessary."* | Bruce Perens 氏 2002-08-03 | 逆側。Nelson 氏が根拠にした判決は保証の否認には関係が薄い、という反論。GPL をはじめ、同意を求めない承認済みライセンスは、いまも保証を否認している |
| *"At the July OSI board meeting last week, we approved the Academic Free License (think MIT/BSD/X11/Apache with a patent grant)"* | Russell Nelson 氏 2002-08-02 | B10 の参考。寛容なライセンスに特許の許諾を足したものは 2002 年に承認されている（AFL は通知の条件を持つ）。register の B10 が測った差（明示の特許許諾 ∧ 無条件）は、この型に条件の無さを足したところにある |
| *"One of the benefits of the OSI Certified certification mark is that users of such certified software can be assured that the licenses are OSD compliant without having to read and understand the entire license."* | Lawrence E. Rosen 氏 2002-08-14 | B13 の逆側。Rosen 氏が挙げた利点は、認証されたソフトウェアについて利用者が全文を読まずに OSD 適合性を確認できることだった。ACD の特許許諾や免責が自分の利用にどう及ぶかを確かめる負担まで、その印が取り除くとは述べていない。ただし承認されれば、OSD に適合するかを確かめるために本文を全部読む費用（B3 の一部）は、利用者の側では小さくなる。**逆側**: 審査する側は全部を読む |

**2026-11-12 の追記 —— 同じ年の 10 月、click-wrap の議論（2002）。** `rounds/2002-10-license-discuss-click-wrap-observed.txt`（3 通・スレッドは全 11 通）。Rod Dixon 氏（署名に J.D., LL.M.）は、同意を形づくる手順はライセンスを出す側の利益だと書き、*"many on this list seem to have no aversion to the warranty disclaimer, which, if enforceable in a particular state, is not exactly user-friendly."* と続けた。同じスレッドの最後で同氏は *"If there were no clickwrap or if you lived in Russ' world, you might have a better argument challenging the license (browser-wrap) on the basis that there is no manifestation of mutual assent."* と書いた。**不利な面**: 同意を求めない形（ACD の §2.3）は、相互の同意の表示が無いことを理由に条項を争われる余地を残す —— #321 の向きを、法律家の肩書きを持つ人が述べた記録である。**逆側**: Nelson 氏は同じ日に *"I guess I just can't believe that so many sober people take click-wrap so seriously."* と click-wrap の効き目そのものを疑い、OSD 10 は後に特定の技術やインターフェースへの依存を禁じた。**2026-11-30 訂正**: 同意の手順一般を禁じたわけではない（公式本文・注釈と承認済み OSL-3.0 / AFL-3.0 §9 は [FAQ A24](FAQ.md)）。受諾を ACD の許諾の要件として足すことは §2.3 と異なるが、それだけで OSD 10 に反するとはいえない。

**この節が establish しないこと。** 2002 年の個人の発言と承認の窓口の報告で、法律家の判断ではない（Nelson 氏は「法学者から聞いた」と書いている）。保証の否認が契約なしに効くかは法域の問いで、この節は決めない。 **2026-11-12 の追記 —— 同じ 10 月、Nelson 氏が OSD に「使用と改変を制限しない」を足そうとした（2002）。** "a proposed change to the OSD"（`license-discuss` 2002-10〜11・74 通・`rounds/2002-10-license-discuss-proposed-osd-change-use-and-click-wrap-observed.txt` に 11 通）。Russell Nelson 氏（承認の窓口）は、次の木曜の理事会に 1 つの条を出すと書いた —— *"A license may not restrict use or modification of a lawfully obtained copy of a work."* 議論はすぐ、クリックラップ（受け入れの手順）と、契約が無くても免責が効くかへ移った。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"I know that you need a contract to disclaim warranties, but I'm not sure that it's necessary to disclaim a warranty on a gift."*、*"At the end of the day, Larry, the community doesn't want to use software for which it has to contract to use."* | Russell Nelson 氏（承認の窓口）2002-10-26 | Nelson 氏が疑問にしたのは、贈与ならそもそも保証を否認する必要があるかである。保証が生じる場面で、契約なしの否認が有効だと述べたものではない。ACD の §2.3 だけでは、ACD が契約を作らない贈与に分類されるとは決まらない（§1.261 の 2026-12-01 訂正）。8 月の同氏の文（上の表の 1 行目）は「契約でなければ保証を放棄させられない」だったので、2 か月で「贈与なら要らないかもしれない」へ動いている。どちらも見通しで、法の判断ではない |
| *"if there's no contract, there cannot possibly be any restrictions."* | Nelson 氏 2002-10-30 | ACD は受領者に制限を課さない（§10.1）ので、契約が無いことで失う制限が無い。免責の効力（#321）に加え、献呈者の約束に誰が依拠できるかも別に確かめる必要がある。ACD-1.4 §5.3 は依拠をその法域が認める限度にとどめ、§3・§4 の効力をそこから独立させる |
| *"I will ALWAYS recommend to my clients that they use such notices for their software, and that they require their sublicensees to use such notices."*、*"the courts are clear about the importance of such notices for contract formation."* | Lawrence E. Rosen 氏 2002-10-26 | **不利な面。** Rosen 氏は契約成立における通知の重要性を挙げ、依頼者には通知を使い再許諾先にも使わせるよう勧めた。ACD-1.4 の §2.3 が不要とするのは受領者による受諾行為で、1.4 の §16.1・§16.2 は献呈者による適用通知を扱う（1.5 では受諾の不要は 4.2・適用の通知は 10.1〜10.2 —— 番号が違う）。この二つを比べるには通知と受諾を分ける必要がある。11 月にも同氏は *"we ought to use enforceable contracts when we license our software."* と書いた（#321 の追記） |
| *"I doubt that any lawyer would advise support of this change to the OSD, if it pertains to the clickwrap issue."*、*"Calling an open source license a gift is nice semantics, but I am unsure what else that description gets us..."* | Rod Dixon 氏（Rutgers の法学の客員助教授と署名）2002-10-26 | 不利な面。贈与と呼んでも、違反に対する救済は他のライセンスと同じだろう、という見通し。ACD では、受領者の利用条件違反を理由とする救済と、献呈者自身が §5 などの約束に反した場合の救済は別の問いである。受領者に利用条件がないことから後者まで小さいとはいえず、免責の効き方も別に検討する |
| *"contracts involving mere use (as opposed to a copyright-holder right such as modification) are a Very Bad Thing."*、*"You could very well claim that you did not know the terms, because you had no notice of them."* | John Cowan 氏 2002-10-26・27 | 両方の面。使うだけのための契約は悪い、という ACD の §2.3 と同じ向きの文と、通知を受けなかった人は条件を知らなかったと言える、という #321 の側の文 |
| *"Unless there is a structure that under current law gives some confidence that the disclaimers and limitations in particular will be enforced, there is a real disincentive for many entities to make software available on an open source basis."*、*"may not be enforced by many courts in many cases."* | Karen Williams 氏 2002-10-30（sybase.com から、自社の提出について） | **不利な面で、#321 の 4 例目。** 提出した会社の側の人が（署名に肩書きは無く、*"In my opinion, the current legal reality"* と書いた文を法の見通しとして読む）、同意の明確な表示を求めない構造は多くの裁判所で執行されないかもしれず、免責が効く見込みが無ければ公開をためらう主体が多い、と書いた。ACD を採るかを決める組織の法務が同じ読みをすれば、採用を遠ざける（B2）。同氏は、承認済みの IBM Public License などが使用を受け入れの条件にしていることも挙げた。ACD はそれもしない |
| *"consent is for the product liability clauses in the licenses, not the copyright grants."* | Mahesh T Pai 氏 2002-11-01 | 不利な面。Pai 氏は *"in copyleft sense"* と断り、著作権の許諾と製造物責任を扱う条項を区別した。ACD §13 は保証の否認、§14 は責任の制限を扱う。この比較は両条の効力を調べるきっかけになるが、両条にどの法域でも同意が必要だと示すものではない |
| *"Some of us would like to see people who give away software relieved of all liability by law.  The trick is to get this to be true in all possible jurisdictions"* | Cowan 氏 2002-11-02 | 法域の問い。ACD の §14 は「法が許す限り」の形で、法がそれを許すかは法域による（`jurisdictions.md`） |

**読み。** 2002 年 10 月の議論は、受け入れを求めない形の費用（#321）を、承認の窓口（Nelson 氏）と list の弁護士が正面から争った記録である。Nelson 氏は贈与の形を守る側、弁護士は契約を作る側に立った。ACD は前者の形をとり、費用は免責の効き方に出る。のちの OSD 10 とその注釈が扱うのは、特定の技術やインターフェースへの依存である（`submission-osd.md` の OSD 10 の行）。**2026-11-30 訂正**: 同意の手順一般を禁じるとも、受け入れなしの免責が効くとも決めていない。

**この追記が establish しないこと。** Nelson 氏の案が理事会でどう扱われたかは、このスレッドには無い。いまの OSD に同じ文は無い（ドシエの OSD の写しに *"lawfully obtained copy"* は現れない）。Sybase のライセンスの審査そのもの（別のスレッド）は読んでいない。

**同じ追記の前段（2002-08）—— 許される制限を列挙する案。** 10 月の案の 2 か月前、Nelson 氏は "A new "use" clause in the OSD"（`license-discuss` 2002-08・12 通・`rounds/2002-08-license-discuss-osd-use-clause-observed.txt` に 4 通）で、許される制限だけを列挙する形の条を、OSD の 11 番目の条として出していた —— *"A license must not restrict the use or modification of the software in any way except the following: it may disclaim warranties, it may grant limited patent use rights, it may specify arbitration, it may suspend use rights if the user sues for patent infringement, and it may prohibit modifications which remove legal information."* 理由は *"There's nothing in the OSD that clearly prohibits restrictions on use."* だった。Lawrence Rosen 氏は列挙でなく一般の形（使用の権利を制限しない）を、Brian Behlendorf 氏は OSD を広げること自体への疑いを書いた。**ACD への当たり方**: ACD は列挙された 5 つの制限のどれも使用の制限として持たない（保証の否認 §13 は制限でなく否認、特許の許諾 §8 は終了しない・§8.2、仲裁も報復の終了も持たない）ので、この最も狭い案の下でも当たらない。**逆側**: 今の OSD に同じ条は無い。ACD に有利な基準が在ることを示すのではなく、最も厳しい案でも ACD が通ることを示すだけである。

## 1.181 承認は受け入れの床であって、下流の一覧ではない —— "why standard licenses"（2014）と Apache の第三者ライセンス方針（2015）（2026-11-11）

`rounds/2014-04-license-discuss-why-standard-licenses-observed.txt`（4 通・スレッドは全 25 通）と `rounds/2015-05-and-08-license-discuss-apache-third-party-policy-observed.txt`（7 通・2 本のスレッドは全 31 通と 11 通）。前者は Luis Villa 氏が 2014-04-27 に、標準的なライセンスを使う理由を説明する文が FAQ にもサイトにも無いとして、FAQ の下書きを示して始めた議論。後者は Lawrence Rosen 氏が、Apache Software Foundation（ASF）が第三者のライセンスを A・B・X に分けて受け入れる方針を、OSI に任せる形へ変えるよう提案した議論で、ASF の legal-discuss から cross-post された。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"OSI approval signifies to me that a license meets minimum standards of acceptability, minimum standards of conformance to FLOSS norms"* | Richard Fontana 氏 2014-04-28 | 有利な面。承認は受け入れられる最低の基準を満たすことの印で、推薦ではない、という読み。ACD が求めているのはこの床である。**逆側**: 同じ通で *"But only some OSI-approved licenses go further and inspire for me the kind of trust and confidence spoken of in Luis's draft FAQ entry."* と続け、承認されても使う側の信頼は別に要る、と書いた |
| *"The fact that it was approved by the OSI is very important but it does not transform the Attribution Assurance License into something that is "standard" in a common-sense sense."* | Richard Fontana 氏 2014-04-28 | B2 の不利な面。Fontana 氏の具体例は AAL で、OSI 承認だけで一般に「標準」と認識されるわけではないと述べた。ACD でも承認と普及は別々に立証する必要があるが、この発言から将来の採用状況や系列への位置づけは予測できない。ただし ACD は既知の系列に属さないので、承認されても AAL と同じく「標準」とは読まれにくい側に立つ。#322 に記録した |
| *"I'm not quarreling with OSI's attempt to get everyone to use approved licenses, but I have long challenged your attempts to steer people toward some subset of those licenses."* | Lawrence Rosen 氏 2014-04-28 | 有利な面。承認済みのものの一部へ人を寄せることへの異議。§1.177 の「全部か、良いものだけか」と比較できるが、この発言の対象は承認後の利用者への案内である。何を根拠に新規ライセンスを承認すべきかまでは述べていない。**逆側**: 個人の発言で、FAQ の下書き自体は標準的なライセンスを使う理由を述べるものだった（FAQ に入ったかは確かめていない） |
| *"Same with "ALL other" OSI-approved licenses since each package would have to be reviewed as to whether it would be okay."* | Nigel H. Tzeng 氏（利用者の組織）2015-05-28 | B2 の不利な面。Tzeng 氏の組織では、対象外の組み合わせについては OSI 承認済みでもパッケージごとに確認が必要だった。他の組織も同じ手続を取るかは、この事例からは分からない。#322 |
| *"OSI *might* be able to determine what we legally can do (though I doubt that), but they have not a clue (no disrespect) what our *policy* is as well as the background and rationale behind that policy."* | Jim Jagielski 氏 2015-05-26 | 下流の一覧は各組織の方針で決まる、という立場。Ross Gardler 氏も同日 *"The OSI is not qualified to make judgments on ASF cultural mission."* と書いた |
| *"Even though I am outside GC for OSI, I think that these issues are critical to ASF and should remain a decision made by ASF."* | Mark Radcliffe 氏 2015-05-27 | 同じ立場を、OSI の外部の general counsel と自ら書いた人が述べた。OSI の承認と、財団がどのライセンスを受け入れるかは別の決定である |
| *"It's hard to see why this Apache-specific discussion is being redirected to OSI's mailing list and I suggest we end the conversation unless there is a specific and well-defined question for us to answer."* | Simon Phipps 氏（opensource.org のアドレスから）2015-05-29 | Phipps 氏は、OSI が答えるべき具体的で明確な問いがあれば別として、Apache 固有の議論をこのリストで終えるよう提案した。財団の採用判断と OSI の審査を分ける材料だが、理事会が討議範囲を決議した記録ではない |
| *"Enforcing compliance with licenses and copyright law requires legal review even for FOSS licenses that Apache lists in Category A."* | Lawrence Rosen 氏 2015-08-22 | 逆側。一覧に載っていても、遵守には法的な確認が要る、という見方。一覧は審査を消すのではなく、審査の入口を決めるものである |

**いまの ASF の一覧（2026-11-11 に WebFetch で読んだ要約・逐語ではない）。** `https://www.apache.org/legal/resolved.html` は、受け入れの基準を OSD への適合に置き（OSI の承認の語は使っていない）、Unlicense と 0BSD を Category A に挙げ、CC0 を public domain と同様に扱うものとして挙げる。一覧に無い場合の一般の規則は書いておらず、問いは Legal Affairs Committee（legal-discuss か JIRA）へ出す。**有利な面**: 献呈の型そのものは、少なくとも一つの大きな財団の一覧で既に受け入れられている。基準が OSD への適合なので、ACD の論じ方（OSD の逐条）はそのまま使える。**逆側**: ACD はどの一覧にも無く、載るかは各組織が決める。0BSD の作者は、CC0 や MIT-0 が企業の法務で押し返しを受けたと証言している（`ACD-OSI-BOTTLENECKS.md` の B6 の 2026-11-08 の注）。

**読み。** 承認が示すのは受け入れの床で、そこから使われるまでには各組織の一覧と審査がある。ACD の B2（採用者 1）は承認の前の問いで、この節が足すのは承認の後にも同じ費用が残ることである。承認の判断そのものには当たらない。

**この節が establish しないこと。** 2014 年と 2015 年の個人の発言で、OSI の規則の文ではない。Villa 氏の FAQ の下書きが公開されたか、Phipps 氏の 2015-05 の役職は確かめていない。ASF の現行の一覧は WebFetch の要約で読んだので、逐語の照合はしていない。ASF が ACD をどう扱うかは、この節は何も言わない。

## 1.182 理事会は何を却下するか —— 2007 年の分類の採択と "License Proliferation Dissatisfaction"（2026-11-11）

`rounds/2007-04-license-discuss-license-proliferation-dissatisfaction-observed.txt`（5 通・スレッドは全 22 通）。ライセンス増殖の委員会を共同で率いた Russ Nelson 氏が 2007-04-22 に、理事会が委員会の報告を承認し分類を支持したと告げ、分類で下位に置かれた AFL と OSL の作者 Lawrence Rosen 氏の異議に答えた議論。分類は承認の可否ではなく、承認済みのライセンスの並べ方である（分類が承認の category であることは `review-corpus.md` と `review-outcomes.md` が扱う）。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"we do our best to reject licenses that (1) have obvious legal problems, and (2) do not have such an overwhelming community of use that the community itself becomes a legal force."* | Michael Tiemann 氏 2007-04-24（理事会の判断を "we" で述べた） | B1 と B2 を併記する理由になる。**2026-12-01・説明訂正**: 同氏は二条件が重なる対象を却下する努力を述べ、合否の必要十分条件を列挙していない。ACD で確認している採用は 1 件（B2）で、この共同体の効果を示す証拠は無い。しかし「法的な健全さだけで合否が決まる」ことは、この発言から導けない。法律家のレビューが無い事実（B1）と併記し、他の審査基準の免除には使わない（#323）。[原投稿](https://lists.opensource.org/pipermail/license-discuss_lists.opensource.org/2007-April/012741.html)と[現行の審査手続](https://opensource.org/licenses/review-process)の承認基準は別に読む。**逆側**: 「明らかな」問題に限った文で、法的なレビューが無いことそのものを理由にしてはいない。2007 年の一人の発言で、規則の文ではない。翌年の MirOS は、共同体の大きさを問われず OSD への適合で承認へ勧められた（§1.167） |
| *"At one point it was proposed that we really should try to winnow the field to 3-4 licenses, tops--reciprocal, liberal, and one or two others. We did not take such a drastic approach after looking in more detail at the wide range of licenses and communities using those licenses."* | Michael Tiemann 氏 2007-04-24 | 有利な面。理事会は承認済みのライセンスを数本へ絞る案を検討し、採らなかった。Andrew C. Oliver 氏は同じスレッドで、承認の手続きそのものを閉じ、承認済みのものだけをオープンソースと宣言する案を出した。手続きは閉じられず、承認はその後も続いた |
| *"They want a license that solves a particular legal problem, and for them, I would advise that they follow their attorney's advice, not the advice of the OSI, which has more to do with policy, economics, advocacy, and the like."* | Michael Tiemann 氏 2007-04-24 | 有利な面。人気が判断の軸でない利用者が居ることを、理事会の側が認めた。ACD の gap（B10）は、特定の問題を解くライセンスとして論じる形と合う。**逆側**: 同じ文は、その利用者は自分の弁護士に従え、とも言っている。個別の法的課題を持つ利用者に、自分の弁護士の助言を求めるよう勧めた文である。それは ACD の起草側が独立した法的レビューを得たか（B1）とは別に確認する事項である。その別の事項として、ACD 自身は独立した法的レビューを持たない（B1・不利）ことは残る |
| *"If he can get the numbers up on his license, then we will certainly consider moving his license(s)s to the "Strong Communities" category."* | Russ Nelson 氏 2007-04-22 | Nelson 氏が約束したのは、当該ライセンスの利用が増えれば Strong Communities への移動を検討することだった。移動の確約や、採用件数による自動的な再分類を示す記録ではない。同じ通で *"We did not consider it practical to recommend licences that are rarely used, however sound their legal drafting may be."* とも書いた。起草の質が高くても、ほとんど使われていないライセンスを推薦するのは実際的でないという説明である |
| *"Isn't the position that new licenses are disrecommended (by definition, licenses that start out as "less popular"), also a position against improvement and change?"* | Brian Behlendorf 氏 2007-04-23 | 有利な面の批判。新しいライセンスは定義上「人気が無い」ところから始まる。**逆側**: 批判であって、分類の方針は変わらなかった。Rosen 氏は *"Remember, I wrote the bylaws and know what OSI's mission was supposed to be. "Ranking for popularity" was never a part of it."* と書いた |

**読み。** 2007 年の分類は、承認の基準ではなく推薦の基準として人気を使った。理事会の側は、承認済みを数本へ絞る案も、承認を閉じる案も採らなかった。一方で Tiemann 氏は、明らかな法的問題が在り、かつそれを補うほど大きな利用の共同体も無いライセンスを、却下するよう努めていると述べた。承認の判断が法的な健全さに寄ることまでは、この文から導けない（同じ通は、法的な考慮から意図して距離を置いたとも書く）。ACD には、そのような共同体を示す証拠が無く、本文を確かめた法律家も居ない。

**この節が establish しないこと。** Tiemann 氏の文は 2007 年の一人の発言で、理事会の決定文ではない（同氏の 2007-04 の役職は、この通の署名からは確かめていない）。「明らかな法的な問題」が ACD に在るかは、この節は何も言わない。分類の制度はその後も変わっており、いまの分類の運用は `board-decisions.md` が扱う。

## 1.183 個人の起草者に示された順序 —— gap と概念を先に、最後に弁護士（The Libre Source License・2019）（2026-11-11）

`rounds/2019-08-license-discuss-libre-source-license-observed.txt`（4 通・スレッドは全 52 通）。Moritz Maxeiner 氏が個人で起草し、Contribution Public License から Libre Source License へ名を変えて 2019-08-08 に再び出した下書きへの返信。同氏の投稿は全 508 か月の写しで 2019-08 の `license-discuss` だけに在り、同じ送り手と件名で調べた保存記録には `license-review` への提出を見つけていない（2026-11-11）。前の名のスレッドで Lukas Atkinson 氏が特許の許諾の無さを指摘した 1 通は `reviewer-positions.md` に在る。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| [*"You really should be working with a legal person on this if you're serious about it; there are a lot of basic drafting issues and language inconsistencies in all the drafts you have presented so far on this mailing list."*](rounds/2019-08-license-discuss-libre-source-license-observed.txt#L19-L19) | McCoy Smith 氏 2019-08-08 | B1 の不利な面。法律家の無い個人の起草への、同じ年の 2 つ目の指摘（#262 の Perens 氏 2019-05 に足した）。同じ通で *"I'm not sure I see a reason for anyone to spend the time given these issues seem to persist as your drafts continue to evolve."* —— 起草の問題が、下書きを重ねても残り続けているように見えることを挙げて、時間を使う理由があるか分からないと述べた。直前には *"People of course are welcome to comment if they so choose"* とも書いた（#320 に足した） |
| [*"Outline the gaps you are seeing in existing OSI approved licenses vs what your goals are."*](rounds/2019-08-license-discuss-libre-source-license-observed.txt#L42-L42) に始まる 3 段と、最後の [*"After that, I'm afraid, you'd likely need to hire a lawyer, if you want a license that meets your goals, meets the OSD, and is drafted according to good legal standards."*](rounds/2019-08-license-discuss-libre-source-license-observed.txt#L46-L46) | McCoy Smith 氏 2019-08-08 | 起草の順序の勧め: 既存のライセンスとの gap を述べる → 埋め方を条文でなく概念で述べる → gap が在るか、OSD に適合するライセンスで目標が満たせるかへの反応を見る → 弁護士。ACD は gap の主張（B10）を持ち、提出の材料は gap の行から始まる（`SUBMISSION-MATERIALS.md`）。**逆側**: ACD は条文を先に出し、5 つの版を重ねた。最後の段（弁護士）は無い（B1） |
| [*"My opinion is different, I think everything you have done and asked for is appropriate for this list."*](rounds/2019-08-license-discuss-libre-source-license-observed.txt#L82-L83) | Pamela Chestek 氏 2019-08-08 | 有利な面。下書きを list に出して意見を求めることは、この list に適切だ、という立場。同じ通で *"So I'm not sure it's the best way to go about drafting a license. But it has been a good demonstration of how difficult it is to write a good, solid license."* とも書いた |
| *"I'll refrain from posting further updates on the LSL itself for a while and rethink my approach."* | Moritz Maxeiner 氏 2019-08-08 | 起草者は LSL 自体に関する更新の投稿をしばらく控え、進め方を再考すると述べた。この返信が記録するのは当時の意向で、その後の正式提出の有無は別の記録で確かめる必要がある |

**読み。** Smith 氏がこの下書きに示した作業順序は、既存ライセンスで満たせない目的を整理し、概念を詰め、その後に法律家と条文を仕上げるというものだった。ACD の提出の材料はこの順序の前半と合う（gap から述べる）。合わないのは、条文が先に在って版を重ねたことと、最後の段が無いことである。Chestek 氏は list に下書きを出すこと自体を適切とした。

**この節が establish しないこと。** 2019 年の個人の発言で、OSI の規則の文ではない。Smith 氏と Chestek 氏の 2019-08 の役職は、これらの通の署名からは確かめていない。Maxeiner 氏が投稿を止めた理由がこの 2 通だけかは、この節は言わない。

## 1.184 献呈と許諾を 1 つに持つ文書は、審査するなら全体を —— CC0 を招く前の議論（2012-01）（2026-11-11）

`rounds/2012-01-license-review-invite-cc0-observed.txt`（5 通・両 list で 23 通）。Karl Fogel 氏が 2012-01-03 に `license-review` で、Creative Commons に CC0 の提出を招くことに反対はあるかと問うた議論（*"Does anyone here on the license review committee think that inviting Creative Commons to submit the CC0 Dedication for OSI approval is a bad idea, and if so, why?"*）。招いた後の審査本体は `review-precedents.md` §1.138 が読んでいて、意向調査は 13 対 8 で反対、反対の 13 人は全員が特許を理由に含めた。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"I see no problem with approving it as a whole: the combination of a copyright disclaimer with a copyright license is a copyright license."* | John Cowan 氏 2012-01-03 | B4 の有利な面。放棄と許諾の組み合わせは、全体として 1 つの著作権のライセンスだ、という読み。ACD の §3 と §4 も一つの文書に含まれるので、構造を比較する材料になる。ただし Cowan 氏が全体を承認してよいと述べた対象は CC0 であり、ACD の審査対象性を判断したものではない。同じ通で *"software licensed under CC0 is open source, period."* |
| [*"I don't think it would make sense for OSI to review a portion of an integral legal document like CC0. Either review for certification/approval the whole thing or not at all."*](rounds/2012-01-license-review-invite-cc0-observed.txt#L198-L200) | Richard Fontana 氏 2012-01-04 | B4 の両面。Fontana 氏は CC0 を一体の文書として審査すべきだと述べた。Glaser 氏は fallback 部分の提出を提案しており、対象範囲について意見は分かれた。ACD でも §4 の単独の説明で §3 の献呈との関係に答えられるかが問われうる。**逆側（有利）**: 全体を一体の文書として審査し、全体を承認しうる、という前提でもある |
| [*"I think submitting the licence fallback of CC0 for review as an Open Source licence is a very good idea. (This is distinct.)"*](rounds/2012-01-license-review-invite-cc0-observed.txt#L78-L79) | Thorsten Glaser 氏 2012-01-03 | B4 の不利な面。同じ通で、全体を見たうえで、著作権が無いと述べる部分は著作権のライセンスとして認証しない、という立場を続けて書いた（原文はアーカイブで引用符が化けているので、ここでは要約で書く）。ACD の §3 は認証の外に置かれうる |
| *"But let's remember what 99.9% of people are going to understand if we approve this license: "OSI says CC0 is an open source license"."* | Karl Fogel 氏 2012-01-03 | 承認が外からどう読まれるか。献呈を含む文書を承認すれば、ある程度「OSI は公有を open source と言っている」と受け取られる、と同じ通で書いた。これは CC0 を仮に承認した場合についての Fogel 氏の予想である。ACD では、文書の承認と §3 の献呈が各法域で有効かという判断を混同させない説明に生かせる。**逆側**: 同じ通で、新しい混乱が今の混乱より良いかもしれない（*"IMHO it might well be"*）とも書いた |

**読み。** CC0 の審査が特許で止まる前に、委員会の側は構造（放棄と許諾を 1 つに持つ文書）を審査できるかを論じていた。全体として 1 つのライセンスだという読み（Cowan 氏）と、一体の文書は全体を審査するか、しないかだという立場（Fontana 氏）が出て、どちらも審査そのものを退けていない。放棄の部分を認証から外す立場（Glaser 氏）も在った。BOTTLENECKS の B4 の「意向調査で構造を理由にした人はいない」は意向調査の記録として動かないが、提出の前には構造への留保が在った。

**この節が establish しないこと。** 個人の発言で、OSI の決定ではない。Fogel 氏と Fontana 氏の 2012-01 の役職は、これらの通の署名からは確かめていない。Glaser 氏の文の後半はアーカイブの文字化けのため逐語で引いていない。

**2026-11-11 の追記 —— 1 か月後、利用者が承認を求めたスレッド（2012-02）。** `rounds/2012-02-license-review-osi-recognition-cc0-observed.txt`（7 通・全 17 通）。Carl Boettiger 氏が CC0 を承認の候補として出し、Creative Commons が自分で出すのを待つことになった。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"What practical problem do you consider this licence (in truth, a professed public domain declaration with a failsafe fallback to a simple permissive licence) to solve that is not already solved by MIT License or Fair License?"* | Rick Moen 氏 2012-02-02 | B10 の不利な面。ACD と同じ型に、既存の許容型で解けていない何を解くのかが最初に問われた。同じ日に同氏は *"A bit perverse and nothing I'd recommend anyone use, but every bit as open source as the endless variety of other simple permissive licence variants."* とも書いた —— 適合は認め、勧めない。ACD の答えは帰属の無さではなく特許の側に在る（B10、`gap-measurements.md` §1.146 の 2015 年の行と同じ） |
| *"CC0 was explicitly created to solve the license challenges I have (applying equally well to data and code, not burdening the user with deciding what's substantial, and being appropriately vetted by legal experts)."* | Carl Boettiger 氏（利用者）2012-02-02 | B1 の不利な面。利用者が既製の文書を選ぶ理由の一つに、法律家に吟味されていることを挙げた。ACD はそれを持たない。**逆側**: 同じ文が挙げるデータとコードの両方に当たること（ACD の §1.2）は、ACD が答える側の性質である |
| *"Many people would stay clear off a work with such a notice."* | Thorsten Glaser 氏 2012-02-02 | 有利な面。既存のライセンスに「同梱の要件を放棄する」と自分で書き足せばよいという勧め（Moen 氏）に対し、Glaser 氏は、その注記が付いた作品を避ける人は多いだろうと予想した。既存ライセンスに個別の例外を足す方法の弱点として比較できるが、実測した採用数や、新しい標準文書への需要を示した発言ではない |
| *"The normal objection is that a random submitter can't negotiate with the OSI for changes if they are wanted."* | John Cowan 氏 2012-02-02 | B12 と B14 の参考。普通の反対は、起草した側でない提出者は変更の交渉ができないことだ、と述べた。ACD は steward のオーナーが自分で出し、版を改めて応じられる。**逆側**: 本文を書いたのは AI で、交渉に応じる語はオーナーのものになる（B14） |
| *"After all, the requirement that the originator of a license be the one to submit it is not a hard requirement, it's just a tradition that we've kept because it's a good filter."* | Karl Fogel 氏 2012-02-02 | 起草した本人が出すのは厳格な要件ではなく、濾し器としての慣行だ、という説明。同じ通で、CC0 は増殖の費用を払ってでも評価に値すると書いた（*"despite the license proliferation cost"*） |

**この追記が establish しないこと。** 個人の発言で、OSI の決定ではない。Boettiger 氏が後に CC0 以外を選んだかは確かめていない。

## 1.185 採用の入口としてのライセンス選択サイト —— choosealicense.com の公開と、「無名には理由がある」（2013）（2026-11-11）

`rounds/2013-07-and-08-license-discuss-choosealicense-observed.txt`（5 通・スレッドは全 49 通）。GitHub が 2013-07 に公開したライセンス選択サイトを、Karl Fogel 氏が OSI の FAQ から案内するかを問うた議論（*"We may want to consider linking to it from OSI's FAQ, but it would be great to get people's opinions first."*）。8 月には選択サイトの偏りと、増殖の何が悪いかの議論になった。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"Historically OSI has shyed away from such things because they involve recommending licenses without being lawyers, and also suggest that some licenses are more useful than others."* | John Cowan 氏 2013-07-15 | OSI 自身は、どのライセンスを使うべきかを勧める場に立ってこなかった。採用の入口は OSI の外に在る（`review-readings.md` §1.181 の下流の一覧と同じ形）。**逆側**: 勧めないことは、承認を推薦と読ませない有利な面でもある |
| *"It is fairly obvious that the GitHub site's presentation of what licenses it recommends, and why, is politically biased"* | Richard Fontana 氏 2013-08-17 | Fontana 氏が偏りを指摘したのは、当時の GitHub のサイトがどのライセンスを何の理由で勧めるかという提示方法である。全ての選択サイトの評価や OSI の推薦方針を述べた文ではない。同じ通で、要約は不正確になりやすく、案内するなら多くの選択サイトを強い注意書きつきで、と書いた |
| *"So you would like people to read and comprehend, we'll say conservatively the 11 "Popular Licenses," and find one that has the major substantive aspects they want but that also does not have any aspect that could use some tweaking for their own business model -- say, for example, a delayed release date of source code, which will mean they will write another license, or find another obscure license that does what they want but is obscure for a reason."* | Pamela Chestek 氏 2013-08-19 | B2 の不利な面。無名のライセンスは理由があって無名だ、という読み。#289（同氏 2019「使われていないことは欠陥の証拠かもしれない」）の 6 年前の形で、#289 に足した。同じ通で、選択サイトは主な性質の要約で採用を決めさせるものだと書いた —— ACD の主な性質が短い要約に収まるかは B13 の問いである |
| *"It isn't that MORE licenses are necessarily bad. Instead, say that the proliferation of BAD (or "me-too" or "un-templated" or "legally questionable") licenses is bad."* | Lawrence Rosen 氏 2013-08-20 | 両面。増殖で悪いのは数ではなく質だ、という立場（有利）。挙げた 3 つの悪さのうち、ACD は「型に合わない」（既存の言い回しを借りない・#184）と「法的に疑わしい」と読まれうる（法律家の読みが無い・B1）。同じ通で、良し悪しは依頼人の必要によるので、この list のほとんど誰も（自分も）見分けられない、とも書いた |

**いまの choosealicense.com（2026-11-11 に WebFetch で読んだ要約・逐語ではない）。** 比較の表（`/appendix/`）は 47 本を挙げ、献呈の型の Unlicense、CC0、0BSD、MIT-0 を含む。OSI が承認していない WTFPL も載っている。ACD は無い。**有利な面**: 献呈の型そのものは、採用の主な入口に既に在る。載るかどうかは OSI の承認と同じ基準ではない。**逆側**: ACD はこの入口に無く、承認されても載るわけではない（#322 に足した）。

**この節が establish しないこと。** 2013 年の個人の発言で、OSI の決定ではない。choosealicense.com が何を基準に載せるかは確かめていない。表は WebFetch の要約で読んだので、逐語の照合はしていない。

## 1.186 弁護士は要るか、で list の弁護士 2 人が反対を向いた —— 承認済みライセンスの小さな変種の FAQ（2013）（2026-11-11）

`rounds/2013-03-license-discuss-slight-variations-lawyer-observed.txt`（4 通・スレッドは全 10 通）。委員長の Luis Villa 氏が、承認済みライセンスの 1〜2 語違いの変種は承認済みか、という FAQ の下書きを提案し、Karl Fogel 氏が答えの文案に弁護士の確認を入れた（*"if you have a competent lawyer review the variation and you conclude that it is minor and could not possibly have any legal signifance"*）。そこから弁護士の要否の応酬になった。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"The idea that you would need a lawyer, competent or otherwise, to be involved in such review, though personally appealing from a guild-aggrandizement standpoint, seems highly dubious, and probably sends the wrong message."* | Richard Fontana 氏 2013-03-07 | B1 の有利な面（狭い）。弁護士である本人が、確認に弁護士が要るという考えは疑わしく、間違った合図を送ると述べた。委員長の Villa 氏は *"Agreed."* と答えた。**逆側**: 話は承認済みライセンスの小さな変種の確認で、新しいライセンスの起草ではない |
| *"we should declare that it is really foolish to entrust your copyrighted works to amateur legal efforts."* | Lawrence Rosen 氏 2013-03-07 | B1 の不利な面。素人の法的な試みに著作物を預けるのは愚かだと宣言すべきだ、と述べ、Jacobsen の件（#262 の Perens 氏と同じ例）を挙げて *"Let's not encourage the same mistakes in future licenses."* と続けた。ACD は法律家の読みを持たない新しいライセンスで、この文が向く先そのものである |
| *"I really don't want submissions of every 1-2 word variation in a license, which this wording would seem to encourage (whether or not filtered through a lawyer)."* | Luis Villa 氏（委員長）2013-03-07 | 審査の負担への関心。弁護士を通したかどうかに関わらず、細かい変種の提出を増やしたくない、という委員長の立場。ACD は変種ではないが、審査の手が限られていることは §1.176 の追記（CeCILL の 1 年の停止）と同じ向きである |

**読み。** 弁護士の要否について、list の弁護士は 1 つの声ではない。Fontana 氏は小さな変種の確認に弁護士を求めることを退け、Rosen 氏は素人の起草そのものを退けた。ACD に当たるのは後者の向きで、前者は承認済みのものの扱いに限った話である。2007 年に提出の手順から法律家の分析の要件が外れたこと（`review-rules.md` §1.141）と並べて読む。

**この節が establish しないこと。** 2013 年の個人の発言で、OSI の規則の文ではない。FAQ の答えがどう公開されたかは確かめていない。

## 1.187 list の沈黙は読んだ印ではなく、理事会は前もって判断を示さない —— 2017 年 1 月の委員会報告（2026-11-12）

`rounds/2017-01-and-02-license-review-committee-report-observed.txt`（4 通・会話は全 19 通）。委員長の Richard Fontana 氏が 2017-01-08 に、2015-10 以後に出されて決まっていないライセンスと NOSA 2.0 の推薦を書いた報告と、その後の議論。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"My guess is that most people subscribing to and reading this list have not attempted to read the license and have no particular opinion about it."* | Richard Fontana 氏（委員長）2017-01-09 | 両面。委員長は、多くの購読者が当該ライセンスを読むことを試みず、意見を持っていないのだろうと推測した。返信数から既読者数や賛否の内訳は分からない。ACD の `license-discuss` への投稿に返信が無いことを、支持と読ませない（`REVIEWERS.md` の Status の書き方）のと同じ向きである。同じ通で *"The 'Recommendations' here are just my own recommendations."* とも書いた |
| *"At the last OSI board meeting, the OSI decided not to hold a vote on NOSA 2.0, and instead requested that I prepare a document providing my comments about the license."* | Richard Fontana 氏 2017-01-23 | 委員長が却下を勧めても、理事会は採決しないことがある。#257（NOSA 2.0 の留め置き）の 2017 年の段の一次の記録である |
| *"I think the current Board is not inclined to give the equivalent of "advisory opinions" on the OSD, for better or worse. It is probably better to get clarity on this issue through actual submission of a license embodying some sort of license asymmetry."* | Richard Fontana 氏 2017-02-08 | 不利な面。理事会は OSD の解釈について前もって判断を示さず、はっきりさせるには実際に提出するのがよい、という委員長の見立て。ACD の `license-discuss` への投稿は審査の前の意見を求めたもので、判断は審査に出してからでないと得られない向きである（`REVISION-PROTOCOL.md` §3.6 の分岐 B）。**逆側**: 2017 年の一人の見立てで、議論の場（discuss）で指摘を受けて直すこと自体を否定してはいない |

**この節が establish しないこと。** 委員長の個人の推薦と見立てで、理事会の決定文ではない。2017 年以後に理事会が助言的な判断を示したことがあるかは、この節では確かめていない。同じ "advisory opinions" の語は、2018〜19 年の審査の手順の議論の rounds（`rounds/2018-to-2019-license-discuss-review-process-cited-observed.txt`）にも在る。

## 1.188 提出者が数十万の利用者を報告し、委員長が不承認を勧告した提出 —— ZENTAO Public License（2016）（2026-11-12）

`rounds/2016-06-license-review-zentao-public-license-observed.txt`（5 通・2016-06 の 2 つの会話 "ZENTAO PUBLIC LICENSE For Approval" と "Approval request for ZENTAO PUBLIC LICENSE" で全 61 通、1 通は 2017-01 の委員会報告の会話から）。中国の会社が 2016-06-05 に、自社の製品の画面に出所の表示を残すことを求めるライセンス（badgeware）を出した。正本は中国語だった。委員長の 2017-01 の報告（`review-readings.md` §1.187 の rounds）の推薦は *"Comments: Submission did not fully follow approval requirements. Substantive discussion focused on the badgeware issue; some suggested that legacy approval might be a more appropriate path."*、*"Recommendation: Reject."* だった。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"This is a private Google Docs link, which is not accessible to us. If you expect us to evaluate the license, please attach it to email as a text file."*、同じ通で *"Do you have approved English versions of your documents? While we can use translation tools, we've found that they aren't adequate for licensing."* | Josh Berkus 氏 2016-06-06 | 提出の形。この提出では共有リンクが非公開だったため、Berkus 氏は読めるテキストの添付を求めた。英語については提出者が認めた版の有無を尋ね、機械翻訳の限界を挙げた。英語を唯一の正本とすることまで要求した通ではない。ACD は英語だけを正本とし（1.4 草案の §15.4）、本文は `.txt` で在る —— 有利な面。同じ通の問い（*"What other licenses did you consider, and why were they found not to be adequate?"*）は B10 の問いと同じである |
| *"But more to the point, OSI has historically not accepted badgeware licenses like this, because they don't allow for the possibility of reuse of parts (especially small parts) of the software in new contexts where "texts, images, and links" are no longer relevant."* | John Cowan 氏 2016-06-06 | Cowan 氏が問題にしたのは、ソフトウェアの小部分を別の文脈で再利用する際にも、元のテキスト・画像・リンクの表示を求める badgeware の条件である。この指摘を著作権表示の保存一般に広げることはできない。ACD は帰属の義務を持たない（§10.1）—— 有利な面。**逆側**: 帰属の無さは gap ではない（B10・`gap-measurements.md` §1.146 の追記） |
| [*"ZPL has been applied in three of our products and approved by hundreds of thousands users of ours."*](rounds/2016-06-license-review-zentao-public-license-observed.txt#L156-L157) | 提出者 2016-06-23 | B2 の逆側の例。数十万の利用者を挙げた提出でも、委員長は 2017-01 に、badgeware の論点と提出の形の不備を記して却下を推薦し、2017-07-09 には、badgeware についての OSI の立場が定まるまで処理を止めていると報告した（[写し](rounds/2017-07-license-review-committee-report-epl2-wait-zentao-hold-observed.txt#L41-L43)）。ここで読んだ写しに、却下の決定の記録は無い。使われていることだけでは承認に至らなかった例である。**反対の向き**: Josh Berkus 氏は 2017-01-09 に、多くの利用者が居るプロジェクトで既に使われていることを挙げ、legacy approval の道があるなら採るべきだと書いた（[写し](rounds/2016-06-license-review-zentao-public-license-observed.txt#L263-L266)）。委員長の Richard Fontana 氏は同じやり取りで、legacy approval の区分に合うかを疑っていた |
| [*"Can we get a Chinese reader to review the Chinese version, since it's the authoritative version?"*](rounds/2016-06-license-review-zentao-public-license-observed.txt#L199-L200) | Josh Berkus 氏 2016-06-24 | 正本が英語でないと、その言語を読める審査者を探すところから始まる。2017-01 の報告への返信で同氏は [*"Also, the license's main langauage is Chinese, and needs to be reviewed in that language, which I think stalled us."*](rounds/2016-06-license-review-zentao-public-license-observed.txt#L252-L253) と書いた（原文ママ・2017-01-09）。停滞の原因については同氏自身が推測として述べている。ACD は英語を正本とするので、中国語の正本を読める審査者の募集というこの案件固有の事情は生じない |

**2026-11-12 の追記 —— 英語以外の正本の扱い（EUPL v1.2・2017）。** `rounds/2017-05-and-07-license-review-eupl-1-2-observed.txt`（2 通）。Simon Phipps 氏は International の分類について *"That categorisation was created for licenses submitted in languages other than English, as it triggers a process that allows the list and board to reasonably review the license."* と書き（2017-05-30）、委員長の Richard Fontana 氏は 2017-07-13 に *"The OSI has approved EUPL v1.2."*、*"As with EUPL 1.1, the approval extends to all the official language versions of the license."* と告げた。英語以外の正本を持つライセンスにも審査の道は在り、EUPL v1.2 では公式言語版に承認が及ぶと委員長が告知した。任意の第三者訳まで含むとは述べていない。ACD は英語だけを正本とするので、この分類の手続きを要しない。

**この節が establish しないこと。** 理事会が却下を決めたこと。ここで引いた理由は、委員長の却下の推薦に付いたものである。2017-01-11 の理事会の議事録は、却下の推薦を載せ、証明付きの翻訳を求める更新を提出者に送るか、OSI が翻訳を独自に確かめるとしたが、却下の決議は記していない（[写し](rounds/2026-12-23-osi-board-minutes-2017-01-11-snapshot.txt#L96-L101)）。2017-07-09 の委員長の報告では、処理は止まったままだった。その後の帰結と、ZENTAO が別の形で出されたかは確かめていない。

## 1.189 プライバシー条件への OSD 6 の異議を提出者が受け入れた例 —— Twente License（2019）（2026-11-12）

`rounds/2019-02-license-review-twente-license-observed.txt`（4 通・スレッドは全 19 通）。MIT に、派生物が利用者の同意なく個人の情報を集めないことなどの条件を足したライセンスが 2019-02-05 に出され、同日から OSD 6 に反するという返信が続き、提出者は却下を受け入れた。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| [*"The OSI board is the entity that issues rejection, but they listen to this group. Sorry, I concur this violates OSD #6."*](rounds/2019-02-license-review-twente-license-observed.txt#L21-L22) | Bruce Perens 氏 2019-02-05 | 利用の目的や分野で条件を課すライセンスは OSD 6 に反する、という読み。ACD は利用に条件を課さない（§10.1） |
| 人権とプライバシーは *"as expressed in the text of a license, are matters of opinion, so a developer/distributor cannot know if they have violated the license or not, pending litigation."* | Josh Berkus 氏 2019-02-05 | 条件が意見の問題だと、利用者は守れているかを知れない、という具体的な理由。ACD の §11.3（虚偽の表示）と §11.4（プライバシー等の権利）は条件ではなく到達の限界として書かれ、*"it is not a condition upon You, and Section 10.1 is unaffected by it"* と明記する（1.4 草案）—— 有利な面 |
| [*"Open source MUST be allowed to do illegal things. It is not up to the copyright owners to perform law enforcement."*](rounds/2019-02-license-review-twente-license-observed.txt#L89-L89) | Carlo Piana 氏 2019-02-06 | 法を守ることをライセンスの条件にするな、という立場。ACD は違法な利用を禁じる条を持たない。**逆側**: §11.3 は虚偽の表示を Dedication の外に置き、§5.2(d) はプライバシー等の不主張から虚偽の言明を除く —— 条件ではないと書いていても、読み手が「法の執行」に近いと読む余地は残る |
| Twente は利用を規制しようとしていて、*"not just the copying and modification of the software."*（原文は *use* を強調） | Lukas Atkinson 氏 2019-02-06 | 著作権の外の「利用」を規制することへの異議。ACD は利用を規制しない。**逆側**: ACD は §5 で Dedicator 自身の行為（技術的手段・契約による条件の付加）を縛る —— 規制の向きが Dedicator で、利用者ではないことを提出の材料で言う必要がある |

**読み。** Twente では、利用者にプライバシー条件を課す点にリスト参加者が異議を唱え、提出者が受け入れた。理事会の採決はこのやり取りからは確認できない。ACD はプライバシーと虚偽の表示を、許諾の範囲の限界として書き、利用者への条件ではないと明記している。この書き分けが、Twente と同じ読みを避ける理由である。

**この節が establish しないこと。** 個人の発言で、理事会の決定文ではない（提出者が却下を受け入れたので、理事会が判断したかは確かめていない）。ACD の書き分けが OSI の審査で同じように読まれるかは、この節は言わない。

## 1.190 提出から 18 日後の Berkus 氏の評価と、本文を添えずに配ることへの懸念 —— Non-Coercive Copyleft Licence（2015）（2026-11-12）

`rounds/2015-07-and-08-license-review-nccl-observed.txt`（4 通・スレッドは全 38 通）。Tim Makarios 氏が 2015-07-20 に、CC0 に近いが派生物を同じ条件で配らせるライセンス（本人の言い方では "CC-0-SA" に近いもの）を個人で出した。ACD は同じ条件で配らせる条を持たないので、コピーレフトの論点は当たらない。当たるのは次の 3 点である。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| NCCL は、ライセンスを添えずに配ることを勧める（原文は *encourages* を強調）、自分が見た中で初めての提出だ —— [*"distributors to distribute the code without the license attached."*](rounds/2015-07-and-08-license-review-nccl-observed.txt#L29-L29)、*"Disributing a copy of the license with the software isn't just about protecting the rights of the original author; it's about protecting the users, but informing them of their rights under the license."*（原文ママ） | Josh Berkus 氏 2015-07-31 | 両面。ACD-1.4 §16.2 は、献呈者が ACD を適用した素材に所定の識別子等が伴えば十分な通知となり、全文の写しがなくても条項が適用されるとする。受領者が第三者の素材に識別子を付けるだけで、その素材に関する権利を得るという意味ではない。受領者に義務を課さないので、NCCL の「知らずに条件に縛られる」害は起きない（有利）。**逆側**: 受領者が自分の権利を知らされない、という Berkus 氏の後半の懸念は、条件の有無に関わらず当たる —— 途中で通知が落とされれば、受け取った人は与えられた許諾を知らない |
| *"Indeed, some courts will NOT enforce a license that has NOT been seen and approved by the licensee."* | Lawrence Rosen 氏 2015-07-31 | 不利な面。#321（同意を求めない形の免責は効かないかもしれない）の 3 例目として #321 に足した。逆側は §1.180 の追記と同じ（OSD 10 は特定の技術やインターフェースへの依存を禁じる。受諾そのものを不要とするのは ACD §2.3 の設計） |
| *"Nobody on this committee has spoken in favor of it. Therefore, I believe "rejected" is the correct status."*（2015-08-07）、同じ日に *"I don't believe that "30 days" is intended as some kind of guaranteed minimum."*、[*"Really, this is up to the Chair, though."*](rounds/2015-07-and-08-license-review-nccl-observed.txt#L170-L170) | Josh Berkus 氏 2015-08-07 | 審査の時間の逆の端。提出から 18 日で、4 人が反対し、2 人が個別の条に疑問を述べ、委員会で誰も賛成していないことを理由に「却下」と述べられた。個人の起草だった。§1.187 の 2017 年の委員長（list の沈黙は読まれていない印）と並べると、「賛成が無い」の扱いは人と年で違う。同氏は同じ日の後の通で、理事会へ上げるかを決めるのは委員長だとし、*"I overstepped myself a bit, although by personal recommendation stands."*（原文ママ）と、少し出過ぎたと認めつつ個人の推薦は維持した |

**読み。** NCCL は CC0 と同じ方向（権利を手放す）とコピーレフトを 1 つにしようとして、両立しないと読まれた。ACD はコピーレフトを持たず、この矛盾は無い。ACD に残るのは、本文を添えない配り方を許すことの両面（義務が無いので害は無いが、権利を知らされない受領者が出る）と、同意を求めない形の費用（#321）と、賛同の声がない段階で委員が早期に否定的評価を示しうることである。18 日は発言までの経過日数で、審査の終了日や期限は確認されていない。

**この節が establish しないこと。** Berkus 氏の「却下」は委員会の一人の判断で、委員長の推薦や理事会の決定文は読んでいない。NCCL がその後どうなったかは確かめていない。

## 1.191 条件の無い許諾は撤回できるか、譲渡の後も続くか —— cphack と GPL（2000）（2026-11-12）

`license-discuss` 2000 年 3 月の "Wired Article on the GPL"（3〜4 月・43 通）から 15 通と、同じ年の 8 月の "Public Domain and liability"（13 通）から 2 通、"Abandonment"（2 通）から 1 通（`rounds/2000-03-license-discuss-gpl-revocation-cphack-observed.txt` と `rounds/2000-08-license-discuss-public-domain-liability-and-abandonment-observed.txt`）。cphack の著作者 2 人は、プログラムを GPL の下で配った後に著作権を Mattel の側へ譲渡し、譲受人が配布を止めようとした。そこから、GPL は撤回できるか、譲渡の後も続くか、条件が対価になるかが論じられた。発言者のほとんどは法律家でないと自分で書いている。法律家の肩書きで書いたのは Rod Dixon 氏（J.D., LL.M.）だけである。読んだ記録の中で、撤回と譲渡と対価の問いを list が扱った最も古い記録で、ACD の §2.2（撤回しない）、§2.8（譲受人も拘束される）、§4.1（撤回できない許諾）と、条件を課さない設計（§10.1）に当たる。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"A. Is revocation by M possible?"* | W. Yip 氏 2000-03-30 | 問い。譲渡の前に GPL で配られた作品の配布を、譲受人が止められるか |
| *"By releasing under the GPL, the original authors surrendered their right to control GPL-compatible copying.  Having surrendered that right, the original authors are not able to transfer it."* | Chip Salzenberg 氏 2000-03-29（*"[IANAL]"*）。翌日には *"the license adheres to the code, not the author."* | 有利な向き。Salzenberg 氏は GPL に適合する複製を止める権利を元の著者は譲渡できないと論じた。向きは ACD と同じ（許諾した分は譲渡で取り戻せない）。ACD-1.4 §2.8 の文言は *"A transferee takes subject to it to that extent"* で、法が認める限度に限られる。この発言から個別の譲受人に対する優先関係までは決まらない |
| *"A nonexclusive license, whether recorded or not, prevails over a conflicting transfer of copyright ownership if the license is evidenced by a written instrument signed by the owner of the rights licensed"* | Ken Arromdee 氏 2000-03-29（Slashdot に引かれた合衆国法典 17 編 205 条 (e) の写しを引いた） | **不利な面で、ドシエに無かった。** 合衆国では、非独占の許諾が後の譲渡に優先するのは、権利者が署名した書面で示されるときである。ACD は署名を求めず、Dedicator が通知を置くだけである。§2.8 は法が許す限り譲受人を拘束すると書くが、署名の無い通知がこの書面に当たるかには答えていない。署名を持たない承認済みのライセンスにも同じ問いが当たるので ACD だけの問題ではないが、§2.8 は譲受人について明示の主張をしている。引用はリストに引かれた写しの写しで、その逐語は条文に当てていない。portfolio-aa が同じ日に LII で条文を確かめ、要件を `QUESTIONS-FOR-COUNSEL.md` 問 1 (j) に言い換えで置いた。`against.md` #152 の追記 |
| *"I think it safe to assume that in absence of a 'written instrument' a license is exhausted by the act of copyright transfer."*、*"a purchaser, particularly a bona fide one, may not know anything about the licenses attached to a copyright which he is purchasing, and thus deserves protection"* | W. Yip 氏 2000-03-30 | 不利な面。Yip 氏は書面がなければ単なる許可である可能性が高いと考え、その前提で譲渡時に許諾が尽きると推論した。署名の欠如から直ちに失効するとの判断例は示していない。善意の譲受人を守る側の理由も書いた。Richard Watts 氏は同じ日に、英国法から見れば条文に優先を否定する語は無い、と答えた |
| *"Licenses are personal, in general, and a license that isn't a contract (a bare permission) can be freely revoked by the licensor"*、*"If the copyright owner revokes the permissions, you are probably out of luck."*、*"You can rely on that permission unless you know or should have known that it has been revoked."* | John Cowan 氏 2000-03-30・31 | 不利な面。2003 年の Rosen 氏の *"Probably a new licensee with notice of the revocation can't obtain a license."*（`gap-measurements.md` §1.146 の追記）と同じ形で、3 年早い。`QUESTIONS-FOR-COUNSEL.md` 問 1 (i) が尋ねる「何も無い」の側である |
| *"That CAN'T be right. If it is right, we need a quick revision to the GPL to fix this problem."* | Justin Wells 氏 2000-03-30 | 有利な向き。Wells 氏は、配布後に著作者が撤回し料金を求められるという解釈に異議を唱え、その解釈が正しければ GPL を改訂すべきだと述べた。改訂条文の文案は示していない。撤回できないことを本文で明らかにする向きの求めは、2000 年に使う側から出ていた。ACD は §2.2 と §4.1 でそれを書く。書くことで撤回が止まるかは、Cowan 氏の文と QFC 問 1 (i) の問いに残る |
| *"there's always the possibility of a court ruling that recipients of GPL software are providing consideration, so it's a contract."*、*"If you distribute a binary, the consideration might be that you distribute the source."* | Ken Arromdee 氏 2000-03-30（IANAL）。Richard Watts 氏も翌日、ソースを配る義務を対価と読んで考えを改めた（*"I changed my mind"*） | **不利な面で、新しい。** GPL では、受領者の側の条件（ソースを配ること）が対価になり、契約として撤回を防ぐ道が論じられた。ACD は You に条件を課さない（§10.1）ので、この道を持たない。`against.md` #324 |
| *"By requiring that source code be shared, it helps us achieve goal #1."*、*"By requiring that we be credited on derivative works, it helps us establish our reputation and achieve goal #2."* | Justin Wells 氏 2000-03-31 | 同じ向きの不利な面。対価の候補として挙げられたのは、ソースを共有させる要件と、派生物に名前を載せさせる要件の 2 つで、どちらも受領者に課す条件である。ACD は条件を課さず、帰属も求めない。同じ日に Chip Salzenberg 氏は、自由なソフトウェアが増えることは著作者の価値観では対価になる、と書いた。W. Yip 氏（英国の法学生と自分で書いた）は、英国法では対価は主観で決まらないと答えた |
| *"Shaky."* | Cowan 氏 2000-03-31（Watts 氏の議論に） | 逆側。条件を対価と読むこと自体も確かではなく、GPL の側の道も開いたままだった。2004 年に Rosen 氏は約束的禁反言は bare licence に関わらないと書いた（`review-responses-clauses.md` §2） |
| *"even if you place a disclaimer on the software, someone could legally distribute your software without the disclaimer"* と *"They specifically state "redistribution must include this license", with the disclaimer in the license."* | Blake Cretney 氏と Brian Behlendorf 氏 2000-08-07（"Public Domain and liability"） | `against.md` #41（免責の文が作品について行かない）の、読んだ中で最も古い記録。許諾文の同梱を条件にするライセンスでは、それに従う再配布で免責文も届く。ACD-1.4 §10.2 は通知の複製やファイルの保持を受領者に求めないため、再配布時に免責文が落ちうる。任意に全文を添えることはでき、条文上の義務がないことと実際に届かないことは別である |
| *"Generalized attempts to *push* works into the public domain by unrecorded dedications do not serve the public interest well."*、*"once a work *enters* the public domain, it stays there."* | Rod Dixon 氏（J.D., LL.M.）2000-08-10（"Abandonment"） | 両方の面。登録の無い宣言で公有化しようとすることは、公有かどうかを判断する手間を利用者に負わせる、と法律家の肩書きで述べた。ACD の §3 はその宣言で、§4.4 は §3 が効くかどうかに依らずに許諾を立てる（B5）。後半の文は、効いた公有化は撤回できないという、§3 に有利な向きの文である |

**読み。** 2000 年の議論は、撤回できるかを 2 つの道で答えようとした —— 撤回できないと本文に書くこと（Wells 氏）と、条件を対価にして契約にすること（Arromdee 氏・Watts 氏）。ACD は前者を取り、後者を設計として持たない。条件を課さないことは ACD の中心で、変えない（変えれば ACD でなくなる）。だからここに書くのは、その設計の費用である。同じ費用は、条件を課さない承認済みの 0BSD・MIT-0・Unlicense も負っている。205 条 (e) の問いは、署名を持たない承認済みのライセンスすべてに当たるが、§2.8 が譲受人について明示の主張をしている分、ACD には答える必要がある。

**この節が establish しないこと。** 2000 年の個人の発言で、ほとんどが法律家でない人の見通しである。cphack の件が裁判所でどう扱われたかは、このスレッドには無い。同じスレッドの David Johnson 氏と Mark Wielaard 氏は、GPL の表示は 1 ファイルの 1 行だけで、本文の主な文書は *"you can do whatever you want with it"* と書いていたと述べた。205 条 (e) の list の写しの逐語は条文に当てていない（要件は portfolio-aa が LII で確かめた）。スレッドの残りの 28 通（4 月の書庫の 7 通のうち 2 通は保険を例にした対価の話、5 通は合衆国法典 17 編 117 条と RAM への複製の話。3 月の残りは、件の事実、GPL を受け入れるとは何か、UCITA、電子署名で許諾を運ぶ案、英国法の対価の説明）と "Public Domain and liability" の残りの 11 通（政府の著作物、州の著作権、FOIA）は、ACD に当たる新しい材料を持たない。

**2026-11-12 の追記 —— 5 年後に同じ問いへ同じ答えが出た。** "When can licenses be revoked?"（`license-discuss` 2005-09・10 通・`rounds/2005-09-license-discuss-when-can-licenses-be-revoked-observed.txt` に 5 通）。Ben Tilly 氏は、相続人が撤回できない理由を尋ねられて答えられず、*"many popular licenses (eg GPL, BSD) are not contracts."* と書いた。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"I thought only licenses given without consideration were revocable at will - most licenses open-source include obligations upon the licensee and are thus not without consideration, and so cannot be revoked at will"* | Alex Bligh 氏 2005-09-07 | Bligh 氏は、2000 年の Arromdee 氏と同じ道で、受領者の義務を対価とみれば任意撤回を妨げうるという理解を示した。判決の結論ではない。ACD は Work の利用に受領者の義務を付けないため、その義務を対価とする説明は使いにくい。1.4 の §2.2 の撤回不能と §2.5 の献呈者の約束（対価が無いことを主張しない）は別に評価する（1.5 では撤回不能は 2.4 の *"irrevocable"*、約束は 5.3 —— 番号が違う・`against.md` #324） |
| *"there would have to be an obligation upon the licensee. Any obligation on the licensee is thus likely to count, including the acceptance of liability limitation."* | Bligh 氏 2005-09-09 | 不利な面で、#324 の範囲を確かめる文。対価の候補に免責を受け入れることまで挙げた。ACD は §13 と §14 で免責を置くが、受け入れを求めない（§2.3・#321）ので、この候補も弱い |
| *"He may have much more difficulty finding others who agree that open source licenses can simply be terminated by notifying licensees."*、*"I'm not aware of any copyright holders who then took the extra, drastic step of informing licensees that their open source license had been revoked."* | Andy Wilson 氏 2005-09-07（Intel・法律家でないと書いた） | 有利な向き。撤回を通知した例を知らない、という実務の観察。2000 年の cphack も、配布を止めようとした例であって、許諾の撤回が裁判所で認められた記録はこのスレッドにも無い |
| *"an open source copyright license, once given, might be revokable.  However when it may be revoked is fairly unclear, and is likely to vary by jurisdiction."* | Tilly 氏 2005-09-09 | まとめ。Bligh 氏は *"You are correct that it is unclear"* と答えた。法域で変わる、という点は QFC 問 1 (i) と同じ場所に在る |

**この追記が establish しないこと。** opensourcelaw.biz の宛先から書いた Brendan Scott 氏の 2 通は、アーカイブに添付として除かれた形でしか無く、読めていない。Bligh 氏が挙げた英国の判例（Hurst v. Picture Theatres）は当たっていない。

**2026-11-12 の追記 —— 2011 年、撤回できないと書くことが GPL 3.0 の答えだったと述べられた。** "GPL revokability"（`license-discuss` 2011-05・5 通・`rounds/2011-05-license-discuss-gpl-revokability-observed.txt` に 3 通）。Ron Teitelbaum 氏は、Groklaw の 2006 年の記事を *"as an explanation as to why irrevocable was added to v3."* と挙げ、GPL で出したものを後で撤回できるかを尋ねた。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"GPL v. 3.0 provides that it is irrevocable during the term of the copyright so long as the licensee is in compliance with the license."* | nvalaw.com の宛先から、弁護士と名乗って（*"IAALBNYL"*）書いた人 2011-05-10（名前はアーカイブに無い） | 有利な向き。撤回できないことを本文に書くことは、GPL の次の版が採った答えだった。ACD は §2.2 と §4.1 で同じことを書き、条件が無いので「守る限り」の限定も無い |
| *"The answer re GPL v 2.0 and 1.0, as unsatisfying as it may seem, is it depends upon the specific facts and the applicable jurisdiction's law."*、*"The GPL is a non-exclusive license subject to interpretation and enforcement under contract law and the related equitable concepts just like any other software license"* | 同じ人 | 両方の面。撤回について黙っている版の答えは事実と法域による。ACD は黙っていないが、書いたことが効くかも法域による（QFC 問 1 (i)）。契約法と衡平法の両方で読む、という立場では、ACD は契約法の側の道（受領者の義務を対価にすること）を持たず（#324）、衡平法の側（§2.5 の禁反言）に頼る |
| *"Until someone really try it in court, the debate will not be settled."* | Cinly Ooi 氏 2011-05-10（IANAL と書いた） | Ooi 氏は決着には裁判で争われる必要があると考えた。この投稿は判例調査の報告ではなく、2000〜2011 年に関連する裁判が一件もなかったことまでは示さない |

**この追記が establish しないこと。** 弁護士と名乗った人の名前と資格は確かめていない。Groklaw の記事は開いていない。GPL 3.0 の本文の該当の文は、リポジトリに写しが無いので、ここでは本文に当てずこの人の要約として置いた。〔2026-12-19 訂正（採掘）: GPLv3 の本文を含む通が、2026-12-05 に rounds/ に置かれた（PR 7571）。`rounds/2007-06-license-discuss-gplv3-dibona-submission-patent-downstream-recipients-observed.txt` は、FSF の配信（件名 *"[Info-gplv3] Final text of GPLv3 and LGPLv3"*・2007-06-29）を Chris DiBona 氏が OSI へ転送した通である。その中の本文の §2 は [*"All rights granted under this License are granted for the term of copyright on the Program, and are irrevocable provided the stated conditions are met."*](rounds/2007-06-license-discuss-gplv3-dibona-submission-patent-downstream-recipients-observed.txt#L187-L189) と書く。これは FSF が最終の本文（*"Final text"*）として配信したものの、2007-06 の通の中の転送で、gnu.org や SPDX の本文と照らしていない（最終版の §2 と語が同じかは、この写しの外）。この人の要約（*"irrevocable during the term of the copyright so long as the licensee is in compliance with the license"*）は §2 の文と向きが合う。ただし §2 は「条件が守られる限り」と書き、要約の「遵守している限り」と同じ語ではない。撤回できないという §2 の文が法の上で効くかは、この写しからは分からない（上の表の 2 つ目の発言のとおり、事実と法域による）〕

**2026-11-12 の追記 —— 同じ週に「ライセンスは契約か」も答えが分かれていた。** "Licenses versus contracts"（`license-discuss` 2000-03・5 通・`rounds/2000-03-license-discuss-licenses-versus-contracts-observed.txt` に 3 通）。cphack の議論の前日に、David Johnson 氏がライセンスと契約の違いを尋ねた。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"Simply stated, a license is a contract."*、*"A transfer and a license are both contracts, but they are very different."* | Rod Dixon 氏（J.D., LL.M.）2000-03-29 | ライセンスを契約とみる側。契約なら成り立つのに対価が要り、ACD は受領者の義務を対価として挙げられない（#324） |
| *"Thus a copyright license such as "You have the right to make up to five verbatim copies of this message and send them to your friends" is a bare license which happens to be in writing.  It is not the subject matter of any contract."* | John Cowan 氏 2000-03-29 | 許可とみる側。W. Yip 氏も同じ日に、許可と契約は *"two distinct legal concepts, which regrettably are known to overlap"* と書いた。許可なら対価は要らないが、翌日の Cowan 氏の文のとおり撤回されうる（上の表）。この会話で挙がった条件を対価と読む筋は、条件を課さない ACD にそのままは移らない。ただし、別の行為や対価による契約成立まで §2.3 が否定するわけではない（§1.261 の 2026-12-01 訂正）。§2.5 の信頼と §4.1 の語の効き方も、事実と法域に当てる問いとして残る（QFC 問 1 (i)） |

**この追記が establish しないこと。** 法律家の肩書きで書いたのは Dixon 氏だけで、Cowan 氏と Yip 氏の文は説明であって法の判断ではない。

## 1.192 2008〜2010 年の委員会報告 —— 条件を放棄しても承認は外れない、簡単な方がよいとは限らない、何でもしてよい式は望む効果を持たない（2026-11-12）

委員長の Russ Nelson 氏の委員会報告 3 本（`license-review` 2008-11-11・2010-06-01・2010-12-01）と、2012-03 の `license-discuss` の "license committee"（`rounds/2008-to-2012-license-lists-committee-reports-observed.txt`・10 通）。2004 年の報告（`board-decisions.md` 8.11 節）と同じ形で、ライセンスごとに勧告と理由を書く。portfolio-9b の「決める側・未読」の一覧（PR 2937）から読んだ。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"I think that this committee should ask the board to agree that if a licensor using an open source license waives any conditions imposed by the license, their license is automatically approved."*、*"Not being a lawyer, I don't know if that idea achieves the effect desired: giving a user more freedom doesn't remove OSI approval."* | Russ Nelson 氏（委員長）2008-11-17 | **有利な向き。** 承認済みのライセンスの条件を全部放棄しても承認は外れない、という委員長の案。条件を課さない ACD（§10.1）は、その帰結の形をしている。**逆側**: 案であって、理事会が採った記録はこのスレッドに無く、委員長自身が法律家でないと書いた。同じ通で、新しいライセンスは Jacobsen の判決に語を合わせよという Rosen 氏の助言を *"wise"* とした（条件を持つことで執行できる、という #307 の側の話） |
| *"Bruce, Matthew, and I have been trying to convince them that an open source license is not the right tool to do this."* → *"Recommend: rejection"*（UOML License 1.2）。2008-11-13 に委員長は *"The board did indeed approve the MirOS License."* と書き、UOML の却下も伝えた | 委員長 2008-11-11・13 | UOML は、規格に適合する実装にだけ使わせる制限で却下された（`AS-OF.md` の UOML の記録と同じ）。ACD はこの種の制限を持たない。MirOS は 2004 年の勧告（8.11 節）から 4 年後に承認された |
| *"Commentators are uniformly dubious of the value of this license.  Simpler isn't necessarily better when it comes to legal documents."*（KLLSD License・提出者は Apache を *"too wordy"* とした） | 委員長 2010-06-01 | B3 の両面。短くすること自体は価値と数えられない —— 2004 年の WSOSL への *"shortness is not an improvement"* と同じ線である。ACD の長さ（B3）は短さで補えないが、長さそのものも理由にされていない |
| *"Bruce suggests that a lawyer be involved."*（BSD+1 License）と、提出者の *"I can't afford a lawyer to help me, and I apologize for submitting it without having a lawyer check it first."*（名の無いライセンス） | 委員長 2010-06-01 と Joel Rees 氏 2010-06-02 | B1 の不利な面。法律家を入れるよう勧められた提出と、法律家を雇えないと詫びた単独の提出者が同じ報告に並ぶ。後者は名を付けるまで審査の表から外れた（2010-12 に本人が了承）。ACD も法律家の読みを持たない |
| *"Cowan says it won't work. So doe Perens. DiBona is even more dismissive.  Not likely to have the desired effect."* → *"send back for further revision"*（Do Whatever You Want To With It Public License） | 委員長 2010-12-01 | **不利な面。** 何でもしてよい式の短いライセンスが、望む効果を持たないとして差し戻された。2009 年の WTFPL の却下（`board-decisions.md` 8.1 節）と同じ類型である。ACD はこの類型の目的（何でも許す）を共有するので、審査者がこの類型と並べて読む恐れがある。**逆側**: ACD は条ごとに効果を書いた長い文書で、差し戻しの理由（効かない）に対しては §3・§4・§5 の 3 つの足場で答えている |
| *"The requirement to submit changes directly to the licensor is a technology-specific term"*（netX・OSD 10 に反するとされた）、*"Indemnity is too broad"*（CodeIgniter） | 委員長 2010-12-01 | ACD は変更の提出も補償も求めない |
| *"And the point is that OSI can't even bring itself to dis-approve the "crayon" licenses."* と、*"OSI, unlike FSF, has always been seen as a neutral fact-finder."* | Bruce Perens 氏と John Cowan 氏 2012-03-09 | 2004 年の増殖の委員会の後の評価。McCoy Smith 氏は、2006 年の報告が自発的な非推奨をあまり生まず、2006 年以後に足された数は少なく見える、と書き、Mike Milinkovich 氏は、その報告の具体的な結果として Common Public License が Eclipse Public License に替えられて非推奨になったことを挙げた。素人の起草への list の言葉（*crayon*）は `against.md` #158 に在る |

**読み。** 2008〜2010 年の報告は、2004 年と同じ線を保っている —— 門は OSD への適合で、短さや新しさの主張だけでは足りず、効かない条項は差し戻される。ACD に有利なのは、条件を放棄しても承認は外れないという委員長の案と、使用を制限する条件を持たないこと。不利なのは、法律家を入れるよう勧める文と、何でもしてよい式の類型の差し戻しである。

**この節が establish しないこと。** 報告はどれも委員長の勧告で、2010 年の 2 本の理事会の議決はこのスレッドに無い。2008-11 の委員長の案が採られた記録は読んでいない。2012 年の発言は個人の評価である。

## 1.193 弁護士に曖昧さを指摘され、提出者が認め、本文を変えずに承認された —— Microsoft Community License と Reciprocal License（2005・2007）（2026-11-12）

`license-discuss` の 3 つのスレッド: 2005-12 の "For Approval: Microsoft Community License"（10 通・John Cowan 氏が出した。Microsoft 自身の提出ではない）、2007-08 の同名のスレッド（16 通・Microsoft の Jon Rosenberg 氏が出した）、2007-10 の "For Approval: Microsoft Reciprocal License"（9 通）。13 通を `rounds/2005-12-to-2007-10-license-discuss-ms-cl-and-ms-rl-observed.txt` に置いた。portfolio-9b の「決める側・未読」の一覧から読んだ。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"When software under multiple licenses is combined into one .zip or .tar file, must that entire file be under the MS-CL? File-based software licenses are subject to confusion on that point. Not that this would affect its compliance with OSD at all, it just possibly turns a reasonable reciprocity requirement into a very dangerous one."* | Lawrence Rosen 氏 2007-08-10 | 通知や条件がどの素材に及ぶかという問いは、ACD では §16.2 の *"the material it accompanies"* に当たる（`ACD-1.4-SECOND-CLARITY-TRIAL.md` T23・T26・T28）。Rosen 氏はそれを OSD の問いではなく、配る人にとっての危険の問いとして出した |
| *"I think MSCL is clearly OSD-compliant, but the file-based rule is over-simplistic, and can result in ambiguities like this."* | Matthew Flaschen 氏 2007-08-10 | 同じ切り分け。適合と、語の質とを分けて述べている |
| *"We are looking into various ways that the ambiguity can be addressed, but please know that the intent of the language was not to cause one software program that is licensed under a particular license, to be subject to the terms of the MCL, merely because the two are both contained in the same .zip, or similar type of file."* | Jon Rosenberg 氏（提出者）2007-08-10 | 提出者は曖昧さを認め、意図を list に書いた |
| *"This license contains the same terms as the previously submitted Microsoft Community License, but has been renamed for greater clarity"* | Rosenberg 氏 2007-10-02 | **有利な向き。** 出し直した本文は、3(A)（*"For any file you distribute that contains code from the software …"*）を含め、8 月の本文と 1 語も変わっていない（2 つの提出文の *"This license governs use"* から末尾の免責までの 467 語を語ごとに比べた。題名は比べていない）。Flaschen 氏は *"I still support approval of this license."* と書き、OSI の一覧の API（`opensource.org_api_licenses.json`・2026-10-27 取得）は MS-RL の提出日を 20071003、承認日を 20071010 とする |
| *"I was under the impression that the Ms-RL abbreviation refers to the Microsoft Reference License"* | Mike Strobel 氏 2007-10-10 | Strobel 氏は Ms-RL を Microsoft Reference License の略だと思っていたと書いた。略称が読者を迷わせた例であり、二つの正式な識別子が登録上衝突したことを示すものではない。後に Microsoft Reciprocal License は承認された。ACD の名と識別子の問いは B6 |
| *"Let's give Microsoft a chance to submit these licenses on its own.  I think that the general principle should be that authors have preference over third parties when it comes to submitting licenses."*、*"Perhaps they have revisions to make?  If so, then approving draft licenses would be a serious wrongo."* | Russell Nelson 氏 2005-12-11 | 2 つの面。Nelson 氏は Microsoft 自身に提出する機会を与え、著者を第三者に優先すべきだと提案した。この発言は第三者に提出資格がないという規則を示さない。ACD は起草者自身による提出を予定している。改訂が控えている版を承認するのは誤りだという線は、1.0 を `license-discuss` に出したまま 1.4 を作っている ACD に当たる。出す版を申請の日に確定する最新版とした計画（`OSI-APPROVAL-PLAN.md` §4）はこの線と同じ向きである |
| *"In order for the terms to be listed on the OSI website the copyright holder must necessarily be involved"*、*"anyone using the license must themselves have the right to copy the license."*、*"The copyright holder ought to be proposing the license for approval and stating an intention to use."* | Brendan Scott 氏 2005-12-11 | ACD は本文を写して配ることを誰にでも許す（§16.4）ので、2 つ目の問いには本文が答える。3 つ目の「使う意図」は B2 の側で、ACD の利用はこのリポジトリ 1 件である |

**読み。** 1 つのライセンスについて、list の弁護士が曖昧さを指摘し、別の参加者が同じ点を「OSD に適合するが単純すぎる」と述べ、提出者が曖昧さを認めた。それでも本文は変わらず、2 か月後に承認された。2017 年の Rick Moen 氏が挙げた書かれていない理由の 1 つ（*"unjustifiably opaque or ambiguous in its wording"*・`against.md` #248）は、少なくともこの時点では、OSD に関わらない曖昧さに対して承認を止める形では働いていない。

**逆側。** 提出者は Microsoft で、曖昧さは 1 つの条の 1 つの場面に限られ、提出者は意図を list に書いた。ACD の起草者は単独で、法律家の読みを持たず（B1）、§16.2 はすでにこの場面を語で扱っている。2007 年の扱いは、曖昧さが残っても通ったことを示すが、ACD の語の質が問われないことは示さない。

**この節が establish しないこと。** 理事会がこの曖昧さを議論したかは、このスレッドには無い。提出者が曖昧さを認めたうえで本文を 1 語も変えなかったことについて、審査者が変えないことを許したのか、問題にしなかったのかは記録から決まらない（portfolio-aa の指摘）。2011 年に Russ Nelson 氏は、承認済みの語でも今は承認できないことがあると書いた（`against.md` #239 の追記）ので、この記録を今の審査の予測には使わない。API の `approved` 欄は MS-RL と MS-PL のどちらも false を返すが、承認日の欄は埋まっている。この食い違いの理由は確かめていない。2005-12 のスレッドは、Cowan 氏が Nelson 氏に *"I defer to your vast expertise."* と返して終わる。これを取り下げと読むかは、この 1 文からは決まらない。

## 1.194 OSD 2 はライセンスでなく配られる物について述べる —— 2007 年の問いと答え（2026-11-12）

"inconsistency in OSD- software (#2) v. licenses/rights (every other plank)"（`license-discuss` 2007-07〜08・6 通・`rounds/2007-07-license-discuss-osd-2-inconsistency-observed.txt` に 2 通）。portfolio-9b の「決める側の文書の形」の一覧から読んだ。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"section 2 of the OSD is inconsistent with the rest of the document, since it speaks of qualities of specific software, rather than rights or qualities of a generic license."* | Luis Villa 氏 2007-07-31 | ライセンスの審査で OSD 2 をどう当てるかの問い |
| *"OSD #2 is more direct:  "Must be available in source form".  This is not inconsistency, though it is lack of parallelism."*、*"This prevents the claim that some opaque block of binary bits is Open Source because you have attached the BSD or similar permissive license to it."* | John Cowan 氏 2007-08-01 | **2 つの面。** 有利な面: ライセンスとしての ACD は OSD 2 を妨げない（`submission-osd.md` の OSD 2 の行。§4.2 は source の形での配布を許す）。不利な面: ACD を学習済みモデルの重みに付けて配っても、重みが「不透明なバイナリ」と読まれれば、ライセンスを付けただけでは open source にならない。これは ACD の本文の欠陥ではなく、配られる物の側の問いである（B15） |

**読み。** OSD 2 は、ライセンスが source の配布を妨げないかと、配られる物が source の形で手に入るかの 2 つを含む。ACD の審査で問われるのは前者で、ACD は満たす。後者は ACD を何に付けるかで決まり、重みの preferred form が何かは OSI の Open Source AI Definition の側の論点である。

**逆側。** 審査者が ACD の §6（学習と出力）を読んで、ライセンスが重みの配布を前提にしていると見れば、後者の問いをライセンスの審査に持ち込みうる。その場合の答えは、ACD は source の提供を求めも妨げもしない（§10.2 は *"make source available"* を求めないと書く）、というところまでで、重みが open source かは答えない。

**この節が establish しないこと。** 2007 年の 2 人の文で、OSI の判断ではない。Villa 氏の改訂案が採られたかは、このスレッドには無い。

## 1.195 理事会の側の 2018 年の 2 つの文 —— 変更を求めるのは OSD に反するときと、OSD に適うか曖昧なとき。新しいライセンスは独自の価値を問われる（2026-11-12）

"moving to an issue tracker"（`license-review` 2018-06・32 通・`rounds/2018-06-license-review-board-change-requests-and-unique-value-observed.txt` に 5 通）。portfolio-9b の「途中に決める側」の一覧（DECISION_EVENT で絞った 12 本）から読んだ。Allison Randal 氏は `opensource.org` の宛先から書いている。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"There are two general situations where the board requests or suggests changes to a license: - The text submitted does not comply with the OSD, so we can't approve it - The text submitted is ambiguous, and while it might comply with the OSD, it also might not, and so we can't approve it"* | Allison Randal 氏 2018-06-19 | **基準の文。** 曖昧さが承認を止めるのは、OSD に適うかどうかが曖昧なときである。2007 年の MS-RL（§1.193）で、OSD に関わらない曖昧さが承認を止めなかったことと食い違わない。ACD の語の質の問い（B13）のうち、この説明に直接対応するのは、§5.2 の禁止、§11 の除外、§16.4 の名前の制限が OSD に適うかを文言から判別できるかという問いである。変更要請の典型例を二つ挙げた発言から、他の論点が承認に影響しないとはいえない |
| *"the ultimate responsibility of the board is to determine whether a license satisfies the OSD. So, we aren't just considering the opinions expressed on the list, we're also evaluating those opinions against a defined standard."* | Randal 氏 2018-06-19 | 有利な向き。list の意見は OSD という基準に当てて評価される。2025 年の理事会の文（`board-decisions.md` §2）と同じ線である |
| *"I'm a firm supporter of the license proliferation position that the OSI adopted over a decade ago, and we do continue to consider whether a new license is offering unique value."*、*"the law that open source licenses are built on keeps changing, so over time open source licenses will need to evolve to cope with a legal environment that the current licenses couldn't anticipate."* | Randal 氏 2018-06-19 | **両方の面。** 不利な面: 新しいライセンスは独自の価値を問われる（B10）。有利な面: 既存のライセンスが想定できなかった法の変化に応じることは、独自の価値の理由として理事の口から挙がっている。ACD が独自の価値として挙げるのは、機械学習と TDM の許諾、モデルと出力への特許許諾である（`comparison.md`） |
| *"There are actually only three useful licenses, a gift-style, a sharing-with-rules-style, and something in between."*、*"All else is embellishment."*、*"The license reviewers aren't waiting to be surprised by some worthy innovation in Open Source licensing. No such thing is coming"* | Bruce Perens 氏 2018-06-19 | **不利な面。** ACD は贈与の型に入り、その型には承認済みのもの（0BSD、MIT-0、Unlicense など）が在る。ACD の追加は飾りだと読まれうる。同じ日に Perens 氏は *"OK, so not just whether it passes the OSD but whether it provides any unique value, too."* と、Randal 氏の文を受けて書いた |

**読み。** 2018 年の理事会の側の文は 2 つの基準を述べる。1 つは OSD への適合で、曖昧さもこの基準に当てて扱われる。もう 1 つは独自の価値（増殖の方針）である。ACD の承認に向けた主張は、前者では語の明確さ、後者では既存のライセンスが想定できなかった法の変化（機械学習と TDM）への対応に置くことになる。Perens 氏の文は後者を正面から否定する立場で、ACD はその立場の審査者を説得する材料を持たない（贈与の型の飾りと読まれるか、新しい問いへの答えと読まれるかは、読み手が機械学習の許諾を新しい問いと見るかで決まる）。

**逆側。** Randal 氏の「法の変化に応じる」は、既存のライセンスの新しい版を想定した文で、新しい起草者の新しいライセンスを想定したものとは読めない。Perens 氏の「三つしかない」は 2018 年の個人の見解で、その後も新しいライセンスは承認されている（Blue Oak・2024、`reviewer-positions.md` の Blue Oak の節）。

**この節が establish しないこと。** Randal 氏の文はその時点の理事の説明で、規則の文書ではない。このスレッドは決める側の通（Randal 氏、Luis Villa 氏、Perens 氏、Chris Lamb 氏など）に絞って読んだ。他の通は読んでいない。

## 1.196 単独の非法律家の提出に、同じ審査者が 2026 年 6 月に書いたこと —— The Mutualist License（2026）（2026-11-12）

"The Mutualist License (MutuaL) v1.2"（`license-review` 2026-06・5 通・`rounds/2026-06-license-review-mutual-drafting-and-canons-observed.txt` に 3 通）。ACD を `license-discuss` に出す 2 か月前の、`license-review` への新しいライセンスの提出である。提出者の Kat Suricata 氏は、法律家でない読み手のための平易な言葉を目的に掲げ、見出しを「Generosity」「Clarity」「Foresight」のように付けた。portfolio-9b の「途中に決める側」の一覧から読んだ。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"A principle of contract law is that, when interpreting legal instruments, every word is necessary and meaningful and not "mere surplusage.""* | Pamela Chestek 氏 2026-06-08 | **不利な面。** ACD は確認のための重ね書き（§10.2 の列挙、§4.3 の「条件にしないもの」の列挙など）を持つ。列挙外を排除する読みを検討する際には、1.4 の §4.3 がまず *"subject to no condition of any kind"* とし、1.4 の §4.3 と §10.2 がともに *"In particular"* で例を導く点も読む必要がある。各語に意味を認めるという指摘だけで、列挙が限定的だとは決まらない |
| *"Not numbering paragraphs is a nightmare."*、*"What does "break copyright" mean?"* | Chestek 氏 2026-06-08 | ACD-1.4 §4.2 は reproduce、adapt、distribute などの動詞を挙げる。一方、段落番号の指摘は一部で当たる。§5.2 には (a)〜(d) の後に番号のない段落があり、個々の段落を指定するには条番号だけでなく冒頭の語などが要る（1.4 の §5.2 の話。適用している 1.5 の 5.2 は 1 段落で、番号の無い段落は無い） |
| *"Canons of contract interpretation do not save the day. They aren't invoked unless the language is unclear, so even having to invoke them means there is a chance that the legal conclusion about the meaning will not be what you intended."*、*"Using substitutes for well-known and well-understood terms of art is an invitation to misinterpretation."* | Chestek 氏 2026-06-09 | **不利な面。** ACD の §15.1（受領者に多く与える読みが勝つ）と §15.6 は解釈の規則を本文に持つ。この文の下では、規則を書くことは語の明確さの代わりにならない。`review-responses-boilerplate.md` Q22 の答え（意図の表明であって裁判所への指示ではない）は、この形の異議に直接は当たらない（2026-12-26 に Q22 を書き直し、規則が語の明確さの代わりにならないことを先に認める形にした） |
| *"you need domain expertise in this specific area reviewing your stuff or the real world will immediately pop your clever new idea"* | Rob Landley 氏 2026-06-08 | 必要だと述べたのは当該分野の専門知識によるレビューで、引用は資格や職種を指定していない。ACD の B1 は法律家によるレビューの有無を問うため関連するが、この発言だけを弁護士資格が必須という根拠にはできない |
| *"It's not the writing style that is the problem, it is the inexactness with which it is done that is the problem."*、*"In my opinion this license is too poorly drafted to assure that will happen."* | Chestek 氏 2026-06-09 | Chestek 氏は Blue Oak を例に挙げ、Mutualist について問題としたのは平易な文体ではなく表現の不正確さだと説明した。ACD の文体を評価するときにも比較できるが、これは当該草案への個人の所見である |

**読み。** これは ACD と同じ形の提出（単独、法律家でない、新しいライセンス）への、ACD の投稿の直前の審査の記録で、書いたのは Pamela Chestek 氏である（同氏の過去の文は `against.md` に多く在る）。基準は文体ではなく語の正確さで、解釈の規則はそれを補わない、と明言された。ACD の §15 は規則を持つので、この基準に当てて読まれる。

**逆側。** ACD の列挙は、*"includes, without limitation"*（§4.2）や *"In particular"*（§4.3・§10.2）で例示であることを本文で示し、§15.5 が列挙を例示と定めるので、列挙に無いものは外れるという読みは弱い（ただし §15.5 も本文の中の規則なので、下の解釈の規則の逆側を同じく持つ）。ACD は MutuaL が指摘された点の多く（番号の無い段落、見出しの言い換え、*break copyright* のような法の語の置き換え）を持たない。定義語（Covered Rights、Computational Use など）は term of art の置き換えではなく、本文で定義を与えている。Chestek 氏の結論は MutuaL の本文についてのもので、ACD について述べたものではない。

**portfolio-aa の答えの形（2026-11-12）。** 本文は語で分岐を閉じる作業を、記録つきで続けている（`ACD-1.4-SECOND-CLARITY-TRIAL.md` の試作。同じ日の T56・T60 は代名詞の分岐を語で閉じた）。§15.1・§15.5・§15.6 は、語で閉じきれない場面の最後の受け皿で、語の代わりではない。この答えの逆側は Chestek 氏の文そのもの（受け皿が要る時点で、意図と違う結論の危険がある）と、ACD が長く、新しい定義語を持つことである。

**この節が establish しないこと。** MutuaL の審査の帰結は、このスレッドの 5 通には無い（2026-06-09 の通で終わる）。Chestek 氏の文は個人の見解で、委員会の判断ではない。§15.1 と §15.6 を外すかどうかの判断は、portfolio-aa の試作の手順に委ねた。

## 1.197 2019〜2020 年の 2 つの会話 —— 意図は明確に、ただし曖昧で広すぎる語でなく。list の通は moderation で落とされることがある（2026-11-12）

"Intimacy in open source (SSPL and AGPL)"（`license-discuss` 2019-01・34 通）と "Ethical open source licensing - Dual Licensing for Justice"（`license-discuss` 2020-02〜03・28 通）。どちらも決める側の通に絞って読んだ。4 通を `rounds/2019-01-to-2020-03-license-discuss-intent-precision-and-moderation-observed.txt` に置いた。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"The INTENT of the license must be clear, but not with words or phrases that are vague and too broad. They should say precisely what they mean"* | Lawrence Rosen 氏 2019-01-22 | Rosen 氏が問題にしたのは、意図を表す語が曖昧で広すぎる場合である。ACD-1.4 の §6（学習と出力）と §8.4 に当てるなら、対象が広いこと自体と、その境界を文言から特定できるかを分けて検討する。境界を文言から特定できなければ、この基準で不利に読まれうる（不利） |
| *"the ethical license proposals are fundamentally irreconcilable with the non-discrimination values in the OSD."* | Pamela Chestek 氏 2020-02-26 | 有利な向き。ACD は使い道や使う人を制限しない（§4.3）。倫理的な制限を持つ AI のライセンス（RAIL など）と ACD が分かれる点である（`comparison.md`） |
| *"Once we say that a license is OSD-compliant, anybody can distribute software under that license and say that it's open source."* | Russell Nelson 氏 2020-03-08 | 承認の効き目の文。Nelson 氏の例の対象は software である。仮に ACD が承認されても、その文書が適用されたことと、配布された重みやモデル自体を open source と呼べることは別に確かめる必要がある。`review-readings.md` §1.194 の OSD 2 の問い（重みが source の形か）が、承認の後の論点として残る |
| *"I would like to point out that the OSI rejected the email ESR sent that Gil quoted (which I have removed) and it did not get published to the list. It would be helpful if everyone could make sure when replying they aren't inadvertently subverting the moderation process."* | Pamela Chestek 氏（License Review Committee の委員長と署名）2020-02-26 | B14 の背景。list の個々の通が moderation で落とされることは 2020 年にも在り、それは OSI の創設に関わった人の通にも及んだ。我々の投稿のうち少なくとも 3 通が moderation で拒否されたこと（B14）は、この運用の中で起きている |

**読み。** 2019 年の Rosen 氏の文は、2026 年の Chestek 氏の基準（§1.196）の前に同じことを述べている。2020 年の 2 つの文は、ACD の有利な点（使い道を制限しない）と、承認の後に残る問い（承認されたライセンスを付けた物は open source と名乗れる）を示す。

**逆側。** 2020 年の moderation は、特定の個人の通の内容についての判断である。2026-09-09 の moderator の告知は、AI が大半を書いた投稿という種類についての方針で、同じ運用の延長と読むか、新しい方針と読むかは、この記録からは決まらない。

**この節が establish しないこと。** どちらの会話も、ライセンスの承認の審査ではない。Nelson 氏の文は、倫理的なソフトウェアの定義（ESD）への反論の中の一文である。

## 1.198 承認済みの語をそのまま使えば読む費用が下がる —— OVPL（2005）で委員長が求めた逐語の再利用と、それへの理事の反対（2026-11-12）

"Change ot topic, back to OVPL"（`license-discuss` 2005-08・65 通・決める側の通に絞って読んだ・`rounds/2005-08-license-discuss-ovpl-verbatim-reuse-observed.txt` に 6 通）。Open Vendor Public License は CDDL を下敷きにした提出で、委員長の Russell Nelson 氏は、CDDL への改善を OVPL から外し、CDDL の番号を保つよう求めた。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"A license is written once and read many times. But a license is not read out of context."*、*"If you can read and understand a term in one license, and then see that the term is identically present in another license, that greatly reduces the cost of understanding that license. I'm asking for verbatim code reuse."* | Russell Nelson 氏（委員長）2005-08-29 | **不利な面（B13）。** ACD の多くの条は、承認済みのライセンスの語をそのまま使わず、新しく書いている。同じ条項なら既知の読みを再利用できる、という Nelson 氏の説明に従えば、新しい表現は既存条項と同じ意味かを確かめる手間を生みうる。引用は ACD を読んだ人の所要時間を測ったものではない。**逆側**: ACD も一部は承認済みの語の型を使う（§1.9 と §2.6 は Apache-2.0 §5 の *"intentionally submitted for inclusion in the Work"* の型。同じスレッドで Behlendorf 氏がこの §5 を引いている、§3.1 の留保は CC0 の型）。全部を逐語にできないのは、承認済みの本文に無い対象（学習、モデル、出力）を扱うからである |
| *"Admission of past mistakes is no reason to make new ones."* | Nelson 氏 2005-08-29 | `against.md` #239 と同じ線。Nelson 氏は、過去の誤りを認めたことは同じ誤りを繰り返す理由にならないと述べた。承認済みの条文は比較に使えるが、その条文の問題が ACD にも残る場合、先例の存在だけでは問題への答えにならない |
| *"I disagree with requirements for certification that go beyond conformance to the letter and spirit of OSD."*、*"Approve it and put it directly, immediately on your "not recommended" list if OSI wants to pass judgement on its quality."* | Brian Behlendorf 氏 2005-08-24・29 | **有利な面。** 承認は OSD への適合で決め、質の判断は承認の後の分類で示せばよい、という理事の立場。2025 年の理事会の文（`board-decisions.md` §2）と同じ向きで、20 年前から在った |
| *"That's the risk we take pushing back against license proliferation. We've been taking it for years"* | Nelson 氏 2005-08-30 | Behlendorf 氏の「OSD に適うのに認証しなければ陰謀説が出る」への答え。委員長は増殖への抵抗の費用を受け入れていた |

**読み。** 2005 年の委員長と理事は、承認の門を OSD だけに置くか、増殖への抵抗（逐語の再利用を求めることを含む）まで広げるかで分かれていた。ACD が新しく書いた語は、前者では問題にならず、後者では読む費用として数えられる。

**この節が establish しないこと。** OVPL の帰結はこの節では追っていない（`review-readings.md` の 3 基準の節と `board-decisions.md` を参照）。Nelson 氏の逐語の再利用の要求は、下敷きのライセンスが在る提出（CDDL の派生）についての文で、下敷きを持たない ACD に同じ形で当たるとは限らない。

## 1.199 OSD は別の時代のために書かれた、承認済みのライセンスは OSD が明示しないことを整えられる、ライセンスを読まなくても動かせる —— SSPL と OSD 9（2018）（2026-11-12）

"OSD #9 would not make SSPL OSD-incompliant"（`license-review` 2018-10・31 通・決める側の通に絞って読んだ・`rounds/2018-10-license-review-osd9-written-for-another-time-observed.txt` に 3 通）。census の論点の順位（B1・B3・B4・B7/B10・B9 に当たる）から読んだ。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"Since software-as-a-service software is not distributed, OSD #9 doesn't apply. Sorry. The document was written for another time and I could not predict today's conditions."* | Bruce Perens 氏（OSD の起草者）2018-10-23 | **有利な面（B10・B15）。** Perens 氏は、ソフトウェアが配布されないという SaaS の前提で、他のソフトウェアとの同梱を扱う OSD 9 が適用されないと述べた。学習データや出力が実際に配布される場合まで判断した発言ではない。ただし起草者自身が、OSD は別の時代に書かれ、今の状況を予見できなかったと書いた（*"I could not predict today's conditions"*）。機械学習の学習と出力も、OSD が名指さない使い方である。ACD の §6 と §8.4 は、OSD が明示しないこの領域を本文で扱う |
| *"OSI-approved licenses can clean up what's not explicit in the OSD and they can clarify the law-of-the-case."* | Lawrence Rosen 氏 2018-10-23 | **有利な面。** 承認済みのライセンスが、OSD の明示しないことを本文で整えた先例として、OSL 3.0 の *"communicate"* と *"External Deployment"* を挙げている。ACD が学習・TDM・出力を明示することは、同じ型の整え方として読める |
| *"It's fundamental to Open Source that everyone can run the program for any purpose. And as we have discussed in the past, they shouldn't even have to read the license to do that."* | Perens 氏 2018-10-24 | **有利な面。** ACD は受け入れの行為を求めず（§2.3）、受領者に条件を課さない（§10.1）ので、ACD が受領者に本文を読んで同意する手続を課すことはない。ただし利用者にも、第三者素材（§2.7）や対象特許（§8）の範囲を確かめる場面がある。実行前の形式的な手続が不要であることだけでは、長さ（B3）が利用者に及ぼす負担は消えない |

**読み。** 2018 年の 2 人の文は、配布されない SaaS への OSD 9 の適用と、OSL がネットワーク越しの利用を明記した例をそれぞれ扱う。ACD の計算利用との比較には、どの行為を誰に許諾するかという追加の説明が要る。ACD の独自の価値（`review-readings.md` §1.195 の Randal 氏の「法の変化に応じる」）は、この線の上に置ける。

**逆側。** Perens 氏の同じ会話の文脈は SSPL を退ける側で、OSD の隙を新しい条件で埋めることには反対している（*"we have sufficient reason to reject the SSPL not counting OSD #9"*）。ACD は条件を足すのではなく許諾を明示するので向きは逆だが、「OSD の隙を本文で埋める」ことが審査者に歓迎されるのは、許す側に埋める場合に限られると読むべきである。Rosen 氏の挙げた例も、許諾の語の明示である。

**この節が establish しないこと。** OSD 9 の語が後で直されたかは、このスレッドには無い。どちらの文も個人の見解で、委員会の判断ではない。

## 1.200 在るか分からない権利を、ライセンスが在るものとして扱うこと —— CAL と API の著作権（2019）（2026-11-12）

"Copyright on APIs"（`license-discuss` 2019-06〜07・72 通・決める側の通に絞って読んだ・`rounds/2019-06-license-discuss-api-copyright-claiming-rights-observed.txt` に 2 通）。Cryptographic Autonomy License（CAL）の審査から分かれた会話で、census の論点の順位（B1・B10・B15・B2・B7/B10）から読んだ。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"the failing of the CAL is not that it also covers API copyright, but that it claims such a right regardless of whether it actually exists in the relevant jurisdictions."* | Lukas Atkinson 氏 2019-06-29 | **有利な面。** ACD は保護が不確かな権利を「在るなら」の形で扱う。§7.1 は *"To the extent that a sui generis database right … subsists in the Work"*、§1.5 は権利を *"whether or not presently subsisting"* と書き、在ることを主張しない。しかも ACD はその権利を行使するのではなく、放棄し許諾する |
| *"would that be an OSD 5 violation because it effectively gives different rights to licensees depending on their jurisdictions? … But isn't that the case with any license since local copyright laws might offer some copyright exception?"* | Atkinson 氏 2019-06-29 | Atkinson 氏は、法域による権利の差が OSD 5 に触れるのかと問い、著作権の例外も法域ごとに異なることを比較に挙げた。引用は問いの形で、適合判断を下してはいない。同じ段で氏は、どのライセンスでも地域の著作権の例外で同じことが起きるのではないかと問い返している（有利の向き）。ただし続けて *"I am very conflicted on each of these points and could argue them either way."* とも書いた。ACD の §7 は EU の sui generis 権のように法域で在り方が違う権利を扱うが、受領者に与えるものは増えるだけで、減る受領者はいない |
| *"Pretty much every one of them attempts to assert copyright rights upon things that can not reliably be copyrighted under current US law."*、*"Eventually the question of hardware design copyright will get to a court, which will look at industry practice before making a decision that *extends copyright. *We should not be providing the examples which prompt the court to do that."* | Bruce Perens 氏 2019-06-29 | **不利な面（B15）。** ACD の本文は、学習済みモデルの重み、パラメータ、データベースなど、保護が確立していない対象を名指す。Perens 氏が懸念したのは、ハードウェア設計に著作権を主張する実例が裁判所に業界慣行として参照されることだった。ACD での比較には、対象を例示するだけか、その対象に権利が存在すると主張するかを確認する必要がある |

**読み。** 2019 年の 2 人の文は、保護が不確かな権利を扱うライセンスの 2 つの問いを分ける。権利の存在を主張するか（Atkinson 氏）と、名指すことが権利の拡張を後押しするか（Perens 氏）である。ACD は前者について「在るなら」の形を取り、主張しない。後者については、ACD が名指すのは権利ではなく対象（モデル、重み、出力）で、許諾と放棄の向きでだけ名指す。

**逆側。** 「在るなら放棄する」と書くこと自体が、在りうると認める読みを生む。Perens 氏の懸念は、条件を付けて権利を行使するライセンスに向いていた（ハードウェアの設計の著作権で互恵を求める型）。ACD の放棄と許諾がこの懸念の外に在るかは、審査者が「名指すだけで慣行になる」と読むかで決まる。ACD は §6.5 などで、機械学習の許諾を明示する理由を「沈黙は曖昧と分かった」と説明している。この説明は、名指すことの費用を払う理由にもなる。

**portfolio-aa の照合（2026-11-12）。** 草案の作用の条で、*subsist*、*rights in*、*Covered Right(s) in* の全 11 か所を当てた。どれも権利が在ることを前提にしない —— §6.4 *"Whether a right subsists in any such thing is not decided here and does not need to be"*、§9.2 *"makes no representation that any right subsists"* を含む。§6・§8.4 のモデルから出力までの列挙は許諾の目的語（*make, use, sell … any model*）で、権利の対象として名指していない。§5.2 の末文は、Dedicator 自身の素材に権利が在っても §5 は届かないという文で、在ると述べる文ではない。上の「読み」は草案の語で崩れなかった。

**この節が establish しないこと。** CAL の審査の帰結（委員会は 2020-02 までに承認した・`review-outcomes.md` §1.126）は、この会話の後のことで、この節の 2 人の文がそれにどう効いたかは確かめていない。

## 1.201 採用の見込みは承認の基準ではなかった、頼むだけなら条項は要らない —— Persona non Grata の前文（2020）（2026-11-12）

"Ethical open source licensing - Persona non Grata Preamble"（`license-discuss` 2020-02・47 通・決める側の通に絞って読んだ・`rounds/2020-02-license-discuss-adoption-not-a-criterion-observed.txt` に 2 通）。ライセンスの前文で特定の相手を「歓迎しない」と述べる案をめぐる会話で、census の論点の順位（B1・B10・B12・B2・B7/B10・B9）から読んだ。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"Likelihood of widespread adoption has never been a formal criteria for certification, aside from proliferation and inadvertant duplication concerns."* | Brian Behlendorf 氏 2020-02-21 | **有利な面（B2）。** 採用の見込みそのものは承認の基準ではない、という元理事の文。例外として挙げた「増殖と不注意の重複」は、2025 年の理事会が Tiwaz に当てた「既存の近い変種で、かつ使われていない」（`SUBMISSION-MATERIALS.md` の名指す 5 行の (1)）と同じ組である。この通の主題は将来の広範な採用の見込みであり、現在の利用実績を尋ねることとは異なる。ACD の確認済みの利用が 1 件という B2 は残る。Tiwaz の例から、B2 が重複（B10）と同時の場合に限り考慮されるという規則は導けない |
| *"Probably a better question is whether you intend the new terms to be legally enforceable? Eric makes it clear that enforceability is immaterial since he does not intend it to restrict licensees. Well, given that, the entire thing is moot."*、*"If Eric wants somebody to refrain from using his software, he is free to ask them to refrain. He doesn't need any change in the Open Source licensing regimen."* | Russell Nelson 氏 2020-02-29 | **両方の面。** Nelson 氏（委員長経験者）は、Eric が利用を控えてほしいと頼むだけなら既存のライセンスの仕組みを変える必要はないと述べた。拘束しない文言がすべて不要だとする一般的な起草原則までは示していない。ACD の §10.3（Dedicator の求めは条件でなく、義務を作らない）は、拘束しないことを本文で宣言する条で、Nelson 氏の線では「要らない語」と読まれうる（B3）。**逆側**: §10.3 は求めを足すための条ではなく、外に置かれた求め（README の依頼など）が条件と読まれないように封じる条で、受領者の側の確かさのために在る |

**読み。** 2020 年の 2 つの文は、ACD の 2 つの論点に当たる。採用（B2）は、それだけでは基準でないが、重複（B10）と組になると基準になる。拘束しない語（§10.3）は、受領者を守るためなら要るが、そう読まれなければ長さの費用になる。

**逆側。** Behlendorf 氏の文は 2020 年の元理事の見解で、2025 年の理事会は採用の欠如を重複と組にして保留の理由にしている。B2 の重さはこの組み合わせで決まり、採用が基準でないという文だけで軽くはならない。

**この節が establish しないこと。** Persona non Grata の前文の案は審査に出された提出ではない。同じ会話の Fontana 氏の文（特定の相手を名指す前文は OSD に適わない見込みが高い）は、ACD が前文で特定の相手を名指さないので、この節では引いていない。

## 1.202 出力を派生物と「みなす」ライセンスと、決めずに置くライセンス —— TRPL の機能的な出力（2025）（2026-11-15）

"Total Reciprocity Public License (TRPL v1.0)"（`license-discuss` 2025-12・20 通・決める側の通に絞って読んだ・`rounds/2025-12-license-discuss-trpl-functional-output-observed.txt` に 3 通、`rounds/2025-12-license-discuss-trpl-once-a-month-and-contract-observed.txt` に 2 通）。2021 年以降の未読の会話から、日付の新しい順に読んだ（今の審査者が今何を論じるかを先に知るため）。TRPL の §4.1 は、コンパイラの出力や学習器が作るモデルの重み（*"Functional Output"*）をプログラムの派生物と「みなし」、同じライセンスか互換のライセンスで出すことを求めた。ACD は同じ対象（モデル、重み、出力）を逆の向きで扱う。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| [*"the use restriction here is that the program can not be used to process any input intended to be under another license than that of the program itself."*](rounds/2025-12-license-discuss-trpl-functional-output-observed.txt#L54-L56)、[*"This doesn't mean the license would be a bad idea, if it had legal solidity presently lacking. Only that the community developed around it should be called something other than Open Source."*](rounds/2025-12-license-discuss-trpl-functional-output-observed.txt#L60-L62) | Bruce Perens 氏 2025-12-03 | **有利な面。** Perens 氏が挙げた利用制限は、出力に同一のライセンスを求めると、別のライセンスで扱う予定の入力を処理するためにはプログラムを使えなくなる、というものである。ACD の §6.4 は出力について *"You owe nothing under this Dedication in respect of any of them"* と書き、§10.1 は条件を一切課さない |
| *"Where a work isn't actually a derivative work of the compiler, but the license says it is, we have a significant interpretation problem with the scope of the license. Has the license author acted as their own lexicographer and redefined "derivative work" for the purpose of their license"*、[*"Certainly an interpretation problem for the license, but arguably not inconsistent with the OSD."*](rounds/2025-12-license-discuss-trpl-functional-output-observed.txt#L329-L330) | Pamela Chestek 氏 2025-12-03（opensource.org のアドレスから。署名は *"Former Board Member"*（OSI の元理事）で、委員会での役はこの通には書かれていない） | **有利な面。** ACD は出力やモデルを派生物と呼ばず、権利が在るかも決めない。§6.4 は *"Whether a right subsists in any such thing is not decided here and does not need to be."* と書く。法の語を作り直さないので、Chestek 氏の言う解釈の問題が生じない。**同じ通の後半の留保**: Chestek 氏は、出力が派生物と言えない場合を *"the only OSD problem I see"* とし、*"which I would consider a violation of OSD9 - but maybe not even then, at least not by the letter of OSD9, if the Output isn't software per se"* と書いた |
| [*"any attempt to enforce software freedom beyond the limits of the AGPL is gonna require a lot of legal support."*](rounds/2025-12-license-discuss-trpl-functional-output-observed.txt#L640-L641) | Josh Berkus 氏 2025-12-03 | ACD は Work の受領者に、生成物を特定の条件で頒布するよう求めない。したがって、その条件を執行する費用との比較は当たらない。一方、献呈者自身の約束（1.4 の §5・1.5 の 2.5 と 5）や特許許諾の範囲（1.4 の §8・1.5 の 2.3）には法律家の検討を要する論点が残る。ただし「法的な裏付け」が要るという見方は、法律家のレビューの不在（B1）を審査者が気にする理由と同じ根から出ている |
| *"We get approached with essentially the same misconceptions, behind different drafts, about once a month."* | Perens 氏 2025-12-03 | **不利な面（B10・B13）。** Perens 氏が報告したのは、似た誤解を含む相談をほぼ毎月受けるという経験である。審査者が新規草案を一律に誤解とみなすことを示したものではない。ACD が TRPL と同じ懸念を招かないためには、最初の数行で「出力に条件を課さない」「権利の存在を主張しない」ことが見えなければならない |
| *"contract obligations bind only parties who actually received the artifact and the license text (and can be shown to have assented)."*、*"In Japan, licenses are generally understood as a form of contract, but they are still analyzed primarily through copyright as the common baseline."* | Shuji Sado 氏 2025-12-13 | **有利な面。** 出力への条件は、著作権が及ばなければ契約でしか働かず、契約は同意した者しか縛らない。ACD は本文の効力のために受諾行為を要しないとし（§2.3）、Work の利用に条件を課さない。この設計だけで、同意の有無にかかわらず各法域で同じ効力を持つとは言えない。日本でも契約成立を検討せず著作権の側だけで完結する、という結論はこの発言からは出ない（§1.261 の 2026-12-01 訂正） |

**読み。** 2025 年の会話で、審査者たちは TRPL の欠陥を 2 つに分けた。出力に条件を課すこと（Perens 氏は使用の制限と呼び、Chestek 氏は、出力が本当の派生物なら問題ないとし、派生物と言えない出力については OSD 9 の違反と考えるが、出力がソフトウェアそのものでなければ字の上では違反でないかもしれないとした）と、法の語を作り直すこと（Chestek 氏の「自分の辞書」）である。ACD はどちらもしない。モデルと出力を名指すのは許諾と免除の向きだけで、権利の有無は決めずに置く。これは §1.200（在るか分からない権利を主張しない）と同じ線で、2019 年と 2025 年の別の審査者が同じ形を求めている。

**逆側。** 審査者は TRPL を数通で退けた（Perens 氏は *"I dismissed the license quickly"* と自分で書いた）。新しいライセンスを読む初期値が「毎月の誤解」であるなら、ACD の長さ（B3）は、その初期値を覆す前に読む気を失わせる方向に働く。また、Chestek 氏は、本当の派生物である出力に互恵を課すことは OSD の問題ではないとし、派生物と言えない出力については OSD 9 の違反と考えるとしながら、字の上では違反でないかもしれないと留保した。Chestek 氏の読みでは、「ACD は出力に条件を課さないので有利」という比較が OSD の適合の差になりうるのは派生物と言えない出力の場合だけで、派生物である出力については、読みやすさと解釈の費用の差にとどまる。§1.7 の "Computational Use" が出力の利用まで定義に含めることは、派生物とみなすことではないが、審査者が §6.4 まで読まずに §1.7 だけを読めば、同じ型の定義として読まれうる。

**この節が establish しないこと。** TRPL は `license-review` に提出されておらず、この会話に審査の帰結は無い。Sado 氏は OSI の委員ではなく（Open Source Group Japan の代表）、氏の日本法の読みは ACD の法域の分析（`ACD-1.0.jurisdictions.md`）の代わりにならない。

**2026-11-15 の追記 —— 同じ線は 2013 年にも在った。** "License incompatibility"（`license-discuss` 2013-08・26 通・`rounds/2013-08-license-discuss-incompatibility-statutory-terms-last-resort-observed.txt` に 2 通）で、Bradley Kuhn 氏は GPL が派生物を定義しない理由を *"It's not the job (nor is it really appropriate) for a copyright license to define statutory terms, so the GPL doesn't do that."* と書いた。2025 年の Chestek 氏の「自分の辞書」（上の表）と同じ向きで、ACD の §6.4 が権利の有無を決めずに置くことは、12 年離れた 2 人の基準の両方に合う。同じ会話で Lawrence Rosen 氏は、ライセンスを選ぶ人への勧めの最後に *"Invent a new license only as a very last resort and only when justified by something missing in all other approved licenses."* と書いた。これは B10 の問いそのもので、ACD はその「欠けているもの」を承認済みの全 141 本に当てて示す形を取っている（`REVIEWERS.md` の "In one screen"）。**逆側**: Kuhn 氏は同じ通で非互換が現実に月に一度は起きると書いた。ACD は条件を置かないので他のライセンスと非互換にならない（§4.5）が、それは新しいライセンスを足すこと自体の費用（増殖）を消さない。

## 1.203 名前だけが違うライセンスは承認しない、著作権者の表示はライセンスの外に置く —— PPPL BSD-3（2025）（2026-11-15）

"OSI License Submission - PPPL BSD-3"（`license-review` 2025-07 と 2025-10 の 2 つの会話・16 通・`rounds/2025-07-to-10-license-review-pppl-same-license-new-name-observed.txt` に 4 通）。2021 年以降の未読を新しい順に読んだ 2 本目。DOE の国立研究所が、承認済みの BSD-3-Clause-LBNL の研究所名を自分の名に替えたものを提出した。提出文は *"The license has not been through legal review."* と自分で述べている。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"giving it a different name when it's actually the same license, creates unnecessary friction, clogs the namespace and creates a lot of issues in automated license compatibility resolution, especially if it's given a separate SPDX identifier."* | Carlo Piana 氏 2025-07-18 | **有利な面（B10）。** 審査者が当てた基準は「名前のほかに違いが在るか」である。ACD には承認済みのどの本文にも無い効果が在る（B10 の一覧の行・`gap-measurements.md`）。**不利な面（B11）。** Piana 氏が挙げた具体的な摩擦は、内容が同じなのに別名を付け、とくに別の SPDX 識別子で扱う場合である。ACD に実質差があってもツール側の対応は課題になりうるが、その負担が同じ種類・大きさになるかはこの例だけでは分からない |
| *"it is not the license the right place to claim copyright. In source code there are standards like SPDX and REUSE and that one is the (machine readable) way."* | Piana 氏 2025-07-18 | 目的語は著作権の主張（権利者の表示）で、許諾が機械に決められるかではない。§6.5（機械学習の許諾を本文に明示する理由）とは別の問いに答えている。近いのは §16.2 で、通知が効く範囲を本文が「コメントの位置、ファイル名、区切りの印」で定める（§2.6 も除外した素材を機械が読める形で示すと約束する）。印の意味を本文が決める点は「印は SPDX / REUSE の側に」の向きと擦れるが、§16.2 は *"SPDX-License-Identifier"* のタグを十分な通知として受け、REUSE の運用と同じ向きなので、補完的と読む（重さは低い・portfolio-30 の照合 2026-11-15） |
| *"this is just asking for approval for an already approved license."* | McCoy Smith 氏 2025-07-18（理事としてではなく個人として） | Smith 氏は PPPL の提出を、すでに承認されたライセンスの再申請と評価した。ACD の B10 について比較すべき点は、CC0・0BSD・Unlicense と効果がどう異なるかである。この投稿は ACD の審査順を示していない |
| *"It's OSI practice to NOT rename licenses unless the original license steward requests it."* | Josh Berkus 氏 2025-10-23 | B6・B12。Berkus 氏が説明したのは、元の steward からの要請がなければ OSI は掲載名を変更しないという運用である。要請があれば自動的に改名されることや、steward が OSI の掲載名を単独で決めることまでは述べていない。ACD が名を変えない判断（B6・2026-10-24）は steward の側の判断として残る |

**読み。** 研究所名だけが違う提出は承認されず、理事会は委員会に承認済みのライセンスを一般化する権限を与えた（`board-decisions.md` §6(2)）。提出者は法律家のレビューの不在を自分で書いたが、16 通のどれもそれに触れていない。審査者が退けた理由は重複だった。ACD に当てると、問われるのは「承認済みのどれかと名前のほかに違うか」で、ACD はこの問いには本文の効果で答えられる。

**逆側。** 違いが在ることは、違いが新しいライセンスに値することを意味しない（B10 の題そのもの）。Piana 氏が並べた費用は違いの大きさに関わらず掛かり、ACD の違いが特許の範囲と機械学習の明示に集まっていることは、既存のライセンスに例外や注記を足せば済む、という返答を招く。また、法律家のレビューの不在に誰も触れなかったのは、重複で退けるのに足りたからで、レビューが要らないことを示さない（`review-rules.md` §1.141 はこの提出を「不在を自分で述べた提出」に数えている）。

**この節が establish しないこと。** 理事会の一般化の決定が、この会話のどの通にどう依ったかは議事録の側（`board-decisions.md`）の記録で、この節は確かめていない。Smith 氏は個人として書いたと明記している。

## 1.204 同意の手順をライセンスが求めること —— CNRI-Python の clickwrap と OSD 10（2026）（2026-11-15）

"Submission: CNRI-Python-GPL-Compatible"（`license-review` 2026-03・5 通・`rounds/2026-03-license-review-cnri-python-clickwrap-osd10-observed.txt` に 4 通）。2021 年以降の未読を新しい順に読んだ 3 本目。Python のライセンスの束の CNRI の部分を、承認済みの旧版の後継として承認するよう求めた提出で、本文は *"BY CLICKING ON "ACCEPT" WHERE INDICATED BELOW, OR BY COPYING, INSTALLING OR OTHERWISE USING PYTHON 1.6.1 SOFTWARE, YOU ARE DEEMED TO HAVE AGREED"* と書く。2002 年の click-wrap の議論（§1.180 の追記）の、今の審査者による続きである。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"The CNRI is written as a clickwrap agreement, rather than as a license. Does this make it problematic to approve?"* | Josh Berkus 氏 2026-03-20 | 審査者は、同意の手順を求める形を、それだけで問いにする。ACD の §2.3 は *"This Dedication takes effect without any act of acceptance by You."* と書き、クリックによる同意を利用条件としない。Berkus 氏の通は CNRI の形式が承認上の問題になるかという問いで、判断の結論ではない。ACD でも、受諾を要しないことと、免責や約束が各法域で効くかとは別の問いである |
| *"A "clickwrap" requirement would violate the OSD, and this was the point of the only amendment to the OSD ever made, OSD 10"*、続く通で *"I don't think a "clickwrap or usewrap" clause as we have here violates OSD 10 but I suppose it's debatable."* | Richard Fontana 氏 2026-03-20 | **有利な面。** Fontana 氏はクリックを必須とする方式について OSD 10 への抵触を指摘した。続く投稿では、CNRI のようにクリックと利用のいずれでも同意できる条項なら違反しないと自身は考えるが、議論の余地があると述べた。ACD は同意の手順を一切求めず、みなしの同意も置かない（`ACD-1.0.submission-osd.md` の OSD 10 の行） |
| *"I would say it doesn't because the clickwrap is in the alternative, "or by copying ...." … since there is a way to agree to the license, GUI or not, I would say it doesn't violate OSD10."* | Pamela Chestek 氏 2026-03-20 | Chestek 氏の基準は「GUI に依らない同意の道が在るか」である。ACD は同意そのものを要らないとするので、この基準の外に在る |

**読み。** 2026 年の 3 人は、同意の手順を求めるライセンスに OSD 10 を当てた。結論は割れたが（Fontana 氏は「議論の余地あり」、Chestek 氏は「別の道が在るので反しない」）、問いが立つのは本文が同意を求めるからである。ACD は §2.3 で同意を求めないと書き、ACD の許諾は受け手が知らなくても在る。OSD 10 の行（`submission-osd.md`）は 2002 年と 2026 年の両方の議論に支えられる。

**逆側。** CNRI の本文は clickwrap の文を持ったまま承認された（下の帰結）。審査者は同意の文を問いにはしたが、退ける理由にはしなかったので、§2.3 の差は承認を左右する差ではなく、問いを 1 つ減らす差にとどまる。また、§2.3 が受諾行為を要しないと書くことと、実際の行為・対価から契約が成立する可能性を排除することは別である（§1.261 の 2026-12-01 訂正）。§1.202 の Sado 氏の文（出力への条件は契約でしか働かず、同意した者しか縛らない）が示すとおり、ACD は条件を置かないのでこの費用を払わない。ただし §2.5 の estoppel（Dedicator が撤回や対価の欠如を主張しない）は、受け手の同意でなく Dedicator の側の約束に依っていて、法域によっては同意の無い約束の効き方が問われうる（`ACD-1.0.jurisdictions.md`）。

**帰結。** 提出者自身が 2026-09-09 の別の提出（"Submission: PSF-2.0"・`license-review` 2026-09）で *"After OSI has approved Python-2.0.1 and one of its components (CNRI-Python-GPL-Compatible)"* と書いている。clickwrap の文を持ったまま承認されたことになる。

**この節が establish しないこと。** 承認の日付と理由は、提出者の文の外（OSI の告知や議事録）では確かめていない。旧版の後継としての承認で、新しいライセンスの審査とは重さが違う。

## 1.205 新しい言葉そのものを示し、既存のライセンスとの差を詳しく示すこと、提出の前に法律家を使うこと —— Project Tick（2026）（2026-11-15）

"Project Tick General Public License v1.0"（`license-discuss` 2026-01・11 通・`rounds/2026-01-license-discuss-project-tick-attorney-observed.txt` に 1 通）。2021 年以降の未読を新しい順に読んだ 4 本目。単独の作者が GPL の文を下敷きにした copyleft の草案を出し、この会話では承認は求めずに意見を求めた。同じ作者は並行して `license-review` に提出しており（2026-01）、理事会は 2026-02-20 に *"ambiguities in drafting make it impossible to determine whether or not it complies with the OSD"* として否決した（`board-decisions.md`）。v2 は 2026-04 に出し直されている。Perens 氏の 2026-01-21 の通は草案の全文を引用していて 957 行になるので、rounds には置かずアーカイブの月（2026-January）を示す（`rounds/README.md` 規則 6）。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"although you have stated your design goals, you have not shown what language achieves those goals and how it is different from existing licenses like GPL. You should do that in detail, because this thing is big enough that I don't want to spend hours decoding it and differentiating it from GPL"*、*"It would probably be better for you to put up the language you think is innovative and we can discuss those pieces."* | Bruce Perens 氏 2026-01-21 | **B13・B3 に直接当たる。** 審査者が求めたのは、目的の説明ではなく、目的を果たす文そのものと、既存のライセンスの文との差である。ACD の入口（`REVIEWERS.md` の "In one screen" と "The case"）は差を §8.4・§10.1・§7.2 と節番号で示すが、その文を逐語で並べ、いちばん近い承認済みのライセンスの文と突き合わせた箇所は無い。**これは直せる不足である**（下の「この節から出た作業」） |
| *"given the likelyhood of this becoming a viable license with significant community use - which is still very much in doubt."* | Perens 氏 2026-01-21 | **不利な面（B2）。** 読む時間を割くかを、使われる見込みで量っている。委員会の理由書は使用を承認の基準にしていない（`REVIEWERS.md` の "Use" の行）が、読む人の時間の配分は基準の外で決まる |
| *"So, this is now three licenses, depending upon what you opt in."*、*"There should be a single and definite action that activates the terms or not."* | Perens 氏 2026-01-23 | **有利な面。** ACD に選択の項目は無く、採用者は本文を編集しない（`REVIEWERS.md` の *"An adopter edits no term and chooses no option"*）。§2.3 で許諾は受け手の行為に依らない |
| *"Before you actually submitted this as a license, you would have to deal with the GPL copying, and make use of an attorney for the license language. Failure to make use of an attorney is in general a harmful action to developer who use the license, since it would be prone to fail in unanticipated ways, making them incapable of enforcing their copyrights, and subject to various sorts of liability. Making the language suitable for acceptance is probably a year's work, with some expense, don't take it lightly."* | Perens 氏 2026-01-23 | **不利な面（B1）。** 2026 年の、今も審査に加わる人の文で、法律家を使わないことを使う人への害と呼ぶ。挙げた害のうち「著作権を行使できなくなる」は、何も行使しない ACD には当たらない。「さまざまな責任を負う」は当たる —— 条件を置かない構造が保証の免責を弱める（`ACD-1.0.against.md` #41） |

**読み。** 2026 年の Perens 氏は、新しいライセンスの作者に 2 つを求めた。その草案は 1 か月後に理事会で否決され、理由は起草の曖昧さだった。新しい文そのものを、既存の文との差として示すことと、提出の前に法律家を使うことである。前者は ACD の側で直せる。後者は B1 で、委員長の *"not a blocker"*（2024-12-18・`REVIEWERS.md` の "Legal review" の行）と並べて置く —— 規則は求めないが、議論に加わる人は求める。

**逆側。** Perens 氏の要求は copyleft の草案に向けたもので、GPL との差を読む費用は GPL が長いから大きい。ACD の比較相手（CC0、0BSD、Unlicense、MIT-0）は短く、差は読みやすい。だから文を並べる費用は小さく、並べないことの言い訳も立たない。法律家については、「1 年の仕事」という見積もりは copyleft の起動条件の調整についてで、条件の無い ACD に同じ時間が要るとは限らない。だが、要らないと示す材料も我々は持たない。

**この節から出た作業。** `REVIEWERS.md` に、ACD の新しい 3 つの効果（§8.4 のモデルと出力に及ぶ特許の許諾、§10.1 の無条件、§7.2 のデータベース権の動詞）の文を逐語で置き、いちばん近い承認済みのライセンスの文と並べる表を足す。本文と入口の担当（portfolio-1c）へ渡した。

**この節が establish しないこと。** Perens 氏の文は 1 人の参加者の意見で、委員会の基準ではない。理事会の否決の理由は起草の曖昧さで、法律家を使わなかったことではない（理由の文に法律家の語は無い）。`license-review` の側の会話（2026-01 と 2026-04・22 通）は、この節では読んでいない。

## 1.206 `license-discuss` で少なくとも 30 日、提出した文は変えられない、「新しいところだけ」の抜粋と既存のライセンスに例外を足せない理由 —— Project Tick の提出（2026）（2026-11-15）

Project Tick General Public License の `license-review` 側の会話（v1 の提出 2026-01-18、v2 の提出 2026-01-24、v2 の再提出 2026-04-07・`rounds/2026-01-to-04-license-review-project-tick-discuss-first-observed.txt` に 2 通）。§1.205 で読んだ `license-discuss` 側と同じ草案で、理事会は 2026-02-20 に否決した。審査者の通の多くは草案の全文を引用していて 740〜1,000 行になるので、rounds には短い 2 通だけを置き、残りはアーカイブの月（2026-January・2026-April）を引く。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"License-discuss is meant for working on the kinks in a work in progress and license-review is when the license is finalized and begins the formal process of approval. Once a license has been submitted to license-review it can't change and instead will have to be withdrawn and resubmitted"*、*"So it's best to have the language as final as possible before submitting it for approval."* | Pamela Chestek 氏 2026-01-21 | **有利な面。** ACD は版を確定するたびに凍結し（`FROZEN.md`・Check 453）、出す版を申請の日に確定する（`SUBMISSION-MATERIALS.md` §0）。審査中に文を変えない運用は、Chestek 氏の求める形と同じである |
| *"This was quite premature and I suggest withdrawing it."*、*"I suggest allowing at least 30 days for feedback on license-discuss before submitting to license-review. At the moment I am a hard "no" on approval"* | Chestek 氏 2026-01-23〔2026-12-22 補い（採掘・統合の依頼）: この通は上の 2 通の写しに無かった。`rounds/2026-01-license-review-project-tick-v2-chestek-30-days-hard-no-observed.txt` が無改変で持つ（20〜25 行）〕 | **不利な面（分岐 B の手順に直接当たる）。** `license-discuss` に出したのは 1.0 だけで（2026-08-26）、1.1 の短い依頼は moderation で拒否された（`FROZEN.md`）。1.2〜1.4 は list に出ていない。出す版が 1.4 なら、その版は 1 日も `license-discuss` に置かれていない。Chestek 氏の 30 日は規則ではなく助言だが、早すぎる提出を「hard no」と組にして述べている |
| *"Before a full OSD review, it would help to provide either a redline against GPLv3/AGPLv3 or a short "innovations only" excerpt, along with a brief explanation of why existing OSI-approved licenses plus additional permissions/exceptions or guidance cannot achieve the same goals."* | Shuji Sado 氏 2026-01-24 | **B10・B13 に直接当たる。** 求められたのは (1) 一番近い承認済みのライセンスとの差分か「新しいところだけ」の抜粋、(2) 承認済みのライセンスに追加の許諾や例外を足しても同じことができない理由、の 2 つである。(2) について ACD は *"Would 0BSD plus a separate patent grant do? No."* と答えている（`ACD-1.0.submission-reference.md`）。(1) は入口に無く、portfolio-50 へ渡した（§1.205 の作業と同じもの） |
| *"The License Committee recommends that we reject the Project Tick GPL because ambiguities in drafting make it impossible to determine whether or not it complies with the OSD."*、*"We encourage you to either review the over 200 approved licenses already in the OSI catalog to find one that suits your needs, or to obtain help from an attorney to draft an improved version of this license."* | Josh Berkus 氏 2026-02-14 | **不利な面（B1）。** 委員会が否決の勧告に添えた道は 2 つで、既存のライセンスを使うか、法律家の助けを得るかである。否決の理由は起草の曖昧さで、法律家の不在は理由ではなく次の道として出てくる |
| *"As required by the license submission guidelines, can you please: Submit a copy of the license as an attachment in simple text format; Affirmatively state that the license complies with the Open Source Definition, including specifically affirming it meets OSD 3, 5, 6 and 9?"* | Chestek 氏 2026-04-10 | 提出の形式の要件は 2026 年も同じ 2 つである。ACD の `submission.md` は OSD 3・5・6・9 の確認を持ち、本文は ASCII の 1 ファイルである |
| *"Here is an AI-generated comparison to the AGPLv3 that might be helpful."* | Chestek 氏 2026-04-11 | B14 の脇の事実。審査者自身が、比較の資料を AI で作って list に出した。moderator の告知（AI が大半を書いた投稿を拒否する）は投稿の文についてで、この通はそれを変えない。だが、AI で作った比較の資料を AI で作ったと明示して添えることは、審査の場で使われた形である |
| 草案に改変の許諾が見当たらない、定義が重なる、内部で食い違う（`against.md` #291 に引用済み） | Chestek 氏 2026-04-14 | ACD の §4.2 は *"modify, create derivative and collective works from"* を明示する。定義の重なりと内部の食い違いは、portfolio-50 の整合監査と portfolio-1c の試作が見ている面である |

**読み。** 2026 年の委員会は、単独の非法律家の提出に 3 つの順序を求めた。`license-discuss` で文を固め（少なくとも 30 日）、提出した文は変えず、新しいところを差として示す。ACD は 2 つ目を既に満たし、3 つ目は入口に表を足せば満たす。1 つ目は、出す版を `license-discuss` に置く日をどう取るかの問題になる。

**逆側。** 30 日の助言は、v1 を `license-discuss` に出して 3 日で `license-review` に出した提出者へのものだった。ACD の 1.0 は `license-discuss` に 80 日以上置かれ、返信は無い。次版の差だけを `license-discuss` に置いて 30 日待つことが、沈黙の続く list で何を足すかは分からない。それでも、出す版が list に一度も出ていないまま `license-review` へ移れば、Chestek 氏の文の形に当たる。また、`license-discuss` に置くにはオーナーが自分の言葉で書く必要がある（B14・`REVISION-PROTOCOL.md` ゲート 0）。

**この節から出た作業。** `REVISION-PROTOCOL.md` §3.6 の「移る前に真であること」の表に、出す版（または前の版との差）が `license-discuss` に少なくとも 30 日置かれていること、の行を足した。

**この節が establish しないこと。** 30 日は委員会の規則ではなく、Chestek 氏の 1 通の助言である。審査の規則（`review-rules.md`）が定める日数は、決定までの日数であって提出前の日数ではない。

## 1.207 著作権の無い部分には、既存のライセンスが及ばないだけで足りる —— 米国政府の作品とライセンス（2019）（2026-11-15）

"Government licenses"（`license-discuss` 2019-05〜06・40 通・決める側の通に絞って読んだ・`rounds/2019-05-license-discuss-government-works-uncopyrightable-parts-observed.txt` に 4 通）。census の論点の順位（B2・B4）と題の語（政府・パブリックドメイン）から選んだ。米国政府の職員の作品は 17 U.S.C. §105 で著作権の保護が無く、コードの一部だけがそうである場合にどのライセンスを使うかが論じられた。ACD の §9（機械が生成した素材）が扱う「権利が在るか分からない部分を含む作品」と同じ形の問いである。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"use an existing open source license (like Apache); to the extent that there might be uncopyrightable parts in the licensed code base (because, public domain, but also because, inter alia idea/expression, fair use, etc.), the license wouldn't apply, at least in the places where there was no copyright"* | McCoy Smith 氏 2019-05-28（このときは Intel の所属・2026 年は委員） | **不利な面（B10）。** 著作権の無い部分を含む作品には、既存のライセンスを使えば足り、ライセンスは権利の無い所に及ばないだけだ、という見方である。機械が生成したコードにも同じ理屈が当たり、§9 のための新しいライセンスは要らない、という返答になる。**有利な面。** ACD の §9.2 はこの「及ばないだけ」を本文で言う: *"Where a right does not subsist, this Dedication adds nothing to Your existing freedom as to that right and takes nothing away."* Smith 氏が既存のライセンスの黙示の働きとして述べたことを、ACD は明示する。明示の価値は §6.5 と同じ理由（沈黙が曖昧と分かった）に依る |
| *"But if it's public domain, the government has no right to dictate how those modifications are subsequently licensed. That's sort of the whole point of public domain."*、*"I found the idea that one could contractually restrict something that is in the public domain … odd."* | Smith 氏 2019-05-28 | **有利な面。** ACD はパブリックドメインの素材に何の制限も課さない（§10.1）。権利の無い部分に条件を掛けて取り戻す形（Smith 氏が「奇妙」と呼んだもの）は、ACD には無い |
| *"a work that is not in copyright (whether because the copyright has been expired or forfeited, or was expressly waived by the owner, or never existed in the first place) cannot be removed from the public domain except by Act of Congress."*、契約による制限は *"the recipients are in breach but the third parties are not, for lack of privity"* | John Cowan 氏 2019-05-28 | Cowan 氏は、契約に違反した受領者と、その契約の当事者関係にない第三者を区別した。ここでの比較点は誰に契約上の制限が及ぶかであり、どの行為で同意が成立するかは引用の対象外である。ACD は権利の無い所に契約を置かないので、この費用の外に在る |

**読み。** 2019 年の会話は、著作権の無い部分を含む作品について 2 つを確かめた。既存のライセンスは権利の無い所に及ばないだけで足りること（Smith 氏）と、権利の無いものを契約で縛り直すのは奇妙で、縛れても当事者だけであること（Smith 氏、Cowan 氏）である。ACD の §9 はどちらとも矛盾しない。権利の無い部分に何も加えず何も取らないと書き、条件を置かない。

**逆側。** Smith 氏の 1 つ目の文は、B10 の問い（承認済みのライセンスで足りるのに新しいライセンスが要るか）に、§9 について「要らない」と答える形をしている。ACD の §9 の価値は「黙示の働きを明示する」ことにあり、効果の差ではない。§9 は B10 の主張（`REVIEWERS.md` の "In one screen" の 3 つの効果）にも入っていない。だから §9 は新しいライセンスの理由としてではなく、機械が生成した素材を含む作品に ACD を当てたときに読み手が抱く問いへの答えとしてだけ数えるべきである。

**この節が establish しないこと。** 2019 年の Smith 氏は Intel の所属で書いており、委員としての文ではない。米国政府の作品の議論を機械が生成した素材へ移すのは我々の読みで、会話の中にその移しは無い。

**2026-11-15 の追記 —— パブリックドメインは米国の中だけ（2011）。** "NASA requests help finding gov't use of standard OSS licenses."（`license-discuss` 2011-05・`rounds/2011-05-license-discuss-nasa-us-only-public-domain-observed.txt` に 2 通）で、John Cowan 氏は *"federal government code is in the public domain *only in the US*. Elsewhere it is in copyright, and needs a license."* と書いた。Karl Fogel 氏は NASA の独自ライセンス（NOSA）について *"how does NOSA get enforced on someone who didn't "agree" to it? That is, if the code itself is in the public domain, and I get a copy of it, then how are NOSA's terms binding on me?"* と問うた。前者は、ある法域で権利が無くても別の法域では在り、そこでは許諾が要るという形で、ACD が §3 の放棄と §4 の許諾を並べ、§4.4 で許諾を放棄から独立させる理由と同じである（有利）。後者は、権利の無いものに付けた条件が同意の無い人を縛らないという形で、上の表の Smith 氏・Cowan 氏の文と同じ線にあり、条件を置かない ACD には当たらない。**逆側**: Cowan 氏の文は政府の作品の法的地位の話で、私人が放棄を試みた作品の話ではない。私人の放棄が他国で効くかは別の問いで、ACD はその答えに依らない作り（§4.4）を取るが、答えそのものは持たない（`ACD-1.0.jurisdictions.md`）。

## 1.208 再許諾は中間の配布者を助けるだけか、受け手は許諾者から直接受け取るか —— "Sublicensing"（2014）（2026-11-15）

"Sublicensing"（`license-review` 2014-09・24 通・決める側の通に絞って読んだ・`rounds/2014-09-license-review-sublicensing-privity-observed.txt` に 4 通）。census の論点の順位（B1・B10）から読んだ。新しいライセンスの提案の中で、再許諾（sublicensing）を許すかが論じられた。ACD の §4.1 は許諾を *"sublicensable"* とし、§4.5 は受け手が自分の受け手に条件を課すことを許し、§4.6 は受け手の受け手が Dedicator から直接の許諾を持つと書く。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"One can only sublicense the rights one has, so if the original grant has conditions on the grant, then the sublicensee will also be obliged to satisfy the same conditions. However, to the extent the license has covenants, those are a creature of contract only, and since there is no privity between the original licensor and sublicensee, the sublicensee wouldn't be obliged to satisfy the covenants."* | Pamela Chestek 氏 2014-09-11 | ACD は受け手に条件も約束も課さない（§10.1）ので、再許諾で縛りが落ちる心配の対象が無い。ACD の約束は Dedicator の側から出ていて、§4.6 が *"the covenants may be relied upon by anyone who receives the Work from You, directly or indirectly"* と、再許諾の鎖の先の人にも届かせている |
| *"FOSS licenses are direct from the copyright owner to the ultimate licensee."*（GPLv3 §10 を引いて）、*"IOW, sublicensing hurts. It doesn't help anyone except an intermediary distributor who can distribute commercial software with hidden FOSS components."* | Lawrence Rosen 氏 2014-09-11 | **有利な面。** ACD の §4.6 は *"Section 4.5 does not cut Your recipients off from this Dedication: a person who exercises a permission granted here is You in their own right (Section 1.6)"*（1.4 草案）と書き、Rosen 氏の言う「直接の許諾」を本文で持つ。中間の配布者が条件を足しても *"they do not narrow what the Dedicator has already given"*。**不利な面。** 直接の許諾を持つなら、§4.1 の *"sublicensable"* は何をしているのか、という問いが立つ |
| *"Why do you want me to allow you (a distributor) to sublicense my work given that I've already directly granted you (and everyone downstream) all 17 U.S.C. 106 rights? Remember, as Pam Chestek noted, I'd be giving up privity for this, so you should make a better case than "I want it.""* | Rosen 氏 2014-09-12 | **B3 の問い。** ACD は直接の許諾（1.4 草案の §1.6・§4.6）と再許諾（§4.1）の両方を持つ。MIT と Apache-2.0 も *"sublicense"* を許諾の語に持つので、語そのものは承認済みの慣行の内に在る。だが Rosen 氏の基準では、両方を持つ理由を言えなければならない。ACD の側の答えは「直接の許諾が届くかが法域で問われる場合に、再許諾の鎖が予備になる」だが、本文にもドシエにもこの理由は書かれていない |
| *"I agree completely that it is not in the best interest of FOSS projects to encourage or allow sublicensing, which I believe is why the GPL took the position that it is a direct license."* | Chestek 氏 2014-09-12 | 2014 年の Chestek 氏は再許諾を勧めない側に立つ。ただし文脈は条件や約束を持つライセンスで、守らせるものの無い ACD では、再許諾で失う privity の費用は Dedicator の側に生じない |

**読み。** 2014 年の 2 人は、再許諾の害を「許諾者が下流の受け手に約束を守らせられなくなる」ことと「中間の配布者が FOSS の部品を隠せる」ことに置いた。ACD は受け手に何も守らせないので前者の害は生じず、後者は §4.6（受け手の受け手も Dedicator から直接受け取り、足された条件は Dedicator が与えたものを狭めない）が塞ぐ。

**逆側。** 直接の許諾と再許諾を両方持つことの理由を、ACD は書いていない。Rosen 氏の「"I want it" より良い理由を」に、本文もドシエも今は答えられない。語を消すと MIT・Apache-2.0 と並ぶ慣行から外れ、残すなら理由を逐条リファレンスに 1 行書くのが安い。どちらにするかは本文の担当（portfolio-1c）へ渡した。

**この節が establish しないこと。** この会話の提案が何で、どう決着したかは、この節では読んでいない（決める側の通に絞った）。

## 1.209 読めなければ適合しないと推定する、法律家への相談を提出の要件にしない、長い語は効くために要る —— Moritz30（2016）（2026-11-15）

"License submission for approval for Moritz30-Projects Open Source License Version 1"（`license-review` 2016-06・21 通・決める側の通に絞って読んだ・`rounds/2016-06-license-review-moritz30-unclear-means-nonconformant-observed.txt` に 6 通）。census の論点の順位（B1・B2・B3）から読んだ。単独の作者が出した新しいライセンスで、委員会の 3 人がその日のうちに退ける向きで書いた。ACD と同じ「単独の非法律家の提出」の 10 年前の先例である。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"It is not really possible to assess as-is, other than to conservatively assume that it's not OSD-conformant."* | Richard Fontana 氏 2016-06-07 | **不利な面（B3・B13）。** Fontana 氏は Moritz30 を提出時の形では評価できず、保守的に見れば不適合と仮定するほかないと述べた。長さだけから不適合を推定する規則を示した発言ではない。2026 年の理事会が Project Tick を *"ambiguities in drafting make it impossible to determine whether or not it complies with the OSD"* で否決した（§1.205）のと同じ基準が、10 年前に既に在った。ACD の長さは、この推定を招く方向に働きうる |
| *"this is a public license and its submission to OSI indicates a potential widespread adoption, even totally detached from the use made by the original author of the license. Therefore it needs to be sufficiently clear and suitable to stand-alone interpretation"* | Carlo Piana 氏 2016-06-07 | 公開のライセンスは作者の意図から離れて単独で読めなければならない。ACD の理由（§6.5 など）を本文の中に書く作りは、作者の外の読み手に意図を渡す工夫だが、理由の文が増えるほど長さ（B3）が増える |
| *"I am reluctant to make it a required or expected piece of information for a license submission though (as it comes close to a requirement that a lawyer have been consulted, which is something that has been suggested in the past but which I consider a bad idea)."* | Fontana 氏 2016-06-07 | **有利な面（B1）。** 法律家に相談したかを提出の要件にすることを、当時の委員長に近い立場の人が「悪い考え」とした。2024 年の Chestek 氏の *"not a blocker"* と同じ向きの、より古い文である |
| *"Q: What expertise did you make use of when drafting this license?  Did you receive advice from an attorney or other licensing expert?"* | Josh Berkus 氏 2016-06-07 | Berkus 氏の文案は、起草時に用いた専門性を尋ね、続けて弁護士または他のライセンス専門家から助言を受けたかを尋ねる。回答では起草への関与と外部からの助言を分けて示せる。ACD の答え（AI が起草し、人間が設計し、法律家は読んでいない・`submission.md`）は、この問いにそのまま当てられる |
| *"some of us (like me) prefer to reject 98% of proposed licenses."*、*"license-review is NOT the place to get such advice"* | Berkus 氏 2016-06-07 | **不利な面（B10）。** Berkus 氏が “prefer” と述べたのは自身を含む一部の参加者の選好である。新規ライセンスに厳しい姿勢を示す材料だが、審査結果を集計した却下率でも ACD の承認確率でもない。ACD にとっては、少なくとも 1 人の審査者が新規のライセンスを退ける側から読み始める、という不利な材料として残る（§1.202 の Perens 氏の「毎月の誤解」と同じ向き） |
| *"you haven't shown that you have licensing needs which are not satisfied by existing licenses."*、*"the reason why real licenses are "wordy" is that certain language is required for the licenses to be effective."* | Berkus 氏 2016-06-08 | 前者は B10 の問い。後者は **B3 の有利な面** で、長いこと自体は欠陥ではなく、効くために要る語があるという見方である。ただし Berkus 氏はそれを「専門家の助けが要る」理由として書いた |

**読み。** 2016 年の 3 人は、単独の作者のライセンスを 3 つの基準で退けた。読めなければ適合しないと推定する（Fontana 氏）、作者から離れて単独で読めること（Piana 氏）、既存のライセンスで足りないことを示すこと（Berkus 氏）である。法律家への相談そのものは要件にしなかった（Fontana 氏）。ACD は 3 つ目を `REVIEWERS.md` の "In one screen" で示し、1 つ目と 2 つ目は本文の明確さの問題として、portfolio-1c の試作と portfolio-50 の整合監査が見ている。

**逆側。** Berkus 氏の「長いのは効くため」は、ACD の 4,896 語を正当化する文として引きたくなるが、同じ通で氏は専門家の起草をその条件にしている。ACD が長さの理由を「効くため」と言えるのは、効くことを法律家が確かめた場合で、ACD はそれを持たない（B1）。また、2016 年の提出は英語の不自然さで読めなかった。ACD の英語は AI が書いたもので、2025 年の Berkus 氏は別の提出に「英語を母語とする編集者に見せよ」と書いている（§1.210）。

**この節が establish しないこと。** この提出の帰結（取り下げか否決か）は、この節では確かめていない。2016 年の Fontana 氏の役職は、この通からは確かめていない（opensource.org のアドレスから書いている）。

## 1.210 機械学習の条項には AI を作る実務家の読みを、英語は母語の編集者に —— ModelGo Attribution-OpenSource への Berkus 氏の所見（2025）（2026-11-15）

"ModelGo Attribution-OpenSource License, Version 2.0"（`license-review` 2025-02）への Josh Berkus 氏の 2025-02-25 の 1 通（`rounds/2025-02-license-review-modelgo-berkus-practitioner-review-observed.txt` に全文）。portfolio-30 が register の照合で見つけ、ドシエに未記録だった（`license-review` 側の ModelGo の会話は、census を作る前からドシエが多く引いていたので候補の母数の外に在る）。ModelGo の審査の帰結は §1.159 が扱う。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"This is non-attorney commentary, as I am not a lawyer"*、*"while I am an AI/ML user I am not an AI/ML system developer, and we probably need some feedback from someone with that expertise."*、*"I'd like someone who works in-depth on building AI systems to comment on the following clauses to see if they are likely to be sufficiently clear and effective"* | Josh Berkus 氏 2025-02-25 | **不利な面（B1 の隣・新しい種類）。** 機械学習を扱う条項について、決める側の 1 人が法律家とは別に「AI を作る実務家」の読みを求めた。ACD の §1.7・§6・§8.4 はまさにその種類の条項である。ドシエの試作（T30〜T33 など）は AI が複数の立場を演じた読みで、人間の実務家の読みではない。依頼の焦点は、システム構築経験のある人が条項を実務に照らして読めるかである。この通は、ACD のレビューを引き受ける実務家の人数や、法律家との依頼難度の差を示していない。**有利な面**: 求められたのは法律家の資格ではなく、システムを作る経験からの読みである |
| *"Before these licenses are final, you should have an editor who is a native English speaker review them as there are many typos and grammatical issues."* | Berkus 氏 2025-02-25 | B13。ACD の英語は AI が書いており、母語話者の編集者は読んでいない。この助言は、提出された文に複数の誤字・文法上の問題を見つけたうえでのものだった。ACD の機械的な検査だけでは慣用や意味の明瞭さの編集レビューを済ませたことにはならない。一方、この発言は ACD 本文の誤りを指摘したものではない |
| 2.3.a.i の "all applicable laws" の条を *"wholly unnecessary, and are debatably a minor OSD violation"*、7.1 の準拠法（Singapore）を *"probably a violation of OSD5"* | Berkus 氏 2025-02-25 | **有利な面。** ACD は法令遵守の条を持たず、準拠法を名指さない（1.4 草案の §15.3 *"This Dedication specifies no governing law and no forum."*・1.0 では §15.7。2023 年の理事会の方針と同じ）。出力に「AI 生成を含みうる」の通知を求める 2.4.b を *"a pretty novel notice requirement, with no parallel in accepted non-AI licenses"* と呼んだが、ACD は出力に何も課さない（§6.4） |
| 2.1.a *"What does it mean for a license to be "non-transferable and sublicensable"?"*、2.5.b は *"make it clear that you can refer to the Licensor's trademark in order to identify the software"* | Berkus 氏 2025-02-25 | ACD の §4.1 と §8.1 は *"sublicensable, and transferable"* で、この矛盾を持たない（§1.208 の再許諾の理由の問いは別に残る）。ACD の §11 は名前を作品の識別に使うことを妨げない |

**読み。** 2025 年の Berkus 氏は、自分が法律家でも AI の開発者でもないと明示した上で、2 種類の外の読み手を求めた。AI を作る実務家と、英語を母語とする編集者である。どちらも法律家のレビュー（B1）より得やすく、ACD の弱点（機械学習の条項の明確さ、AI が書いた英語）に直接当たる。

**逆側。** 実務家や編集者の読みは、法律家のレビューの代わりにならない（Berkus 氏も「これは法律家の所見ではない」と断っている）。また、外の読み手を得る行為は人間が行うもので、AI が依頼の文を書いて送れば B14 に当たる。得られた読みを記録するときも、誰がどの条をどう読んだかを、AI の試作と混ぜずに分けて書く必要がある。

**この節から出た作業。** 「AI を作る実務家に §1.7・§6・§8.4 を読んでもらう」「英語を母語とする編集者に本文を読んでもらう」を、法律家のレビューと別の項目として register に足す（portfolio-30）。どちらも依頼の行為はオーナーのもので、AI は依頼の文を完成品として出さない。

**この節が establish しないこと。** Berkus 氏の求めは ModelGo への 1 通で、委員会の要件ではない。ModelGo がその後どの読み手を得たかは、この節では確かめていない。

## 1.211 ソフトウェアでないものに及ぶライセンスを「ソフトウェアなら受け入れられるか」だけで量らない、反訴の終了は比例的に —— OpenMDW の審査（2026-08）（2026-11-15）

"For Approval: OpenMDW License Agreement, versions 1.1"（`license-review` 2026-08・`rounds/2026-08-license-review-openmdw-antisuit-and-non-software-observed.txt` に 3 通。Fontana 氏の 2026-08-29 の 2 通はアーカイブの月を引く）。OpenMDW はモデルと関連する成果物（データ、文書、ソフトウェア）をまとめて覆うライセンスで、審査は 2026-08〜09 に続いた。Fontana 氏の「防御的な終了は OSD 9 の制限になりうる」はドシエに既出（`against.md` #46）で、この節はそれに答えた通のうち、ドシエと語の重なりが 1 つも無かった通を読んだ（2024〜2026 年の `license-review` の決める側の通を 8 語連鎖で照合して見つけた 74 通の一部）。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"We cannot ignore that the license, even if applied to software, would have a direct legal/licensing impact on related material *outside* what we consider "software"."*、*"Therefore we cannot just pretend such a license is a pure software one and approve it on that basis alone."*、*"I am really wary of porting the same reasoning we apply to software to an entirely new and broader category of artifacts."*、*"one thing is clear to me: we cannot just simply apply the "would this be acceptable for software" test."* | Carlo Piana 氏 2026-08-31（委員会や理事会の判断ではなく暫定の立場と明記） | **不利な面（B15・重い）。** B15 は、2021 年の委員会の基準（*"written such that they can be used for software"*）を ACD が文面で満たすことを有利な面にしている。2026 年の委員の 1 人は、ソフトウェアでないものに直接効くライセンスを「ソフトウェアなら受け入れられるか」だけで量れないと書いた。ACD の作品の定義（1.0 の §1.2・1.4 草案の §1.3）は *"data, metadata, audiovisual material"* を名指す。ACD は何も制限しないので、Piana 氏が問題にした「制限の効き方がソフトウェアの外へ及ぶ」形は持たないが、「ソフトウェアの基準で量ってよいか」という問いそのものは ACD にも当たる |
| *"Given that OpenMDW is designed to be applied to software as well as other kinds of "Model Materials", and I suppose given the approach to licensing taken by the OSI in the OSAID … I think the submission to OSI is completely appropriate, FWIW."* | Richard Fontana 氏 2026-08-16 | **有利な面（B15・Piana 氏の文の逆側）。** Fontana 氏は OpenMDW がソフトウェアにも適用される設計と OSAID の扱いを踏まえ、この提出を適切とみる個人の意見を述べた。ソフトウェアとモデル素材を覆うライセンスを一律に受理・承認するとの委員会判断ではない。Piana 氏が問うたのは量る基準で、審査の対象になること自体ではない |
| *"How do you know what the "covered work" is?"*、OpenMDW の公開リポジトリに *"There is no copyright or license notice"* のスクリプトが含まれていた例（2026-08-29） | Fontana 氏 2026-08-16・2026-08-29 | **有利な面。** 1.4 草案の §16.2 は、Dedicator が置いた通知がどの素材に及ぶかを、通知の語・ファイル内のコメントの位置・他の素材を指すファイル名・区切りの印で決め、何も特定しなければ通知が付いている素材に及ぶと書く。§2.6 は除外した素材を機械が読める形で示すと約束する。「何が覆われているか」の問いに本文が答える作りで、OpenMDW の審査で問われた形の空白を持たない |
| *"while a litigation retaliation clause has in the past been considered by and large both compliant and ethical, IMVHO the retaliation must be proportionate; therefore it should not transform into a more or less general waiver of one's right to the licensor as a price to become a licensee."* | Piana 氏 2026-08-31 | **有利な面（against #46 の逆側）。** ACD は反訴による終了を持たない（§10.4）。比例性を問われる条が無い |
| *"Before LLMs and the Anthropic suit, a copyright antisuit provision would not have been controversial. If someone had added a clause identical to this to a license submitted 10 years ago, this forum would probably have approved it without much argument"*、*"If I was the open source developer of a new model, I would not want someone facing me in a copyright lawsuit to be able to use the model I created, for free, while suing me."* | Josh Berkus 氏 2026-08-28 | **不利な面（against #46 の側）。** Berkus 氏は、自分がモデル開発者なら、自分を著作権侵害で訴える相手にモデルを無償で使わせたくないと述べた。想定したのは訴えを受ける場面で、手続上の反訴に限った発言ではない。ACD はモデルの作者を守るこの道具を持たず、`against.md` #46 の「訴えても許諾を全部持ち続ける」費用はそのまま残る。Fontana 氏（OSD 9）と Berkus 氏（公平）で決める側の読みが割れており、ACD の「終了なし」はどちらの読みでも OSD の問題を生まないが、モデルの作者にとっての魅力（B2）では Berkus 氏の側の費用を払う |

**読み。** 2026 年 8 月の OpenMDW の審査で、委員会は 2 つの問いに分かれた（ソフトウェアとそれ以外にまたがるライセンスが審査の対象であること自体は、Fontana 氏が「完全に適切」とした）。反訴による終了の範囲（Fontana 氏・Piana 氏は狭めたい、Berkus 氏は公平と見る）と、ソフトウェアでないものに及ぶライセンスをどの基準で量るか（Piana 氏）である。ACD は前者を持たないので審査の負担を生まない。後者は ACD にも当たる。

**逆側。** Piana 氏の文の対象は、ソフトウェアでないものに**制限が**及ぶライセンスだった。ACD はソフトウェアにもソフトウェアでないものにも何も制限しないので、「ソフトウェアの基準で量れない」理由（制限の効き方が違う）は ACD では弱い。それでも、ソフトウェアでないものを名指すこと自体が「純粋なソフトウェアのライセンスではない」と読まれる入口になる（B15）。名指しを外せば Piana 氏の問いは立ちにくくなるが、機械学習の素材（データ）を明示する ACD の目的（§6.5）と引き換えになる。

**この節から出た作業。** B15 の有利な面（2021 年の基準を文面で満たす）の隣に、Piana 氏 2026-08-31 の「ソフトウェアなら受け入れられるか、だけでは量れない」を置く（portfolio-30）。against #46 の逆側に Piana 氏の比例性、側に Berkus 氏の「10 年前なら議論なく承認された」を足す（portfolio-30）。

**この節が establish しないこと。** Piana 氏は暫定の立場と明記している。OpenMDW の審査の帰結は、取得時点で公表されていない（`board-decisions.md`）。

## 1.212 ドシエが一度も引いていなかった 2024〜2026 年の決める側の通から 5 点 —— 前例を論拠にしない、精確な語は品質の問題、AI 生成の表示はファイル単位で、完全な許諾は全法域の動詞を持つ（2026-11-15）

2024〜2026 年の `license-review` の決める側の通を 8 語連鎖でドシエに照合し、重なりが 1 つも無かった 74 通のうち、OpenMDW（§1.211）と ModelGo（§1.210）の外で ACD に当たる 6 通を読んだ（`rounds/2024-to-2026-license-review-unquoted-decider-messages-observed.txt`）。4 つの別の提出に付いた通で、提出そのものの帰結はこの節では扱わない。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"Please never use the "but license x does the same" argument. If there was a mistake in approving one license, this does not mean the same mistake must be repeated over and over."* | Carlo Piana 氏 2024-09-06（ADVPL 1.0・個人の立場） | **不利な面（提出の書き方）。** ACD の入口（`REVIEWERS.md` の "What the record already says in its favour"）と `submission-reference.md` は、承認済みのライセンスが同じことをしている、という形の論拠を多く使う。入口は *"Approval of a license with the same or similar terms in the past does not bind the OSI"* を先に引いているが、Piana 氏の文は論拠の形そのものを退ける。前例は「OSD の読み」を示す材料として出し、「だから承認せよ」の形にしない書き分けが要る |
| *"I think this submission does not fully comply with the submission guidelines. I doubt a lawyer has laid their eyes on this text and I can't find any such indication."* | Piana 氏 2024-09-05（同） | **不利な面（B1）。** 3 か月後の 2024-12-18 に Piana 氏は法律家のレビューを要件と書いた文を *"bad choice of words"* として撤回している（`REVIEWERS.md` の "Legal review" の行）。この 9 月の文はその前の、同じ人の読みである。この通から確認できるのは、Piana 氏が当時の ADVPL 提出に法律家の確認を示す記載を探し、見つけられなかったことまでである。後の撤回後も審査者が同じ順序で確認するかは、この通では分からない |
| *"It would be worth reminding that use of appropriate and precise wording is a quality issue that can be taken into account"*、*"it is imperative that freedom of expression recedes in front of strict conditions or covenants (?) that can be parsed and described in an algorithm"* | Piana 氏 2025-12-10（CingXaero） | 両面。語の精確さは品質として量られうる（B3・B13 の不利な面）。Piana 氏がアルゴリズムで記述できる明確さを求めた対象は条件や約束である。ACD §6.5 の *"a permission that an automated system cannot determine is … no permission at all"* は学習の許諾を判定できることを扱う。対象が異なるため、§10.1 が受領者に条件を課さないことだけでは、Dedicator の約束も同じように解析できるとはいえない。ただし、受領者に課す条件がそもそも無い（§10.1）ので、この求めのうち条件の側には当たる文が無い（有利） |
| *"For any substantial project which has a history of development, there is going to be a mix, including: files that are wholly AI-generated, files which are AI-assisted, files which were written by humans"*、*"if you want to copy a single module from this project, you don't know what copyright applies."* | Josh Berkus 氏 2026-03-13・2026-03-15（AI-MIT） | **有利な面（§9）。** 理事の 1 人は、AI 生成か否かをプロジェクト全体で 1 度だけ述べる形では、部分を写す人がどの権利が当たるか分からないと書いた。1.4 草案の §9.3 は *"You are not required to determine which parts of the Work are Machine-Generated Material. No permission granted here depends on that question"* と書き、生成方法を判定せずに ACD が与える許諾を利用できる。一方、単独のモジュールに第三者の権利が含まれるかという問いは残る。§9.3 の文が扱うのは、この献呈による許諾である |
| *"IMHO if you want to write a "perfect" license grant you'd include all the verbs in Berne, and USA (C) law, and perhaps the EU (C) directive, and you'd do the same for patent rights as well"*、*"I'm not sure there is any license that does that"* | McCoy Smith 氏 2025-01-22（Mulan Public License v2） | **有利な面（B10 の (iii)）。** 1.4 草案の §4.2 は *"publicly display, publicly perform"*（米国法）、*"communicate to the public"*（EU 指令）、*"lend, rent"*（貸与の権利）を並べ、§7.2 は EU のデータベース権の *"extract and re-utilise"* を、§8.1 は特許の *"make, have made, use, offer to sell, sell, import"* の系統の動詞を持つ。Smith 氏の「完全な許諾」の形に近い。ただし全動詞を網羅したかは我々が数えておらず、網羅していると書けない |

**読み。** ドシエが引いていなかった最近の通は、ACD の 2 つの性質（AI 生成かを問わないこと、複数の法域の動詞を並べること）を有利な側で支え、提出の書き方（前例を論拠にしない）と B1 の最初の印象（法律家の目が通ったかを探す）に不利な材料を足した。

**逆側。** 前例を論拠にするなという Piana 氏の文は、ACD のドシエの作り方の中心に当たる。ドシエは承認済みのライセンスとの比較で差（B10）を示すので、比較そのものはやめられない。やめるべきは「同じだから承認せよ」の推論で、ドシエの入口の表がその形に読まれないかを、portfolio-50 の整合監査で見る必要がある。§4.2 の動詞の網羅は、長さ（B3）を増やす側の理由でもある。

**この節から出た作業。** `REVIEWERS.md` の "What the record already says in its favour" の表が「同じだから承認せよ」と読まれないかの確認（portfolio-50）。§4.2・§7.2・§8.1 の動詞を Berne・米国法・EU 指令の動詞と突き合わせる表（Smith 氏の「完全な許諾」の測定）は、作れば B10 の (iii) を数で言えるが、未着手。

**この節が establish しないこと。** 4 つの提出の帰結は扱わない（AI-MIT は 2026-03-19 に取り下げ・`AS-OF.md`）。Piana 氏の 2024-09 の 2 通は個人の立場と明記されている。

## 1.213 著作権の範囲だけのライセンスを「オープンソース」とするのは滑りやすい坂、パブリックドメインの効果を論じるのは時間の無駄 —— "CC0 incompliant with OSD on patents"（2012）（2026-11-15）

"CC0 incompliant with OSD on patents, [was: MXM compared to CC0]"（`license-review` と `license-discuss` に同時に送られた 2012-03 の会話・94 通・決める側の通に絞って読んだ・`rounds/2012-03-license-review-cc0-incompliant-patents-observed.txt` に 5 通）。`review-precedents.md` §1.138 は CC0 の審査の本体として 4 本を読んだが、この会話はその 4 本に入っておらず、決める側の未引用の通が 26 通在った（portfolio-9b が census に足した通単位の面で見つけた）。CC0 の §4(a)（特許を許諾しない）が OSD に適合するかを論じた、ACD の §8 に最も近い議論である。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"I submit that if we start saying that a license that limits its scope to the copyright domain would qualify as "open source", then we will go down a very slippery slope, special purpose or not"* | Carlo Piana 氏 2012-03-06（今の委員） | **有利な面（§8・B10）。** 著作権だけに範囲を限るライセンスをオープンソースと呼ぶことに、今の委員が 14 年前に反対している。公表版 ACD-1.4 の §8.1 と §8.4 は対象行為について特許を許諾する。§8.3 は、その行為について両条が及ぶ請求項を留保しないと定める。Piana 氏の発言から、これらの許諾の範囲が十分かまでは判断できない。ただし、CC0 が特許を留保した点（Piana 氏の反対の的）には、ACD は当たらない（2026-12-04: 旧文がこの行で §8.3 の語として引いていた *"A dedication that gives away copyright while withholding patent rights leaves the recipient exposed"* は、ACD-1.0〜1.3 の §8.3 の第 3 文で、1.4 で外された（errata E85・T71）。旧文は 1.0 の語として正しく、別の AI の PR 7416 はこの行を 1.4 の語へ置き換えた。採掘は同じ日に「どの本文にも無い」と書いたが、1.0 の本文で行をまたいで折り返された文を 1 行ずつの grep で見落とした誤りだった） |
| *"We can spend a large amount of time discussing the legal effects of a public domain copyright dedication. I think that would be a waste of our time."*、*"This isn't a law school exam, folks!"*、引いた判例では *"the courts actually ruled *in these cases* that there was no effective public domain dedication! So the courts resorted to analyzing contracts and licenses!"* | Lawrence Rosen 氏 2012-03-08 | **有利な面（B4・§4.4）。** Rosen 氏は CC0 の討議で放棄の効力に時間を費やすことに反対し、自分が挙げた事件では裁判所が有効な放棄を認めず契約・許諾を検討したと説明した。他の事件でも同じ順序で判断されるとまでは述べていない。ACD の §4.4 は §4 の許諾を §3 から独立させ、*"You are not required to determine whether Section 3 is effective in any jurisdiction"* と書く。放棄の効果を審査者が論じなくても、許諾が立つ作りである |
| *"Rights gained under the Copyright Law … may be abandoned. Abandonment of such rights, however, must be manifested by some overt act"*（Hampton v. Paramount を引いて・`rounds/2012-03-license-review-cc0-incompliant-patents-observed.txt`）、*"it takes the equivalent of a manifest license to do so"* | Rosen 氏 2012-03-08 | 放棄には明白な行為が要る。ACD の §3 は放棄を明示し、§16 は適用を通知で示す。§3 は意思表示の文面を示す。個別の作品について権利者がその文面を採用したかは、§16 に従った通知など、その作品の事実を確かめる必要がある。放棄の効力は法域にもよる（`ACD-1.0.jurisdictions.md`） |
| *"DiBona called for it to be explicit in licenses going forward, I agree."* | Bruce Perens 氏 2012-03-08 | 特許を明示すべきだという DiBona 氏の求め（`board-decisions.md` §6(3) の議事録）に、Perens 氏も同意している。ACD §8 は対象請求項と対象行為を明記する点で比較できる。特許の扱いを明示せよという合意だけから、すべてのライセンスに同じ範囲の特許許諾を求めたとはいえない。ACD が特許の扱いを明示する点は、この合意の向きに沿う（有利） |
| *"Of course I know that OSI has accepted some absolutely horrid licenses. Some of which never had the benefit of the work of an attorney before they were approved. I've hardly been quiet in my opposition to that."* | Perens 氏 2012-03-09 | **不利な面（B1）。** Perens 氏は過去に承認された一部のライセンスを批判し、その一部には承認前に法律家が関与する機会もなかったと書く。引用は、法律家の関与の有無だけで各ライセンスの質を判定していない。§1.205 の 2026 年の文と同じ人の、14 年前の同じ向きの文である |

**読み。** 2012 年の CC0 の議論で、後に委員になる Piana 氏は著作権だけのライセンスに反対し、Rosen 氏は放棄の効果を論じるのは無駄でライセンスが読まれると書いた。ACD は特許を許諾し（§8）、放棄と独立に許諾を立てる（§4.4）ので、2 人の文の両方に合う。

この会話で論じられた特許の除外と放棄の効力は、ACD では別々の条に対応する。会話は撤回後に行われており、この記録を根拠に両者を撤回の理由とは認定できない。

**逆側。** Rosen 氏の「放棄の効果を論じるのは時間の無駄」は、CC0 を承認すべきだという文脈で書かれた（*"Should we approve the widely-admired CC0 license despite its known disadvantages"*）。それでも CC0 は承認されなかった。審査者が放棄の効果を論じないことは、承認を保証しない。また、Piana 氏の「滑りやすい坂」は特許を含むことを求めるが、ACD の §8.4 のように作品の外（モデルと出力）まで特許を及ぼす形を支持する文ではない（B7・B10）。

**この節が establish しないこと。** この会話は CC0 の撤回（2012-02-24）の後に続いたもので、CC0 の審査の帰結を変えていない（Nelson 氏 2012-03-10 *"We're not reviewing a license anymore since CC0 has been withdrawn"*）。Piana 氏の 2012 年の役職は、この通からは確かめていない。

## 1.214 法律の論点では法律家の声が数えられ、非法律家の法的な議論は数えられない —— Unlicense の承認の議論（2020）（2026-11-15）

"veto against Unlicence" / "veto against Unlicense"（`license-review` 2020-04〜06・決める側の未引用の通 13 通のうち 4 通・`rounds/2020-05-to-06-license-review-unlicense-attorneys-cleared-observed.txt`）。`against.md` #270 は委員会の理由書（*"The lawyers who opined on the issue, both US and non-US, agreed"*）を引くが、その理由書の前に list で決める側が何を数えていたかは引いていなかった。Unlicense は ACD が依拠する「献呈 + 許諾」型の唯一の承認先例である（#87）。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"We're considering accepting the Unlicense on the basis that more than one attorney has said that they have no objections to it, and no attorney has objected. Despite the enthusiasm of your arguments, you are not an attorney, yet your arguments rest on legal grounds."* | Josh Berkus 氏 2020-05-13 | **不利な面（B1・B13・重い）。** 法律の論点（放棄が法域で効くか）について、決める側は法律家の声を数え、非法律家の法的な議論は承認を止める根拠として扱わなかった。Berkus 氏はこの反対者に法律家の意見を求めた。ACD の法域別資料や法律家への質問集は外部の法律意見とは区別して提出できるが、この応答から提出者の分析を一律に排除する規則や、すべての反対者に法律家を立てる義務は導けない。それでも、この応答の扱いに従えば、ACD のドシエの法的な読み（AI が書き人間が設計した、法律家でない者の議論）は、法の論点で重く数えられにくい側に入る（不利） |
| *"The Unlicense is already in wide use, as opposed to proposed but new licenses"* | Berkus 氏 2020-05-16 | **不利な面（B2）。** 承認を支えた事情の 1 つに、既に広く使われていることがあった。ACD は新しい提案で、使用はこのリポジトリ 1 件である |
| *"These risks also exist for other open source licenses and this doesn't look quantitatively different, or so high that we can't say that the document does a reasonably good job of ensuring software freedom."*、*"Here we have a very clear statement from the copyright owner that they have no intention of exercising copyright rights in the work."* | Pamela Chestek 氏 2020-05-17 | **有利な面（B4）。** Chestek 氏は Unlicense のリスクを他のライセンスと比較し、その程度ならソフトウェアの自由を合理的に確保できると評価した。量的な差の有無だけを承認の基準にした発言ではない。同氏は権利者が権利を行使しない意思を明示した点も挙げている。ACD は §3 で放棄し、§4 で許諾し、§2.2 と §10.4 で撤回も終了もしないと述べる。これらは ACD の意思表示を確認する箇所であり、Chestek 氏は両文書の明確さを比較していない |
| *"The developer side of this list was always OK with the unlicense, I think. It got blocked because the attorneys said it wouldn't fly with international law."* | Berkus 氏 2020-06-02（10 年前の最初の提出について） | Berkus 氏は初回の議論を振り返り、開発者側はおおむね賛成で、国際的な効力について法律家から異論が出たと記憶していた。この回顧は、2020 年の承認理由を尽くすものでも、承認の決定権を法律家に委ねた記録でもない。それでも、放棄の国際的な効力の論点で異論を出したのが法律家だったことは、ACD の §3（放棄）の国際的な効力にも同じ種類の声が向けられうることを示す（不利・B4・B1） |

**読み。** Unlicense の承認は、法律家が反対しなかったことと、既に広く使われていたことに支えられた（Berkus 氏）。Chestek 氏は危険が他のライセンスと量的に違わないことを基準にした。ACD はこの先例に依拠するが、承認を支えた 2 つの事情（法律家の声・広い使用）をどちらも持たない。意思表示について ACD と対照できるのは、権利者が何を放棄し何を許諾するかを本文で確認できる点である。

**逆側。** Berkus 氏の文は、反対者が非法律家の法的な議論で承認を止めようとした場面のもので、提出者の側の非法律家の議論を退ける文ではない。2020 年には反対する法律家がいなかったので、提出の側に法律家の声が要るかは問われていない。ACD の場合も、法律家が反対しなければ同じ構図になりうる。だが、法律家が誰も意見を述べない場合（沈黙）の扱いはこの会話から分からない。Unlicense には複数の法律家が自分から意見を述べた。

**この節が establish しないこと。** 委員会の理由書の結論は `against.md` #270 と `AS-OF.md` が持つ。Unlicense は「legacy」として承認された（#87）ので、新しいライセンスの承認の基準とは重さが違う。

## 1.215 元の licensor と貢献者を分けて扱うことは OSD 5 に触れうる、改変物を頒布する語はどこに在るか —— Orivex Syscall Note License への Piana 氏の所見（2025）（2026-11-15）

"Submission of Orivex Syscall Note License (OSN-1.0) for OSI Approval"（`license-review` 2025-10）への Carlo Piana 氏の 2025-10-21 の 1 通（`rounds/2025-10-license-review-orivex-licensor-contributor-observed.txt`）。2024〜2026 年の決める側の未引用の通の 1 つで、条ごとの所見が ACD の定義と許諾の作りにそのまま当たる。提出そのものの帰結はこの節では扱わない。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"I firstly note a potential ambiguity on who is the Licensor."*、元の licensor と貢献者を分けたことが *"creates an unacceptable, in my view, discrimination between Licensor and Contributor"*、*"This alone discriminates different classes of copyright holders and I consider it potentially against #5."* | Carlo Piana 氏 2025-10-21 | **有利な面。** 1.4 草案の §1.4（1.0 では §1.3）は Dedicator を *"each person or entity applying this Dedication to the Work"* と定め、複数のときは *"this Dedication operates severally as to each"* と書く。公表版 §2.6 では、提出時に別段の意思を示さなければ貢献者はその貢献について Dedicator になる（1.4 の語は *"the person making it becomes a Dedicator as to that Contribution"*）。別段の意思が示された素材や §1.9 の除外素材を作品に含める Dedicator が、その素材を識別する。比較の要点は、この責任が原作者という身分でなく素材を含める行為に結び付く点である。名を持つ特別な立場は §16.5 の Steward だけで、それは本文の名前の規律（文書としての扱い）に限られ、作品の権利には及ばない（§16.6） |
| *"It would be nice if submitters already decided to use placeholders instead of their name, or, better, to avoid placing the original licensor in a more favorable position than others"* | Piana 氏 2025-10-21 | **有利な面。** ACD の本文は固有名を持たず（`REVIEWERS.md` の "Anyone can adopt it"）、元の Dedicator を有利に置く条も無い |
| *"I am strongly in disfavor not only of any choice of law … but also with any jurisdiction clause."* | Piana 氏 2025-10-21 | **有利な面。** 1.4 草案の §15.3（1.0 では §15.7）は *"This Dedication specifies no governing law and no forum."* |
| *"what language exactly enables the licensor to distribute dervative works at all? The license only extends to "prepare" and "reproduce", but the right to distribute is only granted in the software"* | Piana 氏 2025-10-21 | **有利な面。** 1.4 草案の §4.2 は *"distribute, lend, rent, sell, and sublicense the Work and any adaptation of it"* と、改変物（adaptation）の頒布を同じ動詞の並びで許す |

**読み。** 2025 年の委員の 1 人が単独の提出に当てた条ごとの点検は、(1) 誰が licensor かの曖昧さと、licensor と貢献者の扱いの差（OSD 5）、(2) 固有名と licensor の有利な位置、(3) 準拠法と裁判地、(4) 改変物を頒布する語の有無、だった。ACD はこの 4 点のどれにも当たらない作りである。

**逆側。** 4 点に当たらないことは、Piana 氏が同じ通で挙げなかった点に当たらないことを意味しない。また、ACD の §2.6 は貢献の扱いをライセンスの本文に入れており、2024 年の Berkus 氏は別の提出に *"This is a strange clause … Shouldn't it be part of the project's Contributing Guide?"* と書いている（Berkeley Artistic License・2024-10-07）。§2.6 は *"Whether the Dedicator asks a contributor for anything else is a matter of project governance and is not addressed here"* と線を引くが、貢献の条そのものがライセンスの外の事柄と読まれる余地はある。

**この節が establish しないこと。** Orivex の審査の帰結、Berkeley Artistic License の帰結は扱わない。Piana 氏の所見は 1 人の委員のもので、委員会の判断ではない。

## 1.216 写しからライセンスを剥がせることは方針の問いか —— Free Public License（今の 0BSD）の審査（2015）（2026-11-15）

"Approval Request: Free Public License 1.0.0"（`license-review` 2015-08〜09・`rounds/2015-08-to-09-license-review-fpl-license-stripping-observed.txt` に 5 通）。このライセンスは 2015 年に承認され、今は 0BSD と呼ばれる。ACD の入口は 0BSD の承認を *"a license with no conditions"*、*"Cannot be argued to violate OSD"*（理事会の議事録 2015-10-14）として引くが、承認の前に list で「下流の写しからライセンスを剥がせること」が方針の問いとして出ていたことは、ドシエに一度も出ていなかった（"license-stripping" の語で 0 件）。1.4 草案の §10.2 は *"You need not … reproduce any notice … retain this file, or inform anyone of anything"* と書き、同じ性質を持つ。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"We have had two proposals this year involving licenses which allow stripping the license from downstream copies. Given that, perhaps this concept needs to be taken up in a larger venue which can debate the legal ramifications? And possibly amend the OSD, if necessary?"*、*"I feel that the OSI board needs to make a decision, and we need to publish that decision somewhere. … But this is a major policy decision, and I don't feel equipped to make it on this mailing list."* | Josh Berkus 氏 2015-09-01・09-02 | **不利な面（当時）。** ライセンスを剥がせることを、決める側の 1 人が理事会の方針判断を要する問いとした。ACD の §10.2 はこの性質をそのまま持つ |
| *"In neither case is the license being used for a substantial body of software nor is that likely to happen in the short term were the license approved. So I don't think this is a significant enough development to justify special examination by the OSI. If CC0 (which also permits license stripping) were ever re-submitted for approval, we'd have a fairly prominent license, or license-like thing, raising this question. When CC0 was previously submitted for approval, I don't think this feature attracted any attention."* | Richard Fontana 氏 2015-09-06 | **両面。** 有利: Fontana 氏は特別な検討は要らないとし、FPL はその後承認された（0BSD・議事録 2015-10-14）。理事会が承認した対象は FPL である。不利: 氏が要らないとした理由は「広く使われていない」ことで、「広く使われるライセンスなら問いになる」とも読める。CC0 のように目立つものが出せば問いが立つ、と氏は書いている。ACD でも通知を同梱しない再配布が論点になりうる。ただし Fontana 氏が CC0 を仮定例に選んだ理由はその知名度であり、ACD が放棄と許諾を組み合わせることだけから、同じ規模の方針審議が必要とはいえない |
| *"licensed but unmarked code is permanently tainted unless the copyright owner can be found, and should never be loose in the wild."* | John Cowan 氏 2015-08-31 | **不利な面。** 印の無いコードは、著作権者が見つからない限り「汚染されている」という見方である。ACD は受け手が知らなくても許諾を持つ（§2.3 *"You need not know of this Dedication"*、§4.6）ので、印が剥がれた写しの受け手も法的には許諾を持つ。ただし、通知のない写しだけからは、誰がどの版を ACD で公開したかを確認できないことがある。上流の公開記録や権利者の確認を写しと結び付けられるかが、出所を確かめる際の論点になる。Cowan 氏の懸念は法的な許諾の有無ではなく、確かめられることに向いている |

**読み。** 0BSD の承認の前に、写しからライセンスを剥がせることは方針の問いとして挙がり（Berkus 氏）、Fontana 氏は list では広く使われていないことを理由に特別な検討を退けた。**だが同じ人が委員長として理事会へ出した 2015-10-13 の報告は、この性質への方針上の異議を中身で退けている**: *"I do not find the policy objections to the Free Public License persuasive, particularly given that no such objections were raised when CC0 was submitted. (CC0 also has no expectation of CC0-covered works bearing a copyright notice and has no notice-preservation condition.)"*、*"One could use this license with a copyright notice if one chooses."*（`rounds/2015-10-13-license-review-fontana-committee-report-fpl-observed.txt`・`board-decisions.md` の同じ報告の追記）。

理事会は翌日、FPL（現在の 0BSD）を 8 対 0 で承認した。ACD の §10.2 は同じ性質を持ち、通知保持を条件としない条項を比較する先例になる。ACD §10.2 自体についての承認判断はこの議事録にはない。0BSD は 2026 年の今、承認済みの「条件の無い 3 本」（0BSD・MIT-0・Unlicense）の 1 つである（`gap-measurements.md` の census の P0 の行）。

**逆側。** list の Fontana 氏の文（2015-09-06）だけを読めば理由は「目立たないから問わない」だが、委員会の報告は性質そのものを是認しており、この節の初版（同日）はその報告を当てずに「性質の是認ではない」と書いていた（2026-11-15 に訂正・portfolio-30 の依頼 (3) を探す中で見つけた）。残る逆側は、報告が CC0 を「同じ性質で異議が出なかった」例として引いたことで、CC0 は結局承認されていない ——性質が理由で止まったのではない（§1.138・特許）にせよ、承認の先例ではない。また Cowan 氏の「確かめられない」は、ACD の §2.3（知らなくても持つ）がむしろ強める面がある。ACD の側の答えは「印を残すことを求めないが、残すことを妨げない（§10.3 の依頼は条件でない）」で、§16.2 の識別子だけでの通知が残りやすさを助けるが、残ることを保証しない。

**この節が establish しないこと。** 2015 年のもう 1 つの提出（NCCL）の中身は読んでいない。理事会がこの問いを議事録で扱ったかは確かめていない（`board-decisions.md` の 2015-10-14 の行は承認の理由を持つ）。

## 1.217 Blue Oak の採用についての Perens 氏の評価と、公開・承認・実使用の記録（2024）（2026-11-15・2026-12-01 訂正）

"Blue OakModel License and the license reinvention dilemma"（`license-discuss` 2024-03・2 通・`rounds/2024-03-license-discuss-blue-oak-reinvention-observed.txt` に Perens 氏の 1 通）。2024〜2026 年の `license-discuss` の決める側の通のうち、ドシエと 8 語連鎖が重ならなかった通の 1 つ。Blue Oak Model License は法律家が起草した permissive で、[2019-03-06 は公開の告知](https://blueoakcouncil.org/2019/03/06/model.html)、[OSI の承認は 2024-01-19](https://opensource.org/meeting-minutes/2024-01-19) である。Perens 氏の評は承認の約 2 か月後であり、旧文の「承認の 5 年後」ではない（[OSI の掲載](https://opensource.org/license/blueoak-1.0.0)とも一致）。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"This, IMO, reoccurred with the Blue Oak Model License, intended to replace the gift-style licenses currently approved by OSI, BSD/MIT in particular. It seems that very few people cared enough to adopt it"*、*"its main effect was to increase the number of OSI-approved licenses and the combinatorial problem, rather than increase the quality of licenses that actually had significant use."* | Bruce Perens 氏 2024-03-15 | **不利な面（B2・B10・重い）。** BSD や MIT を置き換えるつもりの新しい permissive について、採用は少なく、主な影響は承認済みの数と組み合わせの問題を増やすことだった、とする氏の評価である。原文は少数の採用があるように見えると述べ、採用ゼロを測ったものではない。ACD の採用の薄さを考える材料になるが、同じ帰結になるという測定ではない |
| *"This is something that I think OSI should keep in mind regarding the license approval process. Even the submitters we could grade as most competent have licenses fall flat, and fail to achieve the community benefit they desire."* | Perens 氏 2024-03-15 | **不利な面（B2）。** 同氏は望んだ共同体の利益を実現できない可能性を承認過程で考慮すべきだと提案している。これは参加者の提案で、委員会が基準を変更した記録ではない。ACD の使用がこのリポジトリ 1 件であるという弱点は残る |

**読み。** 2024 年の Perens 氏は、承認の過程で採用の見込みと共同体の利益を考えるべきだと書いた。ACD への当てはめも、少ない使用と見込む利益を説明する問いとして扱う。一人の評価を、承認後の長期の採用実績を測った結果や ACD の予測にはしない。

**逆側。** [2023 年の提出文](https://lists.opensource.org/pipermail/license-review_lists.opensource.org/2024-January/005454.html) は path-scurry と jackspeak の使用と、利用側の方針に OSI 承認が必要だったことを挙げている（保存済みの `rounds/2023-11-to-2024-01-license-review-blue-oak-approval-observed.txt` にも在る）。少数だという評価と、採用が無いという事実は別であり、承認前の使用と承認後の普及も分ける。 同じ提出文は平易な文、特許許諾、通知違反の是正規定を比較の理由にしている。Perens 氏の評から「BSD・MIT と同じ効果を別の語で書いただけ」とは判断できない。ACD の gap（B10）も、Blue Oak を効果の差が無い例として除外するのでなく、許諾と条件の具体的な比較で示す。

**この節が establish しないこと。** Blue Oak の実際の採用の数は測っていない。Perens 氏の文は 1 人の参加者のもので、委員会の基準ではない。

---

§1.217 でこの文書は終わり、§1.218 からは `ACD-1.0.review-readings-2.md` に続く（2026-11-15・1,000 行の手前で分けた。この文書の既存の節は動かしていない）。同じ日に未読の 285 本を 5 人で読むため、書き場所を年の帯ごとに分けた: `ACD-1.0.review-readings-3.md`（節 1.300〜）、`ACD-1.0.review-readings-4.md`（節 1.350〜）、`ACD-1.0.review-readings-5.md`（節 1.400〜）、`ACD-1.0.review-readings-6.md`（節 1.450〜）、`ACD-1.0.review-readings-7.md`（節 1.476〜・readings-6 が 200 KB の手前で 2026-11-24 に分けた）、`ACD-1.0.review-readings-8.md`（節 1.511〜・readings-7 が 800 行に届いた 2026-11-29 に分けた）、`ACD-1.0.review-readings-9.md`（節 1.535〜・readings-8 が byte の advisory を越えた 2026-12-04 に分けた）、`ACD-1.0.review-readings-10.md`（節 1.551〜・readings-9 が byte の advisory を越える 2026-12-17 に分けた）、`ACD-1.0.review-readings-11.md`（節 1.569〜・readings-10 が byte の advisory を越えた 2026-12-22 に分けた）、`ACD-1.0.review-readings-12.md`（節 1.579〜・readings-11 が byte の advisory に近づいた 2026-12-22 に、越える前に分けた）、`ACD-1.0.review-readings-13.md`（節 1.589〜・readings-12 が 150,000 B に近づいた 2026-12-23 に、越える前に分けた）、`ACD-1.0.review-readings-14.md`（節 1.599〜・readings-13 が 150,000 B を越える前の 2026-12-23 に分けた）。
