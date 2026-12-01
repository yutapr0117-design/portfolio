---
file: .github/scripts/_selftest_renumber_inputs.py
audience: ai, human, maintainer
last-updated: 2026-12-01
canonical-ref: .github/scripts/renumber_refs.py / .github/scripts/checks_ci_verify.py (Check 489)
---

# 条番号移行の入力読取り対照

## What

全入力文書を読んでから番号移行することを、一時ディレクトリ内の文書で実際の `main()` に当てる。

## Why

最初の文書を書き換えてから後の文書の読取りに失敗すると、再実行時に最初の文書へ対応表を二度適用するおそれがある。

## How

`python3 .github/scripts/renumber_refs.py --read-inputs-self-test`。単独・複数・dry run・空・変更なし・many・gone と、先頭／後方の不正 UTF-8・欠落・directory の 13 条件を照らす。

## Constraints

実際のドシエ・対応表を変更しない。書込み障害や同時編集の保証は対照の対象外。

## Change impact

入力を読む順序又は `run()` への内容の受渡しを変えたら、拒否時の出力と全入力 bytes の保持も確認する。

## Audience-specific notes

- **監査人**: 不正な後方文書がある場合、前方の文書も変更せず、部分的な分類結果を出さない。
