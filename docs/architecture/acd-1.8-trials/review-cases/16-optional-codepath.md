# 任意機能でだけ特許を実施する場合を Artistic 2.0 の Package と比べる

ACD 1.8 試案・[PR #22414 の固定版](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。検討資料であり、採決・法律家の見解・OSI の判断を表さない。

[§2.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154-L179) · [§1.7](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L66-L76) · [§1.13](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L123-L124) · [§2.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L181-L188)

**審査上の焦点**　B10・B7（実施の必然性と派生物の範囲）

Artistic 2.0 の Package は派生物も含むため、改変しただけでは ACD の特許範囲が広い根拠にならない。

## 境界事例

一つのパッケージは標準では手順 A、設定を変えると同梱の手順 B を使う。許諾者が制御する請求項は B の実行だけで充足する。B しかない派生版も比べる。

Artistic §13 の必要侵害をパッケージ全体で評価する読みと特定の版で評価する読みを分ける。ACD §2.3(a) では実際に選んだ行為と Work 内の主題の因果を見る。

## 判断と代償

選択可能な両経路が同居する場合だけを差の候補に残す。B 専用版が比較対象なら既存許諾で足りる余地が大きい。ACD の任意機能まで及ぶ解釈には献呈者側の特許調査費が伴う。

## English review note

Artistic 2.0 includes derivatives in its Package definition. Compare a dual-path build with a B-only build before invoking necessary infringement. ACD’s act-based wording matters most when the patented path is optional.

[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) · [OSD](https://opensource.org/osd) · [Artistic-2.0](https://opensource.org/license/artistic-2-0)

作成　OpenAI Codex (ChatGPT) · AI-generated
