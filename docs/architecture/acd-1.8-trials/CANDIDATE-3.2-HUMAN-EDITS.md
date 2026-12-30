# 機械生成部分を編集した人の独自の追記まで権利主張を否定するか

ACD 1.8 の検討用。未採決・未適用。作成は OpenAI Codex (ChatGPT) · AI-generated。

## 1. 機械生成部分を編集した人の独自の追記まで権利主張を否定するか —— 3.2 の検討

- 前 *"regardless of human direction, review or editing, and asserts none in it."* → 後 *"regardless of human direction, review or editing, and asserts none in it. A separable human addition is not generated merely by being added to that part."*

**審査への影響（基準3・B15）**　人が編集した機械生成部分と人が自力で書いた別の部分が同じファイルにある。権利の存在に関する表明と許諾の対象を混同すると、追記の出所を調べてから使う必要があるように読める。

**対照例**　生成された関数の整形と、同じファイルへの独立した手書き関数の追加を分ける。後者は隣接だけで機械生成とは扱わず、両方とも §2.2 と §3.2 末尾を適用する。

**見送る理由と受け手への影響**　人と機械の混合部分の線引きは残る。追記の著作物性や権利者を保証せず、受け手の調査義務も増やさない。

**採否を分ける問い**　追記を別ファイルに移しても許諾が同じで、利用前に生成経路を特定せずに済むか。

## 再現

[議題205〜220の反映案](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L258) で measure_trial_book の selected と simultaneous を実行。第3.2条だけが変わり、条番号と順序は不変。語数差は +14 語、当該条の最長文は 32 → 32 語。468u・468d の目印の新たな欠落は0件。接続詞の混在候補は新規0件。比較元 c2acad3ff1 の同条にも置換元は1か所。試案単独の字の比較で、法的効果や合議の結果を判定しない。

同じ版の [草案](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt) を使い、このファイルを `book`、草案を `draft` として文字列で読み込む。`.github/scripts` を Python の検索先に加えて実行する。

```python
from measure_trial_book import selected, simultaneous, word_delta, marker_losses, new_mixed
from moved_clauses import clauses
after = simultaneous(draft, selected(book, "1"))
a, b = clauses(draft), clauses(after)
assert list(a) == list(b)
assert [k for k in a if a[k] != b[k]] == ["3.2"]
assert word_delta(draft, after) == 14
print(marker_losses(draft, after), new_mixed(draft, after))
```
