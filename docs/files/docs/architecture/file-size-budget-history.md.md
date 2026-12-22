---
file: docs/architecture/file-size-budget-history.md
audience: ai, human (新卒), 監査人, 採用担当, 学術研究者, 第三者全般
last-updated: 2026-12-22
canonical-ref: docs/architecture/file-size-budget.md（PERF-BUDGET-DATA・PERF-BUDGET-CUMULATIVE の marker） / Check 120 / Check 461
---

# docs/architecture/file-size-budget-history.md

## What

`file-size-budget.md` の PERF-BUDGET（shipped JS+CSS のバイト合計の上限）を上げるたびに書いた理由（上げ幅の引用・累積の注・注記の続き）の記録。2026-12-22 に `file-size-budget.md` §4 から本文を無改変で移した。

## Why

`file-size-budget.md` は 800 行を越えた file を表に 1 行ずつ足すので伸び続け、2026-12-22 に 892 行で自分の advisory（900）の手前に来た。行の約 3 分の 1 が上げ幅の経緯だった。表と marker は残し、経緯だけを分けた。

## Constraints

- どの Check もこの file を読まない。Check 120 と 461 が読むのは `file-size-budget.md` の 2 つの marker だけ。
- 移した行は main の行と byte で一致する（移した日に照らした）。

## How (usage)

PERF-BUDGET を上げるときは、理由をこの file の「上げ幅の引用」の頭へ足し、`file-size-budget.md` の `PERF-BUDGET-DATA` と `PERF-BUDGET-CUMULATIVE` を同じ commit で直す。

## Change impact

この file の編集は Check の結果を変えない。marker を直し忘れると Check 461 が BLOCKING で止める。

## Audience-specific notes

- 監査人: 上げ幅が「全部バグ修正か」を問い直す材料は、累積の注（この file）と marker の current（`file-size-budget.md`）の組で読む。
