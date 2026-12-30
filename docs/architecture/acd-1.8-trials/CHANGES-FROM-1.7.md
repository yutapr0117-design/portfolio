# ACD-1.8 草案 —— 1.7 からの変更の一覧

基準: `LICENSES/ACD-1.7-DRAFT.txt`（固定の commit 2b46b9f000）。本文の語数 **5,251**（区切り線より下・空白区切り）。1.8 の語数の上限は議題 114 の 5,644。

## 変更（採ったもの）

| # | 条 | 何を | 語数の差 | 採った議題 | 材料の作成 |
| --: | :-- | :-- | --: | :-- | :-- |
| 0 | 冒頭・10.1・10.5 | 版の字と識別子を 1.8 に | ±0 | 開く手順（2026-12-28） | — |
| 1 | 5.6・7.2(c) | 5.6 の列に「2.5(b) の届く請求」を足す（LH-143・行使だけできる請求項）／7.2(c) の "as an author" を "as author or performer" に（LH-142・1.5 の Moral Rights は実演家を含む） | +3 | 議題 191（5/0/0） | 作成: OpenAI Codex の zip 1228r（287 項）。組み・反例 2 回: Claude（前の 5 人の統合の workflow） |
| 2 | 7.5・7.2(b) | 7.5 の列を "a claim that Section 2.5(b) reaches, a right to enforce one" に（"a Patent Claim" と "a claim of a patent" を消す）・時の句を "when it is transferred or dealt with" に／7.2(b) の条件を "if that licensee or secured party is or becomes entitled to enforce it or recover for its infringement against others" に 1 つにまとめる | −13 | 議題 192（5/0/0） | 作成: OpenAI Codex の zip 1228r と 1228s（72013）。組み・反例 3 回: Claude |
| 3 | 6.1・2.2 | 6.1 の "exhaustion of rights" を "exhaustion" に（文の順序と nevertheless は 1.7 のまま）／2.2 末文の "the licence in Section 2.2 reaches only what" を "Section 2.2 reaches only what" に（5.4(a)・5.6 と同じ形） | −5 | 議題 194（5/0/0・統合の反対で 6.1 の順序を変える形を退けた改案） | 作成: OpenAI Codex の TWINFACT17-81029・BRIDGE28-0001。直し・反例 2 回: Claude |
| 4 | 10.1・10.2・1.11 | 10.1 "names this Dedication by name and version" → "identifies this Dedication and states its version"／10.2 の狭い通知の除外を 2 文に: 素材を wholly 他の条件の下に置く通知と、（要望の形を除き）本献呈を名指して wholly 外と述べる通知だけが、その献呈者が公開（寄与なら提出）の時までに置いたときに外す。10.4 の道も同じ／1.11 "wholly under other terms" | +32 | 議題 197（5/0/0・議題 193 の束 1 を割った 1a・3 版目） | 作成: OpenAI Codex の zip 1228r・TWINFACT17。組み・反例 11 回（束 1 の 1〜8 版・1a の 3 版）: Claude |
| 5 | 冒頭・10.1・10.5 | 識別子を全名の形に: "Autonomous-Commons-Dedication-1.8" / "LicenseRef-Autonomous-Commons-Dedication-1.8"（全名は変えない・新しい略称は作らない）。例の通知の "(ACD-1.8)" を落とし "dedicated under the same Dedication" に。10.5 の改変版の禁止に "or containing \"Autonomous-Commons-Dedication\"" を足し "in each case" に | +4 | 議題 196 乙（5/0/0・発議 採掘） | 商標の事実: 採掘の B6 の段（PR 21828・§1.613・PR 21835）。字と反例 2 回: Claude（本文 94fccd） |
| 6 | 5.4(a)・7.1 | 5.4(a) の義務の肢の頭 "or an obligation" → "or other than an obligation"／7.1 "narrows what it gives for any copy of the Work made available" → "narrows what this Dedication gives"（LH-4 の 7.1 の側を開き直した・議題 95 の政策は変えない） | −5 | 議題 198（5/0/0・5.4(a) は統合とドシエの条件で "or than" から替え、反例で「採ってよい」） | 作成: OpenAI Codex の zip 1228r。組み・反例 2 回（前の 5 人）と独立の反例 2 回: Claude |
| 7 | 1.3・1.11（2 か所）・10.2 | 1.3 の一般規則の文と "Section 7.2 states how they are bound." を 1 文目へ畳む（"personally or through another with that person's authority"）／1.11 の 2 つの印の時を "when sent" / "when submitted" の対のまま it is を落とし、"in the material or a record published with it"・"as to that person and anyone" に／10.2 "Leaving in place a notice received with material, even when adding material of one's own beside it, is not by itself …" | −31 | 議題 200（5/0/0・2 版目で束 7 の 1.11 を併合） | 作成: OpenAI Codex（ACD17-R27 8023・JOIN28-1288・JOIN28-0730・zip 1228r の束 7）。組み・反例 4 回: Claude |
| 8 | 4.1 | "other than in Your capacity as a Dedicator, so far as Section 7.2 binds You, or as Section 8 states" → "other than in Your capacity as a Dedicator or, even if You are not one, so far as Section 7.2 binds You, or as Section 8 states"（LH-98 の割れ A を閉じる・7.2 の句を独立の例外に） | +7 | 議題 201（5/0/0） | 作成: OpenAI Codex（SCOPE28-0002・CASE28-0006・TERMS17-0007）。比べ・反例 3 回: Claude |
| 9 | 2.3 末段・3.1・6.1・10.7 | 2.3 末段の限りを寄与ごとに（"to a Contribution only as Section 10.4 states" … "subject matter in that Contribution"・LH-144）／3.1 の撤回の力から代理の分を外す（"otherwise than solely as another person's representative"・LH-150）／6.1 "the Work or of anything else"／10.7 "which the authors of this text give irrevocably"（LH-109・開示 17） | +6 | 議題 202（5/0/0） | 作成: OpenAI Codex（JOIN28-0064・REVISE28 0059/0072/0076・DUO28-0008/0010・REPLAY28 84019・RECAST55 0021/0331）。比べ・反例: Claude |

