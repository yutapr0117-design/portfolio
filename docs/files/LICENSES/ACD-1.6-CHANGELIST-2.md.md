---
file: LICENSES/ACD-1.6-CHANGELIST-2.md
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-06
canonical-ref: LICENSES/ACD-1.6-CHANGELIST.md / LICENSES/README.md
---

# LICENSES/ACD-1.6-CHANGELIST-2.md

## What

1.6 の CHANGELIST の 2 冊目。合議の記録の前半（議題 68〜81・2026-12-04 の決定の行）を、元の冊から 1 字も変えずに移した置き場。議題 82 から下の行は元の冊に在る。

## Why

元の冊は 2026-12-06 に議題 90 の行を足して byte の advisory（Check 495・140,000）を越えた。advisory を上げず、1.5 で議題 0〜30 を `ACD-1.5-CHANGELIST-3.md` へ移したのと同じく、古い議題の行を 2 冊目へ出した（CLAUDE.md の安全網の規律 (8)）。

## How (usage)

議題 68〜81 の決定を引くときはこの冊を名指す。行の中の「この冊」「下の節」は元の冊を指したまま読む（無改変のため）。新しい議題の行はここには足さない（3 冊目の表の末へ）。

## Constraints

行は無改変。合議の記録の道具（`_lib_agenda_refs.py`・`list_open_items.py`・`_lib_legal_holes.py`）は `ACD-*-CHANGELIST*.md` の glob で両方の冊を読む。

## Change impact

元の冊の合議の記録の節の冒頭がこの冊を指す。`LICENSES/README.md` の索引に 1 行。議題 70・76・80 を「ACD-1.6-CHANGELIST.md の合議の記録」と名指していた canonical-ref（GATE とその写し・道具の写し 2 本）をこの冊へ直した。

## Audience-specific notes

- 監査人: 移した 14 行の byte は元の冊の行と同じ（git の差で確かめられる）。
