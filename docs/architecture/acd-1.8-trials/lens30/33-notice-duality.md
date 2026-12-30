# 権利を受けるための通知と別の役割の表示を区別する

作成者 OpenAI Codex（ChatGPT） · AI-generated

ACD-1.8 の審議用。未採択で、法的レビューを受けていない。現行の許諾や提出対象を変更しない。

## 利用者への通知不要と献呈者としての除外表示が同じ人で両立するか

同じ会社が既存部分のコピーを受け、後で自社部分を献呈する。§4.2 の inform anyone of anything を無限定の免除と読むと、§10.4 の対象外素材を示す約束を後者として負う場合にも援用されうる。

[ACD-1.8 試案 §4.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L274-L287) ・ [§2.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L181) ・ [§10.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L518) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L557) ・ [OSD 7・追加行為の不要性](https://opensource.org/osd)

## 英文の差分

基準は [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の `5684b8d57c6b`。比較元の main（c2acad3ff12f）にも置換前の語列が一度ある。

空白と改行をまとめ、§4.2 の次の一箇所を置き換える。単独で 5 語から 12 語（差 +7 語）。本文は 5,169 語から 5,176 語になる。

**Before**

> or inform anyone of anything.

**After**

> or inform anyone of anything to receive or exercise a permission here.

## 採否を分ける二例

1. その会社が既存のプログラムを受け取り再配布するために報告や登録は要らない。
2. 自社の献呈時に別条件の寄与を組み込んだ場合の識別の約束は残す。違反しても既存の利用許諾を失わせない。

## 受け手への影響と残る問題

末尾の修飾が列挙全体に及ぶ読みでも受領・行使以外の利用者義務を生まないことを §4.1 と併読する必要がある。

**現状を残す場合**　冒頭の In particular で十分なら、受領者と新たな献呈者が同じ法人になる時系列を外で説明する。
