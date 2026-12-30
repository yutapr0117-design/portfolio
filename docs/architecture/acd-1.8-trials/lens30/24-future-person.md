# 適用後に成立した受け手の許諾開始時点を明示する

作成者 OpenAI Codex（ChatGPT） · AI-generated

ACD-1.8 の審議用。未採択で、法的レビューを受けていない。現行の許諾や提出対象を変更しない。

## 初回の適用日に存在しなかった法人が直接許諾を持つ時点はいつか

§2.4 は各人が適用時から許諾を持つとする。設立前に献呈されたコンパイラを新会社が取得する場合、存在しない法人への遡及的な許諾を前提にせず、設立後に直接の許しを説明したい。

[ACD-1.8 試案 §2.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L181-L189) ・ [§1.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L48) ・ [§1.6](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L57) ・ [§4.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L274) ・ [OSD 7・後から成立する法人](https://opensource.org/osd)

## 英文の差分

基準は [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の `5684b8d57c6b`。比較元の main（c2acad3ff12f）にも置換前の語列が一度ある。

空白と改行をまとめ、§2.4 の次の一箇所を置き換える。単独で 15 語から 24 語（差 +9 語）。本文は 5,169 語から 5,178 語になる。

**Before**

> from when the Dedicator applies this Dedication, even without that person's prior receipt or action.

**After**

> from when the Dedicator applies this Dedication or the person comes into existence, whichever is later, even without that person's prior receipt or action.

## 採否を分ける二例

1. 設立済みの親会社については、利用やダウンロードまで許諾の開始を遅らせない。
2. 後に設立された子会社は成立時に直接の地位を得る。設立前の発起人の行為は発起人について別に読む。

## 受け手への影響と残る問題

将来設立される本人の地位を明らかにする代わり、遡及的な救済を求める読みは弱くなる。法が受諾を要する場面は §4.2 に残る。

**現状を残す場合**　everyone が常に新しい受け手を含むと読めるなら、成立前の行為の主体を説明するだけで足りる。
