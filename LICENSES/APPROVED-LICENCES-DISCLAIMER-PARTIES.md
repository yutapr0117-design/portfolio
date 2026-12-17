---
file: LICENSES/APPROVED-LICENCES-DISCLAIMER-PARTIES.md
audience: ai, human (提出者), 監査人, 第三者全般
last-updated: 2026-12-17
canonical-ref: LICENSES/ACD-1.6-LEGAL-HOLES-REMAINING.md (LH-137) / LICENSES/ACD-1.6.known-limits.md / LICENSES/ACD-1.6-CHANGELIST-3.md (議題 128)
---

# OSI 承認済みライセンスの否認と責任の限りは、誰を守るか（141 本・2026-12-17）

## 何のための表か

1.6 草案の 8.1（否認）と 8.2（責任の限り）は献呈者だけを守る（台帳 LH-137）。議題 128 は、配る者を足さずに「政策で残す」(a) と決めた。その条件 (c) で、前例を件数で言うために、承認済みの全部を数えた。発案は機械層、分けの基準はドシエ、要否の判断はドシエと採掘。議題 128 の決定の後に数えたので、この数は決定の理由には入っていない。逆側を重くする材料として、LH-137 の行と known-limits と against が引く。

## どう数えたか

- **一覧**: SPDX license-list-data の json/licenses.json（licenseListVersion 4103e93・releaseDate 2026-11-25）で、isOsiApproved が真で、非推奨でないもの 141 本。
- **本文**: 同じ repository の text/<id>.txt を、2026-12-17 の 08:41〜08:56 UTC に gh api で取った（既定の branch・その日の head は 8ef412df・2026-12-16 の commit）。
- **読み**: 否認・責任・損害・補償の文と、Contributor の定義の文を正規表現で抜き出した。それを 4 体の読み手（Claude の Explore の agent・opus）が 1 本ずつ読み、抜き出しで足りないときは全文を読んで分けた。**分けはモデルの読みで、スクリプトの数えではない。** ドシエが MPL-2.0・Apache-2.0・OSL-3.0 を自分で読んで、表と合うことを確かめた。
- **語数**: SPDX の本文を空白で区切った数。長短の線は 1,500 語。ACD-1.6 草案（5,390 語）は長い側に入るので、**比べる母数は長い側の 62 本**。

## 分け（基準はドシエ・2026-12-17）

- **(1) 名指す**: 否認か責任の限りの文が、作者・権利者・Licensor・Contributor 以外の者を守る相手として明示する（distributor、any other party who modifies and/or conveys、redistributor の型）。distribute が守る相手ではなく行為として出る文は数えない。
- **(2a) 権利者だけ**: 守る相手が作者・権利者・Licensor だけ。
- **(2b) Contributor 型**: 守る相手が Contributor だけで、その定義が改変を寄与した者を含む。ACD の 1.3（改変に適用した者は、その改変の献呈者として守られる）と同じ型。
- **(3) 否認が無い。**
- **(A)**: 配る者が自分の名で保証・保守・補償・責任を足せると明示する（Apache-2.0 の 9 条・MPL-2.0 の 3.5・EPL の Commercial Distributor の型）。ACD は 4.3 が *on any terms You choose* と一般の語で明示する（保証・保守・補償・責任を名指さない）ので、(A) の側に入る（2026-12-17 に訂正 —— 初めは 4.3 を見落として外に数えた・本文の指摘）。
- 1 本の中で 2 つの文の答えが割れるときは、強い側（1 > 2b > 2a）に数えて注を付けた。

## 数

| | 本数 | (1) 名指す | (2a) 権利者だけ | (2b) Contributor 型 | (3) 否認なし | (A) 明示 |
|---|---|---|---|---|---|---|
| **長い側（1,500 語以上）** | 62 | **39** | 11 | 12 | 0 | **49** |
| 短い側 | 79 | 1 | 70 | 6 | 2 | 4（ほかに有償の保守の文だけ 5） |
| 全部 | 141 | 40 | 81 | 18 | 2 | 53 |

