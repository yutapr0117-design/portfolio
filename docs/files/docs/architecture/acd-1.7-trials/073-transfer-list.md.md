---
file: docs/architecture/acd-1.7-trials/073-transfer-list.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/073-transfer-list.md

## What

ACD 1.7 の試案 073。比較元は 1.6 草案 §7.5。「譲渡対象の列挙から特許出願を独立させる」ための英文と判定例を収める。

## Why

OpenAI Codex が生成した未採用の比較案で、人も法律家も起草していない。提出する本文 (どの版の ACD) の一部ではなく、1.7 は確定していない。議題 137 で形を変えずに材料として受けた。採否は 1.7 の作業場が議題 136 の物差しで決める。

LH-117(i)。§7.2(b) の参照先と一緒に検査する。enforcement right が独立の行使権を正確に指すか、担保設定時点も含め確認する。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/073-transfer-list.md --version 1.6 --select 73
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は -16。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。特に LH-110・LH-114・LH-122・LH-82 の根拠を確認する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

出願のまま移転した場合にも後に §2.5(b) が届き得るものを対象に残す。

### For third parties

§5.6 で限られた部分を超えて別素材の全権利を拘束しない。 この試案を承認済みの条文として扱わない。
