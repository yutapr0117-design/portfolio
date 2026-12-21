---
file: docs/architecture/acd-1.7-trials/013-successor-role.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/013-successor-role.md

## What

ACD 1.7 の試案 013。比較元は 1.6 草案 §1.3。「承継による拘束と新たな献呈行為を区別する」ための英文と判定例を収める。

## Why

§7.2 の拘束の限度を obligations の一語で狭めるなら原文を保つ。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/013-successor-role.md --version 1.6 --select 13
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は -2。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

相続しただけの者に新しい投稿者としての表示義務を生じさせない。

### For third parties

承継後に自ら別作品へ適用した人の献呈者性を妨げない。 この試案を承認済みの条文として扱わない。
