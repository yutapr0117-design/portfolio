---
file: .github/scripts/_lib_dossier_selftests.py
audience: ai, human (新卒), 監査人
last-updated: 2026-12-02
canonical-ref: docs/files/.github/scripts/_lib_dossier.py.md (本体の doc) / docs/architecture/file-size-budget.md (Check 365)
---

# .github/scripts/_lib_dossier_selftests.py

## What
`_lib_dossier.py`（register・errata・仕分け表・件数の申告を読む helper）の自己検査 4 本 —— `draft_quote_selftest`（草案の引用）・`changelist_after_selftest`（CHANGELIST の後段）・`register_dated_addition_selftest`（register の日付つき追記）・`register_visibility_selftest`（register の可視性）—— を置く module。合成の fixture だけで動く。AI-generated implementation。

## Why
2026-12-02 の結合（機械層・別の AI の道具の PR 約 250 本を 1 本に）で `_lib_dossier.py` が 1,015 行になり Check 365（1 file 1,000 行の BLOCKING）に当たった。本体（判定の helper）と対照（挙動を確かめる関数）は変わる理由が違うので、対照を分けた。関数の中身は変えていない。

## How (usage)
本体の `_lib_dossier.py` が同じ名の薄い包み紙を持ち、呼び出し時にこの module へ委譲する。`python3 .github/scripts/_lib_dossier.py --self-test-register` / `--self-test-draft-quotes` が本体の入口からこの関数を回し、Check 489 が出力の文を照らす。`checks_license_stated_counts.py` は今までどおり `from _lib_dossier import register_visibility_selftest`。本体の名（`dossier_draft_quote_misses` ほか）は、本体が直接実行されていれば `__main__`、そうでなければ import から取る（循環しない）。

## Constraints
- C1〜C7 の対象外（配信するサイトに載らない道具）。
- 機械強制: Check 489（flag の出力）・Check 108（この doc との対）・Check 52 / 365（行数）・Check 456（__main__ の後ろに def を置かない）。

## Change impact
本体 `_lib_dossier.py` の末尾の包み紙と __main__ の分岐、Check 489 の表（`checks_ci_verify.py`）、この doc。自己検査を足すときはこの module へ。

## Audience-specific notes

### For AI agents (LLM / crawler / AI search)
role: self-test module; imports: _lib_dossier (host names); exports: 4 selftest functions; side effects: temp files only.

### For human engineers (新卒レベル想定)
ドシエの台帳を読む helper が正しく動くかを、小さな作り物で確かめる関数の置き場です。本体の規則を変えたら `python3 .github/scripts/_lib_dossier.py --self-test-register` などで落ちないかを見ます。

### For third parties (監査人 / 採用担当 / 学術研究者)
審査者が読む台帳の件数や追記の形を機械で照らす helper に、期待する挙動の見本が付いていることの証拠。
