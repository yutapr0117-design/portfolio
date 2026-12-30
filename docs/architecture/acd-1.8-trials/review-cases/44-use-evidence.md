# 同じ利用者が旧版を再配布し新版を評価した場合に採用件数を分ける

ACD 1.8 試案・[PR #22414 の固定版](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。検討資料であり、採決・法律家の見解・OSI の判断を表さない。

[§10.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L518-L551) · [§10.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L553-L555) · [§1.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L41-L46) · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L274-L286)

**審査上の焦点**　B2・新規申請の既存プロジェクト（実利用）

評価担当者による試用、他者の通知をそのまま残した再配布、自分の成果への適用が同じプロジェクトに起きると、件数に足し算すると重複する。

## 境界事例

同一の架空プロジェクトが 1.4 の依存物をミラーし、自作部分には別ライセンスを適用し、1.8 の試案で社内ビルドを試しただけとする。次に権限ある名義で自作部分へ明示的に適用する事実だけを加える。

プロジェクト、対象となる部分、版、いつの公開物か、通知の出所、利用形態の各欄を分ける。再配布の事実を捨てず、自らの採用や独立の支持と分ける。

## 判断と代償

前者で記録できるのは 1.4 の再配布と 1.8 の評価だけ。後者も適用先の版を明示して一プロジェクトと数える。実際の新規採用者には加算しない。匿名利用が観測できない以上、未確認を不使用と断定しない。

## English review note

Record redistribution, evaluation and adoption on original work separately. Count a project only once per reported category and version. No real adopter or endorsement is inferred from this hypothetical.

[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) · [OSD](https://opensource.org/osd) · [阻害要因の台帳](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-OSI-BOTTLENECKS.md)

作成　OpenAI Codex (ChatGPT) · AI-generated
