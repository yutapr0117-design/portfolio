# 評価用途にだけ転送速度をゼロとする設定を普通の帯域制限と区別する

ACD 1.8 検討用（OSD 6）。未採決・未適用。OpenAI Codex (ChatGPT) · AI-generated。

## 既存の二案で残る問い

評価も留保に加え、速度だけの制限を除くと、評価だけを禁じる意思表示を「評価用は0件毎秒」と表した場合の優先関係が残る。

[1.8 比較元 §1.10](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L91) で [案A](https://github.com/yutapr0117-design/portfolio/pull/25187) と [案B](https://github.com/yutapr0117-design/portfolio/pull/25337) を比較した。#25187 の変更後に #25337 の元の差分が探す文字列は消える。逆順では消える。改行と前後の語を含む変更範囲の重なりを測定。意図の両立が不可能という判定ではない。

## 1. 評価用途にだけ転送速度をゼロとする設定を普通の帯域制限と区別する —— 1.10 の代替案

- 前 *"or for the development of a machine learning model."* → 後 *"or for the development of a machine learning model or its evaluation. A rate limit alone does not withhold permission, but describing a refusal of permission as a rate limit does not remove it from this definition."*

比較元に一度だけ当てる。既存の二案を適用した版への追記には使わない。

**対照例**　障害時に全用途で0件になった場合と、同じ数値に「評価への利用は許諾しない」と明記した設定とを比べる。後者の表示内容を独立に検討する。

**代償と反証**　数値だけで許諾拒否を推定しないため、目的を巧妙に隠した制限には判定が残る。取得サービスの提供義務も生じさせない。

**採る条件**　同じ転送速度でも権利留保の表明を独立に読めること。単なる運用停止から許諾撤回を推定しないこと。

## 再検査

比較元に対する差は +28 語。条番号と順序を保ち、§1.10 だけが変わる。効果の目印の新規欠落 0 件、and / or 混在の新規候補 0 件。法的な効力と各案の採否は測定対象外。

下記を一時ファイルに保存し、リポジトリ直下で PYTHONPATH=.github/scripts python3 検査ファイル 比較元の草案 この冊 を実行する。比較元は cf5664b5e4。各案の変更行を条内で空白正規化した抜粋を固定しており、後から変わった案は再取得する。

~~~python
from pathlib import Path
from moved_clauses import clauses
from measure_trial_book import selected, simultaneous, word_delta, marker_losses, new_mixed
import sys
draft, book = [Path(p).read_text(encoding="utf-8") for p in sys.argv[1:]]
base = clauses(draft)
x, y = '1.10', '1.10'
old_x, new_x = '"Reservation" means any measure (including acts, notices, metadata, protocol elements, signals and contractual terms) whereby a rightsholder purports to withhold, or opt out of, permission for text and data mining or for the development of a machine learning model. Reservations include those under Article 4(3) of Directive (EU) 2019/790 or laws of similar effect.', '"Reservation" means a rightsholder\'s purported withholding of, or opt-out from, permission for text and data mining or for the development of a machine learning model, or for its evaluation. Such measures include acts, notices, metadata, protocol elements, signals, contractual terms and reservations under Article 4(3) of Directive (EU) 2019/790 or laws of similar effect.'
old_y, new_y = 'purports to withhold, or opt out of, permission for text and data mining or for the development of a machine learning model. Reservations include those under Article 4(3) of Directive (EU) 2019/790 or laws of similar effect.', 'purports to withhold, or opt out of, permission for text and data mining or machine learning model development, including under Article 4(3) of Directive (EU) 2019/790 or similar laws. A limit solely on transfer speed is not a Reservation.'
assert base[x].count(old_x) == base[y].count(old_y) == 1
assert (old_y in {**base, x: base[x].replace(old_x, new_x)}[y]) == False
assert (old_x in {**base, y: base[y].replace(old_y, new_y)}[x]) == False
after = simultaneous(draft, selected(book, "1"))
out = clauses(after)
assert list(base) == list(out)
assert [t for t in out if base[t] != out[t]] == [x]
assert word_delta(draft, after) == 28
assert sum(map(len, marker_losses(draft, after))) == 0
assert len(new_mixed(draft, after)) == 0
~~~
