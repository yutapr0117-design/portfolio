---
file: .github/scripts/_selftest_case_local_sources.py
audience: ai, human, 監査人
last-updated: 2026-12-01
canonical-ref: .github/scripts/_lib_quotation_faces.py / .github/scripts/checks_ci_verify.py
---

# 判例のローカル出典の自己対照

## What

Check 506 の実 consumer に合成の判例と一時ファイルを渡し、ローカルの写しが存在する場合と存在しない場合を区別する38条件。

## Why

出典として挙げた `rounds/` の文字列だけで成功すると、読者は保存されていない原文を探すことになる。既存 Check 471 が扱う日付始まりのファイル名だけでは、506 が出典と認識する範囲を覆わない。

## How

`python3 .github/scripts/_selftest_case_local_sources.py` を Check 489 から呼ぶ。実在ファイル、句読点、行 fragment、Unicode、symlink、欠落・ディレクトリ・範囲外、URL / CELEX / 未読の代替、条文の advisory を確認する。実 Check 471 も3条件で走らせ、数字始まりとそれ以外の差を確認する。

## Constraints

一時 fixture のみを作成する。Check 471 の試験では無関係の私信hashアクセスを置き換え、その検査群の全体成功は主張しない。公開資料は読み取って結果とbytesの不変を照合する。遠隔 URL へは接続せず、原文が判例を支持するか、正式に読了したかは判定しない。

## Change impact

Check 489 は全38条件の成功を終了コードと出力で確認する。通常の出典と既存資料の結果を維持し、欠落したローカル出典の誤成功を検出する。

## Audience-specific notes

- 改修者: `--help` は対照を実行せず説明を出す。条件を追加するときはCIの期待件数も同期する。
- 監査人: 欠落を出典として数えないことと、現物の内容を読んだことを区別する。
