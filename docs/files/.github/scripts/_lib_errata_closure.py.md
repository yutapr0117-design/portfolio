---
file: .github/scripts/_lib_errata_closure.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: .github/scripts/_lib_dossier.py / .github/scripts/prepare_version_freeze.py
---

# .github/scripts/_lib_errata_closure.py

## What

`closure_matches(pattern, text)` は、呼出し側が指定した閉鎖印の正規表現から、直近の定型否定が付く一致だけを除き、残る match を出現順に返す。元の捕捉グループと版の順序を保つ。

## Why

既存の `re.search` と文字列包含は、`not closed in 1.5` や「1.5 草案で閉じたとは言えない」の中の印も閉鎖の根拠にしていた。同じ根から、未解決項目が一覧から消え、修正済み件数と凍結説明が過大になり、その誤った自己申告まで検査に通る。

## How

```sh
python3 .github/scripts/_lib_errata_closure.py --self-test
```

Check 489 が同じコマンドの終了コードと成功表示を照合する。単独の印 29 条件、複数印の出現順 3 条件、旧判定／修正後の実 consumer 16 観測項目ずつを扱う。実 consumer は `_lib_dossier` の集計・同期箇所、凍結準備の版別集合、法的な問いの ID と件数、STATUS 生成、SELF-AUDIT 一覧、Check 460(v)・468e・468i。

旧判定モードは、修正後の consumer に `list(re.finditer(...))` を注入して、従来の『一致があれば閉鎖』を復元する。旧 checkout の実行と区別する。生成と同期の書き込みは一時ディレクトリだけ。460(v) と 468e は実 `run(ctx)` に合成の errata 本文をメモリ上で渡し、その面の結果を確認する。他の面は現行資料を読むが、その資料を編集しない。

## Constraints

- 既存の各 caller の印・対象列・対象行の形式を広げない。
- 英語は印の直前の `not`、`not yet`、`not been`、`not yet been`、`never`、`never been`、`no longer` を除く。`not only` や別節の `not approved` はこの印の否定にしない。
- 日本語は印の直後の「と言えない／とは言えない」（平仮名の「いえない」も）、「わけでない／わけではない」、「という記録はない」、「ことにはならない」を除く。強調・引用符・直接付いた一段の括弧注記（日付など）が間にあっても同じ。
- 別の肯定印が後にあれば、それを残す。最初に残った版の選択は呼出し側が行う。
- 自然言語全体の意味、引用の帰属、過去の閉鎖から別時点の再開、未列挙の否定表現、実際に欠陥が修正されたかは保証しない。印に基づく記録の集計であり、人の読解を置き換えない。

## Change impact

閉鎖集合を読む直接 consumer は同じ helper を使う。Check 460(v) の自己申告、468e の未閉鎖集合、468i の変更一覧の両方向照合、各集計・同期・生成・SELF-AUDIT 一覧へ適用する。正文や記録自体、法的な結論を書き換える機能はない。

## Audience-specific notes

### For AI agents

否定形を増やすときは、別節の肯定を失わない対照を追加する。一般の意味判断や時系列の判断ができると説明しない。

### For human engineers

「閉じたとは言えない」に「閉じた」という文字が含まれていても、その項目を完了扱いにしないための共通処理。

### For auditors

自己検査は旧判定の誤集計を正負の合成資料で再現し、同じ consumer の修正後と比べる。CI 完了状況は対象コミットの実行結果で確認する。
