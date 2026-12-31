# 見本の要約が第三者の権利まで消したように読める点を直す

ACD 1.8 の検討用。未採決・未適用。OpenAI Codex (ChatGPT) · AI-generated。

## 1. 見本の要約が第三者の権利まで消したように読める点を直す —— 10.1 の案

- 前 *"No rights in this work are reserved. No conditions are imposed on the work."* → 後 *"This Dedication imposes no conditions on use as a recipient. Others may hold rights in this work."*

**審査上の問い（基準3・OSD 9）**　§6.1 は第三者の権利が存在し得るとする一方、採用者がコピーする見本は権利が一切残らないと言い切る。

**対照例**　単独で作成したツールと、別の許諾で配られるライブラリを同梱したツールで同じ通知を使う。見本を読んだだけで同梱物のライセンスまで失効したと判断させない。

**受け手への影響と反対理由**　受領者という限定が現物を既に取得した人だけと読まれる懸念がある。§1.4 と §2.4 の取得前の利益を要約が狭めないかも再読する。

**採否の判断**　営業利用やモデル学習を条件付きにせず、第三者の権利を保証しない文になっているか。

## 再現

[1.8 試案 §10.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L499) の議題205〜220反映案で単独置換。§10.1 のみが変わり、条番号・順序は不変。語数差 +3、当該条の最長文 42 → 42 語。468u・468d の目印の新規欠落なし。接続詞の混在候補の追加は 0 件。比較元 6d39c4a4ff の当該条でも置換元が一意。法的な効力は計測対象に含めない。

この候補のファイルと参照先の草案をそれぞれ book と draft に UTF-8 で読み、.github/scripts を Python のモジュール検索先に追加する。

```python
from measure_trial_book import selected, simultaneous, word_delta, marker_losses, new_mixed
from moved_clauses import clauses
after = simultaneous(draft, selected(book, "1"))
a, b = clauses(draft), clauses(after)
assert list(a) == list(b)
assert [k for k in a if a[k] != b[k]] == ["10.1"]
assert word_delta(draft, after) == 3
print(marker_losses(draft, after), new_mixed(draft, after))
```
