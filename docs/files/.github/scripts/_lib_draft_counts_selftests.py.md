---
file: .github/scripts/_lib_draft_counts_selftests.py
audience: ai, human, auditors
last-updated: 2026-12-07
canonical-ref: .github/scripts/_lib_draft_counts.py (本体) / .github/scripts/checks_ci_verify.py (Check 489 が回す)
---

# .github/scripts/_lib_draft_counts_selftests.py

## What

`_lib_draft_counts` の書き手（`apply_sites`）と読み手（`length_sites` / `draft_length_claims`）の self-test 2 つ —— `apply_sites_selftest_errors`（後の対象の検証に落ちたとき前の文書を書き換えない）と `length_claim_scope_selftest`（同じ行の各版に数が帰属する）。

## Why

2026-12-07、本体が 858 行になり Check 52 の advisory（850）を越えた。advisory を上げて黙らせず、self-test を分けて本体を 777 行に下げた（統合の依頼）。

## How

Check 489（`checks_ci_verify.py`）が両方を import して回す。振る舞いは分ける前と同じ。

## Constraints

本体の関数を名で import するので、本体の関数名を変えたらここも直す。

## Change impact

本体の書き手・読み手を変えたら、ここの self-test が守る形も確かめる。

## Audience-specific notes

- **機械層**: 本体が再び 850 行に近づいたら、ほかの self-test（changelist_cost_self_test・word_bundle_regressions）も同じ形で分けられる。
