---
file: LICENSES/ACD-1.5-EFFECT-DIFF.md
audience: 次のセッションの実装者 / 監査人 / 法律家 / 提出者
last-updated: 2026-11-30
canonical-ref: LICENSES/ACD-1.5-DRAFT.txt（候補の本文・権威）/ LICENSES/ACD-1.4.txt（直前の凍結版）/ LICENSES/ACD-1.5-CHANGELIST.md（意味が動く所）/ LICENSES/ACD-1.5-CHANGELIST-3.md（合議の記録 17〜20）/ LICENSES/ACD-1.5-GATE.md（門の読みの結果）
reachable-via: LICENSES/README.md
---

# 1.4 と 1.5 草案の効果の差 —— 文脈の無い読み手の読みと仕分け

**この記録には凍結の門の印が無い。** 議題 29（2026-11-25）で、1.5 は草案のまま、出す版は 1.4 と決まった（丙 + 丁）。n8 を 7 日動かさず、一覧を固定し、まだ読んでいない 2 体に 1 回だけ読ませる（門の言い換えと 3 回目の読みはしない）。印を書くのはその読みの後で、合格のときだけである。**丁の門は議題 24 の門（HIGH 0）より緩い**（一覧に在る HIGH は 5 人の全員一致なら通る）。門を緩めたのは 2 度目で、どちらも結果を見た後である（`ACD-1.5-GATE.md`・against #332）。

## 0. 方法

1.5 草案は 1.4 の構造をまとめ直すために始めたが、現在の草案には意図した効果の変更もある。たとえば寄与と提出先の組合せに関する §2.3(a)、特許侵害の特徴と Work の内容との結び付きを定める §2.3(b) は、単なる条番号の付替えではない。現在の変更一覧は `CHANGES-ACD-1.5.txt`（日本語の対応する説明は `ACD-1.5-CHANGELIST.md` の「T146 で意味が動く所」）、この記録の表は各回に読んだ候補と、その時点の判断を示す。errata と読みの台帳の回帰は「過去に問題になった語」しか見ないので、問題にならなかった許し・限定・念押しが落ちても出ない。そこで、**ドシエも会話も持たない読み手**（読み取り専用の agent・読んだ file は 1.4 の本文と候補の 2 本だけ）に、1.4 の条ごとに「誰かのできること・しなければならないこと・訴えられることが変わる差」を全部挙げさせた。1〜6 回目は読み手 1 体、7 回目から独立の 2 体（互いに見せない・同じ指示）。3 回目からは候補だけの敵対的な通し読みと相互参照の確認、重さ（HIGH / MEDIUM / LOW）を足し、4 回目から LOW の理由（どちらの読みでも同じ・場面が遠い）を書かせた。意図した変更は一覧で渡して除かせた。

**読み手の報告は判断ではない。** 仕分け —— 直す / 意図した変更として CHANGELIST に書く / 既に記録がある / 弱い —— は 6c が両方の文に当てて行い、LOW の理由は 59 が別に確かめた。差を (i) 1.4 から落ちた効果 と (ii) 前の束の直しが作ったもの に分けて数えた（その語がいつの固定で入ったかを見て決めた）。

## 1. 推移

| 回 | 固定 | 直す | (i) | (ii) | HIGH | 主なもの |
|---|---|---|---|---|---|---|
| 1 | d7 | 11 | 6 | 5 | — | 6.5（偽りの推奨の例外が許諾まで外す）、10.5（改変した本文の許しが無い）、8.2、5.4(e) |
| 2 | e4 | 13 | 9 | 4 | — | 10.2（notice を渡した人が Dedicator にされる反対解釈）、5.4 の例外が技術的手段の約束まで |
| 3 | f2 | 7 | 5 | 2 | 1 | 5.6（写しを縛る条件を戻していない） |
| 4 | f5 | 6 | 0 | 6 | 0 | 5.6（DRM）、10.4（業者の特許）、7.2(c) —— (ii) だけになったので 1.4 の語へ戻した |
| 5 | f9 | 1 | 0 | 1 | 0 | 10.4（submitter's own authority・I1） |
| 6 | h2 | 4 | 2 | 2 | 0 | 10.2 の写し（K1）、5.5(b)（K2）、2.5(d)（K3）、3.1（K4）。6c が後で (i) 1 / (ii) 3 から訂正した値 |
| 7 | l1（2 体） | 5 | 2 | 3 | 2 | 10.2 の写し（M1・HIGH）、5.1 の Result（M2・HIGH）、5.4(e)（M3）、5.2（M4）、実用新案（M8） |
| 8 | m1（6c の 2 体と 0d の 2 体） | （確定後に記入） | | | 0（4 体とも） | 7.2・5.1・10.4・8.2 |
| 9 | n5（3f の 2 体） | （仕分け前・直すは 2.5(d)・7.2） | | | 1 体ずつ 1（計 2） | 1.11（T147）／2.5(d) の privacy |
| 10 | n6（3f の 2 体） | （仕分け前・直すは 2.5(d)） | | | 2 と 1（計 3） | 2.3(b)・2.5(d)／2.5(d) |
| 11 | n8（3f の 2 体・先に重さを確定してから一覧に当てた） | — | | | 3 と 0 | 2.5(d)・2.3(b)・1.11（うち一覧に部分的に在るもの 1） |
| 12 | n8・門の読み（2026-12-04・統合の 2 体・席 A = opus / 席 B = fable・1 回だけ・`ACD-1.5-GATE.md` の GATE-RESULT） | — | | | 2 と 1 | 1.3（A）・2.3(a)（A と B）—— A は項 3・5 が場面を書いていないと言い、2 件とも無い HIGH に数えた。**門は不合格** |

