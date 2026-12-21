---
file: docs/architecture/acd-1.7-trials/053-waiver-objects.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/053-waiver-objects.md

## What

ACD 1.7 の試案 053。比較元は 1.6 草案 §5.2。「末尾の either が指す行為を具体化する」ための英文と判定例を収める。

## Why

LH-65。either を無条件の放棄と読む場合との差を調べる。法定の制限まで消滅させない。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/053-waiver-objects.md --version 1.6 --select 53
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は +2。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

目的の条件を満たす場合に権利管理情報の変更も対象になる。

### For third parties

先の文が許可しない虚偽表示の改変まで放棄する読みを防ぐ。 この試案を承認済みの条文として扱わない。
