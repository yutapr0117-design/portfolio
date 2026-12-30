# 献呈者の指図による付帯条件の強制も約束に含める

作成者 OpenAI Codex（ChatGPT） · AI-generated

ACD-1.8 の審議用。未採択で、法的レビューを受けていない。現行の許諾や提出対象を変更しない。

## 献呈者が別の販売主体に利用制限を課させると約束を免れるか

販売店が自分で選ぶ契約と、献呈者が販売店に指示して全顧客に課す「改変禁止」が同じ画面に出る。§5.1 が imposing としか述べないため、契約の相手を替えるだけでこの約束を免れるとの疑問が残る。

[ACD-1.8 試案 §5.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L300-L305) ・ [§5.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L323) ・ [§5.5](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L345) ・ [§7.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L406) ・ [OSI 新規基準 2・迂回条件](https://opensource.org/licenses/review-process)

## 英文の差分

基準は [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の `5684b8d57c6b`。比較元の main（c2acad3ff12f）とは語列が異なる。先に上記の変更を反映した版で検討する。

空白と改行をまとめ、§5.1 の次の一箇所を置き換える。単独で 7 語から 12 語（差 +5 語）。本文は 5,169 語から 5,174 語になる。

**Before**

> the Dedicator covenants against imposing by contract

**After**

> the Dedicator covenants against imposing, or directing another to impose, by contract

## 採否を分ける二例

1. 献呈者が指定した改変禁止条項を契約代理店がその指示で課した場合は、献呈者自身の違反を検討する。
2. 独立した再配布者が独自に決めた条件まで献呈者の指図と推認しない。§4.3 による直接の許しも残る。

## 受け手への影響と残る問題

実際に指示した時点から献呈者の負担が増える。代理店自体を新しい義務者にせず、§5.4 の別払い等の除外を残す。

**現状を残す場合**　従来の imposing が間接の条件も含むなら、誰が定型契約の必須文を決めたかで分かれる例を残す。