**いまの語数**: 5,249。

### 変更ごとの損と条件（合議の条件を同じ所に書く）

**1（議題 191）**: 一般の受け手が失う物は無い（2 つとも受け手に広がる向き）。兼ねる立場の人が失う物: (1) 実演者である献呈者の遺族など 7.2(c) の人が「著作者だけを名指す」として 2.5(c)・2.6 の縛りを逃れる読み、(2) 献呈者と 7.2 が縛る人（譲受人・相続人・独占的被許諾者・担保権者・7.3 の管財人）が、行使だけできる請求項を献呈者の他の素材（自社の製品やモデル）について主張し・許し・助けられる読み。LH-145 で例外が承継人に移ると読むなら、その人自身が作る・提供する素材についても同じ。献呈者に重い: 適用前の契約が行使を義務づけても、2.5(b) 末文の例外（適用前の契約による所有者への助力）は 5.6 の素材にも及ぶだけで、献呈者自身の行使は救われない（統合の条件 1）。逆側: "performer" は本文で定義しない語で、実演家の権が Covered Rights に入らない法域では効かない語になる（機械層）。審査の記録で実演家の権を論じた通は 0（license-review の本人の文で "performer" は Rosen 2019-05 の 1 通だけで API の話・採掘）—— 閉じた割れは自己発見で、承認に効く主張にしない。この束だけでは +3 語で、束 2 と組んで正味を減らす。

**2（議題 192）**: 受け手が失う物: (1) 売買の時には 2.5(b) が届かず後で届く請求項の転得者を 7.2(b) で名指せない場合（議題 88 の D と同じ向き・最初の買い手は 7.2(a) の assigns で縛られ、2.3 の許諾は売った後も 1.7 の定義どおり残る）→ 1.8 の known-limits と不利な事実の候補に項として残す（ドシエ・統合・採掘の条件）。(2) it を後ろの a claim と読めば 2.5(d) の権利の譲受人の名指しが遅れる弱い読み。"dealt with" は時の句だけに働く語で、担保の設定と差押えを入れるために licensed を替えた・移転の時の測りは transferred（7.2(b) と同じ語）。約束の対象を非排他の許諾まで広げる読みは反例で確かめて立たなかった（統合・ドシエの条件）。献呈者に重い: 後の担保や差押えで前の譲渡が 7.5 違反になる読み（8.2(c) で上限の外・9.1 は献呈者を助けない）・2.5(d) の請求が載る権利に担保を付ける時も服させる。権利者に重い: 献呈前から行使できる担保権者・賠償金だけの担保権者（recover）・担保を取った共有者（2.1 の例外が早く終わる）。逆側: "dealt with" は 1.7 の字より広い語で、どの取引が入るかを準拠法に委ねるので、審査者には曖昧さが増えたと読まれうる —— −13 語の得とこの費用を並べる。"that licensee" は名詞 licensee が先に無い（効果は動かない）。±0 の "the licensee or secured party" は 2 版目で「L が行使できれば担保権者 S まで縛られる」と壊れた形なので採らない。

