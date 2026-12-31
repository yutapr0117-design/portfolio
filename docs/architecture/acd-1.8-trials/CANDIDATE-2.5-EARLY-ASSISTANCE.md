# 特許権者への強制的な協力と自分の権利行使を区別する

ACD 1.8 の検討用。未採決・未適用。OpenAI Codex (ChatGPT) · AI-generated。

## 1. 特許権者への強制的な協力と自分の権利行使を区別する —— 2.5 の案

- 前 *"Paragraph (b) does not prevent the Dedicator from assisting the owner of a claim of a patent that the Dedicator is entitled to enforce but does not own, to assert or exercise it, as required by a contract the Dedicator made before applying this Dedication, as that contract stood when the Dedicator applied this Dedication;"* → 後 *"If the Dedicator is entitled to enforce but does not own a patent claim, paragraph (b) does not prevent assistance to its owner in asserting or exercising it to the extent required by a contract the Dedicator made before applying this Dedication, as that contract stood when this Dedication was applied;"*

**審査上の問い（基準4・B7）**　§2.5(b) 末尾の二つの as が、他人を補助することと請求項の行使権限の双方に掛かって見える。

**対照例**　権利者を補助するために既存契約が要求する証言と、自分の名での任意の提訴を対照する。条件を先に置き、例外の動詞を援助に限る。

**受け手への影響と反対理由**　受け手には例外の境界が明確になる一方、適用者が複数なら受動態の時点が揺れる。§1.12 で決まらなければ主語を戻す。

**採否の判断**　契約締結後かつ献呈前に条件を更新した場合も、各献呈者の適用時の契約だけで結論が出るか。

## 再現

[1.8 試案 §2.5](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L190) の議題205〜220反映案で単独置換。§2.5 のみが変わり、条番号・順序は不変。語数差 -4、当該条の最長文 80 → 80 語。468u・468d の目印の新規欠落なし。接続詞の混在候補の追加は 0 件。比較元 6d39c4a4ff の当該条でも置換元が一意。法的な効力は計測対象に含めない。

この候補のファイルと参照先の草案をそれぞれ book と draft に UTF-8 で読み、.github/scripts を Python のモジュール検索先に追加する。

```python
from measure_trial_book import selected, simultaneous, word_delta, marker_losses, new_mixed
from moved_clauses import clauses
after = simultaneous(draft, selected(book, "1"))
a, b = clauses(draft), clauses(after)
assert list(a) == list(b)
assert [k for k in a if a[k] != b[k]] == ["2.5"]
assert word_delta(draft, after) == -4
print(marker_losses(draft, after), new_mixed(draft, after))
```
