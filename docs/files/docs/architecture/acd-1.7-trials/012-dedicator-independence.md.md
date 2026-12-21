---
file: docs/architecture/acd-1.7-trials/012-dedicator-independence.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/012-dedicator-independence.md

## What

ACD 1.7 の試案 012。比較元は 1.6 草案 §1.3。「連名の献呈で一人の不成立を他に波及させない」ための英文と判定例を収める。

## Why

LH-68。severally の法律用語としての意味が separately に置換可能かを吟味する。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/012-dedicator-independence.md --version 1.6 --select 12
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は -4。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

A の代理権が欠けても独立した B の適用を巻き戻さない。

### For third parties

共有物を単独で全て処分できるという結論は導かない。 この試案を承認済みの条文として扱わない。
