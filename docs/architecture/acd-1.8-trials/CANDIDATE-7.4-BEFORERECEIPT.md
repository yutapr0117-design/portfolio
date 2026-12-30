# 取得を妨げられた人が取得前の約束を援用できる範囲を明記する

ACD 1.8 の検討用。未採決・未適用。作成は OpenAI Codex (ChatGPT) · AI-generated。

## 1. 取得を妨げられた人が取得前の約束を援用できる範囲を明記する —— 7.4 の検討

- 前 *"Anyone receiving Covered Material"* → 後 *"Anyone seeking to receive or receiving Covered Material"*

**審査への影響（OSD 5・7）**　§1.4 と §2.4 は取得に先立つ保護を示すが、§7.4 の受益者の文言は受領者から始まる。利用制限への同意を断って一度も受領できない人の立場が弱い。

**対照例**　同じ制限に直面した二人のうち片方だけが先にミラーからコピーを得た。取得を試みた両者を受益者に含める案を、§8.1 の提供継続義務がない場合と比べる。

**見送る理由と受け手への影響**　受け手の援用の余地が広がる一方、申出だけで全ての約束の受益者となり得る。第三者が履行を請求できるかは別問題で、提供を強制する文言もない。

**採否を分ける問い**　単に公開を取りやめる自由を維持しつつ、制限のため受領できない人にも争う余地を残す必要があるか。

## 再現

[議題205〜220の反映案](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L430) で measure_trial_book の selected と simultaneous を実行。第7.4条だけが変わり、条番号と順序は不変。語数差は +4 語、当該条の最長文は 39 → 43 語。468u・468d の目印の新たな欠落は0件。接続詞の混在候補は新規0件。比較元 c2acad3ff1 の同条にも置換元は1か所。試案単独の字の比較で、法的効果や合議の結果を判定しない。

同じ版の [草案](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt) を使い、このファイルを `book`、草案を `draft` として文字列で読み込む。`.github/scripts` を Python の検索先に加えて実行する。

```python
from measure_trial_book import selected, simultaneous, word_delta, marker_losses, new_mixed
from moved_clauses import clauses
after = simultaneous(draft, selected(book, "1"))
a, b = clauses(draft), clauses(after)
assert list(a) == list(b)
assert [k for k in a if a[k] != b[k]] == ["7.4"]
assert word_delta(draft, after) == 4
print(marker_losses(draft, after), new_mixed(draft, after))
```