A（1 回目）・D（2 回目）・G（3 回目）・H（4 回目）の一覧と直した語は §2、意図した変更は §3、弱いもの（LOW）は §4。

**訂正（読みの記録）**: 6c は 6 回目に「前の回の再報告は 0」「新しい指摘は直近に動いた条にだけ出る」と書いたが、確かめていなかった。K3・K4・M2・M4・M8 の語は最初の固定（c37）から在り、1 体の読みが何回も MEDIUM 以上で挙げなかった。6 回目の読み手は 5.1 の対比を LOW と書いていたのに、6c が記録から落とし、7 回目に M2 になった。N1 は、M2 を直した 6c の語が作った穴である。N5 の 6c の語も、既存の header つきの file を直す普通の寄与を外す穴を作りかけた（6c と df が別々に見つけ、固定の前に直した）。

**読みが確かめていないもの**: 意図した変更の一覧に入れた差（例: 8 回目の 6c の指示では、足された特徴の文が無いこと M5 と、5.6 が terms だけを挙げること）は、報告されない形にした。一覧に入れた差は、読みで確かめたことにならない。2 体の重なり（MEDIUM 以上で揃った種類 / 全種）は 7 回目 5/8、8 回目の 6c の 2 体 2/10 で、回ごとに揺れる。同じ模型・同じ指示なので独立ではなく、残りの数は推定しない。

**門の限界（2026-11-25）**: 8 回目は 4 体とも HIGH 0 だった。その後、n4 の敵対的な当てで 59 が HIGH を 1 件見つけた（7.2 の頭を 1.4 の *in respect of the Work* に戻したとき、Result が落ちた）。4 体のどれもこれを挙げていない —— その語は読み手が読んだ m1 には無く、m1 の後の直しで入ったので、読み手の見落としではなく、**読んだ後に動いた条を、読みでなく当て直しだけで通した**ことの穴である。6c は、その直し（N3）を「閉じた」と数え、n4 に賛成していた。n5 で直し、HIGH を直した固定として 2 体にもう一度読ませる。同じ型（Work と Result の対比の抜け）は K3・M2・N9・7.2 と 4 回続いたので、6c は「the Work と書いて Result と書かない条」を 20 条数えて当てた。7.2 のほかは LOW（2.6・7.1・4.3・10.7）と見たが、1 つの条の中で Result と書く文と書かない文が混ざる形は、機械では数えきれていない。59 が 20 条を別に当て直し、7.2 のほかに HIGH・MEDIUM は無く、LOW-same は 2.6 と 4.3 と判定した。

**9〜11 回目は、意図した変更の一覧を読み手に渡さずに回した**（11 回目は先に重さを確定させ、後で公開の変更の一覧に当てさせた）。6〜8 回目の指示は一覧を先に渡していたので、意図した変更の場面が報告されなかった。渡さずに読んだ 6 体は、同じ主題を次のように挙げた（H = HIGH、M = MEDIUM、L = LOW、— = 挙げていない）。

| 主題 | n5 r1 | n5 r2 | n6 r1 | n6 r2 | n8 r1 | n8 r2 |
|---|---|---|---|---|---|---|
| 2.5(d)（1.4 §5.1 より絞られた） | M | M | H | H | H | M |
| 2.5(d) の privacy・personality（1.4 §5.2(d)） | M | H | M | H（上と同じ件） | H（上と同じ件） | — |
| 2.3(b) の語 | M | M | H | M | H | M |
| 1.11 の、他の条件を定めた受け入れ先の除外（T147） | H | M | M | M | H | —（10.4 の M で別の面） |
| 1.3 末の承継人 | M | M | M | M | M | M |
| 5.5(b) の、写しを渡すサービス | M | M | M | M | M | M |
| 2.3(a) の組合せ | M | M | M | M | M | M |
| 5.2 の「出された写し」 | M | L | M | M | M | M |
| 10.2 の notice | M | — | M | M | M | M |
| 6.1 の by implication | M / L | L | L | M | M | L |

6 体は同じ模型なので独立ではないが、意図した変更を一覧に入れたときには出なかった 2.3(b)・1.3・5.5(b)・2.3(a) が、6 体とも挙がっている。**門の数え方の限界**: 意図した変更の場面は、記録に在っても HIGH と読まれうる。

**逆側**: 読み手は 1 種類の模型で、法律家ではない。HIGH が 0 の回が在ることは、穴が無いことの証拠ではない（3 回目と 7 回目に HIGH が出た）。重さは読み手の見立てで、審査者の見立てではない。この記録は B1（法的レビューが無いこと）を変えない。

## 2. 「直す」の一覧（回ごと・仕分けたときの文）

条番号は 1.5 草案のその固定のもので、「直す語」は仕分けた時の案である。語が最終の固定でどうなったかは CHANGELIST が持つ。ここで数えるのは「直す」に仕分けた件数で、欠陥の総数ではない。

### 1 回目（d7・A）

