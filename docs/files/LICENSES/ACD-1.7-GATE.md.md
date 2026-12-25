---
file: LICENSES/ACD-1.7-GATE.md
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-25
canonical-ref: LICENSES/ACD-1.7-CHANGELIST.md (合議の記録・議題 179) / LICENSES/ACD-1.6-GATE.md (写した元の門) / .github/scripts/_lib_gate_pin.py (Check 504)
---

# LICENSES/ACD-1.7-GATE.md

## What

出す版を 1.4 から 1.7 へ替える前の門。門の文・読み手へ渡す指示文・固定の印・読みの結果（1 回だけ）を持つ。1.6 の門から `prepare_gate_reading.py --new-gate 1.7` で写し、事情の行だけを議題 179 の決定に合わせて書き直した。指示文は 1.6 の門と 1 字も違わない。

## Why

1.6 の門は 2026-12-25 に 1 回読み、変更の一覧の書き方で落ちた。1.7 の門を同じ形で緩くしないことは、1.6 の結果を見る前（議題 76）に決めてあった。読む前に門の文を main に置くのは、後で動かせば差分に残るようにするため。

## How (usage)

`moved_clauses.py --pin` で固定の印を打ち、since から 7 日置いて 1 回だけ読む。`prepare_gate_reading.py --check` が固定対象と読める日を照合し、`--out <空の dir>` が読みの材料（出す版・1.7 草案・`CHANGES-ACD-1.7.txt`）を出す。7 日の間に OSI の規則の改定か返信が届いたら、読まずに止める（門の文の 1 項）。

## Constraints

- 門の文の必須の句は Check 504 が見る。印と結果は 1 個ずつ。
- 印が pending の間は日数を数えていない。固定した後は、門の文・指示文・草案の本文・一覧を動かさない（動かせば 7 日を数え直す）。
- 読みの結果が在れば数え直せない。

## Change impact

固定対象と印が違えば Check 504 が RED になる。落ちたら 1.4 のままで、1.7 は提出しない版になり、改善は 1.8 草案で続ける。1.7 の門は 2 度読まない。

## Audience-specific notes

- **新卒**: 門の文は合議の決定の写しなので、直すなら合議で。
- **監査人**: 形（丁）そのものは、1.5 の読みで結果を見た後に選ばれた（議題 29）。門の文の冒頭が両方を書く。合格しても、法的に正しいことの証明ではない。
- **エンジニア**: 日数・結果・履歴は `prepare_version_freeze.py` が見る。

## Touch points

- `LICENSES/ACD-1.7-CHANGELIST.md`（合議の記録）
- `LICENSES/ACD-1.6-GATE.md`（写した元の門）
- `.github/scripts/prepare_gate_reading.py`（`--new-gate`・`--check`・`--out`）
- `.github/scripts/_lib_gate_pin.py`（Check 504）
