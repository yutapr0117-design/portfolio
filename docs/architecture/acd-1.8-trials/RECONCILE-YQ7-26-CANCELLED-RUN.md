# 実行前に中止された処理で委託先と依頼者が許諾を得る根拠を残す

ACD 1.8 検討用（OSD 5・7）。未採決・未適用。OpenAI Codex (ChatGPT) · AI-generated。

## 既存の二案で残る問い

処理前から使えるという案でも、機械が許しを保有し得ないため実行者に渡すものがないと読むと、取消済みの依頼を事前検証した人の複製の根拠が曖昧になる。

[1.8 比較元 §1.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L47) で [案A](https://github.com/yutapr0117-design/portfolio/pull/25159) と [案B](https://github.com/yutapr0117-design/portfolio/pull/25286) を比較した。#25159 の変更後に #25286 の元の差分が探す文字列は消える。逆順では消える。改行と前後の語を含む変更範囲の重なりを測定。意図の両立が不可能という判定ではない。

## 1. 実行前に中止された処理で委託先と依頼者が許諾を得る根拠を残す —— 1.4 の代替案

- 前 *"Each permission an automated system exercises extends equally to its operator and anyone it acts for."* → 後 *"Its operator and each principal have the permissions for their own acts directly, even if the system never runs or cannot hold rights. Each permission for an automated act extends equally to them."*

比較元に一度だけ当てる。既存の二案を適用した版への追記には使わない。

**対照例**　同じ入力を委託先が事前検査し、依頼者がローカルで改変する。本番処理を取り消した場合も各人の行為を§2から直接判定する。

**代償と反証**　principal が代理法上の地位を要求する読みには注意。単に便益を受ける顧客が依頼者でなくても、冒頭の every person が残る。

**採る条件**　本番処理の履歴やシステムの権利能力の立証を要せず、依頼者・運用者の異なる行為を各々の許諾に照合できること。

## 再検査

比較元に対する差は +17 語。条番号と順序を保ち、§1.4 だけが変わる。効果の目印の新規欠落 0 件、and / or 混在の新規候補 0 件。法的な効力と各案の採否は測定対象外。

下記を一時ファイルに保存し、リポジトリ直下で PYTHONPATH=.github/scripts python3 検査ファイル 比較元の草案 この冊 を実行する。比較元は cf5664b5e4。各案の変更行を条内で空白正規化した抜粋を固定しており、後から変わった案は再取得する。

~~~python
from pathlib import Path
from moved_clauses import clauses
from measure_trial_book import selected, simultaneous, word_delta, marker_losses, new_mixed
import sys
draft, book = [Path(p).read_text(encoding="utf-8") for p in sys.argv[1:]]
base = clauses(draft)
x, y = '1.4', '1.4'
old_x, new_x = 'permission given here. Each permission an automated system exercises extends equally to its operator and anyone it acts for.', 'permission given here. For each act of an automated system, its operator and anyone it acts for have the permissions given here for that act, even if the system cannot hold rights.'
old_y, new_y = '"You" means every person or automated system, whether or not exercising a permission given here. Each permission an automated system exercises extends equally to its operator and anyone it acts for.', '"You" means every person and every automated system, whether or not exercising a permission here. Each permission available to a system is equally available to its operator and to anyone on whose behalf the system acts.'
assert base[x].count(old_x) == base[y].count(old_y) == 1
assert (old_y in {**base, x: base[x].replace(old_x, new_x)}[y]) == False
assert (old_x in {**base, y: base[y].replace(old_y, new_y)}[x]) == False
after = simultaneous(draft, selected(book, "1"))
out = clauses(after)
assert list(base) == list(out)
assert [t for t in out if base[t] != out[t]] == [x]
assert word_delta(draft, after) == 17
assert sum(map(len, marker_losses(draft, after))) == 0
assert len(new_mixed(draft, after)) == 0
~~~
