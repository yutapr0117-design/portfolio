---
file: docs/architecture/acd-1.7-trials/023-modified-binaries.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/023-modified-binaries.md

## What

ACD 1.7 の試案 023。比較元は 1.6 草案 §2.2。「改変ソースからビルドした成果物の配布を明記する」ための英文と判定例を収める。

## Why

§1.8 が object code を Result から除外するため、配布の根拠を直接示す。第7冊 T456 との方向の違いを比較する。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/023-modified-binaries.md --version 1.6 --select 23
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は +12。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

利用者は改変済みソースからビルドした実行形式を配れる。

### For third parties

その例示から未改変のバイナリや非ソフト作品の許諾を排除しない。 この試案を承認済みの条文として扱わない。
