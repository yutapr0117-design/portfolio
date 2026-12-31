# 代理人でもある権利者の留保撤回を本人の権限に限定する

ACD 1.8 の検討用。未採決・未適用。OpenAI Codex (ChatGPT) · AI-generated。

## 1. 代理人でもある権利者の留保撤回を本人の権限に限定する —— 3.1 の案

- 前 *"otherwise than solely as another person's representative, whenever made, and disclaims reliance on every Reservation in respect of the Work."* → 後 *"in its own right, whenever made. That withdrawal does not operate on another person's behalf. The Dedicator disclaims reliance on every Reservation in respect of the Work."*

**審査上の問い（OSD 6・基準3）**　二人分の権限を持つ団体が一つの留保を設定したとき、solely の否定により代理先の分まで同時に撤回する読みが生じる。

**対照例**　同じヘッダーを自社の原稿と代理管理する寄稿に付けた場合を、全て自社原稿の場合と対照。撤回の意思表示と、末尾の依拠しない約束を分離する。

**受け手への影響と反対理由**　代理権を明示して撤回できる場面まで除外すると受け手に不利。独立した代理行為の効力と §6.1 は残す。

**採否の判断**　同じ信号のうち他人の権利まで消えたとの主張を防ぎ、自社の不依拠約束を維持できるか。

## 再現

[1.8 試案 §3.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L249) の議題205〜220反映案で単独置換。§3.1 のみが変わり、条番号・順序は不変。語数差 +7、当該条の最長文 38 → 32 語。468u・468d の目印の新規欠落なし。接続詞の混在候補の追加は 0 件。比較元 6d39c4a4ff の当該条でも置換元が一意。法的な効力は計測対象に含めない。

この候補のファイルと参照先の草案をそれぞれ book と draft に UTF-8 で読み、.github/scripts を Python のモジュール検索先に追加する。

```python
from measure_trial_book import selected, simultaneous, word_delta, marker_losses, new_mixed
from moved_clauses import clauses
after = simultaneous(draft, selected(book, "1"))
a, b = clauses(draft), clauses(after)
assert list(a) == list(b)
assert [k for k in a if a[k] != b[k]] == ["3.1"]
assert word_delta(draft, after) == 7
print(marker_losses(draft, after), new_mixed(draft, after))
```
