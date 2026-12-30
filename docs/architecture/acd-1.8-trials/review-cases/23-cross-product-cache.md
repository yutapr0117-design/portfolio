# 製品別キャッシュから取り出した単独モジュールの権限は変わるか

ACD 1.8 試案・[PR #22414 の固定版](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。検討資料であり、採決・法律家の見解・OSI の判断を表さない。

[§1.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L37-L39) · [§1.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L41-L46) · [§2.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L181-L188) · [§4.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L288-L291) · [§10.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L518-L551)

**審査上の焦点**　OSD 8（製品からの分離）

同じバイト列が二つの製品キャッシュに現れる場合、内容の一致だけを根拠に一方の通知を他方へ広げると、製品依存性の検証にならない。

## 境界事例

D が製品 A の可分モジュール M に有効に献呈する。製品 B の配布者が同じ M を独自形式のキャッシュに収める。対照は B が M に独自の変更 N を加えた場合。

M について D からすでに届いた許諾は A への在籍を要しない。ハッシュ一致から D の権原を証明できるわけではなく、N の権利者と通知も別途追う。

## 判断と代償

対象を M に固定して製品名と配布者だけを変える。N を含む全体の権利処理は残る。元の通知を保存するのは証拠上有用でも再配布の条件にはしない。

## English review note

Extraction from product B does not make a grant on M conditional on installing product A. Preserve the evidence linking M to the grant. Independently authored changes need a separate account of authority.

[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) · [OSD](https://opensource.org/osd)

作成　OpenAI Codex (ChatGPT) · AI-generated
