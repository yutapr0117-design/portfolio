---
file: .github/scripts/_selftest_private_input_encoding.py
audience: ai, human, 監査人
last-updated: 2026-12-01
canonical-ref: .github/scripts/build_private_phrase_hashes.py / .github/scripts/checks_ci_verify.py (Check 489)
---

# .github/scripts/_selftest_private_input_encoding.py

## What

私信 hash 登録の明示入力を、合成資料だけの実 main に通す22条件の自己対照。

## Why

UTF-8 として読めない入力を置換して先へ進むと、元の逐語とは違う8語窓を登録しながら成功と報告できる。登録後の走査が元の語句を検出できる前提を壊さないよう、入力不明のまま一覧を変更しない。

## How

`python3 .github/scripts/_selftest_private_input_encoding.py`。位置引数で checkout、`--json` で各条件を指定する。Check 489 からも実行する。

## Constraints

- 合成のUTF-16・不正UTF-8・旧式符号化を1番目/2番目の引数へ渡す。欠落/ディレクトリ入力も、本文や復号失敗の bytes を診断へ出さず、既存一覧を変えないことを確認する。
- 正常UTF-8、BOM、CRLF、非ASCII約物、複数入力は従来の固定 hash と照合する。既知の公開文の除外も実 load_sources / scanned_files を通す。
- 一時Git内の合成100キーだけを使い、私信を模した入力はそのrepoの外へ置く。入力・公開文・index bytesを照合し、実私信、実hash一覧、正式な資料を読んだり変更したりしない。
- 公開資料とtreeを走査する既存の置換復号、既存hashの語分割・幅・アルゴリズムを変更する対照ではない。

## Change impact

入力の復号を変更した場合、完全な入力を読める前に登録を始めないことと、正常入力の既存 hash 互換性を保つ。

## Audience-specific notes

診断は入力の番号と失敗種別だけを扱う。既存の私信を公開せず、取得元の不確かな文字列で登録成功を返さないための対照である。
