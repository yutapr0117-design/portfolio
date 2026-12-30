# 1.8 草案 5.6 —— 献呈者の有料の役務の契約で、よそで得た Work まで縛れる読みを閉じる候補

**候補であって、採った字ではない。** 草案の字は本文の役だけが変え、採否は 5 人が票で決める。作成: Claude Duet（issue 21875・2026-12-28）。読みと反例はどれも AI のもので、法律家は見ていない。

## 見つけた割れ

ある会社が、プログラム P にこの献呈を適用する。同じ会社が、P を動かす有料の役務と、P を改良した閉じた版 P2 も売る。その契約に、次の 1 行を入れられるか。

> 顧客は、**どこで得たかにかかわらず**、P を自分で動かし、売り、競合する役務に使ってはならない。

| 読み | 頼る字 |
| :-- | :-- |
| 入れられない | 5.1 は *"by contract, terms of service"* で、*"in respect of the Work"* の *"condition, obligation, or restriction"* を課さないと約束する。この行の相手は役務ではなく P である。割れたら 9.1 が受け手に多く与える読みを選ぶ |
| 入れられる | 5.5(b) は *"terms or measures the Dedicator applies to … a service through which the Dedicator runs the Work for others"* を 5.1 から外す。戻すのは *"a copy of the Work that the service provides"* だけで、5.6 が守るのも *"that copy"* だけ。よそで得た写しの名は、どちらにも無い |

反例の読み手は、入れられない読みのほうが強い（およそ 7 対 3）とし、それでも割れは本物だと答えた。**どちらの読みでも、2.2 と 2.3 の許諾は残る**（2.4・4.1・7.1）。危ないのは契約の側だけで、顧客は損害賠償や口座の停止を心配することになる。

1.7 の開示の 39 項（LH-156）は同じ役務の規約を扱うが、守られる写しを *"a copy of the Work that the service provides"* とだけ書き、よその写しには触れていない。台帳と 1.7 の想定問答にも、この場面は見つからなかった。

## なぜ承認に効くか

