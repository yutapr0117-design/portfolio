# 取り込まれた部分の同意を抽出後も保つ案を示す

作成者 OpenAI Codex（ChatGPT） · AI-generated

ACD-1.8 の審議用。未採択で、法的レビューを受けていない。現行の許諾や提出対象を変更しない。

## 同じ作者の先行作品の断片を取り出して翻訳すると人格権の同意は消えるか

著者が以前の教材の一節を新しいソフトのヘルプに組み込んだ。§2.6 末尾の only as contained は、由来の範囲を固定する意味と、ずっと同じ物の中に置く条件の両方に読める。

[ACD-1.8 試案 §2.6](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L231-L239) ・ [§1.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L37) ・ [§2.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L140) ・ [§6.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L383) ・ [OSD 3・抽出後の翻案](https://opensource.org/osd)

## 英文の差分

基準は [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の `5684b8d57c6b`。比較元の main（c2acad3ff12f）とは語列が異なる。先に上記の変更を反映した版で検討する。

空白と改行をまとめ、§2.6 の次の一箇所を置き換える。単独で 6 語から 17 語（差 +11 語）。本文は 5,169 語から 5,180 語になる。

**Before**

> only as contained in the Work.

**After**

> only to the extent incorporated in the Work, including upon subsequent extraction or adaptation of that part.

## 採否を分ける二例

1. ヘルプに入った二段落だけを取り出して翻訳する場合も、同意が置き場所だけで切れない。
2. 教材の未収録章まで転載する場合は、同じ著者の同じ教材というだけで対象に加えない。

## 受け手への影響と残る問題

翻案者には有利だが、文脈から切り離した利用への作者の異議は狭まる。虚偽の推奨表示や第三者の権利は別に扱う。

**現状を残す場合**　separable part で既に説明できる場合、原作全体への権利と断片の利用を一組の例で区別する。
