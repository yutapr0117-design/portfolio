# 推薦を装う行為と検証のための反証引用を分ける

作成者 OpenAI Codex（ChatGPT） · AI-generated

ACD-1.8 の審議用。未採択で、法的レビューを受けていない。現行の許諾や提出対象を変更しない。

## 虚偽の推薦文を否定する教材が同じ文を引用したときも同意が外れるか

架空の推薦文をテストデータに含む誤情報検出器がある。文字列単体では推薦に見えても、プログラムの表示はそれを明示的に否定する。§6.3 の例外が文字列に付着するなら批評や訂正まで委縮しうる。

[ACD-1.8 試案 §6.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L383-L388) ・ [§2.6](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L231) ・ [§5.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L323) ・ [§6.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L378) ・ [OSD 3・批評のための改変](https://opensource.org/osd)

## 英文の差分

基準は [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の `5684b8d57c6b`。比較元の main（c2acad3ff12f）にも置換前の語列が一度ある。

空白と改行をまとめ、§6.3 の次の一箇所を置き換える。単独で 3 語から 16 語（差 +13 語）。本文は 5,169 語から 5,182 語になる。

**Before**

> Omitting attribution alone,

**After**

> Quoting a claim to refute it does not by itself make that representation. Omitting attribution alone,

## 採否を分ける二例

1. 画面上で誤りと明示して推薦文を引用するだけでは、発言者自身が推薦を表明したと扱わない。
2. 否定部分を消して広告に転用すれば、テスト用の原文に由来するだけでは守られない。

## 受け手への影響と残る問題

引用者に有利だが、反論と称する紛らわしい広告には文脈判断が残る。第三者の文章の複製権は新たに許さない。

**現状を残す場合**　false representation に既に文脈判断があるなら、特定の引用目的を列挙せず二通りの表示を例として残す。