**3（議題 194）**: 受け手が失う物は無い（効果は 1.7 と同じ）。"exhaustion" だけでは特許の消尽だけと読む人がいうる —— "of rights" は著作権の消尽（頒布権）も含むと示していた。前の "statutory exceptions" と並ぶので、どちらの読みでも残す向きは同じで受け手は失わない（ドシエ）。"exhaustion of rights" を名で探す審査者や道具（他のライセンスとの比べ）が引っかからなくなるので、元の語をここに書く（機械層）。EU の読み手には術語の手がかりが 1 つ減る（採掘）。審査者は "patent exhaustion" と書く（Smith 2025-02・03・09、Fontana 2026-08・採掘）。Codex の字のままの形（6.1 の文の順序を入れ替え "It gives no other patent licence" とする −3）は、other が「2.3 の明示の許諾以外」とも読めて前の文と衝突するので採らない —— 1.7 は nevertheless の順序でこの衝突を解いている（統合の反対）。2.2 の "when it first reaches"（it が上流の許諾を指しうる）と "or later"（T473・T474 で退けた形）も採らない。

**4（議題 197）**: 1.7 の「追加の条件・4.4・Reservation だけ・著作権表示は何も外さない」の 2 文と 10.4 は 1.7 の字のまま（書き換える形は 8 回の反例で毎回新しい割れを出した → 束 1b に残す）。
受け手が失う物（開示の一番上と 1.8 の不利な事実の候補の両方に・統合とドシエと機械層の条件）: 献呈者が公開の時までに置いた全部否定の通知（「This file is not under ACD-1.8」）に当たるファイル。1.7 では other terms でないので外れなかったと読める。初公開の前の 1 行でファイルの著作権と 2.3 の特許の許諾が外れ、献呈者自身の手直しを含みうる。同じ重さの逆側: OSD 上は作者の選択で、1.7 より作者の意図に忠実になる向き。審査の記録に、決める側が否定の通知や二重ライセンスの片方だけの表示を論じた直接の前例は 0（採掘・~/osi-archive-cache 全 508 か月・取得 2026-11 まで・決める側の名の通の本人の文）。近いのは Chestek 氏 2019-12-06（Mulan PSL）*"Hmm, except that it gets sticky where each individual contributor to the same project chooses differently. That would be impossible to sort out in a lawsuit."* —— ファイルごと・寄与者ごとの通知が適用を変える仕組みへの懸念で、新しい道はまさにそれ。限りは「その献呈者・その素材・公開（提出）の時まで」。
受け手が得る物: 素材の一部だけを他の条件に置く通知（「MIT or ACD」・AND の SPDX・一部の条件）がもう素材を外さない。1.11 で一部だけ他の条件に置く場所への寄与も Contribution に残る。10.1 が identifies に広がる。10.4 の道にも wholly と時の基準が字で付く。ミラーや後から足した通知は外さない。
割れ（ドシエが LH を立てる）: (a) 古い版の否定「not under ACD-1.6」や版の無い「not under ACD」が 1.8 を identifies するか（議題 196 で識別子を全名の形にすると、ACD は本文の名でなくなり、さらに弱まる＝受け手に有利の向き）。素材を特定しない「Some files are not under ACD」は何も外さない（推測・受け手に有利・Berkus 氏 2026-03-15 AI-MIT *"you don't know what copyright applies"* が支える）は (a) の項の 1 文に。(c) 守秘の寄与では 10.2 の時が公開の時へずれ、10.4 の statement は提出の時のまま。(d) 4.4 には however phrased があり 10.2 の例外（request, preference or expectation）には無いので、宣言文の形の要望「This file is not to be used for X」が 4.4 では要求、10.2 では範囲の言明と割れうる。読み手の勧めた "other than by anything Section 4.4 describes"（−1）は、4.4 を指すと however phrased を引き込み平叙の全部否定まで「要望にすぎない」と争う足場になる（1 回目の読み手が "other than as Section 4.4 describes" で示した向き）ので退けた。(e) puts の道は通知全体で判じ、states の道は述べた部分ごとに判じる —— 「This file is under MIT instead of ACD-1.8; please cite us」は puts の道を失いファイルは献呈に残る（MIT のつもりだった献呈者の側の費用・1.7 から在る）。
戻す道（統合の条件 3）: 1.8 の門の読みでこの条に HIGH が出たら、最初の候補は 1a を 1.7 の字へ戻すこと（bundle1a_v3.py の E を逆に当てる）。
逆側: +32 語は議題 192・194 の −18 を上回る（審査者の「長い」の向き・Perens 2019 CAL）。1 文目は関係節が長い。9 回以上の反例で毎回割れが出た条で、門の前の読みでまた出うる。10.2 の Reservation の 2 文の割れ（1b の側）は 1.8 の開示にそのまま残る —— 1a で「10.2 を閉じた」と外へ書かない（ドシエ）。

