---
file: .github/scripts/_lib_known_limits.py
audience: ai, human, auditors
last-updated: 2026-12-14
canonical-ref: .github/scripts/checks_license_gate.py (Check 510) / .github/scripts/prepare_version_freeze.py (確定の段) / LICENSES/ACD-1.6-LEGAL-HOLES*.md (台帳)
---

# .github/scripts/_lib_known_limits.py

## What

確定の日の開示の一覧 `LICENSES/ACD-<版>.known-limits.md` が、台帳（`ACD-<版>-LEGAL-HOLES*.md`）の「残る」行（政策で残す・語で閉じない）と LH の番号で 1 対 1 かを照らす。外れは、載っていない残る行・残る行でない番号・2 度の名指しの 3 種。

## Why

議題 115 の決定 A（2026-12-13）: 確定の日に残る行を全部、英語の一覧に 1 行ずつ載せる（開いている 0 でも「開いている 0」と言うだけにしない）。44 行の載せ漏れは行の数に出ないので番号で照らす。

## How

`problems(licenses, version, required)`。確定の道具（`prepare_version_freeze.py`）は `required=True` で呼び、一覧が無いか外れがあれば止める（予行は知らせるだけ・`--despite-failed-gate` では外さない）。Check 510（ADVISORY）は `required=False` で呼び、一覧が無い間は OK の文で「まだ無い・確定で止まる・残る行 N」と名指す（無いと黙る gate にしない）。`--self-test` は doctest 10（Check 489 の表）。

## Constraints

一覧の各行の中身（効果・逆側・2 文以内）は見ない —— ドシエと合議が読む。台帳の無い版は照らさない。

## Change impact

台帳の状態の語（「残る」）や一覧の名前を変えたら、ここと Check 510 の文を直す。

## Audience-specific notes

- **ドシエ**: 一覧の下書きを置くときは、各行に台帳の LH の番号を 1 度だけ書く。
- 2026-12-23（機械層・議題 154）: 「残る行と 1 対 1」の文に、続きの冊に注の在る残る行の番号を添える。開示の一覧は行から作るので、注だけでは外向きへ流れない —— 番号を出して、一覧の項を読み直させる。
