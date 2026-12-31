---
file: LICENSES/OSI-EVENTS-2026-12.md
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-31
canonical-ref: LICENSES/OSI-EVENTS-2026-12.md / LICENSES/OSI-EVENTS-2026-10.md / LICENSES/PEER-REVIEW-WATCH.md / LICENSES/REVIEWERS.md
---

# LICENSES/OSI-EVENTS-2026-12.md

## What

OSI の日次取得（両リストのアーカイブ・opensource.org の 6 頁）の取り込みログの 2 冊目。2026-12-01 の行から。前の冊 `OSI-EVENTS-2026-10.md` は 2026-10-04〜11-30 の行と、読み方の規律・イベント一覧・常設の観測対象を持つ。

## Why

前の冊が byte の advisory（Check 495・130,000）を越えた（取得の行は毎日 1,000〜1,500 B 増える）。advisory を上げずに新しい冊へ出した（CLAUDE.md の安全網の規律 (8)）。

## How (usage)

統合役が毎日 00:00 UTC の後に `fetch_osi_watch.py --to-cache` を回し、census を回し直し、この冊の末尾に 1 行（日付と UTC の時刻・対象・取れたもの・取れなかったもの・ACD への還元）を足し、同じ PR で `REVIEWERS.md` の Status の last read を直す（Check 499 が時刻を照らす）。

## Current checkpoint (2026-12-31)

正本の現行ログ（main の blob `cece1a28c17b88c57a1780f2337bfec99bee212d`）には、12-29 と 12-30 のクラウド・ダブルチェック行があり、両日とも当日の日次取得行が無かったことを記録している。最後に記録された取得は 12-28 02:27 UTC。クラウドは外部を取得していないため、両日のアーカイブ・行動規範・blog・議事録の状態について、変化が無かったとは推測しない。Check 499 は記録された時刻同士を比較するため、取得停止そのものを RED としない。このミラーは要約と入口であり、行の全文・根拠・訂正は正本で確認する。

## Constraints

取得できない日は、無いことの証拠にならない（`PEER-REVIEW-WATCH.md` §3.9）。opensource.org の新しい記事は Bash の curl では取れず web-fetch の agent で読む —— 写しは rounds/ に置かないので逐語は未照合と書く。日付の欄は UTC（JST で書かない）。

## Change impact

Check 499 は `OSI-EVENTS-*.md` を glob で読むので新しい冊を自動で対象にする（機械層 ec91d6 が 2026-12-01 に実装を読んだ）。byte の予算は `docs/architecture/file-size-budget.md` の BYTE-BUDGET-DATA に 1 行（130000 / 200000）。前の冊の末尾に「この冊の閉じ」の行を置き、`REVIEWERS.md` の Status の see はこの冊を指す。

## Audience-specific notes

- **オーナー**: ACD への返信が届いたかは、この冊の最新の行と `REVIEWERS.md` の Status で見る。
- **審査者**: 12-29/30 の「取得なし」は外部の無変化を意味しない。正本の該当行と取得時刻を併読する。
- **AI（次のセッション）**: このミラーは要約であり、主張を正本の固定SHA・行へ戻してから使う。

## External boundary

OSI の License Review Process（https://opensource.org/licenses/review-process）と OSD（https://opensource.org/osd）は外部の基準・手続であり、この取り込みログや公開ミラーは OSI の採否・Board の決定・承認確率を示すものではない。
