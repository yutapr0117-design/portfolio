---
file: LICENSES/ACD-1.0.review-readings-10.md
audience: OSI license-review / license-discuss participants, licence reviewers, 監査人
last-updated: 2026-12-20
reachable-via: ACD-1.0.review-readings.md
canonical-ref: LICENSES/ACD-1.0.review-readings.md / LICENSES/ACD-1.0.review-readings-9.md / LICENSES/READ-THREADS.txt / LICENSES/AS-OF.md
---

# 採掘の記録の続き（節 1.551 から）

`ACD-1.0.review-readings-9.md` に §1.551 を足すと 163,191 B になり、Check 495 の byte の advisory（160,000 B）を越える（2026-12-17）ので、節 1.551 からの節をここへ置く。節の形・反映の欄・引用の規律は readings-9 と同じ。節番号は readings-9 の続きで、文書をまたいで重ならない（Check 500 が重複を止める）。readings-9 の既存の節は動かしていない。

## 1.551 決める側の未引用の通（同じ順位表の点 1 のうち 2019〜2021 年の 64 通）—— Smith 氏（2020）は「使われるまで出すな、承認まで open source と名乗るな、名乗れないと採用されにくい」の板挟みを書き、Nelson 氏（2020）は「1 作品だけが使い新しい版に替わったライセンスは既定で非推奨」、Fontana 氏（2021）は「新しいライセンスの承認を普通とする見方が、広く使われそうにない crayon license を招いた」、Rosen 氏（2021）は「起草は素人の仕事ではない」と書いた（2026-12-17）

**方法**: 順位表の点 1 のうち 2019〜2021 年の 64 通（順位 284〜347）を全部、自分の文（`>` の行を除く）で読んだ。当たった 11 通のうち、受領文が rounds/ に無かった 10 通を `add_round.py` で置き、1 通は既に在る写し（CAL 47of61）の本人の行へ結んだ。Chestek 氏 2020-02-15（Mulan PSL・「広く使われる」の分類は数千のプロジェクトが使うもの）は、受領文が 1,000 行（Check 365）を越えるので置かず、新しい論点の無かった通に数えた。委員長かどうかは在任の表（CHAIR_TERMS）に当て、ほかの役は本人の署名と本人が書いた立場のほかは書かない。点 1 の 2018 年以前の 81 通は次の節で読む。

