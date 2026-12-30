# 契約上の協力先が変わる場合の援助例外を限定する

作成者 OpenAI Codex（ChatGPT） · AI-generated

ACD-1.8 の審議用。未採択で、法的レビューを受けていない。現行の許諾や提出対象を変更しない。

## 特許売却先への援助に旧権利者との契約をそのまま援用できるか

#17272 が扱った義務的協力と任意の協力の混在は固定し、協力の相手だけを変える。献呈前の契約で甲への資料提出義務があった。特許が乙に移り献呈者は非所有の行使権を保つ場合、協力条項が誰のために存在したかによって例外の範囲が変わる。

[ACD-1.8 試案 §2.5](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L190-L230) ・ [§2.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154) ・ [§8.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L460) ・ [§7.5](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L435) ・ [OSI 新規基準 2・特許権者への協力](https://opensource.org/licenses/review-process)

## 英文の差分

基準は [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の `5684b8d57c6b`。比較元の main（9b8e203b5d9b）にも置換前の語列がある。

空白をまとめ、§2.5 の一箇所を置換する。22 語から 25 語（差 +3 語）。単独で 5,169 語から 5,172 語になる。

**Before**

> as required by a contract the Dedicator made before applying this Dedication, as that contract stood when the Dedicator applied this Dedication;

**After**

> as required for that owner by a contract the Dedicator made before applying this Dedication, as that contract stood when the Dedicator applied this Dedication;

## 採否を分ける二例

1. 当初から取得者への同じ協力義務まで定めていたなら、取得者の名前が当時未確定でも例外の対象になりうる。
2. 元の約束が甲への協力に限られ、乙への協力義務は後から追加された場合、特許の取得だけで例外を広げない。

## 受け手への影響と残る問題

受け手に対する訴訟援助の範囲を絞る。契約上の地位の承継が法の効果で生じるかは条文だけでは決められない。

**現状を残す場合**　既存の as that contract stood で協力先も決まると読むなら、特許権の移転と契約上の利益の移転を別に説明する。
