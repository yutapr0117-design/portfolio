---
file: .github/scripts/fetch_osi_watch.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/PEER-REVIEW-WATCH.md (取得の分担) / LICENSES/OSI-APPROVAL-PLAN.md §3.8 (行動規範の改定の検出) / LICENSES/OSI-EVENTS-2026-10.md (取り込みログ)
---

# .github/scripts/fetch_osi_watch.py

## What

**OSI の監視対象 11 URL を 1 回取り、前回との差を出す手動の道具。** 両リストの今月と先月のアーカイブ、行動規範の 2 ページ、公式 FAQ、議事録の一覧、決定記録 API、ブログ、OSI の Discourse（`discuss.opensource.org/latest.json` の 1 ページ目）を取る。行動規範と FAQ は Last modified の表示に加え、main 内の文字とリンクの SHA-256 で比べる。main が無ければページ全体の文字とリンクを使う。議事録と記事の一覧は既存の最新日を比べる。

**Discourse（2026-12-21・採掘 94cc3c の依頼・統合の条件）**: 行動規範の AI の改定（オーナーの本申請の引き金の 1 つ・2026-09-09 に Nick Vidal 氏が予告）はフォーラムで先に告知されうる。要約は題の集合 `{id: [題, 最終投稿の時刻]}` で、前回の要約と比べて新しい題・最終投稿が動いた題を数え、そのうち行動規範・モデレーション・リスト・AI の投稿の方針の語に当たる題を ⚠⚠ で名指す。「AI」だけの語は OSI の AI の題（OSAID ほか）に 30 題中 7 題当たったので、告知の形（AI-generated・AI policy ほか）に絞った。取れなかった日は取れなかったと出す（告知が無い証拠にしない）。別のホストだが、12-21 の 1 回の取得は HTTP 200（JSON・30 題）で、opensource.org の遮断の型には当たらなかった。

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


2026-12-01: 更新日表示が据え置きでも本文やリンクが変われば検出する。空白の表記・HTML の属性やコメント・script/style と、main 外のメニューや footer は指紋から外す。Cloudflare のメール保護のランダムな key は復号した宛先で比べる。指紋が同じことは法的意味の同一性や未変更の証明ではない。旧来の日付だけの baseline から切り替えた最初の取得は変化として出るので、保存本文を確認する。

`--self-test-summary` は通信をせず 14 対照と実 main の保存・差分表示を一時フォルダで確認する。この部分だけを Check 489 から実行する。

## Constraints

- `--weekly-pages`（2026-12-04・議題 72・甲 5/0/0）: 審査の手順の 2 頁（`licenses/review-process`・`licenses/common-reasons-for-rejection-of-licenses`）だけを 1 並列・8 秒間隔で取り、日次と別の `weekly-baseline.json` と `weekly/<日付>/` に置く。日次の targets() には足さない（10-28 の遮断の型）。初回は `rounds/2026-09-14-osi-normative-pages-snapshot.txt` の頁の名乗る最終更新日と比べる。common-reasons は「Last modified on」の形でなく WordPress の modified-date の `<time>` でしか 日付を名乗らないので、週の 2 頁だけその形も読む（日次の頁の要約は変えない）。担当は統合（金曜の日次の後）。`--self-test-weekly` 5 対照（Check 489）。
- **外部取得を CI に入れない**（`PEER-REVIEW-WATCH.md` §5）。Mac で動くセッションが手で回す。通信のない要約の回帰検査は CI に含む。
- 取得より前に全引数を解釈する。保存先は一つ、対応する変更指定は --to-cache。未対応の --dry-run / --check、略記、余分な保存先は exit 2 で拒否し、HTTP取得・日次写し・baseline・cacheを変更しない。

月次リストの応答は、日次写し・`--to-cache` の写し・baseline の更新前に `_lib_archive_format.require_mbox` で形式を検査する。HTTP 200 でも HTML・空・ヘッダ/本文の境界を欠く通は取得失敗へ送り、既存の正常な写しと値を保つ。web記事の意味や取得済みcache全体を検証したことにはしない。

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
