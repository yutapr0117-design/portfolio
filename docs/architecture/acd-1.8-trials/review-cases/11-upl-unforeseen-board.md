# UPL の一覧に載せられない将来の基板にも ACD の差が残るか

ACD 1.8 試案・[PR #22414 の固定版](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。検討資料であり、採決・法律家の見解・OSI の判断を表さない。

[§2.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154-L179) · [§1.7](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L66-L76) · [§1.8](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L78-L82) · [§6.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L370-L376)

**審査上の焦点**　B10・新規基準 7（既存の拡張許諾という反証）

UPL の Larger Works と比べるなら、単に対象を追加できるという差では弱い。公開時に型番が存在しない場合の特許請求項を一つに絞る。

## 境界事例

献呈者が制御する組合せ請求項 C は、公開済みドライバと特定の通信回路を合わせて初めて充足する。説明書にある回路に従い後発基板を設計する場合と、同じ基板を UPL の一覧に権限ある許諾者が掲載して提供する場合を比べる。

UPL の未改変ソフト単独では C を満たさないと仮定する。一覧がより広い製品群を既に特定しているなら後発というだけで除外しない。ACD でも Work 内の主題との因果を示す。

## 判断と代償

§2.3(a) の documented を裏付ける回路仕様がある場合を差の候補とする。UPL 側で対象製品群を有効に事前指定できる場合は優位を引っ込める。予想外の回路で初めて生じた侵害を ACD が常に覆うとも言えない。

## English review note

Hold the combination claim fixed. A future board can implement an already documented interface. Check the scope of any existing Larger Works entry before relying on the absence of a model number as evidence of a gap.

[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) · [OSD](https://opensource.org/osd) · [UPL 1.0](https://opensource.org/license/upl)

作成　OpenAI Codex (ChatGPT) · AI-generated
