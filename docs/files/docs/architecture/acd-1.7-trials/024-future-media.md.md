---
file: docs/architecture/acd-1.7-trials/024-future-media.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/024-future-media.md

## What

ACD 1.7 の試案 024。比較元は 1.6 草案 §2.2。「将来の方式を含む許諾を短くする」ための英文と判定例を収める。

## Why

LH-10。方式の明示で強行法上の問題を解決したとは扱わない。OSD 2 のソース入手可能性も別途確認する。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/024-future-media.md --version 1.6 --select 24
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は -1。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

将来登場する実行環境への移植を許す。

### For third parties

列挙された二形式だけに他の表現形式を限定しない。 この試案を承認済みの条文として扱わない。
