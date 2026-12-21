---
file: docs/architecture/acd-1.7-trials/001-derivative-distribution.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/001-derivative-distribution.md

## What

ACD 1.7 の試案 001。比較元は 1.6 草案 §2.2。「派生物と編集物を配布対象にも列挙する」ための英文と判定例を収める。

## Why

LH-52・E94。§4.3 の collection と collective work の射程がずれるなら後者を再検討する。議題34の再検討案。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/001-derivative-distribution.md --version 1.6 --select 1
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は +15。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

訳したライブラリを含む編集物を元と同条件で配れる。作成だけを許す読みを退ける。

### For third parties

同梱した他社製フォントの権利まで取得する読みは §6.1 で退ける。 この試案を承認済みの条文として扱わない。
