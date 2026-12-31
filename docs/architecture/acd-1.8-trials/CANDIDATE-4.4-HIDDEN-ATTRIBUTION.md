# 引用の希望をビルド時の表示として残す条件に読み替えない

ACD 1.8 の検討用。未採決・未適用。OpenAI Codex (ChatGPT) · AI-generated。

## 1. 引用の希望をビルド時の表示として残す条件に読み替えない —— 4.4 の案

- 前 *"including for attribution or citation,"* → 後 *"including for attribution, citation or display of a credit at run time,"*

**審査上の問い（OSD 3・基準6）**　原作の起動画面にあるクレジット表示の希望が、ソースの改変後も残すべき起動条件に見える。

**対照例**　任意の起動ロゴを削る変更と、他人の認証を受けたと偽るロゴへの差替えを比較する。前者は §4.2 と整合させ、後者は §6.3 に戻す。

**受け手への影響と反対理由**　表示の任意性は明瞭になるが、例を列挙するほど例にない出力経路との区別を疑われる。however phrased を保つ。

**採否の判断**　端末での実行と画面のないバッチ処理で改変の自由が同じか。表示削除と虚偽の表示が混同されていないか。

## 再現

[1.8 試案 §4.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L293) の議題205〜220反映案で単独置換。§4.4 のみが変わり、条番号・順序は不変。語数差 +7、当該条の最長文 28 → 35 語。468u・468d の目印の新規欠落なし。接続詞の混在候補の追加は 0 件。比較元 6d39c4a4ff の当該条でも置換元が一意。法的な効力は計測対象に含めない。

この候補のファイルと参照先の草案をそれぞれ book と draft に UTF-8 で読み、.github/scripts を Python のモジュール検索先に追加する。

```python
from measure_trial_book import selected, simultaneous, word_delta, marker_losses, new_mixed
from moved_clauses import clauses
after = simultaneous(draft, selected(book, "1"))
a, b = clauses(draft), clauses(after)
assert list(a) == list(b)
assert [k for k in a if a[k] != b[k]] == ["4.4"]
assert word_delta(draft, after) == 7
print(marker_losses(draft, after), new_mixed(draft, after))
```
