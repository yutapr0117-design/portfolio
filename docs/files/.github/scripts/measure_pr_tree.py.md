---
file: .github/scripts/measure_pr_tree.py
audience: ai, human, auditors
last-updated: 2026-12-14
canonical-ref: .github/scripts/measure_trial.py (試作の前後の測り) / .github/scripts/_lib_known_limits.py (510) / .github/scripts/_lib_legal_holes.py (504)
---

# .github/scripts/measure_pr_tree.py

## What

PR の head を `git merge-tree` でいまの main と重ねた木から、草案と台帳の冊を取り出し、main と並べて数を出す: 衝突の有無・語数（size()・上限と余白）・文の長さ（平均・中央値・最長・45 語超の割合と文の数）・468ah の肯定の約束の gap・閉じた根拠の外れ（504）・台帳の残る行（510）。`--limits <path>` で known-limits の下書きとの 1 対 1、`--full` で merge した木の consistency（一時の commit から worktree を作り、終わったら消す・ref は作らない）。

## Why

2026-12-14、古い base の PR（Claude Duet の #8858）の file をそのまま測ると、間に main へ入った議題 115 の採用の語を消した草案を測った。git の 3-way merge は採用の語を戻さないので、merge した木で測る。議題 113〜117 の測りで毎回手で組んでいた手順を 1 つにした。

## How

`python3 .github/scripts/measure_pr_tree.py <PR か branch か commit> [--limits <path>] [--full]`（branch は origin から取る・2026-12-18 から —— PR が開く前の採用 branch を測るのに、手で組んだ worktree が衝突で作られず古い checkout を測りかけたため）／`--self-test`（doctest 9・Check 489 の表）。

比較に使う main と PR の commit を表示する。衝突時は衝突記号や両案を語数に含めないよう、表と `--full` の実行を省き、終了コード 1 を返す。merge-tree の異常、作業中の草案が一意でない場合、両側の草案の版が違う場合は 2。衝突がなければ、通常は 0、`--full` では consistency の終了コードを返す。

## Constraints

表の数は main の版の道具で数える。PR が道具も変えるなら、PR の道具での結果は `--full` の consistency が出す。試作の置き換えの対を当てる測り（候補の欄・片落ち・再開の候補）は measure_trial の役。

## Change impact

台帳・上限の印・文の切り方の道具を変えたら、`numbers()` の取り出す冊と数え方を合わせる。

## Audience-specific notes

- **統合・本文**: 材料や外の PR の数を票の前に揃えるときに回す。
