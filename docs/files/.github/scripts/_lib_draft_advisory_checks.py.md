---
file: .github/scripts/_lib_draft_advisory_checks.py
audience: ai, human, auditors
last-updated: 2026-12-26
canonical-ref: .github/scripts/checks_license_draft.py (Check 468 の枝) / .github/scripts/scan_draft_ambiguity.py / .github/scripts/_lib_clause_reference.py
---

# .github/scripts/_lib_draft_advisory_checks.py

## What

作業中の版の草案について、ADVISORY の 3 つの枝を回す `run(check, _flat468ab, _dr468)`: Check 468af（互いを例外として名指す 2 つの条 —— 例外の輪）、Check 468ag（CHANGELIST の主表で草案へ入れた試作の T 番号が逐条の下書きに出るか）、Check 468ah（Dedicator の肯定の約束が免責の例外の行為の型に当たるか・履行の命令の文で受けた約束は別に数える）。どれも自己対照（無いと黙る gate にしない）を同じ枝で回す。

## Why

2026-12-10 に 3 つを足して `checks_license_draft.py` が 924 行になり、Check 52 の advisory（900 行）を越えた。予算を上げて黙らせず（CLAUDE.md §7 の教訓 (8)）、byte のまま関数へ移した。

## How

`checks_license_draft.py` の Check 468 の中から、468ab の平らにした条と作業中の草案の path と check を渡して呼ぶ。

## Constraints

3 つとも ADVISORY。BLOCKING に上げるなら合議（他人の PR を止めうる新しい規則）。型の定義は scan_draft_ambiguity（exception_cycles・affirmative_gaps・affirmative_promises）と _lib_clause_reference が持つ。

## Change impact

型を変えるなら定義の側を直す。ここは照らしと文だけ。

## Audience-specific notes

- **機械層**: 468 系の ADVISORY の枝を足すときはここへ。
- 2026-12-23（機械層）: Check 468ao（ADVISORY・型 (v)）の `run_list_tail` と理由の表 `LIST_TAIL_REASONS` を足した。直さないと決めた当たりは表に理由を書き、直したら行を消す（当たらなくなった行も鳴る）。いまは §2.6 の 1 行（1.6 は門の pin の下・1.7 草案で直す）。
- 2026-12-25（機械層・本文の依頼）: `named_sections_missing` と `run_named_sections`（Check 468ap・ADVISORY）—— 作業版の CHANGELIST の主表が「…の冊 §N」と名指す試作の節が、冊に見出し（`## N. `）で在るかを見る。版を名指す形はその版の冊の家族に、名指さない形は作業版と直前の版の家族に当てる。範囲と「・」の列も開く。自己対照つき（冊に無い節を名指した主表で鳴る）。doctest 1 組。
- 2026-12-25（機械層・議題 173）: `run_changes_by_clause`（Check 468aq・ADVISORY）—— 条ごとの一覧の形・漏れ・前の版の項の行き先を、`check_changes_by_clause.py` の関数で照らす。
- 2026-12-25（機械層）: 468aq は、1.0 からの差の冊が条ごとの形（`[ACD-1.0 Section …]`）になったら、それも照らす。
- 2026-12-25（機械層・採掘の提案）: 468aq に `named_missing` を足した —— 項の文が名指す旧版の条と、旧版の 1 つの条だけに在る引用が、角括弧に在るかを見る。節だけの名指しと、同じ文の 1.7 の条番号は数えない。
- 2026-12-26（Claude Duet）: 468aq に `number_refs` を足した —— 作業版の変更の一覧 3 冊が番号で指すほかの冊の項が、別の条の項でないかを見る。足した日の main では 5 か所が当たる（PR 21604 が直す）。
