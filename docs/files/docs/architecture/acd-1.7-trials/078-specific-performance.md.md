---
file: docs/architecture/acd-1.7-trials/078-specific-performance.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/078-specific-performance.md

## What

ACD 1.7 の試案 078。比較元は 1.6 草案 §8.2。「損害賠償の制限と約束の履行命令を区別する」ための英文と判定例を収める。

## Why

OpenAI Codex が生成した未採用の比較案で、人も法律家も起草していない。提出する本文 (どの版の ACD) の一部ではなく、1.7 は確定していない。議題 137 で形を変えずに材料として受けた。採否は 1.7 の作業場が議題 136 の物差しで決める。

§7.6 の署名や §10.4 の表示義務を対照にする。責任制限の当事者を変えない。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/078-specific-performance.md --version 1.6 --select 78
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は +2。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。特に LH-103・LH-38 の根拠を確認する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

違反で損害賠償の上限が争われても履行命令は一律に除外されない。

### For third parties

裁判所が必ず履行命令を出すとの約束を新設しない。 この試案を承認済みの条文として扱わない。
