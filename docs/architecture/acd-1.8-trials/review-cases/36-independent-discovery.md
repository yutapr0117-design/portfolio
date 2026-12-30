# 同じ特徴を別の資料から学んだ場合に特許の立証をどう切るか

ACD 1.8 試案・[PR #22414 の固定版](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。検討資料であり、採決・法律家の見解・OSI の判断を表さない。

[§2.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154-L179) · [§1.8](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L78-L82) · [§1.9](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L84-L88) · [§2.5](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L190-L229)

**審査上の焦点**　B10・B15（学習と因果関係）

学習集合に Work が入っていた事実と、侵害する特徴がそこから学ばれた事実を一つにすると、§2.3(b) が事実上の包括許諾に見える。

## 境界事例

資料 W は形式を教えるが特徴 F は記載も実装もしていない。F は別資料 S だけから得たと仮定する。対照では W が F を明示的に教えるが、S も同じ F を示していたとする。

教示・実装と抽出・学習の各経路を独立に検討する。W を抜いても同じ F を得た実験は、教示自体の有無を証明しない。行為別の支配と侵害も別の前提である。

## 判断と代償

前者に W の混入だけからの許諾を認めない。後者では教示経路が残り得る。受け手に学習ログの公開義務を新設せず、証拠を持てない場合の不確実性を明示する。

## English review note

Separate teaching a feature from learning it. Removing W without changing the outcome can weaken an inference of learning, yet leave a teaching route intact. Mere presence in a corpus supplies neither route on its own.

[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) · [OSD](https://opensource.org/osd)

作成　OpenAI Codex (ChatGPT) · AI-generated
