---
file: LICENSES/ACD-1.4-CLOSED-CLARITY-TRIAL.md
audience: ai, human (提出者), 監査人
last-updated: 2026-12-02
canonical-ref: LICENSES/ACD-1.4-CLARITY-TRIAL.md (規則) / LICENSES/ACD-1.4-SECOND-CLARITY-TRIAL.md / LICENSES/ACD-1.4-THIRD-CLARITY-TRIAL.md
---

# ACD-1.4 —— 明瞭性の試作の閉じた節（SECOND と THIRD から移した）

**この冊は 2026-12-02 に、`ACD-1.4-SECOND-CLARITY-TRIAL.md`（999 行）と `ACD-1.4-THIRD-CLARITY-TRIAL.md`（993 行）が 1,000 行の BLOCKING（Check 365）に近づいたので、両方から節を無改変で移したもの。** 移したのは、外の冊が `SECOND §N.M` / `THIRD §N.M` の形で名指していない節だけで（Check 471 (d) の参照を付け替えずに済むように）、節の番号は元の冊のまま。元の冊の同じ位置には指し先の 1 行を置いた。規則は 1 冊目（`ACD-1.4-CLARITY-TRIAL.md`）の冒頭に従う。どれも 1.4 の確定（2026-11-23）の前の試作の記録で、閉じている。**THIRD §17 の節は、`list_open_items.py` が THIRD だけを読んで反例の答えを探すので、移していない。**

---

## SECOND から移した節（§13・§14）

### 13.3 T12: §8.6 と §11.4 の *described*（0 語・−1 語）

**Before**: §8.6 *"… the patent claims described in Sections 8.1 and 8.4 against You, in respect of any act …"* / §11.4 *"the patent claims described in Section 8"*
**After**: §8.6 *"… against You the patent claims that Sections 8.1 and 8.4 reach, in respect of any act …"* / §11.4 *"the patent claims Section 8 reaches"*

**欠陥**: *described* を §8.4 の第 1 文だけと読むと、約束が許諾より広くなる（§9.5 の逆側 (iv) で 5a が触れていた）。§8.4 と §6.1 は *reach* と書く。

### 13.3b T13: §8.3 第 1 文（−2 語・5a の抽出）

**Before**: *"Nothing in this Dedication reserves, preserves, or leaves unaffected any patent right of the Dedicator in respect of the Work."*
**After**: *"… any patent claim that Sections 8.1 and 8.4 reach."*

**欠陥**: §8.4 が外す請求項も「Work についての特許権」と読め、末文の *"Any reading … is to be rejected"* と §15.1 が限定を押し戻す。第 2・3 文は Work が具える請求項の話なので、第 1 文だけが広い。

### 13.4 修正の前後

| | Before（§15.1 の読み）| After |
|---|---|---|
| 受領者 | K3 / K4 / K5 も約束で守られる読みがある。ただし §8.4 と食い違うので依拠しにくい | K1 / K2 / K7 と、Work が教えるか具える手法は守られる。K3 / K4 / K5 は守られない |
| 特許保有者 | Work を 1 件混ぜた学習と、その成果物の販売に、特許全体を主張できない読みがある | 著作物が教えるか具えるものと、使用から生じた特徴だけが負担である |
| 1.3 との関係 | | 第 2 肢を持つ 1.2・1.3 は凍結のまま広い読みを残す。文が 1.0 に無いので errata ではなく `ACD-1.1-SELF-AUDIT.md` の型である |

### 14.3 T18: §8.4 の足した機能（+13 語）

**After**: *"Section 8.1 alone governs a feature added to the Work, by whatever means."* を *"… restore the exposure this Section exists to remove."* の次に置いた。

**欠陥**: Work を自動処理に通して新しい機能 Z を足すと、手で足せば §8.1 の末尾で外れる Z が *output* として戻り、*in part* で届くと読める。反証役は「常に戻る」は退けたが、入口は閉じなかった。§8.1 の除外が手で改変した者にしか効かない形になる。

**初案は不成立だった**: *"A feature does not so result merely because it was adapted to the Work or combined with it."* は bb の反例で落ちた。You が自分の base model を Work で fine-tune すると、既にあった機能が Work の領域へ特化する。これは機械学習の語で domain adaptation そのもので、§8.4 の本来の場面である。方向で切る bb の案を短くしたのが今の文で、*by whatever means* は手と機械を区別しない。

**確認**: agent が Z を足す → §8.1 の末尾で外れる。agent が Work の教える方法を足す → §8.1 で入る。自分の base model の fine-tune → Work へ足していないので §8.4 に残る。Work が model で、それを fine-tune して足した機能 → §8.1 で判定する（問 2 の (h)）。別ファイルの plugin は手でも同じ *anything derived* の問いである。

### 14.4 T19: §1.9 の宛先（+3 語）

**After**: *"a repository or forum offering the Work under this Dedication"*。

**欠陥**: 宛先が *"the Dedicator maintains"* なので、保守を引き継いだ者が Dedicator でないと §2.6 の経路が切れる。適用の問いなので §15.1 は使えない。

**初案は不成立だった**: *"or has maintained"* は bb の反例で落ちた。repository が会社へ移り §4.5 どおり新しい版が proprietary になると、ACD の表示を見ていない人が PR を送って Dedicator になり、著作権と将来の特許まで撤回不能に出す。今の欠陥の失敗は「寄与が覆われない」で後から取れるが、初案の失敗は取り返せない。人ではなく表示で切ると、寄与者が ACD を見ている場面だけに掛かる。

**逆側**: ACD のままの fork への寄与も入る。寄与者は同じ表示を見ているので不意打ちにならない。§2.6 の識別の約束を負う者がいない場面は残る。

### 14.12 関連会社が持つ特許（変えない・#310）

**問い（bb・`against.md` #310）**: 2012-02 の CC0 の審査中、Russ Nelson 氏は *"Anybody who wants to set a booby trap will take steps to make sure that a separate legal entity owns the patent rights"* と述べた。1.4 の §8.5 は *controlled* を Dedicator 自身が許諾できる権利に限るので（T25 で *if, and only if* にした）、関連会社が持つ請求項には §8 が届かない。

