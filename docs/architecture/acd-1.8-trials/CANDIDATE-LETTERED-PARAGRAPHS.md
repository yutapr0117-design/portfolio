# 1.8 草案 10.2・10.4・2.3・8.2 —— 語を足さず、段落に番号を付ける候補

**候補であって、採った字ではない。** 草案の字は本文の役だけが変え、採否は 5 人が票で決める。作成: Claude Duet（issue 21905・2026-12-29）。読みと反例はどれも AI のもので、法律家は見ていない。

土台は、議題 200〜202 を当てた版（PR #21859・本文 5,249 語）。main の版でも 10.2 と 10.4 の文の並びは同じで、10.2 の一部の字だけが違う。

## 何が問題か

どの素材が献呈に入り、何が外に出るかを決める 2 つの条が、切れ目の無い 1 段落になっている。審査者は「10.2 の 7 つ目の文」と数えて指すしかない。

| 版 | いちばん長い段落 | 2 番目 | 番号の無い段落（10.1 の例の通知を除く） |
| :-- | :-- | :-- | :-- |
| 1.4（出す版） | 245 語（16.4） | 185 語（8.4） | 2（どちらも 5.2） |
| 1.5 | 158 語（10.2） | 128 語（10.4） | 0 |
| 1.6（適用中） | 365 語（10.2） | 344 語（10.4） | 2（2.3 の末・8.2 の末） |
| 1.7（固定） | 356 語（10.2） | 339 語（10.4） | 2（同じ） |
| 1.8 の土台 | **384 語**（10.2） | **339 語**（10.4） | 2（同じ） |
| **この候補** | 174 語（1.11） | 149 語（5.2） | **0** |

数え方: 区切り線より下、第 1 条から *END OF TERMS* の前まで。空行で区切った塊を 1 段落とし、空白で語に割る。

**決める側の文**（どれも別の提出への、Pamela Chestek 氏の本人の文）:

- 2026-01-24・Project Tick: *"If they are needed, they should be numbered so they can be easily referenced, either elsewhere in the document or when talking about the document, as we are doing here."*（`LICENSES/rounds/2004-to-2026-license-lists-rule-census-cited-observed-5of6.txt`）
- 2026-06-08・Mutualist: *"Not numbering paragraphs is a nightmare. It makes it very difficult to refer to provisions of the agreement."*（`LICENSES/rounds/2026-06-license-review-mutual-drafting-and-canons-observed.txt`）
- 2026-06-21・Linkumori: *"(P.S., don't have unnumbered paragraphs)"*（`LICENSES/rounds/2026-06-license-discuss-linkumori-chestek-holder-or-owner-observed.txt`）

1.5 はこの指摘を受けて番号の無い段落を無くした（`LICENSES/ACD-1.0.review-readings-7.md` §1.481）。1.6 で 2 つ戻った。

## 候補

2 つに分けて選べる。**甲**は文の字も順も変えない。**乙**は段落を 1 つ動かし、2 語を替える。

### 甲 —— 10.2・10.4 に記号を付け、8.2 の末の文を 8.3 にする

