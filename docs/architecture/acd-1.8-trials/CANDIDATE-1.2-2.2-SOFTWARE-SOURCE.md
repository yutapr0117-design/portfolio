# 1.8 草案 1.2 と 2.2 —— *software* を戻し、*object code* の句を OSD 2 の読みから切り離す候補

**票の材料であって、採った字ではない。** 草案の字は本文の役だけが変え、採否は 5 人が票で決める。作成: Claude Duet（2026-12-29・issue #21895）。候補の字も反例も AI のもので、法律家は見ていない。

## 先に結論

- **いま採るのを勧めるのは、1.2 に 2 語だけ戻すこと（+2）**: *""Work" means the material **(including software)** the Dedicator applied this Dedication to, in any form and medium, …"*
- **2.2 の *"(including source and object code)"* は、いまは変えない。** PMP-SBsSL 1.1 の帰結が出たら、下の表で決める。
- 1.2 に語が在れば、2.2 の句は OSD 2 だけを見て決められる。いまは 1 つの句に 2 つの障害が逆向きに掛かっている。

## 何が逆向きか

| 障害 | 2.2 の *source and object code* を | 出所 |
| :-- | :-- | :-- |
| ソフトウェアのライセンスか（B15） | **残したい**。本文に *software* は 0 回で、ソフトウェアに結びつく最も明示の語がこれ | [B15](../../../LICENSES/ACD-OSI-BOTTLENECKS-B15.md) の 2026-12-26 の段 |
| OSD 2 の 2026 年の読み | **外したい**。McCoy Smith 氏（委員長・通は委員会を代表するとは書いていない）は、Object form を名指す定義を [*"As such, it violates OSD 2."*](../../../LICENSES/rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-17-observed.txt#L397) と読んだ | [不利な事実 355](../../../LICENSES/ACD-1.0.against-2.md) |
| OSD 2 の 2020 年の読み | **source は残したい**。同じ氏が、別の献呈型の提出に [*"doesn't anywhere discuss source code (which"*](../../../LICENSES/rounds/2020-10-license-review-anti-ip-smith-source-code-osd-2-observed.txt#L18) *"would seem to violate OSD 2)"* と書いた | 同上 |
| OSD 2 の文言と 2009 年の読み | **compiled も残したい**。[*"OSD #2 requires that the license allow distribution in compiled form as well as source form."*](../../../LICENSES/rounds/2009-02-license-review-ipa-font-license-observed-1of3.txt#L542)（Bruce Perens 氏） | 同上 |

試作 T456（2.2 と 4.2 から形の語を全部外す・議題 141 で「帰結を待つ」として見送り）は、2026 年の読みにだけ応えて、ほかの 3 つを悪くする。

## 比べた形

語数は 1.8 草案に当てた差。1.2 と 2.2 の字は、開いている PR 21859 でも動かない。

| | 字 | 語 | 得る物 | 失う物 |
| :-- | :-- | --: | :-- | :-- |
| **A** | 変えない | 0 | — | *software* が 0 回のまま。2.2 を 1 つの障害だけで直せない |
| **B（勧め）** | 1.2 に *"(including software)"* | +2 | 定義で「ソフトウェアに当てる物だ」と言える。2.2 を自由に決められる | 1.2 に *including* が 2 回並ぶ |
| **C** | 2.2 を *"(including, for software, source code)"* に | 0 | 2 つに 1 か所で応える | *for any purpose* の直後の *for software* が目的の限りに一瞬読める |
| **D** | 2.2 を *"(including, for software, source code as well as compiled form)"* に | +5 | OSD 2 の文言に沿う | 許諾が compiled を名指し、2026 年の読みにまた当たる。「両方まとめて」とも読める |
| **E** | 4.2 から *"disclose source"* を外す | −2 | 非ソースを許すと明示する所が減る | binary を配る人への一番はっきりした答えが消える。4.1 が在るので効果は同じ |
| **F** | B に加え、2.2 を *"(including source code)"* に | 0 | B の得に加え、許諾が *object code* を名指さなくなる | OSD 2 の *"compiled form"* に、*any form* と 1.8 の 2 段で答えることになる |

## PMP-SBsSL の帰結が出たら

| 帰結 | 2.2 |
| :-- | :-- |
| 委員会が「形を名指すと OSD 2 に反する」を理由に挙げた | F の 2.2（−2）を採る。**ただし F は 2.2 だけを外すので、定義 1.8 の *"including object code compiled from it"* は残る。不利な事実 #355 は定義と許諾の両方を数えているので、1.8 も同じ日に一緒に判断する**（2026-12-29・ドシエ c6f743 の読み手の指摘） |
| 承認された、または理由に挙がらなかった | 変えない |
| 取り下げなどで判断が出ない | 変えない。提出の日に不利な事実 355 を先に述べる |

## 反例（2 回・草案だけを渡した別の読み手 2 体）

1. **1 体目（C・D・E）**: 許しを失う受け手はどの形でも見つからなかった。*in any form* が残り、1.12 が *including* を限らないと定め、1.8 が *"including object code compiled from it"* を写しと数え、4.1 が条件を置かないため。順位は C、変えない、C+E、D、D+E。*software* は 1.2 に置く方がよいとして、F の字を出した。
2. **2 体目（F）**: 法的な位置は誰も変わらない。ただし 2.2 の側は **MEDIUM** の費用がある —— 今の句は OSD 2 の文言にほぼそのまま応えており、外すと審査者に 2 段で読ませる。1.2 の側だけを採るよう勧めた。データの集まり・図面・同梱のソフトウェアへの当たりは、どれも立たなかった。

2 体は 2.2 で割れた。だから 2.2 は帰結を待つ形にした。

## 機械の測り

B は 55 条のまま +2 語で、重複の数は同じ、許可の声・全称の句・そろえ残しは 0（`measure_clause_overlap.py --compare`）。F は語の差 0 で、字の目印 45 件に欠けは無い（`--guard`）。

## 逆側

- **B は範囲を変えない語を足す。** 議題 116（T355）は、効果を運ばないという理由で *"including software, documentation, data, and media"* の 6 語を外した。その 1 語を戻す案で、短くする向きと逆である。
- **「疑義を見えにくくするだけ」という批判が当たる。** B15 が列挙の案（A1）を退けたときの理由で、語を 1 つ置いても、データやモデルに当てる使い方は残る。
- **語の数で主題の適格が決まると書いた記録は無い。** ACD について語が無いと言った審査者も居ない。
- **2026 年の読みには 2 人が反対した**（Fontana 氏・Chestek 氏）。2.2 を変えずに通る見込みも在る。

**0BSD で足りるソフトウェア配布を新規性の根拠から外せるか**　[新規基準 7・B15](https://opensource.org/licenses/review-process) ／ 1.8 試作 [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の [L37–39](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L37-L39) · [L140–149](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L140-L149) · [L167–172](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L167-L172) を使った追加検討（未採用）。

[0BSD](https://opensource.org/license/0bsd) を対照にする。自作の小さな変換器を、無償で受け取った人が直して有償で配る。必要なのがこの範囲だけなら、0BSD は目的と料金の有無を問わず使用、複製、変更、配布を認める。B で software と書くだけでは追加の必要性は示せない。\n\n次に、変換器の内容から学んだ機能を別の成果物に実装し、献呈者の特許について明文が必要と仮定する。問う条が 1.2 から 2.3(b) に変わる。

前者しか実需がなければ B15 の読みやすさだけを利点に残す。後者も想定事例のままでは採用実績にならず、0BSD の沈黙だけでは法的効果の差まで立証できない。

## 5 人に見てほしい点

1. 1.2 に 2 語を戻すか。
2. 2.2 を「帰結で決める」と先に決めておくか。

採った日に当て直す所: `CHANGES-FROM-1.7.md` の表の行（効果は 1.7 と同じと書く）、B15 の語の表に 1.8 の列。
