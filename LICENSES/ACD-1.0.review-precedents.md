---
file: LICENSES/ACD-1.0.review-precedents.md
audience: OSI license-review / license-discuss participants, licence reviewers, 監査人
last-updated: 2026-12-30
canonical-ref: LICENSES/ACD-1.0.comparison.md (条項レベルの比較はこちら) / LICENSES/PEER-REVIEW-WATCH.md (手続きの観測) / LICENSES/AS-OF.md (日付つきの外部事実)
---

# 他の提出がどう扱われたか —— 提出ごとの記録

**この文書は `ACD-1.0.comparison.md` から 2026-09-08 に切り出し、2026-09-09 にさらに二分した。**
節番号は一度も変えていないので、既存の `§1.4x` / `§1.5x` 参照はすべて解決する。

**二分の境界は「何についての記録か」である。**

- **本書 = 提出ごとの記録**（§1.45〜§1.48 / §1.51 / §1.53 / §1.54 / §1.57 / §1.63）——
  「**この提出はどう扱われたか**」。1 つの提出の顛末を追う。
- **[`ACD-1.0.reviewer-positions.md`](ACD-1.0.reviewer-positions.md) = 主題ごとの記録**
  （§1.49 / §1.50 / §1.52 / §1.55 / §1.56 / §1.58〜§1.61）——
  「**審査者はこの主題について何と言っているか**」。複数の提出を横断する。

**新しい節はどちらかに足す。** 迷ったら「1 つの提出の話か、1 つの主題の話か」で決める。

**何のための文書か**: `comparison.md` は「既存ライセンスのどれを選ぶべきか」を条項で比べる。
こちらは **`license-review` / `license-discuss` の記録を読んで、ACD-1.0 が実際に何を言われるかを
先に知る**ための文書である。**原文を引き、発言者と日付を書き、その読みが establish しないことを
併記する**（`PEER-REVIEW-WATCH.md` の読み方の規律と同じ）。

**取得と読み方の手順は `PEER-REVIEW-WATCH.md` §3.9 にある。**

---

## 1.45 最も近い同時代の比較対象 —— AI-MIT / AIAL-1.0（2026-03・提出後に撤回）

**2026-09-06 に一次資料で読んだ。** `license-review` と `license-discuss` の 2026-03 に計 36 通ある。
提出者は **AI 生成コードのための permissive ライセンス**として出し、動機は ACD-1.0 §9 とほぼ同じ
——「既存ライセンスは人間の著者を前提に書かれており、AI 生成コードについて**存在しないかもしれない
著作権と人間の著作者性を含意してしまう**」。**このドシエが記録する提出日は 2026-03-12、撤回日は 03-19 で、日付の差は 7 日である。**

