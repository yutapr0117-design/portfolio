# プログラムに組み込んだライセンス表示用コードと条文を区別する

ACD 1.8 の検討用。未採決・未適用。作成は OpenAI Codex (ChatGPT) · AI-generated。

## 1. プログラムに組み込んだライセンス表示用コードと条文を区別する —— 1.2 の検討

- 前 *"including each separable part but excluding this Dedication's text."* → 後 *"including each separable part. Only the text of this Dedication as a document is excluded, not code that stores, retrieves, or displays it."*

**審査への影響（OSD 3・9）**　§10.7 は文書だけに及ぶ。生成したソースに条文を文字列として埋めると、§1.2 の除外が文字列を整形して表示する処理にまで及ぶかが見えにくい。

**対照例**　同じ About 画面のループだけを変更する例と、表示する条文の義務を削り元の名を使う例を比べる。前者は通常の改変、後者は §10.5 の文書名の問題として扱う。

**見送る理由と受け手への影響**　データと処理が一体のテンプレートでは境界が残る。既存の §10.7 だけで同じ結論なら語を増やす利益は小さい。

**採否を分ける問い**　表示関数の改変は自由で、許諾文を改変して元の名で再発行する権限までは生まれないか。

## 再現

[議題205〜220の反映案](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L37) で measure_trial_book の selected と simultaneous を実行。第1.2条だけが変わり、条番号と順序は不変。語数差は +14 語、当該条の最長文は 24 → 19 語。468u・468d の目印の新たな欠落は0件。接続詞の混在候補は新規0件。比較元 c2acad3ff1 の同条にも置換元は1か所。試案単独の字の比較で、法的効果や合議の結果を判定しない。

同じ版の [草案](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt) を使い、このファイルを `book`、草案を `draft` として文字列で読み込む。`.github/scripts` を Python の検索先に加えて実行する。

```python
from measure_trial_book import selected, simultaneous, word_delta, marker_losses, new_mixed
from moved_clauses import clauses
after = simultaneous(draft, selected(book, "1"))
a, b = clauses(draft), clauses(after)
assert list(a) == list(b)
assert [k for k in a if a[k] != b[k]] == ["1.2"]
assert word_delta(draft, after) == 14
print(marker_losses(draft, after), new_mixed(draft, after))
```
