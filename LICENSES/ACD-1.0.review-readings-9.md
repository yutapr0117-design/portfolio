---
file: LICENSES/ACD-1.0.review-readings-9.md
audience: OSI license-review / license-discuss participants, licence reviewers, 監査人
last-updated: 2026-12-05
reachable-via: ACD-1.0.review-readings.md
canonical-ref: LICENSES/ACD-1.0.review-readings.md / LICENSES/ACD-1.0.review-readings-8.md / LICENSES/READ-THREADS.txt / LICENSES/AS-OF.md
---

# 採掘の記録の続き（節 1.535 から）

`ACD-1.0.review-readings-8.md` が、§1.533・§1.534 と別の AI の訂正の束で 161,639 B になり、Check 495 の byte の advisory（160,000 B）を越えた（2026-12-04）ので、節 1.535 からの節をここへ置く。節の形・反映の欄・引用の規律は readings-8 と同じ。節番号は readings-8 の続きで、文書をまたいで重ならない（Check 500 が重複を止める）。readings-8 の既存の節は動かしていない（7 つの写しの mirror が readings-8 §1.533・§1.534 を名指しているため）。

## 1.535 譲渡を許諾に服させる約束と、それを受け手が主張できる受益 —— 承認済みの 7 本に約束の型は無く、受益者の明示は CAL-1.0 に在り EPL-2.0 は否む。法は「通常の過程」と「発生後」の受け手しか守らない（議題 88・2026-12-05）

**方法**: 議題 88 は、1.6 草案の 7.2 の最後の文（献呈者は Covered Right と Patent Claim を、献呈に服させてのみ譲渡し、排他的に許諾し、担保に入れる）を、新しい 7.5 の約束に分けた。目的語は「2.3 の届く Patent Claim」に絞った（D）。そして 7.4 の受益の列に 7.5 を加えた（C）。統合の頼みは 2 つ。(i) 承認済みの本文に、許諾者の譲渡の約束の型と、受益者の明示があるか。(ii) 担保が先の非排他の許諾に劣後するかの法源。(i) は、SPDX の license-list-data の 7 本（CAL-1.0・EPL-2.0・MPL-2.0・Apache-2.0・OSL-3.0・UPL-1.0・GPL-3.0-only）を、web-fetch の agent に読ませた。そのあと `gh api` で byte のまま取り、スクリプトで語（assign・transfer・successor・security interest・beneficiar・enforce）を数え直した（`rounds/2026-12-05-approved-licences-transfer-covenant-beneficiary-spdx-snapshot.txt`）。(ii) は、UCC §9-321 を Cornell LII から写した（`rounds/2026-12-05-us-ucc-9-321-licensee-ordinary-course-snapshot.txt`）。35 U.S.C. §261 と特許法 99 条は、既に在る写しを使った。

