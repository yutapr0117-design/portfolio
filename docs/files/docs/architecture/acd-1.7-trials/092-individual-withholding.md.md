---
file: docs/architecture/acd-1.7-trials/092-individual-withholding.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/092-individual-withholding.md

## What

ACD 1.7 の試案 092。比較元は 1.6 草案 §10.4。「最長文を本人別の適用・転送・留保に分ける」ための英文と判定例を収める。

## Why

OpenAI Codex が生成した未採用の比較案で、人も法律家も起草していない。提出する本文 (どの版の ACD) の一部ではなく、1.7 は確定していない。議題 137 で形を変えずに材料として受けた。採否は 1.7 の作業場が議題 136 の物差しで決める。

T441・442・457 の比較対象。転送した部分の除外は献呈者となる範囲にも掛かること、代理権と表示時期の両方を確認する。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/092-individual-withholding.md --version 1.6 --select 92
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は -22。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。特に LH-2・LH-35 の根拠を確認する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

共同投稿の A が特許だけを留保したら A の適用全体を外し、B の適用は残す。

### For third parties

通常の配布に付した一般的な注意書きは §10.2 の判定に戻し、投稿時の特別な留保として扱わない。 この試案を承認済みの条文として扱わない。
