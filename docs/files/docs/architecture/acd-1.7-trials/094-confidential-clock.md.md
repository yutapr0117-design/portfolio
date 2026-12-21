---
file: docs/architecture/acd-1.7-trials/094-confidential-clock.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/094-confidential-clock.md

## What

ACD 1.7 の試案 094。比較元は 1.6 草案 §10.4。「秘密投稿の公開日と当初の権利保有日を区別する」ための英文と判定例を収める。

## Why

OpenAI Codex が生成した未採用の比較案で、人も法律家も起草していない。提出する本文 (どの版の ACD) の一部ではなく、1.7 は確定していない。議題 137 で形を変えずに材料として受けた。採否は 1.7 の作業場が議題 136 の物差しで決める。

機密とのラベル自体を条件にしない。遡及が第三者に常に効くという判断を避け、§7.2 の限度を残す。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/094-confidential-clock.md --version 1.6 --select 94
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は 0。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。特に LH-106 の根拠を確認する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

秘密下の投稿が後に収録されて公開された場合、当初の投稿日に保有した権利を判定対象とする。

### For third parties

秘密投稿を取り込まずに対象作品だけを先に公開しても、この特則を起動しない。 この試案を承認済みの条文として扱わない。
