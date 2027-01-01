---
file: .github/scripts/check_submission_links.py
audience: ai, human, 監査人
last-updated: 2027-01-01
canonical-ref: LICENSES/READY-TO-SUBMIT.md (人間が行うこと 4) / LICENSES/REVISION-PROTOCOL.md (ゲート 7b)
---

# .github/scripts/check_submission_links.py

## What

`ACD-1.0.submission.md` と `REVIEWERS.md` の現在のコピーから絶対 HTTP(S) URL を所在行つきで列挙し、明示した `--check` で匿名 GET の結果を診断する。AI-generated implementation。

## Why

ゲート 7b は実際に URL を取得して確認するよう求める。既存の配信検査は tracked な LICENSES のファイルを自サイトで取得するが、提出材料内の GitHub・OSI・比較ライセンスへの絶対 URL はその集合から導出されない。過去の一度の 200 確認を現在の到達性として使わず、今回の入力 SHA-256 と結果を対応させる。

## How

`python3 .github/scripts/check_submission_links.py` は通信せず JSON の一覧を返す。
`python3 .github/scripts/check_submission_links.py --check --timeout 5` は公開範囲へ GET し、HTTP 200 と本文の最初の 1 byte の存在を確認する。応答本文は保存・表示しない。

`--check` の終了 0 は対象の絶対 URL がすべてこの HTTP 検査に通った場合だけ。未取得・取得不能・200 以外・空の 200 は終了 1、入力を読めない場合は 2。一覧のみは通常 0、取得しない値を含む場合は 2 で、どちらも到達成功を意味しない。403・429・5xx や通信失敗を、リンクが恒久的に消えたという結論にしない。

## Constraints

- stdin、任意のファイル、任意の URL は受け付けない。2 文書の絶対 URL のみが対象。相対リンクは既存の索引・配信検査で別に確認する。
- 区切り付き URL は backtick、autolink、括弧の終端まで保持する。改行・空白・未閉鎖は未取得。裸の URL は空白と明示的な散文区切りで終え、非 ASCII や角括弧を消して前半の別 URL にしない。裸の `<YYYY>` で中断する場合も未取得とする。title 付き Markdown リンク、raw 非 ASCII URL などの未対応値は手で確認する。percent-encoding は保持する。
- 現行 submission の `<YYYY>-<Month>.txt` は具体的な所在ではなく雛形で、取得しない。過去の所在も一覧から消さない。行を読んで現在使う URL かどうかを判別する。
- 接続先はコードに列挙した公開 host/path の HTTPS・既定 port に限定し、userinfo・query・範囲外の redirect を送らない。Cookie、認証、環境 proxy は使わない。各 redirect は再検査し、循環・欠けた Location・複数 Location・回数超過を未確認にする。
- DNS の事前照合で非 public address を拒否するが、urllib が接続時に再解決するため接続先 IP の固定までは保証しない。任意の host を受ける fetch API として使わない。
- fragment の行き先、200 の本文が望んだ資料であること、ソフトエラーページでないこと、配信済みのメール、法的な正しさや送信可否は認定しない。実際にオーナーが書いた文面の URL は別に確認する。入力・正式な読了・GATE・投稿状態を更新しない。
- 同じ実行で HTTP 429 を受けた host への以後の要求を止める。github.com は 403 でも止める（本文を読まず、制限か権限不足かを断定しない）。元の応答は `http-status` に残し、未取得分は `not-requested` / `host-paused` に停止先と契機（`paused_host`、`paused_after`）を付ける。転送途中の取得済み hop と同一 URL のキャッシュは残す。他の host は続ける。
- 自動再試行も実行間の状態保存もしない。制限があれば再実行前にサービスの指示（Retry-After やリセット時刻）を確認して待つ。未取得はリンク切れの証拠にしない。

## Change impact

対象文書・公開所在・URL 表記を変えたときは一覧と所在行を読み直す。未取得を消すために接続範囲を自動拡張しない。

## Audience-specific notes

一覧と `--check` のモードを区別し、HTTP 結果を内容の確認やゲート達成の代わりにしない。CI では通信しない自己対照だけを回す。

## Related

`check_submission_links_selftest.py`、`check_deployed_freshness.py`、`checks_ci_verify.py` (Check 489)。
HTTP の status と redirect は [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html)、adapter は [Python urllib.request](https://docs.python.org/3/library/urllib.request.html) を参照。