- 理事会は 2026-02-20、[*"ambiguities in drafting make it impossible to determine whether or not it complies with the OSD"*](../../../LICENSES/rounds/2026-09-13-osi-board-meeting-minutes-2025-06-to-2026-06.txt#L51-L51) として Project Tick GPL を退けた。
- 売ることと競合の禁止は、定義の 1 項と 6 項に当たる制限の代表である。Pamela Chestek 氏は 2022-09、AGPL に売る権利の制限を足した形（Commons Clause）は [*"an open source license"*](../../../LICENSES/rounds/2022-09-license-discuss-linshare-chestek-not-approve-knowing-unenforceable-observed.txt#L51-L51) と呼べない、とした裁判所の結論を、OSI が称えたと書いた。
- ACD は「条件を付けない」を売りにする。5.5 は、その約束に自分で開けた穴である。穴の広さが字で決まっていないと、審査者は一番広く読む。

**それでも、定義に落ちるわけではない。** 別の契約での制限は、MIT でも誰も止めていない。承認済みの本文にこの点を書くものが在るかは、数えていない。

## 候補（5.6 の 2 文目の後に 1 文・+44 語・5,267 → 5,311）

> A copy of any part of the Work in that material remains the Work, and nothing in Section 5.5 lets the terms or measures it names restrict what may be done with that copy. **Nor does Section 5.5 let them impose a condition, obligation, or restriction on what may be done with any other copy of the Work, except so far as doing it accesses that service or uses anything in that material that is not the Work.**

| 契約の行 | いま | 候補 |
| :-- | :-- | :-- |
| どこで得た P も、自分で動かすな・売るな | 割れる | 5.5 の陰に入らない。5.1 が当たる |
| P を元に顧客が作った物を、競合に使うな | 割れる | P の字が残る部分には 5.1 が当たる。翻訳や書き直しは割れたまま |
| 役務の性能を測るな／1 日 1 回だけ取得できる | 書ける | 書ける |
| P を含むどの道具でも、役務に過大な負荷を掛けるな | 書ける | 書ける（*accesses that service*） |
| P2 の P でない部分を、競合の物に使うな | 書ける | 書ける（*uses anything in that material that is not the Work*） |

1 文目の *"restrict"* はいまの字のままにした。新しい文と同じ列に揃える形も試したが、P2 の画面に入るための口座の義務まで違反に見えるので戻した（下の 6 版目）。

## 反例（6 回・どれも別の読み手 1 体・草案と試作の字だけを渡した）

| 版 | 形 | 読み手の指摘と、作成者の判断 |
| --: | :-- | :-- |
| 1 | *"…with that copy, or, outside that material or service, with a copy of the Work obtained elsewhere."*（+14） | **退けた。** 顧客の機械で動く P は字の上で「役務の外」なので、役務を守るふつうの規約（負荷・自動の収集）まで疑わしくなる。いまの字より悪い |
| 2 | *"…with that copy or, other than in using that material or service, with any other copy of the Work."*（+16） | **退けた。** *in using* が「使う間は」とも読め、「利用中は P を自分で動かすな」と書き直せる |
| 3 | *"…with that copy, or with a copy of the Work outside that material or service, except using it to access or act on either."*（+21） | **退けた。** *except* が前の *that copy* にも掛かり、P2 の中の P について、いまより受け手が失う |
| 4 | 別の文に分け、*"restrict what may be done with any other copy of the Work, except …"*（+38） | **採ってよいと答えた。** 5.5 は狭まるだけで、いまより悪くなる受け手は居ない。*restrict* だけでは「1 台ごとに報告せよ」が漏れると指摘 |
| 5 | *restrict* を 5.1 の列に替え、*"or with anything derived from it"* を足す（+50） | **派生物の句は退けた。** 献呈者が自分で学習させたモデルの出力から顧客が作ったモデルまで、*derived* に入ると読まれる。モデルを売る会社が適用をためらう。句を落とした形のほうが安全だと答えた |
| 6 | 1 文目の *restrict* も同じ列に揃える（+48） | **退けた。** 1 文目には例外が無いので、P2 の中の P について、口座や接続の義務まで違反に見える |
| — | **上の候補**（5 の答えの形・+44） | 部品はどれも 4〜6 回目に読まれたが、この組み合わせのままの字は誰も読んでいない |

## 受け手と献呈者が失う物

- **受け手**: いまより失う物は、どの読み手も挙げなかった。残る不利な推測は 2 つ。新しい文が写しだけを名指すので「派生物と Result は縛ってよい」と読まれうる（5.1 は派生物と Result も名指す）。1 文目が *restrict* だけなので「P2 の中の P に報告の義務を付けてよい」と読まれうる。
- **献呈者**: 「当社のソフトウェアを再販してはならない」という雛形の 1 行が、P に及ぶ限り、はっきり 5.1 の違反になる。8.2(c) により、その責任は上限の外にある。

## 閉じない物

- P を名指さない「当社と競合する事業をするな」が、*"in respect of the Work"* に入るか。
- 5.1 は約束なので、破った行は無効になるのではなく、違反になる。
- 関連会社や再販業者が、自分の名で課す規約（7.2 は移った権利の分だけを縛る）。
- 役務に接続する道具としての P の使い方。候補は、接続する分だけ規約に残す。

## 逆側

- **44 語は、議題 200 が減らした 31 語より多い。** 決める側は長さを費用と見る。
- Chestek 氏は 2025-10、別の提出者に [*"Generally one need"*](../../../LICENSES/rounds/2025-10-license-review-osn-chestek-unnecessary-circular-redundant-observed.txt#L50-L50) [*"not comment on separate agreements"*](../../../LICENSES/rounds/2025-10-license-review-osn-chestek-unnecessary-circular-redundant-observed.txt#L51-L51) と書いた。別の契約に触れる文を増やす候補は、この助言と逆を向く。ただし ACD は 5.1 で既に触れていて、割れはその約束の例外の幅にある。
- 入れられない読みのほうが強いので、字を足さず、開示だけで足りるという見方も立つ。
- 会社が、自分も売る物にこの献呈を適用するのをためらう理由が 1 つ増える。

## 票にかける時の問い

1. 5.6 に候補（+44）を足すか、字を足さずに開示するか。
2. 開示にするなら、1.8 の開示の 39 項に次を足すか: *"It is split whether such terms may also restrict a copy of the Work that You obtained elsewhere, for example by forbidding You to run or resell it. Section 5.1 forbids that by its words, and Section 9.1 prefers that reading; but Sections 5.5(b) and 5.6 name only a copy that the service provides or that is in the Dedicator's other material. On both readings the licences of Sections 2.2 and 2.3 remain, and only a contract You made with the Dedicator could be invoked."*
3. 出す版 1.4 の §5.2 の末の段（*"Section 5 does not reach the Dedicator's rights in material…"*・314〜322 行）も、守る写しを *"that copy"* とだけ書く。正誤表に行を立てるか。
