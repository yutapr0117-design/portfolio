---
file: .github/scripts/_selftest_ledger_revision.py
audience: ai, human, 監査人
last-updated: 2026-12-01
canonical-ref: .github/scripts/moved_clauses.py / .github/scripts/checks_ci_verify.py (Check 489)
---

# .github/scripts/_selftest_ledger_revision.py

## What

台帳の比較元が独立した本文セルに結び付くことを、一時 Git の実 CLI で確かめる。

## Why

根拠欄が以前・現在の本文への言及を含む場合、行全体の最初の hash を選ぶと、判定した時点が入れ替わる。変更のあった条を当て直し0件としたり、変更のない判定を古いとしたりする。

## How

python3 .github/scripts/_selftest_ledger_revision.py を実行する。任意の checkout を位置引数に指定でき、--json で全条件を出す。不一致があればどの表示形式でも非ゼロで終了する。Check 489 からも実行する。

## Constraints

- 合成の二つの commit と一時台帳だけを使い、実際の判定、固定本文、GATE の資料は変更しない。
- 過去・現在の正式セル、根拠欄の別時点への言及、正式セルのない未記録行を区別する。
- hash の一部だけの一致、壊れた backtick、空・重複した本文セルを拒否する。escaped pipe とセル区切りを区別する。
- 各 CLI 呼出し前後の入力 SHA-256、index、HEAD が不変であることを確認する。

## Change impact

台帳の記法を変える場合は、来歴セルと説明欄の区別を保ち、旧来の判定を別の本文へ結び直さないことを確認する。

## Audience-specific notes

監査人は終了コードだけでなく、当て直し・照合不能・本文を名乗らない行の数を確認できる。未記録の行を判定済みにする検査ではない。

## Related

docs/files/.github/scripts/moved_clauses.py.md、docs/architecture/check-repository-consistency-map-2.md。
