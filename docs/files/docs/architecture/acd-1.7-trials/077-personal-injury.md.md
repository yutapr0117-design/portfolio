---
file: docs/architecture/acd-1.7-trials/077-personal-injury.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/077-personal-injury.md

## What

ACD 1.7 の試案 077。比較元は 1.6 草案 §8.2。「過失による身体損害と独立した不正行為の例外を分離する」ための英文と判定例を収める。

## Why

OpenAI Codex が生成した未採用の比較案で、人も法律家も起草していない。提出する本文 (どの版の ACD) の一部ではなく、1.7 は確定していない。議題 137 で形を変えずに材料として受けた。採否は 1.7 の作業場が議題 136 の物差しで決める。

LH-12。免責本文の変更につき各法での有効性は未判定。前半の過失要件が後半の詐欺に及ばないことを確認する。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/077-personal-injury.md --version 1.6 --select 77
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は +5。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。特に LH-87 の根拠を確認する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

身体損害を伴わない詐欺についても責任制限の例外に含める。

### For third parties

過失による財産損害すべてを (a) で除外したとは扱わない。(b) は別途適用する。 この試案を承認済みの条文として扱わない。
