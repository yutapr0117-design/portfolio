---
file: docs/architecture/acd-1.7-trials/009-new-implementation.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/009-new-implementation.md

## What

ACD 1.7 の試案 009。比較元は 1.6 草案 §2.3。「文書の教示を独立実装した場合の特許範囲を定める」ための英文と判定例を収める。

## Why

LH-95・議題105。著作権の派生物と特許上の対象を混同しない。§2.3 冒頭の Covered Material が対応しなければこの案単独では採らない。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/009-new-implementation.md --version 1.6 --select 9
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は +11。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

文書を読み、その手順からコードを独自に書いた場合も (a) の因果関係を審査する。

### For third parties

同じ機能を文書に依拠せず作った製品を、類似だけで対象にしない。 この試案を承認済みの条文として扱わない。
