---
file: LICENSES/ACD-1.0.review-readings-9.md
audience: OSI license-review / license-discuss participants, licence reviewers, 監査人
last-updated: 2026-12-11
reachable-via: ACD-1.0.review-readings.md
canonical-ref: LICENSES/ACD-1.0.review-readings.md / LICENSES/ACD-1.0.review-readings-8.md / LICENSES/READ-THREADS.txt / LICENSES/AS-OF.md
---

# 採掘の記録の続き（節 1.535 から）

`ACD-1.0.review-readings-8.md` が、§1.533・§1.534 と別の AI の訂正の束で 161,639 B になり、Check 495 の byte の advisory（160,000 B）を越えた（2026-12-04）ので、節 1.535 からの節をここへ置く。節の形・反映の欄・引用の規律は readings-8 と同じ。節番号は readings-8 の続きで、文書をまたいで重ならない（Check 500 が重複を止める）。readings-8 の既存の節は動かしていない（7 つの写しの mirror が readings-8 §1.533・§1.534 を名指しているため）。

## 1.535 譲渡を許諾に服させる約束と、それを受け手が主張できる受益 —— 承認済みの 7 本に約束の型は無く、受益者の明示は CAL-1.0 に在り EPL-2.0 は否む。法は「通常の過程」と「発生後」の受け手しか守らない（議題 88・2026-12-05）

**方法**: 議題 88 は、1.6 草案の 7.2 の最後の文（献呈者は Covered Right と Patent Claim を、献呈に服させてのみ譲渡し、排他的に許諾し、担保に入れる）を、新しい 7.5 の約束に分けた。目的語は「2.3 の届く Patent Claim」に絞った（D）。そして 7.4 の受益の列に 7.5 を加えた（C）。統合の頼みは 2 つ。(i) 承認済みの本文に、許諾者の譲渡の約束の型と、受益者の明示があるか。(ii) 担保が先の非排他の許諾に劣後するかの法源。(i) は、SPDX の license-list-data の 7 本（CAL-1.0・EPL-2.0・MPL-2.0・Apache-2.0・OSL-3.0・UPL-1.0・GPL-3.0-only）を、web-fetch の agent に読ませた。そのあと `gh api` で byte のまま取り、スクリプトで語（assign・transfer・successor・security interest・beneficiar・enforce）を数え直した（`rounds/2026-12-05-approved-licences-transfer-covenant-beneficiary-spdx-snapshot.txt`）。(ii) は、UCC §9-321 を Cornell LII から写した（`rounds/2026-12-05-us-ucc-9-321-licensee-ordinary-course-snapshot.txt`）。35 U.S.C. §261 と特許法 99 条は、既に在る写しを使った。

