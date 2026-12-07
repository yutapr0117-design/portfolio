---
file: .github/scripts/backfill_read_through.py
audience: ai, human, auditors
last-updated: 2026-12-08
canonical-ref: LICENSES/READ-THREADS.txt (埋める行) / .github/scripts/census_decision_statements.py (late_after_read)
---

# .github/scripts/backfill_read_through.py

## What

READ-THREADS の旧い行（3 列目「どの通まで読んだか」の無い行）に、3 列目を埋める。値は、その行が初めて READ-THREADS*.txt に足された commit の時刻より前の、その会話の最後の通の時刻（UTC・分の単位）。`--apply` が無ければ書かずに出す。

## Why

#8193（2026-12-07）で census が「読了の後に届いた通のある会話」を数え、ゲート 6c が止めるようになったが、それより前の 950 行には 3 列目が無く判定できなかった（統合の案）。埋めると、2026-12-07 時点で 943 行が埋まり、読了の後の通は 1 件（Apertus の 5 通目）になった。

## How

`DOSSIER_ARCHIVE_CACHE=~/osi-archive-cache python3 .github/scripts/backfill_read_through.py [--apply]`。出力の「commit との差が 72 時間未満の行」は、読んだ後・commit の前に届いた通を「読んだ」に入れている見込みが高い行（甘い向き）で、差の小さい順に並ぶ。

## Constraints

commit は読んだ後なので、読んだ時点から commit までに届いた通も「読んだ」に入る（甘い向き）。写しに会話の無い行（件名の綴りの違いなど）は埋めない。

## Change impact

READ-THREADS は採掘の記録なので、`--apply` は採掘が回し、甘い向きの候補の行を読みの節と突き合わせて見直す。

## Audience-specific notes

- **採掘**: 回した後に `census_decision_statements.py threads` の「読了の後に届いた通のある会話」を見る。読んだ通なら `record_read.py --through <時刻>` で 3 列目を進める。
