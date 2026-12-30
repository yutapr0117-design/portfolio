# 訴訟後の保護を許諾と独立の不行使約束に分けて示す

作成者 OpenAI Codex（ChatGPT） · AI-generated

ACD-1.8 の審議用。未採択で、法的レビューを受けていない。現行の許諾や提出対象を変更しない。

## 利用者が訴えを起こした後も不行使の約束自体が続くと読めるか

§4.1 末文の主語は permission である。許諾を持たない行為を保護する不行使の約束が同じ存続規則に入るかは別問題。§2.5(b) が特許の支配を問わず届く場合に、相手方の提訴を理由に約束だけが停止するという読みを試す。

[ACD-1.8 試案 §4.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L267-L273) ・ [§2.5(b)](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L207-L219) ・ [§7.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L401-L404) ・ [OSI 新規基準 2・特許不行使と提訴者の地位](https://opensource.org/licenses/review-process)

## 英文の差分

基準は [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の `5684b8d57c6b`。比較元の main（9b8e203b5d9b）では語列が異なる。上記の作業版に対する案。

空白をまとめ、§4.1 の一箇所を置換する。12 語から 14 語（差 +2 語）。単独で 5,169 語から 5,171 語になる。

**Before**

> No permission given here terminates, narrows or is suspended, under this Dedication,

**After**

> No permission or covenant given here terminates, narrows or is suspended, under this Dedication,

## 採否を分ける二例

1. 特許を許諾する支配がなくても不行使の約束が届いていた場合、利用者による提訴だけでその約束を停止しない。
2. 元から §2.5(b) の対象外である請求に新しい許諾は作らず、同条の旧契約による援助の例外も消さない。

## 受け手への影響と残る問題

受け手が約束だけに依拠する場合の保護が明確になる。反面、あらゆる covenant に及ぶと一時的義務まで恒久化したと読まれかねず、対象行為や責任の範囲を広げない確認が要る。

**現状を残す場合**　§7.1 の不可撤回と §2.7 の独立性に委ねるなら、不行使を許諾と同義にして説明しない。
