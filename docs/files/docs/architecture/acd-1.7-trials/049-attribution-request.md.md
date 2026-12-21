---
file: docs/architecture/acd-1.7-trials/049-attribution-request.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/049-attribution-request.md

## What

ACD 1.7 の試案 049。比較元は 1.6 草案 §4.4。「必須と書かれた引用要望の扱いを明瞭にする」ための英文と判定例を収める。

## Why

OpenAI Codex が生成した未採用の比較案で、人も法律家も起草していない。提出する本文 (どの版の ACD) の一部ではなく、1.7 は確定していない。議題 137 で形を変えずに材料として受けた。採否は 1.7 の作業場が議題 136 の物差しで決める。

§10.2 の narrower notice で別条件を選ぶ場面と、要望の表明を混同させない。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/049-attribution-request.md --version 1.6 --select 49
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は -1。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

必須との語を使った引用の希望だけで無記名の再配布を禁止しない。

### For third parties

他の権利者の別契約まで無条件化しない。 この試案を承認済みの条文として扱わない。
