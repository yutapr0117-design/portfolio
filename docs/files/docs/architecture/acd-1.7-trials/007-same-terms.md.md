---
file: docs/architecture/acd-1.7-trials/007-same-terms.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/007-same-terms.md

## What

ACD 1.7 の試案 007。比較元は 1.6 草案 §4.3。「改変版を同じ条件で配れることを明示する」ための英文と判定例を収める。

## Why

§5 の制約を受ける献呈者が自己の約束を取り消せるとは読ませない。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/007-same-terms.md --version 1.6 --select 7
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は +1。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

改変済みソースを ACD と同じ条件で再配布できる。

### For third parties

選択肢の明記を、自分の追加部分への自動適用と読まない。§10.2 の適用行為を別に問う。 この試案を承認済みの条文として扱わない。
