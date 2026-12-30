# 許しの縮小と並んで修復による義務の増加も抑える

作成者 OpenAI Codex（ChatGPT） · AI-generated

ACD-1.8 の審議用。未採択で、法的レビューを受けていない。現行の許諾や提出対象を変更しない。

## 一部無効を修復するため新しい受け手への報告義務を追加できるか

§9.2 は地域ごとの修復で許しを狭められる限度を定めるが、許しの名目的範囲を保ったまま手続義務を追加することには触れない。同じ有効性を得る二案に報告義務の有無の差があるときに効く。

[ACD-1.8 試案 §9.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L487-L493) ・ [§2.7](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L240) ・ [§4.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L267) ・ [§4.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L274) ・ [OSI 新規基準 5・一部無効時の変形](https://opensource.org/licenses/review-process)

## 英文の差分

基準は [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の `5684b8d57c6b`。比較元の main（c2acad3ff12f）にも置換前の語列が一度ある。

空白と改行をまとめ、§9.2 の次の一箇所を置き換える。単独で 9 語から 14 語（差 +5 語）。本文は 5,169 語から 5,174 語になる。

**Before**

> Reformation narrows Your permissions only as that jurisdiction requires.

**After**

> Reformation narrows Your permissions or adds to Your obligations only as that jurisdiction requires.

## 採否を分ける二例

1. 同じ目的で有効な文に修復できるなら、不要な年次報告を追加しない。
2. 地域の法が他の扱いを許さない場合はその限度を残す。修復不能なら当該地域での切離しを保つ。

## 受け手への影響と残る問題

受け手に有利でも、義務を課す修復が許されると明記したかのような反対解釈を招く。§4.1 と同時に判断し、法の効力を保証しない。

**現状を残す場合**　as little as necessary だけで双方の制約を表せるなら、開示側に義務増加の具体例を残す。
