---
file: LICENSES/ACD-OSI-BOTTLENECKS-EXTERNAL.md
audience: 次のセッションの実装者（一次読者）/ OSI license-review participants / 監査人
last-updated: 2026-12-29
canonical-ref: LICENSES/ACD-OSI-BOTTLENECKS.md (索引・分類・集計はあちらが canonical) / LICENSES/ACD-1.0.against.md / LICENSES/AS-OF.md
---

# OSI Approval Bottleneck Register —— 外の答えに依存する項目

**索引・分類・集計は [`ACD-OSI-BOTTLENECKS.md`](ACD-OSI-BOTTLENECKS.md) が持つ。**
**この file はその一部であって、別の一覧ではない。** 項目を足すときは**必ず向こうの索引にも行を足す**
（**Check 460 face (m)** が索引の表と集計行を照合する）。

**ここに在るのは、我々の作業では動かせない 8 項目（7 節）である** ——
**B1 + B2**（法的レビュー / 実使用）/ **B4**（献呈と許諾の並存）/ **B5**（§4.4 第 2 文・起草は 1.1 で閉じ設計の問いが外部）/
**B7**（§8.4 の特許射程）/ **B10**（gap が残っているか）/ **B11**（SPDX 未登録）/
**B15**（主題適格）。**2026-09-28 訂正**: 旧文はここに B14 を挙げ B15 を欠いていた —— 2026-09-25 に B14 を `ACD-OSI-BOTTLENECKS-POSTING.md` へ分離し B15 を新設したとき、この列挙だけが追従していなかった。

**「動かせない」は「やることが無い」ではない。** B1 は提出の産物であり、B2 は discoverability だけが
制御でき、B7 / B10 は提出資料での説明可能性が我々の持ち分である。**各節の末尾にそれを書いてある。**

---
## B5 —— §4.4 第 2 文。**起草の側は 1.1 で閉じ、設計の問いだけが外に残る**

**なぜ承認上の問題か（事実）**: §4.4 第 2 文は
*"Where Section 3 is effective, this Section is redundant but not void, and it remains available to
be relied upon by You."*（1.0 の語） と述べる。**献呈が成功した場合を正しく描写しているかについて、
読みが 2 つ立つ。**

| 読み | 内容 |
|---|---|
| **A** | §4.1 は現在の無条件の許諾であり、その存在は §3 の失敗に依存しない。ゆえに §3 が成功すれば単に冗長になるだけで、先に与えた独立の許諾は無効にならない |
| **B** | 許諾は独立だが、**Covered Right が実際に手放された後は、許諾が作用する排他権がもう存在しない**。その権利について「依拠し続けられる」と述べるのは不正確でありうる |

**受領者から見た結果はどちらでも同じである** ——権利が消えていれば許可は不要、残っていれば §4.1 が与える。
**したがってこれは「誰かが自由かどうか」ではなく「§4.4 が法的経路を正しく述べているか」の問題である。**

**分岐**: (1) **設計の問題** ——献呈と無条件の現在許諾を、そもそも独立並行の footing として
構成すべきでない / (2) **起草の問題** ——構成は妥当で、§4.4 が「消えた権利の上で作用し続ける」と
言い過ぎているだけ。この場合の修正は**独立性だけを述べてそこで止めること**。

**なぜ AI が決めないか**: **これはドシエで唯一、内部で見つけたのではなく steward が
`license-discuss` に自ら出した問い**である（2026-09-06 の 2 通目・`errata.md` **E11**）。
**答えは外から来る。** そして **steward は「現在の文言が既に coherent なら、不要な改訂はしたくない」
と明言している** ——**凍結中の本文を、答えが来る前に触らない理由がここにもある。**

> **2026-09-28 訂正（この節の status と下の「現在の運用」段落は E11 が閉じる前に書かれていた）**: errata E11 は **2026-09-14 に 1.1 草案で閉じた** —— 分岐 (2) の形で、問題の 1 文を落とした（語数 −26・受領者への保証は前後の 2 文が担う）。1.1 / 1.2 草案に当該文は 0 件、**1.0 には凍結のため残る**。**外に残るのは分岐 (1)（設計）の問いだけ**で、それは steward が出して未回答のまま。下の「解消したときに失うもの」は、実際に採った分岐 (2) の費用の事前分析として読める。

**status（2026-09-14 以前）: 外部回答待ち。** **B14 により、その問いへの回答が来る経路も現在は止まっている**
（`license-discuss` は返信ゼロで、発信も止めている）。**B5 は B1 と同じく「提出の産物」側の項目である。**

**解消したときに失うもの（2026-09-13・逆から読む）**

**枝 (2)（起草の問題として、独立性だけ述べて止める）を採ると、§4.4 の存在理由そのものが薄くなる。**
§4.4 が担っているのは **gap 主張の 1 本目** ——*"Unlicense の 2020 年の拒否は「まったく明確でない」で、
それに答えたのは『献呈が無効でも列挙された許諾は作用する』という議論だった。その議論は Unlicense の
テキストには無く、リストで述べるしかなかった。§4.4 はそれを本文で述べる"*（提出文 §B.0）。
**「§3 が有効な場合にも依拠できる」を落とすと、残るのは「独立に付与された」だけになり、
*受領者が §3 の有効性を判断しなくてよい* という、我々が最も強く主張している性質の根拠が弱くなる。**
**つまり正確性を上げる修正が、gap を削りうる** ——B7 と同型の一方向の取引である。

**そして「答えを待つ」こと自体にも費用がある。** B14 で発信が止まっており、
`license-discuss` は返信ゼロである。**待つ期間に上限が無いと、E11 が 1.1 全体を無期限に止める。**
**当時の運用はそうなっていなかった** ——1.1 草案は E11 以外の 7 件を閉じて進んでおり、
**E11 だけが未着手のまま併置されていた**（その後 2026-09-14 に E11 も閉じた・上の訂正）。 **これは意図した形であり、「待ち」が全体を止めていない
ことを、ここに明記しておく**（次のセッションが「E11 待ちだから 1.1 は動かせない」と読まないために）。

**2026-12-29 に足した（issue 21960）—— 設計の問い（分岐 (1)）に当たる、決める側の文を 1 か所に並べる。** この節は「答えは外から来る」と書いたまま、他の本文について既に述べられた 4 つの文を挙げていなかった。どれも ACD を読んだ文ではない。