**5（議題 196 乙）**: 略称 "ACD" は米国・EU・日本で他社の登録商標と同じ字（B6・法律家は見ていない・登録は侵害を示さない）。登録されているのは略称で全名ではないので、当たる物だけを外す。本文に残る ACD は 10.5 の "ACD-" の 1 か所（旧い識別子を名乗る改変版を禁じ続けるため）。
反例 2 回: 1 回目で 10.5 の "followed by a digit" が両方に掛かり "Autonomous-Commons-Dedication-NC" の識別子が名乗れた → 2 回目で ", or containing" が "either case" を名から外す読みを生んだ → 順を入れ替え "in each case" に。"ACD-NC" が名乗れるのは 1.7 と同じ。SPDX の LicenseRef の字の規則（英数字・"."・"-"）に合う。SPDX の道具では一覧に無い識別子として扱われるのは "ACD-1.8" でも同じ。混在した木（ACD-1.6 の素材）は 1.6 のまま・受け手は失わない。大文字小文字の揺れは 10.2 の末文で一致、空白の全名は名の道で入る。
受け手が失う物（名を替えた費用・開示と B6 に）: 旧い習慣で「SPDX-License-Identifier: ACD-1.8」「LicenseRef-ACD-1.8」とだけ書いた通知は 1.8 を適用しない（名の道にも識別子の道にも乗らない）→ その素材の許諾・特許・8 の免責を失う。割れ: CONTRIBUTING に「ACD-1.8 で献じる」と書けば寄与は 1.11 で 1.8 に入りうるのに、同じ字の本体の通知は 10.1 で外れる（推測・採掘の条件で B6 にも 1 行）。"ACD-1.8" の救いを本文に足すのは略称を認めることになり合議に反するので足さない。
草案の外: 冒頭の見出しを全名の形にした（効力なし・写されやすいため）。行き先のパス LICENSES/ACD-1.8-DRAFT.txt は repo の file の名の慣行なので変えない（逆側: 写される）。例の通知の "Full text:" と SPDX の行は、10.1 の例を照らす Check（445e）の形のため折り直しから外して独立の行に保った。
機械（機械層の条件 (c)）: 識別子系の 8 module を前後で回して警告・誤りは同じ（赤くならない）。ただし今の識別子の Check はどれも trials の草案を読まないので、新しい識別子を照らしてもいない。1.8 を repo に適用する日には _lib_applied_license._TAG と _lib_reuse_annotations が新しい形も読むよう先に直す（機械層が作る）。
逆側: (i) 識別子が長くなり SPDX の短い識別子の慣行から外れる（語の形の識別子は Community-Spec-1.0 などに在る）。(ii) 出す版が 1.4 の間は審査者が見る識別子は ACD-1.4 のままで、得は 1.8 を出す日からしか生じない。(iii) 版をまたいで同じ献呈が 2 つの識別子の形を持つ。

