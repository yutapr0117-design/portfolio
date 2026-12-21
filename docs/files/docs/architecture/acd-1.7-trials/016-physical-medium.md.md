---
file: docs/architecture/acd-1.7-trials/016-physical-medium.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/016-physical-medium.md

## What

ACD 1.7 の試案 016。比較元は 1.6 草案 §1.6。「媒体の所有と収録作品の権利を別の文で示す」ための英文と判定例を収める。

## Why

LH-115。除外項目を増やすと他の非列挙権が入るとの反対解釈を招くため、列挙の外に区別だけを置く。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/016-physical-medium.md --version 1.6 --select 16
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は +12。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

原画の画像を献呈しても原画の引渡しを求められない。

### For third parties

原画の複製や配布まで禁止されたとは読まない。 この試案を承認済みの条文として扱わない。
