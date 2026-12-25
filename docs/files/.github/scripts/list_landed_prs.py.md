---
file: .github/scripts/list_landed_prs.py
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-25
canonical-ref: .github/scripts/bundle_trial_prs.py (束ねる側の道具)
---

# .github/scripts/list_landed_prs.py

## What

開いている PR を、差の file の blob をいまの main と比べて仕分け、「閉じるだけ」（中身が全部 main に在る）の番号を出す。

## Why

束の PR に取り込んだ個別の PR は、束が main に入っても開いたまま残る。題や記号で「入った」と数えると、後から直した PR や、束が落とした PR を閉じてしまう。

## How (usage)

`python3 .github/scripts/list_landed_prs.py --heads codex/ acd17/ --out close.txt`。頭の一致する branch だけを見る。`gh` と `git fetch` を使うので、CI では `--self-test` だけを回す（Check 489）。

## Constraints

番号を出すだけで、閉じない・コメントしない。head の ref が GitHub から消えた PR は「head が無い」に分け、手で比べる。

## Change impact

`bundle_trial_prs.fetch_heads` は、取れた番号ではなく**消えた番号**を返す。返り値の意味を変えたら、この道具も直す。

## Audience-specific notes

- **統合**: 閉じるのは 1 つの session だけで、15 秒の間隔で行う（GitHub の二次制限はアカウント単位）。「字が違う」の PR は、差を読んでから決める。
