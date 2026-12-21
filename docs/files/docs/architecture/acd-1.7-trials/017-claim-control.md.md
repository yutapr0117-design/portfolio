---
file: docs/architecture/acd-1.7-trials/017-claim-control.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/017-claim-control.md

## What

ACD 1.7 の試案 017。比較元は 1.6 草案 §1.7。「特許の許諾権限とその他の請求の支配を分ける」ための英文と判定例を収める。

## Why

支払の発生と支払の履行を混同しない。§2.3 における支配と保有を分離して読む。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/017-claim-control.md --version 1.6 --select 17
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は -1。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。特に LH-3 の根拠を確認する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

第三者への支払義務を生じる許諾しかできなければ支配の要件を満たさない。

### For third parties

自己所有の請求項が支配されなくても §2.5(b) の不行使は別に検討する。 この試案を承認済みの条文として扱わない。
