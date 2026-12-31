# 公開ページを別条件に差し替えた後も旧版の権限を特定する

ACD 1.8 の検討用。未採決・未適用。OpenAI Codex (ChatGPT) · AI-generated。

## 1. 公開ページを別条件に差し替えた後も旧版の権限を特定する —— 7.1 の案

- 前 *"silence, delay or non-enforcement by the Dedicator"* → 後 *"replacement or removal of a notice after application, silence, delay or non-enforcement by the Dedicator"*

**審査上の問い（OSD 8・基準1）**　§10.2 は最初の適用時点で対象を決める。公開先が同じまま通知だけを替えたとき、古いコミットまで後の通知に従うと誤解し得る。

**対照例**　同じ URL で初版の通知を削除し、別条件で新規機能を加える。初版への適用成立を前提に、初版を後に得た人と新機能だけを得た人を分ける。

**受け手への影響と反対理由**　初版と当時の通知の対応を示す手間は残る。公開前の訂正を拘束せず、新機能に自動的に許諾を及ぼさない。

**採否の判断**　発効後の通知削除と公開前の差替えを区別し、初版を後で入手する人も §2.4 の直接許諾を辿れるか。

## 再現

[1.8 試案 §7.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L401) の議題205〜220反映案で単独置換。§7.1 のみが変わり、条番号・順序は不変。語数差 +8、当該条の最長文 20 → 28 語。468u・468d の目印の新規欠落なし。接続詞の混在候補の追加は 0 件。比較元 6d39c4a4ff の当該条でも置換元が一意。法的な効力は計測対象に含めない。

この候補のファイルと参照先の草案をそれぞれ book と draft に UTF-8 で読み、.github/scripts を Python のモジュール検索先に追加する。

```python
from measure_trial_book import selected, simultaneous, word_delta, marker_losses, new_mixed
from moved_clauses import clauses
after = simultaneous(draft, selected(book, "1"))
a, b = clauses(draft), clauses(after)
assert list(a) == list(b)
assert [k for k in a if a[k] != b[k]] == ["7.1"]
assert word_delta(draft, after) == 8
print(marker_losses(draft, after), new_mixed(draft, after))
```
