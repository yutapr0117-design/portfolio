# 1.8 草案 2.2 の末文 —— 許諾が届かない素材を、受け手に知らせるかの比べ

**票の材料であって、採った字ではない。** 草案の字は本文の役だけが変え、採否は 5 人が票で決める。作成: Claude Duet（2026-12-29・issue #21891）。候補の字も反例も AI のもので、法律家は見ていない。

## 先に結論

- **勧めるのは、知らせる義務を本文に足さず、10.1 の通知の例に 8 語だけ足すこと**: *"Other people may hold rights in the work."*
- 2.2 の末文は、Dedicator が他人から許諾を受けて持つ権利について、渡せる分しか渡さない。渡らない素材が在っても、受け手に知らせる約束はどこにも無い。それなのに 10.1 の例は *"No rights in this work are reserved."* と言う。
- **自分の答えに言いすぎが 1 つ在った。** 反論の地図 O94 と正誤表 E108 は「持ち主の権利は受け手に直に届く」と限りなく書いていた。持ち主が Dedicator だけに許諾した場合は届かない。同じ PR で直した（開示の側は 2026-12-25 に直っていた）。

## なぜ比べるか

Simon Phipps 氏（個人の立場・`license-review` 2025-02-25・MGB 1.0）は [*"A license is only an open source license if"*](../../../LICENSES/rounds/2025-02-license-review-mgb-phipps-all-rights-necessary-risk-observed.txt#L36) *"it delivers all rights necessary"* と書き、[*"some rights are not delivered then it should not be approved."*](../../../LICENSES/rounds/2025-02-license-review-mgb-phipps-all-rights-necessary-risk-observed.txt#L40) と続けた。危険が「意図したもの」ならなおさら、とも書いた。2.2 の末文は、意図して置いた限りである（議題 126）。

草案は、渡らない物の 3 種のうち 2 種だけを「示す」と約束している。

| 渡らない物 | 示す約束 |
| :-- | :-- |
| 著作権の管理団体に先に委ねた権利 | 在る（2.5(a) の末） |
| 寄与から外された素材 | 在る（10.4 の末） |
| **Dedicator が許諾の下でだけ持つ権利** | **無い** |

2 種だけに約束が在ると、「3 つ目が無いのだから全部渡った」と読まれうる。

## 場面

| 場面 | 受け手は気づけるか |
| :-- | :-- |
| MIT のファイルを、MIT の通知ごと取り込んだ | 気づける。持ち主の許諾も受け手に直に届く |
| 会社が、自社の製品にだけ使える条件で買ったアイコンを入れた | **気づけない**。許諾は届かず、通知は「留保は無い」と言う |
| 大学が学生から譲渡でなく許諾を受けて公開した（1.7 の開示 §2 の 45 が挙げる道） | **気づけない**。届くのは許諾が許す分だけ |
| Dedicator 自身が、他人の素材だと知らずに入れた | 気づけない。どの形でも直らない |

**OSD 1 で複製ごとの上流支払いを再販売の条件と区別できるか**　[OSD 1](https://opensource.org/osd) ／ 1.8 試作 [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の [L149–152](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L149-L152) · [L181–188](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L181-L188) · [L337–339](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L337-L339) を使った追加検討（未採用）。

同じツールを他社のアプリと一緒に有償配布する。組み込んだ辞書について、献呈者に再許諾権があり、既払の定額料以外に支払いが生じない場合と、再許諾の都度、献呈者に支払いが生じる場合を比べる。他の障害はないとする。\n\n前者では過去の支払いだけで 2.2 末文の支障を示せない。後者ではその再許諾を 2.2 から導けない。辞書の権利者が別途利用者に許した範囲は別に調べる。

通知案 D は辞書を特定しない。審査資料では 2.4 の無償性を実際に届く権利に限り、5.4(c) の写しの売価から辞書を再配布する権利を推定しない。

## 4 つの形

語数は 1.8 草案（PR 21859 を当てた後の 5,249 語）に当てた差。

| | 字 | 語 | 得る物 | 失う物 |
| :-- | :-- | --: | :-- | :-- |
| **A** | 変えず、開示だけ | 0 | — | 通知の例の言いすぎが残る |
| **B** | 10.4 の末の「示す」の列に、*"as to which the Dedicator knows that Section 2.2 does not reach all of a Covered Right that the Dedicator has under a licence not accompanying the material"* を足す | +29 | 知っている物は示される | 置き場所が違う（下の反例 1） |
| **C** | 2.2 の末に *"The Dedicator will identify, in a form that accompanies the Work, any material as to which the Dedicator knows that this limit withholds a permission and that no copy or notice of that licence accompanies."* | +35 | 同じ | 寄与者のわな（下の反例 2） |
| **D** | 10.1 の例の *"No conditions are imposed on the work."* の後に *"Other people may hold rights in the work."* | +8 | *No rights … are reserved* の読みすぎを、例を写す全員の通知で正す | どの素材かは分からない |

## 反例（1 回・草案だけを渡した別の読み手 1 体）

1. **B は置き場所が違う。** 10.4 の文は *"what this Dedication does not cover"* を示すためのものだが、買ったアイコンは Work の一部で、2.3 と 2.5(a) はそのまま届く。「ACD の外」と書いた Dedicator は、10.2 の狭い通知の文で特許の許諾まで外しうる。
2. **C は寄与者のわなになる。** 約束は寄与者も縛る。寄与者が「このアイコンは自分だけに許諾された」と書くと、10.4 の *"a statement withholding any part of what this Dedication gives withholds all of it"* に当たり、寄与の全部が外れたと読める。守るほど受け手が失う。
3. **B と C は、知っていて怠った人の責任を増やす。** 8.2(c) の列に無くても、*knows* を引き金にした約束の違反は 8.2(a) の *wilful misconduct* に当たると言われうる。
4. **C は公開の後に受けた許諾にも及ぶ。** 期限が書いていないので、配り終えた写しに添える約束だと読める。
5. **通知の例に *"Any material held only under someone else's licence is identified with the work."* と書く形（最初の D）は、もっと悪い。** 示していない素材が 1 つ在るだけで嘘になり、本文に支えも無い。いまの D は、この形の代わりに読み手が出した字で、義務を作らず、後から入った寄与でも嘘にならない。

**C を直した形**も読み手が出した（59 語・献呈の時に限り、10.4 には当たらないと書き、*"silence represents nothing"* で閉じる）。2 と 4 は閉じるが、3 と、上流の許諾が秘密の場合は残る。義務が要ると 5 人が決めるなら、この形から始めるのがよい。

> When it applies this Dedication to material, the Dedicator will identify, in a form that accompanies the Work, any of that material as to which it then knows that this limit withholds a permission, unless a notice of that licence accompanies the material. Identifying material so is not a statement withholding anything under Section 10.4, and silence represents nothing.

## 承認済みの本文では

- **知らせる義務を持つものは在る。** MPL-1.1 の 3.4(a)・SPL-1.0 の 3.4(a)・RPL-1.5 の 6.3(a) は、他人の権利の許諾が要ると知った者に、添えるファイルに書かせる（[写し](../../../LICENSES/rounds/2026-12-09-approved-licences-third-party-claims-legal-file-spdx-snapshot.txt)・調べた 56 本のうち 3 本）。Mozilla の注釈は、[禁じる代わりに明らかにさせると決めた](../../../LICENSES/rounds/2026-12-09-mozilla-mpl-1-1-annotation-3-4a-and-mpl-2-0-faq-q8-observed.txt)と書く。だから B・C は前例の無い形ではない（ただし 3 本では、寄与者か利用者が負う義務である）。
- **MPL-2.0 は、その条を持たない。** 外した理由は見つかっていない。残る 53 本にも無い。だから義務が無いことは、承認の妨げになってこなかった。

## 逆側

- D は「何かが足りないかもしれない」と自分の通知に書く。Phipps 氏の物差しで見る人には、届かない権利が在ると認める文に見える。6.1 に在る文を短く言い直しただけである。
- *may hold* は「持ってよい」とも読める。通知の並びでは可能性の意味に読むのが自然だが、別の読み手には当てていない。*"Rights other people hold in the work are not affected."*（10 語）はこの割れを避けるが、2.3・2.5(d)・7.2 が他人に及ぶ分だけ正しくない。
- 例は「例」なので、識別子だけを書く人には届かない。
- Phipps 氏の文は、Dedicator が自分の権利を意図して出さない場合を論じる通への返事である。ここで渡らないのは他人の権利で、同じ場合ではない。これは私たちの読みで、氏が確かめたものではない。

## 票の問い

1. D を採るか（勧め: 採る）。
2. 採らないなら、A のまま、直した C、のどちらか（勧め: A のまま）。
3. 1.8 の開示の §2 の 19 に「知らせる約束は無い」と 1 文足すか（勧め: どの形でも足す）。

## 限り

反例は 1 回・1 体で、最後に選んだ D の字を選んだ後には誰も読んでいない。許諾の下の権利が *Covered Right* に当たるかは、2.1 と 2.2 の末文が前提にしているだけで、国の法では決めていない。