**6（議題 198）**: 5.4(a) は意味を明らかにした。効果は CHANGES-ACD-1.7.txt の 1.7-38（商標の例外は "an obligation not to do one of those things" を覆わない）のとおり 1.7 と同じで、7.2 に入る人と提出者は別の読み（義務を 5.4 の柱書の列挙の側に置く）を論じる余地を失う —— 1.8 の一覧で「受け手に広い」とは書かない（書けば 1.7 では義務が 5.1 の外だったと起草者が認めた形になる・ドシエ・機械層）。"or than"（+1）は than の結び先は 1 つに決まるが珍しい形で、審査者や文法の道具が誤記と見るので、"or other than"（+2）を採った（統合・ドシエの条件・反例で括弧の中の other than とも柱書とも取り違えない）。字を変えずに CHANGES で読みを言い切るだけ（+0）の道は、1.7 の字のままでは 5.4(b) の同じ形 "or an obligation not to make …" が列挙の側にあるために対比で列挙の側に読む向きが残るので採らない（統合の条件）。
7.1: 受け手に広い —— 漏れた写し・守秘の下で受けた写し・献呈者の手元の写し・Result について 7.1 が確かに届く（LH-4 の内部 13 の懸念〈10.2 の「守秘の外へ」が 7.1 に借りられる〉が 7.1 では消える）。献呈者は未公開の写しや同じ Work の別の形の版（1.2 の any form and medium・提出で献呈者になった会社を含む）を後から狭める足場を失う。7.1 の変更は 5.2 を狭める意図ではない（ドシエが 1.8 の開示に英語で 1 文）。7.1 は 5.5(b) が残す規約を無効にしない。LH-4 の行は場所を「5.2（2 か所）」へ直し、7.1 の側は 1.8 で閉じたと書く（議題 95 の「made available の行為者を名指さない」は変えない —— 7.1 では限りごと外すので行為者の問いが消える）。
前例（採掘・spdx/license-list-data の text/ を commit cc4fe1ac で 2026-12-28 11:14 UTC に gh api で再取得・窓は §1.537 の承認済み 56 本・空白を均し大小文字無視）: 7.1 と同じ働き（後から狭めても既に在る許しは残る）の条は 14 本で、全部が写しか公表の物に限ってある —— 版の条 9（published の物に限る APSL-2.0・MPL-1.1・PHP-3.01・RPL-1.5・SPL-1.0・Watcom-1.0、受け取った物に限る CPL-1.0・EPL-1.0・EPL-2.0）と終了の条 5（GPL-2.0・GPL-3.0・AGPL-3.0・LGPL-2.1・LGPL-3.0）。限りの無い形は CAL-1.0 の撤回の 1 本だけ。これらは版や終了の条で、献呈者の後の言明を扱う条ではない（働きが近いだけ・「同じ条」と書かない）。7.1 の変更は前例より受け手に広い側へ離れる。
逆側: (1) 本文に残る made available は 5.2 の 2 か所だけになり、「7.1 では意図して消し 5.2 には残した」という版の間の削除の履歴が、5.2 は提供された写しに限るという対比の読みを強める（字で閉じない —— 5.2 の限りを外すと献呈者の手元の非公開の写しの回避まで許す）。(2) 前例の限りは受け取っていない物に許しを約束しない慎重さでもあり、審査者が「献呈者の手元の未公開の写しまで縛る」と見る読み（採掘）→ 開示へ。

