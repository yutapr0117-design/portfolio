---
file: LICENSES/THREAD-CANDIDATES-INPUTS.json
audience: ai, human, auditors
last-updated: 2026-12-02
canonical-ref: .github/scripts/census_decision_statements.py
---

# 候補一覧を作った取得入力

## What

threads --pin が実際に読んだ月次file名とSHA-256。候補分冊もこの集合のdigestを持つ。

## Why

提出の日に、候補を作った入力と現在のcacheが同じかを確かめる。

## How

cacheを更新したらthreads --pinを実行し、候補分冊・この記録・mirrorを一緒に保存する。

## Constraints

取得元の真正性や読了を証明しない。手でhashを合わせずcensusを実行する。

## Change impact

未読数と読了記録は別であり、この記録を更新しても読了にはならない。

## Audience-specific notes

### For AI agents

role: data record (JSON) written by census_decision_statements.py threads --pin; read by gate_6c (_lib_census_inputs.candidate_input_problems). Do not edit by hand.

### For human engineers

写しを取り直したら threads --pin を回し直し、候補分冊・この記録・mirror を一緒に commit する。

### For third parties

提出の門の「未読 0」が古い写しの一覧で満たされないことを照らすための記録。
