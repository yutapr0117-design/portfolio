# 1.8 草案 2.4 の *sublicensable, and transferable* —— 残す・外す・片方だけ外すの比べ

**票の材料であって、採った字ではない。** 草案の字は本文の役だけが変え、採否は 5 人が票で決める。作成: Claude Duet（2026-12-29・issue #21881）。試作も反例も AI のもので、法律家は見ていない。各国の法に触れる所は確かめていない。

## 先に結論

- **勧めるのは、2 語とも残すこと。** 外すと 1〜3 語しか減らないのに、「特許は再許諾できないと決めた」という新しい読みが生まれる。
- **残す理由が 1 つ見つかった。** 1.8 の 6.1 は、語に書いた範囲を超える特許の黙示の許諾を与えないと書く。だから、黙っていることの意味が Apache-2.0 とは違う。Rosen 氏が 2014 年に求めた「欲しいから、より良い理由」への、本文に根のある答えになる。
- **残すことの費用も 1 つ見つかった。** 1.7 の支配の定義が 2.4 の語を読み込むので、受けた許諾がさらに先への再許諾か譲渡を禁じる請求項は、許諾の外に落ちる。まれな場面だが、開示にまだ無い。1.8 の開示に足すかを票で決めてほしい。

## なぜ比べるか

2.4 は、全員が Dedicator から直接に許諾を持つと書き、同じ条で許諾を *sublicensable, and transferable* とも書く。決める側に近い人が、別のライセンスでこの重なりを問うてきた。