**7（議題 200）**: 効果は 1.7 と同じ（受け手が失う物は無い）。1.3 の 2 文目の一般規則（権限による適用）は 1.3 の 1 文目へ畳んだ。同じ規則は 10.2 の 1 文目と 10.4 にも在る（統合・採掘の条件）。"Section 7.2 states how they are bound." は 7.2 自身が拘束を定めるので消した。どの条も 1.3 の消えた文を引いていない（機械の参照の照らしと grep で 0）。1.11 は効果は同じで、語の対を揃えた（機械層）。"when submitted" の省かれた主語は、人が提出されるとは読めないので印の付いた素材に掛かる（束 7 の反例）。割れが出れば "when it is submitted"（+2）に戻す（採掘）。1 版目の "marks at submission" は片方だけ 10.4 と揃い、「sent はわざと別の時」の読みを強めるので採らなかった。10.2 は "Retaining" を採らなかった（上流の通知を別のファイルへ写す行為まで含むと言い張る余地）。
反例で退けた Codex の形: 1.3 の "through an authorised act of another"（誰が授権したかが無い）・"by itself" を足す否定・"applies"。1.11 の "those authorising that act"・"for the person"・受け身 "marked at submission"。10.2 の "does not by itself apply this Dedication"・"You add"・"Keeping"・"Retaining"。
これで 1.8 の本文は 5,236 語（区切り線より下の split()・END OF TERMS までの数え方では 5,233）になり、1.7（5,251 語・同じ数え方）より短い（統合）。
逆側: (1) 1.3 は定義の条で、審査者が最初に読む所の 1 つ。権限による適用は 1 文目の句になったが、適用の時と通知の働きは 10.2 を読むまで見えない。(2) "personally" は自然人を思わせ、会社の献呈者が "through another" の側に入ると読む人が出る。"or through another" で拾うので実害は無いが、門の読み手に当てる時の見る所に挙げる（統合・採掘）。1.7 の "applied … with that person's authority" は人でない仕組み（スクリプトや CI が置く通知）も字の上で拾えたが、新しい "through another" は別の人を要するので、仕組みが置いた通知は "personally" の側で読む。実害は無いと読むが、1.8 の想定問答に 1 問を置く（ドシエ）。

**8（議題 201）**: 1.7 の 4.1 は、7.2(a)(b) の権利を献呈者から買った受け手 X が、1.3 の "inclusion in Section 7.2 makes [no one] a Dedicator" を足場に「7.2 の句は献呈者の資格を限るだけ」と読み、4.1 の "no … restriction upon You" と "No permission … narrows" で 7.2・7.5 の拘束を外す読みを残していた（LH-98 の割れ A）。この割れが残ると、9.1（受け手に多く与える読みが勝つ）が X の読みの側に掛かり、承継人を縛る 7.2 の約束そのものが外れうる（採掘）。"even if You are not one" の one は a Dedicator に決まり、"or" が 7.2 の句を独立の例外にする。X が献呈者でもある場面は両方の例外が並んで効く。3 項の切れ目は、どの括り方でも結果が同じ（反例 3 回目）。1.7 の CHANGES の 1.7-28 が書いた「7.2 の句は独立の例外」は我々の意図した読みで、字が決める読みではなかった —— 1.8 はそれを字にした（ドシエ・1.7 の開示 16 項に 2 文）。
"or as Section 8 states" は字を変えていない。議題 90 の T226 が塞いだ「4.1 が 8 の責任の制限を消す」読みは崩れない（統合）。割れ B（この参照は You に何も課さない）は議題 90 の政策どおり残す。閉じるなら "or as Section 8 disclaims warranties and excludes or limits liability"（さらに +6）が最初の候補（反例は通していない）。
受け手が失う物: 7.2 の権利を買った受け手が 4.1 で 7.2 の拘束を外す読み（意図した結果・開示の差分の項へ）。ほかの受け手は何も失わない。
反例で退けた Codex の形: CASE28-0006（"Section 8 addresses warranties and liability." は T226 の塞いだ読みを開け直す・4.2 の全面改稿は語のずれが多い）。SCOPE28-0002（"duties" が例外を狭め、2.1 の放棄・7.5 の only subject to を restriction として外す読みを戻す）。8 の要約の文を 4.1 に入れる合わせた形（+14）は、4.1 に 9.1 が掛かるので "limits" に "excludes" が入らない・保証が在る前提に読める、の 2 つの割れを作る。TERMS17-0007 は本文を閉じないので、1.7 の開示 16 項の字の材料にした（ドシエ）。
逆側: (1) コンマが 3 つ続き、"or as Section 8 states" を "even if" の中に入れて読む向きがある（どの読みでも結果は同じだが、門の読み手の見る所に挙げる・統合・機械層）。(2) 議題 90・102・105 で変えないとした 4.1 を開けた。(3) 1.7 を出すことになった場合（1.8 が落ちて 1.4 → 1.7 の道）、凍結した CHANGES の 1.7-28 は直せず、開示 16 項の 2 文だけが食い違いを明かす（ドシエ）。

