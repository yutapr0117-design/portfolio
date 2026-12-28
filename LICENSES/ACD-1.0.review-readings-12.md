---
file: LICENSES/ACD-1.0.review-readings-12.md
audience: OSI license-review / license-discuss participants, licence reviewers, 監査人
last-updated: 2026-12-28
reachable-via: ACD-1.0.review-readings.md
canonical-ref: LICENSES/ACD-1.0.review-readings.md / LICENSES/ACD-1.0.review-readings-11.md / LICENSES/READ-THREADS.txt / LICENSES/AS-OF.md
---

# 採掘の記録の続き（節 1.579 から）

`ACD-1.0.review-readings-11.md` は §1.578 を足した時点で 138,607 B になった（2026-12-22・`wc -c`）。§1.579（約 16,000 B）を足すと 150,000 B を越え、Check 495 の byte の advisory（160,000 B）まで 1 節分しか残らない。そこで、越える前に節 1.579 からの節をここへ置く（機械層と決めた目安: 次の節で 150,000 B を越えるなら新しい冊・2026-12-22）。節の形・反映の欄・引用の規律は readings-11 と同じ。節番号は readings-11 の続きで、文書をまたいで重ならない（Check 500 が重複を止める）。readings-11 の既存の節は動かしていない。

## 1.579 決める側が、提出の条を「不要・冗長・効果が無い」と書いた通（19 のライセンス・23 通）と、その帰結 —— 承認された 6 のうち、言われた条を残したのは EUPL と MPL 2（形を変えて）、一部を残したのは OSET と Open Logistics（他の部品の節は残り、通知の句と文書の句が消えた）、書き換えたのは CAL。2025〜2026 年の 11 通のうち 8 通は Chestek 氏で、その 7 つのライセンスはどれも一覧に無い〔2026-12-22 補い（採掘・本文の注）: 「その 7 つ」は 11 通で言われたライセンスの数で、Chestek 氏の 8 通の 6 つと Berkus 氏の ModelGo を合わせたもの〕。Berkus 氏は 2025 年に「不要だが、この種の条を OSD 違反とはしてこなかった」と書いた（2026-12-22）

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
| EUPL（2008） | Brian Behlendorf 氏 2008-03-17、欧州委員会が新しい訳と新版を出す定めについて、新しい訳はこのライセンスの下の利用者に効かないはずだとして: [*"so that seems superfluous."*](rounds/2008-03-license-review-eupl-behlendorf-new-translations-superfluous-observed.txt#L55-L55) | 承認（EUPL-1.1・2009）。定めは残り、1.1 は「付与した権利の範囲を減らさずに」の限りを足した（`review-readings-11.md` §1.577 の EUPL の行）。この限りを足す案は、氏の通が引く提出の側の Schmitz 氏の文に既に在り、この通を受けて出た案ではない。superfluous は新しい訳についての語で、新版については、氏は同じ通で、新しい文言は（著作権者の名などの中立な変更を除き）OSI への再提出を要し、[*"and must not automatically apply to prior EUPL-licensed works."*](rounds/2008-03-license-review-eupl-behlendorf-new-translations-superfluous-observed.txt#L80-L80) と書いた |
| SIL Open Font License 1.1（2008） | 不要と言われたのは提出の条ではなく、審査の中で Perens 氏が足すよう勧めた文である。提出の側の Spalinger 氏が文書への埋め込みを問うたのに応えた案で、Rosen 氏の通の Outlook 形の引用に残る: [*"font shall not be considered to be a derivative work of this font. For"*](rounds/2008-11-license-review-ofl-rosen-linking-unnecessary-ineffective-observed.txt#L46-L46)。Rosen 氏 2008-11-10: [*"is unnecessary and ineffective to say anything about linking of the font in"*](rounds/2008-11-license-review-ofl-rosen-linking-unnecessary-ineffective-observed.txt#L20-L20) [*"the license itself."*](rounds/2008-11-license-review-ofl-rosen-linking-unnecessary-ineffective-observed.txt#L21-L21) | 承認（OFL-1.1）。足す案は入らなかった。承認された本文に *derivative work of this font* の語は無く、文書は前文の *does not apply to any document created using the fonts*（9 行）で扱う。同じ往復で、Rosen 氏は [*"Bruce, I agree, we're agreed."*](rounds/2008-11-license-review-ofl-rosen-linking-unnecessary-ineffective-observed.txt#L19-L19) と書いた |
| MPL 2（2010 の案） | Rosen 氏 2010-11-24、案の 11 条（GPL のコードと組み合わせる許し）について: [*"MPL code with GPL code is entirely unnecessary. More"*](rounds/2010-11-license-review-mpl2-rosen-section-11-entirely-unnecessary-observed.txt#L31-L31)。続けて、その組み合わせだけが許されるという誤った印象を残すと書いた | 承認（MPL-2.0）。組み合わせの許しは 3.3（*Distribution of a Larger Work*・185 行）に形を変えて残る。3.3 は、まずどの条件でも Larger Work を配ってよいと書き、そのうえで Secondary License との組み合わせを許す。誤った印象への懸念には、一般の文を先に置く形で応えたと読めるが、時間の順だけである |
| OSET Public License（2015） | Josh Berkus 氏 2015-09-17、提出の 3.5B と 4 条に足された国家安全保障の語を論じたスレッドで: [*"Precisely.  If governments already have immunity, the clause is not"*](rounds/2015-09-license-review-oset-ns-berkus-not-needed-observed.txt#L27-L27) [*"needed; if they don't, then the clause is bad.  Either way, it is not"*](rounds/2015-09-license-review-oset-ns-berkus-not-needed-observed.txt#L28-L28) [*"something OSI should be endorsing."*](rounds/2015-09-license-review-oset-ns-berkus-not-needed-observed.txt#L29-L29) | 承認（OSET-PL-2.1）。3.5.2 は *national security, or public interest* の語を残す（93 行）。4 条（法令で従えないとき・95〜98 行）は *statute, judicial order, or regulation* だけを挙げ、国家安全保障の語を持たない。Berkus 氏がどちらの条を指したかは通に書かれていない〔2026-12-22 補い（採掘・本文の注）: 4 条の語は、提出の側が足したものだった。Meeker 氏は 2015-09-07 に、4 条で *national security or necessity of public interest* を *statute, judicial order, or regulation* に足したと書き、[*"If there is a difference, it would be a matter of national security or necessity of public interest that is not embodied in any law."*](rounds/2015-09-license-review-oset-meeker-section-4-added-national-security-observed.txt#L22-L22) と続けた。承認された 4 条はこの語を落とし、3.5.2 は残した〕 |
| CAL（2019） | Pamela Chestek 氏 2019-04-27、2.2.2 の *With the exception in section 2.4* について、例外を除く意味でないなら: [*"then the clause is unnecessary. The language is also different from"*](rounds/2019-04-license-review-cal-approval-observed-6of61.txt#L183-L183) | 承認（CAL-1.0）。承認された本文は、Chestek 氏が並べた 2.2.1 と同じ *Subject to the exception in section 4.4*（109 行）・*4.5*（130 行）の形で、*With the exception in* は 0 回である。例外を除く読みに書き換わった |
| Open Logistics License（2022） | Chestek 氏 2022-07-04（個人の立場と断った通）、*Subject Matter* の定義の *as well as the other components protected under copyright, design and/or patent law which are made available under this license in accordance with a copyright notice inserted into or attached to the work* の節（他の部品を定義に含める節）について: [*"This clause seems"*](rounds/2022-04-license-review-open-logistics-license-observed-2of15.txt#L97-L97) [*"unnecessary. If a third-party included component states that it is under"*](rounds/2022-04-license-review-open-logistics-license-observed-2of15.txt#L98-L98) | 承認（OLFL-1.3）。定義は *which are made available under this License.*（10 行〔2026-12-22 訂正（採掘・本文の注）: SPDX の写し（head 8ef412df）では 11 行目〕）で終わり、通知の句と、1.0 でその後ろに在った文書の句（*as well as the application and user documentation*）は無い。ただし、不要と言われた節の本体は *as well as any other components protected under copyright, design and/or patent law* の形で残る（一部を残した例） |

**一覧に無い 13 のライセンス**（年・言った人。PUWL・AIAL v2・Linkumori は `license-discuss` での議論）:

- SGI OpenVault（1999・Behlendorf 氏・輸出の定め）、GNU License for Hardware（1999・Ken Coar 氏・前文）、RealNetworks の RTSP Proxy License（2001・Nelson 氏）
- German Free Software License（2004・Nelson 氏 [*"unclear wording due to poor translation.  Or, Section 3(6) is probably"*](rounds/2004-12-license-discuss-gfsl-nelson-intrinsic-need-observed.txt#L46-L46) [*"unnecessary."*](rounds/2004-12-license-discuss-gfsl-nelson-intrinsic-need-observed.txt#L47-L47)。訳の悪さは 3(5) を例に挙げた文で、不要と言われたのは 3(6)）
- BSD+1（2010・Berkus 氏 [*"You're adding a condition which has no purpose; only commercial distributors care about copyleft requirements."*](rounds/2010-04-license-review-bsd-plus-1-berkus-pick-established-license-observed.txt#L27-L29)）
- Open Innovation License（2020・Chestek 氏 [*"is unnecessary. The terms copied, modified, redistributed,"*](rounds/2020-12-license-review-oin-chestek-non-operative-words-observed.txt#L40-L40)）
- MGB 1.0（2025・4 通: Smith 氏 2025-02-10 [*"them under an open source license really has no effect if they don't"*](rounds/2025-02-license-review-mgb-smith-cannot-contract-around-patent-exhaustion-observed.txt#L45-L45)、Chestek 氏 2025-03-06 [*"I don't understand the value of saying any of this:"*](rounds/2025-03-license-review-mgb-chestek-value-of-saying-what-would-be-true-anyway-observed.txt#L21-L21)、2025-03-20 の補償の条、2025-09-19 [*"The waiver of warranty is redundant to Section 8. I would weigh whether it really is necessary to tell people what they should already know, which is that they have to abide by the law, and consider taking the entire paragraph out."*](rounds/2004-to-2026-license-lists-rule-census-cited-observed-3of6.txt#L431-L434)）
- ModelGo Zero License 2.0（2025・Berkus 氏・下の逆側 (1)）
- Irrevocable MIT（2025・Smith 氏 2025-08-14 と Chestek 氏 2025-08-15 [*"in the new paragraph is surplusage, circular or just a bad idea; so all"*](rounds/2025-08-license-review-mit-i-chestek-surplusage-circular-perpetual-irrevocable-observed.txt#L24-L24)。提出は取り下げられた）
- PUWL（2025・Chestek 氏 [*"surplusage too; it goes without saying that's the extent to which it can"*](rounds/2025-10-license-discuss-puwl-chestek-fullest-extent-surplusage-observed.txt#L43-L43)。`against-2.md` #337 の元）
- Orivex Syscall Note License（2025・Chestek 氏 [*"You have many sections that are unnecessary, circular, or redundant. For"*](rounds/2025-10-license-review-osn-chestek-unnecessary-circular-redundant-observed.txt#L49-L49)）
- AIAL v2（2026・Chestek 氏・出所の情報の定めは法的な効果を持たない）、Linkumori（2026・Chestek 氏 [*"but it is redundant to parts of the Apache license"*](rounds/2026-06-license-discuss-linkumori-chestek-holder-or-owner-observed.txt#L80-L80)）

**数**: 23 通のうち 2019 年より前は 9 通、2019〜2022 年は 3 通、2025〜2026 年は 11 通である。2025〜2026 年の 11 通のうち 8 通は Chestek 氏で、そこで言われた 7 つのライセンス（MGB・ModelGo・Irrevocable MIT・PUWL・OSN・AIAL v2・Linkumori）はどれも一覧に無い。承認された 6 の帰結は、提出の条を残した 2（EUPL・MPL 2）、一部を残した 2（OSET・Open Logistics）、書き換えた 1（CAL）と、審査の中で足す案が不要と言われて入らなかった 1（OFL）である。提出の条についての 5 に限ると、残す側が 4（一部を含む）、書き換えた側が 1 になる。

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

**読み**: 決める側は、提出の条が不要・冗長・効果が無いと言う。言われた条の帰結は、承認された提出でも割れる。残した例（EUPL・MPL 2）も、一部を残した例（OSET・Open Logistics）も、書き換えた例（CAL）も在る。ただし言った人の多くは、直近の 2 年で同じ人（Chestek 氏）であり、そこで言われたライセンスはまだ 1 つも一覧に無い。ACD が出す版を短くすること（オーナーの 2026-12-14 の依頼「同じ効果なら短く」・議題 116）は、この直近の向きに沿う。凍結した 1.4 は直せない（Check 453）ので、この向きに応える道は次版（1.7 / 1.8）の本文に在る。

**逆側（同じ重さで）**:

1. 不要と言われることは、それだけでは OSD 違反ではない。Berkus 氏は 2025-02-14 に [*"While an entirely unnecessary clause, and something we advise strongly"*](rounds/2025-02-license-review-modelgo-berkus-unnecessary-not-osd-violation-observed.txt#L30-L30) [*"against, we haven't held this kind of clause to be an OSD violation in"*](rounds/2025-02-license-review-modelgo-berkus-unnecessary-not-osd-violation-observed.txt#L31-L31) [*"the past.  Several approved licenses carry something similar,"*](rounds/2025-02-license-review-modelgo-berkus-unnecessary-not-osd-violation-observed.txt#L32-L32) と書いた（ModelGo Zero 2.0 の、適用されるすべての法に従って使えと求める条について）。ただし同じ日に、Chestek 氏（個人の立場と断った通）は同じ条について [*"The OSI is not likely to approve a license that has this particular use restriction."*](rounds/2025-02-license-review-modelgo-zero-chestek-undefined-annexes-observed.txt#L23-L24) と書いた（OSD のどの条に反するかは書いていない）。OSD 違反とされてこなかったことは、承認の見込みが在ることを意味しない。承認された 6 のうち 3（EUPL・MPL 2・OSET の一部）は、言われた定めを残して承認された。
2. 承認された提出は、幾らか不要だという議論が在りうると提出の側が書いたうえで、明示する方がよいとして残した定めの例も持つ。BSD + Patent の提出の側の Smith 氏は 2017-03-13 に [*"I'm now of the mind to keep in the bracketed provisions, given that I think being express/explicit is better, even if there is an argument that these provisions are somewhat unnecessary"*](rounds/2017-03-license-review-bsd-patent-smith-explicit-even-if-unnecessary-observed.txt#L27-L27) と書き、承認された BSD-2-Clause-Patent は *already acquired or hereafter acquired*（9 行）と、明示の外の許諾を否む文（15 行）を持つ。ただし Smith 氏はこのとき提出の側で、決める側の文ではない。
3. 直近の 7 つが一覧に無いことを、不要の指摘のせいとは言えない。同じ提出には、ほかの欠陥が並んでいた（Irrevocable MIT は取り下げられた。OSN は同じ通で特許の許諾が非自由と言われ、MGB は同じ月に特許の留保が OSD 7 に反しうると言われた）。
4. 帰結は時間の順だけである。EUPL・MPL 2・OSET で、承認された本文がその通を受けて変わったかは、改訂の理由の記録に当てていない。
5. 消された例（Open Logistics）と書き換えた例（CAL）は、審査の中で版を改めて応えた。この道は、凍結した 1.4 を出す場合には取れない。
6. 型で拾った数なので下限である。`is_decider` は名で照らし、言った時の役は確かめていない（Behlendorf 氏 2008、Rosen 氏 2008・2010、Berkus 氏 2010・2015 の役も）。Chestek 氏 2022-07-04 の通は個人の立場と断って書かれている。

**この節が establish しないこと**: 不要な定めを消せば承認されること。1.6 草案の *does not limit* の 4 か所や *to the fullest extent* の 8 か所が不要であること。直近の 2 年の向きが、ルールの改定の後も続くこと。

**反映**: 1c 種（1.7 の短くする試作の材料 —— 1.6 草案の 6 か所（§8.1・§8.2 の 2 つ・§5.6・§10.4・§10.7）を、条の間の優先を決める文か、言わなくても真の文かに分ける。言い換えの単位（686・078・7 冊目の第 5 組）と同じ文を触るので、当日は組で当てる。言い換えの逆側にも、承認の例（EUPL・MPL 2・BSD + Patent）と消された例（Open Logistics）の両方が在ることを足しうる）—— 本文へ送る。against #337 の逆側に、Berkus 氏 2025 の「不要だが OSD 違反とはしてこなかった」（同じ文の「強く勧めない」と並べて）と、承認された 6 の帰結の割れ方を足した —— ドシエ・PR 11637。errata は無し。

## 1.580 決める側が、提出の条どうしの矛盾・循環・語の揺れを指摘した通（24 のライセンス・34 通）と、その帰結 —— 承認された 2 つのうち、CAL は循環を切って定義を足し、自己矛盾と言われた目的の文は残した。Open Logistics は終了の句を差し替えた。1.6 草案の相互参照の 2 循環は §10.2 と §10.4 の 1 組で、1.4 には無い（2026-12-22）

**方法**: §1.575〜§1.579 と同じく、問われた条の帰結を見る。§1.534 は矛盾の型を 3 例で 1.6 草案に当てたが、帰結は見ていない。両 list の全期間（写し `~/osi-archive-cache`）で、census の決める側の差出人の、引用でない文を読んだ。署名は §1.578 と同じく、`-- ` の行より下と service mark の行だけを消した。

1. 次の型に当たる語を持ち、同じ文の中に条や文書を指す語（*section*・*clause*・*paragraph*・*preamble*・*definition*・*provision*・*grant*・*term* とその複数形、*itself*・*each other*・*internally*・*terminology*・*text*・*document*・*this license* など）を持つ通: 127 通。
2. 型を足した 2 本目（*conflict between*・*reconcile*・*tension with*・*clash*）を当て、件名が提出や議論のスレッドに見える通のうち、1 で拾わなかった通: 78 通。

```
\b(contradict\w*|self-contradict\w*|inconsisten\w*|circular\w*|conflicts? with|conflicting|in conflict|at odds with|irreconcil\w*|mutually exclusive)\b
2 本目で足した選択肢: conflicts? between | reconcil\w* | tension (between|with) | clash\w*
```

205 通を読んで分けた。

| 分類 | 通 |
| :-- | --: |
| 提出または議論のライセンスの本文が、自分の中で矛盾する・循環する・語が揺れる | 34 |
| 本文と、その FAQ の食い違い | 1 |
| 既存のライセンスに足した条が、元のライセンスの条と食い違う | 1 |
| 一般の言明（矛盾は承認しない理由になる、など） | 4 |
| そのほか（ライセンスと OSD・目的と OSD・提出者の説明どうし・法や判決との食い違い・OSI の判断の一貫性・ライセンスの文の引用・議論の進め方） | 165 |

34 通の話者は Chestek 氏 9、Perens 氏 8、Smith 氏 8、Berkus 氏 4、Fontana 氏 3、Piana 氏 2 である。Smith 氏の 2017 年と 2019 年の通は、理事になる前のものである（2021-02-19 の議事録の理事の一覧に名は無い・readings-7 の表。census の決める側は名前で数える）。

**承認された 2 つの帰結**（SPDX の写し・head 8ef412df の本文で照らした）:

| ライセンス | 言われたこと | 承認された本文 |
| :-- | :-- | :-- |
| Cryptographic Autonomy License（2019〜2020） | Chestek 氏 2019-04-27: [*"Section 2.2.1 and 2.4 are circular references so that it's not clear"*](rounds/2019-04-license-review-cal-approval-observed-6of61.txt#L168-L168)。2.2.1 は 2.4 の例外に従い、2.4 は 2.2.1 に従えと言っていた | 循環を切った。4.1（109 行）は *Subject to the exception in section 4.4* と言い、4.4（215〜221 行）は 4.1 を指し返さず、条件を *only relative to those who are Recipients of the Work from You* に限る |
| 同 | Fontana 氏 2020-02-07: [*"A couple of extremely minor points: Capital-a"*](rounds/2019-04-license-review-cal-approval-observed-51of61.txt#L4-L4) …[*"appear to be used inconsistently and there is no definition of"*](rounds/2019-04-license-review-cal-approval-observed-51of61.txt#L5-L5)（*Access* の大文字と小文字） | 定義を足した。4.1 は *the Source Code corresponding to the Work ("Access").*（110〜111 行）で語を定める |
| 同 | Perens 氏 2019-08-13（Beta 2）: [*"it is self-contradictory, in that it states that the licensee has unlimited"*](rounds/2019-04-license-review-cal-approval-observed-24of61.txt#L574-L574) [*"permission to use, and then limits that permission by specifying a"*](rounds/2019-04-license-review-cal-approval-observed-24of61.txt#L575-L575) | 残した。1 条（20〜22 行）は *unlimited permission to use and modify* を *for Your private purposes* に限って持ち、続く段（25〜30 行）が第三者への義務を課す |
| Open Logistics License（2022） | Smith 氏 2022-04-15（v1.0）: [*"The patent clause is awkwardly written and self-contradictory."*](rounds/2022-04-license-review-open-logistics-license-observed-1of15.txt#L269-L269) 2022-09-19（v1.1）: [*"Those two clauses seem mutually contradictory: if you"*](rounds/2022-04-license-review-open-logistics-license-observed-4of15.txt#L738-L738)。特許の許諾は後の改変に及ばないのに、終了は *contributory factor* の主張で起きる、という指摘 | 終了の句を差し替えた。1.3 の終了（126〜132 行）は *constitutes patent infringement or indirect infringement* と言い、*contributory* の語は 0 回。許諾の限り（121〜124 行）は残した。差し替えは、提出者が 2022-11-28 に `license-discuss` へ出した v1.2 の添付で既に入っていた（2022-12-05 に `license-review` へ再提出）。提出者は 11-28 の通で [*"We have tried to respond to McCoy's comments and made some of the wording clearer and more explicit."*](rounds/2022-04-license-review-open-logistics-license-observed-6of15.txt#L467-L467) と書いた（どの指摘にどの語で応えたかは挙げていない）。受領文の 15 冊の範囲では、Smith 氏がこの形を論じた通は見つからなかった |

**一覧に無い 22 のライセンス**（年・言った人。SPDX の OSI 承認の一覧に無い。SSPL は提出者が取り下げた）:

- Simple Public License の第 2 案（1999・Perens 氏・競合製品の制限と改変版の例外）、Free World Licence（1999・Perens 氏・集積の段）、SOS license（1999・Perens 氏）
- Russian Permissive Free Software Licence（2014・Fontana 氏・訳の中で責任の制限が何か所にも書かれ、食い違いうるという懸念）、ZENTAO Public License（2016・Piana 氏）、License Zero Reciprocal の書き直し（2017・Smith 氏・著作権に *infringe*、特許に *read on* という語の揺れ）
- NOSA 2.0（2018・Perens 氏・派生物の定義が循環する。同じ趣旨の通が翌日にも 1 通）、ESA-PL Strong 2.3（2018・Perens 氏・3.4 と 3.3(b)）
- SSPL v1（2018・Fontana 氏 [*"And that this paragraph is arguably in conflict with section"*](rounds/2018-10-license-review-sspl-fontana-aggregate-conflict-section-13-observed.txt#L38-L38)、他の人の指摘を伝えた。Piana 氏 [*"seem to directly contradict other rules in the same legal text"*](rounds/2004-to-2026-license-lists-rule-census-cited-observed-1of6.txt#L332-L332)）
- Libre Source License（2019・Smith 氏 [*"The patent grants are also inconsistent as between the preamble and the grant itself."*](rounds/2019-08-license-discuss-libre-source-license-observed.txt#L17-L17) と Chestek 氏）
- Open Source Social Network License（2020・Berkus 氏 2 通 [*"For example, clauses (3) and (4) directly contradict each other, something that any drafting expert would have pointed out."*](rounds/2020-03-license-review-ossn-berkus-clauses-contradict-observed.txt#L44-L45)）
- Open Constitution License v1（2023・Berkus 氏 [*"The text in many of these callouts directly contradicts"*](rounds/2023-08-license-review-open-constitution-berkus-callouts-contradict-observed.txt#L32-L32)）、Zeppelin Public License（2023・Smith 氏 [*"Sections 1 & 3 are also mutually contradictory, at least with respect to binaries"*](rounds/2023-10-license-review-zeppelin-smith-sections-mutually-contradictory-observed.txt#L27-L27)）
- Software and Development License 3.0（2024・Perens 氏 [*"You are self-contradictory here, as your previous sentence can be read"*](rounds/2024-01-license-discuss-sadl-perens-legal-professional-observed.txt#L90-L90)）
- MGB（2024 の議論の通と 2025 の提出・Chestek 氏が他の人の読みに同意した通と、Smith 氏 [*"The grant itself is internally inconsistent"*](rounds/2025-09-license-review-mgb-smith-inconsistent-terminology-observed.txt#L40-L40)）
- Better Attribution License（2025・Chestek 氏・並行して書くべき許諾の構造）、PUWL（2025・Chestek 氏 2 通 [*"internally contradictory."*](rounds/2025-10-license-discuss-puwl-chestek-chatgpt-statement-observed.txt#L64-L64)）
- Orivex Syscall Note License（2025・Smith 氏 [*"At least the Limitation of Liability clause (8) and the Indemnity"*](rounds/2004-to-2026-license-lists-rule-census-cited-observed-4of6.txt#L64-L64) [*"clause (9) are in conflict."*](rounds/2004-to-2026-license-lists-rule-census-cited-observed-4of6.txt#L65-L65)）
- Project Tick General Public License（2026・Chestek 氏 2 通。草案の議論で定義の循環を、提出で [*"There are internal inconsistencies."*](rounds/2004-to-2026-license-lists-rule-census-cited-observed-6of6.txt#L46-L46)）
- Free Archive License（2026・Berkus 氏 [*"There's also the problem that this paragraph contradicts the first"*](rounds/1999-to-2026-license-lists-unread-threads-cited-observed-3of5.txt#L484-L484)）、Open Source Copyleft License（2026・Chestek 氏 [*"further work - please don't think that you can fix these two problems"*](rounds/2004-to-2026-license-lists-rule-census-cited-observed-5of6.txt#L334-L334) [*"and the license will be fine, there are many other inconsistencies"*](rounds/2004-to-2026-license-lists-rule-census-cited-observed-5of6.txt#L335-L335)）、Milenium License（2026・Smith 氏 [*"is spelled inconsistently throughout the license."*](rounds/2026-05-license-review-milenium-smith-publicly-accessible-undefined-observed.txt#L23-L23)・名の綴り）

ほかの型の 2 通: ESA Permissive PL v2.3 で本文と FAQ の食い違い（Masson 氏 2020-04-28 のまとめ [*"Concern was expressed with conflicts between the license text and its"*](rounds/2020-04-license-review-esa-permissive-masson-summary-text-faq-conflict-observed.txt#L32-L32)・一覧に無い）〔2026-12-22 補い（採掘・議題 146 の票の材料）: この食い違いは、§1.248 が ESA-PL Weak 2.3 で既に読んだ論点（指摘に本文でなく FAQ で答える応答を Perens 氏が低く評した）と同じ系である。ESA Permissive では、Chestek 氏 2019-10-29 が [*"Several times you mentioned changing the FAQs rather than amending the"*](rounds/2004-to-2026-license-lists-bare-licence-and-extrinsic-statements-observed.txt#L97-L97) [*"language of the license itself. As a US lawyer, this is troubling to me"*](rounds/2004-to-2026-license-lists-bare-licence-and-extrinsic-statements-observed.txt#L98-L98) と書いた。理由は米国法で、本文の外の説明はごく限られた場合にしか考慮されず、考慮されても意味を持つのは licensor の意図で、license steward の意図ではない、とした。同じ通は、このライセンスが米国法でなく EU 加盟国の法で解釈されることを認め、EU 法では FAQ の記述が解釈にどう使われるのかを尋ねている。Berkus 氏 2019-12-02 は [*"Even if it's interpreted differently under EU law, as a developer I"*](rounds/1999-to-2026-license-lists-unread-threads-cited-observed-3of5.txt#L123-L123) [*"would not be willing to touch a license whose FAQ apparently differed"*](rounds/1999-to-2026-license-lists-unread-threads-cited-observed-3of5.txt#L124-L124) [*"from the license text."*](rounds/1999-to-2026-license-lists-unread-threads-cited-observed-3of5.txt#L125-L125) と返した。帰結: ESA Permissive は承認されていない。ESA は 2026-04-23 に v2.5 を再提出し、同じ日に Chestek 氏が [*"succeeding Richard Fontana, I followed up on them in October 2019 but"*](rounds/2026-04-license-review-esa-pl-resubmission-chestek-followed-up-2019-no-response-observed.txt#L24-L24) [*"received no response."*](rounds/2026-04-license-review-esa-pl-resubmission-chestek-followed-up-2019-no-response-observed.txt#L25-L25) と返した。この通は、審査が止まった原因までは述べていない。提出者は [*"review process stalled."*](rounds/2026-04-license-review-esa-pl-resubmission-chestek-followed-up-2019-no-response-observed.txt#L53-L53) とだけ書き、2019-11 の理事会の議事録は [*"both OSI and ESA responsiveness not ideal."*](rounds/2026-12-23-osi-board-minutes-2019-11-fall-f2f-snapshot.txt#L261-L261) と双方の応答を挙げる。FAQ の食い違いを決める側が判断した記録は無い〕、AGPL に非商用の条を足した案で、足した条が AGPL の 2 条と食い違う（Chestek 氏 2026-08-05・議論）。

**数**: 34 通のうち 2019 年より前は 11 通、2019〜2022 年は 9 通、2023〜2024 年は 4 通、2025〜2026 年は 10 通である。承認されたのは CAL（3 通）と Open Logistics（2 通）の 2 つで、どちらも版を改めてから承認された。2 つの帰結は、循環と定義の欠けを直した 1（CAL）、言われた文を残した 1（CAL の目的の文）、句を差し替えた 1（Open Logistics）である。

**ACD への当て**（区切り線より下・機械で数え、文を読んだ）:

- **条の相互参照の 2 循環**（CAL の型）: 1.6 草案の各条が *Section N.M* の形で指す条を集め、互いに指し合う組を探した。55 条・64 の参照で、組は 1.6 草案の §10.2 と §10.4 の 1 つである。
  - 1.6 草案の §10.2（564 行）は、Contribution の適用を *as Section 10.4 states* に預ける。
  - 1.6 草案の §10.4（608 行）は、守秘の下で出した Contribution がいつ出されたことになるかを、*for Section 10.2* に、それが入る素材が最初に公にされた時と定める。
  - CAL の 2.2.1 と 2.4 とは違い、この組は解ける。1.6 草案の §10.4 が借りるのは、素材全体を公にする §10.2 の第 1 の場合で、その場合は §10.4 に預けていない。ただし読み手は、Chestek 氏が CAL で読んだように循環と読みうる。本文 27cebe も、解けることを確かめた（§10.2 の第 2 の場合から §10.4 へ、§10.4 から §10.2 の第 1 の場合へ進み、そこは §10.4 を指さないので止まる）。
  - *as that Section states* は、どちらの場合かを名指さない。寄与が入る素材そのものが別の場への守秘の寄与なら、§10.4 はもう一度当たる。ただしそれは外側の素材についてで、輪ではなく外へ向かう鎖であり、公に出た時に止まる。
  - §10.4 の *by anyone* は、§10.2 の「その人か権限を持つ人」に代わる。借りるのは出し方で、出す人ではない。
  - 凍結した 1.4 には、この組は無い（1.4 の 2 循環は §16.4 と §16.5 の 1 組で、§16.5 が §16.4 の語を定める定義の参照である）。本文の照らしでは、1.4 と 1.5 には組を作る 3 つの句が 0 回で、組は 1.6 草案の文が作った（議題 89・90・116）。
- **定義語の小文字**（CAL の *Access*・Milenium の型）: 1.6 草案の定義語 14 のうち、小文字でも使うのは *work* 7 か所と *reservation* 1 か所である。*work* のうち 5 か所は 1.6 草案の §10.1 の通知の例（544〜553 行・*this work* ほか）で、1.4 の通知の例では 1 か所（639 行）だった。1 か所は 1.6 草案の §2.2 の *derivative and collective works*（176 行）、1 か所は 1.6 草案の §6.3 の *associated with a work*（420 行）である。*reservation* は 1.6 草案の §1.10 の定義の中で、指令の 4 条 3 項の留保を言う（122 行）。通知の例は *This notice summarises; the full text governs.* で終わる。
- **責任の制限と補償の衝突**（Orivex の型）: 1.6 草案に *indemn* の語は 0 回で、この型は当たらない。
- **本文と FAQ の食い違い**（ESA Permissive の型）: ACD は入口の文書と FAQ を持つ。照らすのは本文ではなくドシエの面である。

**読み**: 決める側は、矛盾・循環・語の揺れを、OSD の条とは別に、承認を遅らせる理由として挙げてきた（Perens 氏 2009・Fontana 氏 2014 の委員会の報告は §1.460 と O43）。承認された 2 つは、どちらも指摘を受けた版を改めてから承認された。ただし、言われたことの全部を直してはいない。Fontana 氏の *Access* は *extremely minor points* と断った指摘で、CAL は定義を足して応えた。Perens 氏の自己矛盾の指摘は、目的の文を残したまま承認された。ACD の 1.6 草案に、CAL の型の解けない循環は見つからなかった。言われうる所は 2 つある。§10.2 と §10.4 の指し合いと、通知の例の小文字の *work* である。

**逆側**:

1. 矛盾を言われたことは、それだけで承認を止めた記録ではない。CAL は Perens 氏の指摘の文を残して承認された。一覧に無い 22 の多くは、同じ通や同じスレッドで、OSD の条との食い違い（SSPL・ZENTAO・Libre Source・OSSN・FARCL）や、許諾の欠け（MGB・Orivex）を言われている。矛盾の指摘のせいで一覧に無いとは言えない。
2. 循環の検出は、同じ条の中の *Section N.M* の形だけを辿る。*that Section*・*this Section* や、条を名指さない参照は辿らない。組は下限である。
3. 1.6 草案の §10.2 と §10.4 の組が解けるという読みは、こちらの読みである。決める側の読みは記録に無い。
4. 小文字の *work* は、通知の例では使う人が写す平易な文として書いている、という読みもある。CAL の *Access* と違い、通知の例は本文が優先すると自分で言う。
5. 帰結は時間の順だけである。CAL と Open Logistics の本文が、その通を受けて変わったかは、改訂の理由の記録に当てていない。
6. 型で拾った数なので下限である。Smith 氏の 2017 年と 2019 年の通は理事になる前の文で、決める側として数えるかは読み方による。
7. 凍結した 1.4 は版を改めて応えられない。1.4 に組は無く、通知の例の小文字は 1 か所である。

この節は、矛盾の指摘が承認を止めることも、止めないことも establish しない。分かるのは、承認された 2 つが版を改めてから承認され、言われたことの一部を残したことである。

**反映**: 1c 種（1.7 の試作の材料 —— 1.6 草案の §10.2 と §10.4 の指し合いを、§10.4 が §10.2 の第 1 の場合を借りると分かる形にするか、今のまま置くか。§10.1 の通知の例の小文字の *work* 5 か所を、本文の *Work* に揃えるか、平易な文として残すか）—— 本文へ送る。FAQ と入口の文書が 1.4 と 1.6 の本文と食い違わないかの照らし（ESA Permissive の型）—— ドシエが照らした: 1.4 には 2026-12-04 の言い換えの照合で足りる。穴は出す版を 1.7 / 1.8 へ替える日に在り、議題 146 で `SUBMISSION-MATERIALS.md` §0 の段 3b に入れた（ドシエ・PR 12327）。errata は無し（1.4 に組は無く、通知の例の小文字は 1 か所で、本文が優先すると自分で言う）。本文の判断（2026-12-22）: 種 1 は、開く日に、§10.4 の *as that Section states* が第 1 の場合を名指す 0 語か減る語の形を探し、無ければ今のまま置いて、議題 145 の表の §10.4 の行の「問われうる点」に置く（重なる単位は 1.7 の冊の §334 の T500 と §292 の T458）。種 2 は今のまま置く（例は平易な要約で、定義語を本文の外へ持ち出さない）。逆側（Fontana 氏の CAL の大小文字）は、議題 145 の表の §10.1 の行に置く（重なる単位は 004・184・289・481）。〔2026-12-22 補い（採掘・統合の便）: 種 1 は、本文が 1.7 の試作 T576 に取った。本文の手元に在り、main にはまだ無い。1.7 の冊が開けば、その §411 になる〕

## 1.581 決める側は、条が強制できないことを承認の基準にしてきたか —— 「OSD に反しない限り適合に関係しない」（Behlendorf 氏 2000）、「理事会は条の有効性に意見を述べない」（Rosen 氏 2002）、「強制できないと知りつつ字面で適合しない条を承認するのはおかしい」（Chestek 氏 2022）、「強制できない文だけで OSD に適うなら適わない」（Berkus 氏 2023）。強制できないと言われて承認された 2 つ（LBNL BSD・Open Logistics）は、問われた文を残した（2026-12-22）

**方法**: §1.534 はこの型を 1 例（Berkus 氏 2024 の SADL）で 1.6 草案に当てたが、決める側の言明の並びと、言われた提出の帰結は見ていない。両 list の全期間（写し `~/osi-archive-cache`）で、census の決める側の差出人の、引用でない文を読んだ。署名は §1.578 と同じ消し方である。次の型に当たる語と、同じ文の中に条やライセンスを指す語（*section*・*clause*・*provision*・*term*・*condition*・*requirement*・*restriction*・*obligation*・*grant*・*waiver*・*covenant*・*disclaimer* とその複数形、*this license* など）を持つ通は 80 通だった。

```
\b(unenforceab\w*|not (be )?enforceable|(can't|cannot|couldn't|won't|wouldn't|will not|would not|may not|might not) (ever )?be enforced|enforceability|no legal effect|without legal effect|legally (meaningless|ineffective|void)|would not hold up|not hold up in court|(is|be|are|would be) (void|invalid|ineffective)|unlikely to be enforced|hard to enforce|difficult to enforce|impossible to enforce)\b
```

分類は通ごとに手で付けた。境界の 2 通は「そのほか」に置いた。Nelson 氏 2007-12-29（Æsthetic Permissive）の「要件が成り立たない」は、提出者の設計の制約（行数）についての文で、条の効力の判断ではない。Smith 氏 2022-09-19（Open Logistics v1.1）で型に当たった文は、提出者の返信の Outlook 形の引用で、Smith 氏自身の文は特許の条の食い違い（§1.580）である。

| 分類 | 通 |
| :-- | --: |
| 提出されたライセンスの文そのもの（切り離しの条など。引用の印なしで貼られ、census の引用の除去を通った） | 29 |
| 提出か議論のライセンスの条が強制できない・無効だ、という判断 | 19 |
| 強制できることと承認の関係についての一般の言明 | 9 |
| そのほか（法・契約の成立・クリックラップ・GPL 一般・消費者・起草の勧め。他人の文が Outlook 形の引用で census を通った 2 通を含む） | 23 |

**決める側の一般の言明**（時間の順）:

1. Behlendorf 氏 2000-08-20（OpenMotif の議論）: [*"Agreed; though unenforceable clauses generally have no bearing on OSD"*](rounds/2000-08-license-discuss-openmotif-behlendorf-unenforceable-no-bearing-osd-observed.txt#L31-L31) [*"conformance by themselves, unless they specifically contravene the"*](rounds/2000-08-license-discuss-openmotif-behlendorf-unenforceable-no-bearing-osd-observed.txt#L32-L32)。承認に注記を添えてよいとも書いた: [*"additional commentary, for instance stating that this would be an"*](rounds/2000-08-license-discuss-openmotif-behlendorf-unenforceable-no-bearing-osd-observed.txt#L34-L34)。
2. Rosen 氏 2002-01-20（NCSA）: [*"the OSD.  The board renders no opinion about the validity or"*](rounds/2002-01-license-discuss-ncsa-rosen-no-opinion-observed.txt#L40-L40)。§1.464 などで既に引いた。
3. Behlendorf 氏 2002-08-06: [*"licenses that OSI has certified with unenforceable use provisions"*](rounds/2002-08-license-discuss-click-through-behlendorf-ignore-observed.txt#L73-L73)。承認済みの中に、強制できない使用の条を持つものが在ると書いた。
4. Chestek 氏 2022-09-22（LinShare の帰属の通知の議論）: [*"the license, they would just have their fingers crossed behind their"*](rounds/2022-09-license-discuss-linshare-chestek-not-approve-knowing-unenforceable-observed.txt#L34-L34) [*"That's just silly, the OSI does not approve licenses that are facially"*](rounds/2022-09-license-discuss-linshare-chestek-not-approve-knowing-unenforceable-observed.txt#L36-L36) [*"non-compliant."*](rounds/2022-09-license-discuss-linshare-chestek-not-approve-knowing-unenforceable-observed.txt#L37-L37)
5. Berkus 氏 2023-10-25（"Evaluating the Enforceability of a License"）: [*"complies with the OSD only by means of legal text that is unenforceable"*](rounds/2023-10-license-discuss-enforceability-berkus-osd-only-by-unenforceable-text-observed.txt#L34-L34) [*"in a majority of the world, then it doesn't comply with the OSD."*](rounds/2023-10-license-discuss-enforceability-berkus-osd-only-by-unenforceable-text-observed.txt#L35-L35)。§1.534 の物差しである。

ほかの 4 通は、複雑さと強制できることの関係（Rosen 氏 2002-10）、Beerware は強制できないという例（Berkus 氏 2013）、強制できることを基準にする提案が出ているという報告（Villa 氏 2017）、倫理的な条が強制できないことを示す文書を求めた問い（Maffulli 氏 2024）である。

5 つの言明は、OSD への適合の問いでは、互いに食い違ってはいない。強制できない条が OSD に反するなら、強制できないことは救いにならない（1・4）。OSD に適うことが、世界の過半で強制できない文だけに頼るなら、適わない（5）。それ以外の強制できない条は、一般には、それだけでは適合に関係しない（1）。強制できない使用の条を持つ承認済みのライセンスも在る（3）。強制できるかについて OSI が何か述べるかでは、1 と 2 の書き方が違う。2 は、理事会は意見を述べないと書き、1 は、承認に「強制できない」という注記を添えてもよいと書いた。

**強制できない・無効だと言われたか、そう問われた提出と案（18 のライセンスか条の案・19 通。LBNL BSD は、DOE の承認が無ければ無効か取り消しになるのではないか、という問いである）**:

| ライセンス | 言われたこと | 帰結 |
| :-- | :-- | :-- |
| LBNL BSD（2019・遺産承認） | Smith 氏 2019-05-28: [*"With regard to the statement of approvals added to the license text, is that not an indication that without DOE approval, the license is void or revoked? That seems to create OSD 7 issues."*](rounds/2019-05-license-review-lbnl-bsd-smith-doe-approvals-void-revoked-osd-7-observed.txt#L35-L35) | 承認（BSD-3-Clause-LBNL）。SPDX の写しの 1 行目は *(subject to receipt of any required approvals from the U.S. Dept. of Energy)* を残す |
| Open Logistics License（2022） | Smith 氏 2022-04-15: [*"3. IIRC, certain warranty disclaimers are invalid under German law, but I'm"*](rounds/2022-04-license-review-open-logistics-license-observed-1of15.txt#L266-L266) [*"not clear that this license addresses that particular problem."*](rounds/2022-04-license-review-open-logistics-license-observed-1of15.txt#L267-L267) | 承認（OLFL-1.3）。7 条は *This License is granted free of charge and thus constitutes a gift. Accordingly,*（175 行）で保証を除き、ドイツ法に合わせた形を残した |

一覧に無い 16: BXAPL（2002・Rosen 氏）、OVPL（2005・Rosen 氏・書面の契約なしの権利の譲渡）、Tidepool（2013・Behlendorf 氏・患者という第三者への義務）、ARL OSL（2016・Smith 氏・放棄が効かないと思う人がいるかを問うた）、MIT の改変の案（2017・Smith 氏）、YetiForce（2018・Perens 氏・登録の要求）、GPLv3 に帰属を求める一文を足す案（2018・Rosen 氏・「幸せ」を表すことは条件として強制できない）、YATeam（2022・Nelson 氏・英訳に法的な効果が無い）、SADL（2024・Berkus 氏・AI/ML の許諾の条）、原版の表示を求める段落の案（2024・Perens 氏・商標なしでは強制が難しい）、ModelGo（2025・Piana 氏・*do no harm*）、Irrevocable MIT（2025・Smith 氏・濫用の条件は無効ではないが強制できない）、TRPL（2025・Perens 氏と Berkus 氏）、BarrerSoftware（2025・Berkus 氏）、Modified 0BSD（2026・Piana 氏）、Milenium 1.0（2026・Piana 氏 [*"Please note that the disclaimer of liability might be considered null or inapplicable under some jurisdictions (I can name two principles under which it could be invalid under Italian Law)."*](rounds/2026-05-license-review-milenium-piana-disclaimer-null-italian-law-observed.txt#L35-L35)）。

**数**: 19 通のうち 2019 年より前は 7 通、2019〜2022 年は 3 通、2023 年以後は 9 通である。承認された 2 つは、どちらも問われた文を残して承認された。

**ACD への当て**（区切り線より下）:

- **OSD に適うことが、強制できない文だけに頼っていないか**（5 の物差し）: 1.6 草案の §2.1 の献呈（公有に置く行為）は、それを認めない法域では効かない。1.6 草案の §2.2 の許諾は、すべての Covered Rights をあらゆる目的に許す。1.6 草案の §2.7 は、*Each surrender, grant, permission, waiver, consent,* … *whether or not another is effective.*（273〜278 行）と、それぞれを独立に与える。OSD の求める自由は §2.2 の許諾が運ぶ。1.4 では §4.4 の *The licence in Section 4.1 is granted independently of Section 3*（242 行）が同じ働きをする。
- **責任の否認が法域で無効になりうるか**（Piana 氏の Milenium・Smith 氏の Open Logistics の型）: 1.6 草案の §8.1 と §8.2 は *TO THE FULLEST EXTENT THE LAW PERMITS*（489 行・500 行）で始まる。§8.2 の (b) は、法が制限を許さない責任を除く。§1.579 の Chestek 氏の PUWL の指摘（この句は言わなくても真）は、この句の逆側である（`against-2.md` #337）。
- **条件の強制**（§1.534 の SADL の行）: 1.6 草案の §4.1 は条件を課さない。強制できるかの問いが立つ条件は無い。

**読み**: 決める側の言明は、20 年余りで 1 つの形に収まっている。強制できない文は、OSD に反しない限り、また OSD 適合を運ばない限り、承認を左右しない。承認された 2 つが問われた文を残したことは、これと合う。ACD の設計（許諾を献呈から独立させ、否認を法の許す限りに置き、条件を課さない）は、この形の両側に当たる。

**逆側**:

1. 1.6 草案の §2.6 の人格権の放棄と §2.5(c) の人格権を行使しない約束は、それを認めない法域では効かず、改変の自由と人格権の衝突を残しうる。OSD 3 の自由がそこで約束だけに頼っているなら、5 の物差しに触れる。これは束 L の L4（人格権と OSD 3）の論点で、§1.534 がドシエへ送った。承認済みの多くのライセンスも人格権を扱わず、同じ立場にある。
2. 5 の物差しの *a majority of the world* は数え方を決めていない。献呈が効く法域と効かない法域のどちらが多数かを、こちらは測っていない。§2.2 の許諾が運ぶので、ACD はこの問いに頼らない、というのはこちらの読みである。
3. LBNL BSD は遺産承認で、広く使われてきた古いライセンスの審査は新しい提出と基準が違いうる。Open Logistics の 7 条が強制できるかを、決める側が後で論じた通は見つからなかった。
4. 1 と 2 は 2000〜2002 年の言明で、2022〜2023 年の 4 と 5 とは時代が違う。2 の「意見を述べない」と、5 の「強制できることと OSD 評価は切り離せない」は、向きが違うと読むこともできる。
5. 分類の 29 通は、引用の印なしに貼られた提出の文である。census の引用の除去はこれを落とさず、Outlook 形の引用（2 通）も落とさない。そこで、決める側の判断の数は 19 通と 9 通に限った。型で拾った数なので下限である。分類の境界（Æsthetic と Open Logistics v1.1 の 2 通）は手で決めたので、置き方で 1〜2 通動く。
6. 帰結は時間の順だけである。

この節は、強制できない文が承認を止めることも、止めないことも establish しない。分かるのは、決める側の言明が上の形に収まることと、強制できないと言われて承認された 2 つが、問われた文を残したことである。

**反映**: なし（本文: 1.4 の §4.4 と 1.6 草案の §2.7 が既に許諾を献呈から独立させ、§8 は法の許す限りに置き、§4.1 は条件を課さない。ドシエ: Behlendorf 氏 2000 年と Chestek 氏 2022 年の言明を `ACD-1.0.reviewer-positions.md` や objection-map に足すかは、ドシエの判断で、便で送る。逆側 1 は束 L の L4 が持つ）。**2026-12-28（issue 21740）**: 4 つの言明を、想定問答 `ACD-1.0.review-responses-boilerplate.md` Q30 の続きの英語の答えと `ACD-1.0.reviewer-positions.md` の表に足した。逆側 1 の弱い所（人格権と OSD 3）は、答えの中で先に認めた。

## 1.582 決める側が「広すぎる・行き過ぎ」と言ったのは、使う側に課す義務・相互の義務の及ぶ範囲・特許の終了の引き金で、許諾の広さではなかった（35 通）。承認された RPSL と CeCILL 2.1 は問われた文を残し、ModelGo は終了の引き金を狭めた。1.6 草案は使う側に義務を課さず、終了の条を持たない（2026-12-23）

**方法**: §1.534 の型の最後（「広すぎる」20 行）について、§1.581 と同じ読み方で、両 list の全期間の census の決める側の差出人の、引用でない文を見た。次の型と、同じ文の中に条やライセンスを指す語（§1.581 の語に *definition*・*scope*・*termination*・*language*・*paragraph* を足した）を持つ通は 35 通だった。

```
\b(overbroad|over-broad|overly[ -]broad|too broad|too wide|excessively broad|unduly broad|so broad|very broad|extremely broad|incredibly broad|broader than (?:necessary|needed|required|intended|the|it)|overreach\w*|over-reach\w*|sweeping)\b
```

| 分類 | 通 |
| :-- | --: |
| 提出か議論のライセンスの条や定義が広すぎる・行き過ぎだ、という判断 | 20 |
| 広さを述べただけか、広さを許した文 | 7 |
| 一般の言明 | 6 |
| 他人の文・法の読みについての文 | 2 |

境界の 2 通は最後の行に置いた。Smith 氏 2017-04-14（Modified MIT の提案）で型に当たった *overly broad phrase* は提出者の文で、Smith 氏はその下の自分の返事で、広すぎるかどうかには触れず、提出された本文にその句が見当たらないと述べ、足すなら MIT の *without restriction* との違いを説明するよう求めた: [*"You might want to update the draft to include that if that is intended"*](rounds/2017-04-license-review-pd-type-submissions-observed-1of2.txt#L483-L483)（*for any purpose* を意図するなら本文に入れるように）。Chestek 氏 2026-08-30（OpenMDW）の *overreach* は、提出者の法律の読みについての文である。

**判断の 20 通が向いた先**:

| 向いた先 | 通 | 例 |
| :-- | --: | :-- |
| 使う側に課す義務・約束 | 2 | TOPPERS の補償（Fontana 氏 2015-09-02 [*"I wouldn't expect to see something so broad in"*](rounds/2015-09-license-review-toppers-fontana-indemnity-so-broad-observed.txt#L37-L37) [*"an open source license, even though admittedly I can't give you a"*](rounds/2015-09-license-review-toppers-fontana-indemnity-so-broad-observed.txt#L38-L38)）、CeCILL 2.1 の 6.4 の約束（Fogel 氏 2012-04-02・Phipps 氏の返信の引用 [*"This is very broad, and (in English) will apply to trademark rights"*](rounds/2012-04-to-05-license-review-cecill-2-1-observed.txt#L30-L30)） |
| 相互の義務・開示の及ぶ範囲 | 8 | SSPL（Perens 氏 2018 [*"Well, we have sufficient reason to reject the SSPL not counting OSD #9, simply because the overreach is so large that it's not honestly an Open Source license."*](rounds/2018-10-license-review-osd9-written-for-another-time-observed.txt#L103-L103)・Rosen 氏 2 通）、CAL（Perens 氏 2 通・Masson 氏のまとめ 1 通）、TRPL（Perens 氏）、ModelGo の、出力を集めたデータセットに表示を求める条（Piana 氏 2025-05-16。*do no harm* は、行き過ぎた条件の一般の例として挙げた語で、ModelGo の条ではない） |
| 特許の終了の引き金・グラントバック | 9 | ModelGo（Smith 氏 2025-05-14 [*"Derivative Works. There's a long-standing debate about whether that sort"*](rounds/2025-05-license-review-modelgo-smith-patent-termination-overbroad-observed.txt#L55-L55) [*"of termination is overbroad, particularly as it prevents the assertion"*](rounds/2025-05-license-review-modelgo-smith-patent-termination-overbroad-observed.txt#L56-L56)。議論が在るという書き方で、同じ段で *"I don't think that's an OSD violation"* と断り、特許を持つ人の採用の問題とした（[*"think that's an OSD violation, but it is an issue as to whether a"*](rounds/2025-05-license-review-modelgo-smith-patent-termination-overbroad-observed.txt#L63-L63)）・同じ文の通が 3 つの ModelGo に 1 通ずつと 2026-09-07 の 1 通）、OpenMDW（Smith 氏 2 通・Fontana 氏 1 通）、React（Fontana 氏 2016）、RPSL の 3 条（Rosen 氏 2002-08） |
| 定義が他のプログラムを取り込む | 1 | RPSL の *Externally Deploy*（Rosen 氏 2002-11） |

RPSL の 3 条の通（2002-08）は、派生物の定義の広さも挙げた: [*"These may make the definition so broad as to bring under its scope the"*](rounds/2002-08-license-discuss-rpsl-rosen-severability-harsh-observed.txt#L65-L65)。この通は特許の行に数えた。

**許諾の広さについて**: 広さを許した文は、許諾の側に在る。Chestek 氏 2019-06-07（LBNL BSD の承認を理事会に勧める License Review Committee の勧告の注。委員長として署名した。理事会の承認は 2019-06-14）: [*"BSD license. The paragraph grants a default inbound license that, while"*](rounds/2019-06-license-review-lbnl-bsd-chestek-inbound-broader-consistent-freedom-observed.txt#L43-L43) [*"broader than the outbound grant, is consistent with software freedom. We"*](rounds/2019-06-license-review-lbnl-bsd-chestek-inbound-broader-consistent-freedom-observed.txt#L44-L44)。判断の 20 通のうち、使う側に与える許諾の広さを問題にした通は 0 である。

**帰結**:

| ライセンス | 帰結 |
| :-- | :-- |
| RPSL 1.0（2002〜03） | 承認。SPDX の写しは 3 条 *Your Grants*（51 行）と *Externally Deploy* の定義（19 行）を残す |
| CeCILL 2.1（2012） | 承認。SPDX の写しの 6.4 は *The Licensee undertakes not to directly or indirectly infringe the*（342 行）を残す |
| ModelGo（2025〜26） | 提出者が終了の条を替えた。Duan 氏 2026-09-23 [*"License. For patent litigation, it removes Derivative Materials as a"*](rounds/2026-09-license-review-modelgo-duan-termination-revised-derivative-trigger-removed-observed.txt#L144-L144) [*"trigger, applies regardless of who is sued, and ends only the patent"*](rounds/2026-09-license-review-modelgo-duan-termination-revised-derivative-trigger-removed-observed.txt#L145-L145)。同じ日に Smith 氏が [*"patent assertion termination clauses, and may address what may be the"*](rounds/2026-09-license-review-modelgo-smith-revision-may-address-last-concern-observed.txt#L43-L43) [*"last concern that has been expressed on this particular license."*](rounds/2026-09-license-review-modelgo-smith-revision-may-address-last-concern-observed.txt#L44-L44)。2026-10-25 に提出者が決定を尋ね、12-21 までの写しに決定は無い |
| CAL（2019〜20） | 承認（CAL-1.0）。SPDX の写しは利用者のデータの定義（171 行）と 4.2.1 *No Withholding User Data*（178 行）を持つ |
| SSPL（2018〜19） | 提出者が取り下げた（Horowitz 氏 2019-03-08・`ACD-1.0.review-readings-11.md` の記録） |
| TOPPERS（2015） | 承認されていない。2017-03 の `license-review` の状況の報告でも、独立した翻訳を待つとして止まっている（写しの `license-review-2017-March.txt` の TOPPERS の段） |
| OpenMDW（2026） | 12-21 までの写しに決定は無い |

**ACD への当て**（区切り線より下）:

- **使う側に課す義務**: 1.6 草案で *You must*・*You shall*・*You covenant* は 0 回、*indemn* は 0 回である。§4.1 は *This Dedication imposes no condition, obligation, or restriction upon You*（300 行）と書く。ただし例外は 3 つ在る。You が献呈者になるとき、§7.2 が You を縛る範囲、§8 の言うとき。1.4 でも同じ 4 語は 0 回である。
- **終了の引き金**: 1.6 草案の *terminat* は 1 回で、§4.1 の *No permission given here terminates or narrows, under this Dedication, for any reason, including litigation by You against anyone.*（302〜304 行）である。1.4 は §10.4 の *No permission granted by this Dedication terminates under it, for any reason.*（487〜488 行）。ModelGo と OpenMDW で問われた引き金そのものが無い。
- **受け入れの許諾**: 1.4 の §2.6 は、寄与をこの Dedication の下に置き、寄与した人をその寄与の献呈者にする（168 行・申し出があれば別）。受け入れと外へ出す許諾は同じで、Chestek 氏が両立すると書いた LBNL の形（受け入れの方が広い）より狭い。
- **許諾の広さ**: 1.6 草案の §2.2 は *for any purpose whatsoever*（172 行）と *every use, known or unknown*（179 行）を持つ。決める側の文は、この向きの広さを問題にしていない。Smith 氏 2017 は、*for any purpose* を意図するなら本文に入れるよう勧めた。

**読み**: 決める側の「広すぎる」は、使う側に及ぶもの（義務・約束・相互の義務の範囲・特許の主張による終了）に向いていた。許諾の広さには向いていなかった。ACD は使う側に義務を課さず、終了を持たないので、この型の対象を持たない。

**逆側**:

1. 献呈者の側の広さを論じた決める側の通は、この型の中に無い。沈黙は支持ではない。1.6 草案の §2.5(d) の *any other claim, known or unknown*（255 行）は献呈者が手放す範囲で、法域によっては効き目が限られうる。これは台帳の LH-15 が持つ。
2. Chestek 氏の LBNL の注は、続けて [*"would not encourage others to copy this mechanism or to treat its"*](rounds/2019-06-license-review-lbnl-bsd-chestek-inbound-broader-consistent-freedom-observed.txt#L45-L45) [*"approval as precedential."*](rounds/2019-06-license-review-lbnl-bsd-chestek-inbound-broader-consistent-freedom-observed.txt#L46-L46) と書いた。広い受け入れの許諾を前例にしない、という言明で、ACD の §2.6 を支える前例としては使えない。ACD の §2.6 は受け入れと外へ出す許諾が同じ、という事実だけを書いた。
3. Fontana 氏は TOPPERS の補償について、OSD に基づく議論は示せないと自分で書いた（同じ通の 38〜39 行）。「広すぎる」は OSD の条の判断ではなく、オープンソースのライセンスに期待される形の判断である。
4. 特許の終了を持たないことは、献呈者が特許の主張による防御を手放すことでもある。Smith 氏 2025-05-14 は、狭い終了の条が好まれる理由を特許を持つ人の許諾のしやすさに置いた。献呈者になろうとする人にとっての重さは、承認の基準とは別の、採用の問題として残る。
5. Masson 氏のまとめ（2020-04）は、会議で出た他人の発言の要約を決める側の文として数えた。型で拾った数なので下限で、*sweeping* などの語を外せば数は動く。
6. 帰結は時間の順だけで、「広すぎる」と言われたことが帰結を決めたとは言えない。

この節は、ACD の許諾の広さが承認を妨げないことを establish しない。分かるのは、決める側の「広すぎる」が向いた先と、その先の条が 1.4 にも 1.6 草案にも無いことである。

**反映**: なし（本文: 1.4 の §10.4 と 1.6 草案の §4.1 が、義務も終了も持たないことを既に書いている。逆側 1 は LH-15 が持つ。逆側 2 の LBNL の注は、2026-12-28 に `ACD-1.0.against-2.md` #286 と、`ACD-1.0.objection-map-reasoning.md` の O24 の英語の答えへ運んだ）。

## 1.583 承認の前の改訂は、曖昧と言われた箇所そのものを直したか —— UPL・Open Logistics・EUPL を照らした。Open Logistics と EUPL は言われた語を書き換え、UPL は言われた仕組み（*lrgrwrks.txt* が決める特許の射程）を残したまま承認された。その仕組みは、入口が ACD-1.4 §8.4 の最も近い前例として引く条である（2026-12-22）

**問い**: §1.576 は、曖昧と言われた 42 の提出のうち承認された 8 つの 5 つが「承認の前に本文を改訂していた」と数え、逆側に「改訂が、指摘された曖昧さの箇所そのものを直したかは、CAL のほかは照らしていない（OSET は別の箇所の改訂だった）」と書いた。残る 3 つ（UPL・Open Logistics・EUPL）を照らす。

**方法**: 指摘の文は `rounds/` の写しから取った。承認された本文は、UPL は 2015-02-18 の提出者の最後の改訂（写しの中に全文が在る）と opensource.org の頁、Open Logistics 1.3 と EUPL 1.0・1.1 は spdx.org の頁で読んだ（どれも 2026-12-22 に WebFetch で読んだ。WebFetch は頁を要約して返すので、下で短い語だけを引き、写しは `rounds/` に置いていない。SPDX の本文が OSI の承認した版と byte で同じかは確かめていない）。

| 提出 | 曖昧と言われた箇所 | 承認された本文 | 帰結 |
| :-- | :-- | :-- | :-- |
| UPL（2014-04〜2015-02） | Richard Fontana 氏 2014-04-15: [*"means whoever controls what "Java SE" means can control the scope of"*](rounds/2014-04-to-2015-02-license-review-upl-cited-observed-1of3.txt#L511-L511) の特許の許諾について、[*"intention. If not, I think the license is unclear as to the scope of"*](rounds/2014-04-to-2015-02-license-review-upl-cited-observed-1of3.txt#L520-L520) [*"the patent license in ways that could be fairly significant. I"*](rounds/2014-04-to-2015-02-license-review-upl-cited-observed-1of3.txt#L521-L521)。同じ通の終わりに [*"saying, not sure if this is an OSI/OSD issue."*](rounds/2014-04-to-2015-02-license-review-upl-cited-observed-1of3.txt#L532-L532) | 2015-02-18 の最後の改訂も、opensource.org の頁の本文も、特許の射程を *"(ii) the Larger Works"* と、*lrgrwrks.txt* に名を挙げたものに置く（[*"(b) any piece of software and/or hardware listed in the lrgrwrks.txt file if one is included with the Software"*](rounds/2014-04-to-2015-02-license-review-upl-cited-observed-3of3.txt#L346-L346)）。間の改訂の 1 つは、指摘のうち将来に広がる面（[*"this patent license grant throughout the remaining life of Java SE, in"*](rounds/2014-04-to-2015-02-license-review-upl-cited-observed-1of3.txt#L512-L512)）に触れる: 2014-08-25 の改訂は、本文から将来の版への言及を外し、ファイルの側に移した（[*"One, it removes the reference to future versions of the Software and"*](rounds/2014-04-to-2015-02-license-review-upl-cited-observed-2of3.txt#L646-L646)・Henrik Ingo 氏 2014-08-29 の返信が引く提出者の文）。Ingo 氏は、ファイルの文例と合わせて [*"the effect of greatly limiting the scope of the patent grant compared"*](rounds/2014-04-to-2015-02-license-review-upl-cited-observed-2of3.txt#L655-L655) と書いた。提出者の同じ文は、ファイルに書けば将来の版を戻せるとも書く。この改訂が Fontana 氏の指摘を受けたものかは、写しからは分からない。ほかの改訂が変えたのは別の点である: Engel Nyst 氏 2014-09-09 の求め（[*"then please make (b) apply explicitly only to patents. It would also"*](rounds/2014-04-to-2015-02-license-review-upl-cited-observed-3of3.txt#L45-L45)）を受けて2014-09-14 の改訂が著作権の許諾を *"copyright rights in this software, associated documentation and/or data"* に限り（Nyst 氏 2014-09-17 [*"Thank you for addressing the concern on non-submitted software. However,"*](rounds/2014-04-to-2015-02-license-review-upl-cited-observed-3of3.txt#L76-L76)）、2015-02-18 の改訂は特許の許諾を (i) 改変していないソフトウェアと (ii) Larger Works の 2 つに分けた | **言われた仕組みを残したまま承認された。** 射程を第三者が決めうるという点（*Java SE* の例）は、承認された本文でもファイルの中身が決める |
| Open Logistics（2022-04〜） | Pamela Chestek 氏 2022-07-04（[*"(In my personal capacity)"*](rounds/2022-04-license-review-open-logistics-license-observed-2of15.txt#L66-L66)）が不明瞭さを挙げた箇所のうち、3 つを照らす（同じ通は *Subject Matter of the License* の定義を [*"This is confusingly defined. It states that it means "the copyrighted"*](rounds/2022-04-license-review-open-logistics-license-observed-2of15.txt#L78-L78) と書き、*Object Code* の *interim* の語と、7 条の *additional patents of Contributors* の意味も問うた）: *Source Code* の新しい定義（[*"serviceable definition. It is an opportunity to create ambiguity about"*](rounds/2022-04-license-review-open-logistics-license-observed-2of15.txt#L138-L138)）、特許の *"abandon respectively maintain"* の文、責任の制限の *"intent and gross negligence or causing personal injury"*（Eric Schultz 氏の指摘の繰り返し・[*"negligence or causing personal injury" is unclear. Is it two things,"*](rounds/2022-04-license-review-open-logistics-license-observed-2of15.txt#L236-L236)） | 1.3 には *Source Code* の定義が無く、*"Source" form* を変更に好ましい形と定める（Apache-2.0 の型）。*abandon respectively maintain* の語は無い。責任の制限の例外は *intentional and grossly negligent conduct* で、身体の損害の語は無い | **照らした 3 か所はどれも書き換えて承認された**（§1.578 の「問われた 4 か所」とは数え方が違う —— あちらは「何を解くのか」を問うた通の箇所）。同じ通が挙げた *Subject Matter of the License* と *Object* の定義も 1.3 で書き換わったが、意味を問われた 7 条の文は 1.3 に残る（[*"or additional patents of Contributors or third parties, as is inherent in this"*](rounds/2022-04-license-review-open-logistics-license-observed-13of15.txt#L391-L391)）。提出者は 2022-08-30 の v1.1 の知らせで、この文を、新しい部品や特許がいつでも加わりうるという一般の言明だと説明した |
| EUPL（2008-03〜2009） | Bruce Perens 氏 2008-03-17（[*"I am not representing OSI, just myself. I recommend that your"*](rounds/2008-03-license-review-eupl-perens-choice-of-law-not-grounds-observed.txt#L18-L18)）: 11 条の *"and address"* を除けば [*"This would not change the intended effect of the statement and would remove ambiguity."*](rounds/2008-03-license-review-eupl-perens-choice-of-law-not-grounds-observed.txt#L27-L28)。同じ通の 1 つ目は、13 条の版の更新が権利を除くことだけでなく要件を足すことも控えるよう求めた（[*"updates not only refrain from removing rights, but also from adding"*](rounds/2008-03-license-review-eupl-perens-choice-of-law-not-grounds-observed.txt#L23-L23)） | 1.0 の 11 条は Licensor の *identification and address* を求め、1.1 の 11 条は *the Licensor* に関する情報とだけ書く（*address* の語は無い）。13 条は、1.0 の *"required and reasonable"* に、1.1 が *without reducing the scope of the rights* を足した。要件を足さないという語は 1.1 にも無い | **曖昧と言われた語は除かれた。** 13 条は求めの半分（権利を減らさない）だけが入った |

**数**: §1.576 の「承認の前に改訂した 5 つ」を、言われた箇所が直ったかで分けると、直したのは 3 つ（CAL・Open Logistics・EUPL）、別の箇所の改訂が 1 つ（OSET）、言われた仕組みを残したのが 1 つ（UPL）である。言われた語を残して承認されたのは、§1.576 の CeCILL 2.1・OpenLDAP 2.8 と合わせて 3 つになる。

**ACD にとっての意味**:

- (a) **有利な側**: 入口（`REVIEWERS.md` の 3 列の表）が ACD-1.4 §8.4 の最も近い承認済みの文として引く UPL の Larger Works は、決める側の名の人に「特許の許諾の射程が不明瞭」と言われ、射程をファイルで決める仕組みを残して承認された。ただし承認の前に、本文の許諾から Software と Larger Works の将来の版が外れ（ファイルに書けば戻せる）、Henrik Ingo 氏 2014-08-29 はこの変更を、特に提出者が示したファイルの例の文と併せて、[*"the effect of greatly limiting the scope of the patent grant compared"*](rounds/2014-04-to-2015-02-license-review-upl-cited-observed-2of3.txt#L655-L655) と書いた。§8.4 は本文で将来のモデルに及ぶので、この点では前例より広い。作品を超える特許の許諾は、射程を問われても承認を止めなかった前例を持つ。言った本人が、OSI / OSD の問題かは分からないと同じ通で書いている。ACD-1.4 §8.4 は射程をファイルに預けず、本文が因果で決める（*results, in whole or in part*）ので、Fontana 氏の *Java SE* の例（ファイルの中身を他人が決める）は当たらない。
- (b) **不利な側**: 同じ問いは §8.4 にも来る。Fontana 氏が言ったもう 1 つの面 —— 許諾者に予測できない射程（[*"ways that are unpredictable to the licensor. There are things in Java"*](rounds/2014-04-to-2015-02-license-review-upl-cited-observed-1of3.txt#L513-L513)）—— は、§8.4 では、Work から学んだ将来のどのモデルにも、現在と将来の請求項が及ぶ形で残る。ファイルで名を挙げる UPL より、類で決める §8.4 の方が広いと読まれうる。直した 3 つ（CAL・Open Logistics・EUPL）はどれも審査中に版を改めて応えた。凍結した 1.4 はそれができない（Check 453）。
- (c) **次版の向き**: 改訂は 2 段である。確定してこのリポジトリに適用している ACD-1.5 の §2.3(b) が、特徴を Work が教える・具える・抽出された・学ばれたものに限り（CLAUSE-MAP-1.4-1.5 の 8.4 の行・議題 22 と 24）、1.6 草案 2.3(b) が、処理しただけ・出発点にしただけでは学ばれたことにならないという外す側の文を足した（CLAUSE-MAP-1.5-1.6 の 2.3(b) の行・T193・T369。この文は 1.5 に無い）。向くのは予測できなさのうち因果の面だけで、量の閾値の無さ（*"however much or little of the Work was used"*）と、適用の後に支配する請求項に及ぶこと（*"controls when this Dedication is applied or at any later time"*）は 1.6 草案にも残る。出す版の 1.4 にはどちらの段も無い。1.6 の門の固定（12-18〜）は動かさないので、この節は草案を変えない。〔2026-12-22 訂正（本文の役の照らし・PR 11770 のコメント）: 初めの文は改訂をすべて 1.6 草案に帰し、「予測できなさの面に向く改訂は既に草案に在る」と書いていた。〕

**逆側**: (1) UPL の承認は 2015 年の理事会の判断で、2026 年の委員会は起草と曖昧さを却下の理由に書く（§1.576 の項 5・O103）。2015 年の前例は 2026 年の基準を示さない。(2) Fontana 氏の 2014 年の役は名で数えた（§1.576 と同じ `is_decider`）。(3) Open Logistics と EUPL の帰結は、spdx.org の頁を WebFetch が要約したものから読んだ。語の在る無しは要約の答えで、byte で照らしていない。(4) 改訂が指摘を**受けて**直したかは時間の順からの読みで、提出者が理由を書いた記録には当てていない（EUPL は提出者が「議論に基づく」と書いた —— §1.576 の項 2 の 2009-01-26 の通）。(5) 3 つの照らしでは、OSET の Rosen 氏の *vague* の語がどうなったかは照らしていない。

**この節が establish しないこと**: 曖昧さの指摘に版の改訂で応えれば承認されること。§8.4 が UPL と同じ扱いを受けること。SPDX の本文と承認された本文の一致。

**反映**: 入口（オーナーが提出メールを書く材料の `SUBMISSION-MATERIALS-OBJECTIONS.md` §2）に「作品を超える特許の許諾は射程が不明瞭」（Fontana 氏 2014-04-15・UPL）の行を足す —— 答え（UPL が仕組みを残したまま承認されたこと・§8.4 は射程をファイルに預けないこと）と、逆側（予測できなさの面は §8.4 に残り UPL より広いと読まれうること・2015 年の前例・凍結した 1.4 は審査中に版を改められないこと）と、1.5 §2.3(b) と 1.6 草案 2.3(b) の 2 段の向き（因果の面だけ）を同じ行に置く（この PR）。register・errata・草案は無し（1.4 の本文に新しい欠陥を見つけたのではなく、前例の帰結を照らした）。

## 1.584 `license-review` 2026-12-21〜22 の新しい 9 通（EF-Nitrogen 1.0・MITNCR 1.0）—— 事務局の Vidal 氏が、同じ提出者の一連のライセンスを「リストを溢れさせないため」moderation で留め、AI が作ったかもしれない・法律家の関与が言うとおりか分からないと書いた。Chestek 氏は提出者が指摘に答えるまで議論を後回しにし「human in the loop が無いかもしれない」、Phipps 氏は全部を取り下げて discuss で概要を出すよう勧めた（2026-12-23）

**方法**: 統合の 2026-12-23 00:50 UTC の日次の取得で、`license-review` の 12 月の写し（`~/osi-archive-cache`）は 42 通になった（区切りの `From … at …` 行と `Message-ID:` で数えた。`^From: ` は 43 だが、1 つは AIDL-1.0 の提出の本文の中の行）。§1.565 の 33 通から 9 通増えた。EF-Nitrogen が 6 通、MITNCR が 3 通である。`add_round.py` で 3 本に分けて無改変で置いた（[Smith 氏・Sado 氏・Vidal 氏](rounds/2026-12-license-review-ef-nitrogen-1-0-smith-sado-vidal-moderation-observed.txt)・[Smith 氏・Phipps 氏・Chestek 氏](rounds/2026-12-license-review-ef-nitrogen-1-0-smith-phipps-chestek-defer-human-in-loop-observed.txt)・[Duan 氏・Piana 氏・提出者の取り下げ](rounds/2026-12-license-review-mitncr-1-0-duan-piana-formal-withdrawal-observed.txt)）。9 通の本文に ACD・*AI Commons*・*Yokoi* は 0 回。役は census の名簿の注に従う —— Vidal 氏は事務局・moderator で委員・理事ではない。Phipps 氏・Chestek 氏・Smith 氏・Piana 氏は名簿で決める側に数える。Sado 氏と Duan 氏は数えない。

| 通 | 逐語 | ACD への当たり方 |
| :-- | :-- | :-- |
| Vidal 氏（2026-12-22・事務局） | [*"These other licenses were held in moderation to avoid flooding the list."*](rounds/2026-12-license-review-ef-nitrogen-1-0-smith-sado-vidal-moderation-observed.txt#L296-L297) | **B14 の隣。** §1.565 で Chestek 氏が尋ねた「アーカイブに無い 2 本」の理由が、ここで事務局の言葉になった —— 一連の提出を、リストを溢れさせないために留めた。我々の投稿の「少なくとも 3 通は拒否された」（`ACD-OSI-BOTTLENECKS-POSTING.md`）とは別の扱い（拒否でなく保留）で、留める判断を事務局がすることの記録 |
| 同 | [*"their GitHub account contains well over 20 licenses, which possibly were AI generated. Finally, I'm not sure if a lawyer has actually assisted in drafting these licenses, as stated by the submitter."*](rounds/2026-12-license-review-ef-nitrogen-1-0-smith-sado-vidal-moderation-observed.txt#L300-L302) | **オーナーが返信を待つ人の、同じ週の公開の文。** 挙げた事実は 4 つ —— 一連の提出、指摘への無応答（同じ通の 297〜299 行）、AI が作ったかもしれないこと、法律家の関与の主張への疑い。ACD は AI の起草を自分で開示し（`REVIEWERS.md` の "AI drafting and the lists"）、法律家が読んでいないことを 3 つの弱点の 1 つ目に置く（同 69 行）。法律家の関与を主張していないので、4 つ目の疑いは当たらない側 |
| Sado 氏（2026-12-22・決める側に数えない） | [*"rather than responding to those comments, the submitter has incorporated some of our feedback into another license"*](rounds/2026-12-license-review-ef-nitrogen-1-0-smith-sado-vidal-moderation-observed.txt#L150-L151) | 指摘にスレッドで答えず、別のライセンスに取り込んで出したことへの困惑。ACD の 1.0 への discuss の投稿には返信が無く、答えるべき指摘はまだ無い。ただし指摘が来たときに、スレッドで答えずに次版へ黙って取り込む形は、この文の型に当たる |
| Smith 氏（2026-12-22・委員長） | [*"how they differ substantively from other weak copyleft licenses already approved (or why they fill a gap left by those licenses)"*](rounds/2026-12-license-review-ef-nitrogen-1-0-smith-phipps-chestek-defer-human-in-loop-observed.txt#L27-L29)、[*"(even though they apparently currently aren't being used for any projects)"*](rounds/2026-12-license-review-ef-nitrogen-1-0-smith-phipps-chestek-defer-human-in-loop-observed.txt#L32-L33) | 既存の承認済みとの違い・埋める隙（B1）と、使われていないこと（B2）。新しい論点ではなく、register が持つ型の新しい例 |
| Phipps 氏（2026-12-22・*"in a personal capacity"* と自分で書く） | [*"I suggest the submitter withdraw all submissions and send an overview of their project to license-discuss and not attempt review until the discussion has reached a point where that is appropriate."*](rounds/2026-12-license-review-ef-nitrogen-1-0-smith-phipps-chestek-defer-human-in-loop-observed.txt#L246-L248) | **順の物差し。** discuss で概要を出し、議論が熟してから review。ACD は 2026-08-26 に discuss へ 1.0 を出し、review にはまだ出していない（`FROZEN.md`）—— 順は合う。ただし逆側 1 を見よ |
| Chestek 氏（2026-12-22・委員） | [*"I suggest we defer discussion of any licenses until after the submitter has responded to the comments on PMP-SBsSL. It seems there may not be a human in the loop."*](rounds/2026-12-license-review-ef-nitrogen-1-0-smith-phipps-chestek-defer-human-in-loop-observed.txt#L475-L477) | **B14・重い。** 決める側の人が、提出者が PMP-SBsSL への指摘に答えるまで議論を後回しにするよう提案し、「人がいないかもしれない」と書いた。§1.540 の同じ人の文（開示の後でも AI が書いた往復は不満）に続く。ゲート 0（オーナーが自分の言葉で書いて送る）は、応答が人から来ることまで含めて初めてこの物差しに当たる |
| Piana 氏（2026-12-22） | [*"A no-brainer rejection to me."*](rounds/2026-12-license-review-mitncr-1-0-duan-piana-formal-withdrawal-observed.txt#L257-L257) | §1.565 の Chestek 氏の OSD 5 の 1 行に、もう 1 人が続いた。ACD は名指しの除外を持たない（§1.565 の表の 1.4 の 4.3 と 1.6 草案の 4.2） |
| MITNCR の提出者（2026-12-22・正式な取り下げ） | [*"I should have conducted more thorough research and sought preliminary feedback before initiating a formal review."*](rounds/2026-12-license-review-mitncr-1-0-duan-piana-formal-withdrawal-observed.txt#L371-L373) | 提出者の側の反省で、Phipps 氏の順と同じ向き |

ほかの 2 通は論点を足さない —— Smith 氏 2026-12-21（[*"they aren't in the archives."*](rounds/2026-12-license-review-ef-nitrogen-1-0-smith-sado-vidal-moderation-observed.txt#L20-L20)・§1.565 の Chestek 氏の問いへの答え）と、Duan 氏 2026-12-22（決める側に数えない。OSD 5 の下で名指しの除外は通らないことを繰り返し、copyleft に似た形を勧めた）。

**読み。**
- (オーナーの引き金) オーナーが本申請の条件に置いた Vidal 氏の返信は、この通ではない（オーナーへの返信ではなく、EF-Nitrogen のスレッドの通）。ただし、返信を待つ相手が同じ週に公開で、AI が作ったかもしれない一連の提出を moderation で留めた。その人が ACD の提出を読むときに使いうる物差しの記録である。
- (決める側の物差し) Vidal 氏・Chestek 氏・Phipps 氏・Sado 氏の文は、3 点に集まる（Smith 氏の 2 点は B1・B2 の型で、表に書いた）—— 提出者が指摘に答えること（Vidal 氏・Sado 氏・Chestek 氏）、人がいること（Chestek 氏）、discuss で熟してから review（Phipps 氏）。どれも条文の中身ではなく、提出者の振る舞いへの物差しである。
- (ACD に有利な側) 開示している（AI の起草）、法律家の関与を主張していない（3 つの弱点の 1 つ目）、discuss に先に出した、送る文はオーナーが自分で書く（ゲート 0）。Vidal 氏の挙げた 4 つのうち、ACD に当たりうるのは「AI が作った」で、それは開示している（一連に見えうることは逆側 2、応答は逆側 3 が持つ）。

**逆側（同じ重さで）。**
1. **Phipps 氏の順は、沈黙を「熟した」と読ませない。** ACD の discuss の投稿には返信が無い（`REVIEWERS.md` の Status）。「議論が適切な所まで達するまで review を試みない」を字のとおり読めば、返信 0 の discuss は達していない。`REVISION-PROTOCOL.md` §3.6 の分岐 B（議論が得られなくても、自分で改善した次版を review へ出すことを考慮する）は、この勧めと向きが逆に読める。ただし分岐 B は、移る前に真であることの 6b に、Chestek 氏 2026-01-23 の「review の前に discuss で少なくとも 30 日」を置いている（§1.206）。6b が求めるのは出す版（または直前に出た版との差）で、1.0 が 80 日以上置かれたことでは満たさない。Phipps 氏の物差しは日数ではなく議論の中身で、30 日が過ぎても満たされない読みが立つ。どちらが決める側の運用かは、この通からは決まらない。Phipps 氏は個人の立場と書き、一連の提出をした提出者への勧めだが、物差しとして読めば ACD にも当たる。
2. **ACD も「一連」に見えうる。** 凍結した本文は 1.0〜1.5 の 6 つで、1.6 草案が在り、オーナーは 1.7 か 1.8 を出す想定である。Vidal 氏が数えたのは別々の 20 を超えるライセンスで、ACD は 1 つのライセンスの版だが、版の多さは `against-2.md` #320（3 か月足らずで 5 つの本文）が既に不利な事実として持つ。
3. **応答の速さが試される。** Chestek 氏の物差しは「指摘に答えるまで議論を止める」である。review で指摘が来たとき、オーナーが自分の英語で、スレッドで答えるまでの間は、この物差しの下に置かれる。AI が下書きした返事を送れば、§1.540 の不満にも当たる。 〔2026-12-23 補い（採掘）: 運用の側にも同じ線がある —— 理事会の 2026-05-22 の議決は、提出者が情報の求めに応じないとき、または建設的な指摘にどう応えたかを説明しないとき、委員会が理事会の議決なしに却下できるとした（`ACD-1.0.board-decisions.md` の 4 節）。Chestek 氏の「答えるまで後回し」は、その前の段の運用である。有利な側も同じ節に在る: ACD は指摘への応え方を、errata と redline と変更の一覧で公開して持つ。応答の場と的は §1.586。〕
4. 9 通はどれも理事会や委員会の決定ではない。Vidal 氏は事務局で、留めたのは moderation の運用である。
   〔2026-12-23 補い（採掘）: Vidal 氏の通の全体 —— census の全 508 か月で From が Vidal 氏の通は 14 通（2025-07-16〜2026-12-22・両リスト）。AI か moderation に触れたのは、2026-09-09 の告知（両リストに同じ文で 2 通・`ACD-OSI-BOTTLENECKS-POSTING.md`）とこの 12-22 の 1 通の 3 通で、ほかの 11 通は個々のライセンスや手続きの通である。この週の通は、AI について Vidal 氏がリストで書いた 2 つ目の機会で、ACD の提出を読む物差しを Vidal 氏が書いた文はこの 2 つに限られる。〕

**この節が establish しないこと。** EF の一連の提出が AI で作られたこと（Vidal 氏は *possibly* と書いた）。moderation で留めた通が後でリストへ出るか。EF-Nitrogen と PMP-SBsSL の審査の帰結。Vidal 氏がオーナーに返信するか、その中身。

**反映**: B14（事務局が一連の提出を moderation で留めた・委員の「human in the loop が無いかもしれない」と議論の後回し —— ドシエへ。統合の日次の便でドシエに頼みが出ている）/ against（不利な事実の候補: 一連の提出がリストを溢れさせないために moderation で留められたと事務局の Vidal 氏が書き、同じ提出者の GitHub に在る 20 を超えるライセンスは AI が作ったかもしれないとも書いた。委員の Chestek 氏は、提出者が指摘に答えるまで議論を後回しにするよう提案し、人がいないかもしれないと書いた。逆側 1 の Phipps 氏の順と分岐 B の向きの違いも —— ドシエへ）/ 入口（指摘にはスレッドでオーナーが自分の言葉で答える、の想定問答 —— ドシエへ）。本文へは なし（条文に当たる新しい論点は無い）。〔2026-12-23 補い（採掘）: B14 は `ACD-OSI-BOTTLENECKS-POSTING.md` の 2026-12-23 の節に、against は `ACD-1.0.against-2.md` #356 と反論の地図の O104 に入った。入口の「スレッドでオーナーが自分の言葉で答える」は、`REVIEWERS.md` の Who answers your questions の段が既に持つので、ドシエは足していない。〕

## 1.585 決める側が「license-review の前に license-discuss へ」と言った 15 通の物差し —— 日数を挙げたのは 1 通（Chestek 氏 2026-01-23 の 30 日）で、6 通は議論の中身（熟した・合意・より多様な議論・作り直し）を挙げた。discuss で反応が無いまま review へ移って承認された先例は MPL 2.0 で、委員会は MIT-0 の承認の理由に「どちらのリストでも実質的な異議は出なかった」と書いた。いまの委員長は discuss を「使う人もいる」任意の場と書いた（2026-12-23）

**問い**: §1.584 の逆側 1 は、Phipps 氏 2026-12-22 の「議論が適切な所まで達するまで review を試みない」を字のとおり読むと、返信 0 の discuss は達していない、と書いた。この物差しは決める側の運用か、1 人の勧めか。`REVISION-PROTOCOL.md` §3.6 の 6b が置く「少なくとも 30 日」（§1.206）とどちらが多いか。

**方法**: census（`census_decision_statements.py`・全 508 か月・決める側の名簿）の、引用でない本人の文を文ごとに割り、*license-discuss*（綴りの揺れを含む）と、順・時・成熟の語（*first・before・prior to・until・days・weeks・withdraw・instead・ready・mature・consensus・feedback* など）の両方を含む文を拾った。62 通が当たった。62 通を手で分け、「licence や主題を review でなく discuss へ・review の前に discuss へ」と勧めた通を 15 通と数えた。残り 47 通は、discuss の運用や歴史の話、挨拶、2008 年より前の discuss が審査の場だった頃の通などである。型で拾った下限で、*discussion list* と書いて名を書かない通の一部は落ちうる。実際に、いまの委員長 Smith 氏の 2026-01-05 の手続きの文（§1.512）は、型の語に *initial* が無いので落ちた。下の「手続きの文と運用」に置いた。別に、送り手を問わず *license-discuss* と沈黙の語（*no response・no discussion・no one* など）を同じ文に持つ通を拾い（26 通）、discuss で反応が無かった後に review へ出た先例を探した。新しく置いた受領文は 3 本で（MPL 2 の Villa 氏 2 通・Fogel 氏 1 通）、ほかは既存の受領文の行を引く。

**15 通を物差しで分けた**:

| 物差し | 通 | 誰・いつ・何に |
| :-- | --: | :-- |
| 日数 | 1 | Chestek 氏 2026-01-23（Project Tick）[*"I suggest allowing at least 30 days for feedback on license-discuss before submitting to license-review."*](rounds/2026-01-license-review-project-tick-v2-chestek-30-days-hard-no-observed.txt#L22-L23) |
| 議論の中身（熟す・合意・作り直し・多様な議論） | 6 | 理事会の手続きの案 2019-05-24（Chestek 氏が出した・moderator が十分に作られていないと見た提出は discuss へ移す）、Chestek 氏 2019-05-27（MCopdl・考えが受け入れられるかの反応を discuss で得る）、委員会 2019-06-27（CAL・[*"the license review committee recommends eliciting additional, more diverse discussion on these points on the license-discuss list prior to its resubmission."*](rounds/2019-04-license-review-cal-approval-observed-18of61.txt#L674-L677)）、Simmons 氏 2020-12-28（OIL・[*"Given the discussion here suggests we're a long way from consensus, you may find the License Discuss list to be a more appropriate forum."*](rounds/2020-12-license-review-oin-v2-simmons-license-discuss-more-appropriate-observed.txt#L36-L37)）、Chestek 氏 2022-07-06（Open Logistics・[*"to iterate on the license before formally submitting it."*](rounds/2022-04-license-review-open-logistics-license-observed-3of15.txt#L48-L49)）、Phipps 氏 2026-12-22（EF-Nitrogen・§1.584） |
| 主題の場（新しい・広い・OSD そのもの） | 4 | Kuhn 氏 2018-10-17（SSPL・copyleft の広げ方の議論を discuss へ）、Rosen 氏 2019-02-17（サーバの事業モデルの広い要件）、Smith 氏 2019-12-11（COSL・OSD 5 と 6 に異論があるならその議論）、Chestek 氏 2026-03-15（AI-MIT・考えの新しさ） |
| 順だけ（物差しを言わない） | 3 | Perens 氏 2018-10-24（SSPL）、Chestek 氏 2026-01-21（Project Tick）、Berkus 氏 2026-02-12 |
| 法律家が先 | 1 | Brasseur 氏 2020-10-20（discuss へ移す前に、起草に慣れた法律家に見てもらう） |

時期: 2018 年 2 通、2019 年 5 通、2020 年 2 通、2022 年 1 通、2026 年 5 通。`license-review` が始まった 2007-12 から 2017 年までは、この型では 0 通である。

**手続きの文と運用**:
- いまの委員長の Smith 氏は、discuss を任意の場として書いた（この日に委員長だったかは記録で確かめられない。役の署名は無く、理事会の議事録では 2026-01-16 の委員会の報告は Berkus 氏、Smith 氏の報告は 2026-02-20 から） —— [*"Some people use license-discuss as a place to get an initial sense of whether a license might get approved, so if you're doing that here, then it's OK."*](rounds/2026-01-03-license-discuss-curl-license-observed.txt#L131-L133)（2026-01-05・curl のライセンスの投稿への返事）。2026-03-13 には、discuss は議論の場で、そこへ出しても承認の手続きには乗らないと書いた（§1.512 の表・AI-MIT への返事）。
- 2019-05-24 の理事会の案は、discuss での合意が review での合意を約束しないと書いた —— [*"Note that agreement on license-discuss does not guarantee agreement on license-review, as the audiences differ."*](rounds/2019-05-license-lists-review-process-cited-observed-1of2.txt#L54-L56)。
- 〔2026-12-23 補い（採掘）: 逆向きの例 —— discuss で議論が在っても review が動かなかった提出がある。Forget Me Not（2012・MIT に帰属の 1 条を足し、GPLv3 の 7 条 (b) の追加条項として使えるようにした寛容型）を Clark C. Evans 氏が 2012-01-21 に `license-review` へ出し、追伸に [*"The only prior public discussion of this license that I'm aware of was on license-discuss just the last week or so."*](rounds/2012-01-license-review-forget-me-not-submission-prior-discuss-no-review-reply-observed.txt#L53-L54) と書いた。同じ人が同じ月に license-discuss に立てた "a GPLv3 compatible attribution for MIT/BSD?"（2012-01〜02）は 20 通・6 人（Evans 氏 11・Moen 氏 4・Cowan 氏 2・Fontana 氏・Fogel 氏・Buchner 氏が各 1・アーカイブの件名で数えた・写しは置いていない）で、Forget Me Not の名は出てこない —— この議論を提出の言う discuss の議論と読むのは我々の同定である。review の側は提出の 1 通だけで返信は 0 通、2015 年の Fontana 氏の未決の 11 件に入る（`ACD-1.0.review-precedents.md` §1.131・§1.132）。discuss で議論が在ったことは review の反応を約束しなかった —— 上の理事会の案の *"the audiences differ"* の側の例である。逆側: 2012 年は委員会の形（2019 年〜）の前で、Fontana 氏は 2015 年にこの 11 件を、決定はされなかったが明確な決定がされるべきだったと挙げた（§1.131）—— review が動かなかった理由は提出の側だけに在るとは読めない。ACD の discuss は返信 0 なので、議論が在って review が動かなかったこの例とは向きが逆である。〕
- 審査中の提出者が、直した版（revision-2）を discuss に出して議論を求めた後、提出を取り下げと扱われた例がある。その 2 日前に、同じ Chestek 氏が、取り下げて discuss でスレッドを立てるよう勧めていた（2019-05-27・[*"I suggest that you withdraw the license for now because of the further work that is needed."*](rounds/2019-05-license-review-master-console-withdrawn-observed-1of2.txt#L473-L474)）。扱いの文は次のとおり（Chestek 氏 2019-05-29・MCopdl・[*"Since you started a discussion about this license on license-discuss, we are going to assume that you have withdrawn the submission from the OSI's consideration for now."*](rounds/2019-05-license-review-master-console-withdrawn-observed-2of2.txt#L431-L434)）。
- 委員長は、`license-review` の ModelGo の再提出のスレッドで、discuss でコメントする人に宛てて、理事会への勧告の前に最後の意見を出す期日を切った（Smith 氏 2026-08-27・ModelGo・[*"For the commenters on license-discuss: Please give any final thoughts on these licenses before September 17 2026 so a recommendation can be provided to the Board at our September meeting."*](rounds/2026-08-28-license-review-mccoy-review-cycle-observed.txt#L70-L72)）。通が挙げるアーカイブのリンクはどれも `license-review` のもので、discuss に ModelGo の議論が在ったかはこの通からは分からない。discuss の議論が「熟した」かを述べた文でもない。

**discuss で反応が無いまま review へ移った先例 —— MPL 2.0**:
- Villa 氏（Mozilla の側）は 2010-10-21、Alpha 3 の早期の非公式な審査を `license-review` に求め、前の版について [*"submission of Alpha 2 to license-discuss created no discussion there"*](rounds/2010-10-license-review-mpl2-alpha3-villa-discuss-no-discussion-early-review-observed.txt#L86-L87) と書いた。
- 2010-11-18 にも [*"have notified license-discuss and the board of all previous drafts since then, but no one from OSI or OSI's community has said"*](rounds/2010-11-license-review-mpl2-alpha3-villa-no-one-said-osd-compliant-observed.txt#L56-L58) と書き、OSD の適否の反応を求めた。直前の文は、ごく早い時期に OSI の理事会と 1 度話したことを例外に挙げ（[*"aside from a single conversation very early on with the OSI board"*](rounds/2010-11-license-review-mpl2-alpha3-villa-no-one-said-osd-compliant-observed.txt#L55-L55)）、それを草案に反映しようとしたと書く。2010-10-21 の通も、OSI のリストの外の公開の議論は Mozilla の governance-mpl-update のリストに在ると書いた。
- 早期の審査のスレッドでは、Berkus 氏が変更の要約を求め、Villa 氏が redline を添えた（`review-readings-6.md` の §1.472 の表）。MPL 2.0 は 2012-01 に承認された —— [*"And the OSI has approved MPL 2.0 as an open source license:"*](rounds/2012-01-license-review-mpl2-fogel-osi-approved-mpl-2-0-observed.txt#L28-L28)（Fogel 氏 2012-01-03）。

**実質的な異議が出なかったことを理由書に書いた委員会の文 —— MIT-0（両方の list で議論された後の文で、無反応の例ではない）**: 委員会の勧め（Chestek 氏 2020-08-04・委員長）は、[*"The license was discussed on both the License-Discuss list and the License-Review list and no one raised a substantive objection to its approval."*](rounds/2020-08-04-license-review-mit0-committee-rationale-observed.txt#L48-L50) と書いた（この文は `objection-map-reasoning.md` が 0BSD と並べて既に引いている）。

**読み。**
- (Phipps 氏の物差しの位置) 「議論の中身」は 15 通のうち 6 通で、最も多い。日数は 1 通である。§1.584 の逆側 1 の読み（返信 0 は熟していない）は、Phipps 氏 1 人の勧めではなく、2019 年からの委員・委員会の文と同じ線に在る。ただし、いまの委員長の手続きの文は discuss を「使う人もいる」任意の場と書き、review の前に要る段とはしていない。中身の物差しの 6 通に、いまの委員長の文は無い。
- (ACD に当てると) 6b の「少なくとも 30 日」は 15 通の物差しの少数側で、日数を満たしても中身の物差しは残る。ACD の 1.0 は discuss に置かれて返信が無く、出す版 1.4 は list に一度も出ていない（`against-2.md` #331）。
- (有利な側) 中身の物差しを挙げた 6 通のうち、個別の提出への 5 通は、どれも提出に問題が指摘された後の勧めである —— CAL は委員会が論点の議論が多様な視点から足りていないと書いた勧めの中で、OIL は合意から遠い議論の後、Open Logistics と MCopdl は審査で指摘が出た後（MCopdl は Fontana 氏らの通の後）、Phipps 氏は指摘に答えない提出者へ。残る 1 通は 2019 年の理事会の手続きの案で、個別の提出への文ではない。指摘の無い提出に「discuss で熟すまで待て」と言った通は、この 15 通に無い。MPL 2.0 は discuss で反応が無いまま review へ移り、review のスレッドで議論が生まれて承認された。MIT-0 は、異議が出なかったことを承認の理由の側に書かれた。いまの委員長は discuss を任意の場とした（上）。

**逆側（同じ重さで）。**
1. MPL は承認済みの MPL 1.1 の改訂で、Mozilla が出し、法律の部門と外部の弁護士に相談したと提出に書いた（同じ受領文）。ACD は新しいライセンスで、法律家は読んでおらず、使う人は 1 件である。MPL の先例は、反応の無い discuss の後に review へ移ることが咎められなかった例であって、新しいライセンスに同じ扱いがあることを示さない。
2. MIT-0 は MIT の 1 文を消しただけの文で、0BSD という同じ変更の承認済みの先例を持っていた。「異議が出なかった」が理由の側に立ったのは、この近さと組である。
3. 2026 年の 5 通は Chestek 氏 3 通・Berkus 氏・Phipps 氏の文で、discuss を先に、の勧めは 2026 年に増えている（5 通は 2019 年と並ぶ最多）。審査の場の運用が、いま discuss を前に置く向きに動いている読みが立つ。
4. 中身の物差しの 6 通が「指摘の後」だったことは、指摘の無い提出に同じ物差しが当たらないことを意味しない。ACD が review へ出て指摘を受ければ、その時点でこの 6 通の型に入る。
5. Smith 氏（いまの委員長。議事録では、この日の委員長はまだ Berkus 氏と読める）の 2026-01-05 の文は、感触を得る使い方を許すだけで、感触の結果（ACD の投稿に返信が無いこと）が何を意味するかは述べていない（§1.512 の逆側 1）。同じ月に Chestek 氏は Project Tick へ discuss を先にと勧めた。2 人の文は並んで在り、どちらが審査の運用になるかは記録からは決まらない。
6. 数は型で拾った下限で、時期の数は通の数であって運用の強さではない。いまの委員長の文を型が落としたように、ほかにも落ちた文がありうる。

**この節が establish しないこと。** 決める側が、返信の無い discuss の後の review の提出をどう扱うか（直接の文は MPL の 1 例で、新しいライセンスの例は無い）。2008〜2017 年に discuss を先にの勧めが本当に無かったか（型の外の言い方を数えていない）。

**反映**: B14 と入口（discuss を先にの勧めは 2026 年に増えている・中身の物差しが多数で日数は 1 通・いまの委員長は discuss を任意の場と書いた（§1.512）—— ドシエへ）/ against（逆側 3 と、6b の 30 日が少数側の物差しであること。§1.584 の反映でドシエが against-2 に足す行と組で〔2026-12-23 補い（採掘）: その行は `ACD-1.0.against-2.md` #356。B14 は `ACD-OSI-BOTTLENECKS-POSTING.md` の 2026-12-23 の節に、6b の 30 日の根拠には 15 通のうち日数が 1 通であることが `REVISION-PROTOCOL.md` の 6b の行に入った（ドシエ）。〕 —— ドシエへ）。本文へは なし。

## 1.586 提出者の応答 —— process ページは「提出者は `license-review` に加入し、問いに注意深く応答する。応答しなければ却下の危険が高い」と書き、決める側は応答の場（リスト全体へ・購読して読む）と的（主な異論そのものへ）を求めた。私信だけで返した匿名の提出（Blue Oak・2022）は、欠けた情報の返信が無ければ取り下げとみなすと委員長に予告され、同じライセンスは起草者の 1 人が出し直して 2024 年に承認された

**問い**: 本申請の後の往復で、決める側は提出者の応答に何を求めてきたか。非応答の扱い（理事会の 2026-05-22 の議決・`ACD-1.0.board-decisions.md` の 4 節）は既に在る。在らなかったのは、応答が「どこへ」「何に」向かうべきかの文と、その帰結である。

**方法**: census（`census_decision_statements.py`・全 508 か月・決める側の名簿）の、引用でない本人の文を文ごとに割り、2 つの型で拾った —— (1) 応答の評価（*responsive・addressed the concerns・good faith・willing to make changes* など）、(2) 応答の欠け（*respond only directly to me・not on all the points・non responsive・have not responded* など）。(1) が 39 通、(2) が 27 通に当たった。手で読み、**提出者の応答の場か的を述べた通**だけを残した。非応答だけを述べる通（Fontana 氏 2017-07、Chestek 氏 2021 YOS・2024 Zeppelin・2025 Accountable Resolver、Berkus 氏 2025-12 Orivex・2026-01 QmDeve ほか）は理事会の議決の節が受け持つので、ここでは数えない。提出者でない参加者への文（Perens 氏 2018-03-02 の NOSA 2.0 への *larger concerns* は擁護した参加者へ、Chestek 氏 2019-12-10 の CAL への問いは異論を述べた参加者へ）と、提出の側が OSI の応答に感謝した文（Villa 氏 2012-01-03・MPL 2.0）も外した。

**規範 —— process ページ**（2026-09-14 の写し）: [*"The person submitting the license must join the license-review mailing list"*](rounds/2026-09-14-osi-normative-pages-snapshot.txt#L28-L28)、続けて [*"The license submitter should be attentive and responsive to those questions. If they are not, we will assume that they are not interested in participating in the process and the license will be at high risk of rejection."*](rounds/2026-09-14-osi-normative-pages-snapshot.txt#L28-L28)。〔この頁は週次の取得の対象だが、2026-12-05 の後に取られていない（機械層が 2026-12-23 に見つけた）。いまの文は確かめていない。〕〔2026-12-23 補い（採掘）: 統合が 2026-12-23 03:40 UTC に週次の取得（`fetch_osi_watch.py --weekly-pages`・`~/osi-fetch/watch/weekly/2026-12-23/`）を回した。頁の本文の content-sha256 は 12-05 の取得と同じ（f4d95518…）で、頁の最終更新は 2024-03-13。上の 2 文はその取得の本文にいまも在る。〕

**応答の場 —— リストに居て、リスト全体へ返す（3 通）**:

| 誰・いつ・何に | 文 | 帰結 |
| :-- | :-- | :-- |
| 委員長 Chestek 氏 2020-10-16（2 条項 BSD と同じ本文の提出） | [*"I suggest you join the license-review list, http://opensource.org/lists/, so you will be sure to receive all comments on your license."*](rounds/2020-10-license-review-calcium-bsd2-chair-join-the-list-withdrawn-observed.txt#L21-L23) | 承認済みの BSD と同じなので、10-19 に [*"I will mark you license request as withdrawn."*](rounds/2020-10-license-review-calcium-bsd2-chair-join-the-list-withdrawn-observed.txt#L126-L126) |
| Phipps 氏 2020-10-16（list の人たちは返し方が短く素っ気ないと咎めた Eric Schultz 氏の通への返事。どちらの通も提出の名を挙げない。上と同じ提出の話と読むのは、Phipps 氏が *"Your reply"* と触れ、Schultz 氏が同じ日に上の提出者へ返信していることからの推定。提出者への求めではなく、提出者はコメントを見ていないはずだという説明） | [*"the correspondent in question is not subscribed to the list so will not have seen any of our"*](rounds/2020-10-license-review-shortness-phipps-submitter-not-subscribed-comments-internal-observed.txt#L19-L21) コメント（Phipps 氏は「そのため内輪の」と括弧で書いた） | 同上 |
| Smith 氏 2022-05-16（Blue Oak 1.0.0・匿名の提出者） | [*"For some reason, submitter did respond recently, but only directly to me (and not on all the points I raised)."*](rounds/2022-05-license-review-blue-oak-anonymous-submitter-offlist-reply-deemed-withdrawn-observed.txt#L255-L255)、[*"responses need to go to the whole list for consideration"*](rounds/2022-05-license-review-blue-oak-anonymous-submitter-offlist-reply-deemed-withdrawn-observed.txt#L257-L257) で、そうしないなら非応答とみなすよう勧めた | Smith 氏の通の結果ではなく、Smith 氏が返信した先の通（同じ日の約 5 時間前）である。委員長は条件つきで取り下げを予告し、*"If that is not your intention, please respond to this email with the missing information."* と続けた。取り下げの確定を知らせる通は、この受領文に無い。委員長の文: [*"we will assume that you have lost interest in having the license considered. In that case, the OSI will consider it withdrawn."*](rounds/2022-05-license-review-blue-oak-anonymous-submitter-offlist-reply-deemed-withdrawn-observed.txt#L201-L204)。Smith 氏が提出の欠けた項目を挙げた 2022-03-20 の通（同じ受領文の引用の行 [*"On 3/20/2022 10:45 PM, McCoy Smith wrote:"*](rounds/2022-05-license-review-blue-oak-anonymous-submitter-offlist-reply-deemed-withdrawn-observed.txt#L35-L35)）から 57 日。Phipps 氏 05-13 [*"the anonymous submitter remains absent."*](rounds/2022-05-license-review-blue-oak-anonymous-submitter-offlist-reply-deemed-withdrawn-observed.txt#L80-L80) |

同じ Blue Oak は、起草者の 1 人の Villa 氏が 2023-11-07 に出し直し（`rounds/2023-11-to-2024-01-license-review-blue-oak-approval-observed.txt`）、2024-01-19 に承認された（`against.md` #84・OSI の機械可読な決定記録は `review-rules.md` §1.102）。2022 年に退いたのはライセンスではなく、応答の無い提出だった。

**応答の的 —— 主な異論そのものへ（3 通）**:

| 誰・いつ・何に | 文 | 帰結 |
| :-- | :-- | :-- |
| Perens 氏 2019-02-16（SSPL v2・提出者 Horowitz 氏へ） | [*"While you have made the definition of software as a service clearer, it doesn't appear that you've addressed the main problem with the license,"*](rounds/2019-02-license-review-sspl-v2-perens-refining-definition-not-responsive-to-objections-observed.txt#L23-L24)、定義を磨いたことについて [*"this was not responsive to the objections to the license."*](rounds/2019-02-license-review-sspl-v2-perens-refining-definition-not-responsive-to-objections-observed.txt#L45-L45) | SSPL は提出者が 2019-03-08 に取り下げた（`review-readings-11.md` の記録） |
| Perens 氏 2019-02-17（同じ v2・擁護した参加者へ、提出者の改訂について） | [*"As far as I can tell, the submission never was compliant with the OSD and never could be without discarding its intent. Resolving lesser issues isn't really responsive to that."*](rounds/2019-02-license-review-sspl-v2-perens-resolving-lesser-issues-not-responsive-observed.txt#L25-L27) | 同上 |
| Chestek 氏 2026-03-15（AI-MIT・§1.469） | [*"make sure they actually are responsive to the points raised and are workable solutions."*](rounds/2026-03-license-review-ai-mit-chestek-not-responsive-observed.txt#L28-L29) | 同じ通で、この版は却下されるべきと書いた（§1.469） |

**応答を評した側（2 通 —— 勧告の理由に書いた 1 通と、勧告を伴わず議論の態度を評した 1 通）**:
- 委員長 Nelson 氏の委員会報告（2005-05-05・件名は May 2004）: OZPLB の再提出は [*"They addressed the concerns expressed in the previous submission."*](rounds/2005-05-license-discuss-committee-report-ozplb-addressed-concerns-ace-submitter-not-replied-observed.txt#L65-L66) として承認の勧告、ACE は [*"The submittor, Ken Sedgwick, has not replied to dispute this recommendation."*](rounds/2005-05-license-discuss-committee-report-ozplb-addressed-concerns-ace-submitter-not-replied-observed.txt#L53-L54) として却下の勧告（Dixon 氏の却下の勧め・誰でも元の物を独占の条件で配れる、への反論が無い）。Nelson 氏は同じ通で、ACE を *"duplicative and not clearly written"* とも、提出者は licensor でないので直すのは難しいとも書いた。ACE は後に Dixon 氏の指摘を入れて再提出され、2005-09-12 の報告では承認の勧告に変わり、理事会は同じ日に保留とした（`rounds/2005-09-license-discuss-committee-report-three-criteria-observed.txt`・`review-readings.md` §1.168）。
- Simmons 氏 2020-01-01（CAL・理事・VP）: 審査の中の荒れた通に対して [*"Van's engaging the process and responding to criticism in good faith."*](rounds/2019-04-license-review-cal-approval-observed-46of61.txt#L706-L706) を、Bradley Kuhn 氏の貢献と並べ、*"Regardless of my own views"* と断って、価値を認めると書いた。*"a decent model of critical civil discourse"* と呼んだのは、Van 氏の応答ではなく議論の全体である。CAL は 4 つの版を経て承認された（`review-readings-8.md` §1.521）。

**読み。**
- (要件の形) process ページは「加入する（must）」と「注意深く応答する（should）」の 2 つを書く。決める側の通は、これに具体の形を与えた: 場は購読したリストの全体で、私信の返事については、リスト全体へ返さないなら非応答とみなすよう Smith 氏が勧めた（Blue Oak 2022・委員長がどう扱ったかは受領文に無い）。的は主な異論で、周辺を磨いても応答にならなかった（SSPL v2）。答えは指摘に噛み合い、実行できる案であること（AI-MIT）。
- (有利な側) Blue Oak の 2 つの提出は、同じ本文が応答の無い提出では退き、起草者が出して往復した提出では承認された記録である。帰結を分けたのは本文ではなく応答だった。ACD の側には、指摘を点に分けて現行の草案に当てる手順（`REVISION-PROTOCOL.md` の 2026-09-14 の段・初の外部レビューを 15 点に分けた）と、直した箇所の errata と redline が在る。「全ての点に答える」を支える材料は揃っている。私信の扱いも、moderator の私信を根拠にリストで反論しない、とリポジトリの運用の文（ルートの `CLAUDE.md` §7 の B14 の段）が既に決めている —— リスト全体へ返す要件と同じ向きである。
- (ACD に当てると) `SUBMISSION-MATERIALS.md` の §0（申請の日にやること）に、`license-review` への加入が無い。process ページは must と書く。0c は返信をオーナーが自分の言葉で書くことを決めたが、返信の場（リスト全体へ・私信で答えない）と的（主な異論から答える）は書いていない。

**逆側（同じ重さで）。**
1. B14 の線でオーナー 1 人が返信を書くので、返信は遅れうる（0c の逆側）。Blue Oak は 57 日目に、委員長が取り下げとみなすと書き、そのつもりでないなら欠けた情報を返信するよう求めた。どれだけの日数で非応答とされるかの文は、process ページにも理事会の議決にも無い。2022 年の 57 日は 1 例で、物差しではない。
2. SSPL の教えは、意図そのものが異論の的なら、改訂は応答にならないことである（Perens 氏 *"never could be without discarding its intent"*）。ACD の主な異論が意図の側（モデルと出力への伸び・B10）に来れば、条を直しても応答にならず、意図を述べ直すことになる。そのときの応答は「直す」ではなく「なぜそうするか」で、それが受け入れられる保証は無い。
3. OZPLB は承認の勧告を受けたが、いま SPDX の一覧（745 の ID）に OZPLB は無い。応答が勧告を得ても、承認と一覧への登載までは記録からは追えない。ACE の却下の勧告も、提出者が反論しなかったことと、Dixon 氏の内容の指摘の両方による。〔2026-12-23 補い（採掘）: OSI 自身の一覧でも同じ —— 統合の日次の取得（2026-12-23・`~/osi-fetch/watch/2026-12-23/oso_api_licenses.json`・opensource.org の api/licenses・126 項）に OZPLB の項は無い。ただしこの一覧は承認済みの全部ではない —— SPDX（同じ日の既定ブランチ）が OSI 承認とする AFL-1.1〜2.1・APSL-1.0〜1.2・OSL-2.0 の項が無い（どれも後の版の項は在る）。だから OSI の一覧に無いことは SPDX の側を支える材料で、単独の証拠にはならない。同じ一覧で Blue Oak は submission_date 2023-11-09・approval_date 2024-01-19。〕
4. Simmons 氏の文は議論の態度への評価で、承認の理由に書かれた文ではない。CAL の承認は 4 つの版の改訂による（§1.521）。
5. 2020-10 の提出は承認済みの BSD と同じ本文で、加入の勧めは取り下げの理由ではない。購読の欠けが帰結を変えた例ではない。
6. 数は型で拾った下限で、型の外の言い方（*please reply on the list* など）を数えていない。オーナーがいま `license-review` に加入しているかは、このリポジトリに記録が無く、ここでは何も言わない。

**この節が establish しないこと。** 非応答とされる日数。私信の返事が応答に数えられない運用が、Blue Oak 2022 の 1 例を超えて決まりであること。応答の質が承認を左右すること（承認の理由に応答を書いたのは 2005 年の委員会報告だけで、帰結は追えない）。

**反映**: 入口（`SUBMISSION-MATERIALS.md` の §0 に「提出の前に `license-review` に加入する（process ページの must）」を、0c に「返信はリスト全体へ・私信で答えない・主な異論から答える」を —— ドシエへ）/ B14（返信の遅れと非応答の扱い。日数の物差しが無いこと —— ドシエへ）/ against（逆側 2: 意図が異論の的のとき改訂は応答にならない —— ドシエへ）。本文へは なし。

## 1.587 OSI の Discourse（`discuss.opensource.org`）の決める側の投稿 —— メールのアーカイブの外の層を初めて受領文にした（12 topic・44 投稿）。事務局長が自動生成の混じる投稿の量を咎め、同じ日に事務局が、開示した AI の出力の投稿に否定的に応じた記録（2024-10）、出力に条件を付けるソフトは「OSS と認めない」とした委員長の文（2025-12）、許諾の審査の経路が「通常の review」へ寄っていった 2024〜25 の流れ

**問い**: 決める側は `license-review` / `license-discuss` の外でも、ACD が当たる論点を述べているか。census（`census_decision_statements.py`）が読むのはメールのアーカイブ 508 か月だけで、OSI が 2024 年から使う Discourse は入っていない。`PEER-REVIEW-WATCH.md` は「OSI Discuss」を見張る層に挙げているが（「AI ライセンス比較スレッド」）、その層の投稿を逐語で引いた節は書籍に無かった（この節の逐語 11 句を `LICENSES/` と `docs/` で grep して 0 件・2026-12-23）。

**方法**: census の決める側の名簿にある人の Discourse の利用者名を directory から拾い、うち 8 人（Vidal・Maffulli・Zacchiroli・Fontana・Chestek・Smith・Berkus・Piana）の投稿の一覧を `user_actions.json`（filter 4・5）で全部読んだ。Phipps・Randal・Villa の 3 人は profile が隠れていて 404 を返す。ACD の論点（AI が書いた文・出力・著作権以外の権利・審査の経路・誰が決めるか・OSD の読み・名と商標）に当たる投稿を選び、返事の相手が分かるように topic の前後と一緒に `discourse_posts.py fetch` で取り（1 並列・8 秒の間隔・2026-12-23）、topic ごとに `round` で受領文にした。ACD・*Autonomous Commons* を Discourse の検索に掛けると 0 件で、どの投稿も我々に宛てたものではない。

**読み方の注（道具の頭の行から）**: (1) `Role-at-retrieval:` は**取得の日の旗**で、投稿の日の役ではない —— 2024-10 に事務局長だった Maffulli 氏の旗は、OSI を離れたいま 3 つとも false で返る。下の役は書籍の記録（委員長の系譜は `against.md` の訂正の段・境目の月は読み）で書いた。(2) `Version:` が 2 以上の投稿は、`/raw` が返すのは取った日の版で、投稿の日の文ではない。12 本のうち 7 投稿がそれに当たる（638/15・638/23・921/1・921/2・677/1・856/1・1321/1）。638/15 は Vidal 氏の 638/16 が引いた後に本人が直していて、16 の `[quote]` の中の *"took over a year to develop"* は、いまの 15 の本文（*"took [three years] to develop"*）と一致しない（17 で本人が直したと書く）。引くときは「取った日の版」と書く。

**AI が書いた文への応答（B14）**:

| 誰・いつ・どこ | 文 | 当て |
| :-- | :-- | :-- |
| Maffulli 氏（事務局長・2024-10-07・638/13・OSAID の要件の議論） | [*"You're misreading or misrepresenting the requirements as you overflow this forum with messages, some even autogenerated."*](rounds/2024-10-osi-discourse-documentation-autogenerated-observed.txt#L22) | 量と自動生成を、要件の読み違えと同じ文で咎めた |
| 投稿者（2024-10-07・638/15・version 2・決める側ではない） | [*"I didn't realise there was a prohibition on constrained, disclosed use of AI in a discussion about regulating same"*](rounds/2024-10-osi-discourse-documentation-autogenerated-observed.txt#L61)、[*"By publishing both prompts and completions I aim to eliminate perceived bias and demonstrate that my/our arguments are sound."*](rounds/2024-10-osi-discourse-documentation-autogenerated-observed.txt#L61) | 開示し、プロンプトと出力を公開した上で、Gemini Pro の出力を引用の形で貼った |
| Vidal 氏（事務局・2024-10-07・638/16・15 への返事） | [*"I'm not sure if using what clearly is proprietary AI is the best way to build a case for Open Source AI. In any case, let's try to keep the forum free from AI generated content."*](rounds/2024-10-osi-discourse-documentation-autogenerated-observed.txt#L139) | 開示の有無を問わず「AI が生成した内容」を場から外すよう頼んだ |
| Vidal 氏（事務局・2025-06-09・1151/1） | [*"We are experimenting with providing a summary of both"*](rounds/2025-06-osi-discourse-ai-generated-list-summaries-observed.txt#L21) `license-review` と `license-discuss` の月次の要約を [*"mailing lists using AI."*](rounds/2025-06-osi-discourse-ai-generated-list-summaries-observed.txt#L21) | 事務局自身は、リストの内容を AI で要約して投稿した |

**出力と OSD 9（`against-2.md` #357 の近く）**:

| 誰・いつ | 文 | 当て |
| :-- | :-- | :-- |
| Berkus 氏（委員長・2025-12-08・1333/1） | 蒸留で作ったモデルを「派生物」に含める草案の条について、[*"Is this type of clause a violation of the OSD, if the clause does not prohibit distillation, but makes it subject to the conditions of the otherwise-OSS license?"*](rounds/2025-12-osi-discourse-distillation-oss-licensing-observed.txt#L33) | 問いの形 |
| Berkus 氏（委員長・2025-12-10・1333/3・Sado 氏の 1333/2 への返事） | [*"So you’re saying that the license under which the model was used could apply to use of the model’s output, even though the output itself might not be copyrightable?"*](rounds/2025-12-osi-discourse-distillation-oss-licensing-observed.txt#L77)、[*"Consider, for example, a piece of graphics design software that asserted licensing conditions over and image created with it."*](rounds/2025-12-osi-discourse-distillation-oss-licensing-observed.txt#L79) [*"We would not accept that as OSS."*](rounds/2025-12-osi-discourse-distillation-oss-licensing-observed.txt#L79) | 退けたのは、出力に**条件を付ける**こと |
| Sado 氏（委員ではない・2025-12-11・1333/4） | [*"I did not mean that the license would automatically attach to any and all uses of individual outputs."*](rounds/2025-12-osi-discourse-distillation-oss-licensing-observed.txt#L97) | 契約で受けた人が蒸留したモデルを配るときの義務に限ると言い直した。Berkus 氏の返事は topic に無い |

**著作権だけの許諾（B10・gap）**: Chestek 氏（委員長で理事を兼ねる・2024-05-01・318/2・Apple のサンプルコードのライセンスについて）は、特許の許諾が無く黙示の許諾も否認する形を [*"That's something OSI doesn't allow in approved licenses anymore."*](rounds/2024-04-osi-discourse-apple-sample-code-license-observed.txt#L71) と書き、続けて [*"The grant of only a copyright license for an AI model may not be enough to assure all the necessary freedoms."*](rounds/2024-04-osi-discourse-apple-sample-code-license-observed.txt#L73)、[*"So if the model is protectable by some other regime (contract, database rights, or perhaps newly created rights in models), a grant of a copyright license only isn't going to ensure that the model is fully available as required by an open source license."*](rounds/2024-04-osi-discourse-apple-sample-code-license-observed.txt#L75)

**AI の許諾の審査の経路（B15）**:

| 誰・いつ | 文 |
| :-- | :-- |
| Zacchiroli 氏（2024-05-19・349/2） | [*"For the OSD, OSI has been such a judge, via the license-review process."*](rounds/2024-05-osi-discourse-certify-open-source-ai-observed.txt#L44) |
| Maffulli 氏（事務局長・2024-06-26・349/10） | [*"the OSI License Committee hasn't been asked if they intend to start evaluating licenses for data and datasets, for documentation and ultimately terms/covenants/agreements/contracts for model parameters."*](rounds/2024-05-osi-discourse-certify-open-source-ai-observed.txt#L94) |
| Berkus 氏（2024-07-11・349/11・委員長になる前） | システムの認証の労力について [*"This is not something we can do with a volunteer committee like License Review."*](rounds/2024-05-osi-discourse-certify-open-source-ai-observed.txt#L104) |
| Maffulli 氏（事務局長・2024-10-17・677/3・データの許諾について） | [*"there seems to be consensus that the OSI should and can review those licenses/legal terms."*](rounds/2024-10-osi-discourse-checklist-v1-mof-observed.txt#L73) |
| Vidal 氏（事務局・2025-03-14・921/2・version 3） | OSI-Approved term は [*"the OSI will review licenses and agreements to ensure that all materials are available under terms that conform with the"*](rounds/2025-03-osi-discourse-comparison-ai-licenses-observed.txt#L33) OSD |
| Vidal 氏（事務局・2025-03-14・921/4） | [*"As of now, new licenses and terms are being evaluated following the standard"*](rounds/2025-03-osi-discourse-comparison-ai-licenses-observed.txt#L52) OSI License Review Process |
| Smith 氏（2025-03-15・921/6・委員長になる前） | [*"Everything that is submitted for approval, whether approved or not, can be seen in the archives (which unfortunately aren't indexed by license)."*](rounds/2025-03-osi-discourse-comparison-ai-licenses-observed.txt#L70) |

**誰が決めるか（B1・計画 G1）**: Chestek 氏（2025-03-03・856/3・委員長の任の境目の月）は理事の誓約の文について [*"There is no "Board decision" when discussion of licenses is occurring on license-review, so there is no "Board decision" to disagree with."*](rounds/2025-03-osi-discourse-board-agreement-observed.txt#L54) と書き、決定は [*"the Board's vote on whether or not to approve a license"*](rounds/2025-03-osi-discourse-board-agreement-observed.txt#L54) だとした。

**OSD は下限（B10）**: Smith 氏（2025-03-04・855/7・委員長になる前）は [*"The OSD defines the minimum conditions for a software license to be considered open source, but does not set the upper bound of where such a license could go (as long as that upper bound doesn't itself violate the OSD)."*](rounds/2025-03-osi-discourse-osaid-opinions-observed.txt#L19) Fontana 氏（2025-03-06・855/13）は、OSAID が無くても OSI は EU に「Llama のモデルは重みの許諾が OSD に合わないのでオープンソースではない」と言えたか、という Zacchiroli 氏の問いに *"Yes."* と答え、言えた文を引用符で示した —— 「open source AI」が何を意味するにせよ少なくとも [*"it can't mean using one of these licenses that clearly violates OSD 5/6."*](rounds/2025-03-osi-discourse-osaid-opinions-observed.txt#L50)

**名と商標（ACD-1.4 §5.1 の除外の近く）**: Vidal 氏（事務局・2025-11-07・1321/2）は [*"I believe the only way to protect your project name (or Brand) would be through trademarks (not through Open Source licenses)."*](rounds/2025-11-osi-discourse-prevent-hijacking-observed.txt#L42)、[*"please note that restricting distribution (or forks) of your project does not meet the"*](rounds/2025-11-osi-discourse-prevent-hijacking-observed.txt#L50) OSD と書いた。

**OSD 2（`against-2.md` #355 の近く）**: Vidal 氏（事務局・2025-06-04・1143/2）は [*"If assembly is the preferred form to modify the program, then that qualifies as source code."*](rounds/2025-06-osi-discourse-about-osd-observed.txt#L35) と書き、中間形の禁止を難読化の文脈で読んだ。

**返事の無い審査（`PEER-REVIEW-WATCH.md` の ModelGo の行）**: ModelGo の提出者 Duan 氏（2026-07-28・1441/1）は、リストの 1/27・5/26・7/26 の催促に返事が無いことを場を替えて尋ね、[*"I wanted to check here in case the emails were missed, held for moderation, or possibly treated as spam."*](rounds/2026-07-osi-discourse-modelgo-review-status-observed.txt#L30) と書いた。topic の投稿はこの 1 つだけで、取った日（2026-12-23）まで返事は無い。

**読み。**
- (B14・不利な側) 事務局長が自動生成の混じる投稿の量を咎め（638/13・08:52 UTC）、投稿者が使用を開示しプロンプトと出力を公開して答えると（638/15・20:02 UTC）、事務局がそれに否定的に応じた（638/16・20:15 UTC）記録である。事務局長の文は、開示した 638/15 より前のもので、それへの返事ではない。開示は許しの条件として受け取られなかった。2026-09-09 の moderator の通知（AI が大半を書いた投稿は拒否する）より 2 年早く、同じ向きの文が既に在った。我々が B14 の下で取る線（送る文はオーナーが自分の言葉で書き、AI の文は材料に留める）は、この記録とも合う。〔2026-12-23 補い（採掘）: その通知を両リストへ出したのは、638/16 と同じ Vidal 氏である（[From と Date の行](rounds/2026-09-09-license-discuss-osi-moderators-observed.txt#L12-L13)・09:57 -0300 = 12:57 UTC。`license-review` へは [12:58 UTC](rounds/2026-09-09-license-review-osi-moderators-observed.txt#L12-L13)）。同氏は承認を決める側ではないが、両リストの moderator として投稿を通すか拒むかを決める。2 つの文の範囲は同じではない。2026 の通知は [*"We do not allow posts generated by AI without careful review from the"*](rounds/2026-09-09-license-discuss-osi-moderators-observed.txt#L23-L23) [*"author"*](rounds/2026-09-09-license-discuss-osi-moderators-observed.txt#L24-L24) と書き、拒むのは AI が大半を書いたと疑う投稿で、理解と応答の助けとしての使用は認める（L27-L30）。根拠は行動規範である。638/16 は開示の有無を問わず AI の生成した内容を場から外すよう頼み、頼みの根拠は書いていない（直前の文は proprietary な AI を使うことへの疑問だが、頼みは *"In any case"* でそれと切り離されている）。2026 の通知の署名は *"OSI Moderators"*（L46）なので、同氏個人の考えの変化とは読まない。差出人が同じ 2 つの文を並べると、拒む範囲は 2026 の方が狭い（ACD に有利な側・ただし場は Discourse とリストで違い、同じ規則の改定ではない）。逆側: 同じ通知は、両リストが [*"being used as a proof-of-concept to demonstrate that an AI system can"*](rounds/2026-09-09-license-discuss-osi-moderators-observed.txt#L33-L33) [*"autonomously engage and even draft an open source license for review."*](rounds/2026-09-09-license-discuss-osi-moderators-observed.txt#L34-L34) と書き、狭くなった線の内側に ACD の形を名指す〕
- (#357・有利な側) 委員長が OSS と認めないとしたのは、ツールが出力に**ライセンスの条件を付ける**ことだった。ACD はどの版も出力に条件を付けず、受け手に何も求めない（1.4 の §6.4 は出力に請求を生じさせず、1.6 草案の §4.1 は Result を含む Covered Material について条件を課さず、§5.1 は Dedicator が契約などで Result に条件を課さないと約束する）。Berkus 氏の比喩の側に立つのは ACD ではなく、草案の蒸留の条の側である。
- (B10・有利な側) 委員長が「著作権の許諾だけではモデルに足りないかもしれない」と挙げた権利（契約・データベース権・モデルの新しい権利）は、ACD が扱う種類である —— 1.6 草案の §1.6 は Covered Rights に database 権と *"rights against unfair extraction"* を名指し、*"whether or not presently known or subsisting"* として後に生じる権利も含め、§5.1 は契約などで条件を課さないと約束する（特許は §2.3 の許諾で、Covered Rights からは外す）。Smith 氏の「OSD は上限を置かない」は、下限を越えて与える ACD の形が、それだけで OSD に反しないことを支える。
- (B15・有利な側) 2024 年には「委員会に尋ねていない」だった AI の許諾の審査が、2025-03 には「通常の review で評価している」と事務局が書く段に在った。ACD が通常の `license-review` へ出す道は、この文の上に在る。
- (B1) 承認は理事会の票であり、`license-review` の議論は決定ではない、という委員長の文は、計画の G1（委員会が勧告し、理事会が議決する）と合う。

**逆側（同じ重さで）。**
1. Vidal 氏の 638/16 の第 1 文は「proprietary な AI で Open Source AI を論じる」ことへの疑問で、AI の使用一般ではない。ただし ACD の起草に使った AI も proprietary である。"let's try to" は頼みの形で、規則の文ではない。投稿者は以後も投稿を続け（638/17・19）、制裁の記録は topic に無い。Maffulli 氏の 638/13 の主な批判は要件の読み違えと量である。
2. 事務局自身が AI でリストの要約を作った（1151/1）ことは、AI の使用そのものを退けているのではないことの材料になる。ただしそれは運営者の要約で、審査に出す文ではない。B14 の線を緩める根拠にはならない。
3. 1333/3 の Berkus 氏は、出力に条件を付けることを [*"That seems reasonable in the context of models"*](rounds/2025-12-osi-discourse-distillation-oss-licensing-observed.txt#L79) とも書いた上で OSD 9 の懸念を述べた。ACD は出力に放棄と約束を及ぼすので、「出力に及ぶ」と読む審査者がいれば同じ OSD 9 の問いに触れる。条件と放棄の違いを Berkus 氏が論じた文は topic に無い。
4. 318/2 は Apple のライセンスについての所見で（*"may not be enough"*）、承認の基準の言明ではない。そのライセンスは提出されていない。Smith 氏の 855/7 は OSAID の「開かれ具合」の文脈で、献呈型を論じたものではない。2 人とも当時は委員長ではなかった、または任の境目だった。〔2026-12-23 訂正（採掘・ドシエの指摘）: この 1 文は Chestek 氏に当たらない。318/2（2024-05-01）の時、同氏は委員長だった（この節の B10 の段。`ACD-1.0.board-decisions.md` の MIT-0 の理由書 2020-08-04 でも既に委員長で、against-2 #340・#342・#356 は *"its chair until March 2025"* と書く）。任の境目は 856/3（2025-03-03）の方である。Smith 氏は 855/7（2025-03-04）の時まだ委員長ではなかった。318/2 は委員長の時の所見だが、基準の言明ではない〕
5. B15 の流れの文はどれも事務局の所見で、理事会・委員会の決定の記録ではない。349/11 の Berkus 氏の「ボランティアの委員会では無理」は、システムの**認証**の労力の話で、許諾の審査の話ではない。
6. 856/3 は理事の誓約（公の場で理事会の決定に反対しない）の文脈で、承認の手続を説いた文ではない。
7. 1441/1 は提出者が返事を求めた記録で、OSI が返さなかった理由は分からない。我々の投稿の 3 通が moderation で拒否された件と同じ型と読む根拠は無い。
8. 拾ったのは 8 人の投稿の一覧から選んだもので、選ばなかった投稿に別の向きの文が在りうる。Phipps・Randal・Villa の 3 人は一覧が取れない（profile が隠れている）。`discourse_posts.py watch` の既定に在る Masson・Blondelle・Carrez・Suehle の一覧は、この節では読んでいない（Carrez 氏の投稿は 856/1 の 1 つだけを topic の前後として取った）。〔2026-12-23 補い（採掘）: 4 人の一覧を、web-fetch の agent が `user_actions.json?username=…&filter=4,5` で 1 本ずつ取った（どれも HTTP 200・30 件に満たず 1 頁）。投稿は Masson 氏 0・Blondelle 氏 1・Carrez 氏 2・Suehle 氏 5 の 8 件である。全文を読んだのは 856/16（Carrez 氏）・856/19（Blondelle 氏）・1458/2（Suehle 氏）の 3 件で（`discourse_posts.py fetch`）、どれもライセンスの審査・OSD の適合・AI が書いた投稿に触れない。856/16 と 856/19 は、理事の候補が会員であることを求めるかの話である。1458/2 は OSAID の見直しの topic への投稿で、受領文にした（[`2026-11-osi-discourse-whats-next-osaid-salons-observed.txt`](rounds/2026-11-osi-discourse-whats-next-osaid-salons-observed.txt)）。Suehle 氏（理事・2026-12-02 の記事に *Incoming Board Chair* と署名・readings-8 §1.522）は [*"But if the result is a definition that no one can meet, what have we created?"*](rounds/2026-11-osi-discourse-whats-next-osaid-salons-observed.txt#L61-L61) と書き、OSD の仕事も正しさだけでなく relevance についてだったと続けた。話題は OSAID で、ライセンスの審査ではない。残りの 4 件（Suehle 氏の 1189/1 CC signals の紹介・1184/1 学習データの判決の紹介・1040/2・871/5）は API の抜き出し（excerpt）だけで見たので、論点が無いとは書かない。同じ受領文で、readings-7 §1.475 が web-fetch の断片で引いた 4 句（写しは rounds/ に無いと書いた）が逐語で在ることも確かめた —— [学習データ](rounds/2026-11-osi-discourse-whats-next-osaid-salons-observed.txt#L31-L31)・[open weights](rounds/2026-11-osi-discourse-whats-next-osaid-salons-observed.txt#L33-L33)・[参加者の声](rounds/2026-11-osi-discourse-whats-next-osaid-salons-observed.txt#L41-L41)・[Sado 氏](rounds/2026-11-osi-discourse-whats-next-osaid-salons-observed.txt#L104-L104)。最初の投稿は version 4 で、最後の更新は 2026-11-10T18:08Z、§1.475 が読んだ 11-24 より前なので同じ版である。返信は §1.475 の「3」の後に 1 つ増えた（1458/5・Dwyer 氏・2026-12-02・個人の会員）。最初の投稿（Toscano 氏・取得の日の旗は staff と moderator）は [*"For software, OSI serves as the arbiter of Open Source licenses, but no equivalent mechanism exists for AI."*](rounds/2026-11-osi-discourse-whats-next-osaid-salons-observed.txt#L29-L29) とも書く。これは OSAID でモデルを評価する仕組みの話で、ACD が出る OSD のライセンスの審査の経路（B15）ではない〕

**この節が establish しないこと。** 事務局の頼み（638/16）が Discourse や `license-review` の規則であること。出力に放棄や約束を及ぼす献呈型について、決める側がどう読むか。B15 の流れが理事会の方針であること。1441/1 に返事が無い理由。

**反映**: B14（638/13・638/16 を、2026-09-09 の moderator の通知より前の同じ向きの記録として。逆側 1・2 と一緒に —— ドシエへ）/ against-2 #357（1333/3 の「出力に条件を付けるソフトは OSS と認めない」と、逆側 3 —— ドシエへ）/ B10（318/2 と 855/7 を有利な側の材料として。逆側 4 と一緒に —— ドシエへ）/ B15（349/10 → 677/3 → 921/4 の流れ。逆側 5 —— ドシエへ）/ `PEER-REVIEW-WATCH.md` の ModelGo の行（1441/1 —— ドシエへ）/ 見張り（`discourse_posts.py watch` の既定の 12 人を日次に足すか —— 統合へ）。本文へは なし。

## 1.588 OSI の Discourse の topic 313（2024-04）—— 事務局長はモデルの重みに「OSD に合う terms」と書き、OSD のレンズで審査するとした。後の checklist の *"OSI-approved terms"* より前の段で、文書の承認の区分も提案された（Phipps 氏「単一の公の審査」）

**問い**: §1.587 の B15 の流れ（349/10 → 677/3 → 921/4）より前に、事務局と決める側の人は、ソフトウェアでない material の許諾を OSI が審査することをどう書いていたか。

**方法**: §1.587 の逆側 8 は、Phipps・Randal・Villa の 3 人の一覧が取れない（profile が隠れている）と書いた。2026-12-23 に、web-fetch の agent が Discourse の検索（`search.json?q=@<username> order:latest`）を 1 人ずつ回した（どれも HTTP 200・1 頁）。投稿は Villa 氏 1・Phipps 氏 5・Randal 氏 1 の 7 件だった。そのうち Phipps 氏の 313/6 が、書籍に 0 件の topic への返事だった（題の slug と逐語の 3 句を `LICENSES/` と `docs/` で grep して 0）。topic の全 8 投稿を `discourse_posts.py` で取り、受領文にした（[`2024-04-osi-discourse-acceptable-terms-documentation-observed.txt`](rounds/2024-04-osi-discourse-acceptable-terms-documentation-observed.txt)）。Randal 氏の 531/10 と Villa 氏の 368/21 も全文を読んだが、どちらもライセンスの審査に触れない。Phipps 氏の残りの 4 件は、検索の抜き出しだけで見た。検索は利用者の全部の投稿を返す保証が無い。

**読み方の注**: 役は書籍の記録で書く（受領文の Role-at-retrieval は取得の日の旗）。
- Maffulli 氏は 2024 年の事務局長。
- Piana 氏は理事（2023-01-20 と 2025-06〜2026-06 の議事録の名簿に在る。2024-04 の名簿は確かめていない）。
- Phipps 氏は 2014 年の会長で、書籍は 2024-04 の役を記録していない（取得の日の旗は staff・moderator・admin）。
- Šuklje 氏・Sado 氏・Veitas 氏は、census の決める側ではない。
- 313/2 と 313/8 は version 2 以上なので、取った日の版を引く。

| 書き手（役・日付・投稿） | 原文 | この節の読み |
| :-- | :-- | :-- |
| Maffulli 氏（事務局長・2024-04-23・313/1） | [*"the recommendation from the workgroup in Gothenburg settled on the term `Available under OSD-conformant terms` which implies that the terms will have to be reviewed under the lens of the Open Source Definition"*](rounds/2024-04-osi-discourse-acceptable-terms-documentation-observed.txt#L24-L24) / [*"An exercise to start soon"*](rounds/2024-04-osi-discourse-acceptable-terms-documentation-observed.txt#L24-L24) | モデルの重みの terms を OSD のレンズで審査する作業の予告。コードは OSI Approved License で足りるとする（L22） |
| 同氏（313/1） | [*"the OSI hasn't reviewed licenses popular for documentation, like CC-BY"*](rounds/2024-04-osi-discourse-acceptable-terms-documentation-observed.txt#L26-L26) | 文書のライセンスは OSI が審査していない、という事実の言明 |
| Šuklje 氏（2024-04-24・313/2・取った日の版） | [*"there is a reason why OSI hasn’t approved (m)any non-software licenses thus far."*](rounds/2024-04-osi-discourse-acceptable-terms-documentation-observed.txt#L49-L49) | ソフトウェアでないライセンスがほとんど承認されていないのには理由がある、とする |
| Maffulli 氏（2024-04-24・313/3） | [*"OSI could create a special category of licenses for documentation only: we have the infrastructure and also the time to get the board to approve this by October."*](rounds/2024-04-osi-discourse-acceptable-terms-documentation-observed.txt#L90-L90) | 文書のための承認の区分の案。決定ではない |
| Piana 氏（理事・2024-04-24・313/4） | [*"I agree that CC-BY and CC-zero would qualify."*](rounds/2024-04-osi-discourse-acceptable-terms-documentation-observed.txt#L119-L119) / [*"Do we need to vet those licenses? I would regard this as a good service that OSI could implement to remove any doubts, but at the same time I would not put it as a hard requirement."*](rounds/2024-04-osi-discourse-acceptable-terms-documentation-observed.txt#L121-L121) | 文書には CC0 も合う。審査は良いサービスだが、必須の条件ではない |
| Phipps 氏（2024-04-25・313/6・313/3 への返事） | [*"open source succeeded because in the first instance _no-one_ needs to perform a review of OSI-approved licenses; rather there is a single public review and then a steward memorialises the result."*](rounds/2024-04-osi-discourse-acceptable-terms-documentation-observed.txt#L156-L156) / [*"Any approach that expects multiple opinions will be one where no-one actually decides..."*](rounds/2024-04-osi-discourse-acceptable-terms-documentation-observed.txt#L156-L156) | 承認の値打ちは、利用者が自分で審査しなくてよいことにある |
| Sado 氏（2024-05-02・313/7） | [*"If OSI were to do this work, I would prefer the term OSD-compliant."*](rounds/2024-04-osi-discourse-acceptable-terms-documentation-observed.txt#L169-L169) | 区分を作るなら、語は OSD-compliant がよい、とする。理由は、compatible が曖昧で広く解釈されうることと、基準は明確に書くべきことである（L170） |

**読み。**
- (B15) 2024-04 の事務局長の文は、モデルの重みの terms を OSD のレンズで審査する作業を予告した。`ACD-1.0.dig-2026-09.md` §1.95 が読んだ checklist は、モデルの重みと文書に *"OSI-approved terms"* と書き、脚注で OSI が licenses and agreements を審査するとする。313 の言い方は、この語より前の段である（我々の読み。語が替わった経緯の記録は読んでいない）。予告が掛かるのはモデルの重みの terms だけで、文書の区分は、同氏が Chestek 氏と Piana 氏に要否を尋ねた案である（313/3）。ACD がモデルの重みを対象に含めて `license-review` へ出す道は、この予告と向きが同じである（我々の読み。313/1 は審査の場を書いていない）。
- (B10・有利な側) 理事の Piana 氏は、文書には CC0 も合うと書いた。CC0 は ACD と同じ献呈の形である。
- (承認の値打ち) Phipps 氏の文は、承認が利用者の審査を不要にすることに値打ちを置く。ACD が承認を求める理由（利用者が ACD の本文を自分で読み解かなくてよいこと）と合う。
- (B15・不利な側) Šuklje 氏は、ソフトウェアでないライセンスがほとんど承認されていないのには理由があると書いた。ACD の対象は、モデル・データ・文書を含む。

**逆側（同じ重さで）。**
1. 313 の文はどれも案と所見で、委員会や理事会の決定の記録ではない。文書の区分が作られたかは、書籍に記録が無い（*"special category of licenses for documentation"* を `LICENSES/` と `docs/` で grep して 0）。
2. Piana 氏の「CC0 も合う」は、OSAID の文書の条件の議論の中の所見で、OSI が CC0 を承認したことを意味しない。CC0 の審査は取り下げで終わった（`ACD-1.0.review-precedents.md` §1.138）。
3. 同氏は審査を「必須の条件ではない」と書いた。これを OSAID の文書に限った文と読めば、ACD の審査の要否とは関わらない。
4. Phipps 氏の「単一の公の審査」は、審査を受けたライセンスについての文である。ソフトウェアでない material へ審査を広げることへの賛否は書いていない。2024-04 の役も書籍で確かめていない。
5. Maffulli 氏はその後 OSI を離れた（§1.587 の読み方の注）。事務局長の予告が後の事務局を縛る記録は無い。
6. 2 か月後の 349/10（2024-06）で、同氏は委員会に尋ねていないと書いた（§1.587）。313 の予告から 2 か月経っても、委員会への問いはまだだった。

**この節が establish しないこと**: OSI がモデルの重みや文書の terms を審査する区分を作ったこと。313 の言い方が checklist の語の直接の由来であること。ACD の承認。

**反映**: B15（313/1 と 313/3 を §1.587 の流れの前の段として、逆側 1・5・6 と一緒に —— ドシエへ）/ B10（313/4 の「CC0 も合う」を有利な側の材料として、逆側 2・3 と一緒に —— ドシエへ）/ 入口の承認の値打ちの段（313/6 を、逆側 4 と一緒に —— ドシエへ）/ 本文へは なし（ACD の本文の語は変えない）。


§1.588 でこの文書は終わり、節 1.589 からは `ACD-1.0.review-readings-13.md` に続く（2026-12-23・§1.588 を足した時点で 145,631 B になり、次の節（§1.589・8,900 B）で 150,000 B を越えるため、越える前に §1.589 から新しい冊に置いた —— readings-11 の時に機械層と決めた目安。この文書の既存の節は動かしていない。以後は置き換えの訂正だけ）。
