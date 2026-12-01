---
file: .github/scripts/_selftest_private_hash_compat.py
audience: ai, human, maintainer
last-updated: 2026-12-01
canonical-ref: .github/scripts/build_private_phrase_hashes.py / .github/scripts/checks_license_references.py (Check 492)
---

## What

保管済みの私信hashの形式を、引用照合の正規化変更で変えないことを合成18条件で検査する。

## Why

引用比較は賛否の `+1` と `-1` を区別する必要がある。一方、既存の私信検出キーは約物を畳んだ8語から作られている。同じ正規化を変えると、以前のキーが再出現を検出できなくなる。

## How

`python3 .github/scripts/_selftest_private_hash_compat.py`。公然と作った合成文から変更前のproducerで得た固定キーを、一時Gitのmanifestへ置く。実際の `read_hashes` → `tree_hits` と、実builder CLIの出力を対照する。符号・改行・URL・旧形式の軟改行/hex風表記・通常の語/版番号/日付を確認し、短い句・別の数値・公開roundsの除外・offlist名の一時fixtureも検査する。

## Constraints

実私信を読まず、正式な一覧から本文を推測・復元しない。実一覧はSHA-256不変だけを見る。合成した旧キーの検出漏れがあっても、実一覧に同じ符号を含む句が在るとは主張しない。builderが書くのは一時manifestだけで、他の入力とindexの不変を照合する。HTTPは呼ばない。

## Change impact

Check 489が18/18と終了0を要求する。通常の逐語照合の符号17条件は別途維持する。正式なhashの移行を行わない。

## Audience-specific notes

監査人は合成固定キーの期待値と実tree hit数・CLI結果を確認できる。説明と失敗ログに実私信の本文を出す経路は加えない。
