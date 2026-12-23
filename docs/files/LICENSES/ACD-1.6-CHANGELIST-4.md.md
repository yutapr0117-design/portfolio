---
file: LICENSES/ACD-1.6-CHANGELIST-4.md
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-23
canonical-ref: LICENSES/ACD-1.6-CHANGELIST.md / LICENSES/ACD-1.6-CHANGELIST-3.md / LICENSES/ACD-1.6-CHANGELIST-5.md / LICENSES/README.md
---

# LICENSES/ACD-1.6-CHANGELIST-4.md

## What

1.6 の CHANGELIST の 4 冊目。合議の記録の議題 117 からの行の置き場。議題 117〜129 の 13 行は 3 冊目から 1 字も変えずに移した（2026-12-17）。議題 148 までの決定の行が在る（議題 149 からは 5 冊目・2026-12-23）。議題 104〜116 と頭の節「束 L の語数と隙の重さ」は 3 冊目、議題 68〜103 は 2 冊目。

## Why

3 冊目は議題 129 の決定の行で 143,095 バイトになり、byte の advisory（Check 495・140,000）を越えた。予算を上げて黙らせず、1・2・3 冊目と同じ型で新しい側の行を出した（統合の依頼・2026-12-17）。

## How (usage)

議題 117〜148 の決定を引くときはこの冊を名指す。新しい議題の行は 5 冊目の表の末へ足す（この冊は advisory の手前で、以後は育たない）。

## Constraints

行は無改変。合議の記録の道具は `ACD-*-CHANGELIST*.md` の glob で各冊を読む。

## Change impact

元の冊の合議の記録の節の冒頭と、3 冊目・5 冊目の冒頭がこの冊を指す。`LICENSES/README.md` の索引に 1 行。

## Audience-specific notes

- 監査人: 移した 13 行（61,289 バイト・sha256 3cde3f51cd42…）は 3 冊目の行と同じ byte（git の差で確かめられる）。
