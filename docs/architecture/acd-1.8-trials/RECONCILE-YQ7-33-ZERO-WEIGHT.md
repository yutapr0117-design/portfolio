# 学習量の下限を設けなくても重みゼロの反例を自動で数えない

ACD 1.8 検討用（特徴の由来）。未採決・未適用。OpenAI Codex (ChatGPT) · AI-generated。

## 既存の二案で残る問い

反例を学習に含める説明と利用量を問わない説明を合わせると、負例として読み込んだが損失計算では無視された一行が当然に特徴の由来になると誤解され得る。

[1.8 比較元 §2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156) で [案A](https://github.com/yutapr0117-design/portfolio/pull/25242) と [案B](https://github.com/yutapr0117-design/portfolio/pull/25453) を比較した。#25242 の変更後に #25453 の元の差分が探す文字列は消える。逆順では消える。改行と前後の語を含む変更範囲の重なりを測定。意図の両立が不可能という判定ではない。

## 1. 学習量の下限を設けなくても重みゼロの反例を自動で数えない —— 2.3 の代替案

- 前 *"A feature is not learned or extracted from the Work merely because the Work was processed, or was the starting point for what was made."* → 後 *"Quantity alone neither proves nor disproves these connections. Learning may be from a counterexample. A feature is not learned or extracted from the Work merely because the Work was processed, or was the starting point for what was made."*

比較元に一度だけ当てる。既存の二案を適用した版への追記には使わない。

**対照例**　同じ一行を重みゼロにして全段階で無視した場合と、学習時はゼロでも評価結果からモデル選択を変えた場合を置く。特徴とどの処理が結び付いたかを調べる。

**代償と反証**　学習ログ提出義務を設けない。選択への影響だけで個別特徴が学習されたとまでは結論しない。

**採る条件**　ゼロや微小な量という一つの数字で結論を出さず、教示・実装・抽出・学習の経路をそれぞれ評価できること。

## 再検査

比較元に対する差は +14 語。条番号と順序を保ち、§2.3 だけが変わる。効果の目印の新規欠落 0 件、and / or 混在の新規候補 0 件。法的な効力と各案の採否は測定対象外。

下記を一時ファイルに保存し、リポジトリ直下で PYTHONPATH=.github/scripts python3 検査ファイル 比較元の草案 この冊 を実行する。比較元は cf5664b5e4。各案の変更行を条内で空白正規化した抜粋を固定しており、後から変わった案は再取得する。

~~~python
from pathlib import Path
from moved_clauses import clauses
from measure_trial_book import selected, simultaneous, word_delta, marker_losses, new_mixed
import sys
draft, book = [Path(p).read_text(encoding="utf-8") for p in sys.argv[1:]]
base = clauses(draft)
x, y = '2.3', '2.3'
old_x, new_x = 'A feature is not learned or extracted from the Work merely because the Work was processed, or was the starting point for what was made.', 'This applies throughout (b). A feature is not learned or extracted from the Work merely because the Work was processed, or was the starting point for what was made.'
old_y, new_y = '(b) as to Computational Use or a Result, where the infringing feature is one that the Work teaches or embodies, that is extracted from its content, or that is learned from its content by processing it alone or with other material, however much or little of the Work was used. A feature is not learned or extracted from the Work merely because the Work was processed, or was the starting point for what was made.', '(b) as to Computational Use or a Result, where the Work teaches or embodies the infringing feature, or the feature is extracted or learned from its content, alone or with other material, in any quantity. Learning includes learning from counterexamples. Merely processing the Work or using it as a starting point is insufficient to show extraction or learning.'
assert base[x].count(old_x) == base[y].count(old_y) == 1
assert (old_y in {**base, x: base[x].replace(old_x, new_x)}[y]) == False
assert (old_x in {**base, y: base[y].replace(old_y, new_y)}[x]) == False
after = simultaneous(draft, selected(book, "1"))
out = clauses(after)
assert list(base) == list(out)
assert [t for t in out if base[t] != out[t]] == [x]
assert word_delta(draft, after) == 14
assert sum(map(len, marker_losses(draft, after))) == 0
assert len(new_mixed(draft, after)) == 0
~~~
