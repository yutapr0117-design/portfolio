---
file: docs/architecture/acd-1.7-trials/022-licence-rights.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/022-licence-rights.md

## What

ACD 1.7 の試案 022。比較元は 1.6 草案 §2.1。「放棄から外すライセンス上の権利を名指す」ための英文と判定例を収める。

## Why

長い報酬列挙の後の Neither が何を指すかを明瞭にする。上流許諾の有効性を保証しない。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/022-licence-rights.md --version 1.6 --select 22
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は +3。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。特に LH-134 の根拠を確認する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

上流から取得した利用権自体は放棄の対象外に残す。

### For third parties

再許諾可能な範囲への §2.2 の作用は残す。 この試案を承認済みの条文として扱わない。