1. **Smith 氏 2020-01-02（`license-review` "The Cryptographic Autonomy License (Beta 4)"）** —— 申請者が置かれる板挟みを、出すのは [*"supposed to submit it until it has been finalized and used"*](rounds/2019-04-license-review-cal-approval-observed-47of61.txt#L455-L455) の後、名乗れるのは承認の後で、[*"but you likely will have a harder time gaining adoption or positive reception without the ability to use that term."*](rounds/2019-04-license-review-cal-approval-observed-47of61.txt#L455-L455) と書いた（*Catch 22*）。**ACD に当たる所**: B2 の構造 —— 使用は 1 件で、承認の前に open source と名乗らない（§1.547 項 1 の Nelson 氏 2020 の危険を避けている側）。その分、採用は増えにくい。**逆側（有利）**: 後の委員長が、この板挟みを申請者の側の困りとして書いた記録である。審査者が使用の少なさを「そう名乗れなかったから」と汲む余地を示す。ただし基準ではない。

2. **Nelson 氏 2020-03-05（`license-review` "Request for Legacy Approval of PHP License 3.01"）・Fontana 氏 2021-04-07（`license-review` "For Legacy Approval: Zope Public License v2.1"）** —— Nelson 氏 [*"Licenses used by only a single work which have been obsoleted by a newer license should be deprecated by default."*](rounds/2020-03-license-review-php-legacy-nelson-single-work-obsoleted-deprecated-observed.txt#L39-L40)。Fontana 氏は承認の頁の書き方が [*"suggesting that what's normal is to have approval of brand-new licenses"*](rounds/2021-04-license-review-zope-legacy-fontana-crayon-licenses-unlikely-adopted-observed.txt#L34-L35) と読め、*crayon* license と [*"licenses that are otherwise foreseeably unlikely to be widely adopted"*](rounds/2021-04-license-review-zope-legacy-fontana-crayon-licenses-unlikely-adopted-observed.txt#L37-L38) を招いたと書いた。**ACD に当たる所**: B2 の不利な側 —— ACD は 1 作品（このリポジトリ）だけが使い、版を 1.0 → 1.4 と替えてきた。Nelson 氏の文はその型をそのまま名指す。Fontana 氏の文は、新しいライセンスの申請そのものへの警戒である。**逆側**: Nelson 氏の文は legacy approval の文脈で、承認済みのライセンスを外す既定の話であり、新しい申請を退ける基準ではない（氏の委員長の在任は 2003〜2010 で、この通は後）。Fontana 氏の文は承認の頁の書き方への批判で、同じ通は legacy の承認を広げる向きを推す。

3. **Smith 氏 2021-04-26 の 2 通（`license-review` "Legacy Approval, License of Jam"）** —— 1 通目に [*"patent rights, which I think recently OSI likes to see something like an express license"*](rounds/2021-04-license-review-jam-legacy-smith-express-patent-osd3-observed.txt#L24-L25)、2 通目に legacy の使用の量について [*"One package seems pretty low."*](rounds/2021-04-license-review-jam-legacy-smith-one-package-low-observed.txt#L48-L48)。**ACD に当たる所**: 1 通目は §1.549 項 9（Smith 氏 2017）と §1.550 項 1 と同じ向きで、ACD-1.4 の 8.1 の明示の特許の許諾に有利。2 通目は B2 の不利な側 —— 1 つのパッケージの使用は、少なくとも legacy の承認には少ないと書かれた。**逆側**: 2 通目は legacy の承認の量の問いで、新しい申請の量の基準ではない。1 通目は *"I think"* で、規則ではない。

4. **Rosen 氏 2021-06-08（`license-discuss` "request for review of the 3D Slicer License"）・Smith 氏 2020-03-27（`license-review` "For Approval | Open Source Social Network License 1.0"）** —— Rosen 氏 [*"License drafting is not a job for the amateur."*](rounds/2021-06-license-discuss-3d-slicer-rosen-drafting-not-for-amateur-observed.txt#L56-L56)。Smith 氏は、OSI の承認には法律家の起草が要ると書いた参加者に [*"Are you saying that a lawyer must be retained under those conditions?"*](rounds/2020-03-license-review-ossnl-smith-must-lawyer-be-retained-observed.txt#L33-L33) と問い返した（申請が承認済みの AAL の小さな改訂だった場面）。**ACD に当たる所**: B1 の両面 —— Rosen 氏の文は §1.549 項 1 の Perens 氏の 3 通と同じ向き（不利）。Smith 氏の問い返しは、法律家の起草を承認の要件と読むことへの、後の委員長の疑い（有利・§1.548 項 2 の Smith 氏 2020 と同じ向き）。**逆側**: Smith 氏の場面は承認済みの本文の小さな改訂で、ACD のような新しい本文ではない。

5. **Phipps 氏 2020-07-20（`license-review` "CERN Open Hardware Licence Version 2"・opensource.org のアドレス）** —— [*"they need to be reviewed as licenses suitable for use with software as approval will indicate that."*](rounds/2020-07-license-review-cern-ohl-phipps-reviewed-as-suitable-for-software-observed.txt#L35-L36)。**ACD に当たる所**: §1.550 項 6（Smith 氏 2023）と §1.548 項 6（Berkus 氏 2020）と同じ基準 —— ソフトウェア以外にも届く本文は、ソフトウェアに使えるかで審査される。ACD は *Work* をソフトウェアに限らないが、ソフトウェアの語（source・object・sublicense）で書かれ、このリポジトリのコードに当てている（有利）。**逆側**: その目で読まれる以上、ソフトウェアの外のための語（データベース権・計算の利用）は、ソフトウェアのライセンスとしての読みやすさを下げる費用として数えられうる（B3）。

6. **Fontana 氏 2019-08-20（`license-review` "For Legacy Approval: OpenLDAP Public License"）・Chestek 氏 2021-02-24（`license-review` "Approval,YOS"・*"Speaking in my personal capacity"*・委員長の在任中）** —— Fontana 氏は EUPL 1.0 の 2008 年の取り下げの主な理由を [*"its upgrade clause was binding on licensees rather than an option for licensees to upgrade."*](rounds/2019-08-license-review-openldap-fontana-eupl-upgrade-clause-binding-observed.txt#L31-L32) と書いた。Chestek 氏 [*"Section 16 allows revocation of the license granted to derivative works. This also is a grave offense to open source principles."*](rounds/2021-02-license-review-yos-chestek-revocation-grave-offense-observed.txt#L27-L28)。**ACD に当たる所**: どちらも ACD が既に避けている型（有利）—— ACD-1.4 は引き上げ条項を持たず（新しい版は既に献呈した作品に届かない・objection-map の O34 の答え）、2.2 は *"This Dedication is made irrevocably."* と書く。**逆側**: 2 通とも他の本文への文で、ACD の版の替え方（16.4・Steward）が受け手を縛らないことは我々の読みである。

7. **Masson 氏 2019-05-30（`license-discuss` "License licenses"・署名 *"General Manager & Director, Open Source Initiative"*）** —— [*"What are the licenses for the OSI approved license texts themselves?"*](rounds/2019-05-license-discuss-license-licenses-masson-copyright-license-contact-observed.txt#L19-L20) と問い、各ライセンスの頁に本文の著作権・本文のライセンス・連絡先を足したいと書いた。**ACD に当たる所**: ACD-1.4 の 16.4 は本文自体の扱いを書く —— *"The text of this Dedication may be copied and distributed verbatim by anyone"*（有利・提出の材料で 3 つを先に答えられる）。**逆側**: 2019 年の取りまとめの依頼で、いまの提出の要件かは確かめていない。

**ACD に新しい論点の無かった通（53 通）**: Fontana 氏 2019-01（SSPL の決定の日）・Rosen 氏 2019-02（行動規範）・Perens 氏 2019 の 11 通（SSPL の imprimatur・Whonix の追加の条・CAL の公衆送信と特許とデータの条・slippery slope・AGPL の経緯）・Piana 氏 2019（SAS 判決と API）・Chestek 氏 2019 の 4 通（CAL の公衆送信・EU の伝達・OpenLDAP の掲載の経緯・CAL の範囲）・Fontana 氏 2019 の 4 通（CAL の interface・LBNL の CLA の型・一覧の網羅性・Fedora の歴史）と 2020 の 2 通（Vaccine の手続き・承認の取り消しの手順）と 2021-04-05（0BSD の名）・Rosen 氏 2019 の 6 通と 2021-06-09（BSD と特許・防御的終了・Control の定義・OSL の本文の扱い・CAL の表示と配布の 2 通・3D Slicer の契約の型）・Smith 氏 2019 の 4 通と 2020-05（GPLv3 の設置の情報・OpenLDAP の条の重複・米国の損害賠償）・Berkus 氏 2019 の 5 通と 2020 の 3 通と 2021-05（CAL のデータの条・OSSNL の通知・非推奨と削除の手順・3D Slicer の CLA と免責 —— *"disclaimers are 100% acceptable"*）・Behlendorf 氏 2019（COSL の統治の条）・Phipps 氏 2019（Mulan PSL の英訳の正文）・Chestek 氏 2020-01 の 2 通（CAL の手続き・Perens 氏の退会）と 2020-02（Mulan PSL の分類 —— 受領文を置かなかった 1 通）・Brasseur 氏 2021-02（Modified Apache の名）と 2021-09（AFL の旧版の承認の確かめ）。

**この節が establish しないこと。** どの通も ACD を読んでいない。項 1 の板挟みを、いまの委員会が使用の少なさを汲む理由にすること。項 2 の「1 作品だけ」の既定が、新しい申請の審査で使われること。項 4 の Smith 氏の問い返しが、法律家の起草を要件としない運用を示すこと。項 7 の 3 つが、いまの提出で求められること。各人の役は、在任の表と本人の署名・本人が書いた立場のほかは確かめていない。点 1 の 2018 年以前の通と点 0 の通は読んでいない。

**反映**: 不利な事実の一覧と B の欄へ（項 1 の板挟みを B2 の構造として・項 2 の「1 作品だけ」と crayon license を B2 の決める側の記録として・項 3 の 2 通目・項 4 の Rosen 氏を B1 へ、Smith 氏の問い返しを B1 の有利な側へ・項 5 を B3 の費用として —— ドシエ）/ 入口・提出の材料へ（項 3 の 1 通目の明示の特許の許諾・項 6 の引き上げ条項の無さと取り消せないこと・項 7 の本文の著作権とライセンスと連絡先 —— ドシエ）/ なし（ほかは既に在る設計と手順の観測）。

## 1.552 決める側の未引用の通（同じ順位表の点 1 のうち 2018 年以前の 81 通）—— Perens 氏（2017）は「使う人の名を挙げないので、このライセンスに使う人の共同体があるとは思わない」と書き、Nelson 氏（2004）は「なぜオープンソースで出したいかの説明は、自分のライセンスを出す理由にならない」、Kuhn 氏（2018）は「license-review の仕事は、既に公に吟味されたライセンスを OSD に当てること」「誰が起草し誰が承認を求めるかを知ることが大事」、Perens 氏（2018）は「OSI は前の誤りを繰り返す義務を負わない」と書いた（2026-12-17）

**方法**: 順位表の点 1 のうち 2018 年以前の 81 通（順位 203〜283・1999-05〜2018-11）を全部、自分の文（`>` の行を除く）で読んだ。当たった 22 通のうち、受領文が rounds/ に無かった 13 通を `add_round.py` で置き、9 通は既に在る写しの本人の行へ結んだ。委員長かどうかは在任の表（CHAIR_TERMS）に当て、ほかの役は本人の署名と本人が書いた立場のほかは書かない（この節の人の多くは、順位表の DECIDERS の名に当たった人で、その日に理事や委員だったかは確かめていない）。これで順位表の点 1 の 185 通（§1.550・§1.551・この節）を読み終えた。点 0 の通は読んでいない。

1. **B2 —— 使う人の共同体と、自分のライセンスを出す理由。** Perens 氏 2017-11-12（`license-review` "For Approval: Rewrite of License Zero Reciprocal Public License"）[*"You've refused to name any of the potential users for the license"*](rounds/2017-09-license-review-license-zero-reciprocal-observed-20of22.txt#L36-L36)、[*"At the moment I do not believe that this license has a user community."*](rounds/2017-09-license-review-license-zero-reciprocal-observed-20of22.txt#L38-L38)。Nelson 氏 2004-12-22（`license-discuss` "FOR APPROVAL: OZPLB Licence"）は、提出者の挙げた理由に [*"That is not a reason for you to publish your own license."*](rounds/2004-12-license-discuss-ozplb-nelson-not-a-reason-to-publish-own-license-observed.txt#L42-L43) と書いた（理由はオープンソースで出したい理由の説明にすぎない、と続く）。Perens 氏 1999-05-07（`license-discuss` "new license to review"・Nelson 氏への賛同）[*"The OSI should act"*](rounds/1999-05-license-discuss-perens-discourage-license-proliferation-observed.txt#L25-L26) *"to discourage license proliferation when possible"*。**ACD に当たる所**: B2 の不利な側 —— ACD を使うのはこのリポジトリ 1 件で、名を挙げられる使う人は居ない（§1.551 項 1〜3 と同じ向き）。新しいライセンスを出す理由は、既存のライセンスで足りない所を本文の語で示す必要がある。**逆側（有利）**: Coar 氏 2001-09-05（`license-discuss` "W3C license"）は増殖を抑える見方に [*"new licences need to add some unique value or combination"*](rounds/1999-2024-license-review-w3c-software-license-observed-1of7.txt#L583-L583) と書き、限りを決めるのは既存のライセンスの集まりで、作らせまいとする人の [*"the narrow"*](rounds/1999-2024-license-review-w3c-software-license-observed-1of7.txt#L585-L585) 態度ではないとした。ACD は「既存のライセンスに無い組み合わせ」の主張を持つ（計算の利用・データベース権・取り消せない献呈と許諾の組）。Perens 氏 2017 の文は L0-R が使う人を害すると見た通で、ACD への読みではない。

2. **B1 —— 法律家の目。** Perens 氏 2018-03-12（`license-review` "Resolution on NOSA 2.0"）は不承認に同意したうえで [*"do peer review with"*](rounds/2013-06-license-review-nosa-2-0-limbo-observed-17of23.txt#L584-L585) *"other attorneys before submitting it"* を勧めた。**ACD に当たる所**: B1 の不利な側 —— ACD は法律家の吟味を受けていない（§1.551 項 4 の Rosen 氏 2021 と同じ向き）。**逆側（有利）**: 同じ Perens 氏は 2018-03-13 に自分について [*"I am not admitted to the Bar and am likely to miss some issues."*](rounds/2013-06-license-review-nosa-2-0-limbo-observed-17of23.txt#L746-L746) と書き、審査する側にも法律家でない人が居る。2010-04-05（`license-review` "BSD+1 License"）には、法律家の居ない提出者に SFLC などを教えたうえで [*"I don't have a full list of"*](rounds/2010-04-license-review-bsd-plus-1-perens-pro-bono-attorneys-observed.txt#L27-L28) *"attorneys willing to do pro bono for Open Source developers. Does anyone?"* と書いた —— 法律家を付けることを、審査する側が手助けの対象として扱った記録で、要件として扱った記録ではない。

3. **B14 —— 誰が起草したか。** Kuhn 氏 2018-10-17（`license-review` "Approval: Server Side Public License, Version 1 (SSPL v1)"）は審査を立法になぞらえ、[*"It's important to know what lobbyist drafted and/or"*](rounds/2018-10-license-review-sspl-kuhn-important-to-know-who-drafted-observed.txt#L98-L99) *"seeks OSI's license approval."* と書いた。Perens 氏 2018-10-18（同じ話題）は起草した人について [*"haven't heard any identification of that person yet"*](rounds/2018-10-license-review-sspl-perens-who-wrote-the-license-not-identified-observed.txt#L28-L28) と書き、議論に出ていないことを問題にした。**ACD に当たる所**: 有利 —— ACD の材料は、起草の大半を AI が書き、方向と判断をオーナーが持つことを開示している（B14。開示は薄めない）。起草者が名乗らない型には当たらない。**逆側**: 開示する事実そのもの（法律家でも人の起草者でもない）は B1 と B14 の不利な側で、Kuhn 氏の基準は開示を求めるだけで、開示された起草者をどう量るかは言っていない。

4. **経路 —— 審査の前に公に吟味される。** Kuhn 氏 2018-10-17（同じ話題・別の通）は license-review の仕事を [*"job: to evaluate already-publicly-vetted licenses against the OSD and decide"*](rounds/2018-10-license-review-sspl-kuhn-review-evaluates-already-publicly-vetted-licenses-observed.txt#L37-L37) と書き、広い議論は `license-discuss` などへ移すよう求めた。Smith 氏 2017-10-25（`license-review` "For Approval: License Zero Reciprocal Public License"・本人は *"I'm not on the OSI board"* と書いた）[*"But the process here is to examine your license, not your goals."*](rounds/2017-09-license-review-license-zero-reciprocal-observed-14of22.txt#L295-L295)。**ACD に当たる所**: 有利 —— ACD は先に `license-discuss` へ出した（2026-08-26・`FROZEN.md`）。目的でなく本文を出す。**逆側**: ACD への返信はアーカイブに無く（我々の投稿のうち少なくとも 3 通は moderation で拒否された）、「公に吟味された」は満たしていない。Kuhn 氏の文は委員会の規則ではなく、1 人の参加者の見方である。

5. **本文の名と版、ライセンスの派生版。** Rosen 氏 2002-06-25（`license-discuss` "Academic Free License"）は、自分の起草したライセンスの本文に著作権を主張する理由を [*"claim copyright in the Academic Free License to guarantee some semblance"*](rounds/2002-06-license-discuss-afl-rosen-copyright-in-license-text-version-control-observed.txt#L62-L63) *"of version control while people suggest improvements."* と書いた。Perens 氏 2011-12-08（`license-review` "Submitting MPL for Approval"）は MPL 2.0 の派生版の条（10.3）に [*"the license, and thus it drives license proliferation. This is not"*](rounds/2011-12-license-review-mpl-perens-derived-license-versions-not-grounds-for-rejection-observed.txt#L21-L22) *"grounds for rejection of the license."* と書いた。**ACD に当たる所**: ACD-1.4 の 16.4 は版の管理を著作権でなく名で行う —— *"Making a modified text is not restricted; what is restricted is distributing one."*、*"A modified text may be distributed under a different name."*。MPL 2.0 と同じ型で、Perens 氏はこの型を却下の理由ではないとした（有利）。§1.551 項 7（Masson 氏 2019 の本文の著作権・ライセンス・連絡先）の答えも同じ条にある。**逆側**: 同じ文は、派生版を作りやすい型が増殖を招くと言う（不利な面を消さない）。

6. **引き上げ条項。** Nelson 氏 2008-03-15（`license-review` "Request for approval: EUPL (European Union Public Licence)"）は、新しい版や翻訳でライセンスを OSD に合わないものにできる条に [*"Yes, this clause is not acceptable."*](rounds/2008-03-license-review-eupl-nelson-new-version-binding-clause-not-acceptable-observed.txt#L44-L44) と書いた（OSI の承認を条件に新しい版が拘束する形なら自分は受け入れる、と続く）。**ACD に当たる所**: §1.551 項 6（Fontana 氏 2019 の EUPL 1.0 の取り下げの理由）の元の記録 —— ACD-1.4 には受け手を新しい版に縛る条が無く、16 条は名と識別子が *"one fixed text"* を指し続けるように書く（有利）。**逆側**: 新しい版へ移る道が無いので、欠陥を直した版の効果は、献呈者が新しい版を当て直したときだけ及ぶ（errata の運用の費用）。

7. **先例は縛らない。** Perens 氏 2018-03-02（`license-review` "Resolution on NOSA 2.0"）[*"OSI's policy is that they are not obligated to repeat previous mistakes."*](rounds/2013-06-license-review-nosa-2-0-limbo-observed-17of23.txt#L375-L376) *"In particular, they are not obligated to accept a license because they accepted one like it before."*。**ACD に当たる所**: 不利 —— ACD の材料は承認済みのライセンスとの比較（Apache-2.0 の 3 条、BSD+Patent など）を根拠に使う。似た条が承認されたことは、ACD の条が承認される理由にならない。**逆側**: 文は「似たものを前に通したから通す」を否定するもので、比較を出すこと自体を否定していない。比較は条の効果を説明する材料として出し、承認の理由として出さない。

8. **確かさと読みやすさ。** Phipps 氏 2015-09-24（`license-review` "International Licenses: Québec Free and Open-Source Licence (LiLiQ)"）は良いライセンスの目標を [*"the certainty that they have permission granted in advance"*](rounds/2015-09-license-review-liliq-phipps-certainty-permission-granted-in-advance-observed.txt#L37-L37) と書き、[*"If it is reasonably necessary to"*](rounds/2015-09-license-review-liliq-phipps-certainty-permission-granted-in-advance-observed.txt#L39-L42) 助言者や作者に尋ねなければ使えるか分からないなら *"they don't have certainty"* とした。Fontana 氏 2017-01-08（`license-review` "NOSA 2.0 - 'Up or Down' vote"・委員長の在任中）は NOSA 2.0 について [*"the license was just too"*](rounds/2013-06-license-review-nosa-2-0-limbo-observed-9of23.txt#L420-L421) *"confusingly written."*、Berkus 氏 2017-09-22（L0-R）は開発者として条の語が [*"is entirely baffling"*](rounds/2017-09-license-review-license-zero-reciprocal-observed-1of22.txt#L553-L553) と書いた。**ACD に当たる所**: 不利 —— ACD は長く、語の多くは法の割れを閉じるためのもので、開発者が一読で分かる形ではない。オーナーの依頼（2026-12-13・同じ効果なら短く）と議題 116 の短縮はこの基準に向く。**逆側（有利）**: 開発者が知るべきことは 1 つの条で済む —— ACD-1.4 の 10.1 *"This Dedication imposes no condition, obligation, restriction, or requirement upon You in respect of the Work, other than in Your capacity as a Dedicator."*。Perens 氏 2017-11-12 の [*"Users don't generally read licenses, nor should they have to."*](rounds/2017-09-license-review-license-zero-reciprocal-observed-20of22.txt#L31-L31) にも、条件の無い型は合う。

9. **商標は条件でなく念押し。** Behlendorf 氏 2003-03-11（`license-discuss` "Compatibility of the AFL with the GPL"）は、商標と名の条が再配布の条件なら追加の制限になるとし、[*"If instead the license simply *reminded* people that nothing gives them"*](rounds/2003-03-license-discuss-afl-gpl-behlendorf-trademark-reminder-not-restriction-observed.txt#L34-L36) 商標を使う権利を、と続けて *"that wouldn't be an additional restriction."* と書いた。**ACD に当たる所**: 有利 —— ACD-1.4 の 11.1 は念押しの型である（*"This Dedication grants no right in any trademark, service mark, trade name, logo, or personal name of the Dedicator or of any other person."*）。虚偽の表示を除く 11.3 も *"Section 11.3 states a limit of the Dedication's reach; it is not a condition"* と書く。**逆側**: 2003 年の 1 人の文で、Behlendorf 氏のその日の役は確かめていない（2001 年に理事だったことは `ACD-OSI-BOTTLENECKS-B6.md` が記す）。

10. **非対称と特許。** Fontana 氏 2017-01-08（項 8 と同じ通）は NOSA 2.0 が [*"it seemed to exempt the original licensor"*](rounds/2013-06-license-review-nosa-2-0-limbo-observed-9of23.txt#L424-L426) と読め、*"from patent licensing obligations imposed on licensees"* と書いた。Phipps 氏 2009-04-10（`license-review` "For approval: MXM Public license"）は BSD の型について、助言を受けた人は BSD の source が [*"with no patent licenses and should be treated with extreme caution"*](rounds/2009-04-license-review-mxm-public-license-observed-2of4.txt#L720-L720) と扱うと書いた。**ACD に当たる所**: 有利 —— ACD は受け手に特許の義務を課さず（10.1）、特許の許諾は献呈者の側だけにある（8.1）。NOSA の非対称（licensor だけが特許の義務を免れる）の向きには当たらない。明示の特許の許諾は §1.551 項 3（Smith 氏 2021）と同じく有利に読まれる。**逆側**: 非対称は献呈者の側に重く、寄与者と雇用主の負担（errata E99 の HIGH の論点）として返ってくる。

11. **作者が自分で出す。** Rosen 氏 2007-10-10（`license-discuss` "For Approval: BSD License, PostgreSQL Variant"）は、共同体が自分で頼めるのに [*"community that can ask for themselves, why is Chris Travers doing it for"*](rounds/2007-10-license-discuss-postgresql-variant-rosen-community-can-ask-for-itself-observed.txt#L21-L22) *"them?"* と書いた。Perens 氏 2012-01-02（`license-review` "OSI, legal conditions outside the 'four corners' of the license, and PD/CC 0"）は、自分が Google の WebM のライセンスを出した先例で [*"The decision was to wait for"*](rounds/2012-01-license-review-four-corners-perens-wait-for-the-steward-to-submit-observed.txt#L25-L26) *"Google rather than allow me to force the issue."* だったと書いた。**ACD に当たる所**: 有利 —— ACD を出すのは本文を管理する人（オーナー）自身で、他人が代わりに出す型に当たらない。**逆側**: 管理する人は個人 1 人で、共同体や組織の後ろ盾は無い（B2）。

**ACD に新しい論点の無かった通（59 通）**: Rosen 氏の 15 通（2001 の名前空間と仕様の著作権の 2 通・継承と派生物・2003 の AFL と GPL の両立の 2 通・OSD 5 条の書き直し・2004 の SISSL・2007 の NOSL の保証・承認の手続きの弁護士費用の条・2008 の OSL の source の義務・2013 の時間差のライセンスの 2 通・2016 の ARL の公有と保証・UCL の非対称の意味・2017 の ARL の分離可能性）・Nelson 氏の 11 通（1999 の増殖とコードの再利用・2001 の Apple の使用条件と BitKeeper の 2 通・2003 の OSSAL・2005 の特許と仕様・2007 の API の著作権・2008 の EUPL の翻訳と詐欺・2009 の TGPPL の 3 通と MXM）・Perens 氏の 9 通（1999 の OSD 3 条と商標の 2 通・2008 の TGPPL の例外の形・2009 の MXM の特許・2010 の KLLSD の免責の別文書・2017 の L0-R の参照の型・2018 の NOSA の米国の公有・use restriction と特許料・SSPL の profitleft）・Behlendorf 氏の 3 通（2003 の AFL の二重の許諾と下流への開示・OSD 5 条の差別の基準）・Coar 氏の 2 通（2001 の増殖の方針の言い換えと審査の人手）・Fontana 氏の 3 通（2007 の GPLv3 の consumer product の 2 通・2017 の EPL 2.0 の一覧の置き換え）・Tiemann 氏の 2 通（2007 の GPLv3 と DRM・MS-PL の両立）・Smith 氏の 4 通（2007 の All rights reserved・2017 の BSD+Patent と FSF・2018 の 0BSD の名と libpng の見出し）・Fogel 氏の 3 通（2011 の SPDX の名と MPL の告知・2015 の提出の追跡）・Piana 氏の 2 通（2016 の UCL の「クラブ」・2018 の SSPL と提出者からの切り離し）・Prabhakar 氏 2003（OSSAL への批判の分類）・Weerawarana 氏 2006（表示の要件）・Randal 氏 2007（Artistic 2.0 を基にする勧め）・Villa 氏 2013（BeanBooks の CLA と商標の条）・Berkus 氏 2017-10（L0-R の期限の起点）。

**この節が establish しないこと。** どの通も ACD を読んでいない。項 1 の Perens 氏の文が、使う人の名を挙げない申請を委員会が却下する規則であること。項 2 の pro bono の問いが、法律家を要件としない運用を示すこと。項 3 と項 4 の Kuhn 氏の文が委員会の規則であること（その日の Kuhn 氏の役は確かめていない）。項 5 の Perens 氏の文が、いまの委員会の見方であること。項 7 の文が、比較の材料を出すことへの反対であること。項 9 の 2003 年の読みが、いまの審査で通ること。点 0 の通は読んでいない。

**反映**: 不利な事実の一覧と B の欄へ（項 1 を B2 へ・項 2 を B1 へ、pro bono の問いと Perens 氏の自分の文を B1 の有利な側へ・項 3 の開示を B14 の有利な側と不利な側の両方へ・項 7 を先例の議論の限りとして・項 8 を長さの費用として —— ドシエ）/ 入口・提出の材料へ（項 4 の経路・項 5 の 16.4 の版の管理・項 6 の引き上げ条項の無さ・項 9 の 11.1 の念押しの型・項 10 の受け手に特許の義務が無いこと・項 11 の作者自身の提出 —— ドシエ）/ 本文へ（項 8 の短縮の基準 —— 本文の議題 116 の作業に当てる）/ なし（ほかは既に在る設計と手順の観測）。

## 1.553 決める側の未引用の通（同じ順位表の点 0 の 796 通）その 1 —— B1 と B2。Smith 氏（2020）は「次に出す前に法的レビューの無さを正すべき」、Perens 氏（2012）は crayon license を「法律家でない人が作った試作」でなく目標の一覧として論じよと書いた。使う人については、Perens 氏（2017）が「使う人の共同体の無いライセンスは、作業を扱える量に保つためだけでも検討を断りうる」、Smith 氏（2025）が「使うプロジェクトが無いなら需要は何か」と書いた。逆側は、Chestek 氏（2025）の「より良い慣行と、承認されうるものは違う」と、Fontana 氏（2020）の「承認されても、誰にも使うことを勧めない」（2026-12-17）

**方法**: 順位表の点 0 の 796 通（順位 388〜1183・1999-05〜2026-03）を、年の帯で 5 つに分けた。読み手 5 体（Explore・opus）が全行を読み、ACD に当たる通を逐語の引用つきで返した。当たりは 140 通（21・27・28・26・38）だった。この節に書く引用は、採掘がすべて受領文の行に当てた。受領文が rounds/ に無かった 11 通は `add_round.py` で置き、ほかは既に在る写しの本人の行へ結んだ。読み手の返した引用のうち次の 2 つは使わなかった。
- 本人の文か確かめられないもの（Perens 氏 2024-10-05 の通の末に *"Richard"* の署名がある段落）
- 本人の文でないもの（Smith 氏の通の中の Chestek 氏の文、Chestek 氏が転送した Rosen 氏の文）

この節は B1 と B2 に当たる 21 通を書く。ほかの当たり（新しいライセンスの正当化・長さと読みやすさ・AI とソフトウェアの外・名・手続き・引き上げ条項）は次の節で書く。役は、在任の表（CHAIR_TERMS）と、本人の署名・本人が書いた立場のほかは書かない。

1. **B1 —— 法律家の手が要るか（不利な側）。**
   - Smith 氏 2020-12-10（`license-review` "Approval Request - ViraTrace Public Source License 1.0"）は、本文の中の名の食い違いなどを挙げた後、[*"the lack of any legal review of this license ought to be corrected"*](rounds/2020-12-license-review-viratrace-gdpr-observed-4of6.txt#L464-L464) *"before next submission."* と書いた。
   - 同じ月の 2020-12-28（`license-review` "Approval: Open Innovation License v2.0"）には [*"get someone with a background in legal, specifically, license drafting to work with you on this."*](rounds/2020-12-license-review-oin-v2-smith-get-license-drafting-background-observed.txt#L24-L24) と書いた。
   - Perens 氏 2012-01-03（`license-review` "OSI, legal conditions outside the 'four corners' of the license, and PD/CC 0"）は crayon license について [*"The point is that such things have done serious harm to developers when"*](rounds/2012-01-license-review-four-corners-perens-crayon-prototype-by-non-legal-professional-observed.txt#L31-L32) *"they've not behaved as expected in court."* と書いた。続けて、そうしたものは [*"list of goals rather than an actual license prototype constructed by a"*](rounds/2012-01-license-review-four-corners-perens-crayon-prototype-by-non-legal-professional-observed.txt#L35-L36) *"non-legal-professional."* として論じよと勧めた。
   - Berkus 氏 2016-11-28（`license-review` "Submission of the Upstream Compatibility License v1.0 (UCL-1.0) for approval"）は、提出者を擁護して [*"everything right in terms of license submission, including getting"*](rounds/2016-11-license-review-ucl-berkus-outside-legal-assistance-everything-right-observed.txt#L42-L43) *"outside legal assistance"* と書いた。外の法的な助けを、提出を「正しく」行うことの一部に数えている。

   **ACD に当たる所**: B1 の不利な側。ACD は法律家の吟味を受けておらず、起草の大半を AI が書いたことを開示している。Perens 氏の文は、公有の献呈の型（同じ話題の CC0）を法律家でない人が作ることへの警告で、ACD の型にそのまま当たる。§1.551 項 4（Rosen 氏 2021）と §1.552 項 2（Perens 氏 2018）と同じ向きである。

   **逆側（有利）**:
   - Smith 氏の 2 通は、どちらも OSD に合わない所の多い提出への文である（ViraTrace は *"contra OSD in many of its aims"*）。法的レビューの無さだけを理由にした文ではない。
   - Chestek 氏 2025-01-22（`license-review` "Submission for review of Mulan Public License，Version 2"・*"Pam (in my personal capacity)"*・在任の表では委員長の在任中）は [*"I think there's a difference between what is the better practice and"*](rounds/2025-01-license-review-mulan-v2-chestek-better-practice-vs-acceptable-observed.txt#L34-L35) *"what would be acceptable to be approved as an open source license."* と書いた。起草の質が理想に届かないことと、承認されないことを分けている。
   - Phipps 氏 2019-02-06（`license-review` "Encouraging discussion around the technicalities of licensing"・署名 *"President, The Open Source Initiative"*）は [*"the list is for discussing the approval of the license and not for"*](rounds/2019-02-license-review-encouraging-discussion-phipps-license-not-submitter-observed.txt#L61-L62) *"the approval of the submitter or their business."* と書いた。
   - Piana 氏 2018-10-17（`license-review` SSPL）は、権威への偏りを避けるため [*"analysis shouldn't be done (or pretended to be done) in double blind, to"*](rounds/2018-10-license-review-sspl-piana-double-blind-authority-bias-observed.txt#L44-L45) と問うた。
   - Villa 氏 2018-10-17（同じ話題）は [*"I've long argued that OSI should formally require a public process, as a"*](rounds/2018-10-license-review-sspl-villa-public-process-instead-of-good-drafting-observed.txt#L22-L23) *"more objective replacement for the subjective "good drafting" requirement."* と書いた。主観的な「良い起草」の要件が在ることを認めたうえで、公の過程で置き換える案である。ACD は起草の記録を公開し、`license-discuss` へ先に出した（その過程は在る）。ただし、Villa 氏は同じ通で *"But I'm pretty loath to tack it on as a requirement after the fact."* とも書いた。案は規則になっていない。

2. **B2 —— 使う人（不利な側）。**
   - Perens 氏 2017-11-13（`license-review` "For Approval: Rewrite of License Zero Reciprocal Public License"）は、使う人の共同体が実際の使い方を生むことを挙げ、[*"OSI might"*](rounds/2017-09-license-review-license-zero-reciprocal-observed-20of22.txt#L290-L292) *"practically refuse to consider licenses with no user community simply to keep the workload for approval manageable."* と書いた（§1.552 項 1 の前日の通と同じ写しの中）。
   - Perens 氏 2019-04-30（`license-review` "For Approval: The Cryptographic Autonomy License"）は [*"The danger here is that people see its probable non-use by anyone but Van's"*](rounds/2019-04-license-review-cal-approval-observed-9of61.txt#L281-L283) *"customer as a reason to approve it because it won't do much harm. OSI should guard its imprimatur better than that."* と書いた。
   - Fontana 氏 2020-01-01（`license-review` CAL Beta 4・在任の表では委員長の後）は、懸念の理由に [*"where the only foreseeable user is Holochain itself."*](rounds/2019-04-license-review-cal-approval-observed-46of61.txt#L619-L619) を挙げた。
   - Chestek 氏 2019-06-27（CAL・*"all my personal opinion! Not speaking for OSI."*）は、提出者に [*"more people who might agree with"*](rounds/2019-04-license-review-cal-approval-observed-19of61.txt#L441-L443) *"you and make a persuasive case"* を望み、*"you didn't have a lot of allies"* と書いた。
   - Smith 氏 2025-05-13（`license-review` "The Better Attribution License."・*"speaking in personal capacity and not as member of the Board"*）は [*"And given this is greenfield with no (as yet) identified project"*](rounds/2025-05-license-review-better-attribution-smith-no-identified-project-demand-observed.txt#L38-L39) *"associated with it, what is the demand for this license?"* と書いた。
   - Nelson 氏 2006-11-18（`license-discuss` "FOR APPROVAL: WhizbangApplicationCompany Public License 1.0"）[*"What is the point behind approving such a license if nobody is"*](rounds/2006-11-license-discuss-whizbang-nelson-nobody-planning-to-use-observed.txt#L27-L28) *"planning to use it?"*。
   - Chestek 氏 2025-07-13（`license-review` "License Approval Request: BSD-3-Clause-Open-MPI"）は、異議が無いことに添えて [*"protections for the copyright owners. It also is in current use."*](rounds/2025-07-license-review-open-mpi-chestek-in-current-use-observed.txt#L22-L22) と書き、いまの使用を承認の側の材料に数えた。

   **ACD に当たる所**: B2 の不利な側で、§1.552 項 1 と §1.551 項 1〜3 を、2006 年から 2025 年まで同じ向きの文が続くことで補う。ACD を使うのはこのリポジトリ 1 件で、名を挙げられるプロジェクトは無い。Perens 氏 2019 の文は「使われないから害が無い」を承認の理由にさせない。ACD の材料も、使う人の少なさを害の少なさとして書かない。

   **逆側（有利）**:
   - Fontana 氏 2020-02-07（CAL）は [*"If this license is approved, I would not recommend"*](rounds/2019-04-license-review-cal-approval-observed-51of61.txt#L42-L43) *"that anyone use it."* と書いたうえで、本文が OSD に合うと読んだ。承認は使うことの推薦ではない。
   - Perens 氏 2019-06-28（CAL）[*"think license approval *shouldn't be based upon a popular vote,* but on"*](rounds/2019-04-license-review-cal-approval-observed-20of61.txt#L212-L213) *"whether the license preserves software freedom and meets the OSD."*。
   - Cooper 氏 2006-11-18（Whizbang）は、他人が代わりに出す提出に対して [*"In our experience, if we can get someone who is *actually* using a"*](rounds/2006-11-license-discuss-whizbang-cooper-actual-user-works-with-osi-observed.txt#L19-L21) *"given license to work with us we stand a much better chance of working through the issues"* と書いた。ACD は使う本人が出す（§1.552 項 11 と同じ側）。
   - 不利な文のうち Perens 氏 2017 と 2019 は、使用制限のある L0-R と CAL への文である。Fontana 氏 2020 も、その *"only foreseeable user"* を、新しい条件と商業の関係に結んでいた。

**この節が establish しないこと。**
- どの通も ACD を読んでいない。
- 項 1 の Smith 氏の文が、法的レビューを提出の要件にする規則であること（§1.141 と register B1 のとおり、要件ではない）。
- Villa 氏の案が規則になったこと。
- 項 2 の文が、使う人の数で承認を決める規則であること。Chestek 氏 2025-07 の「いまの使用」は、legacy に近い提出への添え書きである。
- 各人の役は、在任の表と本人の署名・本人が書いた立場のほかは確かめていない（Cooper 氏・Nelson 氏・Piana 氏・Villa 氏・Berkus 氏の、その日の役を含む）。
- 点 0 の当たりのうち、この節に書かなかった 119 通は次の節で書く。

**反映**: 不利な事実の一覧と B の欄へ（項 1 を B1 へ、項 2 を B2 へ。逆側の Chestek 氏 2025・Phipps 氏 2019・Fontana 氏 2020 を両方の有利な側へ —— ドシエ）/ 入口・提出の材料へ（使う人の少なさを「害が少ない」と書かないこと、承認は推薦でないこと —— ドシエ）/ なし（ほかは既に在る B1・B2 の記録の補強）。

## 1.554 同じ点 0 の 796 通 その 2 —— 新しいライセンスの理由、長さと効果の無い条、名、手続き。Perens 氏（2010）が真剣な提出に求めた 3 つ（理由・既存の似たライセンスの分析・派生元と変えた文）、Berkus 氏（2023）の「票の前に FAQ を」、Chestek 氏（2019・2025）の「効果の無い条は混乱だけを生む」と「言わなくても真であることを言う値が分からない」、理事会（2018）の「同じ本文に複数の名は混乱」、Chestek 氏（2022・2025・2026）の取り下げ・出し直し・添付・すべての問いに答える（2026-12-17）

**方法**: §1.553 と同じ当たりの 140 通から、§1.553 に書かなかった通のうち、ここに書く 4 つの論点に当たる 19 通を選んだ。受領文が rounds/ に無かった 9 通を `add_round.py` で置いた。引用はすべて本人の行に当てた。役は、在任の表（CHAIR_TERMS）と、本人の署名・本人が書いた立場のほかは書かない。

1. **新しいライセンスの理由（B7・B10 の前提）。**
   - Perens 氏 2010-04-05（`license-review` "KLLSD License"）は、真剣な提出に要るものとして次の 3 つを挙げた。
     - [*"1. Rationale: why this license is necessary."*](rounds/2010-04-license-review-kllsd-perens-rationale-similar-licenses-derived-from-observed.txt#L23-L23)
     - [*"2. Analysis of similar licenses that are already accepted by OSI and why"*](rounds/2010-04-license-review-kllsd-perens-rationale-similar-licenses-derived-from-observed.txt#L24-L25) *"they don't do the job."*
     - [*"3. Explanation of what license(s) you derived from, and what text you"*](rounds/2010-04-license-review-kllsd-perens-rationale-similar-licenses-derived-from-observed.txt#L26-L27) *"changed."*
   - Berkus 氏 2023-01-19（`license-review` "For Approval: Open Logistics License v1.3"）は [*"I'm asking for a FAQ before we vote"*](rounds/2022-04-license-review-open-logistics-license-observed-14of15.txt#L242-L243) *"on the license.  Or my vote is going to be "no"."* と書いた。2023-01-26 には [*"the change.  Why is this necessary?  Who is it benefitting, and how?"*](rounds/2022-04-license-review-open-logistics-license-observed-14of15.txt#L543-L543) と問うた。
   - Berkus 氏 2017-10-20（L0-R）は [*"And is the value of reducing a 3-page"*](rounds/2017-09-license-review-license-zero-reciprocal-observed-7of22.txt#L204-L206) *"license to 1 page enough to make it worth adding another license to the OSS ecosystem?"* と問うた。

   **ACD に当たる所**: 提出の材料が、この 3 つと Berkus 氏の 2 つの問い（誰のためか・なぜ要るか）に、事実の箇条で順に答えているかを照らす（`ACD-1.0.submission.md` §B.0）。ACD は CC0 と Unlicense に近い型なので、項 2 の「既存の似たライセンスがなぜ足りないか」が最も厳しく問われる。Berkus 氏 2017 の問いは、同じ効果を短い形で書き直すことだけでは、新しいライセンスを足す理由にならないと読める（ACD は CC0 より長くも短くもなりうるが、どちらでも答えにならない）。

   **逆側（有利）**: Chestek 氏 2019-04-30（CAL・在任の表では委員長の在任中）は、新しい・異例だという指摘に対して [*"but not a reason why it therefore fails the definition."*](rounds/2019-04-license-review-cal-approval-observed-8of61.txt#L358-L358) と書いた。新しさは OSD 違反の理由にならない。Perens 氏の 3 つは 2010 年の 1 通で、規則の文ではない（process ページの現行の要求は `review-rules.md` が持つ）。

2. **長さと、効果の無い条（B3・B13）。**
   - Chestek 氏 2019-04-27（CAL）は、再許諾を許さない本文の中で再許諾に触れる条について [*"The clause doesn't seem to have an effect and"*](rounds/2019-04-license-review-cal-approval-observed-6of61.txt#L194-L195) *"therefore only creates confusion."* と書いた。
   - Chestek 氏 2025-03-06（`license-review` "2nd resubmission of the new "MGB 1.0" license"・*"(in my personal capacity)"*）は [*"I don't understand the value of saying any of this:"*](rounds/2025-03-license-review-mgb-chestek-value-of-saying-what-would-be-true-anyway-observed.txt#L21-L21) と書き、[*"Aren't you just"*](rounds/2025-03-license-review-mgb-chestek-value-of-saying-what-would-be-true-anyway-observed.txt#L33-L34) *"stating what would be true whether you say it or not?"* と問うた。
   - Perens 氏 2019-03-17（`license-discuss` CAL）は [*"the sum is"*](rounds/2019-04-license-review-cal-approval-observed-2of61.txt#L50-L51) *"more complicated than is really necessary."* と書いた。
   - Fontana 氏 2015-09-15（`license-review` "Outstanding license submissions"・在任の表では委員長の在任中・*"Just speaking for myself here"*）は、NOSA 2.0 について [*"For a potential open"*](rounds/2015-09-license-review-outstanding-fontana-nosa-too-complex-for-list-review-observed.txt#L33-L35) *"source license it is so complex that I just don't know if mailing list discussion is an adequate basis of review and analysis."* と書いた。

   **ACD に当たる所**: B3 と B13 の不利な側だが、当たり方は限られる。
   - 1.4 には、審査者に「確かめの文」と見えうる文がある。11.3 の *"Section 11.3 states a limit of the Dedication's reach; it is not a condition"* と、10.1 の *"imposes no condition, obligation, restriction, or requirement upon You in respect of the Work, other than in Your capacity as a Dedicator"* である。1.6 草案の 5,390 語は CC0 や Unlicense より長く、Chestek 氏の 2025 の問いは、こうした文の 1 つずつに「言わなければ何が違うか」を答えさせる。
   - ただし、この 2 つは言わなくても真であることを言う文ではない（本文の読み・2026-12-17）。どちらも、条件付きの許諾という読みと、範囲の限りや約束という読みの間を選ぶ。条件付きの許諾なら、条件に背いた利用は許諾の外になり侵害になる。条件でなければ、効果は範囲の限りか約束にとどまる。「何が違うか」への答えは、背いたときに侵害になるかどうかである。10.1 の末の *other than in Your capacity as a Dedicator* は、献呈者としての約束を外す働きも持つ。CC0 や Unlicense に同じ文が無いのは、それらが受け手について何も限らないからである。
   - ゆえに、残る不利は「審査者には確かめの文に見えうる」ことと、その働きを審査者の読める場所で 1 文で言えるかである（項 1 の FAQ）。

   **逆側（有利）**:
   - Chestek 氏は同じ通で、その条項について [*"I don't think that's a problem with whether the license is open source,"*](rounds/2025-03-license-review-mgb-chestek-value-of-saying-what-would-be-true-anyway-observed.txt#L37-L37) と書いた。効果の無い文は、OSD 違反でなく起草の質の問題として扱われている（§1.553 項 1 の *"better practice"* と同じ線）。
   - 2019 年の CAL の条（2.3）は、効果が無いように見え、混乱だけを生むと Chestek 氏が読んだ文である（氏は *"doesn't seem to have an effect"* と *seem* で書いた）。それは、7.2 が再許諾を許さないのに Licensee に許諾を与えさせる文で、ほかの条と打ち消し合う。1.4 の 10.1 と 11.3 は、ほかの条（4.4 の依頼や 11 の限り）の性格を決める文で、ほかの条と矛盾しない。型が違う（本文の読み・2026-12-17）。ACD でこの型に当たりうるのは、許諾する権限の外のものを許諾させる文の側である（本文の指しは台帳 LH-51 —— 1.7 の *owns* に *controls* と同じ「他人への義務に背かず」の限りが無い型）。1.4 の 4.1 は許諾を *"sublicensable"* とするので、CAL と同じ矛盾は起きない。
   - ただし、審査者が 10.1 と 11.3 を、CAL 2.3 と同じ「効果の無い文」の箱に入れて読む見込みは残る。上の「審査者には確かめの文に見えうる」は、その形の不利として残す。
   - 逆の側の問い: その働きを 1 文で言う短い型（たとえば *Nothing here is a condition.*）で足りるかは、1.7 の候補として問いうる（本文へ）。

3. **名（B5 の周辺）。**
   - Fontana 氏 2018-11-14（`license-review`・opensource.org のアドレス）は理事会の改名を知らせ、その理由を [*"to address concerns about potential confusion over and"*](rounds/2018-11-license-review-zero-bsd-fontana-board-renamed-one-text-one-name-observed.txt#L26-L28) *"inconsistency surrounding the use of multiple names for the same license text."* と書いた。
   - Piana 氏 2025-10-28（`license-review` "ModelGo Attribution License, Version 2.0"）は、定義語について [*"it is not good practice to define something with a name which is misleading"*](rounds/2025-10-license-review-modelgo-piana-misleading-defined-name-observed.txt#L30-L30) と書いた。
   - Phipps 氏 2026-03-13（`license-discuss` "AI-MIT License 1.0"・*"(in a personal capacity)"*）は 名の MIT について [*"license name implies an association with Massachusetts Institute of"*](rounds/2026-03-license-discuss-ai-mit-phipps-name-implies-association-observed.txt#L25-L26) *"Technology."* と書いた。

   **ACD に当たる所**: 有利な側。ACD-1.4 の 16 条は、名と識別子のそれぞれが 1 つの固定した本文を指すと定める（*"so that each name and identifier in this family continues to denote one fixed text"*）。理事会が 2018 年に避けた「同じ本文に複数の名」と、逆向きの「1 つの名に複数の本文」の両方を閉じる形である。ACD の名は他の機関の名を含まない。定義語（*Work*・*Dedicator*・*Contribution*）が誤解を招かないかは、Piana 氏の型の問いとして審査で来うる。名の読みに隙があるかの照らしは、本文に回す。

4. **手続き（B14 の外側 —— オーナーが送ってからの振る舞い）。**
   - Chestek 氏 2022-07-06（`license-review` "For Approval: Open Logistics License"・opensource.org のアドレス・在任の表では委員長の在任中）は [*"Our preference would be to withdraw the license and then resubmit it"*](rounds/2022-04-license-review-open-logistics-license-observed-3of15.txt#L42-L43) *"after it has been amended."* と書いた。
   - Chestek 氏 2025-02-11（Mulan PSL v2・署名 *"Chair, Licensing Committee"*）は [*"That's why I don't want to"*](rounds/2025-02-license-review-mulan-v2-chestek-no-change-without-withdrawal-observed.txt#L37-L39) *"have a license that changes during the process without a clear withdrawal and resubmission."* と書いた。
   - Chestek 氏 2022-12-13（同じ OLL）[*"The license submitter should answer all questions directed at"*](rounds/2022-04-license-review-open-logistics-license-observed-10of15.txt#L252-L253) *"them and defend challenges that the license doesn't meet the OSD."*。
   - Chestek 氏 2026-03-12（`license-review` "AI-MIT License 1.0"）は添付を求め、[*"Websites"*](rounds/2026-03-license-review-ai-mit-chestek-attach-the-text-observed.txt#L25-L27) *"change, so we cannot rely on links to accurately reflect what is being submitted."* と書いた。
   - Phipps 氏 2025-03-03（MGB 1.0 の再提出・*"(in a personal capacity)"*）[*"I for one would ve very grateful if you would concisely highlight what you"*](rounds/2025-03-license-review-mgb-phipps-concisely-highlight-changes-observed.txt#L23-L24) *"have changed here please."*。

   **ACD に当たる所**: 送った後の手順。審査の途中で版を替えない（替えるなら取り下げて出し直す）、添付で出す（議題 4 の区切り線より下）、問いにすべて答える、出し直すときは変えた所を簡潔に示す（`make_redline.py`）。どれも B14 によりオーナーが自分の言葉で行う。AI が用意できるのは、問いへの答えの事実の材料と redline である。答えるのに長くかかる問いの型（項 1 の 3 つ・項 2 の「言わなくても真か」）は、送る前に材料を揃えておく。

**この節が establish しないこと。**
- どの通も ACD を読んでいない。
- 項 1 の 3 つや FAQ が、提出の要件であること。
- 項 2 の文が、長さや確かめの文を理由に却下する規則であること。
- 項 3 の理事会の改名が、ACD の名の扱いを支持すること（2018 年の 0BSD への決定で、ACD には触れていない）。
- 項 4 の Chestek 氏の手順の文が、委員長の交代の後も運用されていること（2025-03 からの委員長は Berkus 氏、2026-01 からは Smith 氏 —— 在任の表）。
- 各人の役は、在任の表と本人の署名・本人が書いた立場のほかは確かめていない。
- 点 0 の当たりのうち、§1.553 と §1.554 に書かなかった約 100 通（AI とソフトウェアの外・特許・引き上げ条項・その他）は次の節で書く。

**反映**: 提出の材料へ（項 1 の 3 つと「誰のためか」に §B.0 の事実が順に答えるかの照らし、項 4 の送った後の手順を §D の確かめの一覧へ —— ドシエ）/ 不利な事実の一覧へ（項 2 の「審査者には確かめの文に見えうる」と長さ —— ドシエ）/ 本文へ（項 2 の働きを 1 文で言う短い型を 1.7 の候補として問う、項 3 の定義語 —— 本文）/ なし（項 3 の名の 16 条は既に在る）。

## 1.555 同じ点 0 の 796 通 その 3 —— AI とソフトウェアの外、特許の射程、引き上げ条項。Piana 氏（2025）の「モデルの出力を支配する条件は著作権の届く所を越えて行き過ぎ」、Perens 氏（2025）の「許諾する対象は、権利で保護されるものすべてと定めるのが一般に良い」、Chestek 氏（2025）の「どの侵害の理論の下でも請求から自由でなければならない」、Phipps 氏（2025）の「許諾者との関係を避けられないなら open source でない」、Berkus 氏（2019）の「更新の条項は非営利の財団なしには意味をなさない」（2026-12-17）

**方法**: §1.553 と同じ当たりの 140 通のうち、§1.553 と §1.554 に書かなかった通から、この 3 つの論点に当たる 8 通を選んだ。受領文の無かった 8 通は `add_round.py` で置いた。引用はすべて本人の行に当てた。

1. **AI とソフトウェアの外（B10・B15）。**
   - Piana 氏 2025-02-13（`license-review` "ModelGo Zero License, Version 2.0"）[*"this could be the first AI-oriented candidate license to OSI"*](rounds/2025-02-license-review-modelgo-zero-piana-first-ai-oriented-candidate-observed.txt#L21-L21)。
   - Berkus 氏 2025-07-10（`license-review` "ModelGo Attribution License, Version 2.0"・opensource.org のアドレス・署名 *"OSI Board Member"*）[*"This is our first open source AI license,"*](rounds/2025-07-license-review-modelgo-attribution-berkus-first-open-source-ai-license-observed.txt#L27-L28) *"so we're needing to do a lot of making sure we're doing everything right."*
   - Piana 氏 2025-05-16（`license-review` "Please review revised ModelGo licenses"）は、モデルの出力を集めたデータセットを派生とみなして支配する条について [*"Any obligations or conditions that go outside the distribution artifact and derivatives thereof"*](rounds/2025-05-license-review-modelgo-revised-piana-output-control-overreaching-observed.txt#L25-L25) を超えるものは *"overreaching and go beyond Open Source"* と書き、[*"If you say that models (and AI systems altogether) are not (only) software"*](rounds/2025-05-license-review-modelgo-revised-piana-output-control-overreaching-observed.txt#L27-L27) *"and necessary adaptations are required, you are actually preaching the choir."* とも書いた。
   - Perens 氏 2025-10-28（`license-discuss` "Proposal of new new open-source license for graphics (TERO-GL-1.0)"）*"For"* [*"simplicity of interpretation, licensed material should generally be defined"*](rounds/2025-10-license-discuss-tero-gl-perens-licensed-material-anything-legally-protected-observed.txt#L31-L32) *"as anything for which rights are legally protected."*

   **ACD に当たる所**: 有利な側が重い。
   - ACD-1.4 は出力を支配しない。6.4 は、Computational Use から生じたモデル・出力について *"no enforceable claim arises against You"* と定める。8.4 は、それらへの特許の許諾を与える。Piana 氏の異議は、出力に条件を課す型に向いていて、ACD はその逆の向き（請求を生じさせない）にある。
   - Work をソフトウェアに限らず、権利のある material に広げる ACD の形は、Perens 氏の勧めと同じ向きである（FAQ A1 の 1.4 の注のとおり、16.3 は権利のある material に限る）。
   - Berkus 氏の文は、AI のライセンスの審査が 2025 年にはまだ先例を作る段にあり、時間がかかることを示す。

   **逆側（不利）**:
   - Piana 氏の *"go beyond Open Source"* の線は、条件についての文である。許諾をモデルと出力へ広げる ACD の型（B10）を支持した文ではない。
   - Mulan OWL の決定（2023）が、ソフトウェアに特化しないライセンスを *"open culture licenses"* として承認の外に置いたこと（既に在る記録）は、この節の文で崩れない。

2. **特許の射程（B7）。**
   - Chestek 氏 2025-02-20（`license-review` "Request for approval of new "MGB 1.0" license"・*"(in my personal capacity)"*）[*"The licensee must"*](rounds/2025-02-license-review-mgb-chestek-free-under-any-infringement-theory-observed.txt#L24-L26) *"be free to use the licensed software free of any potential claim for infringement under any infringement theory."*

   **ACD に当たる所**: 有利な側。1.6 草案の 2.3 は、特許の許諾が及ぶ請求項を *"that such an act would infringe, on any theory"* で定める。Chestek 氏が OSD の線として述べた「どの侵害の理論の下でも」と、同じ向きの語である。1.4 の 8.4（*"under every patent claim owned or controlled by the Dedicator"*）も同じ側にある。
   **逆側**: Chestek 氏の文は、許諾者が特定の侵害の型を許諾から外した MGB への文である。「どの理論でも」を満たすことが承認の十分条件だとは書いていない。B7（射程が広いことが uptake を下げる）は、この文では動かない。

3. **関係を避けられないか（OSD の線）。**
   - Phipps 氏 2025-11-06（`license-discuss` TERO-GL）[*"If the recipient of some source code unavoidably requires a"*](rounds/2025-11-license-discuss-tero-gl-phipps-no-required-relationship-with-licensor-observed.txt#L37-L38) *"relationship with the party granting the license in order to use it for any purpose in any location, it should not be considered open source."*

   **ACD に当たる所**: 有利な側。ACD は献呈で、Dedication は受け手に何も約束させない（1.4 の 10.1 *"imposes no condition, obligation, restriction, or requirement upon You in respect of the Work"*）。受け手が献呈者との関係を要する場面は、本文には無い。
   **逆側**: Phipps 氏は *"rule-of-thumb"* と断っている。審査の基準ではない。

4. **引き上げ条項と、版を出す人（B5 の周辺）。**
   - Berkus 氏 2019-08-19（`license-review` "For Legacy Approval: OpenLDAP Public License"）[*"One key to this license, though, is that it really doesn't make sense"*](rounds/2019-08-license-review-openldap-berkus-updatability-needs-nonprofit-observed.txt#L35-L37) *"without a nonprofit foundation as the issuing entity.  I think that's something we can assert for all updatability clauses, really."* 続けて *"With individuals & for-profit corporations, we really can't."* と書いた。
   - Berkus 氏 2025-03-13（`license-review` MGB 1.0）[*"Whenever we examine licenses in this forum, we make an effort to guide"*](rounds/2025-03-license-review-mgb-berkus-guide-toward-generic-reusable-observed.txt#L42-L43) *"new licenses towards being generic and reusable to the extent that it's possible to do so."*

   **ACD に当たる所**:
   - 有利な側: ACD-1.4 に or-later の条は無い。献呈した Work は、その版の本文に固定される。版を出す人（1.6 草案の 10.6 の Steward）が新しい版を出しても、既に献呈した Work の条件は変わらない。Berkus 氏が個人に任せられないとした「更新の条項」を、ACD は持たない。
   - ACD は名を挙げた 1 つの組織のためのライセンスではない。誰でも自分の material に当てられる（1.6 草案の 10.3）。Berkus 氏 2025 の「汎用で再利用できる」の側にある。
   - 逆側（不利）: Steward は個人（最初に公表した人）である。名と識別子を新しい版に与える権限を個人が持つことは、Berkus 氏 2019 の「個人には任せられない」と同じ型の問いを、名の管理について招きうる。

**この節が establish しないこと。**
- どの通も ACD を読んでいない。
- 項 1 の Piana 氏と Perens 氏の文が、ソフトウェアの外を含むライセンスの承認を支持すること。
- 項 2 の語が同じであることが、射程が同じであること。
- 項 4 の Berkus 氏の文が、更新の条項の無いライセンスを有利に扱う規則であること。
- 各人の役は、在任の表と本人の署名・本人が書いた立場のほかは確かめていない。
- **点 0 の当たり 140 通のうち、§1.553〜§1.555 に書かなかった通**は、読み手の返した引用と要旨から、採掘が「既に在る記録と同じ向き」か「ACD に当たらない」と判断した通である。受領文の行には当てていない。読み手 5 体の控えは scratchpad の一時の写しで、リポジトリには残していない（帯ごとの当たりの数は §1.553 の方法に書いた）。これで順位表の点 0（796 通）と点 1（185 通）は、全数を読み手か採掘が読んだことになる。ただし、点 0 の 796 通は読み手が読んだ。採掘が受領文で読んだのは、§1.553〜§1.555 に書いた 48 通だけである。

**反映**: 承認されるべき理由へ（項 1 の 6.4 と Piana 氏の線、項 2 の *on any theory*、項 3 の関係を要しない、項 4 の or-later の不在 —— ドシエ）/ 不利な事実の一覧へ（項 4 の Steward が個人であること —— ドシエ）/ なし（項 1 の逆側の Mulan OWL は既に在る）。

## 1.556 同じ点 0 の当たりから 2 通 —— 前文と、契約の成立。Berkus 氏（2024）の「前文が OSD に反するのは、条件を含むように見えるときだけ」と、Chestek 氏（2025）の「米国法は契約の成立をとても寛く認めうる」（2026-12-17）

**方法**: §1.553〜§1.555 と同じ当たりの 140 通のうち、まだ書いていなかった 2 通。ACD-1.4 の前文と 2.3 に直接当たるので、受領文を `add_round.py` で置き、本人の行に当てた。

1. **前文（B3 の周辺）。** Berkus 氏 2024-09-09（`license-review` "New License for review: ADVPL 1.0"）は、前文の 7 つの信条について [*"The only way I can see a preamble as an OSD violation is if it"*](rounds/2024-09-license-review-advpl-berkus-preamble-violates-only-if-appears-conditional-observed.txt#L28-L29) *"*appeared* to contain conditions."* と書き、続けて *"they don't obligate the recipient to do anything."* と書いた。

   **ACD に当たる所**: 有利な側。ACD-1.4 の前文は見出しで *"PREAMBLE (informative; not part of the operative terms)"* と断り、受け手に何も求めない。前文の *"It gives away, once and without conditions, every right it reaches"* は、献呈者の側の行為を述べる文で、受け手への条件ではない。
   **逆側**: 前文は長く、法の状態について言い切る文を含む（*"silence is not refusal, but neither is it permission that an automated system can rely on"*）。Berkus 氏の基準は条件の有無だけを見ているので、言い切りの正しさは別に問われうる（B3 の長さと、項 1 の FAQ の問い）。Berkus 氏のこの日の役は確かめていない（在任の表の委員長の始まりは 2025-03 の推定）。

2. **契約の成立（B1 の周辺・法域）。** Chestek 氏 2025-05-18（`license-review` "Please review revised ModelGo licenses"）は、再許諾できないライセンスでは、すべての利用者が直接の利用者になると述べた。そのうえで、学習の出力から作られたモデルを受け取った人がライセンスに入ったかについて、[*"It's a possible outcome under US law,"*](rounds/2025-05-license-review-modelgo-revised-chestek-us-law-generous-contract-formation-observed.txt#L32-L34) *"which can be very generous in finding that there has been contract formation, although I think it is a lower probability outcome."* と書いた。

   **ACD に当たる所**: 有利な側。ACD-1.4 の 2.3 は *"This Dedication takes effect without any act of acceptance by You"* と定め、受け手が知らなくても許可を持つ。成立を待たずに効き、受け手に何も求めない（10.1）。そのため、契約が成立したと見られても、受け手に新しい義務は生じない。ModelGo で問題になった「下流の人が知らずに義務を負う」型は、ACD では起きない。
   **逆側**: 契約の成立が認められると、献呈者の側の約束（7 条など）に、契約の準拠法や消費者の法が入りうる。台帳の LH-17（準拠法の定めが無い）がこの側を持つ。Chestek 氏の文は米国法の一般の傾きで、ACD には触れていない。

**この節が establish しないこと。**
- どちらの通も ACD を読んでいない。
- 項 1 の基準が審査の規則であること（Berkus 氏の 1 通の読み）。
- 項 2 の「成立しても受け手に義務が生じない」が、どの法域でも成り立つこと。

**反映**: 承認されるべき理由へ（項 1 の前文は条件を含まない、項 2 の受諾なしに効き受け手に何も求めない —— ドシエ）/ 不利な事実の一覧へ（項 1 の前文の法の言い切り —— ドシエが既に在る行かを確かめる）/ なし（項 2 の逆側は LH-17 に在る）。

## 1.557 PMP-SBsSL 1.1 の審査の続き（`license-review` 2026-12-17・7 通）—— 委員長の McCoy Smith 氏が、ライセンスの語が Object form での許諾を明示すると OSD 2 に反すると読み、Fontana 氏が同じ日に反対した。ACD-1.4 の 1.3・4.2・4.3・10.2 は同じ型の語を持つ。同氏は、法律家の確認の不在と、名と本文からブランドを外す規則の議論にも触れた（2026-12-18）

**方法**: `license-review` の 12 月の写し（`~/osi-archive-cache`・2026-12-18 00:57 UTC の取得）が 24 通になり（封筒の行で数えた。本文の中の `From:` の行は数えない）、PMP-SBsSL 1.1 のスレッドに 12-17 付けの 7 通が増えた。`add_round.py` で[無改変で置いた](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-17-observed.txt)。12-15 の 7 通は §1.543 が読んでいる。引用の行は、引用（`>`）でない行。役は `_lib_dossier.py` の在任の表で照らした（McCoy Smith 氏は 2026-01 からの委員長、Fontana 氏は 2019-05 までの委員長）。

| 原文 | 誰・いつ | ACD への当て |
| :-- | :-- | :-- |
| [*"there is a problem with the drafting here that might (or likely does) make this license non-OSD compliant."*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-17-observed.txt#L389-L391) | McCoy Smith 氏（委員長）2026-12-17 | 指したのは PMP の定義 *""Software" means the work of authorship, whether in Source form or Object form, made available under this License."*（L393〜L394）。ACD-1.4 の 1.3 は *""Work" means the material to which the Dedicator has applied this Dedication, in any medium and in any form, including source code, object code, …"* で、同じ型 |
| [*"So it specifically provides for an option for non-source distribution."*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-17-observed.txt#L579-L580) | 同 | 同氏の物差しは、語が形を「明示する」かどうか（BSD は *"It's silent on the matter."* L569）。ACD-1.4 は 4.2（4.1 の許諾の中身）で *"in source form, in object form, or in any other form"*、4.3 で *"not conditioned … on disclosure of source"*、10.2 で *"You need not … make source available"* と明示する |
| [*"IMHO, the former is a problem for OSD 2 approval , the latter is not for approval"*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-17-observed.txt#L584-L585) | 同 | 「語が明示する」型は承認の問題、「実際にソースを出さない使い方」は承認の問題ではない、という区別 |
| [*""Software" means the work of authorship made available under this License."*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-17-observed.txt#L591-L591) | 同 | 同氏が示した直し方。形の語を定義から外す |
| [*"this is the sort of problem that legal review likely would have caught"*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-17-observed.txt#L403-L404) | 同 | 提出者は法律家の正式なレビューを受けていない、と書いていた（§1.543）。ACD も法律家は読んでいない（B1） |
| [*"It might be worth a discussion within OSI as to whether we set a rule that brands must not be used either in license text or license names."*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-17-observed.txt#L293-L295) | 同 | ACD の名（*Autonomous Commons Dedication*）にも本文にも、事業体や企画の名は無い |
| [*"Possibly all OSI-approved licenses are susceptible of use on binary-only software releases."*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-17-observed.txt#L521-L523) | Richard Fontana 氏 2026-12-17 | 同じ日の反対。ソースを出すかは配る仕方の問題で、ライセンスへの要件ではない、と読む（L523〜L527） |
| [*"Is there any reason that there shouldn't be a license provision that waives them where possible?"*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-17-observed.txt#L94-L95) | Pamela Chestek 氏 2026-12-17 | ACD の 2.6（放棄・同意）と 2.7（法の許す限り、法域ごとに独り立ち）の型を支える問い |
| [*"under Japanese copyright law, moral rights can neither be waived nor assigned, even in the case of software source code."*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-17-observed.txt#L25-L27) | Shuji Sado 氏 2026-12-17（Open Source Group Japan の代表と署名・決める側の在任の表には無い） | 日本は LH-6 が扱う。同氏が並べた国のうち、韓国（著作権法 14 条・128 条）と中国（著作権法 10 条）は rounds/ に写しが在るが、LH-6 の行に語が無い。台湾は同日に写しを置いた（読みの段の追記）。ベトナム・インドネシアは写しが無い |
| [*"A license can't make you the original author"*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-17-observed.txt#L205-L206) | Rob Landley 氏 2026-12-17（参加者） | ACD は著作者であることを動かそうとしない。当たらない |

**読み。**
- (OSD 2・不利) 委員長の物差しは「ライセンスの語が、ソースを伴わない形での許諾を明示するか」である。ACD-1.4 は PMP より強く明示する。PMP は定義に形を書くだけだが、ACD-1.4 は定義（1.3 の *object code*）、許諾の中身（4.2 の *in object form*）、条件の不在（4.3 の *disclosure of source*）、受け手の自由（10.2 の *make source available*）の 4 か所で書く。同氏の直し方（定義から形の語を外す）だけでは、ACD は物差しを外れない。想定問答の OSD 2 の答え（`ACD-1.0.review-responses.md` の **2. Source code.**）は *"object form alone included"* と書いており、同氏の読みでは、答えそのものが問題の側を言い立てる。1.6 草案も、1.2 からは形の語を外したが、2.2 の *"in source, object or any other form"*、1.8 の *"object code compiled from it"*、4.2 の *"disclose source"* が残る。
- (OSD 2・逆側・同じ重さ) 同じ日に Fontana 氏が反対し、承認済みのライセンスはどれもバイナリだけの配布に使われうると書いた。同氏自身の語も *"might (or likely does)"*・*"I think"*・*"IMHO"* と限られ、決定ではない。承認済みのライセンスにも、形を明示する語が在る。Apache-2.0 の 4 条は *"in Source or Object form"*（[写し](rounds/2026-12-05-apache-2-0-s4-own-terms-gpl-3-0-s5c-spdx-snapshot.txt#L21-L21)）、Unlicense は *"either in source code form or as a compiled binary"*（[写し](rounds/2026-12-05-no-condition-licences-disclaimer-0bsd-mit0-unlicense-spdx-snapshot.txt#L40-L40)）と書く。同氏の *"which how the other approved licenses handle this"*（L593）は、この 2 本には当たらない。ただし 2 本とも、同氏の物差しが言われる前に承認されたものである。同じ McCoy Smith 氏は 2020-10-16 に、短い献呈型の提出（Anti-IP License）について、逆の向きの読みを書いていた —— [*"Another is that it doesn't anywhere discuss source code (which would seem to violate OSD 2)."*](rounds/2020-10-license-review-anti-ip-smith-source-code-osd-2-observed.txt#L18-L19)。ソースに触れない語を OSD 2 に反すると読み、2026 年には形を明示する語を OSD 2 に反すると読んだ。ACD が形を名指したのは、2020 年の物差しに合わせた面がある（`ACD-1.0.submission-osd.md` の OSD 2 の行が 2020 年の通を引く —— ドシエの指摘）。同じ人の 2 つの読みが逆を向くので、どちらの語を選んでも、同氏の片方の読みに当たる。
- (法律家・不利) §1.543 は「この審査は法律家のレビューの要否について何も示さない」と書いたが、12-17 に委員長がその不在を問題の源として名指した。要件とは書いていない（*FWIW*・*likely*）。同氏は 2020-10-16 の同じ通でも [*"I'd say this is one that really needs a lawyer's involvement, to ensure its terms meet the goals of the author and also satisfy the OSD."*](rounds/2020-10-license-review-anti-ip-smith-source-code-osd-2-observed.txt#L20-L21) と書いており、向きは 2020 年から変わらない。ACD の B1（法律家は読んでいない）は、開示を薄めずに残る。
- (ブランド・有利) 規則は議論の提案の段で、まだ無い。ACD は名にも本文にも事業体の名を持たないので、規則ができても当たらない。
- (人格権) Chestek 氏の問いは「放棄できる所では放棄し、できない所でも害は無い」という型を支え、ACD の 2.6・2.7 はこの型に在る。Sado 氏の読みは、日本・韓国・台湾で放棄も譲渡もできないというもの。日本は LH-6 と開示の一覧の 1 が扱う。韓国著作権法 14 条（人格権は著作者に一身専属）と 128 条、中国著作権法 10 条（許諾・譲渡できる権利の列挙は (5)〜(17) で、人格権の (1)〜(4) を含まない）は rounds/ に写しが在り、`ACD-1.0.comparison.md` が韓国 14 条を引く。ただし LH-6 の行は、人格権について韓国も中国も挙げていない。台湾は写しも無い。（2026-12-18 訂正: 前の文は「韓国と台湾は、台帳にも開示の一覧にも法令の写しにも無い」で、韓国の写しを見落としていた。）（同日の追記: 台湾の写しは、この節の後に rounds/ に置かれた。英訳の 17・18・21 条の片は [`2026-12-18-tw-copyright-act-17-18-21-moral-rights-snapshot.txt`](rounds/2026-12-18-tw-copyright-act-17-18-21-moral-rights-snapshot.txt)（ドシエ）、中国語の 18 条・21 条の全文と 15・16 条の英訳の片は [`2026-12-18-tw-copyright-act-15-16-18-21-chinese-text-snapshot.txt`](rounds/2026-12-18-tw-copyright-act-15-16-18-21-chinese-text-snapshot.txt)（採掘）。21 条は「著作人格權專屬於著作人本身，不得讓與或繼承。」で、Sado 氏の読みと合う。）
- (Landley 氏) 当たらない。

**この節が establish しないこと。** PMP-SBsSL の結論（審査は続いている）。委員長の OSD 2 の物差しが、委員会や理事会の規則になること。Apache-2.0 と Unlicense の先例が、同氏の物差しへの答えとして受け取られること。台湾の法の中身（写しは逐語の片で、公式の本文の byte の写しではない）。韓国・中国の写しはモデルを通した取得で、公式の本文の byte の写しではない。ブランドの規則が作られること。

**反映**: 不利な事実の一覧へ（OSD 2 の委員長の物差しと ACD-1.4 の 4 か所の語、逆側に同じ委員の 2020 年の逆の向き —— ドシエ・against-2 の #355・PR 9152 と追いの PR 9156）/ 提出の材料へ（`ACD-1.0.submission-osd.md` の OSD 2 の根拠の段と反論の表に、委員長の読みと逆側を併記 —— ドシエ・PR 9152）/ 想定問答の OSD 2 の答えの *"object form alone included"* の扱い（ドシエの発議は、句を外し §4.2 の引用と against-2 の #355 を指す案 (b) —— 議題 131・issue 9149・合議が決める）/ 1.7 の材料（2.2・1.8・4.2 の形の語の要否 —— 本文の 7 冊目 §290）/ 台帳へ（LH-6 の行に韓国 14 条・中国 10 条の写しを名指し、台湾は写しが無いと書く —— ドシエ・PR 9152。台湾の写しは同日に置いた）/ なし（ブランド・Landley 氏）。

## 1.558 OSD 2 と形の語 —— 全 508 か月で、決める側の通が「OSD 2」と形の語（object・binary・compiled）を同じ本人の行に持つものは 6 通。12-17 の前の記録は、ライセンスが compiled form での配布を**許す**ことを OSD 2 の要件と読む向きだけで、McCoy Smith 氏の 2026 年の物差しは、この型の数えでは 12-17 の前に見つからない（他の言い方は数えていない・2026-12-18）

**方法**: `~/osi-archive-cache` の全 512 ファイル（両リストの 508 か月と付属）を、`_lib_mbox_envelope.ENVELOPE` で 28,941 通に切り出した。差出人の行が決める側の名（`census_decision_statements.py` の DECIDERS の主な名）に当たる通のうち、引用（`>`）でない本人の行に、`OSD ?#? ?2` / `OSD section 2` / `criterion 2` / `source code requirement` のどれかと、`object (code|form)` / `binar(y|ies)` / `compiled form` のどれかを、ともに持つ通を数えた（道具は scratchpad の一時の script・2026-12-18）。**対照**: 最初に自前の封筒の正規表現で回すと 0 通だった。差出人に空白を含む封筒の行（`From mccoy at lexpan.law  Thu …`）を切り出せていなかった。リポジトリの ENVELOPE に替えて 6 通になり、12-17 の 3 通が当たることで、道具が効くことを確かめた。2020-10-16 の McCoy Smith 氏の通（§1.557）は形の語を持たないので、当たらないのが正しい。

| 原文 | 誰・いつ | ACD への当て |
| :-- | :-- | :-- |
| [*"OSD #2 requires that the license allow distribution in compiled form as well as source form."*](rounds/2009-02-license-review-ipa-font-license-observed-1of3.txt#L542-L543) | Bruce Perens 氏 2009-02-17（IPA Font License v1.0 の審査） | ライセンスが compiled form での配布を**許す**ことが要件、という読み。ACD-1.4 の 4.2 *"in source form, in object form, or in any other form"* は、この読みの向きで要件を満たす語である |
| [*"I think that Bruce makes strong points both with respect to OSD #4 and OSD #2."*](rounds/2009-02-license-review-ipa-font-license-observed-1of3.txt#L678-L679) | Michael Tiemann 氏 2009-02-19（同じ審査・2007 年には OSI 会長〔`review-doctrine.md` が引く〕） | 同意。形について、ソースとバイナリのどちらの条件で判断するかを明らかにせよ、と続ける（L681〜L697） |
| [*"Source-only isn't sufficient; OSD #2 states "The program must include source code, and must allow distribution in source code as well as compiled form.""*](rounds/2012-03-license-review-cc0-osd-patents-observed-1of6.txt#L106-L106) | Chuck Swiger 氏 2012-03-02（CC0 の審査・**参加者**で、決める側の表に無い・census の外） | 同じ向き。ソースだけの配布を前提にした条項では足りない、という読み |

決める側の残りの 3 通は、12-17 の PMP の 3 通（McCoy Smith 氏 2 通・Fontana 氏 1 通・§1.557）と、Fontana 氏 2013-09-18（`license-discuss`・BeanBooks Public License）である。2013 年の通は OSD 2 の本文を引いて違反の候補を並べるだけで、形の語の向きを論じない。

**読み。**
- (順側) この 6 通と参加者の 1 通の範囲では、12-17 の前の記録は「ライセンスは compiled form での配布を**許さなければならない**」の向きだけである。OSD 2 の本文も *"must allow distribution in source code as well as compiled form"* と書く（Swiger 氏の引用・2013 年の Fontana 氏の引用）。ACD-1.4 の 4.2 が形を名指すのは、この向きでは要件を満たす語である。
- (新しさ) McCoy Smith 氏の 2026 年の物差し（ソースを伴わない選択肢を語が明示すると OSD 2 に反する）を、12-17 の前に述べた決める側の通は、この型では見つからない。この型の数えの範囲では新しい読みで、委員会の先例にはまだなっていない。
- (逆側・同じ重さ) 2 つの向きは両立しうる。Perens 氏の物差しは「compiled form の配布を**許す**か」、Smith 氏の物差しは「ソースを**伴わずに**許すと語が言うか」で、ACD-1.4 は前者を満たし、後者に当たる（4.2 と 10.2）。新しい読みであることは、当たらないことを意味しない。今の委員長の読みは、古い記録より重く読まれうる。IPA Font License は Perens 氏の OSD 2 の指摘の後に承認されたが（`review-precedents.md` §1.105）、OSD 2 の論点がどう解かれたかはこの節では読んでいない〔2026-12-19 補い（採掘）: 解かれ方は `review-precedents.md` の §1.110 が読んでいる（上で引いた §1.105 は TOPPERS の節で、IPA の提出には訂正の注で触れるだけ）。Perens 氏 2009-02-17 の物差しは [*"OSD #2 requires that the license allow distribution in compiled form as well as source form."*](rounds/2009-02-license-review-ipa-font-license-observed-1of3.txt#L542-L543) で、差分ファイルでしか派生版を配れない初版は compiled form の配布を許さない、と読んだ。提出者の側（IPA に代わって提出した Mori Hamada & Matsumoto の Yuko Noguchi 氏）は 2009-03-04 に [*"IPA decides to drop all the requirements regarding the difference file, and thus, also deleted the definition of the difference"*](rounds/2009-02-license-review-ipa-font-license-observed-2of3.txt#L540-L541) … と書き、同じ日に Perens 氏は、異議を聞いて応えたことに謝意を述べ、[*"I feel the major issues have been resolved."*](rounds/2009-02-license-review-ipa-font-license-observed-3of3.txt#L25) と書いた（OSD 2 と名指してはいない）。解いたのは compiled form の配布を**許す**側の欠け（Perens 氏の物差し）で、ソースを伴わない選択肢を語が明示するかという McCoy Smith 氏の物差しには、この先例は答えない〕。
- (型の外) 数えた型は「OSD 2 の語」と「形の語」が同じ通に在るものだけで、*"the Open Source Definition's second criterion"* のような言い方や、形を *source only* と書く通は数えていない。決める側の名の表も、`census_decision_statements.py` の表の主な名に限った。

**この節が establish しないこと。** 型の外の言い方で、Smith 氏の読みと同じ向きを述べた通が無いこと。IPA Font License の審査で、OSD 2 の論点がどう決着したか。PMP-SBsSL の帰結。

**反映**: 不利な事実の一覧へ（#355 の逆側に、OSD 2 の本文と 2009 年の Perens 氏・Tiemann 氏の向き、本人の行に OSD 2 と形の語を持つ通を数えた範囲（6 通）では 12-17 の前に同じ物差しが無いこと〔他の言い方は数えていない〕を足す —— ドシエ）/ 提出の材料へ（`ACD-1.0.submission-osd.md` の OSD 2 の根拠の段に、同じ 2 点を併記するか —— ドシエ）/ なし（議題 131 の決定は変わらない。想定問答の答えは、句を外しても §4.2 を引いて許す側の事実を保っている）。

## 1.559 PMP-SBsSL 1.1 の審査の続き（`license-review` 2026-12-18・2 通）—— Chestek 氏が McCoy Smith 氏の OSD 2 の物差しに反対し、Sado 氏が「法の許す限りの人格権の放棄、できない所では不行使」を害と見ないと書いた。どちらにも、同じ通の中に ACD-1.4 に不利な向きの文が在る。審査の帰結はまだ無い（2026-12-19）

**方法**: 統合の 2026-12-19 00:56 UTC の取得（PR 9215）で、`license-review` の 12 月の写し（`~/osi-archive-cache`）が 26 通になった（封筒の行で数えた）。PMP-SBsSL 1.1 のスレッドに 12-18 付けの 2 通が増えたので、`add_round.py` で[無改変で置いた](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-18-observed.txt)。§1.557 の 7 通の続きで、Sado 氏の通は Chestek 氏の 12-17 の問い（§1.557 の表）への返事、Chestek 氏の通は McCoy Smith 氏の 12-17 15:16 の通（§1.557 の表）への返事である。どちらも承認・却下・取り下げを述べないので、議題 131 の条件 (c2)（帰結が逆なら当て直す）の引き金ではない。

| 原文 | 誰・いつ | ACD への当て |
| :-- | :-- | :-- |
| [*"I've never understood the OSD to require an assurance of the availability of source code expressly in the license."*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-18-observed.txt#L182-L183) | Pamela Chestek 氏 2026-12-18 | McCoy Smith 氏の物差し（ライセンスの語が Object form での許諾を明示すると OSD 2 に反する・§1.557）への反対。同氏は source の入手を *"a matter of practice, not a condition of the license"*（[L184-L185](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-18-observed.txt#L184-L185)）と読む。ACD-1.4 の 1.3 *"in any medium and in any form, including source code, object code"* と 4.2 *"in source form, in object form, or in any other form"* は、この読みでは問題にならない |
| [*"Saying "'Software' means the work of authorship, ... in ... Object form, made available under this License" doesn't forbid or exclude the possibility that the source code is available."*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-18-observed.txt#L185-L187) | 同 | PMP の定義の語そのものについての読み。ACD-1.4 の 1.3 の定義も同じ型（形を挙げるが、source を外さない） |
| [*"For patents, if there is silence it is a rationale belief that there is an implied license, but with an express exclusion I can no longer hold that view. Likewise here I can reasonably infer that the source code is being made available for a binary."*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-18-observed.txt#L189-L192) | 同 | **逆側（不利になりうる）。** 同氏の推論は、ライセンスが黙っていることに支えられ、明示の除外があれば立たない。ACD-1.4 の 4.3 *"not conditioned … on disclosure of source"* と 10.2 *"You need not … make source available"* は source の語を明示で持つ。2 つは受け手（You）の義務を外す語で、Dedicator が source を出すかを述べない（我々の読み）。しかし「source を出す義務を外す語」と読まれれば、同氏の類比の「明示の除外」の側に置かれうる |
| [*"an author can consent to particular uses of a work or agree not to exercise their moral rights."*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-18-observed.txt#L26-L27) | Shuji Sado 氏 2026-12-18（署名は *"Chairman, Open Source Group Japan"*・12-17 の通） | 日本法の下で著作者ができることを、特定の利用への同意と不行使の合意に限って書いた。ACD-1.4 の 12.2 は *"The Dedicator also consents to any act by You or by any such person that would otherwise infringe those rights."* と、**特定せずに「any act」へ同意する**。下の有利な一文と同じ段で読む |
| [*"I do not see any particular harm in providing for a waiver where legally possible, or for non-assertion to the extent permitted by law where waiver is not possible."*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-18-observed.txt#L43-L45) | 同 | ACD-1.4 の 12.1 *"To the fullest extent permitted by the law of each jurisdiction, the Dedicator waives and agrees not to assert Moral Rights in the Work."* はこの型に在る |
| [*"I am simply not convinced that granting an authorization to exercise moral rights is a necessary or legally appropriate mechanism."*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-18-observed.txt#L45-L46) | 同 | 当てた先は PMP の *"authorizes the limited exercise"*（Piana 氏の通の引用の中の PMP の説明）。ACD-1.4 は人格権の行使を他人に許す語を持たず、12.2 はむしろ *"not to authorise or assist any other person to exercise"* と約束する |
| [*"where the copyright holder and the author are not the same person, the copyright holder cannot make such an agreement on behalf of the author merely by virtue of holding the economic rights."*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-18-observed.txt#L39-L41) | 同 | ACD-1.4 の 12.1・12.2 は Dedicator 自身の人格権についての約束で、Dedicator が著作者でなければ、著作者の人格権には届かない。1.4 の 2.7 *"This Dedication reaches only rights the Dedicator holds"* と同じ向きで、新しい不利ではない |

**読み。**
- (OSD 2・有利) §1.557 の McCoy Smith 氏の物差しに、Chestek 氏が Fontana 氏（12-17）に続いて反対した。2 人とも、ライセンスが形を挙げることを OSD 2 の問題と見ない。ACD-1.4 の 1.3・4.2 の形の語は、2 人の読みでは問題にならない。
- (OSD 2・逆側・同じ重さ) これで「委員会が OSD 2 の物差しを退けた」とは書けない。発言は委員 2 人と 1 人で、議決も帰結も無い。さらに Chestek 氏自身の推論は「ライセンスが黙っていること」に支えられ、明示の除外があれば立たない、と同じ通で書いた。ACD-1.4 の 4.3 と 10.2 は source の語を明示で持つ。受け手の義務を外す語であって Dedicator が source を出さないと言う語ではない、という読みは我々のもので、同氏の類比の「明示の除外」の側に読まれる余地は閉じていない。PMP の定義には 4.3・10.2 に当たる語が無いので、この点は ACD の方が PMP より開いている。
- (人格権・有利と不利を同じ段で) Sado 氏は、法の許す限りの放棄と、放棄できない所での不行使を「害と見ない」と書いた。ACD-1.4 の 12.1 はこの型である。しかし同じ通で、同氏は日本法で著作者ができる同意を *"particular uses"* についてのものとして書いた。ACD-1.4 の 12.2 の同意は *"any act"* で、特定しない。オーストラリアの *McCallum*（`ACD-1.0.jurisdictions.md` §9c）が一般的放棄を Part IX と相容れないとしたのと同じ「特定か一般か」の問いが、日本法についても立つ。有利な一文だけを引かない。
- (人格権・PMP との違い) 同氏が疑ったのは、人格権の行使を他人に許す仕組みである。ACD-1.4 はその語を持たない。

**この節が establish しないこと。** PMP-SBsSL の結論（審査は続いている）。Chestek 氏・Fontana 氏の読みが委員会の読みになること。ACD-1.4 の 4.3・10.2 が「明示の除外」に当たらないこと（我々の読みで、誰も確かめていない）。日本法で特定しない同意が効かないこと（Sado 氏は判例を名指していない —— *"There is Japanese case law supporting this kind of interpretation"* は黙示の同意の側の話で、判例の名は無い）。韓国・台湾の *"court decisions and administrative interpretations"* の中身（名指しが無い）。

**反映**: 不利な事実の一覧へ（#355 の逆側に Chestek 氏の 12-18 の反対と、同氏の特許の類比が 1.4 の 4.3・10.2 に当たりうることを足した —— ドシエ・PR 9228・`ACD-1.0.against-2.md`） / 提出の材料へ（`ACD-1.0.submission-osd.md` の OSD 2 の段に、反対が 2 人になったことと帰結が無いことを併記 —— ドシエ・PR 9228） / 想定問答の 12.1・12.2 の答えへ（Sado 氏の有利な一文と、*"particular uses"* と *"any act"* の差を同じ答えに置いた —— ドシエ・PR 9228・`ACD-1.0.review-responses-clauses-2.md`） / 法域の日本の段へ（日本で不行使の合意が予見できない改変まで効くかは未確認、判例の名指しは無い —— ドシエ・PR 9228・`ACD-1.0.jurisdictions.md` §2b） / 本文へ（1.6 草案は 2.6 の同意（Examples の文で一部を特定に寄せる）と 2.5(c) の不行使の約束を並べて持ち、2.5(c) の不行使の約束は同意の文とは別に独立して立つ。同意の文が日本法で特定性を欠くと読まれても、2.5(c) は残る。語を足して特定に寄せる案は効果の差が小さく、7 冊目に試作は置かない —— 本文・2026-12-19） / なし（PMP の行使を許す仕組みの疑い —— ACD に当たる語が無い）。

## 1.560 CC0 の steward の法務責任者は、献呈は作品そのものに効き、予備の許諾はその表現を再利用する誰にでも及ぶと書いた —— MakeHuman の問い（`license-discuss` 2017-10〜11）。§1.463 の母集団の残りを全数に当てた結果（2026-12-19）

§1.463（2026-11-23・portfolio-d7）は、決める側でない差出人の通のうち、ドシエと 8 語連鎖が 1 つも重ならない 60 語以上の通で献呈の語（public domain・dedicat・CC0・Unlicense・waive）に当たる 385 通を点数で並べ、140 通を読み、残る 245 通は読んでいないと書いた。点数づけの道具は repo に残っていない。採掘（700d30）は 2026-12-19 に、census の道具（`census_decision_statements.py`）の関数（`messages`・`own_text`・`is_decider`・`grams`・`message_key`）で同じ条件の母集団を作り直した。ドシエの範囲は `LICENSES/*.md` と `rounds/*.txt` の全部とした。結果は 350 通である。11-23 の後にドシエが引いた通が 8 語連鎖で外れた分だけ減った、と読める（385 通と同じ通の一覧かは照らしていない）。

点数の順位ではなく全数に当てた。献呈の語と ACD の特徴の語（予備の許諾・人格権・特許・学習・撤回・OSD と承認・商標・データベース権・約束・保証・法域）が同じ段落に在る通は 130 通で、その段落を読んだ。残る 220 通には、350 通を件名で 203 の会話にまとめた表（通の多い順の上位 40・会話ごとに共起の無い通の数を添えた）から当たった。ACD に近いと読めた 10 の件名をドシエ（`LICENSES/*.md` と `rounds/*.txt`）に当て、どちらにも無かった 4 つの会話を読んだ。"No rights reserved"（2001・3 通）、"Should governmnet software be Open Source?"（2000・6 通）、"Becoming Public Domain After X Years"（2019・3 通）は、母集団に入った通を全文で読んだ。"MakeHuman, CC0 and AGPL"（2017）は、アーカイブの 7 通を通しで読んだ。

**新しい材料は 1 つで、下の会話である**（7 通を `rounds/2017-10-license-discuss-makehuman-cc0-peters-work-itself-backup-licence-observed.txt` に置いた）。ほかは、ドシエが別の人の文で既に持つ論の言い直しだった。
- (1) CC0 に明示の特許の許諾を足した形への需要: Tzeng 氏 2020-02-28、Morrison 氏 2017-03-01、Karan 氏 2017-03-03（「OSI 承認のライセンス + CC0 + 特許の約束」は煩雑）。`reviewer-positions.md` §1.155 が Markham 氏・Smith 氏・Rosen 氏の文で持ち、`against-2.md` #336 が Smith 氏 2025 の文で持つ（B10）。
- (2) 献呈を認めない法域では、CC0 の許諾の部分が効く: Wilson 氏 2014-04-01（たとえば欧州では、効くのは献呈でなく許諾の部分だろう）。§1.463 の Moen 氏 2012-01-02（献呈が効かない法域と場合のための予備）と同じ向き。Glaser 氏 2020-05-13 は、Unlicense の審査で、フランスに限った文を Unlicense に足す案（Russell Nelson 氏）に「フランスだけではない、CC0 のやり方が正しい」と返した。予備の許諾とは名指していない。
- (3) 受け手の合意なしに免責が効くか: 参加者の 2019-03-25 の通（"GPL developer protections"）。§1.155 の Smith 氏・Rosen 氏 2016（献呈の下でも免責は効きうる）と、台帳 LH-70（承諾の通知の無い合意の成立）が扱う面。
- (4) 商標は放棄せず、許諾しないと書くのが通例: 参加者の 2026-08-07 の通（"Advice for submitting a new license"・ACD の提出より前）。ACD-1.4 の 11.1 *"This Dedication grants no right in any trademark"* と同じ向き。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| [*"The work itself -- in whatever form and whatever the number of copies -- is placed as nearly as possible in the public domain."*](rounds/2017-10-license-discuss-makehuman-cc0-peters-work-itself-backup-licence-observed.txt#L220-L222)、続けて [*"You could try to enforce a license on a particular copy, but you can't enforce it as a matter of copyright and related rights (as defined in CC0)."*](rounds/2017-10-license-discuss-makehuman-cc0-peters-work-itself-backup-licence-observed.txt#L222-L224) | Diane Peters 氏 2017-10-25（Creative Commons の General Counsel と署名） | 献呈は写しでなく作品に効く、という CC0 の steward の側の読み。問いは、MakeHuman の出力を AGPL と CC0 のどちらでも出せるとき、ある写しを献呈し、別の写しを許諾の下に残せるか、だった。ACD-1.4 は 2.1 *"applies to the Work as a whole and to every separable part of it"*、1.3 の *"in any medium and in any form"*、2.2 の *"any copy of the Work that has been made available"* で、同じ型を本文に書く。献呈した作品の別の写しを、著作権に基づく別の条件で縛れないという帰結も同じである。材料ごとに分けるのは 16.2 の狭い通知で、写しごとではない |
| [*"If the expression is licensed under a CC license (or the CC0 back up license, as described here), then that license is available to anyone who reuses that expression as a matter of copyright and the closely related rights as defined in CC0 or the CC license."*](rounds/2017-10-license-discuss-makehuman-cc0-peters-work-itself-backup-licence-observed.txt#L429-L432) | Peters 氏 2017-11-01（下の Cowan 氏の「許諾は付いた写しにだけ効く」を誤りとした） | 許諾は写しに付くのでなく、表現を再利用する誰にでも及ぶ、という読み。ACD-1.4 の 1.6 の *You* の定義 *"means any person or entity exercising permissions under this Dedication"* と、4.1 は同じ型である。**逆側（統合の指摘・2026-12-19）**: CC0 の back up license は放棄が効かない限りで働く予備の許諾で、ACD-1.4 の 4.4 は *"granted independently of Section 3, and not as a fallback for it"* と、許諾を放棄に従わせない。許諾が誰に及ぶかは合うが、予備という形は合わない（予備の形への Perens 氏 2012 の異議と 4.4 の選択は `ACD-1.0.comparison.md` の CC0 の段が持つ） |
| [*"Every license is applicable only to particular copies."*](rounds/2017-10-license-discuss-makehuman-cc0-peters-work-itself-backup-licence-observed.txt#L101)、同じ日の後の通の [*"If it is not, then the permissive license affects only the copies it is attached to."*](rounds/2017-10-license-discuss-makehuman-cc0-peters-work-itself-backup-licence-observed.txt#L371-L372) | John Cowan 氏 2017-10-25（参加者） | 逆側。審査の場の参加者が、献呈と許諾の組を写しの水準で読んだ例である。後の通で、献呈については作品の水準へ言い直したが、許諾の部分を Peters 氏が誤りとした。ACD の組も同じ読み違えを受けうる（B3）。ACD-1.4 は 2.1・1.3・1.6 で、作品の水準と許諾の相手を本文に書いている |
| [*"CC0 does not licence the work but the right to act in the stead of the"*](rounds/2017-10-license-discuss-makehuman-cc0-peters-work-itself-backup-licence-observed.txt#L541-L542) | Thorsten Glaser 氏 2017-11-01（参加者） | 逆側。同じ CC0 の本文を、作者の代わりに振る舞う権利の許諾と読んだ参加者もいた（写しの 542 行目は、所有格の記号が「?」に化けている）。献呈と許諾の組の読みは、参加者の間で割れる（B3）。同じ参加者は 2019-11-24 の "Becoming Public Domain After X Years" でも、CC0 を「作品をライセンスする権利のライセンス」と読んだ（その通の写しは rounds/ に無い） |

**読み。** CC0 の steward の法務責任者は 2017 年に `license-discuss` で、献呈は作品そのもの（形と写しの数を問わない）に効き、予備の許諾はその表現を再利用する誰にでも及ぶ、と書いた。ACD-1.4 は、作品の水準（2.1・1.3）と許諾の相手（1.6・4.1）を、この読みと同じ型で本文に書いている。審査者が「献呈と許諾の組は写しごとに効くのか」と問えば（同じ会話の参加者がそう読んだ）、ACD の答えは本文の文で、CC0 の steward の読みとも向きが合う。

**逆側（同じ重さで）。** (1) 予備の形は合わない。CC0 の back up license は放棄が効かない限りで働くが、ACD-1.4 の 4.4 は許諾を放棄から独立させている（統合の指摘・2026-12-19）。Peters 氏の文が支えるのは「誰に及ぶか」と「作品の水準か」で、「予備か並置か」ではない。(2) Peters 氏は Creative Commons の法務責任者で、OSI の決める側ではない（§1.463 の枠のとおり）。CC0 は 2012 年に `license-review` から取り下げられ（特許の条）、OSI の承認を持たない。CC0 の steward の読みは、OSI の審査で重く読まれる根拠にならない。(3) 同じ会話の参加者 2 人は、同じ組を写しの水準（Cowan 氏）と、作者の代わりに振る舞う権利の許諾（Glaser 氏）に読んだ。献呈と許諾の組は審査の場で読みが割れる型で、ACD の組も同じ問いを受けうる（B3）。(4) Peters 氏は *"as nearly as possible"* と *"as a matter of copyright and related rights (as defined in CC0)"* で限っている。放棄が効く範囲は法域で違い、ACD-1.4 の 3 の効果もこの文では決まらない。(5) 10-25 の通の冒頭 [*"It's the former if you're using CC0."*](rounds/2017-10-license-discuss-makehuman-cc0-peters-work-itself-backup-licence-observed.txt#L220) の the former がどちらを指すかは、問いの並びで割れる。問いの最初の 2 択（写しを献呈し、別の写しに許諾を残せるか / 作品そのものが献呈されるか）で読めば、写しの側を指す。後の 2 文（作品を献呈すれば、どの写しの権利も手放すという自分の理解 / 写しごとに分けられると言うのか）で読めば、作品の側を指す。続く文は作品の側を述べるので、この節は続く文を読みとして引き、the former がどちらを指すかは決めない。

**この節が establish しないこと。** Peters 氏の 2 通は CC0 と CC のライセンスについての文で、ACD の文の読みではない。OSI の審査者が ACD-1.4 の 2.1・1.6・4.1 を同じ型と読むか。作り直した 350 通が、11-23 の 385 通と同じ通の一覧か（点数づけの道具が無いので照らしていない）。語の共起で選んだので、ACD の特徴の語を使わずに同じ論点を述べた段落は、130 通の外に落ちる。共起の無い 220 通のうち読んだのは、件名で選んだ 4 つの会話の通だけである。上位 40 の外の 163 の会話（どれも 2 通以下）は、130 通に入った通を除いて読んでいない。

**反映**: なし（ACD-1.4 の 2.1・1.3・1.6・4.1 は、この読みを本文で既に書いている。予備でない点（4.4）と、CC0 の予備の形への異議は、`ACD-1.0.comparison.md` の CC0 の段と想定問答が既に持つ。Peters 氏の 2 通を comparison の CC0 の段の出典に足すかはドシエの判断で、便で送る）/ §1.463 の「この節が establish しないこと」に補いの印を足した（この節を指す）。

## 1.561 審査中の PMP-SBsSL 1.1 を「よく知られた複数のライセンスの寄せ集め」と読み、目的と構造の違う条を組むと曖昧さを生みうると書いた通 —— Sado 氏 2026-12-19（決める側ではない）。ACD-1.4 の逐語の借用を数えた（2026-12-20）

**方法**: 統合の 2026-12-20 03:37 UTC の取得（PR 9291）で、`license-review` の PMP-SBsSL 1.1 の会話に 1 通が増えた。その通を `rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-19-observed.txt` に置いた。差出人の Shuji Sado 氏は、census の決める側の名簿（`DECIDERS`）に無い（OSI の委員ではないとして外した・`census_decision_statements.py` の注）。ドシエの不利な事実の一覧（against・against-2）には、次の語を当てた: patchwork・collage・cobbl・stitch・mosaic・frankenstein・combin（ライセンス・条の語の近く）。当たったのは against-2 の #280 で、同じ型を、決める側の Fontana 氏 2014 の文で持つ。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| [*"some of the wording is nearly identical to that of Apache-2.0, most notably the definition of Software, which closely follows Apache-2.0's definition of Work."*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-19-observed.txt#L34-L36) / [*"Overall, the license looks rather like a collage of several well-known licenses."*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-19-observed.txt#L37-L38) | Shuji Sado 氏 2026-12-19（参加者・PMP-SBsSL 1.1 の審査） | 物差しは、他のライセンスの語をほぼそのまま持ち込み、組むこと。下の数えでは、ACD-1.4 は長い逐語の借用を持たない |
| [*"I see nothing inherently wrong with this approach. However, combining provisions from licenses with different purposes and structures may introduce legal ambiguities if insufficient attention is paid to the context in which those provisions originally operated."*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-19-observed.txt#L40-L43) | 同じ通 | 前半は組む形そのものを否定しない。後半の懸念（元の文脈を見ずに組むと曖昧さを生む）は、ACD-1.4 の構造に当たりうる。ACD-1.4 は、放棄（3）・許諾（4）・約束（5）・特許の許諾（8）を並置して組む。against-2 の #280 は、Fontana 氏 2014 の *"three different licenses here and combined them into one"* を、同じ論点を扱う条の組の食い違い（2026-11-01 の監査で 3 組）に当てている |

**ACD-1.4 の逐語の借用を数えた（採掘・2026-12-20）。** SPDX の license-list-data の main の `text/<id>.txt` を `gh api` で byte のまま取った。13 本: Apache-2.0・CC0-1.0・MIT・BSD-3-Clause・BSD-2-Clause-Patent・0BSD・MIT-0・BlueOak-1.0.0・UPL-1.0・Unlicense・CC-BY-4.0・MPL-2.0・GPL-3.0-only。`ACD-1.4.txt` の区切り線より下を条（字下げ 2 の行頭の `N.M`）ごとに分け、小文字の英数の語の 6 語の連鎖が、どれかの本文に在るかを数えた（scratchpad の使い捨ての script・repo の道具ではない・2026-12-20 03:4x UTC・origin/main 252d7be49 の木）。初めは行頭の `N.M` だけで分けて 81 条と数えたが、§11 の (c) の続きの字下げ 12 の行（*15.1 requires it to be read; or*）を条の頭に取っていた。ドシエが同じ手順で回し直して見つけ、字下げ 2 の行だけを条の頭にして 80 条に直した（共有する 10 条と最長の 9 語は変わらない）。
- 連鎖を 1 つでも共有する条は、80 条のうち 10 条だった。1.9・4.1・4.2・5.1・5.2・8.1・8.4・13.1・14.1・15.2。
- 最長の重なりは 9 語で、15.2 と CC-BY-4.0 の *reformed to the minimum extent necessary to make it* である。ほかは 6〜8 語の定型句だった（4.1・8.1 の *grants you a worldwide royalty free non*、13.1 の *is provided as is without warranty*、14.1 の *even if advised of the possibility of such*、5.1 の *of action whether now known or unknown*（CC0-1.0）、8.4 の *to make have made use offer*）。
- 当たらない条は 70 条で、定義（1.1〜1.8）・放棄（3）・人格権・AI の条を含む。
- 読み: PMP-SBsSL のように、他のライセンスの定義をほぼ逐語で持ち込む型ではない。

**逆側（同じ重さで）。** (1) 逐語の重なりが少ないことは、構造の借用が無いことを意味しない。ACD-1.4 は、CC0 の放棄と許諾と約束の三段（comparison の CC0 の段）や、Apache-2.0 の特許の許諾の形を、語を変えて取り込む。Sado 氏の懸念の芯は「元の文脈」であり、語を変えて組んだ条にも当たりうる。#280 の監査が見つけた 3 組の食い違いは、まさにその型だった。(2) 語を変えたことには別の代価がある。審査者が既知の語で読めず、条ごとに新しい語の読みを要する（B3 の面）。(3) Sado 氏は決める側ではなく、PMP-SBsSL 1.1 の審査は続いていて帰結が無い。この通は ACD の名を出していない。

**この節が establish しないこと。** ACD-1.4 に、目的と構造の違う条を組んだことによる曖昧さが無いこと。6 語の連鎖の数えは逐語の借用だけを測り、言い換えた借用は測らない。13 本の外のライセンス（CDDL・EPL・EUPL など）との重なり。

**反映**: against #280 の逆側の材料（Sado 氏 2026-12-19 は、参加者による同じ型の 2026 年の言い直しで、組む形そのものは否定しない。ACD-1.4 の逐語の借用は 6 語の連鎖で 80 条中 10 条・最長 9 語。#280 の段に足すかはドシエの判断で、便で送る）。 against-2 #355 の (vii)（2026-12-20・issue 9299）: Sado 氏の通の、PMP の Software の定義が Apache-2.0 の Work の定義をほぼなぞるという指摘を、Smith 氏が OSD 2 に反すると読んだ定義が承認済みの定義と同じ語である材料として、逆側とともに足した。想定問答の OSD 2 の答えにも 1 文。