| # | d7 の条 | 1.4 の条 | 差 | 直す語 |
|---|---|---|---|---|
| A1 | 6.5 | §11.1 | 6.3 の行為（偽りの推奨）が §2〜5 の与えるもの全部からの控除になり、2.2 の許諾まで外れる（事実上の条件） | "Except that Sections 2.5(c), 2.5(d), and 2.6 do not extend to what Section 6.3 describes, it reduces nothing …" |
| A2 | 10.5・1.2・6.1 | §16.4 | 改変した本文を作る・別の名で配る許しが無い | "A modified text may be made, and may be distributed under a different name and identifier." |
| A3 | 8.2 | §14.2 | 無制限の責任が「約束違反での主張・行使」から「2.5・5.1〜5.3 の違反」全部へ | "liability for asserting a claim, or exercising a right, in breach of …" |
| A4 | 8.2 | §14.1 | 「除外を許さない」4 つの責任が、上限は許す法域で上限に服する | "to be excluded or limited" |
| A5 | 2.5 柱書 | §8.6 | 支配するだけの特許が *holds* でない | "holds or controls" |
| A6 | 5.4(e) | §5.2 末段 | *rights in* と *makes or makes available* が落ちた | "the Dedicator's rights in, or the terms or measures …" |
| A7 | 10.5(b)(c) | §16.4 | *identifier*・*identified as a re-encoding* が落ちた | "version number and identifier"・"identified as one" |
| A8 | 1.8 | §1.7 | 写しを含む重みが丸ごと Result でないと読める | "A copy of the Work contained in a Result is not itself a Result." |
| A9 | 10.2 | §16.2 | *merely mentioning* が 10.1 の名の notice と食い違いうる | "mentioning it other than as a notice for the material" |
| A10 | 6.1 | §2.7 | 承継人の別の権利まで影響すると読める | "as to what they hold from the Dedicator"（T160 と同じ束） |
| A11 | 6.2 | §11.2 | *nominative reference, including* が落ちた | 戻す |

### 2 回目（e4・D）

| # | 条 | 差 | 直す語 |
|---|---|---|---|
| D1 | 6.5 | 減らさない対象が §2〜§5 だけ。7・9・10 の与えるもの（撤回不能・広い読み）を 6.1 の「黙示では与えない」で削れる。1.4 §11.1 は "any other Section" | "it reduces nothing that any other Section expressly gives" |
| D2 | 10.2 | "Passing on … another person's notice … applies this Dedication to **nothing else**" は、渡した人がその素材には適用した、と反対解釈できる（頒布者の特許が Dedicator として入る） | "does not itself apply this Dedication to anything" |
| D3 | 1.7 | 支配の条件が "as Section 2.3 states" で、性質（perpetual・sublicensable）は 2.4 に在る | "as Sections 2.3 and 2.4 state" |
| D4 | 4.1 | "or as a person Section 7.2 names" が、ただ使うだけの相続人にも条件を課しうる | "or so far as Section 7.2 binds that person" |
| D5 | 5.4(a) | rights in a name が 2.5(d) の publicity を外す（1.4 §5.2(d) は虚偽だけ） | "…name, other than a right of privacy, publicity, or personality" |
| D6 | 5.4(b) | 残した notice を虚偽の表示として訴えられる（6.3 の安全地帯は 6.3 の表示だけ） | "which neither omitting attribution nor retaining a notice that accompanied or was contained in the Work is" |
| D7 | 5.4 | 5 つの例外が 3.1・5.2 にも掛かる。1.4 の 5.2(a) と授権に商標・支払い・虚偽の例外は無く、3.1 に例外は無い（支払いの約束があると、鍵の主張を取り戻せる） | (a)〜(d) は 2.5(d) と 5.1 だけ、(e) は 2.5(d)・5.1・5.2、3.1 を外す |
| D8 | 5.2 | 第 1 文の "against You"（1.4 (a) の前半は相手を限らない）と、第 2 文の "that the Dedicator has made available"・"at any time" の落ち | 1.4 の語へ（権利の主張は相手を限らず、法の援用だけ against You） |
| D9 | 7.1 | "a later term" は同時に出た README の条件を外す（1.4 は "any further term"） | "a further term or restriction" |
| D10 | 10.5 | 1.4 の "differences of line breaking, indentation, or markup are not modifications" が落ち、名乗らない Markdown の組み直しが改変になる | 戻す |
| D11 | 7.3 | 1.4 §2.9 の解散・役員の行為が落ちた | "insolvency, dissolution, or similar proceeding, or an act of an officer in one" |
| D12 | 4.4 | 願いが「許しの範囲」と主張される（1.4 §10.3 は "neither limits, qualifies, nor terminates"） | "…, creates no obligation, and limits no permission" |
| D13 | 10.6 | "under the name and the identifier it bears" が落ち、別の名で先に出した人が Steward を名乗れる | 戻す |

**D8 の訂正（2026-11-24）**: D8 の後半（第 2 文の *"that the Dedicator has made available"* を 1.4 の語へ）は入らなかった。「出された写しに限る」は CHANGELIST の意味が動く所 11 が意図した変更として持つ。意図していなかったのは「Dedicator が」の部分で、その語は l3 まで残り、7 回目に M4 としてまた挙がり、n4 で直った。6c は D8 を「直した」と数えていた。

