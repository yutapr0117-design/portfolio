---
file: .github/scripts/_lib_census_small.py
audience: ai, human, auditors
last-updated: 2026-12-23
canonical-ref: .github/scripts/census_decision_statements.py (re-export) / .github/scripts/checks_license_stated_counts.py (Check 498 (h)/(h2)) / LICENSES/SMALL-THREAD-CANDIDATES.txt / LICENSES/AS-OF.md
---

# .github/scripts/_lib_census_small.py

## What

通の少ない会話（2 通以下）で決める側が長く書いたものの、固定の一覧と数えの関数群。一覧を読む・足して書く（`small_rows`・`merge_small`・`write_small`）、定義の指紋（`small_fingerprint`）、一覧の形の照らし（`small_file_problems`）、一覧と読了の積の数え（`small_counts`）、AS-OF の行の文と照らし（`as_of_sentence`・`as_of_problems`）。件名の続き（`subject_history`・`renamed_conversations`）と rounds/ の Message-ID の索引（`message_id_key`・`rounds_message_ids`）も持つ。

## Why

議題 152（2026-12-23・5 / 0 / 0）が、提出のゲート 6c の母数を 2 通以下の会話へ広げた。母数を固定の一覧に置かないと、冊に語が足されるたびに母数が動く（`THREAD-CANDIDATES.txt` の 2026-11-11 の教訓）。census_decision_statements.py は 899 行で advisory（950）の手前だったので、census へ足さずにここへ置き、12-23 に census へ足した helper も移した。

## How

census の module（REPO・title_key・subject_key・messages・read_rows ほか）は、循環 import を避けて呼ぶたびに引く（`_host()`・`_lib_census_rows.py` と同じ形）。census は同じ名を re-export する。`--self-test` は doctest（Check 489 の表）、`--counts` は数えを 1 行で出し、`--apply` は AS-OF の行の数を書き直す。

## Constraints

一覧の行は外さず、`D` も外さない（`merge_small`）。数えはアーカイブの写しを読まない（CI と手元で同じ数）。`small_fingerprint` は census の `definition_fingerprint` に依るので、候補の定義を変えると両方の一覧の `--pin` が要る。

## Change impact

Check 498 (h)（AS-OF の行の数・未読の ADVISORY）と (h2)（一覧の形と指紋）がここを呼ぶ。census の `threads --pin` が `write_small` を呼ぶ。提出のゲート 6c（`_lib_freeze_gates.gate_6c`）が決定の形の未読を読む。

## Audience-specific notes

- **AI**: 一覧を作り直すのは写しの在る Mac だけ（`DOSSIER_ARCHIVE_CACHE=~/osi-archive-cache … threads <out> --pin`）。読了を足した後は `--apply` で AS-OF の数を揃える。
- **監査人**: 決定の形の定義と閾値は census_decision_statements.py（`DECISION`・`CANDIDATE_MIN`）に在る。
- 2026-12-24（機械層・議題 152）: `gate_problems`（提出のゲート 6c の 2 通以下の分: 一覧が読めて、決定の形の未読が無いこと・doctest）を足した。self-test は 12 例。
