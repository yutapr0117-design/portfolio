---
file: .github/scripts/probe_draft_scanners.py
audience: ai, human, 監査人
last-updated: 2026-12-23
canonical-ref: .github/scripts/scan_draft_terms.py / .github/scripts/scan_draft_ambiguity.py / .github/scripts/moved_clauses.py
---

# .github/scripts/probe_draft_scanners.py

## What

両 scanner が同じ一意な作業草案を選び、読めない入力を成功した候補0件として扱わないことを、実 CLI で検証する。

## Why

terms は辞書順の最初の未凍結草案、ambiguity は凍結 pointer も含めた最長ファイルを選んでいた。1.9 と1.10 の作業草案が併存すると両者が別の対象を成功扱いし、長い pointer では条0・全型0の報告も生じた。

## How

`python3 .github/scripts/probe_draft_scanners.py`。Check 489 からも実行する。scanner と共通 parser のコードだけを一時ディレクトリへコピーし、合成した LICENSES を入力にする。通常・`--law`・`--split` の全経路で、終了コード・標準出力・選択したファイル名・既知の候補が残ることを確認する。19入力×4経路の76対照。複数パスの明示を拒否し、入力の読込失敗が traceback ではなく診断になることも対照する。

## Constraints

実在の草案・CHANGES・GATE・PIN・台帳は使わず、正式な読みや計測値を書き換えない。これは入力の選択と最低限の条抽出の対照であり、任意の不正な条文を検知する構文解析器でも、法的な曖昧さの網羅性や候補の正しさの証明でもない。

## Change impact

両 scanner の引数や出力形式、共通 parser の依存が変わるときはこの対照も更新する。正常な候補0件と、本文を読めなかった状態の区別を維持する。

## Audience-specific notes

- 後任: 別の草案を読む場合は本文のパスを明示する。版やファイルの長さから自動選択しない。
- 監査人: 失敗時に候補表が出ず、標準エラーへ診断が出ることも検査している。

- 2026-12-23（機械層）: 一時の木へ写す一覧を、4 つの根の名の一覧から、`_lib_load_imports.load_time_closure` の閉包（根と、それらが読み込みの時に import する局所の lib）に替えた。scan_draft_ambiguity の型 (k) を `_lib_ambiguity_types.py` へ分けた直後、名の一覧が lib を持たず、一時の木で import に失敗した（Traceback）。閉包は在らない根を黙って落とすので、根が在ることを先に確かめる。根だけへ戻す mutation を Check 489 の名で登録した。
- 2026-12-23（同じ日・機械層）: 失敗の文に子の Traceback が在るときは、最後の行（例外）だけを出す。丸ごと出すと Check 489 の RED の文に `Traceback (most recent call last)` が載り、mutation_probe が正しい RED を CRASHED と数えた（写す一覧を根だけへ戻す mutation で踏んだ）。いまの失敗の文は `output="Traceback … ModuleNotFoundError: No module named '_lib_ambiguity_types'"` の形で、原因の lib を名指す。
