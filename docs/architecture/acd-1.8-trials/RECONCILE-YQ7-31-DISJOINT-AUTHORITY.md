# 複製と翻案の再許諾権限を別々の月に得た場合に空白期間を埋めない

ACD 1.8 検討用（OSD 3）。未採決・未適用。OpenAI Codex (ChatGPT) · AI-generated。

## 既存の二案で残る問い

行為別の判定と自己参照の解消を組み合わせても、後発の権限を先行する別の行為の起算日に遡らせると、まだ与えられない改変の許しを説明してしまう。

[1.8 比較元 §2.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L142) で [案A](https://github.com/yutapr0117-design/portfolio/pull/25411) と [案B](https://github.com/yutapr0117-design/portfolio/pull/25526) を比較した。#25411 の変更後に #25526 の元の差分が探す文字列は消える。逆順では消える。改行と前後の語を含む変更範囲の重なりを測定。意図の両立が不可能という判定ではない。

## 1. 複製と翻案の再許諾権限を別々の月に得た場合に空白期間を埋めない —— 2.2 の代替案

- 前 *"As to a Covered Right the Dedicator has under a licence, Section 2.2 reaches only what, when Section 2.2 first reaches that right or at any later time, the Dedicator may grant without breaching an obligation to, or incurring a payment to, another person."* → 後 *"For each act under a licensed Covered Right, Section 2.2 grants permission from the first time at or after application when the Dedicator holds the right and can grant that permission without breaching an obligation to, or incurring a payment to, another person."*

比較元に一度だけ当てる。既存の二案を適用した版への追記には使わない。

**対照例**　1月に複製、3月に翻案の再許諾が可能になる。2月の翻案と4月の翻案を分ける。両方が3月に初めて可能となる対照も置く。

**代償と反証**　§2.4の直接許諾の一般的な起点との整合が必要。すでに生じた複製の許しの終了を定める意図はない。

**採る条件**　§2.4の継続性を保ち、同時に権限を得る場合と別月に得る場合を一つの権利の同じ開始日へ丸めないこと。

## 再検査

比較元に対する差は -1 語。条番号と順序を保ち、§2.2 だけが変わる。効果の目印の新規欠落 0 件、and / or 混在の新規候補 0 件。法的な効力と各案の採否は測定対象外。

下記を一時ファイルに保存し、リポジトリ直下で PYTHONPATH=.github/scripts python3 検査ファイル 比較元の草案 この冊 を実行する。比較元は cf5664b5e4。各案の変更行を条内で空白正規化した抜粋を固定しており、後から変わった案は再取得する。

~~~python
from pathlib import Path
from moved_clauses import clauses
from measure_trial_book import selected, simultaneous, word_delta, marker_losses, new_mixed
import sys
draft, book = [Path(p).read_text(encoding="utf-8") for p in sys.argv[1:]]
base = clauses(draft)
x, y = '2.2', '2.2'
old_x, new_x = 'Covered Right subsisted. As to a Covered Right the Dedicator has under a licence, Section 2.2 reaches only what, when Section 2.2 first reaches that right or at any later time, the Dedicator may grant without breaching an obligation to, or incurring a payment to, another person.', 'Covered Right subsisted. For a Covered Right held under a licence, Section 2.2 applies to each act to the extent the Dedicator can authorise it, when Section 2.2 first reaches the right or later, without breaching an obligation to, or incurring a payment to, another person.'
old_y, new_y = 'when Section 2.2 first reaches that right or at any later time,', 'while holding it at or after application of this Dedication,'
assert base[x].count(old_x) == base[y].count(old_y) == 1
assert (old_y in {**base, x: base[x].replace(old_x, new_x)}[y]) == False
assert (old_x in {**base, y: base[y].replace(old_y, new_y)}[x]) == False
after = simultaneous(draft, selected(book, "1"))
out = clauses(after)
assert list(base) == list(out)
assert [t for t in out if base[t] != out[t]] == [x]
assert word_delta(draft, after) == -1
assert sum(map(len, marker_losses(draft, after))) == 0
assert len(new_mixed(draft, after)) == 0
~~~
