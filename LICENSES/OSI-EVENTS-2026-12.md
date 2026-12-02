---
file: LICENSES/OSI-EVENTS-2026-12.md
audience: オーナー（一次読者）/ 次のセッションの実装者 / 自走停止を監視する他セッション
last-updated: 2026-12-02
reachable-via: OSI-EVENTS-2026-10.md
canonical-ref: LICENSES/PEER-REVIEW-WATCH.md（何を取りに行き何を取りに行かないかの方針） / LICENSES/OSI-EVENTS-2026-10.md（2026-10-04〜11-30 の取り込みログ・読み方の規律） / LICENSES/REVIEWERS.md（Status の last read は取得の行と同じ PR で・Check 499）
---

# OSI 関連イベント —— 取り込みログ（2026-12 から）

`OSI-EVENTS-2026-10.md` の続き。前の冊は 2026-10-04〜2026-11-30 の行を持ち、byte の advisory（Check 495・130,000）を越えたので 2026-12-01 の行からここに足す。**読み方の規律（3 つ）・イベント一覧・常設の観測対象・「この file が establish しないこと」は前の冊に在り、ここでも同じに読む。** 日次の取得は `fetch_osi_watch.py --to-cache` → census → 取得の行と `REVIEWERS.md` の Status の last read を同じ PR で（Check 499 は `OSI-EVENTS-*.md` の全冊から取得の行を集める）。

## 取り込みログ（新しい行を下へ足す）

| 日付（UTC） | 対象 | 取れたもの | 取れなかったもの・理由 | ACD への還元 |
| :-- | :-- | :-- | :-- | :-- |
| 2026-12-01（03:33 UTC・Mac の統合役（新しい 5 人・ref 501364）が日次の取得で 1 回取得・`fetch_osi_watch.py --to-cache`）| 受け渡しブランチは変わらず | — | **日次の取得: `license-discuss` の 11 月に新着 4 通・blog に新記事 1 件 —— どれも ACD への返信ではない**（道具の出力 *変化: license-discuss_2026-November `586e9e24` → `42947dd5`・oso_blog `2026-11-26T10:57:43+00:00` → `2026-11-30T19:10:56+00:00` / 新しい対象: 12 月の両アーカイブは HTTP 404（まだ無い）*）。新着 4 通は (1) 2026-11-28 "[DISCUSS] FL-Copyleft License v1.0 - lightweight copyleft proposal"（163.com の差出人・コンパイラ向けの軽い copyleft の提案）、(2) 2026-11-30 Piana 氏（理事）の返信（本文は見ていないと断り、記述だけから「派生物かどうかは起草者が決められない・copyleft の範囲は決められる」「GPLv3 §8 に初回違反の治癒の期間が既に在る」「名前の制限はライセンスの中身か・商標法に委ねる形がある」と問う —— 新しい提案に決める側が最初に当てる物差しの実例）、(3) 2026-11-30 "[DISCUSS] Supernova Horizon License v0.2.0 — revised public-review"（11-24 の v0.1.0 の改訂・§6 で dataset・model weights・model outputs・prompts を software の許諾から切り離す）、(4) 2026-11-30 Landley 氏の FL-Copyleft への返信（決める側ではない・「私的な改変と使用は元から制限されていない・それを許す license は要るのか」）。`license-review` の 11 月は `4d716bda` のまま（1 通）。blog の新記事は "ATO 2026: The Latest on Public Policy and Open Source"（2026-11-30・Nick Vidal 氏・本文は未読・逐語は未照合）。議事録の一覧（2026-09-24）・承認済みの API（`a1d1471f`）・行動規範の 2 頁と FAQ は前回（11-30 00:47 UTC）と同じ。10 月のアーカイブは道具の対象外（今月と先月だけ）。census の写しへ 11 月を置き直して回し直した値は **候補 848 本・未読 1 本**（FL-Copyleft のスレッド・B1 の語が決める側の文に当たる）—— 採掘が読んで `READ-THREADS-LOG.md` と `AS-OF.md` の行を更新する |
| 2026-12-02（00:24 UTC・Mac の統合役（ref 501364）が日次の取得で 1 回取得・`fetch_osi_watch.py --to-cache`・`~/Downloads` の権限障害のため job dir の全履歴 clone から）| 受け渡しブランチは変わらず | — | **日次の取得: blog に新記事 1 件 —— ACD への返信なし**（道具の出力 *取得できた対象の変化: oso_blog `2026-11-30T19:10:56+00:00` → `2026-12-01T15:17:29+00:00` / 新しい対象: なし / 取れなかったもの: 12 月の両アーカイブ（HTTP 404・まだ無い）*）。両リストの 11 月は前回（12-01 03:33 UTC）と同じ（license-review `4d716bda`・license-discuss `42947dd5`）。議事録の一覧（2026-09-24）・承認済みの API（`a1d1471f`）・行動規範の 2 頁と FAQ も同じ。blog の新記事は "ATO 2026: The State of Open Source AI"（2026-12-01・Nick Vidal 氏・本文は OSI Open Source AI Fellow の Gabriel Toscano 氏の講演の transcript）—— web-fetch の agent の読み（写しは rounds/ に置いていない・逐語は未照合）では、審査の手順そのものにも AI が書いた投稿・ライセンスの方針にも触れない。触れるのは、Hugging Face の約 300 万のモデルのライセンスの調べ、Open MDW を「AI モデルのために作られた最初のライセンス」として OSI に承認を申請中と述べる 1 か所（10 月の講演の時点で「2 か月ほどで決まる」）、Q&A の「weights は米国法の下では一般に著作権の対象にならない」の答え。B15（対象・モデルと出力への伸び）の材料になりうる —— 採掘・ドシエへ回した。前日（12-01）の blog の記事 "ATO 2026: The Latest on Public Policy and Open Source"（2026-11-30・Katie Steen-James 氏の講演）は、採掘（7ffc8e）の web-fetch の読みで審査の手順・AI の投稿の方針に触れない（写しは無い・未照合）。census を写しで回し直した値は **候補 848 本・未読 0 本**（12-01 の FL-Copyleft のスレッドは PR 6126 で読了）|

## この file が establish しないこと

前の冊（`OSI-EVENTS-2026-10.md`）の同じ節と同じ: イベントの内容・アーカイブに新着が無いこと・OSI の判断の予測。
