---
file: .github/scripts/_lib_ambiguity_types.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-23
canonical-ref: .github/scripts/scan_draft_ambiguity.py
---

# .github/scripts/_lib_ambiguity_types.py

## What

`scan_draft_ambiguity.py` の型ごとの判定の関数の置き場。いまは型 (k) の免責の条の 2 関数を持つ。

- `limiter_gaps(flat)`: 責任を外す条が、同じ節のどの条も例外として名指していない Dedicator の約束の条を返す。Check 468ab が 0 を保つ。
- `limiter_general_only(flat)`: 一般の文（*Section N does not limit an order to perform a covenant or undertaking*）だけが閉じている約束の条を返す。Check 468ab の OK の文が名指す。

依るのは `re` だけ。doctest は Check 512（`run_all_doctests.py`）が拾う。

## Why

2026-12-23 に `scan_draft_ambiguity.py` が 832 行になり、advisory 875 の手前に来た。議題 125 の型 (v) は 12-24 の週次の数え直しで足す予定だった。予算の表は前から「次に鳴ったら予算を上げず、型ごとの関数を `_lib_ambiguity_types.py` へ無改変で移し re-export する」と決めていたので、その形で型を足す前に分けた。`re` 以外に依らない 2 関数（199 行）を、本文を 1 字も変えずに移した（AST の区間で旧と一致）。`scan_draft_ambiguity.py` は 636 行になった。

## How

`scan_draft_ambiguity.py` が `from _lib_ambiguity_types import limiter_gaps, limiter_general_only` で同じ名を出し直す。読む側（Check 468ab の `checks_license_draft.py`・`measure_pr_tree.py` の `sda.*`・`scan_draft_ambiguity.py` の main）は、これまでどおり `scan_draft_ambiguity` の名で読む。分けた日に、`scan_draft_ambiguity.py` を引数なし・`--law`・`--split` で回した出力が、旧と byte で同じことを確かめた。

## Constraints

- **一時の木へ道具を写す自己検査は、この lib も写す**。`probe_draft_scanners.py` は 4 つの根の名の一覧で写していたので、分けた直後は一時の木で import に失敗した（Traceback）。いまは `_lib_load_imports.load_time_closure` の閉包で写す。根だけへ戻す mutation を Check 489 の名で登録した。
- 型を移すときは、本文を変えずに移し、`scan_draft_ambiguity.py` の出し直しの行に名を足す。mutation の `file` が移した関数を指していれば、この lib へ付け替える（2026-12-23 の (k) では、型 (k) を錨にする mutation は無かった）。

## Change impact

出し直しの行を外すと、Check 468ab（`checks_license_draft.py`）と `measure_pr_tree.py` が import に失敗する。型の判定を変えると、Check 468ab の OK / RED と、`scan_draft_ambiguity.py` の (k) の候補が変わる。

## Audience-specific notes

- **監査人**: 移した 2 関数の本文は AST の区間で旧と一致する。`scan_draft_ambiguity.py` の旧と新の差は、削除 199 行と出し直しの 3 行だけ。3 つの読みの出力は byte で同じ。probe は旧と新の道具の両方で 76 passed。
- **AI**: 次の型を足して `scan_draft_ambiguity.py` が再び advisory に近づいたら、予算を上げずに、型ごとの関数（doctest つきの判定）をここへ移す。
- 2026-12-23（機械層・議題 125 の週次）: 型 (v) の `list_tail_absorption_hits` を足した。直列のカンマの無い列の最後の項の *with X and Y* が、列の項にも前置詞の目的語にも読める所を出す（doctest 5 例）。読み込みの時は `re` だけに依り、限定詞の語の型（`_GROUPING_WORD`）は呼ぶ時に scan_draft_ambiguity から読む（読み込みの時に読むと import が輪になる）。凍結版 1.0〜1.5 は 0 件、1.6 草案は §2.6 の 1 件。
