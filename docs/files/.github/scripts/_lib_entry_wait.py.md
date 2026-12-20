---
file: .github/scripts/_lib_entry_wait.py
audience: ai, human, auditors
last-updated: 2026-12-20
canonical-ref: .github/scripts/check_repository_consistency.py (入口で呼ぶ) / CLAUDE.md §7 (5 人で回すための道具)
---

# .github/scripts/_lib_entry_wait.py

## What

手元の full の consistency が、先に始まった consistency の終わりを待ってから回る。待つのは opt-in のときだけで、`check_repository_consistency.py --wait-others` か、環境変数 `CONSISTENCY_WAIT=1` を使う。

待つ相手は、自分より前に始まった consistency の python の行に限る。経過秒が自分より長いもの、または同じで pid が小さいものを数え、自分と祖先（`zsh -c` の殻）は除く。15 秒ごとに数え直し、30 分で待ちきれなければ待たずに回す。待ちの行には、相手の pid と cwd、待った秒を出す。

## Why

2026-12-20 に、同じマシンで consistency が 3 本同時に回り、load が 170 を越えた。各本が自己検査を並列に起こすので、Check 489 の 60 秒の時間切れで全員の rc が 1 になり、統合の列は #9306 を 2 回止めた。

489 の 60 秒は変えない。時間切れを load で伸ばすと、確定の日（1 人で回す）に初めて落ちる遅い道具を、混んだ日に通してしまう（統合の指摘）。そこで入口で待つ。

## How

`wait_others(argv)` を consistency の頭で呼ぶ。opt-in でなければ ps も見ずに、flag を除いた argv を返す。`older_peers` は、自分より前に始まった相手だけを数える。同時に起きた 2 本が互いを数えて待ち合わない（pgrep の自己一致と同じ型を避ける）ためである。

## Constraints

既定では待たない。consistency を子として何本も起こす道具（mutation の probe・apply_mutation の対照・safe_merge の木・確定の予行）の子が互いを待てば、probe が直列になるか上限まで止まるからである。ps の行の形が変わると数えそこねるが、その場合は「0 本」に倒れ、待たない今と同じになる。

待ちは検査ではないので、待ちを無効にしても検査の中身は変わらない。mutation の帰属は待ちの行の有無で取らない（統合の指摘）。

## Change impact

consistency の file の名を変えたら、`TARGET` を直す。`--self-test` の doctest の数を変えたら、Check 489 の表（`_lib_ci_probe_table.py`）の行を直す。

## Audience-specific notes

- AI: 5 人の手元の full は `--wait-others` を付けて回す（CLAUDE.md §7）。統合の列（safe_merge）は付けない —— 列は merge の前の最後の門なので、手元の検査が列を待つ向きにする。
