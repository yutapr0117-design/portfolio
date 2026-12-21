---
file: docs/architecture/acd-1.7-trials/027-contribution-snapshot.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/027-contribution-snapshot.md

## What

ACD 1.7 の試案 027。比較元は 1.6 草案 §2.3。「組合せ対象の版を投稿ごとに特定する」ための英文と判定例を収める。

## Why

T448 と比較。時点だけでなく組合せ対象を先に独立させる。(b) の学習経路に時点を持ち込まない。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/027-contribution-snapshot.md --version 1.6 --select 27
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は -21。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。特に LH-132・LH-133・LH-44 の根拠を確認する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

投稿後、初回収録前に追加された機能は収録時の対象に含める。

### For third parties

一度も収録されない別の投稿は、採否決定時でなく投稿時で固定する。 この試案を承認済みの条文として扱わない。