```
  10.2 (a)  A person applies this Dedication to material only when that person,
            or another with that person's authority, makes the material
            available, with such a notice, to the public or to someone who
            receives it neither on that person's behalf nor under an obligation
            of confidence, or when it is submitted as a Contribution under
            Section 10.4.

       (b)  Such a notice, placed by a Dedicator, is sufficient notice of this
            Dedication, whose terms apply in full even without an accompanying
            copy of this text. The Dedicator adopts such a notice as the
            Dedicator's signature, to the fullest extent the law permits.

       (c)  Neither passing on or recording another person's notice with the
            material it applies to, nor mentioning this Dedication, applies it
            to anything unless done in a way that a reasonable recipient would
            understand as applying it. Leaving in place a notice received with
            material, even when adding material of one's own beside it, is not
            by itself making anything available with such a notice.

       (d)  At the time Section 10.2 states, a notice that a Dedicator places
            applies this Dedication to the material it identifies, whether by
            its words, by its place in a comment within a file, by a filename
            referring to other material, or by markers delimiting part of a
            file, and, if it identifies none, to the material it accompanies.
            Neither it nor Section 10.4 applies this Dedication to material a
            narrower notice puts wholly under other terms instead of this
            Dedication or, other than by a request, preference or expectation,
            states, identifying this Dedication, is wholly outside this
            Dedication. This holds only for a narrower notice that the Dedicator
            concerned placed with the material no later than the time Section
            10.2 states, or, for a Contribution, the time it is submitted.

       (e)  Except as to a statement that Section 10.4 describes, a notice that
            adds terms to this Dedication, or expresses anything Section 4.4
            describes, puts nothing under other terms. A notice that is only a
            Reservation puts nothing under other terms, and a copyright notice,
            or a statement that rights are reserved, that the Dedicator placed
            and that names no other licence or terms puts nothing under other
            terms.

       (f)  In Section 10.2, a notice placed with a Dedicator's authority is
            placed by that Dedicator. Section 10.1 identifiers match regardless
            of case.

  10.4 (a)  Each person on whose authority, the submitter's own included, a
            Contribution is submitted applies this Dedication to it, other than
            to material that the person only passed on with another person's
            notice of this Dedication, and becomes a Dedicator as to it, unless
            that person, or another with that person's authority, states at
            submission, in the Contribution or a record published with it, that
            that person does not apply this Dedication to it. For Section 10.4,
            a statement withholding any part of what this Dedication gives
            withholds all of it for the person on whose behalf it is made, and
            does not affect another person's application of this Dedication.

       (b)  The submitter adopts the submission and the notice of the place to
            which it is submitted as the submitter's signature, to the fullest
            extent the law permits.

       (c)  A Contribution submitted under an obligation of confidence is, for
            Section 10.2, submitted when the material it was submitted for
            inclusion in is first made available by anyone, with it included, as
            that Section states; the Dedication so applied reaches every right
            the person held when it was submitted, and Sections 7.2 and 7.5 then
            apply as from its submission.

       (d)  A Dedicator who includes with the Work, or causes to be included
            with it, material as to which a person stated otherwise, or that
            Section 1.11 excludes, or that was submitted for inclusion but is
            not a Contribution will identify that material and, where it is
            excluded only as to some persons, those persons, and whether any of
            them is not identified, in a form that accompanies the Work, so that
            a person or an automated system can determine what this Dedication
            does not cover. That undertaking binds that Dedicator, does not
            require the Dedicator to make public an identity that those persons
            have not made public, and imposes nothing upon anyone else. The
            Dedicator may identify those persons by the name, pseudonym, or
            other identifier under which they submitted the material.

       (e)  Section 10.4 obliges no one to submit or accept anything.
```

```
  8.3  Section 8.2 does not limit an order to perform a covenant or undertaking
       in this Dedication.
```

### 乙 —— 2.3 の番号の無い末段を、(a) の 2 文目へ入れる

```
       (a)  as to the Work or anything derived from it, where the infringement
            is caused by subject matter in the Work, alone or combined with
            material with which it is designed, documented, or reasonably
            expected to be used. Where the Dedicator applies this Dedication to
            a Contribution only as Section 10.4 states, the only material in
            Section 2.3(a) with which subject matter in that Contribution is
            combined is the material that Contribution was submitted for
            inclusion in, taken as it stood at that Contribution's first
            inclusion in it or, if never included in it, at that Contribution's
            submission; or
```

*paragraph (a)* を *Section 2.3(a)* に替えたのは、甲で 10.4 にも (a) ができるから。乙を採らずに甲だけを採る時も、この 2 語は替える。

