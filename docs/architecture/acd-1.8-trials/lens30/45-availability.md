# 提供継続の免除と実際の配布時の表示を分ける

作成者 OpenAI Codex（ChatGPT） · AI-generated

ACD-1.8 の審議用。未採択で、法的レビューを受けていない。現行の許諾や提出対象を変更しない。

## 公開停止後に別の媒体で再提供するとき既知の除外表示を省けるか

§8.1 は公開を続ける義務を否定する。サイトを閉じた献呈者が保存版を後日媒体で渡す際、管理団体や対象外素材の識別を同じ保守作業として免れるとの読みを避けたい。

[ACD-1.8 試案 §8.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L450-L459) ・ [§2.5](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L190) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L557) ・ [§7.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L401) ・ [OSI 新規基準 6・公開停止後の履行](https://opensource.org/licenses/review-process)

## 英文の差分

基準は [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の `5684b8d57c6b`。比較元の main（c2acad3ff12f）とは語列が異なる。先に上記の変更を反映した版で検討する。

空白と改行をまとめ、§8.1 の次の一箇所を置き換える。単独で 12 語から 24 語（差 +12 語）。本文は 5,169 語から 5,181 語になる。

**Before**

> The Dedicator need not maintain, support, defend or keep the Work available.

**After**

> The Dedicator need not maintain, support, defend or keep the Work available. This does not excuse identification otherwise required under Sections 2.5(a) and 10.4.

## 採否を分ける二例

1. 配布を終えたままなら識別だけのためにサーバーを再開する新たな義務は生じない。
2. 新しい対象外の投稿を組み込んで媒体版を配るなら、§10.4 がその人に課す識別の約束を公開停止だけでは免れない。

## 受け手への影響と残る問題

条文が既に求める表示だけを維持する。単純な再頒布のたびに全履歴を再調査する義務や、他人の表示漏れを直す義務は加えない。

**現状を残す場合**　義務を増やす反対解釈がある場合は、保守と新しい組込みを分けた事例を採用案内に置く。