**9（議題 202）**: 4 つとも割れを 1〜7 語で閉じる。
(1) 2.3 末段（−3）: 1.3 で Work は献呈者ごとの和集合なので、同じ人が別の素材を 10.2 で出すと "to the Work only as Section 10.4" が偽になり、寄与の限りが全部外れていた（LH-144）。寄与ごとに限る。同じ素材を 10.2 でも出した場面は今と同じく外れる（LH-133 と同じ向き・開示の LH-144 の項に「寄与ごとに数える」・ドシエ）。機械: 468u の 2.3 の目印は版ごとの表へ（機械層の 226d696000）。
(2) 3.1（+7）: 職務で権限を与えられた従業員や管理団体のように、他人の代理として撤回の力を持つだけの者が、本人の留保まで撤回したことになる読みを閉じる（LH-150）。"legal power"（+1）や REVISE28 0076 の "legally authorised" は代理人にも当てはまり閉じない。自分の分と代理の分を同じ行為で撤回した場合は "solely" があるので自分の分は撤回できる（ドシエの想定問答）。LH-147（会員が管理団体に委ねた TDM の留保が会員のものと読まれ、献呈した日から 3.1 の "makes no Reservation" に反する）は閉じない —— 202 は撤回の文だけを直し、約束の文は変えない。団体が「solely as representative」かは、団体自身の権利も持つかの事実で割れる（採掘・開示に 1 行）。前例: 承認済み 56 本（spdx/license-list-data cc4fe1ac・2026-12-28 に取った byte・正規表現 representative / agent / on behalf of / authorized by・to act / power of attorney）で代理の語を持つ本は 20 本、代理人の撤回の力や授権の限りを定める条は 0。同じ向きは、受け手の保証の申し出を「自分の名でのみ」とする MPL-1.1・MPL-2.0・OSET-PL-2.1・SPL-1.0・CDDL-1.0・RPL-1.5・APSL-2.0・Watcom-1.0・EUPL-1.2 の 9 本で、保証の場面であって撤回の場面ではない。逆向きは授権を広げる Apache-2.0・ECL-2.0（採掘）。
(3) 6.1（+1）: "[supply …] or [anything else]" と読むと、法が何からでも黙示する licence を除かないことになり 1 文目を食い尽くし、9.1 がその広い読みを支えた。"of" が "of the Work" と並ぶので割れない。受け手は不合理な広い読みを失う。REVISE28 0072 の "preserves"（−2）は黙示の licence が在ると請け合う読みを生む。
(4) 10.7（+1）: 作者が 10.3・10.5 の許しを後から取り消せるか（2.4 の irrevocable は 2.2・2.3 だけ）を閉じる。新しい版は別の本文なので 10.5(c)・10.6 と衝突しない。"the authors" が誰か・後の Steward も許すかは残る（開示 17）。法が取り消しを許す場面（米国の対価の無い許しなど）で 1 語が効くかは法による（推測・開示 17 に「法が許す取り消しには届かない場合がある」・統合・採掘）。RECAST55 0331 の "A change of Steward leaves …"（+10）は交代しか塞がず、許しを Steward の役に結びつけ議題 111 と逆向き。
採らない（反例後）: LH-49 'Lower-case "work" is not the defined term.'（+7・採ってよいが審査者が問う見込みが低く開示 7 で足りる）・LH-149 "A lossless change of encoding yields a copy."（非可逆の変換は Result という反対解釈の種）・LH-115 "Covered Rights also exclude title to physical objects."（議題 112 の「名指さない」に反する）。
逆側: (1) 2.3 末段の主語が寄与になり、1.3 の Work の数え方と並べて読む負担が増える。同じ寄与者が 10.4 の寄与を複数持つ時、寄与 A と B をまたぐ組み合わせは "that Contribution" の限りの外かが残る（門の読み手の見る所・統合）。(2) 3.1 の句は 1 つに 2 つの限り（otherwise than・solely）を持ち、承認済みの本に同じ限りの前例が無い。(4) 約束の字が強いほど、対価の無い許しの法で約因の論点を呼ぶ（採掘）。

