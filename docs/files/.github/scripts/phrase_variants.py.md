---
file: .github/scripts/phrase_variants.py
audience: ai, human, auditors
last-updated: 2026-12-13
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt (照らす草案) / .github/scripts/measure_trial.py (試作の報告に組み込む)
---

# .github/scripts/phrase_variants.py

## What

草案の定義語（`"X" means` / `"X" includes`・複数形と *anything derived from it* を含む）が 2 つ以上並ぶ列を条ごとに拾い、定義語の組み合わせごとに言い方（冠詞と of を均した並び）を数える語形の辞書。1 つの組み合わせに 2 つ以上の言い方が在れば出す。`--compare BEFORE AFTER` は試作が新しく持ち込んだ揺れだけを出し、measure_trial の報告の 1 行になる。

## Why

2026-12-13（統合の依頼・7 回目の法域の読みの席 4 の M6・ドシエの LH-129）: Work と Result を名指す列が *the Work or of any Result*（2.5・4.1・4.4・5.1）と *the Work, anything derived from it, or a Result*（2.4・2.6・7.4）に分かれていた。同じ対象を 2 つの言い方で名指すと違う対象と読ませる（LH-25 の型）。compare_parallel_clauses は 10 語以上の並びを共有する条の組しか見ないので、短い列の揺れは拾えない。

## How

`python3 .github/scripts/phrase_variants.py [DRAFT]`／`--compare BEFORE AFTER`／`--self-test`（doctest）。

## Constraints

意図した違い（片方が *anything derived from it* を要らない場面）も出るので Check にしない。語の掛かり（*in respect of* に 1.12 の *use of the Work* が届くか）は判断の外。

## Change impact

定義語の拾い方（`"X" means`）を草案が変えたら defined_terms を直す。

## Audience-specific notes

- **本文**: 語形を揃える試作で、measure_trial の「試作が持ち込んだ言い方の揺れ」が 0 か、全体の出力で言い方の数が減ったかを見る。
