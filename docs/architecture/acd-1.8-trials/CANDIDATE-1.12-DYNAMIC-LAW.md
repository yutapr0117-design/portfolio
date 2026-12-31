# 法令参照で外部規約まで許諾条件に取り込む読みを避ける

ACD 1.8 の検討用。未採決・未適用。OpenAI Codex (ChatGPT) · AI-generated。

## 1. 法令参照で外部規約まで許諾条件に取り込む読みを避ける —— 1.12 の案

- 前 *"Laws include their amended and replacement versions."* → 後 *"References to laws include their amendments and replacements. No outside terms become part of this Dedication by that reference."*

**審査上の問い（基準8）**　§1.10 の法令への言及を動的に読むと、将来の標準規約や業界団体のルールまで許諾条件に加わると読まれ得る。

**対照例**　法改正で留保手段が増えた場合と、民間サイトが独自の手順を公表した場合を比べる。前者は法令参照の更新、後者は §1.10 の事実判断に留める。

**受け手への影響と反対理由**　本文の完結性を明示できるが、強行法規の作用を排除できると誤読されるなら不利。外部規約が別契約として有効かは判断しない。

**採否の判断**　法改正を追えるまま、参照だけで利用者の契約上の義務が増えないか。

## 再現

[1.8 試案 §1.12](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L113) の議題205〜220反映案で単独置換。§1.12 のみが変わり、条番号・順序は不変。語数差 +12、当該条の最長文 23 → 23 語。468u・468d の目印の新規欠落なし。接続詞の混在候補の追加は 0 件。比較元 6d39c4a4ff の当該条でも置換元が一意。法的な効力は計測対象に含めない。

この候補のファイルと参照先の草案をそれぞれ book と draft に UTF-8 で読み、.github/scripts を Python のモジュール検索先に追加する。

```python
from measure_trial_book import selected, simultaneous, word_delta, marker_losses, new_mixed
from moved_clauses import clauses
after = simultaneous(draft, selected(book, "1"))
a, b = clauses(draft), clauses(after)
assert list(a) == list(b)
assert [k for k in a if a[k] != b[k]] == ["1.12"]
assert word_delta(draft, after) == 12
print(marker_losses(draft, after), new_mixed(draft, after))
```