### 3 回目（f2・G）

| # | 条 | 重さ | 差 | 直す語 | 分け |
|---|---|---|---|---|---|
| G1 | 5.6 | HIGH | 5.5(b) が「その素材に掛けた条件」を外し、5.6 は写しだけを戻す。1.4 §5.2 末文は「その写しで何ができるかを縛る限り、その条件に §5 が及ぶ」—— Work を同梱した製品の EULA の抽出禁止が残ると争える | 5.6 末に ", or those terms or measures so far as they restrict what may be done with that copy" | (ii)（D7 の分割） |
| G2 | 5.4(d) | MED | "a term about a Contribution" は「あなたの寄与を含む版を商用に使わない」まで外す | "a term about a Contribution, other than one restricting use of the Work, asked of the person submitting it" | (ii) |
| G3 | 2.1 | MED | 1.4 §3.2 の "compensation" が落ちた（EU の fair compensation は術語） | "any right … to compensation, remuneration, levy, or royalty" | (i) |
| G4 | 10.4 | MED | 「別の条件」を名指さず "not under ACD" とだけ言った寄与が識別の義務から落ちる | "material as to which a person stated otherwise, or that Section 1.11 excludes" | (i) |
| G5 | 1.11 | MED | "is marked" の主語が無く、後から maintainer や bot が印を付けて寄与者の献呈を外せる | "is marked, by a person submitting it, as not being a Contribution" | (i) |
| G6 | 3.1 | LOW | 1.4 §6.3 の「依拠の放棄は全部の場合」が "any other" だけに | "disclaims reliance on every Reservation" | (i) |
| G7 | 5.2 | LOW | "any power to forbid it" が、回避の法のほか不正アクセスの法や契約まで放棄させる（1.4 は "under a law concerning such circumvention"） | "any power under such a law to forbid it" | (i) |

### 4 回目（f5・H）

| # | 条 | 差 | 1.4 の形へ戻す語 | 分け |
|---|---|---|---|---|
| H1 | 10.5(b) | 行の折り返し・字下げ・markup の差が「改変でない」のが、名乗った再符号化の中だけになった（LICENSE を折り返して置くだけの host） | 1.4 の独立の文 "differences of line breaking, indentation, or markup are not modifications" | (ii)（D10） |
| H2 | 5.6 | rights と measures まで「写しに及ばず、縛らない」—— Work を組み込んだ製品の DRM を 5.2 で破れる。1.4 は terms だけ | "A copy of any part of the Work contained in that material remains the Work, and Sections 2.5(d), 5.1, and 5.2 reach those terms so far as they restrict what may be done with that copy." | (ii)（G1） |
| H3 | 7.2(c)・2.5 | (i) 適用していない共著者も「死後に人格権を行使する者」に字面で入り 6.1 の保護を失う (ii) 遺族の固有の請求は "through the Dedicator" でない | 2.5 の "that the Dedicator holds or controls, or …" を (d) だけに移す（(a)(b) は定義が、(c) は 1.4 §12.2 の "Moral Rights in the Work" が範囲を決める）。7.2(c) に "the Dedicator's" | (ii) |
| H4 | 10.4 | "each person who submits it" —— 依頼人の patch を push しただけの業者の特許も入る（1.4 は the person making it） | "the person on whose authority it is submitted or, if there is none, the person who submits it" | (ii) |
| H5 | 10.2 | "or kept" —— MIT ヘッダを残して自分の行を足した Dedicator の行と特許が外れる（1.4 は placed だけ） | "or kept" を外すか ", the latter only as to rights of others" | (ii) |
| H6 | 2.5(d) | privacy・publicity・personality だけを名指し、data protection の請求が残る（1.6・6.4 は data protection を別に挙げる） | "under the law of data protection or a right of privacy, …" | (ii)（T159） |

### 5 回目（f9・I）

| # | 条 | 差 | 直す語 | 分け |
|---|---|---|---|---|
| I1 | 10.4 | "who made it and submits it" —— 全部を模型に書かせた patch や買った code を自分の名で出し、特許を持つ人が「自分は作っていない」と言える（機械の著作を主題にする本文で繰り返し起きる場面） | "…, or on whose authority, the submitter's own included, it is submitted"（自分の名で出す人は自分の権限で出す。依頼人の指図で push しただけの業者は外れたまま・社員は made の側） | (ii)（H4） |

### 6 回目（h2・K）

| # | 条 | 差 | 直す語（1.4 の語を優先） | 分け |
|---|---|---|---|---|
| K1 | 10.2 | 裸の LICENSE の写しは何も identify しないので、"with the material it identifies" の安全地帯に入らない。続く文は「誰が置いたか」を言わないので、上流の LICENSE を同梱した製品の会社が、製品全体に適用した（特許ごと）と言われる | 第 2 文 "with the material it applies to"、第 3 文 "A copy or notice a Dedicator places applies this Dedication to …"（1.4 §16.2 "A notice a Dedicator places"） | (ii)（J1） |
| K2 | 5.5(b)・5.6 | 1.4 の "without providing a copy of the Work" が落ち、5.6 は「写しの使用」を縛る条件だけを止める → 登録と引用の誓約の後だけ download を出す hosted service が 5.5(b) で 5.4(e) の登録の壁の禁止を潜る | 5.5(b) に "without providing a copy of the Work" を戻し、5.6 の "or provided through that service" を外す | (ii)（g1） |
| K3 | 2.5(d) | 2.5(a) と 4.1 が "or of any Result" と言うので、(d) の "a use of the Work" が Result の使用を落としたと読める | "a use of the Work or of any Result …, whether by reason of its being such a use" | (i)（語は c37 から在る） |
| K4 | 3.1 | "a Reservation of the Dedicator's rights" が Work の外の権利・データ保護まで（1.4 §6.2 は "Covered Rights and patent claims"） | "as a Reservation of the Covered Rights or Patent Claims" | (i)（語は c37 から在る） |

