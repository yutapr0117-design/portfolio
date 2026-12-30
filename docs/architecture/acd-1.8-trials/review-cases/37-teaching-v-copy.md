# ソースのコメントだけが教える実装と無関係な実行ファイルの特許を分ける

ACD 1.8 試案・[PR #22414 の固定版](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。検討資料であり、採決・法律家の見解・OSI の判断を表さない。

[§2.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154-L179) · [§1.8](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L78-L82) · [§1.9](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L84-L88) · [§1.12](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L113-L121)

**審査上の焦点**　B7・OSD 2（教示の所在）

ソース中の設計コメントが機械処理されるとき、実行形式を得た人まで同じ教示を得たと推定すると、何を Work としたかが失われる。

## 境界事例

作者が A ではコメントを含む編集用ソース全体、B ではコメントを含まない実行ファイルだけに献呈したとする。手順 T はコメントだけに書かれコードに実装されず、同じ T を実行するモデルが作られる。

A のコメントは教示の候補である。B では同じバイナリの起源だけから、献呈されていないコメントを Work に含めない。モデルとコンパイルした複製も分ける。

## 判断と代償

実際の受領ファイルだけでなく献呈対象の範囲を先に示す。B でソースが提供されているとも、教示された特徴に関する特許許諾が常にあるとも保証しない。実装に T が含まれるなら結論を再検討する。

## English review note

A comment can teach a method that executable code never implements. Identify what was dedicated before deciding whether the teaching is in the Work. An executable-only release also needs a separate source-availability inquiry.

[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) · [OSD](https://opensource.org/osd)

作成　OpenAI Codex (ChatGPT) · AI-generated
