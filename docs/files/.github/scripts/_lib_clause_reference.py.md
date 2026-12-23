---
file: .github/scripts/_lib_clause_reference.py
audience: ai, human, auditors
last-updated: 2026-12-10
canonical-ref: .github/scripts/checks_license_draft.py (Check 468ag) / LICENSES/FROZEN.md (作業中の版の名)
---

# .github/scripts/_lib_clause_reference.py

## What

`adopted_trials(changelist)`: CHANGELIST の主表の行（「| §」で始まる）のうち「草案へ入れた（[日付・]議題 N[・M]）」の行の第 1 列の T 番号を議題ごとに返す。`missing_trials(changelist, clause_reference)`: そのうち逐条リファレンスのどこにも無い T 番号を議題ごとに返す。

## Why

2026-12-10 に本文が、1.6 の逐条の下書きが議題 97 で止まり、議題 94・95・100・101・102・104・105・108 の採用（T 番号 62 件）が 1 行も入っていないのを見つけた。冊の頭は「草案の条文を変える commit は、この表の行も直す」と言うのに、照らす Check が無かった。議題の番号だけで照らすと、冊が別の文脈で「議題 94」と書くだけで素通りしたので、T 番号で照らす。

## How

Check 468ag（ADVISORY）が作業中の版の CHANGELIST（全冊）と CLAUSE-REFERENCE-DRAFT で呼ぶ。doctest を Check の中で自己対照に回す。

## Constraints

主表の第 1 列の T 番号と、逐条の冊の本文の「T###」の一致だけを見る（行の中身が正しいかは読まない）。BLOCKING に上げるなら合議。

## Change impact

主表の「草案へ入れた」の書き方を変えるなら ADOPTED を直す。

## Audience-specific notes

- **本文**: 採用の PR で逐条の冊の行を足す（T 番号を書く）。

- 2026-12-23（機械層・確定の予行から）: canonical-ref から版の名の下書き（`ACD-1.6-CLAUSE-REFERENCE-DRAFT.md`）を外し、作業中の版を名乗る `FROZEN.md` を指す形にした。1.6 の確定で下書きは `ACD-1.6.clause-reference.md` へ改名される（1.5 と同じ型）ので、版の名を書いた導線は確定の日に Check 419 を RED にする（改名だけを当てた一時の木で RED を確かめた）。
