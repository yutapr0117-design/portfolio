---
file: .github/scripts/fetch_osi_watch.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-06
canonical-ref: LICENSES/PEER-REVIEW-WATCH.md (取得の分担) / LICENSES/OSI-APPROVAL-PLAN.md §3.8 (行動規範の改定の検出) / LICENSES/OSI-EVENTS-2026-10.md (取り込みログ)
---

# .github/scripts/fetch_osi_watch.py

## What

**OSI の監視対象 10 URL を 1 回取り、前回との差を出す手動の道具。** 両リストの今月と先月のアーカイブ、行動規範の 2 ページ、公式 FAQ、議事録の一覧、決定記録 API、ブログを取る。byte ではなく意味のある値（行動規範と FAQ の Last modified、議事録の最新日、記事の最新日）で比べる。

## Why

日次の取得は 2026-10-30 に止まった。手順が取得役の session の中にしか無く、session の終了とともに消えたためである。行動規範の改定の検出は `OSI-APPROVAL-PLAN.md` §3.8 が 1.4 の確定の前提に置くので、次のセッションが手順を作り直さなくても回せるようにした。

## How

```sh
python3 .github/scripts/fetch_osi_watch.py            # 既定は ~/osi-fetch/watch
python3 .github/scripts/fetch_osi_watch.py <保存先>
```

保存先の `<日付>/` に生データと `summary.json` を、`baseline.json` に前回の値を置く。初回は全部「新しい対象」と出る。

`--to-cache` は今回の実行で取得できた月次アーカイブだけを `DOSSIER_ARCHIVE_CACHE`（既定 `~/osi-archive-cache`）へコピーする。保存先は必要なら作る。同じ日の古いファイルが残っていても、今回の取得に失敗した対象はコピーしない。
**取得成功と監視項目の解析成功は別である。** 行動規範・FAQ の更新日、議事録のリンク、ブログの記事日付を読めない取得物は `取得失敗 SummaryUnavailable` と表示し、終了コード 1 を返す。生データは原因を調べるために保存するが、正常な前回の基準値は更新しない。書式の変更やエラーページが続いても「変化なし」の根拠にしない。日付を読めた場合も、日付だけを比べる代理指標であって本文全体が不変という保証ではない。


## Constraints

- **CI に入れない**（`PEER-REVIEW-WATCH.md` §5）。Mac で動くセッションが手で回す。
- **opensource.org は 1 並列・8 秒間隔で、URL を足さない。** 一括取得で Cloudflare に遮断された実害がある。403 が出たらその日は再試行しない。
- まだ取得できたことのない今月の月次アーカイブの404は、最初の投稿前の可能性として区別する。404は「投稿が無い」の証拠ではなく、取得できなかったという事実であり、基準値・cacheは更新しない。先月・通常ページ・以前に取得できた対象の404や、403・429・500等のHTTPエラーは取得失敗として終了コード1にする。
- **分析はしない。** 変化があれば生データの場所を register の担当へ渡す。

## Change impact

監視対象を足すときは `PEER-REVIEW-WATCH.md` の方針と合わせる。行動規範の URL が変わったら `summarize` の正規表現も確かめる。

## Audience-specific notes

- **AI**: 1 日 1 回まで。変化が無い日は `OSI-EVENTS` に 1 行足す。
- **監査人**: `baseline.json` は取得できた値だけで更新する。失敗した日の値で基準を上書きしない。

`python3 -m doctest .github/scripts/fetch_osi_watch.py` で、今月の未取得404と、先月・通常ページ・以前の成功後の404・500を対照できる。