**(1) の幅（長い側）**: 39 本のうち 6 本（EPL-1.0・EPL-2.0・CPL-1.0・IPL-1.0・LPL-1.0・LPL-1.02）は、守る相手に RECIPIENT を挙げることだけで (1) になる。2 本（CATOSL-1.1・CECILL-2.1）は、Contributor か Licensor の定義が配る者を含むことによる。これら 8 本を外すと **31**。逆に、EUPL-1.1・EUPL-1.2 は 2b に数えたが、Licensor の定義（the Work を配る者）で読めば (1) で、足すと **41**。どちらでも長い側の半分を超える。

**読み方の注**:
- 定義の無い contributors（BSD 型など）は、読み手の組によって 2a と 2b に割れた。基準（2b には定義が要る）に合わせて、機械層が 2a にそろえた（23 本、うち長い側 2）。
- NASA-1.3 の (1) は、否認の文ではなく prior recipient に対する免除の約束による。
- Multics と NGPL は否認の条が無い（NGPL は前文に保証が無いと述べるだけ）。

## 何が言えるか（どちらの向きでも、そのまま書く）

- 長い承認済みライセンスの多数（39/62、厳しく数えて 31/62）は、否認か責任の限りで配る者や改変者を名指して守る。49/62 は、配る者が自分の名で保証などを足せると明示する。
- ACD の (a)（献呈者だけを守り、改変に適用した者は 1.3 で献呈者になる。4.3 は配る者が自分の条件で配れることを一般の語で明示する）は、長い側では (2a)・(2b) の 23/62 と同じ側にあり、**少数派**。
- 「MIT・Unlicense・CC0 と同じ形」は短い側の多数派の形（79 本中 76 本が (2a) か (2b)）で、比べる母数の長い側にはそのまま移せない。
- **この表が言わないこと**: 承認の要件ではない（(2a) の 11 本も、長くて承認されている）。否認が法域で効くかどうかも測っていない。語数の線 1,500 は機械層が置いた目安で、線を動かせば数は動く。

## 長い側（62 本）

