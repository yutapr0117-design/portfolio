# 除外者の仮名が後で再割当てされた場合の識別方法を示す

ACD 1.8 の検討用。未採決・未適用。OpenAI Codex (ChatGPT) · AI-generated。

## 1. 除外者の仮名が後で再割当てされた場合の識別方法を示す —— 10.4 の案

- 前 *"the name, pseudonym, or other identifier under which they submitted the material."* → 後 *"the name, pseudonym, or other identifier used for that submission, with its submission reference if necessary to distinguish people."*

**審査上の問い（基準6・OSD 5）**　同じ表示名を二人が時期をずらして使うと、後の利用者名だけでは除外者を取り違える。§10.4 は匿名性を守りつつ特定可能な表示を求める。

**対照例**　仮名を再利用した二人の投稿に別の公開記録番号を付す場合と、元から識別子が一意な場合を比べる。前者だけで補助情報を添える。

**受け手への影響と反対理由**　適用者の記録負担が増し、記録自体が機微情報にもなり得る。非公開の実名や公開URLは要求せず、識別不能との表示を残す。

**採否の判断**　二つの公開済み投稿を実名なしで区別でき、単なる再配布者に掲載義務が移らないか。

## 再現

[1.8 試案 §10.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L557) の議題205〜220反映案で単独置換。§10.4 のみが変わり、条番号・順序は不変。語数差 +7、当該条の最長文 89 → 89 語。468u・468d の目印の新規欠落なし。接続詞の混在候補の追加は 0 件。比較元 6d39c4a4ff の当該条でも置換元が一意。法的な効力は計測対象に含めない。

この候補のファイルと参照先の草案をそれぞれ book と draft に UTF-8 で読み、.github/scripts を Python のモジュール検索先に追加する。

```python
from measure_trial_book import selected, simultaneous, word_delta, marker_losses, new_mixed
from moved_clauses import clauses
after = simultaneous(draft, selected(book, "1"))
a, b = clauses(draft), clauses(after)
assert list(a) == list(b)
assert [k for k in a if a[k] != b[k]] == ["10.4"]
assert word_delta(draft, after) == 7
print(marker_losses(draft, after), new_mixed(draft, after))
```
