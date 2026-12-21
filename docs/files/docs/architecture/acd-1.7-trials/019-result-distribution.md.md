---
file: docs/architecture/acd-1.7-trials/019-result-distribution.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/019-result-distribution.md

## What

ACD 1.7 の試案 019。比較元は 1.6 草案 §1.9。「自動処理後に人が行う結果の配布を明示する」ための英文と判定例を収める。

## Why

§2.3(b) の対象行為にも効く。manual の明記が従前より広いなら方針変更として扱う。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/019-result-distribution.md --version 1.6 --select 19
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は +7。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

人が選別して手渡した出力も Computational Use に含める。

### For third parties

手作業で作った無関係の文書が自動的に Result になることはない。 この試案を承認済みの条文として扱わない。
