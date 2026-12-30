# 全体の有利不利を数えず争われた行為ごとに解釈する

作成者 OpenAI Codex（ChatGPT） · AI-generated

ACD-1.8 の審議用。未採択で、法的レビューを受けていない。現行の許諾や提出対象を変更しない。

## 一方の読みで複製が、他方で改変が広い場合に more をどう比べるか

解釈 A が複製の範囲を広げる代わりに改変を狭め、解釈 B が逆なら、どちらが受け手に more を与えるかは単純に決まらない。一つの解釈の長所を数えると争点外の権利で当該行為を相殺しうる。

[ACD-1.8 試案 §9.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L480-L486) ・ [§4.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L267) ・ [§7.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L406) ・ [§5.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L300) ・ [OSI 新規基準 3・解釈順序](https://opensource.org/licenses/review-process)

## 英文の差分

基準は [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の `5684b8d57c6b`。比較元の main（c2acad3ff12f）とは語列が異なる。先に上記の変更を反映した版で検討する。

空白と改行をまとめ、§9.1 の次の一箇所を置き換える。単独で 7 語から 12 語（差 +5 語）。本文は 5,169 語から 5,174 語になる。

**Before**

> and the reading giving You more prevails.

**After**

> and the reading giving You more for the act in question prevails.

## 採否を分ける二例

1. 翻訳の可否だけが争われているときは別の大量複製で得る便益と交換しない。
2. 同じ行為でも受け手の地位と献呈者の地位が競合する場合は末文を維持し、免責の解釈にも適用しない。

## 受け手への影響と残る問題

個別の行為では有利でも、互いに矛盾する読みを同一の配布計画に寄せ集める危険がある。両立しない場合は条文自体を直す。

**現状を残す場合**　一貫した解釈を先に求めるなら、利益を比較できない実例は §9.1 に任せず各条で直接修正する。