**比べたもの（手元の本文で確かめた）**: Apache-2.0 は *Legal Entity* を *"the union of the acting entity and all other entities that control, are controlled by, or are under common control with that entity"* と定め、許諾者をこの単位で数えるので、関連会社の請求項に届く。UPL-1.0 は *"owned or freely licensable by each licensor"*、BlueOak-1.0.0 は *"patent claims they can license or become able to license"*、BSD-2-Clause-Patent は *"licensable by such copyright holder or contributor"* で、どれも関連会社には届かない。

**判断: 変えない。** 理由は 3 つ。(1) 適用していない会社を Dedicator の行為で縛ることになり、§2.7 *"This Dedication reaches only rights the Dedicator holds"* と食い違う。Apache-2.0 は許諾者の定義そのものを企業群に広げることでこれを避けているが、ACD の Dedicator は適用した者ごとに数える（§1.4）。(2) 適用の後に関連会社へ移した請求項は、§2.8 の譲受人の拘束に入る。Dedicator が自分の請求項を持ったまま関連会社に主張させる形は、§8.6 の *"not to authorise or assist any other person to assert"* が塞ぐ（bb の補足）。§8.6 の対象は *"the patent claims that Sections 8.1 and 8.4 reach"*、つまり Dedicator の請求項なので、関連会社が自分で持つ請求項には届かない。罠として残るのは、適用の時点で関連会社が既に持っている請求項である。(3) UPL-1.0、BlueOak-1.0.0、BSD-2-Clause-Patent と同じ側に立つ。

**逆側**: 審査者が Apache-2.0 と比べると、この 1 点で ACD は狭い。§8 を Apache-2.0 より広いと書く面では、この点を併記する。Dedicator が関連会社に主張させない約束を足す案（§8.6 の *authorise or assist* を関連会社へ広げる）は、効くかどうかが法の問いなので、法律家への問 2 の (i) に置いた。

### 14.16 T35: §1.9 の語順（0 語）

**Before**: *"… to a repository or forum offering the Work to the public, or to those invited to contribute, with a notice of this Dedication, for inclusion in the Work."* / **After**: *"… to a repository or forum offering the Work, with a notice of this Dedication, to the public or to those invited to contribute, for inclusion in the Work."*

**欠陥**（bb が逐条リファレンスの下書きの §1.9 の行を本文に当てて見つけた・2026-11-08）: T29 が提供の相手を *offering the Work* と *with a notice* の間に挟んだので、カンマの位置から *"or to those invited to contribute"* を *submits* の 3 つ目の宛先と読み、*"with a notice of this Dedication"* をその最後の肢だけに掛ける読みが立つ。その読みでは公衆に提供する repository / forum に通知の要件が掛からず、T24 が閉じた「通知を外したミラーへの提出で、ACD を見ていない人が Dedicator になる」読みが戻る。§15.1 の *"the reading that grants more to You prevails"* は、寄与を広げるその読みを選ぶ。招かれた共同開発者へ私的に送った変更が寄与になる読みも同時に立つ。

**由来**: 1.4 草案で生まれた文（T19・T24・T29 の順に足した）。1.0〜1.3 には無いので errata ではない。

**採った形**: bb の案 *"that offers the Work, with a notice of this Dedication, to the public or to those invited to contribute"*（+1 語）の語順を、分詞 *offering* のまま取った（0 語）。通知が *offering* の隣に戻り、提供の相手 2 つがカンマ無しで続くので、*to those invited* を *submits* の宛先と読む足場が消える。`measure_clause_overlap.py --compare`: 条 +0 / 語 +0 / 重複 +0 / 先行詞の無い指示語 0。§1.9 を参照する箇所は §2.6 の 1 か所で、除外の参照なので影響しない。`--guard`: 468u の目印 17 件すべて残る。

**逆側**: 挿入句（*with a notice of this Dedication*）が名詞句の途中に入るので、1 文の中の区切りが増えて読みにくい。*"to the public"* が *notice* に掛かる（公衆への通知）と読む筋は、意味が「公衆に提供する」とほぼ同じになるので害が無い。冒頭の一覧の E65 の項目、CHANGELIST の §1.9 の行、逐条リファレンスの §1.9 の行を同じ commit で合わせた。

---

## THIRD から移した節（§15）

### 15.10 定義語を承認済みの語と照らした —— 独特に読まれる語はどれか（変えない・2026-11-16）

**訂正の記録**: Dedicator の行は 2 度直した。初めは「Licensor にすると §3 の放棄と食い違う」（ACD も §4・§8 で許諾するので不正確）、次は「許諾は放棄の予備で CC0 と同じ構造」（§4.4 の *"not as a fallback"* に反する・portfolio-50 の指摘）。いまの行は §4.4 の語に当てて書いた。

**種（portfolio-50・模擬委員会の Fontana 氏の節）**: Fontana 氏は Open Innovation License を *"a highly and uninterestingly permissive FOSS license and it just happens to be written in a highly odd and idiosyncratic style"* と評した（2020-12-28）。定義はあっても語が独特に読まれると、理解の費用（B13）が増える。30 の頻度表の読みでは、25 年出続けた問い（B10・B1・B2・B13・B3）のうち、本文の語で答えられるのは B13 だけである。ACD の定義語 11 個を、承認済みのライセンスと法令の語に照らした（使われる回数は 2026-11-16 の草案で数えた）。

