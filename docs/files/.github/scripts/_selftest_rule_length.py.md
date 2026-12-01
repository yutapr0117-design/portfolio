---
file: .github/scripts/_selftest_rule_length.py
audience: ai, human (提出者), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: .github/scripts/census_decision_statements.py / .github/scripts/checks_ci_verify.py
---

## What

`rules` が長さの上限で規則候補を落とさないことを、実CLIとJSONの12条件で照らす。

## Why

420字の上限は、不適合や曖昧さなら変更が要るという保存済みの429字の発言も捨てた。件数だけを見ると、規則の語に一致していた発言の欠落に気付けない。

## How

`python3 .github/scripts/_selftest_rule_length.py` を実行する。419/420/421/1600字、通常の短い候補、規則に当たらない文、別の送り手、引用行、短文と長文の併存、空本文、同文の反復、保存済みの Randal 氏の1通を対照する。実 consumer に渡す mbox と出力JSONは一時ディレクトリにだけ置く。

## Constraints

保存済み資料から最初の1通を無改変で取り出す。元の写しのSHA-256が不変であることも確認する。これは当該1通と合成入力の対照であり、月次アーカイブ全数、全規則の意味、正式な読了の証明ではない。HTTPは呼ばない。非対象の候補選択や重複判定を変更する試験ではない。

## Change impact

Check 489 は終了0と12/12の表示を要求する。JSONには既存の書式どおり全文・差出人・日付・件名・fileが残る。端末の通常集計へ長い本文を流さない。

## Audience-specific notes

監査人は `run_controls(root)` の対照別結果と、正常例・負例・保存資料の出所を確認できる。過去の全数測定を再測定した値として扱わない。
