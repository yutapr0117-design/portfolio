---
file: docs/architecture/acd-1.7-trials/025-mixed-training.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/025-mixed-training.md

## What

ACD 1.7 の試案 025。比較元は 1.6 草案 §2.3。「複数資料から得た特徴に量の下限を置かない」ための英文と判定例を収める。

## Why

B10。量と由来を分ける。「量を問わない」が §2.3(b) の他の要件まで外すなら保留する。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/025-mixed-training.md --version 1.6 --select 25
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は -1。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

大量のコーパス中の一行が特徴の由来なら使用量だけで排除しない。

### For third parties

一行読んだという事実だけで由来を肯定しない。 この試案を承認済みの条文として扱わない。
