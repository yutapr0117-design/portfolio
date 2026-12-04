---
file: .github/scripts/_lib_freeze_despite.py
audience: ai, human, auditors
last-updated: 2026-12-04
canonical-ref: .github/scripts/prepare_version_freeze.py (--despite-failed-gate) / LICENSES/ACD-1.5-GATE.md / LICENSES/FROZEN.md
---

# .github/scripts/_lib_freeze_despite.py

## What

確定の道具の口 `--despite-failed-gate <議題>` の判定（`despite_failed_gate`）と自己検査（`selftest_errors`・6 対照）。門（ACD-N.M-GATE.md）の読みで落ちた版を、提出しない適用の版として確定してよいかを決め、凍結の冒頭に書く 1 箇条（落ちた日・無い HIGH の数・議題の番号・提出の候補でない）を返す。

## Why

議題 66（2026-12-04）: オーナーの依頼「リポジトリへの適用も凍結した ACD-1.5」と、同じ日の門の読みの不合格（席 A の無い HIGH 2）を両立させる。確定の道具は 1.5 を門の不合格と EFFECT-DIFF の印の無さで止める（議題 18・29・31）ので、明示の口を足した。落ちた事実は消さない —— 凍結の冒頭・FROZEN.md・against #332 に書く。

## How

- 通すのは「門に落ちている」と、落ちた門では書かない EFFECT-DIFF の印の無さ・印の high の問題だけ。ほかの止め（一覧が固定の後に動いた・仕分けの無い差・基準の版・読み手の数）は残す。
- 条件: `--not-for-submission` と併用・議題の行が合議の記録（ACD-*-CHANGELIST*.md）に在る・GATE-RESULT が落ちた結果・草案の本文の body-sha256 が GATE-PIN の値と一致する（門で読まれた本文そのもの）。

## Constraints

- 合格した門には使わない（合格なら印を書いて標準の道で確定する）。
- 提出の版の確定には使えない（`--not-for-submission` が無ければ止まる）。

## Change impact

口が通す止めの種類を増やすときは、自己検査の「ほかの止めは残す」の対照を一緒に直す。

## Audience-specific notes

- 統合: 確定の日は `python3 .github/scripts/prepare_version_freeze.py --date <UTC の日> --not-for-submission --despite-failed-gate 66`。
