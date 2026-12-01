---
file: .github/scripts/_selftest_entry_roots.py
audience: ai, human (提出者), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: .github/scripts/verify_dossier_quotations.py / .github/scripts/measure_quote_drift.py / .github/scripts/checks_ci_verify.py
---

## What

実 `--record-entry --root` を一時ディレクトリへ向け、照合対象の入口分冊を実行元の一覧で代用しないことを12条件で検査する。

## Why

入口一覧を実行元から持ち込むと、別rootにだけ在る未確認引用を0件と数え、manifestを更新できてしまう。対象を読む場所と一覧を作る場所を一致させる。

## How

`python3 .github/scripts/_selftest_entry_roots.py`。submission・REVIEWERS・別版の新しい入口分冊、既存入口、本文だけ/一時cacheだけに在る正例、bottleneck分冊、実務家の質問、実行元だけに存在する面、対象外の本文/変更履歴、同文の重複を対照する。

## Constraints

正例は現物の入口引用と凍結1.4本文から取り、負例はテスト用の文を付け足す。入力とmanifestは一時rootへ置く。終了コード・引用数・manifestの全文と入力SHA-256不変を照合する。HTTPは呼ばず、正式な読了・取得・引用確認の記録は更新しない。この検査は入口一覧の場所を検査するもので、資料全体の出典や意味の確認ではない。

## Change impact

Check 489 は12/12と終了0を要求する。実際のrepositoryの入口一覧の数と集合SHAも返すので、対象範囲を広げる変更と取り違えない。

## Audience-specific notes

監査人は `run(repo)` の各実行結果とmanifest不変の負例を確認できる。架空の次版9.8と追加分冊は一時入力だけに存在する。
