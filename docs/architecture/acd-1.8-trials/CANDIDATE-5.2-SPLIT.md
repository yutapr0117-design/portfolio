# 1.8 草案 5.2 —— いちばん長い文（94 語）を割り、許しと放棄の掛かる先を決める候補

**候補であって、採った字ではない。** 草案の字は本文の役だけが変え、採否は 5 人が票で決める。作成: Claude Duet（issue 21897・2026-12-29）。読みと反例はどれも AI のもので、法律家は見ていない。

## いまの字と候補

**いま**（5.2 の 2 文目と 3 文目・112 語）:

> The Dedicator authorises the circumvention of any such measure, and the removal or alteration of any information that identifies the Work, its author, a holder of a right in it, or terms of its use, including any number or code representing that information (except an alteration making a false representation described in Section 6.3), in each case applied or attached, at any time, by or on behalf of the Dedicator to a copy of the Work that has been made available, for the purpose of any use this Dedication permits or purports to permit. The Dedicator waives any power under such a law or a law concerning such information to forbid either.

**候補**（125 語・+13・1 文目は変えない）:

```
  5.2  The Dedicator covenants not to assert rights concerning any technological
       measure restricting access to or use of a copy of the Work made
       available, or invoke against You any law concerning circumvention of such
       a measure. For the purpose of any use this Dedication permits or purports
       to permit, the Dedicator authorises:

       (a)  the circumvention of any such measure; and

       (b)  the removal or alteration of any information that identifies the
            Work, its author, a holder of a right in it, or terms of its use,
            including any number or code representing that information, except
            an alteration making a false representation described in Section
            6.3.

       Paragraphs (a) and (b) reach only a measure or information applied or
       attached, at any time, by or on behalf of the Dedicator to a copy of the
       Work that has been made available. The Dedicator waives any power under
       such a law or a law concerning such information to forbid any act those
       paragraphs describe.
```

## 閉じる割れ

| 割れ | 起きること | 候補での閉じ方 |
| :-- | :-- | :-- |
| *"for the purpose of any use"* の掛かる先 | 受け手の行為に掛かるのが自然。だが文の末に在るので、*"applied or attached"* や *"made available"* に掛かるとも論じられる。*applied* に掛けると、許されるのは「許された使用のために掛けられた措置」の回避だけで、許しがほぼ空になる。**受け手が失う向き** | 目的を文の頭へ出し、*authorises* の行為に掛ける |
| *"either"* が受ける物 | 直前の対 *"removal or alteration"* だけを受けると読むと、回避を禁じる権限は放棄されない（受け手が失う）。限りの無い裸の行為を受けると読むと、括弧の例外が落ち、虚偽の表示への改変を禁じる権限まで放棄される（献呈者が失う。6.3 は 5.2 を名指していない） | *"any act those paragraphs describe"* で (a) と (b) を受ける。例外は (b) の中に、「誰が付けたか」の限りは *"reach only"* の文に在る |

*"Paragraphs (a) and (b) reach only …"* の形は、2.5(d) の *"Paragraph (d) reaches only …"* と同じで、新しい言い回しではない。

## 反例（3 回・どれも別の読み手 1 体・草案の出どころと狙いは渡していない）

| 回 | 渡した形 | 結果 |
| --: | :-- | :-- |
| 1・2 | 末文を *"to forbid what those paragraphs **authorise**"* にした形（+12） | **退けた。** 2 体が別々に同じ欠陥を挙げた（MEDIUM）。放棄が授権に寄りかかるので、授権が効かないとされた国では放棄も一緒に落ちる。2.7 の「どれも互いに頼らない」に反する。放棄に目的の限りも入る |
| 3 | **上の候補**（*"any act those paragraphs **describe**"*・1 体が勧めた字） | HIGH・MEDIUM は 0。受け手が失う LOW は 2 つで、どちらも、いまの字の割れの広い側（目的の限りが無い読み・例外の無い放棄）を失うという向き。献呈者の側の LOW の 1 つは、目的の限りが放棄には掛からないこと。いまの *"either"* でも同じように論じられるので、足さない |

## 前に退けた 2 つの形と、どこが違うか

