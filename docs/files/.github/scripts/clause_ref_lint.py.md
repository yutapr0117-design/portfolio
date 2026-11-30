---
file: .github/scripts/clause_ref_lint.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: LICENSES/ACD-1.1-CHANGELIST.md §0.5 / LICENSES/CLAUSE-MAP-1.4-1.5.tsv (条番号対応・曖昧な番号の出所) / .github/scripts/make_redline.py (旧対応表の読み方)
---

# .github/scripts/clause_ref_lint.py

## What

新しく書いた行のうち、版を名乗らずに曖昧な条番号を引く箇所を出す手回しの道具（通常の走査で検出した候補は ADVISORY・exit は 0）。対象の草案を一意に定められない場合は非0で停止する。

- 曖昧な番号とは、版をまたいで別の条を指す番号のことである。`ACD-1.1-CHANGELIST.md` §0.5 と、いまの草案を行き先に持つ `CLAUSE-MAP-*-<草案の版>.tsv` から、移動・分割・削除・追加された番号を導く。1.5 の総替えも含め、過去の 12 個に固定しない。
- 読むのは `--since`（既定 origin/main）からの差分で足した行だけ。
- `§` と英語の `Section` / `Sections` を同じ候補として読む。列の後方と範囲の中間も、既存の `referenced_clauses` が返す番号から取り出す。同じ行で同じ番号を繰り返しても候補は1件。小数部・英字接尾を途中まで読まず、裸の版番号や比率は参照としない。
- 同じ段落か同じ表の行に版の名乗り（1.0 / ACD-1.4 / 1.4 草案 / 1.4 draft など）があれば、名乗ったとみなす。`§1.3` や `Sections 1.3, 1.4` 自体は版の名乗りに数えない。文末の `§15.3.` も候補に含める。
- 版 token の直前の所有者を見る。MPL 1.1 や Upstream Compatibility License 1.0 を同じ段落に引いても、ACD の版を名乗った扱いにはしない。他版に直接続く条番号列はその文書の参照として除外し、ACD へ主語が移った参照は残す。
- 同じ段落か同じ表の行に版の名乗り（1.0 / ACD-1.4 / 1.4 草案 / 1.4 draft など）があれば、名乗ったとみなす。`§1.3` や `Sections 1.2 and 1.3` の条番号列は先に外し、参照した番号そのものを版の名乗りには数えない。数字の途中にある `1.4` も名乗りには数えない。
- 各件に、その番号の 1.0 の条の頭と、いまの草案の条の頭を並べる。

## Why

2f の §1.210 は §15.7 と §15.3 を取り違えかけた（against #221 の型・30 の依頼・2026-11-15）。ドシエ全体を照らすと 856 か所が出た。その大半は文書全体が 1 つの版を前提にしているので、Check にはできない（30 と合意して見送った）。新しく書いた行だけを見れば、書いた当日に人が決められる。導入の日に直近 8 時間の差分を回すと、`ACD-1.0.review-readings.md` の §1.208 の「直接の許諾（§1.6・§4.6）」が出た。1.4 の §1.6（You の定義）を指しているが、1.0 の文書の中で版を名乗っておらず、1.0 の §1.6 は Moral Rights である。

## How (usage)

文書全体の版の免除は、冒頭 40 行に完全な肯定の宣言がある場合だけ適用する。`Clause numbers are those of ACD-1.4` と既存の日本語の宣言を読み、版が空欄・未定・否定の場合や引用・コード・コメント中の見本では、新規の曖昧な参照を引き続き表示する。`--self-test-declaration` は実 main の合成 corpus と現在の 3 文書の宣言を検査する。

```bash
python3 .github/scripts/clause_ref_lint.py                  # origin/main から足した行
python3 .github/scripts/clause_ref_lint.py --since HEAD~3
python3 -m doctest .github/scripts/clause_ref_lint.py
python3 .github/scripts/clause_ref_lint.py --reference-self-test
python3 .github/scripts/clause_ref_lint.py --self-test-version-owner
python3 -m doctest .github/scripts/clause_ref_lint.py        # 条番号列と明示した版の陽性・陰性対照
```

## Constraints

- `--reference-self-test` は参照表記と版名判定の合成対照を実行し、失敗時は終了コード1。Check 489 はこの対照だけを回す。実際の文書に対する候補の出力は引き続きADVISORYで、法的な取り違えや外部法源の誤りを判定しない。
- `--self-test-version-owner` は実 main に一時 corpus の追加行を渡す。別版の前後にある ACD、版の列、正式名、所有者付きの外国の条番号列、改行、従来の裸の ACD 版を対照する。失敗時は exit 1 で、Check 489 がこの対照を実行する。
- 比較先の現行草案は quote_drift と共有する選択関数で一意に定める。候補なし・複数候補は診断前に停止し、辞書順先頭や不明な版の空の条一覧でADVISORYを出さない。
- 版を名に持つ文書（`ACD-N.M-` で始まる file。CHANGELIST・試作・逐条の下書き）は、文書全体がその版の番号なので読まない。
- rounds/ は逐語なので読まない。
- 冒頭 40 行で「Clause numbers are those of …」/「条番号は ACD-N.M」と文書全体の版を宣言している文書（QUESTIONS-FOR-COUNSEL・QUESTIONS-FOR-PRACTITIONERS・objection-map）も読まない（30 の提案・2026-11-15。今日の差分で 10 件 → 8 件）。

## Change impact

- 新しい版で条番号を並べ替えたら、その草案への `CLAUSE-MAP` を置く。対応先が同番号1個だけの行は追加の曖昧番号にせず、変更した番号だけを候補にする。

## Audience-specific notes

### For AI agents（次担当）

- ドシエの 1.0 の文書に 1.4 の条番号を書くときは「1.4 草案 §N.M」と名乗る。PR を出す前にこの道具を回す。

### For human engineers（新卒レベル）

「第 15.7 条」のような条番号が、どの版の条のことか分からなくなっている書き方を見つける道具。

### For third parties / auditors

出力は候補で、取り違えの証拠ではない。
