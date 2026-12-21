---
file: docs/architecture/acd-1.7-trials/003-upstream-conditions.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/003-upstream-conditions.md

## What

ACD 1.7 の試案 003。比較元は 1.6 草案 §2.2。「上流の条件を受領者に転記しない範囲を決める」ための英文と判定例を収める。

## Why

LH-135。条件を含む再許諾を認める読みより狭い。上流からの直接許諾と §6.1 を併読する。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/003-upstream-conditions.md --version 1.6 --select 3
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は +14。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。特に LH-134 の根拠を確認する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

上流が通知付きの再許諾しか許さない部分に、ACD 単独で無条件の再許諾が届くとは扱わない。

### For third parties

同じ配布物の自作部分は §2.2 の許諾から落とさない。 この試案を承認済みの条文として扱わない。
