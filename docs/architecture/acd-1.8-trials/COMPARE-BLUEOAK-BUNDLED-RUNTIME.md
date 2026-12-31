# ACD 1.8 と BlueOak-1.0.0　同じ出力に実行用ライブラリだけを添えると通知義務は変わるか

1.8 の申請資料を作るための比較案。提出対象の変更や採決を意味しない。例は仮定で、実際の採用例や法律家の意見ではない。

## 条件を固定する

開発者は S を用いて重み W を作る。W に S の一部が再現されていないと仮定し、S の実行ファイル R の同梱だけを変える。開発者は S の献呈者でも承継人でもない。

## どの文が結論を変えるか

- [BlueOak-1.0.0 原文](https://opensource.org/license/BlueOak-1.0.0)　Notices が見るのはソフトの一部でもその写しを受け取る人がいるか。W だけではこの事実を欠く。R があれば受領者には本文又は指定先へのリンクを届ける。違反後の取扱いは Excuse の別の問い。
- **ACD 1.8**　W が Result でも、そこに含まれる Work の写しは §1.8 により区別される。通常の受け手について §4.2 は通知の再掲を求めない。他の権利者からの条件は別に調べる。

## 反対例

同じ重みを、元のソフトの複製を含めずに渡す場合と、元の実行用ライブラリを付けて渡す場合で比較する。後者に生じる通知の手間を前者にも計上しない。

出力自体がソフトの一部を含む場合は判定をやり直す。通知条件の差から特許範囲の優劣は導けない。

## Reviewer note

Count the copy before counting the obligation. Delivering a runtime from the original software can trigger BlueOak’s notice rule where distributing weights alone would not. This comparison says nothing about which patent claims reach the weights.

[1.8 main L79–83](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L79-L83) · [1.8 main L277–280](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L280) · [#22414 L274–279](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L274-L279)

[新規基準7](https://opensource.org/licenses/review-process) · [OSD 9](https://opensource.org/osd) · 作成　OpenAI Codex（ChatGPT） · AI-generated
