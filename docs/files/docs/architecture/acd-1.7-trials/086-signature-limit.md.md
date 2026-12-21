---
file: docs/architecture/acd-1.7-trials/086-signature-limit.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/086-signature-limit.md

## What

ACD 1.7 の試案 086。比較元は 1.6 草案 §10.2。「通知の署名採用と法定方式の充足を区別する」ための英文と判定例を収める。

## Why

LH-42。特定国の署名要件の充足や権利移転への優先を断定しない。§5.3 の主張制限を弱めないか検討する。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/086-signature-limit.md --version 1.6 --select 86
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は +7。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

署名として採用する意思は本人による適用通知について示される。

### For third parties

第三者が転記しただけの通知に本人の署名を推定しない。 この試案を承認済みの条文として扱わない。
