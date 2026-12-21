---
file: docs/architecture/acd-1.7-trials/010-spdx-notice.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/010-spdx-notice.md

## What

ACD 1.7 の試案 010。比較元は 1.6 草案 §10.1。「未登録時の識別子を一意にコピーできる形にする」ための英文と判定例を収める。

## Why

B11。比較元の版番号を維持した試作。1.7 化の際は通知内の全箇所を同期し、登録状況と対応する本文の提供方法を再確認する。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/010-spdx-notice.md --version 1.6 --select 10
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は -8。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

通知例の行をそのまま抽出しても識別子の後に説明句が残らない。

### For third parties

この行を公式リスト掲載の証明に使わない。§10.2 の適用の意思は別に確認する。 この試案を承認済みの条文として扱わない。
