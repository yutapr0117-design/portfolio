# 留保を撤回しない場合と新たに留保を置く場合で救済が同じか

ACD 1.8 試案・[PR #22414 の固定版](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。検討資料であり、採決・法律家の見解・OSI の判断を表さない。

[§3.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L249-L256) · [§8.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L460-L476) · [§7.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L430-L433) · [§5.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L300-L304)

**審査上の焦点**　新規基準 2・B1（不作為と損害賠償の限定）

§3.1 には既存の留保に対する撤回の言葉と、新たな留保をしない約束が並ぶ。§8.2(c) は covenant の違反を挙げるため、両者を同じ救済と説明できない。

## 境界事例

適用前の拒否信号がキャッシュに残る場合と、D が適用後に同じ Work を名指して新しい拒否信号を置く場合を比べる。収集者の経済的損失は同額と仮定する。

撤回の法的表示とキャッシュを消す積極義務は別である。新設は不作為の約束の違反を検討できる。§8.2(c) の免責除外と、損害や因果の成立も分ける。

## 判断と代償

旧信号が残るだけで直ちに賠償を認めない。新設では差止め等と損害賠償を分けて調べる。§5.1 の独立の条件付けが判明した場合は別の根拠として記録する。

## English review note

A stale cached signal does not by itself show a new reservation. A fresh targeted signal can implicate a covenant. Removing a liability limit still leaves breach, causation, available remedies and standing to be shown.

[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) · [OSD](https://opensource.org/osd)

作成　OpenAI Codex (ChatGPT) · AI-generated
