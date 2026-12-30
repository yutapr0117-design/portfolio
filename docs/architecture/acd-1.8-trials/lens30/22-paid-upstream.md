# 上流への支払制限を許諾によって生じる負担に結び付ける

作成者 OpenAI Codex（ChatGPT） · AI-generated

ACD-1.8 の審議用。未採択で、法的レビューを受けていない。現行の許諾や提出対象を変更しない。

## 既に支払った一括金と再許諾で初めて負う支払いの差を明示できるか

既に買い切った再許諾権と、配布のたびに料金を負う契約がある。incurring a payment が過去の取得費まで含むと読まれると、受け手は権利者が費用を払ったというだけで作品の再販売を避けかねない。

[ACD-1.8 試案 §2.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L140-L153) ・ [§1.6](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L57) ・ [§2.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L181) ・ [§2.5](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L190) ・ [OSD 1・上流への支払い](https://opensource.org/osd)

## 英文の差分

基準は [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の `5684b8d57c6b`。比較元の main（c2acad3ff12f）にも置換前の語列が一度ある。

空白と改行をまとめ、§2.2 の次の一箇所を置き換える。単独で 16 語から 19 語（差 +3 語）。本文は 5,169 語から 5,172 語になる。

**Before**

> the Dedicator may grant without breaching an obligation to, or incurring a payment to, another person.

**After**

> the Dedicator may grant without breaching an obligation to another person or thereby incurring a payment to another person.

## 採否を分ける二例

1. 再許諾の有無に関係なく支払済みで、他の制約もないなら、取得費だけでは対象から外れない。
2. 再許諾により一度だけ追加費用が発生するなら、従量課金でなくても当該部分の制限に当たる。

## 受け手への影響と残る問題

費用負担だけで利用を拒まれる範囲が狭まる。年間最低保証を超えるときだけ増額される仕組みは境界に残る。

**現状を残す場合**　incurring に既に因果が含まれるなら、既払金・許諾時定額・従量の三つを採用案内で比較する。
