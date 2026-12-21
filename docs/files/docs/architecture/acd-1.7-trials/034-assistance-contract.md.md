---
file: docs/architecture/acd-1.7-trials/034-assistance-contract.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/034-assistance-contract.md

## What

ACD 1.7 の試案 034。比較元は 1.6 草案 §2.5。「特許行使への協力例外を献呈時の契約に固定する」ための英文と判定例を収める。

## Why

§2.2 の後発権限の拡張と異なる時間の固定を保つ。only が行使主体を制約する読みは退ける。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/034-assistance-contract.md --version 1.6 --select 34
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は +1。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。特に LH-85 の根拠を確認する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

献呈前の契約で当時義務だった協力に限り例外を認める。

### For third parties

献呈後に合意して増やした協力や任意の援助に拡張しない。 この試案を承認済みの条文として扱わない。
