---
file: docs/architecture/acd-1.7-trials/041-human-edits.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/041-human-edits.md

## What

ACD 1.7 の試案 041。比較元は 1.6 草案 §3.2。「自動生成部分と人が追加した部分を区別する」ための英文と判定例を収める。

## Why

B15。人の寄与が分離不能な場合の著作物性を決める定義に変えない。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/041-human-edits.md --version 1.6 --select 41
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は +11。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

一部のみ自動生成したソースでも由来を調べず利用できる。

### For third parties

手作業の追加部分に権利が存在しないと断定しない。その部分への許諾は独立に残る。 この試案を承認済みの条文として扱わない。