### 7 回目（l1・2 体・M）

| # | 条 | 差 | 読み手 1 / 2 | 語はいつから | 分け |
|---|---|---|---|---|---|
| M1 | 10.1・10.2 | 1 ファイルだけ ACD の repo が LICENSES/ に本文の写しを置くと、写しは何も identify せず repo 全体（特許ごと）と読める | LOW-remote / HIGH | g2・h2 | 直す (ii) |
| M2 | 5.1・4.4・9.1 | 4.1・2.5 は "or of any Result"、この 3 条は the Work だけ → 「学習したモデルは収入の 1%」の条件が 5.1 を潜る | HIGH + MEDIUM / MEDIUM | c37 | 直す (i) |
| M3 | 5.4(e) | 「AI 訓練の自動取得を禁じる」規約が例外に入る（3.1・1.10 と食い違う） | MEDIUM / MEDIUM | h2（1.4 に無い例外） | 直す (ii) |
| M4 | 5.2 | 授権だけ "that the Dedicator has made available"（1.4 の語に無い）→ 代わりに出した人の DRM | MEDIUM / MEDIUM | c37 | 直す (i) |
| M5 | 2.3(b) | 1.4「足された特徴は 8.1 だけ」が無い（l1 で h3 の末文を外した） | MEDIUM / MEDIUM | l1 | 判断 |
| M6 | 5.6 | terms だけで measures が無い | MEDIUM / MEDIUM | h3 の語 | 記録済み（G1 → H2・1.4 も those terms） |
| M7 | 2.5(d) | 第 1 の肢に data protection の除外が無い | - / MEDIUM | c37 | 判断（1.4 §5.1 にも除外は無いので差ではない。プロンプトの「データ保護の請求は入らない」が言い過ぎ） |
| M8 | 1.6・5.4(a) | 実用新案を 1.7 に足したのに、除外は "patent" だけ | MEDIUM / - | c37 | 直す (ii) |

### 8 回目（m1・6c の 2 体・N）

| # | 条 | 差 | 読み手 1 / 2 | 語はいつから | n1 で | 6c の仕分け案 |
|---|---|---|---|---|---|---|
| N1 | 5.1 | Result を足した（M2 の直し・6c の案）ので、委託先の秘密保持や hosting の規約まで当たる | M / M（HIGH に近い） | m1 | 閉（by reason of its being a Result） | 直した |
| N2 | 10.4 | 社員が「ACD でない」と言って出しても、権限を与えた会社は自分で言っていない → 会社が Dedicator | M / M | e4・f9 | 残る | 直す: "unless that person, or the person submitting it, states otherwise" |
| N3 | 7.2 | 1.4 §2.8 の in respect of the Work が無い | LOW（4.1 と読むと M）/ M | c37 | 閉 | 直した |
| N4 | 7.2(c)・1.3 | 遺族が法で得た人格権を持つ場面で、1.3 の末文が 7.2(c) の拘束を外すと読める（1.4 §12.4 は拘束する） | M / - | e4 | 残る | 直す: 7.2(c) の末に ", however that entitlement arose" |
| N5 | 10.2・10.4 | 他人の ACD の library を pull request で入れた人: 10.2 は適用しない、10.4（submitter's own authority）は適用する | M / -（0d の R2-8 が LOW で同族） | h2 | 残る | 直す: 10.4 に ", other than material passed on with another person's notice," |
| N6 | 10.4・1.11 | 譲渡を受けて自分で ACD を適用した財団が、適用済みの素材に「覆われない」と印を付ける義務に読める | M / - | d7 | 残る | 受け入れ案: 識別の目的の句（what this Dedication does not cover）が、適用済みの素材を含まない |
| N7 | 7.2(d) | 倒産の手続きに限られない trustee | M / - | c37 | 閉 | 直した |
| N8 | 6.1 | by implication と 9.1 の引き合い | 中立と判断 / M | c37 | 残る | 受け入れ案: これまで LOW-same が多く、1.4 §11.4 の reaches nothing else と同じ働き。ただし割れたら重い方で数えた上での受け入れ |
| N9 | 8.2 | THE USE OF THE WORK に Result の対比（M2 の同族） | - / M | c37 | 残る | 直す: "OR THE USE OF THE WORK OR OF ANY RESULT" |
| N10 | 2.5(d) | whether … or が例示に読め、own likeness の限定が空になる（M7 の続き） | - / M | d7 | 残る | 判断: 1.4 §5.1 にも除外は無い。whether を either に替える 1 語は置ける |

### 8 回目（m1・0d が別に回した 2 体・R1 / R2）

