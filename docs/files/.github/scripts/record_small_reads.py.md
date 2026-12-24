---
file: .github/scripts/record_small_reads.py
audience: ai, human, auditors
last-updated: 2026-12-24
canonical-ref: LICENSES/SMALL-THREAD-CANDIDATES.txt / LICENSES/READ-THREADS*.txt / LICENSES/READ-THREADS-LOG.md / LICENSES/AS-OF.md / .github/scripts/_lib_census_small.py / .github/scripts/record_read.py
---

# .github/scripts/record_small_reads.py

## What

2 通以下の会話（`LICENSES/SMALL-THREAD-CANDIDATES.txt` の行）の読了を、節ごとの表（tsv: 始まりの日付・件名・読んだ節）からまとめて READ-THREADS へ写す道具。AS-OF の「2 通以下の会話」の行の数と、READ-THREADS-LOG の項目（節ごとに 1 つ）も書く。

## Why

議題 152（2026-12-23）で母数に入った 179 本は、年の帯ごとに 4 人が節でまとめて読んだ。`record_read.py` は 1 回に 1 本で、毎回 census を回し、AS-OF の「直近の 1 件」と LOG を動かすので、1 本ずつ写すと 170 回になる（採掘の相談）。

## How

表の行ごとに 3 つを照らす: 日付と件名が固定の一覧に在る・写しにその日付に始まるその件名の会話がちょうど 1 つ在る・節の欄が空でない。1 行でも外れたら、何も書かずに全部の外れを出して止まる。通った行を、会話の始まりの年で選んだ READ-THREADS の冊へ、日付の位置に差し込む（3 列目は写しの中の最後の通の時刻）。既に在る行は飛ばす。`--dry-run` は書かずに、写す行の数と AS-OF の数の動きと LOG の項目を出す。

## Constraints

写しが要る（`DOSSIER_ARCHIVE_CACHE`・Mac だけ）。一覧の外の会話は扱わない（`record_read.py` で 1 本ずつ）。AS-OF の 3 通以上の行は触らない。写すのは「読んだ」という記録で、読んだ事実の証明ではない。節がその会話を実際に引いているかは照らさない。

## Change impact

READ-THREADS・READ-THREADS-LOG・AS-OF・行数の表を書く。書いた後の数は Check 498 (h) が一覧と読了から導いて照らす。self-test（doctest 5 例）は Check 489 の表が回す。

## Audience-specific notes

- **AI**: 表の日付と件名は、固定の一覧の行の字のまま書く。先に `--dry-run` で外れを見る。
- **監査人**: LOG の項目は節ごとに 1 つで、件名と日付の一覧を持つ。節の末の Message-ID の一覧と突き合わせられる。