- **T407**（6 冊目 §241・−21）: *"any holder of rights in it or its terms of use"* が、利用条件の表示を列から落とす読みを作った。→ 候補は 4 つの列の字とコンマを 1 字も変えない。
- **T435**（7 冊目 §269・−10・議題 141 で不採用）: 限りを後ろの文へ移したのに、末文が限りの無い名詞（*"such circumvention, removal or alteration"*）を受けたので、虚偽の表示への改変まで放棄に入った（issue 9282）。→ 候補は例外を (b) の中に残し、末文は段落そのものを受ける。「誰が付けたか」の限りも、段落の届く範囲として働く。
- 7 冊目 §291 の節は「5.2 の文は、分けると語が増える」と書き、後で訂正した。T435 の −10 を採れない以上、**この形で割れを閉じる費用は +13 語である。**

## 測り（`measure_trial.py --edits`・#21859 の版と main の版の両方に当てた）

- 語 +13（どちらの版でも）。最長の文は 94 語から 89 語（次は 1.11）。45 語を超える文は、#21859 の版で 11.0% から 10.9%、main の版で 10.9% から 10.8%。
- 468u の目印の消え 0、閉じた台帳の行の根拠の引用の消え 0、mutation の錨の消え 0、候補の欄は増えない。
- 道具は *;* と *:* で文を割るので、数の上の短さは読み手が感じる短さより大きく出る。

## 途中で見つけた点（候補では閉じない）

**著作者名を、別人の名へ書き換えることも許す字になっている。** 除かれる改変は 6.3 の虚偽の表示だけで、6.3 は「**献呈者が**作った・推した・認めた・後援した・関わった」という偽りしか言わない。だから、献呈者の付けた著作者の表示を、受け手や第三者の名に書き換える改変は除かれない。いまの字でも候補でも同じで、3 体のうち 2 体がそう読んだ。

- 人格権の側は記録に在る: 1.7 の変更の一覧の 1.7-44 は、他人が「自分が作った」と偽ることは放棄・同意・約束の外に出ない、と書く。**5.2 の側（表示そのものを書き換える許し）は、一覧にも開示にも見つからなかった。** 出す版 1.4 の 5.2 には、表示を変える許しが無い。
- 受け手には広い側なので、許しの欠けではない。だが、審査では「剽窃を許すのか」と問われうる。
- 書き換えを ACD が許しても、他の法と、大学や学会の決まりは別に在る（6.1）。
- 1.7 の開示の 18 項（権利管理情報）は、例外を「6.3 の虚偽の表示」とだけ書き、この帰結を書いていない。
- 閉じるなら例外を広げる形になり、受け手の許しを狭める。先に、意図かどうかを決める必要が在る。

両方の版に共通の細い点も挙がった: 部分の削除（*"unofficial"* の 1 語を消す）が *removal* か *alteration* か／回避の道具を配ることは名指していない（1 文目の約束が受ける余地は在る）。

## 逆側

- **語が増える（+13）。** オーナーの物差し「同じ効果なら短い方」（議題 116・136）とは逆の向き。採る理由は、読みやすさでなく 2 つの割れだけである。
- 1 つ目の割れの悪い読みは不合理で、9.1（受け手に多い読みを取る）も退ける。割れは軽いと見て、据え置く道も在る。据え置くなら、*"either"* の割れを 1.8 の開示の項に立てる。
- 5.2 に (a)・(b) の印が新しくできる。小項目の並びを見る Check と、*Section 5.2* を引く文書は、採るときに当て直す。

## 票にかける時の問い

1. 候補を採る（+13）か、据え置いて *"either"* の割れを開示に立てるか。
2. 著作者名を別人の名へ書き換える改変まで許すのは、意図か。意図なら 1.8 の開示にそう書く。1.7 の開示の 18 項にも足すか。

## 議題 215・217 の後の問い　同じ措置を献呈者の指示で別の人が施すとき

作成者 OpenAI Codex（ChatGPT、AI生成）・2026-12-30。以下は未採決の追案。上の分割案や反例の回数には含めない。[作業枝の 5.2](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L306-L317) は *"by or for the Dedicator"* と *"either authorised action"* を使う。ところが、[5.6 末文](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L345-L366) で別素材について禁じる力を放棄するのは *"a measure it applies to that material"* についてである。

献呈者 D は、ACD のプログラム P を別の有料資料集に収めて提供する。受け手は代金を払い、P だけを取り出して改変する。資料集全体に掛かる一つの措置も、これを選び、禁じる力を持つ D も同じ。甲では D が施す。乙では **D の具体的な指示で委託先が施す**。委託先に独自の権利はないとする。

