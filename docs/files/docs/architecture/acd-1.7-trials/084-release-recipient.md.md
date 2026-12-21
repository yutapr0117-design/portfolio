---
file: docs/architecture/acd-1.7-trials/084-release-recipient.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/084-release-recipient.md

## What

ACD 1.7 の試案 084。比較元は 1.6 草案 §10.2。「受領代理人と秘密保持下の受領者を明瞭に除く」ための英文と判定例を収める。

## Why

OpenAI Codex が生成した未採用の比較案で、人も法律家も起草していない。提出する本文 (どの版の ACD) の一部ではなく、1.7 は確定していない。議題 137 で形を変えずに材料として受けた。採否は 1.7 の作業場が議題 136 の物差しで決める。

文頭の person が指すのは献呈の本人であることを確認する。§10.4 の投稿特則は残す。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/084-release-recipient.md --version 1.6 --select 84
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は +3。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。特に LH-64 の根拠を確認する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

守秘義務のない独立した一人への提供でも適用の契機になり得る。

### For third parties

委任した保管業者だけに送付しても公開の契機にしない。 この試案を承認済みの条文として扱わない。
