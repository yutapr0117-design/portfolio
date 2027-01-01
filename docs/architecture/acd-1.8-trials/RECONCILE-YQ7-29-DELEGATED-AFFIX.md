# 投稿権限だけを持つ代理人が議論専用の指定もできるかを明らかにする

ACD 1.8 検討用（寄与と権限）。未採決・未適用。OpenAI Codex (ChatGPT) · AI-generated。

## 既存の二案で残る問い

告知の受領者が自動的に全員分を議論専用へ切り替えられると、権限の限られた投稿代行者の一操作で他人の特許許諾の前提まで変わる。

[1.8 比較元 §1.11](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L98) で [案A](https://github.com/yutapr0117-design/portfolio/pull/25193) と [案B](https://github.com/yutapr0117-design/portfolio/pull/25353) を比較した。#25193 の変更後に #25353 の元の差分が探す文字列は消える。逆順では消える。改行と前後の語を含む変更範囲の重なりを測定。意図の両立が不可能という判定ではない。

## 1. 投稿権限だけを持つ代理人が議論専用の指定もできるかを明らかにする —— 1.11 の代替案

- 前 *"with a notice, shown, where the material is submitted, to the person submitting it before it is submitted, that states that material submitted for inclusion is dedicated under this Dedication and that this includes its patent licence. Material is excluded if it is marked, when sent, in the material or a record published with it, as being for discussion only,"* → 後 *"with notice to the submitter at the place of submission before submission that material submitted for inclusion is dedicated under this Dedication, including its patent licence. Material is excluded if the person authorising submission, or someone authorised to make that designation, marks it for discussion only when sent, in the material or a record published with it,"*

比較元に一度だけ当てる。既存の二案を適用した版への追記には使わない。

**対照例**　投稿代行者が同じ通知を見た二件で、議論専用と指定する権限の有無だけを変える。本人の明示的な除外は別に残す。

**代償と反証**　代理権の範囲は外から判別しにくい。受付側に本人確認という追加の許諾条件を課す読みや、元の献呈告知が省略可能になる読みは避ける。

**採る条件**　献呈と特許の告知を共に維持し、単なる送信権限と指定権限の差、各本人の個別除外の効果を説明できること。

## 再検査

比較元に対する差は -3 語。条番号と順序を保ち、§1.11 だけが変わる。効果の目印の新規欠落 0 件、and / or 混在の新規候補 0 件。法的な効力と各案の採否は測定対象外。

下記を一時ファイルに保存し、リポジトリ直下で PYTHONPATH=.github/scripts python3 検査ファイル 比較元の草案 この冊 を実行する。比較元は cf5664b5e4。各案の変更行を条内で空白正規化した抜粋を固定しており、後から変わった案は再取得する。

~~~python
from pathlib import Path
from moved_clauses import clauses
from measure_trial_book import selected, simultaneous, word_delta, marker_losses, new_mixed
import sys
draft, book = [Path(p).read_text(encoding="utf-8") for p in sys.argv[1:]]
base = clauses(draft)
x, y = '1.11', '1.11'
old_x, new_x = 'those invited to contribute, with a notice, shown, where the material is submitted, to the person submitting it before it is submitted, that states that material submitted for inclusion is dedicated under this Dedication and that this includes its patent licence. Material is excluded if it is marked, when sent, in the material or a record published with it, as being for discussion only, or is submitted to a repository or forum that puts such submissions wholly under other terms instead. A Section 5.4(d) term alone does not do so. Material that a person marks, when submitted, in the material or a record published with it, as not being a Contribution is excluded as to that person and anyone with whose authority that person marks it.', 'those invited to contribute, provided the following notice is shown to the submitter at the place of submission before submission. That notice expressly states both that material submitted for inclusion is dedicated under this Dedication and that the dedication includes its patent licence. Material is excluded if it is marked, when sent, in the material or a record published with it, as being for discussion only, or is submitted to a repository or forum that puts such submissions wholly under other terms instead. A Section 5.4(d) term alone does not do so. Material that a person marks, when submitted, in the material or a record published with it, as not being a Contribution is excluded as to that person and anyone with whose authority that person marks it.'
old_y, new_y = 'Dedication and that this includes its patent licence. Material is excluded if it is marked, when sent, in the material or a record published with it, as being for discussion only, or is submitted to a repository or forum that puts such submissions wholly under other terms instead. A Section 5.4(d) term alone does not do so. Material that a', 'Dedication and that this includes its patent licence. Material is excluded if the submitter or a person authorising the submission marks it for discussion only when sent, in the material or a record published with it, or if the receiving repository or forum puts such submissions wholly under other terms instead. A Section 5.4(d) term alone does not do so. Material that a'
assert base[x].count(old_x) == base[y].count(old_y) == 1
assert (old_y in {**base, x: base[x].replace(old_x, new_x)}[y]) == False
assert (old_x in {**base, y: base[y].replace(old_y, new_y)}[x]) == False
after = simultaneous(draft, selected(book, "1"))
out = clauses(after)
assert list(base) == list(out)
assert [t for t in out if base[t] != out[t]] == [x]
assert word_delta(draft, after) == -3
assert sum(map(len, marker_losses(draft, after))) == 0
assert len(new_mixed(draft, after)) == 0
~~~