- **甲乙とも放棄する読み**　人を使って施すのも D が施すことだ。5.6 は P の部分を Work のまま残し、抽出と再利用に対して別素材の権利を主張しないと約束する。[9.1](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L480-L485) も P について受け手に広い読みを支える。
- **甲だけとする読み**　5.2 が他者による設置も明記するのに対し、5.6 はそう書かない。5.2 の冒頭の不行使の約束には設置者の限りがなく、P の写しへの措置ならそれも授権も効き得る。だが 5.5(a) は別素材についての D の権利を 5.2 の外に置く。5.5(b) の *"that the Dedicator applies"* も乙を外すと読めば、その経路では逆に 5.2 が残る。そこで問うのは、**別素材について 5.2 が届かない場合にも 5.6 自身の放棄が残るか**。抽出に対する権利の不行使と、回避を禁じる力の放棄は [2.7](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L240-L245) の下で別に働く。資料集の独立部分まで 9.1 の *"As to Covered Material"* に入るとは限らない。

**乙も明記するなら**、議題 217 の変更 49 を反映した 5.6 末文の一部だけを替える。

前 *"to forbid circumventing a measure it applies to that material, to the extent done to exercise,"* → 後 *"to forbid circumventing a measure applied to that material by or at the direction of the Dedicator, to the extent done to exercise,"*

5.5(b) に同じ語を足すと、5.2 などの**除外**まで広げかねない。ここでは 5.6 の放棄だけを変える。採る前に [7.5 と 8.2(c)](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L435-L474) も当て直す。5.6 が制限する権利の移転と、5.6 に反する権利行使への責任制限に響き得るためで、放棄だけで賠償が決まるわけではない。配信者が自分の判断で施す場合は追加句に入らず、[6.1](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L370-L377) の第三者の権利も動かさない。別素材の独立部分を使う許しは足さない。採れば D は乙で禁じる余地を失い、指示のない包括委託は逆に外れるとの読みも招く。据え置くなら、開示の反回避法の項に次の限りを残す案がある。

> If a contractor applies a measure to a collection at the Dedicator’s direction, Section 5.6 may leave open whether the Dedicator has waived the power to forbid circumvention to exercise permissions over the Work inside it. Section 5.2 expressly addresses measures applied for the Dedicator to a copy of the Work.

[GPL-3.0 §3](https://opensource.org/license/gpl-3.0) は頒布する側の放棄を対象作品の権利行使に結び、設置者をこの形で限定しない。[米国法 17 USC §1201(a)(3)(A)](https://www.law.cornell.edu/uscode/text/17/1201) の権限の有無と、D が禁じる力を放棄したかも別である。据え置きでも追案でも回避の適法性は断定できない。[OSD 3](https://opensource.org/osd) に関わる改変の許し自体は 2.2 に残る。[新規基準 3](https://opensource.org/licenses/review-process) に照らし、改変に必要な取り出しを D が禁じ得るかを比べる。

## 追加の検討案　一つの管理番号で複数の作品を指す場合に番号全体の削除まで許せるか

[比較した草案](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt) の §5.2 を対象とする未採決案。付した人と、その番号が表す情報を許諾できる人は一致しないことがある。設置の委託とは別の問題になる。

**置換前**

> including numbers or codes representing that information.

**置換案**（空白区切りで 7 語から 33 語、差は +26 語）

> including numbers or codes representing that information. If a code identifies several works, the Dedicator authorises its removal or alteration only to the extent the Dedicator may do so for all of them.

一つのカタログ番号が自作プログラムと他社の音声をまとめて示す。献呈者が番号を付けても、他社の情報を消す権限まで推定しない。

同じ形式の番号が自作プログラムだけを指し、献呈者に全ての権限があるなら従来の許しを残す。

**採用した場合の不利益**　分離不能の識別子を持つ受領者には、どこまで変更できるか調べる費用が増える。§6.1 と重なる可能性もある。

§5.2 の許可と不行使の約束を別に読む。第三者の権利があるとの推定や、識別子の保存義務は設けない。

作成者　OpenAI Codex (ChatGPT) · AI-generated。独立の法的審査・採決は未実施。
