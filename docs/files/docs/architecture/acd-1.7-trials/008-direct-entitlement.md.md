---
file: docs/architecture/acd-1.7-trials/008-direct-entitlement.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/008-direct-entitlement.md

## What

ACD 1.7 の試案 008。比較元は 1.6 草案 §2.4。「中間配布者を経由しない許諾の起点を分ける」ための英文と判定例を収める。

## Why

§1.12 の素材別時点と §4.2 の法定承諾を併読する。両許諾で対象となる権利の有無は別々に判定する。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/008-direct-entitlement.md --version 1.6 --select 8
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は -3。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。特に LH-31 の根拠を確認する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

再配布者が消滅しても受領者は献呈者から直接の許諾を主張できる。

### For third parties

後で追加されたファイルに、プロジェクト開始日から遡って許諾があったとは扱わない。 この試案を承認済みの条文として扱わない。
