---
file: .github/scripts/_lib_archive_clock_probe.py
audience: ai, human, 監査人
last-updated: 2026-11-30
canonical-ref: .github/scripts/prepare_version_freeze.py / .github/scripts/fetch_osi_watch.py / .github/scripts/checks_license_stated_counts.py
---

## What

`archive_clock_selftest_errors()` は、一時資料とmock時計による10場面×UTC/JSTの20条件を照合し、誤りを返す。既存 Check 498(h2) が呼ぶ。

## Why

取得側は月と日別フォルダをJSTで作る。読む側が実行環境の日付を使うと、最新の404や成功を見落とし、古い404を根拠にcacheの欠落を通すことがある。mtimeの暦も、明示 `today` だけでは固定されない。

## How

同一瞬間のUTC/JST、月境界、取得日のmtime、明示日付、JST翌日の404と取得成功、期限切れの404、月初3日の猶予と4日目を照合する。ファイルと日別観測はすべて一時領域に作る。

## Constraints

実取得・実cache・固定資料・censusのpin・正式な読みは実行しない。ここで確認するのは内部の取得記録と検査の暦の一致であり、アーカイブサーバーの月区切りや未取得範囲の完全性ではない。

## Change impact

取得側の記録基準を変えたら、producerとconsumerを同時に見直す。提出待期のUTC判定とは別の記録基準である。

## Audience-specific notes

- 誤りの件数は機械的な暦の対照であり、アーカイブの全件取得や審査上の十分性を証明しない。
