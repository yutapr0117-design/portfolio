# 受諾通知を免除する文が使用前の連絡まで求める読みを防ぐ

ACD 1.8 の検討用。未採決・未適用。OpenAI Codex (ChatGPT) · AI-generated。

## 1. 受諾通知を免除する文が使用前の連絡まで求める読みを防ぐ —— 4.2 の案

- 前 *"The Dedicator waives notice of acceptance. An act this Dedication permits may accept the offer."* → 後 *"The Dedicator waives notice of acceptance. A permitted act may accept the offer without prior communication."*

**審査上の問い（OSD 7・10）**　受諾を要する場合に、行為での受諾とそれに先立つ照会を別の手続と捉える余地がある。

**対照例**　ネットワークに接続できない工場で初めて実行する人と、事前に問い合わせてから実行する人を比較。同じ行為が両者の受諾になり得る。

**受け手への影響と反対理由**　無連絡の利用者を保護するが、行為による受諾の可否は法域次第。may を残し一律の黙示の合意と読ませない。

**採否の判断**　行為に先立つ通信を求めずに済み、単なる受領を合意の擬制に変えないか。

## 再現

[1.8 試案 §4.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L274) の議題205〜220反映案で単独置換。§4.2 のみが変わり、条番号・順序は不変。語数差 +1、当該条の最長文 33 → 33 語。468u・468d の目印の新規欠落なし。接続詞の混在候補の追加は 0 件。比較元 6d39c4a4ff の当該条でも置換元が一意。法的な効力は計測対象に含めない。

この候補のファイルと参照先の草案をそれぞれ book と draft に UTF-8 で読み、.github/scripts を Python のモジュール検索先に追加する。

```python
from measure_trial_book import selected, simultaneous, word_delta, marker_losses, new_mixed
from moved_clauses import clauses
after = simultaneous(draft, selected(book, "1"))
a, b = clauses(draft), clauses(after)
assert list(a) == list(b)
assert [k for k in a if a[k] != b[k]] == ["4.2"]
assert word_delta(draft, after) == 1
print(marker_losses(draft, after), new_mixed(draft, after))
```