| id | 語 | 分類 | A | 注 |
|---|---|---|---|---|
| AFL-2.1 | 1689 | 2a | no | — |
| AFL-3.0 | 1637 | 2a | no | — |
| AGPL-3.0-only | 5535 | 1 | yes | — |
| AGPL-3.0-or-later | 5535 | 1 | yes | — |
| Apache-2.0 | 1581 | 2b | yes | — |
| APL-1.0 | 7147 | 1 | yes | — |
| APSL-1.0 | 3114 | 2a | yes | — |
| APSL-1.1 | 3179 | 2a | yes | — |
| APSL-1.2 | 3118 | 2b | yes | — |
| APSL-2.0 | 3185 | 2b | yes | — |
| CAL-1.0 | 2562 | 2a | no | contributors が未定義（2b の条件の定義が無いので 2a） |
| CAL-1.0-Combined-Work-Exception | 2562 | 2a | no | contributors が未定義（2b の条件の定義が無いので 2a） |
| CATOSL-1.1 | 2969 | 1 | yes | (1) は Contributor の定義が配る者を含むことによる（名だけなら 2b） |
| CDDL-1.0 | 2539 | 1 | yes | — |
| CDDL-1.1 | 2679 | 1 | yes | — |
| CECILL-2.1 | 3440 | 1 | yes | (1) は Licensor の定義が配る者を含むことによる（名だけなら 2a） |
| CERN-OHL-S-2.0 | 1977 | 2b | no | — |
| CERN-OHL-W-2.0 | 2134 | 2b | no | — |
| CPAL-1.0 | 4422 | 1 | yes | — |
| CPL-1.0 | 1743 | 1 | yes | (1) は守る相手に RECIPIENT を挙げることだけによる（除けば 2b） |
| CUA-OPL-1.0 | 3674 | 1 | yes | — |
| ECL-2.0 | 1703 | 2b | yes | — |
| EPL-1.0 | 1698 | 1 | yes | (1) は守る相手に RECIPIENT を挙げることだけによる（除けば 2b） |
| EPL-2.0 | 2130 | 1 | yes | (1) は守る相手に RECIPIENT を挙げることだけによる（除けば 2b） |
| EUPL-1.1 | 2130 | 2b | yes | Licensor の定義が配る者を含む（定義で読めば (1)） |
| EUPL-1.2 | 2212 | 2b | yes | Licensor の定義が配る者を含む（定義で読めば (1)） |
| GPL-2.0-only | 2910 | 1 | yes | — |
| GPL-2.0-or-later | 2910 | 1 | yes | — |
| GPL-3.0-only | 5644 | 1 | yes | — |
| GPL-3.0-or-later | 5644 | 1 | yes | — |
| IPL-1.0 | 1717 | 1 | yes | (1) は守る相手に RECIPIENT を挙げることだけによる（除けば 2b） |
| LGPL-2.0-only | 4182 | 1 | yes | — |
| LGPL-2.0-or-later | 4182 | 1 | yes | — |
| LGPL-2.1-only | 4371 | 1 | yes | — |
| LGPL-2.1-or-later | 4371 | 1 | yes | — |
| LGPL-3.0-only | 6878 | 1 | yes | — |
| LGPL-3.0-or-later | 6878 | 1 | yes | — |
| LPL-1.0 | 1768 | 1 | yes | (1) は守る相手に RECIPIENT を挙げることだけによる（除けば 2b） |
| LPL-1.02 | 1748 | 1 | yes | (1) は守る相手に RECIPIENT を挙げることだけによる（除けば 2b） |
| LPPL-1.3c | 3011 | 1 | no | — |
| Motosoto | 3996 | 1 | yes | — |
| MPL-1.0 | 2849 | 1 | yes | — |
| MPL-1.1 | 3682 | 1 | yes | — |
| MPL-2.0 | 2435 | 1 | yes | — |
| MPL-2.0-no-copyleft-exception | 2435 | 1 | yes | — |
| NASA-1.3 | 2073 | 1 | yes | (1) は prior recipient への免除の約束によるもので、否認の文ではない |
| Nokia | 3252 | 1 | yes | — |
| NPOSL-3.0 | 1860 | 2a | no | — |
| OCLC-2.0 | 1696 | 2b | no | — |
| OLFL-1.3 | 1787 | 2b | yes | — |
| OSET-PL-2.1 | 3079 | 1 | yes | — |
| OSL-2.0 | 1566 | 2a | no | — |
| OSL-2.1 | 1562 | 2a | no | — |
| OSL-3.0 | 1636 | 2a | no | — |
| RPL-1.1 | 5270 | 1 | yes | — |
| RPL-1.5 | 4956 | 1 | yes | — |
| RPSL-1.0 | 4697 | 2b | yes | — |
| RSCPL | 3297 | 1 | yes | — |
| SISSL | 2262 | 1 | yes | — |
| SPL-1.0 | 3638 | 1 | yes | — |
| UCL-1.0 | 1668 | 2a | no | — |
| Watcom-1.0 | 3316 | 2b | yes | — |

## 短い側（79 本）

