---
file: .github/scripts/_lib_ci_probe_table.py
audience: ai, human (新卒), 監査人
last-updated: 2026-12-29
canonical-ref: docs/files/.github/scripts/checks_ci_verify.py.md (Check 489 の判定の code) / docs/architecture/file-size-budget.md (Check 365)
---

# .github/scripts/_lib_ci_probe_table.py

## What
Check 489（版確定日に手で回す道具が今の tree で動く・BLOCKING）が回す「道具の引数と期待の出力の正規表現」の表 `tools489(draft_version)` だけを持つ data module。AI-generated implementation。

## Why
別の AI の道具の PR のほぼ全部がこの表に 1 行ずつ足すので、`checks_ci_verify.py` が 2026-12-02 の束ね（別の AI の道具の PR 約 120 本）で 1,007 行になり Check 365（1 file 1,000 行の BLOCKING）を越えた。表（data）と判定の code は変わる理由が違うので分けた。行の中身は変えていない（作業中の草案の path と版だけを引数で受ける）。

## How (usage)
`checks_ci_verify.py` の 489 の節が `tools489(_current_draft_version())` を呼び、各行の道具を `sys.executable` で走らせ、終了コード 0 と期待の正規表現の一致を見る。道具の自己検査の flag を足した PR は、この表に 1 行を足す。

## Constraints

- **表は並列に回す（`run_rows`・2026-12-03）**: consistency 1 回の過半がこの表の 142 本を 1 本ずつ回す部分だった（手元 約 110 秒 → 16 並列で 16 秒・consistency 全体は約 55 秒）。8 並列で 3 回回して全行が通り、repo の file の変化 0 を確かめた。workers は `CHECK489_WORKERS`（1 で直列）か CPU の数。時間切れの行と `SLOW_SECONDS`（30 秒）を越えた行は全部が終わった後に 1 本だけで回し直し、時間切れは 1 本でも上限を越えたときだけ失敗、489d は 1 本の時間で鳴らす（並列の混みで揺れない）。**新しく足す行は、repo の file を書き換えて戻す形にしない**（並列で他の行の「source bytes unchanged」を壊す）—— 一時の dir で回す。
- C1〜C7 の対象外（配信するサイトに載らない道具）。
- 機械強制: Check 489（表の各行）・Check 108（この doc との対）・Check 52 / 365（行数）。
- 期待の正規表現は「0 件で黙って終わる」形を通さない（`[1-9]\d* passed` など）。件数を固定する行は、対照を足す PR が同じ commit で直す。
- `generate_gap_census.py --self-test` は現行の取得12件と公表時の出典を使う取得6件を合わせ、18件の成功を求める。実際の SPDX への通信は行わない。

## Change impact
`checks_ci_verify.py` の 489 の節（表を回す code）、この doc。行を足すのはこの file だけ。

## Audience-specific notes

### For AI agents (LLM / crawler / AI search)
role: data table for Check 489; exports: tools489(draft_version) -> tuple[(argv list, regex str)]; side effects: none.

### For human engineers (新卒レベル想定)
「確定の日に手で回す道具が壊れていないか」を CI が毎回確かめるための一覧です。道具に自己検査を足したら、ここに「どう呼ぶか」と「成功したら何が出るか」を 1 行足します。

### For third parties (監査人 / 採用担当 / 学術研究者)
提出の材料を作る道具が当日に動くことを、宣言でなく毎回の実行で確かめている一覧。

- 2026-12-23（機械層・#12374 の CHECK_TIMING の初めての内訳を受けて）: `run_rows` は 5 つ目に、並列のときの重い順の 5 行（秒, 行）を返す。CI の consistency の 113 秒のうち 54 秒がこの表で、手元の直列の秒は CI の並列の秒と順が違う。どの行を削るかは、CI の log の 489 の OK の行の末に出るこの数で決める。数は括弧の外に置く（`_lib_defer489._OK` が括弧の中の 2 つの数を読む・doctest で照らす）。
- 2026-12-23（機械層）: `run_rows` が表の道具へ `CHECK489_OFFLINE=1` を渡す（表の道具は網を呼ばない・手元と CI で同じ道を通す）。list_open_items の本体の行の正規表現は「Check 489 の中では gh を呼ばない」の行まで求める（env が子に届かなくなれば鳴る・mutation 1 本）。
- 2026-12-23（機械層・議題 152）: 表に `_lib_census_small.py --self-test`（doctest 8 例）を足した。
- 2026-12-24（機械層）: 表に `record_small_reads.py --self-test`（doctest 5 例）を足した。
- 2026-12-24（機械層・議題 157）: 表に `index_received_items.py --self-test`（分け方の doctest 9 例）を足した。
- 2026-12-24（機械層）: 表に `_lib_snapshot_forms.py --self-test`（doctest 5 例）を足した。
- 2026-12-25（機械層・議題 155）: 表に `census_board_minutes.py --self-test`（doctest 7 例）を足した。
- 2026-12-24（機械層）: 表に `_lib_authoring_ai.py --self-test`（doctest 15 例）と `bundle_trial_prs.py --self-test`（回した数と通った数が同じ）を足した。
- 2026-12-25（機械層）: `find_stale_absence.py --self-test` の数を 114 → 115 にした（`heads` の doctest 1 例）。
- 2026-12-25（機械層）: 表に `_lib_minutes_pages.py --self-test`（13 例）を足し、`census_board_minutes.py` の数を 7 → 9 にした。
- 2026-12-25（機械層・議題 173）: 表に `check_changes_by_clause.py --self-test`（10 例）を足した。
- 2026-12-25（機械層）: 表に `_lib_freeze_history.py --self-test`（8 例）を足した。
- 2026-12-25（機械層）: 表に `_lib_draft_quotes.py --self-test`（9 例）を足した。
- 2026-12-25（機械層・議題 178）: 表に `docs/architecture/acd-1.7-trials/packs-1225/rebuild_packs.py` と `packs-1225-2/extract_packs.py` の `--self-test` を足した（`.github/scripts` の外の道具・path は `../../` で書く）。系列が増えても行を直さなくてよい形にした。
- 2026-12-28（機械層）: `acd-1.7-trials/packs-*/extract_packs.py` は、置いた時点で自動で表に入る（束を受けるたびに行を足さない）。系列の数は dir の `.xz` の数から導くので、`packs.json` から 1 系列を落とすと鳴る。
- 2026-12-26（Claude Duet）: `check_changes_by_clause.py --self-test` の例の数を 30 にした（`number_refs` の例）。
