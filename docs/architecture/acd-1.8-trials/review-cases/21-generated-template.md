# コード生成器の出力にテンプレート断片が混じる場合を二層で扱う

ACD 1.8 試案・[PR #22414 の固定版](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。検討資料であり、採決・法律家の見解・OSI の判断を表さない。

[§1.8](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L78-L82) · [§1.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L37-L39) · [§2.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L140-L152) · [§5.5](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L345-L353) · [§5.6](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L355-L366)

**審査上の焦点**　OSD 2・3・B15（ソフトウェアと出力の境界）

出力ファイル全体を Result と呼ぶだけでは、中の Work の写しが消えたようにも、出力全体が献呈されたようにも見える。

## 境界事例

生成器がテンプレートのヘッダーをそのまま挿入し、利用者のスキーマから本体を生成する。設定を一つ変えてヘッダーを出さない場合と比較する。入力スキーマは第三者のものとする。

§1.8 の除外はコピー自体に着目する。ヘッダーの権利と新しい行への権利を別々に追い、該当する編集元がテンプレートかスキーマかも区別する。

## 判断と代償

ヘッダーを単独再利用する根拠は Work の許諾に戻す。ヘッダーがない例で出力全体のライセンスや権利の有無を推定しない。生成済みの一ファイルだけで望ましいソースが提供されたという結論にも使わない。

## English review note

A generated file can carry a copied template fragment. Treat that fragment as a copy of the Work. Identify the editable template and input separately before making a source-availability claim about the generated file.

[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) · [OSD](https://opensource.org/osd)

作成　OpenAI Codex (ChatGPT) · AI-generated
