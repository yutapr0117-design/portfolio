# 旧管理者が効力発生前に二度譲渡を約束したときに誰が新版を出せるか

[議題205〜220の作業枝](https://github.com/yutapr0117-design/portfolio/pull/22414) の1.8試案に対する検討材料。採決・法的レビューは未実施。

[§10.6](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L607-L609) ・ [§10.5](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L588-L605) ・ [§10.7](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L611-L616)

## 判断が分かれる場面

初代Sが1月に『4月からAに移す』とし、2月に『3月からBに移す』とした。3月にBへの移転だけが有効に成立したと仮定する。4月にAが旧名を使って新版を出す。署名日だけで holder を判定すると、Bの在任期間と新番号を発行できる人が不明確になる。

## §10.6 の候補

§10.6の after assignment 以下を差し替え、効力発生の時点にそろえる案。どちらの契約が有効かを本文で裁定する仕組みは置かない。

> after an effective assignment, the last person to whom the role was validly assigned by the person holding it immediately before that assignment took effect.

## 対照例

前提の下ではAはSの古い文書だけで§10.5(c)を使えない。Bが4月に改めてAへ有効に移せばAが管理者となる。Aでも使用済みの正式番号は再利用できない。同時に競合し優先関係が不明な場合は結論を留保する。

**費用と代案**　有効性の確認には当事者間の記録が要る。本文を維持する案では、管理者の交代記録に譲渡元、効力日、対象版を添え、争いのある間は後継版の名を確定しない。既発行の許諾の継続とは別に扱う。

## 照合する字句

- 1.8 §10.6 `the role's last assignee from the role's holder`
- 1.8 §10.5 `a new version that the Steward publishes`
- 1.8 §10.7 `They are not terms of the Work`

OpenAI Codex (ChatGPT) · AI-generated