**OSD 8 で寄与を単体に切り出すと特許の比較対象も入れ替わるか**　[OSD 8](https://opensource.org/osd) ／ 1.8 試作 [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の [L154–165](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154-L165) · [L174–179](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L174-L179) · [L181–188](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L181-L188) · [L208–214](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L208-L214) を使った追加検討（未採用）。

寄与 P は製品 A に初めて入った。P だけの配布を経て、丙は同じ版の A を自分でそろえて同じ組合せを再現する。比較相手は、丙が P と別系統の B を組み合わせ、B によって初めて別の請求項が問題になる場合とする。献呈は 10.4 の経路だけとする。\n\n前者では同梱を解いた事実だけで 2.4 の直接許諾や 2.3(a) の基準時は変わらない。後者では B が元の組合せに含まれないことが効く。

乙案は 2.5(b) が参照する段落の範囲でも試す。組合せの違いから、取り出した P 自体の再配布を禁じる結論を出さない。

## 測り

- 本文は 5,249 語から 5,261 語。増えた 12 は、記号 11（10.2 に 6、10.4 に 5）と番号 *8.3* だけで、文の語は増えない。上限は 5,644 語。
- 記号を外すと、10.2 と 10.4 は土台と 1 字も違わない（空白を均して比べた）。
- `measure_clause_overlap.py --guard`: 欠ける目印は 2.3 の 1 件だけで、土台でも同じ 1 件が欠ける（議題 202 の字による）。参照先の無い番号 0、80 桁を越える行 0。

## 反例（3 回・別の読み手 3 体）

| 形 | 結果 |
| :-- | :-- |
| 甲を 10.4 の 1・2 文目も分ける形にした版 | HIGH・MEDIUM は 0。LOW が 4 つ。(1) 2.3 の *paragraph (a)* が、新しくできた 10.4(a) を指すと論じられる → *Section 2.3(a)* に替えた。(2) 「一部を留保する言明は全部を留保する」の文が、提出の時という限りから離れ、後から書いたブログでも足りると論じられる → 1・2 文目を (a) に戻した。残り 2 つは土台にもほぼ同じ強さで在る |
| 2.3 の末段を新しい 2.8 へ移す版 | **退けた。** 2.5(b) と 5.4(a) は 2.3 だけを名指すので、寄与者の限りがそこに届かないと論じられる（MEDIUM・寄与者が失う） |
| 上の表の候補（甲と乙を合わせた形） | HIGH は 0。乙に MEDIUM が 1 つ（下の「受け手が失う物」）。甲は LOW だけ |

## 受け手が失う物（乙だけ）

2.5(b) の約束は *"as paragraph (a) or (b) of Section 2.3 states"* と段落を名指す。いまは限りが段落 (a) の外に在るので、「寄与だけの人の約束は、許諾と違って、後から加わった別の部品との組み合わせにも届く」と論じる余地が受け手に在る。乙では限りが (a) の中に入り、この余地が消える。

- 議題 119 で決めた限りの向きには合う。ただし「効果は同じ」とは書けない。採るなら、変更の一覧に「受け手に狭い」と書く。
- 得る物も 1 つ在る。いまの末段は (b) の後に在るので、「Result の側の *with other material* も狭める」と寄与者が論じうる。乙ではその読みが消える。

甲では、受け手が失う読みは見つかっていない。

## 逆側

- **記号の付いた段落が、条件の列に見える。** 2.5 や 7.2 の (a)(b) は *or*・*and* で結んだ列で、10.2 と 10.4 のものは独立した文である。読み手は、導入の句も結びの語も無いので独立の規則と読めると答えた。それでも、書き方は 2 通りになる。
- **条が 1 つ増える。** 8.3 は第 8 条の最後なので、ほかの条の番号は動かない。ただし、前の版の「8.2 の末」を引く文書は当て直しが要る。
- **票の途中の候補とぶつかる。** #21868 は 10.2(d) の中を (a)(b) に割る候補なので、両方を採るなら、あちらを (i)(ii) にする。
- **番号の指摘は、承認を止めた理由ではない。** Chestek 氏の 3 通は、ほかの重い指摘の中の 1 つである。番号を付けても、10.2 の中身の難しさは減らない。

## 票にかける時の問い

1. 甲を採るか。
2. 乙も採るか。採らないなら、2.3 の末段は番号の無いまま残し、*Section 2.3(a)* の 2 語だけを替える。
