---
file: .github/scripts/_lib_census_inputs.py
audience: ai, human (新卒), 監査人
last-updated: 2026-12-02
canonical-ref: docs/files/.github/scripts/census_decision_statements.py.md (本体の doc) / LICENSES/THREAD-CANDIDATES-INPUTS.json (記録) / docs/architecture/file-size-budget.md (Check 365)
---

# .github/scripts/_lib_census_inputs.py

## What
census の候補一覧（`LICENSES/THREAD-CANDIDATES*.txt`）を作った取得入力 —— 月次の写しの file 名と SHA-256 —— を記録し（`pin_candidate_inputs`・`threads --pin` が呼ぶ）、提出の門 6c で現在の写しと照らす（`candidate_input_problems`）helper。PR 5413 の実装。AI-generated implementation。

## Why
候補一覧は `--pin` でしか書き直されないので、写しを取り直した後に回し直していない一覧を「未読 0」の根拠にしうる。PR 5413 が入力の集合と内容を一覧に結び付けた。2026-12-02 の結合で census が 1,000 行（Check 365）を越えたので、この記録と照合の塊を census から分けた。関数の中身は変えていない。

## How (usage)
census が同じ名（`INPUT_LINE`・`INPUTS_NAME`・`archive_input_hashes`・`archive_input_digest`・`pin_candidate_inputs`・`candidate_input_problems`）を re-export するので、`_lib_freeze_gates.gate_6c` と Check 498 (h2) の `candidate_input_selftest_errors` は `from census_decision_statements import …` のまま動く。census の `CACHE`・`REPO`・`split_files` / `split_file_for` / `READ_THREADS_SPLIT` は呼ぶたびに census から引く（census が `__main__` ならその module、そうでなければ import した module・import 時に引かないので循環しない）。

## Constraints
- C1〜C7 の対象外（配信するサイトに載らない道具）。
- 機械強制: Check 498 (h2)（合成の 9 対照）・Check 108（この doc との対）・Check 52 / 365（行数）。
- 写しの真正性や読了は証明しない。hash を手で合わせず、同じ写しで `threads --pin` を回し直す。

## Change impact
census の re-export の行、`_lib_freeze_gates.gate_6c`、`checks_license_stated_counts.candidate_input_selftest_errors`、`LICENSES/THREAD-CANDIDATES-INPUTS.json` とその mirror、この doc。

## Audience-specific notes

### For AI agents (LLM / crawler / AI search)
role: helper module; imports: census_decision_statements (lazy, host names); exports: INPUT_LINE, INPUTS_NAME, 4 functions; side effects: pin writes LICENSES/THREAD-CANDIDATES-INPUTS.json and its mirror.

### For human engineers (新卒レベル想定)
未読の数の母数（候補一覧）が、どの写しから作られたかを記録して照らす部品です。写しを取り直したら `threads --pin` を回し直し、一覧・この記録・mirror を一緒に commit します。

### For third parties (監査人 / 採用担当 / 学術研究者)
提出の門の「未読 0」が、古い写しから作った一覧で満たされないことを機械で確かめる仕組み。