| 定義語 | 回数 | 最も近い承認済み・法令の語 | 読み |
| :-- | --: | :-- | :-- |
| Work | 80 | Apache-2.0 の *Work* | 同じ語 |
| You | 48 | Apache-2.0 の *You* | 同じ語 |
| Contribution | 6 | Apache-2.0 の *Contribution* | 同じ語（定義は ACD の場に合わせてある）|
| Moral Rights | 9 | CC0 の *moral rights*・ベルヌ条約 6 条の 2 | 同じ語 |
| the Steward | 4 | EPL の *Agreement Steward*・MPL の *license steward* | 同じ語（`review-readings-2.md` §1.226 の先例）|
| Reservation | 7 | EU 指令 2019/790 の 4 条 3 項の *reserved … in an appropriate manner* | 法令の語に結ぶ |
| Dedicator | 77 | CC0 の *Affirmer*・Apache-2.0 の *Licensor* | **ACD に独特**。Dedicator は権利を放棄し（§3）、それとは独立に許諾もし（§4・§4.4 *"granted independently of Section 3, and not as a fallback for it"*）、特許も許諾する（§8）—— *Licensor* は 2 つ目の役だけを名指す。CC0 の *Affirmer* も放棄を名に持つ語だが、CC0 の許諾は放棄の予備で、ACD の許諾は予備ではない（この違いは ACD の差の要の 1 つ） |
| Covered Rights | 9 | CC0 の *Copyright and Related Rights*・MPL の *Covered Software* | ACD に独特だが、*Covered* は MPL と同じ型 |
| Computational Use | 5 | 承認済みに無い | **前文の 3 つの場所（機械学習）に対応する新しい語** |
| Machine-Generated Material | 4 | 承認済みに無い | **前文の 3 つの場所（機械による著作）に対応する新しい語** |
| Dedication | — | CC0 の *dedication*（本文中の語）| ほぼ同じ語 |

**結果（変えない）**: 11 個のうち 6 個は承認済みのライセンスか法令と同じ語、1 個（*Dedication*）はほぼ同じ語で、*Covered Rights* は MPL と同じ型である。独特なのは *Dedicator* と、前文が名指す場所に対応する 2 つの新しい語（*Computational Use*・*Machine-Generated Material*）—— 後の 2 つは、ACD が既存に無いと主張する効果（B10）そのものを名指す語で、承認済みの語に置き換えると、何が新しいかを本文が言えなくなる。*Dedicator* は 77 回使われ、置き換えの候補（*Licensor*）は、放棄と独立の許諾を併せ持つ役（§3・§4.4・§8）のうち許諾だけを名指す。審査者の理解の費用は、本文ではなく入口の 1 行（定義語と承認済みの語の対応）で下げる —— portfolio-50 に `REVIEWERS.md` への 1 行を依頼した。

**⚠ 逆側**: (1) Fontana 氏の評は文体全体（*style*）についてで、定義語だけではない。ACD の長さと文の形（B3）は、この表では測っていない。(2) 「同じ語」と書いた語も、定義の中身は承認済みのものと違う（例えば *Contribution* は §1.9 で場を名指す）—— 同じ語が別の意味で使われると、かえって誤読を招きうる。(3) 置き換えないので、1.3 との差（redline）には何も出ない。

### 15.15 語の揺れの道具（scan_draft_terms.py）の最初の結果を読んだ（変えない・2026-11-16）

portfolio-9b が §15.11〜§15.14 の型を道具にした（`scan_draft_terms.py`・2026-11-16）。T76 の後の草案で、(a) ほぼ同じ列挙の違いは 0 件、(b) 同じ指し先の言い方の揺れは 2 件、(c) 他の条の定義を借りる語は 8 つの指し先に分かれた。

| 道具の出力 | 読み | 扱い |
| :-- | :-- | :-- |
| (b) *"a patent claim that Section 8 reaches"*（§2.8）/ *"the patent claims Section 8 reaches"*（§6.1・§11.4）| 冠詞と数と関係詞 *that* の有無だけで、指し先は同じ。§2.8 の *that* は T75 で挿入句にしたときに、*Covered Right* に *Section 8 reaches* が掛かる読みを避けるために置いた | 変えない |
| (b) *"Sections 8.1 and 8.4 reach"*（§8.3）/ *"the patent claims that Sections 8.1 and 8.4 reach"*（§8.6）| §8.3 の *reach* は文の動詞（*"Sections 8.1 and 8.4 reach a patent claim only as to …"*）で、指し先を名指す句ではない。§8 全体（§2.8・§6.1・§11.4 の *Section 8 reaches*）と §8.1・§8.4（§8.6）の違いは、§8 の請求項が §8.1 と §8.4 の 2 つから成るので、集合は同じ | 変えない |
| (c) §2.8 を借りる 2 か所（§5.3・§12.4）がどちらも「人」 | T74〜T76 の結果がそのまま出ている —— 範囲と限度は借りない | 揃っている |
| (c) §15.1 を借りる §2.4 *"Section 15.1 governs"* が「範囲」 | §2.4 の 3 つの足場の読みを §15.1 に委ねる文で、§15.1 は *in respect of the Work* の下にある。§2.4 の約束（Dedicator の側）に §15.1 が効くかは §17.4（50）が答えた | 変えない |

**⚠ 逆側**: 道具は語の形を拾うので、T74 の欠陥（*binds* が範囲まで借りる）のような**動詞が運ぶ借り方**を、(c) の「借りる種類」の推定が正しく分けられるかは、T74 の形に当てて確かめていない —— 9b へ、T74 の文（*"bind those whom Section 2.8 binds"*）を入れたとき (c) が「範囲」か「拘束の相手」を出すかを確かめてほしいと頼んだ。

### 15.26 T89 —— §2.9 を文書の中の効果に絞る（+3 語・2026-11-16・【反例待ち】）

**種**: portfolio-50 と 30 が §18 の ② として送り、T84〜T88 の束から取り残した（50 の 1 巡の指摘）。§2.9 *"Nothing in this Dedication is conditioned on, suspended by, or revived by an insolvency … or by any act of a trustee …"* は、倒産手続と管財人の行為の**効果**まで言い切る。管財人が無償の処分を否認できる法域（ドイツ InsO 134 条・30 が条文を取得）では偽になりうる —— T81 と同じ型。

After: *"Nothing in this Dedication is, under its terms, conditioned on, suspended by, or revived by an insolvency …"*

**消える／狭まる不確実性**: ドイツで旧文が偽になる読み（§18.1 の §2.9 の行）。否認されうるかは法の側に残り、問 8 が持つ。**2026-11-30 訂正**: Tempnology（2019）は拒絶そのものの効果を述べ、別の要件を持つ否認権を区別している。「旧文は米国ではほぼ真だった」という当初の評価は広すぎた。米国の否認権への当たり方も法の側に残る（`jurisdictions.md` §5・`rounds/2026-11-30-us-tempnology-rejection-avoidance-snapshot.txt`）。

