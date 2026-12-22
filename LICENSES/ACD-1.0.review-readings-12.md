---
file: LICENSES/ACD-1.0.review-readings-12.md
audience: OSI license-review / license-discuss participants, licence reviewers, 監査人
last-updated: 2026-12-22
reachable-via: ACD-1.0.review-readings.md
canonical-ref: LICENSES/ACD-1.0.review-readings.md / LICENSES/ACD-1.0.review-readings-11.md / LICENSES/READ-THREADS.txt / LICENSES/AS-OF.md
---

# 採掘の記録の続き（節 1.579 から）

`ACD-1.0.review-readings-11.md` は §1.578 を足した時点で 138,607 B になった（2026-12-22・`wc -c`）。§1.579（約 16,000 B）を足すと 150,000 B を越え、Check 495 の byte の advisory（160,000 B）まで 1 節分しか残らない。そこで、越える前に節 1.579 からの節をここへ置く（機械層と決めた目安: 次の節で 150,000 B を越えるなら新しい冊・2026-12-22）。節の形・反映の欄・引用の規律は readings-11 と同じ。節番号は readings-11 の続きで、文書をまたいで重ならない（Check 500 が重複を止める）。readings-11 の既存の節は動かしていない。

## 1.579 決める側が、提出の条を「不要・冗長・効果が無い」と書いた通（19 のライセンス・23 通）と、その帰結 —— 承認された 6 のうち、言われた条を残したのは EUPL と MPL 2（形を変えて）、一部を残したのは OSET、書き換えたのは CAL、消したのは Open Logistics。2025〜2026 年の 11 通のうち 8 通は Chestek 氏で、その 7 つのライセンスはどれも一覧に無い。Berkus 氏は 2025 年に「不要だが、この種の条を OSD 違反とはしてこなかった」と書いた（2026-12-22）

**方法**: §1.578 と同じく、census の `conversations()` の全 28,479 通のうち、決める側の名の人の通（`is_decider` は名で照らし、在任の時期を見ない）の本人の文から署名の欄（`-- ` だけの行より後と、*service mark* を含む行）を消し、空白を 1 つに均して、次の型を当てた。型は Python の `re` で大小文字を区別せず、9 の選択肢を `|` で繋いだものである。`W` は `(clause|section|sentence|provision|paragraph|language|definition|preamble|phrase|statement|term|wording|disclaimer|this|that)` を指す。

```
\bW\b[^.?!]{0,60}\b(is|seems|seem|are|looks|appears|was|be|being) (completely |entirely |totally |rather |a bit |somewhat |a little |quite |probably |just |simply )?(unnecessary|superfluous|redundant|surplusage|pointless|not necessary|not needed)\b
\b(unnecessary|superfluous|redundant|surplusage)\b[^.?!]{0,30}\bW\b
\b(it'?s|it is|is) not (necessary|needed) to (say|state|include|add|mention|specify)\b
\b(no|any|don'?t|doesn'?t) need (to )?(say|state|include|add|mention|specify)\b
\b(doesn'?t|does not|do not|don'?t) (seem to )?(have|add) (an |any )?(legal )?(effect|value|meaning)\b
\bhas no (legal |practical )?(effect|purpose|meaning)\b
\b(the )?value of (saying|stating|including)\b
\bgoes without saying\b
\bwould be (true|the case) (anyway|regardless|without)\b
```

当たったのは 61 通・48 スレッドで（Fogel 氏 2011-06-07 の同じ通は 2 つのリストに在るので 2 と数える）、読んで次のように分けた。

