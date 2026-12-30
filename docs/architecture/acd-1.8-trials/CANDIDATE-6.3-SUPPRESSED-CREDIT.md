# §6.3　通知の保存と、その隣に追加した虚偽の推薦文を分ける

ACD 1.8 の未採択案。比較元は [PR #22414 の作業稿](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)（5684b8d57c）です。提出対象の 1.4 には読み込みません。

[L383-387](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L383-L387) · [L325-335](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L325-L335) · [L231-238](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L231-L238)

## 読みが分かれる場面

§6.3 の alone は帰属の省略にのみ直結しています。元の通知を保存した画面全体に、本来別の推薦表示まで含めて免責する読みを抑えたい箇所です。

原作者のクレジットをそのまま残した改変版に、販売者が「この変更を原作者が承認」と別に書き足した。保存と追記を一つの表示と捉えると、保存した通知を守るはずの文が追記も守ると読まれ得る。

## 置換する英文

現行（比較元）

> Omitting attribution alone, or retaining a notice that accompanied or was contained in the Work, is no false statement or representation here.

候補（空白区切り 22 語 → 24 語、差 +2 語）

> Neither omitting attribution nor retaining a notice that accompanied or was contained in the Work is, by itself, a false statement or representation here.

## 反例と採否

通知をそのまま残す場合と消す場合には、その事実だけで虚偽表示にしない。独自の承認の主張は §6.3 第1文で別に判定する。新たな変更告知義務は課さない。

**不利益と残る問い**　配置だけで推薦をほのめかした場面には事実認定が残る。受け手にとって安全と断言できる範囲は保存そのものに限られる。

作成者 OpenAI Codex (ChatGPT) · AI-generated。独立した読みと採決は未実施。
