---
file: docs/architecture/acd-1.7-trials/026-combination-paths.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/026-combination-paths.md

## What

ACD 1.7 の試案 026。比較元は 1.6 草案 §2.3。「設計・文書・合理的予想の三経路を並列にする」ための英文と判定例を収める。

## Why

§10.4 だけで適用した献呈者には §2.3 末尾の限定を優先する。設計主体の変更が生じる読みを確認する。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/026-combination-paths.md --version 1.6 --select 26
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は +3。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。特に LH-44 の根拠を確認する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

設計書にない周辺機器でも、合理的な組合せが予想される場合を残す。

### For third parties

単に同じ媒体へ入れただけの無関係な機器は含めない。 この試案を承認済みの条文として扱わない。