**日付の照合（2026-11-30）**: 旧見出しと `QUESTION-INDEX.md` の「提出の翌日に撤回」は、この本文の記録と矛盾していた。今回原典で確認できたのは [3 月 12 日の初回提出](https://lists.opensource.org/pipermail/license-review_lists.opensource.org/2026-March/006026.html)、[3 月 15 日の審査中の変更についての返答](https://lists.opensource.org/pipermail/license-review_lists.opensource.org/2026-March/006041.html)、[3 月 17 日の審査か事前議論かを確認する返答](https://lists.opensource.org/pipermail/license-discuss_lists.opensource.org/2026-March/022545.html) である。これらを「翌日で審査が終わった」記録とは扱えない。3 月 19 日の撤回そのものの原文は今回再取得できなかったため、その日付は既存ドシエの記録として残し、新たに一次確認済みとはしない。審査への提出、事前議論への移行の希望、撤回の確認は分けて読む。

**なぜ止まったかを、条ごとに我々へ当てる。** 以下は「我々の方が優れている」という主張ではなく、
**3 つの反論がこの本文では発火しない**という条文上の対応である。

| AI-MIT / AIAL への反論（発言者・原文） | ACD-1.0 の該当 | なぜ発火しないか |
|---|---|---|
| **佐渡秀治氏**（Open Source Group Japan 会長）: 透明性条項が再頒布だけでなく *"use as input for further AI training"* でも発火する → **OSD #10**。帰属要求は **OSD #3・#7**。そして —— *"it is not clear how **conditions derived from copyright can be imposed in a stable way on code for which copyright may not exist at all**"* | **§10.1** | **本著作物について受領者に条件を課さない**（Dedicator としての立場を除く）。課す条件が無いので、「存在しないかもしれない権利に由来する条件」という不安定さが生じる余地が無い |
| **Joshua Gay 氏**: *"overreading Thaler v. Perlmutter"* —— 「完全に AI 生成」と表示された file を**そのままパブリックドメインと扱える**という前提は、現行法が支えるより強い | **§9.2** | **権利の存否について一切表明しない。**「存在しないなら本 Dedication は何も足さず何も奪わない／**本 Dedication が及ぶ権利が存在する、あるいは後に存在すると判断されるなら**、本 Dedication がそれに適用される」と両方向に書いてある |
| **Josh Berkus 氏**（OSI）: 実プロジェクトは AI 生成・AI 補助・人間著述・他 OSS 由来の file が混在し、履歴を通じて改変される。ファイル単位の帰属モデルは *"targets only brand-new projects which are created from scratch and never modified again"* | **§9.3** | **どの部分が機械生成かを判定する必要が無い。** *"No permission granted here depends on that question, or on how any jurisdiction answers it, or on whether the answer changes."* |

**この読みが establish しないこと。** AI-MIT が止まったことは ACD-1.0 が通ることを意味しない。
同じスレッドで佐渡氏は *"this proposal should receive **legal review before** the community debates
whether it should be approved"* とも述べており、**これは我々にこそ当たる**（#1・#2）。Berkus 氏の
「名称が MIT の商標に触れる」も我々には無関係だが、それは我々の設計の功績ではなく命名の偶然である。

**ただし方向の違いは実体である。** 2024 年以降に来た AI 時代の instrument は、観測できた範囲では
**いずれも条件を足す方向**（透明性義務・帰属・利用制限・出力への notice）で、そこが争点になっている。
**ACD-1.0 は逆方向に振り切った唯一の提出である** —— 条件をすべて取り去り、権利の存否を判定しなくても
成立するように書いてある。**同じ問いに対する反対向きの賭けであって、同じ賭けの次の 1 件ではない。**

**その鏡像も同じ場所に書く。** 「逆方向に振り切った唯一の提出」は、裏返すと **その方向を誰も
検証していない**ということでもある。**採用が 1 件しかない以上、実地で確かめられてもいない**（#4）。

**⚠ ここには最初、誤った鏡像を書いた（2026-09-06 に同日中に是正）。** 初版は「条件を取り去るだけで
足りるなら 0BSD と MIT-0 が既にある。よって差別化は §6・§8.4・§9 の 3 主題だけにかかる」と述べたが、
**結論も含意も誤りである。** 正しい分析は**この同じ文書の §1.35** に既にあった。

- **§6 と §8.4 は「改訂で埋まる側」**である。§1.35 は 7 つの差のうち 4 つ（ML/TDM の許諾・不留保の
  言明・モデルと出力に届く特許・データベース権）を **既存が条項を足せば消える差**として明示している。
  差別化の根拠をそこに置くのは、**最も脆い足場を選ぶこと**になる。
- **0BSD と MIT-0 は近い代替物ではない。** §1.35 の結論は「既存が改訂した場合、ACD-1.0 の差は
  **権利の存在を前提としないこと**と**誰にも条件を課さないこと**の 2 つに縮む」であり、
  **前者が 0BSD / MIT-0 との根本的な違い**である。両者は条件を外した *著作権者による許諾* であって、
  **権利が存在することを前提としている**。ACD-1.0 は §9.2 で「いかなる権利も subsist するとは
  表明しない」と述べ、一段手前から始まる。§1.35 の言葉では「**その前提を組み替えることは改訂ではなく、
  別の instrument である**」。**機械生成物という、まさに前提が崩れる場面での差**であり、
  AI-MIT を止めた佐渡氏の指摘（存在しないかもしれない権利に由来する条件）が刺さらないのもここに拠る。
- **条件の不在についてだけは、初版の狭い指摘が成り立つ** —— **0BSD / MIT-0 との比較に限れば**
  条件の不在は共有された性質であって差別化ではない。ただしそれは、§1.35 が挙げるもう一方の差
  （前提の不在）が効いていることを何ら弱めない。

**この誤りの形は記録に値する。** 直前の commit で「不利と有利は鏡写しで同時に存在する」と原理を
書き、**その同じ commit の中で、不利方向へ過剰修正した鏡像を作った**。#87 初版と同じ形である。
そして**正しい分析は編集中のファイルの 100 行上にあった** —— 失敗したのは分析ではなく、
**自分が書き込もうとしている文書を読まなかったこと**である。

### 審査の往復と、主題が承認対象に入るかは別に確かめる

上の反論と条項の対応だけでは、AI 時代の instrument の主題が OSI の承認対象に入るかは
決まらない。**往復が続くことは関与の証拠であり、主題上の適格性の判定ではない。**
2026-08-07 の UPD 1.5.2 が `license-review` から `license-discuss` へ案内されたことは、
審査の入口で差し戻される一例である。すべての対象外判断が審査以前に現れることは示さない。

**2026-09-06 に記録したトラッカー 252 件の集計では、AI 時代の 6 件に多くの往復があった。**

| | timeline（記録された往復） | 参加者 |
|---|---|---|
| **AI 時代の 6 件** | 中央値 **22** | 中央値 **10** |
| 残り 246 件 | 中央値 7 | 中央値 4 |

内訳は ModelGo v2 が **119 往復 / 14 名**、OpenMDW 1.1 が **103 / 19**、AI-MIT が
**撤回までの 1 週間で 35 / 14**（OSI 理事・各国 OSG 会長を含む）。**典型的な提出の約 3 倍の往復と
2.5 倍の参加者**である。

**往復の後に主題を理由として不承認になった例がある。** Mulan Open Works Licenses には
[2023-02-17 に比較対象を求める返信](https://lists.opensource.org/pipermail/license-review_lists.opensource.org/2023-February/005358.html) があり、後に
[2023-09-15 の理事会による不承認が報告された](https://lists.opensource.org/pipermail/license-review_lists.opensource.org/2023-October/005425.html)。理由書は open culture のライセンスを
OSI の対象範囲外としている（`ACD-1.0.review-outcomes.md` §1.108）。AI のライセンスが同じ結論になるという
類推ではなく、**「枠組みが拒むなら往復が生じない」という旧推論への反例**である。

**この集計から言える範囲。** 当時の対象 6 件に議論への関与があったことは言える。その内容を読むことで
提出に必要な説明を知りうる一方、往復の多さは精査や争点の多さとも両立する。**正式な不承認が
確認されていないという状態、主題を承認対象に含める判断、最終承認は、それぞれ別の記録で確認する。**
往復数はそのいずれの代用にもならず、短いスレッドや沈黙から不承認を推定する根拠にもならない。

---

## 1.46 公有化の献呈の新規提出が実際に審査された近例 —— PBZC v2.0（2024-12 提出 → 2025-01 撤回）

**Public Benefit Zero Copyright License v2.0**（Wayne Thornton 氏）は、**公有化の献呈**として
`license-review` に出され、17 通・約 5 週間の審査を経て**撤回**された（2026-09-07 にアーカイブで読了）。
**類型全体で唯一の審査という意味ではない。** Unlicense は 2020 年に legacy として審査・承認されている（本書 §1.57・
[OSI の記録](https://opensource.org/license/unlicense)）。新規提出と legacy の経路を分けて読む。旧見出しの「唯一」は過大だった（2026-11-30 訂正）。

**なぜ #87 の一覧に無かったか**: #87 はトラッカーの**名称検索**で類型を数えた。PBZC は名称に
public domain / dedication / waiver / CC0 / Unlicense / 0BSD のいずれも含まない。#87 は
「name matching is a floor, not a census」と**自分で書いておきながら、2 度目の走査をしなかった**
（`against.md` #99）。

### 何が問題にされ、それが ACD-1.0 に当たるか

| 指摘（発言者・日付は原文どおり） | ACD-1.0 |
|---|---|
| **Carlo Piana（2024-12-18）**: 献呈と**コピーレフト**が同居しており *"one cannot really calculate the effect of the license in different jurisdictions"* | **当たらない。** ACD-1.0 にコピーレフトは無く、§10.1 が条件を一切課さない |
| **Piana（同日 18:29・上の続き）**: *"I have nothing against using a **PD dedication and a license by way of backstop** where PD does not really exists [sic] in the fullest… **I actually advise to use both**"* | **献呈と許諾の対を勧める発言である。** ACD も両方を持つが、§4.4 の許諾は献呈の成否と独立し、発言の *backstop* と同じ発動条件ではない。対を置くことへの支持と、ACD の文言への支持を分ける |
| **McCoy Smith（のちの委員長・2026-01〜）（2024-12-18）**: 対を持つこと自体は *"not necessarily fatal"*。ただし CC0 は「PD が可能な法域では完全な献呈、それ以外では制限のない極めて寛容な許諾」と**明確に**書いており、PBZC はそうなっていない | **対を持つことだけでは致命的でない、という見解である。** 例示した CC0 は献呈が効かないときの許諾で、ACD §4.4 は §3 と独立に与える許諾である。ACD は自身の作用を明示するが、この発言はその文言を審査・支持したものではない |
| **McCoy（同）**: PD 法域では公有・それ以外ではコピーレフト、という構造は *"likely violates OSD 5 as it discriminates against people in non-public domain dedication jurisdictions"* | **当たらない、が答えを書いておく必要がある**（`against.md` #100）。**PBZC は実体的な結果が法域で変わる**（公有 vs コピーレフト）。ACD-1.0 で法域により変わるのは §12 の**機構**（放棄が可能な法域では放棄・不能な法域では本著作物に限定した不行使の合意）だけで、**受領者が得るものは §4 により同一**である。§10.4 により何も終了せず、§4.4 により §3 の有効性を判断する必要も無い |
| **McCoy（12:52）**: *"public domain is a concept that exists as part of international copyright law… **You can't just rewrite in a way you like**"* | **当たらない。** ACD-1.0 は公有の定義を書き換えない。§3 は放棄の意思表示であり、§9.2 は機械生成物に著作権が生じるか否かについて**何も表明しない**（表明しないことが要点） |
| **McCoy（同日 19:48）**: *"The problem is that if it is public domain it must be unrestricted. There is no such thing as public domain but with restrictions"* | **当たらない（有利な向き）。** ACD-1.4 の §10.1 は *"This Dedication imposes no condition, obligation, restriction, or"* … と、Work について受領者に条件を付けず（Dedicator としての立場を除く）、§4.3 と §8.2 も許諾を無条件にする。逆側: 同じスレッドの *"A public domain dedication is not a license"*（Kevin Fleming 氏・決める側ではない）の読みでは、ACD を「ライセンス」として審査に出すこと自体が問われうる（`board-decisions.md` §2f の OSI の 2017 年の記事は放棄と許諾の 2 部構成を解決策と述べる）。2026-11-27 に足した（採掘・`license-review` 2024-12 の写しで本文を確かめた） |
| **Lukas Atkinson（2024-12-18）**: Unlicense を模した条文への批判。*"The Unlicense is not a particularly well-drafted license or PD dedication, and should not serve as a model… **That it was eventually OSI-approved has more to do with its widespread use in some circles**"* | **当たらない（我々は Unlicense の条文を模していない）。しかも #87 の独立した裏付けである** —— Unlicense の承認が普及によるものだ、というのは我々自身が不利な事実として書いていることで、それが**リストの常連から 2024 年に独立に述べられている** |
| **Atkinson（同）**: *"I would be very happy if new licenses/dedications/devices in the 'PD dedication' or 'PD equivalent' category **make use of this wealth of prior discussions (well over a decade)** and avoid running into the same problems"* | **これは我々への要求そのものであり、既に満たしている。** 2012-01〜04 と 2020-03〜06 の議論を原典で読み、`submission-reference.md` §1b と本書 §1.4 に反映してある（`PEER-REVIEW-WATCH.md` §3.9） |
| **Piana**: *"it seems to deliver a grant only for copyright and not under every right that encumbers the free use of the software"* | **当たらない。** §1.5 の Covered Rights は著作権と隣接権を含み、§7 が sui generis データベース権、§8 が特許、§12 が人格権を個別に扱う。**2026-12-27 の限り（issue 21748）**: 登録意匠と実用新案は 1.4 のどの条にも名が無く、読みが割れる（errata E115） |

### この 1 件から取れる最も重要な事実

**Pamela Chestek 氏（OSI Licensing Committee 委員長・肩書を明示した発言）、2024-12-18**:

> To be clear, **we do not require review by a lawyer, only recommend it. That is not a blocker.**

これは Piana 氏の「OSI requires prior review by a lawyer」への訂正で、**Piana 氏自身が同日
"I stand corrected re: Pam's message on requiring legal review, bad choice of words on my side."
と撤回している**。

**我々の最大の不利な事実（#5 / #79・法的レビュー不在）に対する、最も強い反証材料である。**
**ただし過大に読まない** —— *recommend* は残るし、Piana 氏の当初の反応が示すとおり、
審査者はそれを重く扱いうる。**「要件ではない」は「軽い」ではない。**

---

## 1.47 撤回不能性が単独で審査された唯一の例 —— MIT-I（2025-07 提出・18 通）

**Irrevocable MIT License (MIT-I)** は「MIT を撤回不能にする」という**一点だけ**を扱う提出で、
18 通の議論を受けた。**ACD-1.0 の中核性質（§4.1 の irrevocable・perpetual / §8.1 / §10.4「何も
終了しない」）が、単独の論点として審査された唯一の記録である**（2026-09-07 にアーカイブで読了）。

### ACD-1.0 に有利に働く 2 つの発言

**McCoy Smith（2025-08-14）**:
> **Making a license irrevocable is fine, and many OSI licenses do that** (for example, Apache 2.0)

**Pamela Chestek（2025-08-15）**:
> I hadn't noticed before that the grant in the MIT license isn't perpetual or irrevocable. …
> **all that really would need to be done is insert the words "perpetual" and "irrevocable" in the
> grant language.**
> I believe the standard MIT license is terminable, since it doesn't say it's irrevocable.

**ACD-1.0 §4.1 は逐語でそうなっている** —— *"worldwide, royalty-free, non-exclusive, **irrevocable,
perpetual**, sublicensable, and transferable licence"*。§8.1 の特許許諾も同じ語を持ち、§10.4 が
「この Dedication の下ではいかなる理由でも終了しない・Work について終了条項も復活条項も無い」と述べる。**元委員長の Chestek 氏（委員長の在任は 2019-02〜2025-03・境目の月は読み —— `ACD-1.0.reviewer-positions.md` §1.60 の補い）が「最小限これをすればよい」と
述べたことを、本文が既に満たしている。**（**2026-12-04 訂正**: 初版はこの人を「委員長」と書いた。2025-08 の委員長は Berkus 氏（2025-03〜2026-02・`_lib_dossier.CHAIR_TERMS`）で、下の 2026-11-16 の段の *"a bit redundant"* がその時の委員長の文である。採掘が Check 505 の当てで見つけた）

### 同じスレッドから来る、我々への警告

**McCoy Smith（同日）**:
> The statement that the "copyright holder(s) may not ... **modify** ... this version of the
> Software" **violates OSD 3**. … If what is intended is that **the terms of the license** may not
> be modified, t[hen say so]

**§16.4 は「本文を改変した形を `ACD-1.0` の識別子の下で頒布すること」を禁じている。**
対象は**著作物ではなく文書**であり、§10.5 と §16.6 がそれを明示するが、**この審査者は
「modify してはならない」という語形に反応して OSD 3 を持ち出している**。
`against.md` #101 として記録した —— **指摘は 1 行で出せて、答えは §10.5 → §16.6 → §16.4 の
読み順を辿る必要がある**。#100 と同じ非対称である。

### 結果（**2026-09-13 に理事会議事録で訂正した**）

**この節は 2026-09-07 に「提出者は取り下げていない（2025-08-28 時点でスレッドは自然に終息）」と
書いた。アーカイブだけを見れば、それは正しい。** だが**帰結はアーカイブには現れていなかった** ——
**2025-12-19 の理事会議事録に、委員会が MIT-I を取り下げたと記録されている**
（*"The committee has withdrawn the NIST Software License (Legacy) and **the Irrevocable MIT
License**"*・逐語は `rounds/2026-09-13-osi-board-meeting-minutes-2025-06-to-2026-06.txt`）。

**したがって帰結は「自然終息」ではなく「委員会による取り下げ」である。**
提出は 2025-07、議論は 2025-08 に止まり、**取り下げは 4 か月後**に、リストではなく理事会で記録された。

**ここから出る一般形のほうが、この 1 件より重い。**
**リスト上の沈黙は、帰結が無いことを意味しない。** 手続きは別の場所で進み、別の場所に記録される。
**我々は「返信ゼロ」を数えてきた**（#109 / #117）が、**返信ゼロのスレッドの帰結を、
我々はどこからも読んでいなかった。** **`license-review` には議論・勧告に加えて決定通知も載るが、
その告知だけでは帰結を網羅できない。** 議事録も照合し、一方に見つからないことから決定の不在を導かない
（`ACD-1.0.board-decisions.md` 冒頭）。

**なお「取り下げ」は「否決」ではない。** 同じ議事録は NIST Software License を取り下げたと述べ、
**その NIST は 2026-02-20 に承認されている**。ただし、同一の版・申請の継続か再提出等を挟んだかは、この記録だけでは分からない（`board-decisions.md` §2b）。

**承認されていない**（2026-09-13 時点の公開記録で）。
議論では McCoy 氏と Chestek 氏が新しい段落の余剰・循環等を指摘し、撤回不能性そのものを
"fine" とする発言もある。**ただし、議事録の取り下げ記録は理由を説明していないため、
これらの発言から失敗の原因を確定できない。** ACD-1.0 は撤回不能性を独立した売りとして
提出しないが、その条文の効力や必要性が問われないことまで保証する方針ではない。

**2026-11-16 に足した —— 同じ審査の逆側（`review-readings-2.md` §1.260・portfolio-2f）。** 上の読みは、元委員長の Chestek 氏の「perpetual と irrevocable の語を入れればよい」を、ACD が既に満たす有利な面として取った。同じ審査で、その時の委員長の Josh Berkus 氏 2025-08-15 は *"I think it's a bit redundant for the reasons Pam gives"*、*"As far as I know, nobody has ever tried to do this; even with the various relicensings of database software, nobody has tried to claw back the old versions."* と書いた —— 撤回不能の明記そのものを「少し冗長」とし、撤回の実例は無いと言う。ACD の本文は撤回不能を §2.2・§3.1・§4.1・§8.1 の語と §10.4 で述べるので、審査者が撤回不能を新しさや長さの理由として聞けば、この読みが向く。**この通でも、撤回不能の明記を退けたとまでは読めない**: Berkus 氏の通の主な批判は MIT-I の別の義務（公の置き場から外してはならない）に向いている。ただし、これも委員会が取り下げた理由を確定する資料ではない。ACD は撤回不能を売りとして出さない、という上の段の方針と整合する。

**2026-12-27 に足した（issue 21709）。** 上の「本文が既に満たしている」は、*perpetual* を持つ 1.0〜1.5 の本文について言える。適用中の 1.6 と次の候補の 1.7 草案は *irrevocable* を残し、*perpetual* を各権利の存続期間の語へ替えた（議題 89）。いまの委員長の Smith 氏は、2025-09-22 に別の提出の同じ削除を *"there's no explanation as to why"* と問うている。答えと逆側は `SUBMISSION-MATERIALS-DEVICES.md` の末の節に在る。

---

## 1.48 0BSD に条件を足した提出 —— Modified 0BSD (Maintenance-Required)（2026-03・12 通・却下）

#87 はこれを「条件を足しているので比較対象ではない」として**中身を読まなかった**。
だが**却下の理由**は、我々に効く材料を 3 つ含んでいた（2026-09-07 にアーカイブで読了）。

### 1. 要求情報が無ければ、議論は始まらない —— **2 例目**

**McCoy Smith（2026-03-17）**:
> In order for this license to be considered for approval, **you need to answer all the questions
> set forth in the process for approval**, found here: https://opensource.org/licenses/review-process

2026-09-07 の Carlo Piana 氏（BOS 宛・`against.md` #97）と**同じ反応が、別の審査者から半年前に
出ている**。**これはひとりの流儀ではなく、不完全な提出に対するリストの標準的な第一反応である。**
`submission.md` §B.0 が 11 項目を満たしていることの重みが上がった。

### 2. 「一つの instrument に一つの権利」という立場 —— **我々への生きた反論**

**Rob Landley 氏（0BSD の作者）**:
> **Copyrights, trademarks, patents, trade secrets are all DIFFERENT THINGS.** They are different
> areas of law.
> 0BSD is JUST a copyright license. **If you want to license patents, put a patent license
> alongside it.** If you want to mess with trademarks, add a trademark license alongside it.

**ACD-1.0 は 1 つの文書で著作権・隣接権・データベース権・特許・商標・人格権をすべて扱う。**
この立場を機械的に当てれば、ACD-1.0 は「混ぜている」ことになる（`against.md` #102）。

**答えは §1.5 にある** —— Covered Rights は「著作権・実演・放送録音・sui generis データベース権」
であり、**特許（§8）・商標および名称（§11）・人格権（§12）を明示的に除外して、それぞれ独自の節へ
送っている**。つまり ACD-1.0 は Landley 氏の要求（別々に扱え）を**文書内の別々の節として**
実装している。争点は「別々に扱え」ではなく「**別々の文書でなければならないか**」であり、
**Apache-2.0 が 1 つの文書で著作権と特許（§3）を扱って承認されている**ことが先例になる。

**この反論は軽くない。** Landley 氏は #84（「PD 等価は代替可能なのに、なぜもう 1 つ？」）の
発言者でもあり、**我々の類型について既に 2 つの独立した疑問を公に述べている唯一の人物**である。

### 3. 積極的義務は「現物での対価」に見える —— 我々の設計の裏付け

**Carlo Piana 氏（2026-03-18）**:
> It remains **a positive obligation on which the license is conditioned** … In my view, this is
> **not substantially different from requiring a fee or royalty** for commercial distribution.
> Consequently, it appears to conflict with #1, as the fee or royalty is **in kind**

**§10.1 が条件を一切課さない**ことの外部からの裏付けである。**積極的義務は、それが金銭でなくても
対価として読まれうる。** ACD-1.0 にはその表面が無い。

**結果**: Pamela Chestek 氏が *"IMO this license should be rejected … It is nonsensical."* と述べ、
承認されていない。

---

## 1.51 構造上いちばん近い兄弟 —— UPD 1.5.2（2026-08・`license-discuss`・我々の 19 日前）

**Universal Public Domain License 1.5.2** は、**献呈 + 許諾フォールバック / 単独著者 / 法的レビュー
なし / 2026 年**という、**ACD-1.0 と外形が最も一致する提出**である（本文は `license-discuss`
2026-08 のアーカイブに全文が載っている）。提出者自身が *"solely at my free time **no legal review
has been made**, but i have tried my best"* と書いている。**約 10 時間で 6 通の応答**があった（#83）。

**その 6 通が何を言ったか**（2026-09-08 に原文で読了）。

| 指摘（発言者） | ACD-1.0 |
|---|---|
| **David Woolley 氏**: *"**What alleged defect in CC0 are you claiming to address?**"* | **同じ問いが我々にも来る。** #84（Landley 氏「PD 等価は代替可能。なぜもう 1 つ？」）と Piana 氏の proliferation（#97）に続く**3 例目**で、**この類型の開口一番の問い**である。答えは §6（Dedicator の権利の限りで TDM を明示的に許諾）/ §8.4（モデルと出力に届く特許許諾）/ §9（機械生成物の権利存否に依存しない）—— `submission.md` §B.0 の「The gap」段落がそれ |
| **McCoy Smith 氏**: 「grant」が**対象と無関係なものまで含めて全知的財産権を放棄している | **当たらない。** §1.5 の Covered Rights は **the Work における**権利に限られ、§2.7 が Dedicator の現在・将来に保有する権利に射程を閉じる。**過大な放棄はこの類型の名指しされた失敗モードである** |
| **subham mahesh 氏**: **商標まで放棄している**のは意味をなさない。通常のライセンスは「商標の使用許諾を与えない」と述べるだけ | **当たらない。ACD-1.0 は放棄していない** —— §11.1 は「商標および名称にいかなる権利も与えない」と述べる形で、**まさにここで推奨されている書き方**である |
| **Rob Landley 氏**: PD 等価は **fungible**（代替可能）な唯一の類型で、0BSD がある | #84 の原典。`comparison.md` §1 が両刃で扱っている |

### そして、我々の最大の弱点についての最も鋭い発言

**McCoy Smith 氏（2026-08-07・同スレッド）**:

> Although you say you've "tried your best" without the use of a lawyer, I think if you want to
> propose something that has **any chance of being useable, and approvable**, you'd likely need to
> have the help of a lawyer. **Waivers/disclaimers of IP rights are quite complex, particularly
> given international laws in that regard, and trying to do this on your own isn't likely to result
> in something functional.**

**これは「法的レビューは要件ではない」（Chestek 氏・Berkus 氏・Piana 氏の撤回）と矛盾しない。
だが同じ強さで読まれなければならない。** 委員長と理事が述べたのは**手続き上の要件ではない**
ことであり、McCoy 氏が述べているのは **この類型に限れば実質的にほぼ必要**だということである。
**しかも対象は「waivers/disclaimers of IP rights」で、ACD-1.0 の §3 / §12 / §13 / §14 がまさにそれ。**

**我々の側の反応は「反論する」ではない**（反論できる材料が無い）。
`submission.md` §B.0 は法的レビューの不在を**自分から先に述べ**、§4c が
「弁護士なしで機械的に確かめられること」を列挙する構成になっている。**その構成は正しいが、
McCoy 氏のこの発言は「機械的に確かめられること」の外側にあるものを名指ししている。**
`against.md` #5 / #79 はこの発言で**弱まるのではなく鋭くなる**。

---

## 1.53 PUWL —— 「撤回不能」と「自動終了」の整合は、対象の権利ごとに読む（2026-01）

**P-EADCA Universal Waiver License (PUWL)** は `license-discuss` に出された waiver 型の草案。
**Pamela Chestek 氏の返答は 3 行で、しかも致命的だった**（2026-01-27）:

> How can you both "***irrevocably* releases it for unrestricted worldwide use by anyone, for any
> purpose**" and also "**terminate automatically**" against "any party that initiates or threatens
> patent litigation"?
> **This is a license, not a dedication to the public domain.**

**この指摘は、PUWL が掲げた無制限・撤回不能の文と自動終了の文の整合を問うている。**
他の文書でも同じ結論になるかは、終了の対象が特許許諾だけか、著作権の許諾や放棄にも
及ぶかを読んで確かめる必要があり、特許報復の有無だけで文書全体の性質を決めない。

**ACD-1.0 はこの矛盾を構造的に持てない** —— §8.2 が
*"This Dedication contains no patent retaliation provision, and **its absence is deliberate**"* と
明言し、§10.4 が「いかなる理由でも終了しない・復活条項も無い」と述べる。**「意図的な不在」と
書いてあるのは、まさにこの指摘を先回りするためである。**

**比較した 4 件は別々の問題を持つ**（PBZC=コピーレフト混在 / AI-MIT=透明性条件 /
Modified 0BSD=保守義務 / PUWL=特許報復）。当時いずれも承認を確認していないが、
全てが同じ献呈構造だったことや、非承認の原因が同じだったことは示していない。

---

## 1.54 AIAL v2（旧 AI-MIT）—— 「1 つの文書で 3 つのことをやろうとしている」

AI-MIT は 2026-03 に撤回されたあと、**AIAL v2 として `license-discuss` で議論が続いた**
（`comparison.md` §1.45 は撤回までしか記録していなかった）。

**Pamela Chestek 氏（2026-03-29）**:
> It seems that you are trying to do **three different things with one document**: (1) create a
> system for identifying the **provenance** of code, (2) apply a **license** and (3) optionally state
> that someone is **waiving a claim to copyright** they might have. I don't see any reason why
> purpose (1) is tied to purposes (2) and (3)… **Doing (2), and (3) optionally in the same document,
> is unnecessarily complicating things.**

**この批判は ACD-1.0 にも向けられうる**（`against.md` #105）。ACD は献呈（§3）・許諾（§4）・
不行使の合意（§5）・TDM の言明（§6）・データベース権（§7）・特許（§8）・機械生成物についての
言明（§9）・人格権（§12）・文書についての規則（§16）を 1 文書に持つ。

**引用には 2 つの批判がある。** (1) 来歴の識別システムを許諾・放棄と結ぶ理由と、
(2) 許諾と任意の放棄を同一文書に入れる複雑さである。§9.2 は来歴を識別するシステムでは
ないという区別を説明できるが、**それだけでは (2) に答えていない**。ACD の §3 と §4 の
並置の必要性、独立性、読み手の負担は、同じ Work を扱うという事実とは別に説明する。

**Bruce Perens 氏（2026-03-19・同スレッド）—— 我々に有利な形で効く警告**:
> our community, in general, greatly **over-estimate the power of licenses and are unaware of the
> limits of copyright** … They are surprised when companies blithely ignore their overestimations …
> And of course they are liable to be **let down in court** if they try to en[force it]

**ACD-1.0 は逆をやっている** —— §9.2 は機械生成物に著作権が生じるか否かについて**何も表明せず**、
§13.2 は「いかなる権利が存在することも保証しない」と大文字で述べる。**過大評価の反対側に立つ
設計であることは、この警告に照らして初めて説明しやすくなる。**

**Stefano Maffulli 氏（2026-03-30）**: *"multiple thing you're trying to achieve and **not all of
them (if any) can be solved with a copyright license**"* [sic: "thing"] —— AI 学習への選好の signalling は
ライセンスでは解けない、という指摘。**ACD-1.0 は §6.2 で TDM の留保を*しない*と述べており、
signalling をライセンスでやろうとしていない**（`research-application-policy.md` §3C が
IETF AIPREF を採らない理由と同じ向き）。

---

## 1.57 Unlicense への「veto」（2020-04〜06・49 通）—— 否決の論拠と、それを条文にした ACD

**Lukas Atkinson 氏は PBZC の審査（2024-12）で、我々の類型の新規提出者にこう求めた** ——
*"I would be very happy if new licenses/dedications/devices in the 'PD dedication' or 'PD
equivalent' category **make use of this wealth of prior discussions (well over a decade)** and
avoid running into the same problems."*

**その "wealth" の中心が、2020 年の Unlicense legacy 承認に対する veto スレッド（49 通）である。**
ドシエは `PEER-REVIEW-WATCH.md` §3.9 でこの窓を「読了」としていたが、取り出していたのは **2 つの結論だけ**だった
（「dedication *taken alone* は承認されない」「lawyers both US and non-US が一致した」）。
**論拠そのものは読んでいなかった**（2026-09-08 に読了）。

### veto 側の論拠（Thorsten Glaser 氏）

> It is very much not clear, and we have rejected licences with less ambiguous reading.
> **No, it does not meet the definition of "licence".**

> it's not just about what a court would think, it's just as much about **promising to my (as a
> distributor) down streams that the stuff I take from upstream is under a good licence**.
> This one is clearly not good and almost certainly not a licence.

> [「訴えられない」に対し] **Wrong, at least for the part of the world not USA.**

### 承認へ至った側の論拠（Pamela Chestek 氏）

> Even though the person using this document … may be mistaken about the concept of public domain,
> **the intent of the grantor is very clear** … For this document to not meet the definition of
> "open source," a court would have to say that there is no such thing as "public domain" in the
> jurisdiction … **the court will then have to ignore what the person thinks it means as clearly
> described in the document, reaching a conclusion that the document is entirely meaningless**…
> That is not something that would happen in a US court.

> a court might hold that, **in the absence of an effective dedication to the public domain, a user
> would not have a defense to a claim of infringement based on the clear statement of the uses the
> author has identified in the document as permitted**.

**McCoy Smith 氏**:
> And (d) the assertion that this passage … **is not a license. Because if that's true, MIT and BSD
> are also not licenses.**

### ここが ACD-1.0 にとって決定的である

**Unlicense を承認へ運んだ論拠は「献呈が無効でも、列挙された許諾が許諾として働く」である。**
そしてそれは **Unlicense の条文に書かれていない** —— 弁護士がその読みを**論証した**のである。

**ACD-1.0 §4.4 はそれを条文にしている** ——
§4 の許諾は **§3 とは独立に付与され、§3 が無効であることに依存しない**。
つまり **受領者は §3 の有効性を判断する必要がない**（§4 の許諾はその問いに左右されない）。

**veto の中心は「不明確である」だった。§4.4 はその不明確さそのものを取り除いている。**
これは「なぜもう 1 つ PD 等価が要るのか」（#84 / #97 / §1.51）への、**最も具体的な答え**である ——
**前のものは弁護士が論証しなければならなかったことを、こちらは書いてある。**

### 不利な側（同じ強さで）

**Glaser 氏の「頒布者の下流への約束」論は、§4.4 では完全には解けない。** §4.4 は
「受領者は §3 の有効性を判断しなくてよい」を与えるが、**再頒布者が下流に対して負う説明の
負担**は、instrument が新しいぶんむしろ重い（0BSD や MIT なら名前だけで通る）。
**#84 の「代替可能性」と同じ根**であり、`comparison.md` §1 が両刃で扱っている。

**そして「Wrong, at least for the part of the world not USA」は今も生きている。**
Chestek 氏の擁護は明示的に **US の裁判所**についてのものだった。§12 / §15.4（1.4 では §15.2）/ §4.4 が
並び立つ構成はそこへの対処だが、**法的レビューを経ていない**（#5 / #79 / §1.51）。


---

---

## 1.63 名前そのものも審査対象である —— 0BSD の 2015 年の承認と 2018 年の改名

**0BSD には、Free Public License 1.0.0 としての承認審査と、承認後の改名の議論がある。**
[2015-10-14 の理事会議事録](https://opensource.org/meeting-minutes/minutes20151014)は、本文の審議と
8 対 0 の承認を記録する（`board-decisions.md` §8.6）。[現在の OSI 掲載ページ](https://opensource.org/license/0bsd)も
旧名とこの承認日を示す。ここで読んだ 2018 年の改名スレッドの 54 通は、
**ライセンスの名前も議論の対象になる**ことを示すもので、本文の承認審査が無かったことを意味しない。

### 何が起きたか

同一のテキストが **Free Public License 1.0.0** と **Zero Clause BSD (0BSD)** の 2 つの名前を
持ち、OSI のページは前者を正式名として掲げつつ *"There is a license that is identical to the Free
Public License 1.0.0 called the Zero Clause BSD License."* と注記していた。Rob Landley 氏が
改名を求め、**承認後の改名は OSI にとって前例が無かった**（Richard Fontana 氏・2018-10-15:
*"As far as I know this would be the first time the OSI has changed the reference name of an
OSI-approved license, post-approval."*）。

**名前は merits で争われた。**

> **Josh Berkus 氏**: I'm still not keen on calling anything "BSD" that has no historical
> relationship to Berkeley… **We should not be in the business of approving license names that
> deceive users. -1 from me.**

> **Simon Phipps 氏**: I share this concern. **BSD is not related to the license author's trademark**
> as far as I am aware.

> **Richard Fontana 氏**: one problem with the "Zero Clause BSD" name is that **the license is not
> textually based on any version of the BSD license** — rather, it is an alteration of the ISC
> license… **I do not think it's OSI's job to help with adoption of particular licenses.**

リスト上で Berkus 氏は棄権を表明し（*"Not going to stand in the way of
rough consensus… Abstain."*）、**Simon Phipps 氏（当時 OSI President）**は
*"the Board will vote on it when consensus emerges and the discussion quiesces."* と見通しを述べた。
**最終判断はこの見通しと分ける。** [2018 年秋の理事会議事録](https://opensource.org/meeting-minutes/minutes2018fallf2f)は
Zero-Clause BSD への改名を可決したと記録する（票数「9 対 0・棄権 0」は別の AI が議事録で読んだと書き、我々は写しを持たない）。
[Fontana 氏の 2018-11-14 の結果報告](https://lists.opensource.org/pipermail/license-review_lists.opensource.org/2018-November/003831.html)は、
リストで合意が無かったにもかかわらず理事会が改名したと明記する。
リスト上の棄権を理事会の棄権や、rough consensus による決定と取り違えない。

### ACD-1.0 に効く 3 点

**(1) 名前は審査される。** ドシエは条文を隅々まで敵対的に読んできたが、
**「Autonomous Commons Dedication」という名前そのものを一度も検査していなかった**（#112）。

**(2) 名前が「どちらか一方」を宣言している。** #110 で記録したとおり、Chestek 氏（委員・元委員長）は
[*"Which is it, a dedication to the public domain or a license? You can't have it both ways."*](rounds/2025-10-license-discuss-puwl-chestek-chatgpt-statement-observed.txt#L26-L27)
と問う。**我々の名前は "Dedication" と言い切っている** —— 一方 §4 は licence であり、
§4.4 は独立の許諾だと述べる。**反論が来る前に、名前の側で片方に賭けてしまっている。**

**(3) 名前を変える余地が構造的に無い。** §16.4 が名前と識別子を「1 つの固定テキストを指す」
ものとして本文の側から縛り、Check 453 がその本文を pin する。**改名は別の instrument を作ること
と同じ**である。0BSD は承認**後**に改名できたが、記録された決定主体は理事会であり、
リストの合意を必須にした例ではない。この事例だけで ACD の本文の名称規定や凍結が変更されるわけではない。

### 「Commons」と「Dedication」—— 主張ではなく実測（SPDX License List 3.28.0・2026-09-09）

2018 年にリストが反対した形は「**その名前が想起させるものと、実際の由来が一致していない**」で
あった（BSD の名を持つが ISC 由来のテキスト）。**では我々の名前は何を想起させるのか。**
**主張せずに数えた** —— SPDX License List の **727 件**（うち OSI 承認 149 件）を機械で走査した。

| 実測 | 結果 |
|---|---|
| 名前に **"Commons"** を含む | **58 件。内訳は Creative Commons **55**、Open Data Commons **3**。**それ以外は 0 件** |
| 名前に **"Dedication"** を含む | **2 件のみ** —— `CC-PDDC`（Creative Commons Public Domain Dedication and Certification）と `PDDL-1.0`（Open Data Commons Public Domain Dedication & License）。**どちらも OSI 承認ではない** |
| 識別子 `ACD-1.0` / `ACD` / `LicenseRef-ACD-1.0` | **いずれも未使用**（OSI の review-process が求める *"unique name"* を、識別子の側では満たす）|
| 名前の衝突 | 無し。最も近いのは `CAL-1.0`「Cryptographic **Autonom**y License」で、語幹を共有するだけである |

**この 4 行が言うこと。**

1. **"Commons" はこのリストでは一般語として使われていない。** 58 件すべてが 2 つの組織
   （Creative Commons / Open Data Commons）の名前である。**"commons" が
   "tragedy of the commons" のように CC より古い一般語であることは事実だが、
   *SPDX の名前空間では* 例外なく組織標識として使われている** —— この区別を落とすと、
   自分に都合よく読むことになる。**これは #112 の懸念を、主張から実測へ変える。**
2. **`PDDL-1.0` は "Public Domain **Dedication & License**" と名乗っている。**
   委員長が *"You can't have it both ways"* と言った当の組み合わせを、**名前の中で明示している
   既存の instrument が在る**（#110 / #1.61）。**先例が無いわけではない。**
3. **ただしその 2 件はどちらも OSI 承認ではない。** *"Dedication" を名前に持つ OSI 承認
   ライセンスは 0 件である。* **ここには読み方の但し書きが要る** —— CC0 の SPDX 名は
   「Creative Commons Zero v1.0 Universal」で "Dedication" を含まないが、**中身は献呈である**。
   つまりこの 0 件は**命名の慣行の反映**でもあり、承認可能性そのものの指標ではない。
4. **識別子は空いている。** #108（REUSE 適合名 `LicenseRef-ACD-1.0`）が指す名前も未使用である。

**なお言えないまま**: 「Commons」が商標上の問題かどうか。**判断には弁護士が要る**（弱点 1）。
**近いことと問題であることは別**である。ここで増えたのは、**近さが実測になった**ことだけである。

---

## 1.66 同じ日に、同じ窓口へ、正反対の形の提出が出た —— PSF-2.0（2026-09-09）

**比較できるのは形だけだが、その形が我々の弱点と正面から対応している。**

### 何が出されたか

**Max Mehl 氏**が `license-review` へ **PSF-2.0**（Python Software Foundation License 2.0）を
提出した。**約 270 語**。構成は ——

| 含まれるもの | 含まれないもの |
|---|---|
| 名称と SPDX 識別子 | **OSD の逐条的な言明** |
| 本文の text part 添付 | **提案する tag** |
| steward の特定（**本人ではなく代理**。PSF に資力が無いと明記）| **法的レビューの有無** |
| **採用実績 3 プロジェクト**（Jython / cx_Freeze / PDFeXpress）| **既存で埋まらない gap** |
| 既承認ライセンス（Python-2.0.1）との関係 | **最近似の承認済ライセンスとの比較** |

そして [*"I hope to have provided all required information"*](rounds/2026-09-09-license-review-psf-submission-observed.txt#L45-L45)（このメールの差出人は Max Mehl 氏で、財団自身による完備確認ではない。同氏は財団側に手続を進める余力がなく、自分が進めることを歓迎された経緯を説明している） と書いている。

### 我々にとっての意味 —— 2 通りに読めて、両方書く

**(1) 形の完全さでは我々が上回る。** #97 で足した項目（OSD 3/5/6/9 の名指し / ScanCode 識別子 /
提案 tag）は、**同日の、直前の提出が承認された経験者の提出には無い**。
**我々のパケットは、今日この窓口に出された提出より完全である。**

**(2) だが完全さの尺度は類型で違う。** PSF-2.0 は数十年使われ、既承認ライセンスの構成要素で
ある。**gap / 比較 / 法的レビューの問いは、そもそも生じない。** 彼が依っているのは
**採用実績**と**先例**で、**我々にはどちらも無い**（#2 / #113）。

**この 2 つを並べると、リストを通る道が 2 本あることが見える。**

| 道 | 依るもの | 我々 |
|---|---|---|
| A | **テキストが正しいこと** | **これしか使えない** |
| B | **既に使われていること** | 採用 1 件 —— 使えない |

**#113（「法的レビューか、相当の実使用か、どちらか」）はこの構造の言い換えである。**
Mehl 氏は B で通り、我々は A で通すしかない ——**そして A は、B より遅く、より厳しく読まれる。**

### establish しないこと

- **「短くてよい」の証拠ではない。** 彼が短く書けるのは、**長く説明すべきことが無いから**である。
- **彼の提出が承認される保証も無い**（本節は形の観測であって結果の予測ではない）。
- **同日という一致は偶然である。** 1 件の同時代例から傾向を読まない（#109 の教訓）。

## 1.105 日本発の提出を初めて開いた —— 止めたのは本文ではなく翻訳の証明だった（2026-09-22）

**きっかけはオーナーの指摘**（*「世界中で議論するのに、日本人不在はおかしい」*）。
**⚠ 当初これを「推論」と書いたのは誤りで、本人が同じ時間に訂正した** ——
*「私は私でレビューしてるから、日本人が居るのは知ってたよ」*。**本人はアーカイブを自分で読んでおり、
知っていた。** **我々がしたのは数えることだけである** ——`license-review` / `license-discuss` のアーカイブ 314 file・
差出人 633 人を数えると、**日本の参加者が実在する**: 佐渡秀治氏 38 通（**ドシエが既に 9 file で引用**）、
**Yutaka MATSUBARA 氏 25 通（`ertl.jp`・名古屋大 ERTL）——ドシエでの言及 0 件**、ほか 2 名。

**MATSUBARA 氏の 25 通のうち 23 通が 1 つのスレッドだった**:
**「For Legacy Approval: TOPPERS License」（2015-06-10 〜 2015-11-04・全 50 通）。**
**当時これを「記録に在る唯一の日本発の提出」と書いた。⚠ それは誤りだった（2026-09-25 に訂正・`against.md` #242）** ——**2009 年の IPA Font License v1.0 が在り、しかも承認されている**（§1.110）。**誤った原因は探し方にある** —— この節は**差出人のドメインから日本の参加者を数えて**辿り着いており、**提出名の側から数えると別の 1 件が出た。**

### 何が起きたか

- 提出は **legacy approval** 目的。ライセンスは**日本語版と英語版**を持つ。
- **理事たちは前向きだった** —— Josh Berkus 氏 *"I am +1 to approve as a legacy license"*、
  委員長の Richard Fontana 氏の License Committee Report（2015-10-13）も [*"I continue to regard the English-language version as worthy of OSI legacy approval."*](rounds/2015-10-13-license-review-fontana-committee-report-fpl-observed.txt#L63-L64)（2026-11-27 に帰属を訂正 —— 初稿は提出者側の要約と書いていた。d7 の照合で見つけた）。**同じ報告は翻訳の証明について厳しい側に立つと書いている**（次の項の *"on the side of strictness"* の文と同じ報告）。
- **止めたのは翻訳の証明である。** Richard Fontana 氏:
  *"We'd prefer to have an affidavit from a **professional translation service**. I realize that
  might be a little odd in this case, but the nature of this case also calls for **some extra care
  on our part**."* ——提出者が提案した「計算機科学と OSS に詳しい弁護士による検証」は**採られなかった**。
- 同じスレッドに **"International License category"** の語が在り、
  *"err on the side of strictness concerning the certified translation requirement,
  at least until we get more experience with the International License category"* と述べられている。
- **スレッドは 2015-11-04 で止まっている。**
  **⚠ 最初にこう書いたとき、corpus には 2016 年が丸ごと欠けていた** ——2015 と 2017 は在り、**続きが在るなら在る場所だけが穴だった**。**同日に 2016 年の両リストを取得して 測り直した**: 21 か月を取得（3 か月は月次 file 自体が存在せず 404）、**TOPPERS の言及は 0 件**。**「止まっている」は、いま 2015〜2016 を通して測った上での主張である。**

### ⚠ 確立しないこと

**却下されたとは書けない。** 止まっただけで、**取り下げたのか、リスト外へ移ったのか、
立ち消えたのかはアーカイブからは決まらない**（#91 / #139 と同じ形）。
OSI のライセンス API（126 件・**網羅ではない**）にも SPDX にも TOPPERS は無いが、
**不在は決定の証拠ではない。**

### ACD-1.0 に効くところ

1. **ACD-1.0 §15.8 は英語を正文とし、§16.5 は便宜訳の頒布を、翻訳と明示して英語が優先すると記す場合に許す**（ACD-1.4 では §15.4・§16.4）。**便宜訳が在ることと、非英語のライセンスが作品を規律することは別である。** TOPPERS で理事会が確かめようとしたのは、日本語のライセンスが単独で、または英語版とともにプロジェクトを規律するかであり、そうであればその日本語版を International License として審査に出すよう求めた（[Fontana 氏 2015-09-14 の原文](rounds/2015-09-license-review-toppers-fontana-official-japanese-counterpart-observed.txt)。`review-readings-6.md` §1.460 も参照）。専門翻訳業者の宣誓供述書を求めたという上記の記録は、その提出の扱いである。
   **現行の [OSI 審査手続](https://opensource.org/licenses/review-process) は、提出するライセンスが英語以外なら認証された英訳を求める。** 英語の正文に便宜的な日本語訳を添えて配るだけで、その要件が自動的に適用されるとは書いていない（2026-11-30 照合）。
2. **手続きが門番である**（§1.75 と同じ結論が、別の年・別の国・別の類型で再現した）——
   **5 か月・24 通を投じた提出者が、本文の評価ではなく証明の要件で止まっている。**
3. **我々に最も近い「国」の先例**であり、**steward は日本人で、ドシエの大半は日本語である。**

### ⚠ 逆側

**旧記述の適用条件を訂正する（2026-11-30）。** 「日本語版を配ったときだけ要件が発火する」とは、この規則と先例からは言えない。ACD は英語を正文とし、訳は便宜のためと定める。提出では、審査を求める版・言語と、他の言語の文書が何を規律するかを明らかにする。将来、作品を規律する非英語の公式版を別に設けるなら、その版をどう審査に出すかと認証英訳の要件を確かめる。便宜訳の頒布を許す ACD の条文自体から、OSI の手続上の証明義務を新たに導かない。**これは翻訳の品質確認が不要という意味でも、OSI が追加の説明を求めないという保証でもない。**


## 1.110 日本発の提出は 2 件あり、通った方には弁護士が付いていた —— IPA Font License（2009・承認）（2026-09-25）

一次資料は `rounds/2009-02-license-review-ipa-font-license-observed-*.txt`（41 通・3 部）。
**§1.105 が「唯一」と書いたのを撤回する根拠でもある**（`against.md` #242）。

### 誰が出したか

**2009-02-04、`mhmjapan.com` の Yuko Noguchi 氏 —— 森・濱田松本法律事務所の弁護士**が、
**独立行政法人情報処理推進機構（IPA）を代理して**提出している ——
*"On behalf of The Information-Technology Promotion Agency, Japan ("IPA"), we would like to submit
'IPA Font License v1.0' for OSI approval."*

**B1 にとっての意味は率直である。** 日本発の提出は 2 件あり、
**弁護士が付いた方（IPA Font・2009）は承認され、付かなかった方（TOPPERS・2015）は
翻訳の証明で止まった**（§1.105）。**n=2 なので因果は言えない。だが並べれば見える。**

### 何が論点になり、どう決着したか

初版は **difference file（差分ファイル）方式** —— 派生フォントは「元のフォント + 差分」でしか
配布できない —— を採っていた。**Perens 氏が OSD 2 で切った** ——
*"a step required to translate the program into a usable form ... must not take place until after
distribution. Thus it doesn't permit distribution of the compiled form, and doesn't pass OSD #2."*

**提出者は 1 か月で本文を 2 度書き直し、3 月 4 日に difference file の要求を全部落とした。**
Perens 氏 *"Please convey to your colleagues my appreciation for the excellent way they have
listened and responded to the objections."* Tiemann 氏 *"I hereby add my own affirmation that this
license appears to meet the criteria of the OSD in letter and in spirit."*

**⚠ これを「審査中は書き直してよい」と読んではならない。** 2009 年の運用であり、
**2026 年の process ページは「審査中は変更せず、取り下げて新版を出せ」と明文で述べている**
（`REVISION-PROTOCOL.md` §2）。**読めるのは「指摘に応じて落とした」という*姿勢*の方である。**

### 再利用の見込みが無いことは、却下ではなく分類で処理された

Chuck Swiger 氏 2009-03-27 —— *"the license seems to be fully OSD-compliant. It would be more
universal if 'Article 5 (Governing Law)' section could be removed, but as this license seems to be
fairly specific to IPA anyway, that might be a moot concern: regardless, **I would recommend
approval and placing it into the 'Non-reusable licenses' category**."*

**B2（採用実績 1 件）にとって、これは 2 つのことを同時に述べている。**
**有利**: 再利用の見込みが無いことは、**承認しない理由ではなく、収容先の問題として扱われた。**
**不利**: **その収容先は降格である。** ACD-1.0 は §16.3 と提出パケット §4b で
**「提出者専用ではない」ことを積極的に主張している**ので、この扱いは我々が求めるものではない。
**そして 2009 年の category 体系は現在のものと違う** ——現在の分類は
`review-labels.md` が扱っている。

### 主題適格（B15）にとっての逆側

**OSI はフォントのライセンスを承認している。** 主題は source code でも object code でもなく
**書体**だが、Cowan 氏がこう述べている ——
*"In the U.S., the appearance of a font is what is not copyrightable, nor is a straight
representation of the font ... **A vector font, however, is considered program code and therefore
copyrightable**."*

**線は「コードか否か」ではなく、「プログラムとして扱えるか / ソフトウェアに結びついているか」に
引かれている。** これは B15 にとって有利な材料である ——
2023 年の Mulan 不承認（*"open culture licenses are outside the purview"*）と並べると、
**フォント（承認）と文化的著作物（不承認）の間のどこかに線がある**ことが分かる。
**⚠ ただし線の位置は分からない。** そして **ACD-1.0 §1.2 が名指しする "audiovisual material" は、
フォントより Mulan の列挙に近い語である。**

### 2025 年の後日談 —— 同じ件名に 16 年後の 4 通が繋がっている

2025-09、IPA Font License で配布された MJ 明朝の WOFF 変換版に対し、
権利を承継した CITPC が配布停止を求めた件が `license-discuss` に持ち込まれた
（*"questions have arisen within the Japanese-speaking open-source community about whether the IPA
Font License fundamentally meets the definition of open source"*）。
**Shuji Sado 氏（Open Source Group Japan 会長）が答えている** ——
*"I don't see this episode as bearing on whether the IPA Font License v1.0 is 'Open Source.'
It looks like an **operational compliance issue** around redistribution conditions, **not a
challenge to the license's status**."*

**ドシエは佐渡氏を 9 file で引用しながら、このスレッドを引いていなかった。**
**承認を取り消す手続きは無い**（§1.88・取り消せないとまでは言えない —— 2026-12-01 に別の AI の訂正（PR 5800）に合わせた）という事実と、**承認後に「本当に open source か」と問われうる**
という事実は両立する ——**そしてその問いに答えたのは OSI ではなく、その言語圏の当事者だった。**

## 1.115 proliferation の反対は「すべてを与える」ライセンスにも向く —— そして「献呈 + 許諾の組み合わせ」は 2004 年に構想されていた（2026-09-27）

一次資料は `rounds/2004-09-license-discuss-allegro-giftware-observed-1of1.txt`（11 通）。
**Allegro ライブラリの "giftware" ライセンス** ——zlib ライセンスから 3 つの制限を全部外し、
[*"the source is completely free to use for whatever you want"*](rounds/2004-09-license-discuss-allegro-giftware-observed-1of1.txt#L30-L31)（Pschernig 氏が zlib との差として例示したのは、出所への参照を残さず部分を再利用し、元の名でも改変版を配布できることだった。同氏の発言はその許諾意図を確かめる材料になる） と作者自身が述べる、
**条件をほぼ持たない一枚もの**である。

### 「極端に寛容であること」は proliferation への抗弁にならない

Rick Moen 氏 2004-09-22 ——

> *"When a codebase uses a one-off licence, **even an extremely permissive one like yours**,
> cautious people will not be not be able to assess its fitness for their needs and compatiblity matrix
> without studying it carefully. Whereas, if for example you use the standard MIT/X licence, those
> characteristics are already known, and **newcomers need see only the licence's name to know them
> implicitly**. **Inventing one-off licences without a really, really compelling reason is pretty
> much always a bad idea, and hurts your project over the long term by needlessly putting it in a
> ghetto of your devising.**"* [sic: "not be not be"・"compatiblity"]

**これは #84（Landley 氏の fungibility）と同じ問いだが、向けられた相手が違う** ——
**あちらは「PD 等価はすでに 0BSD がある」、こちらは「どれほど寛容でも、新しい名前は読む費用を作る」。**
**ACD-1.0 は 16 節 82 条であり、Allegro の一枚ものより読む費用がはるかに高い。**
氏が名指しした費用（*"assess its fitness ... without studying it carefully"*）は、
**我々の B13（reviewer の理解コスト）と B2（採用）そのものである。**

**我々の答えは「寛容だから」ではありえない** —— gap（B10）でしか立たない。
**この 2004 年の一文は、その一本足であることを外から確認させる。**

### 「献呈 + 許諾の組み合わせ」は、2004 年に構想されて提出されなかった

同じスレッドで Alex Rousskov 氏 2004-09-24 ——

> *"A Public Domain dedication is not on the OSI licenses list **because it is not a license**.
> As with virtually any legal document, **enforceability of Public Domain dedications have been
> questioned**. ... When they add a few hours to the day, **I might submit a 'Public Domain or
> whatever license you want' dedication/license combo for OSI approval**."*

**ACD-1.0 §3 + §4 は、その combo である。**
**有利な読み**: 我々の構造は奇をてらったものではなく、**この問題を見た人が 22 年前に
「出すとしたらこの形」と述べた当のもの**である。
**⚠ 逆側を同じ重さで**: **構想されたが出されていない**ことは、
**「誰も必要としなかった」とも「誰も時間を割かなかった」とも読める。**
氏自身が理由として挙げたのは後者（*"When they add a few hours to the day"*）だが、
**それは本人の弁であって、22 年のあいだ誰も出さなかったことの説明ではない。**

### §3 の中核問題が、ここでも同じ形で出ている

John Cowan 氏 —— *"It's a matter of dispute whether **it's even possible to make something public
domain**, at least in the U.S., except by operation of law (that is, the passage of time).
**Actual public-domain code, like that written by U.S. government employees, actually is Open
Source**, though."*
Rick Moen 氏 —— *"works without explicit licence indications are **not (any more) public domain,
but rather are proprietary by default**"*（ライセンス表示がないことだけで、保護対象の著作物が public domain になるわけではない、という趣旨として読む）。

**前半は Engelfriet 氏 2004-02 の人格権論（`review-precedents.md` 既収）と同じ問題**で、
**後半は、著作権保護の要件を満たす著作物について、§3 が「何もしない」ことと違う理由**を示す。
**表示を付けないことだけで、保護される著作物が public domain になるとは限らない。一方、沈黙だけで、あらゆる素材が著作権で保護されるとも決まらない。**

**無方式主義と保護要件を分ける（2026-12-01、AI（ChatGPT）による一次資料照合）**: [ベルヌ条約](https://www.wipo.int/wipolex/en/text/283698) 5(1)・(2) は、本国以外の同盟国で条約に基づき保護される著作物の権利の享有・行使に方式を求めず、5(3) は本国での保護を国内法に委ねる。2(2) は、固定を保護の条件とする国内法を許す。例えば [17 U.S.C. §102(a)・(b)](https://uscode.house.gov/us/usc/119-118/t17/s102/) は、独創的な著作物が有形の表現媒体に固定されることを定め、アイデア・手続・方法等には著作権の保護を及ぼさない。米条文は 2026-10-07 までの法律を含む公式掲載版を確認した。この引用だけで、ACD の対象物すべてに著作権が成立し、§3 による放棄が必須だとはいえない。個別素材の保護対象性・他の権利の有無は別に確かめる。この条文照合は著者本人・弁護士の検討完了を意味しない。


## 1.131 単独の起草者・寛容型・翻訳の提出が「決まらないまま」消えた —— Russian Permissive Free Software Licence（2014）と、2015 年の未決定 11 件（2026-11-01）

**#243 の未読在庫を「我々の類型に近いもの」から読んだ 1 本目。** 一次資料は `license-review` 2014-03〜05 / 2015-06 / 2015-09 のアーカイブ（2026-11-01 にローカルの取得済みコピーで読んだ）。

**提出の形が我々に近い。** 提出者 Vladimir Slyshchenkov 氏は 2014-03-16 に *"The license was drafted **by me upon my own initiative**"* と述べ、英語版について 2014-04-16 に *"**The English version was also proofread by a UK lawyer** (who however did not know Russian)"*。**寛容型・新規という点は ACD と共通する。起草者の属性は同じではない。** この提出者は自ら起草した人間の弁護士であり、ACD の条文は人間のオーナーの目標・全体方針の下で AI が起草した（`submission.md` §E.1）。ACD の起草を非母語話者の人間によるものとは説明しない。独立した英語の編集レビューや法的レビューの記録が無いという ACD 側の課題は残る。

**委員の反応は条文の個別論点ではなく、構造だった。** Richard Fontana 氏 2014-04-13 ——

> *"I almost feel like you wrote **three different licenses here and combined them into one**. ...
> Here I see **different sections covering similar subject matter** (for just one example,
> limitation of liability seems to be addressed a few different ways at different points in the
> text) and I'm concerned that there may be **subtle contradictions between different parts of
> the license that seem to address the same issue**."*

**結果は決定ではなかった。** 提出者は 2014-05-29 に催促したが、Fontana 氏は 2015-06-02 の「Outstanding license submissions」で、この提出を含む 11 件を *"arguably a formal request for OSI approval, with no indication that there was anything formally lacking in the submission, yet ... **I believe no decision was ever made on any of them**"* と列挙し、*"For at least one or two, it is likely that **the license submitter gave up**"*、*"a clear decision ought to have been made nonetheless"* と述べている。

**我々にとっての意味（不利）**: **(1) ACD は意図して「同じことを 3 回言う」構造を持つ**（§3 放棄 / §4 許諾 / §5 不行使、1.0〜1.3 の §8.6 は *"Copyright is protected here three times over"* と自分で述べていた —— 1.4 はこの文を削った）。Fontana 氏が懸念した「同じ事柄を扱う部分の間の微妙な食い違い」は、**ACD で現に起きていた** —— 2026-11-01 の外部監査と確定前検証が、§2.4 と §8.6（E42・SELF-AUDIT §3p）、§11.4 と §5.2(d)（E43）、§11.4 と §16（E44）の 3 組を見つけ、1.4 草案で直した。**重ねた層の数だけ、層の間の食い違いを検査する面が増える。** **(2) 形式の整った提出でも決定が出ないことがある。** register の「留め置き」（`board-decisions.md` §2a・NOSA 2.0 / TGPPL / YATeam）と同じ類の、もっと静かな形である。

**⚠ 逆側（同じ重さで）**: **(1) ACD の重複は宣言されている** —— §2.4 が独立性を、§8.6 と §12.2 がそれぞれ独立の足場として並んで立つことを本文で述べ、読者は「似た条が並んでいる理由」を条の中で読める。Fontana 氏が困ったのは、理由の書かれていない重複と翻訳の不確かさの合わせ技だった（氏自身が独立の翻訳を求めている）。**ただし宣言は食い違いを防がない** —— 上の 3 組は、宣言があるのに起きた。**(2) 2015 年の手続きは今と違う** —— 2026-05-22 以降、委員会は応答しない提出者を理事会の議決なしに却下でき（`board-decisions.md`）、2015 年のように「誰も決めない」まま残る形は減っていると読める。ただしそれは**却下で決まる**方向の変化であって、我々に有利とは限らない。**(3) 「提出者が諦めた」が決定の不在の一因と書かれている** —— Fontana 氏は *"not having the tenacity of, say, Messrs. Geurts or Wright"* と、粘った提出者の名を挙げている。**応答し続けることは、決定を得る条件の一つである**（我々は投稿経路が閉じている間それができない —— register B14）。

**この節が establish しないこと**: Fontana 氏の構造の懸念が ACD に向けられたことは一度も無い（ACD はこの list で審査されていない）。**似た形の提出に同じ委員が述べたこと**であって、ACD への判定ではない。

**潰し方**: 確定前の敵対的検証（`OSI-APPROVAL-PLAN.md` §4 段 7）に「**重ねた層どうしの食い違い**」を独立のレンズとして置く —— 同じ事柄を扱う条の組（§3/§4/§5、§8.1/§8.4/§8.6、§12.1/§12.2、§11.4/§5.2(d)/§16）を列挙し、組ごとに射程・発動条件・限定語を突き合わせる。**合否**: 組を列挙してから当てたか（今日の 3 組は、組を列挙せずに別々のレンズで偶然見つかった）。

## 1.132 #243 の残り 6 件 —— 新しい不利な事実は無く、既存の 2 つの読みに独立の出典が付いた（2026-11-01）

**§1.131 に続き、ドシエ未言及の提出から我々の類型に近い順に読んだ**（Anonymous Hero / Chicken Dance / Iggy Wanna / beer-ware / Forget Me Not / Public Software License。2008〜2014・ローカルの取得済みアーカイブ）。**clean も記録する。**

**(1) 「承認済みは今の基準を教えない」に、当時の license approval committee の委員長の言葉が付いた。** Russ Nelson 氏 2008-05-27（Iggy Wanna）——
*"You are trying to understand the Open Source Definition **by looking at the licenses we have approved. This doesn't work.** ... **Just because we approved a license once doesn't mean that we would approve the same, much less a modified, license again.**"*
`AS-OF.md` は同じ趣旨を Dillard 氏 2006-07-14 で記録しており、**これは決める側からの 2 つ目の出典**である。**我々の先例の使い方（Unlicense / IPA Font / Unicode）に対する正面の警告**で、ドシエが先例を「通った根拠」ではなく「論点がどう扱われたかの記録」として書いているのはこのためである。

**(2) 「献呈 + 法的な強制力を持たない依頼」の形を、2008 年に当時の license approval committee の委員長が自分で書いていた。** Nelson 氏 2008-01-11（beer-ware）——
*"What is the purpose in having a license? **Why not simply put your code into the public domain?** Clearly, people license code because they want to put conditions on the distribution of the code. ... If they simply wanted to put forth moral conditions on the code, **they would do so in the public domain dedication**"* と述べ、例として *"The Moral Rights Public Dedication"*（*"I am not going to rely on the use of the legal system to enforce the below restrictions ... therefore I am putting this code into the public domain"*）を書いて見せている。
**ACD の §3（献呈）+ §10.3（依頼は条件ではない）は、この形と同じ構造である。** **⚠ 逆側**: Nelson 氏はこれを冗談めかした反論の中で書いており、**承認できる形として提案したのではない** —— 問いの前半（*"Why not simply put your code into the public domain?"*）は、むしろ「なぜ献呈だけで足りないのか」を我々に問う形で、その答えは §4 の独立の許諾（献呈だけでは OSI が承認しない・`against.md` #3）である。

**当たらない、または既知のもの**: Anonymous Hero（2008・作者の表示を**禁じる**ライセンス。Nelson 氏 *"A license that binds users? I don't think that will fly."* —— ACD は表示を求めず（§10.2）、Dedicator の名を挙げることも禁じない（§11.2））/ Chicken Dance（2011・冗談の提出）/ Public Software License（2014・MIT / PostgreSQL に近い寛容型。Berkus 氏が「既存の MIT / BSD で足りない理由」を求め、Villa 氏が法的レビューと proliferation 分類の申告を求めた —— どちらも既知の論点で、`against.md` #84 と register B1 が扱う）/ Forget Me Not（2012・このアーカイブには提出文しか無く、決める側の発言が無い。§1.131 の 2015 年の「未決定 11 件」に含まれる）。

**この節が establish しないこと**: (2) は承認の見込みではない。2008 年の会長が「同じ構造を思いつく」ことは、その構造が審査を通ることを意味しない。

---

## 1.138 CC0 の審査を本体から読んだ —— 反対は特許に集まり、放棄と許諾の構造は争点にならなかった（2026-11-07）

**ACD に最も近い先例の本体を、ドシエは読んでいなかった。** 2012 年の 4 本である ——
*"Submitting CC0 for OSI approval"*（103 通）/ *"CC withdrawl of CC0 from OSI process"*（44 通）/
[*"Request for consultation with CC on patent issue"*](rounds/2012-01-to-04-license-review-cc0-cited-observed-2of2.txt#L191-L191)（この照会への言及で Fogel 氏が報告した進捗は、Creative Commons が回答を起草中というものだった。勧告を出す判断は未解決の問いが残っていると明記した）（30 通）/ *"Non-binding straw poll: Do you think CC0 should be approved?"*（25 通）。
1 本目から引いていたのは Perens 氏の 1 か所だけだった（8 語連鎖で照合した。他の一致は CC0 の条文と法律の文面である）。引用が 1 行でもあるスレッドは未読の集計に出ないので、
#233 の測定はこれを拾わなかった。原文は `rounds/2012-01-to-04-license-review-cc0-cited-observed-*`
（引用した 27 通）と `rounds/2012-03-license-review-cc0-straw-poll-observed-*`（意向調査の全 25 通）に置いた。

### 意向調査の結果

理事会へ License Committee の結果を報告した Karl Fogel 氏が、Creative Commons の撤回のあと 2012-03-02 に取った。
*"the approval process is not a matter of majority vote"* と断ったうえで、
*"the 4a objection (or any other problem)"* が却下に足りるかを問うている。手で数えた結果は次のとおり。

| 票 | 人数 | 誰か |
|---|---|---|
| −1 | **13** | Perens / Ingo / Piana / Sherrill / Swiger（*"for now"*）/ Fontana / Wielaard / Evans / Berkus / DiBona / Markham / Zumbrunn / Scott |
| +1 | **8** | Cowan / Tzeng / Glaser / Rosen / Perrin / Wilson / Terekhov / Boettiger |
| 条件つき | **1** | Nelson（[*"+1 or -1 if we also deprecate any license without an explicit patent grant"*](rounds/2012-03-license-review-cc0-straw-poll-observed-1of2.txt#L232-L234)（Nelson 氏の反対票には、明示の特許許諾を欠く他のライセンスも廃止予定扱いにするなら、という条件が付く。CC0 単独への無条件の反対票には算入できない））|

残る 3 通は Fogel 氏の 2 通と Swiger 氏の返信で、票ではない。

**−1 の 13 人は全員、理由に特許か clause 4a を含めている。放棄と許諾の構造を理由にした人はいない。**
Ingo 氏は *"it seems likely that this is the only problem and there are no others"* と述べ、
Swiger 氏は −1 のまま *"The CC0 is OSD-compliant."* と書いた。Perens 氏だけ別の理由も足しており、
それは構造ではなく目的である（*"not primarily intended for software, but for scientific data"*）。
Fogel 氏は +1 の暗黙の理由を *"that the license fallback portion of CC0 is OSD-compatible"* と書いた ——
評価の対象は許諾の部分だった。ACD ではそれが §4 にあたる。

**2 人は要件を逆向きに述べている。** Markham 氏 *"any newly-approved open source license needs a patent grant"*、
DiBona 氏 [*"I don't think that any new licenses should be approved unless they include patent clauses"*](rounds/2012-03-license-review-cc0-straw-poll-observed-2of2.txt#L162-L163)
（議事録が引いた文である）。

### 最初の反応と、異議を出した本人の回想

初日の反応は *"CC0 is an open-and-shut open source license."*（Cowan 氏）、
*"Clearly an open source license."*（Nelson 氏）、fallback と免責の条を
*"a competently written and valid permissive licence"* と呼んだ Moen 氏である。
Fontana 氏の最初の問いも *"I'm not suggesting that CC0 does not meet the OSI definition"* から始まる。
Fogel 氏は撤回のあと [*"I too thought it was basically an open and shut case"*](rounds/2012-01-to-04-license-review-cc0-cited-observed-2of2.txt#L528-L528) と振り返り（同じ文は [*"but the more I saw of some of the legal points being made"*](rounds/2012-01-to-04-license-review-cc0-cited-observed-2of2.txt#L528-L529) … [*"the less comfortable I was with the odd patent"*](rounds/2012-01-to-04-license-review-cc0-cited-observed-2of2.txt#L530) *position* と続く。支持が弱まった過程を述べる文である）、
[*"the discussion has *not* revealed with certainty that CC0 is not approvable."*](rounds/2012-01-to-04-license-review-cc0-cited-observed-2of2.txt#L543-L544)（Fogel 氏は 4(a) がどの程度問題かを調べるよう求めていた。「承認不能と確定していない」という時点の発言を承認勧告には算入できない） と書いた。
Phipps 氏は *"I would rather see CC0 as it stands now approved so that OSI's list includes a public domain dedication."* と述べている。

Fontana 氏は 2019 年に経緯を語った（`rounds/2019-05-license-discuss-cc0-retrospective-observed.txt`）。
*"I do seem to recall being the person who called attention to the patent language."*、
*"I was not troubled by the idea of approval of CC0 as such."*、そして
*"I suspect OSI would have approved CC0 if, er, someone hadn't inconveniently brought up the whole patent issue."*

### 「dedication」という名前について

Fogel 氏 2012-01-02（提出の前・**理事**: 2012-03-07 の理事会の議事録（https://opensource.org/meeting-minutes/minutes20120307）の理事の一覧に Director として在り、同じ議事録の License Committee の項の報告者。2012-01 にも理事だった —— `review-readings-7.md` §1.506・2026-12-03 に採掘が確かめた）: *"The fact that one is called a "license" and the other is called a "dedication" does not lessen their essential similarity: they are promises that certain monopoly powers will not be enforced.  Those sorts of promises are what the OSI evaluates and sometimes approves."*
続けて [*"We could decide, for other reasons, not to evaluate any PD dedications.  I just don't think we should decide that on the basis of nominalism."*](rounds/2012-01-to-04-license-review-cc0-cited-observed-1of2.txt#L147-L148)（Fogel 氏が取り上げたのは、文書が含む約束を審査できるかという問いだった。名称以外の理由で公有化文書を扱わない可能性は明示的に残している） と述べる。
**B6（名称）と #112 への、決める側（当時の理事で License Committee の報告者）の発言である** —— 理事の個人の発言で、理事会や委員会の決定ではない。

### 同じ審査が、ACD の形へ向けた問い

特許の除外を外して特許を明示的に含める形は、このとき実際に論じられた。
Evans 氏 *"a CC00 or CIP0 public domain dedication that additionally includes patent right abandonment as well?"*。
これに Fogel 氏と Nelson 氏が問いを返している。**ACD が答えるべき問いの一覧であり、1 問ずつ条へ当てた。**

| 問い | ACD の答え（1.4 草案） |
|---|---|
| Fogel 氏 *"would it just be about abanding patent rights for the code as released by the original licensor, or would it mean abandoning patent rights on derivative works?"* | 両方である。§8.1 は *"anything derived from it"* に及び、侵害の原因が、Dedicator が提供したときの Work に含まれる内容である場合に限る（派生物で加えた部分には及ばない） |
| Nelson 氏 *"What about people who have made slight changes to the code? Is it still "this code"?"* | 同じ。変更の大小ではなく、侵害の原因が元の内容かどうかで決まる。足された内容には及ばない |
| Nelson 氏 [*"What about somebody who has made sufficient changes to the public domain code to be able to claim a copyright. Does the patent waiver still apply to them?"*](rounds/2012-01-to-04-license-review-cc0-cited-observed-1of2.txt#L638-L640) | 同じ。§8.1 の基準は著作権の有無を見ない |
| Nelson 氏 *"What about people who reinvented that algorithm and are infringing the patent?"* | 及ばない。独立に作ったものは *"derived from the Work"* ではなく、Work を使っていないので §8.4 の第 1 文（*"resulting from that use"*）にも当たらない |
| Nelson 氏 *"What about somebody who got a copy of the public domain code without the license. Does the patent waiver still apply to them even though they don't have or need the license to which it is tied?"* / Fogel 氏 *"to whom would any waiver of patent rights apply then?"* | 及ぶ。§8.1 は鎖を伝わらず、Dedicator から「You」へ直接与えられる。§2.3 は受諾の行為を要せず、§10.2 は本文の保持を求めない（`review-responses-clauses.md` の *chain of custody* の問答）。識別子が残る写しには §16.2 の *"whether or not a copy of this text accompanies the work"* も当たる。1.4 草案は §2.3 で、許諾を持つのに Dedication を知る必要が無いと述べる（`ACD-1.4-CHANGELIST.md`）。**費用は残る**: 由来を示す手がかりが写しに残らないことがあり、契約として読む法域で知らない者が許諾を持てるかは法の問いである（`QUESTIONS-FOR-COUNSEL.md` 問 1 (g)）|
| Nelson 氏 *"With no copyright license, there is no patent license."* | §8.1 は著作権の許諾に依存しない（§2.4）。Dedicator が保持する特許を、それ自体として許諾している |
| Perens 氏 *"either an abandonment of rights OR acquiescence, but not both"* | §4.4 と §2.4。許諾は放棄の代替ではなく、並行して働く（`comparison.md` §1.4）|
| Perens 氏 *"I am not as concerned about the n-1 people who can still sue a developer over patents as I am about the successors to the party that uses the CC0 dedication."* | §2.8 は、法の許す最大限で、承継人と、§8 が及ぶ請求項の譲受人を拘束する |
| Perens 氏 [*"a party that has licensed a patent and dedicates the software exercising that patent is obligated to help the licensee of the patent to prosecute the party using the software"*](rounds/2012-03-license-review-cc0-straw-poll-observed-1of2.txt#L63-L65) | §8.6 は他者の主張を *"authorise or assist"* しないと約束する。献呈の前に請求項を譲渡していれば Dedicator はそれを持たず、及ばない（献呈の後の譲渡なら §2.8 が、法の許す限りで譲受人を拘束する）。独占実施権を与えただけなら Dedicator は持ち主のままで §8.1 の語には当たるが、与えられるのが残っている権利だけかは法の問いである（§8.5 の *"controlled"* の定義は *"owned"* に掛からない）|

### 逆側

- **票は −1 が多い。** 13 対 8 で、委員会の報告は *"Recommend disapprove"* だった。Phipps 氏の *"a majority view supporting CC0"* と Tzeng 氏の *"the list was in favor of approval"* は、この集計と一致しない。「リストは賛成だった」とは書けない。
- **ACD の形そのものへの反対が記録にある。** Nelson 氏 *"A patent license is antithetical to a public domain declaration."*、[*"Am pretty sure that tying a patent license to a public domain declaration is not a good solution."*](rounds/2012-01-to-04-license-review-cc0-cited-observed-2of2.txt#L157-L158)（`against.md` #288）。Fogel 氏も *"It gets messy really quickly :-)."* と述べた。
- **構造が争点にならなかったのは、特許が先に当たったからかもしれない。** Ingo 氏も *"didn't try hard to find more problems"* と断っている（続きは [*"But it seems likely that this is the only"*](rounds/2012-03-license-review-cc0-straw-poll-observed-1of2.txt#L157) *problem* で、同氏の見立ては「ほかには無さそう」である）。特許の除外を除いた CC0 を審査した人はいない。Scott 氏は放棄の部分を *"statement of forbearance"* と呼び、それだけでは足りないと読む。ACD では §3 ではなく §4 がこれに答える。
- **求められた形は短かった。** Evans 氏は *"a 10-15 line "MIT" style copyright *and* patent public domain dedication"* を求め、CC0 すら *"simply too long"* と書いた。ACD はそれより長い（B3）。
- **法律家の支えが前提とされていた。** Phipps 氏 *"this will only happen if someone who does write licenses thinks it through with support from legal professionals and then submits it for approval."* ACD にはそれが無い（B1）。
- **Fontana 氏の回想は本人の推測である。** *"I suspect"* であり *"I have not reviewed the thread"* と断っている。同じ回想は、CC0 の承認が OSI の見解と *"inconsistent"* だったとも述べる。
- **FAQ の該当文は争われている。** 書いたのは Fogel 氏で（2012-04-03 *"I hope I've reflected the general consensus of the License Review committee accurately"*）、Fontana 氏は 2019 年に *"may not fully reflect the current view of the OSI board"* と述べ、Tzeng 氏は *"a significant overstatement"* と呼んだ。原因の根拠としては、議事録と撤回文の方が強い。
- **どれも 14 年前の発言で、OSI を拘束しない。**

### 需要の記録

Evans 氏 2012-02-25: *"an instrument that is succinct, covers patents as well as copyrights, is both a dedication and fallback doesn't exist.  If it is created, I'd imagine many people will "cut over"."* 1 人の見込みであり、採用の証拠ではない。同じ通で挙げた 5 条件のうち（短い / 特許まで / 仮名で使える / 謝辞を許す / 免責）、ACD は短さと仮名以外の 3 つを持つ（§8 / §11.2 / §13・§14。仮名での適用は本文が妨げないが、明文は無い）。そのあと Unlicense と 0BSD が承認されたが、どちらも特許を明示していない。

### この節が establish すること、しないこと

**言えること**: 最も近い先例で、記録に残る反対は特許に集まっていた。ACD はそこを明示的な許諾へ置き換えている。**言えないこと**: 特許を足せば通る、とは言えない。同じ形を審査した記録は無い。

**2026-12-24 補い（`ACD-1.0.review-readings-14.md` §1.602）**: 審査の 1 か月後の理事会の記録。委員会の担当の Fogel 氏は 2012-04-04 の報告に [*"Added agenda item for face-to-face meeting to talk about how we do license review, spurred by CC0 result (in which I do not have confidence)."*](rounds/2026-12-23-osi-board-minutes-2012-04-04-snapshot.txt#L76-L76) と書き、[*"the actual number of qualified lawyers chiming in is very small. If we had professional help, would the CC0 outcome have been the same?"*](rounds/2026-12-23-osi-board-minutes-2012-04-04-snapshot.txt#L123-L123) と問うた。**逆側**: どこに自信が無いのかは書かれていない。同氏は 1 か月前に不承認を勧めると報告していた。CC0 は提出者の取り下げで終わり、理事会が却下を議決した記録は無い（§1.602 の逆側 4）。


## 1.614 先例の日付・発話主体・決定状態の証拠レベル（2026-12-30）

**先例の読みは、引用の意味だけでなく、その出来事がいつ・誰の立場で・どの状態まで確認できるかを分けて記録する。** 一次資料の写しがあること、提出者の記録に日付があること、理事会が決定したことは同じではない。日付や資格を一つでも推測で補って「OSI の先例」と呼ぶと、反対・承認の重みを過大に見積もる。

| token | 最低限の証拠 | 言えること | 言えないこと |
|---|---|---|---|
| PRIMARY-CONFIRMED | 原文 URL または保存した逐語写し、取得日、発話主体の署名・役職を照合済み | その文がその日時・主体から出たという限定的な事実 | OSI 全体の規則、委員会・理事会の決定、ACD への同一適用 |
| SECONDARY-RECORDED | 本ドシエや別資料に日付・要約があるが、原文をこの回に再確認していない | 既存記録にそう書かれているという履歴 | 原文の逐語、正確な日付・資格、承認／却下の根拠 |
| UNCONFIRMED | 原文・写し・決定記録のいずれかが欠ける、または状態が推測 | 未確認の問いとして残っていること | 先例、規則、承認理由、確率の根拠 |

### 適用と反例

1. 先例の行ごとに token、根拠 URL／写し、取得日、発話主体（個人・委員・理事・委員長・理事会）を置く。役職が当時のものか不明なら UNCONFIRMED とする。
2. 「提出」「審査中の返信」「撤回」「委員会勧告」「理事会決定」を別状態にする。後の状態を、前の状態が起きた証拠として推測しない。
3. PRIMARY-CONFIRMED でも、その人の個人意見を OSI の公表規則へ昇格させない。規則は公式ページ、決定は決定記録で別に照合する。
4. 後から原文を取得できたら、過去の SECONDARY／UNCONFIRMED の表示を消さず、取得日と差分を追記する。反対向きの文が見つかっても先の有利な文を隠さない。

**具体例（AI-MIT / AIAL-1.0）**: 2026-03-12 の提出と 2026-03-15／17 の返信は原文リンクで確認できる一方、2026-03-19 の撤回日はこの回に撤回原文を再取得できていない。撤回日を PRIMARY-CONFIRMED として「7 日で審査が終わった」とは書かず、SECONDARY-RECORDED または UNCONFIRMED のまま、提出・事前議論・撤回確認を分離する。

**未確認・不利な側**: この台帳は個別の先例を増やさず、OSI の判断を推測せず、法律家の確認を代替しない。保存写しの欠落、リンク切れ、役職の時点差、アーカイブの非公開部分、委員会と理事会の記録差は残る。証拠レベルが高くても、ACD の条文が同じ結果になることや承認を保証しない。

**作成: OpenAI Codex (ChatGPT) · AI-generated**（元 PR 22151 の §1.139 を、gap-measurements の既存 §1.139 との重なりのため §1.614 に付け直した・Claude（採掘））

**反映**: なし（記録の規則で、審査者の読みではない）