| 問い | 当たったもの | 結果 |
| :-- | :-- | :-- |
| (a) 許諾者が後の譲渡を許諾に服させると約束する型・承継人を縛る型 | 7 本の全文（successor・security interest は 7 本とも 0 回。assign は CAL-1.0 の User Data の定義と EPL-2.0 の Agreement Steward の役の 2 回だけ） | **0**（7 本の中で）。GPL-3.0 の entity transaction（[*"An "entity transaction" is a transaction transferring control of an"*](rounds/2007-06-license-discuss-gplv3-dibona-submission-patent-downstream-recipients-observed.txt#L484-L484)）は、写しを受けた側が前の者の許諾を受け取る型で、許諾者の約束ではない。**2026-12-10 の追記**: 56 本の全部で数え直すと、CECILL-2.1 の 1 本に型が在る —— *"If these patents are transferred, the Licensor undertakes to have the transferees subscribe to the obligations set forth in this paragraph."*（[写し](rounds/2026-12-10-approved-licences-licensor-non-assertion-recount-spdx-snapshot.txt) の counts B・特許に限る）。この表の 7 本は CECILL-2.1 を含まなかった。 |
| (b) 受け手を第三者の受益者と明示する型 | 肯定例: CAL-1.0 §2.3・§5.2・§7.4。対照例（明示的な否定）: EPL-2.0 §7 | CAL-1.0 §2.3 は [*"Licensor or a Recipient (as an intended third-party beneficiary) may"*](rounds/2026-12-05-approved-licences-transfer-covenant-beneficiary-spdx-snapshot.txt#L32-L32) で、ライセンスを You に対して主張する向き（受け手どうし）。EPL-2.0 §7 は *"No third-party beneficiary rights are created under this Agreement."*（[写しの 61 行](rounds/2026-12-05-approved-licences-transfer-covenant-beneficiary-spdx-snapshot.txt#L61-L61)・長い 1 行の末尾）と否む |
| (ii) 担保権と先の非排他の許諾（米） | UCC §9-321(b) | [*"A licensee in ordinary course of business takes its rights under a nonexclusive license free of a security interest"*](rounds/2026-12-05-us-ucc-9-321-licensee-ordinary-course-snapshot.txt#L17-L17)。ただし (a) の定義は、許諾を業とする者から通常の過程で受けた者に限る（写しの要約の注） |
| (ii) 同（日本） | 特許法 99 条 | [*「通常実施権は、その発生後にその特許権若しくは専用実施権又はその特許権についての専用実施権を取得した者に対しても、その効力を有する。」*](rounds/2026-11-19-jp-chosakukenho-19-20-30-4-tokkyoho-68-78-94-99-snapshot.txt#L46-L46)。後の取得者には対抗するが、「発生後」の語に依る |

**読み。** (1) 7.5 の約束の型は、当たった承認済みの 7 本に前例が無い。7.5 は新しい形で、B10 の「新しさ」の側に数える（不利）。**2026-12-10 の訂正**: 56 本の全部では CECILL-2.1 の特許の譲受人に義務を負わせる約束が 1 本在る（[写しの counts B](rounds/2026-12-10-approved-licences-licensor-non-assertion-recount-spdx-snapshot.txt)）—— 7.5 の型の祖先は 0 でなく 1。ただし特許に限り、著作権や担保には及ばない（「新しさ」の不利は、著作権と担保の側で残る）。(2) 受益者を明示する型は、承認済みの CAL-1.0 に在る。ただし CAL の受益者は、ライセンスの条件を You に対して主張する。7.4 の受益者は、献呈者の約束を献呈者に対して主張する。向きが違う。EPL-2.0 は受益を明示して否むので、承認済みの本文は両方の向きを持つ。(3) 米の UCC §9-321(b) は、担保権から受け手を守るが、その受け手は「許諾を業とする者から通常の過程で受けた」者に限る。ACD の献呈者の多くは、その業の者ではない。日本の 99 条は後の特許権の取得者に対抗させるが、許諾が「発生」していない受け手（まだ行為していない人）を拾うかは、草案の 2.4 の発生の時点の語に依る。本文役が 2026-12-05 に確かめた main の 1.6 草案の §2.4 は *"Everyone holds these licences directly from the Dedicator, whoever supplied the Work, anything derived from it, or a Result, from when the Dedicator applies this Dedication, whether or not that person has yet received any of those things or acted."* で、まだ受け取っていない者・行為していない者も含めて、適用の時に全ての者について生じる形である。ただし議題 89 の T220（10.1 の「適用」を、通知とともに公衆に提供した時と定める案）を採れば、「発生」の時点は公衆への提供の時へ動く。この節の 99 条の読みは、T220 の採否を見て当て直す。**当て直し（2026-12-05・議題 89 の採用 PR 7912 の後の 1.6 草案・sha256 の頭 ec72c01a64ec24b1）**: 採用で、1.6 草案の §10.2 の頭は *"A person applies this Dedication to material only when that person, or another with that person's authority, makes the material available, with such a notice, to the public or to someone who receives it neither on that person's behalf nor under an obligation of confidence, or when it is submitted as a Contribution, as Section 10.4 states."* になった。§2.4 の「適用の時から」（上の逐語）は変わらないので、99 条の「発生」の時点は、通知とともに公衆か、代理でも守秘の下でもない他の人へ提供した時、または Contribution として提出した時である。手元の file に通知を置いただけでは、許諾は発生しない。その時より後に特許権を取得した者に対しては、まだ行為していない受け手も 99 条で対抗できる向きになる（有利）。逆側: 提供の時は事実の争いになりうる（誰が「公衆」か、受け手が守秘の下に在ったか）。提供の前に特許権を譲り受けた者には、99 条は効かない（7.5 の約束と 7.4 の受益の組で、献呈者への請求になる）。**法が守らない受け手が、米日の両方に残る。** 7.5 の約束と 7.4 の受益の組は、そこを献呈者に対する請求で埋める向きで効く。

**逆側。** (1) 7.5 の約束は、譲受人や担保権者を縛らない。違反したときに受け手が持つのは献呈者への請求で、特許そのものを取り戻す道ではない（8.2(c) が「7.5 の違反」の損害を免責の外に置いても同じ）。(2) 7 本は承認済みの一覧の全部ではない。ここでの 0 は、当てた 7 本の範囲の 0 である。(3) 35 U.S.C. §261 の記録の規則が非排他の許諾に当たるかは、写しの範囲では決まらない。担保権者に対する米の優劣の一般則（先の許諾が後の担保に優先するか）は、写していない。(4) UCC の頁は、どの州の採った条文かを示さない。

**この節が establish しないこと。** 7.5 と 7.4 の組が、どの法域で受け手の請求として認められるか。7.5 の新しさが審査で問題にされるか。

**反映**: 1c（議題 88 の採用の一覧の逆側の欄・7.5 の前例は 0・本文役へ）/ 1.6 の表の前例の列（7.5 と 7.4・統合へ）/ 台帳 `ACD-1.6-LEGAL-HOLES.md`（担保と譲渡の行に UCC §9-321 と 99 条の写しの名・ドシエ役へ）/ B10（7.5 の型が承認済みの 7 本に無いこと・ドシエ役へ）。

## 1.536 通知と権利管理情報（RMI）の除去 —— 承認済みの本文で除去を明文で許すものは 0。決める側は 0BSD の「黙示の除去の許し」への反対を退け、米国の 1202 条は知って行う除去だけと書いた。学習と RMI の除去を争う控訴は係属中（T223・台帳 LH-65・2026-12-05）

**方法**: 本文役の T223（1.6 草案の 5.2 に、RMI の除去・改変の許しと、法の力の放棄の第 3 文を足す案）の頼み 3 つに当てた。
- (1) SPDX の license-list-data の 16 本（0BSD・MIT-0・Unlicense・CC0-1.0・MIT・BSD-2-Clause・BSD-3-Clause・ISC・BlueOak-1.0.0・UPL-1.0・Apache-2.0・MPL-2.0・GPL-3.0-only・EPL-2.0・CAL-1.0・OSL-3.0）を、`gh api` で byte のまま取った（**訂正 2026-12-05**: このうち CC0-1.0 は OSI の承認済みではない —— 2012 年に審査から取り下げられた。承認済みは 15 本）（2026-12-05 10:05 UTC）。スクリプトで *remov*・*retain*・*intact*・*keep*・*management information* を当てた。
- (2) 両 list の全期間で、決める側（`census_decision_statements.py` の DECIDERS と宛名）の引用でない行に、通知の除去・保持の語と *copyright management information*・*1202* を当てた（53 行）。
- (3) 著作権法 120 条の 2 と 123 条の写しを置いた（`rounds/2026-12-05-jp-chosakukenho-120-2-123-rmi-crime-complaint-snapshot.txt`）。

| 問い | 当たったもの | 結果 |
| :-- | :-- | :-- |
| (1) 承認済みの本文が、通知・RMI の除去を明文で許すか | 承認済みの 15 本の全文（と、承認済みでない CC0-1.0） | **0**（CC0-1.0 にも無い）。明文で禁じるのは MPL-2.0 §3.4 と EPL-2.0 §3.3。保持を条件にするのは BSD・Apache-2.0 §4(c)・OSL-3.0 §6・CAL-1.0 §4.3 など。保持の条件を持たないのは 0BSD・MIT-0・Unlicense（承認済み）と CC0-1.0（承認済みでない） |
| (2) 決める側が、除去の許しを問題にしたか | Fontana 氏の委員会の報告（2015-10-13・Free Public License = 0BSD） | 0BSD の本質を [*"expectation of a copyright notice and the implicit permission to"*](rounds/2015-10-13-license-review-fontana-committee-report-fpl-observed.txt#L79-L79) remove license notices と書いた。そのうえで政策の反対を退けた: [*"The license is clearly OSD-conformant. I do not find the policy"*](rounds/2015-10-13-license-review-fontana-committee-report-fpl-observed.txt#L82-L82) objections … persuasive（CC0 にも同じ反対は出なかった、と続く）。0BSD は承認された |
| (2) 同（法が通知の保持を求めるか） | Chestek 氏 2022-09-19（在任の表で 2019-02〜2025-03 の委員長・LinShare の会話） | [*"The duty to keep the notice is a contractual duty."*](rounds/2022-09-license-discuss-linshare-chestek-notice-duty-contractual-1202-observed.txt#L33-L33)。米国には保持を求める法は無い。除去が違法になるのは [*"can sometimes be unlawful to remove it, but only if done knowing that"*](rounds/2022-09-license-discuss-linshare-chestek-notice-duty-contractual-1202-observed.txt#L35-L35) 除去が侵害を誘い・可能にし・助け・隠すときだけ（17 U.S.C. 1202 条）、と書いた |
| (2) 同（学習と RMI） | Chestek 氏 2026-08-31（OpenMDW-1.1 の審査） | 学習が open source のライセンスに違反するかを、[*"removal of content management information (not copyright infringement)."*](rounds/2026-08-license-review-openmdw-chestek-cmi-removal-appeal-forcing-outcome-observed.txt#L108-L108) の理論で争う米国の控訴が係属中、と書いた。そのうえで、ライセンスが法の帰結を押し付けることに異を唱えた |
| (3) 日本の刑事と告訴 | 120 条の 2 第五号・123 条 1 項 | 113 条 8 項の罪は営利の目的を要し、告訴が無ければ公訴を提起できない |

**読み。**
- (1) 除去を明文で許す承認済みの本文は、15 本に 0。T223 の第 3 文は新しい一歩である（B10 の新しさの不利）。ただし 0BSD は保持の条件を外し、委員会の報告はそれを「黙示の除去の許し」と呼んで、政策の反対を退けて承認した。明文にするのは、その黙示を言葉にする形である。OSD の上では、0BSD と同じ側に立つ（有利）。
- (2) Chestek 氏の 2022 の文は、通知を保持する義務は契約から来るとし、米国の 1202 条は知って行う除去だけを違法にするとした。ACD は保持を条件にしないので、契約上の保持の義務は生まれない。1202 条 (b) は権利者の授権で外れる（`rounds/2026-11-19-us-17-usc-1202-1203-snapshot.txt`）。T223 の許しは、その授権を本文に書く形である（有利）。
- (3) 2026-08 の文は、学習を RMI の除去の理論で争う道を、決める側が見ていることを示す。ACD の学習の許し（§6）を使う者に向く理論で、T223 の許しは、そこに献呈者の授権で答える（有利）。同じ文は、ライセンスが法の帰結を押し付けることへの異議でもある。ただしその異議は、他人（開発者）に請求が無いことを前提にするライセンスに向いていた。1.6 草案の §5.2 の技術的手段の文は（この節を書いた 2026-12-05 の草案では）"waives any power under such a law to forbid it"（議題 90 の採用で *"waives any power under such a law, or under a law concerning such information, to forbid either"* になった） で、T223 の (a) は同じ形（献呈者自身の、その法の下の力の放棄）を RMI に足す。承認済みの GPL-3.0 §3 も同じ型で、[*"When you convey a covered work, you waive any legal power to forbid"*](rounds/2007-06-license-discuss-gplv3-dibona-submission-patent-downstream-recipients-observed.txt#L218-L218) circumvention … と書く（技術的手段について・提出の本文の写し・有利）。だからこの異議が T223 に当たるのは、文が献呈者以外の者の請求の有無を述べると読まれる場合に限られる（不利の側は狭い。台帳 LH-24 の「法の概念を書き換えられない」の型に近づくのも、その場合である）。
- (4) 日本は 113 条 8 項に授権の除外が無い。ただし刑事は営利の目的を要し、親告罪である。告訴できるのは権利者である。除去を許した献呈者が告訴するかは、本文の約束（2.5）の及ぶ所かに依り、この写しでは決まらない。民事の側と、献呈者でない者（共同の権利者・権利を受けた者）の告訴は残る。

**逆側。** (1) 15 本は承認済みの一覧の全部ではない。0 は当てた本文の範囲の 0 である。(2) 0BSD の承認は「黙示」の許しについてで、明文の許しへの反応は記録に無い。(3) 2026-08 の Chestek 氏は、そのとき委員長ではない。係属中の控訴の結果は、この節は知らない。(4) 日本の告訴しない約束の効果（刑事の手続での扱い）は写していない。

**この節が establish しないこと。** T223 が審査で受け入れられるか。RMI の理論が学習に当たるか。

**反映**: 1c（T223 の前例の欄: 明文の許しは承認済みの 15 本に 0・0BSD の黙示の許しの承認と委員会の報告・「許し + 自分の法の力の放棄」は GPL-3.0 §3 の型・本文役へ）/ 台帳 LH-65（日本の刑事は営利の目的と告訴を要する・米国の 1202 条は知って行う除去だけ・ドシエ役へ）/ B10（T223 の第 3 文は新しい一歩・ドシエ役へ）。

## 1.537 議題 95 の前例 —— 承認済みの 56 本に、立証の負担や推定を置く文は 0、登録の書類に署名する約束も 0。made available の行為者を名指す受け身は APSL-2.0 と Watcom-1.0 の 2 本だけ（T245・T247・T248・2026-12-06）

**方法**: 議題 95（政策の選び）にかける 3 つの試作の前例を、§1.535・§1.536 と同じ 56 本（SPDX の license-list-data・main の head cc4fe1ac）で数えた。`gh api` で byte のまま取り直し（2026-12-06 09:57:34〜09:58:01 UTC）、スクリプトで語の群を当てた。数えと引いた行は [写し](rounds/2026-12-06-approved-licences-burden-made-available-registration-spdx-snapshot.txt) に在る。

| 試作 | 問い | 当てた語 | 結果 |
| :-- | :-- | :-- | :-- |
| T247（1.6 草案の §2.3(b)） | 立証の負担や推定を、許諾者か受け手のどちらかに置く文が在るか | *burden of proof*・*presum*・*onus*・*must / shall prove* | **0 本** |
| T245（1.6 草案の §5.2・§7.1） | *made available* が、誰の手で公開されたかを名指すか | *made / making / make … available* | 23 本に在る。受け身で行為者を名指すのは APSL-2.0 と Watcom-1.0 だけ（[*"made available by Apple under this License"*](rounds/2026-12-06-approved-licences-burden-made-available-registration-spdx-snapshot.txt#L16-L16)）。Apache-2.0 と ECL-2.0 は行為者でなく許諾に結ぶ（[*"made available under the License"*](rounds/2026-12-06-approved-licences-burden-made-available-registration-spdx-snapshot.txt#L24-L24)）。ほかの受け身は行為者を持たない。能動の用法は受け手を行為者にする（CDDL-1.0・RPL-1.5） |
| T248（1.6 草案の §7.5 の後に新しく置く約束の案） | 登録・記録に要る書類に署名する約束が在るか | *regist*・*recordal*・*further assurance*・*perfect*・*execute any*・*sign any* | **0 本**。当たった 4 本は別の用法（EUPL-1.2 の登録された事務所、MPL-1.1・SPL-1.0 の米国で登録した法人、OLDAP-2.8 の登録商標） |

**読み。**
- (T247) 承認済みの本文は、立証の負担を本文で配らない。§2.3(b) の末文（処理されたことだけでは、特徴を学んだ・取り出したことを示さない）は、推定を置くのではなく、一つの事実から結論を引かないと書く形で、推定を置く本文が無いことと合う。献呈者に重い推定を足す案は、承認済みに前例の無い一歩になる（新しさの不利）。「変えない」は前例どおりである。
- (T245) 行為者を名指さない受け身は、承認済みで多数の形である（有利 —— 名指さなくても審査で読まれてきた）。名指す型は、Apple・Sybase が自分の出した物を定義する文で、許諾者の手による公開に限る形である。§5.2 で「献呈者の手で、または献呈者の授権で」と限る肢にも、限らない肢にも、それぞれ前例の型が在る。どちらを選ぶかは前例では決まらない。
- (T248) 署名の約束は承認済みに 0 で、新しさの不利（T223 と同じ型）。法の層の写しは、効く所と効かない所を分けて示す。韓国の特許の通常実施権は登録で後の取得者に対抗できる（118 条・既存の写し）。韓国の著作権の非排他の許諾は、登録できる事項の列に無い（54 条・PR 8126 の写し）。英国の特許は、登録の無い許諾でも、後の者が知っていれば負けず、登録の申請は登録として扱われる（33 条 (1)(c)・(4)・PR 8118 の写し）。

**逆側。** (1) 56 本は承認済みの一覧の全部ではない。0 は当てた本文の範囲の 0 である。(2) 語の数えは、言い換えた文を拾わない。立証の配分を語でなく構造で行う本文（「〜を示した場合に限り」の形）は拾っていない。(3) 前例が 0 であることは、審査がその条を退けた記録ではない。

**この節が establish しないこと。** 議題 95 の票がどちらに落ちるか。T248 の約束が各法域で特定の履行で強制できるか。

**反映**: 1c（議題 95 の T245・T247・T248 の前例の欄: 立証の負担の文は 56 本に 0・made available の行為者は APSL-2.0 と Watcom-1.0 だけ・署名の約束は 0・本文役へ）/ 台帳 LH-69（T248 の効く場: 韓国の著作権は 54 条の列に非排他の許諾が無い・英国は 33 条 (1)(c) の知っていた者に負けない・ドシエ役へ）。

## 1.538 Apertus のスレッドの 5 通目 —— 参照で取り込む条件が後から変えられるなら、取り込む本文は最初から OSD に適合しない。拘束する参照は特定の版だけ（Roland Turner 氏 2026-12-03・参加者・2026-12-06）

**方法**: `readings-8.md` §1.522 は、`license-discuss` の 2026-12 の写し（2026-12-03 01:40 UTC の取得）で "Comments on Apertus LLM Acceptable Use Policy" の 4 通を読んだ。統合の日次の取得（`OSI-EVENTS-2026-12.md` の 12-04 の行）が、その後に 5 通目（Roland Turner 氏 2026-12-03 04:04 UTC・12:04 +0800）が届いたことを記録していた。census はスレッドの単位で読了と数えるので、5 通目は本文で読まれていなかった。全文を [受領文](rounds/2026-12-license-discuss-apertus-aup-turner-incorporation-by-reference-observed.txt) に置いて読んだ。ACD の語は 0。

| 原文 | 誰・いつ | ACD への当て |
| :-- | :-- | :-- |
| [*"incorporated by reference can be altered then the incorporating licence cannot be considered OSD compliant in the first place."*](rounds/2026-12-license-discuss-apertus-aup-turner-incorporation-by-reference-observed.txt#L82-L83) | Roland Turner 氏 2026-12-03（参加者・決める側の DECIDERS ではない） | Apertus の AUP を「再頒布の時に有効な版」で取り込む形への論。後から変えられる条件を参照で取り込むと、許諾者が OSD のどの項目でも後から外せる、とした |
| [*"if the reference is to be binding then only a specific version of that document can be referred to."*](rounds/2026-12-license-discuss-apertus-aup-turner-incorporation-by-reference-observed.txt#L87-L88) | 同 | ITU-R の無線通信規則の例: 拘束する参照は特定の版だけで、「X の最新版」は手引きとしてしか参照できない |

**読み。**
- 1.6 草案の §10.1 の通知は、名と版、または識別子 "ACD-1.6" で特定の版を名指し、「後の版でもよい」の型を持たない。Steward が出す新しい版（§10.5(c)）は別の本文で、既に適用した版の条件を変えない。§7.1 は、献呈者の後の条件・制限・沈黙・不執行が、公開した写しについて与えたものを狭めることを許さない。§5.1 で献呈者は、AUP を含む付随の手段で義務を課さないと約束する。Turner 氏の論の有利な側に立つ（参照で取り込む変えられる条件を持たない）。
- 同じ通は、OSD の適合は取り込んだ条件を含む全体で見るとした。ACD が本文の外に置くもの（FAQ・逐条の説明・ADOPTING）は、本文が取り込まない説明で、拘束しない —— 審査で「取り込んでいるか」と問われたら、本文に参照の語が無いことで答えられる。

**逆側。** (1) Turner 氏は参加者で、決める側ではない。スレッドは Apertus についてで、ACD には触れていない。(2) §10.4 の「別段の表示」は、寄与の提出の時に公開する記録を見る。提出の時の記録に固定され、後から変えられる参照ではない。けれども、記録が本文の外に在ることは、Turner 氏の型の問いを招きうる。(3) 「後の版でもよい」を持たないことは、Steward が欠陥を直した版へ既存の利用者が移れないことでもある（GPL の *or any later version* の利点の裏）。

**この節が establish しないこと。** 決める側が同じ論を採るか。§10.4 の記録が審査で「参照による取り込み」と読まれるか。

**反映**: 入口（想定問答: 参照で取り込む条件を持たない —— §10.1 が版を名指し、§7.1 が後の条件で狭めさせない・ドシエ役へ）/ `against.md` の候補（後の版の型を持たないことの裏 —— 欠陥を直した版へ既存の利用者が移れない・ドシエ役へ）。

## 1.539 AIDL-1.0 の提出（`license-review` 2026-12-06〜07）—— 一目で「Claude が書いた提出」と読まれ、理事の McCoy Smith 氏（個人の資格）は文の出自を偽るなと書き、審査の場を法の編集者と思うなと書き、学習に別の許しが要る法の根拠を問うた（B14・B1・B10・§6・2026-12-08）

**方法**: 統合の日次の取得（2026-12-08 00:49 UTC）で `license-review` の 2026-12 が初めて取れ、census が未読 1 本（このスレッド）を出した。提出（Wang Pu 氏・2026-12-06 00:13 +0800）、Kevin P. Fleming 氏の返信（12-07）、McCoy Smith 氏の返信（12-07）の 3 通を全文で読み、[提出](rounds/2026-12-license-review-aidl-1-0-submission-wang-pu-observed.txt)・[Fleming 氏](rounds/2026-12-license-review-aidl-1-0-fleming-written-by-claude-observed.txt)・[Smith 氏](rounds/2026-12-license-review-aidl-1-0-mccoy-smith-origin-legal-editors-observed.txt) に無改変で置いた。提出の添付 7 つは scrubbed で、リストに載ったのは本文だけ。ACD の語は 0。Smith 氏は 2025-06〜2026-06 の理事会の名簿の全てに載る理事で、審査には個人の資格で加わる（`against.md` #186）。Fleming 氏は決める側の一覧に無い参加者。

| 原文 | 誰・いつ | ACD への当て |
| :-- | :-- | :-- |
| [*"It had to happen eventually... a license submission written by Claude."*](rounds/2026-12-license-review-aidl-1-0-fleming-written-by-claude-observed.txt#L33-L33) | Fleming 氏 2026-12-07（参加者） | 提出は弱点を先に述べ、採用者 0 と法律家のレビュー無しを開示し、LicenseRef の仮の識別子を書き、OSD を逐条で扱う —— ACD のドシエと同じ書き方で、それが一目で AI の文と読まれた（B14） |
| [*"Was it drafted by the submitter, or by an AI system? You should not misrepresent the origin of this text."*](rounds/2026-12-license-review-aidl-1-0-mccoy-smith-origin-legal-editors-observed.txt#L194-L195) | Smith 氏 2026-12-07（理事・個人の資格） | 提出は *"It was drafted by the submitter"* と書いていた。出自の問いは、決める側の人が名指して問う論点になった（B14） |
| [*"You should not expect the OSI or members of the license review list to be the legal editors for your license drafts."*](rounds/2026-12-license-review-aidl-1-0-mccoy-smith-origin-legal-editors-observed.txt#L225-L226) | 同 | B1 の「提出は法律家の目を通す経路ではない」（Chestek 氏 2023 *"not for workshopping a license"*）と同じ向き |
| [*"Under what intellectual property regime is a separate permission needed"*](rounds/2026-12-license-review-aidl-1-0-mccoy-smith-origin-legal-editors-observed.txt#L83-L83) for "training?" | 同 | 学習の明示の許し（AIDL の 3.1(d)・ACD の §6）に、法の根拠を問う |
| [*"license not be applicable to any software or documentation developed with the assistance of Generative AI?"*](rounds/2026-12-license-review-aidl-1-0-mccoy-smith-origin-legal-editors-observed.txt#L39-L40)（Why wouldn't every OSI approved … の続き） | 同 | 「AI の開発」という種類を新しいライセンスの理由にすることへの問い（B10） |

**読み。**
- (B14) 審査の場は、AI が書いた提出を形で見分け、決める側の人は出自を名指して問い、偽るなと書いた。ACD の開示（本文は AI のエージェントが起草した —— `REVIEWERS.md` の "AI drafting and the lists"・`ACD-1.0.submission.md` §E.1）は AIDL の「提出者が書いた」と逆の側に立つ（有利）。逆側（不利・重い）: ACD のドシエの書き方は AIDL と同じ形で、同じく一目で読まれる。読まれることは開示が先に在れば偽りにはならないが、moderator の告知（AI が大半を書いた投稿は拒否する・`AS-OF-INSTRUMENTS.md`）の下で、送る文はオーナーが自分の言葉で書く（`REVISION-PROTOCOL.md` ゲート 0）—— この線の重さが、実際の審査の通で裏づいた。
- (B1) Smith 氏の「法の編集者と思うな」は、委員長の 2023 年の文と同じ向き。逆側（有利）: 同じ Smith 氏は 2019-03-15 に、提出者に法律家を求めるのは参入の障壁で、法律家の起草やレビューは質の保証にならないと書いた（`reviewer-positions.md`）—— 求めているのは法律家ではなく、審査の場に起草の直しを預けないこと。ACD は 5 席の読み・台帳・写しで直しを提出の前に済ませる側に在る。
- (§6・B10) 「学習に別の許しが要る法は何か」への ACD の答えは在る: EU の DSM 指令 4 条 3 項は、権利者が機械可読の手段で留保しない限りの例外で（`rounds/2026-11-16-eu-tdm-and-conflict-of-laws-snapshot.txt`）、ACD の §3.1 は献呈者が留保しないと約束し、§6 は留保の無いことを明文にする —— 許しが要るのではなく、留保されない確かさを与える、と答える形。答えを入口の想定問答に置く必要がある（同じ問いが ACD に来うる）。「AI の開発」という種類を理由にする書き方は、Smith 氏の最初の問いで崩れる —— ACD の新しさは種類でなく、献呈の構造（§2・§3・§8）に置く（B10 の既存の線）。

**逆側。** (1) Smith 氏は個人の資格で、理事会の判断ではない。(2) スレッドは 12-07 で止まっていて、提出者の答えも委員会の勧告も無い。(3) Fleming 氏は参加者で、決める側ではない。(4) 添付（AIDL の本文）は scrubbed で読めず、Smith 氏が「Apache-2.0 と本文の関係が薄い」と書いた比べは照らせない。

**この節が establish しないこと。** AIDL の結果。AI が書いた提出を審査が退けるという規則（そのような規則の文は無い —— 在るのは moderator の告知と、この通の問い）。

**反映**: B14（実際の審査の通で、決める側の人が出自を名指して問い「偽るな」と書いた —— 開示の線とゲート 0 の重さの裏づけ・ドシエ役へ）/ 入口（想定問答: 学習に別の許しが要る法の根拠 —— DSM 指令 4 条 3 項の留保と §3.1・§6・ドシエ役へ）/ B1（Smith 氏 2026 の「法の編集者と思うな」と 2019 の「法律家を求めるのは障壁」を並べる）。

## 1.540 AIDL-1.0 の続き（`license-review` 2026-12-07〜08）—— 提出者が「AI が全部を書き、考えと決定は自分」と開示した後に、決める側の Chestek 氏が「AI が書いた往復は人が見えないので不満、非母語の英語でも人が書いた文がよい」と書いた（B14・入口・2026-12-09）

**方法**: 統合の 12-09 01:0x UTC の日次の取得で `license-review` の 12 月が変わり（`17391938` → `fb592ccc`）、§1.539 のスレッドに 5 通が増えた。5 通を全文で読み、[提出者の開示](rounds/2026-12-license-review-aidl-1-0-submitter-deepseek-disclosure-observed.txt)・[提出者の謝罪](rounds/2026-12-license-review-aidl-1-0-submitter-apology-observed.txt)・[Fleming 氏](rounds/2026-12-license-review-aidl-1-0-fleming-disclose-purpose-up-front-observed.txt)・[Duman 氏](rounds/2026-12-license-review-aidl-1-0-duman-wont-read-observed.txt)・[Chestek 氏](rounds/2026-12-license-review-aidl-1-0-chestek-ai-written-correspondence-observed.txt) に無改変で置いた。ACD の語は 0。Chestek 氏は委員で、2025-03 まで委員長（`reviewer-positions.md`）。

| 原文 | 誰・いつ | ACD への当て |
| :-- | :-- | :-- |
| [*"the ideas and the decisions were mine."*](rounds/2026-12-license-review-aidl-1-0-submitter-deepseek-disclosure-observed.txt#L23-L23) | 提出者（PlainFate）2026-12-07 | Fleming 氏の「Claude が書いた」への返事で、DeepSeek が探し・読み・起草し、考えと決定は自分だと開示した。ACD の開示（本文は AI のエージェントが起草した —— `REVIEWERS.md` の "AI drafting and the lists"）と同じ型の開示 |
| [*"This AI-written correspondence is equally dissatisfying - this is a collaborative, human discipline, so it is dissatisfying to not even see the human reflected in the correspondence. I would much rather see an email written by a non-native English speaker, with all its faults, than an AI-generated text."*](rounds/2026-12-license-review-aidl-1-0-chestek-ai-written-correspondence-observed.txt#L24-L28) | Pamela Chestek 氏 2026-12-08（委員・2025-03 まで委員長） | **開示の後の文**。開示は不満を解かず、往復（correspondence）にも人が見えることを求めた。非母語の英語の不備は、AI の文より望ましいとした |
| [*"it would have been appropriate to indicate that up front so that the list members could decide whether to engage with the email thread or not."*](rounds/2026-12-license-review-aidl-1-0-fleming-disclose-purpose-up-front-observed.txt#L28-L28) | Kevin P. Fleming 氏 2026-12-08（参加者） | 提出者が「承認を期待していなかった・試したかった」と書いたことへ。目的を先に言うべきだった |
| [*"And you can withdraw the license, just send an email saying so."*](rounds/2026-12-license-review-aidl-1-0-chestek-ai-written-correspondence-observed.txt#L30-L30) | Chestek 氏 同 | 提出者が「取り下げる立場に無い」と書いたことへ。取り下げはメールで足りる |

**読み。**
- (B14・重い) 決める側の人が、AI の開示が在っても、往復の文が AI の文であること自体を不満とした。§1.539 の Smith 氏（出自を偽るな）は偽りを問題にしたが、Chestek 氏は偽りの無い開示の後でも人の文を求めた —— 開示だけでは足りない。ACD のゲート 0（オーナーが自分の言葉で書いて送る・AI は送る文を完成品として示さない —— `REVISION-PROTOCOL.md`）は、この文で決める側の人の言葉として裏づく。返信（議論の往復）も同じで、オーナーの非母語の英語で書くことは、Chestek 氏の言葉では欠点でなく望ましい側（入口の根拠になる・有利）。
- (提出の目的) Fleming 氏の「目的を先に言え」は、ACD が承認を求める本当の提出であることを冒頭で言う形で答えられる（ACD は試しの投稿ではない）。逆側: ACD の提出の材料（ドシエ・入口の文書）は大半を AI が書いた —— 送る 1 通をオーナーが書いても、添付と入口の文書が AI の文であることは変わらない。Chestek 氏の文の射程が「往復」（correspondence）だけか、提出の材料にも及ぶかは、この通からは決まらない。
- (取り下げ) Chestek 氏は、取り下げは提出者のメールで足りると書いた —— 提出の後の取り下げの手続きの記録（ACD に要るのは取り下げではないが、提出者の立場を言う文の材料）。

**逆側。** (1) Chestek 氏は委員として書いたが、理事会の判断ではない。(2) 提出者は中学生と書き、承認を期待していなかった —— ACD の場面（本当の提出・成人のオーナー）とは違う。Chestek 氏の不満が、目的を偽った提出への反応と重なっている所がある。(3) Duman 氏は本文を読まないと書いた（参加者・AI の文への拒否の 1 例）。

**この節が establish しないこと。** AI が書いた提出を委員会が退けるという規則（そのような規則の文は無い —— 在るのは moderator の告知と、この委員の文）。Chestek 氏の文が提出の材料（添付・ドシエ）にも及ぶか。

**反映**: B14（決める側の Chestek 氏 2026-12-08: 開示の後でも AI が書いた往復は不満・非母語の英語の人の文がよい —— ゲート 0 の裏づけ・ドシエ役へ）/ 入口（想定問答: オーナーは自分の英語で書く・目的を先に言う —— ドシエ役へ）/ `against.md` の候補（ACD の提出の材料の大半が AI の文であることと、Chestek 氏の文の射程 —— ドシエ役へ）。

## 1.541 OSI の行動規範の改定（2026-12-09）と、AIDL-1.0 のスレッドの Piana 氏（2026-12-09）—— 改定は member を participant へ置き換えただけで AI の文は無い。決める側の Piana 氏は試しの投稿のスレッドを閉じ、提出者を一定期間 moderation にするよう求めた（B14・2026-12-10）

**方法**: 統合の 12-10 03:48 UTC の日次の取得で、行動規範の 2 頁（`/code-of-conduct`・`/codeofconduct`）の *Last modified* が 2026-12-09 に変わり、`license-review` の 12 月が `fb592ccc` → `da2262da` に変わった。2 頁は日次の道具が保った byte から、9 月の写しと同じ切り方で本文を取り出し、12-09 の取得と比べた（[写し](rounds/2026-12-10-osi-code-of-conduct-both-pages-2026-12-09-revision-snapshot.txt)）。Piana 氏の 1 通は[無改変で置いた](rounds/2026-12-license-review-aidl-1-0-piana-close-and-moderate-observed.txt)。ACD の語は 0。

| 原文 | 誰・いつ | ACD への当て |
| :-- | :-- | :-- |
| [*"We'll be updating it to better reflect the use of AI."*](rounds/2026-09-09-license-review-osi-moderators-observed.txt#L37-L38) | OSI moderators 2026-09-09 | 予告。オーナーの計画（ルールの改定を取り込んだ版を本申請に出す）の合図の候補だった |
| [*"List participants are often busy people."*](rounds/2026-12-10-osi-code-of-conduct-both-pages-2026-12-09-revision-snapshot.txt#L86-L86)（`/code-of-conduct` の本文・12-09 までは *"List members"*） | 行動規範 2026-12-09 の改定 | 2 頁とも *member(s)* → *participant(s)* 8 か所と *board member* → *board director* 1 か所だけ。語数は変わらない（789・769）。AI・artificial・LLM・generative・model・chatbot の語は新しい本文に 0（同じ写しの 63〜65 行目の数え） |
| [*"I think this conversation has wasted enough of list members' time and shall be closed, the submitter moderated for a period of time."*](rounds/2026-12-license-review-aidl-1-0-piana-close-and-moderate-observed.txt#L25-L25) | Carlo Piana 氏 2026-12-09（*"personal stance/capacity"* と自分で書く） | 試しの投稿への決める側の判断の提案。§1.540 の Chestek 氏・Fleming 氏の後 |
| [*"If one wants to learn how the process works, they can read many years of list discussions and can even politely ask for advice. Poking the list for test is not within the realm of acceptable actions, methinks."*](rounds/2026-12-license-review-aidl-1-0-piana-close-and-moderate-observed.txt#L27-L27) | 同 | 過程を知る道は、長年の議論を読むことと、丁寧に助言を求めること |

**読み。**
- (ルールの改定) 12-09 の行動規範の改定は、9 月の予告の「AI の使い方の反映」を含まない。オーナーの「ルール改定を取り込んでから本申請」の合図としては、**この改定は取り込むべき中身を持たない**（語の置き換えだけで、ACD の提出の材料の規則の文は変わらない）。この改定の後に 2 つの読みが並び、頁はどちらも決めない —— (i) 別の手入れで、予告の AI の更新はまだ来る。(ii) 12-09 の改定で手入れは終わり、行動規範に AI の新しい規則は置かれなかった（B14 は 9 月の告知と運用の側に残る）。どちらも頁から決まらず、オーナーの条件（ルールの改定を取り込んでから本申請）を満たした証拠ではない（`AS-OF.md` の行動規範の行と同じ語）。「取り込むべき中身を持たない」は 12-09 の改定そのものについての事実で、条件の判断ではない。B14（moderators の 2026-09-09 の告知）は、行動規範の本文ではなく告知と運用の側に在るまま。
- (Piana 氏) 試しの投稿は許される行為の外、とする決める側の人の文。ACD は試しの投稿ではなく、承認を求める本当の提出（§1.540 の Fleming 氏の「目的を先に言え」と同じく、冒頭で言える）。Piana 氏が勧める「長年の議論を読む」は、ACD の採掘が既にしていること（候補 862 本の全部を読んだ —— `AS-OF.md`）で、有利な材料。
- 逆側: Piana 氏は個人の立場と書き、理事会や委員会の判断ではない。モデレーションの提案が実際に行われたかは、この通からは分からない。行動規範が *participants* へ改めたことが、AI が書いた投稿の扱い（B14）について何かを意味するかは、本文に語が無いので読めない —— 意味を読み込まない。

**この節が establish しないこと。** (i) と (ii) のどちらか（予告の AI の更新がまだ来るのか、手入れが終わったのか）。日次の監視の外の頁については、2026-12-10 に web-fetch で確かめた範囲に限る —— opensource.org の `/lists`（*"Last modified on March 26, 2024"*）と公開の場の方針 `/public_archives_policy/`（*"Last modified on January 25, 2023"*）は変わっておらず、どちらにも moderation・AI の文は無い。`/lists` の license-review・license-discuss の項の「Code of Conduct」のリンク先 `/codeofconduct/licensing/` は HTTP 404（古いリンク）。lists.opensource.org の listinfo（リストの設定と運用の側）は見ていない —— 「規則が無い」とは書かず、「opensource.org の頁に文が無い」とだけ書く。

**反映**: B14（行動規範は 2026-12-09 に改定されたが AI の文は無い —— 告知の側の規則のまま・ドシエへ）/ 入口（試しの投稿ではないことを冒頭で言う —— §1.540 と同じ・ドシエへ）/ なし（ルール改定の取り込み: 取り込む中身が無いことを AS-OF の行動規範の行に書く —— 統合の日次の PR）。

## 1.542 AIDL-1.0 の取り下げ（`license-review` 2026-12-09）—— 決める側の批判（§1.540・§1.541）の後に、提出者が正式な審査から取り下げた（B14・2026-12-11）

**方法**: 統合の 12-11 の日次の取得で `license-review` の 12 月が `da2262da` → `3cdec9fc` に変わり、新しい件名の 1 通が増えた。[無改変で置いた](rounds/2026-12-license-review-aidl-1-0-submitter-withdrawal-observed.txt)。census の候補は 862 本のまま —— このスレッドは提出者の 1 通だけで、決める側の文を含まないので候補の外。ACD の語は 0。

| 原文 | 誰・いつ | ACD への当て |
| :-- | :-- | :-- |
| [*"Please treat this submission as withdrawn from formal review. I will revise it and resubmit in the future if appropriate."*](rounds/2026-12-license-review-aidl-1-0-submitter-withdrawal-observed.txt#L27-L27) | 提出者（PlainFate・署名は Wang Pu）2026-12-09 | §1.540 の Chestek 氏の [*"And you can withdraw the license, just send an email saying so."*](rounds/2026-12-license-review-aidl-1-0-chestek-ai-written-correspondence-observed.txt#L30-L30) のとおり、メールで取り下げた |

**読み。** (B14) AI が書いた提出は、決める側の 2 人（Chestek 氏・Piana 氏）と参加者の批判の後、提出者自身が取り下げた。委員会が却下したのではない —— 却下の判断の記録は無い。ACD の場面との違い（試しの投稿ではない・オーナーが自分の言葉で書いて送る —— ゲート 0）は §1.540・§1.541 のまま。
**逆側。** 取り下げは提出者の選びで、委員会が AI の書いた提出を却下する規則の記録にはならない（§1.541 の「establish しないこと」と同じ）。提出者は「直して出し直す」と書いた —— 同じ提出者の次の版が来れば、決める側が AI の書いた文をどう扱うかを見る材料になる（監視を続ける）。

**この節が establish しないこと。** 委員会が取り下げを受けたこと（受領の確認の通はアーカイブに無い）。AI の書いた提出の扱いの規則。

**反映**: B14（AIDL-1.0 は決める側の批判の後に提出者が取り下げた・却下の記録は無い —— ドシエへ）/ なし（ACD の本文と入口の変更は無い・次の版の監視は統合の日次で）。

## 1.543 PMP-SBsSL 1.1 の審査（`license-review` 2026-12-15）—— 人格権を明示した帰属なしのライセンスに、決める側の Piana 氏が「人格権は在る所では放棄できず、PD の献呈の証書のつまずきどころ」、Chestek 氏が「事業体の名を冠したライセンスはもう承認しない」「specificity は解くより多くの問題を生むことがある」、参加者の Fleming 氏が「CC-0 との比較を」と書いた

**方法**: `license-review` の 12 月の写し（`~/osi-archive-cache`）が 10 → 17 通に増え、増えた 7 通は 1 本のスレッド（提出 1・返信 6・どれも 12-15）。`add_round.py` で[無改変で置いた](rounds/2026-12-license-review-pmp-sbssl-1-1-review-observed.txt)。引用の行は引用（`>`）でない行。決める側・参加者の区別は §1.540・§1.541 の書き方に合わせた。

| 原文 | 誰・いつ | ACD への当て |
| :-- | :-- | :-- |
| [*"The intended gap is a simple no-attribution license with explicit, narrowly limited treatment of moral rights across jurisdictions. 0BSD and MIT-0 already permit no-notice use"*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-observed.txt#L33-L36) | 提出者（Maximilian Wolff 氏・個人の立場）2026-12-15 | 隙を「人格権の明示の扱い」に置く提出。ACD は 2.6 で人格権を放棄し、同意し、2.5(c) で約束する —— 同じ面を扱う |
| [*"A lawyer assisted me; I wrote the license text. It has not received a separate formal legal review."*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-observed.txt#L61-L62) | 同 | 提出の材料に法律家の関わりを書いた型。ACD の B.0 の「法律家は読んでいない」と同じ面 |
| [*"It would be useful if you also provided a comparison against CC-0, which is intended to fill the same need."*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-observed.txt#L129-L129) | Kevin P. Fleming 氏 2026-12-15（参加者） | ACD は `ACD-1.0.comparison.md` で CC0 を「意図で最も近い」と比べている —— 求められる比べの型を既に持つ |
| [*"I believe also that the OSI no longer approves licenses that are named for an entity."*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-observed.txt#L179-L180) | Pamela Chestek 氏 2026-12-15 | ACD の名は *Autonomous Commons Dedication*（草案の題）で、事業体の名を含まない |
| [*"moral rights, where they exist, are AFAICT all non-waivable, can't be assigned. … This is one of the stumbling points of all PD dedication deeds."*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-observed.txt#L251-L251) | Carlo Piana 氏 2026-12-15（*"personal opinions and capacity"* と自分で書く） | ACD の 2.6 の放棄に直に当たる |
| [*"Sometimes specificity causes more problems than it solves."*](rounds/2026-12-license-review-pmp-sbssl-1-1-review-observed.txt#L314-L314) | Pamela Chestek 氏 2026-12-15 | 原文と形を定義して許諾を形ごとに書いた文が、どの形にも当たらない物を生む、という指摘の結び（L298〜L313）。議題 116 の物差しに当たる |

**読み。**
- (人格権・Piana 氏) 「放棄できない」は ACD の 2.6 の第一の肢（*waives*）に当たる。ACD は放棄だけに頼らない —— 同じ 2.6 が *"consents, at any time, … to every act or omission … that would otherwise infringe them"* と同意を重ね、2.7 が各肢を *"in its own right, cumulatively, for every jurisdiction, and to the fullest extent the law permits"* で独り立ちさせる。放棄が効かない所でも同意が残る形で、Piana 氏の指摘は ACD が既に前提にしている。残る隙（同意も予見できる変更に限られる法域・遺族の訴え）は開示の一覧の 1 項（LH-6・*Core of moral rights*）が英語で既に開示している。
- (人格権・逆側) Piana 氏は「すべての PD の献呈の証書のつまずきどころ」と書き、帰属は *"a condition for the copyright grant, not a reinforcement of the equivalent moral right"* と考えるべきだとも書く。ACD は帰属を条件にしない（4.4 *"however phrased, including for attribution or citation, is not a condition"*）ので、この型の答えを取らない。同意の重ねが審査で足りると読まれるかは、この通からは分からない。
- (名・Chestek 氏) 「事業体の名」の規則は ACD に当たらない（名は事業体でなく、Dedicator の名も入らない）。この規則が書かれた場所（理事会の決定か、委員会の運用か）はこの通には無い。空白を均した 512 か月の写しを *"named for/after (an|a|the) entity/company/organization/…"* の型で数えると、この 1 通だけが当たった —— 型の外の言い方は数えていない。
- (CC0・Fleming 氏) 「同じ必要を満たすものとして CC-0 と比べよ」は、ACD の提出でも同じ問いが来る見込みを示す。比べは `comparison.md` に在るが、提出の材料（B.0）から CC0 の比べを指しているかは、ドシエが照らす。
- (specificity・Chestek 氏) 定義を細かく置くことが、意図しない隙を作るという指摘。ACD の草案は定義の節（1.1〜）を持ち、main の草案で 5,489 語（議題 122 の採用の前）。議題 116 の「同じ効果なら短い方」と同じ向きで、短縮の採否（codex の PR 8969 など）の逆側でなく、順側の材料。
- (法律家) 提出者は「法律家が手伝ったが別の正式な法的レビューは無い」と書いた。この通の返信はこれを論じていない —— 法律家のレビューの要否について、この審査は何も示さない（§1.141 の 2007-12 の要件の外れはそのまま）。

**この節が establish しないこと。** PMP-SBsSL の結論（12-15 の時点で審査は始まったばかり）。Chestek 氏の「事業体の名」の規則の出典。Piana 氏の人格権の読みがイタリア法の外でも同じか（本人は *"where they exist"* と限る）。ACD の同意の重ねが審査で足りると読まれること。

**反映**: 入口・提出の材料（CC0 との比べ —— REVIEWERS は既に `comparison.md` を指す。B.0 は CC0 の名だけで冊を指していなかったので、ドシエが PR 8984 で *Nearest approved licences* の行に冊を足した）/ なし（人格権は 2.6・2.7 と開示の一覧の LH-6 が既に持つ・名は当たらない）/ 議題 116 の材料（Chestek 氏の specificity —— 本文と統合へ）。

## 1.544 決める側の未引用の通（census の順位表・点 ≥ 5 の 39 通）—— Chestek 氏（2026-06）の「holder とは何か」は ACD の *hold* に当たる。Behlendorf 氏（2002）は Apache 2.0 の起草中に、寄与者の特許の許諾が後の派生物へ広がる懸念を書いた（1.6 草案 2.3 の時点の限りの理由）。Rosen 氏（2007）は公有の献呈より「承認済みライセンス + 条件の放棄」を勧めた（B10 の逆側）（2026-12-17）

**何を読んだか。** `census_decision_statements.py threads` の `unquoted-decider.ranked.tsv`（`~/osi-archive-cache` の 2026-12-17 03:59 UTC の写し・候補の外で決める側の通のうちドシエに 8 語連鎖の無い 40 語以上の通 1,183 通、点 = B_TOPICS の語の回数）の点 ≥ 5 の 39 通を全部、引用の行（`>`）を除いて読んだ（2020 年以前 37 通・2021 年以降 2 通）。2021 年以降の点 ≥ 5 は `review-readings-2.md` §1.257（2f の 2021〜2023 年）と §1.211 の前後で読み残した 2 通だけで、2020 年以前は d7 の 43 通（`review-readings.md`）の外を系統立てて読んだ記録が無かった。年の分布（1,183 通）は 2019 年 238・2020 年 87・2018 年 82・2017 年 77・2009 年 73 ほか。8 通を `rounds/` に無改変で置いた（下の各項）。

**読み（ACD に当たるもの）。**

1. **Chestek 氏 2026-06-21（`license-discuss` "Linkumori Free License, Version 1.0 – Submission for OSI Review"・License Committee の委員・元委員長（在任の表で委員長は 2019-02〜2025-03・2026-06 の委員長は McCoy Smith 氏））** —— 起草の一般の指摘として *"What is the reason for changing "copyright owner" to "copyright holder"? I don't know what a "holder" is but I do know what an "owner" is. Is a non-exclusive licensee a "holder"?"*、*"Don't mix language from different licenses."*、Apache の特許の許諾に足した *"run, modify"* について *"The Apache patent license grant lists all of the US exclusive rights of a patent owner, so what do "run" and "modify" add?"*（受領文は置いていない —— 2026-06 の月の写しで足りる・逐語はアーカイブに当てた）。**ACD に当たる所**: ACD-1.4 の §1.4 は Dedicator を *"to the extent that person or entity holds or may hold Covered Rights"*、1.6 草案は §1.6 の Covered Rights の定義 *"every right in the Work that the Dedicator holds or may come to hold"* と §10.3 *"material in which they hold or may hold rights of their own"* —— 権利の主体を *hold* で書く（空白区切りで 1.4 に *hold* の形 20 回・*own* の形 15 回、草案に 16 回・14 回）。非独占の利用許諾を受けた人が ACD を適用したとき、その許諾が *"right in the Work"* に当たるかを、本文は語で決めていない。**有利な面**: 効果は保護の向きに決まる —— 1.6 草案の §6.1 *"This Dedication affects no right held by a person other than the Dedicator"*（1.4 も同じ趣旨）なので、非独占の許諾を受けた人の適用は本当の権利者の権利に及ばず、受け手はその人が与えうる以上を得ない。特許の側は *"controls"* を使い（1.4 §8.5 は *controlled* を定義する）、Chestek 氏が問う型の不確かさは著作権の側にだけ残る。**不利な面**: 委員会の委員で元委員長の 1 人が、まさにこの語を「分からない」と書いた記録である。審査で同じ問いが来る見込みは、この 1 通から高いと読める（Chestek 氏はこの提出者に向けて書いていて、ACD を読んではいない）。動詞の列（1.6 草案の §2.3 *"make, have made, use, offer, sell, lend, lease, import, export, keep, possess, and otherwise practise or transfer"*・T94 で 2026-11-16 に足した）にも *"what do … add?"* が向きうる —— 米国の特許権の列より長い。各語が何を足すか（英国・ドイツの特許法の「保持・占有」など）の理由がドシエのどこに書かれているかは、この節では確かめ切っていない。

2. **Behlendorf 氏 2002-11-18（`license-discuss` "MPL section 2.2, and patent grants on derivative works"・Apache License の次の版を起草中）**（`rounds/2002-11-license-discuss-mpl-2-2-patent-derivative-behlendorf-observed.txt`）—— *"The root question for us (Apache) is, does a contributor grant need to explicitly state that a grant of a patent license on a contribution applies to derivative works of the resulting "contributor version". If that's the case, some say we need to limit the types of derivative works it can apply to, since allowing any derivative work to carry the patent grant would mean that anyone with a commercial product who wanted to use that patent without paying could do so by pulling the right Apache code into their own."*、*"we'd really prefer not to invent new language here"*。**ACD に当たる所**: 1.6 草案 2.3 の末文（Contribution ごとに、組み合わせの相手を *"the material it was submitted for inclusion in, taken as it stood when that Contribution was first included in it"* に限る・議題 121・122・124）と CHANGES の項 1.6-92 *"The same as Apache-2.0 Section 3 in limiting the combination"*。Apache 2.0（2004）の第 3 条の *"with the Work to which such Contribution(s) was submitted"* がなぜ在るかを、その起草の側の人が 2 年前に書いた記録である。**有利な面**: 2.3 の時点の限りは、寄与者の許諾が「プロジェクトの後の成長の全部」に広がる読みを閉じる —— ASF が恐れた「正しいコードを取り込めば誰でも特許を無償で使える」を寄与者の側で防ぐ向きで、承認済みの先例（Apache 2.0）と同じ理由を持つ。**逆側**: これは 2002 年の起草中の問いで、ASF がどの案を採った理由かは書いていない。Behlendorf 氏が当時 OSI の役にあったかはこの通から確かめていない（census は決める側として数える）。2.3 (a) の一般の語（*"designed, documented, or reasonably expected to be used"*）は Apache に無い広がりで、この通はそれを支えない。

3. **Behlendorf 氏 2007-04-30（`license-discuss` "For Approval: Educational Community License 1.0"）**（`rounds/2007-04-license-discuss-ecl-1-0-behlendorf-employers-observed.txt`）—— *"I think we can avoid needing to approve a new license here"*、*"you're unnecessarily pushing a detail of whose patents and copyrights you've collected on the front end (a purpose served by the various Contributor Agreements out there, like Apache's) into the license agreement on the back end"*、使用者を外し寄与者の個人に義務を負わせる案と *"You'd owe it to your users to get very specific about who those Contributors were - perhaps publicly publishing the list of who signed contributor agreements."*。**ACD に当たる所**: 1.6 草案の §10.4 は逆の設計で、*"Each person on whose authority, the submitter's own included, a Contribution is submitted applies this Dedication to it"* —— 使用者も Dedicator にする（1.4 §2.6 は提出した人だけ）。除外された素材とその人を *"identify"* する約束（10.4）は、Behlendorf 氏の「誰が寄与者かを具体的に示す」と同じ向き。**不利な面**: 寄与の受け入れの手続き（CLA の役）をライセンス本文に入れることへの、決める側の否定的な見方の記録で、10.4 の長さ（B3・B13）と重なる。**有利な面**: Behlendorf 氏の懸念は ECL が「寄与者」に義務を課し使用者が受けられないことだった。ACD の 10.4 は条件でなく献呈で、使用者の側に「義務を果たせない」型の問題を作らない。どちらにせよ、2007 年の 1 通は 1.6 の 10.4 を読んだものではない。

4. **Rosen 氏 2007-07-26（`license-discuss` "Near Public Domain license"）**（`rounds/2007-07-license-discuss-near-public-domain-rosen-waiver-observed.txt`）—— *"Dedicate your works to the public domain if you insist, but it is so easy to say: "Licensed to the public under the BSD license.""*、*"public domain dedications leave all that out"*（名と商標の保護）、*"Copyright owner hereby waives the right to enforce the conditions of the BSD license."* と *"At least that way the BSD's important warranty disclaimers would continue to apply, and the author would have all the other legal benefits of using a license rather than some public domain dedication for which the copyright law has made no provision."*、*"This technique of expressly waiving enforcement of license conditions can be used with those licenses too. And it doesn't require OSI's approval of a new license to do so."*。**ACD に当たる所**: B10（新しいライセンスを出すだけの差があるか）の逆側の型 ——「承認済みの文 + 条件の放棄で足りる」。2007 年の時点の OSI での役は、この通からは確かめていない（署名は法律事務所）。**有利な面**: Rosen 氏が公有の献呈に欠けると挙げた 3 つ —— 許諾としての法的な足場、責任の否認、名と商標 —— を ACD は本文に持つ: 1.4 §4.4 *"The licence in Section 4.1 is granted independently of Section 3, and not as a fallback for it"*、§14 の大文字の否認、§11 の商標と名。また Rosen 氏の「条件の無い承認済みの文」はその後 0BSD（2015）と MIT-0（2020）として承認された —— 承認済みの先例が在ることは B10 の比べ（`comparison.md`）に既に在る。**不利な面**: 「新しいライセンスの承認は要らない」は、B10 の問い（承認済みの文で同じことができないか）を決める側が 2007 年に既に立てていた記録で、ACD の特許（§8）・計算利用（§6）・データベース権（§7）の差が「その差のために新しい文が要るか」を問われる形は変わらない。

5. **Fontana 氏 2017-08-28（`license-discuss` "NOSA 2.0, Copyfraud and the US Government"・個人のアドレス）**（`rounds/2017-08-license-discuss-nosa-copyfraud-fontana-cc0-observed.txt`）—— *"CC0 itself does not eliminate the problem your colleagues say they are concerned about, because CC0 assumes copyright ownership."*、*"CC0 is designed for the case where copyright ownership is likely or plausibly present but the owner wishes to get as close as possible to waiving all of their rights."*、権利が無いかもしれない素材の通知の例として *"The following material may not be subject to copyright in the United States under 17 U.S.C. 105. To the extent it is subject to copyright, it is released under the following open source license: [...]"*。**有利な面**: ACD は権利の在否を前提にしない形を既に持つ —— ACD-1.4 の §1.4 *"holds or may hold"*、1.6 草案の §8.1 *"THE DEDICATOR DOES NOT WARRANT THAT ANY RIGHT SUBSISTS IN THE WORK, THAT THE DEDICATOR HOLDS ANY RIGHT IN IT"*。Fontana 氏が示した「権利が在る範囲で」の型に近い。**逆側**: Fontana 氏の論点は米国政府の著作物（17 U.S.C. 105）で、ACD の利用者の典型ではない。項 1 の *hold* の問いは、この型でも残る。

6. **Fontana 氏 2018-10-16 の 2 通（`license-review` "Please rename "Free Public License-1.0.0" to 0BSD."・本人が *"When I got appointed to the OSI board"* と書く）**（`rounds/2018-10-license-review-rename-fpl-0bsd-fontana-spdx-observed.txt`・`…-fontana-cc0-name-observed.txt`）—— *"SPDX is not a license certification or license recognition authority. It does not vet or approve licenses."*、*"Inclusion of a license in the SPDX identifier list does not signify approval."*、*"OSI certifies licenses (as conforming to the Open Source Definition); SPDX maintains a list of license identifiers"*、CC0 について *"There was a discussion of CC0 on this list which was largely negative, and Creative Commons decided to withdraw the license before the OSI could act on it."*、承認は *"naturally using the name proposed by the submitter"* で、同じ文が別の名で先に使われていたことを *"probably no one involved in the discussion knew"*。**有利な面**: B11（SPDX へ出していない）は OSI の判断の材料ではない、という読みを決める側の文が支える。CC0 の記述は Phipps 氏 2014 の *"not an OSI denial"*（`against-2.md`・`comparison.md`）と同じ向き。**逆側**: 同じ文で CC0 の議論を *"largely negative"* と書く —— 献呈の型への当時の反応の記録で、ACD の入口が CC0 を「拒否されていない」とだけ書くなら、この半分も同じ重さで置く。名の先行の使用は、ACD では略称の点検（§1.254）が既に扱い、文の同一性の問題（FPL と 0BSD）は ACD に無い。

7. **Smith 氏 2016-08-17（`license-discuss` ARL OSL 0.4.0）**（`rounds/2016-08-license-discuss-arl-osl-smith-doj-disclaimer-observed.txt`）—— *"a pretty concrete example of the USG understanding that a disclaimer of liability is not null and void just because the materials for which liability is disclaimed is not licensable because it is in the public domain."*。**有利な面**: §3 の放棄の後も §14 の否認が立つ設計（草案では 2.1 と 8）を支える観測。**逆側**: 政府の慣行の観測で、否認が効くという判決ではない。2017-11-06 の Smith 氏（License Zero の審査）は否認が UCC の *conspicuous* を満たすかを問い *"There's a reason why fairly specific language, and the SHOUTING ALL CAPS, has become ubiquitous"* と書いた —— ACD の否認（1.4 §14・草案 8.1・8.2）は大文字で、この問いには当たらない。

8. **Behlendorf 氏 2007-07-06（`license-discuss` "For Approval: Open Source Hardware License"）**（`rounds/2007-07-license-discuss-oshw-behlendorf-not-only-software-observed.txt`）—— *"I never took that to mean that the licenses could only be applied to software."*、Apache 2.0 の *Source* の定義を引き *"I guess we should have made that "works distributed under this license" rather than "software distributed under this license""*。**有利な面**: ACD-1.4 の §1.3 の *"source code, object code, documentation, data, metadata, audiovisual material"* が B15（主題がソフトウェアの外へ伸びる）に当たるとき、承認済みのライセンスの起草の側にもソフトウェアの外へ使う読みがあった記録。**逆側**: B15 の根拠は 2023 年の理事会の理由で、2007 年の 1 人の見方はそれを覆さない。同じスレッドの Randal 氏（2007-07-05）は *"you want to use terms describing the "work" that are relevant to hardware"* と、主題ごとの語を求めた。

**ACD に新しい論点の無かった通（30 通）**: IPA Font（2009・Perens 氏 4 通・Tiemann 氏 —— 差分でしか配れない派生物は OSD 4 の外。ACD は条件を持たない）、MXM（2009・Piana 氏・Rosen 氏・Nelson 氏 —— BSD の黙示の特許許諾。ACD は明示の許諾）、AFL と GPL（2003・Rosen 氏 2 通 —— 相互防衛の解除と商標）、OSL 3.0 の帰属（2005）、仕様と特許（2005・Rosen 氏 2 通）、BIPL（2006）、OZPLB（2004・メールの機密の注記）、ARL の残り（2016〜17・Rosen 氏 2 通・Smith 氏 1 通 —— §1.155〜§1.158 で読んだ主題）、TGPPL（2009・Nelson 氏 2 通）、PostgreSQL 変種と cohort の案（2007・Tiemann 氏）、OSHW の残り（Randal 氏 2 通・Nelson 氏・DiBona 氏）、CAL の Beta 2・Beta 4（2019・Berkus 氏・Chestek 氏 —— Chestek 氏 2019-12-06 の理事会の経緯と Berkus 氏の *"completely noncontroversial"* は返信の引用として `rounds/2019-04-license-review-cal-approval-observed-*of61.txt` に既に在る）、License Zero の書き直し（2017・Smith 氏 —— 項 7 の否認の大文字の問い）、SSPL と提出者の事業モデル（2019・Smith 氏 *"the license should stand or fall based on whether it conforms to the OSD & whether the drafting is sufficiently rigorous and clear"* —— 有利な基準の 1 つとして記録する）、Kuhn 氏 2022-12-12 の準拠法の条項への反対（ACD は ACD-1.4 の §15.3 *"This Dedication specifies no governing law and no forum."* で、主題はドシエに既に在る）。

**この節が establish しないこと。** どの通も ACD を読んでいない。Chestek 氏の *holder* の問いが ACD の審査で来ること。Behlendorf 氏の 2002 年の懸念が Apache 2.0 第 3 条の文の直接の理由であること（起草中の問いで、採った理由の記録ではない）。2002 年・2007 年の Behlendorf 氏と 2007 年の Rosen 氏の OSI での役（census は決める側として数えるが、各年の役はこの節で確かめていない）。順位表の点は読む順の目安で、点 < 5 の 1,144 通は読んでいない。

**反映**: 本文と台帳へ（項 1 —— 1.6 草案の *hold* の主体が非独占の利用許諾を受けた人を含むかと、特許の動詞の列の各語の理由の在りか。採否は合議の型・語数の上限 5,644 の内か errata か）/ 不利な事実の一覧へ（項 1 の Chestek 氏の問い・項 4 の「新しいライセンスの承認は要らない」・項 6 の CC0 の *"largely negative"* —— ドシエ・PR 9010 で `against-2.md` の 342〜344 番と `objection-map.md` O84〜O86 に入れた）/ 変更の一覧の項 1.6-92 の理由へ（項 2 —— 本文）/ なし（項 5・7・8 は既に在る設計を支える観測・項 3 は 10.4 の両面の材料として残す）。

## 1.545 決める側の未引用の通（同じ順位表の点 4 の 21 通）—— Perens 氏（2018）は承認を「OSD を満たし、ほかに合理的で、法廷で驚きを生みにくい」と共同体に知らせるものと書いた（B1・B5）。Nelson 氏（2008）は「人は公有より強い帰属の管理を望む」（B2）、Brasseur 氏（2020）は SPDX と OSI の手続きは並行（B11）（2026-12-17）

**何を読んだか。** §1.544 と同じ順位表（`unquoted-decider.ranked.tsv`・2026-12-17 03:59 UTC の写し）の点 4 の 21 通を全部、引用の行を除いて読んだ。4 通を `rounds/` に無改変で置いた。点 ≤ 3 の 1,123 通は読んでいない。

**読み（ACD に当たるもの）。**

1. **Perens 氏 2018-05-04（`license-review` "Resolution on NOSA 2.0"・2018-05-07 の同じスレッドの署名は *"license review committee member, co-founder, Open Source Initiative"*）**（`rounds/2018-05-license-review-nosa-resolution-perens-imprimatur-observed.txt`）—— *"OSI's imprimatur does not block NASA from making releases. It only advises the Open Source community that the license should be accepted, meaning that it fulfilled the OSD requirements and is otherwise reasonable and likely not to yield surprises in court."*、公有の素材を契約で縛る説について *"This thesis of contractually restricted material in the public domain, however, is still undetermined law. Attorneys have opinions but courts have not ruled. So, I can't say that the license will behave as intended in court."*。**不利な面**: 承認の意味に OSD の外の「法廷で驚きを生みにくい」を数える決める側の記録で、法律家のレビューの無いこと（B1）と、§3 の放棄と §4 の許諾の法の説明（B5）に当たる。**有利な面**: NOSA の論点は「公有の素材に契約で条件を付ける」ことで、ACD は逆 —— ACD-1.4 の §10.2 *"You need not give attribution, reproduce any notice, state that the Work was modified, make source available, license anything under this Dedication or any other terms, retain this file, or inform anyone of anything."* で条件を持たず、公有の素材を縛らない。**逆側**: Perens 氏の個人の見方で、理事会の決定の理由ではない（同じ通で *"I understand fully why the board has so far declined to do so"* と、決定は理事会のものと書く）。

2. **Perens 氏 2018-05-07（同じスレッド）**（`rounds/2018-05-license-review-nosa-resolution-perens-new-norms-observed.txt`）—— *"Open Data licensing and the license under discussion also present this potential to create new norms which aren't really in the interest of the various open communities. Their own work would be protected more effectively, but at the cost of losing access to work which is presently in the public domain."*。**有利な面**: ACD がデータに当たる面（ACD-1.4 の §7.1 *"To the extent that a sui generis database right, or a right against the extraction or re-utilisation of the contents of a database, subsists in the Work, it is a Covered Right and Sections 3 to 6 apply to it."*）は *"To the extent … subsists"* で権利の在否を前提にせず、権利を作る向きでなく手放す向き —— Perens 氏の懸念（保護の無かった所に保護を作る規範）の逆。**逆側**: B15（主題がソフトウェアの外へ伸びる）の 2023 年の理事会の理由は、この懸念とは別の筋で、この通はそれを解かない。2019-05-13 の Perens 氏（CAL）は Open Hardware のライセンスを *"help to drive a creeping expansion of copyright that would be turned against us"* と書いた —— ACD がハードウェアの設計に当たると読まれたとき、同じ懸念を向けられうる（ACD は権利を主張しないので向きは逆だが、それを示すのはこちらの側）。

3. **Nelson 氏 2008-01-11（`license-discuss` "OSI enforcement?"）**（`rounds/2008-01-license-discuss-osi-enforcement-nelson-acknowledgement-observed.txt`）—— *"I think that you'll find that the public domain is still around"*、*"People generally want more control over acknowledgement than you can get from the public domain. Giving credit is how we pay for our software, and people want a legal requirement to get that payment."*。**不利な面**: B2（採用者がこのリポジトリ 1 件）の背景として、帰属を求めない献呈を選ぶ人は少ないという決める側の見立ての記録。§1.544 の Rosen 氏（2007）の *"public domain dedications leave all that out"* と同じ向き。**逆側**: 2008 年の見立てで、その後 0BSD（2015）・MIT-0（2020）が承認された。帰属を求めないことは ACD の設計の中心（§10.2）で、変える理由にはならない —— B2 の不利を消すものでもない。

4. **Brasseur 氏 2020-08-25（`license-discuss` "Improvement to the License-Review Process"・opensource.org のアドレス）**（`rounds/2020-08-license-discuss-license-review-process-brasseur-spdx-parallel-observed.txt`）—— *"A license sent to this list having an SPDX identifier in it would be a bit weird, but could imply a desired ID rather than an approved or faked one. Though the two processes can work in parallel so there's always the possibility that a license is approved for SPDX before it's proposed/approved here."*。**有利な面**: B11（SPDX へ出していない）と出す順序について、決める側の 1 人が並行を認めた記録。**不利な面**: 同じ文が「提出の文面に SPDX 識別子があるのは *"a bit weird"*」と書く —— ACD の本文は `LicenseRef-ACD-1.4` と、SPDX に載る前提の `ACD-1.4` を名指す（ACD-1.4 の §16.2）。審査で「載っていない識別子を本文が名乗る」と読まれうる（B11 の既知の論点と同じ筋で、新しい論点ではない）。

**ACD に新しい論点の無かった通（17 通）**: Behlendorf 氏 2001-04-19（名前空間と商標）・2003-03-12（AFL と GPL・隠れた条項）、Nelson 氏 2003-03-14（AFL の相互終了の文）・2009-04-10（MXM・BSD の黙示の特許）、Tiemann 氏 2007-08-15（GPLv3 と OSD 6・9・10）、Perens 氏 2008-12-15（TGPPL —— *"Nobody should submit a license that has not received a formal legal review."* は B1 の筋で、逐語は `rounds/2008-12-license-review-tgppl-trademark-rule-observed-1of8.txt` に既に在る）・2010-04-04（BSD+1・Jacobsen v. Katzer —— 同じく B1）・2019-05-10 と 2019-05-13（CAL・法律家のためのライセンス・OSD の大きさ —— `rounds/` に在る筋）・2019-08-22（CAL Beta 2・データへの条件と *"naive user"* —— ACD は条件を持たない）、Smith 氏 2017-03-24（BSD + Patent —— 組み合わせの時点の限りは `review-readings-8.md` §1.524 前後で既に読んだ）・2025-02-24（MGB・均等論と提出者の意図 —— MGB は `rounds/2025-02-license-review-mgb-*` に在る）、Chestek 氏 2022-12-11（Open Logistics License・主題の広さは問わず括弧書きの読みを問う —— B15 の材料として `rounds/` に在る筋）・2025-02-24（MGB・*"I think we have a duty to protect the users who will not have seen this discussion"* —— 2025-03 の *take you at your word* の通が `rounds/` に在る）、Rosen 氏 2021-09-08（AFL・OSL の旧版と、合意の不可能）、Perens 氏 2025-11-03（BSD の黙示の特許と禁反言）。

**この節が establish しないこと。** どの通も ACD を読んでいない。Perens 氏の「法廷で驚きを生みにくい」が理事会の基準であること（個人の説明）。Nelson 氏の 2008 年の見立てが今の採用の傾向であること。Brasseur 氏の 2020 年の役と、SPDX の手続きの今の運用（`AS-OF.md` の SPDX の行が持つ）。

**反映**: 不利な事実の一覧へ（項 1 の「法廷で驚きを生みにくい」を B1・B5 の決める側の記録として・項 3 を B2 の背景として —— ドシエ）/ 入口・提出の材料へ（項 1 の有利な面 —— ACD は公有の素材を条件で縛らない・項 4 の並行 —— ドシエ）/ なし（項 2 は既に在る設計を支える観測）。

## 1.546 許諾で受けた権利を、被許諾者が自分の許諾で渡す場面の決める側の通（本文の §259 (e) の依頼・LH-134）—— Chestek 氏（2021・委員長）は「自分の権利」の許諾が、寄与者から許諾で受けた権利まで含むかを問い、スレッドで答えは無かった。Behlendorf 氏（2002）は、自分のものでない特許の再許諾の権限を project に渡す特許権者は少ないと書いた（2026-12-17）

**方法**: 本文の頼み（PR 9007 の 6 冊目 §259・T425 の (e)）—— 「非独占の被許諾者が、自分の受けた許諾の対象に OSI ライセンスを当てる場面を論じた通」。`~/osi-archive-cache` の全月で、決める側の差出人の通の自分の文（`>` の行を除く）に *non-exclusive licensee*・*right to sublicense*・*chain of title*・*nemo dat*・*only the owner can*・*licensee cannot relicense*・*upstream license terminat* などの型を当て、16 か所を読んだ。新しく当たった 2 通を [3D Slicer](rounds/2021-06-license-review-3d-slicer-chestek-brighams-rights-sublicense-observed.txt) と [Royalty-free Patent Policies](rounds/2002-11-license-discuss-royalty-free-patent-policies-behlendorf-sublicense-not-their-own-observed.txt) に置いた。

1. **Chestek 氏 2021-06-08（`license-review` "request for review of the 3D Slicer License"・在任の表で 2019-02〜2025-03 の委員長）** —— 3D Slicer は、寄与者が Brigham に再許諾の権限つきで許諾し（Part A）、Brigham が *"Brigham's rights in the software"* を利用者に許諾する（Part B）形。Chestek 氏は [*"Part B does not appear to actually grant a sublicense to the contributions, only to "Brigham's rights in the software and data." Is a grant of "Brigham's rights" necessarily construed as a grant of the contributor rights they received too?"*](rounds/2021-06-license-review-3d-slicer-chestek-brighams-rights-sublicense-observed.txt#L30-L33) と書いた。同じスレッドの 44 通（`license-review` の 2021-05〜06 に 41・`license-discuss` に 3）の自分の文（`>` の行を除く）に、この問いに答えた通は無い（ほかに *Brigham's rights* が出るのは提出者が貼った本文だけ）。**ACD に当たる所**: 1.6 草案の §1.6 は Covered Rights を *"every right in the Work that the Dedicator holds or may come to hold"* と書き、§2.4 は §2.2 の許諾を *"sublicensable"* とする。許諾で受けた権利が *holds* に入るかは語で決まっていない（LH-134）—— Chestek 氏の問いは、この割れを決める側が審査で問うた記録である。本文の (e) は §2.2 の側で「背かず払わずに与えうる範囲」に限り、*holds* は定義しない。**逆側**: (e) は Chestek 氏の問いの向き（許諾で受けた権利が入るか）には語で答えず、入る場合の幅だけを決める（§259 の逆側 (1) と同じ）。問いは Part A と Part B の 2 段の文書の間の割れについてで、ACD は 1 つの文書である。

2. **Behlendorf 氏 2002-11-21（`license-discuss` "Royalty-free Patent Policies for Open Source?"）** —— Rosen 氏が引いた OSL の特許許諾の [*"non-sublicenseable license, under patent claims owned or controlled by the Licensor"*](rounds/2002-11-license-discuss-royalty-free-patent-policies-behlendorf-sublicense-not-their-own-observed.txt#L25-L26) に対し、[*"That appears to only apply to the grants that the Licensor owns. What about the patent grants from contributors? … Few patent holders would be willing to essentially grant the right to sublicense a patent to an open source project (that wasn't their own)."*](rounds/2002-11-license-discuss-royalty-free-patent-policies-behlendorf-sublicense-not-their-own-observed.txt#L32-L37)。**ACD に当たる所**: 受けた許諾を先へ渡せるかは上流の許諾の幅で決まり、その幅は狭いのが普通、という観測。本文の (e) の *"without breaching an obligation to, or incurring a payment to, another person"* は、この現実の側を語にする。1.6 草案の §1.7 の *"owns, solely or jointly, or controls"* は OSL と同じ型の *controls* を持つ。**逆側**: Behlendorf 氏の懸念は project が寄与者から受けた特許を利用者へ渡す場面で、献呈者自身が受けた許諾の対象を献呈する場面ではない。発言の時の OSI での役はこの節で確かめていない。

**既に在る関連**（新しく置いていない）: Smith 氏 2020-01-01（Mulan・[rounds](rounds/2020-01-license-review-mulan-psl-smith-party-bare-license-observed.txt)）の *"non-exclusive licensee of a general corporate patent cross-license"* は防御の終了の引き金の文脈。Perens 氏 2002-10 の直接の許諾と再許諾の伝播（`review-readings-7.md`）。Smith 氏 2017-03 の BSD+Patent は再許諾の権限を書かない（`rounds/2011-to-2017-license-lists-cc0-patents-and-bsd-patent-cited-observed-2of2.txt`）。

**見つからなかったもの**: 上流の許諾が終わった後に、被許諾者が与えた再許諾が残るかを論じた決める側の通（1.6 草案の §1.6 の末 *"remains one after the Dedicator ceases to hold it"*・本文の (e+)）。この検索の語では 0。語を変えれば在りうる。

**この節が establish しないこと。** どの通も ACD を読んでいない。Chestek 氏の 2021 年の問いが ACD の審査で来ること。3D Slicer の審査の帰結（提出者は 2021-06-10 に「意図した用途には良い」と書いて議論を閉じる向きだったが、承認の有無はこの節で確かめていない）。

**反映**: 本文へ（議題 126 の材料 —— §259 (e) の前例として項 1・項 2 —— 本文の PR 9007 の §259 に便で渡した）/ 不利な事実の一覧へ（項 1 —— 決める側が許諾で受けた権利の扱いの割れを審査で問うた記録・ドシエ）/ なし（既に在る関連の 3 つ）。
