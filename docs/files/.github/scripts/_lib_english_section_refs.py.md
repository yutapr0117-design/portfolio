---
file: .github/scripts/_lib_english_section_refs.py
audience: AI implementers, reviewers, auditors
last-updated: 2026-12-29
canonical-ref: .github/scripts/measure_clause_overlap.py / LICENSES/ACD-1.4.txt §§6.5, 7.1, 8.5
---

# .github/scripts/_lib_english_section_refs.py

## What

`Section 8.1`、`Sections 8.1 to 8.4`、`Sections 3 to 5 and 8` の参照を、与えられた本文に実在する条の集合へ展開する。

## Why

条番号の単純な列挙だけを読むと、§8.5 が参照する範囲の途中の条や、§6.5 が参照する節全体が変更後の読み直し候補から落ちる。

## How

`SECTION_REFERENCE` は英語の Section / Sections と、単一・列挙・to / through の範囲を読む。`referenced_clauses()` は実在する条番号だけを返す。節の範囲はその節に属する条を含み、同じ深さの条番号の範囲は整数のタプルで比較する。

`unresolved_references(clauses, body)` は検査用に各参照を列挙の要素ごとに読む。例えば `Sections 2.2 and 2.9` のうち 2.2 だけが存在すれば、依存の一覧には 2.2 が残り、検査は 2.9 を報告する。範囲は両端と順序を調べる。小項目の照合には、元の改行と字下げを保った本文を渡す。現行草案の 7 字下げの見出し（例 `(c)` の後に空白 2 字）を条ごとに区別する。書式を替えたらこの条件も見直す。

## Constraints

- 存在しない番号を生成しない。逆向きの範囲や節と条が混在する範囲を補って推測しない。
- 法的な依存の強さを判定する道具ではなく、本文が名指す範囲を再読の候補へ保持する。
- 数字の前方一致で 8.1 と 8.12 を同一視しない。
- Check 489 が呼ぶ `measure_clause_overlap.py --self-test-references` で、依存抽出と参照の欠けを一緒に検査する。

## Change impact

文法を変える場合は、範囲と列挙、節全体、存在しない条、逆向きの範囲、実際の `refs_to()` 出力を一緒に確認する。

## Audience-specific notes

読み手は報告された条と元の範囲表記を照合する。番号の一致だけでは変更の法的な影響を決められない。
