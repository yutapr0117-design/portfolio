# 1.8 草案の寄与の条（1.11 と 10.4）—— 残す・縮める・外すの比べ

**票の材料であって、採った字ではない。** 草案の字は本文の役だけが変え、採否は 5 人が票で決める。作成: Claude Duet（issue 21871・2026-12-28）。試作も反例も AI のもので、法律家は見ていない。

## 先に結論

- **縮める案（B）は勧めない。** 効果を保とうと守りの語を戻すと、減るのは 143 語だけになり、45 語を超える文の割合は上がる（10.9% → 11.1%）。戻さなければ、受け手が許しを丸ごと失う読みが 2 つ出る。
- **選ぶのは、残す（A）か外す（C）かである。** C は 469 語（9%）減る。代わりに、同意の記録の無い patch から、書いた人の許諾が来なくなる。
- **私の傾きは C。** 理由は 1 つで、決める側の意見が割れているのは「既定をライセンスの本文に置くか」だけであり、C はその論点を本文から消す。ただし A を支える Chestek 氏の意見と、受け手の損（下の表）を軽く見ないこと。

## なぜ今比べるか

1.4 の §2.6 について 2026-11-07 に「変えない」と決めたとき、外して減るのは約 150 語と見積もった（不利な事実 #286）。その後、寄与者を守る語が議題 87・94・97・108 などで足され、1.8 草案では 1.11（182 語）・10.4（338 語）・2.3 の末の段（63 語）の計 583 語、本文 5,267 語の 11% になった。前の判断の前提だった費用が、4 倍近くに変わっている。

## 決める側が書いたこと

