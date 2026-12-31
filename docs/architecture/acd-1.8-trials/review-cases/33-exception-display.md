# 抜粋で省いた例外を全文にある制限として発見できるか

ACD 1.8 試案・[PR #22414 の固定版](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。検討資料であり、採決・法律家の見解・OSI の判断を表さない。

[§10.5](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L588-L605) · [§10.7](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L611-L614) · [§1.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L35-L35) · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L274-L286)

**審査上の焦点**　B13・新規基準 8（文書と完全な許諾の区別）

§10.5(b) は文言を変えない抜粋を認める。しかし文の中ほどを飛ばして否定語だけを落とすと、読者は抜粋表示だけから欠落位置を識別できない。

## 境界事例

§4.2 の一文を連続して引用する場合と、途中の need not だけを無印で飛ばし、残りの語順をすべて保つ場合を比べる。

後者がそもそも leaving the words unchanged を満たさない読みを先に検討する。書式の省略記号が改変と扱われない書き方を選ぶ。

## §10.5 の局所置換案（未採決）

空白をまとめて照合する。記号 − と ＋ は本文に含めない。

```diff
- a re-encoding or excerpt identified as such and leaving the words unchanged
+ a re-encoding or excerpt identified as such, preserving the words reproduced and indicating any internal omissions
```

5169 → 5173 語（+4）。区切り線の下を空白で区切った単独試算。

## 判断と代償

資料として再配布する抜粋で内部省略を明示する案。短い引用にも作業が増えるため、まず文書作成例で省略を示す運用を推す。独立した法定の引用権に条件を足さない。

## English review note

An excerpt label alone does not locate a missing negation. Marking internal gaps would help readers reconstruct context, at a cost for short extracts. This concerns the document permission, not distribution of the Work.

[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) · [OSD](https://opensource.org/osd)

作成　OpenAI Codex (ChatGPT) · AI-generated
