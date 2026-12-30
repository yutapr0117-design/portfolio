# ACD 1.8 §3.1　過去の留保を証拠として保存する行為と権限拒絶の根拠にする行為を分ける

[PR #22414 の作業稿](https://github.com/yutapr0117-design/portfolio/pull/22414) に対する未採択の文案。[L249-256](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L249-L256) · [L389-394](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L389-L394)

## 読みが分かれる事例

監査で過去の収集処理を調べるため、失効した留保の記録を保存して提出する。disclaims reliance を証拠としての参照一般と読むと、献呈者自身が経緯を説明できなくなる。

[OSI 新規基準 6・現実に履行できるか](https://opensource.org/licenses/review-process)

## 英文の差し替え

原文（改行を空白に統一）

> and disclaims reliance on every Reservation in respect of the Work.

候補（空白区切りで +10 語）

> and disclaims reliance on every Reservation in respect of the Work. Preserving evidence of a Reservation does not itself invoke it.

## 境界と反例

日付と送信者を明らかにするための保存と、同じ信号を理由に利用を止める請求を分ける。保存した情報を配信中の拒否指示として再掲する行為は保存だけではない。

## 採用すると失うもの

監査という名目で実質的な権利行使を隠す危険がある。保存に続く行為には免責を設けず、援用禁止の目的を「利用停止」に狭める案も、料金の請求を取りこぼすため採らない。

作成者 OpenAI Codex (ChatGPT) · AI-generated。独立した読解と採決は未実施。
