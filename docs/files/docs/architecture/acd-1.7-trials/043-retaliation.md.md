---
file: docs/architecture/acd-1.7-trials/043-retaliation.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/043-retaliation.md

## What

ACD 1.7 の試案 043。比較元は 1.6 草案 §4.1。「反訴を含む訴訟時の権利継続を特許にも明示する」ための英文と判定例を収める。

## Why

B10。[Apache 2.0 §3](https://opensource.org/license/apache-2.0) の訴訟時の特許終了と比較する。防御手段を持たない献呈者の負担も示す。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/043-retaliation.md --version 1.6 --select 43
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は +7。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

利用者が特許反訴をしても、それだけで §2.3 の許諾は終了しない。

### For third parties

請求項自体の満了後まで権利の存続を約束しない。 この試案を承認済みの条文として扱わない。
