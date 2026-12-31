# 同じビルドを再現する人に署名鍵の開示まで保証してしまわないか

ACD 1.8 試案・[PR #22414 の固定版](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。検討資料であり、採決・法律家の見解・OSI の判断を表さない。

[§2.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L140-L152) · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L274-L286) · [§5.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L306-L317) · [§8.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L450-L458)

**審査上の焦点**　OSD 2・4・10（改変ビルドと機器への導入）

改変版を作り配る権限と、特定機器に導入できることを一つの実証結果で示せない。

## 境界事例

公開された編集用ソースから同一の変更を二回ビルドする。一般機では両方動くが、実機はメーカー鍵で署名した方だけを受け付ける。メーカーが献呈者である場合と第三者である場合を分ける。

§2.2 の改変と配布、§5.2 の措置への許可、その措置がコピーに付されたか、秘密鍵を提供する義務の有無を個別に問う。

## 判断と代償

配布の許しは維持し、鍵の提供や全機種での動作は保証しない。第三者メーカーに §5.2 の権限を広げない。献呈者の措置でも実行可能性に残る不利益を公表する。

## English review note

The ability to distribute a modified build, authority concerning a measure applied to a copy and possession of a signing key are three separate facts. The licence cannot demonstrate that a particular device accepts the build.

[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) · [OSD](https://opensource.org/osd)

作成　OpenAI Codex (ChatGPT) · AI-generated
