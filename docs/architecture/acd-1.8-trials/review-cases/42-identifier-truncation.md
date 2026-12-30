# 短縮表示で ACD と別の Commons 系ライセンスを混同しないための表示順

ACD 1.8 試案・[PR #22414 の固定版](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。検討資料であり、採決・法律家の見解・OSI の判断を表さない。

[§10.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L499-L516) · [§10.5](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L588-L605) · [§1.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L35-L35) · [§6.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L378-L381)

**審査上の焦点**　B6・新規申請の固有名（識別と表示）

概要欄が名称の先頭部分だけを表示すると版と試案の区別が見えない。名前を変える判断と、利用者が実際に見る表記の改善を切り分ける。

## 境界事例

32文字しか見えない依存関係一覧に、Autonomous Commons Dedication 1.8 と同じ名前の別版を並べる。引用した旧版の識別子と解析対象も混在すると仮定する。

先頭に状態と版、次に完全名、詳細欄に省略しない通知と原文位置を残す。表示ラベルを §10.1 が認める適用通知として配布しない。

## 判断と代償

一覧の表示例は「Trial 1.8 · Autonomous Commons…」。適用中や承認済みとの誤認を避けられる。短縮名自体を新たな識別子にせず、全文表示と機械可読の値はそのまま保つ。商標調査の代わりにはならない。

## English review note

Show status and version first when the display is narrow. Preserve the full name, exact notice and source in details. An abbreviated display label is unsuitable as an application notice or evidence of approval.

[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) · [OSD](https://opensource.org/osd) · [阻害要因の台帳](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-OSI-BOTTLENECKS.md)

作成　OpenAI Codex (ChatGPT) · AI-generated
