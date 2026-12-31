# 保守料に利用許諾の対価を混ぜた請求書を項目別に扱う

ACD 1.8 の検討用。未採決・未適用。OpenAI Codex (ChatGPT) · AI-generated。

## 1. 保守料に利用許諾の対価を混ぜた請求書を項目別に扱う —— 5.4 の案

- 前 *"in either case not for permission to use the Work;"* → 後 *"in either case only to the extent the payment is not for permission to use the Work;"*

**審査上の問い（OSD 1）**　一枚の請求書に手配作業と複製を使い続ける権利への課金を合算すると、請求全体を役務の例外に入れる読みと全部外す読みが生じる。

**対照例**　作業が終わっても引き続き使うためだけに必要な額と、保守作業を受けるときだけ必要な額を区別。一括請求と別請求の双方で確かめる。

**受け手への影響と反対理由**　許諾料を例外から外せるが、合理的な配分方法がない定額契約では判断コストが増す。価格規制や按分義務まで置かない。

**採否の判断**　請求名目だけで許諾料を正当化できず、独立した保守の対価も当然には失われないか。

## 再現

[1.8 試案 §5.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L323) の議題205〜220反映案で単独置換。§5.4 のみが変わり、条番号・順序は不変。語数差 +7、当該条の最長文 82 → 82 語。468u・468d の目印の新規欠落なし。接続詞の混在候補の追加は 0 件。比較元 6d39c4a4ff の当該条でも置換元が一意。法的な効力は計測対象に含めない。

この候補のファイルと参照先の草案をそれぞれ book と draft に UTF-8 で読み、.github/scripts を Python のモジュール検索先に追加する。

```python
from measure_trial_book import selected, simultaneous, word_delta, marker_losses, new_mixed
from moved_clauses import clauses
after = simultaneous(draft, selected(book, "1"))
a, b = clauses(draft), clauses(after)
assert list(a) == list(b)
assert [k for k in a if a[k] != b[k]] == ["5.4"]
assert word_delta(draft, after) == 7
print(marker_losses(draft, after), new_mixed(draft, after))
```
