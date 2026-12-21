---
file: docs/architecture/acd-1.7-trials/051-measure-source.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/051-measure-source.md

## What

ACD 1.7 の試案 051。比較元は 1.6 草案 §5.2。「技術的手段の不行使と積極的許可の主体を分ける」ための英文と判定例を収める。

## Why

LH-4・61。誰が設置したかと、誰が複製を公開したかを混同しない。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/051-measure-source.md --version 1.6 --select 51
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は +6。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

第三者が設けた措置でも、献呈者自身の不行使の約束の対象になり得る。

### For third parties

第三者に対する積極的な許可の取得を意味しない。後段の設置主体の限定を残す。 この試案を承認済みの条文として扱わない。
