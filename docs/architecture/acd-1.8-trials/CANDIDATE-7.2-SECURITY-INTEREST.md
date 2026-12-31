# 担保設定時と実行時のいずれで承継約束が及ぶかを明示する

ACD 1.8 の検討用。未採決・未適用。OpenAI Codex (ChatGPT) · AI-generated。

## 1. 担保設定時と実行時のいずれで承継約束が及ぶかを明示する —— 7.2 の案

- 前 *"is granted if that licensee or secured party is or becomes entitled to enforce it or recover for its infringement against others;"* → 後 *"is granted, with this timing rule for an exclusive licensee or secured party: that person is bound in that capacity from the first time that person is entitled to enforce the right, claim, or application or recover for its infringement against others;"*

**審査上の問い（基準3・B7）**　is or becomes を後日満たしたとき、設定時へ遡るかが不明。将来執行できるだけの担保権者と直ちに請求できる者の地位が割れる。

**対照例**　献呈後に担保が設定され、債務不履行で初めて取立権を得る場合と、初日から行使権がある場合を比較。§7.5 の献呈者の約束は設定時から別に追う。

**受け手への影響と反対理由**　適用開始を明記する反面、先に譲受人の資格で拘束されていた者が後に担保権者にもなった場合の扱いは別途点検が要る。受け手は取得前の行為を直接争う余地が減る。

**採否の判断**　無条件の譲受人を条件付きにせず、取立権取得より前の行為をどの約束で扱うか決められるか。

## 再現

[1.8 試案 §7.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L406) の議題205〜220反映案で単独置換。§7.2 のみが変わり、条番号・順序は不変。語数差 +20、当該条の最長文 60 → 75 語。468u・468d の目印の新規欠落なし。接続詞の混在候補の追加は 0 件。比較元 6d39c4a4ff の当該条でも置換元が一意。法的な効力は計測対象に含めない。

この候補のファイルと参照先の草案をそれぞれ book と draft に UTF-8 で読み、.github/scripts を Python のモジュール検索先に追加する。

```python
from measure_trial_book import selected, simultaneous, word_delta, marker_losses, new_mixed
from moved_clauses import clauses
after = simultaneous(draft, selected(book, "1"))
a, b = clauses(draft), clauses(after)
assert list(a) == list(b)
assert [k for k in a if a[k] != b[k]] == ["7.2"]
assert word_delta(draft, after) == 20
print(marker_losses(draft, after), new_mixed(draft, after))
```