**⚠ 逆側**: (1) *under its terms* は、法による停止・否認が在ることを本文が自分で示す。(2) 第 2 文（管財人を §2.8 の譲受人として扱う）は変えないので、管財人が §2.8 の拘束を受けるかは法が決める（問 8）。

**反例の担当へ（30・50）**: (a) *under its terms* が、*conditioned on* の部分（文書の条件の言明・もとから真）まで弱めると読まれるか、(b) 第 2 文の *"Such an officer is a person to whom rights are transferred"* も効果の言い切り（管財人が譲受人に当たるかは法が決める）で、同じ型か。

### 15.30 T95 —— 処理の産物の閉じた 5 語に other data を足す（+6 語・2026-11-18）

**種**: 実務家への問い 2。§1.7・§6.4・§8.4 は *"model, parameter set, weight, embedding, or output"* の閉じた 5 語を使う。LoRA のアダプター、量子化・統合したチェックポイント、KV キャッシュ、ベクトル索引、モデルの出力から蒸留したデータセットが入るかは語の読みに依る。Chestek 氏 2025-12-06 *"the vocabulary for AI is fluid and constantly changing"*（`reviewer-positions.md` §1.159）。

After（3 か所）: *"model, parameter set, weight, embedding, output, or other data"*

**語の選び方**: 初めの案 *other artefact* は、portfolio-50 の先の反例で退けた —— *artefact* は作られた物一般で物理の物を含み、§8.4 の特許の許諾が、モデルの出力の設計図から作ったチップや装置の製造・販売まで伸びる入口を開く（B7・CERN-OHL-P の Product の帯へ自分から入る）。挙げた産物はどれもデータなので *other data* で覆え、綴りの問いも消える。

**消える／狭まる問い**: 実務家への問い 2 は、データの産物については消え、データでない産物（物理の装置）は意図して外に残る。

**機械層と折り返し**: 50 の 1 巡（語に反例なし）の指摘で、§6.4・§8.4 と T94 の §8.1 に残っていた不揃いの折り返し（1 行に 3 語の行・行の途中の改行）を、凍結する本文に残さないよう 3 条とも詰め直した（語数は変えない）。そのために外れた mutation の anchor 4 つ（468r の §6.4 *not decided here*・468 の §8.4 *alone*・468u の §8.4 *resulting from Computational Use of the Work*・468o の §6.4 *license*）を、折り返しに依らない 1 行の短い句へ移し、4 つとも手で RED を確かめた。**反例の結果（50）**: *output* と *data* の重なりは害が無く、*output* はデータでない出力（ロボットの動きなど）を受けるので残す意味がある。§1.7 の reproduction・extraction で Work の写しも「処理から生じたデータ」に入るが、§6.4 は Dedicator の Covered Rights の請求だけを外し、§8.4 は因果の限定と *Section 8.1 alone governs a feature added to the Work* を残すので、§8.1 の但し書きを迂回する道は開かない。

**⚠ 逆側**: (1) §8.4 の特許の許諾が、名指さないデータの産物にも及ぶ（因果の限定 —— 侵害する特徴が Work の内容から生じる —— は残る）。(2) 学習データそのもの（Work の写しを含むデータセット）が *data resulting from Computational Use of the Work* と読まれる余地 —— その写しは Work であり §4 が受けるので害は無いと読むが、§6.4 の「権利が在るかを決めない」の範囲に Work の写しが入ると読まれると、§6.4 と §4 が重なる。(3) +6 語（B3）。

**反例の結果**: 30 —— (a) 立たない: Work の写しを含むデータセットが §6.4 の *other data* に入っても、§6.4 は「Dedicator の権利の下で請求が生じない」と言うだけで §4 と同じ向き。中の Work の写しの権利は §4 が受ける。(b) 立たないが、意図した向きの狭まりを生む: *other data* の *other* は前の 5 語もデータだと告げる（同類の語の読み・ejusdem generis）ので、*output* は「データとしての出力」に絞られ、出力から作った物理の物は、§8.1 の Work 自体からの派生でない限り外れる —— 50 の *artefact* への反例と同じ向きで、意図に合う。(c) 立たない: EU の Data Act の *data*（行為・事実・情報のデジタルの表現）は ACD の用法と食い違わず、DB 指令は *data* の語に特別の意味を与えない、日本の著作権法は定義しない（条文は 2f の帯・未取得）。登録した問い: (a) 上の (2) の読み —— Work の写しを含むデータセットが §6.4 の *other data* に入るか、(b) *output* と *other data* の重なり（出力はデータ）が、5 語のうち *output* を空にする読みを作るか、(c) *data* が法域で特別の意味（EU の Data Act の *data*、データベース権）を持つ読み。

### 15.33 T100・T101・T102・T103 —— 一意化の束 2（−11 語・2026-11-18〜19・30・50・2f の 2 巡済み）

| 試作 | 条 | Before → After | 別の読み（UNIQUE-READING の行）|
| :-- | :-- | :-- | :-- |
| T100 | §11.2 | *"Nominative reference is unaffected. You may … and You may name the Dedicator for that purpose."* → *"Section 11.1 does not restrict nominative reference, including stating truthfully … and naming the Dedicator for that purpose."*（0・1 巡の後に形を変えた）| 最後の文の *"You may name the Dedicator"* が §11.1 の与えない名の権利を与える（§19.4・2f）|
| T101 | §12.2 | 引き金 *"Where the law of a jurisdiction provides that Moral Rights are personal to the author, inalienable, or incapable of waiver, Section 12.1 does not apply …, and instead"* を無くし、*"The covenant and the consent are given for every jurisdiction, whether or not Section 12.1 has effect there."*（−15・1 巡の後に形を変えた）| 引き金の語がどの法域で §12.1 を外すかを割る（§19.4・30・2f）|
| T102 | §14.1 | *"OR PERSONAL INJURY THAT APPLICABLE LAW DOES NOT PERMIT TO BE EXCLUDED"* → *"OR PERSONAL INJURY, IN EACH CASE WHERE APPLICABLE LAW DOES NOT PERMIT IT TO BE EXCLUDED"*（+4）| 条件が最後の *PERSONAL INJURY* だけに掛かる（§19.5・9b）|
| T103 | §12.3 | *"in respect of a work that the Dedicator has chosen"* → *"in respect of the Work, which the Dedicator has chosen"*（0）| *a work* が他の文書で共有地に置いた作品まで広げる（§19.4・30）|

