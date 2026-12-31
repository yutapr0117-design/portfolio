# 法定例外に依拠する利用まで許諾の成立判定を必要としない文にする

ACD 1.8 の検討用。未採決・未適用。OpenAI Codex (ChatGPT) · AI-generated。

## 1. 法定例外に依拠する利用まで許諾の成立判定を必要としない文にする —— 6.1 の案

- 前 *"and leaves exhaustion, statutory exceptions and statutory limitations on rights intact."* → 後 *"and leaves exhaustion, statutory exceptions and statutory limitations on rights intact whether or not the user relies on this Dedication."*

**審査上の問い（OSD 2・基準8）**　無許諾でも適法な調査を想定すると、例外を保持する文を使うために本人が You に該当しなければならないという循環が疑われる。

**対照例**　相互運用性を調べる技術者が法定例外のみを主張する場合と、同じ調査に §2.2 を援用する場合を分ける。前者に受諾の有無の判断を足さない。

**受け手への影響と反対理由**　例外の成立は各法域次第。§1.4 が許諾を行使しない人を既に含むため効果が同じなら、短い現行文を残す余地が大きい。

**採否の判断**　法定例外の要件を変更せず、利用者が許諾に依拠しないという選択を保てるか。

## 再現

[1.8 試案 §6.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L370) の議題205〜220反映案で単独置換。§6.1 のみが変わり、条番号・順序は不変。語数差 +9、当該条の最長文 24 → 33 語。468u・468d の目印の新規欠落なし。接続詞の混在候補の追加は 0 件。比較元 6d39c4a4ff の当該条でも置換元が一意。法的な効力は計測対象に含めない。

この候補のファイルと参照先の草案をそれぞれ book と draft に UTF-8 で読み、.github/scripts を Python のモジュール検索先に追加する。

```python
from measure_trial_book import selected, simultaneous, word_delta, marker_losses, new_mixed
from moved_clauses import clauses
after = simultaneous(draft, selected(book, "1"))
a, b = clauses(draft), clauses(after)
assert list(a) == list(b)
assert [k for k in a if a[k] != b[k]] == ["6.1"]
assert word_delta(draft, after) == 9
print(marker_losses(draft, after), new_mixed(draft, after))
```
