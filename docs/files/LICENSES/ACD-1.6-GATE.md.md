---
file: LICENSES/ACD-1.6-GATE.md
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-19
canonical-ref: LICENSES/ACD-1.6-CHANGELIST-2.md (合議の記録・議題 76) / LICENSES/ACD-1.5-GATE.md (写した元の門) / .github/scripts/_lib_gate_pin.py (Check 504)
---

# LICENSES/ACD-1.6-GATE.md

## What

出す版を 1.4 から 1.6 へ替える前の最後の門。門の文・読み手へ渡す指示文・固定の印・読みの結果（1 回だけ）を持つ。1.5 の門（丁）から `prepare_gate_reading.py --new-gate 1.6` で写し、議題 76 の決定に合わせて門の文を書き直した。

## Why

1.5 の門は 2026-12-04 に 1 回読み、変更の一覧の書き方（E98〜E105）で落ちた。1.6 では門の形を**読む前に**決め、1.6 が落ちたときの 1.7 の門の形まで先に決めた（議題 76）—— 結果を見てから門を選ぶ型（`against-2.md` #332）を重ねないため。門の文を読みの何か月も前に main に置くのは、後で門の語を動かせば差分に残るようにするため。

## How (usage)

読むのは全部の束が閉じた後に 1 回で、`moved_clauses.py --pin` で打つ固定の印（GATE-PIN）の since から 7 日を置く（印と since は門の file の GATE-PIN の行が持つ）。門の文の 1 項は「OSI の行動規範の改定を読んで束 0 を当てた後」と書くが、議題 103 の 5 項が、1 項自身の口（「改定が長く出なければ、時機は別の議題で決め直す」）を使って門の時機の条件から外した —— 門の文は 1 字も変えていない（変えれば 7 日を数え直す）。改定を取り込むことは、`license-review` へ送る時機の条件（議題 98 の (2)）として残る。`prepare_gate_reading.py --check` が固定対象と読める日を照合し、`--out <空の dir>` が読みの材料（出す版・1.6 草案・`CHANGES-ACD-1.6.txt`）を出す。束ごとの比べ読み（not-a-gate）は `prepare_effect_reading.py` で別に回し、その結果は門の読み手に渡さない。

## Constraints

- 門の文の必須の句は Check 504 が見る。印と結果は 1 個ずつ。
- 印が pending の間は日数を数えていない（Check 504 は許す）。
- 読みの結果が在れば数え直せない。

## Change impact

固定対象と印が違えば Check 504 が RED になる。読みの後は本文も一覧も動かさない。落ちたら 1.4 のまま、1.6 は提出しない版で、改善は 1.7 草案で続け、1.6 の門は 2 度読まない。1.7 の門は同じ形で、緩くしない。

## Audience-specific notes

- **新卒**: pending の間は日数を数えていない。門の文は合議の決定の写しなので、直すなら合議で。
- **監査人**: 形（丁）そのものは 1.5 の読みで結果を見た後に選ばれた門（議題 29）で、1.6 はそれを読む前に引き継いだ —— 門の文の冒頭が両方を書く。
- **エンジニア**: 日数・結果・履歴は `prepare_version_freeze.py` が見る。

## Touch points

- `LICENSES/ACD-1.6-CHANGELIST-2.md`（合議の記録・議題 76）
- `LICENSES/ACD-1.5-GATE.md`（写した元の門）
- `.github/scripts/prepare_gate_reading.py`（`--new-gate`・`--check`・`--out`）
- `.github/scripts/_lib_gate_pin.py`（Check 504）
