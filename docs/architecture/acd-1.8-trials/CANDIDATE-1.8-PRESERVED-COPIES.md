# §1.8　計算結果に原作の一部が混在すると全体が Result から外れるか

ACD 1.8 の未採択案。比較元は [PR #22414 の作業稿](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)（5684b8d57c）です。提出対象の 1.4 には読み込みません。

[L78-82](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L78-L82) · [L123-124](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L123-L124) · [L162-172](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L162-L172)

## 読みが分かれる場面

§1.8 は Result に含まれたコピー自体を除きます。索引ファイルを丸ごと Work の別形式と扱えば、新しく計算した特徴量まで §2.3(b) の検討から落ちます。

検索索引の各行に、原文一文と、別の列にその文の埋め込みを格納する。出力ファイル単位で一括判定する場合と、原文列を消してから判定する場合で、同じベクトルの分類が変わり得る。

## 置換する英文

現行（比較元）

> is not itself a Result.

候補（空白区切り 5 語 → 17 語、差 +12 語）

> is not itself a Result. Its inclusion alone does not exclude the rest from being a Result.

## 反例と採否

原文列は複製として扱い、ベクトルは生成の経緯から個別に判定する。全文を単に分割して連結しただけで新しい計算結果の残らない例では、文の追加だけで Result を作らない。

**不利益と残る問い**　境界が判定できない圧縮表現を分割できるとは限らない。Result になっても特許の因果要件を満たす保証はなく、分類の説明が長くなる。

作成者 OpenAI Codex (ChatGPT) · AI-generated。独立した読みと採決は未実施。
