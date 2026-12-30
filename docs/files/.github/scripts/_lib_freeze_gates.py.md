---
file: .github/scripts/_lib_freeze_gates.py
audience: ai, human (新卒), 監査人
last-updated: 2026-12-30
canonical-ref: docs/files/.github/scripts/prepare_version_freeze.py.md (本体の doc) / LICENSES/REVISION-PROTOCOL.md (§3.6 の段 6b・6c) / docs/architecture/file-size-budget.md (Check 365)
---

# .github/scripts/_lib_freeze_gates.py

## What
版を確定する日の門 `gate_6b`（オーナーが 1.0 との差を license-discuss へ出してから 30 日）と `gate_6c`（未読 0・反映済み）、公開アーカイブの写しの鮮度 `archive_cache_staleness` / `_month_404_recently` と、その自己検査 `month404_history_selftest_errors` を置く module。`prepare_version_freeze.py` から分けた。AI-generated implementation。

## Why
2026-12-01 に別の AI の PR 8 本（#5208・#5292・#5324・#5349・#5761・#5937・#5768・#5410）が確定日の記録・待期の数え方・入力の検査を本体に足し、880 → 1,012 行になって Check 365（1 file 1,000 行の BLOCKING）に当たった。門（提出できるかの判定）と確定の手続き（本文の凍結・記述子・CHANGELIST）は変わる理由が違うので、門を分けた。関数の中身は 1 字も変えていない。

## How (usage)
利用側は今までどおり本体の名を使う: `from prepare_version_freeze import gate_6c`（submission_gate.py）、`freeze.archive_cache_staleness(...)`（_lib_archive_clock_probe.py・checks_license_stated_counts.py）。本体は定義を全部終えた末尾でこの module を import し、薄い包み紙で名を再 export する。この module は本体の `L` / `RULE` / `working_draft` を取る —— 本体が `python3 prepare_version_freeze.py` として直接回っていれば `__main__` を使い（二重の読み込みで循環しないため）、そうでなければ import する。

## Constraints
- C1〜C7 の対象外（配信するサイトに載らない道具）。
- 機械強制: Check 489（確定の道具が動く）・Check 108（この doc との対）・Check 52 / 365（行数）・Check 468a〜（門の判定の文は本体の docstring と REVISION-PROTOCOL が持つ）。
- import の順: 本体 → この module の順でも、この module → 本体の順でも動くこと（12-01 に両方を実測）。本体の冒頭でこの module を import してはならない（循環）。
- `gate_6c` は一覧の読める形（`reading_inventory_problems`）を確かめた後に、候補を作った取得入力（`LICENSES/THREAD-CANDIDATES-INPUTS.json` の file 集合と SHA-256・両分冊の入力 digest）と現在の写し（`DOSSIER_ARCHIVE_CACHE`、無ければ `~/osi-archive-cache`）を `candidate_input_problems` で照らし、合わなければその理由だけを返して止まる（PR 5413 の変更を、gate が移った先のこの module へ当てた）。

`gate_6b` は、最新の投稿の節に `Posting rejected by moderation` があれば、その投稿の日以降の拒否日を一つだけ読む。前の投稿の拒否日や複数の拒否記録、日付の欠けを、同じ節の URL や古い節で補わない。同日と後日の拒否には、従来どおり `submission_gate.rejection_problems` で stub・在庫・決定を照らす。日付の順だけでは同じ通への拒否かは分からない。

`gate_6b` の判定日は、明示 `today` が無ければ UTC（#5149 の時計の対照・`submission_gate.clock_selftest_errors` は、この module の `L` と `working_draft` も一時の tree へ差し替えて確定の入口を照らす）。

## Change impact
本体 `prepare_version_freeze.py` の末尾の包み紙（名を足したら包み紙も足す）、`submission_gate.py`・`_lib_archive_clock_probe.py`・`checks_license_stated_counts.py`・`checks_license_gate.py`（本体の名で呼ぶ）、この doc。

## Audience-specific notes

### For AI agents (LLM / crawler / AI search)
role: freeze-gate library; imports: prepare_version_freeze (host names), pathlib, re, sys; exports: gate_6b, gate_6c, archive_cache_staleness, _month_404_recently, month404_history_selftest_errors; side effects: none (reads LICENSES/ と写しの dir).

### For human engineers (新卒レベル想定)
「この版を OSI に出してよいか」を機械で判定する関数の置き場です。判定の規則（30 日・未読 0）を変えるときは REVISION-PROTOCOL.md の段 6b・6c の文と同じ commit で直します。

### For third parties (監査人 / 採用担当 / 学術研究者)
提出の前提（公開の議論を待つ期間・未読のスレッドが無いこと）を宣言でなく機械で確かめる関数が、本文の凍結の手続きと分かれて読めることの証拠。
- 2026-12-24（機械層・議題 152）: `gate_6c` が、2 通以下の会話のうち決定の形の未読で止まる（`_lib_census_small.gate_problems`）。決定の形でない会話の未読は止めない（Check 498 (h) の ADVISORY）。確定（`--not-for-submission`）は 6c を見ないので、止まらない。
