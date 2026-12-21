---
file: docs/architecture/acd-1.7-trials/015-personal-rights.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/015-personal-rights.md

## What

ACD 1.7 の試案 015。比較元は 1.6 草案 §1.5。「人格権の例示と将来取得分を分ける」ための英文と判定例を収める。

## Why

as authors or performers が現在の定義を狭める可能性を §2.5(c) と (d) に分けて審査する。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/015-personal-rights.md --version 1.6 --select 15
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は 0。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

将来創設される実演家の人格的な権利を定義から落とさない。

### For third parties

単に実演家でもある人の一般のプライバシーは §6.4 で扱う。 この試案を承認済みの条文として扱わない。
