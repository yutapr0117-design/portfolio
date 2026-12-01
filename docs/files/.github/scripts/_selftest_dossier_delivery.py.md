---
file: .github/scripts/_selftest_dossier_delivery.py
audience: ai, human, maintainer
last-updated: 2026-12-01
canonical-ref: .github/scripts/check_deployed_freshness.py / .github/scripts/checks_ci_verify.py (Check 489)
---

# 公開資料の配信照合の対照

## What

実Gitの追跡一覧とローカルHTTPを使い、`_check_dossier_reachable()` の配信照合を16条件で検査する。

## Why

HTTPで取得できても、訂正前の資料・HTMLのエラー画面・空の応答では審査者に正しい説明が届かない。内容を捨てて終了0にする経路を検出する。

## How

`python3 .github/scripts/_selftest_dossier_delivery.py`。実REVIEWERSとSUBMISSION-MATERIALSのbytesを一時Gitへコピーし、127.0.0.1のHTTP serverで正常・変更・HTML・空・切断済み本文・改行変換・BOM・404を返す。日本語と空白/#のpath、複数資料の一部の不一致、ローカル欠落/ディレクトリ化も対照する。

## Constraints

実サイトへ接続せず、serverは127.0.0.1だけでlistenする。実資料、正式な読解、凍結正文は変更しない。各対照で一時入力とGit indexの不変、通常の照合で各資料を1回だけ取得することを確認する。この検査は実サイトの現在の一致を主張しない。

## Change impact

Check 489が16/16と終了0を要求する。公開面の不一致は配信の観測であり、正本を配信面へ合わせて古く戻す理由にはしない。

## Audience-specific notes

監査人は各条件の期待値、実際の終了値、診断、取得pathと入力不変を `run(repo)` の出力で確認できる。
