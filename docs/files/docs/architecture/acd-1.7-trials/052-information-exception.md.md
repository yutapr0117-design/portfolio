---
file: docs/architecture/acd-1.7-trials/052-information-exception.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/052-information-exception.md

## What

ACD 1.7 の試案 052。比較元は 1.6 草案 §5.2。「虚偽表示の例外を情報の改変に限定して結ぶ」ための英文と判定例を収める。

## Why

LH-65。単なる情報除去にも例外が適用されるなら原文を維持する。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/052-information-exception.md --version 1.6 --select 52
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は -2。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

識別番号の削除は情報の除去の側で扱う。

### For third parties

作者の推薦があると偽る改変は例外に残す。 この試案を承認済みの条文として扱わない。
