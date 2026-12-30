# 別々の部品表が同じ LicenseRef に異なる本文を結び付けていたらどう統合するか

ACD 1.8 試案・[PR #22414 の固定版](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。検討資料であり、採決・法律家の見解・OSI の判断を表さない。

[§10.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L499-L516) · [§10.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L518-L551) · [§1.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L35-L35) · [§10.7](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L611-L614)

**審査上の焦点**　B11・新規基準 8（本文の同一性）

§10.2 は識別子の大小文字を区別しない。別の部品表から取り込んだローカル参照を大文字小文字だけで統合すると、異なる由来の本文を同一視する危険がある。

## 境界事例

二つの部品表 A と B が同じローカル参照を持つ。A は試案の旧スナップショット、B は議題 211 後の本文を含む。対照として、内容は同じで改行コードだけが違う組も調べる。

通知をどう読むかとツールが別文書間の参照を照合する方法は別。各参照の元文書、抽出した本文の識別値、相違行を保持し、内容が割れれば人が判断する。

## 判断と代償

自動統合は対応する原文が一致すると確認できた場合に限定する。改行差と実質差を別に表示する。大小文字を受け入れる条文から外部登録や全ツールの解決成功を導かない。

## English review note

Resolve each local reference in its originating document first. Compare the actual texts before deduplication. The case rule in a notice cannot establish that separate inventories describe the same draft.

[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) · [OSD](https://opensource.org/osd) · [阻害要因の台帳](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-OSI-BOTTLENECKS.md)

作成　OpenAI Codex (ChatGPT) · AI-generated
