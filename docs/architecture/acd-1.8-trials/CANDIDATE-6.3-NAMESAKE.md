# 同姓同名の人の正しい著作者表示と虚偽の帰属を分ける

ACD 1.8 の検討用。未採決・未適用。OpenAI Codex (ChatGPT) · AI-generated。

## 1. 同姓同名の人の正しい著作者表示と虚偽の帰属を分ける —— 6.3 の案

- 前 *"Omitting attribution alone, or retaining a notice"* → 後 *"A shared name alone does not identify the Dedicator. Omitting attribution alone, or retaining a notice"*

**審査上の問い（OSD 4・基準3）**　同名の改変者が自分の名で公表するとき、氏名の一致だけで §6.3 の例外が成立すれば改名を強制するように読める。

**対照例**　正しい同名者の氏名だけを示す場合と、献呈者の一意のプロフィールを添え虚偽の承認を示す場合を比較する。後者の例外は保つ。

**受け手への影響と反対理由**　元の作者は氏名単独の紛らわしさに異議を述べにくくなる。氏名権や商標権は §6.2 に残り、個別の誤認を一律に否定できない。

**採否の判断**　氏名の一致とその人の関与を偽ることを区別し、周囲の文脈による誤認も評価できるか。

## 再現

[1.8 試案 §6.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L383) の議題205〜220反映案で単独置換。§6.3 のみが変わり、条番号・順序は不変。語数差 +9、当該条の最長文 24 → 24 語。468u・468d の目印の新規欠落なし。接続詞の混在候補の追加は 0 件。比較元 6d39c4a4ff の当該条でも置換元が一意。法的な効力は計測対象に含めない。

この候補のファイルと参照先の草案をそれぞれ book と draft に UTF-8 で読み、.github/scripts を Python のモジュール検索先に追加する。

```python
from measure_trial_book import selected, simultaneous, word_delta, marker_losses, new_mixed
from moved_clauses import clauses
after = simultaneous(draft, selected(book, "1"))
a, b = clauses(draft), clauses(after)
assert list(a) == list(b)
assert [k for k in a if a[k] != b[k]] == ["6.3"]
assert word_delta(draft, after) == 9
print(marker_losses(draft, after), new_mixed(draft, after))
```
