---
file: .github/scripts/touch_last_updated.py
audience: ai, human, auditors
last-updated: 2026-12-19
canonical-ref: .github/scripts/checks_license_dossier.py (Check 461b) / .github/scripts/safe_merge.py (日付の行だけの衝突)
---

# .github/scripts/touch_last_updated.py

## What

branch が書き換えた `LICENSES/*.md`（直下だけ・Check 461b の範囲）の frontmatter の `last-updated:` を、今日の日付へ上げる。既定は 461b が鳴らす冊（今日より 14 日以上古い）だけ。`--all` は今日より古い全部。書き換えていない冊は、古くても上げない。

## Why

2026-12-18 には `LICENSES/*.md` の 70 冊ほどが 2026-12-04 以前の日付を申告していて、それらを書き換える PR は、ほぼ必ず 461b を鳴らす。同じ日に議題 130 の採用（#9147）で 2 回、手で日付を上げた（against-2 の 1 冊と、GATE ほかの 5 冊）。採用の途中の木（1c255ecf）で回すと、手で上げた commit（fa9eb626）と同じ差を出す。既定を 14 日にしたのは、その木で書き換えた 16 冊のうち 15 冊が今日より古く、全部を上げると並行の PR どうしが日付の行で衝突しやすくなるため。

## How

`python3 .github/scripts/touch_last_updated.py [--base origin/main] [--date YYYY-MM-DD] [--all] [--apply]`／`--self-test`（doctest 7・Check 489 の表）。`--apply` が無ければ上げる冊を出すだけ。commit は自分で。

## Constraints

当てる冊は、base との merge-base から HEAD までの差と、まだ commit していない差（staged を含む）。日付の既定は UTC の今日（461b も git の日付を UTC の日で取る・2026-12-19 から。それまでは両方とも手元の時刻で、JST の 0〜9 時には UTC の明日を書いていた）。

## Change impact

461b の範囲（LICENSES の直下の .md）か日数（14）を変えたら、`in_scope()` と既定の日数を合わせる。

## Audience-specific notes

- **全員**: LICENSES の冊を書き換えた PR は、push の前に 1 回回す（461b の warning を PR の後に直す往復が減る）。