### 1.8 を LICENSES へ移す日に当て直す所（ドシエが一覧を持つ）
- 1: known-limits §2 の 26・28 と §3 の 28、CHANGES-ACD-1.7.txt の 1.7-22・1.7-48、CHANGES-ACD-1.7-FROM-1.0.txt 219 行の括弧、LH-142・LH-143 の行。
- 2: LH-27（"when it is transferred or licensed" を逐語で引き、7.2(b) との対応を閉じた理由にする —— 対応は transferred で残る）、LH-8、UNIQUE-READING の T255・T339、ACD-1.7-UNIQUE-READING.md の §7.2（trim 169）、1.7 の開示 37 項の第 2 点（ORDER17-0045・担保の時点）を「1.8 で閉じる」へ。

## 採決にかける順（材料 = `~/Downloads/portfolio-29-tools/clause18-1228.md`・`packages18-1228.md`・作成: OpenAI Codex の zip 1228r 287 項 + 前の 5 人の表）

1. 10.2 の除外 2 つ + 10.4 の定型の 1 行 + 10.1 の名と版 —— 許諾が丸ごと有るか無いかの割れ。語が増えても先に。
2. 7.5 と 7.2(b)（−17）を 1 組で。
3. 5.6 の列（±0・LH-143）と 7.2(c) の実演家（+2・LH-142）。
4. 4.1（−6・LH-98）・5.4(a)（−6）・7.1（−7）・2.3 末段（−2・LH-144）。4.1 と 2.3 は受け手が読みを 1 つ失う。
5. 8.2(b)（−1）・5.6 の 4.3 の限り（+1）・10.5(c)（±0）・2.6（−1）。
6. 2.5(a) と 5.1・3.1 の管理団体の例外（+4・LH-147）—— 2 度目の反例で「採らない」寄り。
7. 速さ（+5・LH-146）・1.11（−4 か −6）。
8. 1.7 の継続・分割の出願（+12）—— 2 度目の反例で「採らない」。開示の 25 項へ。

語で閉じない（開示に残す）: 7.2(b) が買った特許の分だけ縛るか・速さの下限・先の譲渡や担保と後の献呈の優劣（LH-100・LH-104 の型）。
- 3: 消尽は `CHANGES-ACD-1.7.txt` の 1.7-43 と `CHANGES-ACD-1.7-FROM-1.0.txt` の 45 で照合する。どちらも “Exhaustion,” で始まる要約で逐語の置換は不要。開示 34 は消尽を引かず、供給に係る語を引く（9 と `KNOWN-LIMITS-DELTA.md` A）。逐語照合は ACD-1.7-UNIQUE-READING.md の当該行と ACD-1.7-FIRST-CLARITY-TRIAL.md の T493 で別に行う。2.2 の言い換えも別に確認する。
- 4: 1.7 の known-limits の狭い通知の項と UNIQUE-READING の 10.2 の行、CHANGES-ACD-1.7.txt の 10.2 の項の言い換え、10.1 の "by name and version" を引く所。
- 5: 1.8 の識別子を引く所すべて（FROZEN・SUBMISSION-TARGET・REUSE の注釈・適用の通知・SPDX の行・README と入口の版の名）。適用の通知を照らす道具は機械層が先に両方の形を読むよう直す。
- 6: 開示 §2 の 2 項（7.1 を外して 5.2 だけに）・34 行の Item 2・LH-4（場所を 5.2 へ・7.1 は 1.8 で閉じた）・LH-118 の根拠の引用・ACD-1.6-UNIQUE-READING.md の 5.4(a) の行。
- 7: LH-112・LH-123 の根拠の引用（when it is sent / when it is submitted）・known-limits 29 項に写しを配るだけのサーバの場面（LH-146・束 7・ドシエ）・1.8 の想定問答の 1.3 の問い（ドシエ）。
- 8: 開示 16 項（割れ A は 1.8 で閉じた・割れ B は残る・ドシエ）・1.8 の一覧の 1.7-28 の行・LH-98 の行（割れ A を閉じた）。
- 9: 開示の LH-144・LH-150・LH-147（団体の事実で割れる 1 行）・開示 17（取り消せるかは閉じた・後の Steward と the authors は残る・法による）・6.1 の広い読みを A として 1.8 の差の冊へ（ドシエ）・想定問答の 3.1 の 1 問（ドシエ）・468u の版ごとの目印を 1.8 の確定の日に基本の一覧へ畳む（機械層）。
