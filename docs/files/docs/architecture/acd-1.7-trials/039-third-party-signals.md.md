---
file: docs/architecture/acd-1.7-trials/039-third-party-signals.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/039-third-party-signals.md

## What

ACD 1.7 の試案 039。比較元は 1.6 草案 §3.1。「第三者の留保と献呈者の許しを分ける」ための英文と判定例を収める。

## Why

§6.1 と併読する。献呈者に撤回権限がある場合の直後の文を妨げないようにする。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/039-third-party-signals.md --version 1.6 --select 39
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は +10。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

ミラーが後付けしたヘッダーで献呈者の許諾を取り消せない。

### For third parties

別の権利者が自己の素材についてした独立の留保まで無効にしない。 この試案を承認済みの条文として扱わない。