| 誰が・いつ | 言ったこと | 効く向き |
| :-- | :-- | :-- |
| Pamela Chestek 氏（2025-10-23・Orivex） | 再許諾は [*"generally disfavored in open"*](../../../LICENSES/rounds/2025-10-license-review-orivex-chestek-as-delivered-by-and-non-binding-section-observed.txt#L56) *"source licenses"*。考えごと [*"just take out"*](../../../LICENSES/rounds/2025-10-license-review-orivex-chestek-as-delivered-by-and-non-binding-section-observed.txt#L59) と勧めた | 外す |
| Lawrence Rosen 氏（2014-09-12） | 全員に直接許諾したのに、なぜ再許諾も許すのか。[*"I want it."*](../../../LICENSES/rounds/2014-09-license-review-sublicensing-privity-observed.txt#L265) より良い理由を、と求めた | 外す。理由があれば残せる |
| McCoy Smith 氏（2026-01-03・curl） | 許諾の語、とりわけ *"sell"* と [*"sublicense"*](../../../LICENSES/rounds/2026-01-03-license-discuss-curl-license-observed.txt#L159) を落とした分、MIT より劣ると言える | 残す |
| 同氏（2017-03・BSD+Patent） | Apache と Eclipse は著作権の許諾にだけ再許諾を書き、[特許の許諾には書かない](../../../LICENSES/rounds/2017-03-license-review-bsd-patent-smith-apache-eclipse-model-observed.txt#L27)。書くべきかは [*"two camps on this one"*](../../../LICENSES/rounds/2017-03-license-review-bsd-patent-smith-apache-eclipse-model-observed.txt#L29) | どちらもある |

どれも個人の文で、委員会の決定ではなく、ACD に向けた文でもない。承認済みの本文も割れている。OSL-3.0 の特許の許諾は [*sublicensable* と書き](../../../LICENSES/rounds/2026-12-09-approved-licences-derived-definition-patent-reach-spdx-snapshot.txt#L22)、Apache-2.0 の第 3 条は書かない（Debian の `/usr/share/common-licenses/Apache-2.0` で読んだ）。

## 5 つの形

語数は main の 1.8 草案（5,267 語）に `measure_trial.py --edits` で当てた差。

| | 字 | 語 | 受け手が失う物 | 受け手が得る物 |
| :-- | :-- | --: | :-- | :-- |
| **A** | 変えない | 0 | — | — |
| **B** | 2.4 の 2 語と、2.2 の *"and sublicense"* を外す | −3 | C の損に加えて、著作権の再許諾の明示。配布者が自分の許諾を出す根拠が 4.3 の *"on any terms You choose"* だけになる | C と同じ |
| **C** | 2.4 の 2 語だけ外す（2.2 の *sublicense* は残す） | −2 | 特許の再許諾。直接の許諾が効かない場面の予備の道。登録した許諾を合併先へ移す道 | 1.7 の支配が広がり、下の「費用」の請求項が許諾に入る |
| **D** | *transferable* だけ外す | −1 | 移転の明示（影響は小さい） | 移転だけを禁じられた請求項が許諾に入る |
| **E** | C に加え、2.4 の末に *"and so needs no sublicence or transfer of either"* | +7 | C と同じ | C と同じ |

**OSD 3 の同条件配布は改変者の新しい部分にも自動で届くか**　[OSD 3](https://opensource.org/osd) ／ 1.8 試作 [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の [L140–149](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L140-L149) · [L181–188](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L181-L188) · [L288–291](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L288-L291) · [L526–531](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L526-L531) · [L553–555](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L553-L555) を使った追加検討（未採用）。

原作者の関数を改変し、改変者自身が権利を持つ新しい検査処理を足す。元の通知だけを残す場合と、改変者が自分の追加にも同じ版を明示して公開する場合を比べる。どちらでも 2.2 の改変・配布と 2.4 の直接許諾が原作者の分を支える。\n\n前者の通知の放置だけでは追加分への適用を示せない。後者は 10.2、10.3 の道を使う。4.3 が配布条件の選択を認めるため、原作者の権利を再許諾する行為に依存せず同条件を選べる例になる。

案 B でも残る道と、B で明示を失う再許諾を分ける。改変者が持たない第三者の権利まで同じ条件にできるとは書かない。

## 反例（3 回・別の読み手 1 体ずつ）

1. **C の一番重い割れ。** 2.2 は *sublicense* を挙げ、2.3 は挙げない。6.1 は *"This Dedication gives no patent licence by implication beyond what its words give"* と書く。1.4〜1.7 に在った語を 1.8 で消した記録も残る。合わせて読むと「特許は再許諾できない」になる（MEDIUM〜HIGH）。9.1 の「受け手に多い読み」は語が在って初めて働き、2.3 には働く語が無い。実害は小さい（客は直接に許諾を持つ）が、審査者の問いを 1 つ減らして 1 つ増やす。
2. **E はこの割れを閉じない。** *needs no* は「要らない」であって「できる」ではない。*either* の指す先も揺れる。読み手は *"and may sublicense or transfer them"* を勧めたが、それは A へ戻るのと同じ効果である。
3. **「Apache-2.0 と同じ形」とは言い切れない。** Apache-2.0 には、6.1 に当たる文も、支配を許諾の性質で測る定義も無い。同じ沈黙でも働きが違う。
4. ***transferable* は、譲った人が許諾を失うという読みを生むか。** 立たない（LOW）。2.4 の *"Each person holds these licences directly from the Dedicator"* と 4.1 の *"No permission given here terminates or narrows"* が答える。

## 残すことの費用（1.7 が 2.4 を読み込む）

1.7 は、請求項を *"to license it as Sections 2.3 and 2.4 state"* の権利が在るときだけ支配するとし、その 2.4 が *sublicensable, and transferable* と書く。だから次の請求項は、Dedicator が所有していなければ、2.3 の許諾から丸ごと落ちる。

- 受けた許諾が、1 段の再許諾は許し、その先の再許諾を禁じるもの
- 受けた許諾が、再許諾を *non-transferable* に限るもの

2.2 の末文は届く範囲を許諾できる所まで縮めるだけだが、1.7 は全部か無しかで測る。2.5(b) の約束も、所有せず行使もできない請求項には届かない。**まれである理由**: 全世界へ無償で取り消せない許諾を出せるほどの権利を受けた人が、先への再許諾だけを禁じられることは少ない。ほかの性質（無償・取消不能・全期間）で先に落ちる請求項の方が多い。

台帳の LH-67 (b) は「取消しできない再許諾を禁じる請求項」を挙げるが、語の *sublicensable* と *transferable* が原因になる形は挙げていない。LH-67 は 2.5(b) の約束が届くとして閉じており、上の 2 つはその約束の外に残る。

## 審査者に渡せる英語（素材・オーナーが自分の言葉で書く）

> Everyone holds the licences directly, so nobody needs a sublicence. We keep the words because the text also says that no patent licence arises by implication beyond its words (Section 6.1). If the patent licence were silent, that sentence would invite the reading that a distributor may not sublicense patents. A licence without such a sentence can afford the silence; this one cannot. The cost of keeping them is that a patent claim the Dedicator holds only under a licence that forbids further sublicensing or transfer falls outside the patent licence.

**この答えは 1.5 から後の版のもの。** 出す版 1.4 には 6.1 の文が無い。1.4 についての答えは PR #21806（逐条リファレンスの第 4 節）が持つ。

## 逆側

- **A は、Chestek 氏の勧めに従わない。** 氏は 2014 年と 2025 年に、直接の許諾の方がよいと書いた。上の理由は氏の文への反論ではなく、この本文に固有の事情にすぎない。
- **6.1 の文の方を直す道もある。** 黙示の許諾を断つ文が無ければ、C の割れは弱まる。ただし 6.1 は特許の射程を語で読ませるために在り、2 語のために動かす釣り合いは無い。
- 支配の測りから再許諾と譲渡の性質を除く形（1.7 を直す）なら費用も消える。語が増え、許諾できない性質を許諾すると書くことになるので、字は作っていない。

## 票にかける時の問い

1. A（残す）でよいか。よければ `CHANGES-FROM-1.7.md` に「比べて残した」と 1 行書き、同じ問いを開き直さない。
2. 「残すことの費用」の 2 つの形を、1.8 の開示に割れでなく選んだ線の費用として足すか。
