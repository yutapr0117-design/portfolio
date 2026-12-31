# 支配だけを失った特許請求項の不行使約束を時系列で特定する

ACD 1.8 の検討用。未採決・未適用。作成は OpenAI Codex (ChatGPT) · AI-generated。

## 1. 支配だけを失った特許請求項の不行使約束を時系列で特定する —— 1.7 の検討

- 前 *"A Patent Claim remains one after the Dedicator ceases to own it,"* → 後 *"A Patent Claim remains one after the Dedicator ceases to own or control it,"*

**審査への影響（基準3・B7）**　定義前半は所有と支配の双方、残存を明示する後半は所有だけを挙げる。支配だけがあった当事者が許諾権限を失った後の §2.5(b) の読みに差が出る。

**対照例**　特許を一度も所有しない者が許諾権限を失い、その後に権利者の訴訟を任意に助ける。対照は最初から許諾権限も行使権限もない者。前者について既に分類された請求項を定義に残す。

**見送る理由と受け手への影響**　受け手の保護は明確になる一方、元の権限者の協力の自由が狭まり得る。旧契約上必要な協力の例外と権利者自身の地位は別に残る。

**採否を分ける問い**　支配終了後も不行使の対象が残り、支配のない時期に新たな許諾権限を創設しないか。

## 再現

[議題205〜220の反映案](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L66) で measure_trial_book の selected と simultaneous を実行。第1.7条だけが変わり、条番号と順序は不変。語数差は +2 語、当該条の最長文は 69 → 69 語。468u・468d の目印の新たな欠落は0件。接続詞の混在候補は新規0件。比較元 c2acad3ff1 には同じ置換元がない。議題反映後に限る。試案単独の字の比較で、法的効果や合議の結果を判定しない。

同じ版の [草案](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt) を使い、このファイルを `book`、草案を `draft` として文字列で読み込む。`.github/scripts` を Python の検索先に加えて実行する。

```python
from measure_trial_book import selected, simultaneous, word_delta, marker_losses, new_mixed
from moved_clauses import clauses
after = simultaneous(draft, selected(book, "1"))
a, b = clauses(draft), clauses(after)
assert list(a) == list(b)
assert [k for k in a if a[k] != b[k]] == ["1.7"]
assert word_delta(draft, after) == 2
print(marker_losses(draft, after), new_mixed(draft, after))
```
