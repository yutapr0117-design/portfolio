---
file: docs/architecture/acd-1.7-trials/021-coownership.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/021-coownership.md

## What

ACD 1.7 の試案 021。比較元は 1.6 草案 §2.1。「共有持分の例外が終わる時点を二文に分ける」ための英文と判定例を収める。

## Why

LH-68。例外は surrender に限る。独立の許諾まで保留されないか §2.7 と照合する。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/021-coownership.md --version 1.6 --select 21
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は -2。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。特に LH-108 の根拠を確認する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

B のみが未参加で A の放棄分が B に移る場合は A の持分を保留する。

### For third parties

B が既に §7.2 で拘束される場合に、新たな通知を要求しない。 この試案を承認済みの条文として扱わない。
