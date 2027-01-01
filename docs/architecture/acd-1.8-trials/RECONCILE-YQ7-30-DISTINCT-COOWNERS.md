# 共有者の構成が異なる二つの権利で保留の解除時点を分ける

ACD 1.8 検討用（共有持分）。未採決・未適用。OpenAI Codex (ChatGPT) · AI-generated。

## 既存の二案で残る問い

持分限定と放棄限定を同時に採っても、同じ素材に二つの共有権があって共同保有者が異なる場合、一方の保留解除まで他方をまとめて待つ読みが残り得る。

[1.8 比較元 §2.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L129) で [案A](https://github.com/yutapr0117-design/portfolio/pull/25203) と [案B](https://github.com/yutapr0117-design/portfolio/pull/25392) を比較した。#25203 の変更後に #25392 の元の差分が探す文字列は消える。逆順では消える。改行と前後の語を含む変更範囲の重なりを測定。意図の両立が不可能という判定ではない。

## 1. 共有者の構成が異なる二つの権利で保留の解除時点を分ける —— 2.1 の代替案

- 前 *"A co-owner's share is excepted if surrender would pass it to another co-owner, but only until every other co-owner of that right has applied this Dedication to its share or is bound by it under Section 7.2."* → 後 *"For each right separately, only surrender of the share that would pass to another co-owner is deferred, until each other co-owner of that right has applied this Dedication to its share or is bound by it under Section 7.2."*

比較元に一度だけ当てる。既存の二案を適用した版への追記には使わない。

**対照例**　録音についてAとB、原稿についてAとCが持分を持つと仮定する。Bが参加しCが参加しない場合と逆の場合で、保留する持分だけが入れ替わるかを追う。

**代償と反証**　権利ごとの確認が増える。放棄の保留を理由に§2.2の許諾まで保留する読みが残るなら別の構文を選ぶ。

**採る条件**　参加者の違いを権利単位で追跡でき、両方の権利で移転のおそれと無関係な許諾を遅らせないこと。

## 再検査

比較元に対する差は +2 語。条番号と順序を保ち、§2.1 だけが変わる。効果の目印の新規欠落 0 件、and / or 混在の新規候補 0 件。法的な効力と各案の採否は測定対象外。

下記を一時ファイルに保存し、リポジトリ直下で PYTHONPATH=.github/scripts python3 検査ファイル 比較元の草案 この冊 を実行する。比較元は cf5664b5e4。各案の変更行を条内で空白正規化した抜粋を固定しており、後から変わった案は再取得する。

~~~python
from pathlib import Path
from moved_clauses import clauses
from measure_trial_book import selected, simultaneous, word_delta, marker_losses, new_mixed
import sys
draft, book = [Path(p).read_text(encoding="utf-8") for p in sys.argv[1:]]
base = clauses(draft)
x, y = '2.1', '2.1'
old_x, new_x = 'share or is bound by it under Section 7.2. Surrender transfers no rights.', 'share or is bound by it under Section 7.2. This exception affects only surrender. Surrender transfers no rights.'
old_y, new_y = "domain wherever such an act is given effect. A co-owner's share is excepted if surrender would pass it to another co-owner, but only until every other co-owner of that right has applied this Dedication to its share or is bound by it under Section 7.2. Surrender transfers no rights.", 'domain wherever such an act is given effect. If surrender would pass a share to another co-owner, only that share is excepted, and only until each other co-owner of that right has applied this Dedication to its share or is bound by Section 7.2. Surrender transfers no rights.'
assert base[x].count(old_x) == base[y].count(old_y) == 1
assert (old_y in {**base, x: base[x].replace(old_x, new_x)}[y]) == False
assert (old_x in {**base, y: base[y].replace(old_y, new_y)}[x]) == False
after = simultaneous(draft, selected(book, "1"))
out = clauses(after)
assert list(base) == list(out)
assert [t for t in out if base[t] != out[t]] == [x]
assert word_delta(draft, after) == 2
assert sum(map(len, marker_losses(draft, after))) == 0
assert len(new_mixed(draft, after)) == 0
~~~
