---
file: .github/scripts/_lib_freeze_extra_lists.py
audience: ai, human, auditors
last-updated: 2026-12-04
canonical-ref: .github/scripts/prepare_version_freeze.py (確定の道具) / LICENSES/ACD-1.6-CHANGELIST.md (合議の記録・議題 80)
---

# .github/scripts/_lib_freeze_extra_lists.py

## What

確定の日に、作業中の版の 2 つ目以降の差の一覧（`CHANGES-ACD-<版>-FROM-<基準>.txt`）を、file ごとに別の冊 `ACD-<版>-CHANGELIST-FROM-<基準>.md` の付録へ逐語で写し（CHANGELIST の末尾には案内の節）、file を「凍結した」と知らせる pointer にし、LICENSES/README.md の索引に行を足し（Check 459）、両方の mirror を作る。

別の冊にした理由: CHANGELIST に足すと確定の日に 1,000 行（Check 365）を越えた（2026-12-04 の予行: #7525 を重ねて 1,010 行）。

## Why

議題 80（丙・2026-12-04）で、1.0 からの差は `CHANGES-ACD-1.6.txt`（1.4 からの差）と別の file に置くと決めた。確定の道具は `CHANGES-ACD-<版>.txt` だけを付録へ写して pointer にしていたので、2 つ目の file は確定の日に作業中の一覧のまま残り、凍結した版の記録から落ちる（議題 80 の条件・本文 → 機械層）。

## How (usage)

`prepare_version_freeze.py` が確定の日に呼ぶ。自己検査は `python3 .github/scripts/prepare_version_freeze.py --self-test-extra-lists`（4 対照・Check 489 の表）。

## Constraints

- 拾うのは `CHANGES-ACD-<版>-FROM-<数.数>.txt` の形だけ（版を決め打ちしない）。
- 次版の 2 つ目の一覧は作らない（作るかは本文が決める）。

## Change impact

付録の見出しの形（「## 付録: 確定時点の <file>（逐語）」）を変えたら、付録を読む Check と照らす。

## Audience-specific notes

- 機械層: 確定の予行（rehearse_version_freeze）で 2 つ目の file が付録に入り pointer になることを見る。