§2.2 の *may not* は試作にせず、UNIQUE-READING §19.1 に一意の行を置いた（*has no power* は法についての言明になり、E86 の型で偽になる）。

**1 巡目の結果（2f・30）**: T100・T102・T103 は反例なし（*mark or name* は §11.1 の列を覆う。T103 は問い 3 (c) の読みを有利に変える —— 目的の句が *has chosen to place* に掛かる説明になる）。**T100 に反例（50）**: 最初の形 *"requires no right in a mark or name"* は、名指しの使用に権利が要らないかを法の効果として言い切る（§18 で外してきた型）→ 文書の言明 *"Section 11.1 does not restrict nominative reference, including …"* にし、付与と読まれた *You may* も外した。**T101 に反例**: 引き金を *"personal to the author or incapable of waiver"* にしても、*personal to the author* が「譲渡できない」の言い換えに読まれ、英国（CDPA 94 条）・米国（§106A(e)(1)）で §12.1 がまた外れる。§1.2 の定義が 3 語を 1 つの束で並べることもその読みを支える（2f）。30 は「放棄を許さない程度で」と書く形を勧めた。**1c の判断**: どちらの直しも引き金を残すので採らず、引き金を無くした。2026-11-01 の検討（CHANGELIST の「§12 死後の人格権・法域差」の行）が、英国・米国で §12.2 が働くのは *inalienable* に当たるからで、署名の無い §12.1 の放棄が方式（CDPA 87 条 2 項・§106A(e)(1)）で外れても約束が残る、と読んでいたことに当たった —— *inalienable* を外す形も「程度で」の形も、放棄を許すが方式を要る法域で約束を消す。無条件の形は §8.6（*"given for every jurisdiction"*）と同じで、11-01 の行が仮説上の残余として残した穴も閉じる。**2 巡目の問い**: (e) 約束と同意が放棄の効く法域でも重ねて働くことが、§12.4（死後の承継者を縛る）・§12.6（一部無効）と食い違わないか、(f) *"whether or not Section 12.1 has effect there"* の *effect* が「全部の効力」と「一部の効力」で割れないか。

登録した 1 巡目の問い: (a) T100 の *mark or name* が §11.1 の *logo* と *trade name* を受けるか、*requires no right* が「言及なら商標法の主張を受けない」と Dedicator の約束に読まれないか（§11.1 は権利を与えないだけで、第三者の商標権は扱わない）、(b) T101 で、ドイツのように「譲渡できず、放棄は一部だけ」の法域が *incapable of waiver* に当たるか（当たらなければ §12.1 が働き、放棄できない部分が残る）、(c) T102 の *IN EACH CASE WHERE* が「法が除外を許す場合は除外される」を積極に言うと読まれ、§14.2 と重ならないか、(d) T103 の非制限の関係節が、問い 3 (c)（目的の句が同意を狭めるか）の読みを変えるか —— 説明の句なら狭めない読みに寄る。

### 15.34 T104〜T108 —— 一意化の束 3（+22 語・2026-11-19）

| 試作 | 条 | Before → After | 別の読み（UNIQUE-READING の行）|
| :-- | :-- | :-- | :-- |
| T104 | §5.2(b) | 頭に *"other than under trademark rights or rights in a name (Section 11.1),"*（+12）| Dedicator の商標の指針が (b) の違反になる（§19.2・30）|
| T105 | §10.2 | *"under these or any other terms"* → *"under this Dedication or any other terms"*（+1）| *these* の先行詞（§19.3・50・2f）|
| T106 | §2.5 第 2 文 | *"… is revocable or ineffective for want of consideration or formality"* → *"that, for want of consideration or formality, this Dedication is revocable or ineffective"*（0）| 理由の句が *ineffective* だけに掛かり、法定の撤回の主張まで封じる（§19.1・1c・2f）|
| T107 | §1.9 | *"offering the Work, with a notice of this Dedication, to the public"* のカンマを外す（0）| 通知の句が提出に掛かる（§19.1・2f）|
| T108 | §6.5 第 1 文 | *"Section 6 operates on its own footing (Section 2.4) and also states expressly what …"*（+9）| §2.4 と §6.5 の食い違い（§19.1・§19.2・30）|

**反例の結果（30・50）**: 5 本とも反例なし。(a) *under* は権利の根拠を要するので、Work の使用そのものの条件を「商標に基づく」と装っても除外に入らない（50）。(b) カンマを外しても *submits* との間に *in either case* が挟まり、*for inclusion in the Work* の前のカンマが残るので、宛先に戻る読みは立たない（30・50）。(c) §6.5 第 2 文の *It* は *Section 6* でも「§6 が述べること」でも効果は同じ（50）。(d) T106 は 30 の読む意図（2 つの理由に限る）を語で固める。T108 は §6 を宣言から独立の足場へ変えるので、REVIEWERS・逐条リファレンスの §6.5 の行と、against / objection-map で「§6 は宣言的」と答えた所の追いかけが要る（50 が受け持つ）。登録した問い: (a) T104 の *under* が「商標の権利から生じる義務」だけを外し、商標法の届かない名指しまで縛る契約の義務は (b) の内に残る、と読めるか、(b) T107 でカンマを外すと *to the public or to those invited to contribute* が *submits* の宛先に読まれる余地が戻らないか（T35 が閉じた読み）、(c) T108 の後の §6.5 第 2 文 *"It is stated expressly because …"* の *It* の先行詞、(d) T106 の後、錯誤など 2 つの理由以外の無効の主張は約束の外で、§2.2 と §15.2 が受ける、という 30 の読みが保たれるか。

### 15.35 T109・T110 —— 一意化の束 4（+4 語・2026-11-19〜20）

