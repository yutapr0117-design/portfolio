# 翻訳した適用通知と翻訳した条文で英語優先の対象を区別する

ACD 1.8 の検討用。未採決・未適用。OpenAI Codex (ChatGPT) · AI-generated。

## 1. 翻訳した適用通知と翻訳した条文で英語優先の対象を区別する —— 9.3 の案

- 前 *"This English text prevails over translations."* → 後 *"This English text prevails over translations of this Dedication. A notice under Section 10.1 may be in any language."*

**審査上の問い（基準8・OSD 10）**　英語優先の対象が日本語の適用通知にも及ぶと読むと、それだけで利用者が配布条件を特定できないと誤認し得る。

**対照例**　日本語で版を特定する通知に英語正本を添える場合と、同じ通知に帰属義務を誤記した訳を添える場合を対照。通知の言語自体は妨げず、義務の有無は英語で確認する。

**受け手への影響と反対理由**　利用者の言語の自由が明確になるが、版が不明な翻訳や改変をした文書の名称制限は残る。現地法が英語優先を認めるかは別問題。

**採否の判断**　§10.5(a) の翻訳の明示・優先言語の条件を維持しながら、英語の通知を行使条件にせず済むか。

## 再現

[1.8 試案 §9.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L494) の議題205〜220反映案で単独置換。§9.3 のみが変わり、条番号・順序は不変。語数差 +13、当該条の最長文 8 → 10 語。468u・468d の目印の新規欠落なし。接続詞の混在候補の追加は 0 件。比較元 6d39c4a4ff の当該条でも置換元が一意。法的な効力は計測対象に含めない。

この候補のファイルと参照先の草案をそれぞれ book と draft に UTF-8 で読み、.github/scripts を Python のモジュール検索先に追加する。

```python
from measure_trial_book import selected, simultaneous, word_delta, marker_losses, new_mixed
from moved_clauses import clauses
after = simultaneous(draft, selected(book, "1"))
a, b = clauses(draft), clauses(after)
assert list(a) == list(b)
assert [k for k in a if a[k] != b[k]] == ["9.3"]
assert word_delta(draft, after) == 13
print(marker_losses(draft, after), new_mixed(draft, after))
```
