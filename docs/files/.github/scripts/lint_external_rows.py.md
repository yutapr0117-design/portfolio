---
file: .github/scripts/lint_external_rows.py
audience: ai, human, auditors
last-updated: 2026-12-12
canonical-ref: .github/scripts/checks_license_references.py (Check 471) / .github/scripts/checks_license_self_reporting.py (Check 460 (k)) / .github/scripts/_lib_draft_advisory_checks.py (Check 468ai)
---

# .github/scripts/lint_external_rows.py

## What

外の AI の行を取り込む前に、足した行（既定は origin/main からの差分・`--since` で元を変える・file を渡せば全部の行）に 4 つの型を当てる ADVISORY の道具: (s) 法令の条の項 `§33(7)`、(b) 法令の名の直後の裸の `§25`、(p) PR・issue・Hermes・Muse の語の在る行の `#N`、(u) UNIQUE-READING の §19 の区域で `- §` で始まらない箇条。どれも候補で、判定は読む人がする（exit 0）。

## Why

2026-12-12（統合の依頼）: 外の AI の流れが 9 時間で 100 本あり、取り込みのたびに同じ型を手で拾った。Check 471 (e) は `§33(7)` の `§33` を裸の節の参照と読んで別の冊の見出しに黙って解決し、Check 460 (k) は小さい PR 番号の `#N` を不利な事実の行に黙って解決する（赤にならない）。main の数字の項 `§N(n)` 51 か所はどれも法令の条で、英字の項（`§3(b)`・`§4(a)`）は冊の節や他のライセンスの条だった。

## How

`python3 .github/scripts/lint_external_rows.py`（差分）／`--since HEAD~3`／`FILE …`／`--self-test`（doctest）。

## Constraints

法令の名は §N の直前 24 字に在るときだけ見る（行のどこかの「法」「条」では決めない —— 「1.0 §2」のような版を名乗る ACD の節を拾わない）。Check にはしない（統合の依頼）。

## Change impact

型を足すときは line_findings に足し、doctest を足す。

## Audience-specific notes

- **統合・採掘・ドシエ**: 外の AI の PR を取り込む branch で回し、候補を行の形に直してから merge へ。