| id | 語 | 分類 | A | 注 |
|---|---|---|---|---|
| 0BSD | 103 | 2a | no | — |
| AAL | 372 | 2a | no | contributors が未定義（2b の条件の定義が無いので 2a） |
| AFL-1.1 | 721 | 2a | no | — |
| AFL-1.2 | 771 | 2a | no | — |
| AFL-2.0 | 1411 | 2a | no | — |
| ALGLIB-Documentation | 161 | 2a | no | — |
| Apache-1.1 | 349 | 2a | no | contributors が未定義（2b の条件の定義が無いので 2a） |
| Artistic-1.0 | 767 | 2a | 弱 | — |
| Artistic-1.0-cl8 | 821 | 2a | 弱 | — |
| Artistic-1.0-Perl | 970 | 2a | 弱 | — |
| Artistic-2.0 | 1369 | 2b | 弱 | — |
| BlueOak-1.0.0 | 254 | 2a | no | contributors が未定義（2b の条件の定義が無いので 2a） |
| BSD-1-Clause | 163 | 2a | no | contributors が未定義（2b の条件の定義が無いので 2a） |
| BSD-2-Clause | 189 | 2a | no | contributors が未定義（2b の条件の定義が無いので 2a） |
| BSD-2-Clause-Patent | 375 | 2b | no | 定義の節は無いが、本文が寄与を追加と述べる |
| BSD-3-Clause | 220 | 2a | no | contributors が未定義（2b の条件の定義が無いので 2a） |
| BSD-3-Clause-LBNL | 350 | 2a | no | contributors が未定義（2b の条件の定義が無いので 2a） |
| BSD-3-Clause-Open-MPI | 272 | 2a | no | contributors が未定義（2b の条件の定義が無いので 2a） |
| BSD-ask-to-endorse | 166 | 2a | no | contributors が未定義（2b の条件の定義が無いので 2a） |
| BSL-1.0 | 212 | 1 | no | — |
| CERN-OHL-P-2.0 | 1313 | 2b | no | — |
| CNRI-Python | 526 | 2a | no | — |
| CNRI-Python-GPL-Compatible | 613 | 2a | no | — |
| curl | 167 | 2a | no | — |
| ECL-1.0 | 362 | 2a | no | — |
| EFL-1.0 | 141 | 2a | no | — |
| EFL-2.0 | 143 | 2a | no | — |
| Entessa | 322 | 2a | no | contributors が未定義（2b の条件の定義が無いので 2a） |
| EUDatagrid | 451 | 2a | no | contributors が未定義（2b の条件の定義が無いので 2a） |
| Fair | 38 | 2a | no | — |
| Frameworx-1.0 | 1443 | 2a | no | — |
| HPND | 176 | 2a | no | — |
| ICU | 250 | 2a | no | — |
| Intel | 311 | 2a | no | contributors が未定義（2b の条件の定義が無いので 2a） |
| IPA | 1435 | 2a | no | — |
| ISC | 116 | 2a | no | — |
| Jam | 30 | 2a | no | — |
| LiLiQ-P-1.1 | 1002 | 2a | yes | — |
| LiLiQ-R-1.1 | 1318 | 2a | yes | — |
| LiLiQ-Rplus-1.1 | 1270 | 2a | yes | — |
| MirOS | 142 | 2a | no | contributors が未定義（2b の条件の定義が無いので 2a） |
| MIT | 169 | 2a | no | — |
| MIT-0 | 144 | 2a | no | — |
| MIT-Modern-Variant | 138 | 2a | no | — |
| MS-PL | 404 | 2b | no | — |
| MS-RL | 471 | 2b | no | — |
| MulanPSL-2.0 | 891 | 2b | no | — |
| Multics | 289 | 3 | no | — |
| Naumen | 301 | 2a | no | contributors が未定義（2b の条件の定義が無いので 2a） |
| NCSA | 253 | 2a | no | contributors が未定義（2b の条件の定義が無いので 2a） |
| NGPL | 796 | 3 | yes | — |
| NTP | 100 | 2a | no | — |
| OFL-1.1 | 635 | 2a | no | — |
| OFL-1.1-no-RFN | 635 | 2a | no | — |
| OFL-1.1-RFN | 635 | 2a | no | — |
| OGTSL | 830 | 2a | 弱 | — |
| OLDAP-2.8 | 329 | 2a | no | contributors が未定義（2b の条件の定義が無いので 2a） |
| OSC-1.0 | 171 | 2a | no | — |
| OSL-1.0 | 1397 | 2a | no | — |
| PHP-3.0 | 444 | 2a | no | contributors が未定義（2b の条件の定義が無いので 2a） |
| PHP-3.01 | 444 | 2a | no | contributors が未定義（2b の条件の定義が無いので 2a） |
| PostgreSQL | 174 | 2a | no | — |
| Python-2.0 | 1431 | 2a | no | — |
| Python-2.0.1 | 1496 | 2a | no | — |
| QPL-1.0 | 684 | 2a | no | — |
| SimPL-2.0 | 443 | 2a | no | — |
| Sleepycat | 752 | 2a | no | contributors が未定義（2b の条件の定義が無いので 2a） |
| Unicode-3.0 | 320 | 2a | no | — |
| Unicode-DFS-2016 | 395 | 2a | no | — |
| Unlicense | 197 | 2a | no | — |
| UPL-1.0 | 294 | 2a | no | — |
| VSL-1.0 | 300 | 2a | no | contributors が未定義（2b の条件の定義が無いので 2a） |
| W3C | 404 | 2a | no | — |
| W3C-20150513 | 281 | 2a | no | — |
| WordNet | 234 | 2a | no | — |
| Xnet | 200 | 2a | no | — |
| Zlib | 134 | 2a | no | — |
| ZPL-2.0 | 345 | 2a | no | contributors が未定義（2b の条件の定義が無いので 2a） |
| ZPL-2.1 | 320 | 2a | no | — |
