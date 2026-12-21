---
file: docs/architecture/acd-1.7-trials/085-notice-sufficiency.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/085-notice-sufficiency.md

## What

ACD 1.7 の試案 085。比較元は 1.6 草案 §10.2。「通知と本文の同封を別の要件として扱わない」ための英文と判定例を収める。

## Why

OpenAI Codex が生成した未採用の比較案で、人も法律家も起草していない。提出する本文 (どの版の ACD) の一部ではなく、1.7 は確定していない。議題 137 で形を変えずに材料として受けた。採否は 1.7 の作業場が議題 136 の物差しで決める。

§10.1 の識別方法を前提とする。§4.2 により再配布者に通知義務は生じない。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/085-notice-sufficiency.md --version 1.6 --select 85
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は -10。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

版を明示した通知だけで全文を同封しない適用を認める。

### For third parties

名称だけで版を特定できず識別子もない場合まで十分としない。 この試案を承認済みの条文として扱わない。
