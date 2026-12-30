# 管理者の承継が二重に主張された日に既存の利用者へ何が残るか

ACD 1.8 試案・[PR #22414 の固定版](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。検討資料であり、採決・法律家の見解・OSI の判断を表さない。

[§10.6](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L607-L609) · [§10.7](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L611-L614) · [§10.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L553-L555) · [§2.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L181-L188) · [§7.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L406-L424)

**審査上の焦点**　B12・新規基準 1（再利用性と組織の消滅）

管理者の地位の移転と、個々の素材の権利の承継を混ぜると、管理者の争いが利用者の許しまで凍結するように読める。

## 境界事例

旧管理者 S の後継を X と Y がともに主張し、いずれも同じ次版番号で異なる文面を公開したと仮定する。利用者は争い前の本文に対する通知を保存している。

§10.6 の資格判定は次版を名乗る権限に関係する。§10.3 の既存文の適用、§2.4 の既発生の許諾と §7.2 の素材の承継を別に評価する。

## 判断と代償

旧版の文面と通知を固定して扱い、争われた次版を自動選択しない。既存の許しを管理者の再認証に従属させない一方、どちらが正当な後継かは本文の読みだけで解決できない。

## English review note

Preserve the exact earlier text and the notice identifying it. A contested succession to stewardship complicates publication of the next version. It supplies no automatic upgrade or veto over previous grants.

[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) · [OSD](https://opensource.org/osd) · [阻害要因の台帳](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-OSI-BOTTLENECKS.md)

作成　OpenAI Codex (ChatGPT) · AI-generated
