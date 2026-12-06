---
file: .github/scripts/prepare_effect_reading.py
audience: ai, human, auditors
last-updated: 2026-12-04
canonical-ref: .github/scripts/prepare_gate_reading.py (門の読みの dir・切り方と指示文を共有する) / LICENSES/ACD-1.6-CHANGELIST-2.md (合議の記録・議題 70)
---

# .github/scripts/prepare_effect_reading.py

## What

門でない比べ読み（束ごとの効果の差の読み）に渡す dir を作る道具。作業中の草案の CHANGES の冒頭（「ACD-X -- CHANGES FROM ACD-Y (DRAFT).」）が名指す凍結版を比較元にし、previous.txt（比較元の区切り線の下）・candidate.txt（草案の区切り線の下）・listed-changes.txt（CHANGES の写し）の 3 つを置き、直近の ACD-N.M-GATE.md の GATE-PROMPT の A / B の指示文を、dir を埋めて出す。

## Why

議題 70（2026-12-04・甲・5/0/0）で、次版の草案は束で回し、束が閉じるたびに比較元と草案の 2 本だけを文脈の無い読み手 2 体に比べさせると決めた（門ではない）。1.5 の門（PR 7257）は、一覧が名指すが効果を述べない差 2 件で落ちた。errata や台帳の回帰では落ちた許し・限定が出ないので、門と同じ読み方を門の前に早く当てる。dir を手で作ると、冒頭を混ぜる・別の版を置く・門の dir と混ざる、が起きる。

## How (usage)

```bash
python3 .github/scripts/prepare_effect_reading.py --check                        # 何も書かず、組と語数と sha を言う
python3 .github/scripts/prepare_effect_reading.py --out /tmp/bundle-1-not-a-gate  # 3 つの file を書き、A / B の指示文を出す
python3 .github/scripts/prepare_effect_reading.py --self-test                    # 合成の LICENSES で 6 対照（Check 489 の表）
```

## Constraints

- GATE-PIN も GATE-RESULT も読まず書かない。読みは何度でもよい（1 回きりの門ではない）。結果は束の行（合議の記録）に、読み手・日付・HIGH の数と一覧の当たりで書く。
- dir の名に `not-a-gate` を要し、repo の中には書かない。空でない dir には書かない（書くのは prepare_gate_reading.publish_reading_directory と同じく一時 dir で作ってから置く）。
- 比較元は FROZEN.md の pin と sha が一致する凍結版だけ。CHANGES の冒頭が形に合わなければ止まる。
- 読み手（agent）は起動しない。読み手の型（Explore・A = opus・B = fable）は GATE-PROMPT の見出しの文に従う。

- **議題 71・77 の後（2026-12-04）**: 作業中の草案の CHANGES は出す版（1.4）からの差になったので、比較元は 1 つ前の凍結版（1.5）でなく出す版。1.5 からの差は一覧の 1.5-N の項として読む（統合が --check で確かめた: previous 5,879・candidate 3,534・listed 3,956 語）。上の Audience の行の数は 12-04 の確定の前のもの。
- **`--from ACD-1.0 --changes <file>`（議題 78・乙、議題 80・丙）**: 全部の束の後・門の前に 1 回、1.0 と草案を読む。比較元を名指しの凍結版（FROZEN.md の pin と照らす）にし、listed-changes.txt は 1.0 からの差の別 file（CHANGES-ACD-1.6-FROM-1.0.txt）の全文。冒頭が「ACD-1.6 -- DIFFERENCES FROM ACD-1.0 …」（本文が決めた形・IN EFFECT の有る形も受ける）でなければ止まる。議題 78 の --section（CHANGES の中の節を切り出す）は、議題 80 で 1.0 からの差を別 file にしたので置き換えた —— 1 回きりの門の経路（印の計算と読みの資料）に切り取りの論理を足さないため。

## Change impact

3 つの file の切り方と指示文は門の道具と共有している（below_rule・prompts・publish_reading_directory）。門の側を変えると、この道具の読みも同じに変わる。

## Audience-specific notes

- 統合: 束が閉じたら回して、A / B の指示文を互いに見せない 2 体に渡す。2026-12-04 に main（草案 1.5・比較元 1.4）で回し、3 つの file が門と同じ語数（5,879 / 3,479 / 2,295）になることを確かめた。
