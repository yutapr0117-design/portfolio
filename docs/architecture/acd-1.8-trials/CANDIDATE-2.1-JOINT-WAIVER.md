# 共同持分の移転を防ぐ例外が waiver にも届くかを分ける

ACD 1.8 の検討用。未採決・未適用。OpenAI Codex (ChatGPT) · AI-generated。

## 1. 共同持分の移転を防ぐ例外が waiver にも届くかを分ける —— 2.1 の案

- 前 *"The Dedicator likewise waives Covered Rights the law permits to be waived but not surrendered."* → 後 *"The Dedicator waives Covered Rights the law permits to be waived but not surrendered. The same exception applies if waiver would pass a share to another co-owner."*

**審査上の問い（基準3・B4）**　持分が他人へ移る場合の例外は surrender に掛かる。likewise だけで waiver にも同じ例外を当てるかは明示されていない。

**対照例**　本人の請求権が消滅する前提と、未参加の共有者に持分が帰属する前提を置く。後者だけを例外とし、独立した §2.2 の許諾は残す。

**受け手への影響と反対理由**　持分移転を防ぐ一方、後者の受け手は直ちに権利が消える利益を失う。この帰属が起きる法域の実証まで追加を見送る選択もある。

**採否の判断**　二つの法的効果を仮定したとき、共有者への権利集中と権利消滅のどちらを優先するか明示できるか。

## 再現

[1.8 試案 §2.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L128) の議題205〜220反映案で単独置換。§2.1 のみが変わり、条番号・順序は不変。語数差 +12、当該条の最長文 35 → 35 語。468u・468d の目印の新規欠落なし。接続詞の混在候補の追加は 0 件。比較元 6d39c4a4ff では同一箇所に当たらないため議題反映後に限る。法的な効力は計測対象に含めない。

この候補のファイルと参照先の草案をそれぞれ book と draft に UTF-8 で読み、.github/scripts を Python のモジュール検索先に追加する。

```python
from measure_trial_book import selected, simultaneous, word_delta, marker_losses, new_mixed
from moved_clauses import clauses
after = simultaneous(draft, selected(book, "1"))
a, b = clauses(draft), clauses(after)
assert list(a) == list(b)
assert [k for k in a if a[k] != b[k]] == ["2.1"]
assert word_delta(draft, after) == 12
print(marker_losses(draft, after), new_mixed(draft, after))
```
