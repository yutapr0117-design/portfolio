---
file: docs/architecture/acd-1.7-trials/045-offer-acceptance.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/045-offer-acceptance.md

## What

ACD 1.7 の試案 045。比較元は 1.6 草案 §4.2。「承諾が法的に必要なときだけ申込みを使う」ための英文と判定例を収める。

## Why

LH-70。成立と拘束の両方を残す。利用が必ず承諾になると強めない。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/045-offer-acceptance.md --version 1.6 --select 45
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は -5。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

法が承諾を要する場面で全員に申込みがある。

### For third parties

その要否と無関係に署名やクリックを必須にしない。 この試案を承認済みの条文として扱わない。