- 提出の、または提出の前に議論されたライセンスの条（OFL だけは審査の中で足す案）を、不要・冗長・効果が無いと書いた通: 23 通・19 のライセンス（下の表と一覧）
- ライセンス全体を不要な複雑さと書いた通: 1 通（Chestek 氏 2026-04-14 Project Tick）
- 提出の側の通: 3 通（Allison Randal 氏 2007 Artistic 2.0、McCoy Smith 氏 2016・2017 BSD + Patent。どちらも後に決める側の名に入る人で、`is_decider` が名で拾った）
- 書き方の形を問うた通: 1 通（Smith 氏 2017 License Zero の大文字の免責）
- 増殖の区分の名（*redundant with more popular licenses*）: 11 通
- 他人の文や本文の写しで当たった通: 5 通（Perens 氏 1999 の転送、Perens 氏 2012 の法令の引用、Smith 氏・Chestek 氏 2021 の YOS の本文の引用、Smith 氏 2022-09-19 の Outlook 形の引用）
- 一般の議論か、型の語を別の意味で使った通: 17 通

**承認された 6 のライセンス**（SPDX の承認済みの一覧・head 8ef412df の本文で照らした）:

| ライセンス | 決める側の文 | 帰結 |
| :-- | :-- | :-- |
| EUPL（2008） | Brian Behlendorf 氏 2008-03-17、欧州委員会が新しい訳と新版を出す定めについて、新しい訳はこのライセンスの下の利用者に効かないはずだとして: [*"so that seems superfluous."*](rounds/2008-03-license-review-eupl-behlendorf-new-translations-superfluous-observed.txt#L55-L55) | 承認（EUPL-1.1・2009）。定めは残り、1.1 は「付与した権利の範囲を減らさずに」の限りを足した（`review-readings-11.md` §1.577 の EUPL の行）。時間の順だけで、この通を受けて足したとは言えない |
| SIL Open Font License 1.1（2008） | 不要と言われたのは提出の条ではなく、審査の中で Perens 氏が足すよう勧めた文である。提出の側の Spalinger 氏が文書への埋め込みを問うたのに応えた案で、Rosen 氏の通の Outlook 形の引用に残る: [*"font shall not be considered to be a derivative work of this font. For"*](rounds/2008-11-license-review-ofl-rosen-linking-unnecessary-ineffective-observed.txt#L46-L46)。Rosen 氏 2008-11-10: [*"is unnecessary and ineffective to say anything about linking of the font in"*](rounds/2008-11-license-review-ofl-rosen-linking-unnecessary-ineffective-observed.txt#L20-L20) [*"the license itself."*](rounds/2008-11-license-review-ofl-rosen-linking-unnecessary-ineffective-observed.txt#L21-L21) | 承認（OFL-1.1）。足す案は入らなかった。承認された本文に *derivative work of this font* の語は無く、文書は前文の *does not apply to any document created using the fonts*（9 行）で扱う。同じ往復で、Rosen 氏は [*"Bruce, I agree, we're agreed."*](rounds/2008-11-license-review-ofl-rosen-linking-unnecessary-ineffective-observed.txt#L19-L19) と書いた |
| MPL 2（2010 の案） | Rosen 氏 2010-11-24、案の 11 条（GPL のコードと組み合わせる許し）について: [*"MPL code with GPL code is entirely unnecessary. More"*](rounds/2010-11-license-review-mpl2-rosen-section-11-entirely-unnecessary-observed.txt#L31-L31)。続けて、その組み合わせだけが許されるという誤った印象を残すと書いた | 承認（MPL-2.0）。組み合わせの許しは 3.3（*Distribution of a Larger Work*・185 行）に形を変えて残る。3.3 は、まずどの条件でも Larger Work を配ってよいと書き、そのうえで Secondary License との組み合わせを許す。誤った印象への懸念には、一般の文を先に置く形で応えたと読めるが、時間の順だけである |
| OSET Public License（2015） | Josh Berkus 氏 2015-09-17、提出の 3.5B と 4 条に足された国家安全保障の語を論じたスレッドで: [*"Precisely.  If governments already have immunity, the clause is not"*](rounds/2015-09-license-review-oset-ns-berkus-not-needed-observed.txt#L27-L27) [*"needed; if they don't, then the clause is bad.  Either way, it is not"*](rounds/2015-09-license-review-oset-ns-berkus-not-needed-observed.txt#L28-L28) | 承認（OSET-PL-2.1）。3.5.2 は *national security, or public interest* の語を残す（93 行）。4 条（法令で従えないとき・95〜98 行）は *statute, judicial order, or regulation* だけを挙げ、国家安全保障の語を持たない。Berkus 氏がどちらの条を指したかは通に書かれていない |
| CAL（2019） | Pamela Chestek 氏 2019-04-27、2.2.2 の *With the exception in section 2.4* について、例外を除く意味でないなら: [*"then the clause is unnecessary. The language is also different from"*](rounds/2019-04-license-review-cal-approval-observed-6of61.txt#L183-L183) | 承認（CAL-1.0）。承認された本文は、Chestek 氏が並べた 2.2.1 と同じ *Subject to the exception in section 4.4*（109 行）・*4.5*（130 行）の形で、*With the exception in* は 0 回である。例外を除く読みに書き換わった |
| Open Logistics License（2022） | Chestek 氏 2022-07-04（個人の立場と断った通）、*Subject Matter* の定義の *in accordance with a copyright notice inserted into or attached to the work* の句について: [*"This clause seems"*](rounds/2022-04-license-review-open-logistics-license-observed-2of15.txt#L97-L97) [*"unnecessary. If a third-party included component states that it is under"*](rounds/2022-04-license-review-open-logistics-license-observed-2of15.txt#L98-L98) | 承認（OLFL-1.3）。定義は *which are made available under this License.*（10 行）で終わり、通知の句は無い |

**一覧に無い 13 のライセンス**（年・言った人。PUWL・AIAL v2・Linkumori は `license-discuss` での議論）:

- SGI OpenVault（1999・Behlendorf 氏・輸出の定め）、GNU License for Hardware（1999・Ken Coar 氏・前文）、RealNetworks の RTSP Proxy License（2001・Nelson 氏）
- German Free Software License（2004・Nelson 氏 [*"unclear wording due to poor translation.  Or, Section 3(6) is probably"*](rounds/2004-12-license-discuss-gfsl-nelson-intrinsic-need-observed.txt#L46-L46)）
- BSD+1（2010・Berkus 氏 [*"adding a condition which has no purpose; only commercial distributors"*](rounds/2010-04-license-review-bsd-plus-1-berkus-pick-established-license-observed.txt#L28-L28)）
- Open Innovation License（2020・Chestek 氏 [*"is unnecessary. The terms copied, modified, redistributed,"*](rounds/2020-12-license-review-oin-chestek-non-operative-words-observed.txt#L40-L40)）
- MGB 1.0（2025・4 通: Smith 氏 2025-02-10 [*"them under an open source license really has no effect if they don't"*](rounds/2025-02-license-review-mgb-smith-cannot-contract-around-patent-exhaustion-observed.txt#L45-L45)、Chestek 氏 2025-03-06 [*"I don't understand the value of saying any of this:"*](rounds/2025-03-license-review-mgb-chestek-value-of-saying-what-would-be-true-anyway-observed.txt#L21-L21)、2025-03-20 の補償の条、2025-09-19 [*"warranty is redundant to Section 8. I would weigh whether it really is"*](rounds/2004-to-2026-license-lists-rule-census-cited-observed-3of6.txt#L432-L432)）
- ModelGo Zero License 2.0（2025・Berkus 氏・下の逆側 (1)）
- Irrevocable MIT（2025・Smith 氏 2025-08-14 と Chestek 氏 2025-08-15 [*"in the new paragraph is surplusage, circular or just a bad idea; so all"*](rounds/2025-08-license-review-mit-i-chestek-surplusage-circular-perpetual-irrevocable-observed.txt#L24-L24)。提出は取り下げられた）
- PUWL（2025・Chestek 氏 [*"surplusage too; it goes without saying that's the extent to which it can"*](rounds/2025-10-license-discuss-puwl-chestek-fullest-extent-surplusage-observed.txt#L43-L43)。`against-2.md` #337 の元）
- Orivex Syscall Note License（2025・Chestek 氏 [*"You have many sections that are unnecessary, circular, or redundant. For"*](rounds/2025-10-license-review-osn-chestek-unnecessary-circular-redundant-observed.txt#L49-L49)）
- AIAL v2（2026・Chestek 氏・出所の情報の定めは法的な効果を持たない）、Linkumori（2026・Chestek 氏 [*"but it is redundant to parts of the Apache license"*](rounds/2026-06-license-discuss-linkumori-chestek-holder-or-owner-observed.txt#L80-L80)）

**数**: 23 通のうち 2019 年より前は 9 通、2019〜2022 年は 3 通、2025〜2026 年は 11 通である。2025〜2026 年の 11 通のうち 8 通は Chestek 氏で、そこで言われた 7 つのライセンス（MGB・ModelGo・Irrevocable MIT・PUWL・OSN・AIAL v2・Linkumori）はどれも一覧に無い。承認された 6 の帰結は、提出の条を残した 2（EUPL・MPL 2）、一部を残した 1（OSET）、書き換えた 1（CAL）、消した 1（Open Logistics）と、審査の中で足す案が不要と言われて入らなかった 1（OFL）である。提出の条についての 5 に限ると、残す側が 3（一部を含む）、変える・消す側が 2 になる。

**ACD に当てる**: 1.6 草案（1.7 / 1.8 の元）の区切り線より下を、大小文字を区別せず空白を均して数えた（2026-12-22）。

- *to the fullest extent* は 8 回（1.4 は 9 回）。Chestek 氏が PUWL で surplusage と書いた句の形で、`against-2.md` #337 が扱っている。
- *does not limit* は 4 回（1.4 は 1 回）。
- *Nothing in* は 2 回（1.4 は 10 回）。
- 1.6 草案は 1.4 より *Nothing in* を減らし、*does not limit* を増やした。6 か所のどれにも、要るか要らないかを問うた試作は無い（本文 27cebe に確かめた・2026-12-22）。語を言い換える単位は 3 つ在る。
  - 1.6 草案の §8.1 の *Section 8.1 does not limit Section 5.3* は、英文再構成 686（`docs/architecture/acd-1.7-trials/`）が *limits neither … nor* の形へ言い換える。
  - 1.6 草案の §8.2 の *does not limit an order to perform* は、Codex の 078 が言い換える（議題 141 で採らなかった初回 100 案の 1 つ）。
  - 1.6 草案の §10.4 の *Nothing in Section 10.4 obliges anyone to submit or to accept anything.* は、7 冊目の試作（`ACD-1.6-SEVENTH-CLARITY-TRIAL.md` の第 5 組）が *Section 10.4 obliges no one to submit or accept anything.* に言い換える。この組は議題 141 の発議 v2（91 組）に入っており、採れば 1.7 草案で替わり、*Nothing in* は 1 になる（本文 27cebe の手元の予行による・main には無い・議題 141 はまだ決まっていない）。
- どの単位も触っていない 3 か所:
  - 1.6 草案の §8.2 の除外の頭 *Section 8.2 does not limit:*。(a)〜(c) の除外を並べる文で、条の働きを決める。ただし (b) *any other liability that the law does not permit to be limited* は、法が許さない限りは効かないという、言わなくても真の形に近い（Chestek 氏が PUWL で surplusage と書いた句と同じ向き）。
  - 1.6 草案の §5.6 の *nothing in Section 5.5 lets the terms or measures it names*（英文再構成 666 は、1.7 で別の形に替わった）。
  - 1.6 草案の §10.7（6.1 について）の *Section 6.1 does not limit the permissions in Sections 10.3 and 10.5*。条の間の優先を決める文である。
- どの文が言わなくても真かは、この数えでは決まらない。本文を読んで分ける必要がある。

**読み**: 決める側は、提出の条が不要・冗長・効果が無いと言う。言われた条の帰結は、承認された提出でも割れる。残した例（EUPL・MPL 2）も、消した例（Open Logistics）も、書き換えた例（CAL）も在る。ただし言った人の多くは、直近の 2 年で同じ人（Chestek 氏）であり、そこで言われたライセンスはまだ 1 つも一覧に無い。ACD が出す版を短くすること（オーナーの 2026-12-14 の依頼「同じ効果なら短く」・議題 116）は、この直近の向きに沿う。凍結した 1.4 は直せない（Check 453）ので、この向きに応える道は次版（1.7 / 1.8）の本文に在る。

**逆側（同じ重さで）**:

1. 不要と言われることは、それだけでは OSD 違反ではない。Berkus 氏は 2025-02-14 に [*"While an entirely unnecessary clause, and something we advise strongly"*](rounds/2025-02-license-review-modelgo-berkus-unnecessary-not-osd-violation-observed.txt#L30-L30) [*"against, we haven't held this kind of clause to be an OSD violation in"*](rounds/2025-02-license-review-modelgo-berkus-unnecessary-not-osd-violation-observed.txt#L31-L31) [*"the past.  Several approved licenses carry something similar,"*](rounds/2025-02-license-review-modelgo-berkus-unnecessary-not-osd-violation-observed.txt#L32-L32) と書いた。承認された 6 のうち 3（EUPL・MPL 2・OSET の一部）は、言われた定めを残して承認された。
2. 承認された提出は、提出の側が不要と認めた定めを残した例も持つ。BSD + Patent の提出の側の Smith 氏は 2017-03-13 に [*"I'm now of the mind to keep in the bracketed provisions, given that I think being express/explicit is better, even if there is an argument that these provisions are somewhat unnecessary"*](rounds/2017-03-license-review-bsd-patent-smith-explicit-even-if-unnecessary-observed.txt#L27-L27) と書き、承認された BSD-2-Clause-Patent は *already acquired or hereafter acquired*（9 行）と、明示の外の許諾を否む文（15 行）を持つ。ただし Smith 氏はこのとき提出の側で、決める側の文ではない。
3. 直近の 7 つが一覧に無いことを、不要の指摘のせいとは言えない。同じ提出には、ほかの欠陥が並んでいた（Irrevocable MIT は取り下げられた。OSN は同じ通で特許の許諾が非自由と言われ、MGB は同じ月に特許の留保が OSD 7 に反しうると言われた）。
4. 帰結は時間の順だけである。EUPL・MPL 2・OSET で、承認された本文がその通を受けて変わったかは、改訂の理由の記録に当てていない。
5. 消された例（Open Logistics）と書き換えた例（CAL）は、審査の中で版を改めて応えた。この道は、凍結した 1.4 を出す場合には取れない。
6. 型で拾った数なので下限である。`is_decider` は名で照らし、言った時の役は確かめていない（Behlendorf 氏 2008、Rosen 氏 2008・2010、Berkus 氏 2010・2015 の役も）。Chestek 氏 2022-07-04 の通は個人の立場と断って書かれている。

**この節が establish しないこと**: 不要な定めを消せば承認されること。1.6 草案の *does not limit* の 4 か所や *to the fullest extent* の 8 か所が不要であること。直近の 2 年の向きが、ルールの改定の後も続くこと。

**反映**: 1c 種（1.7 の短くする試作の材料 —— 1.6 草案の 6 か所（§8.1・§8.2 の 2 つ・§5.6・§10.4・§10.7）を、条の間の優先を決める文か、言わなくても真の文かに分ける。言い換えの単位（686・078・7 冊目の第 5 組）と同じ文を触るので、当日は組で当てる。言い換えの逆側にも、承認の例（EUPL・MPL 2・BSD + Patent）と消された例（Open Logistics）の両方が在ることを足しうる）—— 本文へ送る。against #337 の逆側に、Berkus 氏 2025 の「不要だが OSD 違反とはしてこなかった」（同じ文の「強く勧めない」と並べて）と、承認された 6 の帰結の割れ方を足した —— ドシエ・PR 11637。errata は無し。
