---
file: docs/architecture/acd-1.7-trials/020-reservation-purpose.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/020-reservation-purpose.md

## What

ACD 1.7 の試案 020。比較元は 1.6 草案 §1.10。「権利留保を対象行為に結び付ける」ための英文と判定例を収める。

## Why

OpenAI Codex が生成した未採用の比較案で、人も法律家も起草していない。提出する本文 (どの版の ACD) の一部ではなく、1.7 は確定していない。議題 137 で形を変えずに材料として受けた。採否は 1.7 の作業場が議題 136 の物差しで決める。

§3.1 の撤回可能性と定義への該当性を別に判定する。二つの選択肢が交差していないか確認する。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/020-reservation-purpose.md --version 1.6 --select 20
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は -3。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

機械学習の開発だけを拒む信号も対象に残す。

### For third parties

単なる混雑制御で対象利用への許しに言及しないものは留保にしない。 この試案を承認済みの条文として扱わない。
