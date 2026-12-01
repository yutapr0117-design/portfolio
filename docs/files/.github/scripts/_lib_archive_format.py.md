---
file: .github/scripts/_lib_archive_format.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: .github/scripts/verify_dossier_quotations.py / .github/scripts/fetch_osi_watch.py / .github/scripts/measure_list_verbosity.py
---

# .github/scripts/_lib_archive_format.py

## What

月次アーカイブの HTTP 応答を保存する前に、mbox として区切れることを検査する共通関数。

## Why

HTTP が成功しても、本文が HTML の障害ページやヘッダ/本文の境界を欠く通なら取得済みの原文にできない。引用取得で非空の偽cacheを再利用し続けることと、監視取得が正常な過去の写しを壊すことを防ぐ。

## How

`require_mbox(data, source)` は少なくとも1つの封筒行と、各通のヘッダ/本文の境界、空でない From 欄を要求する。不正なら `ArchiveFormatError`（OSError の子）を返す。呼出側は既存の取得失敗経路で扱う。

`python .github/scripts/_lib_archive_format.py --self-test` は3ツールの実 CLI 処理と保存/再照合を、一時資料・HTTP代替応答で通す36対照。Check 489 が実行する。

## Constraints

- CRLF を畳むのは検査用の写しだけで、保存する原文bytesを変更しない。
- 通常アドレスと Mailman の `at` 形式、From 欄の大小文字・折返し・旧式の空白を受理する。
- 形式の検査だけで、発言の真正性・月の完全性・引用の意味・読了は証明しない。
- 取得済みのcacheを遡って検証し直す機能ではない。既存不正cacheの検出は読み取る側でも必要。

## Audience-specific notes

- AI agents: 呼出側の保存操作より先に検査する。検査成功を実際の読了や原文の真正性の記録にしない。
- Human engineers: 取得できたHTTP応答の形式と、保存済み根拠の検証を分けて扱う。
- Auditors: 一時応答による対照は形式と保存動作の確認であり、正式な取得台帳は更新しない。

## Change impact

3つの取得入口は保存より前にこの関数を呼ぶ。取得失敗時の終了コード全体の方針は各入口が持つ。