| # | 重さ | m1 の条 | 1.4 の条 | 場面 | 読み手の直し |
| --: | :-- | :-- | :-- | :-- | :-- |
| R1-1 | MEDIUM | 4.3 末・4.1・7.2・5.1 | §4.5 末・§10.1・§2.8 | 届く特許 1 件を買った会社 X が、Work を含む製品を自分の EULA で出す。7.2 が 1.4 §2.8 の *in respect of the Work* を落とし、拘束がその特許に限られない | 7.2(b) の末に "as to that right or claim" |
| R1-2 | MEDIUM | 7.2(d) | §2.9 末 | 大学や財団が Dedicator のとき、理事（trustee）個人が縛られると読める。1.4 は倒産の手続きの officer だけ | "in a proceeding Section 7.3 names" |
| R1-3 | MEDIUM | 1.11・10.2 | §1.9・§16.2 | 著者の印・狭い通知に時点が無い（後から付けて外せる） | "no later than its submission" / "has placed" |
| R1-4 | MEDIUM（1.4 から） | 5.6・5.5(b)・5.2 | §5.2 末 | DRM を掛けた製品が Work の写しを含む。5.6 は terms だけで measures を言わない | "terms or measures"（6c の DRM の判断で退けた語） |
| R1-5 | MEDIUM | 10.2 第 2 文・9.1 | §16.2 | fork に自分の file を足し、元の LICENSE のまま出した人が、足した分の Dedicator か | どちらかを明示 |
| R1-6 | LOW | 1.3 末 | §2.8 | 承継人が後で得た特許が外れる（意図の一覧に無い） | 一覧に足す |
| R1-7 | LOW | 2.1 末 | §3.2 | 法が作る学習の報酬請求権が *under the Covered Rights* でないとき | 1.4 の語 |
| R1-8 | LOW | 6.1 第 1 文・9.1 | §11.4・§2.7 | *gives nothing by implication* が 9.1 と引き合う | §2.7 の語 |
| R1-9 | LOW | 4.1 *or narrows*・1.7 | §10.4・§8.5 | control を失った請求項が 1.7 から落ちることと *narrows* | *or narrows* を落とす |
| R1-10 | LOW（1.4 から・少し広い） | 10.4 の約束 | §2.6 | 過去に 1 度寄与した packager が、識別の約束に当たる | "accepts for inclusion in" |

| # | 重さ | m1 の条 | 1.4 の条 | 場面 | 読み手の直し |
| --: | :-- | :-- | :-- | :-- | :-- |
| R2-1 | MEDIUM | 5.1・1.8・5.4(a)・5.5(b) | §5.2(b)（Work だけ） | M2 で 5.1 に Result を足したので、Work の出力すべてに及ぶ: hosting の規約（5.5(b) は Work を動かす service だけ）、委託先の出力への秘密保持・納品の条項、Result への別の特許の有償許諾（5.4(a) は請求だけ）が 5.1 に当たる | "in respect of the Work, or of any Result by reason of its being a Result," |
| R2-2 | MEDIUM | 7.2(b)・5.1・1.3 | §2.8・§5.3 | 特許 1 件の分野限りの独占的許諾を受けた第三者が、Dedication 全体（5.1 を含む）に縛られる | "as to that right or claim," |
| R2-3 | MEDIUM | 5.4(d) | §5.2(b)・§2.6 | CLA の「配るたびに表示せよ」「学習したモデルを配るな」が、使用を *restrict* しない / Result なので例外に入る | "other than one restricting, or imposing an obligation in respect of, use of the Work or of any Result" |
| R2-4 | LOW | 6.3・2.5(c)・2.6 | §9.4・§11.3・§12.5 | 受け手が「自分が書いた」と言うことが 2.6 の同意の内に入る | "a false claim of authorship of the Work, or" |
| R2-5 | LOW | 10.5・1.2・6.1 | §16.4 | 本文の写しの許しから「どの媒体・目的でも・無償で・許可なく」が落ちた | 1.4 の語 |
| R2-6 | LOW | 10.2 | §16.2 | fork の人が元の LICENSE を自分の分にも効かせるつもりで残す | "unless done to apply it" を両方の枝に |
| R2-7 | LOW | 5.6 | §5.2 末 | measures が無い・肯定の語が落ちた（1.4 も measures は無い） | "Section 5 reaches those terms and measures …" |
| R2-8 | LOW | 10.4 | §2.6 | 他人の patch を自分の判断で上流へ出した maintainer | "Identifying material as another's … is stating otherwise" |

## 3. 意図した変更として読み手に渡した差と、それを確かめた指示

一覧に入れた差は、読み手が報告しない形になる。下は 6〜8 回目の 6c の指示に入れた差で、1〜5 回目の一覧の全文は残っていない（2 回目は 11 件、3 回目は 16 件と記録に在る）。「別の指示で挙がったか」は、同じ差を一覧に入れていない読み手（0d の 2 体など）が挙げたかを書く。空欄は確かめていない。

