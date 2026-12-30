# 管理委託が自動更新された日に徴収例外は続くか

ACD 1.8 試案・[PR #22414 の固定版](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。検討資料であり、採決・法律家の見解・OSI の判断を表さない。

[§2.5](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L190-L229) · [§2.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L128-L138) · [§2.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L140-L152) · [§4.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L267-L272)

**審査上の焦点**　B9・OSD 1（集団管理と対価）

§2.5(a) は献呈前の管理委託について当初条件の継続と同意なき変更を扱う。解約可能な自動更新で旧条件が続くと、任意の再委託との境が曖昧になる。

## 境界事例

データベースの複製料を管理団体が徴収する。A は当初の自動更新条項で同額のまま延長、B は同じ日に契約を終了し同額で新規委託。C は料率を献呈者が能動的に引き上げる。

A の不作為を新規委託と扱うかを明示する。B と C は旧契約の継続という根拠が弱く、管理団体固有の権利が消えるわけでもない。

## §2.5 の局所置換案（未採決）

空白をまとめて照合する。記号 − と ＋ は本文に含めない。

```diff
- continues on the terms then agreed or as later changed without the Dedicator's agreement
+ continues on the terms then agreed, including automatic renewals on those terms, or as later changed without the Dedicator's agreement
```

5169 → 5175 語（+6）。区切り線の下を空白で区切った単独試算。

## 判断と代償

当初契約に基づく同条件の自動更新を継続扱いにする案。管理団体との解約紛争を避ける反面、受け手が徴収リスクを抱える期間が延びる。更新条件を任意に開示する方が受け手に有益なら本文は据え置く。

## English review note

Automatic renewal on unchanged original terms can prolong exposure to collective charges. A replacement agreement and an agreed price increase need separate treatment. Nothing here releases a society’s independent rights.

[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) · [OSD](https://opensource.org/osd)

作成　OpenAI Codex (ChatGPT) · AI-generated
