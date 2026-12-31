# 許諾を移転した元の受領者の直接許諾を明確にする

ACD 1.8 の検討用。未採決・未適用。OpenAI Codex (ChatGPT) · AI-generated。

## 1. 許諾を移転した元の受領者の直接許諾を明確にする —— 2.4 の案

- 前 *"even without that person's prior receipt or action."* → 後 *"even without that person's prior receipt or action. Assigning a licence leaves the assignor's direct permission intact."*

**審査上の問い（OSD 7）**　transferable と直接許諾が併存する。取得者が許諾を他社に譲った後、元の取得者が自由を全て手放したように見える。

**対照例**　代理店が顧客に再許諾を与えた場合と、自分の許諾を譲渡した場合を比べる。いずれも献呈者から各人への直接の付与を独立に読む。

**受け手への影響と反対理由**　受け手の継続利用は明確になるが、独占的な譲渡価値を期待した人には不利。別途の不使用契約の成否までは扱わない。

**採否の判断**　譲渡人と譲受人が同時に利用する場合にも、独占を約束したように読めないか。

## 再現

[1.8 試案 §2.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L181) の議題205〜220反映案で単独置換。§2.4 のみが変わり、条番号・順序は不変。語数差 +9、当該条の最長文 28 → 28 語。468u・468d の目印の新規欠落なし。接続詞の混在候補の追加は 0 件。比較元 6d39c4a4ff の当該条でも置換元が一意。法的な効力は計測対象に含めない。

この候補のファイルと参照先の草案をそれぞれ book と draft に UTF-8 で読み、.github/scripts を Python のモジュール検索先に追加する。

```python
from measure_trial_book import selected, simultaneous, word_delta, marker_losses, new_mixed
from moved_clauses import clauses
after = simultaneous(draft, selected(book, "1"))
a, b = clauses(draft), clauses(after)
assert list(a) == list(b)
assert [k for k in a if a[k] != b[k]] == ["2.4"]
assert word_delta(draft, after) == 9
print(marker_losses(draft, after), new_mixed(draft, after))
```
