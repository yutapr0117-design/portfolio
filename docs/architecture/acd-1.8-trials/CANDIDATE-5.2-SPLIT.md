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
