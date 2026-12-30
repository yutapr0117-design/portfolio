# MulanPSL で移植時に外れる特許と、移植で初めて必要になる特許を分ける

ACD 1.8 試案・[PR #22414 の固定版](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。検討資料であり、採決・法律家の見解・OSI の判断を表さない。

[§2.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154-L179) · [§1.7](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L66-L76) · [§2.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L140-L152) · [§6.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L370-L376)

**審査上の焦点**　OSD 3・B10（移植の自由と特許の連続性）

著作権上の改変の許可から、移植前の特許許諾がすべて続くと推論してしまう危険がある。

## 境界事例

CPU を変える移植で、提供済みの圧縮手順 C は変えず呼出規約のみ直す。対照では移植者独自の省電力手順 D を追加する。請求項 C と D はいずれも献呈者が制御するが、D は原作と無関係とする。

MulanPSL-2.0 §2 は寄与の改変を特許許諾から外す。ACD §2.3(a) は組込み済みの C と新規の D を分ける。原寄与を無変更でラッパーだけ増やす場合は改変の前提も再確認する。

## 判断と代償

C の実装の継続を実用例とし、移植した事実だけで D まで許諾する主張を除く。比較対象の組合せ例外と別の権利根拠はなお確認を要する。

## English review note

A calling-convention port can preserve the feature that caused infringement. A newly devised power-management method requires its own causal analysis. Copyright permission to modify does not answer either patent question.

[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) · [OSD](https://opensource.org/osd) · [MulanPSL-2.0](https://opensource.org/license/mulanpsl-2-0)

作成　OpenAI Codex (ChatGPT) · AI-generated
