# 同じ人が別の部分では受領者になるときの解釈原則を役割ごとに分ける

ACD 1.8 の検討用。未採決・未適用。OpenAI Codex (ChatGPT) · AI-generated。

## 1. 同じ人が別の部分では受領者になるときの解釈原則を役割ごとに分ける —— 9.1 の案

- 前 *"nor favours anyone as Dedicator or as someone Section 7.2 binds."* → 後 *"nor favours anyone as Dedicator or as someone Section 7.2 binds. It still protects that person as recipient of another person's grant."*

**審査上の問い（基準2・OSD 5）**　自分の追加分を献呈した途端、元の作者から受けた許諾にも受け手に有利な解釈を失うのか。

**対照例**　同じ上流コードを使う二社の一社だけが自社の追加分を献呈。自社の約束は §9.1 で狭めず、上流許諾に関する読みは等しく保つ。

**受け手への影響と反対理由**　役割を整理できるが、自分も共有者である同一部分に関する争いは残る。§8 の免責には従前どおり適用しない。

**採否の判断**　どの人が与えた許諾かを固定して受領者の別の活動を替えても同じ解釈を保てるか。

## 再現

[1.8 試案 §9.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L480) の議題205〜220反映案で単独置換。§9.1 のみが変わり、条番号・順序は不変。語数差 +11、当該条の最長文 27 → 27 語。468u・468d の目印の新規欠落なし。接続詞の混在候補の追加は 0 件。比較元 6d39c4a4ff では同一箇所に当たらないため議題反映後に限る。法的な効力は計測対象に含めない。

この候補のファイルと参照先の草案をそれぞれ book と draft に UTF-8 で読み、.github/scripts を Python のモジュール検索先に追加する。

```python
from measure_trial_book import selected, simultaneous, word_delta, marker_losses, new_mixed
from moved_clauses import clauses
after = simultaneous(draft, selected(book, "1"))
a, b = clauses(draft), clauses(after)
assert list(a) == list(b)
assert [k for k in a if a[k] != b[k]] == ["9.1"]
assert word_delta(draft, after) == 11
print(marker_losses(draft, after), new_mixed(draft, after))
```
