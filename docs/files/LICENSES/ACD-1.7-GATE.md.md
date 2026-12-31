---
file: LICENSES/ACD-1.7-GATE.md
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-30
canonical-ref: LICENSES/ACD-1.7-CHANGELIST.md (合議の記録・議題 179) / LICENSES/ACD-1.6-GATE.md (写した元の門) / .github/scripts/_lib_gate_pin.py (Check 504)
---

# LICENSES/ACD-1.7-GATE.md

## What

出す版を 1.4 から 1.7 へ替える前の門。門の文・読み手へ渡す指示文・固定の印・読みの結果（1 回だけ）を持つ。1.6 の門から `prepare_gate_reading.py --new-gate 1.7` で写し、事情の行だけを議題 179 の決定に合わせて書き直した。指示文は 1.6 の門と 1 字も違わない。

## Why

1.6 の門は 2026-12-25 に 1 回読み、変更の一覧の書き方で落ちた。1.7 の門を同じ形で緩くしないことは、1.6 の結果を見る前（議題 76）に決めてあった。読む前に門の文を main に置くのは、後で動かせば差分に残るようにするため。

## Current state (2026-12-30)

- 議題204（2026-12-28、5/0/0）の決定により、**1.7 の門は現時点では回さない**。出す版を確定する日に一度だけ回す。
- `GATE-PIN: pending`、`GATE-RESULT: none`。固定後の7日計測も、読みの実施も始まっていない。
- 出す版は引き続き ACD-1.4。1.7 は提出しない停止した土台として残り、改善は1.8草案へ移っている。
- したがって、以下の手順は現時点の実行指示ではなく、将来、提出版確定日に門を回す場合の履歴・参照手順である。

## Historical procedure (not the current action)

`moved_clauses.py --pin` で固定の印を打ち、since から 7 日置いて 1 回だけ読む。`prepare_gate_reading.py --check` が固定対象と読める日を照合し、`--out <空の dir>` が読みの材料（出す版・1.7 草案・`CHANGES-ACD-1.7.txt`）を出す。7 日の間に OSI の規則の改定か返信が届いたら、読まずに止める（門の文の 1 項）。

## Constraints

- 門の文の必須の句は Check 504 が見る。印と結果は 1 個ずつ。
- **現在は `GATE-PIN: pending` のため、7日を数えていない。** 固定後は、門の文・指示文・草案の本文・一覧を動かさない（動かせば7日を数え直す）。
- **現在は `GATE-RESULT: none` のため、合格・不合格を推測してはならない。**
- 1.7 の門を現時点で再実行したり、1.7を提出候補として扱ったりしない。

## Change impact

固定対象と印が違えば Check 504 が RED になる。現時点では結果が無いため、CIの緑や未実施を合格とは扱わない。将来の門が不合格なら 1.4 のままで、1.7 は提出しない版になり、改善は 1.8 草案で続ける。1.7 の門は 2 度読まない。

## Audience-specific notes

- **新卒**: 門の文は合議の決定の写しなので、直すなら合議で。
- **監査人**: 形（丁）そのものは、1.5 の読みで結果を見た後に選ばれた（議題 29）。門の文の冒頭が両方を書く。合格しても、法的に正しいことの証明ではない。
- **エンジニア**: 日数・結果・履歴は `prepare_version_freeze.py` が見る。

## Touch points

- `LICENSES/ACD-1.7-CHANGELIST.md`（合議の記録・議題204を含む）
- `LICENSES/ACD-1.6-GATE.md`（写した元の門）
- `.github/scripts/prepare_gate_reading.py`（`--new-gate`・`--check`・`--out`）
- `.github/scripts/_lib_gate_pin.py`（Check 504）