| 差 | 6c の指示に入れた回 | 別の指示で挙がったか |
|---|---|---|
| 2.3(a) の組合せ・*on any theory*・時点 | 6・7・8 | |
| 2.3(b) の語（教える / 具える / 抜き出す / 学ぶ）と、足された特徴の文が無いこと（M5） | 7（語だけ）・8 | 7 回目の 2 体が M5 を挙げた（一覧に入れる前） |
| 5.6 が terms だけを挙げること | 8 | 0d の読み手 1 が MEDIUM、読み手 2 が LOW（R1-4・R2-7） |
| 5.2 の「出された写しに限る」 | 6・7・8 | 7 回目の 2 体が「Dedicator が」の部分を挙げた（M4） |
| 2.5(d) の *by reason of*・data protection・肖像の枝 | 6・7（data protection を含む）・8 | 7 回目の読み手 2（M7）と 8 回目の読み手 2（N10）が、8 回目は data protection を一覧から外した後に挙げた |
| 10.2 の、notice を渡すことは適用でないという規則 | 6・7・8 | 0d の R1-5・R2-6（fork の場面） |
| 10.1 の本文の写し | 6・7 | 7 回目の読み手 2 が HIGH（M1） |
| 5.4(d)・5.4(e) | 6・7（(e) は 8 で削除） | 0d の R2-3（5.4(d)） |
| その他（前文・A の 8.3・9.4・6.5 の文、3.2、7.1、7.2(b)、1.3、1.5、1.11、2.1、2.5(c)、8.2 の文の不在ほか） | 6・7・8 | 個別には確かめていない |

## 4. LOW と受け入れた差

LOW は読み手の重さで、理由（どちらの読みでも同じ / 場面が遠い）は読み手の報告に依る。6 回目の LOW は 59 が 1 件ずつ本文と 1.4 に当て、8 件は LOW のまま、1 件（著者の印）は 1.11 の直しになった。6 回目の読み手が 5.1 の対比を LOW と書いた 1 件は 6c が記録から落とし、7 回目の M2 になった。8 回目の LOW 15 件は 59 が n4 と 1.4 に 1 件ずつ当て、同意した（下げ直しは無い）。r1-1b は「広げた」差として意味が動く所の表に書く。r1-2b は 7.2(c) の組の語で閉じた。

### 4 回目・5 回目

4 回目: 1d loss of permission（remote）・1e 他人の請求の代理（remote）・1f 学習の許しの独立（same）・1g 沈黙（same）・1h 複数の Dedicator（same）・2c 偽りの著作者（same）・3a CLA の報告義務（remote）・4a punitive（remote）・4b takes subject to（same）・4c §14 への服従（same）・4d 目的の句（same）・4e takes nothing away（same）・4f "include" が 1.12 に無い（same）・5b 黙示（same）・5c Rust への変換（same）・5d former Steward（remote）・6b 7.2 binds You（same）・6c 4.3 の that person（same）。

5 回目: 1-b 沈黙の射程（**3-b・4-b・4-f とともに 1.4 の語に戻すなら数語**）・1-c・1-d naming the Dedicator・2-a 6.3 の射程（B の方が条件に安全）・2-b 5.4(a) の name と 5.1・2-c material（意図）・2-d assist（意図）・2-e・2-f・3-a 5.4(b) が 5.1 にも・3-b "binds only that Dedicator"（承継人が外れると読む・1.4 は "binds that Dedicator, … and imposes nothing upon You"）・4-a takes subject to・4-b 2.7 の列に permission / withdrawal / disclaimer が無い・4-c effort and expense・4-d 識別の形・4-e 一括・4-f 10.5(c) "a Steward"（1.4 は the Steward or a former Steward）・5-a 1.8 の「写し」（変換した物）・5-b 黙示・6-a 1.11 の印を付ける人。

### 6 回目

LOW（理由は読み手の報告から。1 つずつの確かめは 59）:
- 1.2 2.5(d) の末文が、他人の請求を代表して主張する Dedicator（業界団体）を外す —— remote: 代表訴訟の場面に限る。
- 1.3 1.4 §9.2 の「既存の自由を奪わない」が無い —— same: 4.1 と定義で同じ立場。
- 2.1 6.3 が偽りの表示について 2.2 と 2.5(a) を残す —— same: 1.4 も、外れるのは表示で写すことではない。
- 4.2 1.11 の marked が submitting person に限られる —— remote: 著者が印を付け別人が提出した時、10.4 の識別の約束だけが落ちる。
- 4.3 10.4 に 1.4 §2.6 の「notice の識別の形」が無い —— same: 10.4 の基準が同じ結果（h3 で 8.2 は入った）。
- 4.4 10.5(c) に「新しい版にも同じ条」が無い —— remote: 新しい版は自分の条を持つ。
- 5.2 6.1 と 9.1 —— same: 6.5 が受ける。
- 5.3 object code は Result でない —— same: 2.3(a) が同じ請求に届く。
- 6.2 4.1 の 7.2 —— same: 1.4 §2.8 が同じ人を拘束。

### 8 回目

