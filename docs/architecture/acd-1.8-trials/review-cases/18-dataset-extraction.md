# 0BSD の software に同梱されない索引データの再利用を比べる

ACD 1.8 試案・[PR #22414 の固定版](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。検討資料であり、採決・法律家の見解・OSI の判断を表さない。

[§1.6](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L57-L64) · [§2.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L140-L152) · [§1.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L37-L39) · [§5.6](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L355-L366) · [§6.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L370-L376)

**審査上の焦点**　B9・新規基準 7（データベース単体での差）

プログラムの配布許可だけを比較すると、独立に公開している索引への投資を保護する別の権利が見えない。

## 境界事例

公開 API のクライアントと、別にダウンロードできる索引の二点がある。同一の提供者が両方に同じ条件を明示する。独自のデータベース権が提供者にある場合と、抽出対象の行を第三者だけが支配する場合を比べる。

0BSD の広い use/copy の読みを排除しない。対象が software に含まれるか、抽出・再利用や独自の権利を明示するかを分け、ACD でも権利者と適用範囲を先に確認する。

## 判断と代償

権利と行為の双方が明記される点を残す。索引に独自の権利が存在しない法域では差は薄く、第三者の行や API への継続アクセスはどちらの根拠にも加えない。

## English review note

Separate the client, the index and the underlying entries. ACD names a database right and acts of extraction and re-use. The text alone proves neither that such a right exists nor that the provider holds rights in the entries.

[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) · [OSD](https://opensource.org/osd) · [0BSD](https://opensource.org/license/0bsd)

作成　OpenAI Codex (ChatGPT) · AI-generated
