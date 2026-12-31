# 支援技術が介在する操作で本人と介助者の許しが入れ替わらないか

ACD 1.8 試案・[PR #22414 の固定版](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。検討資料であり、採決・法律家の見解・OSI の判断を表さない。

[§1.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L48-L50) · [§2.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L181-L188) · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L274-L286) · [§1.11](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L97-L111) · [§10.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L557-L586)

**審査上の焦点**　OSD 5・10（人、代理、操作方法）

支援機器が代わりに操作するだけで、利用者が寄与通知を見たとか、操作者自身の許しが失われたとは言えない。

## 境界事例

利用者 U が単独で合成音声から操作する場合と、支援者 A が U のため同じ処理を開始する場合を比べる。次に同じ操作系からパッチを送る場合を追加する。

通常の利用は §1.4 と §2.4 で人ごとに直接評価する。投稿時だけは誰が操作者か、事前に何を示したか、誰の権限で送ったかを別に立証する。

## 判断と代償

音声・キーボードのどちらでも通常利用の許しを同じとする。受入口では同内容の読み上げを提供する案が有用。支援者の操作だけで本人の献呈を認定せず、障害の申告を求めない。

## English review note

Changing the input method does not change ordinary permissions. For a submission, evidence of authority and prior notice still matters. Neither assistance nor use of an automated interface establishes an intention to dedicate.

[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) · [OSD](https://opensource.org/osd)

作成　OpenAI Codex (ChatGPT) · AI-generated
