# 現物を受け取る前に販売を申し出た人が誰の約束に依拠できるか

[議題205〜220の作業枝](https://github.com/yutapr0117-design/portfolio/pull/22414) の1.8試案に対する検討材料。採決・法的レビューは未実施。

[§7.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L430-L433) ・ [§2.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154-L179) ・ [§2.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L181-L188) ・ [§2.5](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L190-L229)

## 判断が分かれる場面

販売会社が仕様だけを見て将来の納品を申し出る。現物も§2.3の行為で作られた物も未取得とする。§2.3は offer を列挙し、§2.4は受領前の直接許諾を規定するが、§7.4の受益者の列挙にはこの会社が見当たらない。とくに非行使の約束だけが問題になる請求を想定する。

## §7.4 の候補

§7.4に以下を追加し、現実に行った行為とその行為に関する約束に限り、受領前の依拠経路を明示する。§2.3の特許の範囲は動かさない。

> Anyone who, before receiving or obtaining anything described above, performs an act described in Section 2.3 may likewise rely, to the fullest extent the law permits, on each covenant or undertaking insofar as it concerns that act.

## 対照例

実際の申出は対象に入れ、販売を内部で検討しただけで列挙行為もない会社は増やさない。後日受領すれば元の文も適用する。許諾の範囲外の特許がこれで許諾に転じないことを§2.5(b)と対照する。

**費用と代案**　行為と約束の関連性の判断が増える。追記しない場合、直接許諾が受領前にもあることと、§7.4だけから受益者としての請求を断言できないことを回答に併記する。

## 照合する字句

- 1.8 §7.4 `Anyone receiving Covered Material or obtaining`
- 1.8 §2.3 `use, offer, sell, lend, lease`
- 1.8 §2.4 `even without that person's prior receipt or action`
- 1.8 §2.5 `whether or not the Dedicator controls it`

OpenAI Codex (ChatGPT) · AI-generated
