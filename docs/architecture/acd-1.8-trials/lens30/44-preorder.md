# 製造を発注した受け手の納品前の地位を示す

作成者 OpenAI Codex（ChatGPT） · AI-generated

ACD-1.8 の審議用。未採択で、法的レビューを受けていない。現行の許諾や提出対象を変更しない。

## 許諾を信頼して製造を委託した発注者が納品前に約束を援用できるか

製造委託を許す §2.3 に依拠し発注者が専用治具の費用を負担した。完成前に献呈者が異議を述べたとき、§7.4 の受領や取得をまだしていない発注者が、意図された受益者かが曖昧になる。

[ACD-1.8 試案 §7.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L430-L434) ・ [§2.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L181) ・ [§5.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L319) ・ [§7.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L401) ・ [OSD 7・利用準備中の保護](https://opensource.org/osd)

## 英文の差分

基準は [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の `5684b8d57c6b`。比較元の main（c2acad3ff12f）にも置換前の語列が一度ある。

空白と改行をまとめ、§7.4 の次の一箇所を置き換える。単独で 9 語から 14 語（差 +5 語）。本文は 5,169 語から 5,174 語になる。

**Before**

> Anyone receiving Covered Material or obtaining, directly or indirectly,

**After**

> Anyone commissioning manufacture under Section 2.3, receiving Covered Material or obtaining, directly or indirectly,

## 採否を分ける二例

1. 発注者は現物を受け取る前でも範囲内の製造を委託した事実から受益者の候補になる。
2. 価格表を見ているだけの第三者には、これだけで新たな受益者性を与えない。直接の許諾は別に扱う。

## 受け手への影響と残る問題

発注者が救済を求めやすくなる反面、献呈者が応じる相手は広がる。受益者への法的効力や損害の回復までは保証しない。

**現状を残す場合**　受領を客観的な区切りとするなら、発注者が §2.4 による許諾を既に持っていても約束の援用は別と開示する。
