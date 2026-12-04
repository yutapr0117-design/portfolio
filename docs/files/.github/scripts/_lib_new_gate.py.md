---
file: .github/scripts/_lib_new_gate.py
audience: ai, human, auditors
last-updated: 2026-12-04
canonical-ref: .github/scripts/prepare_gate_reading.py (--new-gate の入口) / .github/scripts/_lib_gate_pin.py (印と結果の形)
---

# .github/scripts/_lib_new_gate.py

## What

`prepare_gate_reading.py --new-gate V` の本体。前の版の門（ACD-<前>-GATE.md）から次の版の門の雛形を作る: GATE-TEXT と GATE-PROMPT を写して版の名（ACD-<前>・裸の <前>）だけを V へ替え、GATE-PIN は `pending`、GATE-RESULT は `none`、冒頭に写した元の path と sha256 を書く。日付・候補の名（n8 など）・議題の番号を持つ行を「読み直す行」として出す。

## Why

議題 76（2026-12-04・甲・5/0/0）で、1.6 の門は形を丁のまま 1 回読み、落ちたら 1.7 の門も同じ道具で作ると決めた。1.5 の GATE.md を版の名で置換すると、GATE-PIN と GATE-RESULT に 1.5 の sha と結果が残る —— 確定の道具が版の名だけを置換して適用の面に 1.4 の条番号を残したのと同じ型。

## How (usage)

```bash
python3 .github/scripts/prepare_gate_reading.py --new-gate 1.6       # LICENSES/ACD-1.6-GATE.md を書く（既に在れば止まる）
python3 .github/scripts/prepare_gate_reading.py --self-test-new-gate  # 7 対照（Check 489 の表）
```

## Constraints

- 提出対象（ACD-1.4 など）の版の名と § の番号は替えない。
- 門の文の中身（合格の条件・落ちたときの扱い）は合議で決めるので道具は直さない —— 読み直す行を出すだけ。1.5 の門の写しで試すと 3 行（n8 の候補名・議題 29・模型の行）。
- 既に次の版の門が在れば何も書かずに止まる（門は版ごとに 1 つ・書き換えない）。

## Change impact

印と結果の形（`_lib_gate_pin.PIN` / `RESULT`）が変わったら、pending と none の書き方を合わせる。

## Audience-specific notes

- 統合: 門の時機（全部の束が閉じ CoC の改定の束 0 を当てた後）に回し、門の文を合議で読み直し、mirror を足し、読む 7 日前に `moved_clauses.py --pin`。
