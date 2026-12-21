---
file: docs/architecture/acd-1.7-trials/081-inbound-notice.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/FROZEN.md / .github/scripts/measure_trial_book.py
---

# docs/architecture/acd-1.7-trials/081-inbound-notice.md

## What

ACD 1.7 の試案 081。比較元は 1.6 草案 §1.11。「投稿先・内容・事前表示を独立した文で判定する」ための英文と判定例を収める。

## Why

T431・T442 との比較。投稿者・通知を表示した場・献呈する本人の三者を混同しない。事前に表示されたことと読了を分ける。

## How (usage)

リポジトリのルートで実行する。

```sh
python3 .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/081-inbound-notice.md --version 1.6 --select 81
```

## Constraints

適用中の許諾と提出先は `LICENSES/FROZEN.md` で確認する。試案の番号は共同の試作台帳の番号と独立している。

## Change impact

単独適用での語数差は -12。比較元または置換を変えたら、語数と文の長さ、条の参照、台帳の引用、テストの照合箇所を再計測する。特に LH-20・LH-74・LH-96 の根拠を確認する。

## Audience-specific notes

### For AI agents

前後の英文を同じ条に一度だけ適用する。採用候補の組合せは同時に測り直す。

### For human engineers

招待制の場で収録用に送り、送信前に特許を含む通知が示された投稿を拾う。

### For third parties

送った後に自動返信で知った条件だけでは投稿扱いしない。 この試案を承認済みの条文として扱わない。
