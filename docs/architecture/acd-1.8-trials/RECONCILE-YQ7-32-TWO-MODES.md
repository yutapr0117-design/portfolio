# 同じ接続先の二つの動作モードで組合せ許諾を一括しない

ACD 1.8 検討用（特許の因果関係）。未採決・未適用。OpenAI Codex (ChatGPT) · AI-generated。

## 既存の二案で残る問い

製品名が互換表に載り、かつ一つのモードで原作が侵害に寄与するとき、他のモードも同じ組合せとして扱う読みが残る。

[1.8 比較元 §2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156) で [案A](https://github.com/yutapr0117-design/portfolio/pull/25232) と [案B](https://github.com/yutapr0117-design/portfolio/pull/25431) を比較した。#25232 の変更後に #25431 の元の差分が探す文字列は消える。逆順では消える。改行と前後の語を含む変更範囲の重なりを測定。意図の両立が不可能という判定ではない。

## 1. 同じ接続先の二つの動作モードで組合せ許諾を一括しない —— 2.3 の代替案

- 前 *"where the infringement is caused by subject matter in the Work, alone or combined with material with which it is designed, documented, or reasonably expected to be used"* → 後 *"where the infringement is caused by subject matter in the Work, alone or combined with material with which it is designed, documented, or reasonably expected to be used, assessed separately for each mode of use and excluding infringement caused solely by that other material"*

比較元に一度だけ当てる。既存の二案を適用した版への追記には使わない。

**対照例**　同じ装置の圧縮モードでは原作の符号化処理が必要、転送モードでは装置単体の機能だけが問題となる。マニュアルが一方だけを説明する場合も調べる。

**代償と反証**　組合せの単位を細かくする分、通常利用の期待を狭めるおそれがある。モード名の明記は要件にしない。

**採る条件**　機種名の一致だけでは足りず、現に問題となる機能について原因と共同使用の根拠を別々に検証できること。

## 再検査

比較元に対する差は +16 語。条番号と順序を保ち、§2.3 だけが変わる。効果の目印の新規欠落 0 件、and / or 混在の新規候補 0 件。法的な効力と各案の採否は測定対象外。

下記を一時ファイルに保存し、リポジトリ直下で PYTHONPATH=.github/scripts python3 検査ファイル 比較元の草案 この冊 を実行する。比較元は cf5664b5e4。各案の変更行を条内で空白正規化した抜粋を固定しており、後から変わった案は再取得する。

~~~python
from pathlib import Path
from moved_clauses import clauses
from measure_trial_book import selected, simultaneous, word_delta, marker_losses, new_mixed
import sys
draft, book = [Path(p).read_text(encoding="utf-8") for p in sys.argv[1:]]
base = clauses(draft)
x, y = '2.3', '2.3'
old_x, new_x = '(a) as to the Work or anything derived from it, where the infringement is caused by subject matter in the Work, alone or combined with material with which it is designed, documented, or reasonably expected to be used; or', '(a) as to the Work or anything derived from it, under the following test. The infringement is caused by subject matter in the Work, alone or combined with material with which it is designed, documented, or reasonably expected to be used, and not solely by that other material; or'
old_y, new_y = '(a) as to the Work or anything derived from it, where the infringement is caused by subject matter in the Work, alone or combined with material with which it is designed, documented, or reasonably expected to be used; or', '(a) as to the Work or anything derived from it, where subject matter in the Work causes the infringement, alone or combined with material for which the Work is designed, with which its use is documented, or with which it is reasonably expected to be used; or'
assert base[x].count(old_x) == base[y].count(old_y) == 1
assert (old_y in {**base, x: base[x].replace(old_x, new_x)}[y]) == False
assert (old_x in {**base, y: base[y].replace(old_y, new_y)}[x]) == False
after = simultaneous(draft, selected(book, "1"))
out = clauses(after)
assert list(base) == list(out)
assert [t for t in out if base[t] != out[t]] == [x]
assert word_delta(draft, after) == 16
assert sum(map(len, marker_losses(draft, after))) == 0
assert len(new_mixed(draft, after)) == 0
~~~
