---
file: LICENSES/ACD-1.6-CHANGELIST-3.md
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-17
canonical-ref: LICENSES/ACD-1.6-CHANGELIST.md / LICENSES/ACD-1.6-CHANGELIST-2.md / LICENSES/ACD-1.6-CHANGELIST-4.md / LICENSES/README.md
---

# LICENSES/ACD-1.6-CHANGELIST-3.md

## What

1.6 の CHANGELIST の 3 冊目。合議の記録の議題 104〜116 の行の置き場。議題 104〜116 は元の冊から 1 字も変えずに移した（2026-12-14・12-16）。議題 68〜103 は 2 冊目。2026-12-17 にここへ移し、または足した議題 117〜129 の行は、この冊が byte の advisory を越えたので同じ日に 1 字も変えずに 4 冊目 `ACD-1.6-CHANGELIST-4.md` へ移した —— 新しい決定の行は 4 冊目の表の末へ足す。頭の節「束 L の語数と隙の重さ」（束 4（長さ）との張りと、議題ごとの「採用の後の実測」の表）も、元の冊が byte の advisory（Check 495・140,000）を越えたので 2026-12-17 に 1 字も変えずにここへ移した —— 以後の採用の行もその節の表へ足す（`sync_stated_counts.py` は CHANGELIST の全冊を読むので照らしは変わらない）。

## Why

元の冊は 2026-12-14 に議題 117 の決定の行を足すと byte の上限（Check 495a・200,000）を越えるので、2 冊目と同じく古い議題の行を出した（CLAUDE.md の安全網の規律 (8)）。

## How (usage)

議題 104〜116 の決定を引くときはこの冊を名指す（議題 117 からは 4 冊目）。新しい議題の行はこの冊へ足さず、4 冊目の表の末へ足す。頭の節「束 L」の採用の行は、この冊の表へ足す。

## Constraints

行は無改変。合議の記録の道具は `ACD-*-CHANGELIST*.md` の glob で各冊を読む。

## Change impact

元の冊の合議の記録の節の冒頭がこの冊を指す。`LICENSES/README.md` の索引に 1 行。

## Audience-specific notes

- 監査人: 移した行の byte は元の冊の行と同じ（git の差で確かめられる）。
