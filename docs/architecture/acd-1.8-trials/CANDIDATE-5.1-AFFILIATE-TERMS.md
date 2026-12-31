# 委託先に指示した追加契約と独立した販売店の条件を区別する

ACD 1.8 の検討用。未採決・未適用。OpenAI Codex (ChatGPT) · AI-generated。

## 1. 委託先に指示した追加契約と独立した販売店の条件を区別する —— 5.1 の案

- 前 *"the Dedicator covenants against imposing by contract"* → 後 *"the Dedicator covenants against imposing, directly or through another acting on its instructions, by contract"*

**審査上の問い（OSD 7・基準2）**　配布元が窓口を外注し、自らなら課せない用途制限を受託者に表示させる場合、誰の制限かを特定する必要がある。

**対照例**　同じ販売会社が同じ書式を使っていても、献呈者の指示で転売を禁じた場合に §5.1 の約束を献呈者に当てる。販売会社が自発的に付けた条項には §4.3 の直接許諾を別に当てる。

**受け手への影響と反対理由**　受け手には指示関係を示す負担が残る。資本関係だけで第三者を拘束せず、既に代理を含む読みなら追加語は重複する。

**採否の判断**　窓口の外注だけで保護が消えず、販売店独自の保守契約まで献呈者の違反にしないか。

## 再現

[1.8 試案 §5.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L300) の議題205〜220反映案で単独置換。§5.1 のみが変わり、条番号・順序は不変。語数差 +8、当該条の最長文 41 → 49 語。468u・468d の目印の新規欠落なし。接続詞の混在候補の追加は 0 件。比較元 6d39c4a4ff では同一箇所に当たらないため議題反映後に限る。法的な効力は計測対象に含めない。

この候補のファイルと参照先の草案をそれぞれ book と draft に UTF-8 で読み、.github/scripts を Python のモジュール検索先に追加する。

```python
from measure_trial_book import selected, simultaneous, word_delta, marker_losses, new_mixed
from moved_clauses import clauses
after = simultaneous(draft, selected(book, "1"))
a, b = clauses(draft), clauses(after)
assert list(a) == list(b)
assert [k for k in a if a[k] != b[k]] == ["5.1"]
assert word_delta(draft, after) == 8
print(marker_losses(draft, after), new_mixed(draft, after))
```
