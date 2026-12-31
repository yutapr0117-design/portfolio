# 同時公開したミラーの運営者を管理者と数える読みを排除する

ACD 1.8 の検討用。未採決・未適用。OpenAI Codex (ChatGPT) · AI-generated。

## 1. 同時公開したミラーの運営者を管理者と数える読みを排除する —— 10.6 の案

- 前 *"the first publisher of this text under its name and identifier or, after assignment, the role's last assignee from the role's holder."* → 後 *"the person responsible for first publishing this text under its name and identifier or, after assignment, the role's last assignee from the role's holder. Merely hosting or transmitting the text does not make anyone its first publisher."*

**審査上の問い（基準1・B12）**　配信基盤が発行者より早く公開状態を記録した場合に、最初の配信者が §10.5(c) の新版発行権を得たと読まれるおそれがある。

**対照例**　複数の同期ミラーに発行を指示した組織と、内容も識別子も決めず配信するだけの運営者を分ける。権限移転後の正当な承継は後半に委ねる。

**受け手への影響と反対理由**　利用者が正本を辿りやすくなる反面、共同で発行判断をした人が複数いれば first の問題は残る。記録時刻で決着させない。

**採否の判断**　配信基盤を替えただけで管理権が移らず、明示した譲渡だけで管理者を替えられるか。

## 再現

[1.8 試案 §10.6](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L607) の議題205〜220反映案で単独置換。§10.6 のみが変わり、条番号・順序は不変。語数差 +15、当該条の最長文 25 → 27 語。468u・468d の目印の新規欠落なし。接続詞の混在候補の追加は 0 件。比較元 6d39c4a4ff では同一箇所に当たらないため議題反映後に限る。法的な効力は計測対象に含めない。

この候補のファイルと参照先の草案をそれぞれ book と draft に UTF-8 で読み、.github/scripts を Python のモジュール検索先に追加する。

```python
from measure_trial_book import selected, simultaneous, word_delta, marker_losses, new_mixed
from moved_clauses import clauses
after = simultaneous(draft, selected(book, "1"))
a, b = clauses(draft), clauses(after)
assert list(a) == list(b)
assert [k for k in a if a[k] != b[k]] == ["10.6"]
assert word_delta(draft, after) == 15
print(marker_losses(draft, after), new_mixed(draft, after))
```
