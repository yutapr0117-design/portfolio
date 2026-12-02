---
file: .github/scripts/_lib_private_scan_probe.py
audience: ai, human, 監査人
last-updated: 2026-12-01
canonical-ref: .github/scripts/build_private_phrase_hashes.py / .github/scripts/checks_license_references.py
---

## What

`private_scan_selftest_errors()` は、Check 492 の対象選択と登録時の除外を32対象・3登録対照で確かめる。

## Why

拡張子の決め打ちだけでは、公開のモジュール・スタイル・XML等に戻った語句を見落とす。一方、形式を広げるだけで既知の検出を失ったり、バイナリまで同じテキストと扱ったりしないことも必要である。

## How

架空の8語からhashを作り、一時Gitに既知7形式、追加9形式、未知のUTF-8、public/offlist、在庫のREADMEと3分冊、一覧自身、未追跡、NUL・不正byteを配置する。登録側も一時一覧だけを使い、既存treeと公開原文の除外、新しい語句の登録を確かめる。

## Constraints

実際の私信・hash一覧・公開アーカイブは読まず、固定資料や正式な読みも変更しない。診断は対照の名前だけで、本文を返したり出力したりしない。外側のGit環境変数は一時的に外し、終了時に戻す。

## Change impact

対象の選び方や登録時の公開文除外を変える場合は、検出と登録の両方の対照を維持する。

## Audience-specific notes

- これは選択経路の合成対照であり、非UTF-8・バイナリ・圧縮内容を網羅する検査ではない。
