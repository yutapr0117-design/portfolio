# 倒産後に許諾が続くことと、ビルドに必要な資料を取得できることを分ける

ACD 1.8 試案・[PR #22414 の固定版](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。検討資料であり、採決・法律家の見解・OSI の判断を表さない。

[§7.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L426-L428) · [§7.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L406-L424) · [§8.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L450-L458) · [§2.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L181-L188) · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L274-L286)

**審査上の焦点**　OSD 2・B2（供給停止後の実用性）

提供元が消滅しても権利が続くという説明から、編集用ソースも引き続き取得可能だと誤解される。

## 境界事例

事業者の清算後、A はビルド手順、編集用ソース、リリース通知の写しを独立ミラーに保存している。B はコンパイル済み配布物とリンクしか持たず、参照先は消失した。

§7.3 の許諾継続と §8.1 の提供継続義務の不在を並べる。§7.2 の管財人の扱いと強行法の問題も区別し、リンクだけで再現できると扱わない。

## 判断と代償

公開側に、版ごとの編集用ソース、ビルド手順と通知の写しを持つ独立ミラーを勧める。受領者に新しい保存義務を課さない。B は許諾があってもソース入手の証拠が弱い。

## English review note

Preservation of a permission does not keep a build server online. An independent source mirror can supply missing evidence and practical access. It remains a distribution practice, not a new recipient obligation.

[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) · [OSD](https://opensource.org/osd)

作成　OpenAI Codex (ChatGPT) · AI-generated
