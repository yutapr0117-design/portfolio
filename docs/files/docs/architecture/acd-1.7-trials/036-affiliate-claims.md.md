---
file: docs/architecture/acd-1.7-trials/036-affiliate-claims.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/036-affiliate-claims.md

## What

ACD 1.7 の試案 036。比較元は 1.6 草案 §2.5。「支配する請求と関係会社の独立した請求を区別する」ための英文と判定例を収める。

## Why

LH-1。§6.1 の例外を消さずに支配の要件を明確にする。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/036-affiliate-claims.md --version 1.6 --select 36
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は +6。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

別会社が保有していても献呈者が不行使を約束できる請求には §1.7 の支配を当てる。

### For third parties

資本関係があるだけで別会社の独立した権利を処分しない。 この試案を承認済みの条文として扱わない。
