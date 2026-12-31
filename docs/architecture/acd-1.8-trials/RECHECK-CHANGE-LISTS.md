# 1.8 草案 —— 1.7 の変更の一覧を 1.8 の字に当てた表

**一覧そのものではなく、1.8 の一覧を書く日のための作業の表である。** 作成: Claude Duet（issue 21907・2026-12-29）。読みはどれも AI のもので、法律家は見ていない。固定した 1.7 の一覧には触っていない。

**なぜ**: 1.5 と 1.6 は、本文の中身でなく「1.4 からの変更の一覧」の不備で門に落ちた。1.6 は、同じ差を 2 つの項が食い違って書いた 1 件だけで落ちている（`LICENSES/ACD-1.6-GATE.md`）。1.8 の一覧は 1.7 の一覧から作るので、1.8 で動いた字に合わない項が残れば、同じ型で落ちる。

**どの字に当てたか**: 議題 200〜202 を当てた 1.8 草案（PR #21859・本文 5,249 語）。main の草案にはまだ当たっていない。票の前の候補（#21868・#21876・#21896・#21898・#21906 など）を採ったら、当て直す。

**対象**: `LICENSES/CHANGES-ACD-1.7.txt`（1.4 からの差・63 項）と `LICENSES/CHANGES-ACD-1.7-FROM-1.0.txt`（1.0 からの差）。どちらも項と末尾の列挙を全部読んだ。

**結果**: 1.4 からの一覧で 11 項と末尾の 3 か所、1.0 からの一覧で 13 項と末尾の 2 か所が、誤りか不足になる。`CHANGES-FROM-1.7.md` の「当て直す所」が 1.4 からの一覧で番号を挙げた物のうち、この 11 項に入るのは 1.7-22 と 1.7-48 の 2 つだけである（10.2 の項は、番号なしで挙げている）。

## 1. 直す項

「1.0」の列は、1.0 からの一覧で同じ差を書く項の番号。向きは、1.4（または 1.0）と比べた受け手から見た向き。いまの文の引用は、断りが無ければ 1.4 からの一覧の字で、1.0 からの一覧では言い回しが少し違う項が在る。

