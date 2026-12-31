# プラグインの仕様書に名前が出るだけで他のソフトに条件が付くか

ACD 1.8 試案・[PR #22414 の固定版](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。検討資料であり、採決・法律家の見解・OSI の判断を表さない。

[§2.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154-L179) · [§4.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L267-L272) · [§4.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L288-L291) · [§5.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L300-L304) · [§6.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L370-L376)

**審査上の焦点**　OSD 9（組合せ特許と別ソフトの独立性）

§2.3(a) の documented が外部プラグインを挙げたとき、その配布条件まで ACD が決めるとの誤読を検証する。

## 境界事例

本体 W と他社製プラグイン P が同じ媒体にある。W の説明書に P との組合せが記載される場合と、同じ媒体で無関係な会計ソフト Q が隣にあるだけの場合を比べる。

組合せ特許の許諾を検討できることと、P 自身の著作権許諾を得ることは別。Q は同梱だけで §2.3(a) の因果を満たさず、P にも Q にも新しい配布条件は生まれない。

## 判断と代償

P を挙げる場合は、許諾者が支配する請求項、W の主題、相手の利用許諾の三欄に分ける。§4.3 で P の再配布まで自由と書くと他社の権利を超える。

## English review note

A documented combination can help establish the scope of a patent grant on W. It neither licenses the plug-in author’s code nor dictates terms for a neighbouring program. Mere co-packaging supplies no causal link.

[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) · [OSD](https://opensource.org/osd)

作成　OpenAI Codex (ChatGPT) · AI-generated