| 試作 | 条 | Before → After | 別の読み（UNIQUE-READING の行）|
| :-- | :-- | :-- | :-- |
| T109 | §16.2 | *"sufficient notice of these terms, and the terms apply in full"* → *"sufficient notice of this Dedication, and its terms apply in full"*（0）| tag が §1.9 の *a notice of this Dedication* に当たらない（§19.5・1c の指示語の掃引・9b）|
| T110 | §2.2 第 1 文・第 2 文 | *"This Dedication is irrevocable. The Dedicator may not withdraw it, and may not impose"* → *"This Dedication is made irrevocably. Nothing in this Dedication permits the Dedicator to withdraw it or to impose"*（+7・1 巡の後に形を変えた）| 限定の無い *may not* が法の与える撤回まで封じ、T106 の §2.5 と射程が食い違う（§19.1・2f）|

指示語の掃引（these / those / such の 20 件）の残り: §8.5 の *these licences* は Sections 8.1 to 8.4 のうち licence が §8.1・§8.4 だけなので一意（50 の帯）、§11.4 の *those laws* は前の文が残りを閉じるので一意（2f の帯）。9b の scan_draft_ambiguity (n) が同じ型を機械で出す。

**1 巡目の結果**: 2f・9b —— 反例なし。50 —— T110 に 2 つ: (a) 第 1 文 *is irrevocable* が法の効果の言い切りのまま（REVIEWERS などが単独で引く文）→ *"This Dedication is made irrevocably."*、(b) 文頭の *Under this Dedication,* が *may not impose* にも掛かり外の手段を許すと読ませる → *"Nothing in this Dedication permits the Dedicator to withdraw it or to impose …"*。T109 は 3 人とも反例なし。**2 巡目の結果**: 30 —— (d) *is made irrevocably* は行為の言明で、慣用の目印 *irrevocably* は残る、(e) *it* は *this Dedication* だけ。残りとして後半の *may not impose* が「力の否定」と「禁止」で割れる（Cowan 氏の型）→ *or to impose*。50 —— §5.2(b) にだけ商標と支払いの除外が入ると §2.2 の限定の無い禁止と食い違う → 同じ直しで閉じる。登録した 2 巡目の問い: (d) *irrevocably* が「撤回できない」の強さを落とすと審査者に読まれないか（§10.4 と第 2 文が担う、と読む）、(e) *Nothing in this Dedication permits … to withdraw it* の *it* の先行詞。

登録した 1 巡目の問い: (a) T110 の *Under this Dedication* が第 2 文の *may not impose any further term* にも掛かり、Dedicator が Dedication の外で（契約で）条件を課すことを許すと読まれないか —— §5.2(b) が別に禁じる、と読む、(b) T110 の後、第 1 文 *irrevocable* が限定の無いまま法についての言明と読まれ、E86 の型で偽になるか、(c) T109 の *its terms* の *its* の先行詞。

### 15.37 T118 —— 支払いの除外を 2 つの条で同じ線に（+29 語・2026-11-20）

| 試作 | 条 | Before → After |
| :-- | :-- | :-- |
| T118 | §5.1・§5.2(b) | *"or for a payment You agreed to make"*（§5.1）と *"… for a copy"*（§5.2(b)・T112）→ どちらも *"or for a payment You agreed to make for providing a copy or for a service that is not permission to use the Work"*（§5.1 +16・§5.2(b) +13・1 巡と 2 巡の後に形を変えた）|

30 の勧め（§5.1 にも *for a copy* を足す）を採らなかった理由: §5.1 の除外は有償サポートの代金請求を約束の外に置くために足した（#272・faq A30）。写しに限るとサポートの代金請求が約束に反する。§5.2(b) を §5.1 の広さに揃える案は、使用料の契約を (b) の外に置く。*for a copy or a service* はその間に線を引く。

**1 巡目の結果（30）**: (a)(c) は立たない（SaaS の利用料は §5.2 末段と同じ向きで約束の外、faq A30 の答えは変わらない）。(b) が立つ: 許しそのものを「サービス」と名づけた代金が除外に入る → *a service* を *a service other than permission to use the Work* にした（30 の案 *a service the Dedicator performs* は「承認は行うサービスか」の問いを残す）。**2 巡目の結果（50）**: 反例なし。*other than permission to use the Work* は *a service* に掛かる（写しは許しでないので *a copy* に掛かる読みは意味を持たない）。逆側の「使うたびの写し」の従量課金 → *for providing a copy*。30 —— (d) 入れ子の *other than* はほぼ一意だが、同じ語が 1 文に違う働きで 2 度出る → 2 つ目を *that is not* に。(e) 再許諾の代金は You が受け取るもので Dedicator の請求にならない（意図どおり）。登録した 2 巡目の問い: (d) (b) の頭で 2 つの *other than* が入れ子になり、2 つ目が (b) の除外の列に読まれないか、(e) *permission to use the Work* が §4.1 の licence の再許諾（sublicensable）の代金まで外すか —— 外すのが意図（再許諾は無償の許しの受け渡し）。

登録した 1 巡目の問い: (a) *a service* が、§5.2 末段の *"a service through which the Dedicator runs the Work for others"*（SaaS）と同じ語になり、SaaS の利用料の請求が §5.1 の約束の外に置かれるか —— §5.2 末段が SaaS の条件を §5 の外に置くのと向きが揃う、と読む、(b) 使用料を「サービスの代金」と名づける余地、(c) faq A30 と SELF-AUDIT の §5.1 第 2 肢の行の答えが変わらないか。

### 15.42 T126 —— §14.2 の否定の範囲と §14.1 の優先（+2 語・2026-11-20）

4 巡目の型「否定の範囲（no / not / nothing が並びのどこまでに掛かるか）」を全条に当てた（1c）。立ったのは §14.2 第 1 文の 1 つ: *"does not permit the exclusion or limitation of a liability"* の *not* が並びの両方に掛かると「除外も制限も許さない場合」だけになり、後半の「法の許す限り制限する」が空になる。*"does not permit a liability to be excluded"* にした。ほかの否定（§2.3 *need not* の列、§6.4 *No … under A or under B*、§8.2 *no condition* / *not terminable*、§8.5 *neither … nor*、§11.4、§12.3 *extend to no other work*）は、並びの全部に掛かる読みしか立たない。

