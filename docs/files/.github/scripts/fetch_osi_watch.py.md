---
file: .github/scripts/fetch_osi_watch.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: LICENSES/PEER-REVIEW-WATCH.md (取得の分担) / LICENSES/OSI-APPROVAL-PLAN.md §3.8 (行動規範の改定の検出) / LICENSES/OSI-EVENTS-2026-10.md (取り込みログ)
---

# .github/scripts/fetch_osi_watch.py

## What

**OSI の監視対象 10 URL を 1 回取り、前回との差を出す手動の道具。** 両リストの今月と先月のアーカイブ、行動規範の 2 ページ、公式 FAQ、議事録の一覧、決定記録 API、ブログを取る。行動規範と FAQ は Last modified の表示に加え、main 内の文字とリンクの SHA-256 で比べる。main が無ければページ全体の文字とリンクを使う。議事録と記事の一覧は既存の最新日を比べる。

## Why

日次の取得は 2026-10-30 に止まった。手順が取得役の session の中にしか無く、session の終了とともに消えたためである。行動規範の改定の検出は `OSI-APPROVAL-PLAN.md` §3.8 が 1.4 の確定の前提に置くので、次のセッションが手順を作り直さなくても回せるようにした。

## How

```sh
python3 .github/scripts/fetch_osi_watch.py            # 既定は ~/osi-fetch/watch
python3 .github/scripts/fetch_osi_watch.py <保存先>
```

保存先の `<日付>/` に生データと `summary.json` を、`baseline.json` に前回の値を置く。初回は全部「新しい対象」と出る。

2026-12-01: 更新日表示が据え置きでも本文やリンクが変われば検出する。空白の表記・HTML の属性やコメント・script/style と、main 外のメニューや footer は指紋から外す。Cloudflare のメール保護のランダムな key は復号した宛先で比べる。指紋が同じことは法的意味の同一性や未変更の証明ではない。旧来の日付だけの baseline から切り替えた最初の取得は変化として出るので、保存本文を確認する。

`--self-test-summary` は通信をせず 14 対照と実 main の保存・差分表示を一時フォルダで確認する。この部分だけを Check 489 から実行する。

## Constraints

- **外部取得を CI に入れない**（`PEER-REVIEW-WATCH.md` §5）。Mac で動くセッションが手で回す。通信のない要約の回帰検査は CI に含む。
- **opensource.org は 1 並列・8 秒間隔で、URL を足さない。** 一括取得で Cloudflare に遮断された実害がある。403 が出たらその日は再試行しない。
- 今月のページの 404 は、月の最初の投稿が来るまでの正常な状態である。ただし 404 は「投稿が無い」の証拠ではなく、取得できなかったという事実である。
- **分析はしない。** 変化があれば生データの場所を register の担当へ渡す。

## Change impact

監視対象を足すときは `PEER-REVIEW-WATCH.md` の方針と合わせる。行動規範の URL が変わったら `summarize` の正規表現も確かめる。

## Audience-specific notes

- **AI**: 1 日 1 回まで。変化が無い日は `OSI-EVENTS` に 1 行足す。
- **監査人**: `baseline.json` は取得できた値だけで更新する。失敗した日の値で基準を上書きしない。
