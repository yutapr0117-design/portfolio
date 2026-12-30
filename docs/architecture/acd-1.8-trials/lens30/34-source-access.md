# 異なる媒体でソースとオブジェクトを別々に配れることを明示する

作成者 OpenAI Codex（ChatGPT） · AI-generated

ACD-1.8 の審議用。未採択で、法的レビューを受けていない。現行の許諾や提出対象を変更しない。

## バイナリと別の経路でソースだけを頒布する自由も再配布条項から読めるか

§2.2 は形式を列挙するが、§4.3 の配布条件の自由を読む人には、片方を別の事業者が別媒体で提供できるかが前面に出ない。特に編集用ソースを受け取った保管機関の再配布が問題になる。

[ACD-1.8 試案 §4.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L288-L292) ・ [§2.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L140) ・ [§4.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L274) ・ [§5.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L300) ・ [OSD 2・編集用ソースの別配布](https://opensource.org/osd)

## 英文の差分

基準は [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の `5684b8d57c6b`。比較元の main（c2acad3ff12f）とは語列が異なる。先に上記の変更を反映した版で検討する。

空白と改行をまとめ、§4.3 の次の一箇所を置き換える。単独で 15 語から 24 語（差 +9 語）。本文は 5,169 語から 5,178 語になる。

**Before**

> You may distribute the Work and any adaptation or collection containing it on any terms

**After**

> You may distribute the Work and any adaptation or collection containing it, including in source and object forms together or separately, on any terms

## 採否を分ける二例

1. 編集する入力ファイルを受けた保管機関はバイナリの配布元を介さず、ソースだけを再配布できる。
2. 編集用ソースが入手不能なら、形式を許す文だけでそのリリースの OSD 2 対応は示せない。生成済みの中間物だけでは足りない。

## 受け手への影響と残る問題

入手先の周知と複製費用の問題は残る。単独バイナリでも常に十分だと受け取られるリスクがある。ソフト以外の形態を列挙で排除しないかを再読する。

**現状を残す場合**　§2.2 の any form が既に広い。形式限定の反対解釈が強ければ、別配布の例を説明側に置いて文は維持する。
