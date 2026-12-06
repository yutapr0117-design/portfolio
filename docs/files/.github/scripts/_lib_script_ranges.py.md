---
file: .github/scripts/_lib_script_ranges.py
audience: ai, human, auditors
last-updated: 2026-12-06
canonical-ref: .github/scripts/checks_governance_sync.py (Check 450) / .github/scripts/add_law_snapshot.py (引数の照らし)
---

# .github/scripts/_lib_script_ranges.py

## What

Check 450 が日本語の文に混入を許さない別スクリプト（キリル・ヘブライ・アラビア・デーヴァナーガリー・タイ・ハングルの各ブロック）の範囲 `NON_JAPANESE_SCRIPTS` と、その正規表現 `NON_JAPANESE_RE`。

## Why

2026-12-06、採掘が `add_law_snapshot.py` の `--law` にハングルの法令名を書き、mirror の日本語の文に入って Check 450 で止まった（#8126）。道具の側で書く前に止めるため、範囲を Check 450 の本体から分けて共有する。

## How

Check 450 は `from _lib_script_ranges import NON_JAPANESE_SCRIPTS` で同じ範囲を読む（振る舞いは分ける前と同じ）。`add_law_snapshot.py` は `--law` / `--articles` / `--why` / `--row` / `--who` にこの文字が在れば STOP を出す。

## Constraints

範囲は escape sequence で書く —— 文字を直接書くと Check 450 が本 file 自身にマッチする。ギリシャ文字は数学・科学の表記で正当なので対象外。

## Change impact

範囲を変えると Check 450 と add_law_snapshot の両方が変わる。

## Audience-specific notes

- **採掘**: 原語の法令名は写しの本文の区切りに書けばよい（`LICENSES/rounds/` は Check 450 の対象外）。引数は英語の名で。
