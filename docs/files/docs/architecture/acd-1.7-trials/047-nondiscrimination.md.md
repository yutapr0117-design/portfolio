---
file: docs/architecture/acd-1.7-trials/047-nondiscrimination.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/047-nondiscrimination.md

## What

ACD 1.7 の試案 047。比較元は 1.6 草案 §4.2。「商業目的も含め利用分野への制限を否定する」ための英文と判定例を収める。

## Why

OpenAI Codex が生成した未採用の比較案で、人も法律家も起草していない。提出する本文 (どの版の ACD) の一部ではなく、1.7 は確定していない。議題 137 で形を変えずに材料として受けた。採否は 1.7 の作業場が議題 136 の物差しで決める。

§6.2 と併読する。技術を独立した項目にして OSD 10 に照らす。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/047-nondiscrimination.md --version 1.6 --select 47
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は +3。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

商用の競合サービスも非営利の研究者と同じ許しを受ける。

### For third parties

商業利用の例示だけを根拠に、第三者の商標利用の許可を与えない。 この試案を承認済みの条文として扱わない。