| 問い | 当たったもの | 結果 |
| :-- | :-- | :-- |
| (a) 許諾者が後の譲渡を許諾に服させると約束する型・承継人を縛る型 | 7 本の全文（successor・security interest は 7 本とも 0 回。assign は CAL-1.0 の User Data の定義と EPL-2.0 の Agreement Steward の役の 2 回だけ） | **0**。GPL-3.0 の entity transaction（[*"An "entity transaction" is a transaction transferring control of an"*](rounds/2007-06-license-discuss-gplv3-dibona-submission-patent-downstream-recipients-observed.txt#L484-L484)）は、写しを受けた側が前の者の許諾を受け取る型で、許諾者の約束ではない |
| (b) 受け手を第三者の受益者と明示する型 | CAL-1.0 §2.3・§5.2・§7.4、EPL-2.0 §7 | CAL-1.0 §2.3 は [*"Licensor or a Recipient (as an intended third-party beneficiary) may"*](rounds/2026-12-05-approved-licences-transfer-covenant-beneficiary-spdx-snapshot.txt#L32-L32) で、ライセンスを You に対して主張する向き（受け手どうし）。EPL-2.0 §7 は *"No third-party beneficiary rights are created under this Agreement."*（[写しの 61 行](rounds/2026-12-05-approved-licences-transfer-covenant-beneficiary-spdx-snapshot.txt#L61-L61)・長い 1 行の末尾）と否む |
| (ii) 担保権と先の非排他の許諾（米） | UCC §9-321(b) | [*"A licensee in ordinary course of business takes its rights under a nonexclusive license free of a security interest"*](rounds/2026-12-05-us-ucc-9-321-licensee-ordinary-course-snapshot.txt#L17-L17)。ただし (a) の定義は、許諾を業とする者から通常の過程で受けた者に限る（写しの要約の注） |
| (ii) 同（日本） | 特許法 99 条 | [*「通常実施権は、その発生後にその特許権若しくは専用実施権又はその特許権についての専用実施権を取得した者に対しても、その効力を有する。」*](rounds/2026-11-19-jp-chosakukenho-19-20-30-4-tokkyoho-68-78-94-99-snapshot.txt#L46-L46)。後の取得者には対抗するが、「発生後」の語に依る |

**読み。** (1) 7.5 の約束の型は、当たった承認済みの 7 本に前例が無い。7.5 は新しい形で、B10 の「新しさ」の側に数える（不利）。(2) 受益者を明示する型は、承認済みの CAL-1.0 に在る。ただし CAL の受益者は、ライセンスの条件を You に対して主張する。7.4 の受益者は、献呈者の約束を献呈者に対して主張する。向きが違う。EPL-2.0 は受益を明示して否むので、承認済みの本文は両方の向きを持つ。(3) 米の UCC §9-321(b) は、担保権から受け手を守るが、その受け手は「許諾を業とする者から通常の過程で受けた」者に限る。ACD の献呈者の多くは、その業の者ではない。日本の 99 条は後の特許権の取得者に対抗させるが、許諾が「発生」していない受け手（まだ行為していない人）を拾うかは、草案の 2.4 の発生の時点の語に依る。本文役が 2026-12-05 に確かめた main の 1.6 草案の §2.4 は *"Everyone holds these licences directly from the Dedicator, whoever supplied the Work, anything derived from it, or a Result, from when the Dedicator applies this Dedication, whether or not that person has yet received any of those things or acted."* で、まだ受け取っていない者・行為していない者も含めて、適用の時に全ての者について生じる形である。ただし議題 89 の T220（10.1 の「適用」を、通知とともに公衆に提供した時と定める案）を採れば、「発生」の時点は公衆への提供の時へ動く。この節の 99 条の読みは、T220 の採否を見て当て直す。**法が守らない受け手が、米日の両方に残る。** 7.5 の約束と 7.4 の受益の組は、そこを献呈者に対する請求で埋める向きで効く。

**逆側。** (1) 7.5 の約束は、譲受人や担保権者を縛らない。違反したときに受け手が持つのは献呈者への請求で、特許そのものを取り戻す道ではない（8.2(c) が「7.5 の違反」の損害を免責の外に置いても同じ）。(2) 7 本は承認済みの一覧の全部ではない。ここでの 0 は、当てた 7 本の範囲の 0 である。(3) 35 U.S.C. §261 の記録の規則が非排他の許諾に当たるかは、写しの範囲では決まらない。担保権者に対する米の優劣の一般則（先の許諾が後の担保に優先するか）は、写していない。(4) UCC の頁は、どの州の採った条文かを示さない。

**この節が establish しないこと。** 7.5 と 7.4 の組が、どの法域で受け手の請求として認められるか。7.5 の新しさが審査で問題にされるか。

**反映**: 1c（議題 88 の採用の一覧の逆側の欄・7.5 の前例は 0・本文役へ）/ 1.6 の表の前例の列（7.5 と 7.4・統合へ）/ 台帳 `ACD-1.6-LEGAL-HOLES.md`（担保と譲渡の行に UCC §9-321 と 99 条の写しの名・ドシエ役へ）/ B10（7.5 の型が承認済みの 7 本に無いこと・ドシエ役へ）。
