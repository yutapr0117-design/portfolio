---
file: docs/architecture/acd-1.7-trials/095-coverage-record.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/095-coverage-record.md

## What

ACD 1.7 の試案 095。比較元は 1.6 草案 §10.4。「除外箇所と一部当事者の表示を三文に分ける」ための英文と判定例を収める。

## Why

OpenAI Codex が生成した未採用の比較案で、人も法律家も起草していない。提出する本文 (どの版の ACD) の一部ではなく、1.7 は確定していない。議題 137 で形を変えずに材料として受けた。採否は 1.7 の作業場が議題 136 の物差しで決める。

二文目以降の主語が再配布者へずれないようにする。直後の That undertaking が三文全体を受けることも検査する。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/095-coverage-record.md --version 1.6 --select 95
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は -11。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。特に LH-130 の根拠を確認する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

三人のうち一人だけが適用しない素材について、その部分と該当者を特定できる。

### For third parties

未特定者が残る場合に、匿名の人の実名の新規公開を求めない。 この試案を承認済みの条文として扱わない。
