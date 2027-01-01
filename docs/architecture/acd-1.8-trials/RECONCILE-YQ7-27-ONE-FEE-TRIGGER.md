# 特許許諾と不行使の約束を一括するとだけ追加費用が発生する場合を切り分ける

ACD 1.8 検討用（支配の判定）。未採決・未適用。OpenAI Codex (ChatGPT) · AI-generated。

## 既存の二案で残る問い

行為の種類と追加支払の有無を分けても、束ねたときだけ課金される二つの行為を別々に無料と判定すると、同時には行えない許諾が両方成立するように見える。

[1.8 比較元 §1.7](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L67) で [案A](https://github.com/yutapr0117-design/portfolio/pull/25172) と [案B](https://github.com/yutapr0117-design/portfolio/pull/25309) を比較した。#25172 の変更後に #25309 の元の差分が探す文字列は消える。逆順では消える。改行と前後の語を含む変更範囲の重なりを測定。意図の両立が不可能という判定ではない。

## 1. 特許許諾と不行使の約束を一括するとだけ追加費用が発生する場合を切り分ける —— 1.7 の代替案

- 前 *"The Dedicator controls a claim or right if, and only if, at the time in question, the Dedicator has the right, without breaching an obligation to, or incurring a payment to, another person, to license it as Sections 2.3 and 2.4 state if it is a claim of a patent, and otherwise to make as to it the covenant in Section 2.5."* → 後 *"For each claim or right separately, the Dedicator has control if, and only if, the Dedicator can then do the relevant act without thereby breaching an obligation to another person or incurring an additional payment to one. That act is licensing a patent claim as Sections 2.3 and 2.4 state, or otherwise making the Section 2.5 covenant."*

比較元に一度だけ当てる。既存の二案を適用した版への追記には使わない。

**対照例**　単独なら無料のAとB。先にAを許諾済みなら、Bの時点で追加の支払が発生するかを改めて問う。順序を逆にした例も確認する。

**代償と反証**　同時で優先関係がないときに恣意的に順番を選ぶ根拠にはできない。不可分の負担を無視する読みなら採らない。

**採る条件**　既発生の定額費と後発の組合せ課金を区別し、同時履行できない権限を二重計上しない読みに限定すること。

## 再検査

比較元に対する差は -5 語。条番号と順序を保ち、§1.7 だけが変わる。効果の目印の新規欠落 0 件、and / or 混在の新規候補 0 件。法的な効力と各案の採否は測定対象外。

下記を一時ファイルに保存し、リポジトリ直下で PYTHONPATH=.github/scripts python3 検査ファイル 比較元の草案 この冊 を実行する。比較元は cf5664b5e4。各案の変更行を条内で空白正規化した抜粋を固定しており、後から変わった案は再取得する。

~~~python
from pathlib import Path
from moved_clauses import clauses
from measure_trial_book import selected, simultaneous, word_delta, marker_losses, new_mixed
import sys
draft, book = [Path(p).read_text(encoding="utf-8") for p in sys.argv[1:]]
base = clauses(draft)
x, y = '1.7', '1.7'
old_x, new_x = 'time. The Dedicator controls a claim or right if, and only if, at the time in question, the Dedicator has the right, without breaching an obligation to, or incurring a payment to, another person, to license it as Sections 2.3 and 2.4 state if it is a claim of a patent, and otherwise to make as to it the covenant in Section 2.5. A claim the Dedicator owns,', 'time. The Dedicator controls a claim or right if, and only if, the Dedicator has authority at the time in question to do the following without breaching an obligation to another person or incurring a payment to another person. For a patent claim the Dedicator needs the authority to license it as Sections 2.3 and 2.4 state. For any other claim or right the Dedicator needs the authority to give the Section 2.5 covenant for it. A claim the Dedicator owns,'
old_y, new_y = 'time. The Dedicator controls a claim or right if, and only if, at the time in question, the Dedicator has the right, without breaching an obligation to, or incurring a payment to, another person, to license it as Sections 2.3 and 2.4 state if it is a claim of a patent, and otherwise to make as to it the covenant in Section 2.5. A claim the Dedicator owns,', 'time. The Dedicator controls a claim or right if and only if, at the time in question, the Dedicator can, without thereby breaching an obligation to another person or incurring an additional payment to one, license the claim as Sections 2.3 and 2.4 state or, for a right other than a patent claim, make the Section 2.5 covenant. A claim the Dedicator owns,'
assert base[x].count(old_x) == base[y].count(old_y) == 1
assert (old_y in {**base, x: base[x].replace(old_x, new_x)}[y]) == False
assert (old_x in {**base, y: base[y].replace(old_y, new_y)}[x]) == False
after = simultaneous(draft, selected(book, "1"))
out = clauses(after)
assert list(base) == list(out)
assert [t for t in out if base[t] != out[t]] == [x]
assert word_delta(draft, after) == -5
assert sum(map(len, marker_losses(draft, after))) == 0
assert len(new_mixed(draft, after)) == 0
~~~
