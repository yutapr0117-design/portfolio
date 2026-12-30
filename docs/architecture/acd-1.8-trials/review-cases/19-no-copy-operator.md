# MIT-0 の受領者と端末を遠隔操作するだけの技術者を比べる

ACD 1.8 試案・[PR #22414 の固定版](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。検討資料であり、採決・法律家の見解・OSI の判断を表さない。

[§1.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L48-L50) · [§2.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L181-L188) · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L274-L286) · [§5.5](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L345-L353) · [§7.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L430-L433)

**審査上の焦点**　OSD 7・B10（権利の起点）

コピーを得る人に向けた許諾と、取得前から個々人に直接届く許諾の差が実際の案件で意味を持つ条件を示す。

## 境界事例

機器所有者がソフトを受領し、別会社の技術者は通信で起動指示だけを送る。対照では診断用バイナリも受け取る。所有者の代理権に基づく操作と自己の資格での操作を区別する。

MIT-0 は受領した者の広い権限と提供先への許可も含む。所有者の許諾やそもそも許諾不要な行為で解決する場合を先に除く。ACD §2.4 の直接許諾と §7.4 の受益者の文言は異なる。

## 判断と代償

自己の資格で権利処理が必要な遠隔操作に限って直接性を利点とする。§5.5 によるサービス利用条件を上書きせず、端末へ入る権限や回線提供を含めない。

## English review note

Where the technician acts for an authorised owner, another grant may add little. Test an independently regulated act before relying on ACD’s direct grant. A licence does not supply credentials or compel a service.

[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) · [OSD](https://opensource.org/osd) · [MIT-0](https://opensource.org/license/mit-0)

作成　OpenAI Codex (ChatGPT) · AI-generated