**1 巡目（50）**: 反例なし。除外も制限も許さない法域では「法が許す最大限」が 0 になり責任は制限されない —— 文は偽にならない。形: 2 行目の短い折り返しを §14.2 全体で詰め直した（mutation の anchor は残った）。2f —— 立つ（条どうしの食い違い）: 新しい引き金は §14.1 の除外の句の条件と重なり、故意・重過失・死亡・身体傷害の責任で、法が除外は許さないが制限は許す法域では §14.2 が「制限する」、§14.1 が「§14 の何も制限しない」と逆を言う → 頭に *Subject to Section 14.1,*（2f の (ii)・§15.22 の一意の判断を語に置いた）。**2 巡目（50・9b）**: 反例なし。*Subject to Section 14.1* は第 1 文に掛かり、第 2 文に掛かると読んでも同じ向き（制限しない）。BGB 309 条 7 号（約款で生命・身体・健康の侵害の責任と、重過失・故意によるその他の損害の責任の除外も制限も無効）とは、§14.1 の例外に *WHICH NOTHING IN SECTION 14 LIMITS* が働き §14.2 が上書きしないので、除外も制限もしない結果になって合う —— −2 の形では §14.2 が「法が許す限り制限する」と読め、効力維持的縮減の禁止で条項が全体として落ちる読みに近づいていた（50）。30 —— (a)(b) とも立たない（*a liability* は法が除外を許さないどの責任でもで、*Subject to Section 14.1* が外すのは 4 つの範疇だけ。製造物責任・消費者の法定の権利などは §14.2 の内に残る）。記録する選択（30）: 4 つの範疇で法が除外は許さないが制限は許す場合（例: 英国 UCTA 2 条 2 項の過失による財産的損害は合理性の基準の下で制限できる）、*WHICH NOTHING IN SECTION 14 LIMITS* により ACD は法の許す制限も使わない —— Dedicator が使える制限を手放す向きで、受け手に有利（§15.1 と同じ向き）。BGB 307 条の透明性の問いは §14.2 の既存の行（BGH の判例は未取得）に残り、T126 で増減しない。T125 の問い (a)(b) も 30 から反例なし。逆側: 309 条 7 号 (a) は健康の侵害を名指すが §14.1 は *PERSONAL INJURY* —— 含むと読むのが自然だが、ドイツの語との対応は問い 9 に残る。**反例の担当へ（30・50・9b）**: (a) 制限も許さない法域で、新しい文が「その責任は法の許す限り（＝ 0）制限される」と読まれ、§14 の残り（*"the remainder of Section 14 continues to apply"*）と合うか、(b) *a liability* の不定冠詞が §14.1 の 4 つの範疇（*WILFUL MISCONDUCT* など）だけに限られる読みを作らないか。

### 15.43 5 巡目 —— 量化子（any / every / each / all）の範囲（立つもの 0・2026-11-20）

型 (6) を全条に当てた（1c）。量化子が否定と同じ文に在るもの、または 2 つ以上在るものを抜いた 53 文を読み、別の読みの立つものは無かった。目立ったもの: §13.2 *"DOES NOT WARRANT THAT ANY SECTION OF THIS DEDICATION IS EFFECTIVE IN ANY JURISDICTION"* —— 否定の下の *any* は「どの条も、どの法域でも」と強く読むのが自然で、「すべての条がすべての法域で効くとは保証しない（一部は保証する）」の弱い読みは英語として立ちにくい（逆側: 弱い読みを取る読み手には §13.1 *"WITHOUT WARRANTY OR CONDITION OF ANY KIND"* が受ける）。§5.1 第 1 文 *"in respect of any use of the Work"* は第 2 文の *"that this Dedication permits or purports to permit"* の限定を持たないが、Dedication がどの使い方も許す（§4.1 *for any purpose whatsoever*）ので割れない。§12.2 第 2 文 *"any act by You or by any such person"* は §11.3 の行為を含みうるが、§12.5 が外す。§16.4 *"under any name that contains"* は名と識別子の両方に *any* が掛かり、*regardless of case* がそれぞれに付いて一意。

### 15.44 T127 —— 6 巡目（定義語と一般語の混用）・§16.3 の *work*（0 語・2026-11-20・【反例待ち】）

型「定義語と一般語の混用」を全条に当てた（1c）。小文字の *work* は 9 か所、*reservation* は 1 か所。立ったのは §16.3 *"to any work in which they hold or may hold rights of their own"* の 1 つで、T119（§16.2）と同じく、データベース権だけが立つデータが *work* の外と読まれうる → *"to any material in which …"*。ほかは一意: §1.2（人格権の定義の一般語・§12.1 の *in the Work* が範囲を限る）、§1.9 *work of authorship*、§1.10 *the use of a work*（他人の作品も含む留保の定義）と *a reservation of the kind*（定義の中）、§4.2 *derivative and collective works*、§6.5 *a work meant to be learned from*、§11.3 *associated with a work*（どの作品についての偽の表示も、が意図で §5.1 の除外と合う）、§12.3 *no other work*。

**1 巡目（50）**: 反例なし。(a) 同じ句の *in which they hold or may hold rights of their own* が限る（§2.7 と同じ線）。(b) §1.3 の Work は当てた後の定義語、§16.3 の *material* は当てる前の一般語で、定義語を使わないことで区別がむしろ語で保たれる —— T127 の前は小文字の *work* と定義語 *Work* が大小文字だけで割れていた。

**7 巡目（*or* の包含と排他・1c）**: *either* / *whether … or* の 18 か所を当て、排他の読みの立つものは無かった。§8.6 *whether either licence is effective* は 2 つの許諾それぞれについて判定を求めない、と読め、§16.2 の *or, where it identifies none* は通知の対象の別の選択肢を足す語で、前の列の *or* と働きが違う。

**反例の担当へ（30・50・9b）**: (a) *material* が、Dedicator が権利を持たない素材にも当てられると読ませないか —— 同じ文の *in which they hold or may hold rights of their own* が限る、(b) §16.3 と §1.3（1.0 では §1.2・*"the material to which the Dedicator has applied this Dedication"*）が同じ語になり、当てる前の素材と当てた後の Work の区別が保たれるか。

