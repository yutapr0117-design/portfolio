---
file: docs/architecture/acd-1.7-trials/028-duration.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/028-duration.md

## What

ACD 1.7 の試案 028。比較元は 1.6 草案 §2.4。「権利ごとの延長と復活をまとめる」ための英文と判定例を収める。

## Why

OpenAI Codex が生成した未採用の比較案で、人も法律家も起草していない。提出する本文 (どの版の ACD) の一部ではなく、1.7 は確定していない。議題 137 で形を変えずに材料として受けた。採否は 1.7 の作業場が議題 136 の物差しで決める。

§2.1 の放棄の期間と使う語をそろえる。法定の取消権の有無は判定しない。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/028-duration.md --version 1.6 --select 28
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は -5。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

一つの対象権利が延長された場合はその期間にも許諾が続く。

### For third parties

別の特許が期間満了しても著作権の許諾期間まで短縮しない。 この試案を承認済みの条文として扱わない。
