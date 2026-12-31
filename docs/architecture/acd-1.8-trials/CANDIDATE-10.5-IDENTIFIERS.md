# 文書の改称時に版番号と識別子を交差して使い回す場合を判定する

ACD 1.8 の検討用。未採決・未適用。OpenAI Codex (ChatGPT) · AI-generated。

## 1. 文書の改称時に版番号と識別子を交差して使い回す場合を判定する —— 10.5 の案

- 前 *"a new version that the Steward publishes under a version number and identifier neither of which any earlier version of this text published by the Steward or a former Steward, other than a draft identified as such, has borne."* → 後 *"a new version published by the Steward with a fresh version number and a fresh identifier. Each is fresh if and only if unused for any earlier version of this text published by the current Steward or a former Steward. Disregard drafts identified as such in both tests."*

**審査上の問い（基準1・B12）**　旧版の番号と別の旧版の識別子を組み合わせると、組が新しければ十分かどうかが長い関係節に埋もれる。

**対照例**　二つの既刊版の番号と識別子を入れ替えた組、両方が新しい組、明示された草案だけが使った組を比較。第一だけを排除する。

**受け手への影響と反対理由**　判断を二つに分ける代わりに文が増える。過去版の全件記録がなければ未使用を確かめられない。明示された草案を判断から除く点は維持する。

**採否の判断**　前任の発行物も数え、明示した草案だけを外し、番号と識別子の各々が未使用であることを独立に確認できるか。

## 再現

[1.8 試案 §10.5](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L588) の議題205〜220反映案で単独置換。§10.5 のみが変わり、条番号・順序は不変。語数差 +9、当該条の最長文 54 → 37 語。468u・468d の目印の新規欠落なし。接続詞の混在候補の追加は 0 件。比較元 6d39c4a4ff では同一箇所に当たらないため議題反映後に限る。法的な効力は計測対象に含めない。

この候補のファイルと参照先の草案をそれぞれ book と draft に UTF-8 で読み、.github/scripts を Python のモジュール検索先に追加する。

```python
from measure_trial_book import selected, simultaneous, word_delta, marker_losses, new_mixed
from moved_clauses import clauses
after = simultaneous(draft, selected(book, "1"))
a, b = clauses(draft), clauses(after)
assert list(a) == list(b)
assert [k for k in a if a[k] != b[k]] == ["10.5"]
assert word_delta(draft, after) == 9
print(marker_losses(draft, after), new_mixed(draft, after))
```