### 15.46 T128・T129・T130 —— 法の側から語に戻す 1 本目（+11 語・2026-11-20）

50 が草案全体を「法の効果の言い切り」の動詞（*takes effect* / *operates* / *binds* / *is severed* / *continues in full force* / *arises*）で走査し、T81・T85・T110 と同じ型の候補を 4 つ挙げた。採ったのは 2 つ: T128 §4.4 *"it is granted whether or not Section 3 takes effect"*（+1・§8.6・§12.2 の *is given* と揃う）、T129 §15.2 *"it is to be treated as severed …, and the remainder as continuing in full force everywhere"*（+5・第 1 文の *is to be reformed* と揃う）。採らなかった 2 つ: §2.3 *takes effect without any act of acceptance* は §15.23 で「変えない」と決めた（語を絞っても知らない受け手の地位は変わらず、B10 と入口の文を弱める）—— それを覆す新しい材料が無い。§1.4 *operates severally as to each* は Dedicator ごとに独立という構造の言明（§2.4 と同じ働き）で、UNIQUE-READING の根拠と mutation の anchor に引かれている。

**1 巡目（50）**: 反例なし。(a) T128 は第 1 文と同じ付与を条件の側から言い直すだけで、目的語も時点も同じなので 2 度目の付与とは読めない（*its grant does not depend on whether Section 3 takes effect* の形もあるが +2 で意味は同じ）。(b) T129 は、法廷が可分を認めない法域（ドイツの効力維持的縮減の禁止）で文が何も言わなくなるのが狙いで、§18.5 の ③ と整合する。逆側: *treated as* は読み手への指示で、旧文より受け手に弱く聞こえる（T85・T110 と同じ）。**2f**: (a)(b) は立たない。(c) 立つ（同じ働きの文が片方だけ言い切り）: §12.6 *"the invalidity affects no other Section"* が T129 の後も断定のまま → T130 *"the invalidity is to be treated as affecting no other Section"*（+5）。2f の推す後半を落とす形（−6）は、§12.2 第 3 文との対の片方だけが消え、§12 の読み手が §12 だけで分かる形でなくなる（2f 自身の逆側）ので採らない。**T130 の 1 巡（2f）**: (d) 重なりは意図（§12.6 は §12 の読み手に結論を §12 の中で言う文）。*no other Section* の *Section* は、同じ文の *Section 12.2* と同じく小節も指すので、§12.1・§12.3〜§12.5 も含む（§12 の外の条だけと狭く読む余地は立たない）。登録した問い: (a) T128 の *is granted* が、§4.4 第 1 文 *"is granted independently of Section 3"* と同じ語を 2 度使い、2 つ目が「改めて付与する」と読まれないか、(b) T129 の *is to be treated as* が、法廷でなく読み手（You）に向けた指示と読まれ、法廷が可分を認めない場合に何も言わない文になるか —— それで良い（法の側に残す）、と読む。

### 15.47 T131 —— §6.4 の「請求は生じない」を法に条件づける（+7 語・2026-11-20）

§6.4 第 1 文の頭に *"To the fullest extent the law permits,"* を足した（*No* → *no*）。*arises* は法の効果の言い切りで、§3〜§5 が効かない場面では偽になりえた（1c の候補・30 が 2 巡目の自分の一意の行を覆して (A) を推した）。§2.8・§5.3・§12.4・T125 と同じ句。折り返しは詰め直したが、§6.4 の mutation の anchor 3 つ（*You owe nothing under this*・*such thing is not decided here*・*license, disclose, or attribute*）は 1 行に保った。

**1 巡目（50）**: 反例なし。(a) 後半は文書の中身の言明なので掛かっても狭まらない。(b) 入口の B10 の対置の表の §6.4 の行・REVIEWERS 119 行・292 行（*§6.4 attaches nothing to outputs*）は、どれも後半の *owe nothing under this Dedication* の側に立ち、T131 が限った前半に頼っていない —— 入口を直す所は無い。(c) SECOND の *Section 6.4 alone would leave …* の前提（§6.4 は Covered Rights だけを言う）は変わらない。逆側: 法が Dedicator の権利の行使を許す場面では前半が空になり、§5.1 の約束と §4 の許しが受ける（§2.4 の独立の足場の形）。登録した問い: (a) 句が後半 *and You owe nothing under this Dedication* にも掛かり、文書が受け手に何も課さないことまで法に条件づけると読まれないか（30 の読み: 掛かっても狭まらない）、(b) B10 の gap の主張（モデルと出力に請求が生じない）が §6.4 の言い切りを根拠にしていないか —— していれば入口の文を「法の許す限り」に合わせる（50）、(c) §8.4 の理由の記録（SECOND の *"Section 6.4 alone would leave …"*）の前提が動かないか。

### 15.49 段 7 の通読 —— 30 の帯（§5〜§7）（立つもの 0・2026-11-20）

30 が §5〜§7 を頭から終わりまで読んだ（T131 と T132〜T134 の後の main）。参照（§2.4・§2.5・§2.7・§2.8・§8・§8.6・§10.1・§11.1・§11.3・§11.4・§15.1）はどれも今の条を指す（道具で照合した）。CHANGES の箇条の引用は、どれも 1.3 か今の草案のどちらかに在る（同じ道具）。試作を重ねた文: §5.2 の末段の *those terms* は手段（*measures*）を含まず、T98 と T124 の線（素材に掛けた手段は §5 の外）と合う。§6.3 の *is able* は T125 で替えなかったまま（他人の留保を撤回する文で働きが違う・§15.41）、§6.4 は T131 の後で §2.8・§5.3・§5.2 の授権と同じ句を持つ。**記録しておくこと（本文の欠陥ではない）**: CHANGES の §5.1 の箇条は 2 つ続き、1 つ目は *"reaches a claim "for" a use"* と途中の形を「now」で述べ、2 つ目がそれを置き換える —— 1.3 と今の草案のどちらにも無い形を、変更の記録として順に並べている。凍結で付録に写すとき、1 つ目だけを読む審査者は今の文と食い違うと読む余地がある（1c へ）。
