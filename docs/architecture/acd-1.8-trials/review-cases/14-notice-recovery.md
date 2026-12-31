# Blue Oak の通知救済で足りないのはどの配布経路か

ACD 1.8 試案・[PR #22414 の固定版](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。検討資料であり、採決・法律家の見解・OSI の判断を表さない。

[§4.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L274-L286) · [§2.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L181-L188) · [§10.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L518-L551) · [§4.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L267-L272)

**審査上の焦点**　B10・OSD 7（回復手段のある代替案）

受け手に別途承諾を求めない点を、配布者の通知漏れに救済がある場合と混同すると差を誇張する。

## 境界事例

旧端末に組み込んだ小片の配布者が、書面で通知欠落を指摘される。A は更新でリンクを全員に配り、B は可能な措置を意図的に何もせず30日を過ぎる。C は通信不能だが取れる措置を尽くす。

Blue Oak の Excuse は実行可能な対応を問題にする。C を当然の失権としない。ACD の最初の適用に通知が必要なことと再配布者の通知維持義務を区別する。

## 判断と代償

B では許諾存続に実質差がある。A で救済が働けば存続だけを根拠に新設の必要性は示せない。ACD の通知不要は来歴を知りにくくするので、初回記録を任意に残す運用を勧める。

## English review note

Compare deliberate inaction after a written warning with taking all practical steps. An unreachable device alone does not establish loss under Blue Oak. ACD removes that downstream notice dependency at a cost to traceability.

[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) · [OSD](https://opensource.org/osd) · [BlueOak-1.0.0](https://opensource.org/license/blueoak-1-0-0)

作成　OpenAI Codex (ChatGPT) · AI-generated
