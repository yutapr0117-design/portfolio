---
file: .github/scripts/_lib_clarity_sites.py
audience: ai, human, auditors
last-updated: 2026-12-13
canonical-ref: .github/scripts/_lib_draft_counts.py (length_sites が場所の一覧に入れる) / LICENSES/REVIEWERS.md (照らす文)
---

# .github/scripts/_lib_clarity_sites.py

## What

REVIEWERS の「Measured on <日付> with the sentence splitter of `measure_clause_clarity.py`, the draft's sentences are longer than ACD-1.4's on the mean (…), the share over 45 words (…) and the longest (…), and the same on the median (…)」の草案の 4 つの数と実測日を、作業中の草案の実測（`measure_clause_clarity.row(body(...))`）から導く場所にする。`length_sites` が場所の一覧に加えるので、Check 460 (x) が照らし、`sync_stated_counts.py --apply` が書き直す。草案の値が動いたときだけ日付をその日へ書き直す。

## Why

2026-12-13: Claude Duet の #8838 が入口に草案の文の長さを書いた。数は採用のたびに動く（議題 113 の採用で 45 語超 16.4 → 17.4%）が、語数・条の数と違って照らしの外だった。採用の PR が `--apply` を 1 回回せば語数と一緒に直る。

## How

`python3 .github/scripts/_lib_clarity_sites.py`（場所の一覧を表示）／`--self-test`（doctest 7・Check 489 の表）。

## Constraints

比べの語（*longer* / *the same on the median*）は人が書く判断なので書き換えず、実測と向きが合わなくなったら誤りとして名指す。ACD-1.4 は凍結なので、その値は照らすだけで書き換えない。

## Change impact

`measure_clause_clarity` の文の切り方を変えると、草案と 1.4 の両方の値が動く（1.4 の値の食い違いは「数え方が変わったか」として名指す）。

## Audience-specific notes

- **本文**: 採用の PR で `sync_stated_counts.py --apply` を回す。比べの向きが変わったと言われたら、REVIEWERS の文の比べの語を書き換える。