| 誰が・いつ・何について | 文 | ACD-1.4 への当たり方 |
|---|---|---|
| Pamela Chestek 氏 2025-10-16（PUWL・`license-discuss`） | [*"Which is it, a dedication to the public domain or a license? You can't have it both ways."*](rounds/2025-10-license-discuss-puwl-chestek-chatgpt-statement-observed.txt#L26-L27) | **不利・いちばん直に当たる。** 分岐 (1) を否と答える向き。同じ通が挙げた矛盾は、全部手放すと言いながら条件や終了を残すことで、1.4 は許しを終わらせない（§10.4）が、残す物は在る（反論の地図 O10） |
| Bruce Perens 氏 2018-05-04（NOSA 2.0・`license-review`・委員） | [*"Attorneys have opinions but courts have not ruled. So, I can't say that the license will behave as intended in court."*](rounds/2018-05-license-review-nosa-resolution-perens-imprimatur-observed.txt#L78-L80) | **不利。** 裁判所の判断が無いことを、勧めない理由にした。対象は公有の素材を契約で縛る説で、並びそのものではない |
| Pamela Chestek 氏 2020-05-17（Unlicense・`license-review`） | [*"the legal effect of the abandonment is that there is no copyright"*](rounds/2020-05-to-06-license-review-unlicense-attorneys-cleared-observed.txt#L121-L122) | **読み B の側。** 米国法で放棄と扱われた場合、という前置きが付く。1.1 が落とした 1.0 の文（「依拠し続けられる」）は、この文と合わなかった。1.4 の §4.4 は独立に付与することだけを述べ、この文とぶつからない |
| 同じ通 | [*"This one appears to me to be within an acceptable range of ambiguity."*](rounds/2020-05-to-06-license-review-unlicense-attorneys-cleared-observed.txt#L128) | **有利・ただし割り引く。** 直後に、広く使われているものには新しいものより余地を与える（[*"more latitude to licenses in widespread use than new ones"*](rounds/2020-05-to-06-license-review-unlicense-attorneys-cleared-observed.txt#L129)）と書いた。ACD は新しく、出す版の 1.4 を適用している所はいま無いので、その余地は無い |

**読み**: 起草の側を閉じた判断（E11）は 2020 年の文と合う。設計の側は、2020 年と 2025 年の同じ人の文が逆を向いて見える。2020 年は広く使われていた本文、2025 年は手放すと言いながら条件を残した本文についての文である。1.4 は広く使われておらず、条件は残さないが、残す物は在る。どちらに寄せて読まれるかは分からない。

**外部確認**: **必要（定義上）。**

---

## B7 —— §8.4 の特許射程。**B10 と一方向に結ばれており、独立には動かせない**

**なぜ承認上の問題か（事実）**: McCoy Smith 氏が別の提出について
*"it is an issue as to whether a license of this scope would gain significant uptake
at least from patent holders"* と述べている（`license-review` 2025-05-14・ModelGo 2.0 の審査・*"personal capacity not as Board member"*・#107）。
**同じ文の前半は *"I don't think that's an OSD violation, but"* で、承認の障害とは述べていない。** 論じているのは、特許の主張による終了条項が Derivative Works にまで及ぶ広さで、終了条項を狭く書く理由の 1 つとして、特許保有者が *"an open-ended patent license to downstream licensees"* を与えたがらないという懸念を挙げている。
**ACD-1.0 の §8.4 は、Computational Use と、そこから生じる model / parameter set / weight /
embedding / output にまで特許許諾を及ぼす。** ACD に終了条項は無いので、終了条項の広さへの指摘はそのままは当たらない。開放的な特許許諾への懸念を §8.2 と §8.4 に当てるのは、我々の読みである。

**そして uptake は我々が既に落ちている基準である**（B2・採用 1 件）。
**gap を担う条項が、採用を下げる条項でもある** ——これが B7 の実体である。

**条文から確定すること（読んで確かめた）**

1. **費用を負うのは、特許請求項を所有または支配する採用者と、別段を述べずに寄与した貢献者だけである**（2026-11-06 訂正: 貢献者を足した・§2.6・`gap-measurements.md` §1.136）。§8.5 が *"reach only patent claims the
   Dedicator owns or controls"* と限っているので、**特許請求項を所有も支配もしない採用者は何も手放さない。**
   uptake への影響は**採用者全体ではなく、特許保有者という部分集合**に限られる。
2. **報復条項で緩和する道は、構造上ふさがっている。** §8.2 は報復条項の不在を
   *"deliberate"* と明言する（1.0 の語。1.4 の §8.2 は、不在は方針でなく構造から従うと述べる）。**報復条項は条件であり、§10.1（条件の不在）と §4.3 に正面から反する。**
   ACD-1.0 の中核主張は「何も課さない」ことなので、**uptake のために条件を足すのは、
   主張そのものを捨てることになる。**
3. **opt-out で緩和する道もふさがっている。** Dedicator 自身の留保・オプトアウトは §6.2 が
   *"makes no Reservation … and expressly declines to make one"* と否定した当のものである。
4. **したがって残る調整は「射程を狭める」しかない。** ところが §8.4 は
   **gap 3 件のうちの 1 件そのもの**である（`ACD-1.1-CHANGELIST.md` §2.6 の測定で 583 語の §8）。
   **狭めれば B10（新規性の根拠が残っているか・最高位）が縮む。**

**結論: B7 は独立の項目ではなく、B10 との一方向の取引である。**
**uptake を上げる方向の変更は、例外なく gap を削る。** **（2026-11-04 訂正: 「例外なく」は言い過ぎだった。1.4 の §8.4 の限定は無関係な請求項を外して B7 の費用を減らしたが、§8.4 + §8.2 の組み合わせは残る。ただし「Work が教える特徴」の部分は残るので、説明文書に ACD を付けた特許権者の費用は新しく明記した —— `faq.md` A32。）** B1 + B2 が 1 文で結ばれていたのと同じく、
**B7 と B10 も切り離して扱ってはならない。**

**変更によって失うもの / 残る gap**: 上記のとおり、**失うのは gap そのもの**であり、
**残るのは「特許保有者の採用が薄い」という不利な事実**（#107）である。**どちらも消せない。**

**副作用・新たな反論**: §8.4 を残す判断を明文化すると、
「**採用されないと知りながら残した**」と読まれうる。**それは正しい要約である** ——
我々は uptake より gap を選んでいる。**その選択自体を隠さずに書く。**

**外部確認**: 不要（判断は一次資料と条文から出る）。**status: 取引として記録済み・変更しない。**

**2026-09-10 追記（外部の一次資料）**: `license-review` は 2026-09 に**終了トリガーの境界**を
論じている（Fontana 氏「著作権に何か特別なものがあるのか、特許にあるのか」／Gay 氏「価格の存在と、
その価格が自由と整合するかは別の問い」）。**§8.2 の下では Dedicator はどの種類の主張を理由にしても許諾を終了させられないので、この論争に
乗る面が無い**（`review-venue.md` §1.69）。**ただし「係争域の外」は有利にも不利にも読める** ——
**争点を持たないことは、審査者が労力を割く理由も持たないことでありうる。**

**2026-09-10 追記（同じ敵対的読解から）**: **§8.4 の *"resulting from that use"* には程度の限定が無い。**
巨大なコーパスに本著作物を**極少量混ぜて学習したモデル**も「その使用から生じた」と主張しうる読みを
条文が誘う（`errata.md` **E15**・**裁判所がそこまで読むかは分からない。述べているのは条文が誘う読み**）。
**これは B7 の取引をさらに鋭くする** ——閾値を入れれば特許保有者の懸念（#107）に応えられるが、
**その閾値こそが gap の一部**であり、B10 を縮める。

---

### 🔴 2026-09-14 追記 —— §15.1 が B7 を増幅する（外部レビューで初めて指摘された）

**`ACD-1.1.txt` §15.1 はこう述べる**:

> *"This Dedication is to be construed so as to give the **widest permission and the least
> obligation** that its words allow. Where a provision is capable of more than one reading,
> **the reading that grants more to You prevails**."*

**⚠ 2026-09-14 に、この節の前提を同日中に訂正した。** 初版はここで
**「この解釈規則はドシエで一度も分析されていなかった」**と述べ、根拠に
**「`widest permission` の語が `LICENSES/` の全 .md で出現 0」**を挙げていた。**どちらも誤りである。**
**想定問答 clauses 分冊の Q22 が §15.1 を正面から扱っている**（*「最も広く読め ——当事者が裁判所に
読み方を指示できるのか」*）。**文字列の出現数を、被覆の主張として報告した** ——
**#87 が「名称一致は下限であって全数調査ではない」と書いた当の誤りを、別の対象で繰り返した。**

**訂正で変わらないもの（併記する）**: **Q22 が扱っているのは*執行可能性*である**
（当事者は裁判所に読み方を指示できるのか / §5.2(c) の covenant がそれを実効化する）。
**Q22 は、この規則が*どちらの向きに*効くかを扱っていない。**
**下の B7 との連結は、いまも新しい。**

**なぜ B7 に効くか。** B7 は「§8.4 の特許射程が広く、特許を持つ採用者の uptake を下げる」ことである。
**§15.1 は、その射程が曖昧なとき、曖昧さを*採用者に不利な側*へ解決する** ——
**"You" に多くを与える読みが勝つのだから、Dedicator（＝採用者）の特許許諾は広い方に倒れる。**
**つまり §8.4 の不確実性は、§15.1 によって「どちらに転ぶか分からない」ではなく
「広い方に転ぶ」になる。**

**これは B7 の重みを上げる。** 特許を持つ組織が ACD を採用するかを検討するとき、
**§8.4 の境界が不明なこと**（外部レビューが挙げた 6 つの境界事例・`discussion-log.md` ラウンド 0 #3）
**と §15.1 の解釈規則は、掛け算になる。**

**⚠ 逆側（同じ重さで書く）。** **§15.1 は削れない、あるいは削るべきでない。**
(a) **利用者保護そのものである** ——本 instrument の目的は「条件ゼロ」で、
曖昧さが利用者不利に解決される instrument はその目的を裏切る。
(b) **OSD 適合の側では有利に働く** ——承認基準の 1 つは「曖昧さが実質的な効果を持たないこと」で、
**§15.1 は「曖昧なら広い方」と決めることで、曖昧さが*権利を狭める*方向へ効くのを封じている。**
(c) **したがって §15.1 は B7 と B10 の取引の一部である** ——B7 を下げるために §15.1 を弱めると、
**曖昧さが利用者不利に働きうる instrument になり、gap 主張（条件ゼロ）そのものが弱くなる。**

**結論: §15.1 は変えない。変えるべきは §8.4 の境界の説明可能性のほうである**
（**条文ではなく提出資料で** ——E6 / E15 で「狭めない」と決めた判断は維持する）。
**本節はその判断を変えないが、「なぜ B7 が思ったより重いか」の理由を 1 つ増やす。**

**2026-12-04（`review-readings-8.md` §1.524・寄与者の側の費用・限りつき）**: 寄与者が予め見積もれる形の材料が在る。Pamela Chestek 氏（MGB 1.0 の審査・委員長の任期の内だが署名は個人の立場）[*"The OSI will accept a patent grant that is limited to only the claims that are necessarily infringed by the patentee's contribution (alone or in combination with the preexisting software) and temporally limited to only what was granted at the time of the contribution."*](rounds/2025-02-license-review-mgb-chestek-combination-temporal-limit-observed.txt#L87-L90)。承認済みの Apache-2.0 §3 は組み合わせの相手を提出された先の Work で名指し、BSD+Patent は審査の中で「加えた時点」で決める本文を出した（§1.524 の表）。1.5 の 2.3(a) は組み合わせの時点を名指さず、門の 2 席が寄与者と雇用主が多く与えることとして挙げた（errata E99）。1.6 草案は 2026-12-04 に、その素材を「寄与が最初に取り込まれた時、取り込まれなければ提出の時」のものと読む 1 文を 2.3 の末に足した（T175・議題 74・errata E99 を草案で閉じた）。これで寄与を出す側（寄与者と、提出を許した雇用主）が費用を予め見積もれる —— この節の uptake の懸念のうち、寄与者の側の分が下がる（1.6 は草案で、凍結した 1.5 は変わらない）。**逆側**: (1) 個人の立場の文で、「受け入れる」形の例であり、より広い許諾を退ける文でも承認の条件でもない（より広い許諾は OSD が求めるより気前がよい側・`gap-measurements.md` §1.154）。(2) 時点を限ると受け手の守りは 1.5 より狭まる（1.4 の §8.1 よりは広い）。(3) この節の本体 —— §8.4 の射程が特許を持つ採用者の uptake を下げる —— は、寄与者の側の限定では変わらない。

**2026-12-23（`review-readings-13.md` §1.594・§1.595・採掘・両側）**: 特許を持つ者が測れない危険は、受け取らない理由になる、と承認されたライセンスの起草者が書いた。Lawrence Rosen 氏（2004-03-24・署名は [*"General counsel, Open Source Initiative"*](rounds/2004-03-license-discuss-osl-afl-21-section-10-rosen-patent-termination-narrowed-observed.txt#L118-L118)）は、OSL/AFL 2.0 の特許の終了の条について [*"That risk cannot easily be measured."*](rounds/2004-03-license-discuss-osl-afl-21-section-10-rosen-patent-termination-narrowed-observed.txt#L30-L30)、特許を持つ会社の言い分として（原文は *"those companies say"*）[*"given the uncertainty of the risk, not to accept this software under such licenses in the first place"*](rounds/2004-03-license-discuss-osl-afl-21-section-10-rosen-patent-termination-narrowed-observed.txt#L71-L72) と書き、2.1 で終了を狭めた。ACD-1.4 §10.4 は *"No permission granted by this Dedication terminates under it, for any reason."* と書くので、この危険は ACD を受け取る側には初めから無い。同じ理屈は、ACD では渡す側に当たる（我々の類推）: 特許を持つ Dedicator は、§8.4 がどの請求項に届くかを適用の前に測れなければ、適用しない。1.4 §8.4 は届きを *"results, in whole or in part, from the content of the Work"* の特徴に限るので、測る対象は自分の Work の内容である。**出した側だけの損は、不承認の理由か**: Bruce Perens 氏は ESA-PL について 2 度、[*"It's not reason to disapprove of the license, it's just weaker than license users might realize."*](rounds/2018-03-license-review-esa-pl-strong-perens-not-reason-to-disapprove-observed.txt#L42-L43)（2018-03-02）、[*"more harmful to ESA than otherwise. I don't have a really good reason to keep ESA from shooting themselves in the foot, and perhaps OSI doesn't have one either."*](rounds/2019-10-license-review-esa-pl-weak-perens-submitter-loath-to-fix-observed.txt#L23-L25)（2019-10-29）と書いた。B7 の費用（§8.4 の届き）は Dedicator が負うので、この型に当たる。**逆側**: Rosen 氏の文は受け取る側の危険についてで、渡す側の届きは論じていない。B7 が減るとも増えるとも、この文からは出ない（§1.594 の逆側 2）。Perens 氏の 2 通は個人の見方で、OSI の役の署名は無い（2019 年の通の署名は *Partner, OSS.Capital*）。2019 年の通は、引いた文の前で、本文に明らかな問題が在ると述べ、[*"the submitter has been loath to go back to the lawyers to fix them"*](rounds/2019-10-license-review-esa-pl-weak-perens-submitter-loath-to-fix-observed.txt#L22-L23) と提出者を批判している。引いた文の主語は、その問題の多く（*"most of them seem to be"*）である。ESA-PL の審査はその時止まっていて、出した側だけの損でも直さなければ進まない、とも読める（§1.595 の逆側 5）。**2026-12-24 追記（§1.598）**: 同じ Rosen 氏は 2004-09-28 に、広い特許の終了の条を外した理由を [*"Because big companies that own patents refused to accept software under such"*](rounds/2004-09-license-discuss-rosen-patent-holders-define-scope-of-risk-observed.txt#L23-L23)（a license）と書き、直した条は [*"they can define the scope of the risk to their patent portfolios"*](rounds/2004-09-license-discuss-rosen-patent-holders-define-scope-of-risk-observed.txt#L32-L32) ので受け入れられる、とした。2004-03-24 の文と同じ線である。逆側も同じ（受け取る側の話で、渡す側の届きは論じていない）。

### 2026-12-22 —— B10 に足した材料（§1.566・register の行から移した）

**2026-12-22（`review-readings-10.md` §1.566・採掘・両側）**: AGPLv3 with NonCommercial Exception の会話（`license-discuss` 2026-08）で、Chestek 氏 2026-08-05 は [*"it's an unresolved question, discussed at length with respect to the SSPL, whether trying to extend rights arising from copyright to non-copyright areas is appropriate for open source licenses."*](rounds/2026-08-license-discuss-agplv3-noncommercial-exception-discussion-observed.txt#L694-L697) と書いた。問うのは著作権の外へ伸ばす**条件**で、条件を課さない ACD には直に当たらない。ただ、1.4 の §8.4 の特許の許諾がモデルとその出力へ伸びることを、審査者が同じ「著作権の外への伸び」の箱に入れて読む余地はある（上の「モデルと出力への伸び」と同じ所）。Perens 氏 2026-08-06 は、集団を条件から解く区別について [*"we have had 30 years of Open Source without even much (if any) discussion of a need for it, so I doubt it's necessary."*](rounds/2026-08-license-discuss-agplv3-noncommercial-exception-discussion-observed.txt#L803-L807) と書いた。必要が議論されてこなかったことで新しい形を量る物差しで、B10 の問い（残る gap が新しいライセンスに足りるか）と同じ型である。**逆側**: どちらも NonCommercial の例外についての文で、ACD を論じたものではない。Chestek 氏は「未解決の問い」と書き、伸びを退けるとは述べていない。ただし次の文で、AGPL を [*"an example of trying to avoid overreach"*](rounds/2026-08-license-discuss-agplv3-noncommercial-exception-discussion-observed.txt#L697-L698) と呼び、結びでは [*"So conceptually you are probably ok under the OSD (except for the undecided question about overextension)"*](rounds/2026-08-license-discuss-agplv3-noncommercial-exception-discussion-observed.txt#L709-L710) と、この点を見立てから除いた（同じ文は *"but there are other traps you also have to also look out for"* と続く）。

### 2026-12-23 —— B10 に足した材料（§1.597・`review-readings-13.md` の反映）

**2026-12-23（`review-readings-13.md` §1.597・両側）**: 条件で許諾を失わせる条への反対が、OSD の条を名指さずに立った前例が在る。Richard Fontana 氏（2017-04-06・通に役の記載なし）は ESA-PL の 7 条 b（第三者の権利の侵害を知った利用者は使用をやめよ、という条）を [*"the first instance I can recall seeing of a putative open source license attempting to police third-party infringement."*](rounds/2017-04-license-review-esa-pl-fontana-berkus-losing-licence-over-third-party-infringement-observed.txt#L33-L35) と呼び、「OSD のどの条に反するか」という返しを自分で先に置いたうえで、[*"if you can lose your license on the pretext that by exercising the open source license grants you failed to cease some form of third-party infringement, then the open source license grant (and therefore everything the OSD is supposed to guarantee) is sort of meaningless."*](rounds/2017-04-license-review-esa-pl-fontana-berkus-losing-licence-over-third-party-infringement-observed.txt#L44-L48) と答えた。同じ日に Josh Berkus 氏は [*"I personally see 7b as a violation of the OSD, although it would take some argument about which specific clause it violates (I'm thinking 1, 6 or 9)."*](rounds/2017-04-license-review-esa-pl-fontana-berkus-losing-licence-over-third-party-infringement-observed.txt#L101-L103) と書いた。ACD-1.4 §10.4 は *"No permission granted by this Dedication terminates under it, for any reason."* と書き、Work について条件を 1 つも付けないので、利用者が許諾を失う場面が本文の上に無い —— B10 の「条件も終了の条も無い許諾」の側の有利な材料である。**逆側**: (1) 2 通は提出への指摘で帰結ではなく、7 条 b がその後どう扱われたかはこの 2 通から分からない（§1.597 の逆側 1）。(2) Fontana 氏の文は、利用者に義務を課して許諾を失わせる条に向けたもので、「条件が無ければ承認される」とは言っていない。ACD の条件の無さは OSD 5・6 の側では有利でも、B7（特許を持つ採用者の費用）の側では費用になる（§1.597 の逆側 2）。(3) 同じ読み方は ACD の不利にも向く —— 決める側は OSD の条への当てはめより先に許諾が実質的に保証されるかを問うことがあるので、ACD への指摘に「OSD のどの条に反するか」と返しても答えにならない（§1.597 の読み (2)。想定問答への反映は別の便）。

## B11 —— SPDX 未登録と REUSE 命名。**開示は行き渡っている。動かさない理由の方が重い**

**測定（2026-09-10）**

| 面 | 実態 |
|---|---|
| per-file の `SPDX-License-Identifier` ヘッダ | **0 件**（#106 が記録した当のもの）|
| `LICENSE` の宣言 | `SPDX-License-Identifier: ACD-1.0` —— **これは今日時点で解決しない式である**（SPDX 未登録の licence は `LicenseRef-` を要する）|
| 適合形の開示 | **5 面以上に在る** —— `LICENSE` 本文 / `llms.txt` / `llms_well-known.txt` / `llms-full.txt` / `submission.md` の 2 箇所 / FAQ / **`errata.md` E1**（1.0 の §16.1 が指示した通知の書き方そのものが非適合だったと自分で記録している —— 1.4 の §16.1 は LicenseRef を併記する）|
| REUSE 適合 | **`REUSE.toml` も `.reuse/` も無い** |

**やらないと決めたこと、と理由**

1. **`LICENSES/ACD-1.0.txt` を `LicenseRef-ACD-1.0.txt` へ改名しない。**
   **提出パケットと公開面が指している URL がその path であり、審査中に動かすと
   「審査者が読んでいるテキスト」の所在が変わる。** 凍結が守っているのは中身だけでなく**所在**でもある。
2. ~~**`REUSE.toml` だけを足すこともしない。**~~ **この判断は後に覆した** —— `REUSE.toml` は
   #106 を潰すために追加済み（`bad599f6`）で、**file 単位の沈黙は閉じた**（2026-09-24 に `reuse` 6.2.0 で
   実測: `LICENSES/` を本文 2 本だけにしたコピーで **614 / 614 file に著作権とライセンスの情報が付く**）。
   **適合はしない**という予測は正しかったが、理由は予測より多かった —— 下の「消えないこと」。
3. **per-file ヘッダを全ファイルへ入れることもしない。** shipped JS / CSS / HTML の
   バイト変更は AIO digest 連鎖と screenshot 面に波及し、**B14 で発信が止まっている今、
   審査に効かない変更に非破壊性の予算を使うことになる。**

**承認で消えること / 消えないこと**

- **消える**: 識別子の非適合（`ACD-1.0` が List に載れば `LicenseRef-` は不要）と、
  それに伴う REUSE の命名要件。
- **消えない（2026-09-24 に `reuse lint` 6.2.0 を実際に走らせて確定）**:
  - **`LICENSES/` がライセンス本文の置き場ではなくドシエの置き場になっていること。** REUSE は
    `LICENSES/` の全 file をライセンス本文として読むので、本リポジトリでは本文 2 本以外の 85 file
    （ドシエ・記述子・`spdx.xml`・草案・`rounds/`）から識別子を作ろうとし、**評価に入る前に CRITICAL で
    停止する**（`LICENSES/README.md` と `LICENSES/rounds/README.md` が同じ識別子 `README` になるため）。
    **承認とは無関係である。**
  - **散文や正規表現の中の `SPDX-License-Identifier:` という文字列**が REUSE にタグとして読まれ、
    無効な式として 11 件報告される（Check のソースと文書）。これも承認と無関係。
  - ~~#106 の per-file 沈黙~~ —— **`REUSE.toml` で閉じた**（上の 2）。
  - **閉じ方の選択肢は分かっているが、どれも費用がある**: ドシエを `LICENSES/` の外へ移すと、
    提出パケットと公開面が指す path が審査中に動く（上の 1 と同じ理由）。散文中のタグは
    `REUSE-IgnoreStart` / `REUSE-IgnoreEnd` で囲めるが、Check のソースを含む十数 file に手が入る。
    **どちらも今は行わず、「承認されれば REUSE に適合する」とは言わない**ことだけを正す。

**解消したときに失うもの（2026-09-13・逆から読む）**

**上の 3 項は「なぜ動かさないか」だけを述べており、動かさない側の費用を書いていなかった。**
**未登録が毎日課している費用は実在する** —— **E1**（推奨 notice が指示する
`SPDX-License-Identifier: ACD-1.0` は、未登録の識別子としては非適合で、
適合形は `LicenseRef-`）は**登録されるまで消えない**。つまり
**本文が読み手に不正確なことを指示している状態が続く**（errata で「最高」と格付けした当の項目）。
**採用者が SPDX ツールチェーンを使うほど、この不一致に当たる確率は上がる** ——
そして **B2（採用の少なさ）を解消しようとするほど、E1 の露出は増える。**

**それでも動かさない理由は変わらない**（審査中にテキストの*所在*を動かさない）が、
**「費用ゼロで待っている」のではなく「費用を承知で待っている」と書くのが正確である。**

**外部確認**: 不要。**status: 開示済み・意図的に未実施（理由は上記）。**

---


**2026-11-15 に足した —— 承認の対象は本文で、識別子は SPDX が別に割り当てる。** Richard Fontana 氏 2024-08-09（`license-discuss`・"Not speaking for the OSI" と断ったうえで）[*"OSI does not approve, or up till now hasn't approved, SPDX identifiers as such, but rather the actual licenses they refer to"*](rounds/2024-08-license-discuss-gplv2-spdx-fontana-observed.txt#L30-L32)（`review-readings-2.md` §1.231・portfolio-2f）。ACD の §16.1 と §16.2 は識別子 `ACD-1.4` を本文の中で先に名指し、一覧に載るまでは `LicenseRef-ACD-1.4` と書く。SPDX が別の識別子を割り当てれば、本文の名指しと一覧が食い違う —— 版を確定する前に SPDX に識別子を確かめられないので、この費用は承認の後に残りうる。**有利な先例**: 承認された CAL-1.0 の本文は *"SPDX-License-Identifier: CAL-1.0"* を適用の印として条文で名指し、審査でこの名指しへの異議は見つからなかった（委員会報告 2020-02-09 の Exhibit A・同節）。**逆側**: CAL の 2 つ目の札（例外つきの形）が SPDX の一覧の識別子と一致するかは確かめていない（SPDX の一覧の外部取得はこの session では許されていない）。

**2026-11-16 に足した —— SPDX への提出で、略称の混同を避けるために提案の識別子が変えられたことがある（B6 の段。原文の主語は *"the team"* で、SPDX の側か提出者の側かは書かれていない）。** VM (Vicky) Brasseur 氏 2020-12-27（`license-review`・OIN License）*"The license was also submitted to SPDX for inclusion in its list. Earlier today the team changed the proposed license identifier to avoid potential confusion with Open Invention Network"*。ACD の識別子（ACD-1.x）は SPDX の一覧で空いているが、SPDX に出すときに略称の重なりが同じように問われうる。**逆側**: その件は同じ分野の組織との重なりで、ACD について同じ点が挙がった記録は無い。

**2026-12-21 に足した（`review-readings-9.md` §1.545 項 4）—— SPDX と OSI の手続きは並行しうる。** Brasseur 氏 2020-08-25（`license-discuss`・opensource.org のアドレス）[*"Though the two processes can work in parallel"*](rounds/2020-08-license-discuss-license-review-process-brasseur-spdx-parallel-observed.txt#L44-L44)。B11（SPDX に出していない）の順序について、決める側の 1 人が並行を認めた記録（有利）。**逆側**: 直前の文は [*"A license sent to this list having an SPDX identifier in it would be a bit weird, but could imply a desired ID rather than an approved or faked one."*](rounds/2020-08-license-discuss-license-review-process-brasseur-spdx-parallel-observed.txt#L42-L44) と書く（少し奇妙だとしつつ、希望の ID を示すとも読めるとした） —— ACD-1.4 の 16.2 は `LicenseRef-ACD-1.4` と、SPDX に載る前提の識別子を名指すので、「載っていない識別子を本文が名乗る」と読まれうる（B11 の既知の論点と同じ筋）。

## B1 + B2 —— この 2 つは、リスト上では**別々ではなく 1 文で**争われている

> **🆕 2026-09-22 追記 —— B2 の板挟みを、Chestek 氏（委員・元委員長）自身が「Catch-22」と呼んでいた。**
>
> > *"Yes, the review process certainly creates a **Catch-22**. **We want to see licenses early to
> > correct them, but are less inclined to approve a license that doesn't have a track record.**"*
> > —— Pamela Chestek 氏・`license-review` 2026-08-26（OpenMDW 審査）。同じ人は 2019-06-04 に、使われていないことは欠点の証拠になりうると述べた（#289）。賛否の全体は `reviewer-positions.md` §1.140（#291・#294）。
>
> **この register は B2 を「解消可能・未実施（discoverability のみ制御可）」と書いてきたが、
> *その板挟みが OSI の側にも在り、Chestek 氏（委員・元委員長）がそう認めている* ことを記録していなかった。**
> **我々の側の困難としてだけ書いていた。**
>
> **⚠ 過大に読まない。** これは「実績が無くても承認する」ではない。
> **「早く見たいが、実績が無いと承認しにくい」という構造を、承認する側が認めた**だけである。
> **B2 の disposition は動かない。** 動くのは、**この板挟みが我々の失敗ではなく
> 手続きの性質である**という一点である。
>
> **⚠ 文脈**: これは steward が「本文を改訂しても、既に配布されたモデルは出荷時の文言のまま」
> と述べたことへの返信であり、**続けて Chestek 氏（委員・元委員長）は「steward の見解は契約解釈に関係しないかもしれない」
> とも述べている**（#124 と同じ論点）。**有利な半分だけを取らない。**

> **🆕 2026-12-21 追記 —— 2020-01-02 の同じ板挟み（`review-readings-10.md` §1.551 項 1）に、OSI の VP の署名を持つ人が同意し「採用を積む前に出す」順を勧めていた。**CAL（Cryptographic Autonomy License）の審査で、McCoy Smith 氏（決める側の名簿 DECIDERS に在る・2020 年の役はここでは書かない）が [*"I feel like that sets up a Catch 22: you aren?t supposed to submit it until it has been finalized and used"*](rounds/2019-04-license-review-cal-approval-observed-47of61.txt#L455)（? は写しの文字化け・§1.551 項 1）と書き、同じ日に Joshua R. Simmons 氏（前日の通の署名は [*"Josh Simmons, VP at Open Source Initiative"*](rounds/2019-04-license-review-cal-approval-observed-47of61.txt#L66)）が [*"I agree, this is definitely a bit of a Catch-22."*](rounds/2019-04-license-review-cal-approval-observed-47of61.txt#L472) と受けて [*"I for one would encourage people to submit licenses to LR as soon as they have a sound draft for review, rather than trying to build up adoption with the promise that the license in question is OSD conformant and will eventually be submitted to LR. (And I'd encourage people to engage LD even earlier.)"*](rounds/2019-04-license-review-cal-approval-observed-47of61.txt#L474-L478) と述べた（`review-readings-10.md` §1.563）。採用が 1 件のまま出す順は、少なくとも 1 人の当時の OSI の役員が勧めた順と同じ向きである。
>
> **⚠ 逆側（同じ重さで）**: (1) *"I for one"* は個人の勧めで、委員会や理事会の決定ではない。(2) 条件は *"a sound draft"* —— B1（法的レビューが無い）は、その条件を満たすかを我々が言えない所である。(3) 2026 年の Chestek 氏の *"less inclined to approve a license that doesn't have a track record"*（上）は、この勧めの後に書かれ、いまも残る。勧めは「早く出してよい」であって「実績が無くても承認する」ではない。(4) 同じ通は SSPL の出し方を *"antipattern"* と呼ぶ —— 採用を積んでから出す順を退けた文で、ACD の B2 を軽くする文ではない。**B2 の disposition は動かない。** 動くのは、出す順が、当時の OSI の役員 1 人の個人の勧めと食い違っていないという一点である。審査に加わる人の見方は揃っていない: 同じ CAL の会話で Richard Fontana 氏は 2020-01-04（`license-discuss`）に、逆の順がよいかもしれないと書いた（[*"Maybe it would be better for OSI to have the expectation that license review will only take place some months or years after a license is already in practical use."*](rounds/2019-04-license-review-cal-approval-observed-49of61.txt#L525-L527)）。

**分けて書かない理由**: ドシエは長らく「法的レビューが無い」(#5 / #79) と「採用が 1 件」(#2) を
別項目・別回答として持っていた。**リスト上では 1 文で結ばれている**（#113）——
Lukas Atkinson 氏・`license-review` 2021-02-14:

> the submission of this license makes a strong argument that **submitted licenses should have
> either received legal review or at least non-negligible use. This license has neither**

**ACD-1.0 はこの選言のどちらの枝も満たさない。** 同スレッドで McCoy Smith 氏は逃げ道を塞いでいる
（*"OSI approval is a mechanism that presents approved licenses to the community as having value as
a legal instrument"* ——これは **§4c を正面から指す**）。Josh Berkus 氏はより端的に、
テスト無しの PR に喩えて *"That's an automatic rejection in most OSS projects I know"* と述べた。

**事実 / 推論 / 予測を分ける**

| | |
|---|---|
| **事実** | 上記 3 発言はアーカイブに在る。ACD-1.0 は弁護士未読・採用 1 件 |
| **事実（逆向き・同じ重さで書く）** | Chestek 氏は PBZC 審査 (2024-12) で法的レビューについて *"we do not require review by a lawyer, only recommend it."* と書き、***"not a blocker"*** と明言し、Berkus 氏も 2025-05 に同趣旨（**3 例**・§1.52）|
| **⚠ その逆向きの、さらに逆向き（2026-09-11 に全数掃引で見つけた）** | **同じ PBZC スレッドの中で、Carlo Piana 氏が *"OSI **requires** prior review by a lawyer because there are things that a layman very likely cannot consider"* と述べている**（2024-12-18・ただし *"in his own capacity"* と自ら明記）。**つまり我々の「recommended, not a blocker」という土台は、同一スレッドの中で別の言葉と併存している。** disposition は変えない（委員長は委員会として述べている）が、**有利な 3 例だけを引いて不利な 1 例を落とせば、それは B1 についての記録ではなく B1 についての弁論になる。** 逐語と方法は `ACD-1.0.review-corpus.md` §1.67 R1 **2026-11-06 訂正: Piana 氏は同じ日に撤回していた** —— *"I stand corrected re: Pam's message on requiring legal review, bad choice of words on my side."* 2 か月間、この行は撤回された発言を立っているものとして扱っていた。 |
| **推論** | **手続き上は要件ではないが、結果としてほぼ必要** ——両立する。要件でないことは、無いまま通ることを意味しない |
| **予測（弱い・根拠を明記）** | 両枝を欠いたまま `license-review` へ出すと「撤回して助言を検討せよ」と言われうる。根拠は PBZC（2024-12・同日撤回）と 2024-09 の撤回勧奨の 2 例のみ |

### B1（法的レビュー）——「待ち」に分類してはならない

**register の表は B1 を「法律家確認待ち」と書いている。この語は誤解を招くので、ここで打ち消す。**
§1.52 が一次資料で示すとおり、**このリストの審査には無償で働く弁護士が加わっており**（審査者の全員が弁護士なのではない。Berkus 氏自身は 2025-02 の ModelGo の審査で *"I am not a lawyer"* と断って論評している）
（Piana 氏 *"who mostly do this job pro bono, as we are doing now"*・Berkus 氏 *"our volunteer
attorneys"*）、**提出することが、単独起草者の条文を弁護士が論評する場に置く経路である。**

> **⚠ 2026-10-03 是正（週次の矛盾点検・`against.md` #275）**: この段落は直前まで「弁護士の目を通す経路
> **そのもの**」と書いていた。§1.52 は 2026-09-28 に **#274** を受けて「弁護士が論評する場に置かれる」へ
> 狭められている（OSI President: *"OSI's Board does not give legal advice"*・得られるのは論評であって
> 助言ではなく、提出者に従う義務も無い）。**下の「帰結」は維持する**（提出が論評を得る経路であること
> は変わらない）が、**「提出すれば法的レビューを得たことになる」とは読まない。** さらに **#270** —— 我々が
> 依拠する唯一の献呈 + 許諾型の先例（Unlicense）は *"The lawyers who opined … agreed"* で通っており、
> **B1 の重さはこの節が書かれた時より上がっている。**

**帰結: B1 は「提出前に満たすべき前提条件」ではなく「提出の産物」である。**
弁護士を待って提出を遅らせるのは、**得られるはずのものを得ない**だけになる。（2026-11-07 追記: この段落は言い過ぎの側にある。委員長は *"not for workshopping a license, it is for a go/no-go on a license"*（2023・#298）と述べ、佐渡氏も 2026-03-14 に提出の前のレビューを求めた。提出は論評の場であって、レビューの代わりにならない。有利な側の新しい事実は、法律家の分析が 2007 年 12 月まで手順の要件で、そこで外れたことである（`review-rules.md` §1.141）。レビューの無い新規の提出で一覧に在るのは少なくとも 24 件中 1 件である（#297）。）
**AI がこれを解くことはできない。解く手続きは提出である。**

**副作用（自分で作りうる新たな反論）**: §4c を「法的レビューの代替」として提示すると、
McCoy 氏の上記発言に正面から当たる。**§4c は既にその危険を自分で塞いでいる** ——
*"None of these substitute for legal review. They report the results of the listed checks on the stated inputs.
They do not establish that every mechanically detectable defect is absent."* **この断りを落としてはならない。**

**2026-11-15 に足した（2 つ目）—— 承認済みのライセンスの取り下げを論じた 2013 年の会話で、法律家の関与について参加者の 2 人が両側を書いた。** "what would de-listing of licenses look like?"（`license-discuss` 2013-03・`review-readings-2.md` §1.234・portfolio-2f）。**有利な面**: Richard Fontana 氏 2013-03-07 *"you don't need to be, or to get, a lawyer to interpret the OSD (more precisely, lawyers and non-lawyers are equally competent to interpret the OSD)."* **不利な面**: Bruce Perens 氏は取り下げの候補に *"the "crayon" licenses, mostly, those written without legal counsel"* を挙げ、*"It isn't the least bit difficult to diagnose when no lawyer was involved in drafting a license."* と書いた —— Berkus 氏 2020（公有化・刑事責任を理由とする特定の反対論に法律家の裏付けを求めた。非法律家の分析を一律に排除する基準ではない・register B1 の 2026-12-01 訂正）・Piana 氏 2024（法律家の目の形跡を探す）・Chestek 氏 2026（この複雑さは専門家の起草が要る）と同じ側の文である。**逆側**: 会話は承認済みのものの取り下げについてで、承認の基準ではない。Fontana 氏の文は OSD の**解釈**についてで、本文の**起草**の質についてではない（Perens 氏の文はまさに起草の質を言っている）。会話の発端は、Fontana 氏自身が過去の承認を *"approved "in haste""* と書いたことだった。

**2026-11-15 に足した（3 つ目）—— 法律家でない作者のライセンスが承認され、OSI がそれを公表している。** 承認済みの Attribution Assurance License について、OSI のサイトは [*"The author, who is not an attorney, places this license template into the public domain"*](rounds/2020-03-license-discuss-aal-smith-non-attorney-author-observed.txt#L27-L27)（Smith 氏が転載した案内が公有に置くと述べた対象はテンプレートの文言である。PRIVARIA のソフトウェアそのものを公有に置いたとの証拠には使えない） と書いている（McCoy Smith 氏が `license-discuss` 2020-03 に引用・`review-readings-2.md` §1.239・portfolio-2f）。**逆側**: 古い時期の承認で、その後に決める側は法律家の目の形跡を探すようになった（上の Piana 氏 2024・Chestek 氏 2026）。同じ会話は AAL の廃止を論じていた。

**2026-11-15 に足した —— 法律家が起草した文書に、ACD の 3 つの条と同じ並びが在る（起草の先例・承認の先例ではない）。** Open Web Foundation Agreement 1.0 は、約束が後継者を縛ること（3.1.3）、倒産法 365(n) の目的で約束を許諾として扱うこと（3.1.4）、約束を迂回しないこと（6）を持ち、ACD の §2.8（承継）・§2.9（倒産で止まらない）・§5.1（訴えない約束）とほぼ同じ並びである（Lawrence Rosen 氏の `license-discuss` 2013-08-18 の引用・`review-readings-2.md` §1.227・portfolio-2f）。B1 に対して言えるのは「法律家の確認は無いが、同じ問題に法律家が出した答えの形をなぞっている」までである。**逆側**: OWFa は仕様への貢献のための合意で OSI が承認したライセンスではなく、3.1.4 の「約束を許諾として扱う」文を ACD は持たない（本文が法の分類を決める形を避けた・`QUESTIONS-FOR-COUNSEL.md` 問 8 の 2 つ目の問い）。形が似ていることは、効果が同じことの証拠ではない。

**2026-11-15 に足した —— OSD そのものも法律家の手を経ていない（`review-readings-3.md` §1.304）。** 当時の理事 Russell Nelson 氏 2001-09 *"Of course, a big problem with the OSD is that it talks about legal requirements, and yet was not touched by a lawyer before being cast into stone."* **逆側（同じ通）**: 同氏は続けて、大きく書き直すなら法律の経験のある人がすべきだと書いた。法律家の関与が無くてよい、の材料にはならない —— むしろ B1 の不利な側を補う。

**2026-11-15 に足した —— 承認は条項の有効性の意見ではない（`review-readings-6.md` §1.451・portfolio-9b）。** Lawrence Rosen 氏 2002-01-20 [*"The OSI board of directors approves licenses if they are consistent with the OSD. The board renders no opinion about the validity or enforceability of specific clauses in specific licenses."*](rounds/2002-01-license-discuss-ncsa-rosen-no-opinion-observed.txt#L39-L41)（メールの件名は NCSA だが、Rosen 氏がメール中ほどで触れた質問は AbiSource の商標条項についてだった（写しの L34）。件名だけで NCSA の商標条項への個別判断とは帰属できない） **両面**: B1（法律家の審査が無い）は承認の基準そのものではない、という読みを支える。同時に、承認されても、§3 や §4 が各国で有効だと理事会が述べたことにはならないので、有効性の問いは採用者の法律家に残る（B2 の費用）。

**2026-11-15 に足した —— 2013 年の承認の規則の 4 項目めに、ACD は出せるものが無い（`review-readings-2.md` §1.246・portfolio-2f）。** Luis Villa 氏が挙げた規則 *"4. Provide results of any legal analysis available"*（"Akshar License 1.0 Final Draft"・2013-05）。ACD に法律家の分析は無い。**逆側**: 規則は「available なら」と書き、無い場合を不承認の理由にはしていない。ただし 2024 年以後の決める側は法律家の目の形跡を探している（上の段）。

**2026-11-16 に足した —— 「法的に有効であること」を提出者が立証する（`review-readings-2.md` §1.253・portfolio-2f）。** Josh Berkus 氏 2013-11-07 は、新しいライセンスの提出者が理事会の過半に示すべきものを *"open source - legally valid - needed"* の 3 つとした。「法的に有効」は、法律家の審査が無い ACD には、本文の文と法律家への問い（`QUESTIONS-FOR-COUNSEL.md`）でしか答えられない。**逆側**: Berkus 氏個人の言い方で（この時に理事だった記録は手元に無い）、法律家の意見書を要件とする規則ではない（上の 2013 年の規則の「available なら」と同じ）。

**2026-11-16 に足した —— 承認された OSL の起草者は、読み手を法律家と置き、企業の弁護士の審査を経ていた（`review-readings-6.md` §1.456・portfolio-9b）。** Lawrence Rosen 氏 2002-11-06 [*"But the real reader of an open source license is another lawyer who is going to advise his client what that word means."*](rounds/2002-11-license-discuss-afl-osl-rosen-real-reader-observed.txt#L37-L39)、*"I'm using language from the Copyright Act on purpose."*、同じ通の追伸の後、承認を急ぐ理由を問われた答えの中で *"The license has been submitted to several companies' attorneys for review"*。ACD は "Covered Rights" などの自前の定義語で書かれ、弁護士の審査を経ていない。**逆側**: 同じ起草者は、承認は法的な祝福ではないとも書いた（`review-readings-6.md` §1.454）—— 法律家の起草は承認の要件ではない。

**2026-12-23 に足した —— 法の問いに提出の側の法務が答えないとき、委員会は without prejudice の不承認を勧め、理事会が承認した（2009・`review-readings-13.md` §1.592・採掘）。** Nelson 氏の 2009-11-11 の報告は、TVA Open Source License について [*"Commentators had questions, but legal staff unwillint to review"*](rounds/2009-11-license-review-committee-report-postgresql-not-generic-tva-legal-staff-observed.txt#L52-L52)（*unwillint* の綴りは原文のまま）と書き、[*"Recommend: no approval without prejudice"*](rounds/2009-11-license-review-committee-report-postgresql-not-generic-tva-legal-staff-observed.txt#L53-L53) と勧めた。理事会は同じ日に勧告を承認した（[*"The recommendations are approved unanimously."*](rounds/2026-12-23-osi-board-minutes-2009-11-11-snapshot.txt#L132-L132)）。**B1 に効く向き**: 審査者の法の問いに、法の検討で答えられない提出は、欠陥の指摘が無くても承認に進まなかった。ACD は独立した法的レビューを持たず、問いにはオーナーが自分の言葉で答える。**逆側**: 論点は政府の作品の著作権（17 USC 105）という特定の問いで、ACD の B1 と同じ型とは限らない（§1.592 の逆側 4）。*without prejudice* は出し直しを妨げない。いまとは違う手順の下の記録である。

**2026-12-24 に足した —— list に法律家が少ないことを、理事会の記録が自分で書いた（2012・`ACD-1.0.review-readings-14.md` §1.602・採掘）。** 2012-04-04 の議事録の New Business の段は、委員会の担当の Fogel 氏が対面の議題に挙げたい項目（license-review の構造についての懸念）として [*"We get a lot of feedback, often very useful, but the actual number of qualified lawyers chiming in is very small. If we had professional help, would the CC0 outcome have been the same?"*](rounds/2026-12-23-osi-board-minutes-2012-04-04-snapshot.txt#L123-L123) と書き、2010-02 の対面の行動の項には [*"Having a license committee of lawyers if needed"*](rounds/2026-12-23-osi-board-minutes-2010-02-27-f2f-snapshot.txt#L129-L129) が在る。**B1 に効く向き**: 提出すれば法律家の目が通る、とは言えない（#274 の Phipps 氏 2018 と同じ向き）。**逆側**: 2010 年と 2012 年の委員会についての文で、いまの委員会の構成はこの議事録からは出ない（§1.602 の逆側 6）。同じ 2010-02 の対面の議事録は [*"Ms. Cooper reported that it is very tough to get pro-bono lawyers even for the OSI."*](rounds/2026-12-23-osi-board-minutes-2010-02-27-f2f-snapshot.txt#L126-L126) とも記す（`ACD-1.0.review-readings-14.md` §1.605）。個人の steward が法律家の助けを得にくいことは、OSI 自身が知る難しさである。ただし、得にくいことは法的レビューを求めないことの理由にはならず、いまの頁は有無を書くよう求める（§1.605 の逆側 3）。2008-01-09 の委員会の報告には、字が法的に立つかを理由とする差し戻し（[*"Return to submitter for revision per discussion of legal validity."*](rounds/2026-12-24-osi-board-minutes-2008-01-09-snapshot.txt#L57-L57)）が在る（`ACD-1.0.review-readings-14.md` §1.606）。法的な妥当さの議論が、差し戻しの理由として議事録に記されたことがある。対象は THINGIEsthetic Permissive License で、同じ行はその前に *"Discussion of Unicode representations."* と記す。法的な妥当さの何が論じられたかは、議事録に無い。委員会の担当の Nelson 氏が同じ日に list へ出した報告（`rounds/2008-01-license-discuss-committee-report-nelson-boost-observed.txt`）が直すよう求めたのは、ライセンスの名前に使われた Unicode の文字である。

### B2（実使用 1 件）——**作れない。制御できるのは discoverability だけ**

**採用は捏造できない。** 存在しない採用を書けば、それは提出の失格事由であって弱点ではない
（`REVISION-PROTOCOL.md` の規律・オーナー確認済み事実の扱いと同じ）。
**時間と第三者の選択だけが動かす。**

**AI が制御できるのは「見つけられること」だけ**で、実施済みの梃子は 2 つ ——**(1) 2026-09-10 に英語の招待を README の先頭ブロックへ足した**（それまで「あなたの著作物にも使える」は**日本語にしかなく**、採用は日本語圏の外から来る必要がある。**招待と警告を同じブロックに置く** ——法的レビュー無し / OSI 未承認 / SPDX 未登録）、**(2)** 元の梃子は
**README に「誰でも自分の著作物に使える」を招待と警告を同じ文で置いたこと**（#85 の 1 面外側）。
**それ以上は、待つことと、テキストを正しくすること（＝ B3 / B10）に還元される。**

**なぜ B2 に「解消可能・未実施」と書いてあるか**: 採用は原理的に到達可能だからで、
**我々の作業で到達可能という意味ではない。** この区別を落とすと、次のセッションが
「まだやっていない作業」を探して見つからず、時間を使う。

**2026-11-11 に足した —— 承認の後にも、B2 の費用は形を変えて残る。** 2015 年の Apache の第三者ライセンス方針の議論で、利用者の組織は見慣れた組み合わせの外にある承認済みライセンスをパッケージごとに審査すると述べ、財団の側は受け入れの一覧を自分たちの決定だとした（`review-readings.md` §1.181・#322）。承認は受け入れの床を示すだけで、下流の一覧に ACD を載せない。**逆側**: ASF の現行の一覧は基準を OSD への適合に置き、Unlicense・0BSD・CC0 という献呈の型を既に受け入れている（WebFetch の要約・逐語ではない）。この注は B2 の「作れない」を変えない。承認の前に足りないのは採用者で、承認の後に残るのは各組織の審査である。

**2026-11-15 に足した —— 2026 年の委員は「使う」と並べて「使うと表明する」プロジェクトを訊いている。** Carlo Piana 氏 2026-04-17（`license-review`・ISC を基にしたライセンスへの最初の返信）[*"Also, is there any project actually using or signalling it will be using the license if/when approved?"*](rounds/2026-03-to-04-license-review-first-questions-observed.txt#L23-L23)（`review-readings-2.md` §1.222・portfolio-2f）。問いの形が「承認されたら使う」という**表明**を数えるので、承認の前に関心の表明を集めることは、問いにそのまま答える材料になる。窓口は `.github/ISSUE_TEMPLATE/acd-use.yml`（AI はこのフォームで投稿しない）で、実在のプロジェクトに尋ねるのはオーナーにしかできない。 2026-11-16 に、どの本文への表明かを選ぶ任意の欄を設けた（PR 3449・portfolio-50）。当時の選択肢は「いま確定している版 / 承認に出す版 / 未定」で、issue に残る相対的な表記だけでは特定の本文を識別できなかった。**2026-12-01 訂正**: 任意欄を具体的な識別子（例: `ACD-1.4`）や「未定」を書ける入力へ替えた。草案を指す場合は版とそのコピーへの固定リンクを求める。承認は 1 つの本文に付くので、出す版への関心として扱うには、表明が指す本文も確認する。空欄・未定・過去の相対的な表記は版未確認として残し、現在の適用版や提出対象へ自動で付け替えない。これは受け取り口の改善であり、実際の採用や表明が増えたという記録ではない。**逆側**: 同じ委員会の理由書は使用を承認の基準にしていない（MIT-0・Jam・2015-10-13 の報告・register B2）—— 委員が最初の返信で、元のライセンスとの差の次にこれを訊いたことは、規則と実際の問いの間のずれで、表明が集まらなくても規則の上では妨げにならない。表明は捏造できないことも上の段と同じである。 **同じ形の問いは 2018 年にも在った**: Bruce Perens 氏 2018-06-19（`license-review`・L0-R の審査）*"However, when I asked you to introduce me to someone who was interested in the license, no names were forthcoming. So, I have to believe this is only theoretical."*（`review-readings-2.md` §1.228・portfolio-2f）。関心を持つ人を名前で示せなければ「理論上のもの」と読まれる —— 表明の窓口（`acd-use.yml`）が集めるべきは、匿名の賛同ではなく、名前を出せる関心である。 同じ人は同じ年の 12 月に、承認を採用の代わりにする提出を名指した —— Bruce Perens 氏 2018-12-18（`license-review`・"Support for SSPL v2"）*"So, IMO the problem for some of the proposed licenses is not a lack of OSI's approval, but a lack of interest."*（`review-readings-2.md` §1.237）。採用が 1 件の ACD はこの型に読まれうる。同じ通の有利な面は *"everybody can run Open Source software for any purpose and should not have to hire a lawyer just to run it. Which seems to have a very broad buy-in."* で、ACD の §10.1 と §2.3 はまさにその形である。**逆側**: 文は SSPL の支持を巡るスレッドで Nigel T 氏に返したものである。Nigel T 氏は、SSPL は OSD に合わなさそうだと書き、非商用・学術限定のライセンスを open source と見ない扱いには同意しないと述べていた。文の直前の段落は教育目的限定のソフトウェアの話で、条件を課さない献呈に向けた言葉ではない。**逆側**: L0-R は使用に条件を課す型で、Perens 氏は 2018-06-19 の通でその条件が OSD #6 に反するとも書いた。ただし、同氏が同じ審査で 2017-11-13 に利用者の共同体を求めた理由の 1 つは list の負担で（[*"Theoretical licenses burden the folks on this list with work that may not have any practical outcome."*](rounds/2017-09-license-review-license-zero-reciprocal-observed-20of22.txt#L290-L291)）、使用に条件を課すかどうかによらず ACD にも当たりうる。

**2026-11-15 に足した（2 つ目）—— 承認の記録と、出してよいものの線は別である。** 委員長の Pamela Chestek 氏 2020-03-09（`license-discuss`・"What should fit in a FOSS license?"）は、演習として本物のライセンスの文を書いて出してみようかという問いに *"License-review is a burdensome process for the OSI and the list participants, so it should be limited to real licenses, not thought experiments. License-discuss is for thought experiments."* と答えた（`review-readings-2.md` §1.233・portfolio-2f）。register が引く Fontana 氏 2015 の「思考実験のライセンスも承認した」は承認の記録で、Chestek 氏の文は `license-review` に出してよいものの線である。**ACD は実際にこのリポジトリに適用されているので本物のライセンスだが、README と LICENSE がリポジトリを「実験」と呼ぶので、審査者が「演習としての提出」と読む入口がある**（`against.md` #161 の proof-of-concept と同じ根）。提出の材料は、ACD が何に適用されていて、誰が何のために使うかを、実験の語とは別に 1 文で言う必要がある。**逆側**: 「実験」はこのリポジトリの運営の名（PM が率いる AI オーケストレーションの実験）で、ライセンスが試作品だという意味ではない。ただし審査者がその区別を自分でするとは限らない。

**2026-11-15 に足した（3 つ目）—— 承認の後の廃止の議論で、使用の少なさも挙げられた。** Josh Berkus 氏は 2020-03-26（`license-discuss`）に AAL を承認の一覧から外すよう発議し、今の要件を満たさないこと（*"Both the badgeware requirements and the presumption of single authorship are prohibitive."*）を先に挙げ、広く使われていないことを添えた（*"Fortunately, the AAL is also not popular"*）。2020-03-30 の *"the license didn't have significant use anymore"* は、自分の前の発言を振り返った文である（`review-readings-2.md` §1.239）。承認は使用の代わりにならず、承認の後にも使用の問いは残る（上の 2026-11-11 の段と同じ線）。**逆側**: 廃止は承認済みの一覧の整理で、承認の可否の基準ではない。

**2026-11-15 に足した（5 つ目）—— 支持の無い版の見込みを、委員長が言葉にした（模擬委員会・portfolio-30）。** Pamela Chestek 氏 2020-12-28（`license-review`・当時の委員長・OIN License）*"It does not appear that anyone supports this version of the license, so the chances of it being approved appear quite slim."* 2024 年の OSPL の不承認の理由書も *"No reviewer was in favor of approving this license"* を最初に挙げた（`review-corpus.md`）。ACD は `license-discuss` で返信を得ていない。**逆側**: どちらの例も、OSD との衝突が別に指摘されていた提出である。支持が無いことだけを理由にした不承認は、まだ見つけていない。

**2026-11-15 に足した（4 つ目）—— 使われないライセンスは何のためにあるのか（`review-readings-4.md` §1.351・portfolio-50）。** 当時の license approval committee の委員長（2005-02 に第三者から OSI の新しい会長と呼ばれた）Russell Nelson 氏 2004-12-13 *"A "dead" license is one which is no longer used for any projects."*、2004-12-14 *"What purpose does a license serve if nobody uses it?"*（"pruning "dead" licenses"）。上の 2020 年の AAL の廃止の議論と同じ問いが、16 年前に、承認の委員長の言葉で在った。**逆側**: これは承認済みの一覧から外す提案の議論で、新しい提出の承認の基準ではない。採用者が 1 件の ACD にとっては、承認の後にもこの問いが残る、という読みになる。

**2026-11-15 に足した（6 つ目）—— 2003 年の委員長は、沈黙を賛否のどちらにも読まず、明示の言葉を求めた（`review-readings-3.md` §1.307）。** Russell Nelson 氏 2003-09-26 *"Maybe it's because it's obviously open source, but as committee members, I'd like to hear it explicitly from your mouths (or keyboards rather) to report back to the board."* その後、OSD に反する点は見えないとする返信が 3 通（John Cowan 氏・david presotto 氏・Ernie Prabhakar 氏）届き、Nelson 氏は 2003-10-10 に Prabhakar 氏への返信で、理事会に承認を勧めるつもりだと書いた。**逆側**: 短い修正 BSD 型の提出で、委員長が自ら中身を説明していた。長く新しい形の ACD に同じ運びは期待できない（上の Chestek 氏 2020）。

**2026-11-15 に足した（7 つ目）—— 「承認されたら使う」という表明を並べた提出も、使用を制限する条件で止まった（`review-readings.md` §1.174・portfolio-2f）。** Educational Community License の提出文（2004-06-07）は [*"Other universities and projects have indicated their interest in using the license if it receives OSI certification."*](rounds/2004-to-2009-license-lists-ecl-and-committee-report-december-2009-observed.txt#L109-L111)（提出者は必要なら機関からの書簡やメールを示せると申し出た。このメールは Sakai と OSPI を代表する提出者の説明で、関心を示した各機関から直接届いた表明ではない） と書いたが、当時の委員長 Russell Nelson 氏は 2004-08-30 に *"We don't approve licenses that put restrictions on use."* と返し、いったん止めた。ただし Nelson 氏は 2004-11-08 と 2004-12-27 の委員会報告では承認を勧め（*"Ernie and Rod both agreed it was compliant."*・`rounds/2004-license-discuss-committee-reports-observed.txt`）、2005-11-01 の通（`license-discuss`）では ECL 1.0 を承認済みのものとして扱った。理事会が 2007-06-06 に承認したのは前の版を置き換える版で（`rounds/2026-12-24-osi-board-minutes-2007-06-06-snapshot.txt`）、1.0 の承認の日は確かめていない。ACD には関心の表明そのものが無い（窓口は `.github/ISSUE_TEMPLATE/acd-use.yml`）。**逆側**: 表明は承認の十分条件ではなかった、という記録でもある。ECL を止めたのは使用の制限で、ACD はそれを持たない（§10.1）。

**2026-12-23 に足した —— 「他の人が使いうる例」は、OSI の 2023 年の告知と勧告に在り、いまの手順の頁には無い（`review-readings-13.md` §1.591・採掘）。** 作業部会の勧告（2023-01-26）は新しいライセンスの提出者に求める 4 項目に [*"Provide examples of others’ potential use of the license to demonstrate that it is not a license that is uniquely usable only by the license submitter."*](rounds/2026-12-23-osi-blog-2023-01-26-license-review-wg-recommendations-snapshot.txt#L40-L40) を置き、事務局長の告知（2023-09-26・*now live*）も有効になった変更として同じ項を挙げた。いまの手順の頁（Last modified 2024-03-13）は最初の 3 項（gap・compare・legal review）を逐語で持つが、この 4 項目を持たない。`ACD-1.0.submission-reference.md` §4b は出典をいまの頁から告知と勧告へ直し、答え（本文の形の証拠と使いうる人）は残した。**有利**: 例を出すことは、いまの頁の要件ではない。**逆側**: 告知は OSI 自身の文で、審査者が求めることはありうる（against-2 #349 の Fontana 氏 2019）。いまの頁から外れた理由はどの記録にも無く、作業部会の wiki はもう OSI の内容を返さない（`PEER-REVIEW-WATCH.md` §3.9a・2026-09-20）。頁を権威とすれば要件ではなく、告知を権威とすれば要件である。どちらかを我々は決められない（§1.591 の逆側 1）。B2 の数（利用者は本リポジトリ 1 件）は変わらない。

**2026-12-23 に足した（2 つ目）—— 2020 年の委員長は、増殖を抑える望みが適したライセンスの承認を妨げたかもしれないと書いた。救いは、使われているライセンスの側へ行った（`review-readings-13.md` §1.593・採掘）。** Pamela Chestek 氏（署名は *License Committee Chair*・2020-07-04・作業部会の設置の文）[*"a combination of factors, including a) how licenses are selected for review, b) the desire to ensure that approved licenses meet a minimum standard of quality, and c) a desire to discourage license proliferation, may have prevented some suitable licenses from obtaining OSI approval"*](rounds/2020-07-license-discuss-license-list-wg-creation-chestek-observed.txt#L19-L23)。作業部会の仕事の 1 つは [*"Reevaluating the criteria for approving licenses, potentially setting different standards for licenses in use versus new licenses"*](rounds/2020-07-license-discuss-license-list-wg-creation-chestek-observed.txt#L31-L32) で、2023 年の勧告に同じ句で残り、結果は Legacy（使われているライセンスの道）になった（§1.591）。**有利**: 増殖の懸念が行き過ぎうることを、委員長が自分の文で認めた。**不利**: 見直しが救ったのは使われているライセンスで、使用者が 1 件の新しいライセンスには届かない。**逆側**: この文は作業部会の任務を書いたもので、決定ではない。*may have* と留保している。ACD がその言う *suitable licenses* に当たるとは、どの記録も言っていない（§1.593 の逆側 2 と、establish しないこと）。

**2026-12-24 に足した —— 理事会は 2015 年に「審査で使用を見るべきか」を問い、決めなかった（`ACD-1.0.review-readings-14.md` §1.602・採掘）。** 2015-09-09 の議事録（eCos の legacy の承認の段）は、[*"Should the OSI include in their evaluations the status of the lciense, i.e. is it in use?"*](rounds/2026-12-23-osi-board-minutes-2015-09-09-snapshot.txt#L52-L52)（綴りは原文のまま）、[*"Ideally licenses submitted should be those actually under consideration for actual software."*](rounds/2026-12-23-osi-board-minutes-2015-09-09-snapshot.txt#L54-L54)、[*"Is there merit to putting unused licenses on probation?"*](rounds/2026-12-23-osi-board-minutes-2015-09-09-snapshot.txt#L55-L55) と書いた。同じ段に [*"Some concern was expressed about how such an approach might cultivate use of non-OSI approved licenses."*](rounds/2026-12-23-osi-board-minutes-2015-09-09-snapshot.txt#L53-L53) も在る。議決は無く、採掘が読んだ続く 5 回にも続きは無い。2023 年の勧告が新しいライセンスに求めたのは使用ではなく「他の人が使いうる例」だった（上の 12-23 の段・§1.591）。**B2 に効く向き**: 使用を審査に入れる案と、使われていないライセンスを保護観察に置く案は、理事会の机に載ったことがある。ACD の使用はこのリポジトリ 1 件である。**逆側**: 3 つの問いは、使われているライセンスを legacy で承認する段に在り、新しいライセンスの審査についての問いとは限らない。誰が立てた問いかも書かれていない。「未承認のライセンスの使用を育てる」は懸念として書かれただけで、それを理由に使用を要件から外した記録ではない（2007 年の委員会の報告は、使われていないことを却下の勧告の理由に書いた —— against-2 の 358 番）。

**2026-12-24 に足した（2 つ目）—— 会長は 2009 年に「支持の共同体を持ってから来てほしい」と書いた（`ACD-1.0.review-readings-14.md` §1.606・採掘）。** 2009-04-01 の会長の報告は [*"I think we should be more confident in telling people “come back when you have a community of support”. Clearly the EUPL was an example of a license that did have a strong community of support–the European Community."*](rounds/2026-12-24-osi-board-minutes-2009-04-01-snapshot.txt#L51-L51) と書く。使用と支持を審査に持ち込む向きの字で、会長の字としては、読んだ範囲（語で当てた頁）で最も早い。同じ向きの字は、それより前の委員会の報告（2007-10-10 の *lack of use* の勧告・`ACD-1.0.against-2.md` の 358 番）にも在る。ACD の利用者は 1 件（このリポジトリ）で、この文の言う共同体は無い。**逆側**: 1 人の考えとして書かれ、採決されていない。`ACD-1.0.board-decisions.md` の 8.9 の項が引く同じ頁の評は、成功しそうかを基準に使ってこなかったと書く。2023 年の勧告が新しいライセンスに求めたのは「他の人が使いうる例」だった（§1.591）。

**2026-12-24 に足した（3 つ目）—— 理事会の 2016 年の対面の議事録は、よく使われるライセンスの頁について、各ライセンスを「使うプロジェクトの一覧」を足すという行動の項を記した（`ACD-1.0.review-readings-14.md` §1.609・採掘）。** 2016-04 の対面の議事録は、よく使われるライセンスの頁について [*"What is our process for reviewing license categories?"*](rounds/2026-12-24-osi-board-minutes-2016-04-21-22-f2f-snapshot.txt#L251-L251) と問い、[*"ACTION: add list of projects that use each license"*](rounds/2026-12-24-osi-board-minutes-2016-04-21-22-f2f-snapshot.txt#L254-L254) と記す。承認済みのライセンスの頁に使用を示す、という向きの字である。**逆側**: 承認済みのライセンスの頁についての項で、審査の要件を述べた行ではない。その一覧が作られたかは、読んだ頁には無い（§1.609）。

**2026-12-24 に足した（4 つ目）—— 2013 年の担当は、分類を支える「客観的で再現できる人気の測り」を作ろうとした（`ACD-1.0.review-readings-14.md` §1.610・採掘）。** 2013-07-17 の議事録で、Licensing の担当の Villa 氏は [*"Objective license data: I have restarted the conversation with Dr. Daniel German about creating objective, replicable license popularity data to supplement the license categories"*](rounds/2026-12-24-osi-board-minutes-2013-07-17-snapshot.txt#L69-L69) と報告した。使われ方を測って示す、という向きの字が、2016 年の一覧より 3 年前に在る。**逆側**: 承認済みのライセンスの分類を補うための話で、審査の要件として書かれた行ではない。その測りができたかは、読んだ頁には無い（§1.610 の逆側 1）。

### 🔴 2026-09-13 追記 —— 理事会は B2 に、否決ではない帰結を用意している

**議事録という一次資料を初めて読んだ**（`ACD-1.0.board-decisions.md` §2 が分析・逐語は `rounds/`）。
**License Committee が理事会に、B2 そのものを問うている**（2025-07-18）:

> *"should the LC reject a license proposal that is **valid but is not in use anywhere**?"*

**理事会の答えは、否決ではなく第 3 の状態だった。**

> *"a license should be **rejected only if it violates the OSD**. But a license could stay in a status
> where it is **not approved** if it is **duplicative and not used by a project**."*

**この register は「承認 / 否決」の 2 値で書かれてきた。** B2 の行は
「解消可能・未実施（discoverability のみ制御可）」と述べるが、**その先に何が起きるかを書いていない。**
**答えは「否決される」ではなく「**決まらないまま留め置かれる**」である。**

**2026-11-16 に足した —— 5 年前の形（`review-readings-2.md` §1.259・portfolio-2f）。** Bradley M. Kuhn 氏 2020-01-04（`license-review`・CAL Beta 4）*"I think there has to be an option (in the general case, not only for this particular license) for the OSI to say "we don't know" indefinitely and encourage the drafting authority to begin using the new license without the OSI-approved label and see what happens."* 理事会の 2025 年の答えは、これを「重複かつ未使用」の場合に限った形と読める。**逆側**: Kuhn 氏の提案は一般の選択肢で、2025 年の答えは範囲が狭い。重複に当たらないが未使用のライセンスに第 3 の状態が使われるかは、記録から分からない。

**3 つの帰結が出る。**

**(1) B2 と #84（重複）は、別々の弱点ではなく 1 つの条件の 2 項である。**
理事会の文は *"duplicative **and** not used"* と**連言**で書いている。
**B1 + B2 がリスト上で 1 文で結ばれていた（この節の主題）のと、同じ形がもう 1 組ある。**
**片方だけ答えても条件は外れない。**

**(2) 時間の読みが変わる。** §1.72 の「決定までの中央値 101 日」は**決まった場合の所要**である。
**この帰結は、決まらないことが規則上ありうると述べている。**
**したがって「沈黙が続く」ことの説明に、moderation（B14）でも無関心でもない第 4 の候補が加わる**
——**制度がそう設計されている**。⚠ **これは我々の提出について観測された事実ではない**
（`license-review` に出していない）。**候補が 1 つ増えただけで、どれが当たるかは分からない。**

**(3) 打てる手は「答える」ではなく「知っていると示す」ことだけである。**
`comparison.md` §1 は #84 に答えている（「この類型に 1 件足す費用が低い」）が、
**それは「重複」への答えであって「重複 かつ 未使用」への答えではない。**
**後者は B2 で、B2 は AI には解けない**（採用の捏造は失格事由）。
**提出文で先に名指しする以上のことはできない** ——そして**その基準は公表されていない**ので
（`board-decisions.md` §3・理事会が公表を指示してから 14 か月）、**相手の文言に合わせて書くこともできない。** **⚠ 2026-11-07 訂正: process ページには無いが、委員会はリスト上で 1 度述べている。** Tiwaz への決定（2025-09-11）は、保留を解く条件を *"one or more projects begin using this license or express an interest in doing so"* と述べ、*"planned uses"* も数えている（`board-decisions.md` §2c）。**B2 の手は採用の実績だけではなく、実在のプロジェクトの関心の表明まで広がった。** 尋ねることはオーナーにでき、AI には作れない。「使われていない」も出典より不利に書いていた —— ACD は 1 つのプロジェクト（このリポジトリ）に適用されている。足りるかは決まっていない（Piana 氏 2026-06-19）。**同日に委員会の理由書も読んだ** —— MIT-0（2020）[*"this is not a basis for rejection that the OSI has applied in the past (and the OSI has historically approved newly drafted licenses not yet in use)"*](rounds/2020-08-04-license-review-mit0-committee-rationale-observed.txt#L51-L53)（委員会の理由書は、この案件で承認に対する実体的な異議が出なかったことも記した。新規性や条文への異議が残る案件と比べるときにはこの違いが効く）、Jam（2021）*"to date, OSI has not used the number of projects adopting a license as a factor"*。**使われていないことが単独で否決の理由になった記録は、読んだ範囲に無い**（`board-decisions.md` §2d）。逆側は Chestek 氏の 2026 年の *"less inclined"* で、上の Catch-22 の節に在る。

### この節が establish しないこと

- **どちらの枝も、この節では 1 ミリも解消していない。** 記録したのは**分類の誤り**
  （B1 を待ちに置いていたこと）と、**2 つが 1 文で結ばれているという事実**である。
- **逆向きの記録（"not a blocker"）を根拠に「大丈夫だ」と読んではならない。**
  同じアーカイブに、両枝欠如を理由に Board へ非承認を求めた実例がある。
  **有利な材料と不利な材料は、同じ場所に同じ重さで置く。**

---


### 2026-09-19 —— 委員長が名指しした害は「弁護士が居ないこと」ではなかった

**リストは我々の類型に名前を付けている。** Bruce Perens 氏の定義（`license-discuss` 2025-10-01）:
*"A **\"crayon license\"** is a license obviously produced by a **non-legal-professional**, which has
obvious faults that a legal professional would know to avoid."*

**我々は前半に当たる。後半に当たるかは、実際に faults があるかで決まる。**

**そして Licensing Committee 委員長は、CAL の審査でこう書いている**（`license-review` 2019-06-27）:

> *"**The high likelihood that the license would be interpreted in significantly different ways in
> different legal jurisdictions militates against its approval.** Although the CAL is not, by any
> means, a \"crayon\" license, **it has the potential for the same negative consequence, which is
> unpredictable interpretation**."*

**害は「非弁護士が書いたこと」ではなく「法域をまたいで解釈が割れること」である。**
**「クレヨン」はその代理指標であって、害そのものではない。**

**したがって B1 は 2 層に分かれる。**

| 層 | 動かせるか |
| :-- | :-- |
| 弁護士が読んだという**事実** | **動かせない**（class 1 のまま。提出が弁護士の目を通す経路であることも変わらない）|
| **解釈のばらつき** | **動かせる。** E19 / E20 / E21 / E23 / E24 はすべてこれをやっていた ——**名前が付いていなかっただけである** |

**⚠ そして label は致命傷ではない**: **CAL はこの発言の後に承認された**／
**承認済みの Unlicense も `license-discuss` で crayon と呼ばれている**（2024-04-05）／
**Perens 氏は承認済みの SIL Open Font License を deprecate 候補に挙げている**（2022-12-13）。

**⚠ 逆側**: **ACD は構造上その害の側にある** ——§3 / §4 / §5 は法域ごとに効き方が変わることを前提に
並置され、§3.3・§12.1・§15.2 は法域ごとの分岐そのものである（§12.2 はどの法域についても与えられる）。**「設計として引き受けている」ことは、
委員長の懸念に対する答えにならない。** 詳細は `ACD-1.0.review-labels.md` §1.98。

### 2026-09-19（同日・後半）—— 害を 2 つに割って測った。片方は数えられ、片方は B1 そのものだった

**上の 2 層化は「解釈のばらつきは動かせる」で終わっていた。動かす前に測った。**

**害は 2 つに割れる。**

| 半分 | 測れたか | 結果 |
| :-- | :-- | :-- |
| **(i) 法域ごとに条が分岐すること** | **測れた** | 80 条中 **20 条**が法域依存。密度 **6.04/1k** で比較対象中**最重**（MIT / 0BSD は 0.00）|
| **(ii) 1 文の中の多義性** | **測れなかった** | 機械検出 3 種で **89 ヒット / 実体 3 件＝精度 約 3%** |

**(i) は数だけでは判定にならない** ——**MIT の 0 は「明晰」ではなく「沈黙」**で、条項が無効だったとき何が起きるかを述べていない。**我々の 29 は 29 箇所で述べているという意味**である。判定に効いたのは分類の方で、**4 つの分岐構造のうち 2 つだけが「どちらか判定する必要はない」と読者に述べていた非対称**（errata E26 で是正）と、**起草では閉じられない残り 1 件**（§2.8 / §5.3 / §12.4 の *"to the fullest extent the law permits"*）が出た。詳細は `ACD-1.1-SELF-AUDIT.md` §3l。

**(ii) が B1 の中身である。** **修飾語がどこに付くかは文法では決まらない。決めるのは「どちらの読みが法的に意味を変えるか」であり、それは法律家の判断**である。
**したがって B1 は「あった方がよいもの」ではなく、この半分についてはそのまま測定器の不在**である（`against.md` #163・`ACD-1.1-SELF-AUDIT.md` §3m）。

**⚠ 逆側を同じ重さで 3 つ**:

1. **測れないことは「多義性が多い」ことを意味しない。** 量は両方向に不明で、**この節を「本文は曖昧だと認めた記録」として読んではならない。**
2. **手作業が弱いのは精度ではなく再現性である。** 別の読み手なら別の 3 件が出る ——**それは §1.52 の「提出が、条文を弁護士が論評する場に置く」（#274 で狭めた言い方）と同じ方を向いている。**
3. **見つかった 3 件は直っている**（errata E27・語順のみ・全体 +1 語）。**うち 1 件は §2.2 ——この instrument の中心的な約束の文**で、末尾の限定が「撤回してはならない」にも掛かると読め、**同じ条の第 1 文 *"This Dedication is irrevocable."*（1.0〜1.3 の語） と正面から食い違っていた。**

**この 2 分割が B1 の欄に対して持つ意味は 1 つ**: **「解釈のばらつきを減らす」と書くときは、どちらの半分の話かを名指しする。** (i) は我々の作業で、(ii) は提出の産物である。

**2026-11-16 に足した —— B1 を解かずに狭めた分（オーナーの依頼「ACD-1.4-DRAFT.txt の法的解釈の不確実性を 5 人で減らし続けて」・5 人の作業の要約・portfolio-30）。** 法律家の審査は依然として無い（B1 は解けていない）。代わりに、ドシエの「我々の読み」を一次の法源に当てた: 2026-11-16 の 1 日で、日・独・英・仏・米・EU の条文・判決・公開された法律家の意見と、関連する公開の文書（FSF・Debian・CC0 の FAQ）を、`2026-11-16-` で始まる 29 の写しとして `rounds/` に置き（2026-11-18 の main で `git ls-tree` で数えた・独英仏日は portfolio-30、米国と EU と弁護士の分析は portfolio-2f）、`jurisdictions.md` の「確立していないこと」の段 31 のうち 19 に、その段を狭める法源を段の中で挙げた（`measure_legal_uncertainty.py` の J出典・portfolio-9b の台帳・2026-11-17 の main）。**狭まった例**: 日本の利用権の対抗力（著作権法 63 条の 2・`rounds/2026-11-16-minpo-chosakukenho-e-gov-api-snapshot.txt`）と英国の許諾の承継人への拘束（CDPA 90 条 4 項）は §2.8 を法が裏づける、ドイツの倒産の履行選択（InsO 103 条）は双務でない ACD に当たりにくい、英国（UCTA 1 条 3 項）と日本（消費者契約法 2 条）の免責の規制は事業でない Dedicator に当たらない、ドイツの弁護士の意見（Kreutzer 氏）は CC0 の同じ形の許諾と不行使の約束を有効と読む。**新しく見えた問い（同じ重さで）**: ドイツの無償の給付の否認（InsO 134 条・§2.9）、贈与の忘恩による撤回（BGB 530・533 条・§8.2）、消費者契約法 8 条 3 項（軽過失にのみ当たることの明示）—— 台帳では基準線の後に足された問いとして数える。**逆側**: 条文を読むことは法律家の審査ではない。写しはどれも WebFetch の片で byte の写しではなく、条文の当て方は我々の読みのままである。判例（英国の約束的禁反言・日本の不起訴の合意）は取れていない。法源で狭めた読みは、法律家に渡す問いを細くする（`QUESTIONS-FOR-COUNSEL.md` の各問いに条文を添えた）が、答えの代わりにはならない —— 委員会が B1 として問う「法律家が読んだか」には、依然として「いいえ」と答える。

**2026-12-17 に足した —— 決める側の 3 通（`review-readings-9.md` §1.547 項 1・2・8）。** (1) Nelson 氏（`license-review` 2020-03-28・OSSNL）[*"It's possible that you could write a license which will be approved, just less likely."*](rounds/2020-03-license-review-ossnl-nelson-attorneys-unapproved-claim-risk-observed.txt#L41-L43) —— B1 の重さを「承認されないとは言わない、されにくい」の形で確かめる（下げない）。同じ通の [*"you are at legal risk if you use an unapproved (worse, rejected!) license and claim that your software is open source."*](rounds/2020-03-license-review-ossnl-nelson-attorneys-unapproved-claim-risk-observed.txt#L55-L57) は、このリポジトリの名乗りに当たる —— `README.md` は not OSI-approved と書き、`README.md`・`LICENSE`・`llms-full.txt`・`STATUS.md` に ACD やこのリポジトリを open source と称する文は無い（2026-12-17 に grep で確かめた）。**有利**: 氏の挙げた危険は、既に避けている側に在る。**逆側**: OSSNL の提出者への答えで、承認の前に名乗りを控えることを求める一般の規範ではない。(2) Smith 氏（`license-discuss` 2020-08-25・後の委員長 2026-01〜）[*"So basically, putting a non-pseudonymous name to both the submitter and to the legal reviewer."*](rounds/2020-08-license-discuss-license-review-process-smith-name-legal-reviewer-observed.txt#L24-L24) —— 提出者はオーナーの実名で、法的な審査は「無い」と開示する。名指せない代わりに無いと書く形は、名乗らない主張をさせないという求めの趣旨に反しない（有利）。**逆側**: 求めの前提は法的な審査が在ることで、無い提出をどう見るかは書いていない —— B1 は下がらない。(3) Berkus 氏（`license-review` 2010-04-05・BSD にコピーレフトの条を足す BSD+1 の提出者への答え・後の委員長で、2010 年の役は確かめていない）の *"strange unfamiliar licenses discourage adoption"* は B2・B10 の不利な側（`against-2.md` 345 番）。

**2026-12-17 に足した —— 決める側の 2019 年以降と 2018 年以前の通（`review-readings-9.md` §1.548・§1.549）。** **B1 の不利**: Perens 氏が 2008〜2019 年に少なくとも 12 の本文について法律家の関与を促した記録（2026-12-28 に 5 件から、2026-12-27 に 3 件から直した・`against-2.md` 347 番が 1 件ずつ名指す・§1.404。提出や承認の一般について書いた通も 1 通ではない —— 2018-06-14 の *"I'd not suggest that anyone submit a license without using a lawyer."* のほか、2009-03-15 の *"I don't believe it is supportive of Open Source developers for anyone to submit a license that has not had legal review"*、2017-10-19 の *"We should not today approve licenses that were developed without the assistance of a lawyer"*、2018-10-15 の *"No non-attorney-written license should be accepted today"* など。どれも同氏の意見で、OSI の規則ではない）と、Fontana 氏の委員会の報告への Perens 氏の返信（2019-01-09・CFSL について）の *"And it still seems to be non-lawyer-written."*（`against-2.md` 347 番・この節でいちばん強い）。Berkus 氏 2010（KLLSD）[*"Also, did you have the advice of an attorney in crafting this license?"*](rounds/2010-04-license-review-kllsd-berkus-examined-approved-attorney-advice-observed.txt#L26-L26) —— 答えは「無い」。**B1 の両面**: Smith 氏 2020-12-09（ViraTrace）は法的な審査を必須ではないとしつつ [*"but generally recommended. Do you intend at any point to have legal review?"*](rounds/2020-12-license-review-viratrace-gdpr-observed-1of6.txt#L624-L624)（同じ行の頭は写しの文字化けのまま）—— 予定を問われたら答えはオーナーが出す（B14）。**B1・B5 の有利**: Russell Nelson 氏 2020-01-06（CAL・この時の役は確かめていない）[*"We have never judged open source licenses based on their ability to achieve their author's goals."*](rounds/2019-04-license-review-cal-approval-observed-50of61.txt#L449-L450)、Villa 氏 2017-10-26 は強制できるかを [*"I'm at a loss as to how OSI can reasonably assess this in all but the most egregious cases."*](rounds/2017-09-license-review-license-zero-reciprocal-observed-15of22.txt#L208-L209) —— 献呈と受け皿が各法域で狙いどおり働くかは、Nelson 氏の見方では審査の問いでなく、Villa 氏の見方ではひどい場合を除き OSI には評価しにくい。Villa 氏は続く括弧で、list の非法律家が [*"a reasonably experienced lawyer in the space like Kyle"*](rounds/2017-09-license-review-license-zero-reciprocal-observed-15of22.txt#L210-L211)（起草者の Mitchell 氏）より上手に評価できるとは考えにくいとも書いた —— この括弧の理由は、法律家が起草していない ACD には当たらない。**逆側**: Phipps 氏 2017 は OSD に合っても承認されないことがあると書く（347・348 番）—— 決める側の見方は割れている。**B2**: Perens 氏 2019 [*"Licenses aren't approved by popularity contest."*](rounds/2019-01-license-review-committee-report-perens-not-popularity-non-lawyer-written-observed.txt#L25-L25)（有利・ただし OSD の論点に答えずに SSPL を支持する声を退けた文で、採用の少なさを論じた文ではない）と Fontana 氏 2019 の「他の licensor の採用は考える価値がある」（不利・349 番）が並ぶ。**B10 の答えの在りか**: Berkus 氏 2010 の [*"have you examined all 60+ licenses already approved by the OSI and determined that none of them are materially the same as the provisions you want?"*](rounds/2010-04-license-review-kllsd-berkus-examined-approved-attorney-advice-observed.txt#L21-L23) には、承認済みの全 141 本に差の主張を当てた `gap-census.md` が答える（我々の測りで、審査者が「同じでない」と認める保証は無い）。**汎用の形**: Phipps 氏 2015-07-09（TOPPERS）[*"The license should be genericised for anyone to use before being approved."*](rounds/2015-07-license-review-toppers-phipps-general-use-genericised-observed.txt#L87-L88) —— ACD は特定の人やプロジェクトを名指さない（有利・逆側は B2）。**どの文言か**: Chestek 氏 2023-01-22（当時の委員長）[*"we need to be clear on exactly what language we have approved."*](rounds/2023-01-license-review-sendmail-chestek-exactly-what-language-approved-observed.txt#L40-L40) —— 入口は答えている（`REVIEWERS.md` の canonical-ref と短い経路の表の 1 行目が `ACD-1.4.txt` を提出する版と書き、ほかの文書はそれを直さないと書く）。**逆側（残る作業）**: 提出する版を 1.4 から替える日には、この 1 行と `FROZEN.md` の SUBMISSION-TARGET を同じ日に替えないと、入口が古い版を指す。

**2026-12-17 に足した（`review-readings-9.md` §1.550 項 9）—— 提出の時に最初に問われる型。** Piana 氏 2026-06-17（Linkumori・*"in his personal capacity"*）は申請者に [*"Is this a theoretical exercise or is it a project aimed at being used by a precise project or is it currently used?"*](rounds/2026-06-license-review-linkumori-piana-who-and-is-it-used-observed.txt#L30-L30) と問うた。ACD の答えは「このリポジトリ 1 件で使っている」（B2 の不利・そのまま書く）。**逆側**: 問いは答えを求めるもので、使用の件数の基準ではない。主体の問いには入口が entity とリポジトリで先に答えている。**ただし不利な続きが在る**: 同氏は 2 日後に同じスレッドで [*"not having an active project with an urgency to adopt a license or to have it approved, I would suggest deferring license review for when the text has been widely discussed and not subject to change."*](rounds/2026-06-19-license-review-piana-linkumori-observed.txt#L48-L48) と書いた（本人の勧めで、委員会の決定ではない・`board-decisions.md` にも引いた）。

**2026-12-17 に足した（`review-readings-10.md` §1.553・点 0 の 796 通から）。** **B1 の不利な側**: Smith 氏 2020-12-10（ViraTrace）[*"the lack of any legal review of this license ought to be corrected"*](rounds/2020-12-license-review-viratrace-gdpr-observed-4of6.txt#L464-L464) *"before next submission."*、同じ月の 2020-12-28（OIN v2）[*"get someone with a background in legal, specifically, license drafting to work with you on this."*](rounds/2020-12-license-review-oin-v2-smith-get-license-drafting-background-observed.txt#L24-L24)。Perens 氏 2012-01-03 はcrayon license について、公有の献呈の型である Unlicense の検討を勧めた Perrin 氏への返信で [*"The point is that such things have done serious harm to developers when"*](rounds/2012-01-license-review-four-corners-perens-crayon-prototype-by-non-legal-professional-observed.txt#L31-L32) *"they've not behaved as expected in court."* と書き、Berkus 氏 2016-11-28 は外の法的な助けを提出を正しく行うことの一部に数えた（[*"everything right in terms of license submission, including getting"*](rounds/2016-11-license-review-ucl-berkus-outside-legal-assistance-everything-right-observed.txt#L42-L43) *"outside legal assistance"*）。Smith 氏の 2 通は OSD に合わない所の多い提出への文で、法的レビューの無さだけを理由にしていない。**B1 の有利な側**: Chestek 氏 2025-01-22（*"in my personal capacity"*・在任の表では委員長の在任中）[*"I think there's a difference between what is the better practice and"*](rounds/2025-01-license-review-mulan-v2-chestek-better-practice-vs-acceptable-observed.txt#L34-L35) *"what would be acceptable to be approved as an open source license."*（Mulan Public License v2 で、著作権の権利を米国法の書き方でなく Berne 条約の書き方で書くべきではないかという問いへの答えで、法的レビューの有無を論じた文ではない）、Phipps 氏 2019-02-06（署名 *"President, The Open Source Initiative"*）[*"the list is for discussing the approval of the license and not for"*](rounds/2019-02-license-review-encouraging-discussion-phipps-license-not-submitter-observed.txt#L61-L62) *"the approval of the submitter or their business."*（提出者の事業や投資家だけに向けた評を控えるよう求めた文で、法律家の関与には触れておらず、本文の欠陥を直す助けになる評は歓迎すると続く）。Villa 氏 2018-10-17 は主観的な「良い起草」の要件を公の過程で置き換える案を書いたが、同じ通で後から要件に足すことには消極的で、案は規則になっていない。**B2 の不利な側**: Perens 氏 2017-11-13 [*"OSI might"*](rounds/2017-09-license-review-license-zero-reciprocal-observed-20of22.txt#L290-L292) *"practically refuse to consider licenses with no user community simply to keep the workload for approval manageable."*、Perens 氏 2019-04-30 [*"The danger here is that people see its probable non-use by anyone but Van's"*](rounds/2019-04-license-review-cal-approval-observed-9of61.txt#L281-L283) *"customer as a reason to approve it because it won't do much harm. OSI should guard its imprimatur better than that."*、Smith 氏 2025-05-13（*"speaking in personal capacity"*）[*"And given this is greenfield with no (as yet) identified project"*](rounds/2025-05-license-review-better-attribution-smith-no-identified-project-demand-observed.txt#L38-L39) *"associated with it, what is the demand for this license?"*、Nelson 氏 2006-11-18 [*"What is the point behind approving such a license if nobody is"*](rounds/2006-11-license-discuss-whizbang-nelson-nobody-planning-to-use-observed.txt#L27-L28) *"planning to use it?"*（自分では使わないと書いて、数社が使うライセンスの雛形を出した提出者への返事で、同じ通は *"If you want to submit a license for use value, that would be fine."* と続く）。Chestek 氏 2025-07-13 はいまの使用を承認の側の材料に数えた（[*"protections for the copyright owners. It also is in current use."*](rounds/2025-07-license-review-open-mpi-chestek-in-current-use-observed.txt#L22-L22)）。ACD を使うのはこのリポジトリ 1 件で、使う人の少なさを害の少なさとして書かない（提出の材料 §B.0 の 6 に書き手への注として足した）。**B2 の有利な側**: Fontana 氏 2020-02-07 [*"If this license is approved, I would not recommend"*](rounds/2019-04-license-review-cal-approval-observed-51of61.txt#L42-L43) *"that anyone use it."* と書いたうえで、文面の上では OSD の趣旨とソフトウェアの自由に合うように見えると書いた —— 承認は使うことの推薦ではない。Perens 氏 2019-06-28 [*"think license approval *shouldn't be based upon a popular vote,* but on"*](rounds/2019-04-license-review-cal-approval-observed-20of61.txt#L212-L213) *"whether the license preserves software freedom and meets the OSD."*。ただし同氏は続けて *"And I would add, is a good deal for the developer and user community."* と基準を 1 つ足しており、*popular vote* は、提出への批判にリストの人が賛否を投じる道具という Berkus 氏の案への返しで、使う人の数の話ではない。Perens 氏 2017・2019 の不利な文は使用制限のある L0-R と CAL への文である。**どの通も ACD を読んでいない。** 各人の役は、在任の表と本人の署名・本人が書いた立場のほかは確かめていない。

**2026-12-21 に足した（`review-readings-10.md` §1.551・§1.552・順位表の点 1 の 2021 年以前の通から・各節の「反映」のドシエ宛ての分）。** **B2 の不利な側**: Nelson 氏 2020-03-05（PHP の legacy）[*"Licenses used by only a single work which have been obsoleted by a newer license should be deprecated by default."*](rounds/2020-03-license-review-php-legacy-nelson-single-work-obsoleted-deprecated-observed.txt#L39-L40)。Fontana 氏 2021-04-07（Zope の legacy）は承認の頁の書き方が [*"suggesting that what's normal is to have approval of brand-new licenses"*](rounds/2021-04-license-review-zope-legacy-fontana-crayon-licenses-unlikely-adopted-observed.txt#L34-L35) と読め、氏の考えでは OSI の含みの見方であるこの見方が、crayon license と [*"licenses that are otherwise foreseeably unlikely to be widely adopted"*](rounds/2021-04-license-review-zope-legacy-fontana-crayon-licenses-unlikely-adopted-observed.txt#L37-L38) を招いたと書いた。Perens 氏 2017-11-12（L0-R）[*"You've refused to name any of the potential users for the license"*](rounds/2017-09-license-review-license-zero-reciprocal-observed-20of22.txt#L36-L36)、[*"At the moment I do not believe that this license has a user community."*](rounds/2017-09-license-review-license-zero-reciprocal-observed-20of22.txt#L38-L39)。Nelson 氏 2004-12-22（OZPLB・提出者の挙げた理由のうち、NICTA の設立と使命の説明への返答で、使う人の有無を論じた文ではない）[*"That is not a reason for you to publish your own license."*](rounds/2004-12-license-discuss-ozplb-nelson-not-a-reason-to-publish-own-license-observed.txt#L42-L43)。Smith 氏 2021-04-26（Jam の legacy）[*"One package seems pretty low."*](rounds/2021-04-license-review-jam-legacy-smith-one-package-low-observed.txt#L48-L48)。ACD を使うのはこのリポジトリ 1 件で、名を挙げられる使う人は居ない。**逆側**: Nelson 氏 2020 と Smith 氏 2021 は legacy の文脈で、新しい申請を退ける基準ではない。Coar 氏 2001-09-05 は増殖を抑える見方に [*"new licences need to add some unique value or combination"*](rounds/1999-2024-license-review-w3c-software-license-observed-1of7.txt#L583-L583) と書いた —— ACD は既存のライセンスに無い組み合わせ（計算の利用・データベース権・取り消せない献呈と許諾の組）を主張する。Smith 氏 2020-01-02 の板挟み（§1.551 項 1）は、上の B1 + B2 の段に Simmons 氏の返答と並べた。 **B1 の不利な側**: Rosen 氏 2021-06-08（3D Slicer）[*"License drafting is not a job for the amateur."*](rounds/2021-06-license-discuss-3d-slicer-rosen-drafting-not-for-amateur-observed.txt#L56-L56)。Perens 氏 2018-03-12（NOSA 2.0）は [*"do peer review with"*](rounds/2013-06-license-review-nosa-2-0-limbo-observed-17of23.txt#L584-L585) *"other attorneys before submitting it"* を勧めた。**有利な側**: Smith 氏 2020-03-27（OSSNL）は、法律家の起草が要ると書いた参加者に [*"Are you saying that a lawyer must be retained under those conditions?"*](rounds/2020-03-license-review-ossnl-smith-must-lawyer-be-retained-observed.txt#L33-L33) と問い返した（承認済みの本文の小さな改訂の場面で、ACD のような新しい本文ではない）。Perens 氏 2018-03-13 は自分について [*"I am not admitted to the Bar and am likely to miss some issues."*](rounds/2013-06-license-review-nosa-2-0-limbo-observed-17of23.txt#L746-L746)、2010-04-05 には [*"I don't have a full list of"*](rounds/2010-04-license-review-bsd-plus-1-perens-pro-bono-attorneys-observed.txt#L27-L28) *"attorneys willing to do pro bono for Open Source developers. Does anyone?"* と書いた —— 法律家を付けることを手助けの対象として扱った記録で、要件として扱った記録ではない。 **B14**: Kuhn 氏 2018-10-17（SSPL）[*"It's important to know what lobbyist drafted and/or"*](rounds/2018-10-license-review-sspl-kuhn-important-to-know-who-drafted-observed.txt#L98-L99) *"seeks OSI's license approval."*、Perens 氏 2018-10-18 [*"haven't heard any identification of that person yet"*](rounds/2018-10-license-review-sspl-perens-who-wrote-the-license-not-identified-observed.txt#L28-L28)。ACD の材料は起草の大半を AI が書いたことを開示しているので、起草者が名乗らない型には当たらない（有利）。ただし開示する事実（法律家でも人の起草者でもない）は B1 と B14 の不利な側で、Kuhn 氏の物差しは開示を求めるだけで、その中身を良しとはしない。 **B3（長さと読みやすさの費用）**: Phipps 氏 2015-09-24（LiLiQ）は良いオープンソースライセンスの目標の 1 つを [*"the certainty that they have permission granted in advance"*](rounds/2015-09-license-review-liliq-phipps-certainty-permission-granted-in-advance-observed.txt#L37-L37) とした。Fontana 氏 2017-01-08（NOSA 2.0）[*"the license was just too"*](rounds/2013-06-license-review-nosa-2-0-limbo-observed-9of23.txt#L420-L421) *"confusingly written."*、Berkus 氏 2017-09-22（L0-R の条件 3 が自動で外れる定めの文言について、開発者として）[*"is entirely baffling"*](rounds/2017-09-license-review-license-zero-reciprocal-observed-1of22.txt#L553-L553)。Phipps 氏 2020-07-20（CERN-OHL v2）[*"they need to be reviewed as licenses suitable for use with software as approval will indicate that."*](rounds/2020-07-license-review-cern-ohl-phipps-reviewed-as-suitable-for-software-observed.txt#L35-L36) —— ソフトウェアの外のための語（データベース権・計算の利用）は、その目で読まれる費用になる。**逆側**: 開発者が知るべきことは 1.4 の 10.1 の 1 つの条で済み、Perens 氏 2017-11-12 の [*"Users don't generally read licenses, nor should they have to."*](rounds/2017-09-license-review-license-zero-reciprocal-observed-20of22.txt#L31-L31) にも条件の無い型は合う。 **先例の限り**: Perens 氏 2018-03-02（NOSA 2.0）[*"OSI's policy is that they are not obligated to repeat previous mistakes."*](rounds/2013-06-license-review-nosa-2-0-limbo-observed-17of23.txt#L375-L376) *"In particular, they are not obligated to accept a license because they accepted one like it before."* —— 似た条が承認されたことは ACD の条が承認される理由にならない。材料の承認済みとの比較は、条の効果を説明する材料として出し、承認の理由として出さない。

**2026-12-21 に足した（`review-readings-9.md` §1.545 項 1・3、`review-readings-8.md` §1.532 の (1)）。** **B1・B5 の不利な側**: Perens 氏 2018-05-04（NOSA 2.0・同じスレッドの署名は *"license review committee member, co-founder, Open Source Initiative"*）は承認の意味を [*"It only advises the Open Source community that the license should be accepted, meaning that it fulfilled the OSD requirements and is otherwise reasonable and likely not to yield surprises in court."*](rounds/2018-05-license-review-nosa-resolution-perens-imprimatur-observed.txt#L72-L75) と書いた —— OSD の外の「法廷で驚きを生みにくい」を数える記録で（決めるのは理事会で、Perens 氏は勧める立場 —— 同じ NOSA の件の 2017-12-08 の通（`license-review` に 2018-02-16 に再送）で *"I am not a member of the OSI board"* と書いた）、法律家のレビューの無いこと（B1）と §3 の放棄と §4 の許諾の法の説明（B5）に当たる。**逆側**: 同じ通が驚きを恐れたのは [*"This thesis of contractually restricted material in the public domain, however, is still undetermined law."*](rounds/2018-05-license-review-nosa-resolution-perens-imprimatur-observed.txt#L77-L78) —— 公有の素材を契約で縛る型で、ACD は逆に、何も条件にしない。 **〔2026-12-29 に足した（issue 21960）—— ここまでの引き方は、同じ段落のいちばん重い文を落としていた〕** 続きは [*"Attorneys have opinions but courts have not ruled. So, I can't say that the license will behave as intended in court. Nor can I recommend before a court finds on the issue that OSI promote this interpretation over one that the software is unrestricted."*](rounds/2018-05-license-review-nosa-resolution-perens-imprimatur-observed.txt#L78-L81) で、裁判所の判断が無いことを、勧めない理由にしている。「ACD は条件を付けない」は、恐れられた説が違うという答えにはなるが、裁判所の判断が無いという点の答えにはならない —— §3 と §4 の並びにも、我々の知る限り判断は無い。B5 の節の末に、この文と 2020 年・2025 年の Chestek 氏の文を並べた。 **B2 の背景（不利）**: Nelson 氏 2008-01-11（`license-discuss` "OSI enforcement?"）[*"People generally want more control over acknowledgement than you can get from the public domain."*](rounds/2008-01-license-discuss-osi-enforcement-nelson-acknowledgement-observed.txt#L55-L56) —— 帰属を求めない献呈を選ぶ人は少ないという見立て。**逆側**: 2008 年の見立てで、その後 0BSD と MIT-0 が承認された。帰属を求めないことは ACD の設計の中心で、変える理由にはならず、B2 の不利を消すものでもない。 **B2（届く範囲の広さが使う人を減らす）**: Smith 氏 2020-01-01（Mulan PSL・関係する人へ広く届く文について）[*"it likely means that many entities will not wish to use the license"*](rounds/2020-01-license-review-mulan-psl-smith-party-bare-license-observed.txt#L72-L72) —— ACD の 2.5(d) の末文（献呈者が支配する人の請求）の読みに当たる。**逆側**: Smith 氏は当時委員長ではなく（在任は 2026-01 から）、委員会での役も確かめていない —— 決める側の文としては弱い。文は「そこまで広く意図したのなら」という条件つきで、OSD には反しないと思うと明記している。対象は、利用者の代理人・特許の被許諾者・譲受人が特許で訴えると利用者の特許の許諾が終わる条で、献呈者の側の請求を止める 2.5(d) とは向きが違う —— 重なるのは「関係する人へ広く届く」という点だけである。

### 2026-11-26〜12-03 —— B1 に足した材料（§1.490・§1.491・§1.494・§1.495・§1.498・§1.501・§1.505・§1.508・§1.513・§1.515・§1.520・register の行から移した）

**2026-11-26（§1.490・Chestek 氏 2025-10-26・委員・元委員長）**: 欠陥の多い提出に *"In my opinion, fixing all the problems with this license is not a task that a layperson can competently do without professional assistance."*、その前に *"I agree with McCoy that this license needs the input of a licensing professional before the OSI reviews it again."*、取り下げて *"whether this license is necessary at all"* から考え直し、法律家の助けを得るよう勧めた。ACD の来歴（モデルが起草・法律家の目なし）に、名指しではないが当たる。**逆側**: 1 つの提出への意見で規則ではない。勧めた理由は欠陥の多さ（同じ通の *"many small problems … in addition to the big ones"*）と、それを専門の助けなしに直せないことで、起草の道具（人か AI か）は理由に挙げていない —— ただし直す人に専門の助けが要るという向きは、法律家の目の無い ACD にそのまま当たる。

**2026-11-26（§1.491・2026-09-24 に却下された 4 本の審査・#335）**: Chestek 氏 2026-01-24（次の Perens 氏の通と同じく、`license-discuss` に出た Project Tick GPL v2.0 の草案のスレッド。却下された v3 より前の版で、Chestek 氏は `license-review` に出された版は見ていないと書いている）*"This license is a good example of why it is highly unlikely that a license not written by a lawyer can be approved."*、Perens 氏 2026-01-25（法律家を使わないと述べた提出者について読むのをやめた）、Piana 氏 2026-05-04（法律家の目が無いと読める本文）、Chestek 氏 2026-06-08（法律文書には起草の慣習と解釈の規則が在る）。**逆側**: 同じ人が 2024-12-18 に *"not a blocker"* と書き、4 本の却下の理由は起草の質と応答の形（応答なし・直さず反論）で、法律家の不在ではない。

**2026-11-26（§1.494）**: いまの委員長 McCoy Smith 氏は、委員長の在任中の 2026-03-17 に（`license-review`・Modified 0BSD License への返信。通に役の表示は無い）手順ページの項目 *"Describe any legal review the license has been through, including whether it was drafted by a lawyer."* を引き、提出者に法律家が関わったかを書けと求めた。委員長になる前の 2025-12-22 には、起草の誤りを見た提出へ *"I think any future submission would need to indicate a legal review has been done, and by whom, in view of this."* と書いた —— 求めたのは「レビューが**済んだ**こと」を示すことで、ACD は示せない（開示で「無い」と答えることは、この文が望む答えではない）。Piana 氏（理事）2026-03-18 は審査者の時間を使う前に competent lawyer を勧め、Chestek 氏（当時の委員長）2024-10-05 は承認の見込みを熟練した法律家の仕事に結びつけた。起草の欠陥を errata として公開していること（件数は errata の冒頭）は、2025-12 の文の引き金（起草の誤りを見た後）に当たりうる —— 多くは 1.4 の草案までに閉じ、1.4 に残るのは E87〜E95 ほかで多くは Low だが、審査者はそれを法律家の目が無いことの表れとも、欠陥を隠さない運用とも読める（§1.494 の読みと同じ）。**逆側**: どれも個別の提出への文で、2025-12 の文は *"I think"* と *"in view of this"*（その提出の誤りを見た後）に限られ、規則として要件にした文は見つからない。2026-03-17 が求めたのは項目を書くことで、ACD は書いている。**残る作業**: いまの review-process のページの語を取り直す（2026-11-23 にこのセッションから取ろうとして権限で拒否された。外部の取得は Mac の組が行う）。

**2026-11-27（Smith 氏 2025-10-02（`license-discuss`・PUWL の起草者への返事・のちの委員長・#336・§1.495））**: gap を認めた同じ返事で *"I wouldn't counsel you try to do this yourself. It's something I think that CC should do (CC0-2.0?)"* —— 個人の起草を勧めない。**逆側**: 当時は委員長でなく、起草者への個人の返事で規則ではない。

**2026-11-27（§1.501・portfolio-cb・両側）**: 法的レビューについてのいまの委員長の発言は、2021 年より前に遡る（2020-12-09 の ViraTrace の審査で *"I don't think this is required, but generally recommended."* と書き、次の 2021-02-15 の段落も *"As I've said before"* で始まる）。Smith 氏 2021-02-15（のちの委員長・当時は理事ではない —— [2021-02-19 の議事録](https://opensource.org/meeting-minutes/2021-02-19)の理事の一覧に名が無い・委員会の役はこの議事録では分からない）は *"the approval process doesn't mandate legal review, it just asks submitters to declare if it was done"* と書き（これを抜け穴（*"what they perceive as a loophole"*）と見て、理事会の審査を受ける資格を主張したり、コミュニティの意見を無視したりする提出者を批判する文の中で）、*"either requiring it ab initio or requiring if there is some amount of objection from the mailing list to the legal drafting of a submitted license"* を勧め、2022-03-25 には欄の *"if available"* に触れて、法的レビューを得られないときはどうすればよいかと助言を求めた提出者に *"You should hire a lawyer."* とだけ答えた。Piana 氏 2023-01-16 は欄の趣旨を *"significant prior good faith effort to have the license vetted by a lawyer familiar with the underlying concepts of FOSS licensing"* と説明した —— 申告の形式でなく努力の有無で、ACD は開示はしても努力は示せない（`QUESTIONS-FOR-COUNSEL.md` は問いだけ）。**逆側**: 2021 年の提案は 2024-12 の委員長の答え（推奨にとどまる）まで規則にならなかった。第 2 の形の引き金（list の法律家の起草への異議）は ACD にはまだ引かれていない —— ただし返信の無さは異議の無さではない（少なくとも 3 通は moderation で拒否された）。

**2026-11-27（§1.505・限りつきの有利な面）**: Fontana 氏 2020-04-22（理事ではない —— [2020-04-10 の議事録](https://opensource.org/meeting-minutes/2020-04-10)の理事の一覧にも License Review Committee の項の報告者にも名が無い・委員会の役はこの議事録では分からない）*"Lawyers fortunately do not have a monopoly on the ability to make OSI license approval submissions."* —— 提出の資格の話で、法律家の目の無い本文が承認されうるという文ではない（上の Smith 氏 2021-02・2025-12 の文は残る）。

**2026-11-27（§1.498・§1.508・portfolio-cb・両側）**: 理事の Piana 氏 2026-03-18（*in his personal capacity*）は個人の起草を名指して *"It seems unlikely that an individual without extensive experience could surpass the collective expertise of the many professionals who have crafted hundreds of licenses over the past 25 years"* と書いた。ACD と同じ提出の形（AI の支援の開示・法律家のレビュー無し・使用は自分の 1 リポジトリ）の AI-MIT（2026-03）には、元委員長で当時は理事の Berkus 氏 2026-03-13（同じ日の先の通の署名は *"OSI Board Member"*、引用した通は個人のアドレスからで役の署名は無い）が *"You might want to wait for a lawyer opinion on this though, since this license does intend to address new legal ground."* と答えた —— ACD も機械学習・機械生成物・特許の許諾つきの献呈という新しい領域を扱い、B10 の gap を主張するほどこの理由は重くなる。**逆側**: AI-MIT は提出から 7 日で撤回され、欄が審査でどう量られたかは出ていない（応答は 1 件の会話のもので審査の帰結ではない）。Berkus 氏の文は *might want to* の勧めで要件ではなく、2026-03 は委員長でない。Piana 氏は私人として書いた。提出の形が同じでも本文は違うので、形の比較は帰結の予測にならない。

**2026-11-29（§1.491 が読んだ通の未引用の 2 文・portfolio-cb・両側）**: 元委員長の Chestek 氏は、起草の正確さを求める理由を OSI の役割から述べ、別の通では法律家の手を求めていた —— 2026-06-09（Mutualist）*"This is nothing against your license, but it is against OSI approval of your license, because the OSI's role is do what it can to ensure that any approved license will work as intended."*（続く文は *"In my opinion this license is too poorly drafted to assure that will happen."* で、法律家が要るとまでは書いていない）、2026-01-24（Project Tick）*"this license is never going to be a high enough quality for the OSI to approve if you don't have it cleaned up by a contract lawyer who is at least familiar with, if not highly skilled in, open source licenses."* 2 通とも理由は起草の質に在り、OSD の条は挙げていない。**逆側**: どちらも起草の欠陥が多い別の提出への文で、ACD の本文について述べたものではない。

**2026-11-29（§1.513・不利な面）**: 上の 2 通とは別の 2026-02-20 の通（`license-review`・OSCL 1.0）で、Chestek 氏は手順の法的レビューの項（*second bullet*）に *"The clear answer to the second bullet is that no lawyer was involved in the drafting of this license. This was evident from the first two lines."* と書いた —— 法律家の不在は本文の冒頭から読み取れる、と審査者が言う型。**逆側**: OSCL の本文についての文である。OSCL は 2026-05-22 に否決されたが、理事会の議事録は理由を書いておらず、この指摘が効いたかは分からない。

**2026-12-02（`review-readings-8.md` §1.515・Piana 氏 2026-11-30・両側）**: FL-Copyleft の提案者の *"No formal legal counsel review has been performed yet."* へ、理事の Piana 氏が [*"Maybe some legal review from a FOSS licensing expert would be beneficial at some point, before submission. We only accept licenses that are ready to be used in a legally sound way."*](rounds/2026-11-license-discuss-fl-copyleft-piana-personal-capacity-observed.txt#L91-L91) と返した —— 2026 年の決める側の文で、提出の前の法的レビューを勧めた最も新しいもの（それまでは同じ Piana 氏の 2026-03-18 の文）。受け入れの物差しは法律家の有無ではなく本文の状態（*legally sound*）で、ACD はこれに errata の全数と不利な事実で答えるほかなく、B1 そのものは残る。**逆側**: 末尾に *"in his personal capacity"* と書いた私人の文で、理事会の声ではない。勧めは *Maybe* の形で、提案の本文（添付は scrubbed）は見ていない。Chestek 氏 2024-12-18 の *"we do not require review by a lawyer, only recommend it"*（`REVIEWERS-RECORD.md`）と同じ線にある。

**2026-12-03（`review-readings-8.md` §1.520・不利な面）**: Chestek 氏（委員長になるのは 2019-05 で、この時点ではまだ委員長ではない）が 2019-03-19 に「提出者に議論の要約（PEP）を持たせては」と問いかけた同じ会話で、Villa 氏（2019-03 の役は確かめていない）は [*"for some (many?) submitters it is hard to tell wheat from chaff."*](rounds/2019-03-license-discuss-pro-se-pep-chestek-villa-observed.txt#L103-L104) と書き、だから進行中の議論についての提出者の要約は *"not likely to be particularly useful (either in the moment or later)"* で、*"not just something maintained strictly by the submitter"* である道具を勧めるとしたうえで、[*"But I suppose we could also just deal with pro se summaries the same way we deal with pro se licenses."*](rounds/2019-03-license-discuss-pro-se-pep-chestek-villa-observed.txt#L109-L110) と続けた —— 弁護士でない人と AI が書いた ACD の台帳（objection-map・against）は、弁護士でない人のライセンスと同じ割り引きを受けうる。**逆側**: 2019 年の 1 人の文で、規則ではない。

### 2026-12-22 —— B1 に足した材料（§1.576・採掘・両側）

**2026-12-22（`review-readings-11.md` §1.576 の項 5 と、その〔訂正と補い〕・採掘・両側）**: 決める側の名の人が提出の本文を曖昧・不明瞭と書いた全期間の 42 の提出のうち、承認されていない 32 で、理由の記録が在る「承認しない」決定（NOSA 2.0 の「承認も却下もしない」を含む）16 のうち 13 が、起草・曖昧さ・読めなさ・読みの割れを名指す（ambiguous・unclear・vague・drafting に狭めると 12）。例: Ritchey の理由書は [*"The license is poorly drafted and, as a result,"*](rounds/2021-06-license-review-ritchey-committee-rationale-poorly-drafted-observed.txt#L48-L48)、Orivex の議事録は [*"the License has multiple drafting problems"*](rounds/2026-09-13-osi-board-meeting-minutes-2025-06-to-2026-06.txt#L41-L41)。対照として、同じ時期（2019〜2026）の 42 の外で理由の記録が在る「承認しない」決定 6 つのうち、読めなさを名指すのは YATeam Public License 1 の [*"The license is also unintelligible in the English language version."*](rounds/2022-03-license-review-yateam-not-approved-observed-4of5.txt#L90-L90) の 1 つだけで、42 の中の同じ時期の 15 では 12 だった。B1 にとっての意味: 42 の中では、承認しない理由書の多くが本文の起草を名指す。ACD の本文は法律家の目を経ていないので、審査で起草が問われれば、この型の理由に当たりうる。**有利の側**: 理由書が名指すのは本文の起草であって、書き手の資格ではない。同じ 42 のうち 8 つは承認され、5 つは審査の中で本文を改訂して応えた（against #268）。**逆側**: 13 / 16 は 42 の中の数で、OSI の却下全体の比率ではない。42 は曖昧さを指摘された提出から選んだので、理由に起草が多く出るのは選び方の結果でもある。数は小さく（6 と 15）、語の型で数えた。13 は理由書を読み直した後に広げた物差しの値で、先に決めた狭い物差しでは 12。曖昧と指摘されたから理由に起草が出るのか、起草が悪いから指摘も理由も出るのかは、この数では分けられない（§1.576 の逆側）。

**2026-12-25 に足した —— 承認の後も、適用し直すまで、承認された版の利用者は 0 件である（想定問答 Q32・Claude Duet の指摘・議題 183）。** 承認は出した 1 つの本文に付き、ほかの版は承認の外に残る。このリポジトリが適用しているのは ACD-1.6 で、提出の材料が対象とする ACD-1.4 を適用した期間は 2026-11-23〜12-04 だった。だから、出す版がどれになっても、その版を適用している場所が在ることを提出の日に確かめ、無ければ自分から言う。**逆側**: 適用し直せば 1 件に戻る（我々にできる唯一の動き）が、それは同じ 1 人の同じリポジトリで、B2 の数え方では増えない。

### 2026-12-22 —— B2 に足した材料（§1.563・§1.567・§1.569・register の行から移した）

**2026-12-22（`review-readings-10.md` §1.567・採掘・両側）**: 同じ人の 3 つの文の組（Richard Fontana 氏・1 人の参加者の文・署名は Red Hat・2020-02 の時点の OSI の役は確かめていない）。CAL の懸念の理由に [*"where the only foreseeable user is Holochain itself."*](rounds/2019-04-license-review-cal-approval-observed-46of61.txt#L619-L619) を挙げ（2020-01-01）、2020-02-07 には残る懸念は却下や議論の長期化を勧めるほど十分には今の本文に根拠を持たないとして *"Pass"* と答え、同じ通で [*"If this license is approved, I would not recommend that anyone use it."*](rounds/2019-04-license-review-cal-approval-observed-51of61.txt#L42-L43) と書いた。CAL は承認された。**有利の側**: 見える利用者が 1 つでも、それを理由に止めなかった。**逆側**: 止めないことと使うことを勧めることを、同じ人が分けた。採用 1 件の ACD には「承認されても誰も使わない」「承認の益が無い」と読まれる材料にもなる。1 人の文で、委員会の物差しではない。 **2026-12-22（`review-readings-11.md` §1.569 項 5・採掘・両側）**: Bradley M. Kuhn 氏は 2020-01-02（`license-review`・2020 年の役は確かめていない・言い換え）、新しいコピーレフトの考えは正式にする前に何年も実地で試すのがよいと書いた（AGPLv1 は公認されないまま使われ、copyleft-next は使われているが出されていない）。**不利の側**: ACD の新しい点（受け手に条件を課さないまま、作品を越えて特許を許諾すること・B10）は、1 つのリポジトリでしか使われていない。**逆側**: 同じ時期に OSI の VP の署名を持つ Simmons 氏は、健全な草案ができたら出すよう勧めた（`review-readings-10.md` §1.563）。Kuhn 氏の文はコピーレフトの新しい考えについてのもので、条件を課さない献呈には直には当たらない。

**2026-12-28 に運んだ（`review-readings-4.md` §1.355・両側・決める側と確かめられていない参加者 1 人の文）**: Ian Lance Taylor 氏 2005-09-01（`license-discuss`）は、承認は OSD への適合だけでなく共同体の益も見るべきだと書いた通で、採用を運ぶのはソフトウェアの側だと述べた（際立たないソフトウェアが見慣れないライセンスに付いていれば取り残される、という趣旨。この回は原文に届かなかったので、語は §1.355 の引用で見る）。**不利の側**: ACD を使う作品は Steward 自身の 1 件で、作品の力で広まる道は示せていない。「採用が無い」は、待てば埋まる不足ではないかもしれない。**有利の側**: 同じ通は、目立つソフトウェアに付いていなくても、新しい機能を理由に選ばれることは原理的にありうる、とも書いた。**その逆側**: 同氏が実際に起こりうる例として挙げたのは AFL と OSL の 2 本だけで、選ばれた数を測った文ではない。ACD がこの側に立てるのは、機能（1.4 の §8.4 と §6）を要る人が外に現れたときで、いまその記録は無い。

## B4 —— §3 献呈と §4 許諾の並存。class 12 候補として検証し、否定した

**なぜ承認上の問題か（事実）**: Pamela Chestek 氏（Licensing Committee 委員・元委員長）が、`license-discuss` で PUWL v1.0 について（ACD についてではない）
*"Which is it, a dedication to the public domain or a license? **You can't have it both ways.**
… The document is internally contradictory."*（2025-10-16）と述べている。
ACD-1.0 の中核はまさにその並置である（§2.4 / §4.4）。CC0 の審査本体では構造が争点にならなかった（`review-precedents.md` §1.138）。

**class 12 でない理由（一次情報・2026-09-09）**

1. **Chestek 氏は冒頭で献呈なのか許諾なのかを問い、続けて、全部放棄と言いながら個別に留保する
   食い違いを詳しく指摘した。** 挙げられた「留保」は 4 つ ——虚偽の著作者主張 / 違法利用条項 /
   特許訴訟による終了 / 責任否認 —— で、**ACD-1.0 に在るのは 2 つ**（虚偽の著作者主張は
   §11.3 / §12.5、責任否認は §13 / §14）。**留保について答えても、冒頭の並置の問い（ACD の
   §3・§4・§4.4 の構造に当たる）に答えたことにはならない**（`comparison.md` §1.7・`objection-map.md` O10）。
2. **Unlicense は献呈＋列挙された許諾で承認されている**（2020）。委員会の記録は
   「**献呈単独では**承認しない」であり、ACD-1.0 は単独ではない。
   **そしてその救済論拠（献呈が無効でも列挙された許諾が働く）は Unlicense の条文に無く、
   §4.4 はそれを条文にしている。**
3. `PDDL-1.0` は *"Public Domain **Dedication & License**"* と名乗る既存 instrument である
   （**OSI 承認ではない**が、命名として前例が無いわけではない）。

**2026-11-07 追記**: OSI のサイトの記事（2017-07-28）が *"A solution would be"* として、放棄できる法域では放棄し、できない法域のために許諾を与える形を述べていた（`board-decisions.md` §2f）。決定ではなく、CC0 は今も承認されていない。 **結論: class 10（OSI 判断依存）。** 技術的に直すだけでは決まらないが、
**構造的両立不能ではない。**

**解消したときに失うもの —— そして、これが class 5 ではなく class 10 である理由（2026-09-13）**

**B4 を「構造変更（class 5）」として畳むなら、畳み方は 2 つしかなく、どちらも gap 主張を 1 本折る。**

| 畳み方 | 失うもの |
|---|---|
| **§3 を落として §4 の許諾だけにする** | **名前が指すものを失う** ——"Dedication" は献呈の法的形式であり、献呈が有効な法域で実際に**公有へ置く**のはこの条項だけである。B6（名称）とも衝突し、**「PD 等価」という類型そのものから外れる**ので #84 の土俵が変わる |
| **§4 を落として §3 の献呈だけにする** | **OSI の立場そのものに当たる** —— *"公有化の献呈は、それ単体では open source ライセンスとして承認されない"*。**Unlicense が越えられたのは献呈だけではなかったからで、§4 はその教訓を本文に書いたものである** |

**つまり並存は冗長ではなく、2 つの独立した理由で必要である** ——
**片方は名称と類型、もう片方は承認可能性。** **だから「畳めば解決する」形の問題ではない。**

**⚠ 逆側**: それでも**並存そのものが審査で問われうる**ことは変わらない（B5/E11 は、まさにその
接合部の記述精度を問うている）。**「必要だ」は「疑われない」ではない。**
**ここで述べたのは「畳む選択肢が安くない」ことであって、「並存が正しい」ことの証明ではない。**

**🔴 残る作業についての記述を訂正した（2026-09-09・#118）。** ここは当初「§11.3 / §12.5 が**留保ではなく reach の限界**であることを示す」と書いていた。**§12.5 についてこれは誤りである** —— §12.5 は実際に利益を残す条項で、`clause-reference.md` は最初からそう書いていた。**2 条のうち 1 条だけを読んで 2 条について結論した。**

正しい残作業は分類 1（提示の変更）で、内容は 2 つ ——
(a) **§11.3 は reach の限界**である（本文が明言している）。
(b) **§12.5 は残す利益であり、残るのは §12.2 の法域だけ** ——§12.1 の放棄が働く法域では放棄されている＝**どのみち渡せなかった場所でだけ残る**（1.0 の §12.5 についての読み。1.4 の §12.5 は、§11.3 に当たる行いに §12.1 の放棄も §12.2 の約束・同意も及ばないとし、その利益は 3 つすべてを越えて残る）。

そして **比較対象を初めて置いた（`comparison.md` §1.7・SPDX の機械可読テキストで確認）** ——**BSD-3-Clause の第 3 条は受領者に課された条件**で、**Apache-2.0 §6 は reach の限界**、**どちらも OSI 承認済み**。**我々が置いているのは、承認済みの最も強い形より弱い。**ただしこれは B4 を解決しない（適合はライセンスごとに判断される）。

**2026-11-15 に足した —— 放棄が効くかで、OSD の起草者と、当時の OSI の事務局長が 2 年の間に逆を言った（`review-readings-3.md` §1.300）。**（Perens 氏は当時の決める側ではない —— 4 日後の 1999-11-19 に、認証を決めるのは理事会で *"not me. I can only make recommendations."* と書いた。） Bruce Perens 氏 1999-11-15 *"If you place on your work the notice "I place this work in the public domain", you abandon your copyright rights entirely."*、Lawrence Rosen 氏 2001-06-21（当時の事務局長）*"Nobody can "do away" with their copyright "by providing a notice that places the work in the public domain." Please don't perpetuate this myth."* と *"And suppose you later retract your abandonment? What's to prevent that?"*。§3＋§4 の並存はこの割れを前提にした形で、Rosen 氏の 3 つの問い（放棄は効くか・撤回できるか・実は許諾ではないか）には §3・§2.2・§4.4 が別々に答える。**逆側**: Rosen 氏は同じ日に、他人のソフトウェアから派生物を作って配る人を念頭に *"My suggestion is, use software that comes with a reasonable license."* とも書いた —— 並存の形そのものを勧めたのではない。同じ日に Cowan 氏（当時は決める側ではない）は、*"Nobody can …"* の文に対し、通知だけでは手放せないことには同意したうえで（*"No, one can't."*）、明示の放棄なら他の財産権と同じようにできない理由が分からないと返した。撤回の問い（*"And suppose you later retract …"*）は、その Cowan 氏への Rosen 氏の返事である。 同じ型は 2015 年にも普通のものとして描かれた —— David Woolley 氏 2015-01-07 *"There is no such thing as a public domain licence. The documents are combinations of an attempt to abandon copyright, meaning you can't licence, and a, fallback, licence that attempts to give away as many rights as possible, even though you still own the copyright and moral rights."*（`review-readings-2.md` §1.243・portfolio-2f）。**逆側**: Woolley 氏は同じ通で *"In most countries, including the UK, an attempt to abandon copyright will fail"* と書き、米国でも連邦政府以外が放棄できるかを疑う人は多いと続けた。描いたのは予備（fallback）の許諾で、放棄の成否を待たずに許諾する ACD §4.4 の構成まで支持しているとはいえない。上の文は「放棄が効けば許諾するものが無い」という内側の緊張も指す（B5・E11 の問い）。ACD を「公有のライセンス」と紹介すると、この反論を呼ぶ。

**2026-11-15 に足した —— 権利の無い部分を含む作品には「作品全体に許諾する」か「放棄して曖昧さを除く」か、と Perens 氏が書き、Cowan 氏は 1 つの統合された文書を求めた（NOSA 2.0・2018・`review-readings-2.md` §1.225・9b が反映）。** ACD は両方を 1 つの文書に持つ（§3 の放棄と §4 の許諾）。**逆側**: Perens 氏は「または」と書いた —— 一方で足りる、という読みもでき、両方を持つ ACD は余分と見られうる（B3）。Cowan 氏の「切り離しうる 2 つの並びでなく」が §2.4 の独立を指すかは、Cowan 氏は述べていない（NOSA の文脈）。**2026-11-16 に足した —— 公有化の分野の「標準の文書」の欠けと、Unlicense の審査の基準（`gap-measurements.md` §1.148・§1.152・古い節の反映）。** Richard Fontana 氏 2011-09-07（当時 Red Hat）*"So, perhaps, OSI's main business has been certifying particular legal documents, and there simply is no standard one in the sphere that's been considered (justifiably or not) "public domain"."* ACD は名と版を持つ固定した文書（§16.4）として審査を求めるが、それだけで現在の gap を埋めるとは言えない。**2026-12-01 訂正:** 2011 年の見立ては特定の文書を審査へ出すという発想の先例であり、CC0 にも言及し、後年には Unlicense の承認も在る。現在の必要性は B10 の既存手段との比較で示す（`gap-measurements.md` §1.148）。Unlicense の審査（2020）で Pamela Chestek 氏は *"I don't see how a court could misinterpret this document in any way that could be contrary to the OSD."* と自分の読みを書き（2020-03-31。同じ段で、*"public domain"* の語の使い方は *"naive and likely incorrect (including in the US)"* だが作者の意図は明らかだ、とも書いた）、McCoy Smith 氏 2020-05-15 [*"I think everyone acknowledges that a pure public domain dedication without a backstop is problematic"*](rounds/2020-05-license-review-unlicense-moral-rights-backstop-observed.txt#L102)、Chestek 氏同日 *"The difference with the Unlicense is that it /also/ clearly states what rights are granted."* —— ACD は §4 で与える権利を本文で明示し、§4.4 はそれを §3 の後ろ盾でなく独立に立たせる。**逆側**: Fontana 氏の文は「審査することになる」という見立てで、承認するとは述べていない。Unlicense は legacy として、広い利用と、多くの法律家の肯定の読みを経て通った。委員会の理由書は、意見を述べた法律家は一致したと書くが、list では弁護士の Langley 氏が 2020-05-17 に「ライセンスではない」の側に読み、承認されても使わないよう助言すると書いた。Berkus 氏の 2020-06-02 のまとめも、問題ないとする弁護士を *"Several"*、安全に使うための語が欠けるとする弁護士を *"One"* と数えた（`rounds/2020-05-license-review-unlicense-veto-observed.txt`）。Simon Phipps 氏は 2020-05-15 に、公有は国ごとに範囲と帰結が違うので open source に当たらないと OSI は助言してきた、と書いた。

**2026-11-16 に足した —— 献呈＋許諾の形は「確か」と評された（`review-readings-2.md` §1.256・portfolio-2f・参加者の発言）。** Rick Moen 氏 2015-10-02 [*"CC0 is highly permissive and legally airtight because it includes well-drafted permissive licence that applies in any jurisdiction where its primary PD dedication clauses fail to have the intended legal effect."*](rounds/2015-10-license-discuss-bsd3-moen-cc0-airtight-observed.txt#L35-L38) **逆側**: その評は、許諾が献呈の *fallback* として働く CC0 の形に向いている。ACD の §4.4 は §4 を §3 の fallback でなく独立に立たせる（*"not as a fallback for it"*）ので、評がそのまま当たるかは分からない（法律家への問い 1）。同じ通で Moen 氏は Unlicense を *"suffers fatal drafting errors"* と評したが、Unlicense は 2020 年に承認された —— 参加者の評は承認の結果と一致しないことがある。
---

§B10（gap が本当に残っているか）の本体は `ACD-OSI-BOTTLENECKS-B10.md` に在る。2026-11-15 にこの file が advisory（800 行）を越えたので、
最も大きく、いま最も足している B10 を丸ごと移した（本文は無改変）。B10 の追記はそちらへ書く。

§B15（主題適格）の本体は `ACD-OSI-BOTTLENECKS-B15.md` に在る。2026-12-23 にこの file が byte の advisory（140,000）の手前（138,720 バイト）になったので、
いま最も足している B15 を丸ごと移した（本文は無改変）。B15 の追記はそちらへ書く。