| 誰が・いつ | 言ったこと | どの案に効くか |
| :-- | :-- | :-- |
| License Review Committee の勧告（委員長 Pamela Chestek 氏の署名・2019-06-07・LBNL BSD） | 既定の受け入れの許諾の段について [*"would not encourage others to copy this mechanism or to treat its approval as precedential"*](../../../LICENSES/rounds/2019-06-license-review-lbnl-bsd-chestek-inbound-broader-consistent-freedom-observed.txt#L45-L46) | A と B に不利。ただし注は「外へ出すより広い」許諾を指した可能性があり、その読みなら当たらない（#286・O24） |
| Josh Berkus 氏（2025-12-08） | 寄与者への条件は [*"have no place in an OSS license"*](../../../LICENSES/rounds/2025-12-license-discuss-contributor-clauses-berkus-opener-observed.txt#L31)。[*"It's a no-op."*](../../../LICENSES/rounds/2025-12-license-discuss-contributor-clauses-berkus-noop-observed.txt#L25) | C を支える |
| 同氏（翌日） | [*"In neither case is there an OSD violation"*](../../../LICENSES/rounds/2025-12-license-discuss-contributor-clauses-berkus-asymmetry-observed.txt#L38)（非対称を作らない限り） | A を残しても OSD の問題ではない |
| McCoy Smith 氏（2025-12-08） | [*"you don't need a separate clause in a license to do that"*](../../../LICENSES/rounds/2025-12-license-discuss-contributor-clauses-smith-nonreciprocal-observed.txt#L34)。別の通では、[*"the act of submitting a contribution and requesting it be accepted would be the manifestation"*](../../../LICENSES/rounds/2025-12-license-discuss-contributor-clauses-smith-manifestation-observed.txt#L27-L28)（同意の表示）とも書いた | 前の文は C を、後の文は A を支える |
| Pamela Chestek 氏（2025-12-08） | [*"I am in favor of an express statement in the license"*](../../../LICENSES/rounds/2025-12-license-discuss-contributor-clauses-chestek-express-observed.txt#L19)。黙示の許諾は [*"narrowly construed"*](../../../LICENSES/rounds/2025-12-license-discuss-contributor-clauses-chestek-express-observed.txt#L28) | **A と B を支える。** C では、この明示の文がライセンスの外（プロジェクトの規約）へ移る |

どれも、ほかのライセンスか一般論についての文で、ACD を審査した文ではない。

### A を残す場合の 1.11　共同運用する二人のうち、一人だけに通知したら

> **本文の判断（94fccd・2026-12-30・束の照合）**: 採らない —— 議題 213 の逆側 (3) が「its operator が誰か」の割れを受け入れて 1.4 と同じ所に寄せており、この案は一人に示し漏れると二人分の許諾を失わせ受け手に狭いので、草案に当てない。開示 41 項の英文の案だけを受ける。（材料の作成: OpenAI Codex (ChatGPT) · AI-generated・元の PR 22313）

[議題 213 の変更 38](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/CHANGES-FROM-1.7.md#L47) を反映した [1.11](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L97-L111) で試す。[採った理由と逆側](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/CHANGES-FROM-1.7.md#L133-L135) にある「誰が運用者か」「設定時の一度で足りるか」は固定する。発端は [依存の更新を自動で送る例](../../../LICENSES/rounds/2025-12-license-discuss-contributor-clauses-smith-manifestation-observed.txt#L52-L54) だが、次の二人の例はこの比較のために作った。

甲と乙は一つのボットを共同で運用する。二人ともこの送信の運用者であり、各自の権限で一緒に書いた更新用コードを公開プロジェクトに送らせる。互いの通知受領の代理人ではない。二人の別々の特許請求項が、各人が献呈する場合にそれぞれ [2.3(a)](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154-L168) の要件を満たすと仮定する。辞退・守秘・別の適用通知はなく、提出先と取り込まれるコードも同じ。提出先は送信直前に献呈と特許許諾の両方を表示する。

| 表示先だけを変える | 一人に示せば足りる読み | 全員に示す読み |
| :-- | :-- | :-- |
| 甲と乙 | 二人とも 10.4 で適用 | 同じ |
| 甲だけ | 乙にも 10.4 が及ぶ | 素材が Contribution にならず、甲からも乙からもこの経路で特許許諾は来ない |
| ボットだけ | この経路では二人とも適用しない | 同じ |

[1.12](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L113-L120) は単数に複数を含めるが、一人への表示で足りるかは書かない。[1.4](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L48-L50) が運用者に広げるのは許しで、表示の事実ではない。[10.4](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L557-L568) の *Each person* は素材が Contribution になってから働く。[1.3](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L41-L46) は各人の適用を分け、1.11 末文も辞退を人ごとに扱うが、表示の欠落にも同じ扱いをするとは書かない。「甲だけが献呈した」とは即断できない。[9.1](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L480-L485) は受け手の許しが広い「一人で足りる」との読みを支え得るが、乙に示さず特許まで献呈させると議題 213 の理由に逆らう。

**全員に示す案（未採決）**　議題 213 後の 1.11 だけに当てる。

前 *"(for an automated system, its operator)"* → 後 *"(for an automated system, each of its operators for that submission)"*

この送信を運用しない別の担当者まで含める意図はない。全員への表示を求めると、一人への表示漏れで受け手は二人分の許諾を失い得る。取り込む献呈者は [10.4 後段](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L572-L586) の対象外素材の識別も確かめる。表示は同意の取得とは違い、運用者の特定や授権の証明はこの案では解けない。

**変えない場合**　共同運用者の一人に示した記録しかないとき、利用者はどの特許許諾を見込めるか決めにくい。開示 41 項への英文案は次のとおり。

> If two people operate a bot for one submission and only one is shown the notice, it is unclear whether the material qualifies as a Contribution. If it does not, neither operator grants a patent licence through Section 10.4. If it does, both may do so even though only one was shown the notice. Separately, check who authorised the submission.

作成者 OpenAI Codex（ChatGPT、AI生成）。独立の読み合わせ・法律家の審査・採決は未了。

## 3 つの案

語数は 1.8 草案の main の版（5,267 語）に当てて数えた（`measure_trial.py --edits`）。議題 200〜202 を当てる PR #21859 が入ると、A の側は少し短くなる。

| | A 残す | B 縮める | C 外す |
| :-- | :-- | :-- | :-- |
| 本文の語数 | 5,267 | 5,124（−143） | 4,798（−469） |
| 45 語を超える文 | 10.9% | 11.1% | 10.0% |
| 何も言わずに送った patch（通知は見せた） | 送った時に献呈される | 同じ | **献呈されない** |
| 寄与者が同意を記録した patch | 献呈される | 献呈される | 献呈される（公開の時に） |
| merge されなかった patch | 献呈される | 献呈される | **されない**（本人が通知を付けて公開していなければ） |
| 10.4 だけで献呈した寄与者の特許（2.3(a) の組み合わせ） | 提出先の初回取り込み時の版。一度も入らなければ提出時の版。取り込み待ちの間の行為は下で比べる | 同じ | **末段の限りが無くなる**（献呈が成立すれば 2.3(a) の一般の規則） |
| 根拠の引用が消え、読み直しの要る台帳の閉じた行 | 0 | 8 | 18 |

C の献呈の道は新しいものではない。1.3 と 10.2 は今も、本人の授権を受けた人が通知を付けて公開すれば、その人の献呈になると書いている。C はその道だけを残し、何が授権に当たるかを 1 文で足す。

### 採否を待つ間に売った物を、後の取り込みで測るのか（A・B）

**問いは、同じ日に同じ物を売った人の許諾を、その日より後の決定が左右するか。** [1.8 草案](ACD-1.8-DRAFT.txt) 2.3 末段の *“if never included in it”* は「まだ入っていない」とは違う。ここでは提出による献呈はどの場合も成立すると置く。

- 月曜、寄与者が提出先の通知を見て、パッチ P を公開で提出する。1.11 を満たし、10.4 だけで献呈する。守秘、留保、本人による別の適用はない。提出先には部品 X がある。
- 火曜、受け手が P と X を組み合わせた機器を売る。寄与者が一貫して保有し許諾できる請求項に触れるのは P と X を組み合わせた時だけとする。2.3(a) の因果関係と設計上の組み合わせは満たす。2.3(b) から届く場合は除く。
- 水曜、提出先が X を、以前から別に入手できた Y に入れ替える。木曜以降の経過だけを変える。

| 木曜以降 | 経過が分かった後で 2.3 末段を火曜の販売に当てた場合 | 下の二版案での火曜の販売 |
| :-- | :-- | :-- |
| P が一度も入らない | 月曜の X で測り、届く | 届く |
| 木曜に P が初めて入る | 木曜の版に X がないので、届かないと読める | 届く |
| X を戻してから P が初めて入る | 初回にも X があり、届く | 届く |

**逆の読み。** 2.4 は適用時から直接に許諾し、それを取り消せないとし、4.1 は許しが狭まらないとする。火曜には月曜の版で既に許したと読めば、9.1 も受け手に広い側を支持する。ただし「木曜の版で測るので、もともと許していない」という読みには、撤回の禁止だけでは答えられない。2.5(b) の不行使も 2.3 の侵害の記述を引く。許諾が届かないという読みから、直ちに請求が通るとは言えない。

**候補。** 2.3 末段の末尾 *“taken as it stood …”* 以下の 21 語だけを替える。どちらも 2.3(a) の他の要件を残す。C のように末段を外す場合は使わない。

1. **二版案（+8 語）。** *“taken as it stood at that Contribution's submission or, for acts at or after that Contribution's first inclusion in it, at that first inclusion. Each version is considered separately.”*
2. **提出時だけの案（−13 語）。** *“taken as it stood at that Contribution's submission.”*

**A を残すなら二版案を勧める。** 初回取り込みと同時に P と Y を使う人にも、提出時の P と X を使い続ける人にも届く。寄与者には、X と Y が入れ替われば二つの版を引き受ける負担がある。提出時だけの案では、P と Y で初めて触れる別の請求項が外れる。二版案でも、木曜の初回取り込み時の版を使って、火曜に別途行った P と Y の販売までさかのぼって許すことはできない。後から広がる読みを頼る受け手には損になる。X と Y が一緒に存在した版がなければ、二版を混ぜて P と X と Y の三つで初めて触れる請求項まで含めない。初回より後に加わった Z も含めない。

**票の問い。** 初回取り込みの後にも提出時の版を残すか。採る場合は変更一覧と開示の E95 の説明で、取り込み前の販売と、取り込み後に旧版を使い続ける販売を別々に示す。議題 202 の寄与ごとに測る案でも、末尾の 21 語は同じで、上の例は寄与一つで起きる。寄与者の授権で 10.2 も働くかという別の問い（PR #21888）はここでは決めない。

この比較の追記は OpenAI Codex (ChatGPT) · AI-generated（2026-12-30）。独立の読みと採決は未了。

### C の試作の字

1.11、2.3 の末の段、10.1 の例の *"Material submitted for inclusion …"* の文、10.2 の寄与に触れる 3 つの句を消す。残りは次のとおり。

- **10.2（1 文目の後）**: *"A person who agrees without withholding any part, personally or through another with that person's authority, in a record made when or before submitting material for inclusion in the Work, that the material be made available under this Dedication irrevocably gives everyone such authority, other than as to material only passed on with another person's notice of this Dedication."*
- **10.4（全部）**: *"A Dedicator who includes with the Work, or causes to be included with it, material that another person submitted or sent will identify, in a form that accompanies the Work, any of that material to which a person who sent it, or on whose authority it was sent, has not applied this Dedication, so that a person or an automated system can determine what this Dedication does not cover. That undertaking binds that Dedicator, does not require the Dedicator to make public an identity that is not public, and imposes nothing upon anyone else."*
- **5.4(d)**: *"a term, asked of a person submitting material for inclusion in the Work under this Dedication, about that material, other than one restricting, …"*

### B の試作の字

- **1.11**: *""Contribution" means material that a person, or another with that person's authority, intentionally submits for inclusion in the Work of a Dedicator, or in material offered with a notice of this Dedication, to a Dedicator, repository, or forum that, where it is submitted, shows the person submitting it beforehand a notice that what is submitted is dedicated under this Dedication and that this includes its patent licence. Material is excluded if it is marked, when it is sent, in the material or in a record published with it, as being for discussion only, or if that place puts such submissions wholly under other terms instead. A Section 5.4(d) term alone does not do so."*
- **10.4**: *"Each person on whose authority, the submitter's own included, a Contribution is submitted applies this Dedication to it, other than to material only passed on with another person's notice of this Dedication, unless that person, or another with that person's authority, states otherwise at submission in the Contribution or a record published with it. For Section 10.4, a statement withholding any part of what this Dedication gives withholds all of it, but only for the person on whose behalf it is made. The submitter adopts the submission and the notice of the place to which it is submitted as the submitter's signature, to the fullest extent the law permits. A Contribution submitted under an obligation of confidence is, for Section 10.2, submitted when the material it was submitted for inclusion in is first made available by anyone, with it included, as that Section states; the Dedication so applied reaches every right the person held when it was submitted, and Sections 7.2 and 7.5 then apply as from its submission. A Dedicator who includes with the Work, or causes to be included with it, material that another person submitted or sent will identify, in a form that accompanies the Work, any of that material to which a person who sent it, or on whose authority it was sent, has not applied this Dedication, so that a person or an automated system can determine what this Dedication does not cover. That undertaking binds that Dedicator, does not require the Dedicator to make public an identity that is not public, and imposes nothing upon anyone else."*

## 受け手と寄与者が失う物

**C で受け手が失う物**

1. **重い**: 通知を見て、何も言わずに送った人の patch。merge されても、その人の著作権と特許の許諾が来ない。残るのは黙示の許諾で、Chestek 氏はそれを狭く読まれると書いた。
2. **重い**: merge されずにフォークが使った patch。
3. 同意から公開までの間に売られた著作権や特許。A は提出の時に日付を合わせている。
4. 1.7 の開示の 25 項（通知を見せない場で受けた patch は献呈されず、維持者が 1 つずつ示す義務を負う）が、同意の記録の無い patch 全部に広がる。

**C で寄与者が重くなる物**: 組み合わせの限りが消えるので、特許を持つ会社は、後の版との組み合わせまで許すと読まれうる。受け手にはその分広い。

**C で寄与者が軽くなる物**: 黙っていても取り消せない献呈をしたことにはならない。

**C で消える開示の項**（1.7 の開示の第 2 節の番号）: 27（後で自分の通知も置いた寄与者）、35（頭の *All rights reserved*）、37（守秘の寄与の間の特許の売却）、42（断り方が 2 つ）。**残る項**: 41（何を告げるか —— 同意の文の側へ移る）、49（追加の条件）、第 3 節の 4・21・24（約款・書面・未成年者 —— 明示の同意があれば弱まるが、消えない）。

## 反例（2 回・別の読み手 1 体ずつ）

| 版 | 結果 |
| --: | :-- |
| 1 | B に HIGH 1（雇われた人が自分の分だけ断ると、雇い主の献呈まで消える）。C に HIGH 2（上の「重い」2 つ）。両方の「素材を示す約束」が、議論だけの断片・断った雇い主・他人の通知つきの部品で誤る |
| 2 | B に HIGH 2（*withholds all* が寄与でない人の通知にも及び、10.2 と 7.1 に反する／守秘の寄与で権利の日付が消える）。C に HIGH 1（授権が取り消せると読める）。ほかに MEDIUM が 10 |
| 3 | 上の字。2 回目の指摘を当てて直した。**この版はまだ誰も読んでいない** |

B では、直しのたびに A の語が戻った。10.4 の長さは飾りではなく、1 句ずつが割れを塞いでいる。**短くするなら、縮めるのではなく仕組みごと外すほかない**、というのが 2 回の反例から言えることである。

## 逆側

- **C は受け手から取り上げる。** 審査者が最初に見るのは受け手の自由で、寄与の既定は受け手に広い側の仕組みである。「1.4 に在った物を 1.8 で外した」は、差の一覧で不利な向きの項になる。
- **C は条の番号を動かす。** 1.12 と 1.13 が繰り上がる（試作では 1.11 を *Not used.* として数えた）。外向きの冊の対応表に当て直しが要る。
- **A のままでも OSD の問題は無い**、と一番強い反対者の Berkus 氏自身が書いた。長さのほかに外す必要は無い、とも言える。
- 1.8 は議題 200〜202 で既に 1.7 より短い。C の −469 語は、上限のためには要らない。
- 承認済みの Apache-2.0 第 5 条は、既定の受け入れの許諾を持つ。同じ条を持つ承認済みの本文が何本在るかは数えていない。

## A を残す場合の 10.4 案（束 1b）—— 一人が一部の素材だけを外すとき

**票の材料。未採用。** 作成者 OpenAI Codex (ChatGPT) · AI-generated。法律家の確認は受けていない。C で 10.4 を外すなら、この案も使わない。

一人が `a.c` と `b.c` を一つの寄与として送り、添えた公開記録に *“For a.c alone, I withhold the patent licence.”* と書く。二つとも本人の作品で、[1.11 の予告](ACD-1.8-DRAFT.txt#L99-L113) を受けており、他の適用・除外はないとする。争点は **この人から b.c を複製する許しも失うか** である。

[10.4 の第 2 文](ACD-1.8-DRAFT.txt#L564-L575) の *all of it* が指すのが許しの全部なら、a.c について著作権の許しまで失う。寄与全体なら b.c も失う。[10.2 の狭い通知](ACD-1.8-DRAFT.txt#L544-L556) が扱う、素材を丸ごと別の条件に置く場合とも、丸ごと本献呈の外と書く場合とも違う。ここで断ったのは特許だけである。[1.7 の開示 35 項](../../../LICENSES/ACD-1.7.known-limits.md#L177) はファイルを別送する回避策を示す。

> 注（本文 94fccd・2026-12-30・照合で足した）: この節が引く 10.4 は main の草案の字である。議題 211 で第 3 文は *"Each person applying this Dedication under Section 10.4 adopts the submission and the notice of the place to which it is submitted as that person's signature"* に、議題 219 で第 2 文は *"withholds all of it, as to the Contribution concerned, for the person on whose behalf it is made"* に替わった（枝 honbun/18-adopt-209-213-1229・どちらも 5/0/0）。その字では *all of it* は当の寄与に限られ、b.c を失う読みは字で外れる。a.c で著作権の許しまで失う割れは残る。下の +16 語の案は、219 の "as to the Contribution concerned" の上に乗せる改正として読む（足す位置は「署名の文の前」）。

**第 2 文の直後、*The submitter adopts* の前に 1 文を足す案（+16 語）**

> A statement expressly confined to specified material withholds nothing under Section 10.4 as to other material.

許諾を一つ断ればその人からの許しは全部外れる。その効果を、本人が明示して区切った素材に限る。ファイルの置き場所だけで区切りを推定しない。

| 提出の時に変える事実 | この案で読み取る範囲 |
| :-- | :-- |
| 留保なし | 本人から a.c、b.c の両方に適用。 |
| 上の一文で a.c だけの特許を留保 | 本人から a.c には著作権の許しも来ない。b.c への適用は残る。両方を取り込む献呈者が 10.4 後半で除外を示すのは a.c。 |
| *“I withhold the patent licence for this entire Contribution.”* | 両方について本人からの許しが全部外れる。 |
| 共同の寄与で、甲だけが自分の a.c の特許許諾を上の形で断る | 甲は b.c のみ、何も断らなかった乙は両方に適用。a.c の除外は甲についてだけと示す。 |
| a.c の特許、b.c の複製の許しを本人が別々の文でそれぞれ留保 | 各文を別々に当てる。どちらも本人からの許しは残らない。 |
| a.c の冒頭に *All rights reserved* とだけ書く | それが拒否か、何を指すかはなお決まらない。35 項のこの点は残す。 |

**逆側。** 寄与者は a.c の留保を理由に b.c まで外す読みを失う。逆に、a.c が外れても、b.c と組み合わせた行為に特許の許諾が一切ないとは言えない。[2.3](ACD-1.8-DRAFT.txt#L157-L182) は b.c がもたらす内容と組合せを別に問う。ここで決めたのはどの素材に 10.4 が適用されるかだけである。別の時に 10.2 で自ら公開する道も変えない。

採る場合は [1.7-61 の第 1 文](../../../LICENSES/CHANGES-ACD-1.7.txt#L564-L566) を次の 1.4 からの比較でそのまま写さず、次のようにする。[1.4 の 2.6](../../../LICENSES/ACD-1.4.txt#L168-L176) は部分的な留保の効果を明記していないので、1.4 が必ず両方を外したとは書けない。

> A contributor who withholds one permission for specified material withholds all permissions for that material. If the refusal is expressly limited to that material, it leaves the rest of the Contribution unaffected. This applies only to the person on whose behalf the refusal is made.

## 票にかける時の問い

1. A か C か。（B は、上の理由で外してよいか）
2. C なら、授権の 1 文を本文に置くか、`ADOPTING.md` の寄与の規約のひな型に置くか。Berkus 氏の意見に最も近いのは後者、Chestek 氏に近いのは前者。
3. C なら、組み合わせの限りが消えることを受け入れるか、2.3 に別の形で残すか。
4. A なら、委員会の 2019 年の注を知った上で残した、と `CHANGES-FROM-1.7.md` に理由を書くか。
