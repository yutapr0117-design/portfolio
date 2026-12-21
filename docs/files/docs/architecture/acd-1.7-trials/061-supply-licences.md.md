---
file: docs/architecture/acd-1.7-trials/061-supply-licences.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/061-supply-licences.md

## What

ACD 1.7 の試案 061。比較元は 1.6 草案 §6.1。「供給行為から生じ得る黙示の許諾を残す」ための英文と判定例を収める。

## Why

§2.3 の解釈と個別の供給の効果を切り離す。preserves が法定の範囲を広げないか確かめる。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/061-supply-licences.md --version 1.6 --select 61
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は -3。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。特に LH-75 の根拠を確認する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

製品を供給した行為自体に由来する別の許諾は留保される。

### For third parties

本文だけを根拠に明示範囲外の特許許諾を作らない。 この試案を承認済みの条文として扱わない。
