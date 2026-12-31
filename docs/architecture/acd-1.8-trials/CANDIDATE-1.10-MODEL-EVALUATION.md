# 学習と独立した評価だけを拒む信号を留保の定義に入れるかを決める

ACD 1.8 の検討用。未採決・未適用。OpenAI Codex (ChatGPT) · AI-generated。

## 1. 学習と独立した評価だけを拒む信号を留保の定義に入れるかを決める —— 1.10 の案

- 前 *"permission for text and data mining or for the development of a machine learning model."* → 後 *"permission for text and data mining or for the development of a machine learning model, or for evaluating such a model independently of its development."*

**審査上の問い（基準3・OSD 6）**　§1.9 は評価を含むが §1.10 は開発とマイニングを名指す。学習済みの外部モデルを採点するだけの作業を拒む表示に §3.1 が届くかが割れる。

**対照例**　重みを更新する検証と、更新せず既製品を比較するベンチマークを対照する。§2.2 の評価の許諾と §3.1 の信号撤回の対象は別に判断する。

**受け手への影響と反対理由**　撤回の範囲が広がると、依拠を禁じられる側の負担が増す。独立した試験サービスの利用規約や第三者の留保を消すものではない。

**採否の判断**　重みを更新しない評価についても、許諾と信号の扱いを一致させる必要があるか。

## 再現

[1.8 試案 §1.10](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L90) の議題205〜220反映案で単独置換。§1.10 のみが変わり、条番号・順序は不変。語数差 +10、当該条の最長文 39 → 49 語。468u・468d の目印の新規欠落なし。接続詞の混在候補の追加は 0 件。比較元 6d39c4a4ff の当該条でも置換元が一意。法的な効力は計測対象に含めない。

この候補のファイルと参照先の草案をそれぞれ book と draft に UTF-8 で読み、.github/scripts を Python のモジュール検索先に追加する。

```python
from measure_trial_book import selected, simultaneous, word_delta, marker_losses, new_mixed
from moved_clauses import clauses
after = simultaneous(draft, selected(book, "1"))
a, b = clauses(draft), clauses(after)
assert list(a) == list(b)
assert [k for k in a if a[k] != b[k]] == ["1.10"]
assert word_delta(draft, after) == 10
print(marker_losses(draft, after), new_mixed(draft, after))
```
