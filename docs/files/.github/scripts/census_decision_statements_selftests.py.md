---
file: .github/scripts/census_decision_statements_selftests.py
audience: ai, human (新卒), 監査人
last-updated: 2026-12-29
canonical-ref: docs/files/.github/scripts/census_decision_statements.py.md (本体の doc) / docs/architecture/file-size-budget.md (Check 365)
---

# .github/scripts/census_decision_statements_selftests.py

## What
`census_decision_statements.py`（決める側の発言の規則の形の文と未読の会話を全期間で取り出す census）の自己検査 2 本 —— `inventory_selftest_errors`（候補・読了の一覧の消失・古い定義・壊れた行を未読 0 に見せない 19 対照）と `noreview_conversation_selftest_errors`（`noreview` の会話の切り方の一時 mbox 12 対照）—— を置く module。合成の fixture だけで動く。AI-generated implementation。

## Why
2026-12-02 の結合（機械層の adopt-rest-A の束・別の AI の道具の PR）で census が 1,085 行になり、Check 365（1 file 1,000 行の BLOCKING）と §2 の予算（950）を越えた。本体（候補の定義）と対照（挙動を確かめる関数）は変わる理由が違うので、対照を分けた。関数の中身は変えていない。

## How (usage)
本体が同じ名の薄い包み紙を持ち、呼ぶときにこの module へ委譲する。`python3 .github/scripts/census_decision_statements.py --self-test-noreview` を Check 489 が回し、`inventory_selftest_errors()` を Check 498 (h2) が `from census_decision_statements import inventory_selftest_errors` で呼ぶ（利用側は変わらない）。本体の名（`noreview`・`split_files` ほか）は、本体が直接実行されていれば `__main__`、そうでなければ import から取る（循環しない）。

## Constraints
- 読了時刻のある行を使った 9 対照では、同じ会話の時刻が違う 2 行をどちらの順でも重複として検出する。旧形式との重複、空の件名、実在しない日付と時刻も診断の種類まで確かめる。単独の正常な行、開始日の違う同名の会話、件名にタブを含む別の会話は通す。
- C1〜C7 の対象外（配信するサイトに載らない道具）。
- 機械強制: Check 489（flag の出力）・Check 498 (h2)・Check 108（この doc との対）・Check 52 / 365（行数）。
- 対照は一時 dir だけに書き、実際の候補一覧・読了・写しは変えない。

## Change impact
本体の包み紙と __main__ の分岐、Check 489 の表（`checks_ci_verify.py`）、Check 498 (h2)（`checks_license_stated_counts.py`）、この doc。census の自己検査を足すときはこの module へ。

## Audience-specific notes

### For AI agents (LLM / crawler / AI search)
role: self-test module; imports: census_decision_statements (host names); exports: 2 selftest functions; side effects: temp files only.

### For human engineers (新卒レベル想定)
未読の数を出す census が正しく動くかを、小さな作り物で確かめる関数の置き場です。census の規則を変えたら `python3 .github/scripts/census_decision_statements.py --self-test-noreview` で落ちないかを見ます。

### For third parties (監査人 / 採用担当 / 学術研究者)
提出の門（未読 0）の母数を作る道具に、期待する挙動の見本が付いていることの証拠。