8 回目の LOW（6c の 2 体・m1。理由は読み手の報告から。本文への当ては 59）。r1 = 読み手 1、r2 = 読み手 2。
- r1-1b 5.2 授権の "for the purpose of any use" —— remote: 1.4 は "effected in a use"。錠を試すためだけの回避で目的を争う場面。直すなら 1.4 の語。
- r1-2b 7.2(c) が 1.4 §12.4 の「§12.2 の約束と同意」でなく全部を拘束 —— remote: 相続人でない人格権の管理者が EULA を付けて配る場面。**N4 と同じ条で、N4 の語を足すとこの幅が広がる** —— 直すなら "(c) as to Sections 2.5(c) and 2.6, any person …" と組で。
- r1-2c 2.5(d) の authorise or assist —— remote: 保険会社の代位の協力。請求は Dedicator が持つか支配するものに限られる。
- r1-2d 9.1 が Result にも働き 5.5 の曖昧さが自分のモデルに不利 —— remote。
- r1-3a 5.4(a)(b) が 5.1 にも掛かる —— remote: 「偽りの表示をしない」契約の条を false statement の請求と呼ぶ場面。1.4 §5.2(b) の除外は商標・名前と支払いだけ（議題 19 の決定の帰結）。
- r1-4b 10.5 に「新しい版にも」が無い —— remote。r2 は same。
- r1-4c 10.4 に 1.4 の notice の識別の形が無い —— same。
- r1-6c README の言及を「単なる mention」と言う Dedicator —— remote: 客観の試し。
- r2-1b 1.4 §6.4 の "no enforceable claim arises" が無い —— same: 2.1・2.2・2.5(a)・4.1 が同じ所へ。
- r2-2b 6.3 と偽りの表示 —— remote: 1.4 も 11.1 で減らさない。
- r2-3a 10.2 "a narrower notice placed"（1.4 は has placed）—— remote: 7.1 が受ける。
- r2-5b 5.4(c) の "permission to use the Work" —— remote: 5.1 が Result を守る所では、他人の Result を使う許しの料金が字面で入る。n1 の by reason of its being a Result が狭めた。
- r2-5c 2.4 の "holds them" —— same。
- r2-6b 1.11 の印を付ける人 —— remote: 雇用主が印を付け社員が黙って出す場面。N2 と同族。
- r2-6c 1.11 の「他の条件の提出先」に Dedicator 個人が無い —— remote。

## 5. 9〜12 回目の読み（9〜11 回目の原文は共有の作業場に在り、12 回目の原文は `GATE-REPORTS-1.5.txt`。ここには要点だけを置く）

- 9 回目（n5・2 体）: HIGH は 1 体ずつ 1 件。1 体は 1.11（T147）、もう 1 体は 2.5(d) の privacy・personality の列（日記・健康データが落ちる）。議題 27 で 2.5(d) に 1 句を足し、7.2 の頭の句を外した。
- 10 回目（n6・2 体）: HIGH は 2 件と 1 件。2.3(b) と 2.5(d)（データ保護・割り当て・不正競争の請求が約束から外れる）、2.5(d)。議題 28 で 2.5(d) を「使用であること、または中身」に書き直した。
- 11 回目（n8・2 体）: HIGH は 3 件と 0 件。2.5(d)、2.3(b)、1.11。公開の変更の一覧に対し、2 件は在る・1 件は部分的に在る（2.5(d)）。
- 12 回目（n8・門の読み・2 体・2026-12-04）: HIGH は 2 件（席 A・opus）と 1 件（席 B・fable）。席 A は 1.3（承継人の自分の特許が外れる）と 2.3(a)・10.4（寄与者と雇用主の特許許諾が組み合わせへ）を HIGH とし、一覧の項 3・5 は場面（何が変わるか）を書いていないと言った —— 門の 4 項で 2 件とも一覧に無い HIGH に数え、門は不合格。席 B は 2.3(a) だけを HIGH とし、項 5 は正確と言った。この記録には凍結の門の印を書かない（印は合格のときだけ）。席ごと・模型ごとの数と MEDIUM / LOW の全部は `ACD-1.5-GATE.md` の結果の節、生の報告は `GATE-REPORTS-1.5.txt`。

**仕分け（議題 29・2026-11-25）**: 1.11 は記録済みの変更（T147）で、事前の約束（HIGH が残れば直すか 1.4 のまま）を結果の後に緩めることになるので、3f が「全員賛成のときだけ緩める」と示し、59 と 0d が反対して丙となった（59 が 1 人で反対した時点で丙になる、と 3f が先に書いていた）。**門を 1 度言い換えた**（議題 24）事実は、against #332 に在る。PARTLY LISTED の HIGH は「一覧に無い」に数える。丁の門も n8 の結果を見た後に選んだ門である。**議題 32**（2026-11-25・7 日を数える前の採決）で、HIGH の 3 件（2.5(d)・2.3(b)・1.11）は 1 件ずつ 5 / 0 / 0 で残した。6c は 2.5(d) について 1 巡目に「1.4 の語へ戻す」、2 巡目に条件つきで「残す」とした —— 1 巡目の理由（書き直しても HIGH が残った）は狭める変更なら当然に出る結果で、語の良し悪しの理由にならないと見直した。3 件とも 1.4 で守られた受け手から見れば後退で、失う場面は `CHANGES-ACD-1.5.txt` の 6・9・20 に在る。

**6c の誤り**: 8 回目のあと、7.2 の頭を 1.4 の語へ戻す直しを「閉じた」と数え、n4 に賛成した。59 が HIGH を見つけて取り下げた。7.2 の句を巡って、59（Result）、3f の読み手（派生物）、N3（1 件の権利の譲受人）の 3 つの対比が順に立ち、最後に 1.4 §2.8 と同じ範囲で縛る n8 の形に決まった（N3 の広がりは exclusively licensed だけで、CHANGES 23 に在る）。6c は「1.4 では縛られず n8 で縛られる場面」を探して見つけられなかった —— 無いことの証明ではない。