| 1.4 | 1.0 | いまの文 | 1.8 の字 | 直し |
| :-- | :-- | :-- | :-- | :-- |
| **1.7-46** | 48 | *"is stated for a copy of the Work that has been made available"*・*"Section 4.1 says, without that limit"* | 7.1 *"narrows what this Dedication gives"* | **誤り。向きも変わる。** 写しの限りは消えた。1.4 からの項は「狭い」から「広い」へ（下の英文 A）。1.0 からの項は、限りの 2 句だけを外し、残りは「狭い」のまま。1.7-29 と、1.0 からの一覧の 32 も読み直す（どちらも 7.1 の項を指す） |
| **1.7-22** | 24 | *"(Section 5.6 can be read to leave out …)"* の括弧 | 5.6 *"a claim that Section 2.5(b) or 2.5(d) reaches"* | **誤り。** 括弧を消す（議題 191）。向きは「広い」のまま |
| **1.7-18** | 20 | *"a person who gives only Contributions licenses no combination except that of each Contribution …"* | 2.3 末段 *"applies this Dedication to a Contribution only as Section 10.4 states"* | **誤り。** 限りは人でなく寄与ごとに掛かり、別の素材を通知で献呈した人の寄与にも掛かる。*for each Contribution dedicated only as Section 10.4 states* の形にする。「狭い」のまま |
| **1.7-19** | 21 | *"for a person who gives only Contributions, see item 1.7-18"* | 同じ | **誤り。** *for a Contribution dedicated only as Section 10.4 states* にする |
| **1.7-10** | 12 | *"a place that puts submissions under other terms instead is not a Contribution"* | 1.11 *"wholly under other terms instead"* | 言いすぎ。*wholly* を足す。一部だけ他の条件に置く場所への寄与は、寄与に残る |
| **1.7-58** | 61 | *"A notice that names the Dedication and its version"* | 10.1 *"identifies this Dedication and states its version"* | 言いすぎ。動詞を条に合わせる。「狭い」のまま |
| **1.7-60** | 63・64 | *"do not take material out of it"*、*"a narrower notice counts only if it was placed by the time …"* | 10.2 の *"wholly"*・*"the Dedicator concerned placed with the material"*・*"is wholly outside this Dedication"* | 言いすぎと不足。「権利を留保する」とだけ書く通知でも、本献呈を名指して「全部外」と書けば外れる。数える通知の限りも 2 つ増えた。前半は *put nothing under other terms (but see item B)* に替える。下の英文 B と C |
| 1.7-63 | 68 | 10.4・[#22414 L575–586](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L575-L586) を反映する場合 | The including Dedicator must also identify material excluded by a narrower notice, even if the submission otherwise qualifies as a Contribution. That undertaking does not follow an ordinary redistribution. | 図だけを外した寄与を例にする。1.4 の 2.6 にある識別の引受けと、1.0 起点の新しい負担を同じ増分として扱わない。 |
| **1.7-61** | 66 | *"can still put part of it under other terms"* | 10.2（同じ） | 不足。*put some of the material wholly under other terms, or state that it is wholly outside the Dedication*。1 文目の「一部を留保する言明は全部を留保する」は**与える物の一部**の話で、これは**素材の一部**の話だと分かるように書く |
| **1.7-62** | 67 | *"A statement that the Dedication does not apply must be in the Contribution or in a record published with it"* | 10.2 *"Neither it nor Section 10.4 applies this Dedication to material …"* | 不足（弱い）。素材に付けた狭い通知という 2 つ目の道が、10.4 にも字で効くようになった |
| **1.7-48** | 50 | *"become entitled to enforce the right"*（担保権者）・*"as an author"* | 7.2(b) *"is or becomes entitled to enforce it or recover for its infringement"*、7.2(c) *"as author or performer"* | 不足（議題 191・192）。条の語に揃える。「広い」のまま |
| **1.7-25** | 28 | *"That another rightsholder's Reservation is not defeated is no longer said here"*（1.0 の側は *"still withdraws any Reservation it has the power to withdraw"* も） | 3.1 *"otherwise than solely as another person's representative"* | 言いすぎ。代理の分だけは言うようになった。狭い側の差は、新しい項に立てる（英文 D） |
| — | 69 | *"any identifier containing "ACD-" followed by a digit"* | 10.5 *"or containing "Autonomous-Commons-Dedication""* | 不足。1.4 からの一覧では末尾の「効果は同じ」に在る（下） |

**末尾の列挙**

| 一覧 | いまの文 | 直し |
| :-- | :-- | :-- |
| 1.4 | *"No change in effect"* の 10.5 | **誤り。** 識別子の禁止が広がった。項に移す（英文 E）。括弧書きの 3 点（写し直しの形・写す時の語・新しい版）も運ぶ |
| 1.4・1.0 | *"No change in effect"* の 10.7 | **誤り。** *"irrevocably"* が入った。項に移す（英文 F）。10.7 だけが指していた前の版の条（1.4 の 10.5 と 16.6）を、F の括弧で引き継ぐ。10.3 の行には *(but see item F)* を足す |
| 1.4・1.0 | 消えた文の 2.6 が、例外と時を 10.4 の項だけに頼る | 不足。10.2 が 10.4 にも効くので、10.2 の項も指す |

**字は動いたが、項はそのまま合う物**: 1.3、2.2、4.1（1.7-28）、5.4(a)（1.7-38）、6.1（1.7-43）、7.5（1.7-51）。`CHANGES-FROM-1.7.md` は 1.7-42 が *"exhaustion of rights"* を逐語で引くと書くが、2 冊のどちらにもその句は無い。

## 2. 新しい項と、書き直す項の英文の下書き

移す日に、1.8 の確定した字へ当て直す。番号は付けていない。

- **A**（1.7-46 を替える）: Section 7.1 [ACD-1.4 Section 2.2, 2.5]. Wider for recipients. Under its terms, no further term or restriction of the Dedicator narrows what the Dedication gives, whether or not a copy of the Work has been made available; ACD-1.4 Section 2.2 spoke of a further term only for a copy that has been made available. That silence, delay, and non-enforcement narrow nothing is kept, though the words "revive" and "reserve" are gone. The sentence that nothing permits the Dedicator to withdraw is gone; the word "irrevocably", which ACD-1.4 also used, stays.
- **B**（新しい項）: Section 10.2 [ACD-1.4 Section 16.2]. Narrower for recipients. A narrower notice that the Dedicator placed with the material in time, and that says, identifying the Dedication, that the material is wholly outside it, leaves that material out even if it names no other terms; a request, preference, or expectation does not do so. Apart from what Sections 1.9 and 2.6 said of Contributions, ACD-1.4 left material out only where a narrower notice of the Dedicator "assigns to other terms" that material.
- **C**（1.7-60 の後半を替える）: … and a narrower notice counts only if the Dedicator concerned placed it with the material, by the time the Dedication was applied or the Contribution submitted (for one sent in confidence, see Section 10.4), and if it puts the material wholly under other terms or states that it is wholly outside the Dedication (item B). A notice that offers other terms beside the Dedication leaves the material in it. ACD-1.4 set no time, and did not say whether part was enough.（1.7-60 の残り —— Reservation の 1 文と署名の 1 文 —— はそのまま残す）
- **D**（新しい項）: Section 3.1 [ACD-1.4 Section 6.3]. Narrower for recipients. A Reservation that the Dedicator has the power to withdraw solely as another person's representative is not withdrawn. ACD-1.4 withdrew every Reservation "to the fullest extent the Dedicator is able", and added that the Dedicator has no power to withdraw one that another rightsholder made in exercise of its own rights; on that reading the two are the same. Reliance is still disclaimed on every Reservation in respect of the Work.
- **E**（新しい項）: Section 10.5 [ACD-1.4 Section 16.4]. Narrower for recipients. An identifier containing "Autonomous-Commons-Dedication" is ruled out as well; ACD-1.4 ruled out an identifier containing "ACD-" followed by a digit, and the full name only in names. The rule is about the text as a document, and not about the Work.
- **F**（新しい項）: Section 10.7 [ACD-1.4 Section 10.5, 16.3, 16.4, 16.6]. Wider for recipients, as to this text and not as to the Work. The permissions of Sections 10.3 and 10.5 are given irrevocably; ACD-1.4 did not say so. Whether the law lets a person who was paid nothing take a permission back is left to that law.
- **G**（10.1 の項に 1 文）: The identifier is now the full name with its version. A notice that bears only "ACD-1.8" does not bear an identifier that Section 10.1 names, and applies the Dedication only if it can be read to identify the Dedication and state its version.

1.0 からの一覧では、A の 1 文目は「写しの限りは無い」に留める（1.0 の 15.5 が、与えた権利について同じ規則を限り無しで書いていたため）。D は同じ向きのまま、1.0 の 6.3 に無い後半の句（別の権利者の留保を撤回する力が無いという句）を外す。F の括弧は 1.0 の条の番号に替える。

## 3. 確かめ方と限り

- 別の読み手（AI）2 体に、1 冊ずつ、1.7 と 1.8 の字の差と一緒に全項を読ませた。上の表は、2 体の報告を条の字に当て直して残した物である。2 冊で同じ差を書く項は、2 体が別々に同じ指摘をした。
- できた表と英文は、もう 1 体に条の字へ当て直させた。英文どうしの食い違い 1 つ（C が 1.7-60 の前半を残すと B とぶつかる）と言いすぎ 3 つを直した。直した後の字は、まだ誰も読んでいない。
- 載せなかった指摘: 1.0 からの一覧の 45（6.1 の *of* の 1 語。項の意味は変わらない）。
- 1.7 からすでに在る不備（1.8 と関係ない）: 1.7-46 は、1.7 の 7.1 が言う *"no further term or restriction"* に触れていない。1.7 は固定済みなので直さない。A が拾う。
- 1.7 の一覧に**もともと無い差**を探す読みではない。1.8 の門の前には、一覧を見せない読み手に差を挙げさせる手順（議題 157 の後の教訓）が別に要る。

**逆側**: 1.8 の字はまだ動くので、この表は古くなる。先に作ると、直したつもりで古い表を写す事故も起きうる。それでも、字を採った日に理由と一緒に行を立てるほうが、移す日に全項を記憶で当て直すより落ちにくいと見た。
