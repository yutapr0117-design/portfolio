---
file: docs/architecture/acd-1.7-trials/044-source-freedom.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/044-source-freedom.md

## What

ACD 1.7 の試案 044。比較元は 1.6 草案 §4.2。「ソース提供義務の不在とソース配布の自由を両立させる」ための英文と判定例を収める。

## Why

第7冊 T456 の削除案と比較。通知一般を notify と訳し直すことで情報提供の射程が狭まらないか検討する。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/044-source-freedom.md --version 1.6 --select 44
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は +8。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

利用者は編集に使うソースを配布でき、バイナリを配るたびに ACD 独自の提供義務を負わない。

### For third parties

入手手段のないバイナリだけの製品が OSD 2 を満たすとの認定には用いない。 この試案を承認済みの条文として扱わない。
