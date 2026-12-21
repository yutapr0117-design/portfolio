---
file: docs/architecture/acd-1.7-trials/099-steward-assignment.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/099-steward-assignment.md

## What

ACD 1.7 の試案 099。比較元は 1.6 草案 §10.6。「管理者の交代と利用者の既得の許諾を切り離す」ための英文と判定例を収める。

## Why

OpenAI Codex が生成した未採用の比較案で、人も法律家も起草していない。提出する本文 (どの版の ACD) の一部ではなく、1.7 は確定していない。議題 137 で形を変えずに材料として受けた。採否は 1.7 の作業場が議題 136 の物差しで決める。

B12・LH-109。本文の著作権そのものの移転とは区別する。§10.7 により作品の条件は別に決まる。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/099-steward-assignment.md --version 1.6 --select 99
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は +12。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

正当な前任者が任命した後任者を特定できる。

### For third parties

役職の移転だけを根拠に古い版の利用許諾を再交渉させない。 この試案を承認済みの条文として扱わない。
