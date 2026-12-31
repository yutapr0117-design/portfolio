# 虚偽表示の例外で識別情報の削除と改変を同じ基準で扱う

ACD 1.8 の検討用。未採決・未適用。OpenAI Codex (ChatGPT) · AI-generated。

## 1. 虚偽表示の例外で識別情報の削除と改変を同じ基準で扱う —— 5.2 の案

- 前 *"This excludes alterations making false representations under Section 6.3."* → 後 *"This excludes removals or alterations that make false representations under Section 6.3."*

**審査上の問い（OSD 3・4）**　直前は removal と alteration の両方だが、直後の除外は alterations しか挙げない。否定語だけを削ると作者の賛同を偽れる。

**対照例**　氏名を完全に省く場合と、非承認の表示から否定語だけを削り承認したと示す場合を対照する。§6.3 の単なる帰属省略の保護を後者に広げない。

**受け手への影響と反対理由**　意図的な切り取りへの対応は明確になるが、普通の短縮で誤解が生じた場合のリスクが増す。帰属表示の義務に変わるなら採らない。

**採否の判断**　全削除の自由を維持し、結果として具体的な虚偽の表示を作る削除だけが例外になるか。

## 再現

[1.8 試案 §5.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L306) の議題205〜220反映案で単独置換。§5.2 のみが変わり、条番号・順序は不変。語数差 +3、当該条の最長文 45 → 45 語。468u・468d の目印の新規欠落なし。接続詞の混在候補の追加は 0 件。比較元 6d39c4a4ff では同一箇所に当たらないため議題反映後に限る。法的な効力は計測対象に含めない。

この候補のファイルと参照先の草案をそれぞれ book と draft に UTF-8 で読み、.github/scripts を Python のモジュール検索先に追加する。

```python
from measure_trial_book import selected, simultaneous, word_delta, marker_losses, new_mixed
from moved_clauses import clauses
after = simultaneous(draft, selected(book, "1"))
a, b = clauses(draft), clauses(after)
assert list(a) == list(b)
assert [k for k in a if a[k] != b[k]] == ["5.2"]
assert word_delta(draft, after) == 3
print(marker_losses(draft, after), new_mixed(draft, after))
```
