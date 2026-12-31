# 資料集から抽出した原作の再利用に資料集全体の再配布まで含むかを区切る

ACD 1.8 の検討用。未採決・未適用。OpenAI Codex (ChatGPT) · AI-generated。

## 1. 資料集から抽出した原作の再利用に資料集全体の再配布まで含むかを区切る —— 5.6 の案

- 前 *"against extracting or re-utilising what is the Work."* → 後 *"against extracting or re-utilising the Work from that material, including every separable part of the Work."*

**審査上の問い（OSD 2・8）**　混在するデータ集からコードの関数一つを抽出する場合、原作全体を取り出すときだけの約束と読まれれば分離部分の効用が落ちる。

**対照例**　利用者が原作由来の関数だけを取り出す場合と、資料集の独自索引も持ち出す場合を比較。前者だけを §1.2 の分離部分として説明する。

**受け手への影響と反対理由**　部分利用を強めるが、from that material が既に取り出したコピーの再利用に及ばない読みを生むと逆効果。後続利用を別に試す。

**採否の判断**　一度抽出した関数だけを再利用する場面にも届き、資料集独自の選択・配列の自由利用まで約束しないか。

## 再現

[1.8 試案 §5.6](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L355) の議題205〜220反映案で単独置換。§5.6 のみが変わり、条番号・順序は不変。語数差 +8、当該条の最長文 39 → 39 語。468u・468d の目印の新規欠落なし。接続詞の混在候補の追加は 0 件。比較元 6d39c4a4ff の当該条でも置換元が一意。法的な効力は計測対象に含めない。

この候補のファイルと参照先の草案をそれぞれ book と draft に UTF-8 で読み、.github/scripts を Python のモジュール検索先に追加する。

```python
from measure_trial_book import selected, simultaneous, word_delta, marker_losses, new_mixed
from moved_clauses import clauses
after = simultaneous(draft, selected(book, "1"))
a, b = clauses(draft), clauses(after)
assert list(a) == list(b)
assert [k for k in a if a[k] != b[k]] == ["5.6"]
assert word_delta(draft, after) == 8
print(marker_losses(draft, after), new_mixed(draft, after))
```
