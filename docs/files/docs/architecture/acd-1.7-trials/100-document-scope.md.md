---
file: docs/architecture/acd-1.7-trials/100-document-scope.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/100-document-scope.md

## What

ACD 1.7 の試案 100。比較元は 1.6 草案 §10.7。「本文書の改変規則をソフトの改変条件から切り離す」ための英文と判定例を収める。

## Why

OpenAI Codex が生成した未採用の比較案で、人も法律家も起草していない。提出する本文 (どの版の ACD) の一部ではなく、1.7 は確定していない。議題 137 で形を変えずに材料として受けた。採否は 1.7 の作業場が議題 136 の物差しで決める。

作品の一部にライセンスの引用がある場合は §1.2 の除外と合わせて判定する。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/100-document-scope.md --version 1.6 --select 100
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は -5。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。特に LH-63 の根拠を確認する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

ライブラリの改変版に文書用の名称変更制限を適用しない。

### For third parties

ライセンス本文自体を改変して配る場合は §10.5 の対象に残す。 この試案を承認済みの条文として扱わない。
