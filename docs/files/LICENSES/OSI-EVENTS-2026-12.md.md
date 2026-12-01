---
file: LICENSES/OSI-EVENTS-2026-12.md
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: LICENSES/OSI-EVENTS-2026-10.md / LICENSES/PEER-REVIEW-WATCH.md / LICENSES/REVIEWERS.md
---

# LICENSES/OSI-EVENTS-2026-12.md

## What

OSI の日次取得（両リストのアーカイブ・opensource.org の 6 頁）の取り込みログの 2 冊目。2026-12-01 の行から。前の冊 `OSI-EVENTS-2026-10.md` は 2026-10-04〜11-30 の行と、読み方の規律・イベント一覧・常設の観測対象を持つ。

## Why

前の冊が byte の advisory（Check 495・130,000）を越えた（取得の行は毎日 1,000〜1,500 B 増える）。advisory を上げずに新しい冊へ出した（CLAUDE.md の安全網の規律 (8)）。

## How (usage)

統合役が毎日 00:00 UTC の後に `fetch_osi_watch.py --to-cache` を回し、census を回し直し、この冊の末尾に 1 行（日付と UTC の時刻・対象・取れたもの・取れなかったもの・ACD への還元）を足し、同じ PR で `REVIEWERS.md` の Status の last read を直す（Check 499 が時刻を照らす）。

## Constraints

取得できない日は、無いことの証拠にならない（`PEER-REVIEW-WATCH.md` §3.9）。opensource.org の新しい記事は Bash の curl では取れず web-fetch の agent で読む —— 写しは rounds/ に置かないので逐語は未照合と書く。日付の欄は UTC（JST で書かない）。

## Change impact

Check 499 は `OSI-EVENTS-*.md` を glob で読むので新しい冊を自動で対象にする（機械層 ec91d6 が 2026-12-01 に実装を読んだ）。byte の予算は `docs/architecture/file-size-budget.md` の BYTE-BUDGET-DATA に 1 行（130000 / 200000）。前の冊の末尾に「この冊の閉じ」の行を置き、`REVIEWERS.md` の Status の see はこの冊を指す。

## Audience-specific notes

- **オーナー**: ACD への返信が届いたかは、この冊の最新の行と `REVIEWERS.md` の Status で見る。
