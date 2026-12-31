# 一人の献呈行為の瑕疵と共同の代理権に共通する瑕疵を分ける

ACD 1.8 の検討用。未採決・未適用。OpenAI Codex (ChatGPT) · AI-generated。

## 1. 一人の献呈行為の瑕疵と共同の代理権に共通する瑕疵を分ける —— 1.3 の案

- 前 *"Failure of one Dedicator's act does not affect another's."* → 後 *"Failure of one Dedicator's act does not by itself invalidate another's act."*

**審査上の問い（基準1・OSD 9）**　独立した他人の行為への波及を防ぐ文が、一つの共通事実が複数人の適用を妨げる可能性まで消したように見える。

**対照例**　二人の作者のうち一人だけ委任した場合と、同じ代理人が二人の名を無断で使った場合を比較。後者は双方について権限を別々に調べる。

**受け手への影響と反対理由**　受け手は全体に有効な許諾と推定できない。invalidate に絞ると無効以外の不利益が及ばない保証を弱める点も残る。

**採否の判断**　片方の不成立だけでは他方を無効にせず、共通の権限欠如による各人の不成立を見落とさないか。

## 再現

[1.8 試案 §1.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L41) の議題205〜220反映案で単独置換。§1.3 のみが変わり、条番号・順序は不変。語数差 +3、当該条の最長文 16 → 16 語。468u・468d の目印の新規欠落なし。接続詞の混在候補の追加は 0 件。比較元 6d39c4a4ff の当該条でも置換元が一意。法的な効力は計測対象に含めない。

この候補のファイルと参照先の草案をそれぞれ book と draft に UTF-8 で読み、.github/scripts を Python のモジュール検索先に追加する。

```python
from measure_trial_book import selected, simultaneous, word_delta, marker_losses, new_mixed
from moved_clauses import clauses
after = simultaneous(draft, selected(book, "1"))
a, b = clauses(draft), clauses(after)
assert list(a) == list(b)
assert [k for k in a if a[k] != b[k]] == ["1.3"]
assert word_delta(draft, after) == 3
print(marker_losses(draft, after), new_mixed(draft, after))
```
