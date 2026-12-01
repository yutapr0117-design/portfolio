---
file: .github/scripts/_selftest_overlay_rehearsal.py
audience: ai, human, maintainer
last-updated: 2026-12-01
canonical-ref: .github/scripts/safe_merge.py / .github/scripts/checks_ci_verify.py (Check 489)
---

# 統合前の確定予行の終了対照

## What

`safe_merge.overlay_check()` に一時Git履歴のbase/headを渡し、実際の子プロセスの終了状態を15条件で検査する。

## Why

予行が例外で止まると `ERROR` の集合が空になり、空集合は任意のmainの集合の部分集合になる。その状態を既知の失敗として通すと、予行を確認できていない変更を統合可能と報告する。

## How

`python3 .github/scripts/_selftest_overlay_rehearsal.py`。成功、同じ既知診断、部分集合、新しい診断、traceback、空の終了1/2、signal、診断後の例外を対照し、main側の異常終了も比較の証拠にしないことを見る。

## Constraints

一時ディレクトリに合成のrepositoryと文書だけを置く。GitHubへ接続せず、push・fetch・ghを拒否する。実際の作業ツリー・凍結本文・読解記録は使わない。一時repositoryのheadと入力SHA-256が保たれ、追加worktreeが片付くことも確認する。成功した予行の実質的な正しさまで証明する検査ではない。

## Change impact

子プロセスの終了コード又は診断の形式を変更した場合、既知の失敗を比較できる条件をconsumerと一緒に変更する。

## Audience-specific notes

監査人は各条件の実際の真偽、期待値、診断と入力不変の結果を `run(repo)` から確認できる。
