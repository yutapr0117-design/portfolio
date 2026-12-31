# 欠けた方式を理由に取消可能性を主張する場合と無効を主張する場合の範囲を揃える

ACD 1.8 の検討用。未採決・未適用。OpenAI Codex (ChatGPT) · AI-generated。

## 1. 欠けた方式を理由に取消可能性を主張する場合と無効を主張する場合の範囲を揃える —— 5.3 の案

- 前 *"The Dedicator covenants not to claim this Dedication revocable or ineffective for lack of consideration or formality and, to the fullest extent the law permits, is estopped from doing so."* → 後 *"The Dedicator covenants not to claim that lack of consideration or formality makes this Dedication revocable or ineffective. To the fullest extent the law permits, the Dedicator is estopped from either claim."*

**審査上の問い（基準3・4）**　末尾の理由が ineffective だけに掛かると、他の理由による取消可能性の主張も全て封じる読みが立つ。

**対照例**　対価不足による取消しの主張と、権限のなかった第三者が通知を置いたという事実の争いを比較。約束の対象を前者に限り、禁反言の文を分ける。

**受け手への影響と反対理由**　狭い読みでは受け手が失う反論がある。方式の不足と、そもそも本人の意思表示がない場合を同列にしない。

**採否の判断**　無効と取消しの両方に同じ理由の限定が掛かり、第三者の無権限を争う余地を残せるか。

## 再現

[1.8 試案 §5.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L319) の議題205〜220反映案で単独置換。§5.3 のみが変わり、条番号・順序は不変。語数差 +2、当該条の最長文 30 → 18 語。468u・468d の目印の新規欠落なし。接続詞の混在候補の追加は 0 件。比較元 6d39c4a4ff では同一箇所に当たらないため議題反映後に限る。法的な効力は計測対象に含めない。

この候補のファイルと参照先の草案をそれぞれ book と draft に UTF-8 で読み、.github/scripts を Python のモジュール検索先に追加する。

```python
from measure_trial_book import selected, simultaneous, word_delta, marker_losses, new_mixed
from moved_clauses import clauses
after = simultaneous(draft, selected(book, "1"))
a, b = clauses(draft), clauses(after)
assert list(a) == list(b)
assert [k for k in a if a[k] != b[k]] == ["5.3"]
assert word_delta(draft, after) == 2
print(marker_losses(draft, after), new_mixed(draft, after))
```
