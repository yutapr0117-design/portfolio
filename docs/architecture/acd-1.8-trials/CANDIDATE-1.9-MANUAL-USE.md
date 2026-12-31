# 自動処理の後で人が行うモデルの譲渡も定義に含めるかを決める

ACD 1.8 の検討用。未採決・未適用。OpenAI Codex (ChatGPT) · AI-generated。

## 1. 自動処理の後で人が行うモデルの譲渡も定義に含めるかを決める —— 1.9 の案

- 前 *"and the making, distribution, and use of a Result."* → 後 *"and the making, distribution, and use of a Result. These last three acts need not be automated."*

**審査上の問い（基準3・B7）**　定義冒頭の automated がモデルを記録した媒体の手渡しにも掛かると、§2.3 のどの経路を示すべきかが分かれる。

**対照例**　同じ重みをネットで自動配信する場合と人が媒体を届ける場合を対照。元の処理が機械的なら引渡しの自動化を問わない。原作の紙の複写だけなら Result の要件に戻す。

**受け手への影響と反対理由**　読みによっては許諾範囲を広げる。§2.3 の transfer Covered Material だけでも届く行為と、§2.3(b) の由来がない特徴を分ける。

**採否の判断**　手渡しを含めることが §2.3 の別経路と整合し、原作から学んでいない特徴まで取り込まないか。

## 再現

[1.8 試案 §1.9](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L84) の議題205〜220反映案で単独置換。§1.9 のみが変わり、条番号・順序は不変。語数差 +8、当該条の最長文 44 → 44 語。468u・468d の目印の新規欠落なし。接続詞の混在候補の追加は 0 件。比較元 6d39c4a4ff の当該条でも置換元が一意。法的な効力は計測対象に含めない。

この候補のファイルと参照先の草案をそれぞれ book と draft に UTF-8 で読み、.github/scripts を Python のモジュール検索先に追加する。

```python
from measure_trial_book import selected, simultaneous, word_delta, marker_losses, new_mixed
from moved_clauses import clauses
after = simultaneous(draft, selected(book, "1"))
a, b = clauses(draft), clauses(after)
assert list(a) == list(b)
assert [k for k in a if a[k] != b[k]] == ["1.9"]
assert word_delta(draft, after) == 8
print(marker_losses(draft, after), new_mixed(draft, after))
```
