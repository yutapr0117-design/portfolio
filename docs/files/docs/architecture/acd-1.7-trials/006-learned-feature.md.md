---
file: docs/architecture/acd-1.7-trials/006-learned-feature.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/006-learned-feature.md

## What

ACD 1.7 の試案 006。比較元は 1.6 草案 §2.3。「学習した特徴と単なる入力履歴を区別する」ための英文と判定例を収める。

## Why

LH-24・54。teaches と embodies は独立に残す。由来の立証責任を新設する読みなら不採用。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/006-learned-feature.md --version 1.6 --select 6
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は +1。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。特に LH-32 の根拠を確認する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

複数教材のうち一つから得た特徴にも、由来があれば混合だけで適用を拒まない。

### For third parties

バッチに含めただけで独立に備わっていた特徴は、学習・抽出の経路に入れない。 この試案を承認済みの条文として扱わない。
