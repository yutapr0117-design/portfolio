# Apache の反訴による終了を無関係な別製品に広げず比較する

ACD 1.8 試案・[PR #22414 の固定版](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。検討資料であり、採決・法律家の見解・OSI の判断を表さない。

[§4.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L267-L272) · [§2.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154-L179) · [§2.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L181-L188) · [§6.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L370-L376)

**審査上の焦点**　B10・新規基準 7（防御目的の反訴）

「特許を争えば Apache は終了する」という説明では、対象を限定した §3 の反証に耐えない。反訴の主張対象だけを変える。

## 境界事例

同じ被告が同じ訴訟で、A は対象 Work に組み込まれた寄与による特許侵害、B はそれと無関係な装置だけによる特許侵害を反訴する。権利の有効性に対する抗弁だけの C も置く。

Apache §3 は主張された侵害と Work または組み込まれた寄与の関係を問う。A の場合の当該 Work の特許許諾と、B・C の場合を分け、著作権許諾の終了を推論しない。

## 判断と代償

差を A に限って主張する。ACD §4.1 は訴訟を理由に許可を狭めない。権利者が相互防衛策を失う費用と、もともと §2.3 の外にある特許を明示する。

## English review note

A counterclaim about an incorporated contribution can engage Apache §3. A claim solely about an unrelated device does not establish the same trigger. ACD’s continuity matters only for a permission that exists in the first place.

[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) · [OSD](https://opensource.org/osd) · [Apache-2.0](https://opensource.org/license/apache-2-0)

作成　OpenAI Codex (ChatGPT) · AI-generated
